/* ===== Inside Transformación Cultural Global: contenido y láminas ===== */
const MOMENTS = [
 {n:'Estoy explorando', d:'Siento que algo en la cultura no está funcionando, pero aún no sé qué es ni por dónde empezar.', cta:'Mantenga presionado para contarnos qué pasa', close:'Empecemos por entender qué está pasando en su cultura. Sin compromiso: una conversación.'},
 {n:'Tengo un reto claro', d:'Rotación, servicio, liderazgo, seguridad o colaboración: sé qué quiero mover y necesito cómo hacerlo.', cta:'Mantenga presionado para agendar el diagnóstico', close:'Su reto ya tiene nombre. Le mostramos cómo se vería el Modelo Inside aplicado a su equipo, antes de firmar nada.'},
 {n:'Estoy listo para actuar', d:'Tengo el reto, el respaldo y el momento. Quiero una propuesta concreta con alcance, ruta e inversión.', cta:'Mantenga presionado para pedir la propuesta', close:'Preparamos una propuesta concreta con alcance, ruta e inversión, a partir de la ruta que acaba de armar.'}
];
const STORY = [
 ['Dispersa', 'Hábitos, atajos y silencios. La cultura se mueve sola, en todas las direcciones.'],
 ['En silos', 'Los silos crean islas: cada área trabaja a su manera. La estrategia existe; la conducta que la hace realidad, no siempre.'],
 ['En una dirección', 'Entramos a la cultura desde adentro y la ponemos a moverse en una sola dirección: líderes que inspiran y equipos que eligen hacer lo correcto por convicción.']
];
const SSTC = '#F27405';
const LINES = [
 {n:'Transformación cultural', s:'Cultura', c:'#F27405', sst:1, d:'Leemos la cultura real, la que se vive en el día a día, y diseñamos la intervención para moverla. También en seguridad: la seguridad pasa de programa del área SST a forma de trabajar.',
  b:['Diagnóstico de la cultura real frente a la cultura meta', 'Conductas clave, rituales y líderes como arquitectos del contexto', 'Células de cambio: pilotos de 4 a 8 semanas', 'Gestión del cambio y medición'], r:['+27 %', 'de cultura SST en un año · empresa del sector servicios']},
 {n:'Confiabilidad Humana', s:'Confiabilidad', c:'#F9AA05', sst:1, d:'Reducción de la accidentalidad: vamos a la causa raíz de los accidentes graves con los datos reales de la operación.',
  b:['Causa raíz de accidentes graves', 'Casos construidos con datos 100 % reales', 'Comités con la gerencia', 'Coaching en terreno y costos evitados'], r:['−42 %', 'de accidentalidad · sector eléctrico, más de 600 trabajadores']},
 {n:'Liderazgo en SST', s:'Liderazgo SST', c:'#FFB27A', sst:1, d:'Líderes que cuidan, del gerente al supervisor de campo, y que sostienen la conducta cuando nadie mira.',
  b:['Competencias del ser y autoevaluación', 'Espejo de resultados para cada líder', 'Talleres de 4 horas con compromiso digital', 'Guías de aplicación a 1, 3 y 6 meses'], r:['3 años', 'de formación continua de líderes · Grupo Empresarial 4G']},
 {n:'Bienestar Productivo', s:'Bienestar', c:'#FF9A3D', sst:1, d:'Salud mental y riesgo psicosocial con un radar continuo, no con un diagnóstico puntual.',
  b:['Batería completa más clima, cultura y género', 'Plataforma en línea con tablero', 'Temas emergentes: acoso, desgaste, fatiga, consumo, duelo y eventos críticos', 'Gestión del ausentismo'], r:['92 %', 'de satisfacción · intervención de riesgo psicosocial']},
 {n:'Formación', s:'Formación', c:'#2BB5A0', d:'Formación vivencial de 4 a 96 horas: escuelas de líderes, talleres, experiencias y conferencias que dejan huella.',
  b:['Escuelas de liderazgo y liderazgo desde el ser', 'Talleres vivenciales y experiencias outdoor', 'Conferencias como «Conciencia Artificial», con el Modelo VELA', 'Formación virtual y seguimiento de hábitos con el modelo CLARO'], r:['+5.000', 'líderes formados']},
 {n:'Diseño avanzado', s:'Diseño avanzado', c:'#7FD6C8', pend:1, d:'', b:[], r:null},
 {n:'IA aplicada', s:'IA aplicada', c:'#5F7FE0', d:'Inteligencia artificial al servicio de la conducta: ver el riesgo antes de que se vuelva accidente y decidir con datos. Línea AI First y Automatización.',
  b:['Visión artificial: controles necesarios frente a controles presentes', 'Fluctuación del riesgo', 'Tableros para la dirección', 'Automatización del seguimiento'], r:null}
];
const CASES = [
 {k:'−42 %', t:'de accidentalidad', d:'Sector eléctrico, más de 600 trabajadores. Antes, 31 accidentes que en libros costaban $63 M tenían un costo real cercano a $56.000 M.', bars:[[1, 'g', 'Línea base', '100'], [.58, 'o', 'Después', '−42 %']]},
 {k:'+85 %', t:'de confiabilidad humana', d:'Empresa del sector industrial.', bars:[[.54, 'g', 'Línea base', '100'], [1, 'o', 'Después', '+85 %']]},
 {k:'+27 %', t:'de cultura SST en un año', d:'Empresa del sector servicios.', bars:[[.79, 'g', 'Línea base', '100'], [1, 'o', 'Después', '+27 %']]},
 {k:'82 → 95 %', t:'de confiabilidad operacional', d:'Medición antes y después de la intervención.', bars:[[.82, 'g', 'Antes', '82 %'], [.95, 'o', 'Después', '95 %']]},
 {k:'92 %', t:'de satisfacción', d:'Intervención de riesgo psicosocial · Mutual Ser.', bars:[[.92, 'o', 'Satisfacción', '92 %']]}
];
const KPI = [[100, '+', 'organizaciones intervenidas'], [5000, '+', 'líderes formados'], [5, '', 'años de operación continua']];
const SECTORS = ['Seguros y ARL', 'Energía', 'Minería', 'Construcción', 'Tecnología', 'Financiero', 'Salud', 'Consumo masivo', 'Logística', 'Manufactura', 'Servicios', 'Contact center'];
const SINFO = [
 ['Equipos comerciales y técnicos bajo presión por resultados.', 'Cultura de servicio, liderazgo comercial y propuestas de valor que los clientes sí adoptan.'],
 ['Operación en campo, contratistas y equipos dispersos.', 'Liderazgo cercano en supervisores y cuadrillas, y una cultura común entre propios y contratistas.'],
 ['Operación remota, turnos largos y equipos lejos de la sede.', 'Experiencias de inmersión para líderes de frente y una cultura que se sostiene en cada turno.'],
 ['Rotación alta y frentes de obra que cambian.', 'Hábitos que viajan con la gente de obra en obra, y líderes de frente que los refuerzan.'],
 ['Equipos distribuidos y clientes exigentes.', 'Comunicación con el cliente, sentido de dueño y equipos que anticipan problemas en lugar de esconderlos.'],
 ['Presión comercial, servicio y bienestar.', 'Cultura de servicio, liderazgo cercano y bienestar conectado con el desempeño.'],
 ['Equipos asistenciales bajo presión y servicio al paciente.', 'Cultura de servicio y de cuidado, bienestar del equipo y liderazgo en la primera línea.'],
 ['Negociación, presión comercial y equipos de alto ritmo.', 'Fortaleza emocional, liderazgo comercial y hábitos que sostienen el desempeño.'],
 ['Turnos, rutas y operación que no se detiene.', 'Liderazgo operativo, autocuidado y comunicación entre turnos.'],
 ['Planta, calidad y productividad en la línea.', 'Líderes de planta que cuidan y mejoran, y conductas que elevan calidad y productividad.'],
 ['Equipos profesionales y foco en el cliente.', 'Cultura de servicio, bienestar y liderazgo en firmas de servicios profesionales.'],
 ['Alta rotación, métricas exigentes y desgaste emocional.', 'Bienestar, sentido de propósito y liderazgo que retiene talento.']
];
const PHASES = [
 {n:'Insight', c:'#F27405', t:'Entramos a campo y leemos la cultura real.', r:'diagnóstico cultural y mapa de comportamientos críticos.'},
 {n:'Structure', c:'#F9AA05', t:'Diseñamos la intervención a la medida de su gente.', r:'plan de intervención, actores clave e indicadores.'},
 {n:'Develop', c:'#2BB5A0', t:'Consultoría de Inmersión: líderes, equipos y experiencias.', r:'talleres vivenciales, escuela de líderes y acompañamiento en campo.'},
 {n:'Evaluate', c:'#F7F5F0', t:'Medimos el cambio y ajustamos para que se sostenga.', r:'medición de impacto, informe a la dirección y ajustes.'},
 {n:'Consultoría de Inmersión', c:'#5F7FE0', t:'Estamos adentro, donde ocurre la conducta.', r:'presencia en el turno, en la planta, en la oficina y en el territorio, durante las cuatro fases.'}
];
const SCI = [['Economía conductual'], ['Psicología cognitivo-conductual', 1], ['Neurociencia aplicada'], ['Psicología social'], ['Aprendizaje experiencial', 1], ['Ciencia de los hábitos'], ['Arquitectura de decisiones', 1], ['Factores humanos']];
const CL = ['INMEL Ingeniería', 'Grupo Empresarial 4G', 'Renting Colombia', 'Bristol / Enertem', 'Bialtec', 'Mineros', 'Construcciones El Cóndor', 'Baker McKenzie', 'Grupo Nutresa', 'Opperar', 'Howden', 'Evolv Consulting', 'Mutual Ser EPS', 'AXA Colpatria', 'Consejo Colombiano de Seguridad', 'ARL SURA', 'emtelco', 'Vitroceramic', 'Comfama', 'UT Redes'];
const STORIES = [['Renting Colombia', 'Riesgo psicosocial, 2022 a 2026.'], ['Construcciones El Cóndor', 'Escuela de líderes con AXA Colpatria.'], ['Grupo Empresarial 4G', 'Tres años de formación continua de líderes.'], ['Mutual Ser EPS', 'Riesgo psicosocial con 92 % de satisfacción.']];

