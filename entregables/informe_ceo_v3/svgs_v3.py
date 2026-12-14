# Motivo gráfico v3 · "Los anillos del año": la partitura de 15 sesiones leída de adentro hacia afuera.
# Cada sesión es un anillo; el radio es el tiempo (meses). Las notas apretadas del inicio quedan
# cerca del centro (la persona); los encuentros de 90 minutos son anillos gruesos; el mes 15, punteado.
from svgs_v2 import SESIONES, NOCHE, NAVY, NAR, NART, TEAL, AMA, CREMA

PARTES_COLOR = {"1": NAVY, "2": NAR, "3": TEAL, "4": NART}


def _r(m, p, r0, k):
    t = (12 + 0.9 + p) if m == 15 else (m - 1 + p)
    return r0 + t * k


def anillos(cx, cy, r0, k, tema="oscuro", encendido=None, op=1.0, nucleo=True, acento=NAR, gruesos=AMA):
    """Devuelve elementos SVG (sin <svg>) con los anillos del año centrados en (cx, cy)."""
    claro = tema == "claro"
    base = NOCHE if claro else "#ffffff"
    o = [f'<g opacity="{op}">']
    # meses: guías muy tenues
    for m in range(0, 13):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r0 + m * k:.1f}" fill="none" stroke="{base}" stroke-opacity="{.07 if claro else .07}" stroke-width=".8"/>')
    # línea de mitad de mes (meses 4 a 12)
    for m in range(4, 13):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{_r(m, .78, r0, k):.1f}" fill="none" stroke="{base}" stroke-opacity=".22" stroke-width=".7"/>')
    for (m, p, mins, _lab) in SESIONES:
        on = (not encendido) or (encendido[0] <= m <= encendido[1])
        r = _r(m, p, r0, k)
        if mins == 90:
            col = gruesos if on else base
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{col}" stroke-opacity="{1 if on else .14}" stroke-width="{k*.2:.1f}"/>')
        else:
            col = acento if on else base
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{col}" stroke-opacity="{1 if on else .16}" stroke-width="{max(1.6, k*.06):.1f}"/>')
    on15 = (not encendido) or encendido[1] >= 15
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{_r(15, .5, r0, k):.1f}" fill="none" stroke="{acento if on15 else base}" stroke-opacity="{1 if on15 else .2}" stroke-width="{max(1.6, k*.06):.1f}" stroke-dasharray="{k*.3:.1f} {k*.3:.1f}"/>')
    if nucleo:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r0*.62:.1f}" fill="{acento}"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r0*.18:.1f}" fill="{NOCHE if not claro else "#fff"}"/>')
    o.append('</g>')
    return "".join(o)


def firma_trazo(w=420, h=60, col=NAR):
    """Trazo tipográfico bajo la firma: una línea que nace en un punto (adentro) y se abre."""
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<circle cx="8" cy="{h*.62}" r="5" fill="{col}"/>'
            f'<path d="M18 {h*.62} C {w*.22} {h*.62}, {w*.3} {h*.18}, {w*.48} {h*.3} S {w*.72} {h*.8}, {w-6} {h*.22}" '
            f'fill="none" stroke="{col}" stroke-width="3.2" stroke-linecap="round"/></svg>')
