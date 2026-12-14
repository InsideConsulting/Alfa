// Uso: node render_pdf.js <html_abs> <pdf_cuerpo_abs> <logo_data_uri> <texto_pie> [pdf_portada_abs]
// Si se da pdf_portada y el documento tiene .portada, la portada se imprime aparte: a sangre, sin pie.
const { chromium } = require('playwright');
(async () => {
  const [html, pdfCuerpo, logo, textoPie, pdfPortada] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const hayPortada = await page.evaluate(() => !!document.querySelector('.portada'));
  if (pdfPortada && hayPortada) {
    await page.addStyleTag({ content: `@page{size:Letter;margin:0} body>*:not(.portada){display:none!important}
      .portada{margin:0!important;width:8.5in!important;height:11in!important;break-after:auto!important}` });
    await page.pdf({ path: pdfPortada, format: 'Letter', printBackground: true, pageRanges: '1',
      margin: { top: '0', bottom: '0', left: '0', right: '0' } });
    await page.reload({ waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(() => document.querySelectorAll('.portada').forEach(e => e.remove()));
  }
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const pie = `<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#6b7088;padding:0 18mm;display:flex;justify-content:space-between;align-items:center">
    <img src="${logo}" style="height:12px"><span>${esc(textoPie)}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
  await page.pdf({ path: pdfCuerpo, format: 'Letter', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>', footerTemplate: pie,
    margin: { top: '18mm', bottom: '20mm', left: '18mm', right: '18mm' } });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
