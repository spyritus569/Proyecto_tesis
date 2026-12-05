# Revisión metodológica del perfil de Sistemas (v5, 2026-10-15)

**Documento revisado:** `03_proyecto/perfil-proyecto-tesis-sistemas-2026-10-15-v5.docx` (5 páginas; límite del Formato 1: 15).
**Continúa:** `revision-metodologica-perfil-v4-2026-10-15.md`. Calibración: `01_exploracion-tema/02_antecedentes/Perfiles de referencia/2026-10-15-calibracion-perfiles-aprobados.md`.
**Relación con `revision-metodologica-perfil-v5-2026-10-15.md`:** ese archivo es un cierre elaborado por el autor del perfil (autorrevisión). Este informe es la auditoría independiente tipo jurado; se contrastaron sus afirmaciones contra el texto del v5 (sección 4).
**Naturaleza:** auditoría; no es dictamen oficial.

## 1. Veredicto

**Apto con observaciones subsanables (menores).** El v5 resuelve casi todas las observaciones de prioridad alta del v4 y es consistente con el nivel de los perfiles aprobados. Quedan cuatro contradicciones internas que un jurado puede detectar (diagnóstico frente al diseño de 18 expedientes, tiempo de revisión profunda sin medición definida, columna IV 2027 inexistente en el cronograma, comparador de calidad) y un error de referencia (lista de autores de Lewis).

## 2. Estado de las observaciones del informe v4

| # | Observación v4 | Estado en v5 |
|---|---|---|
| 1 | Seis palabras clave | **Resuelta.** Cinco. |
| 2 | 20 expedientes en 6 órdenes | **Resuelta.** 18 = 6 secuencias × 3. La asignación 2-1-1-2-2-1 por revisor suma 9 y 9. |
| 3 | Cronograma de un solo trimestre | **Resuelta en lo principal** (IV 2026 a III 2027); queda la inconsistencia de IV 2027 (ver 3.3). |
| 4 | Verdad de referencia de reglas comunes | **Parcial.** Se acota la calidad a Demanda y Demolición, pero el control de calidad de la parte común queda sin resolver (ver 3.4). |
| 5 | Indicadores de aceptación y trazabilidad | **Resuelta.** Definidos. |
| 6 | Revisor único y no especialista | **Resuelta.** Dos revisores especialistas, distintos de los dos especialistas de referencia y del tesista. |
| 7 | Definición de tiempo | **Resuelta en lo principal.** Inicio, fin, tiempo de máquina aparte. Queda el término "activo" (ver 3.6). |
| 8 | Prueba de no inferioridad | **Resuelta.** F1 por expediente, intervalo de confianza pareado al 95 por ciento (bootstrap) y margen de −0.05. Queda el comparador (ver 3.5). |
| 9 | Tamaño de efecto | **Resuelta.** W de Kendall y correlación biserial de rango. |
| 10 | Exclusiones y planos | **Resuelta.** Sin OCR; planos solo como texto estructurado. Falta el criterio de inclusión de la capa de texto. |
| 11 | Título | **Resuelta.** Restituye "eficiencia" (22 palabras); quita lugar y año. |
| 12 | Seis especialidades sin definir | **Pendiente** (ver 3.7). |
| 13 | Etiqueta del diseño | **Cambiada** a cuasiexperimental con cita (ver 3.8). |
| 14 | Sin diagnóstico | **Parcial.** Añade diagnóstico con tres expedientes, pero choca con el diseño (ver 3.1). |
| 15 | Cláusula de respaldo | **Resuelta.** Si hay menos de 18 expedientes, piloto de factibilidad. |
| 16 | Presupuesto | **Resuelta.** S/ 23,085; la suma cuadra (verificada). 54 sesiones, 72 anotaciones, 18 horas de consenso, respaldo local de S/ 350. |
| 17 | Fuentes del modelo y herramientas | **Resuelta.** Qwen2.5, Ollama, pgvector, BGE M3. |
| 18 | Ética | **Parcial.** Acceso restringido, devolución o eliminación de copias y declaración jurada de IA (RR 0924). Falta consentimiento de los revisores (ver 3.9). |
| 19 | Referencias huérfanas | **Resuelta.** Se retiraron Cohen 1988, Shapiro, Zou, Kuijper, Nuyts; todas las citas del texto están en la lista. |
| 20 | Referencias incompletas | **Casi resuelta**, con un error nuevo en Lewis (ver 3.2). |
| 21 | Nacionales tangenciales | **Sin cambio** (opcional). |
| 22 | Hitos finales | **Parcial.** Incluye borrador y sustentación, pero todo en un trimestre. |

