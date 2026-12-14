/* ===== Motor compartido Inside frontera: universo de partículas GPU, navegación y cierre ===== */
const LOGO = "data:image/png;base64,__LOGO__";
const PHOTO = "data:image/jpeg;base64,__PHOTO__";
const CAL = 'https://calendly.com/camilo-rico-inside-consulting';
document.querySelectorAll('[data-logo]').forEach(i => i.src = LOGO);
document.documentElement.classList.add('js');
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const store = {get(k, d){try{const v = localStorage.getItem(KEY + k); return v == null ? d : JSON.parse(v);}catch(e){return d;}}, set(k, v){try{localStorage.setItem(KEY + k, JSON.stringify(v));}catch(e){}}};
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const nf = (v, d = 0) => v.toLocaleString('es-CO', {minimumFractionDigits:d, maximumFractionDigits:d});
const cop = v => { const a = Math.abs(v); if (a >= 1e6) { const m = v / 1e6; return '$' + nf(m, Math.abs(m) < 10 ? 2 : 1) + ' M'; } if (a >= 1e3) return '$' + nf(v / 1e3, 0) + ' mil'; return '$' + nf(v, 0); };
function countTo(el, to, fmt, ms = 1400){ if (RM) { el.textContent = fmt(to); return; } const t0 = performance.now(); const step = n => { const k = Math.min(1, (n - t0) / ms), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(to * e); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); }
const press = (sel, b) => $$(sel).forEach(x => x.setAttribute('aria-pressed', x === b));

/* ---------------- WebGL ---------------- */
const cv = $('#gl');
const gl = cv.getContext('webgl', {antialias:false, alpha:false, powerPreference:'high-performance'});
const mobile = matchMedia('(max-width:760px)').matches || (navigator.hardwareConcurrency || 8) < 4;
const N = mobile ? 42000 : 80000;
let W = 0, H = 0, DPR = 1;
const mouse = {x:-9, y:-9, sx:-9, sy:-9, ux:.5, uy:.5, sux:.5, suy:.5};
addEventListener('pointermove', e => { mouse.x = e.clientX / W * 2 - 1; mouse.y = 1 - e.clientY / H * 2; mouse.ux = e.clientX / W; mouse.uy = 1 - e.clientY / H; }, {passive:true});
document.addEventListener('pointerleave', () => { mouse.x = mouse.y = -9; });

const BGF = `precision highp float;uniform vec2 r;uniform float t;uniform vec2 m;uniform float I;uniform vec2 ce;uniform float dk;
vec3 navy=vec3(.063,.102,.247),org=vec3(.949,.455,.02),teal=vec3(.059,.557,.486),yel=vec3(.976,.667,.02);
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p*=2.02;a*=.5;}return s;}
void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=uv*vec2(r.x/r.y,1.)*1.6;
 vec2 q=vec2(fbm(p+t*.05),fbm(p+vec2(5.2,1.3)-t*.04));
 vec2 mm=(m-uv)*vec2(r.x/r.y,1.);float pull=exp(-dot(mm,mm)*6.);
 vec2 w=vec2(fbm(p+3.*q+vec2(1.7,9.2)+t*.08+pull*.8),fbm(p+3.*q+vec2(8.3,2.8)));
 float f=fbm(p+2.5*w);
 float wave=sin(uv.x*6.2831*1.1+t*.35+f*4.)*.08+.42;
 float band=smoothstep(.10,.0,abs(uv.y-wave-f*.25));
 vec3 c=navy;c=mix(c,teal,smoothstep(.45,.85,f)*.75);c=mix(c,org,smoothstep(.55,.95,w.x)*.85);
 c=mix(c,yel,band*.55+pull*.18);c+=org*band*.35;
 c*=.75+.35*uv.y;
 vec3 base=navy*(.85+.3*uv.y)+vec3(.02,.03,.08)*f;
 vec2 dc=(uv-ce)*vec2(r.x/r.y,1.);float veil=1.-dk*exp(-dot(dc,dc)*2.2);
 gl_FragColor=vec4(mix(base,c,I)*veil,1.);}`;
