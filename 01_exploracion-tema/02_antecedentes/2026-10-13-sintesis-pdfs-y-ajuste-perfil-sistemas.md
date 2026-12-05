# Síntesis de PDF y ajuste del perfil de Sistemas

**Fecha de revisión** 2026-10-13  
**Estado** evidencia exploratoria para un perfil en desarrollo. No equivale a elección definitiva del tema ni transfiere bibliografía a `03_proyecto`.

## Corpus revisado

Se inventariaron 23 PDF en la carpeta principal de `literatura/pdf`. La colección cubre comprobación automática de requisitos, trazabilidad, revisión contractual asistida por LLM, flujos documentales, evaluación económica y productividad asistida por IA. Una revisión posterior identificó en `literatura/pdf/tesis` los textos completos de Huaman y Salinas, 2022, y Cabrera, 2023. Alcántara, 2021, permanece disponible solo de forma parcial en esta biblioteca y requiere recuperación del texto completo antes de citar sus resultados.

Los textos más útiles para la formulación de Sistemas son Lee, Ji y Ostwald, 2026, Kuijper, 2026, Alturayeif, Ahmad y Hassine, 2026, Zheng et al., 2025, e Iwaszenko, Czaja y Kozłowski, 2026. Los trabajos de O'Connell et al., 2025, y Brynjolfsson, Li y Raymond, 2025, sirven principalmente para la extensión económica y para evitar inferencias de productividad sin medición local.

## Hallazgos que sí se trasladan al perfil

La revisión de Lee, Ji y Ostwald, 2026, examina 88 estudios y organiza la comprobación automática en interpretación de reglas, preparación o mapeo de datos, ejecución y retroalimentación. La revisión señala que los enfoques híbridos deben mantener vínculos trazables entre el texto fuente, la regla ejecutable y la evidencia observada. También recomienda revisión humana cuando intervienen componentes de IA.

Kuijper, 2026, desarrolla una herramienta de trazabilidad entre requisitos y evidencia documental mediante LLM, marcado RASE y grafo de conocimiento. Su caso obtuvo métricas altas después de cuatro iteraciones, pero procede de un conjunto de prueba único y la propia tesis registra problemas para ubicar páginas concretas de evidencia y para diferenciar evidencia ausente de evidencia encontrada. Su aporte transferible es la necesidad de guardar cita, ubicación, fuente y versión de cada hallazgo. Sus métricas no son parámetros de desempeño esperados para Dhyrium.

TraceLLM evalúa recuperación de enlaces de trazabilidad mediante prompts y métricas de precisión, recall, F1 y F2. Sus autores advierten que el enfoque es de apoyo semiautomático, porque los falsos positivos requieren filtrado humano y los resultados no alcanzan para una trazabilidad totalmente autónoma. Esta limitación coincide con el perfil propuesto.

Zheng et al., 2025, comparan un LLM sin apoyo, un LLM con recuperación vectorial y una alternativa con grafo de conocimiento para revisión de riesgos contractuales. La alternativa con conocimiento explícito mejora los resultados del estudio de caso, aunque la construcción y validación del grafo continúa demandando trabajo experto. El estudio sirve para justificar conocimiento trazable y no para adoptar GraphRAG como requisito del primer piloto.

Iwaszenko, Czaja y Kozłowski, 2026, presenta un sistema local de clasificación y procesamiento de documentos. Aunque sus resultados de clasificación son altos, los autores señalan que las estimaciones de ahorro son preliminares y que se necesita una comparación A/B en operación. El perfil de Dhyrium debe seguir la misma cautela mediante comparación pareada entre revisión manual y revisión asistida.

## Alcance afinado

El artefacto inicial será un sistema de validación documental basado en reglas deterministas, versionadas y trazables. Cada regla tendrá identificador, fuente, versión, condición verificable, ejemplo positivo, ejemplo negativo y evidencia producida. El resultado será una cola de hallazgos para revisión humana. No aprobará expedientes ni interpretará de manera autónoma requisitos técnicos, legales, contractuales o normativos ambiguos.

La primera versión se limita a presencia de archivos, nomenclatura, tipo de archivo, códigos, fechas, versiones e identificadores o referencias cruzadas previamente definidos. La extracción OCR, la clasificación documental con LLM o el uso de recuperación aumentada solo podrán incluirse como módulo exploratorio separado cuando exista autorización escrita, datos minimizados y una evaluación adicional frente a la verdad de referencia. No deben formar parte de la hipótesis central ni desplazar el motor de reglas.