## 3. Observaciones nuevas o persistentes

### Media-alta (contradicciones internas)

1. **El diagnóstico de tres expedientes contradice el diseño.** La justificación dice que los tres primeros expedientes registran "tiempo manual, hallazgos y tipos de omisión bajo un protocolo congelado" como línea base; la metodología dice que forman parte de los dieciocho. Pero cada expediente debe pasar por las tres modalidades, con una secuencia asignada y siete días de lavado. Si su medición manual ocurre antes, esos tres quedan fijados con la modalidad manual primera y un intervalo mucho mayor, lo que rompe el contrabalanceo. Además, el diagnóstico no aparece en el cronograma ni en el presupuesto. Opciones: (a) usar tres expedientes adicionales fuera de los dieciocho; (b) retirar el diagnóstico y llamar "piloto" a las primeras tres mediciones dentro de su secuencia.
2. **Lista de autores de Lewis truncada.** La referencia cita "Lewis, Perez, Piktus, Petroni, Karpukhin, Goyal y Kiela" y omite a Küttler, Lewis, Yih, Rocktäschel y Riedel, sin indicarlo. El artículo tiene doce autores, y el v4 los listaba completos. Restituir la lista completa.
3. **Cronograma frente al texto.** El texto dice que "la redacción y los trámites de presentación continuarán durante el cuarto trimestre de 2027", pero la tabla solo tiene columnas hasta III 2027, y allí concentra evaluación, análisis estadístico y "redacción, presentación de borrador y sustentación". Añadir la columna IV 2027, o reubicar el análisis y la redacción.
4. **Control de calidad solo en la parte profunda.** El resultado principal es el tiempo por expediente completo, que incluye las reglas comunes de las seis especialidades, pero la calidad se mide únicamente en Demanda y Demolición. Una reducción de tiempo en la parte común (por ejemplo, la revisión manual omite menos o más) no tiene control de calidad. El informe de cierre afirma que "las reglas comunes reportarán cobertura, ejecución y trazabilidad"; el v5 no menciona cobertura ni ejecución (solo trazabilidad). O se añade ese indicador al perfil, o se acota la afirmación de eficiencia a lo medido.
5. **Comparador de calidad.** La no inferioridad compara híbrida contra solo reglas, pero la pregunta de seguridad relevante es no deteriorar la calidad frente a la revisión manual, que es la práctica actual. Tampoco se dice explícitamente que el F1 de cada modalidad se calcula sobre los hallazgos confirmados finales (humano más sistema). Precisar ambas cosas y reportar también la calidad manual, al menos descriptivamente.
6. **"Tiempo humano activo" y tiempo de revisión profunda.**
   - El tiempo "activo" inicia con la entrega y termina con el registro de hallazgos. Eso es tiempo transcurrido, no tiempo activo; si el revisor se interrumpe, el dato incluye pausas. Definir cómo se tratan (cronómetro con pausa) o renombrar a "tiempo humano de sesión". Tampoco se dice quién cronometra.
   - La hipótesis de revisión profunda compara el tiempo humano en Demanda y Demolición, pero la metodología no define cómo se mide ese tiempo por componente ni qué prueba se aplica (la dirección es unilateral). Añadir el registro por componente y la prueba, y si entra en la corrección de Holm.

### Media

7. **Las seis especialidades siguen sin nombrarse.** Dependen de un "esquema documental interno autorizado" que se identificará "al congelar la muestra". Es honesto, pero impide evaluar el alcance, y no queda claro si Demanda y Demolición pertenecen a esas seis. Como mínimo, declarar la lista como producto del primer hito (ya está en IV 2026) y registrar que se incorporará al protocolo; no se verificó ninguna norma que las defina.
8. **Etiqueta del diseño.** Pasa de preexperimental a cuasiexperimental. La nota de calibración previa del repositorio (revisión del caso Castillo) desaconseja ese rótulo cuando no hay control independiente ni asignación aleatoria. Aquí sí se aleatoriza el orden de sesiones dentro de cada secuencia, pero no se dice cómo se asignan los expedientes a las secuencias. Si se asignan al azar, es un diseño experimental intrasujeto con contrabalanceo; si no, cuasiexperimental es defendible. Declararlo.
9. **Participantes humanos.** Los revisores son participantes cuyo desempeño se mide. No hay consentimiento informado ni garantía de que los tiempos no se usen para evaluarlos laboralmente. Tampoco hay sesión de familiarización con el sistema (el sesgo de aprendizaje de la herramienta afecta las primeras sesiones; el contrabalanceo lo reparte, pero no lo elimina).
10. **Lavado de siete días.** Reduce, pero no elimina, la memoria de los defectos específicos de un expediente. En las secuencias donde la modalidad manual va después de la asistida, el revisor ya conoce los hallazgos. Reportar el orden como factor y declarar esta amenaza.
11. **Criterio de inclusión de la capa de texto.** Al excluir OCR, los expedientes escaneados no pueden analizarse; el criterio de elegibilidad debe exigir PDF con texto extraíble, o los dieciocho pueden no existir.
12. **Hipótesis sobre la muestra.** "En los dieciocho expedientes autorizados" convierte las hipótesis en enunciados sobre la muestra. Formularlas sobre el efecto de la modalidad (la inferencia se limita al caso, como ya declara el texto).

