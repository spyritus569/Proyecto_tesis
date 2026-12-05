# Guía para parafrasear la Metodología del perfil v8 (2026-11-23)

**Fuente:** sección Metodología de `secciones/contenido.tex` (líneas 79 a 89, seis párrafos), idéntica en el v8 y el v7. Esta guía no es parte del perfil; sirve para reescribir sin alterar el diseño. Los párrafos son cortos y dependen unos de otros, así que se reescriben **por unidad**, no oración por oración.

## 1. Idea central (para no perder el sentido)

Cada expediente lo revisa tres veces el **mismo revisor**, una con cada modalidad: manual (M), solo reglas (R) e híbrida (H). Se compara el tiempo entre modalidades sobre los mismos expedientes, para que las diferencias no vengan de que unos expedientes sean más difíciles que otros.

**Secuencia** = uno de los seis órdenes posibles de las tres modalidades: MRH, MHR, RMH, RHM, HMR, HRM. El texto original no lo dice así de explícito. Al parafrasear, conviene decirlo una vez.

## 2. Unidades de parafraseo

### Unidad A. Diseño y muestra (párrafos 1 y 2, líneas 79 y 81)

**Qué dice:** tipo de investigación, marco (Ciencia del Diseño), diseño experimental, unidad de análisis, población, muestra, criterios de elegibilidad, exclusión, regla de piloto, diagnóstico previo y congelamiento del protocolo.

| Debe conservarse | Valor |
|---|---|
| Tipo | aplicada, cuantitativa, explicativa y evaluativa |
| Marco | Ciencia del Diseño (citas hevner2004, peffers2007) |
| Diseño | experimental intragrupo de medidas repetidas con contrabalanceo de orden (cita hernandez2014) |
| Unidad de análisis | expediente técnico autorizado con Estudios Básicos, un Estudio de Demanda y un Proyecto de Demolición utilizables |
| Muestra | no probabilística e intencional, **18** expedientes elegibles |
| Elegibilidad | seis especialidades de la clasificación interna, dos componentes profundos, PDF con texto extraíble o fuentes equivalentes para Demanda y Demolición |
| Exclusión | escaneos sin capa textual, porque no se usará OCR |
| Regla de piloto | si no se reúnen 18, el estudio se declara piloto de factibilidad y solo da resultados descriptivos |
| Diagnóstico | **3** expedientes adicionales, fuera de la muestra, para el diagnóstico manual previo |
| Congelamiento | protocolo, instrumentos, reglas y versión del sistema, antes de medir; si un defecto obliga a modificarlos, el expediente afectado se repite con la versión congelada |

### Unidad B. Intervención y asignación (párrafo 3, línea 83). No se simplifica.

**Qué dice:** qué hace cada modalidad, práctica, aleatorización y reparto entre revisores.

| Debe conservarse | Valor |
|---|---|
| Manual | protocolo sin asistencia del sistema |
| Solo reglas | ejecuta las reglas comunes de las seis especialidades |
| Híbrida | conserva esas reglas y añade recuperación de fragmentos, extracción estructurada de datos y contraste de coincidencias entre memoria, anexos, cajetines, listados y cuadros de Demanda y Demolición |
| Práctica | dos revisores especialistas, una sesión no medida, un expediente externo a la muestra |
| Aleatorización | tras verificar elegibilidad, semilla registrada reparte los 18 expedientes entre las **6** secuencias, **3** por secuencia |
| Reparto | revisor 1: 2, 1, 1, 2, 2, 1 por secuencia; revisor 2: el complemento (1, 2, 2, 1, 1, 2) |
| Carga | **9** expedientes por revisor; cada revisor aplica **cada modalidad 9 veces**; 54 sesiones en total |
| Orden y memoria | orden de sesiones aleatorizado dentro de cada secuencia; **mínimo 7 días** entre condiciones sobre el mismo expediente |
| Revisor fijo | cada expediente conserva el mismo revisor |
| Amenazas | orden y periodo se registran como amenazas de aprendizaje y memoria |

Cuadro de apoyo (entendimiento, no va al perfil):

| Secuencia | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|
| Revisor 1 | 2 | 1 | 1 | 2 | 2 | 1 | 9 |
| Revisor 2 | 1 | 2 | 2 | 1 | 1 | 2 | 9 |

Observación abierta: con 2, 1, 1, 2, 2, 1 un revisor por separado no ve todos los órdenes el mismo número de veces; el equilibrio de tres por secuencia es del conjunto. El texto lo cubre al registrar orden y periodo como amenaza.

