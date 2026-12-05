# Capacidades y límites del esquema de datos de Dhyrium

**Evidencia:** inspección de metadatos en `dbtaskmanager`, 2026-09-02.  
**Alcance:** nombres de entidades y columnas, sin leer contenido de registros personales o documentales.

## Capacidades relevantes

| Área | Entidades principales observadas | Campos o capacidades útiles |
|---|---|---|
| Tareas base | `BasicTasks`, `BasicTaskOnUsers`, `SubTasks`, `SubTaskOnUsers` | asignación, estado, porcentaje, precio, días, creación, actualización, finalización registrada y, en subtareas, revisión. |
| Tareas operativas | `OperationalTasks` | proyecto, nombre/descripción, inicio/fin, duración, precio, responsable, estado y validación. |
| Proyectos y organización | `Projects`, `ProjectSpecialist`, unidades organizativas y focos de proyecto | asociación de proyectos, especialistas y unidades. |
| Documentos y contratos | `DocumentArtifact`, `ContractDocument`, `ContractDocumentVersion`, `ContractMilestone`, `ExpedienteFoliation` | artefactos, versiones, hitos, metadatos, páginas y folios. |
| Metrados | entidades `Metrado*` | proyectos, ítems, líneas de medición, fórmulas, importaciones, exportaciones y problemas de validación. |
| Cocina | `MealOrder`, `MealOrderOnUsers` | fecha, pedido, estado y relación con usuario. |
| Asistencia y control | listas, grupos, reconciliaciones y ajustes de asistencia; control de puerta | marcas y estados operativos que requieren evaluación específica antes de cualquier uso académico. |

## Límite crítico: tareas y medición de retrasos

El flujo de subtareas con actividad observada usa `SubTaskOnUsers`. Registra asignación, actualización y una marca opcional de finalización, pero no muestra fecha de vencimiento. La entidad `TaskOnUsers` sí posee `untilDate`, pero no tenía registros en el corte inicial.

Por ello, con la estructura actual no se puede calcular de manera confiable:

- cumplimiento contra fecha límite;
- cumplimiento contra una fecha límite;
- retraso por tarea;
- número de actualizaciones diarias como medida de productividad o trabajo efectivo.

La marca de finalización mide registro en el sistema, no necesariamente trabajo efectivo o duración: puede ingresarse en bloque cuando tareas interdependientes se consolidan. Para una tesis de retrasos se debe añadir una fuente autorizada de hitos/vencimientos o instrumentar el flujo futuro con eventos de inicio, vencimiento, finalización y cambio de responsable.

## Uso académico responsable

El esquema confirma la posibilidad técnica de temas sobre software, pero no confirma calidad, cobertura histórica, significado de estados ni causalidad. Toda variable debe pasar por un diccionario aprobado, una prueba de completitud y una decisión sobre minimización de datos antes de extraerse.
