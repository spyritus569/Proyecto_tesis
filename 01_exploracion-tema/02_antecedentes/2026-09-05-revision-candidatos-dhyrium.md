# Revisión de antecedentes y calibración UNA — candidatos Dhyrium

**Fecha de consulta:** 2026-09-05.  
**Propósito:** profundizar la elegibilidad de las fichas 31–34 antes de crear perfiles de tesis o elegir un tema. No es todavía el capítulo de antecedentes del proyecto.

## Método y límites

Se revisaron consultas por palabras clave dentro de la colección de Ingeniería de Sistemas indicada en `00_gestion/repositorios-tesis-una.md` (trazabilidad, tareas, validación, automatización y metrados), restringiendo la interpretación a los resultados que el repositorio mostró. La interfaz devolvió resultados recientes de sistemas aplicados y de validación automatizada; para expedientes/metrados también devolvió registros BIM de la UNAP. Estos últimos se usan como **calibración temática local**, no como prueba de que correspondan a Ingeniería de Sistemas: antes de citarlos en un proyecto debe verificarse su facultad y metadatos en la ficha del ítem.

La búsqueda internacional combinó revisiones sistemáticas y artículos de síntesis con estudios metodológicos. Se registra URL persistente/DOI, fecha y relación con el candidato. La selección es inicial: el título que llegue a perfil deberá ampliar y depurar su conjunto hasta, como mínimo, 15 antecedentes recientes y directamente comparables.

## Hallazgos de la colección UNA

