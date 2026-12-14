import sys, re
from pathlib import Path
sys.path.insert(0, "/tmp/claude-0/s/000075456511/scratchpad")
sys.path.insert(0, "/home/user/Alfa/skills/inside-disenador-editorial/scripts")
import svgs as S
import cuento_a_html as C

RAIZ = Path("/home/user/Alfa")
DIR = RAIZ / "entregables/dossier_ceo"
CAPS = {c["num"]: c for c in C.capitulos((DIR / "cuento.md").read_text(encoding="utf-8")) if c["num"]}
SESENTA = [c for c in C.capitulos((DIR / "cuento.md").read_text(encoding="utf-8")) if not c["num"]][0]
CITAS = C.citas((DIR / "cuento_citas.md").read_text(encoding="utf-8"))


def tipo(t):
    """comillas tipográficas para la composición (no cambia el texto)"""
    t = re.sub(r'"(?=\w|¿|¡)', "“", t)
    return t.replace('"', "”")


def cita_html(n):
    return f"<!-- CUENTO_CITA_{n} -->{C._inline(tipo(CITAS[n-1]))}<!-- /CUENTO_CITA_{n} -->"


def cap_html(n):
    cap = dict(CAPS[n])
    cap["parrafos"] = [tipo(p) for p in cap["parrafos"]]
    cap["titulo"] = tipo(cap["titulo"])
    return f"<!-- CUENTO_CAP_{n} -->{C.capitulo_html(cap)}<!-- /CUENTO_CAP_{n} -->"


PARTES = {
    1: ("Por qué hacerlo", "noche", (1, 1), "La mentoría bien diseñada se asocia con más compromiso y permanencia. Lo que se pierde, cuando falla, es la continuidad."),
    2: ("El modelo y el arranque", "navy", (1, 1), "Siete principios, cuatro fases, cinco roles y unas 2,3 horas al mes. Las dos primeras semanas deciden si el año cabe en su agenda."),
    3: ("La conversación", "naranja", (1, 2), "Sesenta minutos, cinco bloques y un plan si-entonces al salir. La forma fija le ahorra preparación; el tema siempre lo trae él."),
    4: ("El año", "teal", (3, 5), "Quincenal mientras se construye, mensual mientras se practica, revisiones de 90 minutos en los meses 3, 6 y 9."),
    5: ("Cuando se complica", "noche", (6, 6), "Jefa y mentora a la vez, la frontera con la sucesión, la semana roja. El modelo se estira antes de romperse."),
    6: ("Soltar el control", "crema", (7, 11), "Desde el mes 9, él conduce. Usted pregunta más, aconseja menos y no se aleja. La cascada, si llega, la decide él."),
    7: ("Cerrar y medir con honestidad", "amarillo", (12, 15), "Un cierre sin graduación, un seguimiento en el mes 15 y una medición que no finge certezas que una sola díada no puede dar."),
}


def apertura(n):
    titulo, tema, enc, bajada = PARTES[n]
    cap = CAPS[n]
    claro = tema in ("crema", "amarillo")
    logo = "{{LOGO}}" if claro else "{{LOGO_BLANCO}}"
    return f'''
<section class="apertura apertura--{tema}">
  <div class="ap-num">0{n}</div>
  <div class="ap-relato"><span>Capítulo {n} del cuento · {C._inline(tipo(cap["titulo"]))}</span><span>{C._inline(cap["momento"])}</span></div>
  <blockquote class="ap-cita">{cita_html(n)}</blockquote>
  <div class="ap-partitura">{S.partitura(816, 120, "claro" if claro else "oscuro", enc, x0=72, x1=744, y=50, nota=S.NOCHE if tema in ("naranja", "amarillo") else None)}</div>
  <div class="ap-texto">
    <p class="kicker">Parte {n} de 7</p>
    <h2>{titulo}</h2>
    <p class="ap-bajada">{bajada}</p>
  </div>
  <div class="ap-pie"><img src="{logo}" alt="Inside Consulting"><span>Mentoría Desde Adentro · Dossier para la CEO</span></div>
</section>'''


def relato(n, extra=""):
    return f'''
<section class="pag pag-relato">
  <div class="cornisa"><b>0{n}</b> {PARTES[n][0]} · el cuento</div>
  {cap_html(n)}
  {extra}
</section>'''


def cornisa(n, t=None):
    return f'<div class="cornisa"><b>0{n}</b> {t or PARTES[n][0]}</div>'


def ev(t):
    return f'<span class="ev">{t}</span>'


CRIT = '<span class="crit">criterio Inside</span>'

# ---------------------------------------------------------------- PORTADA
portada = f'''
<section class="portada-editorial portada-ceo">
  <div class="pe-arte" aria-hidden="true">
    <svg viewBox="0 0 816 1056" preserveAspectRatio="xMidYMid slice">
      <circle cx="700" cy="250" r="300" fill="#1A2E6E" fill-opacity=".55"/>
      <circle cx="700" cy="250" r="380" fill="none" stroke="#fff" stroke-opacity=".07"/>
      <circle cx="700" cy="250" r="460" fill="none" stroke="#fff" stroke-opacity=".05"/>
    </svg>
  </div>
  <header class="pe-cabecera">
    <img class="logo" src="{{{{LOGO_BLANCO}}}}" alt="Inside Consulting">
    <span class="pe-edicion">Dossier para la CEO<br>Edición privada · Diciembre de 2026</span>
  </header>
  <div class="pe-partitura">{S.partitura(816, 200, "oscuro", None, x0=60, x1=756, y=96, notas_r=1.25)}
    <p class="pe-leyenda">El año en una línea: 6 conversaciones quincenales, 9 mensuales, revisiones de 90 minutos en los meses 3, 6, 9 y 12, y un seguimiento en el mes 15.</p>
  </div>
  <div class="pe-cuerpo">
    <p class="kicker">Mentoría Desde Adentro · Modelo de desarrollo directivo del CEO</p>
    <h1>Un año para desarrollar a <em>una persona</em> de su equipo</h1>
    <p class="pe-bajada">Qué hacer, cómo y de qué manera conducir doce meses de mentoría sin consultor: la evidencia, el método mes a mes, las conversaciones difíciles y las herramientas listas para usar. Con un cuento que recorre el año.</p>
  </div>
  <footer class="pe-pie"><span>Preparado para la Presidencia</span><span class="lema">Hackeamos la cultura desde adentro</span></footer>
</section>'''

# ---------------------------------------------------------------- SUMARIO
sumario_items = [
    ("", "En una página", "lo que se le pide y lo que se gana", "p3"),
    ("01", "Por qué hacerlo", "El café siempre caliente", "p1"),
    ("02", "El modelo y el arranque", "Las tres puertas", "p2"),
    ("03", "La conversación", "Si pasa esto, entonces", "p3x"),
    ("04", "El año", "La línea que dice “no”", "p4"),
    ("05", "Cuando se complica", "Treinta minutos desde un aeropuerto", "p5"),
    ("06", "Soltar el control", "La mala noticia antes de que la pidan", "p6"),
    ("07", "Cerrar y medir con honestidad", "Sin aplausos", "p7"),
    ("", "Caja de herramientas", "seis fichas para recortar", "ph"),
    ("", "Referencias", "APA 7", "pr"),
]


def sumario():
    filas = "".join(
        f'<li><span class="su-n">{n}</span><span class="su-t">{t}<small>{"Cuento: " if n else ""}{s}</small></span><span class="su-p" data-folio="{k}">{{{{F_{k}}}}}</span></li>'
        for n, t, s, k in sumario_items)
    return f'''
<section class="pag">
  <div class="reticula">
    <div class="s7">
      <p class="kicker">Cómo usar este dossier</p>
      <h2 class="titular">Un cuento para sentir el año, un método para conducirlo</h2>
      <p class="entradilla">Este dossier le permite conducir sola, sin Inside, una mentoría de doce meses con una persona de su equipo directivo. Cada parte abre con un capítulo de <em>El café que se enfría</em>, la historia de una CEO y su vicepresidente durante ese año; después viene el cómo.</p>
      <p>Léalo completo una vez antes de empezar. Después vuelva a la Parte 4 cada mes y tenga a mano la Caja de herramientas. Frente al equipo, esto se llama <strong>sesión de desarrollo directivo</strong>. En el texto, “usted” es la CEO mentora y “él” es el directivo: el término es el rol, no el género. La pareja que forman se llama díada.</p>
      <ol class="sumario">{filas}</ol>
    </div>
    <div class="s5">
      <aside class="lateral lateral--noche leyenda-ev">
        <p class="kicker">Qué es evidencia y qué es criterio</p>
        <h4>Cada afirmación dice qué la sostiene</h4>
        <p>Las citas (Autor, año) remiten a una matriz de 189 fuentes verificadas. Los verbos siguen la fuerza del estudio:</p>
        <ul class="niveles">
          <li><b>N1</b> meta-análisis o revisión sistemática</li>
          <li><b>N2</b> experimento o cuasiexperimento</li>
          <li><b>N3</b> estudio longitudinal</li>
          <li><b>N4</b> estudio transversal</li>
          <li><b>N5</b> caso, estudio cualitativo o teoría</li>
        </ul>
        <p>“Mostró” o “aumentó” solo con N1–N2 y comparación; “se asocia” con N3–N4; “describe” o “sugiere” con N5.</p>
        <p><span class="crit crit--osc">criterio Inside</span> marca lo que no tiene evidencia en la matriz: duración, cadencia, garante, modo crisis. Es diseño que este primer uso pone a prueba.</p>
        <p class="nota-osc">Límite que se dice desde el inicio: ningún estudio observa a una CEO que mentorea a su directivo, y ninguno compara 12 meses con 6.</p>
      </aside>
      <aside class="sesenta">
        <p class="kicker">El cuento en 60 segundos</p>
        <!-- CUENTO_60S -->{"".join(f"<p>{C._inline(tipo(p))}</p>" for p in SESENTA["parrafos"])}<!-- /CUENTO_60S -->
      </aside>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- EN UNA PÁGINA
una_pagina = f'''
<section class="pag">
  <p class="kicker">En una página</p>
  <h2 class="titular">Un año, un directivo y 2,3 horas al mes: lo que se le pide y lo que se gana</h2>
  <p class="entradilla">Mentoría Desde Adentro es su forma de desarrollar a una persona de su equipo directivo durante 12 meses: 15 conversaciones de desarrollo, quincenales en los meses 1 a 3 y mensuales en los meses 4 a 12, separadas de la evaluación. Cada una termina en una conducta que él practica antes del siguiente encuentro. En el mes 15 hay un seguimiento. Funciona sin consultor.</p>
  <div class="cifras4">
    <div><b>12</b><span>meses</span><p>y un seguimiento de 45 minutos en el mes 15</p></div>
    <div><b>15</b><span>conversaciones</span><p>11 de 60 minutos y 4 de 90 (meses 3, 6, 9 y 12)</p></div>
    <div><b>2,3</b><span>horas al mes</span><p>unos 32 minutos por semana; 5,3 h en el mes 1, el más alto</p></div>
    <div><b>27,9</b><span>horas en el año</span><p>28,8 con el mes 15. Su directivo dedica unas 2,2 h al mes</p></div>
  </div>
  <p class="destacada">Lo difícil no son las horas, son los bloques: 15 sesiones, 1 seguimiento, 5 módulos cortos de formación (4 h), 4 conversaciones de 15 minutos con el garante y 9 respuestas de 5 minutos. Por eso el calendario completo se crea en el mes 1.</p>
  <div class="reticula">
    <div class="s4 gana"><h4>Lo que gana usted</h4><p>Practica, con método, dos hábitos que se notan en toda su agenda: preguntar antes de aconsejar y soltar el control. Se mide en una conducta suya: las horas semanales que dedica a temas operativos delegables.</p></div>
    <div class="s4 gana"><h4>Lo que gana su directivo</h4><p>Dos conductas foco practicadas en escenarios de dificultad creciente, una red de desarrollo más allá de usted y, al final, la capacidad de conducir su propio desarrollo. No se promete ascenso ni sucesión.</p></div>
    <div class="s4 gana"><h4>Lo que gana la empresa</h4><p>Un modelo de desarrollo directivo probado en casa, con datos propios, antes de extenderlo. En el mes 12, un informe de una página dice qué funcionó, qué costó y qué ajustar.</p></div>
  </div>
  <h3 class="h-reglas">Las cinco reglas de oro</h3>
  <ol class="reglas">
    <li><b>Él pone la agenda; usted pregunta dos veces antes de aconsejar.</b> En los primeros meses, el jefe con mucho poder tiende a decidir por el otro.</li>
    <li><b>Ningún encuentro termina sin un plan si-entonces escrito por él.</b> “Si pasa X, entonces haré Y, el día Z” (Gollwitzer y Sheeran, 2006).</li>
    <li><b>Lo que oye aquí nunca entra en evaluación, compensación ni sucesión.</b> Lo vigila un garante fuera de la línea, no su buena fe.</li>
    <li><b>La sesión se mueve; no se cancela.</b> Ventana de 10 días hábiles, 30 minutos en semana roja, virtual válida.</li>
    <li><b>Desde el mes 9, suelte el control sin alejarse.</b> Él conduce; usted pregunta más, aconseja menos y sostiene la cadencia hasta el cierre.</li>
  </ol>
