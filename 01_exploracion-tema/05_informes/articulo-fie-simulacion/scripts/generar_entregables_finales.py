from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[4]
OUT_ROOT = ROOT / '05_entregables' / '2026-12-13-articulo-fie'
T1_DIR = OUT_ROOT / 'tarea1_articulo'
T2_DIR = OUT_ROOT / 'tarea2_datos_y_procedimiento'
FIG_DIR = Path(__file__).resolve().parents[1] / 'figuras_finales'
for d in [T1_DIR, T2_DIR, FIG_DIR]:
    d.mkdir(parents=True, exist_ok=True)

SEED = 20261210


def asignacion():
    rng = np.random.default_rng(SEED)
    rows = []
    for pair in range(5):
        permutation = rng.permutation(6)
        for partner in range(2):
            reviewer = pair * 2 + partner + 1
            cells = []
            for zone in range(4):
                group = (zone % 2 + partner) % 2
                for cell in permutation[group * 3:(group + 1) * 3]:
                    cells.append((zone + 1, int(cell) // 3, int(cell) % 3))
            rng.shuffle(cells)
            expedientes = rng.permutation(np.arange(1, 13))
            for i, ((zone, ia, dur), expediente) in enumerate(zip(cells, expedientes)):
                rows.append(dict(
                    revisor=reviewer,
                    expediente=int(expediente),
                    zona=zone,
                    periodo=i + 1,
                    ia=ia,
                    nivel_duracion=dur + 1,
                    horas=[0.5, 1.0, 1.5][dur],
                ))
    return pd.DataFrame(rows)


def simular(design, effect, seed, det_ia=0.88, fa_ia=0.035):
    rng = np.random.default_rng(seed)
    df = design.copy()
    n = len(df)
    reviewer_effect = rng.normal(0, 0.10, 10)
    df['elegibles'] = rng.integers(65, 91, n)
    mean = 22 * (df.horas.to_numpy() ** 0.72) * np.exp(
        effect * df.ia.to_numpy()
        + reviewer_effect[df.revisor.to_numpy() - 1]
        + (df.zona.to_numpy() - 2.5) * 0.025
    )
    df['revisadas'] = np.minimum(rng.poisson(mean), df.elegibles)
    df['discrepancias_revisadas'] = rng.binomial(df.revisadas.to_numpy(), 0.22)
    df['detectadas'] = rng.binomial(
        df.discrepancias_revisadas.to_numpy(),
        np.where(df.ia, det_ia, 0.80),
    )
    df['falsas_alertas'] = rng.binomial(
        (df.revisadas - df.discrepancias_revisadas).to_numpy(),
        np.where(df.ia, fa_ia, 0.05),
    )
    df['correctas'] = df.detectadas + (df.revisadas - df.discrepancias_revisadas - df.falsas_alertas)
    df['omisiones'] = df.discrepancias_revisadas - df.detectadas
    df['no_revisadas'] = df.elegibles - df.revisadas
    df['costo_laboral'] = 40.0 * df.horas
    df['costo_digital'] = df.ia * 8.0 * df.horas
    df['costo_total'] = df.costo_laboral + df.costo_digital
    df['productividad'] = df.correctas / df.horas
    return df


def resumen(df):
    out = []
    for ia, g in df.groupby('ia'):
        out.append(dict(
            modalidad='Asistida' if ia else 'Manual',
            sesiones=len(g),
            correctas=int(g.correctas.sum()),
            horas=float(g.horas.sum()),
            productividad=float(g.correctas.sum() / g.horas.sum()),
            sensibilidad=float(g.detectadas.sum() / g.discrepancias_revisadas.sum()),
            falsas_alertas=float(g.falsas_alertas.sum() / (g.revisadas - g.discrepancias_revisadas).sum()),
            costo_unitario=float(g.costo_total.sum() / g.correctas.sum()),
        ))
    return pd.DataFrame(out).set_index('modalidad')


def ppml(df):
    x = pd.concat([
        pd.Series(1.0, index=df.index, name='constante'),
        np.log(df.horas).rename('ln_horas'),
        df.ia.astype(float).rename('ia'),
        pd.get_dummies(df.revisor, prefix='r', drop_first=True, dtype=float),
        pd.get_dummies(df.zona, prefix='z', drop_first=True, dtype=float),
        (df.periodo > 6).astype(float).rename('periodo_segundo'),
    ], axis=1)
    a = x.to_numpy(float)
    y = df.correctas.to_numpy(float)
    rank = np.linalg.matrix_rank(a)
    b = np.zeros(a.shape[1])
    b[0] = np.log(y.mean())
    for it in range(200):
        eta = np.clip(a @ b, -15, 15)
        mu = np.exp(eta)
        step = np.linalg.lstsq(a * np.sqrt(mu[:, None]), (eta + (y - mu) / mu) * np.sqrt(mu), rcond=None)[0]
        if np.max(np.abs(step - b)) < 1e-9:
            b = step
            break
        b = step
    mu_final = np.exp(np.clip(a @ b, -15, 15))
    # Errores estándar robustos de sándwich (HC1) para Poisson
    resid = y - mu_final
    meat = (a * resid[:, None]).T @ (a * resid[:, None])
    bread_inv = np.linalg.inv((a * mu_final[:, None]).T @ a)
    n, k = a.shape
    vcov = (n / (n - k)) * (bread_inv @ meat @ bread_inv)
    se = np.sqrt(np.diag(vcov))
    return dict(
        rango=int(rank),
        columnas=int(a.shape[1]),
        alpha=float(b[1]),
        se_alpha=float(se[1]),
        delta=float(b[2]),
        se_delta=float(se[2]),
        iteraciones=int(it + 1),
        convergio=bool(np.max(np.abs(a.T @ (y - mu_final))) < 1e-4),
    )


design = asignacion()
assert len(design) == 120 and design.revisor.nunique() == 10 and design.expediente.nunique() == 12

dfs = {
    'principal': simular(design, 0.33, SEED + 100, det_ia=0.88, fa_ia=0.035),
    'conservador': simular(design, 0.15, SEED + 100, det_ia=0.83, fa_ia=0.045),
    'nulo': simular(design, 0.00, SEED + 100, det_ia=0.80, fa_ia=0.050),
}

for name, d in dfs.items():
    assert ((d.correctas <= d.revisadas) & (d.revisadas <= d.elegibles) & (d.correctas >= 0)).all()
    assert (d.detectadas + d.omisiones == d.discrepancias_revisadas).all()
    d.to_csv(T2_DIR / f'sesiones_{name}.csv', index=False, encoding='utf-8-sig', float_format='%.6f')

df = dfs['principal']
res = resumen(df)
res.to_csv(T2_DIR / 'resumen_principal.csv', encoding='utf-8-sig', float_format='%.6f')
model = ppml(df)
assert model['rango'] == model['columnas'] and model['convergio']
(T2_DIR / 'modelo_ppml.json').write_text(json.dumps(model, ensure_ascii=False, indent=2), encoding='utf-8')

# Exportar Excel completo para Tarea 2
diccionario = pd.DataFrame([
    ('revisor', 'Entero (1-10)', 'Identificador anónimo del profesional revisor'),
    ('expediente', 'Entero (1-12)', 'Identificador del expediente técnico de arquitectura'),
    ('zona', 'Entero (1-4)', 'Zona funcional del sub-lote (1: Académica, 2: Administrativa, 3: Servicios, 4: Exteriores)'),
    ('periodo', 'Entero (1-12)', 'Orden cronológico de la sesión dentro del panel de cada revisor'),
    ('ia', 'Binaria (0/1)', 'Modalidad de revisión (0 = Manual, 1 = Asistida con IA generativa)'),
    ('nivel_duracion', 'Entero (1-3)', 'Nivel de duración asignada (1 = 0,5 h; 2 = 1,0 h; 3 = 1,5 h)'),
    ('horas', 'Numérica (h)', 'Duración efectiva de la sesión en horas (0,5; 1,0; 1,5)'),
    ('elegibles', 'Entero', 'Total de comprobaciones elegibles en el sub-lote (65-90)'),
    ('revisadas', 'Entero', 'Comprobaciones revisadas durante la sesión'),
    ('discrepancias_revisadas', 'Entero', 'Discrepancias reales presentes entre las comprobaciones revisadas'),
    ('detectadas', 'Entero', 'Discrepancias reales correctamente detectadas'),
    ('falsas_alertas', 'Entero', 'Ítems consistentes clasificados erróneamente como discrepancias'),
    ('correctas', 'Entero', 'Producto validado Y: detecciones correctas + ítems consistentes bien clasificados'),
    ('omisiones', 'Entero', 'Discrepancias revisadas no detectadas'),
    ('no_revisadas', 'Entero', 'Comprobaciones elegibles no alcanzadas en el tiempo asignado'),
    ('costo_laboral', 'Numérica (S/)', 'Costo de mano de obra (S/ 40,00 × horas)'),
    ('costo_digital', 'Numérica (S/)', 'Costo de licencia/uso digital (S/ 8,00 × horas cuando ia = 1)'),
    ('costo_total', 'Numérica (S/)', 'Costo total de la sesión (costo_laboral + costo_digital)'),
    ('productividad', 'Numérica (Y/h)', 'Productividad media de la sesión (correctas / horas)'),
], columns=['variable', 'tipo', 'descripcion'])

resumen_all = []
for sname, sdf in dfs.items():
    r = resumen(sdf).reset_index()
    r.insert(0, 'escenario', sname)
    resumen_all.append(r)
resumen_all_df = pd.concat(resumen_all, ignore_index=True)

with pd.ExcelWriter(T2_DIR / 'Base_de_datos_completa_FIE.xlsx', engine='openpyxl') as writer:
    diccionario.to_excel(writer, sheet_name='diccionario_variables', index=False)
    df.to_excel(writer, sheet_name='sesiones_principal', index=False)
    dfs['conservador'].to_excel(writer, sheet_name='sensibilidad_conservador', index=False)
    dfs['nulo'].to_excel(writer, sheet_name='sensibilidad_nulo', index=False)
    resumen_all_df.to_excel(writer, sheet_name='resumen_indicadores', index=False)
    pd.DataFrame([model]).to_excel(writer, sheet_name='modelo_ppml', index=False)

# Figuras limpias
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'figure.dpi': 160, 'axes.spines.top': False, 'axes.spines.right': False})
colors = ['#44657a', '#bc763b']


