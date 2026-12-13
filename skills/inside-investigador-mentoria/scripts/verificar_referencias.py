"""Verifica que una referencia exista y que su DOI corresponda a su título.

Regla: verificado=True solo si el título coincide (similitud >= 0.9) y el año está a +-1,
ya sea por el DOI (OpenAlex, luego Crossref) o, sin DOI, por búsqueda de título en OpenAlex.
CLI: python verificar_referencias.py entrada.jsonl salida.jsonl
"""
import json, re, sys, unicodedata
from difflib import SequenceMatcher
from http_util import get_json

OA = "https://api.openalex.org/works"
CR = "https://api.crossref.org/works/"


def _norm(t):
    t = unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", " ", re.sub(r"\s+", " ", t)).strip()


def _sim(a, b):
    return SequenceMatcher(None, _norm(a), _norm(b)).ratio()


def _coincide(ref, titulo, anio):
    ok_t = _sim(ref.get("titulo"), titulo) >= 0.9
    ok_a = ref.get("anio") is None or anio is None or abs(int(ref["anio"]) - int(anio)) <= 1
    return ok_t and ok_a


def _por_doi(doi):
    try:
        w = get_json(f"{OA}/https://doi.org/{doi}")
        if w:
            return w.get("display_name"), w.get("publication_year"), "openalex-doi"
    except RuntimeError:
        pass
    try:
        c = get_json(CR + doi)
        if c:
            m = c["message"]
            anio = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
            return (m.get("title") or [""])[0], anio, "crossref-doi"
    except RuntimeError:
        pass
    return None, None, None


def verificar(ref):
    out = dict(ref, verificado=False, fuente_verificacion="", doi_confirmado=None)
    doi = (ref.get("doi") or "").replace("https://doi.org/", "").strip()
    if doi:
        titulo, anio, fuente = _por_doi(doi)
        if titulo and _coincide(ref, titulo, anio):
            out.update(verificado=True, fuente_verificacion=fuente, doi_confirmado=doi)
        return out  # un DOI que no corresponde no se "rescata" buscando por título
    data = get_json(OA, {"search": ref.get("titulo", ""), "per-page": 5,
                         "mailto": "research-client@example.org"}) or {}
    for w in data.get("results", []):
        if _coincide(ref, w.get("display_name"), w.get("publication_year")):
            d = (w.get("doi") or "").replace("https://doi.org/", "") or None
            out.update(verificado=True, fuente_verificacion="openalex-titulo", doi_confirmado=d)
            break
    return out


def main():
    ent, sal = sys.argv[1], sys.argv[2]
    n = ok = 0
    with open(ent, encoding="utf-8") as f, open(sal, "w", encoding="utf-8") as g:
        for line in f:
            if line.strip():
                v = verificar(json.loads(line)); n += 1; ok += v["verificado"]
                g.write(json.dumps(v, ensure_ascii=False) + "\n")
    print(f"{ok}/{n} verificadas", file=sys.stderr)


if __name__ == "__main__":
    main()
