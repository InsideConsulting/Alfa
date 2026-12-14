"""Junta incluidas_*.jsonl ya verificadas en la matriz de evidencia (Excel).

Deduplica por DOI (sin mayúsculas) o por título normalizado + año. Une las preguntas.
Solo entran filas con verificado=True; las demás se devuelven como excluidas.
CLI: python consolidar_matriz.py [--prefijo=C] salida.xlsx verificadas_A.jsonl verificadas_B.jsonl ...
"""
import json, re, sys, unicodedata
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

COLS = ["id", "referencia_apa7", "doi_url", "tipo", "anio", "pais_region", "muestra", "diseno",
        "nivel_evidencia", "hallazgo_clave", "tamano_efecto", "pregunta", "lectura", "verificado", "uso_en_modelo"]


def _clave(r):
    if r.get("doi"):
        return "doi:" + r["doi"].lower().replace("https://doi.org/", "")
    t = unicodedata.normalize("NFKD", r.get("titulo", "")).encode("ascii", "ignore").decode().lower()
    return "t:" + re.sub(r"[^a-z0-9]", "", t) + str(r.get("anio"))


def _apa(r):
    aut = r.get("autores") or []
    a = ", ".join(aut[:6]) + (", et al." if len(aut) > 6 else "")
    rev = f" {r['revista']}." if r.get("revista") else ""
    return f"{a} ({r.get('anio', 's. f.')}). {r.get('titulo', '').rstrip('.')}.{rev}".strip()


def consolidar(entradas, salida, prefijo="M"):
    vistos, excluidas = {}, []
    for e in entradas:
        for line in Path(e).read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if not r.get("verificado"):
                excluidas.append(r); continue
            k = _clave(r)
            if k in vistos:
                p = set(str(vistos[k].get("pregunta", "")).replace(" ", "").split(",")) | {str(r.get("pregunta", ""))}
                vistos[k]["pregunta"] = ", ".join(sorted(x for x in p if x))
                for c in ("hallazgo_clave", "tamano_efecto", "muestra", "diseno", "pais_region"):
                    if not vistos[k].get(c) and r.get(c):
                        vistos[k][c] = r[c]
            else:
                vistos[k] = dict(r, pregunta=str(r.get("pregunta", "")))
    filas = sorted(vistos.values(), key=lambda r: (int(r.get("nivel_evidencia") or 9), -(r.get("anio") or 0)))
    wb = Workbook(); ws = wb.active; ws.title = "Matriz"; ws.append(COLS)
    for i, r in enumerate(filas, 1):
        doi = r.get("doi_confirmado") or r.get("doi")
        ws.append([f"{prefijo}{i:03d}", r.get("referencia_apa7") or _apa(r), f"https://doi.org/{doi}" if doi else r.get("url", ""),
                   r.get("tipo", ""), r.get("anio"), r.get("pais_region", ""), r.get("muestra", ""), r.get("diseno", ""),
                   r.get("nivel_evidencia"), r.get("hallazgo_clave", ""), r.get("tamano_efecto", ""), r["pregunta"],
                   r.get("lectura", ""), "sí", r.get("uso_en_modelo", "")])
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1A2E6E")
    anchos = {"B": 60, "C": 32, "J": 60, "K": 28}
    for col, w in anchos.items():
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "B2"
    ws2 = wb.create_sheet("Excluidas (no verificadas)"); ws2.append(["titulo", "anio", "doi", "motivo"])
    for r in excluidas:
        ws2.append([r.get("titulo"), r.get("anio"), r.get("doi"), "no verificada contra OpenAlex/Crossref/DOI"])
    wb.save(salida)
    return len(filas), excluidas


if __name__ == "__main__":
    args = sys.argv[1:]
    prefijo = "M"
    if args and args[0].startswith("--prefijo="):
        prefijo = args.pop(0).split("=", 1)[1]
    n, ex = consolidar(args[1:], args[0], prefijo)
    print(f"{n} filas en la matriz, {len(ex)} excluidas por no verificarse")
