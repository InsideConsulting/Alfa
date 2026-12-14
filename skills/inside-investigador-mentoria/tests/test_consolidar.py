import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from consolidar_matriz import consolidar
from openpyxl import load_workbook


def test_consolida_deduplica_y_excluye_no_verificadas(tmp_path):
    a = [{"titulo": "Mentoring A", "anio": 2004, "autores": ["Allen, T."], "doi": "10.1/x", "verificado": True, "pregunta": "3", "nivel_evidencia": 1},
         {"titulo": "Fake", "anio": 2019, "autores": ["N"], "doi": None, "verificado": False, "pregunta": "3", "nivel_evidencia": 4}]
    b = [{"titulo": "Mentoring A", "anio": 2004, "autores": ["Allen, T."], "doi": "10.1/X", "verificado": True, "pregunta": "2", "nivel_evidencia": 1}]
    fa, fb = tmp_path / "a.jsonl", tmp_path / "b.jsonl"
    fa.write_text("\n".join(json.dumps(x) for x in a)); fb.write_text("\n".join(json.dumps(x) for x in b))
    out = tmp_path / "m.xlsx"
    filas, excluidas = consolidar([fa, fb], out)
    assert filas == 1 and len(excluidas) == 1
    ws = load_workbook(out)["Matriz"]
    enc = [c.value for c in ws[1]]
    assert enc[:3] == ["id", "referencia_apa7", "doi_url"]
    fila = {enc[i]: c.value for i, c in enumerate(ws[2])}
    assert fila["pregunta"] == "2, 3" and fila["verificado"] == "sí" and fila["id"] == "M001"


def test_prefijo_de_ids(tmp_path):
    f = tmp_path / "a.jsonl"
    f.write_text(json.dumps({"titulo": "Coaching X", "anio": 2020, "autores": ["A"], "doi": "10.1/c", "verificado": True, "pregunta": "1", "nivel_evidencia": 1}))
    consolidar([f], tmp_path / "m.xlsx", prefijo="C")
    ws = load_workbook(tmp_path / "m.xlsx")["Matriz"]
    assert ws.cell(row=2, column=1).value == "C001"