</section>'''

# ---------------------------------------------------------------- PARTE 1
p1a = f'''
<section class="pag">
  {cornisa(1)}
  <p class="kicker">La evidencia en 30 segundos</p>
  <h2 class="titular">La mentoría ayuda poco a la carrera y mucho a la relación, y su forma importa más que su existencia</h2>
  <div class="reticula">
    <div class="s7">
      <p class="entradilla">Varios meta-análisis coinciden en la dirección del efecto: positiva y pequeña en lo objetivo, más consistente en lo actitudinal. El modelo toma de ahí sus prioridades: proteger la relación, terminar cada encuentro en conducta y no prometer lo que la evidencia no da.</p>
      <p>Los efectos sobre salario y ascensos son pequeños o inestables (Allen et al., 2004; Eby et al., 2008; Cheng et al., 2017), y la mentoría no es patrocinio: patrocinar implica abogar activamente por un ascenso (Ibarra et al., 2010). Lo actitudinal es más firme: compromiso, satisfacción y menor rotación (Cheng et al., 2017). En la organización, el resultado mejor respaldado es la retención: menor rotación real diez años después (Payne y Huffman, 2005) y un efecto mediano sobre la intención de irse (Choi et al., 2023).</p>
      <p>La formalidad, por sí sola, no basta. En estudios clásicos, los protegidos de mentoría formal no se diferenciaron de quienes no tuvieron mentor (Ragins y Cotton, 1999; Chao et al., 1992), mientras que programas formales con formación, duración definida y objetivos sí mostraron efectos (Fowler et al., 2019; Carter y Youssef-Morgan, 2019; Crystello Junior, 2024). La diferencia la explicarían la calidad de la relación y el diseño.</p>
    </div>
    <div class="s5">
      <div class="cifra-heroe"><span class="ch-num">.54</span><span class="ch-unidad">calidad de la relación</span><p class="ch-texto">Es el correlato más fuerte del capital social del mentorado (ρ = .54), por encima de cualquier otra variable del meta-análisis.</p><p class="ch-fuente">Eby et al., 2013 · N1</p></div>
      <div class="cifra-heroe cifra-heroe--sm"><span class="ch-num">0,414</span><span class="ch-unidad">sobre la intención de irse</span><p class="ch-texto">Efecto global mediano de la mentoría sobre la intención de rotación.</p><p class="ch-fuente">Choi et al., 2023 · N1</p></div>
    </div>
  </div>
  <div class="mecanismos">
    <div><b>d = 0,65</b><p>Los planes si-entonces mejoraron el logro de metas.</p><small>Gollwitzer y Sheeran, 2006 · N1</small></div>
    <div><b>d = 0,34</b><p>Fijar metas de conducta tiene un efecto pequeño y positivo.</p><small>Epton et al., 2017 · N1</small></div>
    <div><b>d = 0,41</b><p>La retroalimentación mejora el desempeño en promedio, pero más de un tercio de las intervenciones lo empeora cuando apunta a la persona.</p><small>Kluger y DeNisi, 1996 · N1</small></div>
    <div><b>g = 0,74</b><p>El coaching mostró su efecto más alto en autorregulación dirigida a metas.</p><small>Theeboom et al., 2014 · N1, comparador</small></div>
  </div>
  <p class="nota">Las cuatro cifras de la franja vienen de fuera de la mentoría (metas, retroalimentación, coaching) y se trasladan a cada encuentro. Son la parte más firme del modelo.</p>
</section>'''

p1b = f'''
<section class="pag">
  {cornisa(1)}
  <p class="kicker">Por qué doce meses, con honestidad</p>
  <h2 class="titular">Ningún estudio prueba que 12 meses rindan más que 6. Cuatro líneas de evidencia hacen razonable apostar por un año</h2>
  <p class="entradilla">La duración es una decisión de diseño de Inside. Lo que la sostiene no es una comparación directa, sino cuatro indicios que apuntan en la misma dirección.</p>
  <div class="cuatro-lineas">
    <div><span class="cl-n">1</span><h4>Lo que se pierde es la continuidad</h4><p>Los efectos se desvanecieron cuando se disolvieron las parejas (Brooks et al., 2018, N2, Kenia) y al terminar la relación en emprendedores con baja orientación al aprendizaje (St-Jean y Tremblay, 2020, N3, Quebec, condicional). Ambos se trasladan por analogía.</p></div>
    <div><span class="cl-n">2</span><h4>La frecuencia se asocia con el apoyo</h4><p>El apoyo psicosocial se asocia con la frecuencia de interacción (ρ = .25) y con el sentido de afiliación (ρ = .41) (Eby et al., 2013, N1). La frecuencia se asoció con más apoyo en mentoría mixta (Murphy, 2011, N4).</p></div>
    <div><span class="cl-n">3</span><h4>Hay programas de un año con comparación</h4><p>Una mentoría interna de 12 meses aumentó la productividad frente a no participantes (Crystello Junior, 2024, N2). Grupos de pares con reuniones mensuales durante un año aumentaron ingresos y puntaje de gestión, con efectos que persistieron (Cai y Szeidl, 2017, N2; son pares, no díadas). Una mentoría grupal de un año elevó la autoeficacia de carrera (Pololi et al., 2023, N2).</p></div>
    <div><span class="cl-n">4</span><h4>La conducta necesita tiempo para generalizarse</h4><p>El modelado conductual produce efectos estables o crecientes con práctica sobre escenarios propios y refuerzo del entorno (Taylor et al., 2005, N1); el desempeño experto se relaciona con la cantidad de práctica deliberada (Ericsson et al., 1993, N4). Un año da tiempo de practicar dos conductas en escenarios de dificultad creciente y de retirar el apoyo antes de cerrar.</p></div>
  </div>
  <div class="reticula">
    <div class="s7">
      <figure class="cita-gigante cita-gigante--sm"><span class="cg-comilla">“</span><blockquote>Lo que se promete es el proceso. Los resultados y la cascada son <em>hipótesis que se miden</em>.</blockquote><figcaption>La promesa del modelo</figcaption></figure>
      <p class="nota">Los CEO describen sus relaciones de mentoría como relaciones de largo plazo (Rosser, 2005, N5, 12 CEO): es contexto, no prueba.</p>
    </div>
    <div class="s5">
      <aside class="lateral">
        <p class="kicker">Lo que no se promete</p>
        <h4>Ni aumento, ni ascenso, ni sucesión</h4>
        <ul>
          <li>Los efectos objetivos de carrera son pequeños o inestables (Allen et al., 2004; Eby et al., 2008; Cheng et al., 2017).</li>
          <li>La mentoría no es patrocinio (Ibarra et al., 2010).</li>
          <li>No es coaching profesional: el meta-análisis de coaching excluye el coaching jefe-subordinado (Jones et al., 2016).</li>
        </ul>
        <p class="lat-pie"><b>Se mide como hipótesis:</b> compromiso e intención de permanencia, autoeficacia, seguridad psicológica en la relación y conductas foco vistas por otros.</p>
      </aside>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- PARTE 2
principios = [
    ("Intensidad al inicio, continuidad todo el año", "Quincenal mientras la relación y las conductas se construyen, mensual cuando la práctica tiene forma; en el último trimestre él toma el control."),
    ("Su tiempo es restricción dura", "El diseño cabe en su agenda real y se dobla sin romperse: calendario de 12 meses, sesiones virtuales válidas, modo crisis y versión compacta."),
    ("Una sola díada, sin heredero implícito", "La elección se explica, la sucesión no se toca y el resto del equipo tiene ruta con fecha."),
    ("Desarrollar y evaluar van por carriles separados", "No comparten espacio, documento ni información, y la separación no depende solo de su buena fe: la vigila un garante."),
    ("La voz del directivo se diseña", "Con una sola persona ninguna encuesta es anónima. El modelo lo dice y lo reemplaza por tres grados de protección."),
    ("Cada sesión termina en una conducta practicada", "Y usted también practica la suya: no arranca sin una formación corta con práctica."),
    ("Se mide para aprender, no para probar", "Con una díada, el primer uso es un estudio de caso de factibilidad."),
]
p2a = f'''
<section class="pag">
  {cornisa(2)}
  <p class="kicker">Qué es el modelo</p>
  <h2 class="titular">Quince conversaciones, separadas de la evaluación, que terminan cada una en una conducta practicada</h2>
  <p class="promesa">En doce meses y con unas 2,3 horas al mes en promedio (5,3 en el mes más alto), la CEO sostiene con un directivo 15 conversaciones de desarrollo, quincenales los tres primeros meses y mensuales después, separadas de la evaluación, que terminan cada una en una conducta practicada; y la díada mide con datos propios si eso cambia la conducta, la relación y la autonomía del directivo.</p>
  <h3>Siete principios de diseño</h3>
  <div class="principios">{"".join(f'<div><span>P{i}</span><h4>{t}</h4><p>{d}</p></div>' for i,(t,d) in enumerate(principios,1))}
    <div class="pr-nota"><p>El orden de diseño viene del marco COM-B (capacidad, oportunidad, motivación) y de la taxonomía de técnicas de cambio de conducta. Son método, no evidencia de resultados.</p></div>
  </div>
  <h3>Cuatro fases del Modelo Inside repartidas en el año</h3>
  <div class="fig-ancha">{S.fases_banda()}</div>
  <p class="nota">Insight: condiciones listas y línea base honesta. Structure: dos conductas foco con barreras diagnosticadas y escalones. Develop: práctica, transferencia y paso del control. Evaluate: medir, cerrar sin graduación y decidir qué sigue.</p>
</section>'''

