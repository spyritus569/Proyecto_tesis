-- Dhyrium: inventario reproducible de metadatos para investigación.
--
-- Solo consulta information_schema. No devuelve contenido de producción.

BEGIN TRANSACTION READ ONLY;

SELECT table_name, column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_schema = 'public'
  AND table_name IN (
    'Projects', 'OperationalTasks', 'SubTasks', 'SubTaskOnUsers', 'TaskOnUsers',
    'DocumentArtifact', 'ContractDocument', 'ContractDocumentVersion',
    'MetradoProject', 'MetradoItem', 'MetradoMeasurementLine', 'MetradoValidationIssue',
    'MealOrder', 'MealOrderOnUsers', 'List', 'GatePass', 'GateEvent', 'Licenses'
  )
ORDER BY table_name, ordinal_position;

COMMIT;