const BGV = `attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}`;
const PV = `precision highp float;
attribute vec3 aA,aB,aCA,aCB;attribute vec4 aR;attribute float aK;
uniform float uT,uM,uRot,uFill,uMode,uSplit,uAsp,uSc,uPx,uChaos,uLeak,uAl,uTilt;
uniform vec2 uCen,uMs;uniform vec3 uHi;
varying vec3 vC;varying float vA;
vec3 flow(vec3 p,float t){return vec3(sin(p.y*3.1+t+aR.x*6.)+sin(p.z*2.3-t*.7),sin(p.z*2.7+t*.8+aR.y*6.)+sin(p.x*3.3+t*.6),sin(p.x*2.9-t*.9+aR.z*6.)+sin(p.y*2.1+t*.5));}
void main(){
 float e=uM*uM*(3.-2.*uM);
 vec3 b=aB;vec3 col=aCB;float k=aK;
 if(uMode==1.){float on=step(k,uFill)*step(0.,k);col=k<0.?aCB:mix(vec3(.16,.2,.36),uHi,on);}
 else if(uMode==2.){if(k>=0.){float s=clamp((uFill-k)*30.,0.,1.);col=mix(aCB,uHi,s);b.y+=sin(s*3.1416)*.06;}}
 else if(uMode==5.){if(b.x<0.||uSplit>0.){b+=flow(b*2.2,uT*2.4)*.05*uChaos;col*=1.+.3*uChaos*(.5+.5*sin(uT*9.+aR.x*30.));}}
 else if(uMode==6.){if(k>=0.){float pu=pow(.5+.5*sin(k*48.-uT*5.),6.);col=aCB*(.35+1.4*pu);}}
 else if(uMode==7.){if(k>=0.){float f=fract(k+uT*.07);b.x=-2.+f*4.;col=aCB*(.5+.8*smoothstep(.0,.2,f)*smoothstep(1.,.75,f));}}
 float c=cos(uRot),s=sin(uRot);b.xz=vec2(c*b.x-s*b.z,s*b.x+c*b.z);
 float ct=cos(uTilt),st=sin(uTilt);b.yz=vec2(ct*b.y-st*b.z,st*b.y+ct*b.z);
 vec3 p=mix(aA,b,e);
 float burst=sin(3.1416*uM);
 p+=flow(mix(aA,b,.5)*1.2,uT*.5)*burst*.42*(aR.w+.25);
 p+=flow(b*1.7+aR.xyz,uT*.35)*.006;
 p*=uSc;
 float per=3./(3.-p.z);
 vec2 sp=vec2(p.x/uAsp,p.y)*per+uCen;
 vec2 d=sp-uMs;d.x*=uAsp;float dl=length(d);
 sp+=vec2(d.x/uAsp,d.y)/(dl+.001)*exp(-dl*dl*30.)*.07;
 gl_Position=vec4(sp,0.,1.);
 gl_PointSize=uPx*per*(.55+aR.z*.9);
 vC=mix(aCA,col,e);
 vA=uAl*clamp(.25+.75*(per-.55),0.,1.25);
}`;
const PF = `precision mediump float;varying vec3 vC;varying float vA;
void main(){vec2 c=gl_PointCoord-.5;float d=dot(c,c);if(d>.25)discard;float a=(1.-d*4.);gl_FragColor=vec4(vC*vA*a*a,1.);}`;

let ok = !!gl, P = null, B = null; const U = {}, UB = {};
function sh(t, s){ const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(o); return o; }
function prog(v, f){ const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, v)); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, f)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw gl.getProgramInfoLog(p); return p; }
const buf = {}, attrs = {aA:3, aB:3, aCA:3, aCB:3, aR:4, aK:1};
const cur = {A:new Float32Array(N * 3), CA:new Float32Array(N * 3), B:new Float32Array(N * 3), CB:new Float32Array(N * 3), K:new Float32Array(N).fill(-1)};
try {
  if (ok) {
    B = prog(BGV, BGF); P = prog(PV, PF);
    ['r', 't', 'm', 'I', 'ce', 'dk'].forEach(n => UB[n] = gl.getUniformLocation(B, n));
    ['uT', 'uM', 'uRot', 'uFill', 'uMode', 'uSplit', 'uAsp', 'uSc', 'uPx', 'uChaos', 'uLeak', 'uAl', 'uTilt', 'uCen', 'uMs', 'uHi'].forEach(n => U[n] = gl.getUniformLocation(P, n));
    buf.q = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf.q); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const R = new Float32Array(N * 4); for (let i = 0; i < R.length; i++) R[i] = Math.random();
    for (const a in attrs) { buf[a] = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf[a]); gl.bufferData(gl.ARRAY_BUFFER, a === 'aR' ? R : new Float32Array(N * attrs[a]), gl.DYNAMIC_DRAW); }
  }
} catch (err) { console.warn('WebGL', err); ok = false; }
function up(a, data){ gl.bindBuffer(gl.ARRAY_BUFFER, buf[a]); gl.bufferSubData(gl.ARRAY_BUFFER, 0, data); }

