# Snapshot agregado Dhyrium — 2026-09-03

**Tipo:** metadatos y agregados no sensibles.  
**Fuente:** `dbtaskmanager`, consulta local autorizada de solo lectura.  
**Scripts reproducibles:** `../scripts/01-cobertura-agregada.sql` y `../scripts/02-calidad-tareas.sql`.  
**Exclusiones:** no se extrajeron registros, IDs, nombres, textos, documentos, rutas, precios, salarios ni credenciales.

## Cobertura por módulo

| Módulo | Registros |
|---|---:|
| Usuarios | 214 |
| Proyectos | 66 |
| Subtareas | 22,698 |
| Asignaciones de subtarea | 10,104 |
| Tareas operativas | 2,457 |
| Tareas con vencimiento (`TaskOnUsers`) | 0 |
| Listas operativas/asistencia | 2,025 |
| Licencias | 2,458 |
| Permisos de salida | 69 |
| Eventos de puerta | 144 |
| Órdenes de cocina | 2,329 |
| Relaciones orden–usuario de cocina | 26,671 |
| Artefactos documentales | 50 |
| Documentos de contrato | 2 |
| Proyectos de metrado | 1 |
| Folios de expediente | 1 |

## Cobertura temporal observada

| Módulo | Primer registro | Último registro |
|---|---|---|
| Tareas operativas | 2024-01-01 | 2026-08-31 |
| Listas operativas/asistencia | 2023-12-12 | 2026-09-01 |
| Licencias | 2023-12-27 | 2026-09-01 |
| Órdenes de cocina | 2024-10-10 | 2026-09-01 |
| Permisos/eventos de puerta | 2026-05-21 | 2026-08-13 |

Un rango temporal no demuestra que el registro sea continuo, correcto ni comparable entre módulos.

## Calidad agregada del flujo de tareas

| Métrica | Resultado | Interpretación limitada |
|---|---:|---|
| Tareas operativas sin inicio/fin/duración registrada | 2,457 / 2,457 / 2,457 | No son una base válida para medir duración en este corte. |
| Tareas operativas validadas | 0 / 2,457 | La semántica del campo requiere validación funcional; no inferir falta de trabajo. |
| Asignaciones de subtarea sin asignación/actualización | 0 / 0 | Existe trazabilidad mínima de creación y actualización. |
| Asignaciones sin finalización registrada | 5,246 / 10,104 | La cobertura de finalización es incompleta. |
| Finalizaciones anteriores a asignación | 408 / 10,104 | Hay inconsistencia temporal que debe investigarse antes de calcular duraciones. |
| Porcentajes fuera de rango | 1 / 10,104 | Señal de validación de dato pendiente; no se identificó el registro. |
| Asignaciones con estado verdadero | 9,846 / 10,104 | La semántica del estado debe validarse; no equivale automáticamente a entrega oportuna. |

## Conclusión de elegibilidad

La base respalda una tesis de **rediseño/instrumentación de trazabilidad de tareas** antes que una tesis de predicción de retrasos. Los módulos de asistencia, licencias y cocina presentan cobertura para auditorías agregadas futuras, pero cualquier análisis individual exige la autorización y minimización previstas en el protocolo de confidencialidad.
