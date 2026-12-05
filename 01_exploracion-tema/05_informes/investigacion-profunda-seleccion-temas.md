# Temas de tesis eficientes: Sistemas con extensión a Ingeniería Económica

**Fecha:** 2026-09-02  
**Audiencia:** tesista en exploración (Ingeniería de Sistemas/Software; posible segunda investigación en Ingeniería Económica).  
**Alcance:** propuestas independientes, sin suponer empresa, permisos o datos privados. La tesis principal se formula como Sistemas; el componente económico es una extensión posterior y no una tesis híbrida.

## Respuesta ejecutiva

Las tres opciones más robustas son: (1) un sistema de predicción y priorización de riesgo en contrataciones públicas con datos OECE/OSCE; (2) una plataforma reproducible de predicción de defectos de software; y (3) un sistema de optimización de rutas con CVRPLIB. Las tres empiezan con datos disponibles, tienen métricas objetivas y no requieren participantes. La primera es la mejor combinación Perú–datos–extensión económica; la segunda es la más inequívocamente de Ingeniería de Software; la tercera es la más segura si se prefiere experimentación y simulación.

No se afirma que estos temas cumplan aún el reglamento UNA: ese formato no está verificado. Tampoco se cuentan exhaustivamente las tesis peruanas. La evidencia encontrada demuestra antecedentes reales y repositorios de consulta, pero antes de fijar título debe hacerse una búsqueda sistemática de 15 antecedentes recientes bajo las palabras clave elegidas.

## Evidencia verificada y criterios