roles = [
    ("Usted, CEO mentora", "Hace los 5 módulos, protege el tiempo, conduce con la estructura fija, abre el desacuerdo, da retroalimentación sobre la conducta y retira el apoyo en el último trimestre.", "Usar nada de la mentoría para evaluar, ascender, retirar o escoger sucesor; poner la agenda; guardar notas de contenido; insinuar algo sobre cargos.", "nar"),
    ("Su directivo", "Pone la agenda, escribe y ejecuta sus planes, lleva la hoja de la díada en un soporte personal, nombra un segundo desarrollador y dos observadores, y decide qué comparte.", "Está obligado a tratar temas personales ni a compartir resultados. Puede cambiar de mentor o pausar sin explicar.", "noche"),
    ("Segundo desarrollador", "Un par, un líder de otra área o un mentor externo que él escoge. Conversa con él cada dos meses y es la alternativa a usted si él la prefiere.", "Informa nada a usted ni a nadie.", "teal"),
    ("Garante", "Está fuera de la línea del directivo y sin voto en su evaluación: idealmente un miembro independiente de la junta. Invita y recibe la respuesta, conversa con él cada trimestre (20 min) y con usted sobre proceso (15 min), resuelve desacuerdos del semáforo en dos semanas. Unas 4 h al año.", "Ve contenido de las sesiones, la hoja ni los resultados del instrumento, ni evalúa a nadie.", "teal"),
    ("Custodio logístico", "Agenda en la franja ancla y en husos de viaje, envía recordatorios y el enlace del instrumento. Unos 30 minutos al mes. Puede ser su oficina.", "Tiene rol en compensación, evaluación ni sucesión; recibe declinaciones ni reporta cancelaciones.", "gris"),
]
p2b = f'''
<section class="pag">
  {cornisa(2)}
  <p class="kicker">Roles y horas</p>
  <h2 class="titular">Cinco papeles, y ninguno de los que protegen a su directivo depende de usted</h2>
  <div class="roles">{"".join(f'<div class="rol rol--{c}"><h4>{t}</h4><p><b>Hace.</b> {h}</p><p class="no"><b>Nunca.</b> {n}</p></div>' for t,h,n,c in roles)}</div>
  <h3 class="h-mapa">Mapa de horas: el mes 1 es el más alto; desde el mes 4, ningún mes suyo pasa de 3 horas</h3>
  <div class="fig-ancha">{S.mapa_horas()}</div>
  <p class="nota">Supuestos: 10 min de preparación por sesión de 60 y 20 por revisión de 90; 5 min por respuesta asincrónica; 15 min con el garante por trimestre. Las horas de él incluyen sus tareas entre sesiones (45 min al mes en la fase quincenal, 30 después). La disponibilidad de tiempo del mentor se correlacionó con la calidad de la mentoría (estudio N2 en Chile). Cada díada adicional sumaría unas 2,3 h/mes.</p>
</section>'''

p2c = f'''
<section class="pag">
  {cornisa(2, "El modelo y el arranque · las dos primeras semanas")}
  <p class="kicker">Para arrancar</p>
  <h2 class="titular">Las dos primeras semanas deciden si el año cabe en su agenda</h2>
  <div class="reticula">
    <div class="s4">
      <aside class="lateral lateral--alerta">
        <p class="kicker">Antes de empezar: no inicie si…</p>
        <ul>
          <li>Hay una sucesión en la que él es candidato y se decide en los próximos 3 meses.</li>
          <li>Hay una reestructuración, venta o fusión que pueda afectar su cargo.</li>
          <li>No hay garante fuera de la línea y sin voto en su evaluación.</li>
          <li>Hay un conflicto grave y abierto entre ustedes dos.</li>
          <li>No puede explicar al comité por qué una sola persona sin aludir a potencial ni sucesión.</li>
          <li>No puede reservar ni la versión compacta (12 bloques en el año).</li>
        </ul>
      </aside>
      <aside class="lateral lateral--espejo">
        <p class="kicker">Espejo de la mentora · 15 min</p>
        <p>Dentro del módulo 1, revise cuatro creencias:</p>
        <ul class="creencias"><li>“No tengo tiempo.”</li><li>“Mentorear es aconsejar.”</li><li>“Contar un error me resta autoridad.”</li><li>“Si lo mentoreo, el equipo va a pensar que es mi sucesor.”</li></ul>
        <p class="lat-pie">Los ejecutivos sin experiencia como mentores anticipan más costos y menos beneficios (Ragins y Scandura, 1999).</p>
      </aside>
    </div>
    <div class="s8">
      <div class="semana"><h4><span>Semana 1</span>Condiciones</h4><ol>
        <li>Defina al <b>garante</b> y al <b>custodio</b>. Arranque de 30 min con los dos. Firme la política de una página (ficha 3).</li>
        <li>Elija versión <b>completa</b> (15 sesiones) o <b>compacta</b> (12).</li>
        <li>El garante invita a su directivo con tres opciones: con usted, con su segundo desarrollador o este año no. Usted conoce la respuesta, nunca los motivos.</li>
        <li>Él responde la <b>línea base</b> (15 min), antes de su formación.</li>
        <li>Con el custodio y quien maneja su agenda, cree el <b>calendario de 12 meses</b>: 15 sesiones, el mes 15 y las 4 conversaciones del garante. Cruce juntas, resultados, cierres y viajes. Ninguna revisión en semana de junta o de resultados.</li>
      </ol></div>
      <div class="semana"><h4><span>Semana 2</span>Primeros pasos</h4><ol>
        <li><b>Módulo 1</b> (2 h): Espejo de la mentora, estructura del encuentro y doble rol. Grabe 10 min de práctica con un par (otro CEO, un miembro de junta de confianza).</li>
        <li><b>Anuncio al comité</b> (15 min): qué es, qué no es, cómo se eligió y qué sigue para los demás, con fecha. Guion en la ficha 5.</li>
        <li><b>Sesión 1</b>, presencial si coinciden. Él pide feedforward a tres personas (un par, un colaborador y alguien externo a su área) para la sesión 2.</li>
      </ol></div>
      <div class="agenda-reglas">
        <div><b>Franja ancla</b><p>Un día y una hora fijos en su huso; por ejemplo, el primer y el tercer martes de cada mes en la fase quincenal.</p></div>
        <div><b>Regla de husos</b><p>Si queda fuera de 7:00 a 20:00 para cualquiera de los dos, se mueve o se hace de 30 minutos. Nadie mentorea de madrugada.</p></div>
        <div><b>Virtual válida</b><p>Video, con cámara y sin otras pantallas, cuenta igual. Presencial preferida en la sesión 1, las revisiones y el cierre.</p></div>
      </div>
      <p class="destacada destacada--sm">Quien maneja su agenda conoce la regla: el bloque “Desarrollo directivo” se mueve dentro de la ventana, nunca se cancela sin fecha nueva.</p>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- PARTE 3
bloques = [
    ("1", "Marcador", "10′", "Él cuenta si hizo su plan, qué pasó y qué aprendió. Usted pregunta qué lo facilitó o lo impidió. Desde el mes 9 lo conduce él.", "“¿Cómo te fue con el plan de la última vez?” · “¿Qué lo hizo fácil o difícil?”"),
    ("2", "Tema del directivo", "30′", "Él presenta su tema. Usted hace al menos dos preguntas abiertas antes de cualquier consejo y, si sirve, cuenta un caso propio en 3 minutos.", "“¿Qué trajiste hoy?” · “¿Qué has intentado?” · “¿Qué opciones ves?” · “¿Qué te frena?” · “Te cuento algo que me pasó…”"),
    ("3", "Ensayo, opcional", "10′", "Ensayan una conversación real próxima. Usted hace de contraparte solo si los dos quieren.", "“¿Ensayamos la reunión del jueves? Yo hago de [contraparte].”"),
    ("4", "Espacio de desacuerdo", "5′", "Una pregunta del menú en sus palabras, la línea escrita “Lo que no te he dicho”, o “paso”, sin costo.", "“¿Escribiste algo en tu línea de lo que no me has dicho?” · Si dice “paso”: “Perfecto, gracias.”"),
    ("5", "Cierre", "5′", "Él escribe su plan si-entonces. Usted da retroalimentación sobre una conducta, nunca sobre la persona. Desde el mes 9, él se da retroalimentación primero.", "“Si pasa [situación], entonces vas a [conducta], el [cuándo], en [dónde].” · “En [situación], cuando hiciste [conducta], el efecto fue [impacto].”"),
]
p3a = f'''
<section class="pag">
  {cornisa(3)}
  <p class="kicker">Cómo es una sesión</p>
  <h2 class="titular">Cada encuentro tiene la misma forma: cinco bloques y un plan al salir</h2>
  <p class="entradilla">La estructura fija le ahorra preparación (10 minutos bastan) y le da a él algo predecible. Lo que varía es el tema, que siempre trae él.</p>
  <div class="reticula ciclo-wrap">
    <div class="s5 centro-v"><div class="ciclo-svg">{S.ciclo_sesion()}</div></div>
    <div class="s7">
      <ol class="bloques">{"".join(f'<li><span class="bl-n bl-{n}">{n}</span><div><h4>{t} <em>{m}</em></h4><p>{d}</p><p class="frase">{f}</p></div></li>' for n,t,m,d,f in bloques)}</ol>
    </div>
  </div>
  <div class="reticula">
    <div class="s8">
      <aside class="lateral lateral--crisis">
        <div class="crisis-flex"><div class="crisis-svg">{S.ciclo_crisis()}</div><div>
        <p class="kicker">En semana roja: 30 minutos</p>
        <p>Marcador (5 min), tema del directivo (15 min) y plan si-entonces con retroalimentación (10 min). El desacuerdo va por el canal escrito de la hoja. Por video o, solo en crisis, por teléfono. Usted lo decide sola, sin justificarlo.</p></div></div>
      </aside>
    </div>
    <div class="s4"><p class="nota nota--lado"><b>Por qué esta forma.</b> Los planes si-entonces mejoraron el logro de metas (Gollwitzer y Sheeran, 2006). La retroalimentación empeora el desempeño en más de un tercio de los casos cuando apunta a la persona (Kluger y DeNisi, 1996). El entrenamiento con modelos y práctica sobre situaciones propias transfiere mejor (Taylor et al., 2005). Son resultados de otros campos, trasladados a la mentoría.</p></div>
  </div>
</section>'''

p3b = f'''
<section class="pag">
  {cornisa(3)}
  <p class="kicker">Las preguntas</p>
  <h2 class="titular">Dos preguntas antes del consejo: las frases que más trabajo hacen</h2>
  <div class="preguntas">
    <div class="pq pq--abrir"><h4>Para abrir y entender</h4>
      <p>“¿Cómo te fue con el plan de la última vez? ¿Qué lo hizo fácil o difícil?”</p>
      <p>“¿Qué trajiste hoy? ¿Qué has intentado? ¿Qué opciones ves? ¿Qué te frena?”</p>
      <p>Desde el mes 9: “Tú llevas el marcador hoy.” · “¿Qué te dirías tú?”</p></div>
    <div class="pq pq--des"><h4>Para el desacuerdo</h4>
      <p class="pq-sub">Meses 1 a 3, sobre el proceso</p>
      <p>“¿Qué cambiarías de cómo hacemos estas sesiones?” · “¿Qué consejo mío no te sirvió?” · “¿Las sesiones virtuales te funcionan igual?”</p>
      <p class="pq-sub">Desde el mes 4, sobre sus decisiones</p>
      <p>“¿Qué decisión mía te está costando en tu área?” · “¿Qué crees que yo no estoy viendo?” · “¿Qué me dirías si no fuera tu jefa?”</p></div>
    <div class="pq pq--cerrar"><h4>Para cerrar</h4>
      <p>“Escribe tu plan: si pasa [situación], entonces vas a [conducta], el [cuándo], en [dónde].”</p>
      <p>“En [situación], cuando hiciste [conducta], el efecto fue [impacto].”</p>
      <p>Desde el mes 9: “¿Qué retroalimentación te das tú primero?”</p></div>
  </div>
  <figure class="cita-gigante cita-gigante--banda"><span class="cg-comilla">“</span><blockquote>Ante el desacuerdo: agradecer, preguntar más si él quiere, <em>no rebatir nunca</em> y, si algo cambia, contarlo después.</blockquote><figcaption>La respuesta de la mentora</figcaption></figure>
  <div class="reticula">
    <div class="s6">
      <h3>La rúbrica: cinco puntos, sí o no</h3>
      <ol class="rubrica">
        <li>Abrió con el plan anterior antes de cualquier otro tema.</li>
        <li>Dejó que él pusiera el tema.</li>
        <li>Hizo al menos dos preguntas abiertas antes del primer consejo.</li>
        <li>Dio retroalimentación sobre una conducta concreta, no sobre la persona.</li>
        <li>Cerró con un plan si-entonces escrito por él.</li>
      </ol>
      <p class="nota">Es su autoevaluación cada trimestre y, si él quiere, su retroalimentación a usted en las revisiones.</p>
    </div>
    <div class="s6">
      <h3>El caso propio, en 3 minutos</h3>
      <p>Cuente un error o una decisión difícil suya cuando sirve al tema, no en cada sesión. El modelado de rol fue la función de la mentoría que más predijo resultados (Dickson et al., 2013); otro meta-análisis, sobre intención de rotación, le da el menor peso (Choi et al., 2023).</p>
      <h3>Entre sesiones, él</h3>
      <p>Ejecuta el plan en el trabajo real, anota una línea en su hoja (nadie la revisa), prepara su agenda en una línea y, cada dos meses, pide retroalimentación a un par y conversa con su segundo desarrollador. Unos 45 minutos al mes en la fase quincenal y 30 después.</p>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- PARTE 4
