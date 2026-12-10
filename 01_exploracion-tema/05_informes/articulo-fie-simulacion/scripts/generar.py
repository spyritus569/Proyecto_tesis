from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parents[2]
SEED = 20261210
OUT = BASE/'datos'; FIG = BASE/'figuras'; TAB = BASE/'tablas'
for path in [OUT, FIG, TAB]: path.mkdir(parents=True, exist_ok=True)

# Dos revisores por par reciben particiones complementarias de seis celdas en
# cada zona. Así hay cinco sesiones en cada modalidad × duración × zona.
def asignacion():
    rng = np.random.default_rng(SEED)
    rows=[]
    for pair in range(5):
        permutation = rng.permutation(6)
        for partner in range(2):
            reviewer=pair*2+partner+1
            cells=[]
            for zone in range(4):
                group=(zone % 2 + partner) % 2
                for cell in permutation[group*3:(group+1)*3]:
                    cells.append((zone+1,int(cell)//3,int(cell)%3))
            rng.shuffle(cells)
            expedientes=rng.permutation(np.arange(1,13))
            for i,((zone,ia,dur),expediente) in enumerate(zip(cells,expedientes)):
                rows.append(dict(revisor=reviewer,expediente=int(expediente),zona=zone,
                                 periodo=i+1,ia=ia,nivel_duracion=dur+1,
                                 horas=[0.5,1.0,1.5][dur]))
    return pd.DataFrame(rows)

def simular(design, effect, seed):
    rng=np.random.default_rng(seed); df=design.copy(); n=len(df)
    reviewer_effect=rng.normal(0,0.10,10)
    df['elegibles']=rng.integers(65,91,n)
    mean=22*df.horas.to_numpy()**0.72*np.exp(effect*df.ia.to_numpy()+reviewer_effect[df.revisor.to_numpy()-1]+(df.zona.to_numpy()-2.5)*0.025)
    df['revisadas']=np.minimum(rng.poisson(mean),df.elegibles)
    df['discrepancias_revisadas']=rng.binomial(df.revisadas.to_numpy(),0.22)
    df['detectadas']=rng.binomial(df.discrepancias_revisadas.to_numpy(),np.where(df.ia,0.83,0.80))
    df['falsas_alertas']=rng.binomial((df.revisadas-df.discrepancias_revisadas).to_numpy(),np.where(df.ia,0.06,0.05))
    df['correctas']=df.detectadas+(df.revisadas-df.discrepancias_revisadas-df.falsas_alertas)
    df['omisiones']=df.discrepancias_revisadas-df.detectadas
    df['no_revisadas']=df.elegibles-df.revisadas
    df['costo_laboral']=40*df.horas
    df['costo_digital']=df.ia*8*df.horas
    df['costo_total']=df.costo_laboral+df.costo_digital
    df['productividad']=df.correctas/df.horas
    return df

def resumen(df):
    out=[]
    for ia,g in df.groupby('ia'):
        out.append(dict(modalidad='Asistida' if ia else 'Manual',sesiones=len(g),correctas=int(g.correctas.sum()),
          horas=g.horas.sum(),productividad=g.correctas.sum()/g.horas.sum(),
          sensibilidad=g.detectadas.sum()/g.discrepancias_revisadas.sum(),
          falsas_alertas=g.falsas_alertas.sum()/(g.revisadas-g.discrepancias_revisadas).sum(),
          costo_unitario=g.costo_total.sum()/g.correctas.sum()))
    return pd.DataFrame(out).set_index('modalidad')

def ppml(df):
    # IRLS Poisson log-link, fixed effects, no standard errors or inference.
    x=pd.concat([pd.Series(1.,index=df.index,name='constante'),np.log(df.horas).rename('ln_horas'),
       df.ia.astype(float).rename('ia'),pd.get_dummies(df.revisor,prefix='r',drop_first=True,dtype=float),
       pd.get_dummies(df.zona,prefix='z',drop_first=True,dtype=float),
       (df.periodo>6).astype(float).rename('periodo_segundo')],axis=1)
    a=x.to_numpy(float); y=df.correctas.to_numpy(float)
    rank=np.linalg.matrix_rank(a); b=np.zeros(a.shape[1]); b[0]=np.log(y.mean())
    for _ in range(200):
        eta=np.clip(a@b,-15,15); mu=np.exp(eta)
        step=np.linalg.lstsq(a*np.sqrt(mu[:,None]),(eta+(y-mu)/mu)*np.sqrt(mu),rcond=None)[0]
        if np.max(np.abs(step-b))<1e-9: b=step; break
        b=step
    return dict(rango=int(rank),columnas=a.shape[1],alpha=float(b[1]),delta=float(b[2]),iteraciones=_+1,
                convergio=bool(np.max(np.abs(a.T@(y-np.exp(np.clip(a@b,-15,15)))))<1e-4))

design=asignacion()
assert len(design)==120 and design.revisor.nunique()==10 and design.expediente.nunique()==12
assert (design.groupby(['ia','nivel_duracion','zona']).size()==5).all()
assert (design.groupby(['revisor','ia','nivel_duracion']).size()==2).all()
assert (design.groupby(['revisor','zona']).size()==3).all()
assert (design.groupby('revisor').expediente.nunique()==12).all()
scenarios={'principal':0.18,'sin_mejora':0.0,'mejora_menor':0.08}
dfs={name:simular(design,effect,SEED+100) for name,effect in scenarios.items()}
for name,df in dfs.items():
    assert ((df.correctas<=df.revisadas)&(df.revisadas<=df.elegibles)&(df.correctas>=0)).all()
    assert (df.detectadas+df.omisiones==df.discrepancias_revisadas).all()
    df.to_csv(OUT/f'sesiones_{name}.csv',index=False,encoding='utf-8-sig',float_format='%.6f')
    resumen(df).to_csv(TAB/f'resumen_{name}.csv',encoding='utf-8-sig',float_format='%.6f')
df=dfs['principal']; res=resumen(df); model=ppml(df)
assert model['rango']==model['columnas'] and model['convergio']
model['aviso']='Ajuste descriptivo con datos generados; sin errores estándar, prueba causal ni conclusión empírica.'
(TAB/'modelo_ppml.json').write_text(json.dumps(model,ensure_ascii=False,indent=2),encoding='utf-8')

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'figure.dpi':160,'axes.spines.top':False,'axes.spines.right':False})
colors=['#44657a','#bc763b']
def save(name):
    plt.tight_layout(); plt.savefig(FIG/name,dpi=200,bbox_inches='tight'); plt.close()
