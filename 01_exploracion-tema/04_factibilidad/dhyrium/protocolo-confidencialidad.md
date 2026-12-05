# Protocolo de confidencialidad para evidencia Dhyrium

## Finalidad

Permitir evaluar viabilidad de tesis con evidencia interna sin transferir datos personales, documentos, secretos ni información contractual al repositorio académico.

## Reglas obligatorias

1. Acceso de solo lectura a producción; nunca ejecutar inserciones, actualizaciones, eliminaciones, migraciones ni exportaciones masivas.
2. La conexión se usa únicamente en el equipo autorizado y nunca se escribe en este repositorio, scripts, comandos versionados ni salidas.
3. Primero extraer metadatos y agregados. Todo extracto por registro requiere autorización del dueño del dato y una finalidad vinculada a un perfil de tesis.
4. Seudonimizar identificadores de persona, proyecto, cliente, contrato y documento antes de análisis; eliminar textos libres y rutas salvo necesidad aprobada.
5. Usar bandas o índices para costos/salarios; no guardar montos individuales.
6. Conservar en `datos/original/` solo insumos autorizados y sin modificar; mantener derivados reproducibles por scripts documentados.
7. Publicar únicamente resultados agregados y no reidentificables; revisar tamaños de celda antes de compartir tablas.

## Revisión previa a cualquier extracción

| Pregunta | Responsable | Resultado requerido |
|---|---|---|
| ¿Qué hipótesis o métrica requiere el dato? | Tesista | Variable definida y justificada. |
| ¿Quién autoriza el uso? | Dueño del proceso/dato | Aprobación explícita y alcance. |
| ¿Puede lograrse con agregado o seudónimo? | Tesista | Minimización aplicada. |
| ¿Qué campos se excluyen? | Tesista + responsable | Lista de exclusión documentada. |
| ¿Cómo se destruye o retiene el extracto? | Tesista | Periodo y ubicación aprobados. |

Un resultado de un algoritmo sobre personas no se usará para sanciones, remuneración, contratación o decisiones automatizadas.
