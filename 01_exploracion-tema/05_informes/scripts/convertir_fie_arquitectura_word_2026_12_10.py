from pathlib import Path
import re
from copy import deepcopy
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(r'E:\01_Corporativo_Dhyrium\Proyectos_Alternos\dhyrium_research')
SOURCE=ROOT/'01_exploracion-tema/05_informes/2026-12-05-proyecto-fie-ia-arquitectura-corregido.md'
TEMPLATE=ROOT/'01_exploracion-tema/05_informes/2026-11-27-perfil-fie-arquitectura-con-cuadros.docx'
OUTPUT=ROOT/'01_exploracion-tema/05_informes/2026-12-10-proyecto-fie-ia-arquitectura-version-word.docx'
doc=Document(TEMPLATE)
border_sample=next(p for p in doc.paragraphs if p.text.startswith('La revisión de expedientes técnicos exige'))
border=deepcopy(border_sample._p.pPr.find(qn('w:pBdr')))
body=doc._element.body
for child in list(body):
    if child.tag!=qn('w:sectPr'): body.remove(child)

M='http://schemas.openxmlformats.org/officeDocument/2006/math'
def el(tag): return OxmlElement('m:'+tag)
def group(tag,nodes):
    x=el(tag)
    for n in nodes: x.append(n)
    return x
def run(t):
    r=el('r'); x=el('t'); x.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); x.text=t; r.append(x); return r
symbols={'alpha':'α','beta':'β','gamma':'γ','delta':'δ','varepsilon':'ε','epsilon':'ε','mu':'μ','tau':'τ','theta':'θ','partial':'∂','times':'×','cdot':'·','le':'≤','ge':'≥','neq':'≠','approx':'≈','bar':'¯','ln':'ln ','exp':'exp ','mid':'|','in':'∈','sum':'∑','%':'%'}
class Math:
    def __init__(self,s): self.s=s; self.i=0
    def sequence(self,stop=None):
        out=[]
        while self.i<len(self.s):
            if stop and self.s[self.i]==stop: self.i+=1; break
            if self.s[self.i]=='}': self.i+=1; break
            a=self.atom()
            if a is None: continue
            sub=sup=None
            while self.i<len(self.s) and self.s[self.i] in '_^':
                op=self.s[self.i]; self.i+=1; val=self.argument()
                if op=='_': sub=val
                else: sup=val
            if sub is not None and sup is not None:
                x=el('sSubSup');x.append(group('e',[a]));x.append(group('sub',sub));x.append(group('sup',sup));a=x
            elif sub is not None:
                x=el('sSub');x.append(group('e',[a]));x.append(group('sub',sub));a=x
            elif sup is not None:
                x=el('sSup');x.append(group('e',[a]));x.append(group('sup',sup));a=x
            out.append(a)
        return out
    def argument(self):
        if self.i<len(self.s) and self.s[self.i]=='{': self.i+=1; return self.sequence('}')
        a=self.atom();return [a] if a is not None else []
    def atom(self):
        if self.i>=len(self.s): return None
        c=self.s[self.i]; self.i+=1
        if c=='{': return group('box',self.sequence('}'))
        if c=='\\':
            m=re.match(r'[A-Za-z]+|.',self.s[self.i:]);
            if not m:return run('\\')
            cmd=m.group(); self.i+=len(cmd)
            if cmd=='frac':
                n=self.argument(); d=self.argument(); f=el('f'); f.append(group('num',n));f.append(group('den',d));return f
            if cmd in ('left','right'): return None
            if cmd in (',',';',' ','quad','qquad'): return run('  ')
            return run(symbols.get(cmd,cmd))
        return run(c)
def insert_math(p,s):
    om=el('oMath')
    for n in Math(s).sequence(): om.append(n)
    p._p.append(om)
def append_text(p,s):
    for part in re.split(r'(\*\*.*?\*\*|\*[^*]+\*|\$[^$]+\$)',s):
        if not part:continue
        if part.startswith('$') and part.endswith('$'):insert_math(p,part[1:-1]);continue
        b=part.startswith('**') and part.endswith('**'); i=not b and part.startswith('*') and part.endswith('*')
        t=part[2:-2] if b else part[1:-1] if i else part
        t=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',t)
        r=p.add_run(t);r.bold=b;r.italic=i;r.font.name='Times New Roman';r.font.size=Pt(10.5)
def paragraph(text='',box=False,bold=False,center=False):
    p=doc.add_paragraph();p.paragraph_format.space_before=Pt(0);p.paragraph_format.space_after=Pt(0 if box else 5);p.paragraph_format.line_spacing=1.04;p.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    if box:p._p.get_or_add_pPr().append(deepcopy(border));p.paragraph_format.left_indent=Cm(.7)
    if bold:
        r=p.add_run(text);r.bold=True;r.font.name='Arial';r.font.size=Pt(10);p.paragraph_format.keep_with_next=True
    else:append_text(p,text)
    return p
def make_table(lines):
    rows=[[x.strip() for x in s.strip().strip('|').split('|')] for s in lines];rows=[rows[0]]+[r for r in rows[1:] if not all(re.fullmatch(r'[:\- ]+',c or '-') for c in r)]
    cols=len(rows[0]);t=doc.add_table(rows=0,cols=cols);t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=True
    borders=OxmlElement('w:tblBorders')
    for side in ('top','left','bottom','right','insideH','insideV'):
        edge=OxmlElement('w:'+side);edge.set(qn('w:val'),'single');edge.set(qn('w:sz'),'4');edge.set(qn('w:color'),'777777');borders.append(edge)
    t._tbl.tblPr.append(borders)
    for idx,vals in enumerate(rows):
        cells=t.add_row().cells
        if idx==0:
            trPr=t.rows[-1]._tr.get_or_add_trPr();trPr.append(OxmlElement('w:tblHeader'))
        for j,cell in enumerate(cells):
            p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=1.0
            append_text(p,vals[j] if j<len(vals) else '')
            for run_ in p.runs:run_.font.size=Pt(8 if cols>=5 else 9);run_.bold=idx==0 or run_.bold
    paragraph('')

lines=SOURCE.read_text(encoding='utf-8').splitlines(); n=0
while n<len(lines):
    line=lines[n].strip(); n+=1
    if not line or line=='---' or line.startswith('>') or line.startswith('# PERFIL'):continue
    if line.startswith('## '):paragraph(line[3:],bold=True);continue
    if line.startswith('### '):
        p=paragraph(line.lstrip('# ').strip(),box=True); [setattr(r,'bold',True) for r in p.runs];p.paragraph_format.keep_with_next=True;continue
    if line.startswith('#### '):
        p=paragraph(line.lstrip('# ').strip(),box=True);[setattr(r,'bold',True) for r in p.runs];p.paragraph_format.keep_with_next=True;continue
    if line.startswith('|'):
        buf=[line]
        while n<len(lines) and lines[n].strip().startswith('|'):buf.append(lines[n].strip());n+=1
        make_table(buf);continue
    if line.startswith('$$') and line.endswith('$$'):
        p=paragraph('',box=True,center=True);insert_math(p,line[2:-2]);continue
    line=re.sub(r'^- \*\*(Título|Línea|Sub Línea):\*\*\s*',r'\1: ',line)
    if line.startswith('- '):line='• '+line[2:]
    paragraph(line,box=True)
doc.save(OUTPUT)
print('OUTPUT',OUTPUT)
print('MATH',len(doc._element.xpath('.//m:oMath')))
print('TABLES',len(doc.tables))
