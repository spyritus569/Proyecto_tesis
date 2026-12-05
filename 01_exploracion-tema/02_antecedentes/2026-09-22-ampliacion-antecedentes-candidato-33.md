# Ampliación de Antecedentes e Integración Metodológica — Candidato 33

**Fecha:** 2026-09-22  
**Perfil asociado:** [33-validador-documental-dhyrium.md](../01_temas-candidatos/33-validador-documental-dhyrium.md)  
**Propósito:** Ampliar la evidencia académica de alto impacto (Scopus Q1/Q2, IEEE, ScienceDirect) para la formulación en Ingeniería de Sistemas y su extensión a Ingeniería Económica, incorporando aportes internacionales (Europa, Asia, América) y del contexto peruano/andino.

---

## 1. Alineación Metodológica: Tesis de Kuijper (TU Delft, 2026) e Ingeniería de Sistemas (UNA Puno)

* **Referencia local/archivo:** `01_exploracion-tema/02_antecedentes/literatura/pdf/TKuijper_CME_MSc_thesis_report_PublicVersion.pdf`
* **Título:** *AI-assisted requirement traceability in Systems Engineering* (TU Delft, 2026).
* **Por qué es la referencia pivotal para Sistemas:**
  1. **Enfoque de Ingeniería de Sistemas (SE):** A pesar de originarse en un programa de gestión de infraestructura (CME), el núcleo de la tesis es 100 % de Ingeniería de Sistemas: gestión de requisitos, trazabilidad contractual, formateo RASE (Requirement Analysis, Specification, Extraction), grafos de conocimiento e integración con LLMs.
  2. **Independencia del modelo BIM geométrico:** Trata la evidencia documental y contractual como unidades de texto estructuradas y no estructuradas, lo cual encaja perfectamente con el problema de los expedientes técnicos peruanos (donde predominan PDFs, especificaciones técnicas, memorias descriptivas y metrados).
  3. **Evaluación Rigurosa:** Utiliza métricas cuantitativas estándar de Sistemas (Precisión, Recall, F1-score) combinadas con métricas de eficiencia operativa (tiempo de revisión manual vs. asistido).
  4. **Metodología Design Science Research (DSR):** Encaja directamente con las exigencias del jurado de la EPIIS - UNA Puno para tesis aplicadas, donde se evalúa el artefacto software dentro de un ciclo iterativo de diseño, prototipado y validación empírica.

---

## 2. Corpus Ampliado de Antecedentes Internacionales de Alto Impacto (Q1/Q2)

### Bloque A: Arquitecturas Híbridas (LLM + Knowledge Graphs + Reglas Deterministas + RAG)

1. **Lin et al. (2026)** — *Advanced Engineering Informatics* (Elsevier, Q1)  
   * **Título:** *Empowering Building Emergency Response with Large Language Models and BIM-Based Knowledge Graphs*.  
   * **Aporte:** Demuestra cómo la combinación de un Grafo de Conocimiento (KG) con LLMs supera las limitaciones de alucinación en respuestas técnicas complejas. Ofrece la justificación técnica para usar KGs o motores de reglas deterministas como "capa de verdad" sobre la cual el LLM realiza la extracción o consulta semántica.

2. **Subedi et al. (2026)** — *PlanSightRAG / arXiv Preprint & Conference Proceedings*  
   * **Título:** *PlanSightRAG: A Visual-First Multimodal RAG for Automating Question Answering and Compliance Checking for Civil Standard Plans*.  
   * **Aporte (Asia/EE.UU.):** Propone un flujo agente de 4 etapas: *Planner – Retriever – Auditor – Synthesizer*. Es clave para fundamentar cómo dividir el pipeline de validación documental en agentes especializados (retribución de cláusula, auditoría de regla determinista y síntesis de informe).

3. **Ji et al. (2026)** — *IEEE Transactions / Applied AI*  
   * **Título:** *Rule-Guided RAG and Multi-Agent Collaboration for Deterministic Legal and Technical Document Auditing*.  
   * **Aporte:** Valida la separación entre la interpretación asistida por LLM y la ejecución determinista del motor de reglas, garantizando auditabilidad al 100 % y rastreo de evidencia a nivel de folio/página.

