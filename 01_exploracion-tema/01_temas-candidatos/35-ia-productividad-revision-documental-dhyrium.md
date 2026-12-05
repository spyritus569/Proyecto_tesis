# 35 — IA generativa y función de producción en la revisión documental

**Estado:** en exploración; elegible solo si la consultora autoriza un piloto con variación verificable en el uso de IA.  
**Perfil asociado:** [perfil-ia-productividad-revision-documental-dhyrium.md](../../00_gestion/perfiles/perfil-ia-productividad-revision-documental-dhyrium.md).  
**Evidencia de datos existente:** [contexto Dhyrium](../03_datos-disponibles/dhyrium/contexto-software.md), [cobertura](../03_datos-disponibles/dhyrium/cobertura-y-calidad.md) y [protocolo de confidencialidad](../04_factibilidad/dhyrium/protocolo-confidencialidad.md). No acreditan todavía horas, costos, producción comparable ni uso de IA por observación.

## Formulación propuesta para Ingeniería Económica

**Título provisional recomendado:** **“Efecto del uso asistido de inteligencia artificial generativa en la productividad laboral de la revisión documental de expedientes técnicos de una consultora de Puno, 2026”.**

El título se usará únicamente si el piloto asigna o alterna de modo trazable casos con y sin asistencia de IA. Si no existe esa variación, la formulación honesta es: **“Uso de inteligencia artificial generativa y productividad laboral en la revisión documental de expedientes técnicos de una consultora de Puno, 2026”.** La segunda estudia asociación, no efecto causal.

## Problema, aporte y posible extensión económica

La revisión documental consume trabajo especializado y capital digital, pero la consultora no cuenta aún con evidencia causal o asociativa que permita cuantificar cómo la asistencia de IA cambia su producto por hora, una vez considerada la complejidad del documento y la calidad del resultado. La propuesta estima una función de producción del proceso, no un análisis costo-beneficio ni una afirmación de ahorro.

La posible extensión económica consiste en estimar producto marginal, productividad laboral y elasticidades de trabajo, capital digital y asistencia de IA. Una valoración monetaria posterior requeriría costos y precios autorizados, pero no es objetivo ni condición del estudio principal.

## Unidad, datos y método propuestos

- **Unidad de análisis:** revisor--lote documental--día (o semana), para documentos comparables y previamente autorizados.
- **Producto (Y):** unidades documentales equivalentes revisadas y aceptadas por la verdad de referencia; debe descontar errores o incluir una condición de calidad mínima. No usar solo páginas, porque incentiva velocidad sin calidad.
- **Trabajo (L):** horas efectivas de revisión por persona y lote.
- **Capital (K):** acceso a software/equipo y, si cambia entre observaciones, minutos de cómputo o costo agregado del servicio digital.
- **IA (AI):** indicador de asistencia o intensidad predefinida y registrada (p. ej., casos asignados a revisión asistida), nunca una percepción posterior.
- **Controles:** tipo y complejidad documental, número de reglas aplicables, revisor, proyecto y periodo.

Una especificación inicial es una Cobb--Douglas aumentada:

\[
\ln(Y_{it})=\beta_0+\alpha\ln(L_{it})+\gamma\ln(K_{it})+\delta AI_{it}+\theta X_{it}+\mu_i+\tau_t+\varepsilon_{it}.
\]

Aquí \(\delta\) estima la diferencia asociada a la asistencia de IA, condicional en los controles; con asignación aleatoria o alternada y cumplimiento registrado puede interpretarse como efecto del tratamiento dentro del piloto. \(\mu_i\) y \(\tau_t\) representan efectos fijos factibles (revisor y periodo/tipo); la especificación final dependerá del número de observaciones y grupos. Se reportarán intervalos de confianza y errores estándar agrupados por revisor o proyecto cuando corresponda. También se estimará productividad laboral \(Y/L\) como resultado secundario, sin confundirla con la función de producción.

## Diseño mínimo para sostener el título causal