| Consulta / resultado mostrado | Fecha o año mostrado | Uso de calibración | Candidatos |
|---|---:|---|---|
| [Evaluación automatizada de accesibilidad web mediante inteligencia artificial para análisis de criterios semánticos, 2025](https://repositorio.unap.edu.pe/collections/d9688129-331b-4982-85d5-4c78b588c77c) | 2025 | Muestra que la colección presenta una línea reciente de validación automatizada con métricas técnicas; no es tema idéntico ni antecedente documental. | 33 |
| [Automatización con visión artificial para la caracterización automática de fotografías de carnets de postgrado según normativas SUNEDU en la UNA, 2025](https://repositorio.unap.edu.pe/collections/d9688129-331b-4982-85d5-4c78b588c77c) | 2025 | Antecedente de la colección para automatización de reglas/criterios y comparación con revisión manual. El dominio y la técnica no se transfieren automáticamente al expediente técnico. | 33 |
| [Evaluación de la metodología Bridge Information Modeling… Nogalani, 2023](https://repositorio.unap.edu.pe/handle/20.500.14082/22812) | 2023 | Registro UNAP encontrado al consultar metrados/expediente. Compara flujo BrIM y convencional, con tiempo, costo y calidad de entregables. Confirmar unidad académica antes de usar como antecedente por facultad. | 34 |
| [Evaluación de implementación BIM para optimizar la elaboración del expediente técnico… Juliaca, 2023](https://repositorio.unap.edu.pe/handle/20.500.14082/25244) | 2023 | Registro UNAP para contexto local de expediente, planos y metrados; calibra la relevancia del problema, no valida por sí solo un motor de reglas. Confirmar unidad académica. | 34 |

**Resultado negativo relevante.** Con las consultas aplicadas no se verificó una tesis reciente e inequívoca de la colección de Sistemas que sea idéntica a trazabilidad de eventos de tareas o alertas de retraso. Esto no demuestra ausencia total; obliga a una segunda búsqueda con palabras clave del perfil y filtros de año cuando dichos perfiles existan.

## Antecedentes internacionales verificables

| Código | Fuente | Tipo / aporte verificable | Relación y límite |
|---|---|---|---|
| I1 | [Vidgof et al. (2023), *Event Log Data Quality Issues and Solutions*](https://doi.org/10.3390/math11132858) | Revisión y encuesta sobre problemas de calidad y preprocesamiento de registros de eventos. | Directo para 31: sustenta medir completitud, timestamps y consistencia antes de analizar el proceso; no mide el efecto en Dhyrium. |
| I2 | [Santos et al. (2021), *Event Log Preprocessing for Process Mining: A Review*](https://doi.org/10.3390/app112210556) | Revisión de técnicas de limpieza/preparación de logs para minería de procesos. | Directo para 31 y condición metodológica para 32. |
| I3 | [Fahland et al. (2024), *Process-Data Quality: The True Frontier of Process Mining*](https://doi.org/10.1145/3613247) | Artículo de síntesis sobre calidad de datos de proceso y sus retos. | Directo para 31: respalda formular el aporte como instrumentación y calidad, no como vigilancia individual. |
| I4 | [Park, Cho y Lee (2024), revisión de minería de procesos](https://doi.org/10.1016/j.eswa.2023.122435) | Revisión que identifica descubrimiento, conformidad y predicción como líneas de investigación. | Contexto para 31–32; no sustituye validación empírica. |
| I5 | [Rogge-Solti y Weske (2010), *Time Prediction Based on Process Mining*](https://doi.org/10.1016/j.is.2010.04.001) | Propone predicción de tiempo restante desde logs de eventos y discute evaluación de predicción. | Directo para la formulación futura de 32; exige log temporal válido. |
| I6 | [Teinemaa et al. (2019), revisión y benchmark de predicción de tiempo restante](https://doi.org/10.1145/3301300.3301309) | Revisión/taxonomía y comparación cruzada de métodos con conjuntos reales. | Directo para 32: la comparación con baselines y partición temporal debe planificarse recién cuando exista etiqueta. |
| I7 | [Galanti et al. (2024), *Predictive process monitoring: concepts, challenges, and future research directions*](https://doi.org/10.1007/s44311-024-00002-4) | Artículo de síntesis de predicción de procesos y desafíos. | Refuerza que el modelo no es elegible sin definiciones de resultado y datos prospectivos confiables. |
| I8 | [Zhang et al. (2023), *Rule capture of automated compliance checking of building requirements: a review*](https://doi.org/10.1680/jsmic.23.00002) | Revisión de captura de reglas para comprobación automática; señala límites frente a ambigüedad y representaciones. | Directo para 33: priorizar reglas deterministas, versionadas y revisables; no prometer aprobación normativa. |
| I9 | [Eastman et al. (2009), *Automatic rule-based checking of building designs*](https://doi.org/10.1016/j.autcon.2009.07.002) | Artículo fundacional de arquitectura funcional para comprobación basada en reglas sobre BIM. | Marco técnico para 33/34; antiguo, por lo que debe acompañarse de literatura reciente. |
| I10 | [Lee, Ji y Ostwald (2026), revisión sistemática de comprobación automática](https://doi.org/10.1016/j.autcon.2026.106859) | Revisión sistemática de 88 estudios sobre comprobación automática. | Contexto de frontera para 33; verificar acceso al texto completo al preparar estado del arte final. |
| I11 | [Alathamneh, Collins y Azhar (2024), *BIM-based quantity takeoff*](https://doi.org/10.1016/j.autcon.2024.105549) | Revisión PRISMA de 52 artículos sobre quantity takeoff basado en BIM: beneficios, desafíos y oportunidades. | Directo para 34: sustenta la relevancia de exactitud/completitud y las restricciones de implementación; no prueba que un solo caso sea generalizable. |

## Síntesis por candidato

| Ficha | Antecedentes: evaluación | Brecha investigable y formulación prudente | Cambio de elegibilidad |
|---|---|---|---|
| 31 — trazabilidad orientada a eventos | **Fuerte y directamente comparable.** I1–I4 muestran que la calidad, extracción y preparación de eventos son problemas técnicos reconocidos de la minería de procesos. | Diseño e implantación de una bitácora mínima para tareas interdependientes; evaluar calidad del registro y capacidad de reconstruir el flujo. No afirmar que registra el desempeño real ni productividad individual. | Se mantiene como prioridad. Sube antecedentes de 4 a **5/5**, condicionado a un piloto prospectivo autorizado. |
| 32 — alertas de retraso | **Fuerte como campo, insuficiente para esta empresa.** I5–I7 ofrecen métodos y baselines, pero todos requieren tiempos/resultados bien definidos. | No existe brecha empírica abordable aún: Dhyrium no tiene vencimientos usados ni `startTime`/`endTime` poblados para el corte auditado. La contribución actual es instrumentación, no predicción. | Se mantiene no elegible. Antecedentes pasan a **5/5**, pero datos y validación continúan en 1/5. |
| 33 — validador documental | **Fuerte y pertinente, con adaptación.** I8–I10 respaldan comprobación de reglas y advierten ambigüedad/interoperabilidad; el resultado UNA 2025 calibra una tesis aplicada de validación automática. | Validar consistencia interna y metadatos/documentos con reglas delimitadas; cola de hallazgos trazables para revisión humana. No interpretar requisitos jurídicos/técnicos ambiguos. | Se mantiene elegible condicionada. Antecedentes se sostienen en **5/5**; el cuello de botella es muestra autorizada y verdad de referencia. |
| 34 — metrados | **Fuerte en problema y métodos, débil en datos de caso.** I11 y los registros UNAP 2023 conectan medición, tiempo, costo y calidad de metrados. | Comparar reglas aritméticas/estructurales frente a una revisión experta, sobre una plantilla/caso autorizado y casos sintéticos. No usar aprendizaje estadístico ni afirmar generalización. | Se mantiene piloto limitado. Antecedentes se sostienen en **5/5**; datos continúan en 2/5 por un único proyecto. |

## Priorización actualizada

La evidencia bibliográfica ya no discrimina por sí sola entre los cuatro temas: hay literatura suficiente para 31, 32, 33 y 34. La discriminación real es la evidencia interna y la capacidad de validar:

1. **31 — trazabilidad de eventos:** mejor balance entre antecedentes, problema confirmado y piloto viable tras instrumentación.
2. **33 — validador documental:** alternativa sólida si se autoriza un lote y reglas; posiblemente permite un experimento más corto.
3. **34 — metrados:** antecedentes fuertes y extensión económica clara, pero solo como caso de estudio controlado hasta ampliar cobertura.
4. **32 — alertas de retraso:** conservar como línea posterior; no invertir en modelado predictivo antes de producir y auditar datos futuros.

## Próxima evidencia requerida antes de un perfil

- **31:** diccionario de eventos, un responsable del proceso, periodo de observación y definición de línea base agregada.
- **32:** cumplimiento sostenido de inicio, vencimiento, fin y causas de reprogramación; luego una auditoría de distribución de retrasos y fuga temporal.
- **33:** 20–40 casos autorizados, 15–30 reglas con ejemplos positivo/negativo y revisión independiente de la verdad de referencia.
- **34:** una plantilla/libro autorizado, 10–20 reglas, casos sintéticos de error y validación por especialista; ampliar a más casos si se busca inferencia fuera del estudio de caso.

## Búsquedas a continuar

Registrar una nueva ficha por cada artículo que supere la lectura de texto completo. Consultas iniciales reproducibles:

- `("event log" OR "process mining") AND (data quality OR timestamp OR lifecycle) AND task`
- `("predictive process monitoring" OR "remaining time prediction") AND (deadline OR delay)`
- `("automated compliance checking" OR "rule-based checking") AND (document OR BIM)`
- `("quantity takeoff" OR metrados) AND (validation OR consistency OR BIM)`

No se transfiere esta bibliografía a `03_proyecto/referencias.bib` mientras no exista tema elegido.