/* ---------------- Formaciones genéricas ---------------- */
const C = {o:[.95, .46, .03], y:[.98, .67, .05], t:[.17, .71, .63], c:[.97, .96, .93], b:[.37, .5, .88], g:[.42, .47, .62]};
const rnd = (a = 1) => (Math.random() - .5) * a;
const Q = n => Math.round(n * (mobile ? .5 : 1));
function F(){ return {p:new Float32Array(N * 3), c:new Float32Array(N * 3), k:new Float32Array(N).fill(-1), n:0, labels:[]}; }
function put(f, x, y, z, col, k, br = 1){ if (f.n >= N) return; const i = f.n++; f.p[i * 3] = x; f.p[i * 3 + 1] = y; f.p[i * 3 + 2] = z; f.c[i * 3] = col[0] * br; f.c[i * 3 + 1] = col[1] * br; f.c[i * 3 + 2] = col[2] * br; if (k !== undefined) f.k[i] = k; }
function dust(f){ while (f.n < N) { const r = 2.4 + Math.random() * 3, th = Math.random() * 6.283, ph = Math.acos(2 * Math.random() - 1); const col = Math.random() < .12 ? C.o : Math.random() < .3 ? C.t : C.b; put(f, r * Math.sin(ph) * Math.cos(th) * 1.5, r * Math.cos(ph) * .9, r * Math.sin(ph) * Math.sin(th) - 1.2, col, -1, .1 + Math.random() * .16); } return f; }
function shuffle(a){ for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; }
function sample(draw, w, h, step){ const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const d = g.getImageData(0, 0, w, h).data, pts = []; for (let y = 0; y < h; y += step) for (let x = 0; x < w; x += step) if (d[(y * w + x) * 4 + 3] > 130) pts.push([x / w - .5, -(y / h - .5) * h / w]); return shuffle(pts); }
function sphere(f, cx, cy, cz, r, n, col, k, br = 1){ for (let i = 0; i < n; i++) { const th = Math.random() * 6.283, ph = Math.acos(2 * Math.random() - 1), rr = r * Math.cbrt(Math.random() * .3 + .7); put(f, cx + rr * Math.sin(ph) * Math.cos(th), cy + rr * Math.cos(ph), cz + rr * Math.sin(ph) * Math.sin(th), typeof col === 'function' ? col() : col, typeof k === 'function' ? k() : k, br); } }
function box(f, cx, cy, cz, w, h, d, n, col, k, br = 1){ for (let i = 0; i < n; i++) put(f, cx + rnd(w), cy + rnd(h), cz + rnd(d), typeof col === 'function' ? col() : col, typeof k === 'function' ? k() : k, br); }
function line(f, a, b, n, col, br = .5, bend = 0, kf){ for (let i = 0; i < n; i++) { const t = Math.random(); put(f, a[0] + (b[0] - a[0]) * t + rnd(.02), a[1] + (b[1] - a[1]) * t + Math.sin(t * Math.PI) * bend + rnd(.02), a[2] + (b[2] - a[2]) * t + rnd(.02), col, kf ? t : -1, br); } }
const pick = (...a) => () => a[Math.random() * a.length | 0];
function hex(h){ return [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16) / 255); }
let logoPts = null, qPts = null;
function logoForm(final){
  const f = F(), w = 3.4, M = Math.min(logoPts.length, mobile ? 17000 : 30000);
  for (let i = 0; i < M; i++) { const [x, y] = logoPts[i]; const col = Math.random() < .72 ? C.o : Math.random() < .5 ? C.y : C.c; put(f, x * w, y * w + (final ? .15 : 0), rnd(.08), col, -1, .9); }
  if (final) { const G = Q(20000); for (let i = 0; i < G; i++) { const a = Math.random() * 6.283, r = 1.6 + Math.pow(Math.random(), 2) * .5, arm = Math.sin(a * 2 + r * 3) * .1; put(f, Math.cos(a) * r, (Math.random() - .5) * .08 + arm, Math.sin(a) * r * .45 - .2, Math.random() < .5 ? C.t : C.o, -1, .45); } }
  else { const G = Q(11000); for (let i = 0; i < G; i++) { const a = Math.random() * 6.283, r = 1.95 + rnd(.12); put(f, Math.cos(a) * r, Math.sin(a) * r * .62, rnd(.2) - .3, Math.random() < .5 ? C.y : C.t, -1, .35); } }
  return dust(f);
}
function questionForm(){ const f = F(), M = Math.min(qPts.length, mobile ? 12000 : 22000); for (let i = 0; i < M; i++) { const [x, y] = qPts[i]; put(f, x * 2.2, y * 2.2, rnd(.15), Math.random() < .7 ? C.y : C.o, -1, .9); } return dust(f); }
function ringForm(){ const f = F(), M = Q(32000); for (let i = 0; i < M; i++) { const a = Math.random() * 6.283, r = 1.25 + rnd(.26) * Math.random(); put(f, Math.sin(a) * r, Math.cos(a) * r, rnd(.22), C.o, a / 6.283, 1); } f.labels = [{id:'ring', t:'', x:0, y:0, z:0, big:1}]; return dust(f); }
function systemsForm(){ const f = F(), M = Q(18000); sphere(f, -1.05, 0, 0, .7, M, pick(C.o, C.y, C.o), -1, .95); sphere(f, 1.05, 0, 0, .7, M, pick(C.t, C.c, C.t), -1, .85); f.labels = [{t:'Sabe la norma', x:1.05, y:-1.05, z:0, nr:1}, {t:'Actúa en automático', x:-1.05, y:-1.05, z:0, nr:1}]; return dust(f); }
function crowdForm(){ const f = F(), cols = mobile ? 12 : 16, rows = mobile ? 7 : 9, per = mobile ? 110 : 170; for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) { const x = (q / (cols - 1) - .5) * 3.5 + rnd(.07) + (r % 2 ? .1 : 0), z = (r / (rows - 1) - .5) * 2.6 + rnd(.07), key = Math.random(), hg = .85 + Math.random() * .3; for (let j = 0; j < per; j++) { if (j < per * .32) { const th = Math.random() * 6.283, ph = Math.acos(2 * Math.random() - 1), rr = .055 * Math.cbrt(Math.random()); put(f, x + rr * Math.sin(ph) * Math.cos(th), -.5 + .36 * hg + rr * Math.cos(ph), z + rr * Math.sin(ph) * Math.sin(th), C.g, key, .9); } else { const yy = Math.random(), a = Math.random() * 6.283, rr = .075 * (1 - yy * .45) * Math.sqrt(Math.random() * .4 + .6); put(f, x + Math.cos(a) * rr, -.5 + yy * .27 * hg, z + Math.sin(a) * rr * .8, C.g, key, .7); } } } return dust(f); }
function helixForm(phases, sel){ const f = F(), M = Q(30000), L = 2.7, R = .62, turns = 2.2; const pc = phases.map(p => hex(p.c)); for (let i = 0; i < M; i++) { const t = Math.random(), y = -L / 2 + L * t, a = t * turns * 6.283, ph = Math.min(3, t * 4 | 0); const on = sel === ph || sel === 4, br = on ? 1 : .28; const kind = Math.random(); if (kind < .78) { const off = kind < .39 ? 0 : Math.PI; put(f, Math.cos(a + off) * R + rnd(.05), y + rnd(.03), Math.sin(a + off) * R + rnd(.05), pc[ph], -1, br); } else { const tt = Math.round(t * 34) / 34, aa = tt * turns * 6.283, u = Math.random() * 2 - 1; put(f, Math.cos(aa) * R * u, -L / 2 + L * tt, Math.sin(aa) * R * u, pc[ph], -1, br * .7); } } const ib = sel === 4 ? .85 : .22; for (let i = 0; i < Q(10000); i++) { const a = Math.random() * 6.283, yy = (Math.random() * 2 - 1) * 1.55, r = 1.18 + rnd(.06); put(f, Math.cos(a) * r, yy, Math.sin(a) * r, pc[4], -1, ib * (Math.random() < .3 ? 1 : .35)); } f.labels = phases.slice(0, 4).map((p, i) => ({t:p.n, x:1.55, y:-L / 2 + L * (i + .5) / 4, z:0, nr:1, c:p.c})).reverse(); return dust(f); }
function orgsForm(label){ const f = F(), per = mobile ? 150 : 300; sphere(f, 0, 0, 0, .32, Q(6000), pick(C.o, C.y, C.c), -1, .95); for (let i = 0; i < 100; i++) { const a = i * 2.39996, r = .7 + Math.sqrt(i / 100) * 1.25, x = Math.cos(a) * r, z = Math.sin(a) * r, y = Math.sin(i * 1.7) * .14; sphere(f, x, y, z, .055 + (i % 7 === 0 ? .03 : 0), per, i % 3 ? C.t : C.o, -1, .9); line(f, [x, y, z], [0, 0, 0], mobile ? 30 : 60, C.b, .35); } f.labels = [{t:label || 'Cada punto es una organización intervenida', x:0, y:-1.5, z:0, nr:1}]; return dust(f); }
/* Órbita de líneas: items = [{n, c, g}], sel = índice destacado */
function orbitForm(items, sel){ const f = F(), n = items.length; sphere(f, 0, 0, 0, .34, Q(5000), pick(C.o, C.y, C.c), -1, .9);
  const pos = items.map((_, i) => { const a = i / n * 6.283 - Math.PI / 2; return [Math.cos(a) * 1.5, Math.sin(a) * .25, Math.sin(a) * 1.5]; });
  for (let i = 0; i < Q(9000); i++) { const a = Math.random() * 6.283, r = 1.5 + rnd(.03); put(f, Math.cos(a) * r, Math.sin(a) * .25, Math.sin(a) * r, C.b, -1, .22); }
  pos.forEach((p, i) => { const on = sel === i, col = hex(items[i].c); sphere(f, p[0], p[1], p[2], on ? .3 : .17, Q(on ? 5000 : 2200), on ? pick(col, C.c) : col, -1, on || sel < 0 ? 1 : .5); if (on) line(f, p, [0, 0, 0], Q(7000), col, .9, .15, 1); });
  f.labels = pos.map((p, i) => ({t:items[i].s || items[i].n, x:p[0], y:p[1] - (sel === i ? .48 : .34), z:p[2], dim:sel >= 0 && sel !== i})); return dust(f); }
