// Control de calidad de una pieza frontera de Inside.
// Uso: node qa_frontera.js <ruta-o-url-del-html> <carpeta-salida> [espera-ms]
// Toma una captura de cada <section> en 1440x900 y 390x844, espera a que las
// partículas se asienten, y reporta errores de consola, desborde horizontal
// por sección y secciones más altas que la pantalla.
// En la nube usa el Chromium preinstalado; WebGL va por SwiftShader (lento:
// la espera por defecto es 9 s por sección).
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [src, out = 'qa', wait = '9000'] = process.argv.slice(2);
  if (!src) { console.log('Uso: node qa_frontera.js <html> <salida> [espera-ms]'); process.exit(1); }
  const url = /^https?:/.test(src) ? src : 'file://' + path.resolve(src);
  fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  const report = [];
  for (const [w, h, tag] of [[1440, 900, 'd'], [390, 844, 'm']]) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    const errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    p.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
    await p.goto(url); await p.waitForTimeout(4000);
    const ids = await p.evaluate(() => [...document.querySelectorAll('main section, body > section')].map((s, i) => s.id || 'sec' + i));
    for (const id of ids) {
      await p.evaluate(i => (document.getElementById(i) || document.querySelectorAll('section')[+i.slice(3)]).scrollIntoView({behavior: 'auto'}), id);
      await p.waitForTimeout(+wait);
      await p.screenshot({path: `${out}/${tag}-${id}.png`});
      const r = await p.evaluate(i => { const s = document.getElementById(i); if (!s) return {}; const over = [...s.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).length; return {over, alto: Math.round(s.getBoundingClientRect().height / innerHeight * 100)}; }, id);
      report.push(`${tag} ${id}: elementos fuera de pantalla=${r.over ?? '?'} · alto=${r.alto ?? '?'} % de la pantalla`);
    }
    const ov = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    report.push(`${tag} desborde horizontal de la página: ${ov}px · errores: ${errs.length ? errs.join(' | ') : 'ninguno'}`);
    await p.close();
  }
  // movimiento reducido: la pieza debe mostrar el estado final sin animar
  const p = await b.newPage({viewport: {width: 1440, height: 900}, reducedMotion: 'reduce'});
  const e2 = []; p.on('pageerror', e => e2.push(e.message));
  await p.goto(url); await p.waitForTimeout(3000); await p.screenshot({path: `${out}/rm-inicio.png`});
  report.push(`movimiento reducido: ${e2.length ? e2.join(' | ') : 'sin errores'}`);
  await b.close();
  fs.writeFileSync(`${out}/reporte.txt`, report.join('\n'));
  console.log(report.join('\n'));
})();
