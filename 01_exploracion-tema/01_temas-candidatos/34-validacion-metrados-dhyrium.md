# 34 — Validación asistida de consistencia en metrados

**Estado:** piloto limitado; requiere ampliar cobertura.  
**Puntuación actual:** 70/100.  
**Evidencia de datos:** [capacidades del esquema](../03_datos-disponibles/dhyrium/capacidades-base-datos.md) y [snapshot agregado](../03_datos-disponibles/dhyrium/datos/procesado/2026-09-03-snapshot-agregado.md).
**Antecedentes revisados:** [revisión 2026-09-05](../02_antecedentes/2026-09-05-revision-candidatos-dhyrium.md).

## Ruta de Ingeniería de Sistemas

**Título tentativo:** “Sistema de validación asistida de consistencia en metrados importados para expedientes técnicos”.

El modelo de datos contempla ítems, líneas de medición, fórmulas, importaciones, exportaciones y hallazgos de validación. La contribución sería un conjunto auditable de reglas para detectar inconsistencias en un libro/plantilla de metrado, con trazabilidad a hoja y celda. No debe sustituir la revisión de un especialista ni recalcular partidas cuyo criterio técnico no esté formalizado.

**Método y validación:** investigación aplicada y estudio de caso; casos sintéticos controlados más un proyecto autorizado. Indicadores: precisión/recall de reglas, falsos positivos, tiempo de revisión y proporción de errores detectados.

## Ruta de Ingeniería Económica

Valorar horas de revisión y retrabajo evitados; si existen costos de partidas aprobados y autorizados, analizar sensibilidad de discrepancias, sin publicar valores individuales de proyectos.

## Datos y restricciones

En el corte hay un único proyecto de metrado y un folio de expediente. La cobertura no soporta generalización ni entrenamiento estadístico. Es viable como estudio de caso y como estrategia de recolección prospectiva, no como minería de datos histórica.

## Piloto mínimo

Definir 10–20 reglas aritméticas/estructurales, crear casos sintéticos que las violen y ejecutar el validador sobre un libro autorizado. Registrar sólo resultados agregados y celdas codificadas, no nombres de proyecto ni costos reales en el repositorio académico.

## Riesgos y control

- Un único caso: declarar alcance de estudio de caso.
- Reglas dependientes de criterio profesional: validar reglas con especialista antes de codificar.
- Fórmulas heterogéneas: iniciar con una plantilla o especialidad.

## Rúbrica

| V | D | S | A | Va | I | E | N | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 5 | 5 | 3 | 4 | 5 | 4 | 70 |
