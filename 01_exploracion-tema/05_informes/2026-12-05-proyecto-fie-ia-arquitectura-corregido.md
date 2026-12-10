# PERFIL DE PROYECTO DE TESIS (VERSIÓN CORREGIDA PARA NOTION)

> **Nota de estado (no forma parte del texto de la tesis):** documento `en exploración`, actualizado el 2026-12-10 para levantar las observaciones de la [revisión docente simulada](2026-12-06-revision-docente-proyecto-fie-ia-arquitectura.md) e incorporar las decisiones metodológicas registradas en `00_gestion/decisiones.md`. La versión anterior se conserva en `99_archivo/fie-ia-arquitectura/`. El panel de diez revisores, el inventario de quince expedientes y los montos del presupuesto quedan sujetos a la autorización escrita de la consultora y a la verificación del tesista.

---

## I. Aspectos generales

- **Título:** Efecto de la inteligencia artificial generativa en la productividad laboral de la revisión de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno, 2027: enfoque de función de producción
- **Línea:** Economía y Desarrollo
- **Sub Línea:** Economía de la Empresa y Mercado

---

## II. Resumen del proyecto de tesis

El proyecto tiene como objetivo determinar el efecto de la inteligencia artificial generativa en la productividad laboral de la revisión de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno durante 2027, desde el enfoque de la función de producción de corto plazo. La investigación es cuantitativa, aplicada y de nivel explicativo, con un diseño experimental intrasujeto que combina dos modalidades de revisión, manual y asistida, con tres duraciones de sesión asignadas aleatoriamente. Un panel de diez revisores especialistas evaluará doce sub-lotes funcionales cada uno, extraídos de doce expedientes de infraestructura educativa divididos en cuatro zonas, lo que suma 120 sesiones. El producto se medirá como el número de comprobaciones correctamente clasificadas frente a una matriz de referencia elaborada por un especialista independiente, y se registrarán las horas efectivas, la sensibilidad de detección, las falsas alertas y los costos laborales y digitales. Se estimará una función Cobb-Douglas mediante Poisson por pseudo-máxima verosimilitud con efectos de revisor, zona y periodo, se contrastará con las formas lineal y cuadrática, y la inferencia se apoyará en pruebas de aleatorización. Se espera obtener la elasticidad de producción de las horas de revisión, el desplazamiento de la función atribuible a la asistencia tecnológica, la diferencia de productividad media y de calidad entre modalidades, y el costo por comprobación correcta en cada modalidad.

---

## III. Palabras claves

Inteligencia artificial generativa; productividad laboral; función de producción Cobb-Douglas; costo unitario; expedientes técnicos de arquitectura.

---

## IV. Planteamiento del problema

La revisión de expedientes técnicos de arquitectura es un servicio intensivo en trabajo profesional. En él, el revisor contrasta la información de la memoria descriptiva con la de los planos: áreas, denominaciones y códigos de los ambientes, y niveles de piso. En la consultora estudiada, las discrepancias que no se detectan antes de la entrega reaparecen como observaciones de la entidad evaluadora y obligan a nuevas rondas de corrección, verificación y reenvío. Cada ronda consume horas de especialistas que no generan producto nuevo y retrasa la aprobación del expediente. El costo económico tiene dos componentes: las horas dedicadas a la revisión inicial y las horas perdidas por errores no detectados o por alertas falsas que obligan a verificar ítems correctos.

La inteligencia artificial generativa puede asistir en la lectura, extracción y cotejo de información documental. Sin embargo, la evidencia disponible sobre su efecto en la productividad proviene de tareas de redacción, programación y atención al cliente. En esas tareas, un error tiene un costo bajo y la calidad se evalúa con criterios distintos a los de una verificación técnica. En la consultora no existe una medición de cuántas comprobaciones correctas produce un revisor por hora en la modalidad manual y en la asistida. Tampoco se sabe cómo varía ese producto al aumentar la duración de la sesión, ni cuánto cuesta cada comprobación correcta en una y otra modalidad. Sin esa información, la decisión de adoptar la herramienta descansa en percepciones de rapidez y no en el producto validado por unidad de trabajo.

### Problema general

¿Cuál es el efecto de la inteligencia artificial generativa en la productividad laboral de la revisión de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno, 2027, desde el enfoque de función de producción?

### Problemas específicos

1. ¿Cuál es la elasticidad de producción de las horas efectivas de revisión en la función de producción de corto plazo de la revisión de consistencia entre memoria descriptiva y planos de arquitectura?
2. ¿Cuál es el efecto de la asistencia con inteligencia artificial generativa en el producto validado, la productividad media del trabajo y la calidad de detección de la revisión, frente a la revisión manual?
3. ¿Cómo difiere el costo por comprobación correctamente clasificada entre la revisión asistida con inteligencia artificial generativa y la revisión manual?

---

## V. Justificación del proyecto

En el plano teórico, la investigación aplica la teoría microeconómica de la producción y de los costos de corto plazo a un servicio profesional documental. Lo hace con un insumo trabajo cuya cantidad se asigna por diseño, lo que permite estimar la elasticidad de producción y la productividad marginal del trabajo sin la endogeneidad habitual de las horas en datos observacionales. Además, la asistencia tecnológica se trata como un desplazamiento de la función de producción, lo que permite contrastar si ese cambio técnico es neutral o aumentador de trabajo en una tarea de verificación.

En el plano metodológico, el estudio propone un protocolo replicable: un producto definido como comprobaciones correctamente clasificadas, que penaliza las falsas alertas; sub-lotes funcionales homogéneos; asignación aleatoria y balanceada de la modalidad y de la duración; y una matriz de referencia independiente. La inferencia mediante pruebas de aleatorización es adecuada para un panel reducido de revisores y puede aplicarse en otras empresas de servicios profesionales.

En el plano práctico, la consultora obtendrá evidencia sobre el producto por hora, la calidad de detección y el costo por comprobación correcta en cada modalidad. Con ello podrá decidir si adopta la herramienta bajo supervisión y cuánto tiempo conviene asignar a cada sesión de revisión, sin renunciar al criterio profesional del especialista.

---

## VI. Antecedentes del proyecto