/* Barras antes/después en partículas */
function barsForm(pairs){ const f = F(), n = pairs.length, gap = 3.2 / n; pairs.forEach(([h, col, lab, val], i) => { const x = -1.6 + gap * (i + .5), hh = Math.max(.04, h) * 2.2; box(f, x, -1.1 + hh / 2, 0, gap * .62, hh, .5, Q(Math.round(14000 * Math.max(.15, h))), col, -1, .95); if (val) f.labels.push({t:val, x, y:-1.1 + hh + .18, z:0, nr:1}); if (lab) f.labels.push({t:lab, x, y:-1.32, z:0, nr:1, dim:1}); }); for (let i = 0; i < Q(2500); i++) put(f, rnd(3.6), -1.12, rnd(.7), C.c, -1, .35); return dust(f); }
/* Anillo de nodos (sectores, etc.) */
function nodesForm(names, sel, cols){ const f = F(), n = names.length; sphere(f, 0, 0, 0, .26, Q(3500), pick(C.o, C.c), -1, .85); const pos = names.map((_, i) => { const a = i / n * 6.283; return [Math.cos(a) * 1.45, Math.sin(a) * 1.0, Math.sin(a * 2) * .15]; }); pos.forEach((p, i) => { const on = sel === i; const cc = cols ? hex(cols[i]) : null; sphere(f, p[0], p[1], p[2], on ? .2 : .1, Q(on ? 3500 : 1300), on ? pick(cc || C.o, C.y) : cc ? pick(cc, cc, C.c) : pick(C.t, C.b), -1, on || sel < 0 ? 1 : .55); line(f, p, [0, 0, 0], Q(on ? 4000 : 500), on ? C.y : C.b, on ? .9 : .3, 0, on); }); f.labels = pos.map((p, i) => ({t:names[i], x:p[0], y:p[1] - (sel === i ? .34 : .24), z:p[2], nr:1, dim:sel >= 0 && sel !== i})); return dust(f); }
/* Ruta: centro + palancas elegidas */
function routeForm(names, chosen){ const f = F(), n = names.length, pos = names.map((_, i) => { const a = i / n * 6.283 + .5; return [Math.cos(a) * 1.45, Math.sin(a) * .95, Math.sin(a * 2) * .2]; }); pos.forEach((p, i) => { const on = chosen.includes(i); sphere(f, p[0], p[1], p[2], on ? .2 : .14, Q(2400), on ? pick(C.o, C.y) : C.g, -1, on ? 1 : .45); }); sphere(f, 0, 0, 0, .3, Q(4000), pick(C.c, C.o), -1, .8); const pts = [[0, 0, 0], ...chosen.map(i => pos[i])]; if (chosen.length) { const S = Q(16000), segs = pts.length - 1; for (let i = 0; i < S; i++) { const u = Math.random() * segs, si = Math.min(segs - 1, u | 0), t = u - si, a = pts[si], b = pts[si + 1]; put(f, a[0] + (b[0] - a[0]) * t + rnd(.03), a[1] + (b[1] - a[1]) * t + Math.sin(t * Math.PI) * .35 + rnd(.03), a[2] + (b[2] - a[2]) * t + rnd(.03), C.y, u / segs, .9); } } f.labels = pos.map((p, i) => ({t:names[i], x:p[0], y:p[1] - .34, z:p[2], nr:1, dim:!chosen.includes(i)})); return dust(f); }

