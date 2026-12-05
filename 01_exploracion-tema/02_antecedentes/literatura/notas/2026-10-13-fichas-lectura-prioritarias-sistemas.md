# Fichas de lectura prioritarias para el perfil de Sistemas

**Fecha de elaboración** 2026-10-13  
**Uso** exploración y redacción preliminar del perfil. Estas fichas no trasladan referencias a `03_proyecto/referencias.bib` ni sustituyen la lectura integral antes de citar resultados.

## Criterio de uso

Un antecedente directo debe aportar revisión de requisitos o documentos, reglas ejecutables, evidencia trazable, evaluación frente a referencia humana o indicadores de eficiencia. Los estudios de BIM, contratos y otros dominios se usan por su transferencia metodológica y no como evidencia de efecto en una consultora de Puno.

## Ficha I1 Lee, Ji y Ostwald, 2026

**Referencia de trabajo** Lee, J. H., Ji, Y. y Ostwald, M. J. Automated compliance checking across the building lifecycle. Automation in Construction, 185, 106859. DOI 10.1016/j.autcon.2026.106859.

**Archivo revisado** `pdf/Automated compliance checking across the building lifecycle Systematic and semantic review integrating PRISMA and deep search.pdf`.

**Tipo y contexto** revisión sistemática y semántica de 88 estudios publicados entre 2020 y mediados de 2025 sobre comprobación automática de cumplimiento en el ciclo de vida de edificaciones.

**Método e indicadores** clasifica las investigaciones según estrategia computacional y etapa del ciclo de vida. Distingue interpretación de requisitos, comprobación de modelos y sistemas integrados. No aporta un tamaño de efecto local.

**Hallazgo verificable** el campo ha evolucionado desde reglas y ontologías hacia flujos híbridos que combinan representaciones estructuradas con aprendizaje automático y LLM. Los autores recomiendan conservar vínculos trazables entre texto fuente, regla ejecutable, dato evaluado y salida, además de revisión humana para la transformación de texto a regla. Véanse las conclusiones en la página 16 del artículo.

**Límite** la mayoría de estudios revisados trabaja con BIM, IFC, reglamentos o modelos de construcción. No prueba resultados sobre expedientes técnicos peruanos ni sobre archivos confidenciales de consultoría.

**Uso preciso** sustentar la arquitectura conceptual de cuatro etapas para el perfil, preparación de datos, ejecución de reglas, reporte de hallazgos y retroalimentación humana.

## Ficha I2 Kuijper, 2026

**Referencia de trabajo** Kuijper, T. AI-assisted requirement traceability in Systems Engineering. Tesis de maestría, TU Delft, 2026.

**Archivo revisado** `pdf/TKuijper_CME_MSc_thesis_report_PublicVersion.pdf`.

**Tipo y contexto** Diseño de Ciencia aplicado a requisitos de proceso y documentos de contratista en proyectos de construcción neerlandeses.

**Método e indicadores** diseña iterativamente un prototipo que combina LLM, marcado RASE, lógica descriptiva y grafo de conocimiento. Evalúa precisión, recall, F1, exactitud y realimenta el diseño con especialistas y grupo focal.

**Hallazgo verificable** en la cuarta iteración del caso de prueba reporta exactitud de 0.968, precisión de 1.000, recall de 0.966 y F1 de 0.983. La evidencia de cada enlace conserva cita, capítulo y confianza. El propio autor advierte que no siempre se ubicó la página concreta y que el sistema puede confundir ausencia de evidencia con evidencia de ausencia. Véanse las páginas 99 y 103 a 105 de la tesis.

**Límite** se trata de un caso de prueba único, con documentos y requisitos distintos a los de Dhyrium. Sus métricas no deben plantearse como resultado esperado ni tamaño de efecto de la tesis propuesta.

**Uso preciso** definir la ficha de hallazgo de Dhyrium con regla, versión, caso, archivo, metadato o cita de evidencia, resultado, responsable humano y decisión final.

## Ficha I3 Alturayeif, Ahmad y Hassine, 2026

**Referencia de trabajo** Alturayeif, N., Ahmad, I. y Hassine, J. TraceLLM. Requirements Engineering, 31, artículo 6. DOI 10.1007/s00766-026-00460-1.

**Archivo revisado** `pdf/TraceLLM.pdf`.

**Tipo y contexto** evaluación experimental de trazabilidad de requisitos de software sobre cuatro conjuntos de referencia pertenecientes a dominios de software, salud y regulación.

**Método e indicadores** compara variantes de prompts zero shot y few shot en modelos LLM. Usa precisión, recall, F1 y F2 con repetición de experimentos.

