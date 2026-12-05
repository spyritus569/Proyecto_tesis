# Revisión metodológica del perfil de Sistemas (v8, 2026-10-16)

**Documento revisado:** `03_proyecto/perfil-proyecto-tesis-sistemas-2026-10-16-v8.docx` (9 páginas en la conversión de LibreOffice; límite del Formato 1: 15).
**Continúa:** `revision-metodologica-perfil-v6-jurado-2026-10-16.md`. Cambios del v8: `cambios-v8-2026-10-16.md`.
**Alcance:** el v8 solo modifica Hipótesis y Antecedentes respecto del v7 (comparación de texto); el resto de las secciones, incluida la metodología, es la del v6. Esta revisión evalúa esas dos secciones y confirma qué observaciones del v6 siguen abiertas.
**Naturaleza:** auditoría tipo jurado; no es dictamen oficial.

## 1. Veredicto

**Apto, con observaciones menores.** Las dos secciones nuevas están bien construidas y sus cifras verificables coinciden con las fuentes. Quedan observaciones de redacción de las hipótesis (dirección y regla de decisión), de sustento de la síntesis de antecedentes y de cobertura de antecedentes sobre eficiencia con IA. Las observaciones de metodología del v6 siguen abiertas porque no se tocaron.

## 2. Verificación de cifras de los antecedentes

| Antecedente | Verificación |
|---|---|
| Lewis et al. (2020) | **Confirmadas contra el PDF de arXiv:** 44.5 de coincidencia exacta de RAG-Sequence en Natural Questions frente a 41.5 de DPR y 36.6 de T5-11B+SSM; 452 pares de la evaluación humana, con BART mejor en 7.1 por ciento y RAG más factual en 42.7 por ciento; índice de 21 millones de fragmentos de 100 palabras (volcado de diciembre de 2018); BART-large de 400 millones de parámetros; índice y codificador de documentos fijos en el entrenamiento. La evaluación humana comparó BART con **RAG-Token**; el texto del perfil dice "RAG" sin distinguir variante. |
| Sun, Luo y Li (2025) | **Confirmadas contra el PDF:** cuatro conjuntos (EU2UK, GDPR-13, CONTRACT, CSSCD), siete líneas base, coeficiente de correlación de Matthews, ventaja de 0.048 sobre el segundo método en EU2UK, limitación de umbrales de recuperación. No se citan los valores de la Tabla 1 (extracción ilegible). |
| Lee, Zhang, Beach, Iwaszenko, Cabrera, Huamán, Ballena | Coinciden con las fichas de lectura del repo (no re-verificadas contra los PDF en esta revisión). |
| Enriquez Pacheco (2021) | **No verificable:** sin ficha ni PDF en el repo. |

## 3. Observaciones sobre las hipótesis

### Media

1. **Regla de decisión de la hipótesis general ambigua.** Se respalda "si la modalidad híbrida presenta menor tiempo humano neto en las comparaciones por pares de HE1". No dice frente a cuál modalidad: ¿frente a manual, frente a solo reglas o frente a ambas? Los resultados pueden diferir. Precisar, por ejemplo, "menor que la manual y que la solo reglas, con significancia tras la corrección de Holm", o decidir cuál comparación es la principal.
2. **HE1 no tiene dirección.** La general afirma una mejora (reducción), pero HE1 dice que la modalidad "modifica" el tiempo. El Friedman omnibus solo contrasta diferencia; la dirección sale de las comparaciones por pares, que no están formuladas como hipótesis. Opciones: formular HE1 en dirección (la híbrida reduce el tiempo respecto de manual y de solo reglas), o añadir que el contraste omnibus se complementa con los contrastes por pares y precisar su dirección.
3. **HE2 no entra en la regla de decisión.** La general se respalda con HE1 y HE3, pero HE2 (revisión profunda) queda sin función. Decir si es complementaria (análisis secundario) o si condiciona la conclusión.

### Baja

4. **La hipótesis específica no se cita en la metodología.** El análisis estadístico no indica qué prueba contrasta cada hipótesis (HE1 con Friedman y Wilcoxon-Holm, HE2 con el tiempo profundo, HE3 con el intervalo bootstrap). Los perfiles de Carlos y B1 ligan cada prueba a su hipótesis.
5. **Correspondencia con los objetivos.** Los cuatro objetivos específicos no están numerados ni alineados con las hipótesis. OE1 a OE3 son tareas de desarrollo sin hipótesis (aceptable, como en B1); OE4 corresponde a HE1-HE3. Indicarlo evita que un jurado pregunte por qué hay cuatro objetivos y tres hipótesis.
6. **Alcance de la eficiencia frente a lo medido.** La hipótesis general habla de "eficiencia de la revisión documental de Estudios Básicos", pero solo condiciona la calidad profunda (Demanda y Demolición). El control de calidad de la parte común sigue sin medirse para la revisión manual (observación 3.2 del v6, abierta). La propia hipótesis lo acota ("hallazgos profundos"), de modo que es una advertencia de redacción más que un error.

