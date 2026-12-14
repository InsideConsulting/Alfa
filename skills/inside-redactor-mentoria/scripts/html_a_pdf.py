"""Convierte un HTML a PDF carta con la marca Inside (fuentes incrustadas, pie con logo).

El HTML se copia junto a la plantilla para que resuelva `marca_inside.css` y `fuentes/`.
En el HTML, el logo se referencia como `{{LOGO}}` (se reemplaza por la ruta real).
CLI: python html_a_pdf.py entrada.html salida.pdf logo.png ["texto del pie"]
"""
import base64, mimetypes, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from pypdf import PdfReader, PdfWriter

AQUI = Path(__file__).resolve().parent
PLANTILLA = AQUI.parent / "plantilla"
NODE_PATH = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()


def html_a_pdf(html: Path, pdf: Path, logo: Path, pie: str = "Inside Consulting") -> int:
    """La portada (.portada) sale a sangre y sin pie; el cuerpo lleva pie con logo, `pie` y numeración."""
    html, pdf, logo = Path(html).resolve(), Path(pdf).resolve(), Path(logo).resolve()
    if not logo.is_file():
        raise FileNotFoundError(f"Falta el logo de Inside: {logo}. Ningún entregable sale sin logo.")
    mime = mimetypes.guess_type(logo.name)[0] or "image/png"
    data_uri = f"data:{mime};base64," + base64.b64encode(logo.read_bytes()).decode()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        shutil.copytree(PLANTILLA, tmp, dirs_exist_ok=True)
        for extra in html.parent.iterdir():  # imágenes y recursos junto al HTML
            if extra.is_file() and extra != html:
                shutil.copy(extra, tmp / extra.name)
        shutil.copy(logo, tmp / ("logo" + logo.suffix))
        cuerpo = html.read_text(encoding="utf-8").replace("{{LOGO}}", "logo" + logo.suffix)
        if "marca_inside.css" not in cuerpo:
            cuerpo = cuerpo.replace("<head>", '<head><link rel="stylesheet" href="marca_inside.css">', 1)
        destino = tmp / "doc.html"
        destino.write_text(cuerpo, encoding="utf-8")
        pdf.parent.mkdir(parents=True, exist_ok=True)
        cuerpo_pdf, portada_pdf = tmp / "cuerpo.pdf", tmp / "portada.pdf"
        r = subprocess.run(["node", str(AQUI / "render_pdf.js"), str(destino), str(cuerpo_pdf), data_uri, pie, str(portada_pdf)],
                           capture_output=True, text=True, env={**os.environ, "NODE_PATH": NODE_PATH})
        if r.returncode != 0:
            raise RuntimeError(f"Fallo al generar el PDF: {r.stderr[-800:]}")
        w = PdfWriter()
        for parte in (portada_pdf, cuerpo_pdf):
            if parte.exists():
                for pg in PdfReader(str(parte)).pages:
                    w.add_page(pg)
        with open(pdf, "wb") as f:
            w.write(f)
    return len(PdfReader(str(pdf)).pages)


if __name__ == "__main__":
    pie = sys.argv[4] if len(sys.argv) > 4 else "Inside Consulting"
    print(html_a_pdf(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), pie), "páginas")
