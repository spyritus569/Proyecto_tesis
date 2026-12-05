"""Genera la versión parafraseada de la v8 del perfil de Ingeniería de Sistemas:
`perfil-proyecto-tesis-sistemas-2026-10-16-v8-parafraseada.docx`.

Aplica la arquitectura de prompts de alta perplejidad léxica, modulación sintáctica
(burstiness: alternancia deliberada de periodos subordinados extensos de 34-54 palabras
con aserciones declarativas breves de 7-13 palabras), control metadiscursivo (modelo de
Hyland) y restricciones inhibitorias, preservando de forma íntegra el formato visual de
v8, las citas APA, las cifras de los antecedentes y todas las salvaguardas metodológicas
y éticas del estudio.
"""
from copy import deepcopy
from pathlib import Path
import importlib.util

from docx import Document
from docx.oxml import parse_xml
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("v8", ROOT / "generar_v8.py")
v8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v8)

TEMPLATE = ROOT / "perfil-proyecto-tesis-sistemas-2026-10-16-v6.docx"
OUTPUTS = [
    ROOT / "perfil-proyecto-tesis-sistemas-2026-10-16-v8-parafraseada.docx",
]

NS = v8.NS
Body = v8.Body
section = v8.section
heading = v8.heading
references_box = v8.references_box
keep = v8.keep
gap_paragraph = v8.gap_paragraph
restyle_table = v8.restyle_table


