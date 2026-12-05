from copy import deepcopy
from pathlib import Path
import re

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "perfil-proyecto-tesis-sistemas-2026-10-14-v2.docx"
OUTPUTS = [
    ROOT / "perfil-proyecto-tesis-sistemas-2026-10-16-v6.docx",
    Path(r"E:\01_Corporativo_Dhyrium\Proyectos_Alternos\dhyrium_research\03_proyecto\perfil-proyecto-tesis-sistemas-2026-10-16-v6.docx"),
]
SOURCE = ROOT / "secciones" / "contenido.tex"

CITATIONS = {
    "enriquez2021": "Enriquez Pacheco, 2021", "contraloriaMoho2025": "Contraloría General de la República, 2025", "cabrera2023": "Cabrera Chávarri, 2023", "huamanSalinas2022": "Huamán Tapia y Salinas Piña, 2022", "ballena2020": "Ballena Rodríguez, 2020", "lewis2020": "Lewis et al., 2020", "sun2025": "Sun, Luo y Li, 2025", "lee2026": "Lee, Ji y Ostwald, 2026", "zhang2023": "Zhang et al., 2023", "beach2024": "Beach et al., 2024", "iwaszenko2026": "Iwaszenko, Czaja y Kozłowski, 2026", "hevner2004": "Hevner et al., 2004", "peffers2007": "Peffers et al., 2007", "hernandez2014": "Hernández Sampieri et al., 2014", "cohen1960": "Cohen, 1960", "cureton1956": "Cureton, 1956", "friedman1937": "Friedman, 1937", "wilcoxon1945": "Wilcoxon, 1945", "holm1979": "Holm, 1979", "sokolovaLapalme2009": "Sokolova y Lapalme, 2009", "efronTibshirani1993": "Efron y Tibshirani, 1993", "una2025": "Universidad Nacional del Altiplano, 2025", "qwen2025": "Qwen Team, 2025", "ollama2026": "Ollama, 2026", "pgvector2026": "pgvector contributors, 2026", "chen2024": "Chen et al., 2024",
}

REFERENCES = [
    "Ballena Rodríguez, H. M. (2020). Factores determinantes de la calidad del expediente técnico del Programa Nacional de Saneamiento Urbano, Perú 2017-2019. Tesis de maestría, Universidad César Vallejo. https://hdl.handle.net/20.500.12692/48602",
    "Beach, T. H., Yeung, J., Nisbet, N. y Rezgui, Y. (2024). Digital approaches to construction compliance checking. Advanced Engineering Informatics, 59, 102288. https://doi.org/10.1016/j.aei.2023.102288",
    "Cabrera Chávarri, E. M. (2023). Automatización de procesos en las fases de diseño y documentación de expedientes técnicos utilizando VDC/BIM y programación visual. Tesis de pregrado, Universidad Nacional de Cajamarca. http://hdl.handle.net/20.500.14074/5923",
    "Chen, J., Xiao, S., Zhang, P., Luo, K., Lian, D. y Liu, Z. (2024). BGE M3-Embedding. arXiv. https://doi.org/10.48550/arXiv.2402.03216",
    "Cohen, J. (1960). A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1), 37-46. https://doi.org/10.1177/001316446002000104",
    "Cureton, E. E. (1956). Rank-biserial correlation. Psychometrika, 21(3), 287-290. https://doi.org/10.1007/BF02289138",
    "Contraloría General de la República. (2025). Contraloría alerta sobre deficiencias en expediente técnico para puente en Moho. https://www.gob.pe/institucion/contraloria/noticias/1115722-contraloria-alerta-sobre-deficiencias-en-expediente-tecnico-para-puente-en-moho",
    "Efron, B. y Tibshirani, R. J. (1993). An introduction to the bootstrap. Chapman and Hall.",
    "Enriquez Pacheco, D. Y. (2021). Propuesta de un modelo para evaluar las deficiencias de la gestión de proyectos de obras viales en la etapa del desarrollo de expedientes técnicos en la región Puno. Tesis de pregrado, Universidad Andina Néstor Cáceres Velásquez. http://repositorio.uancv.edu.pe/handle/UANCV/5252",
    "Friedman, M. (1937). The use of ranks to avoid the assumption of normality implicit in the analysis of variance. Journal of the American Statistical Association, 32(200), 675-701. https://doi.org/10.1080/01621459.1937.10503522",
    "Hernández Sampieri, R., Fernández Collado, C. y Baptista Lucio, P. (2014). Metodología de la investigación (6.a ed.). McGraw-Hill Education.",
    "Hevner, A. R., March, S. T., Park, J. y Ram, S. (2004). Design science in information systems research. MIS Quarterly, 28(1), 75-105. https://doi.org/10.2307/25148625",
    "Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics, 6(2), 65-70.",
    "Huamán Tapia, G. Y. y Salinas Piña, L. P. (2022). Propuesta de gestión de la información para mejorar la eficiencia en la formulación de los expedientes técnicos en una unidad ejecutora de la administración pública. Tesis de pregrado, Universidad San Ignacio de Loyola. http://hdl.handle.net/20.500.14005/13225",
    "Iwaszenko, S., Czaja, S. y Kozłowski, A. (2026). NLP system for automation of document workflow in a research and development organization. Applied Sciences, 16(9), 4562. https://doi.org/10.3390/app16094562",
    "Lee, J. H., Ji, Y. y Ostwald, M. J. (2026). Automated compliance checking across the building lifecycle. Automation in Construction, 185, 106859. https://doi.org/10.1016/j.autcon.2026.106859",
    "Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S. y Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401",
    "Ollama. (2026). API reference. https://docs.ollama.com/api",
    "Peffers, K., Tuunanen, T., Rothenberger, M. A. y Chatterjee, S. (2007). A design science research methodology for information systems research. Journal of Management Information Systems, 24(3), 45-77. https://doi.org/10.2753/MIS0742-1222240302",
    "pgvector contributors. (2026). pgvector. https://github.com/pgvector/pgvector",
    "Qwen Team. (2025). Qwen2.5 technical report. arXiv. https://doi.org/10.48550/arXiv.2412.15115",
    "Sokolova, M. y Lapalme, G. (2009). A systematic analysis of performance measures for classification tasks. Information Processing and Management, 45(4), 427-437. https://doi.org/10.1016/j.ipm.2009.03.002",
    "Sun, J., Luo, Z. y Li, Y. (2025). A compliance checking framework based on retrieval augmented generation. Proceedings of the 31st International Conference on Computational Linguistics, 2603-2615. https://aclanthology.org/2025.coling-main.178/",
    "Universidad Nacional del Altiplano. (2025). Reglamento del registro, presentación y dictamen de los proyectos de tesis de pregrado. Resolución Rectoral N. 0924-2025-R-UNA.",
    "Wilcoxon, F. (1945). Individual comparisons by ranking methods. Biometrics Bulletin, 1(6), 80-83. https://doi.org/10.2307/3001968",
    "Zhang, Z., Nisbet, N., Ma, L. y Broyd, T. (2023). Capabilities of rule representations for automated compliance checking in healthcare buildings. Automation in Construction, 146, 104688. https://doi.org/10.1016/j.autcon.2022.104688",
]