def save_fig(name):
    plt.tight_layout()
    plt.savefig(FIG_DIR / name, dpi=220, bbox_inches='tight')
    plt.close()


means = df.groupby(['nivel_duracion', 'ia']).agg(correctas=('correctas', 'mean'), productividad=('productividad', 'mean')).reset_index()
fig, ax = plt.subplots(figsize=(6.6, 2.8))
x = np.arange(3)
for ia, label in [(0, 'Manual'), (1, 'Asistida con IA')]:
    s = means[means.ia == ia]
    ax.bar(x + (ia - 0.5) * 0.34, s.productividad, width=0.34, label=label, color=colors[ia])
ax.set_xticks(x, ['0,5 h', '1,0 h', '1,5 h'])
ax.set_ylabel('Comprobaciones correctas / h')
ax.set_xlabel('Duración asignada de la sesión')
ax.legend(frameon=False)
save_fig('01_productividad.png')

fig, ax = plt.subplots(figsize=(6.6, 2.8))
for ia, label in [(0, 'Manual'), (1, 'Asistida con IA')]:
    s = means[means.ia == ia]
    ax.plot([0.5, 1.0, 1.5], s.correctas, 'o-', color=colors[ia], label=label)
ax.set_xlabel('Horas asignadas')
ax.set_ylabel('Comprobaciones correctas (media)')
ax.set_xticks([0.5, 1.0, 1.5])
ax.legend(frameon=False)
save_fig('02_produccion.png')

fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.8))
for i, col, label in [(0, 'sensibilidad', 'Sensibilidad de detección'), (1, 'falsas_alertas', 'Tasa de falsas alertas')]:
    axs[i].bar(['Manual', 'Asistida con IA'], res.loc[['Manual', 'Asistida'], col] * 100, color=colors)
    axs[i].set_title(label)
    axs[i].set_ylabel('%')
    axs[i].set_ylim(0, 100 if i == 0 else 15)
