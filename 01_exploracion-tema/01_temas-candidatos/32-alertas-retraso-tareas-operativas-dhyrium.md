# 32 — Alertas de retraso para tareas operativas

**Estado:** no elegible para piloto predictivo con el corte actual.  
**Puntuación actual:** 52/100.  
**Evidencia de datos:** [snapshot agregado](../03_datos-disponibles/dhyrium/datos/procesado/2026-09-03-snapshot-agregado.md).
**Antecedentes revisados:** [revisión 2026-09-05](../02_antecedentes/2026-09-05-revision-candidatos-dhyrium.md).

## Ruta de Ingeniería de Sistemas propuesta

**Título tentativo futuro:** “Sistema explicable de alertas tempranas para riesgo de incumplimiento en tareas operativas de una empresa consultora”.

La formulación sería un sistema de reglas/modelo que priorice tareas con riesgo de exceder su plazo. Sin embargo, las 2,457 tareas operativas del corte tienen `startTime`, `endTime` y `time` vacíos, mientras que el flujo de tareas con vencimiento no posee registros. Por tanto, no existe etiqueta ni predictor temporal válido para entrenar o evaluar el modelo.

## Ruta de Ingeniería Económica futura

Con datos futuros confiables, se valorarían escenarios de retraso y horas de coordinación evitadas. No es evaluable ahora.

## Condición de desbloqueo

Instrumentar y usar sostenidamente por un periodo acordado: fecha de inicio, vencimiento, finalización, estimación, cambio de responsable y causa de reprogramación. Después, verificar completitud, consistencia y suficiente número de eventos antes de decidir entre reglas y aprendizaje automático.

## Riesgo principal

Entrenar un modelo con actualizaciones en bloque o porcentajes como si fueran duración real produciría una conclusión inválida. Este tema permanece como respaldo, no como piloto actual.

## Rúbrica

| V | D | S | A | Va | I | E | N | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 4 | 5 | 1 | 3 | 3 | 3 | 52 |
