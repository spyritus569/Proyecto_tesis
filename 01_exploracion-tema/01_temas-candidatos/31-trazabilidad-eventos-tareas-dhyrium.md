# 31 — Trazabilidad orientada a eventos para tareas interdependientes

**Estado:** piloto elegible con instrumentación.  
**Puntuación actual:** 87/100.  
**Evidencia de datos:** [cobertura Dhyrium](../03_datos-disponibles/dhyrium/cobertura-y-calidad.md) y [evaluación de trazabilidad](../03_datos-disponibles/dhyrium/evaluacion-trazabilidad-tareas.md).
**Antecedentes revisados:** [revisión 2026-09-05](../02_antecedentes/2026-09-05-revision-candidatos-dhyrium.md).

## Ruta de Ingeniería de Sistemas

**Título tentativo:** “Sistema de trazabilidad orientado a eventos para tareas interdependientes en una empresa consultora”.

El problema no es predecir retrasos con información incompleta; es que el flujo actual no representa de forma suficiente inicio, vencimiento, finalización, dependencias y reprogramaciones. La propuesta es un módulo que capture dichos eventos con validaciones, mantenga historial auditable y genere indicadores de completitud/calidad por proceso, sin usarlo para vigilar o sancionar a personas.

**Prototipo:** registro de eventos, dependencias, fechas objetivo, causas codificadas de reprogramación, validación de secuencias temporales y tablero agregado de calidad de datos.

**Método y validación:** investigación aplicada / Design Science Research; comparación antes–después en un proceso o equipo autorizado. Indicadores: completitud de campos obligatorios, proporción de secuencias temporales válidas, latencia de registro, errores de consistencia, aceptación de usuarios y trazabilidad de dependencias.

## Ruta de Ingeniería Económica

Con los mismos eventos posteriores a la instrumentación, estimar horas de coordinación/retrabajo evitadas y el costo de implementación/mantenimiento. Solo evaluar costos agregados y escenarios; no inferir productividad individual ni atribuir retrasos a personas.

## Datos y restricciones

Hay 22,698 subtareas y 10,104 asignaciones, pero no vencimientos en el flujo usado; 5,246 asignaciones no tenían finalización registrada y 408 presentaban finalización previa a la asignación en el corte 2026-09-03. Se debe instrumentar datos futuros y seudonimizar personas/proyectos.

## Piloto mínimo

Un tipo de tarea y un equipo/proyecto durante un periodo acordado. Requisitos: responsable del proceso, diccionario de eventos, reglas de validación, autorización y línea base agregada. **No necesita exportar registros históricos para comenzar.**

## Riesgos y control

- Cambios de hábito de registro: reducir campos obligatorios y registrar eventos de negocio, no actualizaciones artificiales.
- Sensación de vigilancia: tablero agregado y prohibición de uso disciplinario.
- Alcance excesivo: limitar a inicio, vencimiento, finalización, dependencia y reprogramación.

## Rúbrica

| V | D | S | A | Va | I | E | N | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 5 | 5 | 4 | 5 | 4 | 4 | 87 |
