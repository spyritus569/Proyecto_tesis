# Artículo FIE: ejercicio con datos simulados

Este directorio contiene un borrador académico para revisión docente; no es un estudio ejecutado ni acredita resultados de una consultora. El perfil FIE permanece en exploración. Los nombres de autor, afiliación, correo, ORCID y la eventual coautoría siguen pendientes de confirmación.

El [plan seguido para el primer entregable](plan-primer-entregable.md) documenta las etapas realizadas, verificaciones, ajustes y decisiones pendientes.

## Reproducir

Con Python 3.12 y los paquetes `numpy`, `pandas`, `matplotlib` y `python-docx` instalados, desde la raíz del repositorio:

```powershell
py -3 01_exploracion-tema/05_informes/articulo-fie-simulacion/scripts/generar.py
```

La semilla es 20261210; la simulación utiliza además la semilla 20261310 para la generación de resultados. El script genera tres CSV sintéticos, resúmenes CSV, parámetros JSON, cuatro figuras PNG y el Word. El PDF se genera a partir del contenido del Word con `scripts/exportar_pdf.py`, Python 3, `python-docx` y `reportlab`; esta conversión independiente puede presentar saltos de página distintos de Word. Los resultados pueden variar con versiones distintas de las bibliotecas; conserve las versiones usadas para cualquier comparación formal. Los CSV son generados, no contienen registros observados ni datos personales.

## Supuestos y decisiones técnicas

- Diez revisores ficticios realizan doce sesiones cada uno; 12 expedientes ficticios, cuatro zonas y 24 celdas con cinco sesiones por celda. El algoritmo usa pares de revisores con particiones complementarias y verifica el balance. No incorpora un protocolo ABBA/BAAB: el orden se baraja y no debe confundirse con el diseño definitivo.
- Duraciones de 0,5, 1 y 1,5 horas; 65 a 90 ítems elegibles; tasas de discrepancia y errores elegidas para la demostración; S/ 40 por hora laboral y S/ 8 por hora digital asistida. No son observaciones ni cotizaciones.
- Cada archivo describe una realización sintética: escenario principal con parámetro logarítmico de IA 0,18, menor 0,08 y sin mejora 0. El último expresa ausencia de efecto impuesto, no garantiza diferencias muestrales nulas. Las simulaciones comparten semilla, aunque las distribuciones dependientes del escenario pueden consumir números aleatorios de forma distinta.
- La sensibilidad está condicionada a ítems revisados; la tasa de falsas alertas usa como denominador los ítems consistentes revisados. No se simula la verdad de los ítems no revisados, por lo que no se estima sensibilidad sobre el lote completo.
- El modelo PPML verifica rango y convergencia; solo proporciona un ajuste descriptivo. No se ejecuta la prueba de 10 000 permutaciones del proyecto porque el mecanismo final de asignación y las restricciones de orden y expediente aún no están definidos de modo verificable. Tampoco se estima no inferioridad, pues no se ha fijado el margen. Completar estas decisiones antes de cualquier inferencia real.

## Sustitución futura por datos reales

Obtener autorización y consentimientos, inventariar expedientes, calibrar duraciones y tarifas, fijar matriz de referencia y margen de calidad, y aprobar el mecanismo de aleatorización. La base real y los resultados deberán tratarse por separado, con protección de confidencialidad, y el análisis y el artículo deberán rehacerse. Nunca renombrar como observaciones los CSV sintéticos.