### Baja

13. **Potencia.** No hay estimación del efecto mínimo detectable con n = 18; el diagnóstico podría proveer la varianza.
14. **Intervalo unilateral o bilateral.** Un intervalo al 95 por ciento bilateral para no inferioridad corresponde a un contraste unilateral de 2.5 por ciento; indicarlo (o usar 90 por ciento bilateral).
15. **Citas de metodología.** Hernández Sampieri solo respalda el diseño; el tipo, el nivel y el muestreo intencional no tienen cita (B1 las citaba).
16. **Antecedentes nacionales tangenciales.** Siguen siendo cuatro; opcional.
17. **Duración del internet.** Se presupuestan 12 meses; el texto llega hasta IV 2027 (15 meses).

## 4. Verificación de las afirmaciones del informe de cierre del autor

| Afirmación (`revision-metodologica-perfil-v5-2026-10-15.md`) | Resultado |
|---|---|
| Cinco palabras clave | Confirmada. |
| 18 expedientes, tres por secuencia | Confirmada. |
| Calidad profunda limitada a Demanda y Demolición; reglas comunes reportan cobertura, ejecución y trazabilidad | **Parcial.** La primera parte, sí. "Cobertura" y "ejecución" no están en el v5. |
| Tiempo humano activo, de máquina y fin de sesión definidos | Confirmada, con la salvedad de 3.6. |
| No inferioridad por expediente, límite inferior ≥ −0.05 | Confirmada. |
| Friedman, Wilcoxon, Holm, kappa y tamaños de efecto definidos y citados | Confirmada para Friedman, Wilcoxon, Holm y kappa. Los tamaños de efecto están definidos pero sin cita. |
| Cronograma con cierre académico en IV 2027 | **No coincide con la tabla**, que llega hasta III 2027. |
| Presupuesto: 54 sesiones, 72 anotaciones, 18 horas de consenso | Confirmada; total de S/ 23,085 verificado. |
| Fuentes de RAG, Qwen2.5, Ollama, pgvector y BGE M3 | Confirmada. Verifiqué Sun, Luo y Li (COLING 2025, pp. 2603-2615) en la ACL Anthology: <https://preview.aclanthology.org/setup/2025.coling-main.178>. No verifiqué Qwen2.5, BGE M3, Ollama ni pgvector. |

## 5. Fortalezas

- Diseño intrasujeto con contrabalanceo completo (6 secuencias × 3) y revisores separados del desarrollador.
- Dos especialistas independientes de referencia, kappa y consenso.
- Tres modalidades: se separa el aporte del RAG del de las reglas.
- Salidas de tiempo humano y de máquina por separado.
- Cláusula de piloto si no se reúnen los dieciocho expedientes.
- Citas del modelo y de las herramientas; presupuesto reconstruido sobre sesiones y anotaciones.
- Título con la variable de eficiencia restituida y sin lugar ni año (la colección de Sistemas del repositorio UNA muestra que el año en el título ya no es mayoritario; ver la ficha de la sesión derivada).

## 6. Limitaciones

- Texto extraído del DOCX; no se evaluó formato visual ni paginación.
- No se verificaron los datos de Qwen2.5, BGE M3, Ollama ni pgvector, ni las reglas de las seis especialidades.
- Condiciones pendientes del autor: autorización escrita, designación de cuatro especialistas y confirmación de dieciocho expedientes elegibles.
- No se editó el perfil.

## 7. Historial

| Versión | Cambio |
|---|---|
| 5 (este informe) | De las 22 observaciones del v4: 14 resueltas, 1 casi resuelta, 4 parciales, 1 sin cambio, 1 pendiente y 1 con cambio de rótulo. Se listan 17 observaciones entre nuevas y persistentes. |