### Antecedentes internacionales

Pastor-Merino et al. (2026) tuvieron como objetivo medir la adopción e intensidad de uso de inteligencia artificial y estimar su efecto en la productividad empresarial. Utilizaron datos de 62 525 empresas españolas activas con sitio web y registros financieros válidos en 2023, e integraron información extraída de sitios web y procesada con modelos de lenguaje con registros contables. Estimaron una función Cobb-Douglas aumentada mediante balance por entropía y variables instrumentales. Encontraron que las empresas adoptantes presentaron ventas entre 53 % y 55 % mayores y un valor agregado 48 % superior al de no adoptantes comparables. Una mayor intensidad de uso se asoció con primas de 74 % a 76 % en ventas y de hasta 67 % en valor agregado, y con un crecimiento anual de ventas entre 9 % y 13 % más rápido. El estudio sustenta incorporar la inteligencia artificial como término tecnológico dentro de una función Cobb-Douglas.

Qu et al. (2018) plantearon como objetivo comparar la productividad y su tendencia temporal entre empresas manufactureras inteligentes y convencionales en China. Emplearon datos anuales de 2011 a 2017 de empresas cotizadas, seleccionadas del programa piloto de manufactura inteligente y de acciones vinculadas a ese sector, tras excluir firmas con anomalías financieras. Midieron el producto mediante valor agregado industrial, el capital mediante activos fijos y el trabajo por número de empleados, y estimaron una función Cobb-Douglas con coeficientes variables mediante regresiones aparentemente no relacionadas. Mostraron que la manufactura inteligente elevó la eficiencia del factor trabajo y la productividad total de factores en sectores como tecnologías de la información, aunque el efecto no fue uniforme entre industrias.

Brynjolfsson et al. (2025) buscaron analizar el efecto de la introducción escalonada de un asistente de inteligencia artificial generativa en la productividad laboral en atención al cliente. Utilizaron datos de 5 172 agentes y aproximadamente tres millones de conversaciones, con el agente-mes como unidad principal. Estimaron diferencias en diferencias con efectos fijos de agente y tiempo y controles de antigüedad. La especificación preferida estimó 0,301 resoluciones adicionales por hora, aproximadamente 15,2 % sobre el promedio previo. El efecto fue heterogéneo según la experiencia y la habilidad, y se acompañó de métricas de duración, tasa de resolución y satisfacción. El estudio orienta la definición de un producto válido por hora con registro de calidad.

Noy y Zhang (2023) tuvieron como objetivo evaluar experimentalmente el efecto de la inteligencia artificial generativa en la productividad en tareas profesionales de redacción. Condujeron un experimento en línea preregistrado con 444 profesionales con educación superior que completaron dos tareas de escritura propias de su ocupación. Antes de la segunda tarea, asignaron aleatoriamente a la mitad acceso a ChatGPT, y pares de la misma ocupación evaluaron la calidad de forma ciega. Reportaron una reducción del tiempo de 0,8 desviaciones estándar y un aumento de la calidad de 0,4 desviaciones estándar, lo que respalda medir conjuntamente tiempo y calidad con asignación previa.

Gambacorta et al. (2024) se propusieron evaluar el efecto de un asistente de programación basado en modelos de lenguaje en la productividad laboral. Realizaron un experimento de campo de 12 semanas en 2023 en Ant Group con una muestra de 1 219 programadores: 335 en dos departamentos tratados y 884 en departamentos de control. Combinaron producción de código y registros de solicitudes y aceptación de sugerencias mediante emparejamiento por propensión y diferencias en diferencias. Reportaron un aumento promedio de 55 % en el código producido, con una respuesta mayor entre el personal júnior, y evidenciaron que el acceso a la herramienta no equivale a su uso efectivo.

Dillon et al. (2025) tuvieron como objetivo analizar cómo el acceso a herramientas de inteligencia artificial generativa integradas modifica la distribución del tiempo de trabajadores del conocimiento. Ejecutaron un experimento de campo de seis meses con 7 137 trabajadores de 66 empresas, con asignación aleatoria del acceso a una herramienta integrada en correo, reuniones y documentos, y midieron la actividad mediante telemetría. En la segunda mitad del periodo, los usuarios tratados dedicaron aproximadamente dos horas semanales menos al correo y redujeron el trabajo fuera de horario. No detectaron cambios en la cantidad o composición de las tareas ni midieron directamente el desempeño, lo que indica que liberar tiempo no equivale a elevar el producto validado.

O’Connell et al. (2025) buscaron evaluar el desempeño y el costo de desplegar modelos superficiales, de aprendizaje profundo y generativos en la clasificación de textos jurídicos. Utilizaron el conjunto CUAD-SL de 23 categorías de cláusulas contractuales y modelaron los costos de anotación, entrenamiento, alojamiento e inferencia en escenarios de uso bajo y alto. Reportaron una exactitud de 87,8 % para DeBERTa frente a 67,2 % para GPT-4 en la configuración evaluada, y mostraron que el costo relativo entre modelos varía con el volumen de uso. Su aporte es analizar el costo junto con la calidad.

Beach et al. (2020) tuvieron como objetivo identificar los obstáculos técnicos, comerciales y políticos para adoptar la comprobación automatizada de cumplimiento normativo en construcción y proponer una ruta de implementación. Emplearon una revisión del estado de la técnica, una encuesta industrial de 60 participantes, una consulta con 19 expertos y entrevistas de validación con seis representantes del sector en el Reino Unido. Los participantes consideraron factible y deseable la automatización con supervisión humana.

### Antecedentes nacionales y de Ingeniería Económica

Vásquez Pari (2025) tuvo como objetivo determinar el efecto de la inteligencia artificial en la productividad de una empresa desarrolladora de software en Trujillo. Trabajó con una muestra intencional de 30 proyectos: 15 sin inteligencia artificial, entre enero y julio de 2024, y 15 con ella, entre agosto de 2024 y febrero de 2025. Aplicó observación, revisión documental y encuesta bajo un diseño preexperimental de comparación antes y después, y reportó una reducción global del esfuerzo de 73,23 %. Al no asignar condiciones sobre unidades comparables, su diseño no separa el efecto tecnológico de los cambios de personal o complejidad entre periodos.

