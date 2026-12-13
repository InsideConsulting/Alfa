/* ===== Inside Frontera Conductual · SST: contenido y láminas ===== */
const SEG = {
 empresa:{lead0:'Para empresas que ya cumplen la norma y quieren que la seguridad se sostenga cuando nadie mira.',
  q1:'Piense en el último accidente grave de su operación.',
  so2:'El accidente casi nunca ocurre por no saber la norma: ocurre en piloto automático. Por eso Inside interviene el contexto donde su gente decide, no solo lo que sabe.',
  so3:'En su empresa, el costo real de un accidente incluye días perdidos, reemplazos, reprocesos, clima y reputación. La pregunta no es cuánto cuesta intervenir, sino cuánto cuesta seguir igual.',
  fx:'Costo = trabajadores × accidentes por cada 100 ÷ 100 × costo real promedio por accidente.',
  gain:'Bajar la accidentalidad podría ahorrar al año', loss:'Cada mes sin intervenir, la accidentalidad se lleva',
  calc:[['n', 'Trabajadores', 500], ['a', 'Accidentes por cada 100 trabajadores al año', 4], ['c', 'Costo real promedio por accidente ($)', 8000000]],
  stairQ:'¿Dónde está hoy la seguridad de su empresa? Elija con honestidad: nadie más lo ve.',
  indTo:'', nextT:'Su siguiente paso: tres indicadores para empezar.', pickQ:'¿Qué tres indicadores quiere mover primero en su empresa?',
  close:'La seguridad que se cumple protege el papel. La que se vuelve conducta protege a su gente.'},
 arl:{lead0:'Para ARL y corredores que quieren bajar la siniestralidad de sus afiliadas con una intervención que se pueda medir.',
  q1:'Piense en el último accidente grave en una de sus empresas afiliadas.',
  so2:'El accidente casi nunca ocurre por no saber la norma: ocurre en piloto automático. Por eso la capacitación sola no baja la siniestralidad de sus afiliadas.',
  so3:'Para una ARL, cada accidente evitado en una afiliada es siniestralidad que baja y un argumento medible ante la empresa. Para un corredor, es productividad, ausentismo y casos mejor gestionados.',
  fx:'Costo = trabajadores cubiertos × accidentes por cada 100 ÷ 100 × costo promedio por accidente.',
  gain:'Bajar la accidentalidad podría ahorrar al año', loss:'Cada mes sin intervenir, la accidentalidad se lleva',
  calc:[['n', 'Trabajadores cubiertos', 20000], ['a', 'Accidentes por cada 100 trabajadores al año', 4], ['c', 'Costo promedio por accidente ($)', 3500000]],
  stairQ:'¿Dónde está hoy la mayoría de sus empresas afiliadas?',
  indTo:' y a la ARL', nextT:'Compromisos de aliado y un piloto medible en tres afiliadas.', pickQ:'¿Qué tres indicadores quiere mover primero en sus afiliadas?',
  close:'Un piloto en tres afiliadas, con línea base y reporte trimestral. Decidimos escalar con datos.'}
};
let seg = store.get('seg', 'empresa'); if (!SEG[seg]) seg = 'empresa';