/* ---------------- Estado y morph ---------------- */
const ui = {fill:0, fillT:0, hi:C.o, chaos:1};
const st = {m:1, cfg:null, id:'', rot:0, bg:1, bgT:1, tilt:0, labels:[]};
function morph(id, keep){
  const cfg = CFG[id]; if (!cfg || !ok || !logoPts) { st.id = id; st.cfg = cfg || st.cfg; return; }
  const e = st.m * st.m * (3 - 2 * st.m), c = Math.cos(st.rot), s = Math.sin(st.rot), ct = Math.cos(st.tilt), sn = Math.sin(st.tilt);
  const A = cur.A, Bp = cur.B;
  for (let i = 0; i < N; i++) { const j = i * 3; const bx = Bp[j], by = Bp[j + 1], bz = Bp[j + 2]; const x2 = c * bx - s * bz, z2 = s * bx + c * bz; const y3 = ct * by - sn * z2, z3 = sn * by + ct * z2; A[j] += (x2 - A[j]) * e; A[j + 1] += (y3 - A[j + 1]) * e; A[j + 2] += (z3 - A[j + 2]) * e; for (let q = 0; q < 3; q++) cur.CA[j + q] += (cur.CB[j + q] - cur.CA[j + q]) * e; }
  const f = cfg.f();
  cur.B.set(f.p); cur.CB.set(f.c); cur.K.set(f.k);
  up('aA', cur.A); up('aCA', cur.CA); up('aB', cur.B); up('aCB', cur.CB); up('aK', cur.K);
  if (!keep) st.rot = cfg.rot === 'spin' ? st.rot % 6.283 : 0;
  st.cfg = cfg; st.id = id; st.m = RM ? 1 : 0; st.bgT = cfg.bg; st.labels = f.labels;
  buildLabels();
}
function recolor(id){ if (!ok || !logoPts) return; if (id && st.id !== id) return; morph(st.id, true); st.m = RM ? 1 : .35; }