Peña Contreras (2026) se propuso estimar los efectos de la exposición ocupacional potencial a la inteligencia artificial generativa en las remuneraciones del empleo formal asalariado en el Perú. Utilizó microdatos de la Encuesta Nacional de Hogares de 2024 combinados con un índice de exposición ocupacional basado en tareas de la Organización Internacional del Trabajo. Analizó 5 216 trabajadores formales en la ecuación de resultados y 23 381 trabajadores urbanos en la ecuación de selección mediante el estimador de Heckman. Halló una asociación positiva entre mayor exposición y remuneraciones, concentrada en trabajadores con educación superior, empresas medianas y grandes, y edades de 25 a 54 años.

Ramos Colque (2023), en la Facultad de Ingeniería Económica de la Universidad Nacional del Altiplano, tuvo como objetivo analizar los factores determinantes de la producción de trucha en el distrito de Juli durante 2019. Aplicó encuestas y entrevistas a un censo de 62 productores y especificó una función Cobb-Douglas linealizada con la producción por cosecha como producto y las horas de mano de obra, el alimento, las ovas y las jaulas como factores. Destacó el trabajo y la alimentación como factores determinantes, con elasticidades de 0,5555 para horas de mano de obra y 0,6288 para alimento en la ecuación estimada.

Escalante Coaquira (2019), también en Ingeniería Económica de la Universidad Nacional del Altiplano, tuvo como objetivo identificar los factores que influyen en la producción de quinua orgánica en Salahuma Juntuma, Huancané, durante 2016–2017. Utilizó 37 observaciones de encuestas a productores, con el producto en kilogramos por hectárea y como insumos la mano de obra, la maquinaria, el abono, la semilla certificada y la tierra. Estimó una función Cobb-Douglas linealizada complementada con una evaluación de rentabilidad, y reportó un coeficiente de 0,5845 para maquinaria y un coeficiente de determinación de 0,8612.

En síntesis, la evidencia experimental sobre inteligencia artificial generativa y productividad se concentra en redacción, programación, atención al cliente y comunicación interna, mientras que las funciones de producción estimadas en la Facultad estudian actividades agropecuarias y acuícolas. No se han identificado mediciones en la verificación técnica de documentos de construcción, una tarea en la que el error tiene alto costo y en la que la productividad debe medirse ajustada por calidad. Tampoco se han identificado estimaciones con un insumo trabajo asignado experimentalmente. Esta investigación atiende ambos vacíos.

---

## VII. Marco teórico

### 7.1. Función de producción a corto y largo plazo

La función de producción expresa la cantidad máxima de producto que puede obtenerse con cantidades dadas de insumos y una tecnología determinada (Nicholson y Snyder, 2017; Varian, 2015). En el corto plazo, al menos un factor permanece fijo; en el largo plazo, todos los factores son variables. En el servicio estudiado, el corto plazo corresponde a una sesión de revisión en la que permanecen fijos el sub-lote asignado, el equipo de cómputo, la herramienta disponible y el capital humano del revisor, mientras varía el tiempo de trabajo efectivo. El largo plazo, en el que la consultora ajusta el número de revisores, la infraestructura y la tecnología adoptada, no forma parte del estudio.

La función de producción de corto plazo de la revisión se expresa como:

$$Y = f(L;\ S,\ T)$$

donde $Y$ es el producto validado, es decir, el número de comprobaciones correctamente clasificadas como consistentes o inconsistentes frente a la matriz de referencia; $L$ son las horas efectivas de revisión; $S$ es la escala documental del sub-lote, medida como el número de comprobaciones elegibles; y $T$ es la tecnología de revisión, manual o asistida. Como una clasificación incorrecta no suma al producto, las falsas alertas y las omisiones reducen $Y$.

### 7.2. Formas funcionales de la producción

La relación entre el producto y el trabajo puede representarse con distintas formas funcionales:

- **Lineal:** $Y = b_0 + b_1 L + \varepsilon$, con productividad marginal constante $b_1$.
- **Cuadrática:** $Y = b_0 + b_1 L + b_2 L^2 + \varepsilon$, con productividad marginal $b_1 + 2b_2 L$, decreciente si $b_2 < 0$.
- **Cúbica:** $Y = b_0 + b_1 L + b_2 L^2 + b_3 L^3 + \varepsilon$, que permite representar las tres etapas de la producción, pero requiere al menos cuatro niveles distintos del insumo para identificar sus parámetros.
- **Cobb-Douglas:** $Y = A L^{\alpha} e^{\varepsilon}$, con elasticidad constante $\alpha$.

Las tesis de la Facultad de Ingeniería Económica de la Universidad Nacional del Altiplano emplean la especificación Cobb-Douglas linealizada para estimar elasticidades de producción (Escalante Coaquira, 2019; Ramos Colque, 2023). En este estudio, las horas se asignan en tres niveles; por ello, se compararán las formas lineal, cuadrática y Cobb-Douglas, mientras que la cúbica no es identificable con el diseño.

### 7.3. Producto total, producto medio, producto marginal y etapas de la producción

A partir del producto total $PT = Y$ se definen (Nicholson y Snyder, 2017):

$$PMe_L = \frac{Y}{L} \qquad\qquad PMg_L = \frac{\partial Y}{\partial L}$$

El producto medio del trabajo es el número de comprobaciones correctamente clasificadas por hora efectiva y constituye la medida de productividad laboral del estudio. El producto marginal es el producto adicional de una hora más de revisión, manteniendo fijos el sub-lote y la tecnología. La ley de rendimientos marginales decrecientes establece que, con factores fijos, el producto marginal termina por disminuir a medida que aumenta el factor variable. En la revisión documental, ese descenso se explica por la fatiga y por el orden natural del trabajo: las discrepancias más evidentes se identifican primero.

La teoría distingue tres etapas. En la etapa I, el producto medio es creciente y $PMg_L > PMe_L$. En la etapa II, ambos son positivos y decrecientes, con $PMg_L < PMe_L$, y es la etapa de operación racional. En la etapa III, el producto marginal es negativo. Con la forma cuadrática, el producto total alcanza su máximo cuando $PMg_L = 0$, es decir, en $L^{*} = -b_1 / 2b_2$.

