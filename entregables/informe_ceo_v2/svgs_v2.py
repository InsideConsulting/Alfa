# Infografías SVG nativas · Informe CEO v2 (deriva de informe_ceo_10p/svgs_informe.py)
NOCHE, NAVY, NAR, NART, TEAL, AMA, CREMA, GRIS, LINEA, TINTA = (
    "#101A3F", "#1A2E6E", "#F27405", "#C4580A", "#0F8E7C", "#F9AA05", "#F7F5F0", "#5d6278", "#d9dbe3", "#1d2233")

# Sesiones: (mes, posición dentro del mes 0-1, minutos, etiqueta)
SESIONES = [(1, .28, 60, "S1"), (1, .72, 60, "S2"), (2, .28, 60, "S3"), (2, .72, 60, "S4"),
            (3, .28, 60, "S5"), (3, .72, 90, "S6"), (4, .35, 60, "S7"), (5, .35, 60, "S8"),
            (6, .35, 90, "S9"), (7, .35, 60, "S10"), (8, .35, 60, "S11"), (9, .35, 90, "S12"),
            (10, .35, 60, "S13"), (11, .35, 60, "S14"), (12, .35, 90, "S15")]


def _x(mes, pos, x0, ancho_mes):
    if mes == 15:
        return x0 + 12 * ancho_mes + ancho_mes * 0.9 + pos * ancho_mes
    return x0 + (mes - 1 + pos) * ancho_mes


def partitura(w=816, h=300, tema="oscuro", encendido=None, detalle=False, x0=40, x1=None, y=None,
              etiquetas=True, notas_r=1.0, nota=None):
    """La partitura del año. encendido = (mes_ini, mes_fin) para resaltar un tramo."""
    x1 = x1 or (w - 40)
    ancho_mes = (x1 - x0) / 13.9
    y = y or h / 2
    claro = tema == "claro"
    linea = (NOCHE if claro else "#ffffff")
    op_l = .16 if claro else .22
    txt = (GRIS if claro else "#c9cde0")
    out = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" class="partitura" role="img" '
           f'aria-label="Línea de tiempo de 12 meses: 6 sesiones quincenales en los meses 1 a 3, 9 mensuales en los meses 4 a 12 y seguimiento en el mes 15">']
    # pentagrama
    for k in range(-2, 3):
        yy = y + k * 9
        out.append(f'<line x1="{x0-10}" y1="{yy}" x2="{_x(12,1,x0,ancho_mes)+6}" y2="{yy}" stroke="{linea}" stroke-opacity="{op_l}" stroke-width="1"/>')
    # tramo punteado al mes 15
    out.append(f'<line x1="{_x(12,1,x0,ancho_mes)+10}" y1="{y}" x2="{_x(15,.5,x0,ancho_mes)-8}" y2="{y}" stroke="{linea}" stroke-opacity="{op_l+.15}" stroke-dasharray="2 5"/>')
    # barras de mes
    for m in range(1, 13):
        xx = x0 + (m - 1) * ancho_mes
        out.append(f'<line x1="{xx}" y1="{y-26}" x2="{xx}" y2="{y+26}" stroke="{linea}" stroke-opacity="{op_l+.1}"/>')
        if etiquetas:
            out.append(f'<text x="{xx+ancho_mes/2}" y="{y+48}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="11" fill="{txt}">{m}</text>')
    xx = x0 + 12 * ancho_mes
    out.append(f'<line x1="{xx}" y1="{y-26}" x2="{xx}" y2="{y+26}" stroke="{linea}" stroke-opacity="{op_l+.1}"/>')
    if etiquetas:
        out.append(f'<text x="{_x(15,.5,x0,ancho_mes)}" y="{y+48}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="11" fill="{txt}">15</text>')
    # tramo encendido
    if encendido:
        a, b = encendido
        xa = _x(a, 0, x0, ancho_mes) if a != 15 else _x(15, 0, x0, ancho_mes)
        xb = _x(b, 1, x0, ancho_mes) if b != 15 else _x(15, 1, x0, ancho_mes)
        out.append(f'<rect x="{xa}" y="{y-34}" width="{xb-xa}" height="68" rx="34" fill="{NOCHE if nota else NAR}" fill-opacity="{.12 if nota else (.16 if claro else .22)}"/>')
    # asincrónicos (meses 4 a 12, a mitad de mes)
    for m in range(4, 13):
        xx = _x(m, .78, x0, ancho_mes)
        out.append(f'<circle cx="{xx}" cy="{y}" r="{2.4*notas_r}" fill="{linea}" fill-opacity="{.55 if claro else .6}"/>')
    # sesiones
    for (m, p, mins, lab) in SESIONES:
        xx = _x(m, p, x0, ancho_mes)
        on = (not encendido) or (encendido[0] <= m <= encendido[1])
        col = (nota or NAR) if on else (linea)
        op = 1 if on else .35
        if mins == 90:
            out.append(f'<circle cx="{xx}" cy="{y}" r="{13*notas_r}" fill="none" stroke="{NOCHE if nota else (AMA if not claro else NART)}" stroke-width="2" opacity="{op}"/>')
            out.append(f'<circle cx="{xx}" cy="{y}" r="{8.5*notas_r}" fill="{col}" opacity="{op}"/>')
        else:
            out.append(f'<circle cx="{xx}" cy="{y}" r="{7*notas_r}" fill="{col}" opacity="{op}"/>')
        if detalle:
            out.append(f'<text x="{xx}" y="{y-24}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="8.5" fill="{txt}">{lab}</text>')
    # seguimiento mes 15
    xx = _x(15, .5, x0, ancho_mes)
    on = (not encendido) or encendido[1] >= 15
    out.append(f'<circle cx="{xx}" cy="{y}" r="{7*notas_r}" fill="none" stroke="{(nota or NAR) if on else linea}" stroke-width="2.4" opacity="{1 if on else .4}"/>')
    out.append('</svg>')
    return "".join(out)


