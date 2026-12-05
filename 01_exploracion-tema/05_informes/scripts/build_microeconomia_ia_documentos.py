from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(r"E:\New folder\2026 dhyrium\dhyrium_research")
OUT = ROOT / "05_entregables"
ARTICLE = OUT / "2026-10-12-articulo-protocolo-ia-productividad-documental.docx"
PROJECT = OUT / "2026-10-12-proyecto-tesis-fie-ia-productividad-documental.docx"

TITLE_PROJECT = (
    "Efecto del uso asistido de inteligencia artificial generativa en la productividad laboral "
    "de la revisión documental de expedientes técnicos de una consultora de Puno, 2026"
)
TITLE_ARTICLE = (
    "Efecto de la inteligencia artificial generativa en la productividad laboral "
    "de la revisión documental de expedientes técnicos"
)

REFERENCES = [
    "Beach, T. H., Hippolyte, J.-L., y Rezgui, Y. (2020). Towards the adoption of automated regulatory compliance checking in the built environment. Automation in Construction, 119, 103285. https://doi.org/10.1016/j.autcon.2020.103285",
    "Brynjolfsson, E., Li, D., y Raymond, L. R. (2025). Generative AI at work. The Quarterly Journal of Economics, 140(2), 889-942. https://doi.org/10.1093/qje/qjae044",
    "Cui, Z., Li, J., y Wang, Y. (2026). The effects of generative AI on high-skilled work. Management Science. https://doi.org/10.1287/mnsc.2025.00535",
    "Dillon, E. W., Jaffe, S., Immorlica, N., y Stanton, C. (2025). Shifting work patterns with generative AI. American Economic Review: Insights. https://doi.org/10.1257/aeri.20250275",
    "Gambacorta, L., Qiu, H., Shan, C., y Rees, S. (2026). Generative AI and labour productivity: A quasi experiment on coding. Journal of Financial Stability, 74, 101543. https://doi.org/10.1016/j.jfs.2026.101543",
    "Koch, M., Manuylov, I., y Smolka, M. (2023). Artificial intelligence and firm-level productivity. Journal of Economic Behavior and Organization, 211, 208-231. https://doi.org/10.1016/j.jebo.2023.05.008",
    "Li, B., Hou, B., Yu, W., Lu, X., y Yang, C. (2018). Has intelligent manufacturing promoted the productivity of manufacturing sector? Procedia Computer Science, 139, 272-281. https://doi.org/10.1016/j.procs.2018.10.272",
    "Noy, S., y Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. Science, 381(6654), 187-192. https://doi.org/10.1126/science.adh2586",
    "Pastor-Merino, A., et al. (2026). Artificial intelligence adoption and firm productivity. Telecommunications Policy, 50, 103138. https://doi.org/10.1016/j.telpol.2025.103138",
    "Su, X., et al. (2024). Construction contract risk identification based on knowledge-augmented language models. Computers in Industry, 158, 104082. https://doi.org/10.1016/j.compind.2024.104082",
    "Tang, S., et al. (2026). Bridging the research-practice gap in construction contract management with NLP and LLMs. Automation in Construction, 106614. https://doi.org/10.1016/j.autcon.2025.106614",
    "Yang, X., et al. (2023). Semi-automatic representation of design code based on knowledge graph for automated compliance checking. Computers in Industry, 151, 103945. https://doi.org/10.1016/j.compind.2023.103945",
]

def set_font(run, size=12, bold=False, italic=False):
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)

def base_document(two_columns=False):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin, section.bottom_margin = Cm(3), Cm(2.5)
    section.left_margin, section.right_margin = Cm(3), Cm(2.5)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(4)
    for style_name in ["Title", "Heading 1", "Heading 2"]:
        style = doc.styles[style_name]
        style.font.name = "Times New Roman"
        style._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
        style.font.color.rgb = RGBColor(0, 0, 0)
    if two_columns:
        cols = section._sectPr.xpath("./w:cols")[0]
        cols.set(qn("w:num"), "2")
        cols.set(qn("w:space"), "720")
    return doc