### 7.4. Función Cobb-Douglas, elasticidad, homogeneidad y rendimientos

La especificación Cobb-Douglas de corto plazo para la revisión, con la tecnología como desplazador, es:

$$Y = A\, L^{\alpha}\, S^{\beta}\, \exp(\delta\, IA)\, e^{\varepsilon}$$

donde:

- $A$: parámetro de eficiencia o productividad base.
- $L$: horas efectivas de revisión, asignadas por diseño.
- $S$: comprobaciones elegibles del sub-lote; actúa como control de escala y no como factor de capital.
- $IA$: variable dicotómica de la modalidad asignada ($0$ = manual; $1$ = asistida con inteligencia artificial generativa).
- $\alpha$: elasticidad de producción del trabajo, $E_L = (\partial Y / \partial L)(L/Y) = \alpha$.
- $\beta$: elasticidad del producto respecto a la escala del sub-lote.
- $\delta$: desplazamiento proporcional de la función atribuible a la asistencia, con efecto porcentual $100[\exp(\delta) - 1]$.
- $\varepsilon$: perturbación aleatoria.

En esta forma, $PMg_L = \alpha\, PMe_L$. Por tanto, $0 < \alpha < 1$ implica que el producto marginal es positivo, decreciente y menor que el producto medio, lo que corresponde a la etapa II. La función es homogénea de grado $\alpha + \beta$ en $(L, S)$. Sin embargo, los rendimientos a escala requieren que todos los factores productivos varíen en la misma proporción, y $S$ es una característica del encargo y no un factor. Por ello, el estudio analiza los rendimientos del factor trabajo y no rendimientos a escala globales.

### 7.5. Cambio tecnológico y enfoque de tareas

El progreso técnico desplaza la función de producción, de modo que con los mismos insumos se obtiene más producto (Nicholson y Snyder, 2017). Se distinguen dos formas. El cambio técnico neutral eleva el producto en la misma proporción para cualquier cantidad de trabajo; corresponde a $\delta > 0$ en la ecuación anterior. El cambio técnico aumentador de trabajo eleva la productividad de cada hora y modifica la elasticidad. Este segundo caso se representa al añadir la interacción $\theta\,(IA \times \ln L)$, de modo que la elasticidad del trabajo pasa a ser $\alpha + \theta$ en la modalidad asistida. La función de producción con inteligencia artificial como término tecnológico se ha estimado en empresas españolas (Pastor-Merino et al., 2026) y la manufactura inteligente se ha analizado con elasticidades del trabajo que varían por sector (Qu et al., 2018).

La inteligencia artificial generativa no sustituye la ocupación completa, sino tareas específicas dentro de ella. La exposición a esta tecnología se mide por las tareas que componen cada ocupación (Peña Contreras, 2026). En la atención al cliente, la herramienta propone respuestas y el trabajador decide si las usa (Brynjolfsson et al., 2025). En la revisión estudiada, la herramienta asiste en la extracción y el cotejo de áreas, denominaciones, códigos y niveles, mientras que la clasificación final y la responsabilidad técnica siguen a cargo del revisor, en línea con la supervisión humana que el sector considera necesaria (Beach et al., 2020).

### 7.6. Calidad de la revisión y uso efectivo

Una mayor razón $Y/L$ no basta si la detección de discrepancias empeora. Por ello, el producto se complementa con tres indicadores: la sensibilidad (discrepancias reales detectadas entre discrepancias reales revisadas), la tasa de falsas alertas (ítems consistentes marcados como inconsistentes entre ítems consistentes revisados) y la cobertura (comprobaciones revisadas entre comprobaciones elegibles). La no inferioridad de la sensibilidad se evalúa contra un margen fijado con el especialista antes de la primera sesión. Además, la modalidad asignada se distingue del uso efectivo de la herramienta, porque comparar solo a quienes la usaron introduce sesgo de selección (Dillon et al., 2025; Gambacorta et al., 2024).

### 7.7. Costos de corto plazo y dualidad entre producción y costos

En el corto plazo, el costo total se compone de costos fijos y variables, $CT = CF + CV$, y de él se derivan el costo medio y el costo marginal (Varian, 2015). Si el costo laboral por hora del revisor es $w$, el costo variable laboral es $wL$ y se cumple:

$$CVMe_L = \frac{wL}{Y} = \frac{w}{PMe_L} \qquad\qquad CMg_L = \frac{w}{PMg_L}$$

El costo variable medio es, por tanto, la inversa del producto medio multiplicada por el salario, y el costo marginal es la inversa del producto marginal. En la modalidad asistida se añade un costo digital por hora de uso, $p_d$, obtenido al prorratear la licencia mensual entre las horas de uso registradas. El costo por comprobación correcta en cada modalidad es:

$$CMe^{M} = \frac{w}{PMe_L^{M}} \qquad\qquad CMe^{IA} = \frac{w + p_d}{PMe_L^{IA}}$$

En consecuencia, la modalidad asistida tiene menor costo unitario si y solo si se cumple:

$$\frac{PMe_L^{IA}}{PMe_L^{M}} > 1 + \frac{p_d}{w}$$

Esta condición vincula el segundo objetivo (productividad) con el tercero (costos). Una mejora de productividad reduce el costo unitario solo si supera la proporción que el costo digital representa respecto al salario (O’Connell et al., 2025). El análisis compara costos observados por comprobación correcta y no estima una función de costos dual completa.

---

## VIII. Hipótesis de investigación

### Hipótesis general

La revisión asistida con inteligencia artificial generativa incrementa la productividad media del trabajo, medida en comprobaciones correctamente clasificadas por hora efectiva, respecto a la revisión manual de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno durante 2027.

### Hipótesis específicas

1. Las horas efectivas de revisión presentan una elasticidad de producción positiva y menor que la unidad, lo que evidencia una productividad marginal decreciente del trabajo en el corto plazo.
2. La revisión asistida con inteligencia artificial generativa desplaza positivamente la función de producción y eleva la productividad media del trabajo frente a la revisión manual, sin reducir la sensibilidad de detección de discrepancias por debajo del margen de no inferioridad establecido con el especialista.
3. El costo por comprobación correctamente clasificada es menor en la revisión asistida con inteligencia artificial generativa que en la revisión manual.

