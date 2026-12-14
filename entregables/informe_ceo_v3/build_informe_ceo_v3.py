"""Informe para CEOs v3 · Mentoría Desde Adentro (deriva de la v2; mismo contenido aprobado).

v3: portada nueva ("los anillos del año"), apertura editorial en la página 2, aperturas de parte
con anillos, pestañas de parte en el margen, nota de cierre firmada y contraportada.


Nueva arquitectura pedida por la Dirección General (dic. 2026): qué es la mentoría, por qué funciona,
por qué la CEO, lo que el mundo ya probó, el modelo Inside como marco de consultoría, las páginas
aprobadas (el año, el encuentro, mes a mes), cuando se complica, medir y cerrar, primera semana y,
al final, el paso a paso de cada sesión.

Fuente de fondo: modelo/modelo_mentoria_inside_12m.md (v3) · investigacion/sintesis.md ·
investigacion/catalogo_modelos.md · matriz_evidencia.xlsx (toda cita se verifica contra la hoja Matriz).
No sobrescribe la v1 ni la v2.

Uso: python3 build_informe_ceo_v3.py      -> HTML + PDF optimizado
"""
import html, re, subprocess, sys
from pathlib import Path

import openpyxl
from pypdf import PdfReader, PdfWriter

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "skills/inside-disenador-editorial/scripts"))
import svgs_v2 as S  # noqa: E402
import svgs_v3 as A  # noqa: E402
import cuento_a_html as C  # noqa: E402
from contenido_sesiones import FICHAS, EXTRAS, ficha_html  # noqa: E402

HTML_OUT = AQUI / "informe_ceo_v3.html"
PDF_OUT = RAIZ / "entregables/Mentoria_Desde_Adentro_Informe_CEO_v3.pdf"
PIE = "Mentoría Desde Adentro · Informe para CEOs"
CITAS = C.citas((RAIZ / "entregables/dossier_ceo/cuento_citas.md").read_text(encoding="utf-8"))
CRIT = '<span class="crit">criterio Inside</span>'


def tipo(t):
    t = re.sub(r'"(?=\w|¿|¡)', "“", t)
    return t.replace('"', "”")


def cita_cuento(n):
    return C._inline(tipo(CITAS[n - 1]))


def cornisa(t):
    return f'<div class="cornisa">{t}</div>'


def fig(n, titulo, cuerpo, fuente, nota="", clase=""):
    nota_html = f" <b>Nota:</b> {nota}" if nota else ""
    return (f'<figure class="ex {clase}"><figcaption class="ex-cab"><span>Figura {n}</span><b>{titulo}</b></figcaption>'
            f'{cuerpo}<p class="ex-pie"><b>Fuente:</b> {fuente}.{nota_html}</p></figure>')


def apertura(num, color, kicker, titulo, bajada, lista, encendido):
    items = "".join(f'<li><b>{p}</b><span>{t}</span></li>' for p, t in lista)
    claro = color == "crema"
    acento = {"navy": "#F27405", "naranja": "#101A3F", "teal": "#F9AA05", "crema": "#C4580A"}[color]
    gruesos = {"navy": "#F9AA05", "naranja": "#ffffff", "teal": "#ffffff", "crema": "#F27405"}[color]
    tema = "claro" if claro or color == "naranja" else "oscuro"
    return f'''
<section class="apertura apertura--{color} apertura-v3">
  <div class="ap3-arte" aria-hidden="true"><svg viewBox="0 0 816 1056">{A.anillos(816, 190, 20, 25, tema=tema, encendido=encendido, acento=acento, gruesos=gruesos)}</svg></div>
  <div class="ap-num">{num}</div>
  <div class="ap-texto">
    <p class="kicker">{kicker}</p>
    <h2>{titulo}</h2>
    <p class="ap-bajada">{bajada}</p>
    <ul class="ap-lista">{items}</ul>
  </div>
  <div class="ap-pie"><img src="{{{{{"LOGO" if claro else "LOGO_BLANCO"}}}}}" alt="Inside Consulting"><span>Mentoría Desde Adentro · Informe para CEOs</span></div>
</section>'''


PAGINAS = []  # (clave, html)


def pag(clave, contenido):
    PAGINAS.append((clave, contenido))


# =========================================================================== PORTADA
pag("portada", f'''
<section class="portada-editorial portada-v3">
  <div class="pv3-arte" aria-hidden="true">
    <svg viewBox="0 0 816 1056" preserveAspectRatio="xMidYMid slice">
      <defs><radialGradient id="pv3-halo" cx="610" cy="690" r="520" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="#1A2E6E" stop-opacity=".95"/><stop offset="1" stop-color="#101A3F" stop-opacity="0"/></radialGradient></defs>
      <rect width="816" height="1056" fill="url(#pv3-halo)"/>
      {A.anillos(610, 690, 30, 37.5, op=.98)}
    </svg>
  </div>
  <header class="pv3-cab">
    <img class="logo" src="{{{{LOGO_BLANCO}}}}" alt="Inside Consulting">
    <span class="pv3-edicion">Edición privada · diciembre 2026</span>
  </header>
  <div class="pv3-titulo">
    <p class="pv3-modelo">Modelo de consultoría Inside Consulting</p>
    <h1><span>Mentoría</span><span>Desde</span><span>Adentro</span></h1>
  </div>
  <p class="pv3-leyenda"><b>La partitura del año, de adentro hacia afuera.</b> Cada anillo es una conversación: 15 en 12 meses, los encuentros de 90 minutos más gruesos y el seguimiento del mes 15 punteado.</p>
  <footer class="pv3-pie">
    <span class="pv3-ceo">Preparado exclusivamente para CEOs</span>
    <span class="pv3-lema">Hackeamos la cultura desde adentro</span>
  </footer>
</section>''')

# =========================================================================== APERTURA EDITORIAL (pág. 2)
pag("titulo", f'''
<section class="sangre apertura-ed">
  <div class="aed-filete" aria-hidden="true"></div>
  <header class="aed-cab"><span>Mentoría Desde Adentro · Informe para CEOs</span></header>
  <div class="aed-arte" aria-hidden="true"><svg viewBox="0 0 400 400">{A.anillos(400, 0, 18, 22, tema="claro", op=.9, acento="#C4580A", gruesos="#F27405")}</svg></div>
  <div class="aed-cuerpo">
    <p class="aed-ante">Lo que muestra una revisión doctoral de 189 fuentes sobre la mentoría ejecutiva</p>
    <h1>La mentoría que desarrolla a un directivo no depende de la buena voluntad: <em>depende del diseño</em></h1>
    <p class="aed-sub">Un año para desarrollar a las personas de su equipo, una a la vez</p>
  </div>
  <div class="aed-partitura">{S.partitura(816, 150, "claro", None, x0=72, x1=744, y=60, notas_r=1.1)}</div>
  <footer class="aed-pie"><img src="{{{{LOGO}}}}" alt="Inside Consulting"><span>Hackeamos la cultura desde adentro</span></footer>
</section>''')

# =========================================================================== EN UNA PÁGINA
pag("una", f'''
<section class="pag">
  {cornisa("En una página")}
  <h2 class="titular">Un año, un directivo y unas 2 horas al mes: lo que se le pide y lo que se gana</h2>
  <p class="entradilla">Mentoría Desde Adentro es su forma de desarrollar a una persona del equipo directivo durante 12 meses, con 15 conversaciones; cada una termina en una conducta practicada; funciona sin consultor.</p>
  <div class="cifras3">
    <div><b>12</b><span>meses</span><p>y una conversación de seguimiento en el mes 15, para ver qué se sostuvo.</p></div>
    <div><b>15</b><span>conversaciones</span><p>cada dos semanas en los meses 1 a 3 y una al mes después. Cuatro de ellas son encuentros de 90 minutos.</p></div>
    <div><b><small>unas</small> 2</b><span>horas al mes</span><p>unas 30 horas en el año, con preparación incluida. El primer mes pide más; desde el cuarto, mucho menos.</p></div>
  </div>
  <div class="reticula" style="margin-top:.2in">
    <div class="s4 gana"><h4>Lo que gana usted</h4><p>Practica, con método, dos hábitos que se notan en toda su agenda: preguntar antes de aconsejar y soltar el control. Se mide en una conducta suya: las horas semanales que dedica a temas operativos delegables.</p></div>
    <div class="s4 gana"><h4>Lo que gana su directivo</h4><p>Dos conductas foco practicadas en escenarios de dificultad creciente, una red de desarrollo más allá de usted y, al final, la capacidad de conducir su propio desarrollo. No se promete ascenso ni sucesión.</p></div>
    <div class="s4 gana"><h4>Lo que gana la empresa</h4><p>Un modelo de desarrollo directivo probado en casa, con datos propios, antes de extenderlo. En el mes 12, un informe de una página dice qué funcionó, qué costó y qué ajustar.</p></div>
  </div>
  <h3 class="h-reglas">Las cinco reglas de oro</h3>
  <ol class="reglas">
    <li><b>Él pone la agenda; usted pregunta dos veces antes de aconsejar.</b> En los primeros meses, el jefe con mucho poder tiende a decidir por el otro.</li>
    <li><b>Ningún encuentro termina sin un plan si-entonces escrito por él.</b> “Si pasa X, entonces haré Y, el día Z.”</li>
    <li><b>Lo que oye aquí nunca entra en evaluación, compensación ni sucesión.</b> Lo vigila la persona de confianza, no su buena fe.</li>
    <li><b>La sesión se mueve; no se cancela.</b> Ventana de 10 días hábiles, 30 minutos en una semana de crisis, virtual válida.</li>
    <li><b>Desde el mes 9, suelte el control sin alejarse.</b> Él conduce; usted pregunta más, aconseja menos y sostiene la cadencia hasta el cierre.</li>
  </ol>
</section>''')

# =========================================================================== CONTENIDO
INDICE = [
    ("parte", "", "Para empezar", "una"),
    ("sec", "", "En una página", "una"),
    ("sec", "", "Hallazgos clave", "hallazgos"),
    ("parte", "1", "Lo que la evidencia enseña", "ap1"),
    ("sec", "", "Qué es la mentoría, y qué no es", "quees"),
    ("sec", "", "Qué cambia de verdad y por qué el diseño decide", "cambia"),
    ("sec", "", "Cómo una conversación se vuelve conducta · por qué 12 meses", "conducta"),
    ("sec", "", "Por qué debe hacerlo una CEO", "ceo"),
    ("sec", "", "Lo que el mundo ya probó, y cómo quedó en el modelo", "probo"),
    ("parte", "2", "El modelo de Inside", "ap2"),
    ("sec", "", "El marco: cuatro fases, una conversación, siete principios", "marco"),
    ("sec", "", "Los siete principios, en simple", "principios"),
    ("sec", "", "Quién hace qué: cinco papeles", "papeles"),
    ("sec", "", "Jefa y mentora a la vez: las reglas, con ejemplos", "doble"),
    ("parte", "3", "El año en la práctica", "ap3"),
    ("sec", "", "El año en una línea", "anio"),
    ("sec", "", "Cada encuentro tiene la misma forma", "encuentro"),
    ("sec", "", "Mes a mes", "mes"),
    ("sec", "", "Cuando se complica", "complica1"),
    ("sec", "", "Medir, cerrar y formar a otros", "medir"),
    ("sec", "", "Su primera semana", "semana"),
    ("parte", "4", "Paso a paso de cada sesión", "ap4"),
    ("sec", "", "Las 15 sesiones, los encuentros de 90 minutos y el seguimiento", "guia1"),
    ("sec", "", "Referencias", "refs"),
]


