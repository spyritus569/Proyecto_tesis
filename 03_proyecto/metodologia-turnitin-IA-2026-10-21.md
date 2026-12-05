# Metodología de investigación (versión entregada a Turnitin, 21-oct-2026)

**Fuente:** `C:\Users\servidor\Downloads\IA.pdf`, informe de Turnitin de `perfil-proyecto-tesis-sistemas-Final_v1.pdf` (entrega del 21 oct 2026). Sección IX, líneas 188 a 275 del informe (páginas 6 a 8 del PDF). Transcripción literal; las citas se conservan como aparecen.

**Aviso:** esta es la versión entregada a Turnitin, no el texto actual del repo. La metodología de `secciones/contenido.tex` (v8) tiene la misma estructura y cifras, con redacción distinta en varios puntos.

---

## IX. Metodología de investigación

### Enfoque y diseño de la investigación

La investigación será aplicada, cuantitativa, explicativa y evaluativa. Se empleará la Ciencia del Diseño para identificar el problema, definir los requisitos, construir el artefacto de software y evaluar su utilidad operativa (Hevner et al., 2004; Peffers et al., 2007). El contraste empírico responderá a un diseño experimental intragrupo de medidas repetidas con contrabalanceo de orden (Hernández Sampieri et al., 2014).

### Unidad de análisis, población y muestra

La unidad de análisis será un expediente técnico autorizado que contenga el conjunto documental de Estudios Básicos junto con un Estudio de Demanda y un Proyecto de Demolición utilizables.

La población estará conformada por los expedientes técnicos autorizados disponibles en la consultora. Mediante muestreo no probabilístico e intencional se seleccionarán dieciocho expedientes elegibles.

- **Inclusión:** Cada expediente deberá contener las seis especialidades establecidas por la clasificación interna autorizada, los dos componentes profundos y archivos PDF con texto extraíble o fuentes equivalentes para Demanda y Demolición.
- **Exclusión:** Se descartarán escaneos sin capa textual porque el sistema prescindirá de OCR.

Si no se reúne esa cantidad de unidades, el estudio se declarará piloto de factibilidad y se limitará a resultados descriptivos. Tres expedientes adicionales, excluidos de la muestra experimental, conformarán el diagnóstico manual previo.

### Procedimiento experimental

El protocolo, los instrumentos, las reglas y la versión del sistema se congelarán antes de iniciar la medición experimental; si un defecto obliga a modificarlos, el expediente afectado se repetirá íntegramente con la versión congelada.

Se compararán tres modalidades de revisión:

- **La modalidad manual** seguirá un protocolo estructurado sin asistencia del sistema.
- **La modalidad solo por reglas** ejecutará las verificaciones deterministas comunes sobre las seis especialidades.
- **La modalidad híbrida** conservará esas reglas e incorporará recuperación de fragmentos, extracción estructurada de datos y contraste de coincidencias entre memoria, anexos, cajetines, listados y cuadros del Estudio de Demanda y del Proyecto de Demolición.

Dos revisores especialistas realizarán una sesión de práctica no medida utilizando un expediente externo a la muestra. Verificada la elegibilidad, una semilla registrada asignará aleatoriamente los dieciocho expedientes a las seis secuencias posibles, ubicando tres unidades por secuencia.

El primer revisor atenderá dos, uno, uno, dos, dos y un expediente a lo largo de las seis secuencias, mientras que el segundo asumirá la distribución complementaria. Cada profesional evaluará nueve expedientes y aplicará cada modalidad nueve veces.

El orden de las sesiones se aleatorizará dentro de cada secuencia y se impondrá un intervalo mínimo de siete días de lavado entre condiciones sobre un mismo expediente. Cada expediente conservará el mismo revisor. Tanto el orden como el periodo se registrarán como amenazas de aprendizaje y memoria.

### Variables e indicadores

El tiempo humano neto iniciará con la entrega del expediente junto con el protocolo de la condición asignada y concluirá cuando el revisor registre los hallazgos confirmados en la ficha. Dicho instrumento consignará inicio, pausa, reanudación y cierre; las interrupciones ajenas a la tarea quedarán excluidas del tiempo neto.

En las modalidades asistidas se incluirá el tiempo destinado a examinar, aceptar o rechazar alertas, registrándose por separado los tiempos invertidos en Demanda y Demolición. Paralelamente, el sistema registrará de forma independiente la duración de reglas, recuperación e inferencia.