---

## IX. Objetivo general y específicos

### Objetivo general

Determinar el efecto de la inteligencia artificial generativa en la productividad laboral de la revisión de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno, 2027, desde el enfoque de función de producción.

### Objetivos específicos

1. Estimar la elasticidad de producción de las horas efectivas de revisión mediante la función de producción de corto plazo, contrastando las formas funcionales lineal, cuadrática y Cobb-Douglas.
2. Evaluar el efecto de la asistencia con inteligencia artificial generativa en el producto validado, la productividad media del trabajo y la calidad de detección de la revisión, frente a la revisión manual.
3. Comparar el costo por comprobación correctamente clasificada entre la revisión asistida con inteligencia artificial generativa y la revisión manual.

---

## X. Metodología de investigación

### 10.1. Enfoque, tipo, nivel y diseño

- **Enfoque:** cuantitativo.
- **Tipo:** aplicada.
- **Nivel:** explicativo.
- **Diseño:** experimental intrasujeto con dos factores asignados aleatoriamente dentro de cada revisor: la modalidad de revisión (manual o asistida) y la duración de la sesión, con tres niveles $L_1 < L_2 < L_3$ calibrados en el diagnóstico. La unidad de análisis es la sesión revisor–sub-lote.

### 10.2. Población, muestra y fuente de datos

- **Población:** expedientes técnicos históricos de arquitectura de infraestructura educativa de la consultora, autorizados para el estudio y con memoria descriptiva y planos en versiones compatibles.
- **Definición de sub-lote:** cada expediente se divide en cuatro sub-lotes según la zonificación funcional de su memoria descriptiva, que sigue la norma técnica de criterios de diseño para locales educativos de primaria y secundaria (Ministerio de Educación, 2019):

| Sub-lote | Zona funcional | Ambientes comprendidos |
|---|---|---|
| 1 | Académica o pedagógica | Aulas teóricas, aula de innovación pedagógica, biblioteca y talleres creativos |
| 2 | Administrativa y de bienestar | Dirección, subdirección, sala de docentes, archivo, sala de reuniones, tópico o psicología y guardianía |
| 3 | Servicios generales y alimentación | Salón de usos múltiples o comedor, cocina, depósitos, baterías de servicios higiénicos y cuartos técnicos |
| 4 | Recreativa, circulación y exteriores | Losa deportiva, rampas, escaleras de evacuación, cerco perimétrico y obras exteriores |

- **Muestra:** un panel de $R = 10$ revisores especialistas y doce expedientes elegibles (48 sub-lotes), seleccionados de forma consecutiva entre los expedientes del inventario autorizado. Otros tres expedientes se reservan para el diagnóstico y no ingresan al análisis.
- **Estructura de sesiones:** cada revisor completa $k = 12$ sesiones, una por expediente, de modo que nunca revisa dos veces el mismo expediente. Las seis combinaciones de modalidad y duración se repiten dos veces por revisor, y cada revisor revisa tres sub-lotes de cada zona. En total se realizan $n = 10 \times 12 = 120$ sesiones, con cinco sesiones en cada una de las 24 combinaciones de modalidad, duración y zona. Cada sub-lote es revisado por dos o tres revisores distintos.
- **Fuente de datos:** primaria. Comprende fichas de observación estructurada por sesión, registros de tiempo, la matriz de referencia del especialista independiente y los registros de costo laboral y de licencias autorizados por la consultora.

| Elemento del diseño | Especificación |
|---|---|
| Revisores | 10 |
| Modalidades | Manual y asistida con inteligencia artificial generativa |
| Duraciones | $L_1$, $L_2$, $L_3$ |
| Sesiones por revisor | 12 (6 combinaciones × 2 repeticiones; 3 sub-lotes por zona) |
| Expedientes | 12 analíticos + 3 de diagnóstico |
| Total de sesiones | 120 (5 por combinación de modalidad × duración × zona) |
| Orden | 12 periodos; secuencias ABBA y BAAB de modalidad, contrabalanceadas entre revisores |

### 10.3. Procedimiento

1. **Matriz de referencia:** antes de las sesiones, un especialista independiente de los revisores define para cada sub-lote las comprobaciones elegibles ($S$) y clasifica cada una como consistente o inconsistente. Un segundo especialista clasifica de forma independiente diez sub-lotes para medir la confiabilidad con el índice kappa.
2. **Diagnóstico:** con los tres expedientes de diagnóstico se calibran los tres niveles de duración. El nivel $L_3$ se fija de modo que el percentil 95 de las comprobaciones revisadas en esa duración quede por debajo del menor $S$ de cada zona, para que ningún revisor agote el sub-lote ($Y < S$). En esta fase se verifica también la lectura de áreas, códigos y niveles de los planos por la herramienta y se fija el protocolo de uso.
3. **Asignación:** se genera con semilla registrada una asignación aleatoria de modalidad, duración, zona y expediente para cada revisor, que cumple las restricciones de balance de 10.2.
4. **Sesión:** el revisor trabaja durante la duración asignada; se registran las pausas, las horas efectivas, cada clasificación y, en la modalidad asistida, el uso efectivo de la herramienta.
5. **Validación:** las clasificaciones se contrastan con la matriz de referencia para obtener $Y$, la sensibilidad, las falsas alertas y la cobertura.

### 10.4. Métodos por objetivo específico

#### Primer objetivo específico

La especificación principal es la función Cobb-Douglas estimada por Poisson con pseudo-máxima verosimilitud, que admite sesiones con producto cero sin transformarlas:

$$E[Y_{it} \mid \cdot] = \exp\left(a + \alpha \ln L_{it} + \beta \ln S_{it} + \delta\, IA_{it} + \gamma_z + \mu_i + \tau_t\right)$$

