"""Exporta el contenido del Word mediante ReportLab si Word no está disponible."""
from pathlib import Path
from io import BytesIO
from xml.sax.saxutils import escape
from docx import Document
from docx.table import Table as DocxTable
from docx.text.paragraph import Paragraph as DocxParagraph
from docx.oxml.ns import qn
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

base=Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont('ArticleRoman',r'C:\Windows\Fonts\times.ttf'))
pdfmetrics.registerFont(TTFont('ArticleBold',r'C:\Windows\Fonts\timesbd.ttf'))
pdfmetrics.registerFont(TTFont('ArticleItalic',r'C:\Windows\Fonts\timesi.ttf'))
doc=Document(base/'articulo-fie-datos-simulados.docx')
pdf=SimpleDocTemplate(str(base/'articulo-fie-datos-simulados.pdf'),pagesize=(17.4*cm,24.7*cm),leftMargin=1.8*cm,rightMargin=1.8*cm,topMargin=1.75*cm,bottomMargin=1.7*cm)
styles={
 'body':ParagraphStyle('body',fontName='ArticleRoman',fontSize=10,leading=12,spaceAfter=6,alignment=TA_JUSTIFY),
 'title':ParagraphStyle('title',fontName='ArticleBold',fontSize=16,leading=18,spaceAfter=8),
 'heading':ParagraphStyle('heading',fontName='ArticleBold',fontSize=11,leading=13,spaceBefore=7,spaceAfter=4,keepWithNext=True),
 'caption':ParagraphStyle('caption',fontName='ArticleItalic',fontSize=9,leading=11,spaceBefore=5,spaceAfter=3,alignment=TA_CENTER,keepWithNext=True),
 'small':ParagraphStyle('small',fontName='ArticleRoman',fontSize=8,leading=9,spaceAfter=2),
}
story=[]
for child in doc.element.body.iterchildren():
 if child.tag==qn('w:p'):
  p=DocxParagraph(child,doc); text=p.text.strip()
  if text:
   style='title' if p.style.name=='Title' else 'heading' if p.style.name.startswith('Heading') else 'caption' if text.startswith(('Figura ','Tabla ')) else 'small' if text.startswith(('Fuente:','[Nombre','Correspondencia:')) else 'body'
   story.append(Paragraph(escape(text).replace('\n','<br/>'),styles[style]))
  for blip in child.xpath('.//a:blip'):
   rid=blip.get(qn('r:embed')); blob=doc.part.related_parts[rid].blob
   img=Image(BytesIO(blob)); img._restrictSize(12.5*cm,7*cm); img.hAlign='CENTER';story.append(img)
 elif child.tag==qn('w:tbl'):
  table=DocxTable(child,doc)
  if len(table.columns)==3 and 'UNIVERSIDAD' in table.cell(0,1).text:
   root=base.parents[2]; logo1=Image(str(root/'tools/Logo_UNAP.png'),width=1.2*cm,height=1.2*cm);logo2=Image(str(root/'tools/logo12.png'),width=1.2*cm,height=1.2*cm)
   header=Table([[logo1,Paragraph('UNIVERSIDAD NACIONAL DEL ALTIPLANO<br/>Facultad de Ingeniería Económica<br/>Ejercicio académico para revisión docente',styles['caption']),logo2]],colWidths=[1.5*cm,10.8*cm,1.5*cm]);story.extend([header,Spacer(1,0.25*cm)])
  else:
   rows=[[Paragraph(escape(c.text),styles['small']) for c in r.cells] for r in table.rows]
   t=Table(rows,colWidths=[6.1*cm,3.7*cm,3.7*cm],repeatRows=1,hAlign='CENTER')
   t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dbe5ee')),('LINEBELOW',(0,0),(-1,0),.5,colors.HexColor('#6b7a86')),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),3),('TOPPADDING',(0,0),(-1,-1),3)]));story.append(t)
def footer(c,document):
 c.setFont('ArticleRoman',8);c.drawCentredString(8.7*cm,0.9*cm,f'EJERCICIO ACADÉMICO · DATOS SIMULADOS · {document.page}')
pdf.build(story,onFirstPage=footer,onLaterPages=footer)
print(base/'articulo-fie-datos-simulados.pdf')
