"""Render v3: usa html_a_pdf_editorial y añade al pie de cada página de flujo una pestaña de parte
en el margen exterior (índice de pulgar: parte 1 a 4, a la altura y en el color de su parte).

Uso: python3 render_v3.py entrada.html salida.pdf --pie "texto" --partes '{"5": "1", ...}'
"""
import argparse, html as _html, json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "skills/inside-disenador-editorial/scripts"))
import html_a_pdf_editorial as E  # noqa: E402

COLOR = {"1": ("#1A2E6E", "#fff"), "2": ("#F27405", "#101A3F"), "3": ("#0F8E7C", "#fff"), "4": ("#C4580A", "#fff")}
PARTES = {}


def _html_pies(folios, pie, logo_uri):
    base = E._html_pies_original(folios, pie, logo_uri)
    hojas = base.split('<div class="h">')
    out = [hojas[0]]
    for n, h in zip(folios, hojas[1:]):
        parte = PARTES.get(str(n))
        tab = ""
        if parte in COLOR:
            fondo, tinta = COLOR[parte]
            lado = "izq" if n % 2 == 0 else "der"
            top = 1.05 + (int(parte) - 1) * 1.2
            # SVG: el fondo se imprime aunque la capa de pies no imprima fondos CSS
            x = 0 if lado == "izq" else 0  # la pestaña nace del borde
            forma = ('<path d="M0 0 H21 a4 4 0 0 1 4 4 V97 a4 4 0 0 1 -4 4 H0 Z"' if lado == "izq"
                     else '<path d="M25 0 H4 a4 4 0 0 0 -4 4 V97 a4 4 0 0 0 4 4 H25 Z"')
            tab = (f'<svg class="tab {lado}" style="top:{top}in" viewBox="0 0 25 101" width="25" height="101">'
                   f'{forma} fill="{fondo}"/>'
                   f'<text x="12.5" y="20" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="14" fill="{tinta}">{parte}</text>'
                   f'<text transform="translate(16 90) rotate(-90)" font-family="Inter" font-weight="500" font-size="7" letter-spacing="1.4" fill="{tinta}" fill-opacity=".85">PARTE</text>'
                   f'</svg>')
        out.append(h.replace('<div class="p ', tab + '<div class="p ', 1))
    css = '.tab{position:absolute;display:block}.tab.der{right:0}.tab.izq{left:0}' 
    return '<div class="h">'.join(out).replace("</style>", css + "</style>", 1)


E._html_pies_original = E._html_pies
E._html_pies = _html_pies

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--pie", default="Hackeamos la cultura desde adentro")
    ap.add_argument("--partes", default="{}")
    a = ap.parse_args()
    PARTES.update(json.loads(a.partes))
    r = E.html_a_pdf_editorial(a.entrada, a.salida, a.pie)
    print(f"{r['paginas']} páginas · a sangre: {r['sangre']}")
