# Revisión metodológica del perfil de Sistemas (v4, 2026-10-15)

**Documento revisado:** `03_proyecto/perfil-proyecto-tesis-sistemas-2026-10-15-v4.docx` (5 páginas; límite del Formato 1: 15).
**Continúa:** `revision-metodologica-perfil-v3-2026-10-15.md`. Calibración: `01_exploracion-tema/02_antecedentes/Perfiles de referencia/2026-10-15-calibracion-perfiles-aprobados.md`.
**Naturaleza:** auditoría tipo jurado; no es dictamen oficial.

## 1. Veredicto

**Apto con observaciones subsanables.** El v4 es claramente más sólido que el v3: acota el alcance, añade el brazo "solo reglas", declara nivel y diseño, escribe H₀/H₁, fija un margen de calidad, nombra la pila tecnológica y completa los impactos. Quedan cuatro fallas de consistencia que un jurado detectaría por lectura (seis palabras clave, 20 expedientes en 6 órdenes, cronograma de un solo trimestre, verdad de referencia solo para dos componentes) y varias de diseño.

## 2. Estado de las observaciones del informe v3

| # | Observación v3 | Estado en v4 |
|---|---|---|
| 1 | Antecedentes de RAG y modelos de lenguaje | **Parcial.** Se añade Lewis et al. (2020) con una oración. No hay antecedente de verificación documental con modelos de lenguaje ni de recuperación en español/técnico. |
| 2 | Nivel, tipo y diseño | **Resuelta en contenido** (explicativo, preexperimental intragrupo de medidas repetidas), **sin cita** metodológica. |
| 3 | H₀/H₁ y umbral de calidad | **Resuelta.** Margen de 0.05 en F1. Falta unidad de cálculo y prueba (ver 3.6). |
| 4 | Inconsistencias (ASITEC, autorización, "dos responsables") | **Resuelta.** ASITEC eliminado, autorización condicionada a documentación, recurso humano = tesista. |
| 5 | Cuantificar el problema | **Pendiente.** Sigue sin cifras propias ni diagnóstico. |
| 6 | Cuatro impactos | **Resuelta.** |
| 7 | Pila tecnológica | **Resuelta** (Python, FastAPI, PostgreSQL con pgvector, Ollama, Qwen2.5 7B Instruct), pero sin fuente para el modelo ni para pgvector. |
| 8 | Rotular antecedentes | **Resuelta** en el texto ("ámbito nacional", "ámbito internacional"). |
| 9 | Citas de metodología | **Pendiente.** |
| 10 | Título con lugar y año | **Resuelta**, pero está en el límite de 25 palabras (ver 3.8). |
| 11 | Hitos de borrador y sustentación en cronograma | **Pendiente.** |
| 12 | Quitar "jurídico" | **Resuelta.** |
| 13 | Referencias incompletas | **Pendiente** (Kuijper, Huamán, Beach, Zhang, Zou) y aparecen referencias huérfanas (ver 3.7). |
| 14 | Resultados esperados en el resumen | **Parcial.** |
| — | Brazo "solo reglas" (atribución al RAG) | **Resuelta.** Tres modalidades. |
| — | Efecto de arrastre | **Parcial.** Se declara un intervalo de lavado, sin duración. |
| — | Acuerdo entre evaluadores | **Resuelta.** Dos especialistas independientes y kappa. |

## 3. Observaciones nuevas o persistentes, por prioridad

### Alta (errores de consistencia verificables)

