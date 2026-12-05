# Elegibilidad de temas Dhyrium — iteración 3

**Base de evaluación:** rúbrica de consultora, [snapshot agregado](../../03_datos-disponibles/dhyrium/datos/procesado/2026-09-03-snapshot-agregado.md) y protocolo de confidencialidad. Las puntuaciones son una decisión provisional de exploración, no resultados académicos.

| Ranking | Tema | Datos actuales | Piloto permitido | Puntaje | Decisión |
|---:|---|---|---|---:|---|
| 1 | Trazabilidad orientada a eventos | actividad de subtareas comprobada; calidad insuficiente para retrasos | Sí, con instrumentación futura y autorización | 87 | Priorizar. |
| 2 | Validador documental | soporte técnico y 50 artefactos; cobertura limitada | Sí, con muestra autorizada y reglas deterministas | 74 | Candidato alternativo. |
| 3 | Validación de metrados | esquema apto, un proyecto en el corte | Sí, como caso de estudio/sintético | 70 | Candidato condicionado. |
| 4 | Alertas de retraso | sin vencimientos y tareas operativas sin tiempos | No | 52 | Mantener en espera. |

## Pilotos que pueden iniciar

1. **Trazabilidad:** acordar eventos mínimos y medir completitud/consistencia antes y después de instrumentar.
2. **Validador documental:** conseguir muestra autorizada de 20–40 casos y 15–30 reglas verificables.
3. **Metrados:** conseguir un libro autorizado o casos sintéticos y validar 10–20 reglas.

## Piloto que no debe iniciar

No construir ni entrenar un predictor de retrasos. Falta la variable objetivo de cumplimiento contra vencimiento y los campos temporales de tareas operativas están vacíos. Instrumentar primero; luego volver a evaluar cobertura y calidad.