def indice_html():
    out = []
    for tipo_, n, t, k in INDICE:
        if tipo_ == "parte":
            out.append(f'<li class="parte"><span class="ip-n">{n}</span><span class="ip-t">{t}</span><span class="ip-p">{{P:{k}}}</span></li>')
        else:
            out.append(f'<li class="sec"><span></span><span class="ip-t">{t}</span><span class="ip-p">{{P:{k}}}</span></li>')
    return "".join(out)


pag("indice", f'''
<section class="pag">
  {cornisa("Contenido")}
  <h2 class="titular titular--sm">Cuatro partes: entender, conocer el modelo, vivir el año y llevar cada sesión</h2>
  <ul class="indice">{indice_html()}</ul>
  <div class="lectura">
    <div><h4>Cómo leer las cifras</h4><p>Lo protagonista es lo que la evidencia implica para usted. Los números de los estudios van en letra pequeña, como nota, con su fuente.</p></div>
    <div><h4>De dónde sale la evidencia</h4><p>De una revisión doctoral de 189 fuentes verificadas (meta-análisis, experimentos, estudios de varios años y casos). Ninguna se leyó en texto completo.</p></div>
    <div><h4>Qué es {CRIT}</h4><p>Lo que ningún estudio prueba y Inside propone con su experiencia: por ejemplo, la duración de 12 meses o cómo separar desarrollar y evaluar. El primer año lo pone a prueba.</p></div>
  </div>
</section>''')

# =========================================================================== HALLAZGOS CLAVE
pag("hallazgos", f'''
<section class="pag">
  {cornisa("Hallazgos clave")}
  <h2 class="titular">Seis hallazgos de la investigación que cambian cómo una CEO debería desarrollar a su equipo</h2>
  <ol class="hallazgos-clave">
    <li><div><h4>La mentoría cambia sobre todo la relación y las ganas de quedarse, no el salario.</h4>
      <p>Lo que más mejora es el vínculo con quien lo forma, la red de apoyo y el compromiso. El salario y el ascenso se mueven poco. Promételo así y no decepcionará.</p>
      <p class="hc-ev">Eby et al., 2013; Choi et al., 2023; Allen et al., 2004 (meta-análisis).</p></div></li>
    <li><div><h4>El diseño decide: la misma mentoría funciona o no según su forma.</h4>
      <p>Asignar un mentor “para que se reúnan cuando puedan” no se diferenció de no tener mentor. Con formación, duración definida y objetivos, sí hubo efectos.</p>
      <p class="hc-ev">Ragins y Cotton, 1999; Fowler et al., 2019; Crystello Junior, 2024.</p></div></li>
    <li><div><h4>Una conversación se vuelve conducta cuando termina en un plan concreto.</h4>
      <p>Escribir “si pasa esto, haré esto” y revisarlo la vez siguiente es de lo más eficaz que se conoce para cumplir una meta. Un buen consejo sin plan se olvida en la semana.</p>
      <p class="hc-ev">Gollwitzer y Sheeran, 2006; Epton et al., 2017 (meta-análisis, fuera de la mentoría).</p></div></li>
    <li><div><h4>El jefe como mentor retiene más, pero mezclar papeles sin reglas lo echa a perder.</h4>
      <p>Cuando el mentor es el propio jefe, la persona se compromete más y piensa menos en irse. Cuando jefe, coach y mentor son la misma persona sin reglas, el efecto puede volverse negativo.</p>
      <p class="hc-ev">Lapointe y Vandenberghe, 2017; Deng et al., 2024; Woo, 2017.</p></div></li>
    <li><div><h4>Con mucha jerarquía, la voz del directivo no aparece sola: hay que diseñarla.</h4>
      <p>En culturas con mucha distancia de poder, el mentor tiende a decidir y el mentorado a no contradecir. Lo que hace que la mentoría funcione es que él se sienta seguro para hablar.</p>
      <p class="hc-ev">Lunsford et al., 2025; Chen et al., 2014; Moore y Wang, 2017.</p></div></li>
    <li><div><h4>Lo que se pierde es la continuidad, no la sesión corta.</h4>
      <p>Los efectos se desvanecieron cuando las parejas se disolvieron. Por eso el modelo dura un año, nunca cancela (mueve o acorta) y termina pasándole el control a él.</p>
      <p class="hc-ev">Brooks et al., 2018; St-Jean y Tremblay, 2020 (por analogía).</p></div></li>
  </ol>
  <div class="limite"><h4>Lo que la evidencia todavía no dice</h4>
    <p>Ningún estudio observa a una CEO que mentorea a su propio directivo, ni hay estudios de mentoría jefe-colaborador en Colombia. Por eso el modelo es una adaptación de la evidencia internacional que mide sus propios resultados desde el primer uso.</p></div>
</section>''')

# =========================================================================== PARTE I
pag("ap1", apertura("1", "navy", "Parte 1 · Lo que la evidencia enseña",
    "La mentoría no es un favor del jefe: es una práctica con forma, y la forma se puede aprender",
    "Antes del modelo, cuatro preguntas que cualquier CEO se hace con razón.",
    [("a", "¿Qué es la mentoría, y qué no es?"), ("b", "¿Funciona? ¿Qué cambia de verdad?"),
     ("c", "¿Por qué debería hacerlo yo, y no un consultor?"), ("d", "¿Qué se ha probado ya en el mundo?")], (1, 3)))

pag("quees", f'''
<section class="pag">
  {cornisa("Parte 1 · Qué es la mentoría")}
  <h2 class="titular">Mentorear es ayudar a otro a crecer en su trabajo, con su agenda y sin juzgarlo</h2>
  <p class="entradilla">La mentoría es una relación de desarrollo entre alguien con más experiencia y alguien con menos. Hace tres cosas: abre camino en la carrera, da apoyo y sirve de ejemplo. Se confunde con otras tres prácticas que también usa una CEO. Separarlas es la primera regla del modelo.</p>
  {fig(1, "Mentoría frente a las tres prácticas con las que se confunde", '''
  <table class="vs">
    <thead><tr><th class="vs-fila"></th><th class="vs-si">Mentoría<small>lo que hace este modelo</small></th><th>Evaluación<small>de desempeño</small></th><th>Patrocinio<small>“sponsor”</small></th><th>Coaching<small>profesional</small></th></tr></thead>
    <tbody>
      <tr><td class="vs-k">Para qué sirve</td><td class="vs-si">Que la persona crezca: nuevas conductas, confianza, red</td><td>Juzgar resultados y decidir bono, cargo o permanencia</td><td>Abogar para que alguien ascienda</td><td>Lograr metas con un profesional formado para eso</td></tr>
      <tr><td class="vs-k">Quién pone el tema</td><td class="vs-si">Él</td><td>La jefa y la empresa</td><td>Quien patrocina</td><td>Quien recibe el coaching</td></tr>
      <tr><td class="vs-k">Qué produce</td><td class="vs-si">Una conducta practicada al salir de cada encuentro</td><td>Una calificación</td><td>Oportunidades y visibilidad</td><td>Un plan de metas</td></tr>
      <tr><td class="vs-k">Qué pasa con lo que se dice</td><td class="vs-si">Se queda ahí; nunca se usa para evaluarlo</td><td>Entra en el expediente</td><td>Se usa para defenderlo</td><td>Confidencial, con el coach</td></tr>
      <tr><td class="vs-k">Quién lo hace</td><td class="vs-si">Usted, con reglas escritas</td><td>Usted, en otro espacio</td><td>Un líder con poder</td><td>Un coach interno o externo</td></tr>
    </tbody>
  </table>''', "Kram, 1985; Ibarra et al., 2010; Jones et al., 2016; modelo Mentoría Desde Adentro",
  "los estudios de coaching laboral excluyen el coaching del jefe a su colaborador, por eso este modelo no se presenta como coaching.")}
  <div class="no-es">
    <div><h4>No es evaluación</h4><p>Si él siente que cada frase puede volverse en su contra, dirá lo que usted quiere oír y la mentoría se vuelve teatro.</p><p class="ej">Él cuenta que se equivocó en una negociación. En la evaluación anual eso no existe.</p></div>
    <div><h4>No es patrocinio</h4><p>Usted no le promete un cargo ni lo prepara en secreto como sucesor. La sucesión va por otro proceso.</p><p class="ej">“¿Me estás preparando para tu puesto?” “No. Esto desarrolla conductas; la sucesión la decide la junta por otro camino.”</p></div>
    <div><h4>No es coaching</h4><p>Usted no es una coach profesional ni tiene que serlo. Su ventaja es otra: conoce el negocio y puede ser ejemplo.</p><p class="ej">En vez de técnicas, usa una forma fija de conversar y cuenta un caso propio cuando sirve.</p></div>
  </div>
</section>''')

