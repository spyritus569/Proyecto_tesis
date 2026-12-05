from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

root=Path(r'E:\01_Corporativo_Dhyrium\Proyectos_Alternos\dhyrium_research')
source=root/'01_exploracion-tema/05_informes/2026-10-29-perfil-fie-ia-productividad-hasta-metodologia.docx'
target=root/'01_exploracion-tema/05_informes/2026-11-27-perfil-fie-ia-arquitectura-produccion.docx'
doc=Document(source)
old={}; current=None
for p in doc.paragraphs:
    if p.text.startswith('VI. Antecedentes del proyecto'): current='antecedentes'; old[current]=[]; continue
    if p.text.startswith('VII. Marco teórico'): current=None
    if p.text.startswith('XI. Referencias'): current='referencias'; old[current]=[]; continue
    if current and p.text.strip(): old[current].append(p.text)
body=doc._element.body
for child in list(body):
    if child.tag != qn('w:sectPr'): body.remove(child)

def para(t='',bold=False,center=False,heading=False):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after=Pt(5); p.paragraph_format.line_spacing=1.15
    if heading: p.paragraph_format.keep_with_next=True; p.paragraph_format.space_before=Pt(8)
    r=p.add_run(t); r.bold=bold; r.font.name='Times New Roman'; r.font.size=Pt(11)
    return p
def sec(t): para(t,True,heading=True)
def sub(t): para(t,True,heading=True)

