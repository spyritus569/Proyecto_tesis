# Investigación profunda: temas de Sistemas para una consultora de expedientes técnicos

**Fecha:** 2026-09-02  
**Decisión que apoya:** seleccionar un tema de Ingeniería de Sistemas que use responsablemente el acceso a una consultora y pueda extenderse hacia Ingeniería Económica.  
**Alcance:** procesos internos de tareas, personal, proyectos, pagos, trámites, contratos y expedientes técnicos. Los datos de la empresa no fueron inspeccionados en esta investigación: sus características se tratan como hipótesis que un piloto debe confirmar.

## Respuesta ejecutiva

La opción con mejor combinación de solidez de Sistemas, acceso factible y extensión económica es un **sistema de validación automática y trazable de consistencia documental para un componente acotado de expedientes técnicos**. No debe prometer “automatizar el expediente completo” ni emitir una aprobación técnica/legal. Debe verificar reglas explícitas y revisables —por ejemplo, presencia, versiones, nomenclatura, coherencia de códigos, partidas y referencias cruzadas— sobre un tipo de documento y un conjunto pequeño de reglas. Permite medir precisión/recall de hallazgos, tiempo de revisión, errores detectados y horas-hombre; esos mismos resultados habilitan una variante económica de ahorro y productividad.

**Actualización de evidencia (2026-09-03).** La auditoría agregada de Dhyrium posterior a este informe muestra que no es elegible entrenar un predictor de retrasos con los datos actuales: faltan vencimientos en el flujo usado y los tiempos de tareas operativas están vacíos. La evaluación actualizada, que prevalece para Dhyrium, está en `../04_factibilidad/dhyrium/elegibilidad-temas.md`.

Las alternativas casi igual de fuertes son (2) predicción temprana de retrasos de tareas/proyectos, si el sistema interno ya guarda estados y fechas históricas suficientes; y (3) optimización de asignación de especialistas a tareas, si se puede definir disponibilidad, competencias, duración estimada y restricciones. Las tres son tesis de Sistemas porque requieren integración de datos, diseño de algoritmo, prototipo y evaluación técnica; la economía aparece después al valorar tiempo, costos y productividad, no como sustituto del núcleo tecnológico.

## Supuestos, límites y puerta de confidencialidad

| Aspecto | Estado | Implicación |
|---|---|---|
| Historial interno de tareas/proyectos | Declarado por el solicitante; no auditado | Auditar cantidad, fechas, estado y cambios antes de elegir ML. |
| Expedientes/documentos | Declarados; posible información confidencial | Usar copia autorizada, seudonimizar proyecto/persona/cliente y restringir acceso. |
| Proceso manual observable | Probable por la participación del investigador | Levantar línea base por observación o registros, con periodo y criterios fijos. |
| Revisión técnica profesional | Necesaria | El prototipo asiste y prioriza; la decisión final sigue siendo humana. |
| Requisitos de la UNA | No verificados | No se infiere diseño ni formato institucional de esta investigación. |

La disponibilidad “alta” de la siguiente matriz significa que hay una vía plausible dentro de la empresa, no que los datos ya estén limpios o autorizados. Antes de recolectar, el responsable de la empresa debe aprobar finalidad, campos, periodo, medidas de anonimización, almacenamiento, retención y quién revisa resultados.

## Evidencia y antecedentes verificables

