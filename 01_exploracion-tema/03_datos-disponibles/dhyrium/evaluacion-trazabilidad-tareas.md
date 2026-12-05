# Evaluación de trazabilidad del módulo de tareas

## Hallazgo

La actividad registrada no permite equiparar “actualización” con “avance diario” ni “estado/porcentaje” con “finalización a tiempo”. Las personas pueden coordinar tareas interdependientes y registrar avances en bloque; por tanto, una métrica basada solo en marcas de actualización sería sesgada.

## Evidencia técnica

El esquema distingue al menos dos flujos:

| Flujo | Cobertura inicial | Tiempos disponibles | Aptitud actual |
|---|---:|---|---|
| `SubTaskOnUsers` | 10,104 asignaciones | asignación, actualización y finalización registrada; sin vencimiento | No apto para predicción de retraso o productividad diaria: la finalización puede registrarse en bloque. |
| `TaskOnUsers` | 0 registros | incluye vencimiento (`untilDate`) | No apto: no hay muestra. |
| `OperationalTasks` | 2,457 registros | inicio, fin y duración según esquema, pero vacíos en el corte actual | No apto para duración hasta instrumentar el flujo. |

## Consecuencia para temas de tesis

No formular por ahora “modelo predictivo de retrasos en subtareas” como tema principal. Alternativas defendibles:

1. Diseñar e implementar un módulo de trazabilidad de tareas con eventos de inicio, vencimiento, finalización, cambio de responsable y dependencias; validarlo por completitud, usabilidad y calidad de datos antes/después.
2. Evaluar un sistema de alertas basado en reglas sobre tareas operativas si se confirma que sus campos temporales son confiables.
3. Usar tareas solo como contexto de un tema documental o de asignación, sin inferir productividad individual.

## Datos mínimos a instrumentar para una futura tesis de retrasos

- identificador seudonimizado de tarea/proyecto/responsable;
- tipo de tarea y prioridad;
- fecha de creación, inicio, vencimiento, finalización y revisión;
- eventos de cambio de estado/responsable/dependencia;
- estimación de esfuerzo y causa codificada de reprogramación;
- estado de aceptación de la entrega.

La instrumentación debe registrar eventos, no exigir actualizaciones artificiales. La evaluación debe separar retrasos atribuibles a dependencias y cambios de alcance de los que correspondan a la ejecución de una tarea.