1. **Seis palabras clave.** El apartado lista seis (revisión documental, estudios básicos, recuperación aumentada, reglas deterministas, trazabilidad, expedientes técnicos). El Formato 1 permite cinco como máximo. El v3 tenía cinco.
2. **Veinte expedientes en seis órdenes.** 20 no es múltiplo de 6 (3 × 6 = 18). El balanceo completo no es posible; quedan dos expedientes sin completar la rotación. Opciones: 18 o 24 expedientes, o declarar un diseño de cuadrado latino (3 órdenes) con tres expedientes por orden más residuo, o reportar el desbalance.
3. **Cronograma de un solo trimestre.** Cinco actividades centrales (delimitación, selección y anonimización, verdad de referencia, implementación y aplicación de las tres modalidades) se marcan solo en IV 2026. A la fecha de esta revisión (2026-10-15) quedan unas diez semanas. No parece factible, y contradice la incertidumbre que el propio texto admite ("se confirmará con la autorización documentada"). Distribuir en IV 2026 y I–II 2027 y mover el análisis a II 2027.
4. **Verdad de referencia solo para dos componentes.** El texto dice que los dos especialistas elaboran la verdad "para los componentes profundos". Las reglas comunes de las seis especialidades también producen hallazgos y entran en precisión, exhaustividad y F1, pero no tienen verdad de referencia declarada. Definir quién la construye (puede ser determinista y verificada por muestreo) o restringir las métricas de calidad a Demanda y Demolición.
5. **Objetivo 4 y resumen frente a la metodología.** Objetivo y resumen prometen medir "aceptación experta" y "trazabilidad". La metodología no define ninguno de los dos indicadores ni quién acepta o rechaza los hallazgos. Añadir: proporción de hallazgos con evidencia recuperable y registro completo; tasa de aceptación por regla y por especialista.

### Alta (diseño)

6. **Revisor único y no especialista.** "El tesista ejecutará las tres modalidades". Implicaciones:
   - El tesista es también el desarrollador. Existe sesgo de expectativa: puede revisar más rápido o más atento con el sistema que construyó.
   - No es un especialista en Estudios Básicos. Los tiempos manuales no representan el trabajo real de revisión de la consultora, lo que limita la validez externa de "eficiencia".
   - Con el mismo revisor y los mismos expedientes tres veces, el aprendizaje del caso es fuerte. Un intervalo de lavado sin duración declarada no lo controla.
   Opciones: especialistas de la consultora como revisores (aunque sean pocos), o declarar el límite explícitamente, fijar un lavado mínimo (por ejemplo días) y reportar el orden como covariable.
7. **Definir qué mide el "tiempo".** No se dice si incluye el procesamiento automático (indexado, inferencia), ni cuándo termina una revisión en la modalidad solo por reglas (¿se revisan solo las alertas o también el documento completo?). Sin criterio de término, la comparación de minutos no es interpretable. Definir inicio, fin, y tiempo de máquina aparte. Con un modelo de 7B parámetros ejecutado localmente, la latencia depende del hardware, y el texto no dice si hay GPU.
8. **Unidad de análisis de calidad y prueba de no inferioridad.** El margen de F1 de 0.05 no indica si se calcula por expediente o agrupado, ni qué prueba lo contrasta. Además la frase "respecto de la modalidad de comparación y de la verdad de referencia" es ambigua. Precisar: diferencia de F1 por expediente con intervalo de confianza de 95 por ciento, con el límite inferior comparado contra −0.05.
9. **Tamaño de efecto sin especificar.** Se promete "tamaños de efecto" sin indicar cuáles (por ejemplo W de Kendall para Friedman, r para Wilcoxon). Con tres comparaciones por pares y Holm, indicar las comparaciones planificadas.
10. **Exclusiones frente a funciones de la modalidad híbrida.** Se excluyen "planos complejos" del análisis profundo, pero la modalidad híbrida contrasta "memoria, anexos, planos y cuadros". Delimitar qué parte de los planos se procesa (cajetín, listados de texto) y qué sucede con PDF escaneados (¿se usa OCR?).

### Media