def partitura_grande():
    """Línea de tiempo completa (Parte IV), 672 px de ancho = 7 in."""
    w, h = 672, 392
    x0, x1 = 34, 652
    am = (x1 - x0) / 13.9
    y = 170
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" class="tl" role="img" aria-label="Línea de tiempo del año de mentoría">']
    # bandas de fase
    fases = [(1, 1, "Insight", NAVY), (2, 2, "Structure", TEAL), (3, 11, "Develop", NART), (12, 12, "Evaluate", NOCHE)]
    for a, b, n, c in fases:
        xa, xb = _x(a, 0, x0, am) + 1, _x(b, 1, x0, am) - 1
        o.append(f'<rect x="{xa}" y="20" width="{xb-xa}" height="22" rx="3" fill="{c}"/>')
        o.append(f'<text x="{(xa+xb)/2}" y="35" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{10 if b>a else 7.2}" fill="#fff">{n}</text>')
    xa = _x(15, 0, x0, am); xb = _x(15, 1, x0, am)
    o.append(f'<rect x="{xa}" y="20" width="{xb-xa}" height="22" rx="3" fill="none" stroke="{NOCHE}" stroke-dasharray="3 3"/>')
    o.append(f'<text x="{(xa+xb)/2}" y="35" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="9" fill="{NOCHE}">Seguir</text>')
    # tramos de develop
    tramos = [(3, 3, "intensiva"), (4, 6, "consolidación"), (7, 9, "transferencia"), (10, 11, "autonomía")]
    for a, b, n in tramos:
        xa, xb = _x(a, 0, x0, am) + 1, _x(b, 1, x0, am) - 1
        o.append(f'<line x1="{xa}" y1="52" x2="{xb}" y2="52" stroke="{NART}" stroke-width="1.2"/>')
        o.append(f'<line x1="{xa}" y1="48" x2="{xa}" y2="56" stroke="{NART}" stroke-width="1.2"/><line x1="{xb}" y1="48" x2="{xb}" y2="56" stroke="{NART}" stroke-width="1.2"/>')
        o.append(f'<text x="{(xa+xb)/2}" y="68" text-anchor="middle" font-family="Inter" font-weight="500" font-size="8.6" fill="{TINTA}">{n}</text>')
    # cadencia
    xq0, xq1 = _x(1, 0, x0, am), _x(3, 1, x0, am)
    o.append(f'<rect x="{xq0}" y="92" width="{xq1-xq0}" height="150" fill="{NAR}" fill-opacity=".08"/>')
    o.append(f'<text x="{(xq0+xq1)/2}" y="106" text-anchor="middle" font-family="Inter" font-weight="700" font-size="9" fill="{NART}" letter-spacing=".6">CADA DOS SEMANAS · 6</text>')
    xm0, xm1 = _x(4, 0, x0, am), _x(12, 1, x0, am)
    o.append(f'<text x="{(xm0+xm1)/2}" y="106" text-anchor="middle" font-family="Inter" font-weight="700" font-size="9" fill="{GRIS}" letter-spacing=".6">UNA AL MES · 9 CONVERSACIONES + UNA LÍNEA A MITAD DE MES</text>')
    # pentagrama
    for k in range(-2, 3):
        yy = y + k * 8
        o.append(f'<line x1="{x0}" y1="{yy}" x2="{_x(12,1,x0,am)}" y2="{yy}" stroke="{NOCHE}" stroke-opacity=".13"/>')
    o.append(f'<line x1="{_x(12,1,x0,am)+4}" y1="{y}" x2="{_x(15,.5,x0,am)-9}" y2="{y}" stroke="{NOCHE}" stroke-opacity=".35" stroke-dasharray="2 4"/>')
    for m in range(1, 14):
        xx = x0 + (m - 1) * am
        o.append(f'<line x1="{xx}" y1="{y-30}" x2="{xx}" y2="{y+30}" stroke="{NOCHE}" stroke-opacity=".22"/>')
    for m in range(1, 13):
        o.append(f'<text x="{x0+(m-.5)*am}" y="{y+52}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="13" fill="{NOCHE}">{m}</text>')
    o.append(f'<text x="{_x(15,.5,x0,am)}" y="{y+52}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="13" fill="{NOCHE}">15</text>')
    o.append(f'<text x="{x0-4}" y="{y+52}" text-anchor="end" font-family="Inter" font-size="7.5" fill="{GRIS}">mes</text>')
    for m in range(4, 13):
        o.append(f'<circle cx="{_x(m,.78,x0,am)}" cy="{y}" r="2.6" fill="{NOCHE}" fill-opacity=".55"/>')
    for (m, p, mins, lab) in SESIONES:
        xx = _x(m, p, x0, am)
        if mins == 90:
            o.append(f'<circle cx="{xx}" cy="{y}" r="13" fill="#fff" stroke="{NOCHE}" stroke-width="2"/><circle cx="{xx}" cy="{y}" r="8.5" fill="{NAR}"/>')
        else:
            o.append(f'<circle cx="{xx}" cy="{y}" r="7" fill="{NAR}"/>')
        o.append(f'<text x="{xx}" y="{y-20 if mins==60 else y-21}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="7.6" fill="{TINTA}">{lab}</text>')
    xx = _x(15, .5, x0, am)
    o.append(f'<circle cx="{xx}" cy="{y}" r="7" fill="#fff" stroke="{NAR}" stroke-width="2.4"/>')
    o.append(f'<text x="{xx}" y="{y-20}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="7.6" fill="{TINTA}">45′</text>')
    # filas de hitos
    yg, ym, yc = 262, 292, 322
    o.append(f'<text x="{x0}" y="{yg-14}" font-family="Inter" font-weight="700" font-size="7.6" fill="{GRIS}" letter-spacing=".6">PERSONA DE CONFIANZA: CON ÉL (20′) Y CON USTED (15′)</text>')
    for m in (3, 6, 9, 12):
        xx = _x(m, .72 if m == 3 else .35, x0, am)
        o.append(f'<rect x="{xx-5}" y="{yg-5}" width="10" height="10" transform="rotate(45 {xx} {yg})" fill="{TEAL}"/>')
        txt = {3: "él elige", 6: "él elige", 9: "confirma", 12: "confirma"}[m]
        o.append(f'<text x="{xx+10}" y="{yg+3.5}" font-family="Inter" font-size="7.6" fill="{TINTA}">{txt}</text>')
    o.append(f'<text x="{x0}" y="{ym-14+4}" font-family="Inter" font-weight="700" font-size="7.6" fill="{GRIS}" letter-spacing=".6">MEDICIÓN (INSTRUMENTO DE 15′ Y OBSERVADORES)</text>')
    for m, p, t in ((1, .12, "línea base"), (6, .35, "mitad"), (12, .35, "cierre"), (15, .5, "seguimiento")):
        xx = _x(m, p, x0, am)
        o.append(f'<rect x="{xx-4.5}" y="{ym+2}" width="9" height="9" fill="{NAVY}"/>')
        anchor = "end" if m in (12, 15) else "start"
        dx = -8 if m in (12, 15) else 9
        o.append(f'<text x="{xx+dx}" y="{ym+10}" text-anchor="{anchor}" font-family="Inter" font-size="7.6" fill="{TINTA}">{t}</text>')
    o.append(f'<text x="{x0}" y="{yc+8}" font-family="Inter" font-weight="700" font-size="7.6" fill="{GRIS}" letter-spacing=".6">SU FORMACIÓN (5 MÓDULOS CORTOS)</text>')
    for m, p, t in ((1, .05, "M1 · 2 h"), (2, .2, "M2"), (2, .6, "M4"), (3, .2, "M3"), (6, .1, "M5")):
        xx = _x(m, p, x0, am)
        o.append(f'<rect x="{xx-1}" y="{yc+16}" width="{am*.34 if t!="M1 · 2 h" else am*.62}" height="9" rx="2" fill="{AMA}"/>')
        o.append(f'<text x="{xx}" y="{yc+36}" font-family="Inter" font-size="7.4" fill="{TINTA}">{t}</text>')
    o.append(f'<text x="{_x(7,0,x0,am)}" y="{yc+24}" font-family="Inter" font-size="7.6" fill="{TINTA}">Opcional: que él forme a otros, desde el mes 7, solo si él lo decide</text>')
    o.append(f'<line x1="{_x(7,0,x0,am)}" y1="{yc+29}" x2="{_x(9,1,x0,am)}" y2="{yc+29}" stroke="{TEAL}" stroke-width="2" stroke-dasharray="4 3"/>')
    # leyenda
    ly = 380
    leg = [("c60", "Sesión de 60 min"), ("c90", "Encuentro de 90 min"), ("as", "Una línea a mitad de mes (5 min)"), ("seg", "Seguimiento de 45 min")]
    lx = x0
    for k, t in leg:
        if k == "c60":
            o.append(f'<circle cx="{lx+6}" cy="{ly}" r="6" fill="{NAR}"/>')
        elif k == "c90":
            o.append(f'<circle cx="{lx+8}" cy="{ly}" r="10" fill="#fff" stroke="{NOCHE}" stroke-width="1.6"/><circle cx="{lx+8}" cy="{ly}" r="6.5" fill="{NAR}"/>')
            lx += 4
        elif k == "as":
            o.append(f'<circle cx="{lx+6}" cy="{ly}" r="2.6" fill="{NOCHE}" fill-opacity=".55"/>')
        else:
            o.append(f'<circle cx="{lx+6}" cy="{ly}" r="6" fill="#fff" stroke="{NAR}" stroke-width="2.2"/>')
        o.append(f'<text x="{lx+18}" y="{ly+3}" font-family="Inter" font-size="8.4" fill="{TINTA}">{t}</text>')
        lx += 18 + len(t) * 4.6 + 22
    o.append('</svg>')
    return "".join(o)