donde $i$ es el revisor, $t$ el periodo, $\gamma_z$ los efectos de zona del sub-lote, $\mu_i$ los efectos de revisor y $\tau_t$ los efectos de periodo. El parámetro $\alpha$ es la elasticidad de producción del trabajo; $IA$ se incluye como control y su lectura corresponde al segundo objetivo. Como contraste, se estimarán por mínimos cuadrados ordinarios la versión logarítmica y las formas lineal y cuadrática en $L$, y se compararán mediante los criterios de información de Akaike y Bayesiano y la raíz del error cuadrático medio. Las pruebas de diagnóstico serán la prueba RESET de especificación, Breusch-Pagan para heterocedasticidad, el factor de inflación de varianza para multicolinealidad y la normalidad de los residuos en las versiones lineales. Con los parámetros elegidos se calcularán $PT$, $PMe_L$ y $PMg_L$ en $L_1$, $L_2$ y $L_3$ y se identificará la etapa de producción.

#### Segundo objetivo específico

El efecto de la asistencia se estima con el parámetro $\delta$ de la ecuación anterior. La comparación principal sigue la modalidad asignada (intención de tratar). Se compararán entre modalidades el producto medio $PMe_L = Y/L$, la sensibilidad, la tasa de falsas alertas y la cobertura. Para contrastar si el cambio técnico es aumentador de trabajo se añadirá la interacción $\theta\,(IA \times \ln L)$. La no inferioridad de la sensibilidad se acepta cuando el límite inferior del intervalo de confianza al 95 % de la diferencia entre la modalidad asistida y la manual supera el margen fijado antes de la primera sesión. Dado que el panel tiene diez revisores, los valores p se obtendrán mediante pruebas de aleatorización con 10 000 permutaciones de la modalidad y la duración, respetando el esquema de asignación dentro de cada revisor.

#### Tercer objetivo específico

Para cada sesión se calcula el costo $C = wL$ en la modalidad manual y $C = (w + p_d)L$ en la asistida. Aquí, $w$ es el costo laboral por hora del revisor según el registro autorizado y $p_d$ el costo de la licencia mensual dividido entre las horas de uso registradas en el mes. Se comparará el costo por comprobación correcta, $C/Y$, mediante la razón agregada de costos totales entre comprobaciones correctas totales por modalidad y mediante la media por sesión con $Y > 0$. La inferencia se hará con la misma prueba de aleatorización y se contrastará la condición $PMe_L^{IA}/PMe_L^{M} > 1 + p_d/w$. El costo del especialista que elabora la matriz de referencia es un costo de la investigación y no se incluye en $C$. Como todos los costos corresponden a 2027, se expresan en soles corrientes de ese año.

### 10.5. Técnicas, instrumentos y procesamiento

Se aplicará la observación estructurada mediante la ficha de registro por sesión (Anexo 3) y la matriz de comprobaciones por sub-lote (Anexo 4). Los datos se organizarán en hojas de cálculo y se procesarán con el software libre R.

### 10.6. Limitaciones y criterios de control

- La ejecución requiere la autorización escrita de la consultora y el consentimiento informado de los diez revisores; sin ellos no se inicia el diagnóstico.
- Si en alguna sesión un revisor agota el sub-lote ($Y = S$), la sesión se registra como saturada y se reporta un análisis de sensibilidad sin ella; el diagnóstico está diseñado para evitar esta situación.
- Si la consultora no autoriza enviar planos a servicios externos, la modalidad asistida se ejecutará con documentos anonimizados o con una herramienta contratada con cláusula de no uso de datos para entrenamiento.
- La diferencia entre modalidad asignada y uso efectivo se reporta por separado; la estimación principal no excluye a quienes no usaron la herramienta.
- El tamaño de 120 sesiones está determinado por el panel disponible. Tras el diagnóstico se reportará el efecto mínimo detectable, y los resultados se presentarán con intervalos de confianza.
- Los resultados corresponden a expedientes de infraestructura educativa de una consultora y no se generalizan a otras especialidades o empresas.

### 10.7. Consideraciones éticas

Se requiere la autorización escrita de la consultora, el consentimiento informado de los revisores y la anonimización de los expedientes, las instituciones educativas y las personas. No se remitirán documentos confidenciales a servicios externos sin autorización. Los resultados se comunicarán de forma agregada y no se usarán para evaluar el desempeño individual de los revisores.

---

## XI. Referencias

Beach, T. H., Hippolyte, J.-L., y Rezgui, Y. (2020). Towards the adoption of automated regulatory compliance checking in the built environment. *Automation in Construction, 118*, Artículo 103285. https://doi.org/10.1016/j.autcon.2020.103285

Brynjolfsson, E., Li, D., y Raymond, L. R. (2025). Generative AI at work. *The Quarterly Journal of Economics, 140*(2), 889–942. https://doi.org/10.1093/qje/qjae044

Dillon, E. W., Jaffe, S., Immorlica, N., y Stanton, C. T. (2025). *Shifting work patterns with generative AI* (Documento de trabajo n.º 33795). National Bureau of Economic Research. https://www.nber.org/papers/w33795

Escalante Coaquira, W. E. (2019). *Factores que influyen en la producción de quinua orgánica en la parcialidad de Salahuma Juntuma, distrito de Huancané, periodo 2016-2017* [Tesis de pregrado, Universidad Nacional del Altiplano]. https://repositorio.unap.edu.pe/handle/20.500.14082/13615

Gambacorta, L., Qiu, H., Shan, S., y Rees, D. M. (2024). *Generative AI and labour productivity: A field experiment on coding* (BIS Working Papers n.º 1208). Banco de Pagos Internacionales. https://www.bis.org/publ/work1208.htm

Ministerio de Educación. (2019). *Norma técnica «Criterios de diseño para locales educativos de primaria y secundaria»* (Resolución Viceministerial n.º 208-2019-MINEDU). https://www.minedu.gob.pe/p/pdf/rvm-n208-2019-minedu-nt-primaria-y-secundaria.pdf

Nicholson, W., y Snyder, C. (2017). *Microeconomic theory: Basic principles and extensions* (12.ª ed.). Cengage Learning.

Noy, S., y Zhang, W. (2023). *Experimental evidence on the productivity effects of generative artificial intelligence* [Documento de trabajo]. SSRN. https://ssrn.com/abstract=4375283