**Hallazgo verificable** los autores privilegian F2 cuando recuperar enlaces relevantes resulta más importante que filtrar alertas adicionales. También sostienen que el resultado exige validación humana, pues los falsos positivos deben revisarse y la calidad no permite una trazabilidad totalmente automática en contextos críticos. Véanse las páginas 36 a 40.

**Límite** trata enlaces de requisitos de software y no expedientes técnicos. Los prompts son sensibles al conjunto de datos, la redacción y los ejemplos disponibles.

**Uso preciso** justificar precisión, recall y F1 como indicadores centrales. F2 solo debe emplearse si el especialista demuestra que omitir una inconsistencia resulta más costoso que revisar una alerta adicional.

## Ficha I4 Zheng et al., 2025

**Referencia de trabajo** Zheng, C., Wong, S., Su, X., Tang, Y., Nawaz, A. y Kassem, M. Automating construction contract review using knowledge graph-enhanced large language models. Automation in Construction, 175, 106179. DOI 10.1016/j.autcon.2025.106179.

**Archivo revisado** `pdf/Automating Construction Contract Review Using Knowledge Graph-Enhanced Large Language Models.pdf`.

**Tipo y contexto** estudio de caso de revisión de riesgos en contratos internacionales EPC.

**Método e indicadores** compara LLM sin recuperación, LLM con base vectorial y LLM apoyado en un grafo de conocimiento contractual. Usa etiqueta de riesgo, F1 macro y evaluación experta de la calidad del resumen.

**Hallazgo verificable** sobre 18 cláusulas anotadas, la alternativa con grafo de conocimiento obtiene para GPT-4o 71.1 por ciento en evaluación de riesgo y 84.4 por ciento en calidad de resumen, por encima de las alternativas sin conocimiento explícito. Los autores señalan que construir y mantener el grafo aún demanda validación humana y recursos especializados. Véanse las páginas 20, 24 y 29.

**Límite** el tamaño del caso es reducido y el objeto son cláusulas contractuales, no archivos de expedientes. La construcción de un grafo no es viable como requisito del primer piloto Dhyrium.

**Uso preciso** sostener que la trazabilidad debe conservar conocimiento explícito y evidencia recuperable. No usar como justificación para implementar GraphRAG en la primera versión.

## Ficha I5 Iwaszenko, Czaja y Kozłowski, 2026

**Referencia de trabajo** Iwaszenko, S., Czaja, S. y Kozłowski, A. NLP System for Automation of Document Workflow in a Research and Development Organization. Applied Sciences, 16, 4562. DOI 10.3390/app16094562.

**Archivo revisado** `pdf/NLP System for Automation of Document Workflow in a Research and Development Organization—A Case Study.pdf`.

**Tipo y contexto** caso de implementación de un sistema local de procesamiento documental en una organización de investigación y desarrollo con información sensible.

**Método e indicadores** desarrolla un flujo con extracción de texto, clasificación, ruteo, procesamiento por tipo documental y generación de reporte. Evalúa doce modelos locales en documentos conocidos y fuera de distribución.

**Hallazgo verificable** el modelo de 70 mil millones de parámetros alcanza 97.3 por ciento de exactitud en documentos conocidos y 94.3 por ciento ante documentos no clasificados. Modelos menores lograron resultados próximos con menos de la mitad del tiempo de procesamiento. El estudio aclara que sus ahorros de tres a seis horas semanales son proyecciones y requieren A/B en operación. Véanse la página 1 y las conclusiones en la página 27.

**Límite** su variable principal es clasificación documental y no validación de consistencia. La organización y el entorno tecnológico difieren de una consultora peruana.

**Uso preciso** justificar la minimización de datos, la arquitectura local o controlada cuando exista información sensible y la necesidad de una comparación pareada antes de afirmar eficiencia.

## Ficha N1 Alcántara López, 2021

**Referencia de trabajo** Alcántara López, S. A. Sistema web en el proceso de gestión documental de expedientes técnicos para la Sub Gerencia de Estudios Definitivos del Gobierno Regional La Libertad. Tesis de pregrado, Universidad César Vallejo, 2021. Handle 20.500.12692/83242.

**Estado de archivo** restringido. El PDF disponible tiene ocho páginas de portada e índices, pero no contiene metodología, resultados ni conclusiones. Se conserva solo para identificar el antecedente y su contexto, no para extraer resultados.