def mapa_horas():
    ceo = [5.33, 3.33, 3.75, 1.25, 1.25, 2.92, 1.25, 1.25, 2.17, 1.25, 1.25, 2.92, 0.92]
    dire = [4.0, 2.75, 3.6, 1.5, 1.5, 2.6, 1.5, 1.5, 2.3, 1.5, 1.5, 2.6, 1.0]
    meses = list(range(1, 13)) + [15]
    w, h = 672, 236
    x0, x1, yb, yt = 40, 662, 196, 44
    esc = (yb - yt) / 6.0
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Horas por mes de la CEO y del directivo">']
    for v in range(0, 7):
        yy = yb - v * esc
        o.append(f'<line x1="{x0}" y1="{yy}" x2="{x1}" y2="{yy}" stroke="{LINEA}" stroke-width="{1 if v else 1.4}" {"" if v else f"stroke=\"{NOCHE}\""}/>')
        o.append(f'<text x="{x0-8}" y="{yy+3}" text-anchor="end" font-family="Inter" font-size="8" fill="{GRIS}">{v} h</text>')
    slot = (x1 - x0) / 13.6
    bw = slot * .3
    for i, m in enumerate(meses):
        cx = x0 + slot * (i + .5) + (slot * .6 if m == 15 else 0)
        for j, (v, col, nm) in enumerate(((ceo[i], NART, "CEO"), (dire[i], TEAL, "Directivo"))):
            bx = cx - bw - 1 + j * (bw + 2)
            hh = v * esc
            o.append(f'<path d="M{bx},{yb} V{yb-hh+3} Q{bx},{yb-hh} {bx+3},{yb-hh} H{bx+bw-3} Q{bx+bw},{yb-hh} {bx+bw},{yb-hh+3} V{yb} Z" fill="{col}"><title>Mes {m} · {nm}: {str(v).replace(".", ",")} h</title></path>')
        o.append(f'<text x="{cx}" y="{yb+15}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="9.5" fill="{NOCHE}">{m}</text>')
    o.append(f'<text x="{x0}" y="{yb+32}" font-family="Inter" font-size="7.6" fill="{GRIS}">mes</text>')
    # promedio
    ya = yb - 2.33 * esc
    o.append(f'<line x1="{x0}" y1="{ya}" x2="{x0+slot*12}" y2="{ya}" stroke="{NOCHE}" stroke-width="1.2" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{x0+slot*12+4}" y="{ya-4}" font-family="Inter" font-weight="600" font-size="8.4" fill="{NOCHE}">Promedio de usted</text>')
    o.append(f'<text x="{x0+slot*12+4}" y="{ya+8}" font-family="Inter" font-size="8.4" fill="{NOCHE}">2,3 h/mes</text>')
    # etiquetas selectivas
    def lab(i, v, j, t):
        cx = x0 + slot * (i + .5)
        bx = cx - bw - 1 + j * (bw + 2) + bw / 2
        o.append(f'<text x="{bx}" y="{yb - v*esc - 5}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="8.4" fill="{TINTA}">{t}</text>')
    lab(0, 5.33, 0, "5,3"); lab(0, 4.0, 1, "4,0"); lab(3, 1.25, 0, "1,25"); lab(3, 1.5, 1, "1,5")
    lab(5, 2.92, 0, "2,9"); lab(11, 2.92, 0, "2,9")
    # leyenda
    o.append(f'<rect x="{x0+150}" y="8" width="10" height="10" rx="2" fill="{NART}"/><text x="{x0+165}" y="17" font-family="Inter" font-size="9" fill="{TINTA}">Usted, la CEO: 27,9 h en 12 meses (28,8 con el mes 15)</text>')
    o.append(f'<rect x="{x0+150}" y="24" width="10" height="10" rx="2" fill="{TEAL}"/><text x="{x0+165}" y="33" font-family="Inter" font-size="9" fill="{TINTA}">Su directivo: 26,8 h en 12 meses (27,8 con el mes 15)</text>')
    o.append('</svg>')
    return "".join(o)


