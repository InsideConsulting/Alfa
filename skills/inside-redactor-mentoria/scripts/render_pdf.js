// Uso: node render_pdf.js <html_abs> <pdf_abs> <logo_data_uri>
const { chromium } = require('playwright');
(async () => {
  const [html, pdf, logo] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const pie = `<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#6b7088;padding:0 18mm;display:flex;justify-content:space-between;align-items:center">
    <img src="${logo}" style="height:12px"><span>Inside Consulting · Modelo de Mentoría</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
  await page.pdf({ path: pdf, format: 'Letter', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>', footerTemplate: pie,
    margin: { top: '18mm', bottom: '20mm', left: '18mm', right: '18mm' } });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
