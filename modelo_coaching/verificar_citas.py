#!/usr/bin/env python3
"""Verifica que cada cita (Autor, año) de un documento esté en la matriz de coaching.

Uso: python3 modelo_coaching/verificar_citas.py modelo_coaching/modelo_coaching_inside.md [...]

Reconoce citas del tipo "Apellido, 2020", "Apellido et al., 2020" y "Apellido y Apellido, 2020"
dentro de paréntesis o tras punto y coma. Si la cita va seguida de un id (C###), comprueba además
que el id corresponda a ese autor y año. Sale con código 1 si hay faltantes o ids incoherentes.
"""
import re
import sys
import unicodedata
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parent.parent
MATRIZ = RAIZ / "investigacion_coaching" / "matriz_evidencia_coaching.xlsx"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower().replace("ß", "ss").strip()


def cargar_matriz():
    ws = openpyxl.load_workbook(MATRIZ, read_only=True)["Matriz"]
    filas = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r[0]:
            continue
        autores = r[1].split(" (")[0]
        filas[r[0]] = (norm(autores), int(r[4]))
    return filas


# Segmento de autor: empieza tras "(" o ";" y termina en ", AAAA"
PATRON = re.compile(
    r"(?:(?<=\()|(?<=;\s))"
    r"((?:de |van |von |le |la |del |da |e )?[A-ZÁÉÍÓÚÑÖÜ][\w'’\-áéíóúñöüßà]+"
    r"(?: (?:e |de |van )?[A-ZÁÉÍÓÚÑÖÜ][\w'’\-áéíóúñöüßà]+)*"
    r"(?: et al\.| y (?:de |van |von )?[A-ZÁÉÍÓÚÑÖÜ][\w'’\-áéíóúñöüßà]+(?: [A-ZÁÉÍÓÚÑÖÜ][\w'’\-áéíóúñöüßà]+)*)?)"
    r", ((?:19|20)\d\d)"
    r"(?:[^)\n]{0,12}?\b(C\d{3})\b)?"
)


def apellidos(segmento: str):
    seg = segmento.replace(" et al.", "")
    return [p.strip() for p in seg.split(" y ")]


def coincide(segmento, anio, autores_norm, anio_fila):
    if anio != anio_fila:
        return False
    return all(norm(a) in autores_norm for a in apellidos(segmento))


def main(rutas):
    filas = cargar_matriz()
    total, malos = 0, []
    for ruta in rutas:
        texto = Path(ruta).read_text(encoding="utf-8")
        for m in PATRON.finditer(texto):
            seg, anio, cid = m.group(1), int(m.group(2)), m.group(3)
            total += 1
            hits = [i for i, (a, y) in filas.items() if coincide(seg, anio, a, y)]
            if not hits:
                malos.append((ruta, f"{seg}, {anio}", "no está en la matriz"))
            elif cid and cid not in hits:
                malos.append((ruta, f"{seg}, {anio} → {cid}", f"id no corresponde (válidos: {', '.join(hits)})"))
    print(f"Citas (Autor, año) revisadas: {total}")
    if malos:
        print(f"Problemas: {len(malos)}")
        for r, c, p in malos:
            print(f"  {r}: {c} — {p}")
        sys.exit(1)
    print("Todas las citas están en la matriz de coaching y sus ids coinciden.")


if __name__ == "__main__":
    main(sys.argv[1:])