p4a = f'''
<section class="pag">
  {cornisa(4)}
  <p class="kicker">La línea de tiempo</p>
  <h2 class="titular titular--md">El año cabe en una línea: notas apretadas al inicio, espaciadas al final</h2>
  <p class="entradilla">Seis sesiones quincenales en los meses 1 a 3, nueve mensuales en los meses 4 a 12 con una línea asincrónica a mitad de mes, cuatro encuentros de 90 minutos y un seguimiento en el mes 15.</p>
  <div class="fig-ancha tl-wrap">{S.partitura_grande()}</div>
  <h3>Los escalones del año</h3>
  <div class="fig-ancha">{S.escalones()}</div>
  <p class="nota">Si la agenda se rompe, la línea de tiempo se estira hasta 3 meses (el año puede durar hasta 15) en lugar de reiniciarse. Ninguna fuente compara cadencias quincenales con mensuales, ni 12 meses con 6: todo el patrón es {CRIT}. La frecuencia se asocia con el apoyo (Eby et al., 2013) y los mentores usan el tiempo con más eficiencia a medida que avanza un programa formal (Weinberg y Lankau, 2010).</p>
</section>'''

meses = [
    (1, "Insight", "S1 y S2 · 60 min", "Preparar las condiciones y conocerlo: historia, aspiración y lo que otros ven.",
     "Módulo 1 (2 h). Anuncio al comité. Deja que él ponga el tema y pregunta antes de aconsejar.",
     "Línea base (15 min). Pide feedforward a 3 personas. Escribe qué quiere poder hacer en 12 meses que hoy no hace.",
     "“Cuéntame tu historia. ¿Qué quieres poder hacer dentro de doce meses que hoy no haces? ¿Qué te preocupa de este proceso?”",
     "Línea base aplicada; calendario de 12 meses creado; hoja de la díada leída en S1."),
    (2, "Structure", "S3 y S4 · 60 min", "Dos conductas foco con sus barreras y escalones por trimestre.",
     "Módulos 2 y 4. Retroalimentación sobre la conducta; caso propio si sirve.",
     "Escribe su plan de desarrollo de una página. Ejecuta el primer plan. Escoge segundo desarrollador y dos observadores.",
     "“Escribe tu plan: si pasa [situación], entonces vas a [conducta], el [cuándo], en [dónde].”",
     "Plan de desarrollo escrito por él; primer plan ejecutado o intentado."),
    (3, "Develop · intensiva", "S5 · 60 min y S6 · revisión de 90", "Practicar la conducta 1 en el escenario más fácil; primera revisión.",
     "Módulo 3. Abre el desacuerdo sobre el proceso. 15 min de proceso con el garante.",
     "Dos planes ejecutados y registrados. Prepara su lectura del trimestre (10 min).",
     "“¿Qué cambiarías de cómo hacemos estas sesiones?”",
     "Elección por defecto 1 ante el garante: seguir, pasar al segundo desarrollador o pausar."),
    (4, "Consolidación", "S7 · 60 min + asincrónico", "Llevar la conducta 1 a escenarios más difíciles.",
     "Recibe desacuerdos sobre sus decisiones sin rebatir.",
     "Expresa un desacuerdo o una mala noticia, de palabra o por escrito.",
     "“¿Qué decisión mía te está costando en tu área?”",
     "Al menos un uso de la conducta 1 en un escenario difícil, según su marcador."),
    (5, "Consolidación", "S8 · 60 min + asincrónico", "Arrancar la conducta 2 y aprender por observación.",
     "Caso propio si sirve al tema.",
     "Pide retroalimentación a un par; observa a un líder en una reunión real.",
     "“Te cuento algo que me pasó…” (3 minutos, solo si sirve)",
     "Conducta 2 con su primer plan ejecutado."),
    (6, "Revisión de mitad", "S9 · revisión de 90 + garante + medición", "Medir la mitad y renovar el acuerdo del segundo semestre.",
     "Módulo 5. Empieza a retirar el apoyo. Autoevaluación con la rúbrica.",
     "Responde el instrumento, lee a sus observadores y decide qué comparte.",
     "“¿Qué crees que yo no estoy viendo?”",
     "Elección por defecto 2; acuerdo renovado; él decide, con el garante, si abre la cascada."),
    (7, "Transferencia", "S10 · 60 min + asincrónico", "Llevar las conductas a escenarios de alto alcance: junta, cliente global, negociación, crisis.",
     "Acompaña la generalización.",
     "Un plan en un escenario de alto alcance.",
     "“¿Ensayamos la reunión del jueves? Yo hago de [contraparte].”",
     "Primer uso de una conducta foco en alto alcance."),
    (8, "Transferencia", "S11 · 60 min + asincrónico", "Ampliar su red de desarrollo y hablar de carrera sin tocar sucesión.",
     "No promete ni insinúa nada sobre cargos.",
     "Mapa de su red de desarrollo en una página; conversa con su segundo desarrollador.",
     "“¿Qué de tu carrera quieres trabajar aquí?”",
     "Una relación de desarrollo nueva o reactivada."),
    (9, "Revisión", "S12 · revisión de 90 + garante", "Ver qué ya es hábito y pasarle la conducción.",
     "Pregunta más, aconseja menos.",
     "Conduce el marcador y se da retroalimentación antes que usted.",
     "“Tú llevas el marcador hoy.”",
     "Él conduce el marcador y el cierre de la revisión."),
    (10, "Autonomía", "S13 · 60 min + asincrónico", "Él conduce la sesión; usted acompaña.",
     "Menos guion, menos recordatorios: el custodio deja de enviarlos.",
     "Lleva su propia estructura; formula el plan sin ayuda.",
     "“¿Qué te dirías tú?”",
     "Plan formulado sin preguntas guía suyas."),
    (11, "Preparar el cierre", "S14 · 60 min + asincrónico", "Escribir cómo se sostiene lo ganado sin la estructura.",
     "Sostiene la cadencia; no se distancia.",
     "Plan de sostenimiento de una página y nota para sí mismo para el mes 15.",
     "“¿Qué retroalimentación te das tú primero?”",
     "Plan de sostenimiento escrito."),
    (12, "Evaluate", "S15 · cierre de 90 + garante + medición", "Medir, cerrar sin graduación y decidir qué sigue.",
     "Reconoce en privado conductas, no rasgos. Cuenta qué cambió usted. Informe de una página (45 min).",
     "Responde el instrumento; revisa en su hoja qué se volvió hábito y qué sigue.",
     "“¿Qué se volvió hábito y qué sigue?”",
     "Informe entregado; decisión sobre mantenimiento, cascada y extensión del modelo."),
    (15, "Seguimiento", "45 min · virtual válida + medición", "Ver qué se sostuvo sin la estructura.",
     "Pregunta qué necesita el entorno.",
     "Responde el instrumento; relee su nota del mes 11.",
     "“¿Qué se sostuvo, qué se cayó y qué necesita el entorno?”",
     "Conductas sostenidas o caídas identificadas, con un ajuste del entorno."),
]


def mes_html(m):
    n, fase, enc, obj, ud, el, pq, se = m
    q = " mes--quin" if n <= 3 else ""
    r = " mes--rev" if n in (3, 6, 9, 12) else ""
    return f'''<article class="mes{q}{r}"><div class="mes-n"><b>{n}</b><span>{fase}</span></div>
<div class="mes-c"><p class="mes-enc">{enc}</p><h4>{obj}</h4>
<div class="mes-g"><div><small>Usted</small><p>{ud}</p></div><div><small>Él</small><p>{el}</p></div></div>
<p class="mes-pq"><small>Pregunta del mes</small>{pq}</p><p class="mes-se"><small>Señal de avance</small>{se}</p></div></article>'''


def p4_mes(grupo, titulo, kicker, nota=""):
    return f'''
<section class="pag">
  {cornisa(4, "El año · mes a mes")}
  <p class="kicker">{kicker}</p>
  <h2 class="titular titular--md">{titulo}</h2>
  <div class="meses">{"".join(mes_html(m) for m in meses if m[0] in grupo)}</div>
  {nota}
</section>'''


p4b = p4_mes([1, 2, 3], "Meses 1 a 3: conocerlo, acordar el foco y practicar con más contacto", "Mes a mes · fase quincenal",
             '<p class="nota">La pregunta del mes sale del guion y del menú de desacuerdo; úsela en sus palabras. En la fase quincenal no hay mensaje asincrónico: la siguiente sesión llega en dos semanas. Mínimo de la fase: 5 de las 6 sesiones.</p>')
p4c = p4_mes([4, 5, 6, 7], "Meses 4 a 7: consolidar, sumar la segunda conducta y medir la mitad", "Mes a mes · fase mensual",
             '<p class="nota">Asincrónico, a mitad de mes: él envía una línea (“Plan: hecho / a medias / no. Obstáculo: … Ajuste: …”) y usted responde con una pregunta o un reconocimiento breve, en 5 minutos. No se archiva.</p>')
p4d = p4_mes([8, 9, 10, 11], "Meses 8 a 11: ampliar la red y pasarle el control sin alejarse", "Mes a mes · transferencia y autonomía")
p4e = f'''
<section class="pag">
  {cornisa(4, "El año · cierre y revisiones")}
  <p class="kicker">Mes a mes · cierre</p>
  <h2 class="titular titular--md">Mes 12 y mes 15: medir, cerrar y ver qué se sostuvo</h2>
  <div class="meses">{"".join(mes_html(m) for m in meses if m[0] in (12, 15))}</div>
  <h3 class="h-rev">Las revisiones de 90 minutos (meses 3, 6 y 9) y el cierre (mes 12) son pequeños ciclos de Evaluate</h3>
  <div class="fig-ancha">{S.barra_revision()}</div>
  <div class="rev-tabla">
    <div><b>Mes 3</b><p>Él trae su propia lectura del trimestre. Primera retroalimentación a usted, voluntaria. Elección por defecto 1 ante el garante.</p></div>
    <div><b>Mes 6</b><p>Él comparte, si quiere, lo que dicen sus observadores y su instrumento. Se repite el diagnóstico de barreras si algo se estancó. Renovación del acuerdo. Elección 2. No se puede hacer en 30 minutos.</p></div>
    <div><b>Mes 9</b><p>Él conduce todo el bloque de marcador y el cierre de la revisión. Usted pregunta, no interpreta.</p></div>
    <div><b>Mes 12</b><p>Cierre: medición, qué se volvió hábito, qué cambió usted, reconocimiento en privado y qué sigue.</p></div>
  </div>
  <p class="nota">En el bloque de datos usted pregunta, no interpreta. En el de retroalimentación a usted, los cinco puntos de la rúbrica son voluntarios, con “paso” disponible: usted agradece y no rebate.</p>
</section>'''