pag("cambia", f'''
<section class="pag">
  {cornisa("Parte 1 · Por qué funciona")}
  <h2 class="titular">La mentoría mejora mucho la relación y el compromiso, poco el salario: y su forma decide cuánto</h2>
  {fig(2, "Qué cambia en quien recibe mentoría, de más a menos", '''
  <div class="cm-escala"><span></span><span><em>poco</em><em>mucho</em></span><span>Qué implica para su directivo</span></div>
  <div class="cambia">
    <div class="cm-fila"><h4>La relación con su mentora y su red de apoyo</h4><div class="cm-barra"><i style="width:92%"></i></div><p><b>La relación con usted es lo que más mejora:</b> más que el salario o el ascenso. Y una buena relación le abre puertas con otros.</p></div>
    <div class="cm-fila"><h4>Compromiso y ganas de quedarse</h4><div class="cm-barra"><i class="medio" style="width:68%"></i></div><p><b>Quien tiene mentor piensa menos en irse</b> y se siente más parte de la empresa.</p></div>
    <div class="cm-fila"><h4>Confianza en que puede hacerlo</h4><div class="cm-barra"><i class="medio" style="width:60%"></i></div><p><b>Se cree capaz de lo que antes evitaba,</b> y esa confianza es la que luego mueve su desempeño.</p></div>
    <div class="cm-fila"><h4>Salario y ascensos</h4><div class="cm-barra"><i class="poco" style="width:20%"></i></div><p><b>No le prometa un ascenso:</b> la mentoría lo mueve poco y de forma inestable. Prometa crecimiento.</p></div>
  </div>''', "Eby et al., 2013; Choi et al., 2023; Carter y Youssef-Morgan, 2019; Allen et al., 2004",
  "barras cualitativas, no a escala. Calidad de la relación con capital social, ρ = .54 (Eby et al., 2013, meta-análisis); efecto global mediano sobre la intención de irse, 0,414 (Choi et al., 2023, meta-análisis de 22 estudios coreanos); el capital psicológico explicó el efecto sobre el desempeño un año después (Carter y Youssef-Morgan, 2019, estudio de varios años); efectos sobre salario y ascensos pequeños (Allen et al., 2004, meta-análisis).")}
  <h3>Qué significa “el diseño decide”</h3>
  <p class="frase-viva">Dos empresas pueden decir “tenemos mentoría” y obtener resultados opuestos. La diferencia no está en la buena voluntad del mentor, sino en cómo está armada.</p>
  <div class="decide">
    <div class="mal"><span class="etq">No funcionó</span><h4>Un mentor asignado y “reúnanse cuando puedan”</h4><p>Sin formación, sin fechas ni objetivos. Quienes tuvieron este tipo de mentoría no se diferenciaron de quienes no tuvieron mentor.</p></div>
    <div><span class="etq">Funcionó</span><h4>Un programa con forma</h4><p>Mentores formados, duración definida, objetivos claros y reglas. Más compromiso y satisfacción, y menos intención de irse, frente a un grupo que no participó.</p></div>
    <div><span class="etq">Funcionó</span><h4>Un año con encuentros fijos</h4><p>Un programa interno de un año, con reuniones regulares, elevó la productividad de quienes participaron frente a quienes no.</p></div>
  </div>
  <p class="nota">Ragins y Cotton, 1999 (estudio transversal clásico); Fowler et al., 2019 (cuasiexperimento con grupo de comparación); Crystello Junior, 2024 (+12,2 puntos porcentuales de productividad, sector público de Brasil). En el modelo, “diseño” quiere decir: fechas en el calendario, la misma forma en cada encuentro, un plan al salir, reglas escritas y una persona que las vigila.</p>
</section>''')

pag("conducta", f'''
<section class="pag">
  {cornisa("Parte 1 · Por qué funciona")}
  <h2 class="titular">Una buena conversación no cambia a nadie; un plan practicado y revisado, sí</h2>
  <p class="entradilla">Lo que convierte un encuentro en una conducta nueva no es el consejo de la mentora. Es un ciclo corto que se repite: plan, práctica en el trabajo real, revisión y retroalimentación sobre lo que hizo, no sobre quién es.</p>
  {fig(3, "El ciclo que convierte cada encuentro en una conducta", f'''
  <div class="bucle">
    <div><b>1</b><h4>Él escribe un plan “si pasa…, entonces…”</h4><p>“Si en el comité del lunes alguien propone algo, entonces hago dos preguntas antes de opinar.”</p><span class="ev-mini">Escribir el cuándo y el dónde hace mucho más probable cumplir.</span></div>
    <div><b>2</b><h4>Lo practica en su trabajo real</h4><p>Primero en el escenario más fácil; después en la junta, con el cliente o en una crisis.</p><span class="ev-mini">La práctica con casos propios es la que se transfiere al trabajo.</span></div>
    <div><b>3</b><h4>Lo cuenta en el marcador</h4><p>Al empezar el siguiente encuentro: lo hice, a medias o no, y qué aprendí.</p><span class="ev-mini">Revisar la meta la vuelve real; una meta sin revisión se diluye.</span></div>
    <div><b>4</b><h4>Recibe retroalimentación sobre la conducta</h4><p>“En la reunión del martes, cuando preguntaste antes de decidir, tu equipo propuso dos opciones.”</p><span class="ev-mini">Cuando apunta a la persona, la retroalimentación puede empeorar el desempeño.</span></div>
  </div>
  <p class="vuelta">y vuelve a empezar, con un escalón más difícil</p>''',
  "Gollwitzer y Sheeran, 2006; Taylor et al., 2005; Epton et al., 2017; Kluger y DeNisi, 1996",
  "evidencia de fuera de la mentoría, trasladada al encuentro. Planes si-entonces, d = 0,65; metas de conducta, d = 0,34; retroalimentación, d = 0,41, pero más de un tercio de las veces empeora el desempeño cuando desplaza la atención a la persona (todos meta-análisis). El coaching, práctica cercana, mostró su efecto más alto en autorregularse hacia metas, g = 0,74 (Theeboom et al., 2014).")}
  {fig(4, "Por qué 12 meses: lo que hace el año que un ciclo corto no alcanza", '''
  <div class="doce">
    <div><small>Meses 1 a 3</small><h4>Practicar</h4><p>Cada dos semanas, para construir la relación y el hábito antes de que la operación lo borre.</p></div>
    <div><small>Meses 4 a 6</small><h4>Consolidar</h4><p>La misma conducta en situaciones más difíciles, y arranca la segunda.</p></div>
    <div><small>Meses 7 a 9</small><h4>Transferir</h4><p>Llevarla a la junta, al cliente global, a una negociación o a una crisis.</p></div>
    <div><small>Meses 10 a 12</small><h4>Soltar</h4><p>Él conduce su propio desarrollo; usted acompaña sin alejarse.</p></div>
    <div><small>Mes 15</small><h4>Comprobar</h4><p>¿Se sostuvo sin la estructura?</p></div>
  </div>''', "Brooks et al., 2018; Crystello Junior, 2024; Cai y Szeidl, 2017; Taylor et al., 2005; Ericsson et al., 1993",
  f"lo que más se pierde en la mentoría es la continuidad: los efectos se desvanecieron cuando las parejas se disolvieron (Brooks et al., 2018, por analogía). Programas de un año con comparación mostraron efectos (Crystello Junior, 2024; Cai y Szeidl, 2017, grupos de pares). Ningún estudio compara 12 meses con 6: la duración es {CRIT}.")}
</section>''')

pag("ceo", f'''
<section class="pag">
  {cornisa("Parte 1 · Por qué una CEO")}
  <h2 class="titular">Que la mentora sea la jefa da más que un mentor externo, siempre que haya reglas que la protejan a ella y a él</h2>
  <p class="entradilla">Un consultor puede enseñar técnicas. Lo que solo la jefa puede dar es su ejemplo, abrir camino desde adentro y cambiar el entorno donde él practica. Ese poder es también el riesgo. El modelo toma lo primero y vigila lo segundo.</p>
  {fig(5, "Lo que gana la empresa cuando la jefa mentorea, y cómo el modelo cuida los riesgos", '''
  <div class="ceo-2">
    <div><h4 class="col">Lo que suma que sea usted</h4><dl>
      <dt>Él se compromete más y piensa menos en irse.</dt><dd>Cuando el mentor es el jefe directo, el compromiso sube y la rotación baja. <span class="ev">Lapointe y Vandenberghe, 2017; Eby et al., 2015.</span></dd>
      <dt>No lo empuja hacia afuera.</dt><dd>El apoyo de carrera de un mentor externo puede llevar a buscar trabajo fuera; el del jefe, no. <span class="ev">Deng et al., 2024.</span></dd>
      <dt>Su ejemplo pesa más que su consejo.</dt><dd>Servir de modelo es la función de la mentoría que más predice resultados. <span class="ev">Dickson et al., 2013.</span></dd>
      <dt>Mentorear a los altos líderes se asocia con más innovación,</dt><dd>por la vía de la seguridad para hablar. <span class="ev">Moore y Wang, 2017.</span></dd>
    </dl></div>
    <div class="riesgo"><h4 class="col">Los riesgos, y cómo se cuidan</h4><dl>
      <dt>Ser jefa, coach y mentora a la vez puede volver negativo el efecto.</dt><dd><span class="ev">Woo, 2017.</span></dd><dd class="cura">Reglas escritas del doble rol, una persona de confianza que escucha a su directivo cada trimestre y un segundo líder que también lo forma.</dd>
      <dt>El jefe tiende a mentorear más a quien ya ve con potencial.</dt><dd><span class="ev">Green y Bauer, 1995.</span></dd><dd class="cura">Criterio de elección explicado al comité, nunca por potencial, y ruta con fecha para los demás.</dd>
      <dt>Con mucha jerarquía, el mentor decide y pregunta poco.</dt><dd><span class="ev">Lunsford et al., 2025.</span></dd><dd class="cura">Él pone la agenda; usted hace dos preguntas antes de cualquier consejo.</dd>
    </dl></div>
  </div>''', "síntesis de la revisión doctoral de Inside, pregunta 4",
  "la evidencia sobre el jefe como mentor viene de otros niveles de la organización; ningún estudio observa a una CEO con su propio directivo.")}
  <div class="gana-ceo"><h4>Y usted también cambia</h4><p>Para mentorear bien, usted practica dos hábitos que se notan en toda su agenda: preguntar antes de aconsejar y soltar el control. Quienes mentorean reportan más satisfacción y compromiso con su propio trabajo (Ghosh y Reio, 2013). Por eso el modelo mide también una conducta suya: las horas semanales que dedica a temas que podría delegar.</p></div>
</section>''')