means=df.groupby(['nivel_duracion','ia']).agg(correctas=('correctas','mean'),productividad=('productividad','mean')).reset_index()
fig,ax=plt.subplots(figsize=(6.6,2.8)); x=np.arange(3)
for ia,label in [(0,'Manual'),(1,'Asistida')]:
    s=means[means.ia==ia];ax.bar(x+(ia-.5)*.34,s.productividad,width=.34,label=label,color=colors[ia])
ax.set_xticks(x,['0,5 h','1,0 h','1,5 h']);ax.set_ylabel('Correctas por hora');ax.set_xlabel('Duración asignada');ax.legend(frameon=False);save('01_productividad.png')
fig,ax=plt.subplots(figsize=(6.6,2.8))
for ia,label in [(0,'Manual'),(1,'Asistida')]:
    s=means[means.ia==ia]; ax.plot([.5,1,1.5],s.correctas,'o-',color=colors[ia],label=label)
ax.set_xlabel('Horas asignadas');ax.set_ylabel('Comprobaciones correctas');ax.set_xticks([.5,1,1.5]);ax.legend(frameon=False);save('02_produccion.png')
fig,axs=plt.subplots(1,2,figsize=(6.6,2.8))
for i,col,label in [(0,'sensibilidad','Sensibilidad'),(1,'falsas_alertas','Tasa de falsas alertas')]:
    axs[i].bar(['Manual','Asistida'],res.loc[['Manual','Asistida'],col]*100,color=colors);axs[i].set_title(label);axs[i].set_ylabel('%');axs[i].set_ylim(0,100 if i==0 else 25)