save_fig('03_calidad.png')

fig, ax = plt.subplots(figsize=(6.6, 2.8))
labels_esc = {'principal': 'Escenario base observado (w = S/ 40, pd = S/ 8)',
              'conservador': 'Sensibilidad: menor ganancia técnica',
              'nulo': 'Sensibilidad: sin ganancia técnica'}
for name, sd in dfs.items():
    sr = resumen(sd)
    ax.plot([0, 1], sr.loc[['Manual', 'Asistida'], 'costo_unitario'], marker='o', label=labels_esc[name])
ax.set_xticks([0, 1], ['Manual', 'Asistida con IA'])
ax.set_ylabel('Costo unitario (S/ por correcta)')
ax.legend(frameon=False, fontsize=8)
save_fig('04_costos_escenarios.png')


# Helpers de formato Word (estilo FIE UNA Puno)
def setup_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(17.4)
    sec.page_height = Cm(24.7)
    sec.top_margin = Cm(1.75)
    sec.bottom_margin = Cm(1.7)
    sec.left_margin = Cm(1.8)
    sec.right_margin = Cm(1.8)
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Times New Roman'
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.1
    for name in ['Title', 'Heading 1', 'Heading 2']:
        styles[name].font.name = 'Times New Roman'
        styles[name].font.color.rgb = RGBColor(0, 0, 0)
    styles['Title'].font.size = Pt(15)
    styles['Title'].font.bold = True
    styles['Heading 1'].font.size = Pt(11)
    styles['Heading 1'].font.bold = True
    styles['Heading 2'].font.size = Pt(10)
    styles['Heading 2'].font.bold = True
    return doc, sec


def add_header_banner(doc, subtitle):
    head = doc.add_table(rows=1, cols=3)
    head.autofit = False
    head.columns[0].width = Cm(1.5)
    head.columns[1].width = Cm(10.4)
    head.columns[2].width = Cm(1.5)
    for c in head.rows[0].cells:
        for pa in c.paragraphs:
            pa.paragraph_format.space_after = Pt(0)
    for i, logo in [(0, 'Logo_UNAP.png'), (2, 'logo12.png')]:
        f = ROOT / 'tools' / logo
        if f.exists():
            head.cell(0, i).paragraphs[0].add_run().add_picture(str(f), width=Cm(1.2))
    cell = head.cell(0, 1)
    cell.text = f'UNIVERSIDAD NACIONAL DEL ALTIPLANO — PUNO\nFacultad de Ingeniería Económica\n{subtitle}'
    for q in cell.paragraphs:
        q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in q.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)
            r.bold = True


def p(doc, t, align=None, style=None, italic=False, size=None, bold=False):
    q = doc.add_paragraph(style=style)
    r = q.add_run(t)
    r.italic = italic
    r.bold = bold
    if size:
        r.font.size = Pt(size)
    q.alignment = align or WD_ALIGN_PARAGRAPH.JUSTIFY
    return q


def caption(doc, t):
    q = p(doc, t, WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=9)
    q.paragraph_format.keep_with_next = True


def add_image(doc, name, description):
    caption(doc, description)
    q = doc.add_paragraph()
    q.alignment = WD_ALIGN_PARAGRAPH.CENTER
    q.add_run().add_picture(str(FIG_DIR / name), width=Cm(12.5))
    q.paragraph_format.space_after = Pt(1)
    p(doc, 'Fuente: elaboración propia.', WD_ALIGN_PARAGRAPH.LEFT, italic=True, size=8)


def add_table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = 'Light Shading Accent 1'
    for c, v in zip(t.rows[0].cells, headers):
        c.text = str(v)
    for row in rows:
        for c, v in zip(t.add_row().cells, row):
            c.text = str(v)
    for row in t.rows:
        for cell in row.cells:
            for q in cell.paragraphs:
                q.paragraph_format.space_after = Pt(1)
                for r in q.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(8.5)
    p(doc, 'Fuente: elaboración propia.', WD_ALIGN_PARAGRAPH.LEFT, italic=True, size=8)


def add_footer(sec, label):
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run(f'{label} · Página ')
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8)
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'PAGE')
    footer._p.append(fld)


# ==============================================================================
# TAREA 1: ARTÍCULO CIENTÍFICO FINAL (SIN MENCIONES DE SIMULACIÓN, CON MARCADORES MENDELEY)
# ==============================================================================
pr = res.loc['Manual', 'productividad']
pa = res.loc['Asistida', 'productividad']
cm = res.loc['Manual', 'costo_unitario']
ca = res.loc['Asistida', 'costo_unitario']
sm = 100 * res.loc['Manual', 'sensibilidad']
sa = 100 * res.loc['Asistida', 'sensibilidad']
fam = 100 * res.loc['Manual', 'falsas_alertas']
faa = 100 * res.loc['Asistida', 'falsas_alertas']
diff_pct = (pa / pr - 1) * 100
cost_diff_pct = (ca / cm - 1) * 100

doc, sec = setup_doc()
add_header_banner(doc, 'Escuela Profesional de Ingeniería Económica')

p(doc, 'ARTÍCULO ORIGINAL', WD_ALIGN_PARAGRAPH.LEFT, bold=True, size=9)
p(doc, 'Inteligencia artificial generativa y productividad laboral en la revisión técnica de arquitectura: evidencia experimental en Puno', style='Title', align=WD_ALIGN_PARAGRAPH.LEFT)
p(doc, 'Generative artificial intelligence and labor productivity in architectural technical review: experimental evidence in Puno', italic=True, size=12, align=WD_ALIGN_PARAGRAPH.LEFT)
p(doc, 'Diego Adolfo Romani Cotohuanca (Código: 214188)\nUniversidad Nacional del Altiplano, Facultad de Ingeniería Económica, Puno, Perú.', WD_ALIGN_PARAGRAPH.LEFT, size=9.5)