PROBO = [
    ("Darle forma a la mentoría, no dejarla a la buena voluntad",
     "Mentores formados, duración definida, objetivos y reglas mejoraron el compromiso y redujeron las ganas de irse frente a un grupo de comparación. <span class=\"ev\">Fowler et al., 2019.</span>",
     "Un año, 15 conversaciones con la misma forma, objetivos de conducta escritos por él y una política de una página que usted firma."),
    ("Que el jefe sea el mentor",
     "Da más apoyo de carrera, más compromiso y menos rotación; el riesgo es concentrar papeles sin contrapeso. <span class=\"ev\">Eby et al., 2015; Woo, 2017.</span>",
     "Usted es la mentora, con reglas del doble rol, una persona de confianza que escucha a su directivo y salida sin costo en los meses 3 y 6."),
    ("Formar al mentor con práctica, no con teoría",
     "Un currículo corto cambió las prácticas de los mentores en un ensayo con grupo de control. Ver ejemplos buenos y malos y practicar con casos propios transfiere más. <span class=\"ev\">Pfund et al., 2014; Taylor et al., 2005.</span>",
     "Cinco módulos cortos para usted, de unas 4 horas en total, con práctica grabada, una lista de chequeo de cinco puntos y un par de práctica."),
    ("Más de un mentor: una red",
     "La red de personas que ayudan a alguien a crecer explica su carrera a largo plazo mejor que un mentor solo. <span class=\"ev\">Higgins y Thomas, 2001.</span>",
     "Un segundo líder que también lo forma, dos observadores que él escoge y sugerencias de tres personas al empezar."),
    ("Encuentros regulares durante un año",
     "Grupos de directivos con reuniones mensuales durante un año mejoraron sus resultados y el efecto duró; cuando la relación se rompe, el efecto se apaga. <span class=\"ev\">Cai y Szeidl, 2017; Brooks et al., 2018.</span>",
     "Cada dos semanas al inicio, una al mes después, una línea escrita a mitad de mes y un seguimiento en el mes 15."),
    ("Que quien fue formado forme a otros",
     "Un programa de 8 meses mejoró el sentido del trabajo en los mentorados y también en sus equipos. Es una sola tesis: es una señal, no una garantía. <span class=\"ev\">Farago, 2018, tesis.</span>",
     "Opcional desde el mes 7, solo si él lo decide; hasta dos personas, en versión corta. Se mide como hipótesis."),
]

pag("probo", f'''
<section class="pag">
  {cornisa("Parte 1 · Lo que el mundo ya probó")}
  <h2 class="titular">Seis prácticas con evidencia, y cómo quedó cada una en el modelo de Inside</h2>
  <p class="entradilla">De 27 formatos de mentoría revisados, 15 tienen evidencia de aplicación. Estas seis son las que mejor sirven a una CEO que forma a alguien de su equipo. Inside no las copió: las adaptó a la agenda real de una CEO y a una relación de jefa y directivo.</p>
  {fig(6, "Prácticas probadas y su lugar en Mentoría Desde Adentro", '<table class="probo"><thead><tr><th></th><th>La práctica</th><th>Qué mostró</th><th>Cómo quedó en el modelo</th></tr></thead><tbody>' + "".join(
      f'<tr><td class="pr-n">{i}</td><td class="pr-t"><h4>{t}</h4></td><td class="pr-ev">{e}</td><td class="pr-in"><b>En Inside</b>{n}</td></tr>'
      for i, (t, e, n) in enumerate(PROBO, 1)) + '</tbody></table>',
  "catálogo de 27 modelos y síntesis de la revisión doctoral de Inside (189 fuentes)",
  "la mayoría de estos estudios se hicieron en otros niveles de la organización, en la academia o en el emprendimiento. Lo que Inside agrega, una línea de tiempo de un año para una CEO y su directivo con reglas del doble rol, es criterio propio que el primer uso pone a prueba.")}
</section>''')

# =========================================================================== PARTE II
pag("ap2", apertura("2", "naranja", "Parte 2 · El modelo de Inside",
    "Un modelo de consultoría que usted aplica sola: cuatro fases, una conversación y siete principios",
    "Mentoría Desde Adentro sigue el método de Inside, Insight → Structure → Develop → Evaluate, llevado a un año.",
    [("1", "El marco en una imagen"), ("2", "Los siete principios, en simple"),
     ("3", "Quién hace qué"), ("4", "Jefa y mentora a la vez: las reglas")], (1, 12)))

MOTOR = [(10, "Marcador", "¿hizo su plan?", "#101A3F"), (30, "Tema del directivo", "dos preguntas antes del consejo", "#C4580A"),
         (10, "Ensayo", "si los dos quieren", "#b07a03"), (5, "Desacuerdo", "", "#0b6e61"), (5, "Cierre", "su plan", "#1A2E6E")]
pag("marco", f'''
<section class="pag">
  {cornisa("Parte 2 · El marco")}
  <h2 class="titular">Cuatro fases, una sola forma de conversar y siete principios que sostienen el año</h2>
  {fig(7, "El marco Mentoría Desde Adentro", f'''
  <div class="marco">
    <div class="chev c1"><small>Mes 1</small><h4>Insight</h4><p>Comprender</p></div>
    <div class="chev c2"><small>Mes 2</small><h4>Structure</h4><p>Enfocar</p></div>
    <div class="chev c3"><small>Meses 3 a 11</small><h4>Develop</h4><p>Practicar y transferir</p></div>
    <div class="chev c4"><small>Mes 12 y seguimiento</small><h4>Evaluate</h4><p>Cerrar y decidir</p></div>
  </div>
  <div class="marco-det">
    <div><h5>La pregunta</h5><p>¿Quién es, qué quiere y qué ven otros en él?</p><h5>Sale con</h5><p>Reglas firmadas, línea base, calendario del año y su aspiración escrita.</p></div>
    <div><h5>La pregunta</h5><p>¿Qué dos conductas van a cambiar y qué las frena?</p><h5>Sale con</h5><p>Plan de una página escrito por él, con escalones por trimestre.</p></div>
    <div><h5>La pregunta</h5><p>¿Ya le sale en lo fácil? ¿Y en la junta o en una crisis?</p><h5>Sale con</h5><p>Planes practicados, tres encuentros de revisión y, en el mes 11, un plan para sostenerlo.</p></div>
    <div><h5>La pregunta</h5><p>¿Qué se volvió hábito y qué sigue?</p><h5>Sale con</h5><p>Medición de cierre, reconocimiento en privado e informe de una página.</p></div>
  </div>
  <div class="motor"><h4>El motor: en todas las fases, la misma conversación de 60 minutos</h4>
    <div class="motor-bl">{"".join(f'<span style="--m:{m};background:{c}">{m}′ {t}<em>{d}</em></span>' for m, t, d, c in MOTOR)}</div></div>
  <div class="cim-cab"><span>Los cimientos: siete principios</span><span>página {{P:principios}}</span></div>
  <div class="cimientos">
    <div><b>1</b>Mucho al inicio, constante todo el año</div>
    <div><b>2</b>Su agenda manda: se mueve, no se cancela</div>
    <div><b>3</b>Una persona a la vez, sin heredero</div>
    <div><b>4</b>Desarrollar no es evaluar</div>
    <div><b>5</b>La voz de él está protegida</div>
    <div><b>6</b>Cada encuentro termina en una conducta</div>
    <div><b>7</b>Medir para aprender</div>
  </div>
  <div class="protec">
    <div><b>La persona de confianza</b>vela por las reglas y lo escucha cada trimestre.</div>
    <div><b>Un segundo líder que también lo forma</b>para que no dependa solo de usted.</div>
    <div><b>Salida sin costo</b>en los meses 3 y 6 él elige seguir, cambiar de mentor o pausar.</div>
  </div>''', "modelo Mentoría Desde Adentro v3, Inside Consulting",
  f"Insight, Structure, Develop y Evaluate son las cuatro fases del método de Inside. Los encuentros de 90 minutos de los meses 3, 6 y 9 son pequeñas evaluaciones dentro de Develop. La secuencia y su duración son {CRIT}.")}
</section>''')

PRINC = [
    ("Mucho al inicio, constante todo el año",
     "Se ven cada dos semanas los tres primeros meses y una vez al mes después. Desde el mes 9, él toma el timón de su propio desarrollo.",
     "El contacto frecuente se asocia con más apoyo, y al inicio es cuando el jefe tiende a decidir por el otro (Eby et al., 2013; Lunsford et al., 2025)."),
    ("Su agenda manda: la sesión se mueve, no se cancela",
     "El año entero queda en su calendario desde el mes 1. En una semana de crisis, la sesión baja a 30 minutos o se mueve dentro de 10 días hábiles.",
     "El tiempo disponible del mentor fue lo que más se asoció con la calidad de la mentoría en el único experimento latinoamericano (Martin Kommer, 2018)."),
    ("Una persona a la vez, sin heredero",
     "Usted le explica al comité qué es, por qué él y qué sigue para los demás, con fecha. Mentorear a alguien no es designarlo sucesor.",
     "La mentoría selectiva puede leerse como favoritismo, y el jefe tiende a elegir a quien ya ve con potencial (Green y Bauer, 1995)."),
    ("Desarrollar no es evaluar",
     "Lo que oye en estas conversaciones nunca entra en su evaluación, su bono ni la sucesión. La persona de confianza vela por eso, no solo su buena fe.",
     "Mezclar papeles sin reglas puede volver negativo el efecto (Woo, 2017). Cómo separarlos es criterio Inside."),
    ("La voz de él está protegida",
     "Él pone el tema, puede decirle que no está de acuerdo y puede decir “paso” sin costo. Sus datos de medición son solo suyos.",
     "Sentirse seguro para hablar es lo que hace que la mentoría formal funcione (Chen et al., 2014)."),
    ("Cada encuentro termina en una conducta",
     "Nadie sale sin un plan “si pasa esto, haré esto”. Y usted también practica la suya, con cinco módulos cortos.",
     "Planes concretos y práctica con casos propios están entre lo más eficaz para cambiar conductas (Gollwitzer y Sheeran, 2006; Taylor et al., 2005)."),
    ("Medir para aprender, no para probar",
     "Con una sola persona no se puede probar qué causó el cambio. Se mide para ajustar el modelo antes de extenderlo a más personas.",
     "La calidad de la relación es lo que más se asocia con los resultados: se mide desde el inicio (Eby et al., 2013)."),
]
pag("principios", f'''
<section class="pag">
  {cornisa("Parte 2 · Los principios")}
  <h2 class="titular">Siete principios, cada uno con lo que significa para usted el lunes por la mañana</h2>
  <ol class="princ">{"".join(f'<li><h4>{t}</h4><p class="para"><b>Qué significa para usted</b>{p}<span class="por">{r}</span></p></li>' for t, p, r in PRINC)}</ol>
</section>''')

