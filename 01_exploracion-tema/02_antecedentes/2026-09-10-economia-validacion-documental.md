# Antecedentes priorizados para la extensión económica — validación documental híbrida Dhyrium

**Actualizado:** 2026-09-28  
**Estado:** evidencia exploratoria; no implica elección definitiva del tema ni traslado de bibliografía a `03_proyecto/`.  
**Perfil relacionado:** `00_gestion/perfiles/perfil-evaluacion-economica-validacion-documental-dhyrium.*`

**Exportación bibliográfica:** [RIS para Mendeley](referencias-economia-validacion-documental.ris) y [BibTeX exploratorio](referencias-economia-validacion-documental.bib). El RIS incluye notas sobre límites de transferencia; se deben conservar al clasificar las referencias en la biblioteca.

## Conclusión de esta actualización

La ruta con mejor respaldo no es afirmar que la IA produce ahorro, sino **evaluar la viabilidad económico-financiera de adoptar un sistema híbrido**: reglas determinísticas para verificaciones objetivas, IA para extracción y contraste semántico, y validación humana final con trazabilidad.

El antecedente internacional más próximo al problema es Dzhusupova (2023): desarrolla IA para control de calidad de planos de ingeniería en una empresa EPC, presenta un análisis costo-beneficio y discute escalamiento. No revisa expedientes técnicos peruanos ni usa la arquitectura propuesta para Dhyrium, pero es el referente principal para unir una revisión de ingeniería asistida por IA con horas de trabajo y evaluación económica.

## Criterio de priorización

Un antecedente se prioriza si aporta, al menos, dos de estos elementos: (a) revisión de información técnica o documental; (b) combinación IA/reglas/trazabilidad; (c) comparación contra proceso manual; (d) costos, beneficios o inversión; y (e) evaluación humana, calidad o riesgo. Los tamaños de efecto, precios, plazos de recuperación y resultados de otros países **no se trasladan** como parámetros de Dhyrium.

## Antecedentes internacionales prioritarios