para('PERFIL DE PROYECTO DE TESIS',True,True)
sec('I. Aspectos generales')
para('1. Título: Inteligencia artificial generativa y productividad laboral en la revisión de consistencia entre memoria y planos de arquitectura: enfoque de función de producción.')
para('2. Línea propuesta: Adopción de tecnologías digitales e IA, productividad, empleo, ingresos e informalidad. Denominación institucional pendiente de confirmación.')
para('3. Sub línea: pendiente de confirmación con la Escuela Profesional, asesor o SIGIU.')
sec('II. Resumen del proyecto de tesis')
para('Pendiente de redacción.')
sec('III. Palabras claves (Keywords)')
para('Inteligencia artificial generativa; productividad laboral; función de producción; consistencia documental; expedientes técnicos.')
sec('IV. Planteamiento del problema')
para('La revisión de expedientes técnicos exige trabajo especializado para contrastar información contenida en memorias descriptivas y planos. En arquitectura, diferencias de áreas, nombres o códigos de ambientes y niveles pueden requerir aclaración y corrección antes de la aprobación técnica. La cantidad revisada y el tiempo empleado no describen por sí solos la calidad del servicio, pues una revisión rápida puede omitir discrepancias o generar observaciones incorrectas. Las comprobaciones y la criticidad aplicables deberán acordarse con el especialista según los documentos elegibles.')
para('La inteligencia artificial generativa puede asistir la consulta, extracción y comparación de información documental. Brynjolfsson, Li y Raymond (2025) analizaron una herramienta de IA en tareas de atención al cliente mediante productividad por hora e indicadores de calidad; Noy y Zhang (2023) evaluaron tiempo y calidad en tareas de redacción. Estos antecedentes no miden expedientes de arquitectura ni permiten trasladar sus resultados a una consultora de Puno. Desde la microeconomía, la revisión puede analizarse como producción de un servicio que combina trabajo y recursos digitales bajo una tecnología determinada, con una calidad verificable (Qu et al., 2018; Ramos Colque, 2023).')
para('Según información proporcionada para formular este perfil, podrían participar entre tres y cinco revisores, existirían más de quince expedientes y sería posible registrar tiempos y contar con un especialista. Estas cifras describen disponibilidad preliminar comunicada, no una muestra auditada. Antes del estudio se requiere confirmar cuántos expedientes históricos tienen memoria y planos de arquitectura completos, versiones compatibles y comprobaciones comparables; la existencia de equipos de distinta capacidad tampoco demuestra variación identificable del capital digital.')
para('La investigación propone comparar la revisión manual con la revisión asistida por IA usando lotes de comprobación de consistencia previamente delimitados y una referencia independiente. El análisis principal considerará productividad laboral, tiempo y calidad. Una función Cobb-Douglas reducida se evaluará solo si el diagnóstico muestra que el producto y los insumos presentan variación suficiente; no se presupone una elasticidad de capital ni una ganancia de productividad.')
sub('Problema general')
para('¿Cómo se relaciona la asistencia de inteligencia artificial generativa con la productividad laboral en la revisión de consistencia entre memoria y planos de arquitectura de expedientes técnicos de una consultora de Puno, desde un enfoque de función de producción?')
sub('Problemas específicos')
para('1. ¿Cómo medir el producto de revisión, las horas efectivas, la cobertura y la calidad mediante lotes de comprobaciones de consistencia entre memoria y planos de arquitectura?')
para('2. ¿Qué diferencias presentan la productividad laboral, el tiempo y la calidad entre las revisiones manuales y las asistidas por inteligencia artificial generativa de lotes comparables?')
para('3. ¿En qué condiciones de medición y variación de los datos es posible estimar una función de producción reducida que relacione producto, trabajo y condición de asistencia?')
para('4. ¿Cómo difiere el costo observado por comprobación correcta entre condiciones, si se cuenta con costos comparables y autorizados?')
sec('V. Justificación del proyecto')
para('La justificación teórica reside en aplicar la teoría microeconómica de la producción a un servicio profesional de revisión documental. Identificar un producto validado, trabajo, recursos digitales y tecnología permite discutir la productividad laboral en términos económicos. El modelo Cobb-Douglas se considera una forma funcional que deberá justificarse y contrastarse con la información disponible, no un resultado predeterminado.')
para('En el plano metodológico, la propuesta desarrolla un registro estructurado de lotes, horas, comprobaciones y calidad frente a una referencia especialista. La comparación de las condiciones manual y asistida requiere asignación aleatoria previa cuando sea viable, balance por revisor y complejidad, y registro de la familiaridad con los expedientes. La interpretación causal dependerá del diseño efectivamente aplicado, del cumplimiento y de la comparabilidad de los lotes.')
para('En términos prácticos, la consultora podría contar con información agregada sobre tiempos, cobertura y detección de discrepancias en arquitectura. La justificación económica se complementa con una comparación del costo observado por comprobación correcta cuando se autoricen costos laborales y digitales; no supone ahorros ni reemplaza el análisis de calidad. La decisión técnica y normativa seguirá a cargo del especialista.')
sec('VI. Antecedentes del proyecto')
for t in old['antecedentes']:
    para(t, t in ['Antecedentes internacionales','Antecedentes nacionales y de Ingeniería Económica'], heading=t in ['Antecedentes internacionales','Antecedentes nacionales y de Ingeniería Económica'])
