# Dhyrium: conocimiento de datos para exploración de tesis

Este directorio contiene **metadatos, documentación funcional y resultados agregados no sensibles** del software Dhyrium. Su propósito es que un agente pueda evaluar la disponibilidad y las limitaciones de datos sin acceder al repositorio de desarrollo ni a producción.

## Fuente y clasificación

- Fuente operativa: workspace local de Dhyrium y PostgreSQL de producción.
- Base examinada: `dbtaskmanager` en el servidor autorizado por el investigador.
- Fecha de corte de la evidencia inicial: 2026-09-02.
- Clasificación: **uso interno de exploración académica**. No publicar estos archivos ni copiarlos fuera del repositorio sin autorización de la empresa.

## Prohibiciones

- No guardar credenciales, URI de conexión, archivos `.env`, SQL con contraseñas, dumps, nombres de personas, correos, documentos, salarios, contratos, rutas de archivos ni identificadores de producción.
- No copiar registros crudos desde producción a este repositorio.
- No usar resultados agregados para evaluar o sancionar personas.

## Lectura sugerida

1. `contexto-software.md`: módulos, documentación y relación con posibles tesis.
2. `capacidades-base-datos.md`: qué puede registrar el modelo y dónde están sus límites.
3. `cobertura-y-calidad.md`: evidencia agregada de uso y cobertura.
4. `evaluacion-trazabilidad-tareas.md`: aptitud actual del módulo de tareas para investigación.
5. `datos/scripts/`: consultas de solo lectura que reproducen las métricas agregadas.
6. `datos/procesado/`: snapshots agregados revisados manualmente.

La siguiente iteración actualizará la elegibilidad de los temas de tesis con esta evidencia y no realizará todavía extracción por registro.
