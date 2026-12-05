# Perfil: validador documental trazable Dhyrium

## Estado

elegido

## Ficha candidata de origen

[33 — Validador trazable de consistencia documental](../../01_exploracion-tema/01_temas-candidatos/33-validador-documental-dhyrium.md).

## Título elegido

**Efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de expedientes técnicos.**

El título formula un efecto evaluable de una implementación, no solo desarrollo de software. El alcance operativo se limita a Estudios Básicos. La entidad participante y su ubicación se mantienen en la delimitación metodológica, no en el título.

## Problema y pregunta de investigación

La revisión documental de Estudios Básicos requiere verificar de forma repetitiva presencia de archivos, identificadores, versiones y referencias internas. La evaluación profunda de todas las especialidades no es necesaria ni viable, debido a la diversidad de archivos técnicos. El alcance común abarcará las seis especialidades definidas por el esquema documental interno autorizado y el alcance profundo se limitará al Estudio de Demanda y al Proyecto de Demolición. Se requieren dieciocho expedientes elegibles con ambos componentes y texto extraíble, sujetos a autorización y anonimización. Tres expedientes adicionales se usarán solo para el diagnóstico manual previo.

**Pregunta:** ¿Cuál es el efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de dieciocho expedientes técnicos?

## Objetivo general

Evaluar el efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de expedientes técnicos.

## Objetivos específicos

1. Delimitar reglas comunes para seis especialidades y reglas profundas para Demanda y Demolición.
2. Implementar un sistema local con reglas versionadas, recuperación aumentada y evidencia trazable.
3. Construir una verdad de referencia con dos revisiones expertas independientes de los revisores de tiempo.
4. Comparar revisión manual, revisión solo por reglas y revisión híbrida mediante tiempo humano neto, tiempo de máquina, F1 profundo, cobertura de reglas, aceptación experta y trazabilidad.

## Hipótesis

La modalidad de revisión modifica el tiempo humano neto de revisión documental de Estudios Básicos en el caso de estudio. La modalidad híbrida reduce el tiempo profundo y mantiene un F1 no inferior en más de 0.05 frente a la revisión manual y a la modalidad solo por reglas.

## Unidad de análisis, ámbito y periodo

- **Unidad:** expediente técnico autorizado con el conjunto documental de Estudios Básicos, incluido un Estudio de Demanda y un Proyecto de Demolición utilizables.
- **Ámbito:** una empresa consultora de Puno y un entorno de análisis controlado.
- **Periodo:** preparación administrativa en 2026 y desarrollo, evaluación y análisis en 2027.
- **Muestra:** dieciocho expedientes autorizados, seleccionados intencionalmente y elaborados aproximadamente entre 2020 o 2021 y 2026. Cada uno debe incluir archivos PDF con texto extraíble o fuentes equivalentes para Demanda y Demolición.

## Calibración con repositorio institucional

La revisión de la colección UNA de Ingeniería de Sistemas del 2026-09-05 encontró tesis recientes sobre validación automatizada; calibra la viabilidad de una tesis aplicada, no un antecedente idéntico. La evidencia y el corpus de 15 antecedentes se registran en [la ficha de antecedentes del perfil](../../01_exploracion-tema/02_antecedentes/2026-09-07-perfil-validador-documental-dhyrium.md).

## Antecedentes nacionales priorizados

- Alcántara López (2021), [Sistema web en el proceso de gestión documental de expedientes técnicos](https://hdl.handle.net/20.500.12692/83242), se conserva como antecedente nacional identificatorio por su título y contexto. Su texto completo está restringido, por lo que no se citan método, porcentajes ni resultados.
- Cabrera Chávarri (2023), [Automatización de procesos en las fases de diseño y documentación de expedientes técnicos](http://hdl.handle.net/20.500.14074/5923), respalda la factibilidad de automatizar tareas documentales, aunque se limita a BIM/VDC y programación visual.
- Huaman Tapia y Salinas Piña (2022), [Propuesta de gestión de la información para mejorar la eficiencia en la formulación de expedientes técnicos](https://hdl.handle.net/20.500.14005/13225), aporta el problema de disponibilidad y eficiencia de información; se trata como propuesta factible, no como efecto medido.
- Ballena Rodríguez (2020), [Factores determinantes de la calidad del expediente técnico](https://hdl.handle.net/20.500.12692/48602), fundamenta la relevancia de los componentes documentales para la calidad del expediente, sin extender sus resultados a una validación automática.

El antecedente local de contexto es Cutipa Quispe (2025), [implementación BIM en un expediente técnico de Juliaca](https://repositorio.unap.edu.pe/handle/20.500.14082/25244). Sirve para ubicar el estudio en Puno, pero no como antecedente directo de Ingeniería de Sistemas.

## Restricciones críticas

- No hay autorización actual para extraer contenido de expedientes.
- Los 50 artefactos documentales observados en Dhyrium sirven para piloto funcional, no para aprendizaje automático.
- El sistema no aprobará expedientes ni emitirá conclusiones técnicas, legales o normativas.
- El primer componente debe limitarse a presencia, metadatos, nomenclatura, versión, código e identificadores o referencias cruzadas explícitas.
- La recuperación aumentada y el modelo de lenguaje local integran la intervención solo para Demanda y Demolición. Las otras especialidades recibirán reglas comunes sin análisis de contenido técnico pesado.
- Ninguna salida generada por un modelo de lenguaje se tratará como hallazgo válido sin contrastarla con el dato fuente, la regla aplicable y la decisión del especialista.
- La medición principal requiere dos revisores especialistas y dos especialistas independientes para la verdad de referencia. Los cuatro participantes deberán otorgar consentimiento informado. Los tiempos se anonimizarán y no se usarán para evaluación laboral.
- Si no se reúnen dieciocho expedientes elegibles, el estudio se declarará piloto de factibilidad y limitará sus conclusiones a resultados descriptivos.

## Estado de transición

El perfil fue elegido el 2026-10-13 y se reformuló el 2026-10-16 a dieciocho expedientes experimentales asignados aleatoriamente a secuencias contrabalanceadas, tres expedientes diagnósticos adicionales, dos revisores y dos especialistas independientes. La ejecución aún requiere autorización escrita, la lista autorizada de seis especialidades, anonimización, reglas con ejemplos, consentimiento, práctica y congelamiento del protocolo. La evidencia exploratoria se conserva en [la selección mínima del 2026-10-13](../../01_exploracion-tema/02_antecedentes/2026-10-13-seleccion-minima-antecedentes-validador-sistemas.md).