sec('VII. Marco teórico')
sub('7.1. Teoría microeconómica de la producción de servicios')
para('La función de producción representa la relación técnica entre cantidades de insumos y el producto que puede obtenerse bajo determinadas condiciones tecnológicas. En un servicio profesional el producto no es necesariamente un bien físico: puede definirse como el resultado de comprobaciones documentales efectuadas con criterios verificables. En este estudio el objeto material es la pareja memoria–planos, mientras que el servicio producido es la revisión de comprobaciones de consistencia. La cantidad de páginas o discrepancias informadas no equivale por sí sola al producto validado (Cruz Lauracio, 2018; Brynjolfsson et al., 2025).')
para('La unidad de revisión propuesta es un lote previamente delimitado de comprobaciones aplicables a una memoria de arquitectura y sus planos correspondientes. Cada comprobación tendrá una respuesta esperada establecida o validada por un especialista. La cantidad de comprobaciones completadas correctamente constituye una medida candidata del producto; su validez depende de la cobertura, la detección de discrepancias, las falsas alertas y una regla de aceptación establecida antes del piloto. Los valores cero se conservarán en los indicadores descriptivos y en la comparación principal.')
sub('7.2. Trabajo, capital digital y tecnología')
para('El trabajo se mide mediante horas efectivas de revisión, con registro de inicio, fin, pausas y reproceso, y una delimitación previa de si incluye la validación especialista. El equipo y software forman parte de los recursos digitales; la diferencia de velocidad entre computadoras debe registrarse, pero no identifica por sí misma una cantidad homogénea de capital ni su elasticidad. Si cada revisor usa siempre su equipo, sus características pueden confundirse con las del revisor. La asistencia de IA se plantea como condición tecnológica de apoyo a extracción, consulta o contraste, bajo supervisión humana.')
para('La condición asignada y el uso efectivo son variables distintas. El acceso asignado previamente permite comparar la posibilidad de utilizar IA; restringir el análisis solo a quienes efectivamente la utilizaron podría seleccionar personas o lotes diferentes. El empleo de IA no implica sustitución completa del trabajo experto ni constituye por sí mismo un insumo de capital medido.')
sub('7.3. Productividad laboral y calidad')
para('La productividad laboral media relaciona producto y trabajo: PL = Y/L, donde Y es el número de comprobaciones correctas aceptadas y L las horas efectivas. Si el alcance de un lote se fija previamente, el tiempo para terminarlo, la cobertura y la calidad serán resultados centrales de la comparación. El cociente se interpretará junto con la detección de discrepancias y las falsas alertas, pues acertar en comprobaciones sin discrepancias no compensa necesariamente omitir errores relevantes (Noy y Zhang, 2023; Brynjolfsson et al., 2025).')
sub('7.4. Función Cobb-Douglas y condiciones de estimación')
para('Una forma conceptual aumentada puede expresarse como Y = A L^α K^β exp(δIA + θX + ε), donde L es trabajo, K un insumo digital mensurable, IA la condición asignada y X características previas del lote. Con Y, L y K positivos, su transformación logarítmica expresa ln(Y) = ln(A) + α ln(L) + β ln(K) + δIA + θX + ε. En esta forma, α y β son elasticidades condicionadas bajo los supuestos del modelo; δ representa una diferencia proporcional condicional para IA, aproximada por 100δ por ciento o exactamente 100[exp(δ) − 1] por ciento en la escala del resultado modelado. Estas interpretaciones no garantizan causalidad.')
para('La estimación completa exige producto positivo y variable, mediciones comparables y variación suficiente de cada insumo. Si el capital digital no varía o está confundido con el revisor, no se estimará su elasticidad. Si el producto es constante por fijar el alcance de cada lote, la regresión de producción puede no ser informativa. Cuando Y sea cero, no se aplicará el logaritmo ni se eliminarán silenciosamente esos casos; se reportarán y se elegirá una estrategia adecuada antes del análisis. El tamaño y la dependencia entre lotes del mismo expediente y revisor condicionan cualquier especificación.')
para('En un estudio de comparación, las horas pueden responder a la IA y a la dificultad de la tarea: por ello, incluirlas como control puede cambiar la pregunta y no estima necesariamente el efecto total de la condición de IA. La relación entre horas y producto puede estar confundida por dificultad no observada. En consecuencia, la comparación de tiempo y calidad se prioriza y cualquier Cobb-Douglas reducida tendrá carácter complementario y se interpretará con sus supuestos. Sin elasticidades identificables de todos los factores relevantes no se calcularán rendimientos a escala ni sustitución factorial.')
sub('7.5. Asignación de tecnología y costo-efectividad')
para('El contraste entre revisión manual y asistida será más informativo con lotes comparables y asignación aleatoria previa dentro de bloques factibles de revisor y complejidad. Se documentarán incumplimientos, familiaridad con expedientes y posibles efectos de aprendizaje. La aleatorización y su implementación, junto con la calidad de la referencia y la ausencia de sesgos importantes, condicionan la interpretación causal; registrar una alternancia por sí solo no la garantiza.')
para('La costo-efectividad relaciona el costo de un proceso con un resultado no monetario común. Si se autorizan datos observados, se comparará el costo laboral, digital, de verificación y de reproceso por comprobación correcta aceptada, considerando conjuntamente cobertura y detección de discrepancias. Este indicador no equivale a una optimización de factores ni prueba ahorro antes de medirlo (O’Connell et al., 2025).')
sec('VIII. Hipótesis de investigación')
sub('Hipótesis general')
para('En lotes comparables de arquitectura, la condición de revisión asistida por inteligencia artificial generativa presenta una productividad laboral distinta de la revisión manual, medida mediante comprobaciones correctas aceptadas por hora efectiva y evaluada junto con cobertura y calidad.')
sub('Hipótesis específicas')
para('HE1. En lotes comparables y de alcance definido, el tiempo efectivo de revisión difiere entre la condición manual y la condición asistida por inteligencia artificial generativa.')
para('HE2. La cobertura y los indicadores de calidad de revisión difieren entre la condición manual y la condición asistida por inteligencia artificial generativa.')
para('HE3. Si el producto y las horas presentan variación positiva suficiente y se cumplen los supuestos de la especificación, existe una asociación entre las horas efectivas y el producto de revisión validado, condicionada en la tecnología asignada y características previas del lote.')
para('HE4. Si se dispone de costos observados comparables, el costo por comprobación correcta aceptada difiere entre la condición manual y la condición asistida por inteligencia artificial generativa.')
sec('IX. Objetivo general y específicos')
sub('Objetivo general')
para('Analizar la relación entre la asistencia de inteligencia artificial generativa y la productividad laboral en la revisión de consistencia entre memoria y planos de arquitectura de expedientes técnicos de una consultora de Puno, desde un enfoque de función de producción.')
sub('Objetivos específicos')
para('OE1. Medir y comparar el tiempo efectivo de revisión de lotes comparables y de alcance definido bajo las condiciones manual y asistida por inteligencia artificial generativa.')
para('OE2. Medir y comparar la cobertura y la calidad de las comprobaciones de consistencia bajo ambas condiciones mediante una referencia validada por especialista.')
para('OE3. Evaluar la viabilidad de estimar una función de producción reducida y, si la variación y los supuestos lo permiten, estimar la asociación entre horas efectivas y producto de revisión validado, considerando condición de asistencia y características previas del lote.')
para('OE4. Comparar el costo observado por comprobación correcta aceptada entre condiciones, si se dispone de costos laborales, digitales, de verificación y de reproceso comparables y autorizados.')
sec('X. Metodología de investigación')
para('Pendiente de desarrollo y validación del diseño. Se propone un piloto cuantitativo con lotes de arquitectura, asignación aleatoria previa cuando sea viable, registro de tiempos y evaluación especialista. Los 3 a 5 revisores y más de 15 expedientes son disponibilidad preliminar comunicada, no muestra confirmada ni cálculo de potencia. El alcance fijo o tiempo fijo se decidirá tras el diagnóstico; se conservará el mismo criterio de calidad en ambas condiciones.')
sec('XI. Referencias')
for t in old['referencias']: para(t)
para('Cruz Lauracio, J. (2018). Análisis de la función Cobb-Douglas que mejor optimiza la productividad de la quinua orgánica en la región Puno [Tesis doctoral, Universidad Nacional del Altiplano]. Ejemplar local consultado.')
sec('XII. Uso de los resultados y contribuciones del proyecto')
para('Pendiente de desarrollo.')
sec('XIII. Cronograma de actividades')
para('Pendiente de definir según autorización y disponibilidad.')
sec('XIV. Presupuesto')
para('Pendiente de costeo con datos y cotizaciones verificables.')
sec('XV. Anexos')
para('Pendientes: matriz de consistencia, operacionalización y ficha de observación.')
doc.save(target)
print(target)