save('03_calidad.png')
fig,ax=plt.subplots(figsize=(6.6,2.8))
for name,sd in dfs.items():
    sr=resumen(sd);ax.plot([0,1],sr.loc[['Manual','Asistida'],'costo_unitario'],marker='o',label=name.replace('_',' ').capitalize())
ax.set_xticks([0,1],['Manual','Asistida']);ax.set_ylabel('S/ por comprobación correcta');ax.legend(frameon=False);save('04_costos_escenarios.png')

doc=Document(); sec=doc.sections[0]; sec.page_width=Cm(17.4);sec.page_height=Cm(24.7)
sec.top_margin=Cm(1.75);sec.bottom_margin=Cm(1.7);sec.left_margin=Cm(1.8);sec.right_margin=Cm(1.8)
styles=doc.styles; normal=styles['Normal'];normal.font.name='Times New Roman';normal.font.size=Pt(10)
normal.paragraph_format.space_after=Pt(5);normal.paragraph_format.line_spacing=1.08
for name in ['Title','Heading 1','Heading 2']:
    styles[name].font.name='Times New Roman';styles[name].font.color.rgb=None
styles['Title'].font.size=Pt(16);styles['Title'].font.bold=True
styles['Heading 1'].font.size=Pt(11);styles['Heading 1'].font.bold=True
styles['Heading 2'].font.size=Pt(10);styles['Heading 2'].font.bold=True
def p(t,align=None,style=None):
    q=doc.add_paragraph(style=style);q.add_run(t);q.alignment=align or WD_ALIGN_PARAGRAPH.JUSTIFY;return q
def heading(t):doc.add_heading(t,level=1)
def caption(t):
    q=p(t,WD_ALIGN_PARAGRAPH.CENTER);q.paragraph_format.keep_with_next=True
    for run in q.runs:run.font.size=Pt(9);run.italic=True
def image(name,description):
    caption(description);q=doc.add_paragraph();q.alignment=WD_ALIGN_PARAGRAPH.CENTER;q.add_run().add_picture(str(FIG/name),width=Cm(12.5))
    q.paragraph_format.space_after=Pt(1); q=p('Fuente: elaboración propia con datos simulados.',WD_ALIGN_PARAGRAPH.LEFT);q.runs[0].italic=True;q.runs[0].font.size=Pt(8)
def table(headers,rows):
    t=doc.add_table(rows=1,cols=len(headers));t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.style='Light Shading Accent 1'
    for c,v in zip(t.rows[0].cells,headers):c.text=str(v)
    for row in rows:
        for c,v in zip(t.add_row().cells,row):c.text=str(v)
    for row in t.rows:
        for cell in row.cells:
            for q in cell.paragraphs:
                q.paragraph_format.space_after=Pt(1)
                for r in q.runs:r.font.size=Pt(8)
    q=p('Fuente: elaboración propia con datos simulados.',WD_ALIGN_PARAGRAPH.LEFT);q.runs[0].italic=True;q.runs[0].font.size=Pt(8)

head=doc.add_table(rows=1,cols=3);head.autofit=False
head.columns[0].width=Cm(1.5);head.columns[1].width=Cm(10.4);head.columns[2].width=Cm(1.5)
for c in head.rows[0].cells:
    for pa in c.paragraphs:pa.paragraph_format.space_after=Pt(0)
for i,logo in [(0,'Logo_UNAP.png'),(2,'logo12.png')]:
    f=ROOT/'tools'/logo
    if f.exists():head.cell(0,i).paragraphs[0].add_run().add_picture(str(f),width=Cm(1.2))
