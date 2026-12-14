// Motor de impresión editorial de Inside (derivado de inside-redactor-mentoria/scripts/render_pdf.js).
// Uso:
//   node render_editorial.js segmentos <html_abs> <dir_salida_abs> <margenes_json>
//     Parte el documento por sus hijos directos de <body>: cada página a sangre
//     (.portada-editorial, .portada, .apertura, .contraportada, .sangre) sale sola, a 8.5x11 sin márgenes;
//     los hijos consecutivos de flujo salen juntos, con márgenes. Imprime en stdout un JSON
//     [{archivo, sangre}] en el orden del documento.
//   node render_editorial.js plano <html_abs> <pdf_abs>
//     Imprime un HTML sin márgenes ni fondo (se usa para las capas de pie/folio).
const { chromium } = require('playwright');
const SANGRE = '.portada-editorial,.portada,.apertura,.contraportada,.sangre';

async function abrir(browser, html) {
  const page = await browser.newPage();
  await page.goto('file://' + html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  return page;
}

(async () => {
  const [modo, html, salida, margenesJson] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await abrir(browser, html);
  if (modo === 'plano') {
    await page.pdf({ path: salida, format: 'Letter', printBackground: false, preferCSSPageSize: false,
      margin: { top: '0', bottom: '0', left: '0', right: '0' } });
    await browser.close();
    return;
  }
  const m = JSON.parse(margenesJson || '{}');
  const grupos = await page.evaluate((SANGRE) => {
    const hijos = [...document.body.children].filter(e => !['SCRIPT', 'STYLE', 'LINK', 'TEMPLATE'].includes(e.tagName));
    const g = [];
    hijos.forEach((e, i) => {
      e.setAttribute('data-seg', i);
      const s = e.matches(SANGRE);
      if (s || !g.length || g[g.length - 1].sangre) g.push({ sangre: s, idx: [i] });
      else g[g.length - 1].idx.push(i);
    });
    const st = document.createElement('style'); st.id = '__seg'; document.head.appendChild(st);
    return g;
  }, SANGRE);
  const out = [];
  for (let k = 0; k < grupos.length; k++) {
    const g = grupos[k];
    const visibles = g.idx.map(i => `[data-seg="${i}"]`).join(',');
    await page.evaluate(([visibles, sangre]) => {
      document.getElementById('__seg').textContent =
        `body>[data-seg]:not(${visibles}){display:none!important}` +
        (sangre ? `@page{size:Letter;margin:0} html,body{margin:0;padding:0}
                   body>:is(${visibles}){margin:0!important;break-before:auto!important;break-after:auto!important}`
                : `@page{size:Letter}`);
    }, [visibles, g.sangre]);
    const archivo = salida + `/seg_${String(k).padStart(3, '0')}.pdf`;
    const opciones = { path: archivo, format: 'Letter', printBackground: true, preferCSSPageSize: false };
    if (g.sangre) Object.assign(opciones, { pageRanges: '1', margin: { top: '0', bottom: '0', left: '0', right: '0' } });
    else opciones.margin = { top: m.top || '0.7in', bottom: m.bottom || '0.85in', left: m.left || '0.75in', right: m.right || '0.75in' };
    await page.pdf(opciones);
    out.push({ archivo, sangre: g.sangre });
  }
  console.log(JSON.stringify(out));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