/* ---------------- Etiquetas proyectadas ---------------- */
const LB = $('#labels'); let lbEls = [];
function buildLabels(){ LB.innerHTML = st.labels.map(l => `<div class="lb${l.big ? ' big' : ''}" ${l.c ? `style="color:${l.c}"` : ''}></div>`).join(''); lbEls = [...LB.children]; lbEls.forEach((el, i) => el.textContent = st.labels[i].t); }
function setLabel(id, txt){ const i = st.labels.findIndex(l => l.id === id); if (i >= 0) { st.labels[i].t = txt; if (lbEls[i]) lbEls[i].textContent = txt; } }
function layout(){ const asp = W / H, mob = W < 761, cfg = st.cfg || {}; const ex = cfg.ex || [1.6, 1.2], cen = mob ? [0, .44] : [cfg.cx || (W < 1100 ? .5 : .47), .0]; const aw = mob ? .9 : (cfg.aw || (W < 1100 ? .44 : .41)), ah = mob ? .34 : .86; const sc = Math.min(cfg.sc || .65, aw * asp / ex[0], ah / ex[1]); return {asp, sc, cen}; }
function project(x, y, z, L, nr){ let X = x, Y = y, Z = z; if (!nr) { const c = Math.cos(st.rot), s = Math.sin(st.rot); [X, Z] = [c * x - s * z, s * x + c * z]; const ct = Math.cos(st.tilt), sn = Math.sin(st.tilt); [Y, Z] = [ct * Y - sn * Z, sn * Y + ct * Z]; } X *= L.sc; Y *= L.sc; Z *= L.sc; const per = 3 / (3 - Z); return [((X / L.asp) * per + L.cen[0] + 1) / 2 * W, (1 - (Y * per + L.cen[1])) / 2 * H, Z]; }