def p(doc, text="", bold_lead=None, align=None, size=12, after=4):
    para = doc.add_paragraph()
    para.paragraph_format.line_spacing = 1.5
    para.paragraph_format.space_after = Pt(after)
    if align is not None:
        para.alignment = align
    if bold_lead and text.startswith(bold_lead):
        run = para.add_run(bold_lead)
        set_font(run, size, bold=True)
        run = para.add_run(text[len(bold_lead):])
        set_font(run, size)
    else:
        run = para.add_run(text)
        set_font(run, size)
    return para

def heading(doc, text, level=1):
    para = doc.add_paragraph(style=f"Heading {level}")
    para.paragraph_format.space_before = Pt(10)
    para.paragraph_format.space_after = Pt(5)
    run = para.add_run(text)
    set_font(run, 12 if level == 1 else 11, bold=True)
    return para

def title(doc, text, subtitle=None):
    para = doc.add_paragraph(style="Title")
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_after = Pt(7)
    run = para.add_run(text)
    set_font(run, 14, bold=True)
    if subtitle:
        p(doc, subtitle, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, after=10)

def shade(cell, color="D9EAF7"):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)

def table(doc, headers, rows, widths=None):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.style = "Table Grid"
    for i, head in enumerate(headers):
        cell = tbl.rows[0].cells[i]
        shade(cell, "1F4E78")
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        cell.text = ""
        run = cell.paragraphs[0].add_run(head)
        set_font(run, 9, bold=True)
        run.font.color.rgb = RGBColor(255, 255, 255)
    for row in rows:
        cells = tbl.add_row().cells
        for i, value in enumerate(row):
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(value))
            set_font(run, 9)
            if len(tbl.rows) % 2 == 1:
                shade(cells[i], "F2F6FA")
    if widths:
        for row in tbl.rows:
            for i, width in enumerate(widths):
                row.cells[i].width = Cm(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)
    return tbl

def page_number(section):
    para = section.footer.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    para._p.append(fld)