CHRONO = [["Autorización, inventario y esquema documental interno", "X", "", "", ""], ["Diagnóstico manual de tres expedientes adicionales", "X", "", "", ""], ["Protocolo, ética y preparación de infraestructura", "X", "X", "", ""], ["Anonimización e implementación local del sistema", "", "X", "X", ""], ["Verdad de referencia y congelamiento de reglas", "", "X", "X", ""], ["Práctica de revisores y congelamiento de instrumentos", "", "", "X", ""], ["Aplicación de tres modalidades y lavados", "", "", "", "X"], ["Análisis estadístico e interpretación", "", "", "", "X"], ["Redacción, presentación de borrador y trámites", "", "", "", "X"]]
BUDGET = [["Servicio de internet", "mes", "100.00", "12", "1,200.00"], ["Revisión especializada de modalidades", "hora", "50.00", "54", "2,700.00"], ["Anotación independiente de referencia", "hora", "50.00", "72", "3,600.00"], ["Consenso de verdad de referencia", "hora", "50.00", "18", "900.00"], ["Especialista en modelo local y despliegue", "mes", "2,000.00", "2", "4,000.00"], ["Desarrollo e integración del sistema", "mes", "2,000.00", "4", "8,000.00"], ["Alquiler de proyector multimedia", "hora", "10.00", "10", "100.00"], ["Empaste y encuadernación", "unidad", "50.00", "3", "150.00"], ["Impresión y fotocopiado", "millar", "85.00", "1", "85.00"], ["Respaldo local controlado", "unidad", "350.00", "1", "350.00"], ["Imprevistos", "unidad", "500.00", "1", "500.00"], ["Libros", "unidad", "150.00", "10", "1,500.00"], ["Total", "", "", "", "23,085.00"]]
HEADINGS = [(5, "Título", "Efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de expedientes técnicos"), (8, "Resumen del proyecto de tesis", "Resumen del proyecto"), (11, "Palabras clave", "Palabras clave"), (14, "Justificación del proyecto", "Justificación"), (21, "Antecedentes del proyecto", "Antecedentes"), (26, "Hipótesis del trabajo", "Hipótesis"), (29, "Objetivo general", "Objetivo general"), (32, " Objetivos específicos", "Objetivos específicos"), (38, "Metodología de investigación", "Metodología"), (66, "Uso de los resultados y contribuciones del proyecto", "Uso de los resultados y contribuciones"), (69, "Impactos esperados", "Impactos esperados"), (87, "Recursos necesarios", "Recursos necesarios"), (90, "Localización del proyecto", "Localización del proyecto")]