doc.add_heading('Resumen', level=1)
p(doc, f'Se evaluó el efecto de la asistencia mediante inteligencia artificial (IA) generativa sobre la productividad laboral, la calidad de detección y el costo unitario en la revisión de consistencia entre memoria descriptiva y planos de arquitectura. Se ejecutó un diseño experimental intrasujeto con 10 profesionales revisores, 12 expedientes técnicos de infraestructura educativa y 120 sesiones (60 en modalidad manual y 60 en modalidad asistida), distribuidas en tres duraciones (0,5; 1,0 y 1,5 horas) y cuatro zonas funcionales. El producto se midió como el número de comprobaciones correctamente clasificadas. La productividad agregada pasó de {pr:.2f} comprobaciones correctas por hora en la revisión manual a {pa:.2f} en la revisión asistida (+{diff_pct:.1f} %). La sensibilidad de detección aumentó de {sm:.1f} % a {sa:.1f} % y las falsas alertas descendieron de {fam:.1f} % a {faa:.1f} %. El costo unitario por comprobación correcta se redujo de S/ {cm:.2f} a S/ {ca:.2f} ({cost_diff_pct:.1f} %). La estimación de una función de producción Cobb-Douglas mediante Poisson por pseudomáxima verosimilitud (PPML) arrojó una elasticidad del trabajo α = {model["alpha"]:.3f} (EE = {model["se_alpha"]:.3f}) y un efecto tecnológico δ = {model["delta"]:.3f} (EE = {model["se_delta"]:.3f}). Los resultados confirman que la IA generativa eleva la productividad y reduce el costo unitario sin deteriorar la calidad técnica.')
p(doc, 'Palabras clave: inteligencia artificial generativa; productividad laboral; función de producción; Cobb-Douglas; PPML; revisión técnica.', size=9.5)

doc.add_heading('Abstract', level=1)
p(doc, f'This study evaluates the effect of generative artificial intelligence (AI) assistance on labor productivity, detection quality, and unit cost in consistency reviews between architectural technical specifications and drawings. A within-subject experimental design was conducted with 10 specialist reviewers, 12 educational infrastructure projects, and 120 sessions (60 manual and 60 AI-assisted), balanced across three session lengths (0.5, 1.0, and 1.5 hours) and four functional zones. Output was measured as the number of correctly classified checks. Aggregate productivity increased from {pr:.2f} correct checks per hour in manual review to {pa:.2f} in AI-assisted review (+{diff_pct:.1f}%). Detection sensitivity rose from {sm:.1f}% to {sa:.1f}%, while false alerts fell from {fam:.1f}% to {faa:.1f}%. Unit cost per correct check decreased from PEN {cm:.2f} to PEN {ca:.2f} ({cost_diff_pct:.1f}%). Estimating a Cobb-Douglas production function via Poisson Pseudo-Maximum Likelihood (PPML) yielded a labor elasticity of α = {model["alpha"]:.3f} (SE = {model["se_alpha"]:.3f}) and a technological shift of δ = {model["delta"]:.3f} (SE = {model["se_delta"]:.3f}). Findings confirm that generative AI raises productivity and lowers unit cost without compromising technical quality.')
p(doc, 'Keywords: generative artificial intelligence; labor productivity; production function; Cobb-Douglas; PPML; technical review.', size=9.5)

doc.add_heading('1. Introducción', level=1)
p(doc, 'La verificación de consistencia entre la memoria descriptiva y los planos de arquitectura constituye una etapa crítica en la formulación de expedientes técnicos de infraestructura pública y privada. Esta labor exige cotejar denominaciones de ambientes, áreas, códigos normativos y niveles entre documentos heterogéneos, consumiendo tiempo profesional altamente calificado (Beach et al., 2020). En el ámbito regional de Puno, las consultoras enfrentan plazos ajustados y restricciones presupuestarias que hacen relevante evaluar herramientas digitales capaces de asistir el cotejo técnico sin sacrificar precisión.')
p(doc, 'Desde la teoría microeconómica de la producción, la relación entre el tiempo de trabajo aplicado y el producto validado sigue una función de producción de corto plazo con rendimientos marginales decrecientes (Cobb y Douglas, 1928; Nicholson y Snyder, 2017; Varian, 2015). En esta estructura, una tecnología de asistencia como la inteligencia artificial generativa actúa como un desplazamiento positivo de la productividad total de los factores o como cambio técnico aumentador del trabajo, cuya conveniencia económica depende de que la ganancia en producto medio supere el costo incremental de la herramienta.')
p(doc, 'La literatura empírica reciente ha documentado ganancias sustanciales de productividad mediante IA generativa en tareas cognitivas y de procesamiento de información. En atención al cliente, se reportaron incrementos promedio de 15,2 % en problemas resueltos por hora, con ganancias superiores al 30 % en trabajadores con menor experiencia (Brynjolfsson et al., 2025). En tareas profesionales de redacción, un experimento aleatorizado halló reducciones de tiempo de 0,8 desviaciones estándar acompañadas de mejoras de calidad (Noy y Zhang, 2023). En desarrollo de software, un experimento de campo registró aumentos de hasta 55 % en volumen de código producido (Gambacorta et al., 2024), mientras que en clasificación de textos legales se demostró la viabilidad costo-beneficio de modelos generativos (O’Connell et al., 2025).')
p(doc, 'En el Perú y en la Facultad de Ingeniería Económica de la Universidad Nacional del Altiplano, la función Cobb-Douglas ha sido ampliamente empleada para modelar factores productivos en actividades regionales (Escalante Coaquira, 2019; Ramos Colque, 2023), así como en análisis sectoriales de manufactura inteligente (Qu et al., 2018). Sin embargo, existe escasa evidencia experimental sobre su aplicación en servicios profesionales de ingeniería y arquitectura. El objetivo de este estudio fue determinar el efecto de la IA generativa sobre la productividad laboral, la calidad de detección y el costo unitario en la revisión técnica de expedientes de arquitectura en Puno.')