**Evidencia verificable disponible** la tabla de contenido identifica un diseño preexperimental, secciones de variable, población, instrumentos, resultados y prueba T de Student. El registro ALICIA informa evaluación de series documentales transferidas y valoradas durante 15 días.

**Uso provisional** antecedente nacional más próximo por dominio de gestión documental de expedientes técnicos. No citar porcentajes ni resultados hasta recuperar y revisar el documento completo.

**Pendiente** descargar el archivo completo `Alcantara_LSA.pdf` desde el repositorio UCV mediante navegador autenticado o solicitarlo a biblioteca o autor.

## Ficha N2 Cabrera Chávarri, 2023

**Referencia de trabajo** Cabrera Chávarri, E. M. Automatización de procesos en las fases de diseño y documentación de expedientes técnicos utilizando la metodología VDC/BIM y la programación visual. Tesis de pregrado, Universidad Nacional de Cajamarca, 2023. Handle 20.500.14074/5923.

**Archivo revisado** `pdf/tesis/Tesis - Cabrera Chávarri, Elmer Mesias.pdf`.

**Tipo y contexto** estudio aplicado sobre el expediente técnico de la Aldea Infantil San Antonio de Cajamarca. Automatiza fases de diseño y documentación mediante VDC/BIM, Revit y Dynamo.

**Método e indicadores** modela especialidades, revisa incompatibilidades de diseño, compara metrados y analiza variaciones de costo entre el expediente tradicional y el resultado con VDC/BIM. La unidad técnica comprende 1,255 partidas y las especialidades de arquitectura, estructuras e instalaciones.

**Hallazgo verificable** identifica ocho incompatibilidades de diseño entre arquitectura, instalaciones eléctricas e instalaciones sanitarias. Reporta una diferencia de 2.13 por ciento en el costo directo al comparar el presupuesto tradicional con la alternativa VDC/BIM y programación visual. Véanse el resumen en la página xiv, el análisis de resultados en las páginas 81 a 98 y las conclusiones en la página 99.

**Límite** el objeto es el modelo BIM, los metrados y las incompatibilidades geométricas. No evalúa archivos, metadatos, reglas documentales ni un proceso de revisión de consultora.

**Uso preciso** antecedente nacional de factibilidad de automatización aplicada a expedientes técnicos. Permite justificar que la automatización debe acotarse a verificaciones observables y que sus hallazgos deben conservar la especialidad y el elemento de origen.

## Ficha N3 Huaman Tapia y Salinas Piña, 2022

**Referencia de trabajo** Huaman Tapia, G. Y. y Salinas Piña, L. P. Propuesta de gestión de la información para mejorar la eficiencia en la formulación de los expedientes técnicos en una unidad ejecutora de la administración pública. Tesis de pregrado, Universidad San Ignacio de Loyola, 2022. Handle 20.500.14005/13225.

**Archivo revisado** `pdf/tesis/2022_Huaman Tapia.pdf`.

**Tipo y contexto** propuesta de sistema de gestión de información para el área de formulación de una unidad ejecutora pública vinculada a proyectos de siembra y cosecha de agua.

**Método e indicadores** levanta procesos AS IS y TO BE, aplica encuestas, diseña una interfaz y simula el proceso con Arena. Considera muestras probabilísticas para CUI, personal y solicitudes de financiamiento. Para los expedientes usa una muestra de 38 CUI.

**Hallazgo verificable** su simulación estima que las horas hombre podrían pasar de 2,355 a 1,716 y el tiempo de aprobación de diez a siete meses. También proyecta una reducción de costo de formulación. Véanse el resumen en la página xi, el diseño metodológico en las páginas 30 a 53, los resultados de simulación en las páginas 99 a 125 y las conclusiones en las páginas 127 y 128.

**Límite** los resultados económicos y de tiempo proceden de la simulación de una propuesta SIGIS. No constituyen una medición pretest y postest de implementación real ni un parámetro transferible a Dhyrium.

**Uso preciso** fundamentar el problema de disponibilidad y flujo de información, el levantamiento AS IS y TO BE y el registro de horas. No trasladar sus porcentajes de ahorro al proyecto propuesto.

## Ficha N4 Ballena Rodríguez, 2020

**Referencia de trabajo** Ballena Rodríguez, H. M. Factores determinantes de la calidad del expediente técnico del Programa Nacional de Saneamiento Urbano, Perú 2017-2019. Tesis de maestría, Universidad César Vallejo, 2020. Handle 20.500.12692/48602.

**Archivo revisado** `pdf/nacionales/Ballena_2020_calidad_expediente_tecnico.pdf`.

