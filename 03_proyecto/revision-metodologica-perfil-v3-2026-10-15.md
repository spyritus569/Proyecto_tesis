# Revisión metodológica del perfil de Sistemas (v3, 2026-10-15)

**Documento revisado:** `03_proyecto/perfil-proyecto-tesis-sistemas-2026-10-15-v3.docx` (5 páginas; límite del Formato 1: 15).
**Rol de la revisión:** auditoría tipo jurado, no es dictamen oficial ni sustituye la plataforma PILAR.
**Fecha:** 2026-10-15. **Versión del informe:** 3 (ver historial al final).
**Calibración usada:** cuatro perfiles de referencia en `01_exploracion-tema/02_antecedentes/Perfiles de referencia/` (ver `2026-10-15-calibracion-perfiles-aprobados.md` en esa carpeta).

## 1. Veredicto

**Apto con observaciones subsanables.** El fondo (intervención definida, comparación pareada, verdad de referencia, métricas, límites) es más riguroso que el de los perfiles aprobados usados como referencia. Las observaciones son de forma, de sustento bibliográfico y de atribución del efecto.

## 2. Qué se confirma y qué se retira tras contrastar con los perfiles aprobados

Evidencia: el perfil B1-2024-3428 (aprobado) sigue el orden del Formato 1 del repo, sin línea/sub línea, problema formulado, marco teórico ni anexos. El perfil de Carlos (aprobado) usa una estructura ampliada. Dos estructuras distintas fueron aprobadas, por lo que **la estructura del v3 no es un defecto bloqueante**.

### Retirado o rebajado respecto de revisiones anteriores

| Observación anterior | Estado | Razón |
|---|---|---|
| Faltan antecedentes de la UNA Puno | Retirada | Ninguno de los perfiles de referencia los exige. |
| Antecedentes nacionales tangenciales (Cabrera, Huamán, Ballena, Enriquez) | Opcional | B1 fue aprobado con nacionales tangenciales (truchas, embarcaciones, estacionamiento). Retirarlos es una decisión de foco, no un requisito. |
| Faltan planteamiento y formulación del problema | Opcional | El Formato 1 pide describir el problema dentro de la justificación; B1 no lo formula aparte. |
| Falta marco teórico | Retirada | B1 no lo tiene. |
| Faltan anexos (matriz, operacionalización, instrumentos) | Opcional | Solo Carlos los incluye. Útiles, no exigidos por B1. |
| Falta hipótesis general y específicas | Retirada | B1 tiene una sola hipótesis. |
| Objetivos "son tareas, no resultados" | Retirada | Los de B1 son tareas (construir, entrenar, implementar). Basta numerarlos. |
| Nota de prensa como respaldo débil | Retirada | B1 usa fuentes periodísticas y entrevistas de radio. |
| Presupuesto: desarrollo pagado, libros, proyector | Retirada | Los presupuestos aprobados van de S/ 2,800 a S/ 67,459 y pagan desarrollo. Solo cabe actualizar con cotizaciones. |
| Referencias incompletas | Rebajada a menor | B1 tiene un DOI vacío y una fuente "s.f.". Igual conviene completarlas. |
| Tamaño de muestra sin potencia | Rebajada | Castillo pasó con n = 9. Declarar que el piloto ajusta el tamaño basta. |
| Falta línea y sub línea | No confirmada | B1 no las incluye. Sigue como pendiente administrativo (director adscrito a sub línea, RR 0924). |

### Confirmado por al menos un perfil aprobado

1. **Declarar nivel, tipo y diseño con sustento bibliográfico y diagrama.** B1: explicativo, experimental, pre-experimental, citando a Hernández Sampieri, Bernal y Espinoza Montes, con esquema `X → O`. El v3 solo dice "aplicada, cuantitativa y evaluativa" y no declara nivel ni diseño con cita. Propuesta: aplicada, nivel explicativo, diseño pre-experimental de medidas repetidas (un grupo, dos condiciones), con esquema `O₁ (manual) – X – O₂ (asistida)`. La nota de Castillo desaconseja "cuasi-experimental".
2. **Hipótesis nula y alternativa formales.** B1 y Carlos las declaran. El v3 las implica pero no las escribe.
3. **Variables explícitas.** B1 nombra variable independiente y dependiente. Propuesta: independiente = condición de revisión (manual / asistida con sistema híbrido); dependiente = eficiencia (tiempo por caso); resultado de control = calidad de hallazgos y trazabilidad.
4. **Población y muestra separadas, con cita del muestreo.** B1 define población numérica y cita a Reales et al. (2022) para el muestreo no probabilístico. El v3 define unidad de análisis y muestra, pero no la población ni cita el tipo de muestreo.
5. **Técnica e instrumento nombrados.** B1: observación con cámara. El v3 debe nombrar la técnica (observación estructurada) y los instrumentos (ficha de registro de tiempos, ficha de verdad de referencia).
6. **Impactos con contenido en los cuatro rubros.** B1 y Carlos y Castillo lo hacen, incluido el ambiental. El v3 los descarta con una frase.
7. **Recursos con la pila tecnológica nombrada.** B1 lista modelo, framework, base de datos, API y herramientas. El v3 dice "herramientas de desarrollo" y "modelo de lenguaje" sin nombrar ninguno.
8. **Antecedentes rotulados nacional / internacional.** El Formato 1 lo pide; B1 los rotula.
9. **Antecedentes sobre la tecnología central.** Los antecedentes internacionales de B1 tratan la misma tecnología del título (YOLO, OCR). El v3 tiene antecedentes de comprobación de cumplimiento, no de recuperación aumentada ni modelos de lenguaje.