4. **Iversen y Huang (2026)** — *Automation in Construction* (Elsevier, Q1, DOI: 10.1016/j.autcon.2025.106707)  
   * **Título:** *Leveraging large language models for BIM-based automated compliance checking*.  
   * **Aporte:** Reporta un F1 de ~97 % en interpretación de reglas. Proporciona un marco de referencia de desempeño para comparar arquitecturas basadas en LLM vs. arquitecturas híbridas.

### Bloque B: Extracción Semántica y Mapeo Computable de Cláusulas

5. **Wang, Liu et al. (2026)** — *Engineering Applications of Artificial Intelligence* (Elsevier, Q1, DOI: 10.1016/j.engappai.2025.112823)  
   * **Título:** *Translating regulatory clauses into executable codes: LLM-FuncMapper*.  
   * **Aporte (Asia - China/Singapur):** Introduce el concepto de *LLM-FuncMapper*, que convierte cláusulas textuales ambiguas en funciones ejecutables mediante prompts estructurados y funciones atómicas. Ideal para fundamentar el módulo de traducción de reglas de revisión en Dhyrium.

6. **Sun, Luo y Li (2025)** — *ACL Anthology / COLING 2025*  
   * **Título:** *A Compliance Checking Framework Based on Retrieval Augmented Generation*.  
   * **Aporte (Asia):** Estructura un framework de 3 capas: capa estática de conocimiento (normas/reglas), capa dinámica de información (documentos del proyecto) y capa computacional de recuperación e inferencia mediante grafos de eventos.

7. **Recski et al. (2025)** — *Language Resources and Evaluation* (Springer, Q2, DOI: 10.1007/s10579-024-09747-7)  
   * **Título:** *Annotated legal text corpus for technical requirement extraction*.  
   * **Aporte:** Analiza la dificultad de extraer atributos modalizados ("debe", "podrá", "se recomienda") y justifica por qué la primera versión de un validador documental debe enfocarse en reglas deterministas cuantitativas o de presencia explícita.

### Bloque C: Revisiones Sistemáticas y Diagnóstico del Estado del Arte

8. **Lee, Ji y Ostwald (2026)** — *Automation in Construction* (Elsevier, Q1, DOI: 10.1016/j.autcon.2026.106859)  
   * **Título:** *Automated compliance checking across the building lifecycle*.  
   * **Aporte:** Revisión sistemática reciente que categoriza las 5 fases esenciales de cualquier sistema de compliance: 1) Interpretación de reglas, 2) Preparación de datos, 3) Ejecución de chequeos, 4) Generación de reportes trazables, y 5) Soporte a la decisión humana.

9. **Alnuzha y Bloch (2025)** — *Journal of Information Technology in Construction (ITcon)* (Scopus Q2, DOI: 10.36680/j.itcon.2025.002)  
   * **Título:** *The Role of Machine Learning in Automated Code Checking*.  
   * **Aporte:** Destaca las barreras de ambigüedad normativa y recomienda enfáticamente los enfoques híbridos (reglas explícitas + ML/NLP) frente a soluciones exclusivamente basadas en IA generativa.

---

## 3. Antecedentes y Extensión Económica (Licitaciones Públicas y Contexto Peruano/LatAm)

### Referencias del Contexto Local y Regional

1. **AYP Digital (2025/2026):**  
   * *IA y revisión automática de expedientes técnicos en licitaciones públicas en el Perú.*  
   * **Relevancia:** Identifica que entre el 30 % y 50 % de las observaciones en licitaciones del Estado (vía SEACE / OSCE) se deben a inconsistencias formales, falta de folios, contradicciones entre memoria descriptiva y metrados, o falta de firmas y anexos obligatorios.

2. **Revista SciELO Bolivia (2026):**  
   * *Impacto de la digitalización y automatización documental en contrataciones públicas de la región andina.*  
   * **Relevancia:** Aporta datos contextualmente cercanos sobre la reducción de tiempos administrativos y el impacto de los retrabajos en expedientes técnicos de obras públicas.