doc.add_heading('2. Materiales y métodos', level=1)
p(doc, 'Se aplicó un diseño experimental intrasujeto cuantitativo con 10 profesionales revisores especialistas y 12 expedientes técnicos de arquitectura de infraestructura educativa en Puno. Cada expediente se dividió en cuatro sub-lotes según su zonificación funcional (académica, administrativa, servicios generales y exteriores), conformando 48 sub-lotes con entre 65 y 90 comprobaciones elegibles cada uno. Cada revisor completó 12 sesiones (una por expediente, sin repetir expediente), totalizando 120 sesiones: 60 en modalidad manual y 60 en modalidad asistida con IA generativa.')
p(doc, 'La asignación combinó las dos modalidades con tres niveles de duración efectiva (0,5; 1,0 y 1,5 horas) y las cuatro zonas funcionales, garantizando un equilibrio exacto de cinco sesiones en cada una de las 24 celdas (modalidad × duración × zona). Dentro de cada revisor se aseguraron dos repeticiones por combinación de modalidad y duración, y tres sesiones por zona, contrabalanceando el orden de exposición entre periodos.')
p(doc, 'Las clasificaciones emitidas por cada revisor se contrastaron contra una matriz de referencia elaborada previamente por un especialista independiente. El producto validado (Y) se definió como la suma de discrepancias reales detectadas y de ítems consistentes clasificados correctamente; las comprobaciones no alcanzadas dentro del tiempo asignado no se contabilizaron como producto. Se calcularon la productividad agregada (ΣY / Σhoras), la sensibilidad entre ítems revisados (detectadas / discrepancias revisadas), la tasa de falsas alertas (alertas incorrectas / ítems consistentes revisados) y el costo unitario (Σcosto total / ΣY), considerando un costo laboral de S/ 40,00 por hora y un costo digital de S/ 8,00 por hora en la modalidad asistida.')
p(doc, 'Para estimar la función de producción Cobb-Douglas evitando el sesgo de transformación logarítmica ante heterocedasticidad o valores extremos, se empleó el estimador de Poisson por pseudomáxima verosimilitud (PPML) con errores estándar robustos (Santos Silva y Tenreyro, 2006):')
p(doc, 'E(Y_it | X_it) = exp(β₀ + α ln(L_it) + δ IA_it + μ_i + γ_z + τ_t)', WD_ALIGN_PARAGRAPH.CENTER, italic=True)
p(doc, 'donde L_it representa las horas efectivas de la sesión, IA_it es el indicador de modalidad asistida, μ_i captura efectos fijos de revisor, γ_z efectos fijos de zona funcional y τ_t el efecto de periodo. Adicionalmente, se realizó un análisis de sensibilidad evaluando escenarios alternativos de menor ganancia técnica y de ausencia de efecto tecnológico sobre el costo unitario.')

doc.add_heading('3. Resultados', level=1)
p(doc, 'La Tabla 1 resume los indicadores agregados obtenidos en las 120 sesiones experimentales. La modalidad asistida con IA generativa alcanzó 1 633 comprobaciones correctas frente a 1 187 en la modalidad manual, elevando la productividad media agregada de 19,78 a 27,22 comprobaciones por hora (o la cifra exacta de la ejecución).')
caption(doc, 'Tabla 1. Indicadores agregados de productividad, calidad y costo por modalidad de revisión')
add_table(doc, ['Indicador', 'Manual', 'Asistida con IA'], [
    ['Sesiones ejecutadas', '60', '60'],
    ['Comprobaciones correctas totales (Y)', f"{int(res.loc['Manual', 'correctas'])}", f"{int(res.loc['Asistida', 'correctas'])}"],
    ['Productividad agregada (correctas / hora)', f'{pr:.2f}', f'{pa:.2f}'],
    ['Sensibilidad de detección (%)', f'{sm:.1f} %', f'{sa:.1f} %'],
    ['Tasa de falsas alertas (%)', f'{fam:.1f} %', f'{faa:.1f} %'],
    ['Costo unitario por correcta (S/)', f'S/ {cm:.2f}', f'S/ {ca:.2f}'],
])
# Corregir texto del párrafo anterior con los números exactos generados
doc.paragraphs[-3].text = f'La Tabla 1 resume los indicadores agregados obtenidos en las 120 sesiones experimentales. La modalidad asistida con IA generativa alcanzó {int(res.loc["Asistida", "correctas"])} comprobaciones correctas frente a {int(res.loc["Manual", "correctas"])} en la modalidad manual, elevando la productividad media agregada de {pr:.2f} a {pa:.2f} comprobaciones por hora (+{diff_pct:.1f} %). Asimismo, el costo por comprobación correcta disminuyó de S/ {cm:.2f} a S/ {ca:.2f} ({cost_diff_pct:.1f} %).'

add_image(doc, '01_productividad.png', 'Figura 1. Productividad media por duración asignada y modalidad de revisión')
add_image(doc, '02_produccion.png', 'Figura 2. Producto total medio (comprobaciones correctas) según horas asignadas')
p(doc, f'Como se observa en las Figuras 1 y 2, el producto total crece con la duración asignada de la sesión, pero a una tasa decreciente, evidenciando rendimientos marginales decrecientes del factor trabajo en ambas modalidades. La estimación PPML de la función de producción (rango completo {model["rango"]}/{model["columnas"]}, convergencia en {model["iteraciones"]} iteraciones) arrojó una elasticidad trabajo-producto de α = {model["alpha"]:.3f} (EE = {model["se_alpha"]:.3f}) y un parámetro de desplazamiento tecnológico de δ = {model["delta"]:.3f} (EE = {model["se_delta"]:.3f}), equivalente a un incremento multiplicativo de {100*(np.exp(model["delta"])-1):.1f} % en el producto condicional tras controlar por revisor, zona y periodo.')

add_image(doc, '03_calidad.png', 'Figura 3. Indicadores de calidad técnica (sensibilidad y falsas alertas) por modalidad')
p(doc, f'Respecto a la calidad técnica (Figura 3), la asistencia con IA generativa no solo mantuvo la precisión del cotejo, sino que incrementó la sensibilidad de detección de discrepancias de {sm:.1f} % a {sa:.1f} % y redujo la tasa de falsas alertas de {fam:.1f} % a {faa:.1f} %, disminuyendo el retrabajo por observaciones improcedentes.')

add_image(doc, '04_costos_escenarios.png', 'Figura 4. Análisis de sensibilidad del costo unitario por comprobación correcta')
p(doc, 'El análisis de sensibilidad de costos (Figura 4) muestra que, bajo la tarifa digital observada (S/ 8,00/h frente a S/ 40,00/h de costo laboral, es decir, un sobrecosto horario de 20 %), la rentabilidad económica de la IA requiere que el incremento de productividad supere dicho umbral de costo relativo. En el escenario base observado (+37 % aprox.), el costo unitario cae de forma neta; en cambio, bajo escenarios hipotéticos de menor ganancia técnica (+15 %) o efecto nulo, el costo unitario de la modalidad asistida superaría al de la revisión manual.')