| Prioridad | Fuente verificable | Qué estudia y método | Aporte transferible | Límite de transferencia |
|---:|---|---|---|---|
| 1 | Dzhusupova (2023), [*Using artificial intelligence to find design errors in the engineering drawings*](https://doi.org/10.1002/smr.2543) | Caso real en McDermott (EPC): modelo de aprendizaje profundo para control de calidad de diagramas P&ID; describe desarrollo, aplicación, análisis costo-beneficio y posible escalamiento. | Antecedente más cercano para vincular IA en revisión de ingeniería, reducción de horas de revisión y evaluación de inversión. Orienta a comparar el proceso actual con una alternativa asistida. | Planos P&ID y visión computacional; no expedientes técnicos, normativa peruana, LLM/RAG ni consultora pequeña. Sus resultados financieros no son parámetros locales. |
| 2 | Kuijper (2026), [*AI-assisted requirement traceability in Systems Engineering*](literatura/pdf/TKuijper_CME_MSc_thesis_report_PublicVersion.pdf) | Tesis de diseño científico sobre trazabilidad entre requisitos contractuales y documentos del contratista: LLM, marcado RASE, lógica descriptiva y grafo de conocimiento; evaluación de clasificación y grupo focal. | Es el antecedente técnico más próximo a una arquitectura trazable de requisitos-evidencia. Respalda métricas de precisión, recall, F1, usabilidad y revisión humana. | Caso único, documentos y contratos neerlandeses. El tiempo manual no fue medido con línea base precisa; su mención de ahorro no constituye evaluación económica observada. |
| 3 | Iwaszenko, Czaja y Kozłowski (2026), [*NLP System for Automation of Document Workflow in a Research and Development Organization—A Case Study*](https://doi.org/10.3390/app16094562) | Caso de flujo documental sensible: extracción, clasificación, procesamiento según tipo, generación de reporte y arquitectura local; plantea comparar costos de implementación con ahorro operativo proyectado. | Muy cercano al problema documental, a la confidencialidad y a separar carga manual, tiempo de proceso y costos del sistema. | Organización de I+D; el componente económico se basa en ahorro proyectado, no prueba de beneficios financieros de Dhyrium. |
| 4 | O’Connell et al. (2025), [*Cost–benefit analysis of deploying shallow, deep learning and generative models for legal text classification*](https://doi.org/10.1007/s10506-025-09484-4) | Compara desempeño y costos de preparación de datos, entrenamiento, alojamiento e inferencia en escenarios de uso bajo y alto. | Obliga a modelar el costo total de propiedad: anotación/verdad de referencia, cómputo, alojamiento, uso por volumen y calidad; permite analizar el intercambio precisión-costo. | Clasificación de cláusulas legales y tarifas de nube extranjeras; no monetiza ahorro de una consultora peruana. |
| 5 | Lee, Ji y Ostwald (2026), [*Automated compliance checking across the building lifecycle*](https://doi.org/10.1016/j.autcon.2026.106859) | Revisión sistemática de 88 estudios sobre comprobación automática: evolución desde reglas hacia ontologías, componentes semánticos, NLP y LLM. | Respalda técnicamente el enfoque híbrido, la necesidad de trazabilidad, reutilización de reglas y revalidación ante cambios. | Revisión de literatura, no evaluación de inversión ni evidencia peruana. |
| 6 | Brynjolfsson, Li y Raymond (2025), [*Generative AI at Work*](https://doi.org/10.1093/qje/qjae044) | Despliegue escalonado de asistente generativo en soporte; 5 172 agentes y productividad medida por incidencias resueltas por hora. | Justifica medir productividad en unidades de trabajo por hora y analizar diferencias por experiencia; apoya que la adopción debe evaluarse dentro de un flujo real. | Soporte al cliente, no revisión técnica; su efecto promedio no debe asumirse para Dhyrium. |
| 7 | Dell'Acqua et al. (2026), [*Navigating the Jagged Technological Frontier*](https://www.hbs.edu/ris/Publication%20Files/dell-acqua-et-al-2026-navigating-the-jagged-technological-frontier_5c589c8c-fbb5-458f-b285-c944746cd717.pdf) | Experimento de campo con 758 consultores BCG. Evalúa productividad y calidad en tareas dentro y fuera de la frontera de capacidad de IA. | Fundamenta el costo de la supervisión humana y de los errores: la IA no debe aprobar ni interpretar de forma autónoma casos complejos. Apoya probar cada regla y tarea dentro de un piloto. | Consultoría estratégica y GPT-4; no estima un VAN de implementación documental. |
| 8 | Sharp et al. (2021), [*Procedural Guide for System-Level Impact Evaluation of Industrial AI-Driven Technologies*](https://doi.org/10.1115/1.4053155) | Guía de evaluación de impacto de IA industrial mediante análisis de inversión basado en riesgo, simulación y costos/beneficios. | Aporta el enfoque de riesgo: el flujo económico debe incluir validación, errores, mantenimiento y escenarios, además de ahorros. | Manufactura y monitoreo de condición; no documenta un proceso administrativo. |
| 9 | Ouda y Haggag (2025), [*Cost-benefit analysis of automating modular construction manufacturing*](https://doi.org/10.3389/fbuil.2025.1713686) | Comparación cuantitativa de alternativas manual y automatizada; tiempo, mano de obra, equipos, energía, VAN, B/C, recuperación y sensibilidad. | Referencia de estructura para flujos incrementales y análisis de sensibilidad, no para resultados. | Automatización física de manufactura modular, con costos de capital muy distintos al software documental. |

## Antecedentes nacionales que complementan el caso

| Fuente verificable | Aporte al enfoque | Límite |
|---|---|---|
| Bermúdez Tamayo (2025), [*Piloto de validación y registro para la automatización en los gastos*](https://hdl.handle.net/20.500.12672/25650) | Piloto peruano con PDF/XML, reglas de validación y revisión humana. Es el antecedente nacional más próximo para operacionalizar tiempo, errores y trazabilidad de validación. | Comprobantes de pago; no evaluación económico-financiera de expedientes técnicos. |
| Jara Cruzado y Jara Cruzado (2025), [*Eficiencia de sistemas de gestión documental virtual y físico*](https://hdl.handle.net/20.500.13067/3846) | Comparación basada en 24 meses de registros documentales; respalda usar registros de proceso y no solo percepciones. | Superintendencia pública; no IA ni inversión empresarial. |
| Venero Rondón (2023), [*Optimización del trámite documentario basada en Lean Office*](https://hdl.handle.net/20.500.12920/13190) | Relaciona diagnóstico del proceso, tiempos, reprocesos y evaluación costo-beneficio de una mejora documental. | Ámbito municipal y solución no basada en IA. |
| Loyola Sosa y Ozejo Lapa (2024), [*Análisis y evaluación del costo-beneficio del desarrollo de un proyecto de vivienda multifamiliar con certificación EDGE*](http://hdl.handle.net/20.500.12404/27127) | Compara un proyecto sostenible ejecutado con una alternativa convencional construida teóricamente y utiliza flujo de caja, VAN y TIR. | Antecedente nacional metodológico y sectorial de construcción civil. No estudia IA, expedientes técnicos ni consultoría puneña; sus resultados no son parámetros transferibles. |
| Silva Zelada (2026), [*Implementación de una solución de inteligencia de negocios... Inversiones Pacífico WB SAC*](https://repositorio.uns.edu.pe/handle/20.500.14278/5374) | Diseño aplicado, pretest/postest y solución tecnológica en empresa peruana; es útil como formato de implementación y medición empresarial. | Business Intelligence en ventas; las cifras financieras atribuidas en resúmenes previos deben verificarse en el PDF antes de ser citadas. |

## Evidencia que se conserva solo como marco, no como antecedente directo

- Modelos de tareas, frontera estocástica de producción (SFA), CDM, robots industriales y concentración sectorial ayudan a explicar economía tecnológica, pero requieren datos de múltiples firmas, producción, capital y trabajo. **No son método adecuado** para un único caso de consultora ni para una muestra piloto de expedientes.
- Las estimaciones nacionales de eficiencia sectorial no pueden caracterizar a Dhyrium. Los valores de manufactura y comercio citados en revisiones provienen de análisis sectoriales y no de una consultora documental.
- Los planes de negocio de IA, tesis de automatización industrial o marketing digital pueden aportar la forma de un flujo de caja, pero no son evidencia del desempeño de validación documental. Solo se incluirán en la revisión final si se recupera el texto completo y se identifica su método y datos.
- La página comercial de AyP Digital se registra como señal de pertinencia sectorial peruana —arquitectura OCR/RAG/reglas/HITL—, pero no como antecedente empírico. Sus métricas de precisión, ahorro y retorno son afirmaciones del proveedor hasta contar con una evaluación independiente.

## Formulación y diseño que esta evidencia permite

**Título provisional recomendado (20 palabras):**

> **Viabilidad económico-financiera de la adopción de un sistema híbrido de inteligencia artificial para la trazabilidad documental en una consultora de Puno, 2026.**

**Pregunta orientadora:**

> ¿Cuál es la viabilidad económico-financiera, bajo escenarios de volumen documental, desempeño técnico y supervisión humana, de adoptar un sistema híbrido para la trazabilidad documental?

La unidad de análisis es el proceso de revisión documental de la consultora, no la productividad agregada de empresas peruanas. El diseño conserva dos componentes conectados:

1. **Piloto técnico pareado.** Sobre los mismos casos autorizados, comparar revisión manual, reglas determinísticas y sistema híbrido. Medir tiempo por caso, precisión, recall, F1, falsos positivos, falsos negativos y proporción de observaciones aceptadas por especialista.

2. **Evaluación económico-financiera de escenarios.** Construir flujos incrementales con datos agregados y autorizados. Los resultados técnicos alimentan el modelo; por ejemplo, el tiempo validado sirve para estimar horas liberadas y la tasa de falsos negativos para valorar riesgo, si existe evidencia de su costo.

## Estructura mínima del flujo económico

| Componente | Medición requerida | Regla de integridad |
|---|---|---|
| Inversión inicial | Diagnóstico, digitalización/OCR, preparación de datos, reglas, configuración, pruebas, capacitación e integración. | Registrar costo observado o banda autorizada; no importar precios extranjeros como costo local. |
| Costos recurrentes | Licencias/API o infraestructura, mantenimiento, actualización normativa, seguridad, revisión humana y correcciones. | Incluir el trabajo humano residual; no tratarlo como costo cero. |
| Beneficios | Horas validadas liberadas valorizadas; retrabajo evitado solo con causa y tiempo documentados; capacidad facturable solo si se materializa. | No monetizar arbitrajes, errores o ingresos hipotéticos sin frecuencia, costo y trazabilidad. |
| Riesgos | Falsos positivos, falsos negativos, indisponibilidad, cambios normativos, confidencialidad y dependencia de proveedor. | Usar escenarios y sensibilidad; no afirmar que la IA elimina responsabilidad técnica o legal. |

Los indicadores serán costo total de propiedad, flujo incremental, VAN, B/C, periodo de recuperación y punto de equilibrio por volumen anual. TIR solo se reportará si los flujos son convencionales y la tasa de descuento está autorizada. Como indicador complementario, puede calcularse costo por hallazgo aceptado si se define previamente qué observación constituye un hallazgo válido.

## Condiciones y próximos datos

La investigación solo podrá reportar una viabilidad observada si se autoriza el acceso a datos agregados de volumen, tiempos, costo-hora, costos tecnológicos y resultado del piloto. Mientras falten esos insumos, el resultado será una evaluación de escenarios, no una afirmación de ahorro, efecto causal, rentabilidad ni recuperación observada.

Se requiere antes de ejecutar:

1. autorización escrita y protocolo de confidencialidad;
2. componente documental delimitado, 15--30 reglas objetivas y fuentes normativas versionadas;
3. 20--40 casos autorizados con verdad de referencia de especialista;
4. registro pareado de tiempos manuales y asistidos; y
5. costos agregados o bandas de inversión, operación y mantenimiento, volumen anual y tasa de descuento aplicable.

## Control de referencias

Las fuentes listadas arriba tienen enlace verificable al 2026-09-28. Antes de pasar cualquiera a `03_proyecto/referencias.bib`, se debe leer el texto completo, confirmar autoría, edición, páginas útiles y límites metodológicos. No se incorporan las cifras de VAN, TIR, ROI o B/C atribuidas sin enlace individual y comprobación en el documento fuente.
