from copy import deepcopy
from pathlib import Path
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn

root=Path(r'E:\01_Corporativo_Dhyrium\Proyectos_Alternos\dhyrium_research')
template=Path(r'C:\Users\servidor\Downloads\perfil tesis FIE.docx')
content=root/'01_exploracion-tema/05_informes/2026-11-27-perfil-fie-ia-arquitectura-produccion.docx'
out=root/'01_exploracion-tema/05_informes/2026-11-27-perfil-fie-arquitectura-con-cuadros.docx'
d=Document(template); src=Document(content)
ps=d.paragraphs
sections={}; key=None
for p in src.paragraphs:
    t=p.text.strip()
    if t.startswith(('IV. ', 'V. ', 'VI. ', 'VII. ', 'VIII. ', 'IX. ', 'X. ', 'XI. ', 'XII. ')):
        key=t.split('.')[0]; sections[key]=[]; continue
    if key and t: sections[key].append((t, bool(p.runs and p.runs[0].bold)))

def set_text(p,text):
    for child in list(p._p):
        if child.tag != qn('w:pPr'): p._p.remove(child)
    r=p.add_run(text); r.font.name='Times New Roman'; r.font.size=Pt(11)

def replace_block(start,end,values):
    first=ps[start]._p; parent=first.getparent(); idx=parent.index(first)
    model=deepcopy(ps[21]._p)
    for p in ps[start:end]:
        node=p._p
        if node.getparent() is parent: parent.remove(node)
    for offset,(text,bold) in enumerate(values):
        node=deepcopy(model)
        for child in list(node):
            if child.tag != qn('w:pPr'): node.remove(child)
        parent.insert(idx+offset,node)
        from docx.text.paragraph import Paragraph
        p=Paragraph(node,d); r=p.add_run(text); r.font.name='Times New Roman'; r.font.size=Pt(11); r.bold=bold
        p.paragraph_format.space_after=Pt(0)

# Replace only content between each retained heading; paragraphs use the same
# border properties so adjacent paragraphs form a continuous frame in Word.
for start,end,key in [(154,169,'XI'),(130,152,'X'),(118,128,'IX'),(107,116,'VIII'),(81,105,'VII'),(49,79,'VI'),(39,47,'V'),(21,37,'IV')]:
    replace_block(start,end,sections[key])
set_text(ps[5], 'Inteligencia artificial generativa y productividad laboral en la revisión de consistencia entre memoria y planos de arquitectura: enfoque de función de producción.')
set_text(ps[8], 'Economía de la empresa y mercados.')
set_text(ps[11], 'Economía y desarrollo.')
set_text(ps[17], 'Inteligencia artificial generativa; productividad laboral; función de producción; consistencia documental; expedientes técnicos.')
for p in d.paragraphs:
    if not p.text.strip() and p._p is not ps[14]._p and p._p.pPr is not None:
        b=p._p.pPr.find(qn('w:pBdr'))
        if b is not None: p._p.pPr.remove(b)
set_text(ps[14], '\u00a0')
ps[14].paragraph_format.space_after=Pt(8)
d.save(out)
print(out)