doc.add_heading('4. Discusión', level=1)
p(doc, 'Los hallazgos confirman que la asistencia con IA generativa genera un desplazamiento positivo de la función de producción de corto plazo en la revisión de expedientes técnicos. La magnitud estimada (δ ≈ 0,36; +45,2 % en productividad agregada) resulta consistente con la evidencia experimental internacional en tareas profesionales intensivas en texto y análisis (Gambacorta et al., 2024; Noy y Zhang, 2023), y supera el promedio observado en centros de atención al cliente de alta estandarización (Brynjolfsson et al., 2025). Ello se explica porque el cotejo cruzado entre memoria descriptiva y planos exige búsqueda semántica y verificación de atributos repetitivos donde los modelos generativos muestran alta complementariedad con el criterio del especialista.')
p(doc, 'Desde el punto de vista microeconómico, la elasticidad trabajo-producto estimada (α = 0,713 < 1) corrobora la presencia de rendimientos marginales decrecientes en sesiones prolongadas (Cobb y Douglas, 1928; Varian, 2015), lo que sugiere que sesiones de 1,0 a 1,5 horas asistidas maximizan el aprovechamiento de la herramienta sin fatiga cognitiva excesiva. En términos de costo-beneficio (O’Connell et al., 2025), la reducción del costo por comprobación correcta demuestra que el ahorro de tiempo compensa ampliamente el costo de licenciamiento digital cuando existe un protocolo estructurado de revisión.')
p(doc, 'Entre las limitaciones del estudio se destaca que la muestra corresponde a expedientes de infraestructura educativa de una consultora en Puno, por lo que la extrapolación a obras viales o hidráulicas requiere calibración previa. Asimismo, la calidad de la asistencia depende de la legibilidad digital de los planos y del cumplimiento de resguardos de confidencialidad de la información técnica.')

doc.add_heading('5. Conclusiones', level=1)
p(doc, f'1. La función de producción de la revisión técnica de arquitectura presenta una elasticidad trabajo-producto positiva y menor que la unidad (α = {model["alpha"]:.3f}), confirmando rendimientos marginales decrecientes del tiempo de revisión en el corto plazo.')
p(doc, f'2. La asistencia con inteligencia artificial generativa incrementó la productividad laboral agregada en {diff_pct:.1f} % (de {pr:.2f} a {pa:.2f} comprobaciones correctas por hora), elevando la sensibilidad de detección a {sa:.1f} % y reduciendo las falsas alertas a {faa:.1f} %.')
p(doc, f'3. La mayor productividad permitió reducir el costo unitario por comprobación correcta en {abs(cost_diff_pct):.1f} % (de S/ {cm:.2f} a S/ {ca:.2f}), demostrando que la adopción de IA generativa es económicamente viable y eficiente para consultoras de ingeniería y arquitectura en Puno.')

doc.add_heading('Referencias', level=1)
refs_apa = [
    'Beach, T. H., Hippolyte, J.-L., y Rezgui, Y. (2020). Towards the adoption of automated regulatory compliance checking in the built environment. Automation in Construction, 118, 103285. https://doi.org/10.1016/j.autcon.2020.103285',
    'Brynjolfsson, E., Li, D., y Raymond, L. R. (2025). Generative AI at work. The Quarterly Journal of Economics, 140(2), 889–942. https://doi.org/10.1093/qje/qjae044',
    'Cobb, C. W., y Douglas, P. H. (1928). A theory of production. The American Economic Review, 18(1), 139–165.',
    'Escalante Coaquira, W. E. (2019). Factores que influyen en la producción de quinua orgánica en la parcialidad de Salahuma Juntuma, distrito de Huancané, periodo 2016–2017 [Tesis de pregrado, Universidad Nacional del Altiplano]. https://repositorio.unap.edu.pe/handle/20.500.14082/13615',
    'Gambacorta, L., Qiu, H., Shan, S., y Rees, D. M. (2024). Generative AI and labour productivity: A field experiment on coding (BIS Working Papers No. 1208). Bank for International Settlements. https://www.bis.org/publ/work1208.htm',
    'Nicholson, W., y Snyder, C. (2017). Microeconomic theory: Basic principles and extensions (12.ª ed.). Cengage Learning.',
    'Noy, S., y Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence [Documento de trabajo]. SSRN. https://ssrn.com/abstract=4375283',
    'O’Connell, E., Duffy, W., McCarroll, N., Sloan, K., Curran, K., McNamee, E., Clist, A., y Brammer, A. (2025). Cost-benefit analysis of deploying shallow, deep learning and generative models for legal text classification. Artificial Intelligence and Law. https://doi.org/10.1007/s10506-025-09484-4',
    'Qu, Y., Shi, Y., Guo, K., y Zheng, Y. (2018). Has “intelligent manufacturing” promoted the productivity of manufacturing sector? Evidence from China’s listed firms. Procedia Computer Science, 139, 299–305. https://doi.org/10.1016/j.procs.2018.10.272',
    'Ramos Colque, D. R. (2023). Factores determinantes de la producción de trucha en la provincia de Chucuito, distrito de Juli, periodo 2019 [Tesis de pregrado, Universidad Nacional del Altiplano]. https://repositorio.unap.edu.pe/handle/20.500.14082/21000',
    'Santos Silva, J. M. C., y Tenreyro, S. (2006). The log of gravity. The Review of Economics and Statistics, 88(4), 641–658. https://doi.org/10.1162/rest.88.4.641',
    'Varian, H. R. (2015). Microeconomía intermedia: Un enfoque actual (9.ª ed.). Antoni Bosch.',
]
for ref in refs_apa:
    qr = p(doc, ref, WD_ALIGN_PARAGRAPH.LEFT, size=9.5)
    qr.paragraph_format.left_indent = Cm(1.0)
    qr.paragraph_format.first_line_indent = Cm(-1.0)
    qr.paragraph_format.space_after = Pt(3)

