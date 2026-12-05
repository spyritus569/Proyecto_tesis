# Revisión metodológica del perfil de Sistemas (v6, 2026-10-16)

**Documento revisado:** `03_proyecto/perfil-proyecto-tesis-sistemas-2026-10-16-v6.docx` (5 páginas; límite del Formato 1: 15). Las copias de `E:\01_Corporativo...` y `E:\New folder\2026 dhyrium\...` son idénticas.
**Continúa:** `revision-metodologica-perfil-v5-jurado-2026-10-15.md`. Calibración: `01_exploracion-tema/02_antecedentes/Perfiles de referencia/2026-10-15-calibracion-perfiles-aprobados.md`.
**Naturaleza:** auditoría tipo jurado; no es dictamen oficial.

## 1. Veredicto

**Apto, con observaciones menores.** El v6 resuelve las contradicciones internas del v5 y no introduce nuevas del mismo tipo. Quedan tres puntos de diseño estadístico y de cronograma que conviene ajustar, y varias condiciones de ejecución que dependen de la consultora, no del documento.

## 2. Estado de las observaciones del informe v5

| # | Observación v5 | Estado en v6 |
|---|---|---|
| 3.1 | Diagnóstico de 3 expedientes dentro de los 18 | **Resuelta.** Tres expedientes adicionales, fuera de la muestra y fuera de las pruebas inferenciales. Queda el orden del cronograma (ver 3.4). |
| 3.2 | Autores de Lewis truncados | **Resuelta.** Lista de doce autores. |
| 3.3 | Columna IV 2027 inexistente | **Resuelta** en la coherencia (texto y tabla terminan en III 2027), pero comprimiendo todo el cierre en un trimestre (ver 3.3). |
| 3.4 | Calidad solo en la parte profunda | **Parcial.** Se añaden cobertura, ejecución correcta y trazabilidad para las seis especialidades, declarados como indicadores de cobertura y operación, no de F1. La calidad de la revisión manual de la parte común sigue sin medirse (ver 3.2). |
| 3.5 | Comparador de calidad | **Resuelta.** La no inferioridad se prueba frente a manual y frente a solo reglas. Quedan precisiones (ver 3.1). |
| 3.6 | Tiempo "activo" y tiempo profundo | **Resuelta.** "Tiempo humano neto", con registro de inicio, pausa, reanudación y cierre; tiempos de Demanda y Demolición separados; Friedman para el tiempo general y para la suma de tiempos profundos. |
| 3.7 | Seis especialidades sin nombrar | **Sin cambio.** Siguen dependiendo del esquema interno. |
| 3.8 | Etiqueta del diseño | **Resuelta.** "Experimental intragrupo", con asignación aleatoria de expedientes a secuencias mediante semilla registrada. |
| 3.9 | Consentimiento y familiarización | **Resuelta.** Consentimiento informado, uso no laboral de los tiempos, posibilidad de retiro y sesión de práctica no medida. |
| 3.10 | Lavado y orden | **Parcial.** Se declara orden y periodo como amenazas; no hay plan de análisis. |
| 3.11 | Capa de texto | **Resuelta.** Se excluyen escaneos sin capa textual. |
| 3.12 | Hipótesis sobre la muestra | **Resuelta.** "En el caso de estudio". |
| 3.13 | Potencia | **Sin cambio.** |
| 3.14 | Intervalo unilateral o bilateral | **Cambiada.** Ahora bilateral al 97.5 por ciento (ver 3.1). |
| 3.15 | Citas de metodología | **Parcial.** Se añade Cureton (1956) para la correlación biserial de rango; W de Kendall, tipo, nivel y muestreo sin cita. |
| 3.16 | Nacionales tangenciales | **Sin cambio** (opcional). |
| 3.17 | Internet 12 meses | **Resuelta.** Texto explícito: IV 2026 a III 2027. |

Además, el v5 ya tenía la verificación de Sun, Luo y Li (COLING 2025). No se modificaron las demás fuentes.

## 3. Observaciones nuevas o persistentes

### Media

1. **Prueba de no inferioridad: nivel de confianza y definición del F1.**
   - La conclusión requiere que ambas diferencias (híbrido menos manual y híbrido menos reglas) cumplan el margen. Con esa lógica de unión-intersección, cada contraste puede usar su nivel nominal sin ajuste. El intervalo bilateral al 97.5 por ciento equivale a un nivel unilateral de 1.25 por ciento (una corrección de Bonferroni para dos comparaciones) y resulta innecesariamente conservador con solo dieciocho expedientes. Justificarlo o pasar a 95 por ciento bilateral.
   - No se define el numerador del F1: si se calcula sobre los hallazgos confirmados finales del revisor (humano más sistema) o sobre las alertas del sistema. En la modalidad manual no hay alertas, así que lo coherente es lo primero; decirlo.
   - Falta tratar los expedientes con cero hallazgos verdaderos, donde el F1 queda indefinido.
   - El margen de −0.05 no tiene justificación; con n = 18 y bootstrap pareado, la potencia para confirmarlo es probablemente baja. Declarar el margen como convención y el resultado como exploratorio, o fijarlo a partir del diagnóstico.