O’Connell, E., Duffy, W., McCarroll, N., Sloan, K., Curran, K., McNamee, E., Clist, A., y Brammer, A. (2025). Cost-benefit analysis of deploying shallow, deep learning and generative models for legal text classification. *Artificial Intelligence and Law*. https://doi.org/10.1007/s10506-025-09484-4

Pastor-Merino, A., Martínez-Barbero, X., Vicente, M. R., y Domenech, J. (2026). Does AI boost firm productivity? A web scraping and LLMs approach. *Telecommunications Policy, 50*, Artículo 103138. https://doi.org/10.1016/j.telpol.2025.103138

Peña Contreras, J. L. (2026). *Efectos de la exposición a la inteligencia artificial sobre las remuneraciones en el Perú* [Tesis de maestría, Pontificia Universidad Católica del Perú]. https://hdl.handle.net/20.500.12404/34770

Qu, Y., Shi, Y., Guo, K., y Zheng, Y. (2018). Has “intelligent manufacturing” promoted the productivity of manufacturing sector? Evidence from China’s listed firms. *Procedia Computer Science, 139*, 299–305. https://doi.org/10.1016/j.procs.2018.10.272

Ramos Colque, D. R. (2023). *Factores determinantes de la producción de trucha en la provincia de Chucuito, distrito de Juli, periodo 2019* [Tesis de pregrado, Universidad Nacional del Altiplano]. https://repositorio.unap.edu.pe/handle/20.500.14082/21000

Varian, H. R. (2015). *Microeconomía intermedia: Un enfoque actual* (9.ª ed.). Antoni Bosch.

Vásquez Pari, M. L. (2025). *Inteligencia artificial en la productividad de una empresa desarrolladora de software en la ciudad de Trujillo, 2025* [Tesis de maestría, Universidad Privada Antenor Orrego]. https://hdl.handle.net/20.500.12759/92452

---

## XII. Uso de los resultados y contribuciones del proyecto

La consultora podrá usar los resultados agregados para decidir si adopta la asistencia con inteligencia artificial generativa en la revisión de arquitectura, cuánto tiempo asignar a cada sesión según la productividad marginal estimada y cuánto cuesta cada comprobación correcta en cada modalidad. En el plano académico, el estudio aporta una función de producción de un servicio profesional estimada con un insumo trabajo asignado experimentalmente, la medición del cambio técnico neutral o aumentador de trabajo y el vínculo formal entre productividad media y costo unitario.

---

## XIII. Cronograma de actividades (2027)

| Actividad | Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Set | Oct | Nov | Dic |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Autorización escrita, consentimiento informado e inventario de expedientes | X | | | | | | | | | | | |
| Protocolo, matriz de comprobaciones y asignación aleatoria | X | X | | | | | | | | | | |
| Elaboración de matrices de referencia y prueba de confiabilidad | | X | X | | | | | | | | | |
| Diagnóstico con tres expedientes y calibración de duraciones | | | X | | | | | | | | | |
| Ejecución de las 120 sesiones de revisión | | | | X | X | X | | | | | | |
| Validación de clasificaciones y consolidación de la base de datos | | | | | | X | X | | | | | |
| Estimación econométrica y pruebas de diagnóstico | | | | | | | | X | X | | | |
| Interpretación y discusión de resultados | | | | | | | | | X | X | | |
| Redacción del informe final (borrador de tesis) | | | | | | | | | | X | X | |
| Revisión, levantamiento de observaciones y presentación del borrador de tesis | | | | | | | | | | | | X |

---

## XIV. Presupuesto

| Descripción | Unidad de medida | Costo unitario (S/) | Cantidad | Costo total (S/) |
|---|---|---|---|---|
| Licencias de inteligencia artificial generativa para las sesiones asistidas | Licencia-mes | 80.00 | 30 | 2,400.00 |
| Honorarios del especialista independiente (matrices de referencia) | Hora | 40.00 | 60 | 2,400.00 |
| Honorarios del segundo especialista (prueba de confiabilidad) | Hora | 40.00 | 10 | 400.00 |
| Refrigerio para sesiones de revisión | Sesión | 8.00 | 120 | 960.00 |
| Acceso a bibliografía y artículos científicos | Global | 200.00 | 1 | 200.00 |
| Útiles y materiales de escritorio | Global | 150.00 | 1 | 150.00 |
| Impresión de fichas, consentimientos e instrumentos | Página | 0.30 | 600 | 180.00 |
| Almacenamiento cifrado de datos (disco externo) | Unidad | 250.00 | 1 | 250.00 |
| Servicio de internet | Mes | 60.00 | 12 | 720.00 |
| Movilidad local para coordinaciones y sesiones | Viaje | 15.00 | 30 | 450.00 |
| Trámites de aprobación y sustentación | Global | 500.00 | 1 | 500.00 |
| Impresión final, anillado y empastado | Juego | 90.00 | 2 | 180.00 |
| Imprevistos (10 %) | Global | 879.00 | 1 | 879.00 |
| **Total** | | | | **9,669.00** |

El proyecto será autofinanciado por el tesista. El procesamiento de datos se realizará con software libre.

---

## XV. Anexos

### Anexo 1. Matriz de consistencia

