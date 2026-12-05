# Lectura didáctica: O'Connell et al. (2025)

**Fuente primaria.** O'Connell, E., Duffy, W., McCarroll, N., Sloan, K., Curran, K., McNamee, E., Clist, A. y Brammer, A. (2025). *Cost-benefit analysis of deploying shallow, deep learning and generative models for legal text classification*. *Artificial Intelligence and Law*. https://doi.org/10.1007/s10506-025-09484-4

**Fecha de lectura.** 2026-10-12.  
**Uso en la exploración.** Antecedente metodológico internacional para una eventual evaluación económica de un sistema híbrido de validación documental. No prueba resultados para Dhyrium, Puno ni expedientes técnicos.

## Idea central

El artículo pregunta qué alternativa de clasificación de cláusulas contractuales conviene a una organización cuando la decisión no depende solo de la precisión, sino también del costo de preparar datos, entrenar, alojar y ejecutar cada modelo. Compara un modelo generativo GPT-4 usado sin ejemplos de entrenamiento con modelos de aprendizaje automático clásicos, modelos profundos y modelos ajustados mediante *fine-tuning*.

La enseñanza más útil es sencilla: el modelo con mayor precisión no necesariamente ofrece la opción más conveniente cuando cambia el volumen de uso. Los autores separan dos escenarios de demanda y muestran que el costo relativo de las alternativas cambia con la cantidad de inferencias.

## Qué hicieron

Trabajaron con la base Contract Understanding Atticus Dataset, originalmente formada por 510 contratos, 41 categorías y más de 13 000 anotaciones. La transformaron en CUAD-SL, una tarea de clasificación de una sola etiqueta con 23 categorías. Para ello segmentaron el texto con GraphSeg, asignaron una etiqueta dominante y usaron apoyo experto para la equivalencia de categorías. Dividieron los segmentos etiquetados en 70 % para entrenamiento y 30 % para validación, con estratificación.

Compararon siete alternativas: GPT-4 con *zero-shot prompting*, TF-IDF con clasificador SGD, BERT, RoBERTa, DeBERTa, GPT-3 Ada ajustado y GPT-3 Curie ajustado. Midieron precisión promedio por clase y, en paralelo, construyeron un escenario de costos bajo y otro alto.

## Objetivos explícitos

1. Proponer clasificación *zero-shot* de cláusulas legales con GPT-4 y etiquetas descritas en un *prompt*.
2. Comparar esa alternativa con modelos pequeños y modelos entrenados para la tarea o el dominio legal.
3. Evaluar el valor empresarial de las opciones mediante un análisis de costo-beneficio para usos bajo y alto.

El artículo no formula hipótesis estadísticas explícitas. Sus proposiciones analíticas implícitas son que el modelo generativo podría servir cuando faltan datos etiquetados, que el entrenamiento focalizado puede mejorar la clasificación especializada y que el modelo conveniente depende conjuntamente de precisión, costo y volumen de uso.

## Resultados que conviene recordar

| Alternativa | Precisión promedio |
|---|---:|
| GPT-4, *zero-shot* | 67,2 % |
| Curie ajustado | 81,7 % |
| TF-IDF + SGD | 83,7 % |
| Ada ajustado | 83,8 % |
| RoBERTa | 86,4 % |
| DeBERTa | 87,8 % |
| BERT | 78,9 % |

DeBERTa logra la precisión más alta. GPT-4 sin ajuste obtiene 67,2 %, por debajo de las alternativas especializadas. El clasificador clásico TF-IDF + SGD también se desempeña de modo competitivo, lo que advierte contra asumir que un modelo más complejo será automáticamente la mejor compra.