**Tipo y contexto** estudio cuantitativo, no experimental y longitudinal sobre expedientes técnicos evaluados en el Programa Nacional de Saneamiento Urbano.

**Método e indicadores** usa análisis documental y regresión logística sobre las 113 fichas de evaluación técnica del periodo 2017 a 2019. Las fichas fueron calificadas por especialistas y sometidas a juicio de tres expertos.

**Hallazgo verificable** el estudio identifica predominio de factores técnicos en la calidad de expedientes. Entre los indicadores técnicos destaca el plano técnico de saneamiento, mientras que en la dimensión de gestión identifica la documentación y certificaciones asociadas. Véanse el resumen en la página ix, el método en la página 22 y los resultados en las páginas 25 a 38.

**Límite** no implementa un sistema de validación ni mide automatización. Su contexto institucional y sectorial es distinto al de una consultora.

**Uso preciso** justificar que los componentes documentales y técnicos de un expediente pueden evaluarse mediante fichas expertas. No inferir que una regla automatizada equivale a calidad integral del expediente.

## Ficha N5 Cutipa Quispe, 2025

**Referencia de trabajo** Cutipa Quispe, A. J. Evaluación de implementación BIM para optimizar la elaboración del expediente técnico. Tesis de pregrado, Universidad Nacional del Altiplano, 2025. Handle 20.500.14082/25244.

**Archivo revisado** `pdf/nacionales/Cutipa_2025_BIM_expediente_Juliaca.pdf`.

**Tipo y contexto** estudio local aplicado a un proyecto educativo de Juliaca. Evalúa uso de un Plan de Ejecución BIM y herramientas BIM frente a métodos convencionales.

**Método e indicadores** compara detección de interferencias y estimación de costos en tres muestras representativas del expediente. Revisa información, nomenclaturas, coordinación entre especialidades, metrados e incompatibilidades.

**Hallazgo verificable** el resumen informa 379.49 por ciento más interferencias detectadas con BIM frente al método convencional y una reducción media de 1.19 por ciento en la estimación de costos. El documento incluye criterios de gestión de información y estandarización de nomenclaturas en la tabla 27. Véanse las páginas 23, 151 y 228 a 231.

**Límite** la unidad observada es el modelo BIM y sus interferencias, no el flujo documental de una consultora. Las cifras no deben transferirse a la hipótesis ni al análisis económico de Dhyrium.

**Uso preciso** aportar contexto local de Puno y ejemplos de verificación de información y nomenclatura. Debe citarse como antecedente contextual, no como antecedente directo de Ingeniería de Sistemas.

## Ficha I6 Zheng et al., 2022

**Referencia de trabajo** Zheng, Z., Zhou, Y. C., Lu, X. Z. y Lin, J. R. Knowledge-Informed Semantic Alignment and Rule Interpretation for Automated Compliance Checking. Automation in Construction, 2022. DOI 10.1016/j.autcon.2022.104524.

**Archivo revisado** `pdf/2022-08-03-knowledge-informed-semantic-alignment-and-rule-interpretation-for-ACC.pdf`.

**Tipo y contexto** propone un marco de comprobación automática para reglamentos de construcción. Combina conocimiento de dominio, alineamiento semántico de términos, interpretación de reglas y consultas SPARQL sobre datos estructurados.

**Método e indicadores** evalúa el alineamiento y la resolución de conflictos semánticos frente a una referencia de expertos. El artículo reporta 90.1 por ciento de exactitud en esa tarea y una interpretación de reglas superior a cinco veces la velocidad de la revisión manual experta, dentro de su dominio y conjunto de datos.

**Hallazgo verificable** la conclusión organiza el proceso en modelado de conocimiento, preparación del modelo, interpretación de reglas y ejecución de comprobaciones. Reconoce límites para reglas existenciales, espaciales, geométricas y referencias fuera del texto principal de la norma.

**Límite** trabaja con normativa constructiva y datos estructurados, no con expedientes técnicos peruanos ni con archivos internos de una consultora. Sus porcentajes no son una meta ni un tamaño de efecto transferible.

**Uso preciso** respaldar un diccionario controlado de términos, códigos y equivalencias cuando resulte necesario. La primera versión no requiere ontología ni SPARQL. Cada regla debe conservar fuente, versión, dato requerido y evidencia del resultado.

## Ficha I7 Zhang et al., 2023

**Referencia de trabajo** Zhang, Z., Nisbet, N., Ma, L. y Broyd, T. Capabilities of rule representations for automated compliance checking in healthcare buildings. Automation in Construction, 2023. DOI 10.1016/j.autcon.2022.104688.

