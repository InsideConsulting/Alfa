"""HTML editorial de Inside -> PDF carta (8.5x11) con páginas a sangre y folios.

Diferencias con inside-redactor-mentoria/scripts/html_a_pdf.py (del que deriva):
- No solo la portada: toda página marcada como .portada-editorial, .portada, .apertura,
  .contraportada o .sangre sale a sangre completa, sin márgenes y SIN pie.
- Las páginas de flujo llevan pie editorial (logo, texto del pie y folio par/impar) que se
  estampa después, con la numeración real del documento completo.
- Marcadores en el HTML: {{LOGO}} (logo naranja, para fondos claros) y {{LOGO_BLANCO}}
  (logo blanco, para fondos oscuros). Ningún PDF sale sin logo.

CLI:
  python html_a_pdf_editorial.py entrada.html salida.pdf [--pie "texto"] [--logo X.png] [--logo-blanco Y.png]
"""
import argparse, base64, html as _html, json, mimetypes, os, shutil, subprocess, tempfile
from pathlib import Path
from pypdf import PdfReader, PdfWriter

AQUI = Path(__file__).resolve().parent
SKILL = AQUI.parent
PLANTILLA = SKILL / "plantilla"
RAIZ = SKILL.parents[1]  # raíz del repositorio (skills/<skill>/scripts)
FUENTES = [PLANTILLA / "fuentes", RAIZ / "skills/inside-redactor-mentoria/plantilla/fuentes"]
LOGO = RAIZ / "investigacion/marca/inside_logo_DS_naranja_recortado.png"
LOGO_BLANCO = RAIZ / "investigacion/marca/inside_logo_DS_blanco_transparente.png"
MARGENES = {"top": "0.7in", "bottom": "0.85in", "left": "0.75in", "right": "0.75in"}


def _node(args, cwd):
    node_path = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    r = subprocess.run(["node", str(AQUI / "render_editorial.js"), *args], capture_output=True, text=True,
                       cwd=cwd, env={**os.environ, "NODE_PATH": node_path})
    if r.returncode != 0:
        raise RuntimeError(f"Fallo al generar el PDF: {r.stderr[-1200:]}")
    return r.stdout


def _data_uri(p: Path) -> str:
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def _html_pies(folios, pie, logo_uri):
    """Una hoja carta transparente por página de flujo: pie con logo, texto y folio (recto/verso)."""
    hojas = []
    for n in folios:
        par = n % 2 == 0
        folio = f'<span class="f">{n:02d}</span>'
        marca = f'<img src="{logo_uri}"><span class="t">{_html.escape(pie)}</span>'
        izq, der = (folio, marca) if par else (marca, folio)
        hojas.append(f'<div class="h"><div class="p {"par" if par else "impar"}">{izq}<i></i>{der}</div></div>')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inter;font-weight:500;src:url("fuentes/Inter-Medium.ttf")}}
@font-face{{font-family:Poppins;font-weight:700;src:url("fuentes/Poppins-Bold.ttf")}}
@page{{size:Letter;margin:0}} html,body{{margin:0;background:transparent}}
.h{{width:8.5in;height:11in;position:relative;break-after:page;overflow:hidden}}
.h:last-child{{break-after:auto}}
.p{{position:absolute;left:.75in;right:.75in;bottom:.4in;display:flex;align-items:center;gap:10px;
   font-family:Inter;font-weight:500;font-size:7pt;letter-spacing:.08em;text-transform:uppercase;color:#5d6278}}
.p i{{flex:1;height:.5pt;background:#cfd2dc}}
.p img{{height:11px}} .p .t{{margin-left:8px}}
.p .f{{font-family:Poppins;font-weight:700;font-size:9pt;letter-spacing:0;color:#101A3F}}
</style></head><body>{''.join(hojas)}</body></html>"""


def html_a_pdf_editorial(html, pdf, pie="Hackeamos la cultura desde adentro",
                         logo=LOGO, logo_blanco=LOGO_BLANCO, margenes=None) -> dict:
    """Devuelve {'paginas': n, 'sangre': [números de página a sangre, base 1]}."""
    html, pdf, logo, logo_blanco = (Path(x).resolve() for x in (html, pdf, logo, logo_blanco))
    for l in (logo, logo_blanco):
        if not l.is_file():
            raise FileNotFoundError(f"Falta el logo de Inside: {l}. Ningún entregable sale sin logo.")
    fuentes = next((f for f in FUENTES if f.is_dir()), None)
    if fuentes is None:
        raise FileNotFoundError("No encuentro las fuentes Poppins/Inter (plantilla/fuentes).")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        shutil.copytree(PLANTILLA, tmp, dirs_exist_ok=True)
        shutil.copytree(fuentes, tmp / "fuentes", dirs_exist_ok=True)
        for extra in html.parent.iterdir():  # imágenes y recursos junto al HTML
            if extra.is_file() and extra != html:
                shutil.copy(extra, tmp / extra.name)
        shutil.copy(logo, tmp / ("logo" + logo.suffix))
        shutil.copy(logo_blanco, tmp / ("logo_blanco" + logo_blanco.suffix))
        cuerpo = (html.read_text(encoding="utf-8")
                  .replace("{{LOGO_BLANCO}}", "logo_blanco" + logo_blanco.suffix)
                  .replace("{{LOGO}}", "logo" + logo.suffix))
        if "editorial_inside.css" not in cuerpo:
            cuerpo = cuerpo.replace("<head>", '<head><link rel="stylesheet" href="editorial_inside.css">', 1)
        destino = tmp / "doc.html"
        destino.write_text(cuerpo, encoding="utf-8")
        segs = tmp / "segs"
        segs.mkdir()
        partes = json.loads(_node(["segmentos", str(destino), str(segs), json.dumps(margenes or MARGENES)], tmp))

        paginas, sangre = [], []  # paginas: (page, es_sangre)
        for parte in partes:
            for pg in PdfReader(parte["archivo"]).pages:
                paginas.append((pg, parte["sangre"]))
        folios = [i + 1 for i, (_, s) in enumerate(paginas) if not s]
        sangre = [i + 1 for i, (_, s) in enumerate(paginas) if s]
        if folios:
            pies_html = tmp / "pies.html"
            pies_html.write_text(_html_pies(folios, pie, _data_uri(logo)), encoding="utf-8")
            _node(["plano", str(pies_html), str(tmp / "pies.pdf")], tmp)
            capas = iter(PdfReader(str(tmp / "pies.pdf")).pages)
            for pg, s in paginas:
                if not s:
                    pg.merge_page(next(capas))
        w = PdfWriter()
        for pg, _ in paginas:
            w.add_page(pg)
        pdf.parent.mkdir(parents=True, exist_ok=True)
        with open(pdf, "wb") as f:
            w.write(f)
    return {"paginas": len(paginas), "sangre": sangre}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--pie", default="Hackeamos la cultura desde adentro")
    ap.add_argument("--logo", default=str(LOGO)); ap.add_argument("--logo-blanco", default=str(LOGO_BLANCO))
    a = ap.parse_args()
    r = html_a_pdf_editorial(a.entrada, a.salida, a.pie, a.logo, a.logo_blanco)
    print(f"{r['paginas']} páginas · a sangre: {r['sangre']}")
