# Guía de trabajo para agentes

## Propósito y fase actual

Este repositorio está en la **fase de exploración y selección de tema** para una tesis de la UNA Puno. Su objetivo actual es comparar temas candidatos con evidencia verificable sobre antecedentes, datos, factibilidad, tiempo, costo y encaje disciplinar. Puede haber **varios perfiles de tesis en desarrollo a la vez**; ninguno se trata como tema final hasta que una decisión lo registre expresamente.

## Punto de partida

1. Lee `README.md`, `00_gestion/perfiles/README.md` (y los perfiles activos que contenga), `00_gestion/pendientes.md`, `00_gestion/decisiones.md` y `00_gestion/cronograma.md`.
2. Para búsqueda o análisis de temas, lee `01_exploracion-tema/README.md`, los criterios en `01_exploracion-tema/00_criterios/` y la evidencia existente en sus subcarpetas.
3. Para calibrar exigencia por facultad, usa únicamente las colecciones listadas en `00_gestion/repositorios-tesis-una.md`; no inventes tesis ni resultados que no aparezcan al filtrar.
4. Antes de afirmar requisitos UNA, revisa únicamente las fuentes oficiales en `02_normativa/`. Si faltan, registra un pendiente.

## Organización por fase

- `00_gestion/`: estado, decisiones, pendientes, reuniones, personas, trámites y `perfiles/` (uno o varios perfiles de tesis en desarrollo, cada uno con su propio estado).
- `01_exploracion-tema/`: evidencia provisional para seleccionar tema; no es redacción de tesis.
  - `00_criterios/`: rúbrica y reglas de evaluación.
  - `01_temas-candidatos/`: fichas comparables de propuestas, una por tema cuando se requiera.
  - `02_antecedentes/`: búsquedas, matriz, fichas de lectura y PDFs de literatura.
  - `03_datos-disponibles/`: catálogos, diccionarios y pruebas de disponibilidad; en `datos/original/` nada se modifica y todo derivado se reproduce desde `datos/scripts/`.
  - `04_factibilidad/`: pilotos, estimaciones de tiempo/costo y matriz de riesgos.
  - `05_informes/`: informes de investigación y decisiones recomendadas.
- `02_normativa/`: reglamentos y formatos oficiales, conservados sin modificación.
- `03_proyecto/`: proyecto de tesis una vez elegido el tema; `referencias.bib` es la única bibliografía BibTeX para LaTeX.
- `04_borrador/`: redacción LaTeX de la tesis.
- `05_entregables/`: material enviado o presentado; las versiones enviadas llevan fecha ISO.
- `99_archivo/`: material retirado que se conserva; no se elimina sin autorización.

## Reglas de evidencia e integridad

- No inventes tesis, autores, DOI, datos, resultados, reglamentos ni requisitos institucionales.
- Distingue evidencia, interpretación y propuesta. En exploración, cada afirmación material debe tener enlace o referencia verificable y fecha de consulta cuando sea relevante.
- No ingreses bibliografía exploratoria a `03_proyecto/referencias.bib` hasta que el tema sea elegido. Mantén enlaces y fichas en `01_exploracion-tema/02_antecedentes/`.
- Una ficha candidata debe incluir: formulación como Sistemas, posible extensión económica, fuente concreta de datos, restricciones, método, indicadores, tiempo/costo, riesgos y evidencia.
- No confundir una señal/anomalía de un modelo con una conclusión causal, legal o ética.
- Registra decisiones relevantes en `00_gestion/decisiones.md` y reuniones en `00_gestion/reuniones/AAAA-MM-DD-tema.md`.

## Transición a la tesis

Al elegir tema, registra la decisión en `00_gestion/decisiones.md`, marca su perfil en `00_gestion/perfiles/` como `elegido` y crea/migra solo el material confirmado hacia `03_proyecto/`. Los demás perfiles activos se marcan `descartado` con su razón, o quedan `en exploración`/`en desarrollo` si se conservan como respaldo. La evidencia descartada permanece en exploración o se archiva. LaTeX se usa solo en `03_proyecto/` y `04_borrador/`; los PDF compilados van a `output/` y no se versionan.

## Al cerrar una tarea

Actualiza los archivos de gestión afectados, preserva los archivos no relacionados e indica qué se creó, movió o modificó.
