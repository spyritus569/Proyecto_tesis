# Revisión docente simulada — Proyecto FIE «IA generativa y productividad laboral en la revisión de expedientes de arquitectura, Puno 2027»

- **Documento revisado:** [2026-12-05-proyecto-fie-ia-arquitectura-corregido.md](2026-12-05-proyecto-fie-ia-arquitectura-corregido.md)
- **Criterios aplicados:** [2026-12-05-criterios-revision-cruz-lauracio.md](../00_criterios/2026-12-05-criterios-revision-cruz-lauracio.md) y calibración con `Proyecto_Rey_David_FINAL_.docx` (proyecto de función de producción de la misma línea/sublínea).
- **Evidencia contrastada:** las cuatro fichas `../02_antecedentes/2026-10-29-fichas-*.md`.
- **Fecha:** 2026-12-06. **Estado del perfil:** sigue `en exploración`. Esta revisión es una **simulación** del criterio docente; no es un dictamen institucional.

> Convención: **[C]** crítica (impide aprobar), **[M]** mayor (será observada con seguridad), **[m]** menor (forma o pulido). Las líneas citadas corresponden al archivo revisado.

---

## 1. Dictamen general

**Observado — aprobable tras levantar observaciones.** El tema es pertinente para Ingeniería Económica (sublínea Economía de la Empresa), es original en el contexto local, y el borrador muestra cuidado inusual en medición (producto validado, condición asignada frente a uso efectivo, ceros, pocos clústeres). La estructura formal ya se parece al proyecto de referencia.

Sin embargo, tiene **un problema de fondo en el núcleo teórico-empírico**: tal como está definido, el modelo Cobb-Douglas del primer objetivo no representa una relación de producción identificable, sino algo muy cercano a una identidad contable (ver 3.1). Además, el documento está tan lleno de condicionales («si es viable», «siempre que», «cuando sea posible») que un jurado lo leerá como **un proyecto que aún no sabe qué va a hacer**. Hay que pasar de un texto prudente a un diseño **comprometido**, dejando las contingencias en un apartado de limitaciones.

| Dimensión | Valoración | Comentario breve |
|---|---|---|
| Pertinencia y encaje FIE | Buena | Productividad laboral, función de producción y costos: núcleo microeconómico. |
| Coherencia título–problema–objetivo–hipótesis | Regular | El título no menciona la tarea real (consistencia memoria–planos) ni que es un caso de una consultora; el problema específico 1 (PE1) no incluye la IA. |
| Justificación teórica | Regular | Correcta pero delgada: falta teoría del cambio tecnológico y del trabajo; el vínculo producción–costos no está formalizado. |
| Identificación del modelo | Deficiente | Horas endógenas y $Y \le S$ por construcción (3.1). |
| Factibilidad | Incierta | Autorización, lectura de planos por la IA, confidencialidad y tamaño de muestra sin resolver. |
| Cumplimiento formal | Bueno con faltas | APA-7 (et al.), referencias sin DOI/URL, presupuesto vacío, planteamiento sin datos. |

---

## 2. Cumplimiento de los criterios formales del Dr. Cruz Lauracio

