# 33 — Validador trazable de consistencia documental

**Estado:** tema elegido el 2026-10-13; piloto condicionado a una muestra autorizada.  
**Puntuación actual:** 74/100.  
**Evidencia de datos:** [contexto Dhyrium](../03_datos-disponibles/dhyrium/contexto-software.md), [cobertura](../03_datos-disponibles/dhyrium/cobertura-y-calidad.md) y [protocolo de confidencialidad](../04_factibilidad/dhyrium/protocolo-confidencialidad.md).
**Antecedentes revisados:** [revisión 2026-09-05](../02_antecedentes/2026-09-05-revision-candidatos-dhyrium.md) y [corpus del perfil 2026-09-07](../02_antecedentes/2026-09-07-perfil-validador-documental-dhyrium.md).

## Ruta de Ingeniería de Sistemas

**Título de perfil:** “Efecto de un sistema trazable de validación documental en la eficiencia de revisión de expedientes técnicos de una empresa consultora de Puno, 2026”.

El título tiene 23 palabras y formula una relación evaluable; no presenta el desarrollo del sistema como el único fin de la investigación.

El sistema ya dispone de soporte para artefactos, versiones, documentos de contrato y folios. La investigación debe elegir un componente repetitivo y reglas que un especialista pueda formular de manera verificable: presencia de entregables, nomenclatura, versiones, códigos o referencias cruzadas. El resultado es una cola de hallazgos con evidencia, no una aprobación técnica, normativa ni legal del expediente.

**Método y validación:** Design Science Research y revisión pareada de un lote autorizado. Indicadores: precisión, recall, F1, minutos de revisión, hallazgos aceptados y falsos positivos por regla.

## Ruta de Ingeniería Económica

Usar las mismas mediciones para valorar horas de revisión y retrabajo evitados frente al costo de desarrollo/operación. Reuso esperado alto, siempre con costos agregados.

## Datos y restricciones

El corte muestra 50 artefactos documentales, 2 documentos de contrato y 1 folio de expediente. Es suficiente para una prueba funcional, no para entrenar un modelo complejo ni generalizar. Todo contenido debe provenir de una muestra autorizada, minimizada y preferentemente sintética/anonimizada cuando las reglas lo permitan.

## Piloto mínimo

Elegir un componente documental, 15–30 reglas deterministas y 20–40 casos autorizados, etiquetados por al menos un especialista. Comparar la revisión manual con el prototipo. Si no hay muestra autorizada, no iniciar extracción ni usar IA generativa con documentos internos.

## Riesgos y control

- Reglas ambiguas: limitar a reglas deterministas y versionadas.
- Baja cobertura: declarar estudio de caso/piloto, no modelo generalizable.
- Confidencialidad: aplicar el protocolo antes de recibir archivos.

## Rúbrica

| V | D | S | A | Va | I | E | N | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 5 | 5 | 4 | 4 | 4 | 4 | 74 |