# ---------------------------------------------------------------- PARTE 5
p5a = f'''
<section class="pag">
  {cornisa(5, "Cuando se complica · el doble rol")}
  <p class="kicker">El doble rol</p>
  <h2 class="titular">Usted es su jefa y su mentora: los dos carriles no se cruzan, y quien lo garantiza no es usted</h2>
  <div class="reticula">
    <div class="s7">
      <p class="entradilla">Ser jefa y mentora tiene ventajas reales, pero el riesgo principal va contra este diseño: el efecto del coaching gerencial sobre el compromiso llegó a ser negativo cuando una misma persona concentraba los roles (Woo, 2017, N4). En un año, ese riesgo dura el doble.</p>
      <p>La evidencia respalda al jefe como mentor en otros niveles jerárquicos: la mentoría del supervisor se asoció con más compromiso afectivo y menos rotación (Lapointe y Vandenberghe, 2017). También documenta sus riesgos: el potencial previo predijo cuánta mentoría dio el jefe (Green y Bauer, 1995). Ningún estudio prueba cómo separar evaluar y desarrollar: todas estas reglas son {CRIT}.</p>
      <table class="carriles"><tbody>
        <tr><th>Espacio y calendario</th><td>“Desarrollo directivo” va en otro día que el 1:1 operativo, nunca pegado a resultados. La evaluación formal no cae en la misma semana que una sesión.</td></tr>
        <tr><th>Agenda e indicadores</th><td>La pone él. Usted no lleva temas ni indicadores de su área. La jugada maestra es un reto de conducta, no una meta.</td></tr>
        <tr><th>Notas y datos</th><td>La hoja de la díada es de él, fuera de los sistemas de la empresa. Usted no guarda notas de contenido. Sus mediciones son suyas.</td></tr>
        <tr><th>Información</th><td>Nada de lo dicho se usa como evidencia ni entra en evaluación, compensación, sucesión o ninguna decisión sobre personas.</td></tr>
      </tbody></table>
    </div>
    <div class="s5">
      <div class="semaforo">
        <div class="sem sem--v"><i></i><div><b>Verde · se trabaja aquí</b><p>Habilidades, carrera, decisiones difíciles, pares, errores. Todo lo que él trae por su cuenta es verde, aunque revele una debilidad.</p></div></div>
        <div class="sem sem--a"><i></i><div><b>Amarillo · va a gestión</b><p>Solo un tema de desempeño que ya existe en una fuente de gestión previa e independiente: un indicador, un informe, una queja formal.</p></div></div>
        <div class="sem sem--r"><i></i><div><b>Rojo · fuera de la mentoría</b><p>Salud mental o crisis personal (se remite a un profesional), temas legales, acoso, procesos disciplinarios.</p></div></div>
      </div>
      <aside class="lateral">
        <p class="kicker">La regla honesta</p>
        <p>Usted no puede olvidar lo que oye en un año. El acuerdo dice: <em>“No uso lo que me cuentes aquí como evidencia ni lo cito. Si algo me preocupa como jefa, te lo digo de frente y lo trabajamos por gestión con información de gestión, nunca con lo que me contaste aquí.”</em></p>
      </aside>
    </div>
  </div>
  <div class="protocolo">
    <h4>Si un tema se vuelve de desempeño: cuatro pasos</h4>
    <ol><li><b>Nombrar</b> la fuente de gestión previa.</li><li><b>Pedir acuerdo:</b> “Lo vemos en nuestra reunión de gestión del [fecha]; si no estás de acuerdo, lo consultamos con el garante”.</li><li><b>Mover</b> a gestión con información de gestión.</li><li><b>Volver</b>, si él quiere, solo a la parte de desarrollo.</li></ol>
    <p>Usted nunca pasa a amarillo, por su cuenta, algo que él trajo como desarrollo. Si no hay acuerdo sobre el color, el tema se queda en verde y cualquiera de los dos lo lleva al garante, que decide en dos semanas mirando solo si existe la fuente previa.</p>
  </div>
</section>'''

p5b = f'''
<section class="pag">
  {cornisa(5, "Cuando se complica · protección y sucesión")}
  <p class="kicker">Protección sin anonimato</p>
  <h2 class="titular">Con una sola persona no hay encuesta anónima. El modelo lo dice y protege su voz de tres maneras</h2>
  <div class="grados">
    <div><span>1</span><h4>Datos que solo ve él</h4><p>Su instrumento y la calificación de sus observadores. Los responde en su propio dispositivo y guarda sus resultados. Nadie más los ve.</p></div>
    <div><span>2</span><h4>Mensajes por el garante en fechas fijas</h4><p>Meses 3, 6, 9 y 12: 20 minutos con él, sin usted. Si él quiere, el garante le lleva un mensaje de proceso en sus propias palabras, nunca contenido ni citas.</p></div>
    <div><span>3</span><h4>Conversación directa con salidas sin costo</h4><p>Espacio de desacuerdo con menú rotativo, línea escrita y “paso”; retroalimentación a usted voluntaria en las revisiones. No es anónima y nadie lo finge.</p></div>
  </div>
  <p class="nota">La seguridad psicológica se asocia con los efectos de la mentoría formal (Chen et al., 2014) y de la mentoría a altos líderes (Moore y Wang, 2017). El liderazgo paternalista se asoció con obediencia y gratitud (Arbaiza y Guillén, 2016) y se describe como rasgo regional (Dávila y Elvira, 2012).</p>
  <div class="reticula">
    <div class="s6">
      <h3>Sucesión: la mentoría desarrolla; la decisión va por otro proceso</h3>
      <ol class="reglas-suc">
        <li><b>Dos procesos, dos insumos.</b> La sucesión la decide la junta o el dueño con su propio proceso. Nada de la mentoría entra: ni contenido, ni hoja, ni asistencia, ni haber declinado o cambiado de mentor.</li>
        <li><b>Antes de empezar.</b> Si la junta decidirá en 3 meses una sucesión en la que él es candidato, no se inicia la díada.</li>
        <li><b>Si se abre durante el año,</b> la díada sigue, el garante informa a la junta y verifica la frontera, y usted declara por escrito que no usa información de la mentoría. Él puede pausar sin costo.</li>
        <li><b>Si es designado sucesor,</b> la díada puede pasar, con acuerdo de los dos y del garante, a un carril distinto y declarado: mentoría al sucesor designado.</li>
      </ol>
      <p class="nota">La mentoría del CEO saliente al sucesor ya designado se asoció con mejor desempeño financiero posterior (Quarato et al., 2025, empresas familiares italianas): es mentoría después de decidir, no para decidir.</p>
    </div>
    <div class="s6">
      <figure class="dialogo-caso">
        <p class="dc-k">Mes 8. Él pregunta:</p>
        <p class="dc-q">“¿Me estás preparando para tu cargo?”</p>
        <p class="dc-mal"><b>No funciona</b> “Digamos que vas por buen camino.”</p>
        <p class="dc-bien"><b>Sí funciona</b> “No. Esta mentoría desarrolla conductas y no tiene nada que ver con la sucesión, que la junta decide por otro proceso y sin nada de lo que hablamos aquí. Si eso te genera dudas, el garante te puede explicar la política. ¿Qué de tu carrera quieres trabajar aquí?”</p>
      </figure>
      <aside class="lateral">
        <p class="kicker">El resto del equipo</p>
        <p>Una sola díada se lee como señal. En el mes 1, anuncie qué es, qué no es, cómo se eligió (por proceso: quién lo pidió, quién tiene un reto nuevo de dirección, agenda compatible; nunca por potencial) y qué ruta tienen los demás, con fecha. Si más de una persona quiere participar, la regla recomendada es sorteo entre quienes lo pidan. La mentoría informal puede generar percepción de injusticia en quienes no la reciben (Rocha, 2012).</p>
      </aside>
    </div>
  </div>
</section>'''

p5c = f'''
<section class="pag">
  {cornisa(5, "Cuando se complica · situaciones difíciles")}
  <p class="kicker">Situaciones difíciles</p>
  <h2 class="titular">Lo que hacer cuando la conversación se sale del carril</h2>
  <div class="dificiles">
    <div><h4>Me entero de algo que, como jefa, no puedo ignorar</h4><p>Si es un límite de la confidencialidad (riesgo para la vida o la salud de alguien, acoso, riesgo grave para la seguridad de las personas, ilegalidad o fraude <b>en curso</b>), active el canal formal y avísele antes. Si no, no se usa como evidencia; si le preocupa, dígalo de frente y trabájelo por gestión.</p></div>
    <div><h4>Va a contar algo que podría ser ilegal</h4><p>Él lo anuncia antes y decide si se lo cuenta a usted o por la línea ética. Un hecho heredado que quiere corregir se trabaja como desarrollo, salvo que siga en curso y cause daño.</p></div>
    <div><h4>Tema clínico</h4><p>Tristeza o ansiedad persistentes, consumo problemático, ideas de hacerse daño, crisis que desborda: no intente resolverlo. Escuche, diga que no es su rol, ofrezca los canales (EPS, programa de bienestar, ARL, línea de crisis o su equivalente en el país) y, si hay riesgo para la vida, active la ruta de emergencia de inmediato.</p></div>
    <div><h4>Prefiere a su segundo desarrollador o pausa</h4><p>Agradezca y no pregunte por qué. Es una opción del diseño, no un mensaje personal. Usted recibe solo la decisión, por el garante.</p></div>
    <div><h4>Proceso disciplinario o evaluación crítica</h4><p>La sesión se maneja como una reprogramación, sin anuncio. Ningún contenido de mentoría entra al proceso.</p></div>
    <div><h4>Él cree que algo se usó en su contra</h4><p>Lo lleva al garante. Si confirma el incumplimiento, la mentoría con usted se suspende, él sigue con su segundo desarrollador hasta el mes 12 y el garante informa a la junta, sin contenido. La consecuencia está escrita en la política que usted firma.</p></div>
  </div>
  <figure class="dialogo-caso dialogo-caso--ancho">
    <p class="dc-k">Caso de formación · la sesión en otro huso</p>
    <p class="dc-q">Está en otro continente y la sesión cae a las 5:30 de la mañana para usted.</p>
    <p class="dc-mal"><b>No funciona</b> La hace medio dormida desde el carro, o la cancela “hasta que vuelva” (tres semanas).</p>
    <p class="dc-bien"><b>Sí funciona</b> Aplica la regla de husos: la mueve dentro de la ventana a un horario razonable para los dos, o hace la sesión compacta de 30 minutos por video; si no cabe, avisa con fecha nueva dentro de los 10 días.</p>
  </figure>
  <h3>Preguntas frecuentes</h3>
  <div class="faq">
    <div><h4>¿Puedo hacer todas las sesiones virtuales?</h4><p>Sí. Se prefiere presencial en la sesión 1, las revisiones y el cierre cuando las agendas coincidan; si no, virtual sin pena, con video.</p></div>
    <div><h4>¿Cómo sé si lo estoy haciendo bien si no hay encuesta?</h4><p>Con su rúbrica, la comparación de grabaciones del módulo 5 y la retroalimentación que él decida darle. Insistir para obtener datos convierte la mentoría en interrogatorio.</p></div>
    <div><h4>¿Puedo pedirle que mentoree a su equipo?</h4><p>No. La cascada la decide él ante el garante, desde el mes 7.</p></div>
    <div><h4>¿Qué pasa después del mes 12?</h4><p>Seguimiento en el mes 15 y, si los dos quieren, mantenimiento trimestral opcional. Él ya debería conducir su propio desarrollo.</p></div>
  </div>
</section>'''