**Archivo revisado** `pdf/Capabilities of rule representations for automated compliance checking in healthcare buildings Zijing Zhang.pdf`.

**Tipo y contexto** analiza la representación de reglas en seis reglamentos de edificios de salud. Su procedimiento identifica capacidades necesarias para expresar y ejecutar requisitos de cumplimiento.

**Método e indicadores** aplica un análisis inductivo de reglas y propone una lista de comprobación. Identifica dieciocho capacidades, dieciséis consideradas esenciales y dos deseables. La conclusión advierte que el listado puede requerir revisión de expertos y refinamiento en otros dominios.

**Hallazgo verificable** el estudio muestra que una regla ejecutable debe describir más que una condición final. También requiere datos, relaciones, aplicabilidad y una forma de expresar el resultado de la comprobación.

**Límite** la taxonomía proviene de regulación sanitaria para edificios. No se puede declarar universal ni trasladar sin contraste al flujo documental de ASITEC.

**Uso preciso** construir una hoja de especificación de regla antes de programar. La hoja propuesta para el piloto incluirá identificador, fuente y versión, datos de entrada, condición verificable, aplicabilidad, resultado esperado, evidencia, excepción, responsable y decisión humana final.

## Ficha I8 Beach et al., 2024

**Referencia de trabajo** Beach, T., Yeung, J., Nisbet, N. y Rezgui, Y. Digital approaches to construction compliance checking: Validating the suitability of an ecosystem approach to compliance checking. Advanced Engineering Informatics, 2024. DOI 10.1016/j.aei.2023.102288.

**Archivo revisado** `pdf/Digital approaches to construction compliance checking Validating the suitability of an ecosystem approach to compliance checking Thomas Beach.pdf`.

**Tipo y contexto** diseña y valida un ecosistema de servicios de comprobación digital con interfaces abiertas. Lo contrasta con una revisión manual de un edificio de prueba y consulta a participantes del sector construcción del Reino Unido.

**Método e indicadores** separa el servicio de documentos, el motor de reglas, el servicio de resultados y la intervención humana. Entre sus requisitos explícitos se encuentra conservar una pista de auditoría que vincule cada decisión con la cláusula, el servicio ejecutor y la forma en que se localizó el dato.

**Hallazgo verificable** la validación muestra que una arquitectura distribuida puede ejecutar comprobaciones y mantener resultados rastreables. El artículo señala que la estandarización de datos, la consistencia entre servicios y el acceso diferenciado a resultados son condiciones relevantes para su adopción.

**Límite** su demostrador opera sobre regulación y modelos de construcción del Reino Unido. No justifica implementar microservicios, BIM ni un ecosistema completo para el piloto de Dhyrium.

**Uso preciso** definir una arquitectura mínima separada en ingreso de datos, catálogo versionado de reglas, ejecución, registro de hallazgos y reporte. La trazabilidad debe registrar archivo o metadato fuente, regla aplicada, versión, resultado y revisión humana.

## Ficha I9 Nuyts et al., 2024

**Referencia de trabajo** Nuyts, E., Bonduel, M. y Verstraeten, R. Comparative analysis of approaches for automated compliance checking of construction data. Advanced Engineering Informatics, 2024. DOI 10.1016/j.aei.2024.102443.

**Archivo revisado** `pdf/Comparative analysis of approaches for automated compliance checking of construction data.pdf`.

**Tipo y contexto** compara ocho enfoques de comprobación automática, entre ellos comprobadores de modelos, IDS, JSON Schema, XSD, OWL, SWRL, SPARQL y SHACL. Usa requisitos de accesibilidad y datos estructurados para hacer comparables las pruebas.

**Método e indicadores** clasifica los requisitos en disponibilidad de información, valor, relación, operación matemática y condición. También compara la calidad y estandarización de las salidas de validación.

**Hallazgo verificable** ningún enfoque debe elegirse solo por su capacidad expresiva. JSON Schema cubre bien estructuras y valores dentro de un documento, pero presenta límites para referencias entre objetos. Los enfoques de datos enlazados pueden expresar relaciones más complejas, a cambio de mayor complejidad de implementación.

**Límite** las comparaciones se hicieron con datos de construcción estructurados. No prueban que RDF, SHACL u ontologías sean necesarios para una revisión documental de expedientes.

**Uso preciso** clasificar cada regla propuesta antes de codificarla. El piloto debe iniciar con disponibilidad, nomenclatura, tipo, código, fecha, versión y relaciones explícitas. Las reglas geométricas, matemáticas, semánticas o que requieran interpretación quedan fuera mientras no existan datos y referencia experta suficientes.