1. Delimitar un proceso repetitivo y una regla de inclusión de lotes comparables.
2. Construir una verdad de referencia por especialista para medir calidad.
3. Asignar de forma aleatoria o alternada el orden/manual--asistido por lote, registrando incumplimientos y horas.
4. Mantener revisión humana como decisión final; la IA no emite aprobación técnica, normativa ni legal.
5. Definir antes del piloto el producto, el tratamiento y los controles; no elegirlos después de observar resultados.

Sin pasos 2--3, el estudio debe declararse observacional y limitar sus conclusiones a asociaciones. No son suficientes un pretest--postest global ni una encuesta de percepción.

## Antecedentes verificables

- **Koch, Manuylov y Smolka (2023)** emplean datos de firmas alemanas, sección transversal y panel, e instrumentos para tratar la endogeneidad; encuentran asociación positiva entre uso de IA y productividad. Es antecedente econométrico de nivel firma, no parámetro transferible a una consultora puneña. DOI: [10.1016/j.jebo.2023.05.008](https://doi.org/10.1016/j.jebo.2023.05.008).
- **Pastor-Merino et al. (2026)** identifican adopción de IA en firmas españolas mediante información web y LLM, combinan registros financieros y usan estimación IV con balanceo. Sirve para distinguir adopción e intensidad y para reconocer endogeneidad; no es evidencia directa del sector de expedientes. DOI: [10.1016/j.telpol.2025.103138](https://doi.org/10.1016/j.telpol.2025.103138).
- **Li et al. (2018)** aplican una función Cobb--Douglas y un modelo de coeficientes variables a firmas manufactureras para examinar manufactura inteligente, productividad total de factores y eficiencia laboral. Aporta la estructura de función de producción, con la limitación evidente de que producción manufacturera no equivale a revisión documental. DOI: [10.1016/j.procs.2018.10.272](https://doi.org/10.1016/j.procs.2018.10.272).
- **Peña Contreras (2026, PUCP, Economía)** usa ENAHO 2024, exposición ocupacional a IA generativa de OIT y ecuaciones de ingresos con corrección de selección de Heckman. Es antecedente peruano de Economía para el canal trabajo--IA, no para productividad de una consultora ni para una función de producción. [Registro institucional](https://hdl.handle.net/20.500.12404/34770).
- **Paredes Ocola y Ponce Carpio (2026, UCSM)** analizan automatización con IA y desempeño productivo en 25 MYPES de transporte con corte transversal y correlaciones. Es antecedente peruano reciente de adopción/productividad; su diseño no permite sostener causalidad ni sustituye el piloto propuesto. [Registro institucional](https://hdl.handle.net/20.500.12920/17528).

Las fichas ampliadas de búsqueda son [IA y función de producción](../02_antecedentes/2026-10-12-ia-funcion-produccion-productividad.md), [artículos seleccionados](../02_antecedentes/2026-10-12-articulos-ia-microeconomia-productividad.md) y [tesis regionales, nacionales y latinoamericanas](../02_antecedentes/2026-10-12-tesis-microeconomia-ia-productividad-regional-nacional-latam.md).

## Tiempo, costo y riesgos

- **Tiempo preliminar:** 2 semanas de protocolo y diccionario; 3--5 semanas de piloto; 2 semanas de limpieza, estimación y robustez. Depende de autorización y volumen de lotes.
- **Costo:** el análisis puede ejecutarse con R/Python y registros agregados; no se presupuestan importes sin cotizaciones o datos autorizados.
- **Riesgo principal:** pocas observaciones comparables o tratamiento sin variación. Mitigación: piloto por lotes repetitivos y asignación alternada/aleatoria.
- **Otros riesgos:** confidencialidad, mezcla de complejidad con uso de IA, y medición de producto sin calidad. Mitigación: anonimización, controles predefinidos y verdad de referencia experta.

## Rúbrica preliminar

| V | D | S | A | Va | I | E | N | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 4 | 4 | 3 | 4 | 5 | 4 | 70 |

La puntuación es provisional: datos y validación subirán solo tras autorización, diccionario y un piloto reproducible.