p5d = f'''
<section class="pag">
  {cornisa(5, "Cuando se complica · modo crisis")}
  <p class="kicker">Modo crisis y mínimos</p>
  <h2 class="titular">En semana roja, la mentoría se encoge pero no se cae</h2>
  <div class="reticula">
    <div class="s7">
      <p class="entradilla">Lo que más daña no es una sesión corta, sino una relación que se disuelve. En dos estudios con emprendedores, los efectos se desvanecieron cuando la relación terminó (Brooks et al., 2018; St-Jean y Tremblay, 2020). Es una analogía, no una prueba.</p>
      <div class="crisis-reglas">
        <div><b>30′</b><p>Sesión compacta por video o, solo en crisis, por teléfono, para juntas extraordinarias, resultados, viajes largos o crisis de caja, cliente, regulatoria o reputacional.</p></div>
        <div><b>10</b><p>días hábiles de ventana para mover una sesión sin que cuente como cancelada.</p></div>
        <div><b>2</b><p>pausas al año como máximo, de hasta 6 semanas cada una y 10 en total. Se retoma con una sesión normal; ninguna fase se reinicia.</p></div>
        <div><b>15</b><p>meses es lo máximo que puede estirarse el año. Más allá, el ciclo queda por debajo de los mínimos.</p></div>
      </div>
      <p class="nota">En la fase quincenal, si no cabe ni la sesión de 30 minutos, se reemplaza por un mensaje asincrónico y cuenta como no hecha. El tablero de proceso registra cuántas sesiones fueron compactas y llega solo a usted. Todo este bloque es {CRIT}.</p>
    </div>
    <div class="s5">
      <aside class="lateral lateral--noche minimos">
        <p class="kicker">Los mínimos no negociables</p>
        <ol>
          <li>Al menos <b>12 de 15</b> sesiones, de ellas <b>9 completas</b>.</li>
          <li>Al menos <b>5 de las 6</b> sesiones de la fase quincenal: ahí está la apuesta de intensidad.</li>
          <li>Revisiones de los <b>meses 6 y 12</b> hechas: se mueven hasta 3 semanas y pueden ser virtuales, nunca de 30 minutos.</li>
          <li>Ninguna brecha de más de <b>6 semanas</b>, salvo pausas declaradas.</li>
          <li>Las reglas del doble rol <b>nunca se suspenden</b>, ni en crisis.</li>
          <li>Línea base, mitad y cierre <b>medidos</b>.</li>
        </ol>
        <p class="lat-pie">Si el año cae por debajo, se declara pausado y se reanuda desde la fase en que iba. No es un fracaso de nadie: es información para rediseñar.</p>
      </aside>
    </div>
  </div>
  <div class="compacta">
    <div class="cp-num"><b>12</b><span>sesiones</span></div>
    <div><h4>Si ya sabe que no sostendrá 15 bloques: la versión compacta</h4><p>Se elige en el mes 1. Mensual desde el mes 1: 12 sesiones (8 de 60 minutos y 4 revisiones de 90 en los meses 3, 6, 9 y 12), con seguimiento asincrónico desde el mes 2. Unas <b>2,05 h al mes, 24,6 h en el año</b> (25,5 con el seguimiento). Mínimos: 10 de 12 sesiones, 8 completas y las mismas reglas 3 a 6. Se pierde la intensidad del inicio. Si no cabe ni la compacta, posponga el ciclo: en estudios clásicos, quienes tuvieron mentoría formal no se diferenciaron de quienes no tuvieron mentor (Ragins y Cotton, 1999).</p></div>
  </div>
</section>'''

# ---------------------------------------------------------------- PARTE 6
p6a = f'''
<section class="pag">
  {cornisa(6)}
  <p class="kicker">Retirar el andamio</p>
  <h2 class="titular">Desde el mes 9, él conduce: usted pregunta más, aconseja menos y sostiene la cadencia hasta el final</h2>
  <div class="reticula">
    <div class="s7">
      <p class="entradilla">El último trimestre traslada la autorregulación a él, para que el efecto no dependa de la relación. Una mentoría que no se suelta puede funcionar como muleta.</p>
      <p>En emprendedores, los efectos sobre la autoeficacia se desvanecieron al terminar la relación, y la mentoría podía funcionar como “muleta” (St-Jean y Tremblay, 2020, condicional). El coaching, comparador cercano, mostró sus efectos más altos justamente en autorregulación dirigida a metas (Theeboom et al., 2014). Y el distanciamiento del mentor es más frecuente en la fase de separación y en relaciones formales (Eby et al., 2004): por eso el cierre se diseña, no se deja caer.</p>
      <div class="andamio">
        <div><b>Mes 9</b><p>Él conduce el marcador y el cierre de la revisión, y se da retroalimentación antes que usted.</p></div>
        <div><b>Mes 10</b><p>Formula el plan sin preguntas guía. El custodio deja de enviar recordatorios de agenda.</p></div>
        <div><b>Mes 11</b><p>Escribe su plan de sostenimiento: rituales que quedan, quién le da retroalimentación después del mes 12 y una nota para sí mismo que relee en el mes 15.</p></div>
      </div>
    </div>
    <div class="s5">
      <figure class="cita-gigante cita-gigante--lado"><span class="cg-comilla">“</span><blockquote>Las sesiones de los meses 10 a 12 tienen la <em>misma prioridad</em> que las del mes 1.</blockquote><figcaption>Módulo 5 · retirar el andamio y cerrar bien</figcaption></figure>
      <aside class="lateral">
        <p class="kicker">Su módulo 5, en el mes 6 (30 min)</p>
        <p>Cómo pasarle el control, cómo no distanciarse al final y cómo cerrar y reconocer en privado. Práctica: compare su grabación del módulo 1 con una nueva. ¿Qué cambió en su forma de preguntar? Si en el mes 6 él le dice que usted sigue aconsejando antes de preguntar, la corrección es más práctica con su par, no más contenido.</p>
      </aside>
    </div>
  </div>
</section>'''

p6b = f'''
<section class="pag">
  {cornisa(6, "Soltar el control · la cascada")}
  <p class="kicker">La cascada</p>
  <h2 class="titular">Que él mentoree a otros es una hipótesis, opcional desde el mes 7, y la decide él, no usted</h2>
  <p class="entradilla">Un programa de 8 meses aumentó el sentido de trabajo significativo en mentores, mentorados y subordinados de los mentorados frente a controles (Farago, 2018, tesis). El coaching del líder se transmite al equipo vía coaching entre pares (Dong et al., 2022), y que el mentorado se vuelva mentor depende del mentor y de la relación (Bozeman y Feeney, 2008). No se promete y cuesta horas que hay que presupuestar.</p>
  <div class="reticula">
    <div class="s6">
      <h3>Se abre en el mes 6 si se cumplen cuatro condiciones</h3>
      <ol class="condiciones">
        <li><b>Proceso al día:</b> al menos 5 de 6 sesiones quincenales, revisiones de los meses 3 y 6 hechas y ninguna brecha de más de 6 semanas.</li>
        <li><b>Sin reclamos</b> confirmados ante el garante y respuesta afirmativa de él a la pregunta de separación.</li>
        <li><b>Él quiere hacerlo</b> y se lo dice al garante. Usted no lo propone, no lo pide, no aprueba ni veta a la persona.</li>
        <li><b>Tiempo reconocido</b> como carga de trabajo: unas 2,5 h al mes de él, más 3,5 h de formación.</li>
      </ol>
      <p class="nota">Si no se cumplen, se considera al cierre del mes 12 con los mismos criterios. Si se abre, él hace 4 módulos (3,5 h) en los meses 7 y 8, con un par de práctica que no sea usted, y empieza su primera díada entre los meses 8 y 9.</p>
    </div>
    <div class="s6">
      <table class="tabla-cascada">
        <thead><tr><th></th><th>Usted, primer nivel</th><th>Él, segundo nivel</th></tr></thead>
        <tbody>
          <tr><th>Personas</th><td>1</td><td>Hasta 2 mientras él sigue siendo mentoreado; hasta 3 después</td></tr>
          <tr><th>Línea de tiempo</th><td>12 meses, quincenal en los meses 1 a 3</td><td>12 meses en versión compacta</td></tr>
          <tr><th>Horas al mes</th><td>2,3 en promedio</td><td>Unas 2,5; mes de arranque, unas 3</td></tr>
          <tr><th>Doble rol</th><td>Reglas completas</td><td>Las mismas reglas, con garante</td></tr>
          <tr><th>Usted</th><td>Mentora</td><td>No supervisa ni evalúa. Si él quiere, trae a su sesión un reto como mentor, como cualquier tema verde</td></tr>
        </tbody>
      </table>
      <p class="nota">Calidad sin tercero: autoevaluación trimestral del mentor con la rúbrica, retroalimentación voluntaria de sus mentoreados, los mismos instrumentos con línea base propia y, si existe, un círculo de mentores de otras empresas.</p>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- PARTE 7
p7a = f'''
<section class="pag">
  {cornisa(7)}
  <p class="kicker">Cerrar sin graduación</p>
  <h2 class="titular">El cierre reconoce conductas en privado, y el mes 15 pregunta qué se sostuvo sin la estructura</h2>
  <div class="reticula">
    <div class="s6">
      <h3>Mes 12 · cierre de 90 minutos</h3>
      <ul class="lista-cierre">
        <li>Medición de cierre; él revisa su hoja: qué se volvió hábito y qué sigue.</li>
        <li>Usted cuenta qué cambió como líder por lo que le dijeron en el año, sin atribuir a nadie más.</li>
        <li><b>Reconocimiento en privado</b>, por conductas y no por rasgos. No hay graduación ni presentación ante pares.</li>
        <li>Se decide qué sigue: cierre, mantenimiento trimestral opcional (45 minutos) o cascada.</li>
        <li>En el comité, 5 minutos sobre el avance del modelo, nunca sobre él.</li>
      </ul>
    </div>
    <div class="s6">
      <h3>Mes 15 · seguimiento de 45 minutos</h3>
      <p>Virtual válida, con medición. Qué se sostuvo, qué se cayó y qué necesita el entorno. Él relee la nota que se escribió en el mes 11. Los efectos de autoeficacia se desvanecieron al terminar la relación en un estudio (St-Jean y Tremblay, 2020), mientras que los del modelado conductual se mantuvieron o crecieron (Taylor et al., 2005); en líderes, los cambios de conducta se vieron sobre todo según sus subordinados (Larsson et al., 2016).</p>
    </div>
  </div>
  <h3 class="h-quien">Quién ve qué: con una sola persona, la protección está en a quién llega cada dato</h3>
  <div class="fig-ancha">{S.quien_ve()}</div>
  <div class="reticula senal">
    <div class="s4"><div class="cifra-heroe cifra-heroe--sm"><span class="ch-num">0,5</span><span class="ch-unidad">punto en la escala de 1 a 5</span><p class="ch-fuente">{CRIT}</p></div></div>
    <div class="s8"><p class="destacada destacada--sm">La señal de cambio, no la prueba: medio punto en la dirección esperada entre la línea base y el cierre, sostenido en el mes 15 y confirmado por al menos uno de sus observadores. La línea base se toma antes de su formación.</p></div>
  </div>
</section>'''

p7b = f'''
<section class="pag">
  {cornisa(7, "Cerrar y medir · qué se mide")}
  <p class="kicker">Medición</p>
  <h2 class="titular titular--md">Con una sola persona no hay prueba de causa: se mide para aprender y ajustar</h2>
  <p class="entradilla">Con un directivo, sin grupo de comparación y en un año en que pasan muchas cosas, cualquier cambio puede tener otra causa. Este primer uso es un estudio de caso que responde: ¿la cadencia cupo en su agenda?, ¿cambiaron las conductas según él y sus observadores?, ¿cambió usted como mentora?</p>
  <table class="tabla-medicion">
    <thead><tr><th>Qué se mide</th><th>Cómo</th><th>Quién lo ve</th><th>Cuándo</th></tr></thead>
    <tbody>
      <tr><th>Proceso</th><td>Sesiones hechas en ventana, completas o de 30 min; mínimos; módulos; mensajes asincrónicos respondidos (meta: 8 de 9)</td><td>Usted; a la junta, agregado</td><td>Cada mes</td></tr>
      <tr><th>Su conducta como mentora</th><td>Rúbrica de 5 puntos y su grabación del módulo 5 frente a la del módulo 1. Retroalimentación voluntaria de él, no anónima</td><td>Solo usted</td><td>Meses 1, 3, 6, 9 y 12</td></tr>
      <tr><th>Conductas foco de él</th><td>Escala de 1 a 5 de dos observadores que él escoge (un par y un colaborador)</td><td>Solo él</td><td>Meses 1 o 2, 6, 12 y 15</td></tr>
      <tr><th>Resultados intermedios de él</th><td>Instrumento de 15 min en su dispositivo: calidad de la relación, seguridad psicológica, autoeficacia, compromiso, intención de permanencia y dos señales de mentoría negativa</td><td>Solo él; decide qué le cuenta</td><td>Meses 1, 6, 12 y 15</td></tr>
      <tr><th>Su agenda</th><td>Horas semanales suyas en temas operativos que podría delegar, en toda su agenda</td><td>Usted; a la junta si quiere</td><td>Meses 1, 6 y 12</td></tr>
      <tr><th>Separación de carriles</th><td>Pregunta del garante a él</td><td>El garante</td><td>Meses 3, 6, 9 y 12</td></tr>
    </tbody>
  </table>
  <div class="reticula">
    <div class="s7">
      <h3>El informe de una página del mes 12</h3>
      <p>Lo escribe usted en 45 minutos. Reporta su dominio de la estructura, su conducta como mentora, sus indicadores de agenda y los costos en horas (unas 28,8 suyas, 27,8 de él, 4 del garante y 6 del custodio). Los datos de él entran solo con su <b>consentimiento escrito</b>; si no los da, el informe dice “datos no compartidos”, y no es una falla. No aísla el efecto ni lo convierte en dinero.</p>
    </div>
    <div class="s5">
      <aside class="lateral">
        <p class="kicker">Cinco preguntas de diseño</p>
        <ol>
          <li>¿Se sostuvo la fase quincenal (5 de 6)?</li>
          <li>¿Cuántas sesiones fueron virtuales o de 30 minutos, y en qué meses?</li>
          <li>¿Soltó usted el control en los meses 9 a 11?</li>
          <li>¿Recibió el garante reclamos o cambios de mentor?</li>
          <li>¿Cuánto tiempo real pidió el año frente a las 27,9 h previstas?</li>
        </ol>
        <p class="lat-pie">Con eso se decide si sigue otra díada, un ciclo con varios directivos o la cascada.</p>
      </aside>
    </div>
  </div>
  <p class="nota">La calidad de la relación fue el correlato más fuerte del capital social del mentorado (Eby et al., 2013). Las organizaciones suelen medir sus programas por incorporación, retención y ascenso (Morgan, 2020), métricas sin sentido con una persona. Las escalas son ad hoc y se pilotean en este uso; si la empresa tiene escalas validadas en español, las usa.</p>