| Criterio | Estado | Evidencia / corrección |
|---|---|---|
| Máximo 15 hojas | Verificar | El archivo tiene unas 6 100 palabras con tablas; en Word quedará en el límite o lo superará. Recortar las frases evaluativas finales de cada antecedente («Este antecedente justifica…»). |
| Título con periodo y coherente | Parcial | Tiene periodo. No refleja la tarea medida (consistencia memoria–planos) y sugiere alcance regional («en Puno») cuando es **una** consultora. |
| Línea / sublínea oficial | Pendiente | Coincide con Rey David («Economía y Desarrollo» / «Economía de la Empresa y Mercado»); retirar la nota entre paréntesis una vez confirmada en SIGIU. |
| Resumen en un párrafo, ≤ 250 palabras | Cumple (185) | Pero sobran hedges: «se evaluará la viabilidad de estimar…», «condicionada a la autorización…». Debe enunciar resultados esperados concretos. |
| 4–6 palabras clave | Cumple | Cinco. |
| Planteamiento con datos e indicadores | **No cumple** [M] | [L29-L31](2026-12-05-proyecto-fie-ia-arquitectura-corregido.md#L29-L31) no tiene una sola cifra de contexto. La disponibilidad de 3–5 revisores es dato de método, no del problema. |
| Justificación directa | Cumple | Teórica, metodológica, práctica. |
| Antecedentes: objetivo + método + datos + resultados | Cumple en su mayoría | Ver 3.6 para precisiones frente a las fichas. |
| Sin revista ni título de tesis en la narrativa | Cumple | — |
| APA-7 estricto | **No cumple** [M] | Primeras citas con todos los autores (APA-7 usa «et al.» desde la primera cita con 3+ autores): Pastor-Merino et al., Qu et al., Brynjolfsson et al., Gambacorta et al., Dillon et al., O’Connell et al. (¡ocho autores!), Beach et al. |
| URL/DOI en todas las referencias | **No cumple** [M] | Faltan en Dillon et al. (2025), Noy y Zhang (2023), Nicholson y Snyder (2017) y Varian (2015). |
| Marco teórico: CP/LP, formas funcionales, PMe/PMg, elasticidad, homogeneidad/rendimientos, diagnóstico, costos | Parcial [M] | Las formas funcionales se mencionan pero no se desarrollan; homogeneidad y rendimientos solo se descartan; faltan etapas de la producción, pruebas de diagnóstico y el vínculo PMe–CVMe. |
| Hipótesis sin siglas ni autores | Cumple | Pero no son contrastables por exceso de condicionales (3.3). |
| Correspondencia 1 a 1 | Cumple formalmente | Pero OE1 y OE2 estiman el mismo parámetro $\delta$ (3.4). |
| Población, muestra y fuente | Parcial | Falta un tamaño de sesiones comprometido y la definición de «lote». |
| Método por objetivo específico | Cumple | Falta mencionar pruebas de diagnóstico y el método de inferencia concreto. |
| Anexos en tablas | Cumple | Agregar ficha de la matriz de referencia (tipología de comprobaciones). |
| Cronograma y presupuesto completos | **No cumple** [M] | Presupuesto íntegramente «por cotizar»; Rey David presenta montos concretos y total. El cronograma termina con «presentación del proyecto» en el IV trimestre de 2027 (debería ser el informe final). |

---

## 3. Observaciones de fondo

### 3.1. [C] El modelo Cobb-Douglas del OE1 no identifica una relación de producción

**Dónde:** [L111-L129](2026-12-05-proyecto-fie-ia-arquitectura-corregido.md#L111-L129), [L196-L200](2026-12-05-proyecto-fie-ia-arquitectura-corregido.md#L196-L200), HE1.

**Problema 1: el producto está acotado por la escala y es casi una identidad.** $Y$ = comprobaciones correctas y $S$ = comprobaciones elegibles del lote, de modo que $Y \le S$ siempre. Si el revisor termina el lote (alcance fijo):

$$Y = S \cdot \underbrace{\frac{Y}{S}}_{\text{tasa de acierto}} \quad\Rightarrow\quad \ln Y = \ln S + \ln(\text{tasa de acierto})$$

El coeficiente $\beta$ tenderá mecánicamente a 1 y no medirá ninguna «elasticidad de producción»: medirá que lotes más grandes tienen más ítems. HE1 («la escala se asocia positivamente con el producto») es verdadera por construcción y, por tanto, no aporta conocimiento.

**Problema 2: las horas son resultado, no insumo.** Con alcance fijo, el revisor trabaja hasta acabar; $L$ depende de $S$, de la dificultad del lote y de la IA. Condicionando en $S$, más horas significan **lote más difícil o revisor más lento**, por lo que $\alpha$ puede salir nulo o negativo sin contradecir la teoría. El propio texto lo admite («lectura asociativa»), pero entonces HE1 ($0<\alpha<1$) no tiene sustento teórico para ser contrastada. El pendiente «elegir alcance o tiempo fijo» de `pendientes.md` **no es un detalle operativo: decide si existe función de producción**.

**Cómo corregir (recomendación principal):** convertir las horas en un **insumo asignado** mediante sesiones de **tiempo fijo con niveles asignados aleatoriamente** (por ejemplo, tres duraciones a calibrar en el diagnóstico), con lotes suficientemente grandes para que nadie agote las comprobaciones ($Y < S$). Entonces:

- $L$ es exógeno por diseño → $\alpha$ tiene interpretación de elasticidad de producción de corto plazo, y $0<\alpha<1$ sí es una hipótesis teórica (ley de rendimientos marginales decrecientes: fatiga, comprobaciones fáciles primero).
- El factor fijo del corto plazo queda claro: el lote, el equipo y el capital humano del revisor.
- La IA entra como **cambio tecnológico**: neutral de Hicks (desplaza $A$ mediante $\delta$) o aumentador de trabajo (modifica la productividad de cada hora, contrastable con una interacción $IA \times \ln L$ si el tamaño lo permite).
- Se pueden graficar y discutir PT, PMe y PMg y las etapas de la producción, como pide el docente y como hace Rey David.

**Alternativa si la consultora exige alcance fijo:** reformular el OE1 como **función de requerimiento de trabajo** (inversa de la producción), con $\ln L$ como variable dependiente explicada por $\ln S$, la complejidad previa y la IA. Sigue siendo teoría de la producción (demanda condicionada de trabajo), pero cambia hipótesis, ecuación y lectura. **Lo que no es defendible es mantener a la vez alcance fijo y $\ln L$ como regresor exógeno.**

En ambos casos, definir $Y$ como **comprobaciones correctamente clasificadas** (consistente / inconsistente según la matriz), para que las falsas alertas reduzcan $Y$ y la «velocidad sin calidad» no infle el producto.

### 3.2. [M] Justificación teórica insuficiente para el componente de IA y la conexión con costos

El marco teórico explica bien la Cobb-Douglas, pero **no explica por qué la IA generativa debería elevar la productividad del trabajo en una tarea de verificación**. Un jurado de Economía preguntará: ¿qué teoría económica predice el signo de $\delta$? Faltan tres piezas:

1. **Cambio tecnológico en la función de producción:** progreso técnico neutral de Hicks frente a aumentador de trabajo, y la productividad total de factores como residuo. Esto da sentido económico a $\delta$ y a la interacción.
2. **Enfoque de tareas:** la IA automatiza o complementa tareas concretas (extracción, contraste) mientras el juicio profesional permanece humano. Predice ganancias en tareas rutinarias de cotejo y riesgo de errores en tareas fuera de la «frontera» del modelo, que es justamente la razón para medir calidad.
3. **Productividad en servicios profesionales:** los servicios intensivos en trabajo tienen bajo crecimiento de productividad (enfoque de Baumol); una tecnología que aumenta el producto por hora en servicios es económicamente relevante. Esto fortalece la justificación teórica.

**Vínculo producción–costos (indispensable para el OE3):** con salario por hora $w$, el costo variable laboral medio es la inversa de la productividad media:

$$CVMe_L = \frac{wL}{Y} = \frac{w}{PM_L}, \qquad CMg_L = \frac{w}{PMg_L}$$

Esta dualidad convierte el OE3 en la consecuencia económica del OE2: la IA reduce el costo unitario **solo si** el aumento de $PM_L$ compensa el costo digital incremental por comprobación. Hoy el apartado 7.4 tiene $CT = CF + CV$ y $CMe = C/Y$, pero no esta conexión, que es la que da unidad teórica a los tres objetivos.

> [!IMPORTANT]
> Las referencias del anexo 4.2 son **sugerencias para buscar y leer**; no deben entrar al texto sin ficha de lectura verificada (regla de `AGENTS.md`).

### 3.3. [M] Hipótesis no contrastables por condicionales

**Dónde:** [L153-L159](2026-12-05-proyecto-fie-ia-arquitectura-corregido.md#L153-L159).

- **HE1:** «…siempre que la función de producción sea estimable y se cumplan sus supuestos». Una hipótesis no puede incluir la condición de su propia verificación.
- **HE2:** mezcla superioridad en productividad con no inferioridad en calidad, ambas condicionadas. Es preferible una hipótesis de productividad y dejar la calidad como restricción explícita en el método (o como hipótesis aparte si se fija el margen).
- **HE3 es tautológica:** «menor costo… cuando el ahorro de tiempo supera los costos incrementales» es cierto por definición. Debe afirmar un resultado que pueda resultar falso.
- «Producto condicionado» es jerga no definida en el texto; el lector no sabe qué es.

**Propuesta de redacción (suponiendo el diseño de tiempo asignado de 3.1):**

- **HG:** La revisión asistida con inteligencia artificial generativa incrementa la productividad media del trabajo, medida en comprobaciones correctamente clasificadas por hora efectiva, respecto a la revisión manual en la consultora estudiada durante 2027.
- **HE1:** Las horas efectivas de revisión presentan una elasticidad de producción positiva y menor que la unidad, lo que evidencia productividad marginal decreciente del trabajo en el corto plazo.
- **HE2:** La revisión asistida con inteligencia artificial generativa desplaza positivamente la función de producción y eleva la productividad media del trabajo frente a la revisión manual, sin reducir la sensibilidad de detección de discrepancias por debajo del margen fijado con el especialista.
- **HE3:** El costo por comprobación correctamente clasificada es menor en la revisión asistida con inteligencia artificial generativa que en la revisión manual.

Las condiciones (autorización, variación, margen, precisión) van a «Limitaciones y criterios de decisión» dentro de la metodología.

### 3.4. [M] Coherencia entre problema, objetivos y título

- **El PE1/OE1 no menciona la IA**, aunque la ecuación incluye $\delta\,IA$; y el OE2 vuelve a estimar $\delta$. Hay superposición. Opciones: (a) OE1 = estimar la función de producción con la IA como desplazador (elasticidad + $\delta$); OE2 = comparar productividad media y calidad por condición asignada; OE3 = costos. O bien (b) seguir el patrón de Rey David: OE1 forma funcional, OE2 elasticidades y efecto de la IA, OE3 costo unitario.
- **Comparación de formas funcionales:** el docente la exige «cuando corresponda» y Rey David la convierte en objetivo. Si se adopta el diseño de tiempo asignado, comparar lineal, cuadrática y Cobb-Douglas sobre $L$ es natural y da contenido al OE1.
- **Título:** propuesta → *«Inteligencia artificial generativa y productividad laboral en la revisión de consistencia entre memoria descriptiva y planos de arquitectura de una consultora de Puno, 2027: enfoque de función de producción»*. Si la asignación aleatoria queda confirmada, puede usarse «Efecto de…» y nivel **explicativo**, que el docente prefiere frente a uno solo relacional (Rey David declara nivel «descriptivo y explicativo»).
- El periodo 2027 corresponde a las sesiones de revisión, no a la fecha de los expedientes (que son históricos). Aclararlo en población.

### 3.5. [M] Planteamiento del problema sin datos

El criterio pide indicadores concretos. Hoy el problema es plausible pero no está demostrado. Fuentes candidatas a **consultar y citar solo si contienen el dato** (no se ha verificado ninguna cifra aquí):

- Reportes de la Contraloría General de la República sobre obras paralizadas o con deficiencias atribuibles al expediente técnico (ámbito nacional/Puno).
- INEI: indicadores del sector construcción y servicios profesionales en Puno; encuestas de uso de TIC en empresas.
- Indicadores **internos y agregados** de la consultora (número de observaciones por expediente, rondas de levantamiento, días de demora), con autorización.
- Literatura sobre la proporción de tareas profesionales expuestas a IA generativa (ya existe la base de Peña Contreras para Perú).

Mover a la metodología la frase sobre 3–5 revisores y más de 15 expedientes ([L31](2026-12-05-proyecto-fie-ia-arquitectura-corregido.md#L31)), y retirar del primer párrafo la oración final que es justificación.

### 3.6. [M] Antecedentes: precisiones frente a las fichas y brecha débil

- **Gambacorta et al. (2024):** el borrador dice «ganancias estadísticamente significativas únicamente en el personal júnior»; la ficha solo registra «una respuesta mayor entre personal júnior» (pp. 6–7). **Verificar en el PDF** o rebajar la afirmación.
- **Noy y Zhang (2023):** las cifras (0,8 y 0,4 desviaciones estándar) provienen del documento de trabajo de marzo de 2023 que se leyó. Existe una versión publicada posterior; si se cita esa versión, verificar que las magnitudes y su métrica coincidan antes de mezclar referencia y cifras.
- **Cruz Lauracio (2018):** se cita para una afirmación teórica general («ampliamente utilizada en Ingeniería Económica»), pero **no hay ficha de lectura** en el repositorio. Leer y fichar; para afirmaciones teóricas, preferir manuales (Nicholson y Snyder; Varian).
- **Brecha:** «no se ha medido dentro de una consultora de Puno» es trivialmente cierto para cualquier tema. Reformular con base en la literatura: la evidencia experimental de IA generativa se concentra en **redacción, programación y atención al cliente**, donde un error tiene bajo costo; no hay mediciones en **verificación técnica de documentos de construcción**, donde el error tiene alto costo y por eso la productividad debe ajustarse por calidad. Esta es una brecha económica real.
- **Vacío de antecedentes:** ningún antecedente mide productividad o tiempos en revisión de expedientes técnicos o en servicios profesionales en Perú. Buscar en las colecciones UNA (Ingeniería Civil, Arquitectura, Economía) y en repositorios nacionales; si no existen, decirlo explícitamente como parte de la brecha.
- **Orden (calibración, no norma):** Rey David ordena locales → nacionales → internacionales y menciona «problema general» en cada antecedente; el borrador empieza por los internacionales. Cualquier orden es aceptable si se usa con coherencia; conviene preguntarlo al docente.

### 3.7. [M] Metodología: compromisos que faltan

1. **Definir «lote».** ¿Es un expediente completo, una parte o un conjunto de láminas y capítulos? Todo el diseño depende de esto.
2. **Tamaño concreto:** enunciar un diseño base, por ejemplo, $R$ revisores × $k$ lotes por revisor = $n$ sesiones, balanceado por condición y orden (ABBA o cuadrado latino). Con 3–5 revisores, decirlo honestamente: es un **estudio de caso experimental** con potencia limitada, no un «piloto». Llamar «piloto» a la tesis la debilita; el piloto son los tres expedientes de diagnóstico.
3. **Inferencia con pocos revisores:** está bien evitar errores agrupados asintóticos, pero hay que nombrar el método: **pruebas de aleatorización (permutación)**, coherentes con la asignación aleatoria. Para el conteo con ceros, usar como principal la estimación de Poisson por pseudo-máxima verosimilitud (media exponencial) y la versión logarítmica por MCO como contraste, no al revés.
4. **Pruebas de diagnóstico** (exigidas): normalidad de residuos, heterocedasticidad (Breusch-Pagan/White), especificación (RESET), multicolinealidad (FIV), y comparación de formas funcionales (criterios de información).
5. **Efectos de arrastre:** en un diseño intrarrevisor, usar la IA puede «entrenar» al revisor para sus sesiones manuales posteriores. Controlar el orden por diseño e incluir el periodo en el modelo.
6. **Confiabilidad de la matriz de referencia:** un solo especialista define la verdad. Recomendable un segundo especialista en una submuestra con índice de acuerdo (kappa).
7. **Familiaridad previa:** fijar una regla de exclusión si el revisor elaboró o revisó el expediente original (hoy solo se registra).
8. **Herramienta de IA y factibilidad técnica:** no se dice qué herramienta, versión ni protocolo de uso. Además, **no está demostrado que la IA lea las áreas y códigos de los planos** (PDF vectorial o escaneado, DWG). Esto debe verificarse en el diagnóstico y es un riesgo de factibilidad mayor.
9. **Confidencialidad:** si la consultora no autoriza enviar planos a servicios externos, la condición asistida desaparece. Prever una alternativa (anonimización, modelo local o plan empresarial con cláusula de no entrenamiento) y presupuestarla.
10. **Costos:** el costo del especialista que construye la matriz es costo **de la investigación**, no del proceso productivo; no debe entrar en $C$ salvo que la modalidad asistida requiera, en operación normal, una verificación adicional. Los soles constantes no son necesarios si todo ocurre en 2027; basta declararlo.

### 3.8. [M] Riesgo de superposición con la tesis de Ingeniería de Sistemas

La tesis de Sistemas elegida (2026-10-13) trabaja en **la misma consultora**, sobre **revisión documental de expedientes técnicos**, con revisores especialistas y diseño intrarrevisor en 2027. Un jurado o el sistema antiplagio pueden ver ambas como el mismo estudio. Se debe:

- Declarar explícitamente la diferencia de objeto (arquitectura, consistencia memoria–planos frente a Estudios Básicos), de intervención (herramienta de IA generativa de uso general frente a sistema propio con reglas y recuperación aumentada) y de pregunta (económica: producción y costos frente a eficiencia de un sistema).
- Verificar que los expedientes y los revisores no se compartan o, si se comparten, que no haya contaminación (revisores expuestos al sistema de Sistemas antes de las sesiones manuales FIE).
- Confirmar con el asesor la norma UNA sobre el uso de un mismo conjunto de datos en dos tesis.
- Revisar la carga en 2027: los mismos especialistas en dos protocolos simultáneos es un riesgo de factibilidad.

### 3.9. [m] Observaciones menores

- **Resumen:** sustituir «se evaluará la viabilidad de estimar» por «se estimará»; terminar con resultados esperados concretos (elasticidad del trabajo, diferencia de productividad media, diferencia de costo unitario) y no con condicionales.
- **APA en español:** el texto usa «y» y las referencias «&». Unificar según la plantilla (la adaptación al español usa «y»).
- **O’Connell et al.:** el título del artículo usa «Cost–benefit»; revisar la grafía exacta en el DOI.
- **Varian (2015) y Nicholson y Snyder (2017):** agregar URL/ISBN o enlace editorial, puesto que el docente exige URL/DOI en todas.
- **Cronograma:** desglosar por meses (Rey David) y cambiar la última actividad por «redacción y presentación del informe final/borrador de tesis».
- **Presupuesto:** completar con cotizaciones verificables (licencias con precio público, honorarios del especialista por hora acordados, movilidad, impresiones) y total. «Por determinar» será observado.
- **Anexo 3:** añadir una tabla con la tipología de comprobaciones (áreas, denominaciones, códigos de ambientes, niveles) que define $S$ y la matriz.
- **Variables:** en la matriz de consistencia, la productividad media $Y/L$ aparece como dependiente y $L$ como independiente; aclarar que $PM_L$ es indicador derivado del OE2 y no la dependiente de la regresión del OE1.

---

## 4. Anexos de la revisión

### 4.1. Lista de verificación para la siguiente versión

| # | Acción | Prioridad |
|---|---|---|
| 1 | Decidir tiempo asignado (recomendado) o alcance fijo y reescribir OE1/HE1/ecuación en consecuencia | C |
| 2 | Redefinir $Y$ como comprobaciones correctamente clasificadas y definir «lote» | C |
| 3 | Agregar al marco teórico: cambio tecnológico (Hicks/aumentador de trabajo), enfoque de tareas, productividad en servicios, etapas de la producción, formas funcionales y dualidad PMe–CVMe | M |
| 4 | Reescribir hipótesis sin condicionales; eliminar la tautología de HE3 | M |
| 5 | Resolver la superposición de $\delta$ entre OE1 y OE2 | M |
| 6 | Planteamiento con datos verificables y brecha reformulada | M |
| 7 | Verificar Gambacorta (júnior), versión de Noy y Zhang y fichar Cruz Lauracio (2018) | M |
| 8 | APA-7: «et al.» desde la primera cita; DOI/URL en las cuatro referencias incompletas | M |
| 9 | Metodología: tamaño base, permutación, Poisson PPML, diagnóstico, arrastre, kappa, regla de familiaridad | M |
| 10 | Diagnóstico técnico: ¿la herramienta lee los planos? Confidencialidad y alternativa | M |
| 11 | Declarar la diferenciación frente a la tesis de Sistemas y consultar la norma UNA | M |
| 12 | Presupuesto con montos verificables, cronograma mensual, retirar notas entre paréntesis, controlar 15 hojas | m |

### 4.2. Literatura teórica sugerida para buscar y fichar (no citar sin leer)

| Tema | Referencia sugerida a localizar | Uso previsto |
|---|---|---|
| Cambio tecnológico y residuo de productividad | Solow (1957), *Technical change and the aggregate production function*, Review of Economics and Statistics | Interpretar $A$ y $\delta$ como progreso técnico. |
| Enfoque de tareas | Acemoglu y Autor (2011), Handbook of Labor Economics; Acemoglu y Restrepo (2018/2019) sobre automatización y tareas | Predecir complementariedad IA–trabajo en verificación. |
| Productividad en servicios | Baumol (1967), *Macroeconomics of unbalanced growth*, American Economic Review | Justificar la relevancia económica de elevar el producto por hora en servicios profesionales. |
| Frontera irregular de la IA y calidad | Dell’Acqua et al. (2023), experimento con consultores (documento de trabajo de Harvard Business School) | Sustentar la medición conjunta de productividad y calidad. |
| Exposición ocupacional | Eloundou et al. (2024), *GPTs are GPTs*, Science | Contexto del problema; complementa a Peña Contreras. |
| Conteo con ceros y forma logarítmica | Santos Silva y Tenreyro (2006), *The log of gravity*, Review of Economics and Statistics | Justificar Poisson PPML frente a log-MCO. |

Todos los metadatos (año, volumen, DOI) deben confirmarse en Mendeley antes de usarse.

---

## 5. Veredicto para el tesista

El proyecto **tiene sentido y es defendible en la FIE**: el problema (productividad de un servicio profesional ante un cambio tecnológico) es económico, la medición es más rigurosa que la de muchas tesis aprobadas y el enfoque de producción y costos es el que el docente pidió. Lo que hoy impediría aprobarlo no es el tema, sino que **la ecuación central no mide lo que dice medir** y que el texto evita comprometerse con un diseño. Si se fijan las horas por diseño, se formaliza la teoría del cambio tecnológico y la dualidad producción–costos, y se convierten las hipótesis en afirmaciones refutables, el proyecto queda en condición de **aprobado con observaciones menores**.
