from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(r"E:\New folder\2026 dhyrium\dhyrium_research")
OUT = ROOT / "05_entregables" / "2026-10-12-articulo-docente-ia-productividad-documental.docx"
TITLE = "Efecto del uso asistido de inteligencia artificial generativa en la productividad laboral de la revisión documental de expedientes técnicos de una consultora de Puno, 2026"
INTRO = (ROOT / "01_exploracion-tema" / "05_informes" / "2026-10-12-introduccion-docente-ia-productividad-documental.md").read_text(encoding="utf-8").split("## Introducción\n\n", 1)[1].strip().split("\n\n")
REFS = [
"Beach, T. H., Hippolyte, J.-L., y Rezgui, Y. (2020). Towards the adoption of automated regulatory compliance checking in the built environment. Automation in Construction, 119, 103285. https://doi.org/10.1016/j.autcon.2020.103285",
"Brynjolfsson, E., Li, D., y Raymond, L. R. (2025). Generative AI at work. The Quarterly Journal of Economics, 140(2), 889-942. https://doi.org/10.1093/qje/qjae044",
"Koch, M., Manuylov, I., y Smolka, M. (2023). Artificial intelligence and firm-level productivity. Journal of Economic Behavior and Organization, 211, 208-231. https://doi.org/10.1016/j.jebo.2023.05.008",
"Noy, S., y Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. Science, 381(6654), 187-192. https://doi.org/10.1126/science.adh2586",
"Pastor-Merino, A., Martínez-Barbero, F. J., Vicente, M. R., y Domenech, J. (2026). Does AI boost firm productivity? A web scraping and LLMs approach. Telecommunications Policy, 50, 103138. https://doi.org/10.1016/j.telpol.2025.103138",
"Ramos Colque, D. R. (2019). Factores determinantes de la producción de trucha en la provincia de Chucuito, distrito de Juli, periodo 2019 [Tesis de pregrado, Universidad Nacional del Altiplano]. https://repositorio.unap.edu.pe/handle/20.500.14082/21000",
"Su, X. (2024). Construction contract risk identification based on knowledge-augmented language models. Computers in Industry, 158, 104082. https://doi.org/10.1016/j.compind.2024.104082",
"Vásquez Pari, M. L. (2025). Inteligencia Artificial en la Productividad de una empresa desarrolladora de software en la ciudad de Trujillo, 2025 [Tesis de maestría, Universidad Privada Antenor Orrego]. https://hdl.handle.net/20.500.12759/92452",
]

def font(run, size=11, bold=False, hidden=False):
    run.font.name = "Times New Roman"; run._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman"); run._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    run.font.size = Pt(size); run.bold = bold; run.font.hidden = hidden; run.font.color.rgb = RGBColor(0,0,0)

def para(doc, text, size=11, align=None, hidden=False, before=0, after=5, bold=False):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after); p.paragraph_format.line_spacing = 1.3
    if align is not None: p.alignment = align
    r = p.add_run(text); font(r, size=size, bold=bold, hidden=hidden); return p

def add_logos(header):
    table = header.add_table(rows=1, cols=2, width=Cm(16)); table.autofit = False
    left, right = table.cell(0, 0), table.cell(0, 1)
    left.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT; right.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    left.paragraphs[0].add_run().add_picture(str(ROOT/"tools"/"Logo_UNAP.png"), width=Cm(1.5))
    right.paragraphs[0].add_run().add_picture(str(ROOT/"tools"/"logo12.png"), width=Cm(1.5))

def main():
    doc = Document(); sec = doc.sections[0]; sec.page_width=Cm(21); sec.page_height=Cm(29.7); sec.top_margin=Cm(2.4); sec.bottom_margin=Cm(2.3); sec.left_margin=Cm(2.6); sec.right_margin=Cm(2.6)
    style=doc.styles["Normal"]; style.font.name="Times New Roman"; style._element.rPr.rFonts.set(qn("w:ascii"),"Times New Roman"); style._element.rPr.rFonts.set(qn("w:hAnsi"),"Times New Roman"); style.font.size=Pt(11)
    add_logos(sec.header)
    title=para(doc,TITLE,size=14,align=WD_ALIGN_PARAGRAPH.CENTER,after=8); title.runs[0].bold=True
    para(doc,"Artículo científico en preparación para discusión académica",size=10,align=WD_ALIGN_PARAGRAPH.CENTER,after=4)
    para(doc,"Autor: [Nombre del tesista]   |   Escuela Profesional de Ingeniería Económica   |   Universidad Nacional del Altiplano",size=9,align=WD_ALIGN_PARAGRAPH.CENTER,after=10)
    for label in ["Resumen", "Abstract"]:
        para(doc,label,size=11,hidden=True,after=0); para(doc,"Pendiente de redactar al concluir el estudio y disponer de resultados verificables.",size=10,hidden=True,after=0)
    h=para(doc,"Introducción",size=12,before=8,after=5); h.runs[0].bold=True
    for block in INTRO: para(doc,block,size=11,after=7)
    h=para(doc,"Referencias",size=12,before=9,after=4); h.runs[0].bold=True
    for ref in REFS: para(doc,ref,size=9,after=3)
    footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=footer.add_run("Versión docente y exploratoria | 2026"); font(r,8)
    OUT.parent.mkdir(parents=True,exist_ok=True); doc.save(OUT); print(OUT)
if __name__ == "__main__": main()
