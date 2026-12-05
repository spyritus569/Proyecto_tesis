# Perfil: evaluación económica de la validación documental Dhyrium

## Estado

en desarrollo

## Documento LaTeX asociado

[Proyecto candidato en LaTeX](proyecto-candidato-economia-ia-hibrida-dhyrium.tex). El PDF compilado se conserva localmente en `output/` y no se versiona.

También se preparó el [proyecto en formato FIE](../../05_entregables/2026-10-05-proyecto-tesis-fie-ia-hibrida-dhyrium.docx), usando la plantilla oficial de Ingeniería Económica. No sustituye la confirmación de línea/sub línea, asesor, autorización, muestra, costos ni cotizaciones locales requeridas para su presentación formal.

## Ficha candidata de origen

[33 — Validador trazable de consistencia documental](../../01_exploracion-tema/01_temas-candidatos/33-validador-documental-dhyrium.md). Esta es una **extensión independiente para Ingeniería Económica**: no presenta el desarrollo del sistema como resultado principal, sino su conveniencia económica bajo escenarios explícitos.

## Título provisional seleccionado por evidencia

**Viabilidad económico-financiera de la adopción de un sistema híbrido de inteligencia artificial para la trazabilidad documental en una consultora de Puno, 2026.**

Tiene 20 palabras. Se seleccionó mediante la [ficha de antecedentes y matriz de rutas](../../01_exploracion-tema/02_antecedentes/2026-09-10-economia-validacion-documental.md); no presupone ahorro, rentabilidad ni efecto. La línea temática propuesta es economía de la innovación, transformación digital y productividad empresarial; la sublínea oficial UNA queda pendiente de confirmación.

## Problema y pregunta de investigación

La revisión manual de un componente documental de expedientes técnicos demanda horas de personal y puede derivar en retrabajo cuando una inconsistencia se identifica tarde. La consultora aún no ha autorizado una muestra de casos ni ha confirmado los costos y volúmenes necesarios para monetizar este proceso. Por ello, no corresponde afirmar ahorros antes de comparar una línea base manual con la revisión asistida y valorar los costos de implementación, operación y mantenimiento.

**Pregunta:** ¿Cuál es la viabilidad económico-financiera, bajo escenarios de volumen documental, desempeño técnico y supervisión humana, de adoptar un sistema híbrido para la trazabilidad documental en una consultora de Puno durante 2026?

## Objetivo general

Evaluar la viabilidad económico-financiera de adoptar un sistema híbrido de inteligencia artificial, reglas determinísticas y validación humana para la trazabilidad documental en una consultora de Puno, 2026.

## Objetivos específicos

1. Estimar la línea base de tiempo, costo de revisión y costo de retrabajo por caso mediante una muestra autorizada.
2. Medir la variación de tiempo y de hallazgos entre revisión manual y revisión asistida por el sistema trazable.
3. Estimar los costos de implementación, operación y mantenimiento con costos agregados o bandas autorizadas.
4. Calcular beneficio neto, relación beneficio/costo y periodo de recuperación en escenarios de volumen, costo-hora y retrabajo explícitos.
5. Analizar la sensibilidad de los indicadores frente a los supuestos que no puedan observarse directamente.

## Hipótesis

La adopción del sistema híbrido será económicamente viable cuando, bajo los escenarios y costos autorizados, el valor de las horas de revisión y retrabajo documentado evitados supere los costos de implementación, operación y mantenimiento (relación beneficio/costo mayor que uno).

## Unidad de análisis, ámbito y periodo

- **Unidad:** caso de validación documental y su registro de tiempo, hallazgos, retrabajo y costo agregado asociado.
- **Ámbito:** un componente documental delimitado de expedientes técnicos de una empresa consultora de Puno.
- **Periodo:** 2026; la ejecución inicia solo tras autorización escrita, definición de reglas y disponibilidad de costos agregados.
- **Muestra mínima prevista:** 20--40 casos autorizados. Si la muestra o el volumen anual no se confirma, el resultado se reportará como estudio de caso con escenarios, no como una estimación generalizable.

## Método económico propuesto

Investigación aplicada, evaluativa y de estudio de caso. Cada caso se revisará manualmente, con reglas determinísticas y con asistencia híbrida, alternando el orden. La IA genera evidencia y observaciones; el especialista conserva la decisión técnica, normativa o legal. La monetización usará horas observadas por una tarifa-hora agregada o banda autorizada; el retrabajo solo se valorará si su tiempo y causa se documentan. Para un horizonte acordado se calcularán:

\[
B = (H_m-H_a)c_h + (H_{rm}-H_{ra})c_h,\qquad
BN=B-(C_i+C_o+C_m),\qquad B/C=\frac{B}{C_i+C_o+C_m}.
\]

Donde \(H_m\) y \(H_a\) son horas de revisión manual y asistida; \(H_{rm}\) y \(H_{ra}\), horas de retrabajo; \(c_h\), costo-hora; y \(C_i\), \(C_o\), \(C_m\), costos de implementación, operación y mantenimiento. Los resultados se presentarán con sensibilidad; no se inferirá causalidad fuera del proceso evaluado.

## Calibración con repositorio institucional y antecedentes

La [ficha de antecedentes y calibración, 2026-09-10](../../01_exploracion-tema/02_antecedentes/2026-09-10-economia-validacion-documental.md) verifica el encaje metodológico con la colección oficial de Ingeniería Económica UNA, antecedentes peruanos sobre digitalización/RPA documental y artículos arbitrados de evaluación de automatización. Ninguno se presenta como evidencia de resultados del caso Dhyrium.

## Restricciones críticas y condición de avance

- Requiere autorización escrita para casos, registro de tiempos, reglas objetivas y uso de costos agregados o bandas; no se publicarán costos individuales, datos personales ni contenido de expedientes.
- Requiere 15--30 reglas deterministas y una verdad de referencia experta, según el perfil de Sistemas relacionado.
- Requiere volumen anual o escenarios explícitamente validados para estimar beneficios; sin ello no se debe afirmar VAN, TIR ni ahorros anuales observados.
- La siguiente condición de avance es un piloto pareado y un inventario autorizado de los rubros de costo.
