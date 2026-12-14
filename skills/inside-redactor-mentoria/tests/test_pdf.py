import sys, pathlib, pytest
from pypdf import PdfReader
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from html_a_pdf import html_a_pdf

AQUI = pathlib.Path(__file__).resolve().parent


def _logo(tmp):
    p = tmp / "logo.svg"
    p.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="60"><rect width="200" height="60" fill="#F27405"/></svg>')
    return p


def _html(tmp):
    h = tmp / "doc.html"
    h.write_text('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>'
                 '<h1>Mentoría para el año</h1><p>La señal de avance es clara: acción.</p></body></html>',
                 encoding="utf-8")
    return h


def test_genera_pdf_con_tildes(tmp_path):
    pdf = tmp_path / "out.pdf"
    n = html_a_pdf(_html(tmp_path), pdf, _logo(tmp_path))
    assert n >= 1 and pdf.exists()
    texto = "".join(p.extract_text() for p in PdfReader(str(pdf)).pages)
    assert "Mentoría" in texto and "señal" in texto


def test_fuentes_incrustadas(tmp_path):
    pdf = tmp_path / "out.pdf"
    html_a_pdf(_html(tmp_path), pdf, _logo(tmp_path))
    fuentes = set()
    for p in PdfReader(str(pdf)).pages:
        for f in (p["/Resources"].get("/Font") or {}).values():
            fuentes.add(str(f.get_object().get("/BaseFont", "")))
    assert any("Poppins" in f for f in fuentes) and any("Inter" in f for f in fuentes)


def test_sin_logo_falla(tmp_path):
    with pytest.raises(FileNotFoundError):
        html_a_pdf(_html(tmp_path), tmp_path / "x.pdf", tmp_path / "no_existe.png")


def _html_con_portada(tmp):
    h = tmp / "p.html"
    h.write_text('<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>'
                 '<section class="portada"><img src="{{LOGO}}" class="logo"><h1>Título</h1></section>'
                 '<h2>Cuerpo</h2><p>Texto del cuerpo.</p></body></html>', encoding="utf-8")
    return h


def test_portada_a_sangre_y_sin_pie(tmp_path):
    from PIL import Image
    import subprocess
    pdf = tmp_path / "p.pdf"
    n = html_a_pdf(_html_con_portada(tmp_path), pdf, _logo(tmp_path), pie="Mentoría Desde Adentro")
    assert n == 2
    paginas = PdfReader(str(pdf)).pages
    assert "Mentoría Desde Adentro" not in paginas[0].extract_text()
    assert "Mentoría Desde Adentro" in paginas[1].extract_text()
    subprocess.run(["pdftoppm", "-r", "20", "-png", "-f", "1", "-l", "1", str(pdf), str(tmp_path / "c")], check=True)
    img = Image.open(next(tmp_path.glob("c*.png"))).convert("RGB")
    w, h = img.size
    for x, y in [(1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2)]:
        r, g, b = img.getpixel((x, y))
        assert r < 60 and b > 40, f"esquina ({x},{y}) no es navy: {(r, g, b)}"