</section>'''

p7c = f'''
<section class="pag">
  {cornisa(7, "Cerrar y medir · lo que no sabemos")}
  <p class="kicker">Lo que no sabemos</p>
  <h2 class="titular titular--md">Lo más firme del modelo es la forma de cada sesión. Lo menos firme, justo lo que lo hace distinto</h2>
  <p class="entradilla">El termómetro muestra qué tan firme es cada parte. Las piezas que convierten la mentoría en un año seguro para una CEO y su directivo (duración, frontera con la evaluación, protección sin anonimato) son criterio de Inside: este primer uso existe para ponerlas a prueba.</p>
  <div class="fig-ancha">{S.termometro()}</div>
  <div class="reticula">
    <div class="s6">
      <aside class="lateral lateral--noche">
        <p class="kicker">Límites que se mantienen</p>
        <ul>
          <li>Ninguna fuente se leyó en texto completo.</li>
          <li>La evidencia del jefe como mentor viene de otros niveles jerárquicos.</li>
          <li>No hay ningún estudio de un CEO que mentorea a un directivo, ni de mentoría jefe-subalterno en Colombia.</li>
          <li>Ninguna fuente compara 12 meses con 6.</li>
          <li>Los modelos de mentoría se diseñaron para países de altos ingresos y requieren adaptación (Lescano et al., 2018).</li>
        </ul>
      </aside>
    </div>
    <div class="s6">
      <h3>Riesgos que el modelo asume y vigila</h3>
      <dl class="riesgos">
        <dt>Concentrar jefa, coach y mentora en una persona durante un año</dt><dd>Segundo desarrollador, dos elecciones por defecto, garante trimestral, frontera con la sucesión.</dd>
        <dt>La díada única se lee como designación de sucesor</dt><dd>Anuncio, criterio ajeno al potencial, sorteo, ruta con fecha.</dd>
        <dt>Sin anonimato, él dice lo que usted quiere oír</dt><dd>Datos solo de él, garante en fechas fijas, “paso”; ningún dato es requisito.</dd>
        <dt>La agenda global rompe la cadencia entre los meses 4 y 8</dt><dd>Calendario de 12 meses, franja ancla, modo crisis, mínimos.</dd>
        <dt>Implementación deficiente sin consultor</dt><dd>Programas mal implementados pueden dañar (DuBois et al., 2002): guion, casos, fichas, mínimos y tablero.</dd>
      </dl>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- HERRAMIENTAS
def ficha(n, titulo, cuerpo, uso):
    return f'''
<section class="pag pag-ficha">
  <div class="ficha-c">
    <div class="corte">{S.tijeras()}<span>Ficha {n} · recorte por la línea o imprima esta página</span></div>
    <header class="fc-cab"><span class="fc-n">{n}</span><div><p class="kicker">Caja de herramientas</p><h2>{titulo}</h2><p class="fc-uso">{uso}</p></div><img src="{{{{LOGO}}}}" alt="Inside Consulting"></header>
    {cuerpo}
  </div>
</section>'''


f1 = ficha(1, "El encuentro en una tarjeta", f'''
<div class="reticula">
  <div class="s6 tarjeta">
    <h4>60 minutos · cinco bloques</h4>
    <ol class="tj">
      <li><b>10′ Marcador.</b> “¿Cómo te fue con el plan? ¿Qué lo hizo fácil o difícil?”</li>
      <li><b>30′ Su tema.</b> Dos preguntas abiertas antes de cualquier consejo. Caso propio en 3 min, solo si sirve.</li>
      <li><b>10′ Ensayo,</b> si los dos quieren.</li>
      <li><b>5′ Desacuerdo.</b> Una pregunta, la línea escrita o “paso”. Agradezca; no rebata.</li>
      <li><b>5′ Cierre.</b> Él escribe: “Si pasa…, entonces…, el…”. Usted: “En [situación], cuando hiciste [conducta], el efecto fue [impacto]”.</li>
    </ol>
    <p class="tj-crisis">En semana roja: 5′ marcador · 15′ tema · 10′ plan. Desde el mes 9, él conduce y se da retroalimentación primero.</p>
  </div>
  <div class="s6">
    <div class="tarjeta tarjeta--check"><h4>Rúbrica: ¿lo hice?</h4>
      <ul class="check"><li>Abrí con el plan anterior antes de cualquier otro tema.</li><li>Dejé que él pusiera el tema.</li><li>Hice dos preguntas abiertas antes del primer consejo.</li><li>Di retroalimentación sobre una conducta, no sobre la persona.</li><li>Cerramos con un plan si-entonces escrito por él.</li></ul></div>
    <div class="tarjeta tarjeta--nunca"><h4>Nunca</h4>
      <ul><li>Usar lo que oí como evidencia, ni citarlo.</li><li>Pasar a desempeño lo que él trajo como desarrollo.</li><li>Insinuar algo sobre cargos o sucesión.</li><li>Cancelar sin fecha nueva dentro de 10 días hábiles.</li><li>Preguntar por qué cambió de mentor o pausó.</li></ul></div>
  </div>
</div>
<div class="tarjeta tarjeta--rev"><h4>Revisión de 90 minutos (meses 3, 6, 9) y cierre (mes 12)</h4>
  <div class="rev6"><div><b>15′</b>Marcador del trimestre: qué se volvió hábito y qué no</div><div><b>15′</b>Lo que dicen los datos, solo lo que él quiera compartir</div><div><b>10′</b>Retroalimentación a usted con la rúbrica, voluntaria</div><div><b>25′</b>Ajuste: subir el escalón o cambiar de conducta foco</div><div><b>10′</b>Desacuerdo</div><div><b>15′</b>Cierre: plan y acuerdo del trimestre</div></div>
</div>''', "Para tener en el teléfono o en una tarjeta durante cada sesión. Solo para usted.")

lineas = lambda k: "".join('<span class="ln"></span>' for _ in range(k))
f2 = ficha(2, "Hoja de la díada", f'''
<p class="fc-intro">Una página por cara, <b>propiedad de él</b>, en un soporte personal fuera de los sistemas de la empresa. No se firma. Nadie más la revisa. Usted se la entrega en blanco en la sesión 1 y la leen juntos.</p>
<div class="hoja-dyada">
  <div class="hd hd--full"><h5>1 · Acuerdo</h5><p>Fechas de las 15 sesiones y del seguimiento · franja ancla y regla de husos · ventana de 10 días hábiles · modo crisis (30 min) · confidencialidad y sus límites · semáforo y no autoincriminación · garante: ____________________ · elecciones por defecto en los meses 3 y 6 · lo dicho aquí no se usa como evidencia ni se cita · mis datos de medición son míos.</p></div>
  <div class="hd"><h5>2 · Mi aspiración a 12 meses</h5><p class="hd-p">“Qué quiero poder hacer en 12 meses que hoy no hago.” Y lo que me dijo el feedforward que decidí guardar.</p>{lineas(3)}</div>
  <div class="hd"><h5>3 · Mis dos conductas foco y mi jugada maestra</h5><p class="hd-p">Conducta 1 · Conducta 2 · Jugada maestra (reto de conducta, no indicador)</p>{lineas(3)}</div>
  <div class="hd"><h5>Escalones por trimestre</h5><p class="hd-p">T1 lo más fácil · T2 lo difícil y arranque de la conducta 2 · T3 alto alcance · T4 yo conduzco</p>{lineas(2)}</div>
  <div class="hd"><h5>4 · Diagnóstico de barreras (meses 2 y 6)</h5><p class="hd-p">Las seis preguntas de la ficha 4, con sí o no.</p>{lineas(2)}</div>
  <div class="hd hd--full"><h5>5 · Registro · una línea por sesión</h5>
    <table class="registro"><thead><tr><th>Sesión</th><th>Plan si-entonces</th><th>¿Lo hice? sí · a medias · no</th><th>Qué aprendí</th></tr></thead><tbody>{"".join(f"<tr><td>S{i}</td><td></td><td></td><td></td></tr>" for i in range(1,8))}</tbody></table>
    <p class="hd-p">Continúa en el reverso (S8 a S15).</p></div>
  <div class="hd"><h5>6 · Agenda de la próxima sesión</h5><p class="hd-p">Y, si quiero, “Lo que no te he dicho”.</p>{lineas(2)}</div>
  <div class="hd"><h5>7 · Mapa de mi red (mes 8) · 8 · Plan de sostenimiento (mes 11)</h5><p class="hd-p">Rituales que quedan · quién me da retroalimentación después · nota para mí en el mes 15.</p>{lineas(2)}</div>
</div>''', "El único documento de la relación. Contiene el plan de desarrollo, el mapa de red y el plan de sostenimiento.")

f3 = ficha(3, "Política de una página", f'''
<p class="fc-intro">La firma usted antes de la sesión 1. La firma también el garante. Es la base de la protección de él: lo que dice aquí no depende de su buena fe.</p>
<div class="politica">
  <div><h5>Propósito</h5><p>Esta empresa prueba Mentoría Desde Adentro, un modelo de desarrollo directivo de 12 meses, con una díada CEO-directivo como primer uso, para extenderlo después.</p></div>
  <div><h5>Separación de la evaluación</h5><p>Lo dicho en mentoría no se usa como evidencia, no se cita y no entra en evaluación, compensación, sucesión ni ninguna decisión sobre personas. La hoja de la díada y los datos de medición son del directivo.</p></div>
  <div><h5>Frontera con la sucesión</h5><p>La sucesión la decide la junta o el dueño con su propio proceso. Ninguna información de la mentoría entra: ni contenido, ni hoja, ni asistencia, ni haber declinado o cambiado de mentor, ni ser o no mentor en cascada.</p></div>
  <div><h5>No autoincriminación</h5><p>La CEO nunca pasa a amarillo, por iniciativa propia, algo que el directivo trajo como tema de desarrollo. Para proponer un amarillo debe nombrar la fuente de gestión previa. Sin acuerdo, el tema se queda en verde y lo decide el garante en dos semanas.</p></div>
  <div><h5>Garante</h5><p>Nombre: ______________________. Fuera de la línea jerárquica del directivo y sin voto en su evaluación ni compensación. Invita, recibe la respuesta, conversa con el directivo en los meses 3, 6, 9 y 12 (20 min) y con la CEO sobre proceso (15 min), resuelve desacuerdos y reclamos. No ve contenido, hoja ni resultados.</p></div>
  <div><h5>Custodio logístico</h5><p>Nombre: ______________________. Agenda, recordatorios y enlace del instrumento. Sin rol en la compensación, la evaluación ni la sucesión del directivo. Nunca ve contenido, hoja ni resultados.</p></div>
  <div><h5>Voluntariedad</h5><p>El directivo puede elegir con la CEO, con un segundo desarrollador o no participar; puede cambiar o pausar en los meses 3 y 6, o en cualquier momento, sin explicar. Nadie le pregunta los motivos.</p></div>
  <div><h5>Consecuencia por incumplimiento</h5><p>Si el garante confirma que algo de la mentoría se usó en contra del directivo, la mentoría con la CEO se suspende, el directivo continúa con su segundo desarrollador hasta el mes 12 y el garante informa a la junta o al dueño, sin contenido.</p></div>
</div>
<div class="firmas"><div><span></span>Firma de la CEO · fecha</div><div><span></span>Firma del garante · fecha</div></div>''', "Plantilla a partir del gobierno del modelo. Ajuste los nombres; no recorte las reglas.")

