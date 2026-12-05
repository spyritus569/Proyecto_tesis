# Revisión del caso Castillo para el perfil híbrido de validación documental

**Fecha de revisión:** 2026-10-13  
**Propósito:** usar el perfil y borrador de Castillo como referencia de estructura y razonamiento metodológico. No se trasladan textos, cifras, presupuesto ni resultados a la tesis de validación documental.

## Hecho metodológico observado

El perfil inicial de Castillo formula su título, hipótesis y objetivo alrededor del desarrollo e implementación de una librería. El borrador sustentado desplaza el centro de la investigación hacia el efecto de la detección y corrección automatizada sobre el desempeño de seguridad. Esa modificación es correcta porque el artefacto es el medio de intervención y la afirmación investigable trata sobre el cambio medible que ocurre al utilizarlo.

El borrador compara el procedimiento manual y el automatizado sobre las mismas aplicaciones. Construye una línea base con reportes documentales, valida hallazgos con especialistas, registra tiempos y contrasta los resultados mediante precisión, recall, F1 y una prueba de Wilcoxon para tiempos pareados. También anonimiza las aplicaciones con identificadores, aunque describe de forma general el sector y el contexto empresarial.

## Transferencia válida al proyecto de validación documental

La tesis elegida debe conservar el mismo principio de formulación. El desarrollo no será la variable independiente. La intervención será el uso de un sistema híbrido trazable durante la revisión documental. La variable dependiente será la eficiencia de revisión, cuyo indicador principal será el tiempo por caso. La calidad de hallazgos funcionará como resultado de seguridad para comprobar que una reducción del tiempo no se obtiene a costa de omisiones o alertas inútiles.

El esquema comparable será revisión manual frente a revisión asistida por el sistema. Cada caso autorizado pasará por ambas condiciones y el orden deberá alternarse para reducir el aprendizaje o la fatiga del revisor. La verdad de referencia será definida por especialistas antes del análisis. La empresa puede mantenerse anonimizada como una consultora de Puno, siempre que la autorización y la identidad de la entidad se conserven de manera restringida en la documentación administrativa.

## Diferencias que impiden copiar el diseño de forma literal

Castillo automatiza detección y una parte de la corrección de vulnerabilidades. El proyecto propuesto no corregirá archivos ni aprobará expedientes. Detectará posibles inconsistencias, recuperará evidencia y entregará los hallazgos para decisión humana. Por ello, la tasa de corrección automatizada no corresponde a los indicadores del nuevo proyecto.

El borrador de Castillo denomina su estudio descriptivo comparativo y aplica Wilcoxon a once aplicaciones medidas antes y después. El diseño del proyecto documental será más preciso si se declara como investigación aplicada, cuantitativa y evaluativa con comparación pareada de medidas repetidas. Si el asesor exige una categoría tradicional, puede presentarse como un diseño preexperimental de un grupo con dos condiciones de revisión. No conviene llamarlo cuasiexperimental solo por comparar dos procedimientos, pues no habrá grupo de control independiente ni asignación aleatoria.

El uso de recuperación aumentada y modelo de lenguaje agrega una fuente de variación que Castillo no enfrenta. El estudio debe registrar el modelo, la versión, la plantilla de instrucción, los fragmentos recuperados, la configuración de recuperación, el dato extraído y la aceptación o rechazo humano. Sin ese registro no será posible auditar la intervención híbrida.

## Formulación recomendada

El título recomendado es el siguiente.

> Efecto de un sistema híbrido trazable con reglas y recuperación aumentada en la eficiencia de revisión documental de expedientes técnicos de una consultora de Puno, 2026.

La intervención se definirá como el uso de un sistema híbrido trazable que recupera fragmentos de documentos autorizados, propone evidencia estructurada mediante un modelo de lenguaje y aplica reglas deterministas antes de mostrar el hallazgo al especialista. La recuperación aumentada no emitirá aprobación ni interpretación normativa autónoma.

La pregunta recomendada es la siguiente.

> ¿Cuál es el efecto del uso de un sistema híbrido trazable con reglas y recuperación aumentada en la eficiencia de revisión documental de expedientes técnicos de una consultora de Puno durante 2026?

La hipótesis recomendada es la siguiente.

> El uso de un sistema híbrido trazable con reglas y recuperación aumentada mejora la eficiencia de revisión documental de expedientes técnicos, medida principalmente por el tiempo por caso y controlada por la calidad de hallazgos, en una consultora de Puno durante 2026.

## Comparación experimental recomendada

La condición primaria compara revisión manual y revisión híbrida. La condición híbrida recibe documentos autorizados, recupera evidencia relevante, genera una propuesta estructurada con referencia al fragmento y aplica las reglas deterministas. El especialista acepta, rechaza o corrige cada hallazgo. El análisis principal compara el tiempo por caso y la calidad de los hallazgos contra la verdad de referencia.

Si la muestra y el tiempo lo permiten, se puede añadir una evaluación técnica secundaria de reglas solas frente a reglas más recuperación aumentada. Esa comparación permite estimar el aporte incremental del componente LLM y evita atribuirle resultados que provengan únicamente de las reglas. No debe reemplazar la comparación primaria ni obligar a ampliar el estudio si la muestra autorizada es pequeña.

## Presupuesto inicial orientativo

El presupuesto de Castillo sirve para reconocer categorías, no para tomar sus importes. La primera versión del presupuesto propio debe separar horas de especialista documental, horas de desarrollo y pruebas, cómputo local o privado, almacenamiento y respaldo, consumo de API o infraestructura del modelo de lenguaje si se autoriza, conectividad, materiales de validación, impresión y encuadernación. Se deben excluir alquileres o salarios no sustentados, especialistas inexistentes y costos de infraestructura que la consultora no autorice.

Los costos de tiempo deben construirse con horas estimadas por actividad y una tarifa o costo verificable. El presupuesto no debe presentar como ahorro el tiempo que todavía no ha sido medido. Ese efecto se estimará solo después de comparar ambos procedimientos durante el piloto.