/* ---------------- Bucle ---------------- */
function resize(){ DPR = Math.min(devicePixelRatio || 1, 1.5); W = innerWidth; H = innerHeight; if (W * H * DPR * DPR > 3.2e6) DPR = Math.sqrt(3.2e6 / (W * H)); cv.width = Math.round(W * DPR); cv.height = Math.round(H * DPR); if (ok) gl.viewport(0, 0, cv.width, cv.height); }
addEventListener('resize', resize); resize();
let last = performance.now(), T = 0, visible = true;
document.addEventListener('visibilitychange', () => visible = !document.hidden);
function frame(now){
  requestAnimationFrame(frame);
  if (!visible || !ok || !st.cfg) return;
  const dt = Math.min(.05, (now - last) / 1000); last = now; if (!RM) T += dt;
  const cfg = st.cfg;
  if (st.m < 1) st.m = Math.min(1, st.m + dt / 2.1);
  if (!RM) { if (cfg.rot === 'spin') st.rot += dt * (cfg.spd || .2); else if (cfg.rot === 'sway') st.rot = Math.sin(T * .35) * (cfg.amp || .3); else st.rot *= .95; }
  st.tilt += ((cfg.tilt || 0) - st.tilt) * .05;
  st.bg += (st.bgT - st.bg) * .04;
  ui.fill += (ui.fillT - ui.fill) * (RM ? 1 : .045);
  ui.chaos += ((cfg.chaos ?? 1) - ui.chaos) * .02;
  mouse.sx += (mouse.x - mouse.sx) * .12; mouse.sy += (mouse.y - mouse.sy) * .12; mouse.sux += (mouse.ux - mouse.sux) * .06; mouse.suy += (mouse.uy - mouse.suy) * .06;
  const L = layout();
  gl.disable(gl.BLEND); gl.useProgram(B);
  gl.bindBuffer(gl.ARRAY_BUFFER, buf.q); const lp = gl.getAttribLocation(B, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  gl.uniform2f(UB.r, cv.width, cv.height); gl.uniform1f(UB.t, T + (st.id === 'cierre' ? 40 : 0)); gl.uniform2f(UB.m, mouse.sux, mouse.suy); gl.uniform1f(UB.I, st.bg); gl.uniform2f(UB.ce, (L.cen[0] + 1) / 2, (L.cen[1] + 1) / 2); gl.uniform1f(UB.dk, st.bg > .5 ? .62 * st.bg : .2);
  gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.disableVertexAttribArray(lp);
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.useProgram(P);
  for (const a in attrs) { const l = gl.getAttribLocation(P, a); if (l < 0) continue; gl.bindBuffer(gl.ARRAY_BUFFER, buf[a]); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, attrs[a], gl.FLOAT, false, 0, 0); }
  gl.uniform1f(U.uT, T); gl.uniform1f(U.uM, st.m); gl.uniform1f(U.uRot, st.rot); gl.uniform1f(U.uTilt, st.tilt);
  gl.uniform1f(U.uFill, ui.fill); gl.uniform1f(U.uMode, cfg.mode || 0); gl.uniform1f(U.uSplit, cfg.split || 0);
  gl.uniform1f(U.uAsp, L.asp); gl.uniform1f(U.uSc, L.sc); gl.uniform1f(U.uPx, (mobile ? 2.4 : 2.5) * DPR);
  gl.uniform1f(U.uChaos, ui.chaos); gl.uniform1f(U.uLeak, 0); gl.uniform1f(U.uAl, W < 761 ? .8 : .95);
  gl.uniform2f(U.uCen, L.cen[0], L.cen[1]); gl.uniform2f(U.uMs, mouse.sx, mouse.sy); gl.uniform3fv(U.uHi, cfg.hi || ui.hi);
  gl.drawArrays(gl.POINTS, 0, N);
  const vis = st.m > .82;
  st.labels.forEach((l, i) => { const el = lbEls[i]; if (!el) return; const [x, y, z] = project(l.x, l.y, l.z, L, l.nr); el.style.transform = `translate(${x}px,${y}px) translate(-50%,-50%)`; el.classList.toggle('on', vis); el.style.opacity = vis ? (l.dim ? .4 : Math.max(.35, Math.min(1, .7 + z))) : 0; });
}