2. **Calidad de la revisión manual de la parte común.** El tiempo se mide por expediente completo, que incluye las seis especialidades, pero la calidad de la revisión manual allí no se mide (la cobertura y la ejecución describen al sistema). Una reducción de tiempo en esa parte no tiene control de calidad. El propio perfil lo reconoce (no es F1); añadirlo como limitación, o construir una verdad determinista para las reglas comunes (presencia, nomenclatura, código, fecha, versión), que es verificable por muestreo.
3. **Cierre académico en un solo trimestre.** Análisis estadístico, redacción del borrador y trámites se programan junto con la aplicación de las 54 sesiones en III 2027. Cada expediente requiere tres sesiones separadas por siete días como mínimo, así que la medición ocupa buena parte del trimestre antes de poder analizar. Es viable en el papel, pero sin holgura; añadir IV 2027 o declarar que la defensa excede el periodo del proyecto.
4. **Orden de actividades en IV 2026.** El diagnóstico manual se programa en IV 2026 "bajo el protocolo aprobado", pero el protocolo, la ética y la preparación de infraestructura se extienden hasta I 2027, y el consentimiento de los revisores debe preceder a su participación. Mover el diagnóstico después del consentimiento y del protocolo mínimo, o aclarar que el diagnóstico usa un protocolo propio.

### Baja

5. **Total de expedientes necesarios.** Entre los 18, los 3 diagnósticos y el expediente externo de práctica se requieren al menos 22 expedientes con texto extraíble y los dos componentes. La cláusula de piloto solo contempla menos de 18. No queda claro si el expediente de práctica es uno de los tres diagnósticos. Declararlo.
6. **Costos no presupuestados.** El diagnóstico y la práctica se hacen "sin añadir una tarifa distinta"; las horas de los revisores y la anotación se pagan solo para las 54 sesiones y las 72 anotaciones. Declarar el costo en especie o presupuestar las horas.
7. **Quién registra el tiempo.** La ficha "registrará inicio, pausa, reanudación y cierre", pero no se dice si lo hace el revisor o un observador. El autorregistro de pausas puede sesgarse; preferir un cronómetro del sistema o un observador.
8. **Dirección de los contrastes.** La hipótesis profunda es direccional (el híbrido reduce el tiempo), pero no se dice si el Wilcoxon es unilateral. Declararlo.
9. **Análisis del orden y del periodo.** Se registran como amenazas pero no entran al análisis. Una gráfica del tiempo por secuencia o un análisis descriptivo bastan para un n = 18.
10. **"Ejecución correcta" sin criterio.** No dice contra qué se juzga (verdad determinista, revisión de un especialista).
11. **Citas.** Faltan W de Kendall (Kendall y Babington Smith, 1939), tipo, nivel y muestreo. Opcional: antecedentes nacionales tangenciales (cuatro).
12. **Seis especialidades.** Siguen sin nombrarse; es una condición del autor ("lista interna autorizada"). No se verificó ninguna norma que las defina.

## 4. Fortalezas

- Diseño intragrupo con contrabalanceo, aleatorización con semilla registrada y revisores distintos del desarrollador.
- Dos revisores especialistas, dos especialistas de referencia independientes, kappa y consenso.
- Tres modalidades que separan el aporte de las reglas del de la recuperación aumentada.
- Diagnóstico separado de la muestra experimental; consentimiento y protocolo de pausas.
- Declaración jurada de IA y tratamiento restringido de documentos.
- Referencias completas y citadas; presupuesto consistente (total S/ 23,085, sin cambio; verificado).

## 5. Limitaciones y condiciones pendientes

- Texto extraído del DOCX; no se evaluó formato visual ni paginación.
- No se verificaron Qwen2.5, BGE M3, Ollama, pgvector ni la lista de seis especialidades.
- Condiciones del autor: autorización escrita, cuatro especialistas designados, al menos 21 o 22 expedientes elegibles, y confirmación de la plantilla vigente en PILAR.
- No se editó el perfil.

## 6. Historial

| Versión | Cambio |
|---|---|
| 6 (este informe) | De las 17 observaciones del v5: 10 resueltas, 3 parciales (3.4, 3.10, 3.15), 1 cambiada (3.14) y 3 sin cambio (3.7, 3.13, 3.16). Se listan 12 observaciones, de las cuales 4 de prioridad media. |