El tiempo operativo total se reportará como análisis complementario sumando el tiempo humano neto y el tiempo de máquina.

Los indicadores de calidad y trazabilidad serán:

- La aceptación experta será la proporción de alertas profundas calificadas como correctas y útiles por los especialistas de referencia.
- La trazabilidad profunda será la proporción de resultados con regla, archivo, localizador, evidencia y decisión humana registrados.
- Para las seis especialidades comunes se reportarán cobertura de reglas aplicables, ejecución correcta y trazabilidad.

Estos tres indicadores describirán cobertura y operación determinista, no F1 semántico ni validación técnica profunda. En la condición híbrida se registrarán además versión del modelo, modelo de incrustaciones, plantilla de instrucción, parámetros y fragmentos recuperados.

### Verdad de referencia, técnica e instrumentos

Dos especialistas independientes y distintos de los revisores elaborarán la verdad de referencia para Demanda y Demolición; sus discrepancias se resolverán por consenso y se informará el coeficiente kappa como medida de acuerdo inicial (Cohen, 1960).

La técnica será observación estructurada. Los instrumentos serán:

- Ficha de registro de tiempos.
- Ficha de reglas.
- Ficha de verdad de referencia.
- Registro de trazabilidad.

### Análisis estadístico

El resultado principal será el tiempo humano neto por expediente. Cada condición se describirá mediante mediana y rango intercuartílico o con media y desviación estándar según la distribución observada.

1. La prueba de Friedman contrastará globalmente las tres modalidades repetidas tanto para el tiempo general como para la suma de los tiempos profundos (Friedman, 1937).
2. Las comparaciones por pares entre revisión manual frente a reglas, reglas frente a híbrida y manual frente a híbrida emplearán la prueba de Wilcoxon aplicando la corrección secuencial de Holm en cada familia de contrastes (Wilcoxon, 1945; Holm, 1979).
3. Se reportarán valores p, intervalos de confianza, coeficiente W de Kendall para Friedman y correlación biserial de rango para Wilcoxon (Cureton, 1956).
4. La calidad profunda se calculará por expediente y modalidad frente a la verdad de referencia contabilizando verdaderos positivos, falsos positivos y falsos negativos para obtener precisión, exhaustividad y F1 (Sokolova y Lapalme, 2009); los valores de F1 manual, por reglas e híbrido se presentarán descriptivamente.
5. La no inferioridad del sistema híbrido frente a la modalidad manual y frente a la modalidad solo por reglas se confirmará si los límites inferiores de los intervalos bootstrap pareados bilaterales al 97.5 % para cada diferencia de F1 (híbrido menos comparador) resultan iguales o mayores que menos 0.05 (Efron y Tibshirani, 1993).

---

## Anexo: fragmentos resaltados por Turnitin en esta sección

Lectura visual del informe (el resaltado cian marca texto que Turnitin califica como probablemente generado con IA). Líneas del informe; verifique contra el PDF si va a basarse en esto.

| Líneas | Fragmento |
|---|---|
| 189 a 210 | Sin resaltar (enfoque, unidad de análisis, muestra, congelamiento) |
| 212 | Modalidad manual: sin resaltar |
| 213 a 217 | Modalidades solo por reglas e híbrida: resaltadas |
| 218 a 227 | Práctica, aleatorización, reparto, lavado y amenazas: resaltados |
| 229 a 237 | Tiempo humano neto, modalidades asistidas, tiempo operativo total: resaltados |
| 238 | "Los indicadores de calidad y trazabilidad serán:": resaltada |
| 239 a 246 | Tres indicadores y su aclaración: sin resaltar |
| 245 a 247 | Última oración ("En la condición híbrida se registrarán además..."): resaltada |
| 248 a 251 | Verdad de referencia: resaltada |
| 252 | "La técnica será observación estructurada...": sin resaltar |
| 253 a 256 | Lista de instrumentos: resaltada |
| 257 a 258 | "El resultado principal será el tiempo humano neto por expediente.": resaltada |
| 259 a 267 | Descripción y pruebas 1 a 3: sin resaltar |
| 268 a 275 | Pruebas 4 y 5 (calidad profunda y no inferioridad): resaltadas |
