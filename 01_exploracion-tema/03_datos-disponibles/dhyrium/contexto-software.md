# Contexto del software Dhyrium

**Fecha de verificación:** 2026-09-02  
**Fuentes revisadas:** documentación operativa en Obsidian, README y guía del workspace, esquema Prisma y catálogo de tablas de producción. No se copió documentación operativa completa.

## Arquitectura y documentación fuente

El workspace separa backend Express + Prisma/PostgreSQL, frontend React/Vite y un vault Obsidian de documentación funcional/técnica. Para fines de tesis, el vault es una fuente de contexto; el esquema y las métricas agregadas de producción son evidencia de disponibilidad, no de efectividad de un módulo.

## Módulos relevantes para tesis

| Dominio | Capacidades documentadas | Oportunidad de investigación | Precaución |
|---|---|---|---|
| Proyectos y tareas | proyectos, etapas, subtareas, asignaciones y tareas operativas | trazabilidad, priorización, análisis de proceso o rediseño del modelo | No asumir plazos o finalización si el campo no existe en el flujo utilizado. |
| Asistencia, control de puerta y permisos | listas, grupos, asistencia, permisos/salidas, regularizaciones y ajustes | analítica operativa o control de consistencia | Datos personales; requiere anonimización estricta. |
| Cocina | órdenes y relación con usuarios | análisis de demanda/proceso si fuera pertinente | Es el módulo con mayor actividad agregada observada, pero su encaje con expedientes debe justificarse. |
| Documentos, contratos y expedientes | artefactos, versiones, hitos, folios, carga/descarga y generación documental | control de consistencia, versionado, extracción o validación asistida | Documentos y contratos son confidenciales; no extraer contenido sin autorización. |
| Metrados | proyectos, bloques, ítems, líneas de medición, importación/exportación y hallazgos de validación | validación de metrados, trazabilidad Excel–sistema y detección de inconsistencias | La evidencia de uso inicial es limitada; verificar más proyectos antes de elegirlo. |
| Personas, pagos y planillas | usuarios, contratos, pagos, información de planilla y roles | optimización agregada de recursos | No usar salario ni identificadores individuales como insumo salvo aprobación expresa y minimización. |

## Relación con temas candidatos

- **Validador documental:** tiene soporte funcional en artefactos, versiones, contratos, folios y módulos de documento. Es candidato prometedor, sujeto a obtener muestras autorizadas y reglas explícitas.
- **Predicción de retrasos de tareas:** no es elegible todavía para un modelo predictivo serio; la cobertura existe, pero faltan campos de vencimiento/finalización en el flujo dominante.
- **Optimización de asignación:** posible si se construye un conjunto anonimizado de disponibilidad, competencias, duración estimada y restricciones. Estos atributos no se presumen completos.
- **Validación de metrados:** técnicamente alineada al software, pero requiere confirmar más de un proyecto y calidad de importaciones/validaciones.

## Referencias internas de consulta

Cuando se requiera contrastar una afirmación, revisar en el workspace de Dhyrium la documentación de funcionalidades de Proyectos y tareas, Asistencia, Cocina, Archivos y documentos, Contratos e índice general, Trámites y pagos, y el modelo Prisma. No transcribir ni enlazar rutas locales sensibles en documentos destinados a publicación.
