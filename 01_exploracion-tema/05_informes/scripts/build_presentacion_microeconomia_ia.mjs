import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const workspaceDir = "E:\\01_Corporativo_Dhyrium\\Proyectos_Alternos\\dhyrium_research";
const skillDir = "C:\\Users\\servidor\\.codex\\plugins\\cache\\openai-primary-runtime\\presentations\\26.1011.11113\\skills\\presentations";
const runtimePython = "C:\\Users\\servidor\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\python\\python.exe";
const buildDir = path.join(workspaceDir, "tmp", "microeconomia_ia_ppt_build");
const finalPath = path.join(workspaceDir, "05_entregables", "2026-10-12-proceso-articulo-microeconomia-ia-documental.pptx");
const logoPath = path.join(workspaceDir, "tools", "Logo_UNAP.png");

const navy = "#163554";
const blue = "#1876A5";
const teal = "#2A9D8F";
const slate = "#526779";
const pale = "#EAF4F7";
const white = "#FFFFFF";
const font = "Aptos";

async function bytes(file) {
  const b = await fs.readFile(file);
  return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength);
}
async function saveBlob(file, blob) {
  await fs.writeFile(file, new Uint8Array(await blob.arrayBuffer()));
}
function text(slide, value, left, top, width, height, size = 24, color = navy, bold = false, align = "left") {
  const shape = slide.shapes.add({ geometry: "textbox", position: { left, top, width, height }, fill: "none", line: { style: "solid", fill: "none", width: 0 } });
  shape.text = value;
  shape.text.style = { fontFamily: font, fontSize: size, color, bold, align, verticalAlignment: "middle" };
  return shape;
}
function rule(slide) {
  const line = slide.shapes.add({ geometry: "rect", position: { left: 78, top: 108, width: 520, height: 4 }, fill: teal, line: { style: "solid", fill: teal, width: 0 } });
  return line;
}
function footer(slide, n) {
  text(slide, "Proyecto candidato | IA y productividad documental", 78, 684, 800, 18, 10, slate);
  text(slide, String(n).padStart(2, "0"), 1160, 680, 40, 20, 10, slate, true, "right");
}
function baseSlide(presentation, n, titleText, source = "") {
  const slide = presentation.slides.add();
  slide.background.fill = white;
  text(slide, titleText, 78, 44, 1040, 48, 30, navy, true);
  rule(slide);
  footer(slide, n);
  if (source) text(slide, source, 78, 650, 1010, 18, 9, slate);
  return slide;
}
function bulletList(slide, items, left = 104, top = 150, width = 950, size = 22, gap = 58) {
  items.forEach((item, i) => {
    text(slide, "•", left, top + i * gap, 24, 28, size, teal, true);
    text(slide, item, left + 32, top + i * gap, width, 38, size, navy);
  });
}
function sideLabel(slide, value, top, color = blue) {
  text(slide, value, 1090, top, 86, 34, 20, color, true, "right");
}