const STAIRS = [['Cumplir', 'Norma y sistema de gestión al día'], ['Gestionar', 'Indicadores, inspecciones y planes'], ['Transformar', 'La seguridad es forma de trabajar'], ['Impactar', 'Menos accidentes, más productividad']];
const LINES = [
 {n:'Transformación cultural en SST', s:'Cultura SST', c:'#F27405', d:'La seguridad deja de ser un programa del área SST y se vuelve la forma de trabajar.',
  b:['Diagnóstico de la cultura real frente a la cultura meta', 'Conductas clave y rituales que las sostienen', 'Líderes como arquitectos del contexto', 'Células de cambio: pilotos de 4 a 8 semanas'],
  i:['Madurez de cultura SST', 'Conductas clave observadas'], r:['+27 %', 'de cultura SST en un año · empresa del sector servicios']},
 {n:'Confiabilidad Humana', s:'Confiabilidad Humana', c:'#F9AA05', d:'Reducción de la accidentalidad: vamos a la causa raíz de los accidentes graves con los datos reales de su operación.',
  b:['Causa raíz de accidentes graves', 'Casos construidos con datos 100 % reales', 'Comités con la gerencia', 'Coaching en terreno y costos evitados'],
  i:['Accidentalidad y severidad', 'Confiabilidad humana'], r:['−42 %', 'de accidentalidad · sector eléctrico, más de 600 trabajadores']},
 {n:'Liderazgo en SST', s:'Liderazgo SST', c:'#2BB5A0', d:'Líderes que cuidan, del gerente al supervisor de campo, y que sostienen la conducta cuando nadie mira.',
  b:['Competencias del ser y autoevaluación', 'Espejo de resultados para cada líder', 'Talleres de 4 horas con compromiso digital', 'Guías de aplicación a 1, 3 y 6 meses'],
  i:['Conversaciones de seguridad', 'Liderazgo visible en campo'], r:['3 años', 'de formación continua de líderes · Grupo Empresarial 4G']},
 {n:'Bienestar Productivo', s:'Bienestar Productivo', c:'#5F7FE0', d:'Salud mental y riesgo psicosocial con un radar continuo, no con un diagnóstico puntual.',
  b:['Batería completa más clima, cultura y género', 'Plataforma en línea con tablero', 'Temas emergentes: acoso, desgaste, fatiga, consumo, duelo y eventos críticos', 'Gestión del ausentismo, conforme a las resoluciones 2646 de 2008 y 2764 de 2022'],
  i:['Riesgo psicosocial', 'Ausentismo'], r:['92 %', 'de satisfacción · intervención de riesgo psicosocial']}
];
const CASES = [
 {k:'−42 %', t:'de accidentalidad', d:'Sector eléctrico, más de 600 trabajadores. Antes, 31 accidentes que en libros costaban $63 M tenían un costo real cercano a $56.000 M.', bars:[[1, 'g', 'Línea base', '100'], [.58, 'o', 'Después', '−42 %']]},
 {k:'+85 %', t:'de confiabilidad humana', d:'Empresa del sector industrial.', bars:[[.54, 'g', 'Línea base', '100'], [1, 'o', 'Después', '+85 %']]},
 {k:'+27 %', t:'de cultura SST en un año', d:'Empresa del sector servicios.', bars:[[.79, 'g', 'Línea base', '100'], [1, 'o', 'Después', '+27 %']]},
 {k:'82 → 95 %', t:'de confiabilidad operacional', d:'Medición antes y después de la intervención.', bars:[[.82, 'g', 'Antes', '82 %'], [.95, 'o', 'Después', '95 %']]},
 {k:'92 %', t:'de satisfacción', d:'Intervención de riesgo psicosocial · Mutual Ser.', bars:[[.92, 'o', 'Satisfacción', '92 %']]}
];
const KPI = [[100, '+', 'organizaciones intervenidas'], [5000, '+', 'líderes formados'], [5, '', 'años de operación continua']];
const IND = {r:[['Frecuencia de accidentes', 'Cuántos ocurren por cada 100 trabajadores'], ['Severidad', 'Días perdidos por accidente'], ['Ausentismo', 'Días de ausencia por causa médica'], ['Costo directo e indirecto', 'Lo que se ve y lo que no se ve']],
 p:[['Reportes de actos y condiciones inseguras', 'La gente avisa antes de que pase'], ['Observaciones de conducta en campo', 'Lo que se hace, no lo que se dice'], ['Conversaciones de seguridad', 'Líderes que hablan de cuidado en el turno'], ['Hábitos críticos cumplidos', 'Las conductas que evitan los accidentes graves']]};