/* ---------------- Formaciones propias ---------------- */
function storyForm(step){ const f = F(), M = Q(42000);
  if (step === 0) { for (let i = 0; i < M; i++) { const th = Math.random() * 6.283, ph = Math.acos(2 * Math.random() - 1), r = 1.25 * Math.cbrt(Math.random()); put(f, r * Math.sin(ph) * Math.cos(th) * 1.3, r * Math.cos(ph), r * Math.sin(ph) * Math.sin(th), pick(C.o, C.t, C.b, C.y, C.g)(), -1, .8); } }
  else if (step === 1) { const P = [[-1.2, .55, 0], [0, .75, -.3], [1.2, .5, 0], [-.65, -.6, .2], [.75, -.65, .1]], cs = [C.o, C.t, C.b, C.y, C.g]; P.forEach((p, i) => sphere(f, p[0], p[1], p[2], .36, Math.round(M / 5), cs[i], -1, .9)); }
  else { for (let i = 0; i < M; i++) { const ln = i % 7, y = -.9 + ln * .3 + rnd(.05); put(f, 0, y, rnd(.25), ln % 3 === 0 ? C.y : C.o, Math.random(), .9); } f.labels = [{t:'Una sola dirección →', x:1.2, y:1.25, z:0, nr:1}]; }
  return dust(f); }