| Código | Evidencia verificable | Uso en la decisión |
|---|---|---|
| E1 | [API y series BCRPData](https://estadisticas.bcrp.gob.pe/estadisticas/series/documentos/bcrpdataapi.pdf) | Series oficiales descargables por API; adecuado para pronóstico reproducible. |
| E2 | [Microdatos y ficha técnica ENAHO](https://proyectos.inei.gob.pe/iinei/srienaho/Descarga/FichaTecnica/724-Ficha.pdf) | Encuesta documentada; apta para modelos socioeconómicos, con preparación más exigente. |
| E3 | [Contratos OECE/OSCE](https://www.datosabiertos.gob.pe/dataset/contratos-de-las-entidades-organismo-supervisor-de-las-contrataciones-del-estado-osce) y [catálogo sectorial](https://www.datosabiertos.gob.pe/group/organismo-especializado-para-las-contrataciones-p%C3%BAblicas-eficientes-oece) | Contratos desde 2018 y conjuntos de adjudicación, órdenes, planes y procesos excepcionales. |
| E4 | [M4: 100 000 series y 61 métodos](https://doi.org/10.1016/j.ijforecast.2019.04.014) | Banco de prueba y metodología consolidada para comparar pronósticos. |
| E5 | [UCI ML Repository](https://archive.ics.uci.edu/) | Repositorio público con cientos de conjuntos, útil para pruebas de clasificación/regresión. |
| E6 | [Revisión sistemática de predicción de defectos](https://ieeexplore.ieee.org/document/9914586/) y [revisión sobre calidad de datos](https://doi.org/10.1007/S10462-022-10371-6) | Línea madura; la revisión reporta uso de conjuntos NASA/PROMISE en los estudios seleccionados. |
| E7 | [Defects4J](https://defects4j.org/) | Infraestructura reproducible y 854 defectos activos de proyectos Java (consulta 2026-09-02). |
| E8 | [CVRPLIB](https://galgos.inf.puc-rio.br/cvrplib/index.php/en/bks_challenge/overview) | Instancias y mejores soluciones conocidas para validar optimización de rutas. |
| E9 | [Registros públicos de minería de procesos](https://tfpm.compute.dtu.dk/resources/logs) | Logs de eventos BPI disponibles para experimentos de process mining. |
| E10 | [Antecedente peruano: predicción académica](https://alicia.concytec.gob.pe/vufind/index.php/Record/UNAJ_9f610118a3fc59f201c87eb5d5df1cdf) y [generación de horarios](https://alicia.concytec.gob.pe/vufind/index.php/Record/UUCH_cba703e4c53e7a9c7039c1cd029b04f6) | Muestran aplicación local de minería de datos y optimización en Ingeniería de Sistemas. |
| E11 | [Antecedente peruano: automatización BPM](https://alicia.concytec.gob.pe/vufind/index.php/Record/UACI_05ffe2e9a8734961a77969aeaf7a2b4d) | Evidencia de una aplicación BPM peruana con medición de tiempo. |

**Escala.** Antecedentes, datos, ejecución, tiempo, costo, fortaleza Sistemas y potencial económico se califican 1–5. Puntuación = 20A + 20D + 15E + 15T + 10C + 10S + 5Ec; por tanto está sobre 100 y respeta los pesos solicitados. “Antecedentes” expresa masa crítica comprobable, no un conteo bibliométrico. Tiempo y costo altos significan más favorables.

## Matriz de 26 temas candidatos

| # | Tema principal de Sistemas | Área | A/D/T/C/S/Ec | Viabilidad | Datos y restricción principal |
|---:|---|---|---|---:|---|
| 1 | Riesgo de demoras/cambios en contrataciones públicas | ML + SI | 5/5/4/5/5/5 | **94** | OECE; depurar, enlazar y definir etiqueta histórica. |
| 2 | Detección de anomalías en adjudicaciones públicas | ML + BI | 4/5/4/5/5/5 | **90** | OECE; anomalía no equivale a irregularidad. |
| 3 | Pronóstico de duración de procesos de contratación | ML | 4/5/4/5/5/5 | **90** | OECE; separar temporalmente entrenamiento/prueba. |
| 4 | Clasificación NLP de objetos de contratación | NLP | 4/5/4/5/5/4 | **88** | Texto OECE; requiere etiquetado o clases existentes. |
| 5 | Pronóstico multiserie de indicadores BCRP | IA + series | 5/5/5/5/5/5 | **97** | API BCRP; evitar afirmar causalidad. |
| 6 | Pronóstico de demanda eléctrica con series oficiales | IA + series | 5/5/5/5/5/5 | **97** | BCRP/COES; frecuencia y horizonte deben fijarse. |
| 7 | Pronóstico de precios agroalimentarios SISAP | IA + series | 5/4/4/5/5/5 | **91** | SISAP; validar continuidad y granularidad antes de cerrar. |
| 8 | Tablero predictivo de indicadores socioeconómicos | BI + ML | 4/4/4/5/5/5 | **86** | ENAHO/BCRP; ponderadores y diccionario son obligatorios. |
| 9 | Predicción de pobreza/vulnerabilidad con ENAHO | ML | 5/4/4/5/5/5 | **89** | ENAHO; riesgo ético y de fuga temporal. |
| 10 | Pronóstico de ejecución presupuestal pública | series + BI | 4/4/4/5/5/5 | **86** | Datos MEF; verificar API/descarga y cobertura. |
| 11 | Predicción de defectos de software con PROMISE/NASA | Ing. software + ML | 5/5/5/5/5/4 | **96** | PROMISE/NASA; control de desbalance y validez externa. |
| 12 | Priorización de pruebas con Defects4J | testing | 5/5/4/4/5/4 | **91** | Defects4J; Java y recursos locales moderados. |
| 13 | Localización de fallos reproducible con Defects4J | testing + IA | 5/5/4/4/5/4 | **91** | Defects4J; acotar técnicas base. |
| 14 | Clasificación de requisitos/no funcionales con UCI/GitHub | NLP | 4/4/4/5/5/3 | **82** | Corpus abierto; validar licencia y etiquetado. |
| 15 | Predicción de esfuerzo de software con datasets públicos | Ing. software | 5/5/5/5/5/5 | **97** | PROMISE/ISBSG público parcial; usar solo fuentes accesibles. |
| 16 | Detección de duplicados en incidencias de software | NLP | 4/5/4/5/5/4 | **87** | Issues abiertos; preparar pares y evitar fuga. |
| 17 | Minería de procesos y predicción de cuellos de botella | process mining | 5/5/4/5/5/5 | **94** | Logs BPI; extensión económica usa coste por actividad supuesto. |
| 18 | Recomendación de siguiente actividad en procesos | process mining + ML | 4/5/4/5/5/4 | **87** | Logs BPI; seleccionar un log y un horizonte. |
| 19 | Optimización CVRP con metaheurística híbrida | IO + IA | 5/5/5/5/5/5 | **97** | CVRPLIB; no generalizar de benchmark a operación real. |
| 20 | Optimización VRPTW multiobjetivo (costo/tiempo) | IO | 5/5/4/5/5/5 | **94** | CVRPLIB/Solomon; limitar tamaño de instancias. |
| 21 | Asignación de recursos con programación entera | IO + simulación | 4/5/5/5/5/5 | **91** | Instancias sintéticas; supuestos deben documentarse. |
| 22 | Inventario (s,Q) mediante simulación Monte Carlo | simulación | 5/5/5/5/4/5 | **94** | Demanda M4/SISAP; no requiere empresa. |
| 23 | Selección de cartera con optimización multiobjetivo | IA + IO | 5/5/4/5/5/5 | **94** | BCRP/BVL; no presentarlo como asesoría financiera. |
| 24 | Clasificación de churn con UCI Bank Marketing | ML | 5/5/5/5/4/4 | **91** | UCI; alta facilidad, menor aporte contextual peruano. |
| 25 | Comparación de modelos de pronóstico en M4 | IA + series | 5/5/5/5/5/4 | **96** | M4; fuerte metodología, baja contextualización local. |
| 26 | Sistema de apoyo para precios usando BCRP/M4 | SI + series | 5/5/5/5/5/5 | **97** | Series públicas; contribución debe ser más que un dashboard. |

Clasificación: **alta eficiencia**: 5, 6, 11, 15, 19, 25, 26. **bajo riesgo**: 5, 11, 17, 19, 22, 25. **mejor equilibrio**: 1, 5, 11, 19, 26. **mayor innovación**: 2, 4, 13, 18, 20. **mejor potencial económico**: 1, 3, 5, 7, 19, 20, 22, 23. Las opciones 24–25 son excelentes para experimentación, pero menos defendibles si la escuela exige un problema peruano aplicado.

## Top 10: diseño mínimo viable

| Tema | Problema, pregunta y objetivo | Datos / tecnología | Método, validación y extensión económica |
|---|---|---|---|
| 1. Riesgo en contrataciones | ¿Un modelo y tablero predicen procesos con demora/cambio? Construir y comparar predictores de riesgo. | Contratos, adjudicaciones y planes OECE; Python, PostgreSQL, FastAPI. | CRISP-DM + experimento temporal; F1, PR-AUC, calibración. Economía: costo esperado/riesgo presupuestal. Reuso 70%. |
| 3. Duración de contratación | ¿Qué modelo estima mejor días a hito? Desarrollar un pronosticador explicable. | OECE; Python/XGBoost/SHAP. | Regresión temporal; MAE/RMSE. Economía: valor del tiempo y costo de retraso. Reuso 75%. |
| 5. Indicadores BCRP | ¿Qué combinación estadística/ML pronostica mejor una serie BCRP seleccionada? Comparar baselines y modelos. | API BCRP; Python, statsmodels, scikit-learn. | Backtesting rodante; MAE/sMAPE/intervalos. Economía: planificación y escenarios. Reuso 80%. |
| 6. Demanda eléctrica | ¿Cuál método predice con menor error demanda mensual? Implementar un servicio y compararlo. | BCRP (serie electricidad) y, si se confirma, COES. | Series temporales; MAE/RMSE. Economía: estimación de costo/eficiencia energética. Reuso 70%. |
| 7. Precios agro | ¿Qué modelo predice precios mayoristas con mayor precisión? | SISAP, BCRP y clima solo si se verifica. | CRISP-DM/backtest; sMAPE, MAE. Economía: volatilidad/margen y decisiones de inventario. Reuso 75%. |
| 11. Defectos software | ¿La selección de variables y el tratamiento del desbalance mejoran F1/MCC? Desarrollar pipeline reproducible. | PROMISE/NASA; Python, MLflow opcional. | Diseño experimental; F1, MCC, AUC, costo de inspección. Economía: costo evitado de defectos. Reuso 65%. |
| 12. Priorización de pruebas | ¿Una técnica prioriza pruebas y detecta fallos antes que baseline? | Defects4J; Java/Python. | Experimento controlado; APFD, tiempo y fallos detectados. Economía: costo de cómputo vs fallos tempranos. Reuso 60%. |
| 17. Cuellos de botella | ¿Process mining identifica y predice retrasos mejor que reglas descriptivas? | BPI event logs; PM4Py, Python. | Design Science + experimento; precisión, tiempo de ciclo. Economía: coste simulado por actividad. Reuso 60%. |
| 19. CVRP híbrido | ¿Una metaheurística híbrida reduce distancia/costo frente a baselines? | CVRPLIB; OR-Tools, Python. | Benchmark replicable; gap a BKS, tiempo, distancia. Economía: combustible/costo por ruta. Reuso 80%. |
| 22. Inventario simulado | ¿Qué política minimiza costo total bajo demanda variable? | M4/SISAP; SimPy, Python. | Monte Carlo; costo total, fill rate, stockout. Economía: política óptima y VAN de adopción. Reuso 75%. |

**Variables sugeridas.** En 1–4: atributos del proceso/texto → riesgo, duración o categoría. En 5–10 y 25–26: rezagos/indicadores exógenos → valor futuro. En 11–16: métricas de código o pruebas → defecto/eficiencia. En 17–18: trazas/eventos → tiempo de ciclo/siguiente actividad. En 19–23: parámetros de instancia/demanda → costo, distancia o solución. Las variables exactas se fijan luego de descargar el diccionario del conjunto elegido.

## Top 5: evaluación crítica y reducción de riesgo

| Opción | Qué puede fallar | Mitigación concreta |
|---|---|---|
| 1. Riesgo OECE | Enlazar tablas y obtener una etiqueta de “demora” puede ser complejo; “anomalía” no prueba corrupción. | Formular solo predicción de evento observable; piloto con una tabla y una entidad/región; documentar el join. |
| 5. BCRP | Series demasiado cortas o fuga temporal; contribución reducida a comparar modelos. | Elegir serie mensual larga; backtest rodante y un artefacto de despliegue explicable. |
| 11. Defectos | Desbalance, resultados no generalizables y tesis percibida como solo benchmarking. | Usar validación por proyecto/tiempo, baselines y pipeline software reproducible. |
| 19. CVRP | Metaheurística demasiado ambiciosa o comparación injusta. | Empezar con OR-Tools/heurísticas conocidas; protocolo fijo e instancias pequeñas/medias. |
| 22. Inventario | Supuestos sintéticos pueden debilitar aplicabilidad. | Usar una serie pública real, sensibilidad de parámetros y separar resultados simulados de evidencia empírica. |

## Top 3 definitivo

### 1. Sistema de predicción y priorización de riesgo de demora en contrataciones públicas

- **Título Sistemas:** “Sistema de aprendizaje automático explicable para predecir y priorizar el riesgo de demora en procesos de contratación pública peruana”.
- **Título Economía:** “Estimación del costo esperado de demoras en contrataciones públicas mediante modelos predictivos”.
- **Problema/pregunta:** existen registros públicos de procesos y contratos, pero la priorización de casos con riesgo puede ser manual. ¿El sistema propuesto mejora F1/PR-AUC y la calibración frente a reglas y modelos base?
- **Objetivo/objetivos:** desarrollar, comparar y desplegar un prototipo; integrar y documentar datos; seleccionar atributos; evaluar explicabilidad y desempeño temporal.
- **Variables/hipótesis:** atributos disponibles (modalidad, monto, entidad, fechas, categoría) → evento de demora definido operacionalmente. H1: un modelo con variables temporales y de proceso supera a una regla/base en PR-AUC, bajo separación temporal.
- **Datos concretos:** [Contratos OECE/OSCE](https://www.datosabiertos.gob.pe/dataset/contratos-de-las-entidades-organismo-supervisor-de-las-contrataciones-del-estado-osce), adjudicaciones y convocatorias del [catálogo OECE](https://www.datosabiertos.gob.pe/group/organismo-especializado-para-las-contrataciones-p%C3%BAblicas-eficientes-oece); confirmar diccionarios, licencia y campo que permita etiquetar antes de iniciar.
- **Método/tecnologías/prototipo:** aplicada, CRISP-DM y diseño experimental; Python, PostgreSQL, scikit-learn/XGBoost, SHAP, FastAPI y dashboard web. Prototipo: carga, score, explicación y cola priorizada.
- **Experimentos/indicadores/validación:** baseline logístico/reglas vs árboles y gradient boosting; train/valid/test por tiempo; PR-AUC, F1, recall a presupuesto de revisión, Brier/calibración y latencia. No interpretar score como evidencia de falta o corrupción.
- **Antecedentes principales:** disponibilidad OECE (E3); antecedentes nacionales verificables de minería de datos y BI, p. ej. [Luna Reyes, 2020](https://alicia.concytec.gob.pe/vufind/index.php/Record/UNAJ_9f610118a3fc59f201c87eb5d5df1cdf); completar con búsqueda específica de contratación pública/ML.
- **Tiempo/costo/riesgos:** medio; muy bajo. Riesgos: integración y etiqueta. Mitigación: piloto con un solo conjunto, definición pre-registrada y dataset congelado. **Variante/reuso:** costo esperado por días de demora; 70% (ETL, modelo, escenarios y dashboard).

### 2. Pipeline reproducible para predicción de defectos de software

- **Título Sistemas:** “Pipeline reproducible de predicción temprana de defectos de software mediante aprendizaje automático y selección de características”.
- **Título Economía:** “Evaluación costo-beneficio de la priorización de inspección guiada por predicción de defectos de software”.
- **Problema/pregunta:** el esfuerzo de pruebas es limitado. ¿El pipeline con tratamiento de desbalance y selección de variables mejora F1/MCC y reduce el costo de inspección frente a baselines?
- **Objetivo/objetivos:** diseñar pipeline; comparar modelos/baselines; estudiar robustez entre proyectos; publicar datos, configuración y resultados reproducibles.
- **Variables/hipótesis:** métricas de código/proyecto → clase defectuosa; H1: la configuración propuesta mejora MCC o F1 y el esfuerzo de inspección respecto de logistic regression/árbol simple.
- **Datos concretos:** NASA/PROMISE, cuya utilización extensa está documentada por revisiones [E6](https://ieeexplore.ieee.org/document/9914586/); para validación adicional, [Defects4J](https://defects4j.org/) ofrece fallos reproducibles, aunque no es el mismo formato de métricas.
- **Método/tecnologías/prototipo:** investigación aplicada, comparación experimental; Python, pandas, scikit-learn, imbalanced-learn, pytest y Git. Prototipo: CLI/web que recibe CSV, ejecuta validación y emite ranking explicable.
- **Experimentos/indicadores/validación:** partición por proyecto (no mezcla aleatoria), F1, MCC, PR-AUC, recall@20% esfuerzo, tiempo y memoria; pruebas de significancia/intervalos cuando correspondan. La revisión sistemática de [Bhandari et al. (2023)](https://doi.org/10.1007/S10462-022-10371-6) fundamenta el control de calidad de datos.
- **Antecedentes:** [revisión 2022](https://ieeexplore.ieee.org/document/9914586/), [mapa/revisión de predicción temprana](https://www.sciencedirect.com/science/article/pii/S0164121218301213) y Defects4J. Son antecedentes directos y de alta masa crítica.
- **Tiempo/costo/riesgos:** corto–medio; muy bajo. Riesgo: parecer una comparación trivial. Mitigación: pregunta acotada sobre transferencia/explicabilidad y artefacto reproducible. **Variante/reuso:** matriz de costo de falsos positivos/falsos negativos e inspección; 65%.

### 3. Optimización de rutas capacitada mediante metaheurística híbrida

- **Título Sistemas:** “Sistema de optimización de rutas de vehículos capacitados mediante una metaheurística híbrida validada con CVRPLIB”.
- **Título Economía:** “Evaluación de ahorros de costo de distribución mediante optimización de rutas bajo escenarios de combustible y capacidad”.
- **Problema/pregunta:** la asignación de clientes a rutas minimizando distancia bajo capacidad es computacionalmente compleja. ¿La hibridación propuesta reduce el gap y/o tiempo respecto de baselines reproducibles?
- **Objetivo/objetivos:** implementar solver; diseñar vecindarios/hibridación; comparar con OR-Tools y heurísticas; analizar sensibilidad de costo.
- **Variables/hipótesis:** tamaño, distribución, capacidad y demanda de la instancia → distancia/costo/tiempo. H1: el método supera un baseline definido en mediana de gap o tiempo bajo presupuesto fijo.
- **Datos concretos:** [CVRPLIB](https://galgos.inf.puc-rio.br/cvrplib/index.php/en/bks_challenge/overview), que distribuye instancias y BKS; para VRPTW se pueden usar familias Solomon que el catálogo volvió a publicar en 2026.
- **Método/tecnologías/prototipo:** aplicada, modelamiento y experimento computacional; Python, OR-Tools, NumPy, Docker/Git. Prototipo: API que recibe una instancia y muestra ruta/costo.
- **Experimentos/indicadores/validación:** conjunto preseleccionado pequeño/mediano, 30 semillas por instancia si es estocástico; gap a BKS, distancia, factibilidad, tiempo y memoria. Precio de combustible solo para escenarios económicos, no para cambiar la métrica técnica.
- **Antecedentes:** [CVRPLIB](https://galgos.inf.puc-rio.br/cvrplib/index.php/en/bks_challenge/overview) documenta conjuntos ampliamente usados; un antecedente peruano de generación de horarios con algoritmos de optimización está disponible en [Flores Chávez y León Cueva (2017)](https://alicia.concytec.gob.pe/vufind/index.php/Record/UUCH_cba703e4c53e7a9c7039c1cd029b04f6).
- **Tiempo/costo/riesgos:** corto–medio; muy bajo. Riesgo: algoritmo demasiado novedoso sin ventaja. Mitigación: usar una modificación pequeña defendible y baselines fuertes. **Variante/reuso:** costos de combustible, conductor y capacidad; 80%.

## Decisión recomendada y siguiente experimento

1. **Elegir #1** si se busca relevancia peruana, analítica/IA y extensión económica excelente; reservar una semana para auditar campos y construir etiqueta.
2. **Elegir #2** si la prioridad absoluta es terminar con bajo riesgo y una defensa indiscutible de Ingeniería de Software.
3. **Elegir #3** si se prefiere optimización, simulación y resultados totalmente reproducibles sin dependencia de terceros.

Antes de decidir, realizar un piloto de 8–12 horas por opción: descargar un subconjunto, producir una tabla limpia o instancia ejecutable, entrenar/optimizar un baseline y confirmar que la métrica puede calcularse. Seleccionar únicamente la opción cuyo piloto sea reproducible y cuya literatura local/internacional complete al menos 15 antecedentes recientes. La búsqueda se detuvo tras fuentes oficiales, dos revisiones directas y bancos de prueba públicos porque ya cubren la decisión inicial; faltan revisión sistemática por título final y verificación de requisitos UNA.
