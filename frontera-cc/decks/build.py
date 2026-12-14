"""Arma los decks Inside frontera (SST y Global) en un solo HTML cada uno.

Uso: python3 build.py  ->  ../sst.html y ../global.html
El logo oficial se inserta en base64 desde LOGO_PNG.
"""
import base64, pathlib, sys

HERE = pathlib.Path(__file__).parent
LOGO_PNG = HERE / 'logo-inside.png'
DECKS = {
    'sst': dict(title='Inside Frontera Conductual · SST', key='insst-',
                desc='Presentación inmersiva de Inside Consulting sobre seguridad y salud en el trabajo, para empresas y ARL. Un universo de partículas en 3D cambia de forma en cada lámina: iceberg del costo oculto de los accidentes, escalera del mínimo al máximo, cuatro líneas de servicio, resultados medidos, indicadores, Modelo Inside, clientes y siguiente paso.'),
    'global': dict(title='Inside Transformación Cultural Global', key='inglb-',
                   desc='Presentación inmersiva de Inside Consulting con todo el portafolio: transformación cultural, los servicios de seguridad y salud en el trabajo, formación, diseño avanzado e IA aplicada. Un universo de partículas en 3D cambia de forma en cada lámina con resultados, sectores, clientes, Modelo Inside y una ruta por años.'),
    'landing': dict(title='Inside Consulting · La seguridad no se cumple, se vuelve cultura', key='inlnd-', js='sst', web=True,
                    out='landing-sst/index.html',
                    desc='Inside Consulting diseña conducta segura con ciencias del comportamiento para empresas que ya cumplen la norma y para ARL y corredores: transformación cultural en SST, confiabilidad humana, liderazgo y bienestar productivo. Más de 100 organizaciones y 5.000 líderes.'),
}

def head(d):
    if not d.get('web'):
        return f'<meta name="claude:search" content="{d["desc"]}">\n<meta name="robots" content="noindex">'
    t, ds = d['title'], d['desc']
    return f'''<meta name="description" content="{ds}">
<meta name="theme-color" content="#101a3f">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="favicon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_CO">
<meta property="og:site_name" content="Inside Consulting">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{ds}">
<link rel="canonical" href="https://sst.insideconsulting.co/">
<meta property="og:url" content="https://sst.insideconsulting.co/">
<meta property="og:image" content="https://sst.insideconsulting.co/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">'''

def build(name):
    d = DECKS[name]
    logo = base64.b64encode(LOGO_PNG.read_bytes()).decode()
    css = (HERE / 'base.css').read_text() + (HERE / 'extra.css').read_text()
    if d.get('web'): css += (HERE / 'landing.css').read_text()
    body = (HERE / f'{name}.body.html').read_text()
    if d.get('web'): body = body.replace('<main>', '<main id="contenido">')
    js = f"const KEY = '{d['key']}';\n" + ("const ONE_SEG = 'todos';\n" if d.get('web') else '') + (HERE / 'engine.js').read_text() + (HERE / f"{d.get('js', name)}.js").read_text() + '\nboot();\n'
    js = js.replace('__LOGO__', logo).replace('__PHOTO__', base64.b64encode((HERE / 'camilo.jpg').read_bytes()).decode())
    html = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{d['title']}</title>
{head(d)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet">
<style>
{css}</style>
</head>
<body>
<canvas id="gl" aria-hidden="true"></canvas>
<div id="labels" aria-hidden="true"></div>
<div id="bar"></div>
{body}
<script>
{{
{js}}}
</script>
</body>
</html>
'''
    out = HERE.parent / d.get('out', f'{name}.html')
    out.parent.mkdir(exist_ok=True)
    out.write_text(html)
    print(out, len(html))

for n in (sys.argv[1:] or [k for k in DECKS if (HERE / f"{DECKS[k].get('js', k)}.js").exists()]):
    build(n)