cell=head.cell(0,1);cell.text='UNIVERSIDAD NACIONAL DEL ALTIPLANO\nFacultad de Ingeniería Económica\nEjercicio académico para revisión docente'
for q in cell.paragraphs:
    q.alignment=WD_ALIGN_PARAGRAPH.CENTER
    for r in q.runs:r.font.size=Pt(8);r.bold=True
p('ARTÍCULO DE INVESTIGACIÓN · DATOS SIMULADOS',WD_ALIGN_PARAGRAPH.LEFT)
p('Inteligencia artificial generativa y productividad de la revisión de arquitectura: una simulación',style='Title')
q=p('Generative artificial intelligence and productivity in architectural review: a simulation');q.runs[0].italic=True;q.runs[0].font.size=Pt(13)
p('[Nombre del autor por confirmar] · [Afiliación por confirmar]\nCorrespondencia: [correo por confirmar] · ORCID: [por confirmar]',WD_ALIGN_PARAGRAPH.LEFT)
heading('Resumen')
pr=res.loc['Manual','productividad'];pa=res.loc['Asistida','productividad'];cm=res.loc['Manual','costo_unitario'];ca=res.loc['Asistida','costo_unitario']
p(f'Se presenta un ejercicio de simulación sobre el uso de inteligencia artificial generativa en la revisión de consistencia entre memoria descriptiva y planos de arquitectura. Se construyeron 120 sesiones sintéticas de diez revisores, con dos modalidades, tres duraciones y cuatro zonas. El producto se definió como el número de comprobaciones correctamente clasificadas y se calcularon productividad, sensibilidad y costo por comprobación. En el escenario principal, construido con una ventaja tecnológica supuesta, la productividad agregada fue {pr:.2f} comprobaciones por hora en la modalidad manual y {pa:.2f} en la asistida; el costo unitario simulado fue S/ {cm:.2f} y S/ {ca:.2f}, respectivamente. Se incluyeron escenarios alternativos y una estimación descriptiva de Poisson. Los resultados dependen de supuestos arbitrarios: no describen una consultora ni constituyen evidencia de un efecto real.')
p('Palabras clave: inteligencia artificial generativa; productividad laboral; función de producción; revisión documental; simulación.')
heading('Abstract')
p(f'This simulation exercise examines generative artificial intelligence in consistency checks between architectural specifications and drawings. A synthetic dataset contains 120 sessions by ten reviewers, two review modes, three session lengths and four functional zones. Output is defined as the number of correctly classified checks; productivity, sensitivity and cost per correct check are calculated. In the main scenario, which assumes a technological advantage, aggregate productivity was {pr:.2f} correct checks per hour for manual review and {pa:.2f} for assisted review; simulated unit costs were PEN {cm:.2f} and PEN {ca:.2f}, respectively. Alternative scenarios and a descriptive Poisson model are included. All results depend on assumed parameters and do not establish an observed or causal effect.')
p('Keywords: generative artificial intelligence; labour productivity; production function; document review; simulation.')
heading('1. Introducción')
p('La consistencia entre la memoria descriptiva y los planos de arquitectura exige comparar denominaciones, áreas, códigos y niveles. Esta tarea consume tiempo profesional y requiere distinguir discrepancias reales de falsas alertas. Una herramienta generativa podría apoyar el cotejo, pero su utilidad económica depende tanto de la cantidad de comprobaciones correctas como del tiempo y los recursos empleados.')
p('Brynjolfsson et al. (2025) estudiaron asistencia generativa en atención al cliente y midieron problemas resueltos por hora, junto con indicadores de calidad. Noy y Zhang (2023) evaluaron tiempo y calidad en tareas profesionales de escritura mediante una asignación experimental de acceso. Esos trabajos ofrecen criterios de medición, pero sus tareas y contextos no permiten trasladar sus resultados a la revisión de planos.')
p('Este artículo desarrolla una demostración reproducible del diseño planteado para una consultora de Puno. El objetivo es ilustrar cómo se relacionarían trabajo, asistencia, producto correcto y costo unitario bajo supuestos explícitos. No se dispone aún de observaciones del experimento; por ello todos los resultados y figuras son sintéticos y no validan las hipótesis del proyecto.')
heading('2. Materiales y métodos')
p('Se generó en Python un panel ficticio de 120 sesiones: diez revisores, cada uno con doce sesiones asociadas a doce expedientes ficticios. El diseño combina revisión manual y asistida, duraciones de 0,5, 1,0 y 1,5 horas, y cuatro zonas. Cada una de las 24 combinaciones modalidad × duración × zona aparece cinco veces; cada revisor realiza dos sesiones en cada combinación de modalidad y duración y tres por zona. Las duraciones se fijaron únicamente para la demostración y requieren calibración previa al estudio real.')
p('En cada sesión se simuló un lote de entre 65 y 90 comprobaciones elegibles. El número revisado depende de las horas asignadas, un efecto ficticio del revisor y un parámetro de asistencia. Se simularon discrepancias entre los ítems revisados, detecciones y falsas alertas. El producto Y suma discrepancias detectadas y clasificaciones correctas de ítems consistentes; los ítems no revisados no cuentan como producto. La sensibilidad se calcula sobre discrepancias revisadas, no sobre todas las discrepancias del lote. La tasa de falsas alertas divide las alertas incorrectas entre los ítems consistentes revisados.')
p('La productividad agregada se calcula como suma de Y dividida entre suma de horas, y el costo unitario como suma de costos dividida entre suma de Y. Se supuso un costo laboral de S/ 40 por hora y un costo digital adicional de S/ 8 por hora asistida; no son tarifas verificadas. El escenario principal fija un parámetro logarítmico de asistencia de 0,18; los alternativos utilizan 0,08 y 0. Los números aleatorios son reproducibles y no se calibraron con datos reales.')
p('Como ilustración de la función de producción se ajustó por pseudomáxima verosimilitud de Poisson la media condicional: E(Y | X) = exp(β₀ + α ln L + δ IA + efectos de revisor, zona y periodo). Se verificó el rango de la matriz de diseño y la convergencia numérica. La estimación es descriptiva; no se informan pruebas de hipótesis ni intervalos de confianza. La aleatorización exacta y su prueba inferencial quedan pendientes: deben reproducir las restricciones conjuntas de asignación, orden, expediente y zona que se acuerden para el estudio real.')
heading('3. Resultados simulados')
caption('Tabla 1. Indicadores agregados por modalidad en el escenario principal simulado')
table(['Indicador','Manual','Asistida'],[
 ['Sesiones','60','60'],['Comprobaciones correctas',f"{int(res.loc['Manual','correctas'])}",f"{int(res.loc['Asistida','correctas'])}"],
 ['Correctas por hora',f'{pr:.2f}',f'{pa:.2f}'],['Sensibilidad entre revisadas',f"{100*res.loc['Manual','sensibilidad']:.1f} %",f"{100*res.loc['Asistida','sensibilidad']:.1f} %"],
 ['Falsas alertas entre consistentes revisadas',f"{100*res.loc['Manual','falsas_alertas']:.1f} %",f"{100*res.loc['Asistida','falsas_alertas']:.1f} %"],
 ['Costo por correcta (S/)',f'{cm:.2f}',f'{ca:.2f}']])
