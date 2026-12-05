"""Genera la v7 del perfil: mismo contenido y formato oficial que v6, con mejor presentacion.

Lee el texto de secciones/contenido.tex (reutilizando clean/parse_sections de
actualizar_word_perfil.py), parte los bloques largos en parrafos, subtitulos, vinetas y
listas numeradas, y reconstruye el cuerpo sobre la plantilla v6 (encabezado UNA, numeracion
de lineas, tablas de cronograma y presupuesto).
"""
from copy import deepcopy
from pathlib import Path
import importlib.util
import re

from docx import Document
from docx.oxml import parse_xml
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("base", ROOT / "actualizar_word_perfil.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

TEMPLATE = ROOT / "perfil-proyecto-tesis-sistemas-2026-10-16-v6.docx"
OUTPUTS = [
    ROOT / "perfil-proyecto-tesis-sistemas-2026-10-16-v7.docx",
    Path(r"E:\01_Corporativo_Dhyrium\Proyectos_Alternos\dhyrium_research\03_proyecto\perfil-proyecto-tesis-sistemas-2026-10-16-v7.docx"),
]

NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
BORDER = "".join(f'<w:{s} w:val="single" w:sz="6" w:space="4" w:color="000000"/>' for s in ("top", "left", "bottom", "right"))
GAP = 120  # 6 pt entre parrafos dentro de una caja
SECTIONS = base.parse_sections()


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def sents(paragraph):
    return re.split(r"(?<=[.)]) (?=[A-ZÁÉÍÓÚ])", paragraph)


def T(section, p, s0, s1=None):
    parts = sents(SECTIONS[section][p])
    return " ".join(parts[s0:(s0 if s1 is None else s1) + 1])


def run(text, bold=False, italic=False, size=20):
    props = f'<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>' + ("<w:b/>" if bold else '<w:b w:val="0"/>') + ("<w:i/>" if italic else "") + f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>'
    return f'<w:r><w:rPr>{props}</w:rPr><w:t xml:space="preserve">{esc(text)}</w:t></w:r>'


def lead_bold(text, lead):
    assert text.startswith(lead), (lead, text[:40])
    return run(lead, bold=True) + run(text[len(lead):])


def box_para(runs, after=GAP, left=60, hanging=0, keep_next=False, jc="both", tab=None):
    ind = f'<w:ind w:left="{left}" w:right="60"' + (f' w:hanging="{hanging}"' if hanging else "") + "/>"
    tabs = f'<w:tabs><w:tab w:val="left" w:pos="{tab}"/></w:tabs>' if tab else ""
    xml = (f'<w:p {NS}><w:pPr><w:pStyle w:val="Cuerpodeltexto1"/>' + ("<w:keepNext/>" if keep_next else "")
           + f'<w:pBdr>{BORDER}</w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="auto"/>{tabs}'
           + f'<w:spacing w:before="0" w:after="{after}" w:line="240" w:lineRule="auto"/>{ind}<w:jc w:val="{jc}"/>'
           + f'<w:rPr><w:color w:val="000000"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:pPr>{runs}</w:p>')
    return parse_xml(xml)


def heading(text):
    xml = (f'<w:p {NS}><w:pPr><w:pStyle w:val="Cuerpodeltexto1"/><w:keepNext/><w:keepLines/>'
           '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="7"/></w:numPr>'
           '<w:shd w:val="clear" w:color="auto" w:fill="auto"/><w:tabs><w:tab w:val="left" w:pos="851"/></w:tabs>'
           '<w:spacing w:before="280" w:after="120" w:line="240" w:lineRule="auto"/><w:ind w:left="851" w:hanging="567"/><w:jc w:val="left"/>'
           '<w:rPr><w:b/><w:bCs/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:pPr>'
           + run(text.strip(), bold=True, size=22) + "</w:p>")
    return parse_xml(xml)


def gap_paragraph():
    return parse_xml(f'<w:p {NS}><w:pPr><w:spacing w:before="0" w:after="0" w:line="120" w:lineRule="exact"/></w:pPr></w:p>')


class Body:
    """Acumula bloques de una caja; el ultimo parrafo cierra con espacio 0."""

    def __init__(self):
        self.items = []

    def p(self, text):
        self.items.append(("p", run(text)))
        return self

    def prun(self, runs):
        self.items.append(("p", runs))
        return self

    def sub(self, text):
        self.items.append(("sub", run(text, bold=True)))
        return self

    def bullets(self, texts, bold_lead=None):
        for t in texts:
            lead = None
            if bold_lead:
                lead = next((l for l in bold_lead if t.startswith(l)), None)
            self.items.append(("bul", (run("•") + "<w:r><w:tab/></w:r>" + (lead_bold(t, lead) if lead else run(t)))))
        return self

    def numbered(self, texts):
        for i, t in enumerate(texts, 1):
            self.items.append(("num", run(f"{i}.") + "<w:r><w:tab/></w:r>" + run(t)))
        return self

    def build(self):
        out = []
        n = len(self.items)
        for i, (kind, runs) in enumerate(self.items):
            last = i == n - 1
            nxt = self.items[i + 1][0] if not last else None
            after = 0 if last else (60 if kind in ("bul", "num") and nxt == kind else GAP)
            if kind == "sub":
                out.append(box_para(runs, after=60, keep_next=True, jc="left"))
            elif kind in ("bul", "num"):
                out.append(box_para(runs, after=after, left=420, hanging=360, tab=420))
            else:
                out.append(box_para(runs, after=after))
        return out


def section(title, body, tables=None):
    return [heading(title)] + body.build()


# ---------------------------------------------------------------- contenido
def contenido():
    B = {}

    B["Título"] = Body().p("Efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de expedientes técnicos")

    s = "Resumen del proyecto"
    B["Resumen del proyecto de tesis"] = Body().p(T(s, 0, 0, 1)).p(T(s, 0, 2, 6)).p(T(s, 0, 7, 10))

    B["Palabras clave"] = Body().p(SECTIONS["Palabras clave"][0])

    B["Justificación del proyecto"] = Body()
    for p in SECTIONS["Justificación"]:
        B["Justificación del proyecto"].p(p)

    nat, intl = SECTIONS["Antecedentes"]
    nat_parts = re.split(r" (?=Huamán Tapia y Salinas|Ballena Rodríguez analizó|Enriquez Pacheco estudió)", nat.replace("En el ámbito nacional, ", "", 1))
    intl_parts = re.split(r" (?=Sun, Luo y Li proponen|Lee, Ji y Ostwald organizan|Zhang y sus coautores|Beach y sus coautores|Iwaszenko, Czaja y Kozłowski documentan)", intl.replace("En el ámbito internacional, ", "", 1))
    assert len(nat_parts) == 4 and len(intl_parts) == 6
    ant = Body().sub("Antecedentes nacionales")
    for t in nat_parts: ant.p(t)
    ant.sub("Antecedentes internacionales")
    for t in intl_parts: ant.p(t)
    B["Antecedentes del proyecto"] = ant

    h0, h1 = SECTIONS["Hipótesis"]
    h1s = sents(h1)
    assert len(h1s) == 4
    hs = sents(h0)
    B["Hipótesis del trabajo"] = (Body().sub("Hipótesis principal (tiempo humano neto)").p(hs[0]).p(hs[1])
                                  .sub("Hipótesis de revisión profunda").p(h1s[0]).p(h1s[1])
                                  .sub("Hipótesis de calidad").p(h1s[2]).p(h1s[3]))

    B["Objetivo general"] = Body().p(SECTIONS["Objetivo general"][0])
    B["Objetivos específicos"] = Body().bullets([T("Objetivos específicos", 0, i) for i in range(4)])

    m = "Metodología"
    met = (Body()
           .sub("Enfoque y diseño de la investigación").p(T(m, 0, 0, 2))
           .sub("Unidad de análisis, población y muestra").p(T(m, 0, 3)).p(T(m, 1, 0, 1))
           .bullets(["Inclusión: " + T(m, 1, 2), "Exclusión: " + T(m, 1, 3)], bold_lead=["Inclusión:", "Exclusión:"])
           .p(T(m, 1, 4, 5))
           .sub("Procedimiento experimental").p(T(m, 1, 6, 7)).p("Se compararán tres modalidades de revisión:")
           .bullets([T(m, 2, 0), T(m, 2, 1), T(m, 2, 2)], bold_lead=["La modalidad manual", "La modalidad solo por reglas", "La modalidad híbrida"])
           .p(T(m, 2, 3, 4)).p(T(m, 2, 5, 7)).p(T(m, 2, 8, 10))
           .sub("Variables e indicadores").p(T(m, 3, 0, 3)).p(T(m, 3, 4, 6)).p(T(m, 3, 7))
           .p("Los indicadores de calidad y trazabilidad serán:")
           .bullets([T(m, 4, 4), T(m, 4, 5), T(m, 4, 6)])
           .p(T(m, 4, 7, 8))
           .sub("Verdad de referencia, técnica e instrumentos").p(T(m, 4, 0, 1))
           .p("La técnica será observación estructurada. Los instrumentos serán:")
           .bullets(["Ficha de registro de tiempos.", "Ficha de reglas.", "Ficha de verdad de referencia.", "Registro de trazabilidad."])
           .sub("Análisis estadístico").p(T(m, 5, 0, 1))
           .numbered([T(m, 5, 2), T(m, 5, 3), T(m, 5, 4), T(m, 5, 5, 6), T(m, 5, 7)]))
    B["Metodología de investigación"] = met

    u = "Uso de los resultados y contribuciones"
    B["Uso de los resultados y contribuciones del proyecto"] = Body().p(T(u, 0, 0, 1)).p(T(u, 0, 2, 3))

    def strip_lead(t):
        t = re.sub(r"^En (?:el plano )?[^,]+, ", "", t)
        return t[0].upper() + t[1:]
    im = "Impactos esperados"
    imp = sents(SECTIONS[im][0])
    B["Impactos esperados"] = (Body().sub("Impactos en ciencia y tecnología").p(strip_lead(imp[0]))
                               .sub("Impactos económicos").p(strip_lead(imp[1]))
                               .sub("Impactos sociales").p(strip_lead(imp[2]))
                               .sub("Impactos ambientales").p(strip_lead(imp[3]))
                               .p(imp[4]))

    r = "Recursos necesarios"
    B["Recursos necesarios"] = (Body()
                                .sub("Infraestructura").p(T(r, 0, 0))
                                .sub("Equipos").bullets([T(r, 1, 0), T(r, 1, 1)])
                                .sub("Tecnología").p(T(r, 1, 2, 4))
                                .sub("Recurso humano").p(T(r, 0, 1))
                                .sub("Consideraciones éticas y de acceso").p(T(r, 0, 2, 3)).p(T(r, 0, 4, 5)))

    loc = sents(SECTIONS["Localización del proyecto"][0])
    B["Localización del proyecto"] = Body().p(loc[0]).p(" ".join(loc[1:]))
    return B


ITALICS = {
    "Ballena": ["Factores determinantes de la calidad del expediente técnico del Programa Nacional de Saneamiento Urbano, Perú 2017-2019"],
    "Beach": ["Advanced Engineering Informatics, 59"],
    "Cabrera": ["Automatización de procesos en las fases de diseño y documentación de expedientes técnicos utilizando VDC/BIM y programación visual"],
    "Chen": ["BGE M3-Embedding"],
    "Cohen": ["Educational and Psychological Measurement, 20"],
    "Contraloría": ["Contraloría alerta sobre deficiencias en expediente técnico para puente en Moho"],
    "Cureton": ["Psychometrika, 21"],
    "Efron": ["An introduction to the bootstrap"],
    "Enriquez": ["Propuesta de un modelo para evaluar las deficiencias de la gestión de proyectos de obras viales en la etapa del desarrollo de expedientes técnicos en la región Puno"],
    "Friedman": ["Journal of the American Statistical Association, 32"],
    "Hernández": ["Metodología de la investigación"],
    "Hevner": ["MIS Quarterly, 28"],
    "Holm": ["Scandinavian Journal of Statistics, 6"],
    "Huamán": ["Propuesta de gestión de la información para mejorar la eficiencia en la formulación de los expedientes técnicos en una unidad ejecutora de la administración pública"],
    "Iwaszenko": ["Applied Sciences, 16"],
    "Lee": ["Automation in Construction, 185"],
    "Lewis": ["Advances in Neural Information Processing Systems, 33"],
    "Ollama": ["API reference"],
    "Peffers": ["Journal of Management Information Systems, 24"],
    "pgvector": ["pgvector"],
    "Qwen": ["Qwen2.5 technical report"],
    "Sokolova": ["Information Processing and Management, 45"],
    "Sun": ["Proceedings of the 31st International Conference on Computational Linguistics"],
    "Universidad": ["Reglamento del registro, presentación y dictamen de los proyectos de tesis de pregrado"],
    "Wilcoxon": ["Biometrics Bulletin, 1"],
    "Zhang": ["Automation in Construction, 146"],
}


def reference_runs(text):
    key = next(k for k in ITALICS if text.startswith(k))
    start = text.index(")") + 1
    spans = []
    for sub in ITALICS[key]:
        i = text.index(sub, start)
        spans.append((i, i + len(sub)))
    out, pos = "", 0
    for a, b in sorted(spans):
        out += run(text[pos:a]) + run(text[a:b], italic=True)
        pos = b
    return out + run(text[pos:])


def references_box():
    refs = sorted(base.REFERENCES, key=lambda t: t.lower())
    out = []
    for i, t in enumerate(refs):
        out.append(box_para(reference_runs(t), after=0 if i == len(refs) - 1 else 100, left=567, hanging=507, jc="left"))
    return out


def keep(el):
    ppr = el.find(qn("w:pPr"))
    if ppr.find(qn("w:keepNext")) is None:
        style = ppr.find(qn("w:pStyle"))
        ppr.insert(1 if style is not None else 0, parse_xml(f'<w:keepNext {NS}/>'))
        ppr.insert(2 if style is not None else 1, parse_xml(f'<w:keepLines {NS}/>'))
    return el


def restyle_table(tbl_el, doc, widths_cm, align):
    """Anchos que calzan con la caja de texto (16 cm), primera columna a la izquierda,
    cifras a la derecha, filas sin partir y la tabla completa en una sola pagina."""
    from docx.table import Table
    from docx.shared import Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH as A
    table = Table(tbl_el, doc)
    table.autofit = False
    grid = tbl_el.find(qn("w:tblGrid"))
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths_cm):
        gc.set(qn("w:w"), str(int(w * 567)))
    mapping = {"l": A.LEFT, "c": A.CENTER, "r": A.RIGHT}
    for ri, row in enumerate(table.rows):
        trpr = row._tr.get_or_add_trPr()
        trpr.append(parse_xml(f'<w:cantSplit {NS}/>'))
        if ri == 0:
            trpr.append(parse_xml(f'<w:tblHeader {NS}/>'))
        for ci, cell in enumerate(row.cells):
            cell.width = Cm(widths_cm[ci])
            for p in cell.paragraphs:
                p.alignment = A.CENTER if ri == 0 else mapping[align[ci]]
                p.paragraph_format.keep_with_next = ri < len(table.rows) - 1
                p.paragraph_format.space_before = Cm(0.05)
                p.paragraph_format.space_after = Cm(0.05)
                if align[ci] == "l" and ri > 0:
                    p.paragraph_format.left_indent = Cm(0.1)
    return tbl_el


