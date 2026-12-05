-- Dhyrium: cobertura agregada para exploración de tesis.
--
-- Solo lectura. Ejecutar únicamente desde un equipo autorizado que ya tenga
-- configurada la conexión a producción. Este archivo no contiene host, puerto,
-- usuario, contraseña ni datos por registro.
--
-- Salida permitida: conteos y rangos temporales agregados.

BEGIN TRANSACTION READ ONLY;

SELECT module, records
FROM (
  SELECT 'usuarios'::text AS module, count(*)::bigint AS records FROM "Users"
  UNION ALL SELECT 'proyectos', count(*) FROM "Projects"
  UNION ALL SELECT 'subtareas', count(*) FROM "SubTasks"
  UNION ALL SELECT 'asignaciones de subtarea', count(*) FROM "SubTaskOnUsers"
  UNION ALL SELECT 'tareas operativas', count(*) FROM "OperationalTasks"
  UNION ALL SELECT 'tareas con vencimiento (flujo TaskOnUsers)', count(*) FROM "TaskOnUsers"
  UNION ALL SELECT 'órdenes de cocina', count(*) FROM "MealOrder"
  UNION ALL SELECT 'relaciones de orden de cocina', count(*) FROM "MealOrderOnUsers"
  UNION ALL SELECT 'listas operativas/asistencia', count(*) FROM "List"
  UNION ALL SELECT 'grupos', count(*) FROM "Group"
  UNION ALL SELECT 'permisos de salida', count(*) FROM "GatePass"
  UNION ALL SELECT 'eventos de puerta', count(*) FROM "GateEvent"
  UNION ALL SELECT 'licencias', count(*) FROM "Licenses"
  UNION ALL SELECT 'documentos de contrato', count(*) FROM "ContractDocument"
  UNION ALL SELECT 'artefactos documentales', count(*) FROM "DocumentArtifact"
  UNION ALL SELECT 'proyectos de metrado', count(*) FROM "MetradoProject"
  UNION ALL SELECT 'folios de expediente', count(*) FROM "ExpedienteFoliation"
) AS coverage
ORDER BY module;

SELECT module, first_record, last_record, records
FROM (
  SELECT 'tareas operativas'::text AS module, min("createdAt") AS first_record, max("createdAt") AS last_record, count(*)::bigint AS records FROM "OperationalTasks"
  UNION ALL SELECT 'órdenes de cocina', min("createdAt"), max("createdAt"), count(*) FROM "MealOrder"
  UNION ALL SELECT 'listas operativas/asistencia', min("createdAt"), max("createdAt"), count(*) FROM "List"
  UNION ALL SELECT 'permisos de salida', min("createdAt"), max("createdAt"), count(*) FROM "GatePass"
  UNION ALL SELECT 'eventos de puerta', min("eventAt"), max("eventAt"), count(*) FROM "GateEvent"
  UNION ALL SELECT 'licencias', min("createdAt"), max("createdAt"), count(*) FROM "Licenses"
) AS date_coverage
ORDER BY module;

COMMIT;