function monthsForm(yr){ const M = ['E', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']; return barsForm(M.map((m, i) => [(i + 1) / 12, i < 11 ? C.o : C.y, m, i === 11 ? cop(yr) : ''])); }

/* ---------------- Láminas ---------------- */
const S2 = {mo:store.get('mo', -1), story:0, line:0, cs:0, sec:store.get('sec', 1), picks:store.get('picks', []).filter(i => i >= 0 && i < LINES.length).slice(0, 3), guess:20, revealed:false};
let yr = 0;
const CFG = {
  inicio:{f:() => logoForm(false), bg:.8, rot:'sway', amp:.3, sc:.7, ex:[1.75, .9]},
  habito:{f:questionForm, bg:.28, rot:'sway', amp:.4, sc:.72, ex:[1.45, 1.45]},
  historia:{f:() => storyForm(S2.story), bg:.2, rot:'sway', amp:.3, mode:5, split:1, chaos:1.6, sc:.66, ex:[1.8, 1.4]},
  portafolio:{f:() => nodesForm(LINES.map(l => l.s), S2.line, LINES.map(l => l.c)), bg:.2, rot:'none', sc:.62, ex:[2.1, 1.35], cx:.52},
  resultados:{f:() => barsForm(CASES[S2.cs].bars.map(([h, c, l, v]) => [h, C[c], l, v])), bg:.22, rot:'sway', amp:.3, tilt:.1, sc:.66, ex:[1.8, 1.6], cx:.5},
  sectores:{f:() => nodesForm(SECTORS, S2.sec), bg:.2, rot:'none', sc:.62, ex:[2.1, 1.35], cx:.52},
  clientes:{f:() => orgsForm('Cada punto es una organización intervenida'), bg:.22, rot:'spin', spd:.1, tilt:.55, sc:.62, ex:[2.05, 1.0], cx:.5},
  modelo:{f:() => helixForm(PHASES, ui.ph), bg:.22, rot:'spin', spd:.32, tilt:.15, sc:.62, ex:[1.9, 1.6]},
  costo:{f:() => monthsForm(yr), bg:.22, rot:'sway', amp:.25, tilt:.12, sc:.66, ex:[1.85, 1.6]},
  ruta:{f:() => routeForm(LINES.map(l => l.s), S2.picks), bg:.2, rot:'sway', amp:.25, tilt:.2, mode:6, sc:.68, ex:[1.95, 1.35]},
  cierre:{f:() => logoForm(true), bg:.8, rot:'sway', amp:.3, tilt:.12, sc:.66, ex:[2.25, 1.0]}
};
ui.ph = 0;
function ENTER(id){
  if (id === 'habito') { ui.hi = S2.revealed ? C.o : C.y; ui.fillT = S2.revealed ? .43 : S2.guess / 100; if (S2.revealed || S2.touched) { CFG.habito.f = ringForm; CFG.habito.mode = 1; } }
  if (id === 'resultados') kpiRun();
  if (id === 'costo') calcRun(true);
}

/* momento */
$('#moments').innerHTML = MOMENTS.map((m, i) => `<button data-mo="${i}" aria-pressed="false"><b>${m.n}</b><span>${m.d}</span></button>`).join('');
function moTxt(){ $$('[data-mo]').forEach(b => b.setAttribute('aria-pressed', +b.dataset.mo === S2.mo)); const m = MOMENTS[S2.mo] || MOMENTS[1]; $('#closeTxt').textContent = m.close; $('#holdTxt').textContent = m.cta; }
$$('[data-mo]').forEach(b => b.onclick = () => { S2.mo = +b.dataset.mo; store.set('mo', S2.mo); moTxt(); });
moTxt();

/* hábito */
const gIn = $('#guess');
gIn.oninput = () => { S2.guess = +gIn.value; $('#guessV').textContent = gIn.value + ' %'; if (!S2.revealed) { ui.fillT = S2.guess / 100; if (!S2.touched) { S2.touched = true; CFG.habito.f = ringForm; CFG.habito.mode = 1; ui.hi = C.y; if (st.id === 'habito') morph('habito'); } } };
$('#reveal').onclick = () => { S2.revealed = true; $('#habAsk').classList.add('hide'); $('#habAns').classList.remove('hide'); $('#habT').textContent = 'Casi la mitad de lo que hace su gente lo hace en piloto automático.'; $('#habG').textContent = S2.guess + ' %'; ui.hi = C.o; CFG.habito.f = ringForm; CFG.habito.mode = 1; if (st.id === 'habito') { if (!S2.touched) morph('habito'); ui.fill = 0; } S2.touched = true; ui.fillT = .43; countTo($('#habNum'), 43, v => Math.round(v) + ' %'); const tick = () => { setLabel('ring', Math.round(ui.fill * 100) + ' %'); if (Math.abs(ui.fill - .43) > .002) requestAnimationFrame(tick); else setLabel('ring', '43 %'); }; tick(); };

/* historia */
$('#storyBtns').innerHTML = STORY.map((s, i) => `<button class="pill" data-sy="${i}" aria-pressed="${!i}">${i + 1}. ${s[0]}</button>`).join('');
function storyTxt(){ $('#storyTxt').textContent = STORY[S2.story][1]; }
$$('[data-sy]').forEach(b => b.onclick = () => { S2.story = +b.dataset.sy; press('[data-sy]', b); storyTxt(); CFG.historia.mode = [5, 0, 7][S2.story]; if (st.id === 'historia') morph('historia'); });
storyTxt();

/* portafolio */
$('#lineTabs').innerHTML = LINES.map((l, i) => `<button data-ln="${i}" class="${l.sst ? 'sst' : ''}" aria-pressed="${!i}"><em>0${i + 1}</em>${l.n}</button>`).join('');
function lineCard(){ const l = LINES[S2.line]; $('#lineCard').innerHTML = `${l.sst ? '<span class="tag o">Seguridad y salud en el trabajo</span>' : ''}<h3 style="color:${l.c}">${l.n}</h3>` + (l.pend ? '<p class="pend">Alcance por confirmar con Camilo Rico antes de presentar esta línea.</p>' : `<p>${l.d}</p><ul>${l.b.map(x => `<li>${x}</li>`).join('')}</ul>`) + (l.r ? `<div class="res"><b>${l.r[0]}</b><span>${l.r[1]}</span></div>` : ''); }
$$('[data-ln]').forEach(b => b.onclick = () => { S2.line = +b.dataset.ln; press('[data-ln]', b); lineCard(); recolor('portafolio'); });
lineCard();

/* resultados */
$('#kpis').innerHTML = KPI.map((k, i) => `<div><b data-kpi="${i}">${k[1]}${nf(k[0])}</b><span>${k[2]}</span></div>`).join('');
let kpiDone = false;
function kpiRun(){ if (kpiDone) return; kpiDone = true; $$('[data-kpi]').forEach(el => { const k = KPI[+el.dataset.kpi]; countTo(el, k[0], v => k[1] + nf(Math.round(v)), 1600); }); }
$('#caseTabs').innerHTML = CASES.map((c, i) => `<button data-cs="${i}" aria-pressed="${!i}">${c.k}</button>`).join('');
function caseCard(){ const c = CASES[S2.cs]; $('#caseCard').innerHTML = `<div class="res" style="border:0;margin:0;padding:0"><b>${c.k}</b><span style="font-size:16px;color:var(--ink)">${c.t}</span></div><p class="src" style="margin:8px 0 0">${c.d}</p>`; }
$$('[data-cs]').forEach(b => b.onclick = () => { S2.cs = +b.dataset.cs; press('[data-cs]', b); caseCard(); recolor('resultados'); });
caseCard();

/* sectores */
$('#secTabs').innerHTML = SECTORS.map((s, i) => `<button data-sc="${i}" aria-pressed="${i === S2.sec}">${s}</button>`).join('');
function secCard(){ const [r, q] = SINFO[S2.sec]; $('#secCard').innerHTML = `<h3>${SECTORS[S2.sec]}</h3><p><span class="tag o">El reto</span> ${r}</p><p><span class="tag">Lo que hacemos</span> ${q}</p>`; }
$$('[data-sc]').forEach(b => b.onclick = () => { S2.sec = +b.dataset.sc; store.set('sec', S2.sec); press('[data-sc]', b); secCard(); recolor('sectores'); });
secCard();

/* clientes */
$('#logos').innerHTML = CL.map(c => `<span>${c}</span>`).join('');
$('#stories').innerHTML = STORIES.map(([a, b]) => `<div><b>${a}</b>${b}</div>`).join('');

/* modelo */
$('#phases').innerHTML = PHASES.map((p, i) => `<button style="--c:${p.c}" data-ph="${i}" aria-pressed="${!i}">${p.n}</button>`).join('');
function phaseCard(){ const p = PHASES[ui.ph]; $('#pcard').innerHTML = `<h3 style="color:${p.c}">${p.n}</h3><p>${p.t}</p><p class="recv"><b>Usted recibe:</b> ${p.r}</p>`; }
$$('[data-ph]').forEach(b => b.onclick = () => { ui.ph = +b.dataset.ph; press('[data-ph]', b); phaseCard(); recolor('modelo'); });
phaseCard();
$('#sci').innerHTML = SCI.map(([k, b]) => `<span class="${b ? 'b' : ''}">${k}</span>`).join('');

/* costo */
const CALC = [['n', 'Trabajadores', 500], ['s', 'Salario promedio mensual ($)', 2800000], ['d', 'Días de ausencia por persona al año', 8]];
let calcV = {}, calcT = 0;
function buildCalc(){ const saved = store.get('calc', {}); $('#calc').innerHTML = CALC.map(([k, l, d]) => { calcV[k] = saved[k] ?? d; return `<label>${l}<input id="c-${k}" data-k="${k}" type="text" inputmode="numeric" value="${nf(calcV[k])}"></label>`; }).join(''); $$('#calc input').forEach(inp => { inp.onblur = () => { inp.value = nf(calcV[inp.dataset.k] || 0); }; inp.oninput = () => { calcV[inp.dataset.k] = +inp.value.replace(/[^\d]/g, ''); store.set('calc', calcV); calcRun(); }; }); calcRun(true); }
function calcRun(now){ yr = Math.max(0, (calcV.n * calcV.d * calcV.s / 30) || 0); $('#frG').textContent = cop(yr); $('#frL').textContent = cop(yr / 12) + ' / mes'; clearTimeout(calcT); if (st.id === 'costo' && !now) calcT = setTimeout(() => recolor('costo'), 450); }
$$('[data-fr]').forEach(b => b.onclick = () => { press('[data-fr]', b); $('#frFb').classList.remove('hide'); });
buildCalc();

/* ruta */
$('#levers').innerHTML = LINES.map((l, i) => `<button class="chip" data-lv="${i}" aria-pressed="false">${l.n}</button>`).join('');
function routeTxt(){ const l = S2.picks.map(i => LINES[i].n); const o = $('#routeOut'); o.innerHTML = l.length ? l.map((x, i) => `<b>Año ${i + 1}:</b> ${x}`).join(' · ') + (l.length === 3 ? '. Es su ruta: la usaremos como punto de partida.' : '') : 'Elija hasta tres.'; $('#myRoute').textContent = l.length ? 'Su ruta: ' + l.map((x, i) => `año ${i + 1}, ${x}`).join('; ') + '.' : ''; $$('[data-lv]').forEach(b => b.setAttribute('aria-pressed', S2.picks.includes(+b.dataset.lv))); }
$$('[data-lv]').forEach(b => b.onclick = () => { const i = +b.dataset.lv; if (S2.picks.includes(i)) S2.picks = S2.picks.filter(x => x !== i); else { S2.picks.push(i); if (S2.picks.length > 3) S2.picks.shift(); } store.set('picks', S2.picks); routeTxt(); recolor('ruta'); });
routeTxt();