PAPELES = [
    ("p-us", "Usted, la mentora", "Conduce cada encuentro con la misma forma, protege las fechas, hace sus cinco módulos y suelta el control al final.", "Nunca usa lo que oye para evaluar, ascender o elegir sucesor."),
    ("p-el", "Su directivo", "Pone el tema, escribe sus planes, guarda su hoja de trabajo y es dueño de sus datos.", "Nunca está obligado a contar temas personales ni a compartir sus resultados."),
    ("p-seg", "Un segundo líder que también lo forma", "Un par o un líder de otra área que él escoge. Conversan cada dos meses y es su alternativa si prefiere no seguir con usted.", "Nunca le informa nada a usted ni a nadie."),
    ("p-conf", "La persona de confianza", "Alguien de Talento Humano, fuera de la línea de él y sin voto en su evaluación, que vela por las reglas: lo invita, lo escucha cada trimestre y resuelve desacuerdos.", "Nunca ve el contenido de las conversaciones ni sus resultados."),
    ("p-reg", "Quien guarda los registros", "Lleva la agenda, los recordatorios y las fechas de cada sesión. Unos 30 minutos al mes. Puede ser su oficina.", "Nunca ve contenido ni tiene papel en la evaluación de él."),
]
pag("papeles", f'''
<section class="pag">
  {cornisa("Parte 2 · Quién hace qué")}
  <h2 class="titular">Cinco papeles: y ninguno de los que protegen a su directivo depende solo de usted</h2>
  <p class="entradilla">El modelo no le pide a usted ser imparcial a punta de voluntad. Reparte el trabajo para que haya contrapesos: alguien que vela por las reglas, alguien más que también lo forma y alguien que solo maneja fechas.</p>
  {fig(9, "Los papeles y lo que los une", f'<div class="papeles-svg">{S.papeles()}</div>' +
      '<div class="pap">' + "".join(f'<div class="{c}"><h4>{t}</h4><p>{h}</p><p class="nunca">{n}</p></div>' for c, t, h, n in PAPELES) + '</div>',
  "modelo Mentoría Desde Adentro v3, sección de papeles",
  f"Los nombres de los papeles se usan igual en todo el documento. Cómo se reparten es {CRIT}; la evidencia asocia los programas que funcionan con responsables claros (Fowler et al., 2019) y la red de varios desarrolladores con mejor carrera a largo plazo (Higgins y Thomas, 2001).")}
</section>''')

pag("doble", f'''
<section class="pag">
  {cornisa("Parte 2 · Jefa y mentora a la vez")}
  <h2 class="titular">Jefa y mentora a la vez: cinco reglas que nunca se suspenden, ni en una crisis</h2>
  <p class="entradilla">Usted no puede olvidar lo que oye en un año. Lo que sí puede es comprometerse a no usarlo. Estas reglas lo vuelven práctico; están en la política de una página que usted firma.</p>
  <ol class="doble">
    <li><h4>Lo que oye no se usa para evaluarlo.</h4><div><p>Nunca entra en la evaluación, el bono, un ascenso, un retiro ni la sucesión. Si algo le preocupa como jefa, se lo dice de frente y lo trata en su reunión de gestión, con datos de gestión.</p><p class="ej"><b>Ejemplo.</b> Él cuenta que cerró mal una negociación. En noviembre, al evaluar el año, usted usa los resultados del área, nunca esa confesión.</p></div></li>
    <li><h4>Dos espacios distintos, en días distintos.</h4><div><p>La sesión se llama “Desarrollo directivo” en el calendario, no va pegada a su reunión de resultados y la evaluación formal nunca cae en la misma semana.</p><p class="ej"><b>Ejemplo.</b> El 1:1 de gestión es el lunes; la mentoría, el jueves de la otra semana.</p></div></li>
    <li><h4>La hoja de trabajo es de él.</h4><div><p>Él guarda sus planes y notas en un soporte personal. Usted no toma notas de contenido: solo anota fechas.</p><p class="ej"><b>Ejemplo.</b> Al salir, usted escribe “sesión 4, hecha”. Nada más.</p></div></li>
    <li><h4>Si no hay acuerdo sobre un tema, decide la persona de confianza.</h4><div><p>Mientras tanto, el tema se queda en la mentoría. Ella decide en dos semanas mirando solo si existía antes un dato de gestión.</p><p class="ej"><b>Ejemplo.</b> Usted cree que un retraso es tema de desempeño; él dice que lo trajo para aprender. Si no existe un informe previo, sigue en la mentoría.</p></div></li>
    <li><h4>Salida sin costo, sin explicar por qué.</h4><div><p>En los meses 3 y 6, ante la persona de confianza, él elige: seguir con usted, pasar a su segundo líder o pausar. Usted conoce la decisión, nunca los motivos, y no los pregunta.</p><p class="ej"><b>Ejemplo.</b> En el mes 3 él elige a su segundo líder. Usted responde: “Gracias por decidirlo. Cuenta conmigo”.</p></div></li>
  </ol>
  {fig(10, "El semáforo: qué tema va a dónde", '''
  <div class="semaforo">
    <div class="verde"><h4>Verde · se trabaja aquí</h4><p>Habilidades, carrera, decisiones difíciles, relación con pares, errores y aprendizajes. Todo lo que él trae por su cuenta como desarrollo, aunque muestre una debilidad.</p><p class="ej">“Heredé una práctica comercial que no me gusta y no sé cómo cambiarla sin romper el área.”</p></div>
    <div class="amar"><h4>Amarillo · pasa a gestión</h4><p>Solo un tema de desempeño que ya existía en una fuente de gestión anterior: un indicador, un informe, una queja formal.</p><p class="ej">“Esto ya está en el informe del trimestre; lo vemos el martes en nuestra reunión de gestión.”</p></div>
    <div class="rojo"><h4>Rojo · fuera de la mentoría</h4><p>Salud mental o crisis personal, temas legales, acoso o procesos disciplinarios. Usted escucha y conecta con el canal profesional o formal, avisándole antes.</p><p class="ej">“Un proveedor le paga a escondidas a alguien de mi equipo, y sigue pasando.”</p></div>
  </div>''', "modelo Mentoría Desde Adentro v3, sección 4",
  f"ningún estudio prueba cómo separar evaluar y desarrollar: todas estas reglas son {CRIT}. El riesgo que atienden sí está documentado (Woo, 2017; Green y Bauer, 1995).")}
</section>''')

# =========================================================================== PARTE III
pag("ap3", apertura("3", "teal", "Parte 3 · El año en la práctica",
    "Un año que cabe en una línea y un encuentro que siempre tiene la misma forma",
    "Las páginas que usted tendrá a mano todo el año: el calendario, la conversación, el mes a mes, qué hacer cuando se complica y cómo cerrar.",
    [("1", "El año en una línea"), ("2", "Cada encuentro tiene la misma forma"), ("3", "Mes a mes"),
     ("4", "Cuando se complica"), ("5", "Medir y cerrar · su primera semana")], (1, 15)))

pag("anio", f'''
<section class="pag">
  {cornisa("Parte 3 · El año en una línea")}
  <h2 class="titular">Notas apretadas al inicio, espaciadas al final: el año cabe en una línea</h2>
  <div class="cadencia">
    <div><b>6</b><span>cada dos semanas</span><p>meses 1 a 3</p></div>
    <div><b>9</b><span>mensuales</span><p>meses 4 a 12, con una línea escrita a mitad de mes</p></div>
    <div><b>4</b><span>encuentros de 90 min</span><p>en los meses 3, 6, 9 y 12</p></div>
    <div><b>45′</b><span>en el mes 15</span><p>seguimiento: qué se sostuvo sin la estructura</p></div>
  </div>
  {fig(11, "El año de mentoría, sesión por sesión", f'<div class="tl-wrap">{S.partitura_grande()}</div>',
      "modelo Mentoría Desde Adentro v3, línea de tiempo",
      f"cada punto naranja es una conversación; los círculos grandes, los encuentros de 90 minutos. Si la agenda se rompe, las fechas se corren hasta 3 meses en lugar de empezar de nuevo. La cadencia es {CRIT}.")}
  {fig(12, "Los escalones del año: Conducta 1 → ambas conductas → él conduce su propio desarrollo", S.escalones(),
      "modelo Mentoría Desde Adentro v3, estructura del mes 2",
      "la misma conducta, en escenarios cada vez más difíciles. Él define los escalones en la sesión 4.")}
</section>''')

bloques = [
    ("1", "Marcador", "10′", "Él cuenta si hizo su plan y qué aprendió. Desde el mes 9 lo conduce él."),
    ("2", "Tema del directivo", "30′", "Usted hace al menos dos preguntas abiertas antes de cualquier consejo; si sirve, un caso propio en 3 minutos."),
    ("3", "Ensayo, opcional", "10′", "Ensayan una conversación real próxima, solo si los dos quieren."),
    ("4", "Espacio de desacuerdo", "5′", "Una pregunta del menú, la línea escrita “Lo que no te he dicho”, o “paso”, sin costo."),
    ("5", "Cierre", "5′", "Él escribe su plan si-entonces; usted da retroalimentación sobre una conducta, nunca sobre la persona."),
]
pag("encuentro", f'''
<section class="pag">
  {cornisa("Parte 3 · El encuentro")}
  <h2 class="titular">Cada encuentro tiene la misma forma: cinco bloques y un plan al salir</h2>
  <div class="reticula ciclo-wrap">
    <div class="s5"><figure class="ex" style="margin-top:0"><figcaption class="ex-cab"><span>Figura 13</span><b>La conversación de 60 minutos</b></figcaption><div class="ciclo-svg">{S.ciclo_sesion()}</div>
      <p class="ex-pie"><b>Fuente:</b> modelo Mentoría Desde Adentro v3. <b>Nota:</b> la forma fija le ahorra preparación: 10 minutos bastan. Lo que varía es el tema, que siempre trae él.</p></figure></div>
    <div class="s7">
      <ol class="bloques">{"".join(f'<li><span class="bl-n bl-{n}">{n}</span><div><h4>{t} <em>{m}</em></h4><p>{d}</p></div></li>' for n, t, m, d in bloques)}</ol>
    </div>
  </div>
  <div class="preguntas">
    <div class="pq pq--abrir"><h4>Para abrir y entender</h4>
      <p>“¿Qué opciones ves?”</p>
      <p>Desde el mes 9: “Tú llevas el marcador hoy.” · “¿Qué te dirías tú?”</p></div>
    <div class="pq pq--des"><h4>Para el desacuerdo</h4>
      <p class="pq-sub">Meses 1 a 3, sobre el proceso</p>
      <p>“¿Qué cambiarías de cómo hacemos estas sesiones?”</p>
      <p class="pq-sub">Desde el mes 4, sobre sus decisiones</p>
      <p>“¿Qué crees que yo no estoy viendo?”</p></div>
    <div class="pq pq--cerrar"><h4>Para cerrar</h4>
      <p>“En [situación], cuando hiciste [conducta], el efecto fue [impacto].”</p>
      <p>Desde el mes 9: “¿Qué retroalimentación te das tú primero?”</p></div>
  </div>
  <figure class="cita-gigante cita-gigante--banda banda-10"><span class="cg-comilla">“</span><blockquote>Ante el desacuerdo: agradecer, preguntar más si él quiere, <em>no rebatir nunca</em> y, si algo cambia, contarlo después.</blockquote><figcaption>La respuesta de la mentora · en una semana de crisis, la sesión baja a 30 minutos: 5 de marcador, 15 de tema, 10 de plan</figcaption></figure>
</section>''')

