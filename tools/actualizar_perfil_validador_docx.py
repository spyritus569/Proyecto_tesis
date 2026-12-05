from copy import deepcopy
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "00_gestion/perfiles/perfil-validador-documental-dhyrium-v1-2026-09-07.docx"
OUTPUT = ROOT / "00_gestion/perfiles/perfil-validador-documental-dhyrium-v2-2026-09-08.docx"


def clear_paragraph(paragraph):
    for child in list(paragraph._p):
        if child.tag != qn("w:pPr"):
            paragraph._p.remove(child)


def set_text(paragraph, text):
    clear_paragraph(paragraph)
    run = paragraph.add_run(text)
    run.font.name = "Arial"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    run.font.size = Pt(10)
    return paragraph


def insert_paragraph_after(paragraph):
    element = OxmlElement("w:p")
    paragraph._p.addnext(element)
    return paragraph._parent.add_paragraph()._parent.paragraphs[-1] if False else type(paragraph)(element, paragraph._parent)


def delete_paragraph(paragraph):
    paragraph._element.getparent().remove(paragraph._element)


def set_border(paragraph, top=False, bottom=False):
    p_pr = paragraph._p.get_or_add_pPr()
    old = p_pr.find(qn("w:pBdr"))
    if old is not None:
        p_pr.remove(old)
    borders = OxmlElement("w:pBdr")
    for side in ("top", "left", "bottom", "right"):
        edge = OxmlElement(f"w:{side}")
        edge.set(qn("w:val"), "single")
        edge.set(qn("w:sz"), "4")
        edge.set(qn("w:space"), "4")
        edge.set(qn("w:color"), "000000")
        if side == "top" and not top:
            edge.set(qn("w:val"), "nil")
        if side == "bottom" and not bottom:
            edge.set(qn("w:val"), "nil")
        borders.append(edge)
    p_pr.append(borders)


def body_paragraphs_until_next_heading(doc, heading_index):
    result = []
    paragraphs = doc.paragraphs
    for paragraph in paragraphs[heading_index + 1 :]:
        if paragraph.style.name == "Cuerpo del texto1":
            break
        if paragraph.text.strip():
            result.append(paragraph)
    return result


def heading_index(doc, text):
    for i, paragraph in enumerate(doc.paragraphs):
        if paragraph.text.strip() == text:
            return i
    raise ValueError(f"No se encontró el encabezado: {text}")


def apply_section_borders(doc):
    headings = [i for i, p in enumerate(doc.paragraphs) if p.style.name == "Cuerpo del texto1"]
    for idx in headings:
        group = body_paragraphs_until_next_heading(doc, idx)
        for pos, paragraph in enumerate(group):
            set_border(paragraph, top=pos == 0, bottom=pos == len(group) - 1)