def article():
    doc = base_document(two_columns=True)
    page_number(doc.sections[0])
    title(doc, TITLE_ARTICLE, "Artículo protocolo para piloto microeconómico. Línea: adopción de tecnologías digitales e IA, productividad, empleo, ingresos e informalidad")
    p(doc, "Autor: [Nombre del tesista]. Afiliación: Escuela Profesional de Ingeniería Económica, Universidad Nacional del Altiplano. Correo: [pendiente].", size=10, after=7)
    heading(doc, "Resumen", 1)
    p(doc, "Este artículo presenta el protocolo de un piloto que estimará el efecto del uso asistido de inteligencia artificial generativa en la productividad laboral de la revisión documental de expedientes técnicos en una consultora de Puno. El estudio no reporta resultados porque la consultora aún debe autorizar los lotes, el registro anonimizado y la verdad de referencia. Se asignarán o alternarán lotes comparables entre revisión manual y revisión asistida por IA. El producto será una medida de unidades documentales equivalentes aceptadas por especialista, ajustada por calidad. El análisis combinará productividad laboral y una función de producción Cobb-Douglas aumentada con trabajo, capital digital, complejidad y tratamiento IA. El protocolo prevé registros de horas, reglas aplicables, errores y cumplimiento del tratamiento. La inferencia causal quedará condicionada a la asignación trazable y al volumen efectivo del piloto.", size=10)
    p(doc, "Palabras clave: productividad laboral; inteligencia artificial generativa; función de producción; expedientes técnicos; revisión documental.", bold_lead="Palabras clave: ", size=10)
    heading(doc, "Abstract", 1)
    p(doc, "This article presents the protocol for a pilot study estimating the effect of generative artificial intelligence assistance on labor productivity in technical-file document review at a consulting firm in Puno. Results are not reported because the firm must still authorize comparable batches, anonymized records, and expert ground truth. Comparable batches will be assigned or alternated between manual and AI-assisted review. Output will measure quality-adjusted documentary equivalent units accepted by an expert. The analysis will combine labor productivity with an augmented Cobb-Douglas production function including labor, digital capital, complexity, and AI treatment. Causal interpretation will require traceable assignment and sufficient pilot variation.", size=10)
    p(doc, "Keywords: labor productivity; generative artificial intelligence; production function; technical files; document review.", bold_lead="Keywords: ", size=10)
    heading(doc, "Introducción", 1)
    p(doc, "La revisión documental de expedientes técnicos requiere comprobar presencia, versión, identificadores, referencias cruzadas y reglas objetivas. El trabajo especializado y los recursos digitales intervienen simultáneamente, por lo que contar solo páginas o tiempo total no permite medir un cambio productivo con calidad. La literatura de adopción tecnológica reporta asociaciones y efectos heterogéneos de la IA según tarea, organización y condiciones de uso. Koch, Manuylov y Smolka (2023) y Pastor-Merino et al. (2026) aportan evidencia econométrica de nivel firma. Brynjolfsson, Li y Raymond (2025), Noy y Zhang (2023), Cui, Li y Wang (2026) y Dillon et al. (2025) muestran que los efectos de IA generativa deben observarse en tareas y despliegues concretos.")
    p(doc, "En construcción y gestión documental, Beach et al. (2020), Yang et al. (2023), Su et al. (2024) y Tang et al. (2026) muestran aplicaciones de reglas, extracción de información y comprobación asistida. Sin embargo, no identifican el efecto de una asistencia de IA en la productividad de la revisión documental de una consultora puneña. Este protocolo cubre esa brecha con un piloto de casos comparables, reglas predefinidas y decisión humana final.")
    p(doc, "La pregunta es: ¿cuál es el efecto del uso asistido de inteligencia artificial generativa en el producto documental ajustado por calidad, controlando trabajo, capital digital y complejidad, en una consultora de Puno durante 2026? El objetivo es estimar ese efecto mediante una función de producción y un piloto controlado. La hipótesis general plantea que, en lotes comparables, la asistencia de IA modifica positivamente el producto documental ajustado por calidad, condicional en los insumos y controles predefinidos.")
    heading(doc, "Materiales y métodos", 1)
    p(doc, "El estudio será aplicado, cuantitativo y explicativo, con piloto de caso único. La unidad será revisor-lote documental-día; si el flujo real lo exige, se agregará a semana. La población comprende lotes del componente autorizado por la consultora. La muestra será intencional y buscará 20 a 40 lotes comparables; una cobertura inferior se comunicará como piloto exploratorio y limitará las especificaciones econométricas.")
    table(doc, ["Elemento", "Definición operativa", "Registro"], [
        ["Producto Y", "Unidades documentales equivalentes aceptadas por especialista, con umbral de calidad", "Ficha de lote y verdad de referencia"],
        ["Trabajo L", "Horas efectivas de revisión por revisor y lote", "Inicio, fin y pausas justificadas"],
        ["Capital K", "Software, equipo y minutos de cómputo disponibles", "Inventario y bitácora digital"],
        ["Tratamiento IA", "Asignación manual o asistida por IA, registrada antes de revisar", "Lista de asignación y cumplimiento"],
        ["Complejidad X", "Tipo documental, reglas aplicables, volumen y proyecto", "Matriz de reglas y metadatos"],
    ], [2.2, 7.4, 5.2])
    p(doc, "Antes del piloto, el equipo delimitará un componente repetitivo, una regla de inclusión y una verdad de referencia elaborada por especialista. La asignación alternará o aleatorizará la condición manual y la condición asistida por IA. El orden se registrará y los incumplimientos se conservarán. La IA podrá extraer, clasificar, recuperar evidencia o proponer observaciones; no aprobará expedientes ni sustituirá decisiones técnicas, normativas o legales.")
    p(doc, "La especificación inicial será ln(Yit) = beta0 + alpha ln(Lit) + gamma ln(Kit) + delta AIit + theta Xit + mui + taut + eit. El parámetro delta representa la diferencia asociada al tratamiento; solo se interpretará como efecto dentro del piloto si existe asignación trazable y cumplimiento verificable. El análisis reportará descriptivos, productividad Y/L, intervalos de confianza y una regresión parsimoniosa. Los efectos fijos por revisor o periodo, y los errores agrupados, se usarán únicamente si el número de observaciones y grupos lo permite. No se forzará una función de producción con más parámetros que información disponible.")
    heading(doc, "Resultados previstos", 1)
    p(doc, "Esta sección contiene solo el plan de presentación. Se completará después de cerrar el piloto, congelar el diccionario de datos y verificar la trazabilidad de la asignación. No contiene hallazgos observados.")
    table(doc, ["Indicador", "Manual", "Asistida por IA", "Diferencia e IC"], [
        ["Lotes válidos", "Pendiente", "Pendiente", "Pendiente"],
        ["Horas por unidad equivalente", "Pendiente", "Pendiente", "Pendiente"],
        ["Producto ajustado por calidad", "Pendiente", "Pendiente", "Pendiente"],
        ["Errores respecto a verdad de referencia", "Pendiente", "Pendiente", "Pendiente"],
    ], [3.5, 3.5, 3.8, 4.0])
    heading(doc, "Discusión prevista", 1)
    p(doc, "La discusión contrastará los resultados del piloto con los antecedentes de productividad y con los estudios de automatización documental. Diferenciará el efecto estimado dentro del proceso de cualquier generalización a otras consultoras, tareas o contextos. También reportará el posible sesgo por complejidad residual, aprendizaje, incumplimiento del tratamiento, medición de calidad y tamaño muestral. El artículo no evaluará viabilidad económico-financiera, valor actual neto, tasa interna de retorno ni relación beneficio-costo.")
    heading(doc, "Conclusiones previstas", 1)
    p(doc, "Tras el piloto, las conclusiones responderán la pregunta de investigación con el alcance permitido por la asignación y los datos observados. Antes de esa etapa, la única conclusión es de factibilidad metodológica condicionada: el estudio requiere autorización, lotes comparables, verdad de referencia y registro trazable de IA.")
    heading(doc, "Consideraciones éticas y de confidencialidad", 1)
    p(doc, "La consultora autorizará el componente documental, la muestra y el protocolo. Los archivos no saldrán del entorno aprobado. El análisis usará identificadores anonimizados y resultados agregados. La persona especialista conservará la decisión final y la investigación no registrará datos personales ni contenido confidencial innecesario.")
    heading(doc, "Referencias", 1)
    for ref in REFERENCES:
        p(doc, ref, size=9, after=2)
    OUT.mkdir(parents=True, exist_ok=True)
    doc.save(ARTICLE)