meses = [
    (1, "Insight", "S1 y S2 · 60′", "Conocerlo: historia, aspiración y lo que otros ven", "“¿Qué quieres poder hacer dentro de doce meses que hoy no haces?”", "Línea base aplicada; calendario de 12 meses creado; hoja de trabajo leída"),
    (2, "Structure", "S3 y S4 · 60′", "Dos conductas foco, barreras y escalones", "“Escribe tu plan: si pasa…, entonces vas a…”", "Plan de desarrollo escrito por él; primer plan ejecutado o intentado"),
    (3, "Práctica intensiva", "S5 · 60′ y S6 · 90′", "Conducta 1 en el escenario más fácil; primer encuentro de 90 minutos", "“¿Qué cambiarías de cómo hacemos estas sesiones?”", "Primera elección de él ante la persona de confianza"),
    (4, "Consolidación", "S7 · 60′", "Conducta 1 en escenarios más difíciles", "“¿Qué decisión mía te está costando en tu área?”", "Un uso de la conducta 1 en un escenario difícil"),
    (5, "Consolidación", "S8 · 60′", "Arrancar la conducta 2; aprender por observación", "“Te cuento algo que me pasó…” (solo si sirve)", "Conducta 2 con su primer plan ejecutado"),
    (6, "Mitad del año", "S9 · 90′ + medición", "Medir la mitad y renovar el acuerdo", "“¿Qué crees que yo no estoy viendo?”", "Segunda elección; acuerdo renovado; él decide si forma a otros"),
    (7, "Transferencia", "S10 · 60′", "Escenarios de alto alcance: junta, cliente global, crisis", "“¿Ensayamos la reunión del jueves?”", "Primer uso de una conducta foco en alto alcance"),
    (8, "Transferencia", "S11 · 60′", "Ampliar su red; carrera sin tocar sucesión", "“¿Qué de tu carrera quieres trabajar aquí?”", "Una relación de desarrollo nueva o reactivada"),
    (9, "Encuentro de 90 min", "S12 · 90′", "Ver qué ya es hábito y pasarle la conducción", "“Tú llevas el marcador hoy.”", "Él conduce el marcador y el cierre del encuentro"),
    (10, "Autonomía", "S13 · 60′", "Él conduce la sesión; usted acompaña", "“¿Qué te dirías tú?”", "Plan formulado sin preguntas guía suyas"),
    (11, "Preparar el cierre", "S14 · 60′", "Cómo se sostiene lo ganado sin la estructura", "“¿Qué retroalimentación te das tú primero?”", "Plan para sostenerlo, escrito"),
    (12, "Evaluate", "S15 · 90′ + medición", "Medir, cerrar sin graduación y decidir qué sigue", "“¿Qué se volvió hábito y qué sigue?”", "Informe de una página; decisión sobre lo que sigue"),
    (15, "Seguimiento", "45′ + medición", "Ver qué se sostuvo sin la estructura", "“¿Qué se sostuvo, qué se cayó y qué necesita el entorno?”", "Caídas identificadas, con un ajuste del entorno"),
]


def fila_mes(m):
    n, fase, enc, foco, pq, se = m
    cl = "quin" if n <= 3 else ("rev" if n in (6, 9, 12) else ("seg" if n == 15 else ""))
    return (f'<tr class="m-{cl}"><td class="t-n">{n}</td><td><b>{fase}</b><small>{enc}</small></td>'
            f'<td>{foco}</td><td class="t-pq">{pq}</td><td>{se}</td></tr>')


pag("mes", f'''
<section class="pag">
  {cornisa("Parte 3 · Mes a mes")}
  <h2 class="titular">Mes a mes: un foco, una pregunta y una señal de que avanza</h2>
  <figure class="ex" style="margin-top:.04in"><figcaption class="ex-cab"><span>Figura 14</span><b>El año, mes a mes</b></figcaption>
  <table class="tabla-mes">
    <thead><tr><th>Mes</th><th>Fase y encuentro</th><th>Foco del mes</th><th>Pregunta del mes</th><th>Señal de avance</th></tr></thead>
    <tbody>{"".join(fila_mes(m) for m in meses)}</tbody>
  </table>
  <div class="leyenda-mes"><span class="lm lm-quin"></span>Cada dos semanas (mínimo 5 de 6 sesiones) <span class="lm lm-rev"></span>Encuentro de 90 minutos, con conversación de la persona de confianza <span class="lm lm-seg"></span>Seguimiento</div>
  <p class="ex-pie"><b>Fuente:</b> modelo Mentoría Desde Adentro v3. <b>Nota:</b> meses 4 a 12, a mitad de mes, él envía una línea (“Plan: hecho / a medias / no. Obstáculo: … Ajuste: …”) y usted responde en 5 minutos con una pregunta o un reconocimiento. Desde el mes 9, el apoyo se retira: él conduce, usted pregunta más, aconseja menos y no se aleja. El paso a paso de cada sesión está en la Parte 4.</p></figure>
</section>''')

# =========================================================================== CUANDO SE COMPLICA
COMPLICA_1 = [
    ("Con la agenda", [
        ("Tiene una semana de crisis: junta extraordinaria, resultados, un viaje largo.", "Haga una sesión corta de 30 minutos por video, o por teléfono si no hay otra: marcador, su tema y su plan. El desacuerdo va por escrito.", "“Esta semana tengo 30 minutos. Hagamos tu marcador, tu tema y tu plan; lo demás lo escribimos.”"),
        ("No le cabe ni la sesión corta.", "Muévala dentro de los 10 días hábiles siguientes, con fecha nueva desde ya. Moverla no cuenta como cancelación.", "“No alcanzo el jueves. No la cancelo: la paso al martes 14 a las 7:30. ¿Te sirve?”"),
        ("Está de viaje y la sesión le cae de madrugada o de noche.", "Nadie hace una sesión de desarrollo medio dormido. Muévala a un horario razonable para los dos, entre 7:00 y 20:00.", "“Para mí serían las 5:30. Te propongo el viernes a las 8 de tu hora.”"),
        ("Varias semanas seguidas no hay cómo.", "Declare una pausa de máximo 6 semanas (hasta dos en el año). Se retoma donde iban: las fechas se corren, nada empieza de cero.", "“Paremos seis semanas y retomamos el 3 de marzo, justo donde íbamos.”"),
        ("Sabe desde el principio que 15 bloques no le caben.", "Elija en el mes 1 la versión compacta: una conversación al mes desde el inicio, 12 en el año. Se pierde intensidad al principio, no el año.", "“Este año lo haremos una vez al mes, desde ya. Las fechas ya están en tu calendario.”"),
    ]),
    ("En la conversación", [
        ("Él llega sin tema.", "No ponga usted el tema ni lo llene con asuntos de resultados. Ayúdelo a encontrar el suyo.", "“¿Qué situación de esta semana te gustaría haber manejado distinto?”"),
        ("Él no hizo su plan.", "No lo regañe ni lo pase por alto. Pregunte qué lo impidió y ajústelo a una versión más pequeña.", "“¿Qué se atravesó? ¿Qué versión más pequeña sí harías esta semana?”"),
        ("Él la critica a usted.", "Agradezca, pregunte por un ejemplo, no se defienda. Si algo cambia, cuénteselo después.", "“Gracias. No lo había visto. ¿Me das el ejemplo más reciente?”"),
        ("Él dice “paso” en el espacio de desacuerdo.", "Acéptelo sin insistir. Es una salida del diseño, no una falta.", "“Perfecto, gracias.”"),
        ("Usted siente el impulso de dar la solución.", "Haga primero dos preguntas. Si aun así sirve, cuente un caso propio en 3 minutos, no una orden.", "“¿Qué opciones ves? ¿Qué te frena?” … “Te cuento algo que me pasó…”"),
    ]),
]
COMPLICA_2 = [
    ("Con el doble rol", [
        ("Aparece un tema de desempeño en la conversación.", "Solo pasa a gestión si ya existía en un dato de gestión anterior. Nombre la fuente, pida acuerdo y trátelo en su reunión de gestión. Si no están de acuerdo, decide la persona de confianza.", "“Esto ya está en el informe del trimestre. Lo vemos el martes en gestión; si no estás de acuerdo, lo consultamos con [persona de confianza].”"),
        ("Él le cuenta un error propio.", "Es verde: se trabaja como desarrollo y no se usa en su contra.", "“Gracias por contármelo. ¿Qué harías distinto la próxima vez?”"),
        ("En el mes 3 o 6 él prefiere a su segundo líder, o pausar.", "Agradezca y no pregunte por qué. Él sigue dentro del modelo.", "“Gracias por decidirlo. Sigues en el programa y cuentas conmigo.”"),
        ("Él pregunta si lo está preparando para su cargo.", "Responda con claridad: no. La sucesión la decide la junta por otro proceso y sin nada de lo que hablan aquí.", "“No. Esto desarrolla conductas; la sucesión va por otro camino. ¿Qué de tu carrera quieres trabajar aquí?”"),
    ]),
    ("Con el equipo y la junta", [
        ("El comité pregunta “¿por qué él?”.", "Explique qué es, qué no es, cómo se eligió (nunca por potencial) y qué sigue para los demás, con fecha.", "“Es el primer uso de un modelo que vamos a extender. No es una designación. En el mes 13 empieza la siguiente persona.”"),
        ("Se abre una sucesión con él como candidato.", "La mentoría sigue. La persona de confianza informa a la junta y usted declara por escrito que no usa nada de la mentoría. Él puede pausar sin costo.", "“Seguimos igual. Ya dejé por escrito ante la junta que nada de esto entra en esa decisión.”"),
    ]),
    ("Temas que no son suyos", [
        ("Aparece un tema de salud mental o una crisis personal.", "No intente resolverlo. Escuche, diga que no es su papel y ofrezca los canales profesionales. Si hay riesgo para la vida, active la ruta de emergencia de inmediato.", "“Esto es importante y no soy la persona indicada para ayudarte con ello. ¿Te conecto hoy con [programa de bienestar]?”"),
        ("Él cuenta algo ilegal, de acoso o de riesgo grave que sigue pasando.", "Es un límite de la confidencialidad: active el canal formal y avísele antes de hacerlo.", "“Esto lo tengo que llevar a [cumplimiento]. Te lo digo antes de hacerlo.”"),
    ]),
]


def tabla_si(grupos):
    filas = []
    for g, items in grupos:
        filas.append(f'<tr class="grupo"><td colspan="3">{g}</td></tr>')
        filas += [f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in items]
    return f'<table class="si"><thead><tr><th>Si pasa esto</th><th>Haga esto</th><th>Diga esto</th></tr></thead><tbody>{"".join(filas)}</tbody></table>'


