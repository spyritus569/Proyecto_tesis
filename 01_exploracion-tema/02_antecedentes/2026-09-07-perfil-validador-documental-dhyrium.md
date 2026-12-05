# Antecedentes y factibilidad para el perfil de validador documental Dhyrium

**Fecha de consulta:** 2026-09-07  
**Perfil calibrado:** [perfil-validador-documental-dhyrium.md](../../../00_gestion/perfiles/perfil-validador-documental-dhyrium.md)  
**Propósito:** sustentar un perfil en desarrollo. No equivale a la selección definitiva del tema ni traslada bibliografía a 03_proyecto/referencias.bib.

## Pregunta acotada

La revisión se orientó a sistemas de comprobación automática de requisitos e información documental en AEC, no a sistemas que aprueben expedientes. La adaptación investigable para Dhyrium es un motor de reglas deterministas, versionadas y trazables que contraste una muestra autorizada con una verdad de referencia elaborada por especialistas.

La coincidencia es metodológica y no literal: la mayor parte de la literatura trabaja con BIM, modelos o reglamentos. Sirve para decidir qué tipo de regla y evidencia puede automatizarse; no prueba que el sistema propuesto tenga resultados en la consultora ni que interprete normas peruanas.

## Corpus seleccionado

| Nº | Antecedente verificable | Aporte para el perfil | Límite de transferencia |
|---:|---|---|---|
| 1 | Amor y Dimyadi (2021), [DOI](https://doi.org/10.1016/j.dibe.2020.100039) | Sintetiza retos de formalizar requisitos, datos e interoperabilidad para comprobación automática. | Revisión de campo; no es experimento en expedientes peruanos. |
| 2 | Zheng et al. (2022), [DOI](https://doi.org/10.1016/j.autcon.2022.104524) | Evalúa representación e interpretación de reglas con conocimiento de dominio. | Es una propuesta sobre modelos de construcción. |
| 3 | Zhang et al. (2023), [DOI](https://doi.org/10.1016/j.autcon.2022.104688) | Distingue capacidades y tipos de reglas; respalda excluir reglas ambiguas del motor inicial. | Su dominio son regulaciones de edificios de salud. |
| 4 | Makisha (2023), [DOI](https://doi.org/10.3390/civileng4020022) | Analiza por qué no todo texto normativo es traducible a formato legible por máquina. | No evalúa Dhyrium ni documentos de la empresa. |
| 5 | Zou et al. (2023), [DOI](https://doi.org/10.1061/JMENEA.MEENG-5051) | Estudio multicaso de adopción; sustenta involucrar al especialista y al dueño del proceso. | No mide precisión o tiempos de un prototipo local. |
| 6 | Beach et al. (2024), [DOI](https://doi.org/10.1016/j.aei.2023.102288) | Valida una arquitectura de servicios de comprobación; respalda separar entrada, regla, ejecución y reporte. | Arquitectura de cumplimiento digital, no un componente documental particular. |
| 7 | Nuyts et al. (2024), [DOI](https://doi.org/10.1016/j.aei.2024.102443) | Compara enfoques de validación de datos y requisitos. | Trabaja con requisitos de accesibilidad y datos estructurados. |
| 8 | Pauwels et al. (2024), [DOI](https://doi.org/10.1016/j.aei.2024.102426) | Reporta clasificación de reglas, arquitectura y casos de uso de validación técnica. | El resultado no debe extrapolarse al tamaño de efecto de este estudio. |
| 9 | Ren et al. (2024), [DOI](https://doi.org/10.1016/j.aei.2024.102409) | Propone comprobación de restricciones cuantitativas y cualitativas en construcción. | No autoriza a usar reglas cualitativas ambiguas sin revisión humana. |
| 10 | Solihin et al. (2024), [DOI](https://doi.org/10.1016/j.autcon.2024.105406) | Presenta una prueba de concepto de verificación de reglas e interoperabilidad. | Se centra en BIM y manufactura prefabricada. |
| 11 | Yang y Zhang (2024), [DOI](https://doi.org/10.1016/j.autcon.2024.105817) | Mide automatización de transformación de información de códigos; confirma la necesidad de evaluar precisión y exhaustividad. | Emplea datos y técnicas distintos; no justifica usar IA generativa sobre expedientes internos. |
| 12 | Kruiper et al. (2024), [DOI](https://doi.org/10.1016/j.aei.2024.102653) | Propone una estrategia de PLN y plataforma; identifica desafíos de corpus y vocabulario. | La primera versión de Dhyrium no requiere PLN si las reglas son deterministas. |
| 13 | Recski et al. (2025), [DOI](https://doi.org/10.1007/s10579-024-09747-7) | Aporta un corpus legal anotado y evidencia de la dificultad de extraer atributos y modalidades. | Es regulación alemana y no sirve como conjunto de entrenamiento local. |
| 14 | Hettiarachchi et al. (2025), [DOI](https://doi.org/10.1038/s41597-024-04320-x) | Documenta un corpus para generación de reglas y su estrategia de anotación. | Es un recurso externo; no se mezclará con datos confidenciales. |
| 15 | Lee, Ji y Ostwald (2026), [DOI](https://doi.org/10.1016/j.autcon.2026.106859) | Revisión sistemática reciente: separa interpretación, preparación, ejecución, reporte y decisión. | Se usa como mapa del campo, no como evidencia de efecto en la empresa. |

## Antecedentes nacionales priorizados

| Nº | Antecedente verificable | Evidencia relevante | Uso y límite en el perfil |
|---:|---|---|---|
| N1 | Alcántara López (2021), [Sistema web en el proceso de gestión documental de expedientes técnicos](https://hdl.handle.net/20.500.12692/83242) | El registro institucional confirma el título y la procedencia, pero el texto completo está restringido. Solo se conserva un PDF parcial de portada e índices. | Antecedente identificatorio del problema de gestión documental. No se citan método, indicadores, porcentajes ni resultados hasta disponer del texto completo mediante acceso autorizado. |
| N2 | Cabrera Chávarri (2023), [Automatización de procesos en diseño y documentación de expedientes técnicos](http://hdl.handle.net/20.500.14074/5923) | Aplicó VDC/BIM, Revit y Dynamo sobre el expediente de la Aldea Infantil San Antonio de Cajamarca; reporta visualización, detección de incompatibilidades y cálculos más confiables. | Aporta factibilidad de automatización documental; es Ingeniería Civil y no prueba una validación trazable basada en reglas. |
| N3 | Huaman Tapia y Salinas Piña (2022), [Propuesta de gestión de la información para expedientes técnicos](https://hdl.handle.net/20.500.14005/13225) | Identificó problemas de disponibilidad y eficiencia de información; levantó procesos, aplicó encuesta, propuso interfaz y simuló factibilidad. | Sustenta el problema de información; se cita como propuesta, no como efecto empírico. |
| N4 | Ballena Rodríguez (2020), [Factores determinantes de la calidad del expediente técnico](https://hdl.handle.net/20.500.12692/48602) | Análisis documental de 113 fichas de evaluación calificadas por expertos; identificó factores técnicos y de gestión asociados a calidad. | Sustenta la relevancia de componentes documentales; no autoriza inferencias sobre automatización. |
| N5 | Cutipa Quispe (2025), [implementación BIM en un expediente técnico de Juliaca](https://repositorio.unap.edu.pe/handle/20.500.14082/25244) | Estudio de contexto local sobre expediente técnico en Juliaca mediante BIM. | Antecedente contextual de Puno; no se presenta como antecedente equivalente de Sistemas. |

## Conclusión de antecedentes

El corpus supera el umbral de 15 fuentes actuales y comparables por método. La convergencia es clara: un sistema defendible debe conservar fuente y versión de la regla, preparar datos mínimos, ejecutar reglas explícitas y producir un reporte revisable. Los antecedentes también justifican el límite principal del perfil: **solo reglas objetivas y casos autorizados**, con persona especialista responsable de la decisión final.

## Evidencia de datos y alcance que sí es viable

La cobertura agregada del 2026-09-03 registra 50 artefactos documentales, dos documentos de contrato y un folio. Es suficiente para preparar un piloto, pero no para entrenar un modelo complejo ni para afirmar generalización estadística. Si la empresa dispone de muchos expedientes aprobados fuera del corte del sistema, estos deben incorporarse mediante un inventario autorizado; su mera disponibilidad no autoriza extracción ni publicación.

La unidad de análisis propuesta evita procesar expedientes enormes como un bloque. Será un **caso de validación** compuesto por el conjunto mínimo de archivos y metadatos de un solo componente documental. Las opciones prioritarias para seleccionar con el especialista son:

1. Índice y relación de archivos: presencia, duplicidad, nomenclatura, formato y correspondencia índice-archivo.
2. Carátula o ficha documental y documentos asociados: coincidencia de código, versión, fecha y denominación del proyecto.
3. Referencias cruzadas explícitas entre documentos: existencia y consistencia de identificadores previamente definidos.

No deben incluirse inicialmente la evaluación de cálculos, metrados, planos, interpretación normativa, calidad de ingeniería, firmas válidas ni cumplimiento legal. Esas decisiones son semánticas o técnicas, requieren fuentes adicionales y no tienen una verdad de referencia sencilla para esta primera investigación.

## Insumos que faltan antes del piloto

| Insumo | Mínimo verificable | Responsable esperado |
|---|---|---|
| Autorización | Alcance, finalidad, periodo, conservación y datos excluidos por escrito. | Dueño del proceso o dato. |
| Componente documental | Un componente único y estable, con índice o lista de verificación existente. | Especialista documental. |
| Reglas | 15 a 30 reglas objetivas; identificador, fuente, versión y ejemplos positivo/negativo. | Especialista y tesista. |
| Muestra | 20 a 40 casos autorizados, o menos si se declara piloto; diversidad de casos y versiones. | Responsable del proceso. |
| Verdad de referencia | Ficha por caso; revisión experta y segundo revisor en al menos 20 % de casos. | Especialistas. |
| Datos mínimos | Archivo o texto autorizado, tipo, nombre, versión, fecha, código y relaciones permitidas. | Tesista bajo protocolo. |
| Línea base | Tiempo manual y hallazgos de la ficha de revisión. | Revisor o tesista observado. |

## Estrategia de validación

La comparación debe ser pareada: cada caso pasa por revisión manual y por revisión asistida, alternando el orden. Se calcula tiempo por caso, precisión, exhaustividad, F1, falsos positivos y falsos negativos contra la verdad de referencia. Se analizan las diferencias de tiempo por caso con estadísticos descriptivos y una prueba pareada apropiada a la distribución. Los hallazgos se informan por regla para no ocultar fallas de una regla con el promedio global.

## Búsqueda reproducible

Consultas ejecutadas el 2026-09-07:

- "automated compliance checking" AND "rule representation" AND construction
- "automated compliance checking" AND document AND traceability
- "technical requirements validation" AND rule checking AND BIM
- "construction compliance checking" AND adoption AND case study

Fuentes de verificación: editoriales y repositorios académicos con DOI (Elsevier, ASCE, Springer Nature, MDPI, UCL Discovery, TU/e y Ghent University). Se priorizaron artículos revisados por pares de 2021-2026, más la metodología de Diseño de Ciencia para el diseño del estudio.