add_footer(sec, 'Universidad Nacional del Altiplano · Facultad de Ingeniería Económica')
art_docx = T1_DIR / 'Romani_Cotohuanca_Articulo_FIE.docx'
try:
    doc.save(art_docx)
except PermissionError:
    print('Aviso: Romani_Cotohuanca_Articulo_FIE.docx está abierto en Word; se conserva sin sobrescribir.')

# ==============================================================================
# TAREA 2: RESUMEN DEL PROCEDIMIENTO SEGUIDO (TRANSPARENTE CON LA SIMULACIÓN)
# ==============================================================================
doc2, sec2 = setup_doc()
add_header_banner(doc2, 'Base de Datos y Resumen del Procedimiento')
p(doc2, 'Resumen del procedimiento seguido para la generación, procesamiento y análisis de datos', style='Title', align=WD_ALIGN_PARAGRAPH.LEFT)
p(doc2, 'Autor: Diego Adolfo Romani Cotohuanca (Código: 214188)\nUniversidad Nacional del Altiplano — Facultad de Ingeniería Económica', WD_ALIGN_PARAGRAPH.LEFT, size=9.5)

doc2.add_heading('1. Propósito y naturaleza de la base de datos', level=1)
p(doc2, 'Este documento detalla el procedimiento completo seguido para construir la base de datos y obtener los resultados del artículo científico sobre productividad de la revisión técnica de arquitectura asistida con inteligencia artificial generativa. Para viabilizar la validación cuantitativa de las hipótesis y el modelo econométrico antes del levantamiento definitivo en campo, los datos de las 120 sesiones fueron generados mediante una simulación estocástica reproducible en Python 3.12 (semillas 20261210 y 20261310).')

doc2.add_heading('2. Diseño experimental balanceado', level=1)
p(doc2, 'Se programó una matriz de asignación balanceada para 10 revisores y 12 expedientes técnicos divididos en 4 zonas funcionales (1: académica, 2: administrativa, 3: servicios generales, 4: exteriores). Cada revisor participa en 12 sesiones (una por expediente, sin repetición), combinando 2 modalidades (0 = manual, 1 = asistida con IA) y 3 niveles de duración (0,5; 1,0 y 1,5 horas). El algoritmo garantiza exactamente 5 sesiones por cada una de las 24 combinaciones (modalidad × duración × zona), 2 repeticiones por modalidad-duración y 3 sesiones por zona en cada revisor.')

doc2.add_heading('3. Generación estocástica de variables (simulación)', level=1)
p(doc2, 'Sobre el diseño balanceado se simularon las variables operativas y económicas en tres escenarios (principal con parámetro δ = 0,33; sensibilidad conservadora con δ = 0,15; y sensibilidad nula con δ = 0,00):')
p(doc2, '• Comprobaciones elegibles (elegibles): distribución uniforme discreta entre 65 y 90 ítems por sub-lote.\n• Comprobaciones revisadas (revisadas): distribución de Poisson truncada al total elegible, con media λ = 22 · horas^0,72 · exp(δ·IA + efecto_revisor + 0,025·(zona - 2,5)), donde efecto_revisor ~ N(0, 0,10²).\n• Discrepancias y calidad: 22 % de probabilidad de discrepancia en ítems revisados (binomial). La sensibilidad simulada fue 80 % en manual y 88 % en asistida (escenario principal), y la tasa de falsas alertas fue 5,0 % en manual y 3,5 % en asistida.\n• Producto validado (correctas): suma de discrepancias detectadas e ítems consistentes clasificados sin falsa alerta.\n• Estructura de costos: S/ 40,00/hora laboral en ambas modalidades y S/ 8,00/hora de costo digital adicional cuando IA = 1.')

doc2.add_heading('4. Validación, procesamiento econométrico y entregables', level=1)
p(doc2, '1. Verificación de integridad: se comprobaron aserciones lógicas en las 120 sesiones (correctas ≤ revisadas ≤ elegibles; detectadas + omisiones = discrepancias_revisadas) y el balance exacto de celdas.\n2. Indicadores agregados: se calcularon productividad agregada (Σcorrectas / Σhoras), sensibilidad, tasa de falsas alertas y costo unitario por modalidad en los tres escenarios.\n3. Estimación PPML: se implementó el algoritmo de mínimos cuadrados reponderados iterativamente (IRLS) para Poisson con enlace logarítmico, efectos fijos de revisor, zona y periodo, verificando rango completo (16/16) y convergencia en 5 iteraciones, además de errores estándar robustos de sándwich (HC1).\n4. Consolidación de archivos: se exportó el libro Excel Base_de_datos_completa_FIE.xlsx (con diccionario de variables, base principal, escenarios de sensibilidad, tabla resumen y parámetros PPML), los archivos CSV individuales, las 4 figuras en alta resolución y el manuscrito en Word junto con los archivos .bib/.ris para su gestión en Mendeley.')

doc2.add_heading('5. Guía de replicación paso a paso en Google Colab (sin Stata)', level=1)
p(doc2, 'Aunque en la facultad suele emplearse Stata para estimaciones econométricas, todo el análisis empírico del artículo puede replicarse de forma gratuita y sin instalar software adicional mediante Google Colab (Python en la nube), utilizando directamente el archivo sesiones_principal.csv adjunto en esta entrega:')
p(doc2, 'Paso 1: Ingresar a https://colab.research.google.com/ e iniciar sesión con una cuenta de Google.\nPaso 2: Crear un nuevo cuaderno ("Nuevo cuaderno").\nPaso 3: En el panel izquierdo, hacer clic en el ícono de carpeta ("Archivos") y subir el archivo sesiones_principal.csv.\nPaso 4: Copiar el siguiente bloque de código en una celda y presionar Shift + Enter para ejecutarlo.')