pag("complica1", f'''
<section class="pag">
  {cornisa("Parte 3 · Cuando se complica")}
  <h2 class="titular">Cuando se complica, la sesión se mueve o se acorta, pero nunca se pierde el hilo</h2>
  <p class="entradilla">Lo que daña una mentoría no es una sesión corta: es que la relación se rompa en silencio. Para cada situación difícil, el modelo tiene una respuesta y unas palabras.</p>
  {tabla_si(COMPLICA_1)}
</section>''')

pag("complica2", f'''
<section class="pag">
  {cornisa("Parte 3 · Cuando se complica")}
  <h2 class="titular titular--sm">Cuando el tema toca la evaluación, la sucesión o algo que no es suyo</h2>
  {tabla_si(COMPLICA_2)}
  <div class="complica-pie">
    <aside class="lateral lateral--noche minimos">
      <p class="kicker">Para contar el año como completo</p>
      <ul>
        <li>Casi todas las conversaciones hechas (al menos 12 de 15) y la mayoría completas, no cortas.</li>
        <li>El arranque intacto: al menos 5 de las 6 primeras.</li>
        <li>Los encuentros de los meses 6 y 12, siempre completos.</li>
        <li>Ningún hueco de más de 6 semanas.</li>
        <li>Las mediciones de inicio, mitad y cierre.</li>
      </ul>
      <p class="lat-pie">Si no se cumple, el año se declara pausado y se retoma donde iba. No es un fracaso de nadie.</p>
    </aside>
    <aside class="lateral lateral--alerta nunca">
      <p class="kicker">Lo que nunca hace</p>
      <ul>
        <li>Usar lo que oye para evaluar, ascender, retirar o escoger sucesor.</li>
        <li>Pasar a desempeño algo que él trajo como desarrollo.</li>
        <li>Preguntar por qué declinó, cambió de mentor o pausó.</li>
        <li>Insinuar algo sobre cargos.</li>
        <li>Pedirle que forme a su equipo: eso lo decide él.</li>
      </ul>
    </aside>
  </div>
</section>''')

# =========================================================================== MEDIR Y CERRAR
pag("medir", f'''
<section class="pag">
  {cornisa("Parte 3 · Medir, cerrar y formar a otros")}
  <h2 class="titular">Se mide para aprender, se cierra sin aplausos y él decide si forma a otros</h2>
  <div class="momentos">
    <div><b>1</b><span>Línea base</span><p>antes de su formación</p></div>
    <div><b>6</b><span>Mitad</span><p>cuestionario y observadores</p></div>
    <div><b>12</b><span>Cierre</span><p>informe de una página</p></div>
    <div><b>15</b><span>Seguimiento</span><p>qué se sostuvo</p></div>
  </div>
  {fig(15, "Qué se mide y quién lo ve", '''
  <table class="tabla-medicion tabla-med-10">
    <thead><tr><th>Qué se mide</th><th>Cómo</th><th>Quién lo ve</th></tr></thead>
    <tbody>
      <tr><th>Que el año se cumpla</th><td>Sesiones hechas, cortas o virtuales; mínimos cumplidos; sus módulos</td><td>Usted; la junta, en resumen</td></tr>
      <tr><th>Cómo mentorea usted</th><td>Lista de cinco puntos, sí o no, y la retroalimentación que él quiera darle</td><td>Solo usted</td></tr>
      <tr><th>Las dos conductas de él</th><td>Dos observadores que él escoge, escala de 1 a 5</td><td>Solo él; decide qué comparte</td></tr>
      <tr><th>Relación, seguridad, confianza en sí mismo, compromiso</th><td>Un cuestionario de 15 minutos, en su propio dispositivo</td><td>Solo él</td></tr>
      <tr><th>Su agenda</th><td>Horas semanales en temas operativos que podría delegar</td><td>Usted; la junta si usted quiere</td></tr>
    </tbody>
  </table>''', "modelo Mentoría Desde Adentro v3, medición",
  f"con una sola persona no se puede probar qué causó un cambio: es un estudio de caso para aprender. La señal de cambio que se busca es medio punto en la escala de 1 a 5, sostenido en el mes 15 y visto por al menos un observador ({CRIT}). Los cambios de conducta de los líderes se notaron sobre todo según sus colaboradores (Larsson et al., 2016).")}
  <div class="dos" style="margin-top:.1in">
    <div><h3 style="margin-top:0">El cierre del mes 12: sin graduación</h3>
      <p style="font-size:8.8pt">Usted reconoce en privado conductas, no rasgos, y cuenta qué cambió usted por lo que él le dijo en el año. Él revisa qué se volvió hábito. Deciden qué sigue: cerrar, verse cada trimestre si los dos quieren, o que él forme a otros. El informe de una página dice qué funcionó, qué costó y qué ajustar; los datos de él, solo con su permiso escrito.</p></div>
    <div class="cascada-10" style="margin:0;display:block">
      <p class="kicker">Formar a otros · una hipótesis</p><h4>Desde el mes 7, él puede formar a otros si lo decide él, no usted</h4>
      <p style="margin-top:.06in">Se abre en el encuentro del mes 6 si el año va al día, no hay reclamos ante la persona de confianza y su tiempo se reconoce como trabajo: hasta 2 personas, en versión corta. Un programa de 8 meses mejoró el sentido del trabajo también en los equipos de los mentorados (Farago, 2018, tesis): no se promete.</p></div>
  </div>
  <figure class="cita-cuento" style="margin-top:.22in"><blockquote>{cita_cuento(7)}</blockquote><figcaption>El café que se enfría · el cuento del modelo, capítulo 7: lo que quedó después de doce meses</figcaption></figure>
</section>''')

pag("semana", f'''
<section class="pag">
  {cornisa("Parte 3 · Su primera semana")}
  <h2 class="titular">Su primera semana: siete casillas antes de la primera conversación</h2>
  <div class="reticula">
    <div class="s7">
      <ul class="check check-10">
        <li><b>Defina a la persona de confianza</b> (de Talento Humano, fuera de la línea de él y sin voto en su evaluación) y a <b>quien guarda los registros</b>. Un arranque de 30 minutos con los dos.</li>
        <li><b>Firme la política de una página:</b> lo que se separa de la evaluación y la consecuencia si se incumple.</li>
        <li><b>Elija versión:</b> completa (15 conversaciones) o compacta (12, una al mes).</li>
        <li><b>La persona de confianza invita</b> a su directivo con tres opciones: con usted, con un segundo líder o este año no. Usted conoce la respuesta, nunca los motivos.</li>
        <li><b>Él responde la línea base</b> (15 minutos), antes de su formación.</li>
        <li><b>Cree el calendario del año</b> con quien maneja su agenda: las 15 sesiones, el mes 15 y las 4 conversaciones de la persona de confianza, cruzadas con juntas, resultados y viajes.</li>
        <li><b>Agende su primer módulo</b> (2 horas, con un par de práctica), el <b>anuncio al comité</b> (15 minutos) y la <b>sesión 1</b>, presencial si coinciden.</li>
      </ul>
    </div>
    <div class="s5">
      <aside class="lateral lateral--alerta">
        <p class="kicker">No empiece si…</p>
        <ul>
          <li>Una sucesión con él como candidato se decide en los próximos 3 meses.</li>
          <li>Hay una reestructuración, venta o fusión que pueda afectar su cargo.</li>
          <li>No hay una persona de confianza fuera de la línea de él.</li>
          <li>Hay un conflicto grave y abierto entre ustedes.</li>
          <li>No puede reservar ni la versión compacta.</li>
        </ul>
      </aside>
      <div class="callout"><p><b>El anuncio al comité, en cuatro frases.</b> Qué es: el primer uso de un modelo de desarrollo que la empresa probará y extenderá. Qué no es: ni designación ni evaluación de potencial. Cómo se eligió. Qué sigue para los demás, con fecha.</p></div>
    </div>
  </div>
  <figure class="cita-cuento" style="margin-top:.24in"><blockquote>{cita_cuento(2)}</blockquote><figcaption>El café que se enfría · el cuento del modelo, capítulo 2, mes 1</figcaption></figure>
</section>''')

# =========================================================================== PARTE IV · GUÍA
pag("ap4", apertura("4", "crema", "Parte 4 · Paso a paso de cada sesión",
    "Quince sesiones, cuatro encuentros de 90 minutos y un seguimiento, listos para usar",
    "Cada ficha dice para qué es la sesión, qué hacer antes, el guion con minutos, preguntas textuales, un ejemplo de cómo suena y la tarea de él.",
    [("S1–S6", "Meses 1 a 3: cada dos semanas"), ("S7–S15", "Meses 4 a 12: una al mes"),
     ("45′", "Mes 15: el seguimiento"), ("+", "La línea de mitad de mes y la conversación de la persona de confianza")], (1, 15)))

LEY = ('<div class="leyenda-fi"><span><i style="background:#101A3F"></i>Marcador</span><span><i style="background:#C4580A"></i>Tema del directivo</span>'
       '<span><i style="background:#F9AA05"></i>Ensayo</span><span><i style="background:#0F8E7C"></i>Desacuerdo</span><span><i style="background:#1A2E6E"></i>Cierre</span>'
       '<span><i style="background:#5d6278"></i>Datos y ajuste (90 min)</span></div>')
grupos = [FICHAS[0:3], FICHAS[3:6], FICHAS[6:9], FICHAS[9:12], FICHAS[12:15], [FICHAS[15]] + EXTRAS]
for i, g in enumerate(grupos, 1):
    cab = (LEY if i == 1 else "")
    pag(f"guia{i}", f'''
<section class="pag">
  {cornisa("Parte 4 · Paso a paso de cada sesión")}
  {cab}
  {"".join(ficha_html(f) for f in g)}
</section>''')

# =========================================================================== REFERENCIAS Y CIERRE
pag("refs", f'''
<section class="pag refs-pag">
  {cornisa("Referencias")}
  <h2 class="titular titular--sm">Referencias</h2>
  <p class="refs-cab"><b>APA 7.</b> Tomadas de la matriz de evidencia de Inside (189 fuentes verificadas en resumen o metadatos). Lo marcado como criterio Inside es diseño propio que el primer uso pone a prueba. El cuento citado, <i>El café que se enfría</i>, es ficción.</p>
  <div class="refs-v2">{{REFS}}</div>
</section>''')