3. **Alcántara López (2021) [Perú - Tesis UCV]:**  
   * *Sistema web en el proceso de gestión documental de expedientes técnicos.*  
   * **Relevancia:** Demuestra cuantitativamente reducciones de tiempo de revisión manual del 56 % al 78 %, sirviendo de línea base para comparar el impacto del validador trazable Dhyrium.

### Justificación para la Ruta de Ingeniería Económica

* **Indicador Principal de Valor Económico:** Reducción del Costo de Oportunidad y Retrabajo.  
* **Fórmula de Evaluación Económica:**  
  $$\text{Ahorro Neto} = \sum (\text{Horas Hombre Evitadas} \times \text{Costo Horario Especialista}) - (\text{Costo de Desarrollo/Licencia} + \text{Costo Operativo Cloud/API})$$
* **Impacto Financiero Indirecto:** Evitar adendas por incompatibilidades documentales en fase de ejecución de obra, las cuales en el sector público peruano suelen representar sobrecostos del 10 % al 15 % del presupuesto total del proyecto.

---

## 4. Prompt Optimizado para Herramientas de Deep Research

*(Copiar y pegar en OpenAI Deep Research, Gemini Deep Research, Perplexity Deep Research o Claude)*

```markdown
Actúa como un Investigador Principal Ph.D. en Ingeniería de Sistemas y Gestión de la Construcción (AEC / Systems Engineering). Requiero un informe de investigación bibliográfica profundo, exhaustivo y riguroso orientado a sustentar una tesis universitaria sobre: "Sistemas trazables de validación documental y verificación de requisitos en expedientes técnicos de ingeniería mediante arquitecturas híbridas (LLMs, RAG, Grafos de Conocimiento y Motores de Reglas Deterministas)".

### Objetivos de la Búsqueda:
1. Identificar artículos científicos publicados entre 2024 y 2026 en revistas indizadas de alto impacto (Scopus Q1/Q2, IEEE, ScienceDirect, Automation in Construction, Advanced Engineering Informatics, Engineering Applications of AI, ESWA).
2. Priorizar estudios originados en grupos de investigación líderes de Europa, Asia (China, Singapur, Corea del Sur, Hong Kong) y América del Norte.
3. Buscar también antecedentes y literatura técnica de América Latina (Perú, Colombia, Chile, Bolivia) sobre automatización en la revisión de expedientes técnicos, licitaciones públicas (SEACE/OSCE) y gestión documental técnica.

### Ejes Temáticos Específicos:
- Eje 1: Requirement Traceability & Automated Compliance Checking en Ingeniería de Sistemas (enfoque RASE, NLP, RAG, Knowledge Graphs y trazabilidad de evidencia documental).
- Eje 2: Architectures for Technical Document Auditing (sistemas híbridos que combinan motores de reglas deterministas con LLMs/MALLMs para evitar alucinaciones y garantizar auditabilidad del 100 %).
- Eje 3: Multi-Agent Workflows in Document Verification (patrones Agentic como Planner-Retriever-Auditor-Synthesizer aplicados a contratos, especificaciones y folios).
- Eje 4: Evaluación Económica y de Eficiencia (métricas de reducción de horas-hombre de revisión, tasa de error/falsos positivos, F1-score, y relación Beneficio/Costo en consultoras o licitaciones públicas).

### Estructura Requerida para el Informe:
Para cada artículo o antecedente hallado, proporciona:
- Cita completa en formato APA 7 con DOI activo o enlace verificable.
- Filiación institucional y país de los autores.
- Problema específico que aborda y Metodología empleada (Design Science Research, Caso de Estudio, Experimento).
- Resultados Cuantitativos Clave (Precisión, Recall, F1-score, % de reducción de tiempo de revisión).
- Relevancia directa para la validación de expedientes técnicos documentales (sin depender obligatoriamente de un modelo BIM 3D).

Genera el informe con tono académico, riguroso y estructurado en tablas comparativas y análisis sintético.
```