### Observaciones de calidad metodológica (no condicionan la aprobación según los perfiles de referencia)

Son mejoras, ninguna de las referencias las cumple:

- **Atribución al componente RAG.** El título lo nombra y el diseño compara solo manual contra asistida. Opción: objetivo secundario opcional "solo reglas contra reglas más RAG", o ajustar el alcance de la conclusión.
- **Efecto de arrastre.** El mismo especialista revisa el mismo caso en ambas condiciones; declarar intervalo de lavado o amenaza a la validez.
- **Circularidad.** Los especialistas de la verdad de referencia también revisan; reportar acuerdo entre evaluadores (kappa) en la segunda revisión.
- **Metodología de desarrollo.** No nombra proceso (por ejemplo Scrum, como Castillo).
- **Delimitación del modelo.** No se identifica modelo, versión ni plantilla; solo se promete registrarlos.

## 3. Observaciones abiertas, por prioridad

**Alta**
1. Sustentar el componente de recuperación aumentada y modelos de lenguaje con antecedentes verificados (p. ej. Lewis et al., 2020, NeurIPS: <https://papers.nips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html>). Verificar cada referencia nueva antes de incorporarla.
2. Declarar nivel, tipo y diseño con cita y diagrama.
3. Escribir H₀ y H₁ y la pregunta de calidad (umbral de "deterioro relevante").
4. Resolver las inconsistencias internas: "ASITEC" en Recursos frente a la anonimización en Localización; "autorización confirmada" frente a `pendientes.md`; "dos responsables" frente a "el tesista".

**Media**
5. Cuantificar el problema (tiempo actual de revisión, tasa de omisiones) con un diagnóstico previo; Carlos lo hace con su propia serie.
6. Escribir los cuatro impactos con contenido.
7. Nombrar la pila tecnológica y el modelo de lenguaje en Recursos.
8. Rotular antecedentes por ámbito y, si se desea foco, retirar los nacionales tangenciales o moverlos a la justificación.
9. Añadir citas de metodología (Hernández Sampieri et al., 2014; Bernal, 2010; Reales et al., 2022 para muestreo intencional), siguiendo la práctica de B1.

**Baja**
10. Título: añadir "Puno" (B1 y Carlos lo incluyen). Opción de 22 palabras: *Efecto de un sistema híbrido trazable de reglas y recuperación aumentada en la eficiencia de revisión documental de expedientes técnicos, Puno 2026*. Máximo permitido: 25 palabras.
11. Cronograma: añadir hitos de presentación del borrador y sustentación (B1 los incluye).
12. Quitar la mención al ámbito "jurídico" en "Uso de los resultados".
13. Completar referencias: Kuijper (sin URL), Huamán y Salinas (sin universidad), Beach/Zhang/Zou (sin volumen ni páginas).
14. Resumen: declarar los resultados esperados.

## 4. Limitaciones de esta revisión

- Los PDF de referencia se leyeron por extracción de texto; las fórmulas de la matriz de Carlos salieron parcialmente ilegibles.
- No se consultó directamente el repositorio de la UNA Puno; la búsqueda web no devolvió tesis de ese repositorio sobre el tema.
- Ningún perfil de referencia demuestra la regla de aprobación; solo muestran lo que fue aprobado.
- No se editó el perfil v3.

## 5. Historial de esta revisión

| Versión | Cambio |
|---|---|
| 1 | Dictamen inicial contra el Formato 1 del repo. |
| 2 | Contraste con Castillo, el proyecto MYPE del usuario y el perfil de Carlos. Se retira la observación sobre antecedentes locales. |
| 3 | Contraste con B1-2024-3428. Se retiran las exigencias de marco teórico, problema formulado, anexos e hipótesis múltiples; se confirman las demás. |
