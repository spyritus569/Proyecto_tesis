# Consultas agregadas de Dhyrium

Estos scripts son SQL de **solo lectura** para PostgreSQL. No incluyen ni deben recibir por argumentos secretos dentro de este repositorio.

| Script | Propósito | Salida permitida |
|---|---|---|
| `01-cobertura-agregada.sql` | Conteos y rangos temporales por módulo | Agregados. |
| `02-calidad-tareas.sql` | Nulos, rangos e inconsistencias temporales de tareas | Agregados. |
| `03-esquema-investigable.sql` | Tablas y columnas relevantes | Metadatos. |

## Ejecución local autorizada

1. Cargar la conexión de producción solamente desde la configuración local autorizada, fuera de este repositorio.
2. Ejecutar `psql` con modo sin perfil y parada ante error, apuntando al script deseado.
3. Revisar que la salida no contenga filas por persona, proyecto, contrato, documento o identificador antes de guardarla.
4. Guardar solo una síntesis Markdown en `../procesado/`, con fecha de corte, script aplicado y resultado agregado.

No redirigir resultados a `datos/original/`, no exportar tablas y no versionar salidas de consola sin revisión manual.