def main():
    doc = Document(SOURCE)

    # Corrige el resumen de antecedentes: un estudio relevante por párrafo.
    antecedent_heading = heading_index(doc, "Antecedentes del proyecto")
    antecedents = [
        "Alcántara López (2021), en la tesis Sistema web en el proceso de gestión documental de expedientes técnicos para la Subgerencia de Estudios Definitivos del Gobierno Regional La Libertad, implementó un sistema web con Scrum, PHP y MySQL para organizar y clasificar documentos. El estudio aplicado-experimental evaluó 24 informes para series documentales transferidas y 12 para series valoradas durante 15 días hábiles. Luego de la implementación, las series transferidas pasaron de 56,86 % a 78,77 % y las valoradas de 48,74 % a 70,32 %. Este antecedente sustenta medir el efecto de un sistema sobre indicadores verificables de gestión documental, aunque el presente estudio se limitará a reglas trazables de consistencia documental (Alcántara López, 2021).",
        "Cabrera Chávarri (2023), en Automatización de procesos en las fases de diseño y documentación de expedientes técnicos utilizando la metodología VDC/BIM y la programación visual, analizó el expediente técnico de la Aldea Infantil San Antonio de Cajamarca. Mediante rutinas en Revit y Dynamo automatizó tareas de diseño y documentación. Concluyó que la automatización facilitó la visualización, la detección de incompatibilidades y cálculos más precisos. Su aporte confirma la factibilidad de automatizar tareas documentales de expedientes; su límite es que trabaja con BIM/VDC y no con un motor de validación documental trazable (Cabrera Chávarri, 2023).",
        "Huaman Tapia y Salinas Piña (2022), en Propuesta de gestión de la información para mejorar la eficiencia en la formulación de los expedientes técnicos en una unidad ejecutora de la administración pública, identificaron problemas de disponibilidad y eficiencia de la información. Su trabajo levantó procesos, aplicó una encuesta, propuso una interfaz de sistema y evaluó su factibilidad mediante simulación. Este antecedente respalda la necesidad de estructurar la información que interviene en la formulación y revisión de expedientes. No se utilizará como evidencia de efecto medido, pues su resultado es una propuesta de gestión de información (Huaman Tapia y Salinas Piña, 2022).",
        "Ballena Rodríguez (2020), en Factores determinantes de la calidad del expediente técnico del Programa Nacional de Saneamiento Urbano, Perú 2017-2019, realizó análisis documental de 113 fichas de evaluación calificadas por expertos. El estudio identificó factores técnicos y de gestión asociados a la calidad del expediente, entre ellos la documentación técnica y la certificación de factibilidad de suministro eléctrico. Este antecedente muestra que la consistencia y disponibilidad de componentes documentales influyen en la calidad del expediente. No permite inferir que una verificación automática sustituya la evaluación profesional de esos componentes (Ballena Rodríguez, 2020).",
        "Amor y Dimyadi (2021), en The promise of automated compliance checking, sintetizaron los retos de formalizar requisitos, datos e interoperabilidad para la comprobación automatizada. Señalaron que el valor de estos sistemas depende de reglas explícitas y de información estructurada o preparable para su evaluación. Este antecedente internacional fundamenta que las reglas iniciales deben ser deterministas, versionadas y vinculadas a una fuente verificable. Por ello, el sistema propuesto no interpretará requisitos ambiguos ni emitirá una aprobación del expediente (Amor y Dimyadi, 2021).",
        "Beach, Yeung, Nisbet y Rezgui (2024), en Digital approaches to construction compliance checking, validaron una arquitectura de servicios para comprobación de cumplimiento digital. El estudio aporta la separación entre ingreso de datos, representación de reglas, ejecución y reporte de resultados. Esta organización se adoptará para conservar la evidencia de cada hallazgo y la versión de la regla que lo produjo. La transferencia se limita al diseño del artefacto y no constituye evidencia previa de efectividad en la empresa consultora de Puno (Beach et al., 2024).",
    ]
    old_group = body_paragraphs_until_next_heading(doc, antecedent_heading)
    for paragraph, text in zip(old_group, antecedents[: len(old_group)]):
        set_text(paragraph, text)
    cursor = old_group[-1]
    for text in antecedents[len(old_group) :]:
        cursor = insert_paragraph_after(cursor)
        cursor.style = doc.styles["Normal"]
        set_text(cursor, text)

    reference_heading = heading_index(doc, "Referencias")
    references = [
        "Alcántara López, S. A. (2021). Sistema web en el proceso de gestión documental de expedientes técnicos para la Subgerencia de Estudios Definitivos del Gobierno Regional La Libertad [Tesis de pregrado, Universidad César Vallejo]. https://hdl.handle.net/20.500.12692/83242",
        "Amor, R., y Dimyadi, J. (2021). The promise of automated compliance checking. Developments in the Built Environment, 5, 100039. https://doi.org/10.1016/j.dibe.2020.100039",
        "Ballena Rodríguez, H. M. (2020). Factores determinantes de la calidad del expediente técnico del Programa Nacional de Saneamiento Urbano, Perú 2017-2019 [Tesis de maestría, Universidad César Vallejo]. https://hdl.handle.net/20.500.12692/48602",
        "Beach, T., Yeung, J., Nisbet, N., y Rezgui, Y. (2024). Digital approaches to construction compliance checking: Validating the suitability of an ecosystem approach to compliance checking. Advanced Engineering Informatics, 59, 102288. https://doi.org/10.1016/j.aei.2023.102288",
        "Cabrera Chávarri, E. M. (2023). Automatización de procesos en las fases de diseño y documentación de expedientes técnicos utilizando la metodología VDC/BIM y la programación visual [Tesis de pregrado, Universidad Nacional de Cajamarca]. http://hdl.handle.net/20.500.14074/5923",
        "Huaman Tapia, G. Y., y Salinas Piña, L. P. (2022). Propuesta de gestión de la información para mejorar la eficiencia en la formulación de los expedientes técnicos en una unidad ejecutora de la administración pública [Trabajo de suficiencia profesional, Universidad San Ignacio de Loyola]. https://hdl.handle.net/20.500.14005/13225",
        "Peffers, K., Tuunanen, T., Rothenberger, M. A., y Chatterjee, S. (2007). A design science research methodology for information systems research. Journal of Management Information Systems, 24(3), 45-77. https://doi.org/10.2753/MIS0742-1222240302",
    ]
    reference_group = body_paragraphs_until_next_heading(doc, reference_heading)
    for paragraph, text in zip(reference_group, references):
        set_text(paragraph, text)
    for paragraph in reversed(reference_group[len(references) :]):
        delete_paragraph(paragraph)

    apply_section_borders(doc)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