11. **Título.** Tiene 25 palabras, el límite. "Revisión documental" no es una variable medible; la eficiencia desapareció del título. Alternativa de 24 palabras: *Sistema híbrido de reglas y recuperación aumentada para la revisión documental de Estudios Básicos de expedientes técnicos: efecto en tiempo y calidad, Puno 2026*. Evitar "puneña" por "de Puno".
12. **"Estudios Básicos" sin definir.** El perfil nunca nombra las seis especialidades ni la norma que las define. Un jurado no podrá evaluar el alcance sin ese listado. Añadir la lista y la fuente normativa verificada.
13. **Diseño: etiqueta.** El control del orden (contrabalanceo) y el lavado se parecen a un diseño experimental intrasujeto. La etiqueta "preexperimental" subestima el control, y B1, aunque aprobado, también mezcla ambas. Fijar una etiqueta coherente y citarla (Hernández Sampieri et al., 2014; Bernal, 2010).
14. **Sin diagnóstico del problema.** Ni cifra propia (tiempo actual de revisión, tasa de omisiones) ni diagnóstico preliminar. Carlos presenta uno. Un piloto con 2 o 3 expedientes puede suplirlo.
15. **Falta de un respaldo si hay menos de 20 expedientes.** El v3 tenía una cláusula de piloto; el v4 la quita y compromete "exactamente veinte" sin haber confirmado disponibilidad. Reponer la cláusula.
16. **Presupuesto.** El total no cambió (S/ 18,855). La línea "Respaldo y almacenamiento controlado" (S/ 660 por mes, 2 meses) conserva el importe de la antigua línea de API o cómputo, aunque el modelo es local. Justificar o ajustar. Además, 40 horas de validación experta para dos especialistas que revisan de manera independiente 20 expedientes × 2 componentes equivalen a una hora por par especialista-expediente; parece insuficiente para revisar un Estudio de Demanda y un Proyecto de Demolición completos.
17. **Sustento del modelo y las herramientas.** Qwen2.5 7B Instruct, Ollama, pgvector y el modelo de incrustaciones no tienen fuente. Añadir al menos el informe técnico del modelo, y una razón para elegir un modelo de 7B para texto técnico en español.
18. **Ética.** No hay apartado de ética ni mención de la declaración jurada de uso de IA exigida por PILAR (Anexo 01). Dado que se procesan documentos de clientes, añadir confidencialidad, anonimización y acuerdo de uso.

### Baja

19. **Referencias huérfanas y sin citar.** Cohen (1988), Shapiro y Wilk (1965), Wilcoxon (1945) y Zou et al. (2023) están en la lista, pero ya no se citan en el texto. Friedman y Holm se usan sin referencia. Lewis aparece antes que Lee (orden alfabético).
20. **Referencias incompletas.** Siguen Kuijper (sin URL), Huamán y Salinas (sin universidad), Beach, Zhang y Zou (sin volumen ni páginas).
21. **Antecedentes nacionales tangenciales.** Siguen siendo cuatro y de poca relación con el sistema; opcional retirarlos o llevarlos a la justificación (B1 fue aprobado con nacionales tangenciales).
22. **Hitos finales del cronograma.** Añadir presentación de borrador y sustentación, como en B1.

## 4. Fortalezas confirmadas

- Alcance acotado y auditable (reglas comunes más profundidad en dos componentes).
- Tres modalidades que separan la contribución del RAG de la de las reglas.
- Dos especialistas independientes y reporte de kappa.
- Hipótesis nula y alternativa por objetivo, con margen de calidad explícito.
- Modelo local y registro de versión, plantilla y parámetros.
- Impactos sin afirmar resultados no medidos.

## 5. Limitaciones de esta revisión

- Se compararon v3 y v4 por texto extraído del DOCX; no se evaluó formato visual ni paginación.
- No se verificó la existencia de las seis especialidades ni la norma de "Estudios Básicos"; se necesita la fuente.
- No se verificaron las capacidades del modelo para texto técnico en español.
- Las dos copias del v4 (`E:\01_Corporativo...` y `E:\New folder\2026 dhyrium\...`) son idénticas.
- No se editó el perfil.

## 6. Historial

| Versión | Cambio |
|---|---|
| 4 (este informe) | Revisión del v4. De las 14 observaciones del informe v3: 8 resueltas, 2 parciales (1 y 14) y 4 pendientes (5, 9, 11, 13). Se listan 22 observaciones entre nuevas y persistentes. |
