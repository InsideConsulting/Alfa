import sys, pathlib, pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from buscar_openalex import buscar
import buscar_openalex
from verificar_referencias import verificar


def test_buscar_devuelve_campos():
    r = buscar("mentoring meta-analysis", por_pagina=5)
    assert len(r) == 5
    assert {"id", "doi", "titulo", "anio", "autores", "tipo", "revista", "citas", "resumen", "acceso_abierto_url"} <= r[0].keys()


def test_buscar_tesis():
    r = buscar("mentoring", filtros="type:dissertation", por_pagina=3)
    assert len(r) == 3 and all(x["tipo"] == "dissertation" for x in r)


def test_buscar_tildes():
    r = buscar("mentoría organizacional", por_pagina=3)
    assert isinstance(r, list)


def test_verificar_referencia_real():
    v = verificar({"titulo": "Career benefits associated with mentoring for proteges: a meta-analysis",
                   "anio": 2004, "autores": ["Allen"]})
    assert v["verificado"] is True and v["doi_confirmado"]


def test_verificar_rechaza_inventada():
    v = verificar({"titulo": "Quantum mentoring in Martian enterprises", "anio": 2019,
                   "autores": ["Nadie"], "doi": "10.9999/falso.123"})
    assert v["verificado"] is False


def test_verificar_rechaza_doi_de_otro_articulo():
    # DOI real (Allen et al. 2004) pegado a un título que no es el suyo
    v = verificar({"titulo": "Psychological safety and learning behavior in work teams", "anio": 1999,
                   "autores": ["Edmondson"], "doi": "10.1037/0021-9010.89.1.127"})
    assert v["verificado"] is False


def test_reintento_429_falla_con_error(monkeypatch):
    class R:
        status_code = 429
        def json(self): return {}
    monkeypatch.setattr(buscar_openalex.requests, "get", lambda *a, **k: R())
    monkeypatch.setattr(buscar_openalex.time, "sleep", lambda s: None)
    with pytest.raises(RuntimeError):
        buscar("mentoring", por_pagina=1)
