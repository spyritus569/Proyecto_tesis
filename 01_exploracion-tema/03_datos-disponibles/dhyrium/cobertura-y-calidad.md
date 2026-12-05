# Cobertura y calidad inicial de Dhyrium

**Corte:** 2026-09-03.  
**Método:** consultas de solo lectura con conteos agregados; no se extrajeron nombres, contenidos, identificadores ni documentos. Los conteos cambian con el tiempo y no representan una evaluación de personas.

## Cobertura agregada observada

| Fuente | Registros en el corte | Lectura prudente |
|---|---:|---|
| Usuarios | 214 | Base de personas existente; no apta para publicar ni analizar individualmente sin minimización. |
| Proyectos | 66 | Hay contexto de proyecto, pero se debe revisar completitud de relaciones antes de modelar. |
| Subtareas | 22,698 | Existe actividad suficiente para auditar estructura y estados. |
| Asignaciones de subtareas | 10,104 | Hay asignación, actualización y finalización registrada, pero no vencimiento; no basta para retrasos. |
| Tareas operativas | 2,457 | El esquema contempla inicio/fin/duración, pero la auditoría de la iteración 2 detectó que están vacíos en el corte actual. |
| Órdenes de cocina | 2,329 | Módulo con actividad sostenida. |
| Relaciones orden–usuario de cocina | 26,671 | Cobertura operativa alta, pero información personal y ajena a expedientes salvo que se justifique el problema. |
| Documentos de contrato | 2 | Cobertura inicial insuficiente para un estudio documental basado exclusivamente en contratos. |
| Artefactos documentales | 50 | Puede permitir piloto funcional, no entrenamiento complejo sin revisar variedad y autorización. |
| Proyectos de metrado | 1 | Insuficiente para generalizar; útil solamente para un caso piloto o para instrumentar recolección futura. |
| Folios de expediente | 1 | Insuficiente para validar un modelo estadístico; apto para prueba de proceso. |

Las tareas operativas tienen evidencia temporal entre 2024-01-01 y 2026-08-31. Las órdenes de cocina tienen evidencia temporal entre 2024-10-10 y 2026-09-01. Estos rangos no prueban continuidad ni calidad completa.

La auditoría agregada de 2026-09-03 confirmó que las 2,457 tareas operativas carecen de inicio, fin y duración declarada en el corte. En subtareas, 5,246 de 10,104 asignaciones no tienen finalización registrada y 408 tienen una finalización anterior a la asignación. El snapshot reproducible está en `datos/procesado/2026-09-03-snapshot-agregado.md`.

## Estado de elegibilidad por fuente

| Fuente | Estado | Uso posible ahora | Condición para tesis |
|---|---|---|---|
| Subtareas/asignaciones | Condicionada | auditoría del modelo de trazabilidad | complementar con vencimientos; no tomar `finishedAt` como tiempo efectivo sin validación. |
| Tareas operativas | No apta en el corte actual | revisión del flujo y plan de instrumentación | inicio, fin y duración deben comenzar a registrarse de forma consistente. |
| Cocina | Disponible con restricción | analítica de demanda/proceso | justificar pertinencia y anonimizar. |
| Documentos/contratos | Piloto limitado | prueba de validación de reglas | conseguir muestra autorizada y aumentar cobertura o limitar a caso único. |
| Metrados/folios | Piloto limitado | prueba de flujo/validación | recolectar más proyectos o formular estudio de caso explícito. |
| Asistencia/permisos/pagos | Pendiente de auditoría | ningún análisis individual | definir finalidad, minimización y autorización antes de medir. |

## Interpretación para selección de tema

La evidencia no apoya aún una tesis de predicción de retrasos basada en subtareas ni una basada en duración de tareas operativas. Sí justifica investigar el **rediseño e instrumentación de trazabilidad**. Los temas documentales y de metrados deben formularse como pilotos de sistema/estudio de caso, no como modelos de aprendizaje masivo, salvo que se incremente la cobertura autorizada.