async function main() {
  await fs.mkdir(buildDir, { recursive: true });
  await fs.mkdir(path.dirname(finalPath), { recursive: true });
  const presentation = Presentation.create({ slideSize: { width: 1280, height: 720 } });
  const logo = await bytes(logoPath);

  // 1
  {
    const s = presentation.slides.add(); s.background.fill = white;
    text(s, "Proyecto candidato", 92, 78, 420, 34, 22, blue, true);
    text(s, "Efecto del uso asistido de IA generativa en la productividad laboral de la revisión documental", 92, 150, 875, 214, 46, navy, true);
    text(s, "Consultora de Puno, 2026", 96, 403, 430, 34, 24, slate);
    s.images.add({ blob: logo, contentType: "image/png", alt: "Logotipo de la Universidad Nacional del Altiplano", fit: "contain", position: { left: 1040, top: 86, width: 120, height: 120 } });
    text(s, "IA\n+\nproductividad\n+\nvalidación humana", 1010, 268, 170, 240, 26, navy, true, "center");
    s.shapes.add({ geometry: "rect", position: { left: 92, top: 505, width: 565, height: 4 }, fill: teal, line: { style: "solid", fill: teal, width: 0 } });
    text(s, "Estado: borrador de exploración\nNo inscrito en PILAR", 96, 552, 350, 44, 17, slate);
    text(s, "12 de octubre de 2026", 96, 670, 200, 14, 10, slate);
  }
  // 2
  { const s = baseSlide(presentation, 2, "Problema de investigación"); bulletList(s, ["La revisión de expedientes exige tiempo especializado y reglas verificables.", "La consultora no tiene aún evidencia local sobre producto por hora con IA asistida.", "Páginas revisadas o percepciones de utilidad no controlan la complejidad ni la calidad."]); sideLabel(s, "01"); }
  // 3
  { const s = baseSlide(presentation, 3, "Cambio de enfoque"); text(s, "Pregunta anterior", 104, 166, 350, 34, 22, slate, true); text(s, "¿Conviene económicamente adoptar la solución?", 104, 210, 430, 85, 28, navy, true); text(s, "Pregunta actual", 664, 166, 350, 34, 22, blue, true); text(s, "¿Cómo cambia el producto documental por hora cuando se usa IA asistida?", 664, 210, 460, 100, 28, navy, true); text(s, "Eje del estudio: función de producción, productividad laboral y econometría del piloto.", 104, 400, 970, 48, 25, teal, true); sideLabel(s, "02"); }
  // 4
  { const s = baseSlide(presentation, 4, "Brecha de evidencia"); bulletList(s, ["Los estudios de IA y productividad suelen medir firmas, sectores o tareas distintas.", "Los estudios de automatización documental describen herramientas, reglas y precisión.", "Falta un piloto local con tratamiento trazable, calidad validada y horas efectivas."]); text(s, "Aporte propuesto: evidencia microeconómica dentro de un proceso documental autorizado.", 104, 405, 920, 38, 24, teal, true); sideLabel(s, "03"); }
  // 5
  { const s = baseSlide(presentation, 5, "Título, pregunta y objetivo"); text(s, "Título de proyecto", 104, 144, 340, 28, 20, blue, true); text(s, "Efecto del uso asistido de inteligencia artificial generativa en la productividad laboral de la revisión documental de expedientes técnicos de una consultora de Puno, 2026", 104, 182, 970, 95, 27, navy, true); text(s, "Pregunta", 104, 328, 180, 28, 20, blue, true); text(s, "¿Cuál es el efecto de la IA asistida en el producto documental ajustado por calidad?", 104, 365, 970, 45, 25, navy, true); text(s, "Objetivo", 104, 450, 180, 28, 20, blue, true); text(s, "Estimar ese efecto mediante una función de producción y un piloto controlado.", 104, 486, 970, 38, 25, navy, true); sideLabel(s, "04"); }
  // 6
  { const s = baseSlide(presentation, 6, "Marco microeconómico"); text(s, "Producción del proceso documental", 104, 150, 450, 34, 23, blue, true); text(s, "Producto validado", 110, 218, 250, 40, 28, navy, true); text(s, "=", 415, 220, 35, 40, 28, teal, true); text(s, "Trabajo + capital digital + IA + complejidad", 480, 218, 620, 40, 28, navy, true); bulletList(s, ["Trabajo: horas efectivas de revisión.", "Capital digital: software, equipo y cómputo registrado.", "IA: asistencia previamente asignada y verificada."], 110, 325, 830, 20, 51); sideLabel(s, "05"); }
  // 7
  { const s = baseSlide(presentation, 7, "Antecedentes internacionales"); bulletList(s, ["Koch, Manuylov y Smolka (2023): productividad y tecnologías inteligentes a nivel firma.", "Pastor-Merino et al. (2026): adopción de IA, intensidad y endogeneidad en firmas.", "Brynjolfsson, Li y Raymond (2025); Noy y Zhang (2023): efectos dependen de la tarea y despliegue.", "Cui, Li y Wang (2026); Dillon et al. (2025): evidencia de productividad laboral con IA generativa."], 104, 145, 950, 18, 74); text(s, "Fuentes: ficha de artículos verificables, 12-10-2026", 104, 590, 700, 18, 10, slate); sideLabel(s, "06"); }
  // 8
  { const s = baseSlide(presentation, 8, "Antecedentes sectoriales y nacionales"); bulletList(s, ["Beach et al. (2020): comprobación automática basada en reglas.", "Yang et al. (2023), Su et al. (2024) y Tang et al. (2026): IA, extracción y cumplimiento documental.", "Peña Contreras (PUCP, 2026): exposición a IA e ingresos en Perú.", "Vásquez Pari (UPAO, 2025): productividad e IA en proyectos de software."], 104, 145, 960, 19, 72); text(s, "El antecedente nacional orienta el contexto; el piloto aporta medición directa del proceso documental.", 104, 510, 940, 38, 22, teal, true); sideLabel(s, "07"); }
  // 9
  { const s = baseSlide(presentation, 9, "Variables e indicadores"); text(s, "Variable", 104, 150, 180, 25, 18, blue, true); text(s, "Indicador principal", 410, 150, 315, 25, 18, blue, true); text(s, "Fuente", 865, 150, 180, 25, 18, blue, true); const rows=[["Producto Y","Unidades equivalentes aceptadas y error","Verdad de referencia"],["Trabajo L","Horas efectivas por lote","Bitácora"],["Capital K","Software, equipo y cómputo","Inventario"],["Tratamiento IA","Manual o asistida y cumplimiento","Lista de asignación"],["Complejidad X","Reglas, tipo, volumen y proyecto","Metadatos"]]; rows.forEach((r,i)=>{const y=196+i*67; text(s,r[0],104,y,245,48,20,navy,true); text(s,r[1],410,y,350,48,19,navy); text(s,r[2],865,y,260,48,19,navy);}); sideLabel(s,"08"); }
  // 10
  { const s = baseSlide(presentation, 10, "Diseño del piloto"); text(s, "Lotes comparables", 105, 160, 280, 36, 25, navy, true); text(s, "Asignación previa", 485, 160, 280, 36, 25, navy, true); text(s, "Resultado validado", 865, 160, 290, 36, 25, navy, true); text(s, "Componente repetitivo\nRegla de inclusión\nVerdad de referencia", 105, 220, 270, 108, 20, slate); text(s, "Manual o IA asistida\nAleatoria o alternada\nRegistro de incumplimientos", 485, 220, 290, 108, 20, slate); text(s, "Producto ajustado por calidad\nHoras\nErrores y hallazgos", 865, 220, 290, 108, 20, slate); text(s, "La IA asiste. El especialista conserva la decisión final.", 104, 440, 950, 42, 25, teal, true); sideLabel(s, "09"); }
  // 11
  { const s = baseSlide(presentation, 11, "Datos y confidencialidad"); bulletList(s, ["Registros anonimizados de lote, revisor, fecha y proyecto.", "Archivos y contenido confidencial permanecen en el entorno autorizado.", "La verdad de referencia se prepara o valida antes del análisis.", "No se usarán datos personales ni resultados individuales para evaluación laboral."], 104, 150, 960, 21, 65); sideLabel(s, "10"); }
  // 12
  { const s = baseSlide(presentation, 12, "Modelo econométrico"); text(s, "ln(Yit) = β0 + α ln(Lit) + γ ln(Kit) + δ AIit + θ Xit + μi + τt + εit", 100, 185, 1060, 58, 27, navy, true, "center"); bulletList(s, ["δ representa la diferencia asociada a la asistencia de IA.", "La interpretación causal requiere asignación trazable y cumplimiento verificable.", "Efectos fijos y errores agrupados solo se usarán si la muestra lo permite."], 104, 330, 940, 20, 65); sideLabel(s, "11"); }
  // 13
  { const s = baseSlide(presentation, 13, "Ruta de análisis"); bulletList(s, ["Verificar cobertura, duplicados, valores imposibles y cumplimiento del tratamiento.", "Describir producto, horas, calidad y complejidad por condición.", "Estimar productividad laboral Y/L y diferencias con intervalos de confianza.", "Ajustar una especificación parsimoniosa de la función de producción."], 104, 150, 980, 21, 65); text(s, "La complejidad del modelo seguirá al tamaño efectivo del piloto.", 104, 490, 900, 35, 23, teal, true); sideLabel(s, "12"); }
  // 14
  { const s = baseSlide(presentation, 14, "Resultados previstos"); text(s, "Indicador", 104, 156, 310, 25, 18, blue, true); text(s, "Manual", 470, 156, 160, 25, 18, blue, true); text(s, "IA asistida", 690, 156, 190, 25, 18, blue, true); text(s, "Diferencia e IC", 948, 156, 200, 25, 18, blue, true); ["Lotes válidos","Horas por unidad equivalente","Producto ajustado por calidad","Errores frente a referencia"].forEach((v,i)=>{const y=210+i*70;text(s,v,104,y,300,40,20,navy,true);text(s,"Pendiente",470,y,150,40,20,slate);text(s,"Pendiente",690,y,170,40,20,slate);text(s,"Pendiente",948,y,180,40,20,slate);}); text(s,"No se presentan resultados observados antes del piloto.",104,535,880,30,22,teal,true); sideLabel(s,"13"); }
  // 15
  { const s = baseSlide(presentation, 15, "Límites de inferencia y ética"); bulletList(s, ["Sin asignación trazable, el estudio se limitará a asociaciones.", "Pocos lotes comparables restringen la precisión y el número de controles.", "La calidad debe acompañar a la velocidad para evitar incentivos incorrectos.", "La IA no aprueba expedientes ni reemplaza juicio técnico, normativo o legal."], 104, 150, 950, 20, 66); sideLabel(s, "14"); }
  // 16
  { const s = baseSlide(presentation, 16, "Cronograma propuesto"); const acts=[["Autorización y protocolo","T1"],["Reglas, diccionario y referencia","T1 - T2"],["Piloto y control de calidad","T2 - T3"],["Estimación y redacción","T3 - T4"],["Revisión y presentación","T4"]]; acts.forEach((a,i)=>{const y=154+i*72;text(s,a[0],104,y,510,42,23,navy,true);text(s,a[1],750,y,250,42,23,teal,true);}); sideLabel(s,"15"); }
  // 17
  { const s = baseSlide(presentation, 17, "Próxima decisión"); text(s, "El estudio avanza cuando la consultora autorice el piloto y el registro anonimizado.", 104, 180, 970, 76, 32, navy, true); bulletList(s, ["Delimitar componente documental y lotes comparables.", "Acordar reglas, verdad de referencia y ficha de registro.", "Ejecutar asignación manual o IA asistida antes de analizar."], 104, 360, 900, 22, 60); text(s, "Tema en exploración", 104, 565, 320, 35, 24, teal, true); sideLabel(s, "16"); }

  const candidate = path.join(buildDir, "candidate.pptx");
  const deck = await PresentationFile.exportPptx(presentation);
  await deck.save(candidate);
  const { finalizePresentation } = await import(pathToFileURL(path.join(skillDir, "container_tools", "artifact_tool_utils.mjs")).href);
  const receipt = path.join(buildDir, "validation.json");
  await finalizePresentation({
    explicitTotalSlideCount: 17,
    requiredNativeTableOwnerSlides: [],
    workspaceDir,
    candidatePath: candidate,
    finalPath,
    pythonExecutable: runtimePython,
    integrityValidatorPath: path.join(skillDir, "container_tools", "inspect_presentation_package_integrity.py"),
    layoutValidatorPath: path.join(skillDir, "container_tools", "inspect_presentation_layout_geometry.py"),
    layoutArgs: ["--expected-slide-size-emu", "12192000,6858000", "--validate-bullet-geometry", "--validate-heading-fit"],
    fontPolicy: { basis: "design", families: [font] },
    verifyArtifactToolImport: true,
    receiptPath: receipt,
  });
  for (const [i, slide] of presentation.slides.items.entries()) {
    await saveBlob(path.join(buildDir, `slide-${String(i + 1).padStart(2, "0")}.png`), await presentation.export({ slide, format: "png", scale: 1 }));
  }
  console.log(finalPath);
}
main().catch((err) => { console.error(err); process.exitCode = 1; });