La trazabilidad mínima de un hallazgo debe conservar identificador de caso, regla y versión, fecha de ejecución, archivos evaluados, datos usados, resultado, fragmento o metadato de evidencia, responsable de revisión humana y decisión final. Si se añade un LLM, deben registrarse además modelo, versión, configuración, plantilla de instrucción y fuente recuperada. Ese registro es una práctica de control técnico y no constituye por sí mismo una variable de la tesis.

## Formulación recomendada

El título provisional recomendado es el siguiente.

> Efecto de un sistema trazable basado en reglas en la eficiencia de revisión documental de expedientes técnicos de una consultora de Puno, 2026.

La pregunta debe conservar un alcance verificable.

> ¿Cuál es el efecto de un sistema trazable basado en reglas en la eficiencia de revisión de un componente documental de expedientes técnicos de una empresa consultora de Puno durante 2026?

La investigación se formulará como aplicada y evaluativa, guiada por Diseño de Ciencia. La demostración del artefacto será un estudio de caso con comparación pareada y orden alternado. Cada caso autorizado se revisará manualmente y con el sistema. La verdad de referencia será elaborada por especialista y una parte deberá recibir segunda revisión.

## Indicadores y criterios de interpretación

| Dimensión | Indicador | Criterio de uso |
|---|---|---|
| Eficiencia | minutos por caso | comparar los mismos casos bajo ambos métodos |
| Calidad de hallazgos | precisión, recall y F1 | calcular por regla y en conjunto frente a verdad de referencia |
| Carga de revisión | falsos positivos por regla y porcentaje de hallazgos aceptados | evitar que una reducción de tiempo oculte trabajo de descarte |
| Cobertura | reglas ejecutadas con evidencia suficiente | separar falta de dato, no conformidad y error de procesamiento |
| Trazabilidad | porcentaje de hallazgos con regla, versión y evidencia recuperable | revisar con muestra de auditoría |

El F2 solo tendría sentido si el especialista documenta que omitir una inconsistencia es más costoso que revisar una alerta adicional. No se debe elegir ese indicador por costumbre ni tomar valores de otros estudios como metas locales.

## Implicancia para la primera versión del proyecto

La redacción puede empezar cuando se conviertan los PDF relevantes en fichas de lectura verificadas y se confirme el protocolo del piloto. Aún faltan la autorización, un componente documental único, entre 15 y 30 reglas objetivas, de 20 a 40 casos autorizados y una verdad de referencia. El proyecto puede redactar estos elementos como condiciones metodológicas previstas, sin presentar resultados, ahorro o efecto como hechos ya observados.

La selección mínima de antecedentes se consolidó en [2026-10-13-seleccion-minima-antecedentes-validador-sistemas.md](2026-10-13-seleccion-minima-antecedentes-validador-sistemas.md). Antes de migrar bibliografía al proyecto deben elegirse formalmente el tema y el perfil, luego verificar de nuevo las referencias seleccionadas en Mendeley o en la fuente editorial.

## Clasificación de los PDF disponibles

| Grupo | Textos prioritarios | Uso en el proyecto |
|---|---|---|
| Antecedente metodológico directo | Kuijper, TraceLLM, Zheng et al., Iwaszenko et al. | trazabilidad, evidencia, apoyo humano, métricas y límites |
| Marco de comprobación automática | Lee et al., Zheng 2022, Zhang 2023, Beach et al., Nuyts et al. | diseño del motor de reglas y delimitación de reglas objetivas |
| Extensión económica | O'Connell et al., Brynjolfsson et al., automatización modular | costos, productividad y sensibilidad sin trasladar resultados |
| Contexto nacional | Cabrera, Huaman y Salinas, Ballena y Cutipa | antecedentes con PDF y páginas revisadas, con límites metodológicos explícitos |
| Recuperación pendiente | Alcántara | ubicar el texto completo antes de citar resultados o porcentajes |
| Fuera del corpus principal | Evaluación del impacto de IA generativa en enseñanza de automatización industrial | no usar como antecedente del perfil salvo referencia pedagógica ajena al problema |