import math


def _arco(cx, cy, r, R, a0, a1, col, extra=""):
    def p(rr, a):
        a = math.radians(a - 90)
        return cx + rr * math.cos(a), cy + rr * math.sin(a)
    large = 1 if a1 - a0 > 180 else 0
    x0, y0 = p(R, a0); x1, y1 = p(R, a1); x2, y2 = p(r, a1); x3, y3 = p(r, a0)
    return (f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 {large} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} '
            f'A{r},{r} 0 {large} 0 {x3:.1f},{y3:.1f} Z" fill="{col}" {extra}/>')


def ciclo_sesion():
    w, h = 330, 330
    cx, cy, r, R = 165, 165, 92, 140
    bloques = [(10, "1", "Marcador", NOCHE), (30, "2", "Tema del directivo", NAR), (10, "3", "Ensayo", AMA),
               (5, "4", "Desacuerdo", TEAL), (5, "5", "Cierre", NAVY)]
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="La sesión de 60 minutos en cinco bloques">']
    a = 0
    for mins, n, nombre, col in bloques:
        a1 = a + mins * 6
        extra = 'fill-opacity=".9"' if n != "3" else ''
        o.append(_arco(cx, cy, r, R, a + .8, a1 - .8, col, extra))
        am = math.radians((a + a1) / 2 - 90)
        tx, ty = cx + (r + R) / 2 * math.cos(am), cy + (r + R) / 2 * math.sin(am)
        tc = NOCHE if n == "3" else "#fff"
        o.append(f'<text x="{tx:.1f}" y="{ty-2:.1f}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="{17 if mins>=10 else 13}" fill="{tc}">{n}</text>')
        o.append(f'<text x="{tx:.1f}" y="{ty+11:.1f}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="8.5" fill="{tc}">{mins}′</text>')
        a = a1
    o.append(f'<text x="{cx}" y="{cy-4}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="40" fill="{NOCHE}" letter-spacing="-1.5">60′</text>')
    o.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-family="Inter" font-weight="500" font-size="9" fill="{GRIS}">un plan al salir</text>')
    o.append('</svg>')
    return "".join(o)