const PHASES = [
 {n:'Insight', c:'#F27405', t:'Entramos a campo y leemos la cultura real.', r:'diagnóstico de cultura SST y mapa de conductas críticas.'},
 {n:'Structure', c:'#F9AA05', t:'Diseñamos la intervención a la medida de su gente.', r:'plan de intervención, actores clave e indicadores con línea base.'},
 {n:'Develop', c:'#2BB5A0', t:'Consultoría de Inmersión: líderes, equipos y experiencias.', r:'talleres vivenciales, escuela de líderes y acompañamiento en campo.'},
 {n:'Evaluate', c:'#F7F5F0', t:'Medimos el cambio y ajustamos para que se sostenga.', r:'medición de impacto, informe a la dirección y ajustes.'},
 {n:'Consultoría de Inmersión', c:'#5F7FE0', t:'Estamos adentro, donde ocurre la conducta.', r:'presencia en el turno, en la obra y en la planta, durante las cuatro fases.'}
];
const CL = ['INMEL Ingeniería', 'Grupo Empresarial 4G', 'Renting Colombia', 'Bristol / Enertem', 'Bialtec', 'Mineros', 'Construcciones El Cóndor', 'Baker McKenzie', 'Grupo Nutresa', 'Opperar', 'Howden', 'Evolv Consulting', 'Mutual Ser EPS', 'AXA Colpatria', 'Consejo Colombiano de Seguridad', 'ARL SURA', 'emtelco', 'Vitroceramic', 'Comfama', 'UT Redes'];
const CLHI = ['INMEL Ingeniería', 'Mineros', 'Construcciones El Cóndor', 'AXA Colpatria', 'Consejo Colombiano de Seguridad', 'ARL SURA', 'UT Redes', 'Grupo Empresarial 4G'];
const STORIES = [['Renting Colombia', 'Riesgo psicosocial, 2022 a 2026.'], ['Construcciones El Cóndor', 'Escuela de líderes con AXA Colpatria.'], ['Grupo Empresarial 4G', 'Tres años de formación continua de líderes.'], ['Mutual Ser EPS', 'Riesgo psicosocial con 92 % de satisfacción.']];
const PICKS = ['Accidentalidad', 'Severidad', 'Ausentismo', 'Reporte de condiciones inseguras', 'Liderazgo visible', 'Riesgo psicosocial'];

/* ---------------- Formaciones propias ---------------- */
function icebergForm(){ const f = F(), WL = .35;
  for (let i = 0; i < Q(5000); i++) { const t = Math.pow(Math.random(), .7), a = Math.random() * 6.283, r = .42 * t * Math.sqrt(Math.random()); put(f, Math.cos(a) * r, .95 - t * (.95 - WL), Math.sin(a) * r * .8, pick(C.c, C.c, C.y)(), -1, .95); }
  for (let i = 0; i < Q(30000); i++) { const th = Math.random() * 6.283, ph = Math.acos(2 * Math.random() - 1), rr = Math.cbrt(Math.random()), lump = 1 + .18 * Math.sin(th * 3) * Math.sin(ph * 4); const x = rr * Math.sin(ph) * Math.cos(th) * 1.3 * lump, y = rr * Math.cos(ph) * .95 * lump, z = rr * Math.sin(ph) * Math.sin(th) * .9; const yy = WL - .02 - (y + .95) / 1.9 * 1.85; put(f, x * (.55 + (WL - yy) * .35), yy, z, C.g, Math.random(), .55); }
  for (let i = 0; i < Q(6000); i++) { const a = Math.random() * 6.283, r = Math.sqrt(Math.random()) * 1.9; put(f, Math.cos(a) * r, WL + rnd(.015), Math.sin(a) * r * .7, C.t, -1, .3); }
  f.labels = [{t:'$63 M en libros', x:.95, y:.78, z:0, nr:1}, {id:'deep', t:S2.ice ? '≈ $56.000 M de costo real' : '¿?', x:0, y:-.55, z:0, nr:1}]; return dust(f); }
function stairsForm(sel){ const f = F(); STAIRS.forEach((s, i) => { const x = -1.35 + i * .9, h = .45 + i * .42, lit = sel >= 0 && i <= sel, tgt = i === 3; box(f, x, -1.1 + h / 2, 0, .72, h, .7, Q(5200), lit ? pick(C.o, C.y) : tgt ? pick(C.y, C.c) : C.g, -1, lit ? .95 : tgt ? .55 : .4); f.labels.push({t:s[0], x, y:-1.3, z:0, nr:1, dim:!lit && !tgt}); });
  if (sel >= 0 && sel < 3) { const a = [-1.35 + sel * .9, -1.1 + .45 + sel * .42 + .2, 0], b = [1.35, -1.1 + .45 + 3 * .42 + .2, 0]; line(f, a, b, Q(9000), C.y, .95, .45, 1); f.labels.push({t:'La brecha', x:(a[0] + b[0]) / 2, y:Math.max(a[1], b[1]) + .55, z:0, nr:1}); }
  return dust(f); }