# =========================================================================== NOTA DE CIERRE FIRMADA
pag("firma", f'''
<section class="sangre firma-pag">
  <div class="fp-arte" aria-hidden="true"><svg viewBox="0 0 816 1056">{A.anillos(0, 1056, 20, 26, tema="claro", op=.55, acento="#C4580A", gruesos="#F27405", nucleo=False)}</svg></div>
  <header class="fp-cab"><img src="{{{{LOGO}}}}" alt="Inside Consulting"><span>Nota de cierre</span></header>
  <div class="fp-cuerpo">
    <span class="fp-comilla" aria-hidden="true">“</span>
    <!-- NOTA_FIRMA -->
    <div class="fp-nota">
      <p>Le escribo a una CEO que quiere desarrollar a alguien de su equipo sin dejarlo a la buena voluntad. La evidencia dice que la mentoría que cambia a una persona depende del diseño. El de este modelo cabe en pocas reglas: él pone la agenda, usted pregunta antes de aconsejar, cada encuentro termina en un plan escrito y la sesión se mueve, pero no se cancela.</p>
      <p>Nada de eso exige un consultor; exige constancia durante un año. Una persona a la vez, desde adentro.</p>
    </div>
    <!-- /NOTA_FIRMA -->
    <div class="fp-firma">
      <p class="fp-nombre">Camilo Rico</p>
      <div class="fp-trazo">{A.firma_trazo()}</div>
      <p class="fp-cargo">Director General · Inside Consulting</p>
      <p class="fp-correo">camilo.rico@insideconsulting.co</p>
    </div>
  </div>
</section>''')

# =========================================================================== CONTRAPORTADA
pag("contra", f'''
<section class="contraportada contra-v3">
  <div class="cv3-arte" aria-hidden="true"><svg viewBox="0 0 816 1056">{A.anillos(408, 390, 20, 23, op=.95)}</svg></div>
  <div class="cv3-centro">
    <img class="cv3-logo" src="{{{{LOGO_BLANCO}}}}" alt="Inside Consulting">
    <p class="cv3-lema">Hackeamos la cultura desde adentro</p>
    <p class="cv3-modelo">Mentoría Desde Adentro · Modelo de consultoría Inside Consulting</p>
  </div>
  <footer class="cv3-pie">
    <span>Edición privada · diciembre 2026 · Preparado exclusivamente para CEOs</span>
    <span class="cv3-firma"><b>Camilo Rico</b> · Director General · camilo.rico@insideconsulting.co</span>
  </footer>
</section>''')


# =========================================================================== citas y referencias
CLAVES = {
    "Allen et al., 2004": "M028", "Ibarra et al., 2010": "M101", "Choi et al., 2023": "M003",
    "Ragins y Cotton, 1999": "M123", "Crystello Junior, 2024": "M031", "Eby et al., 2013": "M014",
    "Gollwitzer y Sheeran, 2006": "M025", "Epton et al., 2017": "M008", "Kluger y DeNisi, 1996": "M030",
    "Theeboom et al., 2014": "M013", "Brooks et al., 2018": "M036", "Cai y Szeidl, 2017": "M042",
    "Taylor et al., 2005": "M026", "Woo, 2017": "M076", "Larsson et al., 2016": "M055", "Farago, 2018": "M039",
    "Kram, 1985": "M186", "Jones et al., 2016": "M011", "Carter y Youssef-Morgan, 2019": "M052",
    "Fowler et al., 2019": "M035", "Lapointe y Vandenberghe, 2017": "M054", "Deng et al., 2024": "M050",
    "Lunsford et al., 2025": "M133", "Chen et al., 2014": "M087", "Moore y Wang, 2017": "M072",
    "St-Jean y Tremblay, 2020": "M051", "Eby et al., 2015": "M056", "Dickson et al., 2013": "M017",
    "Green y Bauer, 1995": "M062", "Ghosh y Reio, 2013": "M015", "Pfund et al., 2014": "M045",
    "Higgins y Thomas, 2001": "M061", "Ericsson et al., 1993": "M128", "Martin Kommer, 2018": "M038",
}
MANUALES = {
    "M015": 'Ghosh, R., &amp; Reio, T. G. (2013). Career benefits associated with mentoring for mentors: A meta-analysis. <i>Journal of Vocational Behavior, 83</i>(1), 106–116. https://doi.org/10.1016/j.jvb.2013.03.011',
    "M013": 'Theeboom, T., Beersma, B., &amp; Van Vianen, A. E. M. (2014). Does coaching work? A meta-analysis on the effects of coaching on individual level outcomes in an organizational context. <i>The Journal of Positive Psychology, 9</i>(1), 1–18. https://doi.org/10.1080/17439760.2013.837499',
    "M039": 'Farago, P. (2018). <i>Caring for caregivers: Mentoring and its effects on affective and behavioral outcomes</i> [Tesis doctoral, Clemson University]. https://tigerprints.clemson.edu/cgi/viewcontent.cgi?article=3226&amp;context=all_dissertations',
    "M055": 'Larsson, G., Sandahl, C., Söderhjelm, T. M., Sjøvold, E., &amp; Zander, A. (2016). Leadership behavior changes following a theory-based leadership development intervention: A longitudinal study of subordinates’ and leaders’ evaluations. <i>Scandinavian Journal of Psychology, 58</i>(1), 62–68. https://doi.org/10.1111/sjop.12337',
}


def matriz():
    ws = openpyxl.load_workbook(RAIZ / "investigacion/matriz_evidencia.xlsx", read_only=True)["Matriz"]
    return {r[0]: r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}


def refs_dossier():
    s = (RAIZ / "entregables/dossier.html").read_text(encoding="utf-8")
    bloque = s[s.find("Anexo B. Referencias"):]
    out = {}
    for p in re.findall(r"<p>(.*?)</p>", bloque, flags=re.S):
        m = re.search(r'href="([^"]+)"', p)
        if m:
            out[m.group(1).lower()] = re.sub(r"</?a[^>]*>", "", p.replace("&amp;amp;", "&amp;"))
    return out


def referencias_html(ids):
    M, D = matriz(), refs_dossier()
    items = []
    for k in sorted(set(ids)):
        r = M[k]
        doi = (r[2] or "").lower()
        if k in MANUALES:
            items.append(MANUALES[k])
        elif doi in D:
            items.append(D[doi])
        else:
            items.append(f'{html.escape(r[1])} {html.escape(r[2] or "")}')
            print("  referencia sin formato del dossier:", k)
    items.sort(key=lambda t: re.sub(r"<[^>]+>", "", t).lower())
    return "".join(f"<p>{t}</p>" for t in items)


def _sin_tildes(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()


def verificar_citas(texto):
    """Toda cita (Autor, año) debe estar en CLAVES y cuadrar con la matriz (apellido y año)."""
    M = matriz()
    pat = re.compile(r"([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÑáéíóúñü\-]+(?: Junior| Kommer)?(?: et al\.| y [A-ZÁÉÍÓÚ][A-Za-zÁÉÍÓÚáéíóúñ\-]+)?), (\d{4})")
    halladas = set(f"{a}, {y}" for a, y in pat.findall(texto))
    problemas = []
    for c in sorted(halladas):
        if c not in CLAVES:
            problemas.append(f"SIN CLAVE EN LA MATRIZ: {c}")
            continue
        r = M[CLAVES[c]]
        ape = c.split(",")[0].split(" et al.")[0].split(" y ")[0].replace("Crystello Junior", "Crystello").replace("Martin Kommer", "Kommer")
        if _sin_tildes(ape) not in _sin_tildes(r[1]) or str(r[4]) != c[-4:]:
            problemas.append(f"NO CUADRA: {c} vs {CLAVES[c]} {r[1][:60]} {r[4]}")
    return halladas, problemas, set(CLAVES) - halladas


PROHIBIDAS = ["2,3", "2,2", "2,05", "5,3", "27,9", "28,8", "garante", "custodio", "segundo desarrollador",
              "se estira", "se encoge", "encaje", "P1", "P2", "díada", "Díada"]


def construir():
    claves = [k for k, _ in PAGINAS]
    doc = "\n".join(h for _, h in PAGINAS)
    for k in claves:
        doc = doc.replace("{P:" + k + "}", f"{claves.index(k) + 1:02d}")
    assert "{P:" not in doc, re.findall(r"\{P:\w+\}", doc)
    texto = html.unescape(re.sub(r"<[^>]+>", " ", doc))
    for p in PROHIBIDAS:
        m = re.search(r"(?<![\d,\w])" + re.escape(p) + r"(?![\d\w])", texto)
        if m:
            raise SystemExit(f"Texto prohibido en el informe: {p!r} · …{texto[max(0, m.start()-80):m.start()+40]}…")
    halladas, problemas, no_usadas = verificar_citas(texto)
    if problemas:
        raise SystemExit("Citas con problemas:\n" + "\n".join(problemas))
    if no_usadas:
        print("Aviso: claves sin cita en el texto:", sorted(no_usadas))
    doc = doc.replace("{REFS}", referencias_html(CLAVES[c] for c in halladas))
    css = "".join((AQUI / f).read_text(encoding="utf-8") for f in ("base_dossier.css", "capa_v1.css", "capa_v2.css", "capa_v3.css"))
    out = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Mentoría Desde Adentro · Informe para CEOs v3 · Inside Consulting</title>
<link rel="stylesheet" href="editorial_inside.css">
<style>
{css}
</style>
</head>
<body>
{doc}
</body>
</html>'''
    HTML_OUT.write_text(out, encoding="utf-8")
    print(f"páginas previstas: {len(PAGINAS)} · citas verificadas: {len(halladas)} · referencias: {len(set(CLAVES[c] for c in halladas))}")


def mapa_partes():
    """Folio -> parte (1 a 4) para las pestañas del margen. Referencias ocupa 2 páginas."""
    folio, parte, out = 0, None, {}
    for k, _ in PAGINAS:
        if k.startswith("ap") and k[2:].isdigit():
            parte = k[2:]
        if k == "refs":
            parte = None
        for _ in range(2 if k == "refs" else 1):
            folio += 1
            if parte:
                out[str(folio)] = parte
    return out


def render():
    import json
    r = subprocess.run(["python3", str(AQUI / "render_v3.py"), str(HTML_OUT), str(PDF_OUT), "--pie", PIE,
                        "--partes", json.dumps(mapa_partes())], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(r.stderr[-1500:])
    print(r.stdout.strip())


def optimizar():
    antes = PDF_OUT.stat().st_size
    w = PdfWriter(clone_from=str(PDF_OUT))
    for p in w.pages:
        p.compress_content_streams()
    w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    tmp = PDF_OUT.with_suffix(".tmp.pdf")
    with open(tmp, "wb") as f:
        w.write(f)
    tmp.replace(PDF_OUT)
    n = len(PdfReader(str(PDF_OUT)).pages)
    print(f"PDF: {n} páginas · {antes/1024:.0f} KB -> {PDF_OUT.stat().st_size/1024:.0f} KB")
    if n != len(PAGINAS) + 1:  # Referencias ocupa 2 páginas
        print(f"ATENCIÓN: se esperaban {len(PAGINAS) + 1} páginas (alguna sección se desborda)")


if __name__ == "__main__":
    construir()
    if "--solo-html" not in sys.argv:
        render()
        optimizar()