Para costos, los autores consideran alrededor de una inferencia por minuto en 1 650 horas de trabajo al año para el escenario bajo y 120 inferencias por minuto para el alto. Estiman la anotación en GBP 0,50 por par texto-etiqueta, costos de cómputo para modelos propios y tarifas de API para OpenAI. En el escenario bajo, GPT-4 cuesta GBP 2 487 al año y DeBERTa GBP 13 862. En el escenario alto, GPT-4 asciende a GBP 115 958 y DeBERTa a GBP 48 968. Ada ajustado pasa de GBP 5 453 a GBP 7 162, por lo que los autores lo presentan como una alternativa eficiente cuando el uso es alto y se acepta menor precisión que DeBERTa.

## Qué demuestra y qué no demuestra

El trabajo demuestra un método reproducible para comparar alternativas técnicas con escenarios de costos operativos. También ilustra que el volumen modifica la decisión tecnológica.

No calcula flujos de caja incrementales de una empresa cliente. No estima VAN, TIR, relación beneficio-costo, periodo de recuperación ni ahorro laboral observado. La palabra “beneficio” se aproxima mediante desempeño predictivo y conveniencia operativa, no mediante beneficios monetizados. Por ello sirve como antecedente de selección tecnológica y costeo, pero no basta por sí solo para sustentar una evaluación financiera de inversión.

## Aplicación prudente al caso de expedientes técnicos

El antecedente aporta la lógica de comparar un sistema híbrido de IA, reglas determinísticas y revisión humana contra alternativas definidas. En una consultora de expedientes técnicos, la unidad de decisión debería ser la adopción del sistema y no la inteligencia artificial en abstracto. La medición debe separar costo inicial, costo operativo, tiempo humano de revisión, costo de retrabajo, calidad de detección y volumen procesado.

Los parámetros del artículo no se deben trasladar a Puno. Los costos de tokens, etiquetado, infraestructura, salarios, volumen y errores deben medirse o declararse como escenarios locales autorizados.

## Observación económica del docente

La propuesta puede presentarse como una **evaluación económico-financiera de un proyecto privado de inversión tecnológica** solo cuando se formule una inversión incremental con horizonte y flujo de caja. La estructura mínima es:

\[
FNI_t = B_t - C_t, \qquad VAN = -I_0 + \sum_{t=1}^{n}\frac{FNI_t}{(1+k)^t}.
\]

Aquí, \(I_0\) incluye desarrollo o configuración, integración, datos y reglas, capacitación y puesta en marcha. \(C_t\) incluye tokens o API, infraestructura, mantenimiento, actualización y revisión humana residual. \(B_t\) solo debe incluir valores monetarios defendibles, como capacidad reasignada a horas facturables, retrabajo evitado con evidencia o costos de error reducidos. Las horas ahorradas no equivalen automáticamente a un beneficio de caja.

La microeconomía complementa, pero no reemplaza, la evaluación de inversión. Puede modelar el proceso como una función de producción con trabajo humano, tecnología y calidad mínima, o como una función de costo:

\[
C(q,A)=CF_A+c_L L(q,A)+c_{API}x(q,A)+C_{rev}(q,A)+C_{err}(q,A),
\]

donde \(q\) es el volumen de documentos, \(A\) el arreglo tecnológico y \(C_{err}\) el costo esperado de errores. Este modelo ayuda a estimar costos unitarios y el punto de equilibrio de volumen. Con datos de un solo piloto, conviene tratarlo como especificación contable-operativa y no como una función econométrica tipo Cobb-Douglas que no podría estimarse con rigor.

## Recomendación de diseño para la candidata económica

Usar dos capas conectadas. Primero, un piloto pareado o de escenarios para estimar tiempos, revisión residual, errores y costos unitarios bajo revisión manual y bajo sistema híbrido. Segundo, un flujo de caja incremental para calcular VAN, TIR, relación beneficio-costo y sensibilidad frente al volumen, precio de tokens, tasa de descuento, costo laboral relevante, precisión y vida útil. Si la empresa no autoriza costos y volúmenes agregados, el resultado debe quedar como evaluación de escenarios, sin afirmar rentabilidad observada.