## 4. Observaciones sobre los antecedentes

### Media

7. **La síntesis afirma una brecha sin sustento de búsqueda.** "Entre las fuentes revisadas, ninguna evalúa en una consultora peruana la combinación de reglas deterministas y recuperación aumentada..." La frase está acotada a las fuentes revisadas, pero diez fuentes seleccionadas no equivalen a una búsqueda sistemática. Un jurado puede preguntar por cadenas de búsqueda, bases y fecha. Registrar la búsqueda en `01_exploracion-tema/02_antecedentes/busquedas.md` y mencionarla, o suavizar a "los antecedentes revisados no abordan...".
8. **Cobertura débil sobre eficiencia con IA.** El título promete efecto en la eficiencia (tiempo), pero el único antecedente que trata tiempos es Iwaszenko, con ahorros proyectados. El repo ya tiene en `literatura/pdf` fuentes con ficha o PDF que podrían cubrir ese hueco, sin verificar su idoneidad para citarse: Brynjolfsson et al., "Generative AI at Work" (productividad con IA), Tang et al. (2026, tareas con PLN y modelos de lenguaje en gestión contractual, incluyendo cuándo conviene recuperación aumentada) y Zheng et al. (2025, modelo de lenguaje con recuperación vectorial frente a grafo en revisión de contratos). Verificar ficha y datos antes de incorporarlas.
9. **Enriquez Pacheco no aporta ni se puede verificar.** El párrafo (75 palabras) se limita al título de la tesis, y la afirmación "respalda la pertinencia regional" no está contrastada con el texto. Siguiendo su criterio (retirar nacionales que no aportan), sería el primero en salir; la justificación ya lo cita junto con la nota de la Contraloría.

### Baja

10. **Antecedentes de construcción.** Lee, Zhang y Beach tratan comprobación de normativa de edificación, no revisión de expedientes. Sus párrafos ya declaran el límite; mantener esa transparencia es adecuado. Los nacionales siguen siendo tangenciales (BIM y metrados, simulación de un flujo, regresión sobre fichas de evaluación).
11. **Longitud irregular.** Lewis (214 palabras) y Sun (225) superan al resto (134 a 183). Los perfiles de referencia rondan 100 a 150. Recortar el detalle de arquitectura si se busca uniformidad.
12. **Variante de Lewis.** Indicar que la evaluación humana comparó BART con RAG-Token.
13. **Estructura.** "Síntesis y aporte del estudio" es un subtítulo no previsto por el Formato 1. Los perfiles aprobados usan subtítulos de ámbito (B1 rotula "Antecedentes Internacionales" y "Nacionales"); la síntesis es opcional.

## 5. Observaciones del v6 que siguen abiertas (sin cambio por no haberse editado)

- Nivel de confianza del intervalo bootstrap (97.5 por ciento bilateral frente a la lógica de unión-intersección) y definición del F1 por expediente, incluyendo expedientes sin hallazgos verdaderos y justificación del margen de 0.05.
- Calidad de la revisión manual de la parte común.
- Cierre académico (análisis, borrador y trámites) concentrado en III 2027.
- Orden del diagnóstico de IV 2026 frente al protocolo, la ética y el consentimiento.
- Total de al menos 22 expedientes elegibles; horas del diagnóstico y de la práctica sin presupuestar.
- Quién registra el tiempo; dirección del Wilcoxon en la hipótesis profunda; criterio de "ejecución correcta"; citas de W de Kendall, tipo, nivel y muestreo; seis especialidades sin nombrar.
- Pendientes del autor: autorización escrita, cuatro especialistas y plantilla vigente de PILAR.

## 6. Fortalezas de las secciones nuevas

- Hipótesis general con definición operativa de eficiencia (tiempo sin deterioro de calidad), coherente con el título y la metodología.
- Hipótesis específicas con alternativa y nula explícitas y margen de calidad.
- Antecedentes con la estructura de los ejemplos: contexto, método, datos, resultados, límite y relevancia.
- Cifras verificadas contra las fuentes primarias (Lewis, Sun) y contra las fichas del repo (resto).
- Orden pedido: internacionales primero; cada párrafo declara el límite del estudio citado.

## 7. Limitaciones

- No se re-verificaron Lee, Zhang, Beach, Iwaszenko, Cabrera, Huamán ni Ballena contra sus PDF.
- No se evaluó formato visual más allá de una página renderizada.
- El esquema vigente del VRI-UNA sobre la estructura de hipótesis sigue sin confirmarse; ver `cambios-v8-2026-10-16.md`.
- No se editó el perfil.

## 8. Historial

| Versión | Cambio |
|---|---|
| v8 (este informe) | Revisión de Hipótesis y Antecedentes nuevos: 13 observaciones (3 de prioridad media en hipótesis, 3 en antecedentes). Se confirman las cifras de Lewis y de Sun. Siguen abiertas las observaciones de metodología del v6. |