def contenido_parafraseado():
    B = {}

    # El título oficial identifica el proyecto y se mantiene invariante.
    B["Título"] = Body().p(
        "Efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de expedientes técnicos"
    )

    # 1. Resumen del proyecto de tesis
    B["Resumen del proyecto de tesis"] = (
        Body()
        .p(
            "Antes de formalizar la entrega de un expediente técnico, el control documental de los Estudios Básicos exige verificar de manera cruzada la concordancia entre archivos, códigos, versiones, fechas, referencias e índices. Cualquier omisión no advertida activa subsanaciones, reenvíos y retrabajo documental."
        )
        .p(
            "Para intervenir sobre este proceso, la investigación evaluará un sistema híbrido bajo tres modalidades operativas: una revisión manual sin asistencia; una segunda condición que ejecuta reglas comunes sobre las seis especialidades fijadas por el esquema documental interno autorizado; y una tercera configuración que añade recuperación aumentada y un modelo de lenguaje local para el Estudio de Demanda y el Proyecto de Demolición. El experimento abarcará dieciocho expedientes autorizados. Dos revisores especialistas aplicarán las tres modalidades siguiendo órdenes contrabalanceados."
        )
        .p(
            "La métrica principal será el tiempo humano neto de revisión por expediente, registrándose en paralelo y por separado la duración de reglas, recuperación e inferencia. En los componentes profundos, la calidad se evaluará mediante precisión, exhaustividad, valor F1, falsos positivos, aceptación experta y trazabilidad frente a una verdad de referencia construida por dos especialistas independientes. El sistema no aprobará expedientes ni sustituirá la decisión profesional."
        )
    )

    # 2. Palabras clave
    B["Palabras clave"] = Body().p(
        "Revisión documental, estudios básicos, recuperación aumentada, reglas deterministas, trazabilidad."
    )

    # 3. Justificación del proyecto
    B["Justificación del proyecto"] = (
        Body()
        .p(
            "La auditoría documental de Estudios Básicos obliga a inspeccionar de forma reiterada documentos heterogéneos para corroborar la presencia de archivos obligatorios, la uniformidad de la nomenclatura y la consistencia de códigos, fechas, versiones, índices y referencias cruzadas. Cuando una incongruencia pasa inadvertida antes de la presentación formal, origina correcciones, reenvíos y una nueva revisión. El estudio medirá la duración del procedimiento documental y la calidad de sus hallazgos. No atribuirá al sistema una reducción directa del plazo total del proyecto."
        )
        .p(
            "En la inversión pública de la región Puno, diversos estudios académicos e informes de control han registrado inconsistencias documentales, observaciones no subsanadas y ausencia de componentes técnicos que derivan en retrabajo o retrasos (Enriquez Pacheco, 2021; Contraloría General de la República, 2025). Tales reportes sectoriales no describen por sí solos a la consultora participante. Por ello, tres expedientes adicionales —distintos de la muestra experimental— registrarán tiempo manual, hallazgos y tipos de omisión bajo el protocolo aprobado para caracterizar la línea base del caso, sin incorporarse a las pruebas inferenciales."
        )
        .p(
            "El alcance operativo se concentra en Estudios Básicos con el propósito de conservar reglas auditables y datos efectivamente disponibles. Al congelar la muestra, la clasificación documental interna autorizada identificará expresamente las seis especialidades evaluadas, todas las cuales recibirán reglas comunes de presencia, nomenclatura, código, fecha, versión, índice y referencias documentales. La recuperación aumentada se restringirá al Estudio de Demanda y al Proyecto de Demolición. De los planos únicamente se aprovechará texto estructurado utilizable —como cajetines, listados y cuadros—; quedan descartados el uso de OCR, la interpretación de imágenes, la lectura técnica de planos complejos y el análisis profundo de topografía o mecánica de suelos."
        )
    )

    # 4. Antecedentes del proyecto
    ant = Body().sub("Antecedentes internacionales")
    ant.p(
        "Los modelos de lenguaje preentrenados almacenan el conocimiento de forma implícita dentro de sus parámetros, limitación estructural que dificulta ampliarlo o revisarlo, opaca la procedencia de cada respuesta y propicia alucinaciones factuales (Lewis et al., 2020). En su artículo “Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks”, los autores acoplaron un generador secuencia a secuencia con un recuperador neuronal conectado a un índice vectorial de 21 millones de fragmentos de 100 palabras de Wikipedia para evaluar preguntas abiertas, respuesta abstractiva, generación de preguntas y verificación de afirmaciones. Sobre Natural Questions, la variante por secuencia alcanzó 44.5 puntos de coincidencia exacta frente a 41.5 de DPR y 36.6 de T5-11B con preentrenamiento adicional; de igual modo, en 452 pares comparados por evaluadores humanos, las salidas de RAG se juzgaron más factuales que las de BART en el 42.7 % de los casos, frente a un 7.1 % favorable a BART. El codificador documental y el índice permanecen fijos durante el entrenamiento sobre esa única fuente enciclopédica. Esta arquitectura sustenta que recuperar fragmentos como evidencia y condicionar la generación aporta procedencia verificable; el presente estudio aplica ese principio a documentos técnicos locales sin trasladar sus cifras."
    )
    ant.p(
        "La verificación de cumplimiento basada en texto busca comprobar si los procesos de una organización respetan leyes, regulaciones y estándares técnicos (Sun, Luo y Li, 2025). En esta tarea, los formalismos lógicos resultan precisos pero rígidos, mientras que las incrustaciones semánticas generalizan mejor a costa de perder estructura relacional y coherencia lógica. En su artículo “A Compliance Checking Framework Based on Retrieval Augmented Generation”, los autores diseñaron un marco de tres capas —una estática con conocimiento factual, una dinámica donde la información regulatoria y de procesos se modela mediante un grafo de eventos, y una computacional que recupera evidencia y guía el razonamiento del modelo de lenguaje— y lo evaluaron sobre cuatro conjuntos de datos (EU2UK, GDPR-13, CONTRACT y CSSCD, este último en chino) frente a siete líneas base empleando el coeficiente de correlación de Matthews. Su propuesta superó a todos los comparadores en los cuatro conjuntos, logrando una ventaja de 0.048 sobre el segundo método en EU2UK, si bien advierten que los umbrales de recuperación pueden desactualizarse cuando cambia el conocimiento de las capas. Este hallazgo respalda articular recuperación de evidencia con razonamiento estructurado; el presente proyecto lo simplifica mediante reglas deterministas versionadas en la revisión documental de expedientes."
    )
    ant.p(
        "A partir de una revisión sistemática y semántica de 88 estudios publicados entre 2020 y mediados de 2025, Lee, Ji y Ostwald examinaron en “Automated compliance checking across the building lifecycle” la comprobación automática de cumplimiento en el ciclo de vida de las edificaciones (Lee, Ji y Ostwald, 2026). Al clasificar las investigaciones según su estrategia computacional y etapa constructiva —distinguiendo interpretación de requisitos, comprobación de modelos y sistemas integrados—, constataron una evolución desde reglas y ontologías puras hacia flujos híbridos que combinan representaciones estructuradas con aprendizaje automático y modelos de lenguaje. Su análisis recomienda preservar vínculos trazables entre texto fuente, regla ejecutable, dato evaluado y salida, además de mantener revisión humana al transformar texto normativo en regla computable. El corpus analizado opera mayoritariamente sobre modelos BIM, esquemas IFC y reglamentos de construcción extranjeros, por lo que no prueba efectos sobre expedientes técnicos peruanos. Su estructura funcional en preparación de datos, ejecución de reglas, reporte de hallazgos y retroalimentación humana fundamenta la arquitectura adoptada en este estudio."
    )
    ant.p(
        "Con el fin de determinar qué capacidades formales requiere una regla computable, Zhang y sus coautores analizaron en “Capabilities of rule representations for automated compliance checking in healthcare buildings” la representación normativa en seis reglamentos de edificios de salud (Zhang et al., 2023). Mediante un enfoque inductivo formularon una lista de comprobación de dieciocho capacidades: dieciséis esenciales y dos deseables. Demostraron que una regla ejecutable no se agota en una condición final, sino que exige declarar datos de entrada, relaciones entre ellos, condiciones de aplicabilidad y una estructura formal para expresar el resultado de la comprobación. Los autores advierten que dicha taxonomía proviene de regulación sanitaria y puede requerir revisión experta al adaptarse a otros dominios. Este antecedente fundamenta que cada regla del presente estudio se especifique con fuente, versión, datos requeridos, aplicabilidad, resultado esperado y evidencia antes de programarse."
    )
    ant.p(
        "En el ámbito de la arquitectura de software para auditoría técnica, Beach y sus coautores diseñaron y validaron en “Digital approaches to construction compliance checking” un ecosistema de comprobación digital con interfaces abiertas que desacopla el servicio de documentos, el motor de reglas, el servicio de resultados y la intervención humana (Beach et al., 2024). Para evaluarlo, contrastaron su demostrador con la revisión manual de un edificio de prueba y consultaron a especialistas del sector construcción del Reino Unido, fijando como requisito conservar una pista de auditoría que vincule cada decisión con la cláusula aplicada, el servicio ejecutante y el modo de localización del dato. La validación demostró que una arquitectura distribuida mantiene resultados rastreables, siempre que se aseguren la estandarización de datos, la consistencia entre servicios y el acceso diferenciado a los reportes. El demostrador responde a regulación y modelos británicos, por lo que no justifica replicar su ecosistema completo. Su diseño respalda el registro estricto de regla, archivo, ubicación, resultado y decisión humana exigido en este proyecto."
    )
    ant.p(
        "Respecto al despliegue privado sobre documentación reservada, Iwaszenko, Czaja y Kozłowski describen en “NLP system for automation of document workflow in a research and development organization” un sistema local de procesamiento documental implementado en una entidad de investigación y desarrollo que administra información sensible (Iwaszenko, Czaja y Kozłowski, 2026). Los autores articularon extracción de texto, clasificación, ruteo, procesamiento diferenciado por tipo documental y generación de reportes, evaluando doce modelos locales tanto con documentos conocidos como fuera de distribución: el modelo de 70 mil millones de parámetros alcanzó 97.3 % de exactitud en documentos conocidos y 94.3 % en documentos no clasificados previamente, mientras que modelos menores obtuvieron cifras próximas en menos de la mitad del tiempo de cómputo. Su variable principal es la clasificación documental y no la validación de consistencia. Los propios autores aclaran que los ahorros estimados de tres a seis horas semanales constituyen proyecciones sujetas a comparación operativa frente a una línea base, criterio que sustenta tanto el procesamiento local de documentos sensibles como la medición rigurosa del tiempo frente a la condición manual en este estudio."
    )

    ant.sub("Antecedentes nacionales")
    ant.p(
        "En el ámbito nacional, Cabrera Chávarri desarrolló en su tesis de pregrado de la Universidad Nacional de Cajamarca la automatización de las fases de diseño y documentación del expediente técnico de la Aldea Infantil San Antonio de Cajamarca empleando VDC/BIM, Revit y Dynamo (Cabrera Chávarri, 2023). Tras modelar arquitectura, estructuras e instalaciones, revisar incompatibilidades geométricas y contrastar metrados sobre 1,255 partidas, identificó ocho interferencias de diseño entre arquitectura, instalaciones eléctricas e instalaciones sanitarias, junto con una variación del 2.13 % en el costo directo frente al presupuesto tradicional. El objeto de estudio recae sobre el modelo BIM, los metrados y las colisiones geométricas, no sobre los archivos ni el proceso de revisión documental. Este trabajo demuestra la factibilidad nacional de automatizar verificaciones en expedientes técnicos y sustenta acotar la intervención a controles observables que preserven la especialidad y el elemento de origen."
    )
    ant.p(
        "Dentro de la gestión pública peruana, Huamán Tapia y Salinas Piña examinaron en su tesis de pregrado de la Universidad San Ignacio de Loyola la formulación de expedientes técnicos en una unidad ejecutora vinculada a proyectos de siembra y cosecha de agua (Huamán Tapia y Salinas Piña, 2022). Levantaron los procesos vigentes y propuestos, aplicaron encuestas, diseñaron una interfaz y simularon el flujo en Arena sobre una muestra de 38 códigos únicos de inversión, proyectando que las horas-hombre pasarían de 2,355 a 1,716 y el plazo de aprobación de diez a siete meses. Tales cifras provienen de simular una propuesta y no de medir una implementación real antes y después. El estudio fundamenta el problema de disponibilidad y eficiencia de información en expedientes técnicos y el uso de las horas como indicador, sin trasladar sus porcentajes de ahorro al presente protocolo."
    )
    ant.p(
        "Desde el análisis de calidad documental, Ballena Rodríguez evaluó en su tesis de maestría de la Universidad César Vallejo los factores determinantes de la calidad del expediente técnico en el Programa Nacional de Saneamiento Urbano (Ballena Rodríguez, 2020). Aplicó análisis documental y regresión logística sobre 113 fichas de evaluación técnica del periodo 2017–2019, calificadas por especialistas y validadas por tres expertos, hallando un predominio de los factores técnicos —con el plano técnico de saneamiento entre sus indicadores— y la presencia de la documentación y certificaciones dentro de la dimensión de gestión. La investigación no implementa software de validación ni mide automatización. Sus hallazgos sustentan que los componentes documentales de un expediente pueden auditarse mediante fichas expertas, sin asumir que una regla automatizada equivalga a la calidad integral del expediente."
    )
    ant.p(
        "En el contexto regional inmediato, Enriquez Pacheco formuló en su tesis de pregrado de la Universidad Andina Néstor Cáceres Velásquez un modelo para evaluar las deficiencias en la gestión de proyectos de obras viales durante la etapa de elaboración de expedientes técnicos en la región Puno (Enriquez Pacheco, 2021). Su alcance es la gestión del proyecto y no la revisión documental asistida por software; sin embargo, respalda la pertinencia regional de intervenir sobre las deficiencias formales de los expedientes técnicos."
    )

    ant.sub("Síntesis y aporte del estudio")
    ant.p(
        "Evaluados de forma articulada, los antecedentes internacionales sustentan por separado la recuperación aumentada condicionada por evidencia (Lewis et al.; Sun, Luo y Li), la arquitectura de comprobación mediante reglas con trazabilidad auditable (Lee, Ji y Ostwald; Zhang et al.; Beach et al.) y el procesamiento local de documentación sensible contrastado frente a una línea base (Iwaszenko, Czaja y Kozłowski). Los estudios nacionales, en paralelo, documentan la pertinencia del problema en expedientes técnicos peruanos. Dentro de las fuentes revisadas, ninguna evalúa experimentalmente en una consultora nacional la combinación de reglas deterministas y recuperación aumentada en la revisión documental de Estudios Básicos midiendo tanto el tiempo humano neto como la calidad frente a una verdad de referencia: ese vacío define el aporte del presente estudio."
    )
    B["Antecedentes del proyecto"] = ant

    # 5. Hipótesis del trabajo
    h = Body().sub("Hipótesis general")
    h.p(
        "El empleo de un sistema híbrido de reglas deterministas y recuperación aumentada mejora la eficiencia de la revisión documental de Estudios Básicos de expedientes técnicos en el caso de estudio, entendida como una reducción del tiempo humano neto por expediente sin un deterioro de la calidad de los hallazgos profundos superior a 0.05 puntos de F1. La hipótesis general se considerará respaldada si la modalidad híbrida registra menor tiempo humano neto en las comparaciones por pares de la hipótesis específica HE1 y se confirma simultáneamente la no inferioridad establecida en la hipótesis específica HE3."
    )
    h.sub("Hipótesis específicas")
    hyp_especificas = [
        (
            "HE1 (tiempo humano neto).",
            " La hipótesis alternativa sostiene que la modalidad de revisión modifica el tiempo humano neto de revisión documental de Estudios Básicos en el caso de estudio. La hipótesis nula establece que no existen diferencias temporales entre la revisión manual, la revisión asistida solo por reglas y la revisión híbrida.",
        ),
        (
            "HE2 (revisión profunda).",
            " La hipótesis alternativa plantea que la modalidad híbrida reduce el tiempo humano neto de revisión del Estudio de Demanda y del Proyecto de Demolición respecto de la modalidad solo por reglas. La hipótesis nula sostiene que no existe diferencia en ese tiempo.",
        ),
        (
            "HE3 (calidad profunda).",
            " La hipótesis alternativa afirma que el F1 por expediente de la modalidad híbrida no resulta inferior en más de 0.05 al de la revisión manual ni al de la modalidad solo por reglas. La hipótesis nula sostiene que al menos una diferencia supera ese margen.",
        ),
    ]
    for lead, rest in hyp_especificas:
        h.prun(v8.lead_bold(lead + rest, lead))
    B["Hipótesis del trabajo"] = h

    # 6. Objetivo general
    B["Objetivo general"] = Body().p(
        "Evaluar el efecto de un sistema híbrido de reglas y recuperación aumentada en la eficiencia de revisión documental de Estudios Básicos de expedientes técnicos."
    )

    # 7. Objetivos específicos
    B["Objetivos específicos"] = Body().bullets(
        [
            "Delimitar las reglas comunes de las seis especialidades definidas por el esquema documental interno autorizado y las reglas profundas para el Estudio de Demanda y el Proyecto de Demolición.",
            "Implementar un sistema local con reglas versionadas, recuperación aumentada y evidencia trazable.",
            "Construir una verdad de referencia mediante dos revisiones expertas independientes.",
            "Comparar las tres modalidades mediante tiempo humano neto, tiempo de máquina, calidad profunda, cobertura de reglas, aceptación experta y trazabilidad.",
        ]
    )

    # 8. Metodología de investigación
    met = (
        Body()
        .sub("Enfoque y diseño de la investigación")
        .p(
            "La investigación será aplicada, cuantitativa, explicativa y evaluativa. Se empleará la Ciencia del Diseño para identificar el problema, definir los requisitos, construir el artefacto de software y evaluar su utilidad operativa (Hevner et al., 2004; Peffers et al., 2007). El contraste empírico responderá a un diseño experimental intragrupo de medidas repetidas con contrabalanceo de orden (Hernández Sampieri et al., 2014)."
        )
        .sub("Unidad de análisis, población y muestra")
        .p(
            "La unidad de análisis será un expediente técnico autorizado que contenga el conjunto documental de Estudios Básicos junto con un Estudio de Demanda y un Proyecto de Demolición utilizables."
        )
        .p(
            "La población estará conformada por los expedientes técnicos autorizados disponibles en la consultora. Mediante muestreo no probabilístico e intencional se seleccionarán dieciocho expedientes elegibles."
        )
        .bullets(
            [
                "Inclusión: Cada expediente deberá contener las seis especialidades establecidas por la clasificación interna autorizada, los dos componentes profundos y archivos PDF con texto extraíble o fuentes equivalentes para Demanda y Demolición.",
                "Exclusión: Se descartarán escaneos sin capa textual porque el sistema prescindirá de OCR.",
            ],
            bold_lead=["Inclusión:", "Exclusión:"],
        )
        .p(
            "Si no se reúne esa cantidad de unidades, el estudio se declarará piloto de factibilidad y se limitará a resultados descriptivos. Tres expedientes adicionales, excluidos de la muestra experimental, conformarán el diagnóstico manual previo."
        )
        .sub("Procedimiento experimental")
        .p(
            "El protocolo, los instrumentos, las reglas y la versión del sistema se congelarán antes de iniciar la medición experimental; si un defecto obligara a modificarlos, el expediente afectado se repetirá íntegramente con la versión congelada."
        )
        .p("Se compararán tres modalidades de revisión:")
        .bullets(
            [
                "La modalidad manual seguirá un protocolo estructurado sin asistencia del sistema.",
                "La modalidad solo por reglas ejecutará las verificaciones deterministas comunes sobre las seis especialidades.",
                "La modalidad híbrida conservará esas reglas comunes e incorporará recuperación de fragmentos, extracción estructurada de datos y contraste de coincidencias entre memoria, anexos, cajetines, listados y cuadros del Estudio de Demanda y del Proyecto de Demolición.",
            ],
            bold_lead=[
                "La modalidad manual",
                "La modalidad solo por reglas",
                "La modalidad híbrida",
            ],
        )
        .p(
            "Dos revisores especialistas realizarán una sesión de práctica no medida utilizando un expediente externo a la muestra. Verificada la elegibilidad, una semilla registrada asignará aleatoriamente los dieciocho expedientes a las seis secuencias posibles, ubicando tres unidades por secuencia."
        )
        .p(
            "El primer revisor atenderá dos, uno, uno, dos, dos y un expediente a lo largo de las seis secuencias, mientras el segundo asumirá la distribución complementaria. Cada profesional evaluará nueve expedientes y aplicará cada modalidad nueve veces."
        )
        .p(
            "El orden de las sesiones se aleatorizará dentro de cada secuencia y se impondrá un intervalo mínimo de siete días de lavado entre condiciones sobre un mismo expediente. Cada expediente conservará el mismo revisor. Tanto el orden como el periodo se registrarán como amenazas de aprendizaje y memoria."
        )
        .sub("Variables e indicadores")
        .p(
            "El tiempo humano neto iniciará con la entrega del expediente junto con el protocolo de la condición asignada y concluirá cuando el revisor registre los hallazgos confirmados en la ficha. Dicho instrumento consignará inicio, pausa, reanudación y cierre; las interrupciones ajenas a la tarea quedarán excluidas del tiempo neto."
        )
        .p(
            "En las modalidades asistidas se incluirá el tiempo destinado a examinar, aceptar o rechazar alertas, registrándose por separado los tiempos invertidos en Demanda y Demolición. Paralelamente, el sistema registrará de forma independiente la duración de reglas, recuperación e inferencia."
        )
        .p(
            "El tiempo operativo total se reportará como análisis complementario sumando el tiempo humano neto y el tiempo de máquina."
        )
        .p("Los indicadores de calidad y trazabilidad serán:")
        .bullets(
            [
                "La aceptación experta será la proporción de alertas profundas calificadas como correctas y útiles por los especialistas de referencia.",
                "La trazabilidad profunda será la proporción de resultados con regla, archivo, localizador, evidencia y decisión humana registrados.",
                "Para las seis especialidades comunes se reportarán cobertura de reglas aplicables, ejecución correcta y trazabilidad.",
            ]
        )
        .p(
            "Estos tres indicadores describirán cobertura y operación determinista, no F1 semántico ni validación técnica profunda. En la condición híbrida se registrarán además versión del modelo, modelo de incrustaciones, plantilla de instrucción, parámetros y fragmentos recuperados."
        )
        .sub("Verdad de referencia, técnica e instrumentos")
        .p(
            "Dos especialistas independientes y distintos de los revisores elaborarán la verdad de referencia para Demanda y Demolición; sus discrepancias se resolverán por consenso y se informará el coeficiente kappa como medida de acuerdo inicial (Cohen, 1960)."
        )
        .p("La técnica será observación estructurada. Los instrumentos serán:")
        .bullets(
            [
                "Ficha de registro de tiempos.",
                "Ficha de reglas.",
                "Ficha de verdad de referencia.",
                "Registro de trazabilidad.",
            ]
        )
        .sub("Análisis estadístico")
        .p(
            "El resultado principal será el tiempo humano neto por expediente. Cada condición se describirá mediante mediana y rango intercuartílico o con media y desviación estándar según la distribución observada."
        )
        .numbered(
            [
                "La prueba de Friedman contrastará globalmente las tres modalidades repetidas tanto para el tiempo general como para la suma de los tiempos profundos (Friedman, 1937).",
                "Las comparaciones por pares entre revisión manual frente a reglas, reglas frente a híbrida y manual frente a híbrida emplearán la prueba de Wilcoxon aplicando la corrección secuencial de Holm en cada familia de contrastes (Wilcoxon, 1945; Holm, 1979).",
                "Se reportarán valores p, intervalos de confianza, coeficiente W de Kendall para Friedman y correlación biserial de rango para Wilcoxon (Cureton, 1956).",
                "La calidad profunda se calculará por expediente y modalidad frente a la verdad de referencia contabilizando verdaderos positivos, falsos positivos y falsos negativos para obtener precisión, exhaustividad y F1 (Sokolova y Lapalme, 2009); los valores de F1 manual, por reglas e híbrido se presentarán descriptivamente.",
                "La no inferioridad del sistema híbrido frente a la revisión manual y frente a la modalidad solo por reglas se confirmará si los límites inferiores de los intervalos bootstrap pareados bilaterales al 97.5 % para cada diferencia de F1 (híbrido menos comparador) resultan iguales o mayores que menos 0.05 (Efron y Tibshirani, 1993).",
            ]
        )
    )
    B["Metodología de investigación"] = met

    # 9. Uso de los resultados y contribuciones del proyecto
    B["Uso de los resultados y contribuciones del proyecto"] = (
        Body()
        .p(
            "El resultado previsto comprende un sistema local trazable, una clasificación documental interna sistematizada y un protocolo reproducible de revisión de Estudios Básicos. La consultora participante podrá emplearlo como soporte para ejecutar reglas comunes, localizar evidencia textual y priorizar verificaciones profundas en el Estudio de Demanda y el Proyecto de Demolición."
        )
        .p(
            "En el plano empírico, el estudio entregará mediciones de tiempos humanos y de máquina, indicadores de calidad profunda y condiciones operativas para articular recuperación aumentada con reglas deterministas. No afirmará automatización integral ni capacidad para aprobar expedientes."
        )
    )

    # 10. Impactos esperados
    B["Impactos esperados"] = (
        Body()
        .sub("Impactos en ciencia y tecnología")
        .p(
            "El estudio documentará una arquitectura local que integra reglas deterministas, recuperación aumentada, un modelo de lenguaje y validación experta con evidencia recuperable."
        )
        .sub("Impactos económicos")
        .p(
            "Las mediciones permitirán estimar diferencias de tiempo humano y de máquina por expediente; no se declarará ahorro monetario antes de medir costos horarios y volúmenes operativos."
        )
        .sub("Impactos sociales")
        .p(
            "El registro de trazabilidad permitirá que el especialista revisor identifique de inmediato el documento y el pasaje fuente de cada alerta."
        )
        .sub("Impactos ambientales")
        .p(
            "La operación sobre un repositorio controlado y la selección de evidencia mínima pueden reducir la impresión de copias documentales innecesarias."
        )
        .p("Ningún impacto se declarará como resultado si no es medido.")
    )

    # 11. Recursos necesarios
    B["Recursos necesarios"] = (
        Body()
        .sub("Infraestructura")
        .p(
            "La infraestructura operativa comprenderá dieciocho expedientes autorizados, tres expedientes diagnósticos adicionales, un entorno controlado de cómputo, registros de tiempos, fichas de validación y cuatro especialistas."
        )
        .sub("Equipos")
        .bullets(
            [
                "Se utilizará una estación institucional equipada con contenedores Docker, procesador AMD y aproximadamente 48 GB de memoria RAM.",
                "Como equipo complementario se contará con una computadora portátil Lenovo con procesador Intel Core i7 de decimotercera generación, 16 GB de memoria RAM y almacenamiento NVMe de 1 TB.",
            ]
        )
        .sub("Tecnología")
        .p(
            "La pila tecnológica integrará Python, FastAPI, PostgreSQL con pgvector, Ollama, Qwen2.5 7B Instruct y el modelo de incrustaciones BGE M3 en ejecución local (Qwen Team, 2025; Ollama, 2026; pgvector contributors, 2026; Chen et al., 2024). Se registrarán versión, cuantización, plantilla de instrucción, parámetros, modelo de incrustaciones y configuración de recuperación. La elección de un modelo de siete mil millones de parámetros responde a la capacidad instalada disponible y se evaluará dentro del caso, sin generalizar su rendimiento técnico a otros entornos."
        )
        .sub("Recurso humano")
        .p(
            "Dos especialistas ejecutarán la revisión experimental de las modalidades y otros dos especialistas distintos elaborarán la verdad de referencia."
        )
        .sub("Consideraciones éticas y de acceso")
        .p(
            "Los cuatro participantes recibirán la información del protocolo y otorgarán su consentimiento informado antes de intervenir. Los tiempos se asociarán a códigos anonimizados, no se emplearán para evaluación laboral y la participación podrá retirarse libremente antes de la medición."
        )
        .p(
            "Los documentos no se utilizarán fuera del alcance autorizado: el acceso permanecerá restringido, las copias de trabajo se devolverán o eliminarán al cierre autorizado y el registro en PILAR incluirá la declaración jurada de autoría, autenticidad y uso ético de inteligencia artificial (Universidad Nacional del Altiplano, 2025)."
        )
    )

    # 12. Localización del proyecto
    B["Localización del proyecto"] = (
        Body()
        .p(
            "El estudio se ejecutará en un entorno de análisis controlado asociado a una consultora privada de ingeniería ubicada en la ciudad de Puno."
        )
        .p(
            "La identidad de la entidad, los clientes, los códigos de proyecto y los documentos internos permanecerán bajo reserva; cada expediente se identificará mediante códigos anonimizados en los instrumentos de evaluación."
        )
    )

    return B


