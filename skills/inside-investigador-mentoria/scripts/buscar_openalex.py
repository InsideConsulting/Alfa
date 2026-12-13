"""Busca trabajos en OpenAlex y los normaliza.

CLI: python buscar_openalex.py "consulta" [--filtros "type:dissertation,from_publication_date:2000-01-01"]
                                [--por-pagina 50] [--paginas 1] [--salida archivo.jsonl]
"""
import argparse, json, sys, time  # noqa: F401
import requests  # noqa: F401  (expuesto para pruebas)
from http_util import get_json

API = "https://api.openalex.org/works"
MAILTO = "research-client@example.org"  # genérico: nunca datos personales


def _resumen(inv):
    if not inv:
        return ""
    pos = {}
    for palabra, idxs in inv.items():
        for i in idxs:
            pos[i] = palabra
    return " ".join(pos[i] for i in sorted(pos))


def _normalizar(w):
    src = ((w.get("primary_location") or {}).get("source") or {})
    oa = w.get("open_access") or {}
    doi = (w.get("doi") or "").replace("https://doi.org/", "") or None
    return {
        "id": w.get("id"),
        "doi": doi,
        "titulo": w.get("display_name") or w.get("title") or "",
        "anio": w.get("publication_year"),
        "autores": [a["author"]["display_name"] for a in w.get("authorships", []) if a.get("author")],
        "tipo": w.get("type"),
        "revista": src.get("display_name"),
        "citas": w.get("cited_by_count", 0),
        "resumen": _resumen(w.get("abstract_inverted_index")),
        "acceso_abierto_url": oa.get("oa_url"),
    }


def buscar(consulta, filtros="", por_pagina=50, paginas=1):
    out = []
    for p in range(1, paginas + 1):
        params = {"search": consulta, "per-page": por_pagina, "page": p, "mailto": MAILTO}
        if filtros:
            params["filter"] = filtros
        data = get_json(API, params)
        res = (data or {}).get("results", [])
        out += [_normalizar(w) for w in res]
        if len(res) < por_pagina:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("consulta")
    ap.add_argument("--filtros", default="")
    ap.add_argument("--por-pagina", type=int, default=50)
    ap.add_argument("--paginas", type=int, default=1)
    ap.add_argument("--salida")
    a = ap.parse_args()
    res = buscar(a.consulta, a.filtros, a.por_pagina, a.paginas)
    f = open(a.salida, "a", encoding="utf-8") if a.salida else sys.stdout
    for r in res:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(res)} resultados", file=sys.stderr)


if __name__ == "__main__":
    main()