def main():
    doc = Document(TEMPLATE)
    body = doc.element.body
    tables = [deepcopy(c) for c in body if c.tag == qn("w:tbl")]
    title = deepcopy(doc.paragraphs[0]._p)
    sect = body.find(qn("w:sectPr"))
    for child in list(body):
        if child is not sect:
            body.remove(child)

    def add(el):
        sect.addprevious(el)

    # Titulo del documento (sin "FORMATO 1")
    title.find(qn("w:pPr")).insert(0, parse_xml(f'<w:spacing {NS} w:before="0" w:after="200"/>'))
    add(title)

    B = contenido()
    order = ["Título", "Resumen del proyecto de tesis", "Palabras clave", "Justificación del proyecto", "Antecedentes del proyecto",
             "Hipótesis del trabajo", "Objetivo general", "Objetivos específicos", "Metodología de investigación",
             "Uso de los resultados y contribuciones del proyecto", "Impactos esperados", "Recursos necesarios", "Localización del proyecto"]
    for name in order:
        for el in section(name, B[name]):
            add(el)
    add(heading("Referencias"))
    for el in references_box():
        add(el)

    add(heading("Cronograma de actividades"))
    crono = sents(" ".join(SECTIONS["Cronograma de actividades"]))
    cb = Body().p(" ".join(SECTIONS["Cronograma de actividades"]))
    for el in cb.build(): add(keep(el))
    add(keep(gap_paragraph())); add(restyle_table(tables[0], doc, [8.2, 1.95, 1.95, 1.95, 1.95], "lcccc"))

    add(heading("Presupuesto"))
    pb = Body().p(" ".join(SECTIONS["Presupuesto"]))
    for el in pb.build(): add(keep(el))
    add(keep(gap_paragraph())); add(restyle_table(tables[1], doc, [6.4, 2.2, 2.6, 2.0, 2.8], "lcrcr"))

    for out in OUTPUTS:
        out.parent.mkdir(parents=True, exist_ok=True)
        doc.save(out)
        print("guardado", out)


if __name__ == "__main__":
    main()
