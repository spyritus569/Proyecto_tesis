-- Dhyrium: calidad agregada de los flujos de tarea.
--
-- Solo lectura. No devuelve nombres, ID, textos, proyectos ni registros.
-- La columna `time` se mide como valor almacenado: este script no asume unidad.

BEGIN TRANSACTION READ ONLY;

SELECT
  count(*)::bigint AS total,
  count(*) FILTER (WHERE "startTime" IS NULL)::bigint AS sin_inicio,
  count(*) FILTER (WHERE "endTime" IS NULL)::bigint AS sin_fin,
  count(*) FILTER (WHERE "time" IS NULL)::bigint AS sin_duracion_declarada,
  count(*) FILTER (WHERE "startTime" IS NOT NULL AND "endTime" IS NOT NULL AND "endTime" < "startTime")::bigint AS fin_antes_de_inicio,
  count(*) FILTER (WHERE "time" < 0)::bigint AS duracion_declarada_negativa,
  count(*) FILTER (WHERE "validate" IS TRUE)::bigint AS validadas
FROM "OperationalTasks";

SELECT
  count(*)::bigint AS total_asignaciones,
  count(*) FILTER (WHERE "assignedAt" IS NULL)::bigint AS sin_asignacion,
  count(*) FILTER (WHERE "finishedAt" IS NULL)::bigint AS sin_finalizacion_registrada,
  count(*) FILTER (WHERE "updatedAt" IS NULL)::bigint AS sin_actualizacion,
  count(*) FILTER (WHERE "percentage" IS NULL)::bigint AS sin_porcentaje,
  count(*) FILTER (WHERE "percentage" < 0 OR "percentage" > 100)::bigint AS porcentaje_fuera_de_rango,
  count(*) FILTER (WHERE "assignedAt" IS NOT NULL AND "finishedAt" IS NOT NULL AND "finishedAt" < "assignedAt")::bigint AS finalizacion_antes_de_asignacion,
  count(*) FILTER (WHERE "status" IS TRUE)::bigint AS con_estado_verdadero
FROM "SubTaskOnUsers";

SELECT
  count(*)::bigint AS total_tareas,
  count(*) FILTER (WHERE "createdAt" IS NULL)::bigint AS sin_creacion,
  count(*) FILTER (WHERE "updatedAt" IS NULL)::bigint AS sin_actualizacion,
  count(*) FILTER (WHERE "days" IS NULL)::bigint AS sin_estimacion_dias
FROM "SubTasks";

COMMIT;