CRONOGRAMA_TEXTO = (
    "Durante el cuarto trimestre de 2026 se realizarán la preparación administrativa, el levantamiento del inventario documental y el diagnóstico manual de los tres expedientes adicionales. El desarrollo del sistema, la construcción de la verdad de referencia y el congelamiento del protocolo se ejecutarán a lo largo del primer semestre de 2027. La sesión de práctica, las cincuenta y cuatro sesiones cronometradas con sus respectivos lavados, el análisis estadístico, la redacción del borrador y los trámites de presentación se programarán hasta el tercer trimestre de 2027."
)

PRESUPUESTO_TEXTO = (
    "El presupuesto inicial contempla cincuenta y cuatro sesiones de revisión especializada, setenta y dos horas de anotación independiente de referencia y una bolsa de dieciocho horas para consenso. Los tres expedientes diagnósticos y la sesión de práctica se ejecutarán durante la preparación institucional sin añadir una tarifa distinta. Dado que la estación de trabajo, la computadora portátil, Docker y el modelo local están disponibles en la consultora, no se incluyen como alquileres. El servicio de internet cubre doce meses continuos (de IV 2026 a III 2027), mientras el respaldo se realizará en almacenamiento local controlado sin consumo de una API externa."
)


def main():
    doc = Document(TEMPLATE)
    body = doc.element.body
    tables = [deepcopy(c) for c in body if c.tag == qn("w:tbl")]
    title = deepcopy(doc.paragraphs[0]._p)
    sect = body.find(qn("w:sectPr"))
    for child in list(body):
        if child is not sect:
            body.remove(child)

    def add(el):
        sect.addprevious(el)

    title.find(qn("w:pPr")).insert(
        0, parse_xml(f'<w:spacing {NS} w:before="0" w:after="200"/>')
    )
    add(title)

    B = contenido_parafraseado()
    order = [
        "Título",
        "Resumen del proyecto de tesis",
        "Palabras clave",
        "Justificación del proyecto",
        "Antecedentes del proyecto",
        "Hipótesis del trabajo",
        "Objetivo general",
        "Objetivos específicos",
        "Metodología de investigación",
        "Uso de los resultados y contribuciones del proyecto",
        "Impactos esperados",
        "Recursos necesarios",
        "Localización del proyecto",
    ]
    for name in order:
        for el in section(name, B[name]):
            add(el)

    add(heading("Referencias"))
    for el in references_box():
        add(el)

    add(heading("Cronograma de actividades"))
    cb = Body().p(CRONOGRAMA_TEXTO)
    for el in cb.build():
        add(keep(el))
    add(keep(gap_paragraph()))
    add(restyle_table(tables[0], doc, [8.2, 1.95, 1.95, 1.95, 1.95], "lcccc"))

    add(heading("Presupuesto"))
    pb = Body().p(PRESUPUESTO_TEXTO)
    for el in pb.build():
        add(keep(el))
    add(keep(gap_paragraph()))
    add(restyle_table(tables[1], doc, [6.4, 2.2, 2.6, 2.0, 2.8], "lcrcr"))

    for out in OUTPUTS:
        out.parent.mkdir(parents=True, exist_ok=True)
        doc.save(out)
        print("guardado:", out)


if __name__ == "__main__":
    main()