f4 = ficha(4, "Diagnóstico de barreras y plan si-entonces", f'''
<div class="reticula">
  <div class="s7">
    <h4 class="fh">Diagnóstico breve (10 min, sesión 3; se repite en el mes 6)</h4>
    <p class="fc-intro">Para cada conducta foco, sí o no en seis preguntas. El “no” dominante decide la técnica.</p>
    <table class="combo"><thead><tr><th>Componente</th><th>Pregunta</th><th>C1</th><th>C2</th></tr></thead><tbody>
      <tr><td>Capacidad psicológica</td><td>¿Sé exactamente cómo hacerlo?</td><td>☐</td><td>☐</td></tr>
      <tr><td>Capacidad física</td><td>¿Tengo las herramientas o la información para hacerlo?</td><td>☐</td><td>☐</td></tr>
      <tr><td>Oportunidad física</td><td>¿Mi agenda deja un momento real para hacerlo?</td><td>☐</td><td>☐</td></tr>
      <tr><td>Oportunidad social</td><td>¿Mi entorno (jefa, pares, equipo) lo facilita o lo castiga?</td><td>☐</td><td>☐</td></tr>
      <tr><td>Motivación reflexiva</td><td>¿Creo que vale la pena y que me sale?</td><td>☐</td><td>☐</td></tr>
      <tr><td>Motivación automática</td><td>¿Me sale por hábito lo contrario?</td><td>☐</td><td>☐</td></tr>
    </tbody></table>
    <div class="tecnica"><div><b>Capacidad</b> → práctica y ensayo</div><div><b>Oportunidad</b> → cambiar el entorno</div><div><b>Motivación</b> → planes si-entonces, éxitos pasados y reencuadre</div></div>
  </div>
  <div class="s5">
    <h4 class="fh">El plan si-entonces</h4>
    <div class="formula"><p>Si pasa <span></span></p><p>entonces voy a <span></span></p><p>el <span class="corta"></span> en <span class="corta"></span></p></div>
    <p class="fc-intro">Lo escribe él, en el bloque 5, con su letra. Ejemplo de jugada maestra (reto de conducta, sin indicador de negocio): “En la junta del trimestre, presento una mala noticia antes de que me la pidan”.</p>
    <h4 class="fh">Seguimiento asincrónico (meses 4 a 12)</h4>
    <div class="asinc"><p>Plan: <b>hecho · a medias · no</b></p><p>Obstáculo: …</p><p>Ajuste: …</p></div>
    <p class="fc-intro">Por mensaje o nota de voz. Usted responde con una pregunta o un reconocimiento breve, en 5 minutos. No se archiva.</p>
  </div>
</div>''', "Del mes 2 en adelante. Él lo llena en su hoja; usted solo pregunta.")

f5 = ficha(5, "Guiones para las conversaciones clave", f'''
<div class="guiones">
  <div class="gu"><h5>Anuncio al comité · mes 1 · 15 min</h5><p>“Voy a probar un modelo de desarrollo directivo que la empresa luego extenderá. Empiezo con [nombre] durante un año. No es una designación, ni un patrocinio, ni una evaluación de potencial. Lo elegí por [criterio de proceso: lo pidió, tiene un reto nuevo de dirección este año, la agenda es compatible]. Para ustedes, la ruta es [siguiente díada en el mes 13, otro mentor o un desarrollador de otra área], desde [fecha].”</p></div>
  <div class="gu"><h5>Apertura de la sesión 1</h5>
    <p>“Gracias por aceptar. Este espacio es tuyo: tú pones el tema, yo pregunto más de lo que aconsejo.”</p>
    <p>“Lo que me cuentes aquí no lo uso como evidencia ni lo cito. No entra en tu evaluación, tu compensación ni en ninguna decisión de sucesión. Si algo me preocupa como jefa, te lo digo de frente y lo vemos en gestión.”</p>
    <p>“Hay límites: riesgo para la vida o la salud de alguien, acoso, riesgo grave de seguridad o un fraude en curso. Ahí activo el canal formal, y te aviso antes.”</p>
    <p>“[Garante] está para ti: cada trimestre te pregunta si seguimos, si prefieres a tu segundo desarrollador o si pausamos. No necesitas explicarme nada.”</p>
    <p>“Cuéntame tu historia. ¿Qué quieres poder hacer dentro de doce meses que hoy no haces? ¿Qué te preocupa de este proceso?”</p></div>
  <div class="gu gu--g"><h5>Garante con el directivo · meses 3, 6, 9 y 12 · 20 min</h5><ol>
    <li>“Esta conversación es entre los dos. No veo tus notas ni tus resultados, y a la CEO solo le llevo lo que tú me autorices, en mis palabras.”</li>
    <li>“¿Se está respetando la separación entre esta mentoría y tu evaluación? ¿Ha pasado algo que te haga dudar?”</li>
    <li>“¿Quieres seguir con la CEO, pasar a tu segundo desarrollador o pausar?” (meses 3 y 6: elección por defecto; 9 y 12: confirmación)</li>
    <li>“¿Hay algo del proceso (horarios, modalidad, lugar, ritmo) que quieras que le transmita?”</li>
    <li>“¿Quieres abrir la opción de cascada?” (solo en el mes 6, y en el 12 si no se abrió)</li></ol>
    <p class="gu-ceo"><b>Garante con usted · 15 min:</b> “La díada sigue / cambia / pausa. Mensaje de proceso autorizado: … Ningún reclamo / un reclamo en curso.”</p></div>
  <div class="gu"><h5>Si el tema es de desempeño</h5><p>“Esto que traes también está en [el informe del trimestre]. Lo vemos en nuestra reunión de gestión del [fecha], con esa información. Si no estás de acuerdo, lo consultamos con el garante. Aquí seguimos con lo que quieras desarrollar.”</p></div>
</div>''', "Úselos en sus palabras. Lo que no se cambia: las reglas que cada guion dice en voz alta.")

cal_filas = "".join(
    f'<tr><td><b>{m}</b></td><td>{s}</td><td></td><td>{x}</td></tr>'
    for m, s, x in [(1, "S1 · S2 (60′)", "Módulo 1 · anuncio · línea base"), (2, "S3 · S4 (60′)", "Módulos 2 y 4"),
                    (3, "S5 (60′) · S6 revisión (90′)", "Módulo 3 · garante"), (4, "S7 (60′)", "Asincrónico"),
                    (5, "S8 (60′)", "Asincrónico"), (6, "S9 revisión (90′)", "Módulo 5 · garante · medición"),
                    (7, "S10 (60′)", "Asincrónico"), (8, "S11 (60′)", "Asincrónico"), (9, "S12 revisión (90′)", "Garante"),
                    (10, "S13 (60′)", "Asincrónico"), (11, "S14 (60′)", "Asincrónico"),
                    (12, "S15 cierre (90′)", "Garante · medición · informe"), (15, "Seguimiento (45′)", "Medición")])
f6 = ficha(6, "Calendario del año e informe de una página", f'''
<div class="reticula">
  <div class="s7">
    <h4 class="fh">Calendario de 12 meses · se llena en el mes 1</h4>
    <table class="calendario"><thead><tr><th>Mes</th><th>Encuentro</th><th>Fecha y franja</th><th>Además</th></tr></thead><tbody>{cal_filas}</tbody></table>
    <p class="fc-intro">Cruce juntas, asambleas, resultados, cierres, presupuesto y viajes. Ninguna revisión en semana de junta o de resultados. Franja ancla: ____________ · Garante: ____________ · Custodio: ____________</p>
  </div>
  <div class="s5">
    <h4 class="fh">Informe de una página · mes 12 · 45 min</h4>
    <dl class="informe">
      <dt>Aprendizaje</dt><dd>Su dominio de la estructura: rúbrica, módulo 1 frente a módulo 5 y mes 12.</dd>
      <dt>Conducta</dt><dd>Su conducta como mentora (rúbrica y, si él la dio, su retroalimentación). Las conductas foco de él, solo si decide compartirlas.</dd>
      <dt>Resultados</dt><dd>Sus indicadores de agenda. Los resultados de él, solo con su consentimiento escrito; si no, “datos del directivo no compartidos”.</dd>
      <dt>Costos</dt><dd>Horas suyas (unas 28,8) y de él (unas 27,8) por su costo hora, garante (unas 4), custodio (unas 6) y materiales.</dd>
      <dt>Pregunta</dt><dd>¿Qué costaría desarrollar esas conductas por otra vía y qué se gana con que lo haga la CEO? Es pregunta, no resultado.</dd>
      <dt>Decisión</dt><dd>Otra díada, un ciclo con varios directivos o la cascada.</dd>
    </dl>
    <p class="fc-intro">No aísla el efecto, no convierte beneficios en dinero y no incluye nada que él no haya autorizado.</p>
  </div>
</div>''', "Con el custodio y quien maneja su agenda. El informe va a la junta: sobre el modelo y su agenda, nunca sobre él.")

herr_ab = f'''
<section class="apertura apertura--crema apertura--herr">
  <div class="ap-num ap-num--herr">6</div>
  <div class="ap-relato"><span>Caja de herramientas</span><span>Para recortar, imprimir o llevar en el teléfono</span></div>
  <div class="herr-lista">
    <div><b>1</b>El encuentro en una tarjeta</div><div><b>2</b>Hoja de la díada</div><div><b>3</b>Política de una página</div>
    <div><b>4</b>Diagnóstico de barreras y plan si-entonces</div><div><b>5</b>Guiones para las conversaciones clave</div><div><b>6</b>Calendario del año e informe de una página</div>
  </div>
  <div class="ap-texto">
    <p class="kicker">Caja de herramientas</p>
    <h2>Seis fichas listas para usar</h2>
    <p class="ap-bajada">Solo cuatro formatos se llenan en el año: la hoja de la díada (de él), la política (firmada por usted), el instrumento de 15 minutos (de él) y el informe de una página (suyo). Lo demás es para tener a mano.</p>
  </div>
  <div class="ap-pie"><img src="{{{{LOGO}}}}" alt="Inside Consulting"><span>Mentoría Desde Adentro · Dossier para la CEO</span></div>
</section>'''

contra = '''
<section class="contraportada">
  <div class="cp-arte" aria-hidden="true">''' + S.partitura(816, 1056, "oscuro", (15, 15), x0=90, x1=726, y=820, etiquetas=False) + '''</div>
  <img class="logo" src="{{LOGO_BLANCO}}" alt="Inside Consulting">
  <p class="lema">Hackeamos la cultura <em>desde adentro</em></p>
  <p class="cp-datos">Mentoría Desde Adentro · Modelo de desarrollo directivo del CEO<br>Dossier para la CEO · Diciembre de 2026</p>
  <p class="cp-legal">Documento de uso privado. Las citas remiten a la matriz de evidencia de Inside (189 fuentes verificadas). Lo marcado como criterio Inside es diseño propio, sin evidencia directa, que este primer uso pone a prueba. El cuento “El café que se enfría” es ficción: sus personajes y su empresa no existen.</p>
</section>'''