## Ficha I10 Zou et al., 2023

**Referencia de trabajo** Zou, Y., Guo, B. H. W., Papadonikolaki, E., Dimyadi, J. y Hou, L. Lessons Learned on Adopting Automated Compliance Checking in AEC Industry: A Global Study. Journal of Management in Engineering, 2023. DOI 10.1061/JMENEA.MEENG-5051.

**Archivo revisado** `pdf/2023-JME-LessonsLearnedonAdoptingAutomatedCompliance1CheckinginAECIndustry-AGlobalStudy_Zou.pdf`.

**Tipo y contexto** estudio cualitativo multicaso sobre adopción de comprobación automática en ocho países. Realiza dieciocho entrevistas semiestructuradas con veinte especialistas y analiza documentos complementarios de los casos.

**Método e indicadores** codifica el material de campo y desarrolla modelos de relación entre factores de adopción. Identifica doce variables, entre ellas integración tecnológica, estándares de información, interpretación uniforme, capacitación, participación de interesados, pilotos, beneficios tangibles y resistencia humana.

**Hallazgo verificable** el estudio concluye que los pilotos y casos de uso permiten demostrar beneficios, generar confianza y mejorar la adopción. También advierte que no existe un sistema de comprobación automática ampliamente adoptado en todo el sector de construcción.

**Límite** los casos son internacionales y están condicionados por BIM, marcos regulatorios y políticas nacionales. No mide el efecto de un validador documental en una consultora peruana.

**Uso preciso** incorporar una breve inducción al especialista, una sesión de validación de reglas y un cierre de retroalimentación sobre utilidad, claridad de alertas y carga adicional. La tesis medirá eficiencia, no adopción organizacional plena.

## Ficha I11 Kruiper et al., 2024

**Referencia de trabajo** Kruiper, R., Kumar, B., Watson, R., Sadeghineko, F., Gray, A. y Konstas, I. A platform-based Natural Language processing-driven strategy for digitalising regulatory compliance processes for the built environment. Advanced Engineering Informatics, 2024. DOI 10.1016/j.aei.2024.102653.

**Archivo revisado** `pdf/A platform-based Natural Language processing-driven strategy for digitalising regulatory compliance processes for the built environment.pdf`.

**Tipo y contexto** presenta la plataforma i-ReC para digitalización de regulación, recuperación semántica, vocabularios de dominio y comprobación de requisitos. La investigación trabaja con un corpus de 420 documentos regulatorios del Reino Unido para validar su motor de búsqueda semántica.

**Método e indicadores** contrasta su buscador con motores comparables en escenarios de consulta. Discute la extracción de requisitos, ambigüedad, términos inconsistentes, contradicciones, expresiones de varias palabras y trazabilidad de procedencia en un grafo de conocimiento.

**Hallazgo verificable** los autores sostienen que algunos requisitos no pueden transformarse de forma responsable en reglas procesables y deben mantenerse bajo juicio experto. Señalan también que los textos regulatorios cambian y requieren control de versiones, mientras que licencias y formatos PDF heterogéneos restringen la automatización.

**Límite** es una plataforma amplia centrada en regulación británica. No valida un flujo documental de expedientes ni demuestra que el uso de PLN o grafos sea necesario en la primera versión de Dhyrium.

**Uso preciso** convertir cada regla en un objeto versionado y humano interpretable. Si una fuente cambia, la regla queda pendiente de revisión y no debe ejecutarse como vigente hasta que el especialista la confirme.

## Ficha I12 Pauwels, van den Bersselaar y Verhelst, 2024

**Referencia de trabajo** Pauwels, P., van den Bersselaar, E. y Verhelst, L. Validation of technical requirements for a BIM model using semantic web technologies. Advanced Engineering Informatics, 2024. DOI 10.1016/j.aei.2024.102426.

**Archivo revisado** `pdf/Validation of technical requirements for a BIM model using semantic web technologies.pdf`.

**Tipo y contexto** desarrolla un prototipo descentralizado de validación semántica para modelos BIM. Incluye clasificación de tipos de regla, preparación de datos, ejecución y reporte de resultados en tres casos de uso.

**Método e indicadores** combina OWL, SHACL y preprocesamiento geométrico. El artículo informa que 66 por ciento de un documento de requisitos legible por personas puede validarse automáticamente en su caso de aplicación.

**Hallazgo verificable** el reporte de una violación debe ofrecer como mínimo el identificador de la regla y una explicación textual. Los autores resaltan que un reporte técnico bruto no resulta adecuado para el usuario final y proponen una presentación comprensible con vínculo al objeto o dato que originó el hallazgo.