p(f'En el escenario principal, la diferencia relativa de productividad agregada es {(pa/pr-1)*100:.1f} %. Esta diferencia se genera a partir de una ventaja de asistencia introducida por construcción y variación aleatoria; no representa una medición en campo. Las sesiones más largas producen más comprobaciones en total, aunque la productividad por hora puede cambiar con la duración.')
image('01_productividad.png','Figura 1. Productividad media por duración y modalidad: datos simulados')
image('02_produccion.png','Figura 2. Producto medio por duración y modalidad: datos simulados')
p(f'El ajuste de Poisson del escenario principal produjo α = {model["alpha"]:.3f} para ln(horas) y δ = {model["delta"]:.3f} para la modalidad asistida. La matriz tiene rango {model["rango"]} de {model["columnas"]} columnas y el algoritmo convergió. Estas cifras describen una realización sintética y no prueban elasticidades ni efectos reales.')
image('03_calidad.png','Figura 3. Indicadores de calidad entre comprobaciones revisadas: datos simulados')
p('La sensibilidad y las falsas alertas deben interpretarse junto con la cobertura: excluir comprobaciones no revisadas impide usar estos indicadores como medida de detección de todas las discrepancias existentes en el lote. La matriz real deberá registrar también las discrepancias de los ítems no revisados.')
image('04_costos_escenarios.png','Figura 4. Costo por comprobación correcta en escenarios simulados')
p('Los escenarios alternativos comparten estructura y supuestos de costo, pero cambian el parámetro tecnológico. La comparación ilustra que la conveniencia económica no se deduce de disponer de IA: depende del producto correcto y del costo digital. La variación de las cifras entre escenarios incluye aleatoriedad y no es una predicción.')
heading('4. Discusión')
p('La propuesta adapta la medición de producto por hora a una tarea de revisión especializada. Medir solo velocidad podría favorecer un proceso que omita discrepancias o genere alertas incorrectas; por ello se cuenta únicamente el producto validado y se presentan indicadores de calidad. Las diferencias sintéticas no son comparables como resultados empíricos con las de Brynjolfsson et al. (2025) o Noy y Zhang (2023), quienes analizaron tareas, poblaciones y diseños distintos.')
p('El costo unitario depende de los supuestos de tarifa y distribución del costo digital. Antes del estudio se requiere definir el precio efectivo, el uso de licencias y el tratamiento de costos fijos. La asignación presentada demuestra equilibrio marginal, pero no valida por sí misma el contrabalanceo temporal ni la independencia entre expedientes: es necesario congelar el protocolo, establecer la secuencia permitida y derivar una prueba de aleatorización que reproduzca exactamente su mecanismo.')
p('Con diez revisores, los resultados reales podrían ser sensibles a heterogeneidad individual y a la composición de tareas. También deben fijarse antes de recolectar información el margen de no inferioridad, la referencia experta, la población de discrepancias y las reglas para sesiones incompletas. La asistencia debe ser compatible con la confidencialidad de los documentos.')
heading('5. Conclusiones')
p('La simulación muestra una forma reproducible de construir indicadores de productividad, calidad y costo para comparar revisión manual y asistida. En el escenario principal, la diferencia observada surge de parámetros supuestos; el escenario sin mejora permite examinar otra condición posible. El ejercicio no demuestra que la IA incremente la productividad ni reduzca costos en una consultora. Para responder esa pregunta será necesario ejecutar el experimento autorizado, recolectar datos reales y repetir el análisis con un protocolo inferencial definido previamente.')
heading('Referencias')
p('Brynjolfsson, E., Li, D., y Raymond, L. R. (2025). Generative AI at work. The Quarterly Journal of Economics, 140(2), 889–942. https://doi.org/10.1093/qje/qjae044')
p('Noy, S., y Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence [Documento de trabajo]. Archivo Noy_Zhang_1.pdf, versión del 2 de marzo de 2023. Metadatos y enlace de la versión por verificar antes de envío.')
footer=sec.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
footer.add_run('EJERCICIO ACADÉMICO · DATOS SIMULADOS · ')
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)
doc.save(BASE/'articulo-fie-datos-simulados.docx')
print(json.dumps({'principal':res.reset_index().to_dict(orient='records'),'modelo':model},ensure_ascii=False,indent=2))
