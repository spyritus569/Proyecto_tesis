# Selección mínima de antecedentes para el perfil de Sistemas

**Fecha de selección:** 2026-10-13  
**Estado:** preselección exploratoria. No constituye elección del tema ni traslada referencias a `03_proyecto/referencias.bib`.

## Propósito

La biblioteca revisada reúne diecisiete fichas internacionales y cinco antecedentes nacionales. No todos deben ingresar al futuro marco de antecedentes. Una selección extensa aumentaría repeticiones entre comprobación BIM, revisión contractual y LLM, sin fortalecer la demostración del sistema propuesto.

El conjunto mínimo conserva diez fuentes. Cada una cubre una necesidad distinta del estudio, problema nacional, factibilidad de automatización, evaluación experta, arquitectura de comprobación, representación de reglas, trazabilidad de evidencia, clasificación de restricciones, adopción y piloto con usuarios. La suma es suficiente para una primera versión del marco de antecedentes cuando el tema sea elegido.

## Criterios de selección

Una fuente ingresa al núcleo solo si cumple cuatro condiciones. Debe tener texto completo accesible y revisado. Debe aportar un método, resultado o límite que pueda verificarse. Debe cubrir una parte no redundante del diseño de Dhyrium. Debe conservar un límite explícito que impida trasladar sus resultados a la consultora sin piloto local.

## Núcleo seleccionado

| Código | Fuente | Papel único en el futuro marco | Aporte que sí se usará | Límite que debe declararse |
|---|---|---|---|---|
| N2 | Cabrera Chávarri, 2023 | Factibilidad nacional de automatizar tareas vinculadas al expediente técnico | Caso peruano que utiliza VDC, BIM, Revit y Dynamo en diseño y documentación de un expediente | Opera sobre BIM y especialidades de diseño, no sobre validación documental trazable en una consultora |
| N3 | Huaman Tapia y Salinas Piña, 2022 | Problema nacional de información y eficiencia en expedientes | Levantamiento AS IS y TO BE, propuesta de interfaz y simulación de proceso en una unidad ejecutora | Las mejoras son resultados simulados de una propuesta, no efecto observado de un sistema implementado |
| N4 | Ballena Rodríguez, 2020 | Referencia nacional para evaluación experta de calidad documental | Análisis de 113 fichas técnicas calificadas por especialistas y componentes documentales asociados a calidad | No implementa automatización ni mide eficiencia de revisión |
| I1 | Lee, Ji y Ostwald, 2026 | Mapa reciente del campo de comprobación automática | Secuencia interpretación, preparación de datos, ejecución, reporte y retroalimentación humana | Revisión concentrada en BIM y regulación de edificación |
| I2 | Kuijper, 2026 | Trazabilidad de requisito, evidencia y decisión humana | Ficha de hallazgo con regla, fuente, ubicación, evidencia y responsable; uso de precisión, recall y F1 | Caso de prueba único con LLM y grafo de conocimiento, no comparable en volumen ni datos |
| I7 | Zhang et al., 2023 | Especificación y alcance de una regla ejecutable | Una regla exige datos, relaciones, aplicabilidad y resultado, no solo una condición final | Taxonomía desarrollada para regulación de edificios de salud |
| I8 | Beach et al., 2024 | Arquitectura mínima y pista de auditoría | Separación entre documentos, motor de reglas, resultados e intervención humana; registro de cláusula, dato y servicio | Ecosistema de cumplimiento británico, no justificación para microservicios ni BIM en el piloto |
| I9 | Nuyts et al., 2024 | Clasificación de restricciones antes de automatizar | Distinguir reglas de disponibilidad, valor, relación, cálculo y condición para excluir lo no verificable | Se apoya en datos de construcción estructurados y no en expedientes peruanos |
| I10 | Zou et al., 2023 | Condiciones de adopción y diseño de un piloto con usuarios | Capacitación, participación de interesados, piloto y beneficios observables como condiciones de aceptación | Casos internacionales influenciados por políticas y madurez BIM |
| I5 | Iwaszenko, Czaja y Kozłowski, 2026 | Flujo documental organizacional y prudencia al afirmar eficiencia | Procesamiento local de documentos sensibles y necesidad de comparación A/B antes de sostener ahorros | Organización de I+D y solución basada en PLN, distinta del motor de reglas propuesto |

## Fuentes de reserva metodológica

Las siguientes fuentes no se eliminan. Se reservan para justificar decisiones específicas del diseño, pero no deben ocupar espacio equivalente a los diez antecedentes principales en el primer marco de antecedentes.

| Código | Fuente | Uso condicionado |
|---|---|---|
| I3 | Alturayeif, Ahmad y Hassine, 2026 | Precisar precisión, recall, F1 y el uso condicionado de F2 si el costo de omisión lo justifica |
| I4 | Zheng et al., 2025 | Explicar por qué conocimiento explícito mejora la trazabilidad, sin adoptar GraphRAG |
| I6 | Zheng et al., 2022 | Sustentar diccionario de términos y versiones solo si el piloto requiere equivalencias semánticas |
| I11 | Kruiper et al., 2024 | Discutir ambigüedad, cambios de fuente y requisitos no automatizables |
| I12 | Pauwels, van den Bersselaar y Verhelst, 2024 | Detallar el formato comprensible del reporte de hallazgo |
| I13 | Amor y Dimyadi, 2021 | Reforzar la calidad de datos y la validación de la conversión de reglas |
| I14 | Tang et al., 2026 | Diseñar la entrevista inicial sobre tareas repetitivas, tiempo y errores frecuentes |
| I15 | O’Connell et al., 2025 | Argumentar por qué una clasificación generativa no reemplaza el motor determinista inicial |
| N5 | Cutipa Quispe, 2025 | Añadir solo si se necesita contexto territorial de Puno, sin presentarlo como antecedente directo de Sistemas |

## Fuentes excluidas del marco principal

Alcántara López, 2021, se mantiene fuera porque el texto completo está restringido y no permite verificar método ni resultados. Xia et al. y Wong et al. se conservan solo como señales metodológicas, pues el primero es una prepublicación sin revisión por pares indicada y el segundo carece de datos editoriales verificables en el PDF disponible.

## Regla de transición al proyecto

Cuando el perfil sea elegido, solo las diez fuentes del núcleo se verificarán de nuevo en Mendeley o en la fuente editorial y se incorporarán a `03_proyecto/referencias.bib`. Las fuentes de reserva entrarán únicamente si una sección del proyecto necesita su aporte específico. Ninguna cifra, porcentaje o resultado externo se formulará como efecto esperado de la consultora.
