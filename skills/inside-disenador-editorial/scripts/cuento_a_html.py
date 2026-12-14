"""Convierte un cuento en Markdown (formato del narrador de Inside) en bloques HTML editoriales
y, opcionalmente, los inyecta en un HTML entre marcadores.

Formato de entrada (cuento.md):
  # Título
  ## 1. Título del capítulo
  *Momento (p. ej., Mes 1, antes de empezar)*
  párrafos...                       (*cursiva*, **negrita**, diálogos con raya —)
  *Lo que pasó aquí: ...*           (puente al método; se compone aparte)
  ---
  ## Versión de 60 segundos         (opcional)

Marcadores en el HTML de destino (idempotentes):
  <!-- CUENTO_CAP_n --> ... <!-- /CUENTO_CAP_n -->     capítulo n completo
  <!-- CUENTO_CITA_n --> ... <!-- /CUENTO_CITA_n -->   frase destacada n (de cuento_citas.md)
  <!-- CUENTO_60S --> ... <!-- /CUENTO_60S -->         versión de 60 segundos

CLI:
  python cuento_a_html.py cuento.md cuento_citas.md destino.html
Uso como módulo: capitulos(md) -> list[dict]; citas(md) -> list[str]; capitulo_html(cap) -> str
"""
import html, re, sys
from pathlib import Path


def _inline(t: str) -> str:
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t


def capitulos(md: str) -> list:
    partes = re.split(r"^## ", md, flags=re.M)
    caps = []
    for p in partes[1:]:
        cab, _, cuerpo = p.partition("\n")
        m = re.match(r"(\d+)\.\s*(.+)", cab.strip())
        bloques = [b.strip() for b in re.split(r"\n\s*\n", cuerpo) if b.strip() and b.strip() != "---"]
        cap = {"num": int(m.group(1)) if m else None, "titulo": (m.group(2) if m else cab).strip(),
               "momento": "", "parrafos": [], "puente": ""}
        if m and bloques and re.fullmatch(r"\*[^*]+\*", bloques[0]):
            cap["momento"] = bloques.pop(0).strip("*")
        for b in bloques:
            b = " ".join(l.strip() for l in b.splitlines())
            if b.startswith("*Lo que pasó aquí"):
                cap["puente"] = b.strip("*").split(":", 1)[1].strip()
            else:
                cap["parrafos"].append(b)
        caps.append(cap)
    return caps


def citas(md: str) -> list:
    out = []
    for bloque in re.split(r"\n(?=\d+\.\s)", md):
        q = [l.strip()[1:].strip() for l in bloque.splitlines() if l.strip().startswith(">")]
        if q:
            out.append(" ".join(q))
    return out


def capitulo_html(cap: dict) -> str:
    ps = []
    for i, p in enumerate(cap["parrafos"]):
        clase = ' class="capitular"' if i == 0 else (' class="dialogo"' if p.startswith("—") else "")
        ps.append(f"<p{clase}>{_inline(p)}</p>")
    puente = (f'<aside class="puente"><b>Lo que pasó aquí</b>{_inline(cap["puente"])}</aside>'
              if cap["puente"] else "")
    return (f'<article class="relato"><header class="relato-cab"><p class="relato-momento">{_inline(cap["momento"])}</p>'
            f'<h2>{_inline(cap["titulo"])}</h2></header><div class="relato-texto">{"".join(ps)}</div>{puente}</article>')


def inyectar(destino: Path, cuento_md: str, citas_md: str = "") -> int:
    s = destino.read_text(encoding="utf-8")
    n = 0
    caps = capitulos(cuento_md)
    for cap in caps:
        if cap["num"]:
            s, k = re.subn(rf"<!-- CUENTO_CAP_{cap['num']} -->.*?<!-- /CUENTO_CAP_{cap['num']} -->",
                           lambda _: f"<!-- CUENTO_CAP_{cap['num']} -->{capitulo_html(cap)}<!-- /CUENTO_CAP_{cap['num']} -->", s, flags=re.S)
            n += k
    for i, c in enumerate(citas(citas_md) if citas_md else [], 1):
        s, k = re.subn(rf"<!-- CUENTO_CITA_{i} -->.*?<!-- /CUENTO_CITA_{i} -->",
                       lambda _: f"<!-- CUENTO_CITA_{i} -->{_inline(c)}<!-- /CUENTO_CITA_{i} -->", s, flags=re.S)
        n += k
    sesenta = next((c for c in caps if not c["num"] and "60" in c["titulo"]), None)
    if sesenta:
        cuerpo = "".join(f"<p>{_inline(p)}</p>" for p in sesenta["parrafos"])
        s, k = re.subn(r"<!-- CUENTO_60S -->.*?<!-- /CUENTO_60S -->",
                       lambda _: f"<!-- CUENTO_60S -->{cuerpo}<!-- /CUENTO_60S -->", s, flags=re.S)
        n += k
    destino.write_text(s, encoding="utf-8")
    return n


if __name__ == "__main__":
    cuento, citas_p, destino = sys.argv[1:4]
    n = inyectar(Path(destino), Path(cuento).read_text(encoding="utf-8"),
                 Path(citas_p).read_text(encoding="utf-8") if Path(citas_p).exists() else "")
    print(f"{n} bloques del cuento integrados en {destino}")