**Límite** el resultado corresponde a un prototipo BIM con requisitos técnicos y no se traslada como expectativa cuantitativa para documentos de ASITEC. Las reglas geométricas exigen preparación de datos y complejidad que el piloto no necesita.

**Uso preciso** definir el formato mínimo de hallazgo de Dhyrium. Cada alerta mostrará identificador y versión de regla, descripción clara, archivo o metadato observado, valor esperado, valor encontrado, evidencia y decisión del especialista.

## Ficha I13 Amor y Dimyadi, 2021

**Referencia de trabajo** Amor, R. y Dimyadi, J. The Promise of Automated Compliance Checking. Developments in the Built Environment, 2021. DOI 10.1016/j.dibe.2020.100039.

**Archivo revisado** `pdf/The_Promise_of_Automated_Compliance_Checking.pdf`.

**Tipo y contexto** revisión de la evolución de la comprobación automática en construcción. Integra las dificultades de disponer información digital, formalizar disposiciones normativas y ejecutar reglas computables.

**Método e indicadores** revisa implementaciones y tecnologías de representación del conocimiento, modelos de información y motores de proceso. No presenta una evaluación experimental comparable con el piloto propuesto.

**Hallazgo verificable** identifica la calidad y completitud de los datos como una restricción persistente. También reconoce que la traducción humana de requisitos a reglas necesita control de calidad, y que la disponibilidad de información no garantiza por sí sola una comprobación confiable.

**Límite** es una revisión de alcance amplio y antecedente conceptual. No ofrece una medida de eficiencia para expedientes técnicos de Puno ni una receta tecnológica que deba reproducirse.

**Uso preciso** justificar una etapa previa de control de entradas y una validación experta de las reglas antes de medir el sistema. La ausencia de datos requeridos debe registrarse como resultado verificable, no ocultarse ni interpretarse como conformidad.

## Ficha I14 Tang et al., 2026

**Referencia de trabajo** Tang, Y., Zheng, C., Kassem, M., Xie, X. y Su, X. Bridging the research-practice gap in construction contract management with NLP and LLMs. Automation in Construction, 2026. DOI 10.1016/j.autcon.2025.106614.

**Archivo revisado** `pdf/986081563-Bridging-the-research-practice-gap-in-construction-contract-management-with-NLP-and-LLMs.pdf`.

**Tipo y contexto** estudio de métodos mixtos sobre uso de PLN y LLM en gestión de contratos de construcción. Combina revisión de literatura con dos rondas de entrevistas a especialistas de la práctica para identificar tareas, problemas y brechas de aplicación.

**Método e indicadores** identifica veinticuatro tareas de gestión contractual y compara la cobertura de la literatura disponible. Examina el ajuste entre características de una tarea y alternativas técnicas, tales como métodos basados en reglas, aprendizaje supervisado, aprendizaje en contexto, ajuste fino o recuperación aumentada.

**Hallazgo verificable** encuentra que buena parte de los trabajos se mantiene en prueba de concepto y que existe desconexión entre problemas investigados y necesidades operativas. También advierte dos riesgos opuestos, el temor a reemplazo total y la confianza excesiva en IA, y plantea que el experto debe complementar al sistema en tareas no estructuradas.

**Límite** estudia contratos de construcción, no expedientes técnicos, y no prueba un sistema local de revisión documental. Sus recomendaciones sobre LLM no justifican exponer información interna de ASITEC ni incorporarla a la variable principal.

**Uso preciso** antes de automatizar, levantar con el especialista las tareas repetitivas, el tiempo requerido, los errores frecuentes y la consecuencia de cada error. Solo se seleccionarán tareas que tengan criterio objetivo, fuente disponible y decisión humana claramente definida.

## Ficha I15 O’Connell et al., 2025

**Referencia de trabajo** O’Connell, E., Duffy, W., McCarroll, N., Sloan, K., Curran, K., McNamee, E., Clist, A. y Brammer, A. Cost-benefit analysis of deploying shallow, deep learning and generative models for legal text classification. Artificial Intelligence and Law, 2025. DOI 10.1007/s10506-025-09484-4.

**Archivo revisado** `pdf/Cost–benefit analysis of deploying shallow, deep learning and generative models for legal text classification.pdf`.

**Tipo y contexto** compara modelos de clasificación de cláusulas legales. Contrasta clasificación cero ejemplos con GPT-4 frente a modelos entrenados con datos de dominio y añade un análisis de costos operativos en escenarios de uso bajo y alto.