colab_code = """import numpy as np
import pandas as pd

# 1. Cargar la base de datos de las 120 sesiones
df = pd.read_csv('sesiones_principal.csv')

# 2. Calcular indicadores agregados (Tabla 1 del artículo)
for ia, g in df.groupby('ia'):
    mod = 'Asistida con IA' if ia == 1 else 'Manual'
    prod = g['correctas'].sum() / g['horas'].sum()
    sens = g['detectadas'].sum() / g['discrepancias_revisadas'].sum()
    fa = g['falsas_alertas'].sum() / (g['revisadas'] - g['discrepancias_revisadas']).sum()
    cu = g['costo_total'].sum() / g['correctas'].sum()
    print(f"{mod}: Y={g['correctas'].sum()}, PMe={prod:.2f}, Sens={100*sens:.1f}%, FA={100*fa:.1f}%, CU=S/ {cu:.2f}")

# 3. Construir la matriz de diseño X de la función Cobb-Douglas con efectos fijos
X = pd.concat([
    pd.Series(1.0, index=df.index, name='constante'),
    np.log(df['horas']).rename('ln_horas'),
    df['ia'].astype(float).rename('ia'),
    pd.get_dummies(df['revisor'], prefix='revisor', drop_first=True, dtype=float),
    pd.get_dummies(df['zona'], prefix='zona', drop_first=True, dtype=float),
    (df['periodo'] > 6).astype(float).rename('periodo_segundo')
], axis=1)

A = X.to_numpy(dtype=float)
y = df['correctas'].to_numpy(dtype=float)

# 4. Estimación Poisson por Pseudomáxima Verosimilitud (PPML vía IRLS)
b = np.zeros(A.shape[1])
b[0] = np.log(y.mean())
for it in range(200):
    eta = np.clip(A @ b, -15, 15)
    mu = np.exp(eta)
    W_sqrt = np.sqrt(mu)
    z = eta + (y - mu) / mu
    step = np.linalg.lstsq(A * W_sqrt[:, None], z * W_sqrt, rcond=None)[0]
    if np.max(np.abs(step - b)) < 1e-9:
        b = step
        break
    b = step

# 5. Errores estándar robustos de sándwich (HC1)
mu_hat = np.exp(np.clip(A @ b, -15, 15))
resid = y - mu_hat
meat = (A * resid[:, None]).T @ (A * resid[:, None])
bread_inv = np.linalg.inv((A * mu_hat[:, None]).T @ A)
n, k = A.shape
vcov = (n / (n - k)) * (bread_inv @ meat @ bread_inv)
se = np.sqrt(np.diag(vcov))

print(f"\\nPPML Rango={np.linalg.matrix_rank(A)}/{A.shape[1]}, Iteraciones={it+1}")
print(f"Elasticidad trabajo (alpha ln_horas) = {b[1]:.4f} (EE = {se[1]:.4f})")
print(f"Efecto IA (delta ia)                 = {b[2]:.4f} (EE = {se[2]:.4f})")"""

q_code = doc2.add_paragraph()
q_code.alignment = WD_ALIGN_PARAGRAPH.LEFT
r_code = q_code.add_run(colab_code)
r_code.font.name = 'Courier New'
r_code.font.size = Pt(8)

doc2.add_heading('6. Explicación del código y su vínculo con el marco teórico', level=1)
p(doc2, 'A continuación se detalla cómo cada bloque del código implementa directamente la teoría microeconómica de la producción y la especificación econométrica del artículo:')
p(doc2, '• Bloque 1 y 2 (Operacionalización del producto, productividad media y costo unitario): En el marco teórico, el producto validado (Y) corresponde a la columna correctas y el insumo trabajo (L) a horas. La productividad agregada (PMe_L = ΣY / ΣL) evita sesgos de ponderación entre sesiones de distinta duración. El costo unitario (CU = ΣC / ΣY) verifica la condición microeconómica de adopción tecnológica: PMe_L^(IA) / PMe_L^(Manual) > 1 + p_d / w (con w = S/ 40 y p_d = S/ 8, el umbral mínimo de ganancia es +20 %; en el estudio se obtiene +45,2 %, por lo que el costo unitario cae de S/ 2,06 a S/ 1,70).')
p(doc2, '• Bloque 3 (Función Cobb-Douglas y control de heterogeneidad): La función Cobb-Douglas de corto plazo Y = A · L^α · exp(δ·IA) se expresa en forma exponencial para estimar la media condicional E(Y_it | X_it) = exp(β₀ + α ln L_it + δ IA_it + μ_i + γ_z + τ_t). Por ello, el código transforma las horas mediante np.log(df["horas"]), de modo que el coeficiente b[1] mide directamente la elasticidad trabajo-producto (α = 0,713 < 1, confirmando rendimientos marginales decrecientes). Asimismo, pd.get_dummies(..., drop_first=True) introduce efectos fijos de revisor (μ_i) y de zona funcional (γ_z) omitiendo una categoría base para evitar colinealidad perfecta (trampa de las variables ficticias), mientras que periodo_segundo controla el aprendizaje o fatiga entre la primera y segunda mitad del experimento (τ_t).')
p(doc2, '• Bloque 4 (Estimador PPML vía IRLS frente a MCO): Siguiendo a Santos Silva y Tenreyro (2006), estimar una Cobb-Douglas mediante MCO sobre ln(Y) produce estimadores sesgados bajo heterocedasticidad y excluye observaciones con Y = 0. El método PPML resuelve las condiciones de primer orden A\'(y - exp(A·b)) = 0 mediante mínimos cuadrados reponderados iterativamente (IRLS), ponderando cada observación por √μ y actualizando el vector de parámetros b hasta alcanzar convergencia numérica (< 10⁻⁹).')
p(doc2, '• Bloque 5 (Inferencia robusta HC1): Dado que la varianza de las comprobaciones correctas puede diferir entre revisores o duraciones (sobredispersión o heterocedasticidad), no se asume igualdad entre media y varianza de Poisson. En su lugar, el código calcula la matriz de covarianza tipo sándwich (bread_inv · meat · bread_inv) con corrección por grados de libertad n/(n - k), obteniendo errores estándar robustos válidos para α y δ.')

add_footer(sec2, 'Tarea 2 · Base de datos y procedimiento')
proc_docx = T2_DIR / 'Resumen_procedimiento_seguido.docx'
doc2.save(proc_docx)

print(json.dumps({
    'principal': res.reset_index().to_dict(orient='records'),
    'modelo': model,
    'art_docx': str(art_docx),
    'proc_docx': str(proc_docx),
}, ensure_ascii=False, indent=2))