def ciclo_crisis():
    w, h = 150, 150
    cx, cy, r, R = 75, 75, 40, 64
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Sesión de 30 minutos en modo crisis">']
    a = 0
    for mins, n, col in ((5, "1", NOCHE), (15, "2", NAR), (10, "5", NAVY)):
        a1 = a + mins * 12
        o.append(_arco(cx, cy, r, R, a + 1, a1 - 1, col))
        am = math.radians((a + a1) / 2 - 90)
        tx, ty = cx + (r + R) / 2 * math.cos(am), cy + (r + R) / 2 * math.sin(am)
        o.append(f'<text x="{tx:.1f}" y="{ty+4:.1f}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="11" fill="#fff">{mins}′</text>')
        a = a1
    o.append(f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="20" fill="{NOCHE}">30′</text>')
    o.append('</svg>')
    return "".join(o)


def barra_revision():
    w, h = 672, 92
    bl = [(15, "Marcador del trimestre", NOCHE), (15, "Lo que dicen los datos", NAVY), (10, "Retro a usted", TEAL),
          (25, "Ajuste del trimestre siguiente", NAR), (10, "Desacuerdo", "#0b6e61"), (15, "Cierre y acuerdo", NART)]
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Revisión de 90 minutos en seis bloques">']
    x = 0
    esc = w / 90
    for mins, nm, col in bl:
        ww = mins * esc
        o.append(f'<rect x="{x+1}" y="6" width="{ww-2}" height="44" rx="4" fill="{col}"/>')
        o.append(f'<text x="{x+8}" y="34" font-family="Poppins" font-weight="800" font-size="16" fill="#fff">{mins}′</text>')
        o.append(f'<text x="{x+4}" y="68" font-family="Inter" font-weight="600" font-size="8.6" fill="{TINTA}">{nm}</text>')
        x += ww
    for k in range(0, 91, 15):
        o.append(f'<text x="{min(max(k*esc,6),w-8)}" y="86" text-anchor="middle" font-family="Inter" font-size="7" fill="{GRIS}">{k}</text>')
    o.append('</svg>')
    return "".join(o)


def escalones():
    w, h = 672, 122
    pasos = [("Trimestre 1", "Conducta 1 en el escenario más fácil"),
             ("Trimestre 2", "Conducta 1 en escenarios difíciles; arranca la conducta 2"),
             ("Trimestre 3", "Ambas conductas, en la junta, con el cliente global, en una negociación o una crisis"),
             ("Trimestre 4", "Él conduce su propio desarrollo; usted acompaña")]
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Escalones del año por trimestre">']
    sw = w / 4
    cols = [AMA, NAR, NART, NOCHE]
    for i, (t, d) in enumerate(pasos):
        top = 69 - i * 23
        o.append(f'<rect x="{i*sw+1}" y="{top}" width="{sw-2}" height="{121-top}" rx="3" fill="{cols[i]}"/>')
        tc = NOCHE if i == 0 else "#fff"
        o.append(f'<text x="{i*sw+10}" y="{top+20}" font-family="Poppins" font-weight="800" font-size="13" fill="{tc}">{t}</text>')
        # texto envuelto
        palabras, lineas, l = d.split(), [], ""
        for p in palabras:
            if len(l + " " + p) > 30:
                lineas.append(l); l = p
            else:
                l = (l + " " + p).strip()
        lineas.append(l)
        for k, ln in enumerate(lineas):
            o.append(f'<text x="{i*sw+10}" y="{top+36+k*12}" font-family="Inter" font-size="9" fill="{tc}">{ln}</text>')
    o.append('</svg>')
    return "".join(o)


def fases_banda():
    w, h = 672, 118
    x0, x1 = 0, 672
    am = (x1 - x0) / 12
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Las cuatro fases del año">']
    fases = [(1, 1, "Insight", "preparar y conocer", NAVY), (2, 2, "Structure", "acordar el foco", TEAL),
             (3, 11, "Develop", "practicar y transferir: intensiva · consolidación · transferencia · autonomía", NART),
             (12, 12, "Evaluate", "cerrar y decidir", NOCHE)]
    for a, b, n, d, c in fases:
        xa, xb = x0 + (a - 1) * am + 1, x0 + b * am - 1
        o.append(f'<rect x="{xa}" y="0" width="{xb-xa}" height="60" rx="4" fill="{c}"/>')
        if b - a > 0:
            o.append(f'<text x="{xa+12}" y="27" font-family="Poppins" font-weight="800" font-size="17" fill="#fff">{n}</text>')
            o.append(f'<text x="{xa+12}" y="46" font-family="Inter" font-size="9" fill="#fff">{d}</text>')
        else:
            o.append(f'<text x="{(xa+xb)/2}" y="35" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="10" fill="#fff">{n}</text>')
            o.append(f'<text x="{(xa+xb)/2}" y="76" text-anchor="middle" font-family="Inter" font-size="8" fill="{TINTA}">{d.split()[0]}</text>')
            o.append(f'<text x="{(xa+xb)/2}" y="87" text-anchor="middle" font-family="Inter" font-size="8" fill="{TINTA}">{" ".join(d.split()[1:])}</text>')
    for m in range(1, 13):
        o.append(f'<text x="{x0+(m-.5)*am}" y="108" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="9" fill="{GRIS}">{m}</text>')
    for m in (3, 6, 9):
        xx = x0 + (m - .5) * am
        o.append(f'<circle cx="{xx}" cy="70" r="4" fill="{NART}"/>')
    o.append(f'<text x="{x0+2.5*am+9}" y="73" font-family="Inter" font-size="7.8" fill="{TINTA}">revisiones de los meses 3, 6 y 9</text>')
    o.append('</svg>')
    return "".join(o)


def termometro():
    filas = [("Mecanismos de cada sesión", 5, "Media-alta fuera de la mentoría; trasladada"),
             ("Mentoría formal bien diseñada: compromiso, permanencia y capital psicológico", 4, "Media"),
             ("Formación de la mentora", 4, "Media si es facilitada; sin evidencia para el formato corto"),
             ("Que el jefe directo sea el mentor", 3, "Media-baja para este caso"),
             ("Que más contacto al inicio ayude", 2, "Baja-media"),
             ("Que las sesiones virtuales valgan", 1, "Baja"),
             ("Desvanecimiento del apoyo y cierre diseñado", 1, "Baja"),
             ("Cascada", 1, "Baja"),
             ("Aplicación en Colombia y con una CEO global", 1, "Baja"),
             ("Que 12 meses rindan más que 6", 0, "Sin evidencia directa"),
             ("Separar evaluar y desarrollar; frontera con la sucesión; protección sin anonimato", 0, "Sin evidencia"),
             ("Mitigar la lectura de heredero en una díada única", 0, "Sin evidencia sobre la mitigación")]
    niveles = ["Sin evidencia", "Baja", "Baja-media", "Media-baja", "Media", "Media-alta"]
    rampa = ["#f3d9c4", "#ecbf9a", "#e3a06c", "#d88340", "#C4580A", "#8f3f06"]
    w = 672
    rh = 24
    h = 44 + rh * len(filas) + 6
    lx, tx0, tx1 = 0, 290, 520
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Termómetro de evidencia por parte del modelo">']
    seg = (tx1 - tx0) / 6
    for i, n in enumerate(niveles):
        o.append(f'<text x="{tx0+seg*(i+.5)}" y="{14 if i%2==0 else 28}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="7.4" fill="{GRIS}">{n}</text>')
        o.append(f'<line x1="{tx0+seg*(i+.5)}" y1="{(17 if i%2==0 else 31)}" x2="{tx0+seg*(i+.5)}" y2="38" stroke="{LINEA}"/>')
    for k, (nm, lv, txt) in enumerate(filas):
        y = 44 + k * rh
        if k % 2 == 0:
            o.append(f'<rect x="0" y="{y-1}" width="{w}" height="{rh}" fill="{CREMA}"/>')
        # nombre envuelto
        pal, lin, l = nm.split(), [], ""
        for p in pal:
            if len(l + " " + p) > 52:
                lin.append(l); l = p
            else:
                l = (l + " " + p).strip()
        lin.append(l)
        for j, ln in enumerate(lin):
            o.append(f'<text x="8" y="{y+ (14 if len(lin)==1 else 9) + j*10}" font-family="Inter" font-weight="500" font-size="8.4" fill="{TINTA}">{ln}</text>')
        o.append(f'<rect x="{tx0}" y="{y+5}" width="{tx1-tx0}" height="12" rx="6" fill="#fff" stroke="{LINEA}"/>')
        o.append(f'<circle cx="{tx0+6}" cy="{y+11}" r="8" fill="{rampa[lv]}" stroke="#fff" stroke-width="2"/>')
        if lv > 0:
            o.append(f'<rect x="{tx0+2}" y="{y+7}" width="{seg*(lv+.5)}" height="8" rx="4" fill="{rampa[lv]}"/>')
        o.append(f'<text x="{tx1+10}" y="{y+ (14 if len(txt)<28 else 9)}" font-family="Inter" font-weight="600" font-size="8" fill="{NOCHE}">{txt if len(txt)<28 else txt[:txt.find(";")+1] if ";" in txt else txt}</text>')
        if len(txt) >= 28 and ";" in txt:
            o.append(f'<text x="{tx1+10}" y="{y+20}" font-family="Inter" font-size="7.6" fill="{GRIS}">{txt[txt.find(";")+2:]}</text>')
    o.append('</svg>')
    return "".join(o)


def quien_ve():
    w, h = 672, 262
    capas = [("La junta", "Que la díada existe, su cumplimiento de proceso, las horas que usted dedicó y sus indicadores de agenda. Nada sobre el directivo.", NOCHE, "#fff"),
             ("El garante", "La respuesta de él a la pregunta de separación (meses 3, 6, 9 y 12) y sus elecciones. Nunca contenido, hoja ni resultados.", TEAL, "#fff"),
             ("Usted", "Proceso (sesiones, módulos, asincrónicos), su rúbrica, su agenda, la decisión de él (no el motivo) y lo que él decida contarle.", NAR, NOCHE),
             ("Solo él", "Hoja de la díada, registro de planes, instrumento de 15 minutos y la calificación de sus dos observadores.", "#fff", NOCHE)]
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Quién ve cada dato">']
    for i, (t, d, col, tc) in enumerate(capas):
        x = i * 46; y = i * 54
        o.append(f'<rect x="{x}" y="{y}" width="{w-x}" height="{h-y}" rx="10" fill="{col}" {"stroke=\"%s\" stroke-width=\"1.5\"" % NOCHE if col=="#fff" else ""}/>')
        o.append(f'<text x="{x+16}" y="{y+26}" font-family="Poppins" font-weight="800" font-size="15" fill="{tc}">{t}</text>')
        pal, lin, l = d.split(), [], ""
        lim = 118 - i * 9
        for p in pal:
            if len(l + " " + p) > lim:
                lin.append(l); l = p
            else:
                l = (l + " " + p).strip()
        lin.append(l)
        for j, ln in enumerate(lin):
            o.append(f'<text x="{x+16}" y="{y+40+j*11}" font-family="Inter" font-size="8.8" fill="{tc}">{ln}</text>')
    o.append('</svg>')
    return "".join(o)


def tijeras(col=GRIS):
    return (f'<svg viewBox="0 0 24 14" width="20" height="12" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<circle cx="4" cy="3.5" r="3" fill="none" stroke="{col}" stroke-width="1.3"/>'
            f'<circle cx="4" cy="10.5" r="3" fill="none" stroke="{col}" stroke-width="1.3"/>'
            f'<path d="M6.5 5 L22 11 M6.5 9 L22 3" stroke="{col}" stroke-width="1.3"/></svg>')


def papeles():
    """Figura de papeles: la pareja al centro y los contrapesos alrededor."""
    w, h = 672, 236
    o = [f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Los cinco papeles del modelo y cómo se relacionan">']
    U, E, SEG, CONF, REG = (212, 146), (472, 146), (626, 146), (342, 46), (58, 146)

    def linea(a, b, col, dash="", ancho=1.6):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{col}" stroke-width="{ancho}"{d}/>')

    linea(U, E, NAR, ancho=6)
    linea(E, SEG, TEAL, ancho=2.4)
    linea(CONF, U, NAVY, "4 4")
    linea(CONF, E, NAVY, "4 4")
    linea(REG, U, GRIS, "2 4")
    # etiquetas de las uniones
    def etq(x, y, t, col=TINTA, anchor="middle", peso=500):
        o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter" font-weight="{peso}" font-size="8.6" fill="{col}">{t}</text>')
    etq(342, 138, "15 conversaciones en el año", NART, peso=700)
    etq(342, 166, "él pone el tema", GRIS)
    etq(549, 172, "cada dos meses", "#0b6e61", peso=600)
    etq(262, 84, "15′ cada trimestre,", NAVY, "end")
    etq(262, 95, "solo sobre el proceso", NAVY, "end")
    etq(422, 84, "20′ cada trimestre:", NAVY, "start")
    etq(422, 95, "¿se respetan las reglas?", NAVY, "start")
    etq(135, 138, "solo fechas", GRIS)

    def nodo(c, r, fill, lineas, tc="#fff", stroke=None):
        s = f' stroke="{stroke}" stroke-width="2"' if stroke else ""
        o.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="{fill}"{s}/>')
        n = len(lineas)
        for i, t in enumerate(lineas):
            yy = c[1] + (i - (n - 1) / 2) * 12 + 4
            o.append(f'<text x="{c[0]}" y="{yy}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="10" fill="{tc}">{t}</text>')

    nodo(U, 46, NAR, ["Usted,", "la mentora"], NOCHE)
    nodo(E, 46, NOCHE, ["Su", "directivo"])
    nodo(SEG, 40, TEAL, ["Segundo", "líder"])
    nodo(CONF, 38, NAVY, ["Persona de", "confianza"])
    nodo(REG, 38, "#fff", ["Quien guarda", "los registros"], NOCHE, GRIS)
    o.append(f'<text x="{w/2}" y="{h-6}" text-anchor="middle" font-family="Inter" font-size="8" fill="{GRIS}">Línea gruesa: la relación de mentoría · discontinua: contrapesos que nunca ven el contenido</text>')
    o.append('</svg>')
    return "".join(o)