| Problema | Objetivo | Hipótesis | Variables | Metodología |
|---|---|---|---|---|
| **General:** ¿Cuál es el efecto de la inteligencia artificial generativa en la productividad laboral de la revisión de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno, 2027, desde el enfoque de función de producción? | **General:** Determinar el efecto de la inteligencia artificial generativa en la productividad laboral de la revisión de consistencia entre memoria descriptiva y planos de arquitectura en una consultora de Puno, 2027, desde el enfoque de función de producción. | **General:** La revisión asistida con inteligencia artificial generativa incrementa la productividad media del trabajo, medida en comprobaciones correctamente clasificadas por hora efectiva, respecto a la revisión manual. | **Dependiente:** producto validado ($Y$) y productividad media del trabajo ($PMe_L = Y/L$). **Independientes:** modalidad asignada ($IA$) y horas efectivas asignadas ($L$). **Controles:** escala del sub-lote ($S$), zona, revisor y periodo. | **Enfoque:** cuantitativo. **Tipo:** aplicada. **Nivel:** explicativo. **Diseño:** experimental intrasujeto, modalidad × duración, $R = 10$, $k = 12$, $n = 120$ sesiones en cuatro zonas. |
| **PE1:** ¿Cuál es la elasticidad de producción de las horas efectivas de revisión en la función de producción de corto plazo? | **OE1:** Estimar la elasticidad de producción de las horas efectivas mediante la función de producción de corto plazo, contrastando las formas lineal, cuadrática y Cobb-Douglas. | **HE1:** Las horas efectivas presentan una elasticidad de producción positiva y menor que la unidad, lo que evidencia una productividad marginal decreciente del trabajo. | $Y$, $L$, $S$; derivados: $PT$, $PMe_L$, $PMg_L$, $\alpha$. | Poisson con pseudo-máxima verosimilitud con efectos de revisor, zona y periodo; contraste por mínimos cuadrados de las formas logarítmica, lineal y cuadrática; criterios de información y pruebas de diagnóstico. |
| **PE2:** ¿Cuál es el efecto de la asistencia con inteligencia artificial generativa en el producto validado, la productividad media y la calidad, frente a la revisión manual? | **OE2:** Evaluar el efecto de la asistencia en el producto validado, la productividad media del trabajo y la calidad de detección, frente a la revisión manual. | **HE2:** La revisión asistida desplaza positivamente la función de producción y eleva la productividad media, sin reducir la sensibilidad por debajo del margen de no inferioridad establecido. | $IA$, $\delta$, $\theta$, $PMe_L$, sensibilidad, falsas alertas, cobertura, uso efectivo. | Intención de tratar; interacción $IA \times \ln L$; no inferioridad con intervalo al 95 %; pruebas de aleatorización con 10 000 permutaciones. |
| **PE3:** ¿Cómo difiere el costo por comprobación correctamente clasificada entre la revisión asistida y la manual? | **OE3:** Comparar el costo por comprobación correctamente clasificada entre la revisión asistida y la manual. | **HE3:** El costo por comprobación correctamente clasificada es menor en la revisión asistida que en la manual. | $w$, $p_d$, $C$, $CMe = C/Y$. | Razón agregada y media por sesión de $C/Y$; contraste de $PMe_L^{IA}/PMe_L^{M} > 1 + p_d/w$; prueba de aleatorización. |

### Anexo 2. Operacionalización de variables

| Variable | Definición operacional | Indicador | Unidad de medida |
|---|---|---|---|
| Producto validado ($Y$), dependiente | Comprobaciones clasificadas correctamente como consistentes o inconsistentes frente a la matriz de referencia | Conteo de clasificaciones correctas por sesión | Comprobaciones |
| Productividad media del trabajo ($PMe_L$), dependiente derivada | Producto validado por hora efectiva | $Y/L$ | Comprobaciones correctas por hora |
| Modalidad de revisión ($IA$), independiente | Modalidad asignada aleatoriamente a la sesión | 0 = manual; 1 = asistida con inteligencia artificial generativa | Dicotómica |
| Horas efectivas ($L$), independiente | Tiempo de trabajo efectivo en la sesión, según la duración asignada y descontando pausas | Duración asignada ($L_1$, $L_2$, $L_3$) y horas efectivas registradas | Horas |
| Escala del sub-lote ($S$), control | Comprobaciones elegibles definidas en la matriz de referencia del sub-lote | Conteo de ítems elegibles | Comprobaciones elegibles |
| Zona del sub-lote, control | Zona funcional según la memoria descriptiva | 1 académica; 2 administrativa y bienestar; 3 servicios generales; 4 recreativa y exteriores | Categórica |
| Calidad de detección | Capacidad de identificar discrepancias reales sin falsas alertas | Sensibilidad, tasa de falsas alertas y cobertura | Porcentaje |
| Uso efectivo | Empleo real de la herramienta en la sesión asistida | Número de consultas y proporción de ítems asistidos | Conteo / porcentaje |
| Costo por comprobación ($CMe$) | Costo laboral y digital de la sesión por comprobación correcta | $wL/Y$ (manual); $(w + p_d)L/Y$ (asistida) | Soles por comprobación correcta |

### Anexo 3. Ficha de observación estructurada por sesión

| Campo de registro | Dato a consignar | Unidad / formato |
|---|---|---|
| Identificación | Código de sesión, código anónimo de revisor, expediente y sub-lote | Alfanumérico |
| Zona y escala | Zona funcional (1–4) y comprobaciones elegibles ($S$) | Categoría / conteo |
| Asignación | Modalidad (0/1), duración asignada ($L_1$, $L_2$, $L_3$), periodo y semilla | Código |
| Familiaridad previa | Participación previa del revisor en la elaboración o revisión del expediente (criterio de exclusión) | Sí / No |
| Tiempos | Hora de inicio, pausas, hora de fin y horas efectivas ($L$) | HH:MM / horas |
| Clasificaciones | Comprobaciones revisadas, clasificadas como consistentes e inconsistentes | Conteo |
| Validación | Clasificaciones correctas ($Y$), discrepancias detectadas, omisiones y falsas alertas | Conteo |
| Uso de la herramienta | Número de consultas e ítems asistidos (solo modalidad asistida) | Conteo |
| Costos | Costo laboral por hora ($w$) y costo digital por hora ($p_d$) | Soles |

### Anexo 4. Matriz de comprobaciones por sub-lote

| Campo | Contenido | Formato |
|---|---|---|
| Ambiente | Nombre y código del ambiente según la memoria descriptiva | Texto / código |
| Atributo comprobado | Área, denominación, código de ambiente o nivel de piso | Categoría |
| Valor en memoria descriptiva | Dato declarado en la memoria | Texto / número |
| Valor en planos | Dato consignado en el plano y lámina de referencia | Texto / número |
| Clasificación de referencia | Consistente o inconsistente, según el especialista independiente | Dicotómica |
| Clasificación del revisor | Consistente, inconsistente o no revisado | Categoría |
| Resultado | Correcta, omisión, falsa alerta o no revisada | Categoría |