### Unidad C. Medición y análisis (párrafos 4, 5 y 6, líneas 85, 87 y 89)

**C1. Tiempo (línea 85)**

| Debe conservarse | Valor |
|---|---|
| Inicio | entrega del expediente y el protocolo de la condición |
| Cierre | el revisor registra los hallazgos confirmados en la ficha |
| Ficha | inicio, pausa, reanudación y cierre |
| Pausas | las ajenas a la tarea no cuentan en el tiempo neto |
| Modalidad asistida | incluye el tiempo de examen, aceptación o rechazo de alertas |
| Tiempos aparte | Demanda y Demolición por separado; sistema: duración de reglas, recuperación e inferencia |
| Complementario | tiempo operativo total = tiempo humano + tiempo de máquina |

**C2. Verdad de referencia e instrumentos (línea 87)**

| Debe conservarse | Valor |
|---|---|
| Verdad de referencia | dos especialistas **distintos de los revisores**, independientes, para Demanda y Demolición |
| Discrepancias | por consenso; se reporta kappa (cohen1960) |
| Técnica | observación estructurada |
| Instrumentos | ficha de tiempos, ficha de reglas, ficha de verdad de referencia, registro de trazabilidad |
| Aceptación experta | proporción de alertas profundas consideradas correctas y útiles |
| Trazabilidad profunda | proporción con regla, archivo, localizador, evidencia y decisión humana registrados |
| Seis especialidades comunes | cobertura de reglas aplicables, ejecución correcta y trazabilidad; **no** F1 semántico ni validación profunda |
| Híbrida | además registra versión del modelo, modelo de incrustaciones, plantilla de instrucción, parámetros y fragmentos recuperados |

**C3. Análisis (línea 89)**

| Debe conservarse | Valor |
|---|---|
| Resultado principal | tiempo humano neto por expediente |
| Descripción | mediana y rango intercuartílico, o media y desviación estándar, según corresponda |
| Tres modalidades | Friedman (friedman1937), para el tiempo general y la suma de los tiempos profundos |
| Pares | manual vs reglas, reglas vs híbrida, manual vs híbrida: Wilcoxon con corrección de Holm en cada familia (wilcoxon1945, holm1979) |
| Tamaños de efecto | valores p, intervalos de confianza, W de Kendall para Friedman y correlación biserial de rango para Wilcoxon (cureton1956) |
| Calidad | por expediente y modalidad frente a la verdad de referencia: VP, FP y FN → precisión, exhaustividad, F1 (sokolovaLapalme2009) |
| F1 | manual, reglas e híbrido se reportan descriptivamente |
| No inferioridad | híbrido frente a manual y frente a reglas, si los límites inferiores de los intervalos bootstrap pareados bilaterales al **97.5 %** de la diferencia F1 (híbrido menos comparador) son **≥ −0.05** (efronTibshirani1993) |

## 3. Qué sí puede cambiar al parafrasear

- Orden de las ideas dentro de cada unidad y conectores.
- Nombres descriptivos ("revisores especialistas" por "dos profesionales"), siempre que no se pierda que son distintos de los de la verdad de referencia.
- Mover la definición de "secuencia" al primer uso, como una aclaración propia.

## 4. Lista de control tras reescribir

- [ ] Aparecen 18, 3, 6, 3 por secuencia, 9, 7 días, 97.5 % y −0.05.
- [ ] Reparto 2, 1, 1, 2, 2, 1 y su complemento, sin cambios.
- [ ] "Mismo revisor por expediente" y "verdad de referencia con especialistas distintos de los revisores".
- [ ] Las tres definiciones de modalidad con sus componentes.
- [ ] Todas las citas \parencite conservadas con la misma clave.
- [ ] Ninguna afirmación nueva (por ejemplo, no atribuir equilibrio perfecto por revisor ni mejorar la calidad de la manual).
- [ ] Longitud: la sección completa sigue cabiendo en el límite de 15 páginas del Formato 1 (el v8 tiene 9).

## 5. Pendientes del v6/v8 que afectan esta sección (siguen abiertos)

Nivel de confianza y definición del F1 por expediente, calidad de la revisión manual de la parte común, quién registra el tiempo, dirección del Wilcoxon en la hipótesis profunda, criterio de "ejecución correcta" y orden del diagnóstico respecto del consentimiento. Ver `revision-metodologica-perfil-v8-jurado-2026-10-16.md`. Parafrasear no los resuelve; conviene cerrarlos antes de congelar el texto.