def project():
    doc = base_document()
    page_number(doc.sections[0])
    title(doc, TITLE_PROJECT, "Proyecto de tesis. Línea propuesta: Adopción de tecnologías digitales e IA, productividad, empleo, ingresos e informalidad")
    heading(doc, "I. Aspectos generales", 1)
    p(doc, "1.1 Título. " + TITLE_PROJECT, bold_lead="1.1 Título. ")
    p(doc, "1.2 Línea. Adopción de tecnologías digitales e IA, productividad, empleo, ingresos e informalidad.", bold_lead="1.2 Línea. ")
    p(doc, "1.3 Sub línea. Pendiente de confirmación con la Escuela Profesional, asesor o SIGIU.", bold_lead="1.3 Sub línea. ")
    heading(doc, "II. Resumen del proyecto de tesis", 1)
    p(doc, "La revisión documental de expedientes técnicos demanda trabajo especializado para contrastar presencia, versiones, códigos, referencias y reglas objetivas. Esta investigación estimará el efecto del uso asistido de inteligencia artificial generativa en la productividad laboral de ese proceso en una consultora de Puno. Se propone un estudio aplicado, cuantitativo y explicativo con un piloto de casos comparables. Los lotes autorizados se asignarán o alternarán entre revisión manual y revisión asistida por IA. La unidad de análisis será revisor-lote documental-día o semana. El producto se medirá como unidades documentales equivalentes aceptadas por especialista y ajustadas por calidad; los insumos incluirán horas efectivas de revisión, capital digital y complejidad. El análisis utilizará productividad laboral y una función de producción Cobb-Douglas aumentada, con controles predefinidos. El resultado esperado es una estimación transparente del efecto dentro del piloto, acompañada de límites de inferencia y un protocolo reproducible. La IA no emitirá aprobación técnica, normativa o legal; la decisión final seguirá a cargo del especialista.")
    p(doc, "Palabras clave: inteligencia artificial generativa; productividad laboral; función de producción; expedientes técnicos; revisión documental.", bold_lead="Palabras clave: ")
    heading(doc, "III. Planteamiento del problema", 1)
    p(doc, "La consultora revisa componentes documentales de expedientes técnicos y debe verificar condiciones que exigen concentración, tiempo y criterio especializado. La disponibilidad de IA generativa abre una posibilidad de asistencia, pero la organización no posee un registro que permita establecer si su uso cambia el producto por hora con una calidad mínima comparable. Un conteo de páginas o una percepción de utilidad no resuelve el problema porque los lotes difieren en complejidad y las observaciones pueden requerir validación humana.")
    p(doc, "La literatura muestra que la adopción de IA puede modificar la productividad, aunque el resultado depende de la tarea, del aprendizaje, de la calidad de los insumos y de la forma de despliegue. En el proceso propuesto, faltan datos locales que distingan horas, producto validado, capital digital, complejidad y uso efectivo de IA. La investigación no valorará ahorros ni inversión; estimará una relación microeconómica de producción con variación verificable del tratamiento.")
    p(doc, "Problema general: ¿cuál es el efecto del uso asistido de inteligencia artificial generativa en la productividad laboral de la revisión documental de expedientes técnicos de una consultora de Puno durante 2026?", bold_lead="Problema general: ")
    p(doc, "Problemas específicos: 1) ¿cómo medir producto documental ajustado por calidad, trabajo, capital digital y complejidad? 2) ¿qué diferencia existe entre la revisión manual y la asistida por IA en lotes comparables? 3) ¿qué elasticidades o asociaciones se observan en una función de producción parsimoniosa? 4) ¿qué límites de inferencia imponen el tamaño, el cumplimiento y la calidad de los registros?")
    heading(doc, "IV. Justificación del proyecto", 1)
    p(doc, "El proyecto aporta evidencia para una decisión organizacional basada en productividad observable y calidad verificada. Su aporte metodológico es un protocolo que separa el tratamiento IA de la complejidad documental, registra horas y conserva una verdad de referencia. Su aporte teórico aplica la microeconomía de la producción a un servicio técnico intensivo en conocimiento. Su aporte práctico consiste en una ficha de registro y un diccionario de datos reproducibles. La investigación no presupone que la IA mejore el desempeño ni afirma causalidad si se pierde la asignación trazable.")
    heading(doc, "V. Antecedentes del proyecto", 1)
    antecedents = [
        "Koch, Manuylov y Smolka (2023) emplean datos de firmas y técnicas para tratar endogeneidad; aportan evidencia de productividad asociada a tecnologías inteligentes, sin transferir parámetros al caso local.",
        "Pastor-Merino et al. (2026) combinan información de adopción de IA y registros de firmas españolas; ayudan a distinguir adopción, intensidad y endogeneidad.",
        "Li et al. (2018) aplican una función Cobb-Douglas a manufactura inteligente; aportan la estructura de producción, aunque su sector difiere de la revisión documental.",
        "Gambacorta et al. (2026) examinan IA y productividad empresarial; respaldan la necesidad de controles y cautela ante heterogeneidad entre firmas.",
        "Brynjolfsson, Li y Raymond (2025) estudian un despliegue empresarial de IA generativa y muestran por qué el efecto debe medirse en una tarea definida.",
        "Noy y Zhang (2023) presentan evidencia experimental de IA generativa en tareas de escritura; aportan la lógica de comparación controlada, no una métrica documental transferible.",
        "Cui, Li y Wang (2026) aportan evidencia de campo sobre productividad de trabajadores con IA generativa; orientan el registro de tratamiento y desempeño.",
        "Dillon et al. (2025) analizan productividad laboral e IA generativa; respaldan separar producción observada de percepciones de utilidad.",
        "Beach et al. (2020) estudian comprobación basada en reglas en diseño de construcción; aportan condiciones objetivas verificables.",
        "Yang et al. (2023) examinan extracción de información con IA para gestión de construcción; aportan procedimientos para estructurar información documental.",
        "Su et al. (2024) revisan aplicaciones de IA en gestión documental de construcción; muestran la relevancia de calidad y validación humana.",
        "Tang et al. (2026) abordan comprobación de cumplimiento asistida por IA; aportan una referencia sectorial para trazabilidad y supervisión experta.",
    ]
    for i, item in enumerate(antecedents, 1):
        p(doc, f"{i}. {item}")
    heading(doc, "VI. Marco teórico", 1)
    p(doc, "La teoría de la producción representa el producto como función de trabajo, capital y tecnología. En esta investigación, el trabajo corresponde a horas efectivas; el capital digital comprende software, equipo y recursos de cómputo; y la asistencia de IA constituye un cambio tecnológico registrado. La función Cobb-Douglas permite expresar elasticidades y productividad marginal bajo supuestos que deben contrastarse con cautela. La productividad laboral Y/L será un resultado complementario, no un sustituto de la función de producción.")
    p(doc, "El producto no se medirá por volumen bruto. Una unidad documental equivaldrá a una revisión aceptada por especialista bajo una verdad de referencia y un umbral de calidad. La IA tendrá el papel de asistencia en extracción, clasificación, recuperación de evidencia o propuesta de observaciones. El especialista conservará la aprobación final. Este diseño evita atribuir a la IA decisiones técnicas, legales o normativas.")
    heading(doc, "VII. Hipótesis de investigación", 1)
    p(doc, "Hipótesis general: en lotes documentales comparables, el uso asistido de IA generativa modifica positivamente el producto documental ajustado por calidad, condicional en horas de trabajo, capital digital, complejidad y controles factibles.", bold_lead="Hipótesis general: ")
    p(doc, "Hipótesis específicas: 1) la condición asistida por IA difiere de la manual en productividad laboral ajustada por calidad; 2) la asignación registrada permite estimar una diferencia de tratamiento dentro del piloto; 3) trabajo, capital digital y complejidad explican parte de la variación del producto documental.")
    heading(doc, "VIII. Objetivos", 1)
    p(doc, "Objetivo general: estimar el efecto del uso asistido de IA generativa en la productividad laboral de la revisión documental de expedientes técnicos mediante una función de producción y un piloto controlado.", bold_lead="Objetivo general: ")
    p(doc, "Objetivos específicos: 1) construir y validar un registro anonimizado de producto, calidad, horas, capital digital, complejidad y tratamiento IA; 2) comparar revisión manual y asistida por IA en lotes comparables; 3) estimar productividad laboral y una función Cobb-Douglas aumentada con especificaciones factibles; 4) documentar las limitaciones de generalización y las condiciones de validez causal.")
    heading(doc, "IX. Metodología de investigación", 1)
    p(doc, "Tipo y enfoque: aplicada, cuantitativa y explicativa. Diseño: piloto controlado de caso único con asignación aleatoria o alternada. Unidad: revisor-lote documental-día, o semana si el registro operativo requiere agregación. Población: lotes del componente documental autorizado. Muestra: intencional, con meta de 20 a 40 lotes comparables y verdad de referencia de especialista.")
    table(doc, ["Variable", "Dimensión", "Indicador", "Unidad", "Fuente"], [
        ["Producto", "Calidad y volumen", "Unidades equivalentes aceptadas; error", "índice / proporción", "verdad de referencia"],
        ["Trabajo", "Esfuerzo", "Horas efectivas por lote", "horas", "bitácora"],
        ["Capital digital", "Recursos", "Software, equipo, cómputo", "registro", "inventario"],
        ["IA generativa", "Tratamiento", "Manual o asistida; cumplimiento", "0/1 / proporción", "asignación"],
        ["Complejidad", "Controles", "Reglas, tipo, volumen, proyecto", "índice / conteo", "metadatos"],
    ], [2.2, 2.4, 4.2, 2.4, 4.0])
    p(doc, "Procedimiento: se seleccionará un componente repetitivo y se definirá una regla de inclusión. Un especialista preparará o validará la verdad de referencia. Antes de iniciar cada lote, la lista de asignación indicará la condición manual o asistida. Se registrarán inicio, fin, pausas, reglas, hallazgos, aceptación, errores, complejidad y cualquier incumplimiento. La secuencia podrá bloquearse por revisor o tipo documental para equilibrar condiciones.")
    p(doc, "Procesamiento: se verificará integridad, duplicados, valores imposibles y cumplimiento. Se reportarán media o mediana, dispersión, intervalos de confianza y diferencias entre condiciones. La ecuación inicial será ln(Yit) = beta0 + alpha ln(Lit) + gamma ln(Kit) + delta AIit + theta Xit + mui + taut + eit. La especificación final será parsimoniosa: con pocos lotes se privilegiará una comparación de tratamiento y controles esenciales; los efectos fijos y errores agrupados se incluirán solo cuando la información lo permita. La inferencia causal se condicionará a asignación trazable, balance verificable y calidad del registro.")
    heading(doc, "X. Referencias", 1)
    for ref in REFERENCES:
        p(doc, ref, size=10, after=2)
    heading(doc, "XI. Uso de resultados y contribuciones", 1)
    p(doc, "La consultora podrá utilizar un resultado agregado para conocer cómo cambia el producto ajustado por calidad dentro del piloto. La contribución académica será una aplicación replicable de función de producción y diseño controlado en revisión documental de expedientes técnicos. Los resultados no se usarán para reemplazar juicio profesional ni para afirmar desempeño de personas individuales.")
    heading(doc, "XII. Cronograma de actividades", 1)
    table(doc, ["Actividad", "T1", "T2", "T3", "T4"], [
        ["Autorización, confidencialidad y protocolo", "X", "", "", ""],
        ["Diccionario, reglas y verdad de referencia", "X", "X", "", ""],
        ["Piloto, registro y control de calidad", "", "X", "X", ""],
        ["Limpieza, estimación y redacción", "", "", "X", "X"],
        ["Revisión, presentación y sustentación", "", "", "", "X"],
    ], [9.5, 1.5, 1.5, 1.5, 1.5])
    heading(doc, "XIII. Presupuesto", 1)
    table(doc, ["Descripción", "Unidad", "Costo unitario", "Cantidad", "Costo total"], [
        ["Registro y preparación del piloto", "servicio", "Pendiente de cotización autorizada", "Pendiente", "Pendiente"],
        ["Servicio digital o IA autorizado", "mes/uso", "Pendiente de cotización autorizada", "Pendiente", "Pendiente"],
        ["Validación experta", "hora", "Pendiente de banda autorizada", "Pendiente", "Pendiente"],
    ], [5.0, 2.3, 4.5, 2.4, 2.4])
    heading(doc, "XIV. Anexos", 1)
    heading(doc, "Anexo A. Matriz de consistencia", 2)
    table(doc, ["Problema", "Objetivo", "Hipótesis", "Indicadores"], [[
        "¿Cuál es el efecto de la IA asistida en productividad laboral?",
        "Estimar el efecto con función de producción y piloto controlado.",
        "La IA asistida modifica positivamente el producto ajustado por calidad.",
        "Producto validado, horas, IA, capital digital y complejidad.",
    ]], [4.0, 4.0, 4.0, 4.0])
    heading(doc, "Anexo B. Ficha de registro de lote", 2)
    table(doc, ["Campo", "Registro requerido"], [
        ["Código anonimizado", "Revisor, lote, fecha y proyecto codificados"],
        ["Condición", "Manual o asistida por IA, asignación y cumplimiento"],
        ["Tiempo", "Inicio, fin, pausas y horas efectivas"],
        ["Producto y calidad", "Unidades equivalentes, hallazgos, aceptación y error"],
        ["Complejidad", "Tipo, reglas aplicables, volumen y observaciones"],
    ], [5.0, 11.0])
    p(doc, "La ficha no se llenará con datos ficticios. Su aplicación requiere autorización, acuerdo de confidencialidad y una definición previa de verdad de referencia.")
    OUT.mkdir(parents=True, exist_ok=True)
    doc.save(PROJECT)

if __name__ == "__main__":
    article()
    project()
    print(ARTICLE)
    print(PROJECT)