/* ---------------- Navegación, presentador y cierre ---------------- */
let secs = [];
function boot(){
  secs = $$('main .s');
  st.cfg = CFG[secs[0].id];
  $('.dots').innerHTML = secs.map((s, i) => `<button data-go="${i}" aria-label="${s.dataset.name}"><span>${s.dataset.name}</span></button>`).join('');
  const dots = $$('.dots button');
  requestAnimationFrame(frame);
  const img = new Image(); img.src = LOGO;
  Promise.all([img.decode().catch(() => {}), document.fonts && document.fonts.load('800 200px Poppins').catch(() => {})]).then(() => {
    const w = mobile ? 520 : 760, h = Math.round(w * img.naturalHeight / img.naturalWidth);
    logoPts = sample((g, W2, H2) => g.drawImage(img, 0, 0, W2, H2), w, h, mobile ? 3 : 2);
    qPts = sample((g, W2, H2) => { g.fillStyle = '#fff'; g.font = `800 ${H2 * .9}px Poppins, Arial`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('?', W2 / 2, H2 * .54); }, 400, 400, mobile ? 3 : 2);
    if (ok) { const f = dust(F()); cur.A.set(f.p); cur.B.set(f.p); cur.CA.set(f.c); cur.CB.set(f.c); st.m = 1; }
    const id = st.id || secs[0].id; st.id = ''; ENTER(id); morph(id);
  });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) activate(e.target); }), {rootMargin:'-45% 0px -45% 0px'});
  secs.forEach(s => io.observe(s));
  function activate(s){ const id = s.id, i = secs.indexOf(s); dots.forEach((d, j) => d.setAttribute('aria-current', i === j)); if (st.id === id) return; ENTER(id); morph(id); }
  const go = d => { const i = Math.max(0, Math.min(secs.length - 1, secs.findIndex(s => s.id === st.id) + d)); secs[i].scrollIntoView({behavior:RM ? 'auto' : 'smooth'}); };
  dots.forEach(d => d.onclick = () => secs[+d.dataset.go].scrollIntoView({behavior:RM ? 'auto' : 'smooth'}));
  addEventListener('keydown', e => { const tg = e.target.tagName; if (tg === 'INPUT' || tg === 'TEXTAREA') return; if (['ArrowDown', 'PageDown'].includes(e.key) || (e.key === ' ' && tg !== 'BUTTON')) { e.preventDefault(); go(1); } else if (['ArrowUp', 'PageUp'].includes(e.key)) { e.preventDefault(); go(-1); } else if (e.key === 'p' || e.key === 'P') togglePres(); });
  addEventListener('scroll', () => { const h = document.documentElement; $('#bar').style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight) * 100) + '%'; }, {passive:true});
  const rio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } }), {threshold:.15});
  $$('.rv').forEach((el, i) => { el.style.transitionDelay = ((i % 5) * 70) + 'ms'; rio.observe(el); });
  function togglePres(){ const b = $('#presBtn'); if (!b) return; const on = document.body.classList.toggle('pres'); b.setAttribute('aria-pressed', on); }
  if ($('#presBtn')) $('#presBtn').onclick = togglePres;
  document.querySelectorAll('[data-photo]').forEach(im => im.src = PHOTO);
  /* cierre */
  const kin = $('#kin') || document.createElement('p'); kin.innerHTML = kin.textContent.split(' ').map(w => `<span>${w}</span>`).join(' ');
  const kw = [...kin.children];
  addEventListener('pointermove', e => { if (RM || st.id !== 'cierre') return; kw.forEach(s => { const r = s.getBoundingClientRect(), dx = r.left + r.width / 2 - e.clientX, dy = r.top + r.height / 2 - e.clientY, d = Math.hypot(dx, dy), k = Math.max(0, 1 - d / 260); s.style.transform = `translate(${dx / (d + 1) * k * 16}px,${dy / (d + 1) * k * 16 - k * 6}px)`; s.style.color = k > .25 ? 'var(--ye)' : ''; }); }, {passive:true});
  const phIn = $('#phIn'), ph = $('#ph');
  const savedPh = store.get('photo', null) || PHOTO; if (ph) ph.innerHTML = `<img alt="Camilo Rico Guzmán" src="${savedPh}">`;
  if (phIn) phIn.onchange = () => { const fl = phIn.files[0]; if (!fl) return; const rd = new FileReader(); rd.onload = () => { const im = new Image(); im.onload = () => { const c = document.createElement('canvas'), s = 360; c.width = c.height = s; const g = c.getContext('2d'), m = Math.min(im.width, im.height); g.drawImage(im, (im.width - m) / 2, (im.height - m) / 2, m, m, 0, 0, s, s); const u = c.toDataURL('image/jpeg', .86); ph.innerHTML = `<img alt="Camilo Rico Guzmán" src="${u}">`; store.set('photo', u); }; im.src = rd.result; }; rd.readAsDataURL(fl); };
  const hold = $('#hold'); let hT = 0, hRaf = 0, hP = 0;
  const hStop = () => { cancelAnimationFrame(hRaf); if (hP < 1) { hP = 0; hold.style.setProperty('--p', 0); } };
  if (hold) hold.addEventListener('pointerdown', e => { e.preventDefault(); hT = performance.now() - hP * 1600; const run = n => { hP = Math.min(1, (n - hT) / 1600); hold.style.setProperty('--p', hP); if (hP < 1) hRaf = requestAnimationFrame(run); else commit(); }; hRaf = requestAnimationFrame(run); });
  if (hold) ['pointerup', 'pointerleave', 'pointercancel'].forEach(ev => hold.addEventListener(ev, hStop));
  if (hold) hold.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); commit(); } });
  function commit(){ if (!hold) return; hold.querySelector('span').textContent = 'Listo. Abrimos la agenda de Camilo.'; $('#done').classList.remove('hide'); try { window.open(CAL, '_blank', 'noopener'); } catch (e) {} if (st.id === 'cierre') recolor('cierre'); }
  if ($('#copy')) $('#copy').onclick = () => { navigator.clipboard?.writeText('administrativo@insideconsulting.co').then(() => $('#copy').textContent = 'Copiado', () => $('#copy').textContent = 'Seleccione y copie el correo'); };
  if (!ok) document.body.classList.add('nogl');
}