function monthsForm(yr){ const M = ['E', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']; return barsForm(M.map((m, i) => [(i + 1) / 12, i < 11 ? C.o : C.y, m, i === 11 ? cop(yr) : ''])); }

/* ---------------- Láminas ---------------- */
const S2 = {know:'', crt:'', ice:false, stair:store.get('stair', -1), line:0, cs:0, ind:'r', picks:store.get('picks', []).filter(i => i >= 0 && i < PICKS.length).slice(0, 3)};
let yr = 0;
const CFG = {
  inicio:{f:() => logoForm(false), bg:.8, rot:'sway', amp:.3, sc:.7, ex:[1.75, .9]},
  pregunta:{f:questionForm, bg:.28, rot:'sway', amp:.4, sc:.72, ex:[1.45, 1.45]},
  sistemas:{f:systemsForm, bg:.2, rot:'none', mode:5, sc:.62, ex:[1.85, 1.2]},
  iceberg:{f:icebergForm, bg:.2, rot:'sway', amp:.35, tilt:.18, mode:2, hi:C.o, sc:.66, ex:[1.9, 1.6]},
  cifra:{f:() => monthsForm(yr), bg:.22, rot:'sway', amp:.25, tilt:.12, sc:.66, ex:[1.85, 1.6]},
  escalera:{f:() => stairsForm(S2.stair), bg:.2, rot:'sway', amp:.3, tilt:.15, mode:6, sc:.66, ex:[2.05, 1.5]},
  lineas:{f:() => nodesForm(LINES.map(l => l.s), S2.line, LINES.map(l => l.c)), bg:.2, rot:'none', sc:.62, ex:[2.1, 1.35], cx:.52},
  resultados:{f:() => barsForm(CASES[S2.cs].bars.map(([h, c, l, v]) => [h, C[c], l, v])), bg:.22, rot:'sway', amp:.3, tilt:.1, sc:.66, ex:[1.8, 1.6], cx:.5},
  indicadores:{f:crowdForm, bg:.18, rot:'sway', amp:.35, tilt:.62, mode:2, sc:.72, hi:[.2, .85, .74], ex:[1.9, 1.0], cx:.5},
  modelo:{f:() => helixForm(PHASES, ui.ph), bg:.22, rot:'spin', spd:.32, tilt:.15, sc:.62, ex:[1.9, 1.6]},
  clientes:{f:() => orgsForm('Cada punto es una organización intervenida'), bg:.22, rot:'spin', spd:.1, tilt:.55, sc:.62, ex:[2.05, 1.0], cx:.5},
  siguiente:{f:() => routeForm(PICKS, S2.picks), bg:.2, rot:'sway', amp:.25, tilt:.2, mode:6, sc:.68, ex:[1.95, 1.35]},
  cierre:{f:() => logoForm(true), bg:.8, rot:'sway', amp:.3, tilt:.12, sc:.66, ex:[2.25, 1.0]}
};
ui.ph = 0;
function ENTER(id){
  if (id === 'iceberg') ui.fillT = S2.ice ? 1.05 : 0;
  if (id === 'indicadores') ui.fillT = S2.ind === 'p' ? .82 : .22;
  if (id === 'resultados') kpiRun();
  if (id === 'cifra') calcRun(true);
}

/* segmento */
function applySeg(){ const S = SEG[seg]; document.body.dataset.seg = seg; $$('[data-t]').forEach(el => { const v = S[el.dataset.t]; if (typeof v === 'string') el.textContent = v; }); $$('[data-seg]').forEach(b => b.setAttribute('aria-pressed', b.dataset.seg === seg)); buildCalc(); }
$$('[data-seg]').forEach(b => b.onclick = () => { seg = b.dataset.seg; store.set('seg', seg); applySeg(); });

/* pregunta */
const KNOW = {si:'<b>Entonces el problema no fue de conocimiento.</b> Fue de conducta. La persona sabía qué hacer y aun así hizo otra cosa: saber no es hacer.', no:'<b>Entonces hay que capacitar, y aun así no basta.</b> Una vez la persona sabe, la conducta sigue dependiendo del contexto, del líder y del hábito.', ns:'<b>Esa respuesta ya dice mucho.</b> Si no sabemos por qué ocurrió, tampoco sabemos qué conducta cambiar. Por ahí empieza el diagnóstico.'};
$$('[data-know]').forEach(b => b.onclick = () => { press('[data-know]', b); const fb = $('#knowFb'); fb.innerHTML = KNOW[b.dataset.know]; fb.classList.remove('hide'); });

/* tres segundos */
$$('[data-ans]').forEach(b => b.onclick = () => { press('[data-ans]', b); const fast = b.dataset.ans === '10'; const fb = $('#crtFb'); fb.classList.remove('hide'); fb.innerHTML = fast ? '<b>Respondió el piloto automático:</b> rápido, seguro y equivocado. Si los guantes costaran $10.000, el casco costaría $110.000 y el total, $120.000. Los guantes cuestan $5.000.' : '<b>Frenó a tiempo.</b> Los guantes cuestan $5.000 y el casco $105.000. La respuesta que salta primero es $10.000, y la mayoría no frena (Frederick, 2005).'; $('#crtSo').classList.remove('hide'); ui.chaos = fast ? 4 : .2; });

/* iceberg */
$('#iceBtn').onclick = () => { S2.ice = true; $('#iceBtn').classList.add('hide'); $('#iceAns').classList.remove('hide'); countTo($('#iceNum'), 56000, v => '$' + nf(Math.round(v / 100) * 100) + ' M', 1800); if (st.id === 'iceberg') { ui.fillT = 1.05; setLabel('deep', '≈ $56.000 M de costo real'); } };

/* calculadora */
let calcV = {}, calcT = 0;
function buildCalc(){ const S = SEG[seg], saved = store.get('calc-' + seg, {}); calcV = {}; $('#calc').innerHTML = S.calc.map(([k, l, d]) => { calcV[k] = saved[k] ?? d; return `<label>${l}<input id="c-${k}" data-k="${k}" type="text" inputmode="numeric" value="${nf(calcV[k])}"></label>`; }).join(''); $$('#calc input').forEach(inp => { inp.onblur = () => { inp.value = nf(calcV[inp.dataset.k] || 0); }; inp.oninput = () => { calcV[inp.dataset.k] = +inp.value.replace(/[^\d]/g, ''); store.set('calc-' + seg, calcV); calcRun(); }; }); calcRun(); }
function calcRun(now){ const S = SEG[seg]; yr = Math.max(0, S.calc ? (calcV.n * calcV.a / 100 * calcV.c) || 0 : 0); $('#frG').textContent = cop(yr); $('#frL').textContent = cop(yr / 12) + ' / mes'; clearTimeout(calcT); if (st.id === 'cifra' && !now) calcT = setTimeout(() => recolor('cifra'), 450); }
$$('[data-fr]').forEach(b => b.onclick = () => { press('[data-fr]', b); $('#frFb').classList.remove('hide'); });

/* escalera */
$('#steps').innerHTML = STAIRS.map((s, i) => `<button data-st="${i}" aria-pressed="false">${s[0]}<small>${s[1]}</small></button>`).join('');
function stairTxt(){ const i = S2.stair; $$('[data-st]').forEach((b, j) => { b.setAttribute('aria-pressed', j === i); b.classList.toggle('lit', i >= 0 && j < i); }); const o = $('#stairOut'); if (i < 0) o.textContent = 'Elija un nivel.'; else if (i === 3) o.innerHTML = '<b>Impactar.</b> Pocas organizaciones llegan aquí. El trabajo ahora es sostenerlo y medirlo para que no se devuelva.'; else o.innerHTML = `<b>Hoy: ${STAIRS[i][0]}.</b> La brecha hasta «Impactar» es de ${3 - i} ${3 - i === 1 ? 'peldaño' : 'peldaños'}. Cumplir protege el papel; transformar e impactar protegen a la gente. Ahí trabaja Inside.`; }
$$('[data-st]').forEach(b => b.onclick = () => { S2.stair = +b.dataset.st; store.set('stair', S2.stair); stairTxt(); recolor('escalera'); });
stairTxt();

/* líneas */
$('#lineTabs').innerHTML = LINES.map((l, i) => `<button data-ln="${i}" aria-pressed="${!i}"><em>0${i + 1}</em>${l.n}</button>`).join('');
function lineCard(){ const l = LINES[S2.line]; $('#lineCard').innerHTML = `<h3 style="color:${l.c}">${l.n}</h3><p>${l.d}</p><ul>${l.b.map(x => `<li>${x}</li>`).join('')}</ul><div>${l.i.map(x => `<span class="tag">${x}</span>`).join('')}</div><div class="res"><b>${l.r[0]}</b><span>${l.r[1]}</span></div>`; }
$$('[data-ln]').forEach(b => b.onclick = () => { S2.line = +b.dataset.ln; press('[data-ln]', b); lineCard(); recolor('lineas'); });
lineCard();

/* resultados */
$('#kpis').innerHTML = KPI.map((k, i) => `<div><b data-kpi="${i}">${k[1]}${nf(k[0])}</b><span>${k[2]}</span></div>`).join('');
let kpiDone = false;
function kpiRun(){ if (kpiDone) return; kpiDone = true; $$('[data-kpi]').forEach(el => { const k = KPI[+el.dataset.kpi]; countTo(el, k[0], v => k[1] + nf(Math.round(v)), 1600); }); }
$('#caseTabs').innerHTML = CASES.map((c, i) => `<button data-cs="${i}" aria-pressed="${!i}">${c.k}</button>`).join('');
function caseCard(){ const c = CASES[S2.cs]; $('#caseCard').innerHTML = `<div class="res" style="border:0;margin:0;padding:0"><b>${c.k}</b><span style="font-size:16px;color:var(--ink)">${c.t}</span></div><p class="src" style="margin:8px 0 0">${c.d}</p>`; }
$$('[data-cs]').forEach(b => b.onclick = () => { S2.cs = +b.dataset.cs; press('[data-cs]', b); caseCard(); recolor('resultados'); });
caseCard();

/* indicadores */
function indList(){ $('#indList').innerHTML = IND[S2.ind].map(([a, b]) => `<div><b>${a}</b><span>${b}</span></div>`).join(''); }
$$('[data-ind]').forEach(b => b.onclick = () => { S2.ind = b.dataset.ind; press('[data-ind]', b); indList(); if (st.id === 'indicadores') ui.fillT = S2.ind === 'p' ? .82 : .22; });
indList();

/* modelo */
$('#phases').innerHTML = PHASES.map((p, i) => `<button style="--c:${p.c}" data-ph="${i}" aria-pressed="${!i}">${p.n}</button>`).join('');
function phaseCard(){ const p = PHASES[ui.ph]; $('#pcard').innerHTML = `<h3 style="color:${p.c}">${p.n}</h3><p>${p.t}</p><p class="recv"><b>Usted recibe:</b> ${p.r}</p>`; }
$$('[data-ph]').forEach(b => b.onclick = () => { ui.ph = +b.dataset.ph; press('[data-ph]', b); phaseCard(); recolor('modelo'); });
phaseCard();

/* clientes */
$('#logos').innerHTML = CL.map(c => `<span class="${CLHI.includes(c) ? 'hi' : ''}">${c}</span>`).join('');
$('#stories').innerHTML = STORIES.map(([a, b]) => `<div><b>${a}</b>${b}</div>`).join('');

/* siguiente paso */
$('#levers').innerHTML = PICKS.map((l, i) => `<button class="chip" data-lv="${i}" aria-pressed="false">${l}</button>`).join('');
function routeTxt(){ const l = S2.picks.map(i => PICKS[i]); const o = $('#routeOut'); o.innerHTML = l.length < 3 ? (l.length ? `Lleva ${l.length} de 3: ${l.join(' · ')}.` : 'Elija hasta tres.') : `<b>Sus tres indicadores:</b> ${l.join(' · ')}. Con ellos armamos la línea base de la primera reunión.`; $('#myRoute').textContent = l.length ? `Empezamos por: ${l.join(' · ')}.` : ''; $$('[data-lv]').forEach(b => b.setAttribute('aria-pressed', S2.picks.includes(+b.dataset.lv))); }
$$('[data-lv]').forEach(b => b.onclick = () => { const i = +b.dataset.lv; if (S2.picks.includes(i)) S2.picks = S2.picks.filter(x => x !== i); else { S2.picks.push(i); if (S2.picks.length > 3) S2.picks.shift(); } store.set('picks', S2.picks); routeTxt(); recolor('siguiente'); });
routeTxt();
applySeg();