| Código | Antecedente o fuente | Evidencia relevante |
|---|---|---|
| C1 | [Chávez Chávez, UNC, 2024](https://alicia.concytec.gob.pe/vufind/index.php/Record/RUNC_22d2338f41ec9acac5eecd294f8a929e) | Aplicó BIM a un expediente y comparó presupuesto tradicional/BIM sobre 233 partidas. |
| C2 | [Anahua Fuentes, UNSA, 2025](https://alicia.concytec.gob.pe/vufind/Record/UNSA_5ea0b8f6ef044d9071b8d98f99b6a1e9) | Caso de expediente hospitalario con BIM, Lean y Scrum; informa métricas de tiempo, incompatibilidades y comunicación. |
| C3 | [Flores Pacho y Medina Bustamante, UNAP, 2018](https://alicia.concytec.gob.pe/vufind/index.php/Record/RNAP_3dc8b0f7d4636da9a887234782af93fd) | Antecedente localizado de Puno sobre Lean Design, BIM y expediente técnico. |
| C4 | [Marca Huamán, UTEA, 2023](https://alicia.concytec.gob.pe/vufind/index.php/Record/UTEA_8d76c9ae181262e2525a60192ca11e4b/Details) | Modelo BIM aplicado a expediente; reporta cuantificaciones, interferencias, costo y plazo. |
| C5 | [Evaristo Julca y Pachas Lay, UTP, 2024](https://alicia.concytec.gob.pe/vufind/index.php/Record/UTPD_1809fb6eb32146bf29b9e58916ac8cdb) | Interoperabilidad BIM para metrados, presupuesto y cronograma; presenta comparación de tiempo/costo. |
| C6 | [Lee, Ji y Ostwald, 2026](https://doi.org/10.1016/j.autcon.2026.106859) | Revisión sistemática de 88 estudios sobre comprobación automática: reglas, ontologías e IA; advierte brechas de interoperabilidad y formalización. |
| C7 | [Sacks et al., 2020](https://doi.org/10.1016/j.dibe.2020.100039) | Revisión de comprobación automática y sus límites para formalizar disposiciones. |
| C8 | [Mariñas Torres y Nuñez Olaya, UCV, 2020](https://alicia.concytec.gob.pe/vufind/Record/UCVV_6ab2ac07a878a0a9030f31f19532944c) | Tesis de gestión de tareas con PLN en empresa; antecedente contextual, no prueba causal generalizable. |
| C9 | [PUCP: control de gastos y asignación de personal](https://alicia.concytec.gob.pe/vufind/Record/PUCP_33854a4d1dfc6f518e3594b1c47366e4) | Sistema con seguimiento de gastos por proyecto y algoritmo GRASP para sugerir personal. |
| C10 | [Garcés Eslava, ULima, 2020](https://alicia.concytec.gob.pe/vufind/Record/RULI_3bab236df9462242e5f792ed799eea1f/Description) | PLN y minería de datos para clasificación, con validación/significancia; transferible metodológicamente. |
| C11 | [Defects4J](https://defects4j.org/) | Banco de fallos reproducibles; útil si se elige automatización de testing del sistema interno. |

Los antecedentes C1–C5 sustentan que expedientes, BIM, metrados, tiempo, costo e incompatibilidades son problemas estudiados en Perú. No sustentan por sí solos una tesis de Sistemas: la diferencia propuesta es la construcción y evaluación de un sistema computacional acotado y auditable. C6–C7 respaldan el campo de comprobación automática, pero también obligan a limitar reglas, jurisdicción y responsabilidad.

## Matriz de 20 temas candidatos

Puntuación con la rúbrica `V/D/S/A/Va/I/E/N` (1–5); la última columna es sobre 100. “Datos” indica fuente, acceso esperado y restricción.

| # | Tema de Sistemas | Datos y acceso esperado | V/D/S/A/Va/I/E/N | Puntaje |
|---:|---|---|---|---:|
| 1 | Validador de consistencia documental de expedientes | PDFs/Excel/Word y reglas internas; alto; confidencialidad | 5/5/5/5/5/5/5/4 | **98** |
| 2 | Predicción temprana de retraso de tareas/proyectos | tareas, fechas, responsables, estados; alto si hay historial | 4/4/5/4/4/5/5/4 | **85** |
| 3 | Optimización de asignación de especialistas a tareas | competencias, disponibilidad, tareas y duración; alto/medio | 4/4/5/4/5/5/5/4 | **86** |
| 4 | Clasificador y enrutador de documentos de expedientes | archivos históricos y categorías; alto; etiquetado inicial | 5/5/5/4/5/4/4/3 | **90** |
| 5 | Extracción OCR asistida de campos de documentos recurrentes | escaneos/formularios; medio; calidad de imagen y verdad de referencia | 3/4/5/4/4/4/4/4 | **77** |
| 6 | Detección de versiones, faltantes y nomenclatura | repositorio documental; alto; reglas de negocio | 5/5/5/4/5/5/5/3 | **93** |
| 7 | Motor de reglas para revisar coherencia de partidas–metrados–presupuesto | hojas y documentos de una especialidad; medio; formato heterogéneo | 4/4/5/5/4/5/5/4 | **86** |
| 8 | Recomendador de priorización de trámites/contratos | estados, vencimientos, hitos; alto; datos contractuales | 5/4/5/4/5/5/5/3 | **89** |
| 9 | Predictor de tiempo de atención de trámites | historial de trámites; medio/alto; definición de cierre | 4/4/5/4/4/4/5/3 | **82** |
| 10 | Detector de inconsistencias en pagos/horas/tareas | asistencias, pagos y tareas; alto; datos personales | 4/4/5/4/4/5/5/4 | **84** |
| 11 | Tablero de productividad por proyecto con alertas explicables | horas, tareas y proyectos; alto; definir productividad | 5/5/4/4/4/5/5/2 | **85** |
| 12 | Modelo de estimación de esfuerzo para componentes de expediente | expedientes cerrados, horas y tipo; medio; pocas observaciones | 3/3/5/4/4/5/5/4 | **76** |
| 13 | Sistema de detección de incompatibilidades BIM asistida | modelos BIM/IFC; medio; licencias y cobertura de modelos | 3/3/5/5/4/5/5/5 | **78** |
| 14 | Comprobación automática de reglas en planos/modelos BIM | IFC/Revit y reglas acotadas; medio; formalizar reglas | 3/3/5/5/4/5/5/5 | **78** |
| 15 | Generación asistida y trazable de secciones repetitivas | plantillas, datos estructurados, revisión experta; alto | 4/4/5/4/4/5/5/4 | **84** |
| 16 | Búsqueda semántica con citas en expedientes históricos | documentos autorizados; alto; confidencialidad y evaluación humana | 4/4/5/4/3/4/4/4 | **80** |
| 17 | Predicción de riesgo de observaciones documentales | expedientes/observaciones históricas; medio; etiqueta suficiente | 3/3/5/4/3/5/5/4 | **72** |
| 18 | RPA de consolidación de estados de contratos | fuentes y acciones repetitivas; alto; acceso y excepciones | 5/5/4/4/5/5/5/3 | **88** |
| 19 | Optimización de secuencia de elaboración de componentes | dependencias, tiempos y recursos; medio; modelar precedencias | 4/4/5/4/5/5/5/4 | **86** |
| 20 | Priorización de pruebas del sistema interno con Defects4J y repositorio propio | repositorio/casos de prueba; alto/medio; no exponer código | 4/4/5/5/5/4/4/4 | **86** |

**Descartes preventivos.** No recomendar aún un “generador automático de expedientes completos”, un modelo que apruebe planos, ni un predictor de desempeño individual de trabajadores. El primero es demasiado amplio y difícil de validar; el segundo implica juicio profesional/normativo; el tercero añade riesgos de privacidad, sesgo y medición. Pueden transformarse en líneas futuras solamente con alcance y gobernanza mucho más estrictos.

## Top 10 comparativo

| Ranking | Tema | Ruta Sistemas | Variante Economía | Datos | Viabilidad / complejidad | Puntaje |
|---:|---|---|---|---|---|---:|
| 1 | Validador documental | Motor de reglas + extracción + reportes trazables | Ahorro por revisión y retrabajo evitado | Expedientes autorizados, plantilla y reglas | Muy alta / media | 98 |
| 2 | Versiones, faltantes y nomenclatura | Reglas de repositorio y control de versiones | Costo de no conformidad/documentos reprocesados | Repositorio documental | Muy alta / baja-media | 93 |
| 3 | Clasificador/enrutador documental | NLP/OCR + clasificación supervisada | Horas ahorradas en clasificación y búsqueda | Archivos etiquetables | Alta / media | 90 |
| 4 | Priorización de trámites/contratos | Score explicable y alertas | Riesgo/costo esperado de vencimiento | Estados, hitos y fechas | Alta / media | 89 |
| 5 | RPA de estados de contratos | Automatización de workflow y auditoría | Costo por tiempo administrativo liberado | Fuentes de consulta y registros | Alta / baja-media | 88 |
| 6 | Asignación de especialistas | Modelo de optimización con restricciones | Costo laboral/uso de capacidad | Disponibilidad y competencias | Alta / media | 86 |
| 7 | Secuenciación de componentes | Scheduling con precedencias | Menor plazo/costo indirecto | Tareas y dependencias | Alta / media | 86 |
| 8 | Coherencia partidas–metrados–presupuesto | Reglas y reconciliación de datos | Error/costo de retrabajo evitado | Hojas de una especialidad | Media-alta / media | 86 |
| 9 | Predicción de retrasos | ML + tablero de riesgo | Costo esperado de retraso | Historial de tareas/proyectos | Media-alta / media | 85 |
| 10 | Pruebas del sistema interno | Priorización/analítica de testing | Costo de defectos y tiempo de prueba | Repositorio y pruebas | Media-alta / media | 86 |

## Top 5: por qué son viables

### 1. Validador de consistencia documental

Es el mejor punto de entrada si existen componentes repetitivos. Puede empezar con reglas deterministas, por ejemplo: archivo obligatorio, versión vigente, código presente, coincidencia entre una tabla y el nombre del archivo, o referencia cruzada válida. No necesita entrenar un modelo grande ni datos externos. La evidencia BIM/expedientes peruana (C1–C5) permite contextualizar tiempo, incompatibilidades y documentación; la literatura de comprobación automática (C6–C7) justifica la arquitectura de reglas. El principal peligro es definir reglas ambiguas; se reduce eligiendo 15–30 reglas que un especialista pueda expresar como “si/entonces”, con casos de prueba etiquetados por dos revisores.

### 2. Control de versiones, faltantes y nomenclatura

Es la versión aún más rápida y de menor riesgo del anterior. Se sustenta como Sistemas si se formula como detección automática, trazabilidad, gestión de reglas y evaluación de precisión/recall, no como simple explorador de archivos. La validación puede comparar revisión manual contra alertas del prototipo en un lote histórico. El riesgo es que resulte demasiado simple; se reduce integrando estado de expediente, detección de referencias rotas y flujo de corrección, no solo una lista de archivos.

### 3. Clasificador y enrutador documental

Es viable cuando haya cientos de archivos con clases reconocibles. La tesis incluye extracción, normalización, clasificación, confianza, revisión humana y trazabilidad. C10 y los antecedentes PLN nacionales muestran metodología transferible. Riesgo: falta de etiquetas y documentos muy heterogéneos. Mitigación: comenzar con 3–5 categorías frecuentes, crear una guía de anotación y medir acuerdo entre anotadores antes de entrenar.

### 4. Priorización de trámites y contratos

Conviene si el sistema interno registra fecha de ingreso, vencimiento, responsable, estado y tipo. El aporte es un modelo de prioridad explicable y alertas; no necesita predecir decisiones de una entidad pública. Puede medir recall de casos con vencimiento próximo, precisión de prioridad y tiempo de respuesta. Riesgo: políticas cambiantes o escasos eventos negativos. Mitigación: usar reglas de plazo como baseline y validar primero la calidad de hitos/fechas.

### 5. Optimización de asignación de especialistas

La empresa parece tener tareas, personal, asistencias y proyectos; si esos datos se completan, el tema tiene una doble ruta muy natural. Sistemas resuelve un problema de asignación con competencias, disponibilidad, prioridad y dependencias; Economía valora costo laboral, utilización y plazo. C9 es un antecedente peruano directamente afín. Riesgo: estimar capacidad/competencia y resistencia de usuarios. Mitigación: sistema de recomendación, no decisión automática; piloto con un proyecto y restricciones acordadas.

## Top 3 recomendados

### 1. Sistema de validación automática y trazable de consistencia documental para expedientes técnicos

**Título Sistemas.** “Sistema de validación automática y trazable de consistencia documental para un componente de expedientes técnicos en una empresa consultora”.

**Título Economía.** “Evaluación económica de la reducción de retrabajo mediante validación automática de consistencia documental en expedientes técnicos”.

**Problema y pregunta.** La revisión manual de documentación repetitiva puede consumir tiempo y detectar inconsistencias tardíamente. ¿El sistema propuesto identifica inconsistencias definidas con precisión y recall aceptables, y reduce el tiempo de revisión frente al procedimiento manual?

**Objetivo general.** Desarrollar y evaluar un sistema que valide reglas explícitas de consistencia sobre un componente delimitado de expedientes técnicos y entregue hallazgos trazables para revisión profesional.

**Objetivos específicos.** Levantar el flujo y 15–30 reglas; construir un conjunto autorizado de casos con verdad de referencia; implementar extracción y motor de reglas; comparar con revisión manual; medir desempeño y usabilidad operativa.

**Variables e hipótesis.** Variable independiente: uso del sistema. Dependientes: tiempo de revisión, precisión, recall, F1, inconsistencias detectadas y tasa de retrabajo. H1: el sistema reduce el tiempo mediano de revisión sin disminuir el recall frente a la línea base manual, dentro del tipo documental escogido.

**Datos y fuente.** Copias autorizadas y seudonimizadas de expedientes cerrados o versiones internas; plantilla/estructura de entrega; reglas aprobadas por un especialista. Acceso esperado alto, pero debe constar autorización. No se sube contenido confidencial a servicios externos sin aprobación.

**Método, tecnología y prototipo.** Investigación aplicada / Design Science Research, con experimento antes-después o revisión pareada. Python, PostgreSQL, extracción de PDF/Excel/Word según el componente real, reglas versionadas, API web y auditoría de resultados. Prototipo: carga controlada, reglas ejecutadas, hallazgo con evidencia y cola de revisión.

**Indicadores y validación.** Precisión, recall, F1 por tipo de regla; falsos positivos/negativos; minutos por expediente; porcentaje de hallazgos aceptados por revisor; tasa de retrabajo. Partir el lote por expediente/proyecto para no evaluar sobre copias del mismo documento. La validación profesional solo confirma la corrección de la regla, no delega responsabilidad técnica al sistema.

**Conversión a Economía.** Con las mismas mediciones, estimar horas evitadas, costo por hora, costo del retrabajo y costo de implementar/mantener la solución; comparar escenarios y, si corresponde, beneficio/costo o periodo de recuperación. Reuso estimado: 75–85% de datos, prototipo y resultados técnicos.

**Antecedentes.** C1–C5 para expedientes/BIM y medidas de incompatibilidad/costo/tiempo; C6–C7 para comprobación automática. El aporte propio no es afirmar cumplimiento normativo total, sino automatizar reglas internas acotadas y auditables.

**Riesgos, reducción, dificultad/tiempo.** Riesgo principal: reglas imprecisas y documentos heterogéneos. Reducir con un solo componente, un tipo de archivo prioritario y reglas deterministas antes de OCR/LLM. Dificultad media; tiempo medio (piloto de 2–3 semanas, desarrollo/evaluación 8–12 semanas, sujeto a la disponibilidad real).

### 2. Modelo predictivo explicable para identificar riesgo de retraso en tareas de proyectos

**Título Sistemas.** “Modelo predictivo explicable para la identificación temprana del riesgo de retraso en tareas de proyectos de una empresa consultora”.

**Título Economía.** “Estimación del impacto económico de la mitigación temprana de retrasos en proyectos de consultoría”.

**Problema y pregunta.** Los proyectos dependen de tareas, responsables y documentos, pero el riesgo se detecta tarde. ¿Un modelo entrenado con historia de tareas identifica con anticipación tareas que finalizarán tarde mejor que una regla basada solo en proximidad de fecha?

**Objetivo general y específicos.** Construir y validar un sistema de alerta explicable; auditar calidad de estados/fechas; definir retraso operacionalmente; diseñar variables sin fuga temporal; comparar baselines; evaluar interpretación con responsables.

**Variables e hipótesis.** Atributos disponibles antes del vencimiento —tipo, prioridad, estimación, avance, cambios de responsable, dependencias, carga agregada, días restantes— → retraso binario o días de atraso. H1: el modelo supera a la regla de fecha en PR-AUC/recall bajo una capacidad fija de atención. No usar evaluaciones subjetivas de personas como predictor inicial.

**Datos/fuente.** Historial anonimizado del módulo interno de tareas/proyectos, complementado con observación del flujo. Acceso alto si existen marcas de creación, cambio, cierre y vencimiento; si hay menos de aproximadamente decenas de proyectos o pocos retrasos, cambiar a reglas/analítica descriptiva en vez de ML.

**Método, tecnología, prototipo.** CRISP-DM y experimento temporal; Python, PostgreSQL, scikit-learn/XGBoost, SHAP y dashboard. Prototipo: score, explicación de factores disponibles y lista priorizada; no sanciona ni evalúa trabajadores.

**Indicadores/validación.** PR-AUC, recall@k, precisión@k, F1, Brier/calibración, días de anticipación y tiempo de respuesta. Entrenar con periodos anteriores y probar con periodos posteriores. Comparar contra regla de plazo y regresión logística.

**Conversión a Economía.** Valorar escenarios de días de demora evitados, horas de coordinación y penalidades/costo de oportunidad solo cuando estén documentadas. Reuso: 70–80%.

**Antecedentes.** C2 aporta medición de tiempos/retrasos en elaboración de expediente; C8 aporta un antecedente empresarial de gestión de tareas; la formulación ML exige completar antecedentes específicos de predicción de retrasos antes del proyecto.

**Riesgos y tiempo.** Riesgo de historia insuficiente, mala calidad de fechas o cambios de proceso. Mitigar con auditoría de datos de una semana y un diccionario de eventos. Dificultad media; tiempo medio (10–14 semanas tras confirmar dataset).

### 3. Sistema de optimización para asignar especialistas a tareas de expedientes técnicos

**Título Sistemas.** “Sistema de optimización multiobjetivo para la asignación de especialistas a tareas de elaboración de expedientes técnicos”.

**Título Economía.** “Modelo de asignación óptima de especialistas para minimizar costo laboral y plazo en la elaboración de expedientes técnicos”.

**Problema y pregunta.** Asignar actividades de especialidades a personal con competencias y disponibilidad puede provocar sobrecarga y retrasos. ¿Un modelo de optimización produce asignaciones factibles con menor costo/plazo o mejor balance de carga que la regla actual?

**Objetivo general y específicos.** Modelar restricciones; implementar solucionador; comparar contra histórico/regla manual; analizar sensibilidad; presentar asignaciones explicables y editables.

**Variables e hipótesis.** Competencia, disponibilidad, costo/hora, duración estimada, prioridad, dependencia y capacidad → costo total, makespan, carga máxima y factibilidad. H1: bajo las mismas restricciones, la solución propuesta reduce costo o plazo, o mejora balance, frente al baseline acordado.

**Datos/fuente.** Módulos internos de trabajadores, asistencias, contratos, tareas y proyectos; catálogo de competencias validado por responsable. Pseudonimizar personas y usar bandas de costo; acceso medio-alto condicionado por autorización de RR. HH.

**Método, tecnología y prototipo.** Investigación aplicada, modelamiento y experimento computacional. Python, OR-Tools o Pyomo, PostgreSQL y app web. Prototipo: captura de restricciones, ejecución, comparación de escenarios y justificación de incompatibilidades.

**Indicadores/validación.** Factibilidad, costo, makespan, utilización, desviación de carga, tiempo de cómputo y aceptación de especialistas como criterio secundario. Usar instancias históricas anonimizadas y escenarios sintéticos para sensibilidad; no atribuir causalidad a un histórico sin control.

**Conversión a Economía.** Es la extensión más directa: misma función objetivo con valoración de costos, productividad y escenarios; reuso 80–90%.

**Antecedentes.** C9 describe una solución peruana con control de gastos por proyecto y sugerencia de personal mediante GRASP; C2–C5 contextualizan la relevancia de coordinación de especialidades, tiempo y costo en expedientes.

**Riesgos y tiempo.** Riesgo: datos de habilidades/duración no estructurados y objetivo gerencial ambiguo. Mitigar con una especialidad o proyecto piloto, 3–5 restricciones innegociables y escenarios validados por la jefatura. Dificultad media-alta; tiempo medio (12–16 semanas).

## Protocolo de decisión: piloto de 10 días hábiles

| Día | Validador documental | Predicción de retraso | Asignación de especialistas |
|---:|---|---|---|
| 1–2 | Elegir un componente, reglas y dueño técnico | Extraer diccionario y conteos de tareas | Definir recursos, tareas y restricciones |
| 3–4 | Seleccionar 20–40 casos autorizados y etiquetar | Auditar fechas, estados y cantidad de retrasos | Preparar una instancia histórica anonimizada |
| 5–6 | Implementar 5 reglas y medir línea base | Entrenar baseline de regla/logística | Resolver baseline manual/heurístico |
| 7–8 | Evaluar precision/recall y minutos | Evaluar temporalmente PR-AUC/recall | Comparar costo/plazo/factibilidad |
| 9–10 | Revisar con especialista y decidir escalar | Confirmar valor de alerta y datos | Validar restricciones y utilidad operativa |

Escoger el tema cuyo piloto tenga datos autorizados, métrica calculable, línea base clara y resultado reproducible. Si los tres pilotos fallan, conservar la evidencia y volver a la opción de bajo riesgo: control de versiones/faltantes/nomenclatura.

## Registro de brechas y criterio de parada

| Brecha | Estado | Acción necesaria |
|---|---|---|
| Número/calidad de expedientes y reglas | No verificado | Inventario y autorización interna. |
| Historial de tareas con fechas y estados | No verificado | Exportación de muestra y auditoría de completitud. |
| Competencias, disponibilidad y costos | No verificado | Catálogo aprobado y bandas anonimizadas. |
| Requisitos académicos de la Escuela | Pendiente | Obtener reglamento/formato oficial. |
| Antecedentes específicos de la tesis seleccionada | Parcial | Completar al menos 15 fuentes recientes para el título final. |

La búsqueda se detuvo después de fuentes peruanas directas sobre expedientes/BIM, revisiones de comprobación automática y antecedentes de Sistemas sobre tareas, PLN y asignación. Esa evidencia basta para elegir qué piloto realizar; una búsqueda más amplia antes de saber qué datos internos existen tendría menor valor. Ningún título queda elegido por este informe.