**Método e indicadores** utiliza el conjunto CUAD-SL y mide exactitud de clasificación. El mejor modelo DeBERTa ajustado al dominio alcanzó 87.8 por ciento, mientras GPT-4 con indicaciones de cero ejemplos alcanzó 67.2 por ciento en esa tarea particular.

**Hallazgo verificable** los modelos generativos de propósito general no muestran confiabilidad suficiente para clasificación especializada sin ejemplos o datos de dominio. Los autores señalan aleatoriedad y alucinaciones como límites para emplearlos como clasificadores robustos y sugieren mantener a expertos en el ciclo cuando se usen ejemplos representativos.

**Límite** trabaja con cláusulas legales en inglés y un conjunto de datos externo. No permite inferir desempeño, costos ni conveniencia de modelos para los expedientes de la consultora.

**Uso preciso** mantener la primera versión en reglas deterministas. Si después se autoriza un módulo de clasificación o extracción, se evaluará por separado contra una referencia humana, con costo de operación, precisión, exhaustividad y trazabilidad de cada salida.

## Ficha I16 Xia et al., prepublicación

**Referencia de trabajo** Xia, H., Chen, Y., Qi, X. y Wang, Y. Benchmarking International Construction Contract Knowledge of Large Language Models. Prepublicación disponible en SSRN, sin revisión por pares indicada en el archivo consultado.

**Archivo revisado** `pdf/Benchmarking international construction contract knowledge of large language models.pdf`.

**Tipo y contexto** propone una prueba de conocimientos sobre contratos internacionales de construcción. Evalúa memoria, comprensión y aplicación en catorce modelos de lenguaje mediante 1,131 preguntas sobre contratos FIDIC.

**Método e indicadores** combina medidas automáticas y evaluación humana de relevancia, profesionalismo, exactitud, completitud, referencias y claridad. Compara indicaciones cero, una y tres demostraciones.

**Hallazgo verificable** el estudio informa que los efectos de pocos ejemplos sobre la exactitud son inconsistentes. Los modelos muestran buena relevancia, profesionalismo y claridad, pero deficiencias en exactitud, completitud y referencias, sobre todo en terminología y detalles específicos.

**Límite** es una prepublicación sin revisión por pares según el propio documento y se limita a contratos FIDIC. Sus resultados se usan solo como señal metodológica, no como antecedente decisivo ni evidencia de eficacia.

**Uso preciso** reforzar el requisito de que una alerta del sistema se vincule con dato observable y regla versionada. Una respuesta fluida o profesional no equivale a una verificación correcta.

## Ficha I17 Wong et al., manuscrito de trabajo

**Referencia de trabajo** Wong, S., Zheng, C., Su, X. y Tang, Y. Construction contract risk identification based on knowledge-augmented language model. Manuscrito de trabajo sin datos editoriales verificables en el archivo consultado.

**Archivo revisado** `pdf/Construction contract risk identification based on knowledge-augmented language model.pdf`.

**Tipo y contexto** propone identificar riesgos contractuales mediante un modelo de lenguaje aumentado con una base de conocimiento del dominio y ejemplos de revisión experta. Evalúa el enfoque sobre contratos reales de construcción.

**Método e indicadores** introduce conocimiento del dominio y pares de cláusula-revisión para orientar la respuesta del modelo. El documento examina cómo la similitud y cantidad de ejemplos influyen en la identificación de riesgos.

**Hallazgo verificable** el propio manuscrito reconoce que el resultado depende de intervención humana cuidadosa y que no fue implementado todavía en escenarios reales de mayor escala. Recomienda colaboración con profesionales antes de ampliar el enfoque.

**Límite** carece de información editorial verificable en el PDF local y trata identificación de riesgos contractuales, una tarea semántica más ambigua que el piloto documental. No se empleará como antecedente central del proyecto.

**Uso preciso** sirve como contraejemplo de alcance. Cuando una tarea depende de contexto, ejemplos similares o juicio experto, se clasificará como no automatizable en el motor inicial y quedará para revisión humana.

## Síntesis operativa

La formulación del perfil puede usar I1 a I15, N2, N3 y N4 como antecedentes con contenido verificable. N5 aporta contexto local. I16 e I17 son documentos de trabajo y solo apoyan límites metodológicos. N1 queda limitado al reconocimiento del problema y no debe proporcionar cifras, método ni resultados. La siguiente ronda debe consolidar las fichas nacionales completas y seleccionar las fuentes mínimas que pasarán al marco de antecedentes una vez elegido el tema.
