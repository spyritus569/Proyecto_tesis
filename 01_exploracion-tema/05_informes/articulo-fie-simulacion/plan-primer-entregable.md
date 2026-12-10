# Plan seguido para el primer artículo FIE con datos simulados

**Fecha:** 2026-12-10

**Estado:** primer borrador para revisión docente; perfil de tesis en exploración.

**Propósito:** mostrar la estructura y un análisis reproducible antes de contar con datos reales. No constituye evidencia empírica ni un artículo listo para publicación.

## 1. Punto de partida

Se tomó como base el [proyecto FIE de arquitectura vigente](../2026-12-05-proyecto-fie-ia-arquitectura-corregido.md), actualizado el 10 de diciembre: productividad de la revisión de consistencia entre memoria descriptiva y planos, función de producción y costo por comprobación correcta. Para la presentación se revisó el artículo [Producción de alfalfa en Puno](../../02_antecedentes/articulos%20FIE%20de%20referencia/Producción%20de%20alfalfa%20en%20Puno.pdf), de Sabino Edgar Mamani-Choque y coautores, y se tomaron como referencia sus títulos bilingües, resúmenes, secciones numeradas, tablas y figuras.

## 2. Trabajo realizado

1. **Delimitación.** Se planteó un ejercicio para revisión del docente con identificación visible de los datos simulados y sin DOI, fechas editoriales ni publicación ficticios.
2. **Diseño sintético.** Se construyó con Python una asignación de 120 sesiones, diez revisores, doce expedientes ficticios, dos modalidades, tres duraciones y cuatro zonas. Se verificó el equilibrio de cinco sesiones por cada combinación modalidad × duración × zona, así como el balance por revisor.
3. **Generación de datos.** Se establecieron semillas reproducibles y valores ilustrativos para duraciones, comprobaciones, tasas de clasificación y costos. Se creó un escenario principal y dos alternativas, incluida una sin efecto de IA impuesto.
4. **Análisis y gráficos.** Se calcularon productividad agregada, sensibilidad condicionada a los ítems revisados, falsas alertas y costo unitario. Se ajustó un modelo Poisson descriptivo y se generaron cuatro gráficos; el rango de la matriz y la convergencia se comprobaron sin afirmar inferencia causal.
5. **Redacción y presentación.** Se elaboró el artículo en Word con resumen y abstract, introducción, materiales y métodos, resultados, discusión, conclusiones y referencias. Los logotipos del repositorio se incorporaron a la cabecera. Se generó un PDF a partir del contenido del Word mediante ReportLab.
6. **Comprobación.** El programa se ejecutó dos veces: los once archivos de datos, tablas y figuras conservaron el mismo hash. Se revisó visualmente el PDF de cinco páginas. El convertidor del entorno no permitió renderizar el DOCX: sus saltos de página aún deben revisarse directamente en Word.

Los archivos y las instrucciones están en el [directorio del entregable](README.md). La simulación, sus supuestos, el código y los datos generados deben permanecer identificados como tales.

## 3. Ajustes y límites respecto del plan original

- La asignación cumple los balances verificados, pero el orden se baraja y no implementa la secuencia ABBA/BAAB del proyecto. No se ejecutó la prueba de 10 000 permutaciones: falta concretar el mecanismo de asignación y sus restricciones conjuntas. Tampoco se hizo una prueba de no inferioridad porque no se ha fijado su margen.
- La sensibilidad se calcula únicamente entre las discrepancias de ítems revisados; no puede interpretarse como sensibilidad sobre todas las discrepancias del lote. Los tiempos y costos son supuestos, no mediciones ni cotizaciones.
- El PDF es una composición independiente con el mismo contenido y puede tener saltos distintos de Word. La referencia de Noy y Zhang está identificada como documento de trabajo y sus metadatos y enlace requieren verificación antes de un eventual envío.
- Las cifras y diferencias generadas sirven para ensayar tablas y análisis; no prueban hipótesis ni describen el desempeño de una consultora.

## 4. Decisiones y pasos pendientes

1. Confirmar con el tesista nombre, afiliación, correo y ORCID; acordar con el docente la posible coautoría y sus requisitos de extensión y presentación.
2. Revisar el Word en Microsoft Word y atender las observaciones del docente sobre contenido, diseño y referencias.
3. Para la investigación real, obtener autorización y consentimientos, verificar revisores y expedientes, calibrar tiempos y costos, y definir la matriz de referencia, el margen de calidad y el protocolo de aleatorización.
4. Recolectar datos reales protegidos, rehacer el análisis conforme al protocolo aprobado y sustituir resultados, tablas, figuras, resumen y conclusiones antes de considerar cualquier publicación.