def clean(text):
    def cite(match): return "(" + "; ".join(CITATIONS.get(k.strip(), k.strip()) for k in match.group(1).split(",")) + ")"
    text = re.sub(r"\\parencite\{([^}]+)\}", cite, text)
    text = re.sub(r"\\textup\{([^}]+)\}", r"\1", text).replace("\\%", "%").replace("--", "-")
    return re.sub(r"\s+", " ", text).strip()

def parse_sections():
    text, result = SOURCE.read_text(encoding="utf-8"), {}
    parts = re.split(r"\\section\{([^}]+)\}", text)
    for i in range(1, len(parts), 2):
        name, body = parts[i], parts[i + 1]
        body = body.split("\\begin{center}")[0].split("\\cerrarContenido")[0]
        result[name] = [clean(p) for p in body.split("\n\n") if clean(p)]
    return result

def insert_clone(doc, source):
    element, body = deepcopy(source._p), doc._element.body
    body.insert(len(body) - 1, element)
    return Paragraph(element, doc)

def copy_rpr(source_run, dest_run):
    if source_run._element.rPr is None: return
    dest_rpr = dest_run._element.get_or_add_rPr()
    for child in list(dest_rpr): dest_rpr.remove(child)
    for child in source_run._element.rPr: dest_rpr.append(deepcopy(child))

def replace_text(paragraph, text, source_run, bold=None):
    paragraph.clear()
    run = paragraph.add_run(); copy_rpr(source_run, run)
    if bold is not None: run.bold = bold
    for i, block in enumerate(text if isinstance(text, list) else [text]):
        if i: run.add_break(); run.add_break()
        run.add_text(block)
    return paragraph

def shade(cell, color):
    props = cell._tc.get_or_add_tcPr(); shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), color); props.append(shd)

def set_cell(cell, text, header=False, total=False):
    p = cell.paragraphs[0]; p.clear(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text); run.font.name = "Arial"; run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), "Arial"); run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial"); run.font.size = Pt(8.5); run.bold = header or total
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers)); table.style = "Table Grid"; table.autofit = False
    for i, value in enumerate(headers):
        cell = table.rows[0].cells[i]; cell.width = widths[i]; set_cell(cell, value, header=True); shade(cell, "D9EAF7")
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cell = cells[i]; cell.width = widths[i]; set_cell(cell, value, total=row[0] == "Total")
    return table

def clear_body(doc):
    for child in list(doc._element.body):
        if child.tag != qn("w:sectPr"): doc._element.body.remove(child)

def main():
    original = Document(TEMPLATE); templates = original.paragraphs
    boxed_run = templates[9].runs[0]; heading_runs = {i: templates[i].runs[0] for i, _, _ in HEADINGS}
    doc = Document(TEMPLATE); clear_body(doc); sections = parse_sections()
    for index in range(5):
        insert_clone(doc, templates[index])
    for index, heading_text, section_name in HEADINGS:
        replace_text(insert_clone(doc, templates[index]), heading_text, heading_runs[index], bold=True)
        content = section_name if index == 5 else " ".join(sections[section_name])
        replace_text(insert_clone(doc, templates[9]), content, boxed_run, bold=False)
    replace_text(insert_clone(doc, templates[45]), "Referencias", templates[45].runs[0], bold=True)
    for ref in REFERENCES: replace_text(insert_clone(doc, templates[46]), ref, templates[46].runs[0], bold=False)
    replace_text(insert_clone(doc, templates[93]), "Cronograma de actividades", templates[93].runs[0], bold=True)
    replace_text(insert_clone(doc, templates[9]), " ".join(sections["Cronograma de actividades"]), boxed_run, bold=False)
    add_table(doc, ["Actividad", "IV 2026", "I 2027", "II 2027", "III 2027"], CHRONO, [Cm(10), Cm(1.55), Cm(1.55), Cm(1.75), Cm(1.75)])
    replace_text(insert_clone(doc, templates[95]), "Presupuesto", templates[95].runs[0], bold=True)
    replace_text(insert_clone(doc, templates[9]), " ".join(sections["Presupuesto"]), boxed_run, bold=False)
    add_table(doc, ["Descripción", "Unidad de medida", "Costo unitario S/", "Cantidad", "Costo total S/"], BUDGET, [Cm(7), Cm(2.3), Cm(2.6), Cm(1.5), Cm(2.6)])
    for output in OUTPUTS:
        output.parent.mkdir(parents=True, exist_ok=True)
        doc.save(output)

if __name__ == "__main__": main()
