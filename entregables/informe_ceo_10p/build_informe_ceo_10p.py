"""Informe para CEOs en 10 páginas · Mentoría Desde Adentro.

Condensa el dossier CEO de 48 páginas con el mismo sistema editorial (partitura del año, CSS,
infografías SVG y render a PDF de la skill inside-disenador-editorial).
Fuente de fondo: modelo/modelo_mentoria_inside_12m.md (v3). No cambia fondo ni cifras.

Uso: python3 build_informe_ceo_10p.py            -> HTML + PDF optimizado
"""
import html, re, subprocess, sys
from pathlib import Path

import openpyxl
from pypdf import PdfReader, PdfWriter

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "skills/inside-disenador-editorial/scripts"))
import svgs_informe as S  # noqa: E402
import cuento_a_html as C  # noqa: E402

HTML_OUT = AQUI / "informe_ceo_10p.html"
PDF_OUT = RAIZ / "entregables/Mentoria_Desde_Adentro_Informe_CEO_10p.pdf"
PIE = "Mentoría Desde Adentro · Informe para CEOs"
SESENTA = [c for c in C.capitulos((RAIZ / "entregables/dossier_ceo/cuento.md").read_text(encoding="utf-8")) if not c["num"]][0]
CITAS = C.citas((RAIZ / "entregables/dossier_ceo/cuento_citas.md").read_text(encoding="utf-8"))


def tipo(t):
    t = re.sub(r'"(?=\w|¿|¡)', "“", t)
    return t.replace('"', "”")


def cita_cuento(n):
    return C._inline(tipo(CITAS[n - 1]))


CRIT = '<span class="crit">criterio Inside</span>'


def cornisa(n, t):
    return f'<div class="cornisa"><b>{n:02d}</b> {t}</div>'


# ============================================================ 1 · PORTADA
p01 = f'''
<section class="portada-editorial portada-ceo portada-10">
  <div class="pe-arte" aria-hidden="true">
    <svg viewBox="0 0 816 1056" preserveAspectRatio="xMidYMid slice">
      <circle cx="700" cy="250" r="300" fill="#1A2E6E" fill-opacity=".55"/>
      <circle cx="700" cy="250" r="380" fill="none" stroke="#fff" stroke-opacity=".07"/>
      <circle cx="700" cy="250" r="460" fill="none" stroke="#fff" stroke-opacity=".05"/>
    </svg>
  </div>
  <header class="pe-cabecera">
    <img class="logo" src="{{{{LOGO_BLANCO}}}}" alt="Inside Consulting">
    <span class="pe-edicion">Informe para CEOs<br>Edición privada · Diciembre de 2026</span>
  </header>
  <div class="pe-partitura">{S.partitura(816, 200, "oscuro", None, x0=60, x1=756, y=96, notas_r=1.25)}
    <p class="pe-leyenda">El año en una línea: 6 conversaciones quincenales, 9 mensuales, revisiones de 90 minutos en los meses 3, 6, 9 y 12, y un seguimiento en el mes 15.</p>
  </div>
  <div class="pe-cuerpo">
    <p class="kicker">Mentoría Desde Adentro · Modelo de desarrollo directivo del CEO</p>
    <h1>Un año para desarrollar a <em>una persona</em> de su equipo</h1>
    <p class="pe-bajada">El modelo completo en diez páginas y quince minutos de lectura: la promesa, la evidencia, el año, la conversación, los momentos difíciles, la medición y su primera semana.</p>
    <div class="pe-mapa">
      <span><b>02</b>En una página</span><span><b>03</b>Por qué funciona</span><span><b>04</b>El modelo</span>
      <span><b>05</b>El año</span><span><b>06</b>La conversación</span><span><b>07</b>Mes a mes</span>
      <span><b>08</b>Cuando se complica</span><span><b>09</b>Medir y cerrar</span><span><b>10</b>Su primera semana</span>
    </div>
  </div>
  <footer class="pe-pie"><span>Preparado exclusivamente para CEOs</span><span class="lema">Hackeamos la cultura desde adentro</span></footer>
</section>'''

# ============================================================ 2 · EN UNA PÁGINA
p02 = f'''
<section class="pag">
  {cornisa(2, "En una página")}
  <h2 class="titular">Un año, un directivo y 2,3 horas al mes: lo que se le pide y lo que se gana</h2>
  <p class="entradilla">Mentoría Desde Adentro es su forma de desarrollar a una persona de su equipo directivo durante 12 meses: 15 conversaciones de desarrollo, quincenales en los meses 1 a 3 y mensuales en los meses 4 a 12, separadas de la evaluación. Cada una termina en una conducta que él practica antes del siguiente encuentro. Funciona sin consultor.</p>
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
    <li><b>Ningún encuentro termina sin un plan si-entonces escrito por él.</b> “Si pasa X, entonces haré Y, el día Z.”</li>
    <li><b>Lo que oye aquí nunca entra en evaluación, compensación ni sucesión.</b> Lo vigila un garante fuera de la línea, no su buena fe.</li>
    <li><b>La sesión se mueve; no se cancela.</b> Ventana de 10 días hábiles, 30 minutos en semana roja, virtual válida.</li>
    <li><b>Desde el mes 9, suelte el control sin alejarse.</b> Él conduce; usted pregunta más, aconseja menos y sostiene la cadencia hasta el cierre.</li>
  </ol>
</section>'''

# ============================================================ 3 · POR QUÉ FUNCIONA
p03 = f'''
<section class="pag">
  {cornisa(3, "Por qué funciona")}
  <h2 class="titular titular--md">La mentoría ayuda poco a la carrera y mucho a la relación: su forma decide</h2>
  <div class="reticula">
    <div class="s7">
      <ul class="hallazgos">
        <li><b>Poco en lo objetivo.</b> Los efectos sobre salario y ascensos son pequeños o inestables (Allen et al., 2004), y la mentoría no es patrocinio (Ibarra et al., 2010).</li>
        <li><b>Más en lo actitudinal.</b> Compromiso, satisfacción y menor intención de irse: un efecto global mediano sobre la intención de rotación (Choi et al., 2023).</li>
        <li><b>El diseño decide.</b> Los protegidos de mentoría formal no se diferenciaron de quienes no tuvieron mentor en estudios clásicos (Ragins y Cotton, 1999); programas con formación, duración definida y objetivos sí mostraron efectos (Crystello Junior, 2024).</li>
      </ul>
    </div>
    <div class="s5">
      <div class="cifra-heroe"><span class="ch-num">.54</span><span class="ch-unidad">calidad de la relación</span><p class="ch-texto">El correlato más fuerte del capital social del mentorado (ρ = .54).</p><p class="ch-fuente">Eby et al., 2013 · N1, meta-análisis</p></div>
      <div class="cifra-heroe cifra-heroe--sm"><span class="ch-num">0,414</span><span class="ch-unidad">sobre la intención de irse</span><p class="ch-fuente">Choi et al., 2023 · N1, meta-análisis</p></div>
    </div>
  </div>
  <div class="mecanismos">
    <div><b>d = 0,65</b><p>Los planes si-entonces mejoraron el logro de metas.</p><small>Gollwitzer y Sheeran, 2006 · N1</small></div>
    <div><b>d = 0,34</b><p>Fijar metas de conducta tiene un efecto pequeño y positivo.</p><small>Epton et al., 2017 · N1</small></div>
    <div><b>d = 0,41</b><p>La retroalimentación ayuda en promedio, pero más de un tercio de las veces empeora cuando apunta a la persona.</p><small>Kluger y DeNisi, 1996 · N1</small></div>
    <div><b>g = 0,74</b><p>El coaching mostró su efecto más alto en autorregulación dirigida a metas.</p><small>Theeboom et al., 2014 · N1, comparador</small></div>
  </div>
  <h3 class="h-12">Por qué doce meses: ningún estudio prueba que 12 rindan más que 6</h3>
  <div class="cuatro-mini">
    <div><span>1</span><h4>Lo que se pierde es la continuidad</h4><p>Los efectos se desvanecieron cuando se disolvieron las parejas (Brooks et al., 2018, por analogía).</p></div>
    <div><span>2</span><h4>La frecuencia se asocia con el apoyo</h4><p>Apoyo psicosocial y frecuencia de interacción, ρ = .25 (Eby et al., 2013).</p></div>
    <div><span>3</span><h4>Hay programas de un año con comparación</h4><p>Mentoría interna de 12 meses (Crystello Junior, 2024); grupos de pares durante un año (Cai y Szeidl, 2017).</p></div>
    <div><span>4</span><h4>La conducta necesita tiempo</h4><p>El modelado conductual se sostiene con práctica sobre escenarios propios (Taylor et al., 2005).</p></div>
  </div>
  <p class="nota">N1: meta-análisis. Las cuatro cifras de la franja vienen de fuera de la mentoría y se trasladan a cada encuentro. Ningún estudio observa a una CEO que mentorea a su directivo; la duración de 12 meses es {CRIT}.</p>
</section>'''

# ============================================================ 4 · EL MODELO EN UNA IMAGEN
principios = [
    ("Intensidad al inicio, continuidad todo el año", "Quincenal mientras se construye, mensual mientras se practica; al final él toma el control."),
    ("Su tiempo es restricción dura", "Calendario de 12 meses, virtual válida, modo crisis y versión compacta."),
    ("Una sola díada, sin heredero implícito", "La elección se explica, la sucesión no se toca y el resto del equipo tiene ruta con fecha."),
    ("Desarrollar y evaluar van por carriles separados", "No comparten espacio, documento ni información; lo vigila un garante."),
    ("La voz del directivo se diseña", "Sin anonimato fingido: tres grados de protección."),
    ("Cada sesión termina en una conducta practicada", "Y usted también practica la suya, con una formación corta."),
    ("Se mide para aprender, no para probar", "Con una díada, el primer uso es un estudio de caso de factibilidad."),
]
roles = [
    ("Usted, CEO mentora", "Conduce con la estructura fija, protege el tiempo, hace 5 módulos (4 h).", "nar"),
    ("Su directivo", "Pone la agenda, escribe sus planes, es dueño de su hoja y de sus datos.", "noche"),
    ("Segundo desarrollador", "Par o mentor que él escoge; alternativa a usted si él la prefiere.", "teal"),
    ("Garante", "Fuera de la línea y sin voto en su evaluación. Escucha cada trimestre. Unas 4 h al año.", "teal"),
    ("Custodio logístico", "Agenda y recordatorios, 30 min al mes. Nunca ve contenido.", "gris"),
]
p04 = f'''
<section class="pag">
  {cornisa(4, "El modelo en una imagen")}
  <h2 class="titular titular--md">Cuatro fases, siete principios y cinco papeles que protegen a su directivo</h2>
  <div class="fig-ancha">{S.fases_banda()}</div>
  <div class="principios principios--7">{"".join(f'<div><span>P{i}</span><h4>{t}</h4><p>{d}</p></div>' for i, (t, d) in enumerate(principios, 1))}
    <div class="pr-nota"><p>Insight: condiciones y línea base. Structure: dos conductas foco. Develop: practicar y transferir. Evaluate: medir y cerrar.</p></div>
  </div>
  <h3>Cinco papeles: ninguno de los que protegen a su directivo depende de usted</h3>
  <div class="roles roles--mini">{"".join(f'<div class="rol rol--{c}"><h4>{t}</h4><p>{h}</p></div>' for t, h, c in roles)}</div>
  <div class="doble-rol">
    <div class="dr-cab"><p class="kicker">Jefa y mentora a la vez</p><h4>Las reglas del doble rol nunca se suspenden, ni en crisis</h4>
      <p>Concentrar jefe, coach y mentor en una persona puede volver negativo el efecto (Woo, 2017): es el riesgo principal. Cómo separarlos es {CRIT}.</p></div>
    <ol>
      <li><b>Lo que oye no se usa.</b> Nunca entra en evaluación, compensación ni sucesión.</li>
      <li><b>La hoja es de él.</b> Usted no guarda notas de contenido; solo fechas.</li>
      <li><b>Semáforo de temas.</b> Verde se trabaja; amarillo pasa a gestión solo con fuente de gestión previa; rojo, fuera.</li>
      <li><b>Si no hay acuerdo,</b> el tema sigue en verde y el garante decide en dos semanas.</li>
      <li><b>Salida sin costo.</b> En los meses 3 y 6 él elige ante el garante: seguir, pasar a su segundo desarrollador o pausar.</li>
    </ol>
  </div>
</section>'''

# ============================================================ 5 · EL AÑO EN UNA LÍNEA
p05 = f'''
<section class="pag">
  {cornisa(5, "El año en una línea")}
  <h2 class="titular titular--md">Notas apretadas al inicio, espaciadas al final: el año cabe en una línea</h2>
  <div class="cadencia">
    <div><b>6</b><span>quincenales</span><p>meses 1 a 3</p></div>
    <div><b>9</b><span>mensuales</span><p>meses 4 a 12, con una línea asincrónica a mitad de mes</p></div>
    <div><b>4</b><span>de 90 minutos</span><p>revisiones en los meses 3, 6 y 9; cierre en el 12</p></div>
    <div><b>45′</b><span>en el mes 15</span><p>seguimiento: qué se sostuvo sin la estructura</p></div>
  </div>
  <div class="fig-ancha tl-wrap">{S.partitura_grande()}</div>
  <h3>Los escalones del año: la misma conducta, en escenarios cada vez más difíciles</h3>
  <div class="fig-ancha">{S.escalones()}</div>
  <p class="nota">Si la agenda se rompe, la línea de tiempo se estira hasta 3 meses (el año puede durar hasta 15) en lugar de reiniciarse. Ninguna fuente compara cadencias quincenales con mensuales, ni 12 meses con 6: todo el patrón es {CRIT}.</p>
</section>'''

# ============================================================ 6 · LA CONVERSACIÓN
bloques = [
    ("1", "Marcador", "10′", "Él cuenta si hizo su plan y qué aprendió. Desde el mes 9 lo conduce él.", "“¿Cómo te fue con el plan de la última vez?”"),
    ("2", "Tema del directivo", "30′", "Usted hace al menos dos preguntas abiertas antes de cualquier consejo; si sirve, un caso propio en 3 minutos.", "“¿Qué trajiste hoy? ¿Qué has intentado? ¿Qué te frena?”"),
    ("3", "Ensayo, opcional", "10′", "Ensayan una conversación real próxima, solo si los dos quieren.", "“¿Ensayamos la reunión del jueves?”"),
    ("4", "Espacio de desacuerdo", "5′", "Una pregunta del menú, la línea escrita “Lo que no te he dicho”, o “paso”, sin costo.", "Si dice “paso”: “Perfecto, gracias.”"),
    ("5", "Cierre", "5′", "Él escribe su plan si-entonces; usted da retroalimentación sobre una conducta, nunca sobre la persona.", "“Si pasa [situación], entonces vas a [conducta], el [cuándo].”"),
]
p06 = f'''
<section class="pag">
  {cornisa(6, "La conversación")}
  <h2 class="titular titular--md">Cada encuentro tiene la misma forma: cinco bloques y un plan al salir</h2>
  <div class="reticula ciclo-wrap">
    <div class="s5"><div class="ciclo-svg">{S.ciclo_sesion()}</div>
      <p class="nota">La forma fija le ahorra preparación: 10 minutos bastan. Lo que varía es el tema, que siempre trae él.</p></div>
    <div class="s7">
      <ol class="bloques">{"".join(f'<li><span class="bl-n bl-{n}">{n}</span><div><h4>{t} <em>{m}</em></h4><p>{d}</p></div></li>' for n, t, m, d, f in bloques)}</ol>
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
  <figure class="cita-gigante cita-gigante--banda banda-10"><span class="cg-comilla">“</span><blockquote>Ante el desacuerdo: agradecer, preguntar más si él quiere, <em>no rebatir nunca</em> y, si algo cambia, contarlo después.</blockquote><figcaption>La respuesta de la mentora · en semana roja, la sesión baja a 30 minutos: 5 de marcador, 15 de tema, 10 de plan</figcaption></figure>
  <figure class="cita-cuento cita-p6"><blockquote>{cita_cuento(7)}</blockquote><figcaption>El café que se enfría · el cuento del modelo, capítulo 7: lo que quedó después de doce meses</figcaption></figure>

</section>'''

# ============================================================ 7 · MES A MES
meses = [
    (1, "Insight", "S1 y S2 · 60′", "Conocerlo: historia, aspiración y lo que otros ven", "“¿Qué quieres poder hacer dentro de doce meses que hoy no haces?”", "Línea base aplicada; calendario de 12 meses creado; hoja de la díada leída"),
    (2, "Structure", "S3 y S4 · 60′", "Dos conductas foco, barreras y escalones", "“Escribe tu plan: si pasa…, entonces vas a…”", "Plan de desarrollo escrito por él; primer plan ejecutado o intentado"),
    (3, "Práctica intensiva", "S5 · 60′ y S6 · 90′", "Conducta 1 en el escenario más fácil; primera revisión", "“¿Qué cambiarías de cómo hacemos estas sesiones?”", "Elección por defecto 1 ante el garante"),
    (4, "Consolidación", "S7 · 60′", "Conducta 1 en escenarios más difíciles", "“¿Qué decisión mía te está costando en tu área?”", "Un uso de la conducta 1 en un escenario difícil"),
    (5, "Consolidación", "S8 · 60′", "Arrancar la conducta 2; aprender por observación", "“Te cuento algo que me pasó…” (solo si sirve)", "Conducta 2 con su primer plan ejecutado"),
    (6, "Revisión de mitad", "S9 · 90′ + medición", "Medir la mitad y renovar el acuerdo", "“¿Qué crees que yo no estoy viendo?”", "Elección 2; acuerdo renovado; él decide si abre la cascada"),
    (7, "Transferencia", "S10 · 60′", "Escenarios de alto alcance: junta, cliente global, crisis", "“¿Ensayamos la reunión del jueves?”", "Primer uso de una conducta foco en alto alcance"),
    (8, "Transferencia", "S11 · 60′", "Ampliar su red; carrera sin tocar sucesión", "“¿Qué de tu carrera quieres trabajar aquí?”", "Una relación de desarrollo nueva o reactivada"),
    (9, "Revisión", "S12 · 90′", "Ver qué ya es hábito y pasarle la conducción", "“Tú llevas el marcador hoy.”", "Él conduce el marcador y el cierre de la revisión"),
    (10, "Autonomía", "S13 · 60′", "Él conduce la sesión; usted acompaña", "“¿Qué te dirías tú?”", "Plan formulado sin preguntas guía suyas"),
    (11, "Preparar el cierre", "S14 · 60′", "Cómo se sostiene lo ganado sin la estructura", "“¿Qué retroalimentación te das tú primero?”", "Plan de sostenimiento escrito"),
    (12, "Evaluate", "S15 · 90′ + medición", "Medir, cerrar sin graduación y decidir qué sigue", "“¿Qué se volvió hábito y qué sigue?”", "Informe de una página; decisión sobre lo que sigue"),
    (15, "Seguimiento", "45′ + medición", "Ver qué se sostuvo sin la estructura", "“¿Qué se sostuvo, qué se cayó y qué necesita el entorno?”", "Caídas identificadas, con un ajuste del entorno"),
]


def fila_mes(m):
    n, fase, enc, foco, pq, se = m
    cl = "quin" if n <= 3 else ("rev" if n in (6, 9, 12) else ("seg" if n == 15 else ""))
    return (f'<tr class="m-{cl}"><td class="t-n">{n}</td><td><b>{fase}</b><small>{enc}</small></td>'
            f'<td>{foco}</td><td class="t-pq">{pq}</td><td>{se}</td></tr>')


p07 = f'''
<section class="pag">
  {cornisa(7, "Mes a mes")}
  <h2 class="titular">Mes a mes: un foco, una pregunta y una señal de que avanza</h2>
  <table class="tabla-mes">
    <thead><tr><th>Mes</th><th>Fase y encuentro</th><th>Foco del mes</th><th>Pregunta del mes</th><th>Señal de avance</th></tr></thead>
    <tbody>{"".join(fila_mes(m) for m in meses)}</tbody>
  </table>
  <div class="leyenda-mes"><span class="lm lm-quin"></span>Fase quincenal (mínimo 5 de 6 sesiones) <span class="lm lm-rev"></span>Revisión o cierre de 90 minutos, con conversación del garante <span class="lm lm-seg"></span>Seguimiento</div>
  <p class="nota">Meses 4 a 12, a mitad de mes, él envía una línea (“Plan: hecho / a medias / no. Obstáculo: … Ajuste: …”) y usted responde en 5 minutos con una pregunta o un reconocimiento. Desde el mes 9, el apoyo se retira: él conduce, usted pregunta más, aconseja menos y no se aleja.</p>
</section>'''

# ============================================================ 8 · CUANDO SE COMPLICA
p08 = f'''
<section class="pag">
  {cornisa(8, "Cuando se complica")}
  <h2 class="titular titular--md">El modelo se estira antes de romperse: en semana roja se encoge, pero no se cae</h2>
  <div class="crisis-reglas crisis-4">
    <div><b>30′</b><p>Sesión compacta, virtual o por teléfono: marcador, tema y plan.</p></div>
    <div><b>10</b><p>días hábiles para mover una sesión sin que cuente como cancelación.</p></div>
    <div><b>2</b><p>pausas al año, de máximo 6 semanas cada una (10 en total).</p></div>
    <div><b>15</b><p>meses como máximo: la línea se estira, no se reinicia.</p></div>
  </div>
  <div class="reticula">
    <div class="s7">
      <h3>Situaciones difíciles, en una línea</h3>
      <dl class="dificiles-10">
        <dt>Un tema de desempeño aparece en la sesión</dt><dd>Solo pasa a gestión si ya existe en una fuente de gestión previa. Nómbrela, pida acuerdo, trátelo en su reunión de gestión y vuelva solo a la parte de desarrollo.</dd>
        <dt>Se abre una sucesión con él como candidato</dt><dd>La díada sigue; el garante informa a la junta y usted declara por escrito que no usa nada de la mentoría.</dd>
        <dt>Él prefiere a su segundo desarrollador</dt><dd>Agradezca y no pregunte por qué. Es una opción del diseño, no un mensaje personal.</dd>
        <dt>Aparece un tema clínico o legal</dt><dd>No es su rol: escuche, ofrezca los canales profesionales o formales y avísele antes. Si hay riesgo para la vida, ruta de emergencia de inmediato.</dd>
        <dt>El resto del comité pregunta “¿por qué él?”</dt><dd>Qué es, qué no es, cómo se eligió (nunca por potencial) y qué sigue para los demás, con fecha.</dd>
      </dl>
      <figure class="cita-cuento cita-cuento--sm"><blockquote>{cita_cuento(5)}</blockquote><figcaption>El café que se enfría · capítulo 5, mes 6</figcaption></figure>
    </div>
    <div class="s5">
      <aside class="lateral lateral--noche minimos">
        <p class="kicker">Mínimos no negociables</p>
        <ol>
          <li><b>12 de 15 sesiones</b>, de ellas 9 completas.</li>
          <li><b>5 de 6</b> en la fase quincenal.</li>
          <li><b>Revisiones de los meses 6 y 12</b> hechas; nunca compactas.</li>
          <li>Ninguna brecha de más de <b>6 semanas</b>.</li>
          <li>Línea base, mitad y cierre <b>medidos</b>.</li>
        </ol>
        <p class="lat-pie">Por debajo, el ciclo se declara pausado y se reanuda desde la fase en que iba. No es un fracaso de nadie.</p>
      </aside>
      <aside class="lateral lateral--alerta nunca">
        <p class="kicker">Lo que nunca hace</p>
        <ul>
          <li>Usar lo que oye para evaluar, ascender, retirar o escoger sucesor.</li>
          <li>Pasar a desempeño algo que él trajo como desarrollo.</li>
          <li>Preguntar por qué declinó, cambió de mentor o pausó.</li>
          <li>Insinuar algo sobre cargos.</li>
          <li>Pedirle que mentoree a su equipo: la cascada la decide él.</li>
        </ul>
      </aside>
      <div class="compacta-mini"><b>2,05</b><p><strong>Versión compacta:</strong> mensual desde el mes 1, 12 sesiones (8 de 60 y 4 de 90 min), unas 2,05 h/mes y 24,6 h al año. Se elige en el mes 1.</p></div>
    </div>
  </div>
</section>'''

# ============================================================ 9 · MEDIR Y CERRAR
p09 = f'''
<section class="pag">
  {cornisa(9, "Medir y cerrar")}
  <h2 class="titular titular--md">Sin prueba de causa posible: se mide para aprender y se cierra sin aplausos</h2>
  <div class="momentos">
    <div><b>1</b><span>Línea base</span><p>antes de su formación</p></div>
    <div><b>6</b><span>Mitad</span><p>instrumento y observadores</p></div>
    <div><b>12</b><span>Cierre</span><p>informe de una página</p></div>
    <div><b>15</b><span>Seguimiento</span><p>qué se sostuvo</p></div>
  </div>
  <table class="tabla-medicion tabla-med-10">
    <thead><tr><th>Qué se mide</th><th>Cómo</th><th>Quién lo ve</th></tr></thead>
    <tbody>
      <tr><th>Proceso</th><td>Sesiones hechas, compactas y virtuales; mínimos cumplidos; módulos</td><td>Usted; a la junta, agregado</td></tr>
      <tr><th>Su conducta como mentora</th><td>Rúbrica de 5 puntos, sí o no, y retroalimentación voluntaria de él</td><td>Solo usted</td></tr>
      <tr><th>Conductas foco de él</th><td>Dos observadores que él escoge, escala de 1 a 5</td><td>Solo él; decide qué comparte</td></tr>
      <tr><th>Relación, seguridad, autoeficacia, compromiso</th><td>Instrumento de 15 minutos, en su dispositivo</td><td>Solo él</td></tr>
      <tr><th>Su agenda</th><td>Horas semanales en temas operativos que podría delegar</td><td>Usted; a la junta si quiere</td></tr>
    </tbody>
  </table>
  <div class="reticula senal-10">
    <div class="s5"><div class="cifra-heroe"><span class="ch-num">0,5</span><span class="ch-unidad">punto en la escala de 1 a 5</span><p class="ch-texto">La señal de cambio: medio punto entre la línea base y el cierre, sostenido en el mes 15 y visto por al menos una fuente externa. Es señal, no prueba. {CRIT}</p></div></div>
    <div class="s7">
      <h3>Cierre del mes 12: sin graduación</h3>
      <p>Usted reconoce en privado conductas, no rasgos, y cuenta qué cambió usted por lo que le dijeron en el año. Él revisa qué se volvió hábito. Se decide qué sigue: cierre, mantenimiento trimestral opcional o cascada. Los cambios de conducta de líderes se vieron sobre todo según sus subordinados (Larsson et al., 2016).</p>
      <p class="nota">El informe de una página reporta proceso, su conducta y sus horas; los datos de él, solo con su consentimiento escrito. No aísla el efecto ni convierte beneficios en dinero.</p>
    </div>
  </div>
  <div class="cascada-10">
    <div class="cs-cab"><p class="kicker">La cascada · hipótesis</p><h4>Que él mentoree a otros es opcional desde el mes 7, y lo decide él, no usted</h4></div>
    <div class="cs-c">
      <p>Se abre en la revisión del mes 6 si el proceso va al día, no hay reclamos ante el garante, él lo quiere y su tiempo se reconoce como carga de trabajo: hasta <b>2 personas</b>, en versión compacta, unas <b>2,5 h/mes</b>. Un programa de 8 meses aumentó el sentido de trabajo significativo también en los subordinados de los mentorados (Farago, 2018, tesis): no se promete.</p>
    </div>
  </div>
</section>'''

# ============================================================ 10 · SU PRIMERA SEMANA
p10 = f'''
<section class="pag pag-cierre">
  {cornisa(10, "Su primera semana")}
  <h2 class="titular">Su primera semana: siete casillas antes de la primera conversación</h2>
  <div class="reticula">
    <div class="s7">
      <ul class="check check-10">
        <li><b>Defina al garante</b> (fuera de la línea, sin voto en la evaluación de él) y al <b>custodio</b>. Arranque de 30 minutos con los dos.</li>
        <li><b>Firme la política de una página:</b> lo que se separa de la evaluación y la consecuencia si se incumple.</li>
        <li><b>Elija versión:</b> completa (15 sesiones) o compacta (12).</li>
        <li><b>El garante invita</b> a su directivo con tres opciones: con usted, con su segundo desarrollador o este año no. Usted conoce la respuesta, nunca los motivos.</li>
        <li><b>Él responde la línea base</b> (15 minutos), antes de su formación.</li>
        <li><b>Cree el calendario de 12 meses</b> con quien maneja su agenda: 15 sesiones, el mes 15 y las 4 conversaciones del garante, cruzadas con juntas, resultados y viajes.</li>
        <li><b>Agende el módulo 1</b> (2 h, con un par de práctica), el <b>anuncio al comité</b> (15 min) y la <b>sesión 1</b>, presencial si coinciden.</li>
      </ul>
    </div>
    <div class="s5">
      <aside class="lateral lateral--alerta">
        <p class="kicker">No inicie si…</p>
        <ul>
          <li>Una sucesión con él como candidato se decide en los próximos 3 meses.</li>
          <li>Hay una reestructuración, venta o fusión que pueda afectar su cargo.</li>
          <li>No hay garante fuera de la línea.</li>
          <li>Hay un conflicto grave y abierto entre ustedes.</li>
          <li>No puede reservar ni la versión compacta.</li>
        </ul>
      </aside>
    </div>
  </div>
  <div class="refs-10">
    <p class="refs-cab"><b>Referencias clave (APA 7).</b> Tomadas de la matriz de evidencia de Inside (189 fuentes verificadas en resumen o metadatos). Lo marcado como criterio Inside es diseño propio que este primer uso pone a prueba. El cuento citado es ficción.</p>
    <div class="referencias referencias-10">{{REFS}}</div>
  </div>
  <div class="cierre-banda">
    <img src="{{{{LOGO_BLANCO}}}}" alt="Inside Consulting">
    <p class="lema">Hackeamos la cultura <em>desde adentro</em></p>
    <p class="cb-t">Mentoría Desde Adentro · Modelo de desarrollo directivo del CEO</p>
  </div>
</section>'''

CSS_10 = '''
/* ===== Informe CEO 10 páginas · capa sobre el sistema del dossier ===== */
.portada-10 .pe-partitura{top:2.1in}
.portada-10 h1{font-size:46pt}
.pe-mapa{display:grid;grid-template-columns:repeat(3,1fr);gap:.05in .2in;margin-top:.26in;max-width:6.4in;border-top:.6pt solid rgba(255,255,255,.28);padding-top:.12in}
.pe-mapa span{font-size:8.4pt;color:#dfe2ee;font-weight:500}
.pe-mapa b{font-family:"Poppins";font-weight:800;color:var(--naranja);margin-right:.08in}
.cornisa b{color:var(--naranja-texto)}
.no-promete{margin:.12in 0 0;background:var(--crema);border-left:3pt solid var(--teal);padding:.08in .14in;font-size:8.6pt;line-height:1.45;color:var(--navy)}
.no-promete b{color:var(--noche)}
.hallazgos{list-style:none;padding:0;margin:0}
.hallazgos li{border-top:.6pt solid var(--linea);padding:.08in 0;font-size:9.2pt;line-height:1.5}
.hallazgos b{display:block;font-family:"Poppins";font-size:12pt;color:var(--noche);margin-bottom:.02in}
.cita-cuento{margin:.14in 0 0;border-left:3pt solid var(--naranja);padding:.02in 0 .02in .18in}
.cita-cuento blockquote{margin:0;font-family:"Poppins";font-weight:600;font-size:15pt;line-height:1.25;letter-spacing:-.02em;color:var(--noche)}
.cita-cuento figcaption{margin-top:.07in;font-size:6.8pt;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--gris)}
.cita-cuento--sm blockquote{font-size:13pt}
.h-12{margin-top:.16in}
.pag .cifra-heroe .ch-num{font-size:74pt}
.pag .cifra-heroe--sm .ch-num{font-size:50pt}
.doble-rol li{padding-top:.04in;padding-bottom:.04in}
.cuatro-mini{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--gutter)}
.cuatro-mini>div{border-top:2.5pt solid var(--noche);padding-top:.05in}
.cuatro-mini span{font-family:"Poppins";font-weight:800;font-size:20pt;line-height:1;color:var(--naranja-texto)}
.cuatro-mini h4{font-family:"Poppins";font-size:9.2pt;line-height:1.2;color:var(--noche);margin:.03in 0 .03in}
.cuatro-mini p{font-size:7.9pt;line-height:1.4;margin:0}
.principios--7{margin:.08in 0 0;row-gap:.08in}
.principios--7+h3{margin-top:.12in}
.doble-rol{padding:.15in .2in;margin-top:.14in;grid-template-columns:2.2in 1fr}
.doble-rol h4{font-size:12pt}
.doble-rol li{font-size:8.2pt;line-height:1.36}
.roles--mini{margin-bottom:0}
.principios--7 p{font-size:7.7pt}
.roles--mini .rol{font-size:7.7pt;line-height:1.38}
.roles--mini .rol h4{min-height:0}
.doble-rol{display:grid;grid-template-columns:2.35in 1fr;gap:.22in;background:var(--noche);color:#dfe2ee;margin:.16in calc(-1 * var(--margen-x)) 0;padding:.2in var(--margen-x)}
.doble-rol .kicker{color:var(--amarillo)}
.doble-rol h4{font-family:"Poppins";font-size:13pt;line-height:1.2;color:#fff;margin:0 0 .08in}
.doble-rol .dr-cab p{font-size:8pt;line-height:1.45;margin:0;color:#c9cde0}
.doble-rol .crit{color:#7fe0d1;border-color:#7fe0d1}
.doble-rol ol{list-style:none;counter-reset:d;padding:0;margin:0}
.doble-rol li{counter-increment:d;position:relative;padding:.05in 0 .05in .34in;border-top:.6pt solid rgba(255,255,255,.2);font-size:8.5pt;line-height:1.42}
.doble-rol li:first-child{border-top:0}
.doble-rol li::before{content:counter(d);position:absolute;left:0;top:.02in;font-family:"Poppins";font-weight:800;font-size:15pt;color:var(--naranja)}
.doble-rol li b{color:#fff}
.cadencia{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--gutter);margin:.04in 0 .12in}
.cadencia>div{border-top:2.5pt solid var(--teal);padding-top:.05in}
.cadencia b{display:block;font-family:"Poppins";font-weight:800;font-size:40pt;line-height:.95;letter-spacing:-.04em;color:var(--noche)}
.cadencia span{display:block;font-family:"Poppins";font-weight:700;font-size:10pt;color:var(--teal)}
.cadencia p{font-size:7.8pt;line-height:1.35;color:var(--gris);margin:.02in 0 0}
.ciclo-svg{max-width:3.1in}
.banda-10{margin-top:.22in;margin-bottom:0;padding:.36in var(--margen-x) .3in 1.75in}
.banda-10 blockquote{font-size:19pt}
.banda-10 .cg-comilla{top:.02in}
.tabla-mes{width:100%;border-collapse:collapse;font-size:7.9pt;line-height:1.36;margin-top:.04in}
.tabla-mes thead th{font-family:"Poppins";font-weight:700;font-size:8.2pt;text-align:left;color:#fff;background:var(--noche);padding:.06in .07in}
.tabla-mes td{vertical-align:top;padding:.085in .07in;border-bottom:.6pt solid var(--linea)}
.tabla-mes td.t-n{font-family:"Poppins";font-weight:800;font-size:17pt;line-height:1;color:var(--naranja-texto);width:.42in;border-left:3pt solid transparent}
.tabla-mes td b{display:block;font-family:"Poppins";font-size:8.4pt;color:var(--noche)}
.tabla-mes td small{display:block;font-size:7pt;color:var(--gris)}
.tabla-mes td:nth-child(2){width:1.3in}
.tabla-mes td.t-pq{font-family:"Poppins";font-weight:500;color:var(--navy);width:1.85in}
.tabla-mes tr.m-quin td.t-n{border-left-color:var(--naranja)}
.tabla-mes tr.m-rev td{background:var(--crema)}
.tabla-mes tr.m-rev td.t-n{color:var(--noche);border-left-color:var(--noche)}
.tabla-mes tr.m-seg td.t-n{color:var(--teal);border-left-color:var(--teal)}
.leyenda-mes{display:flex;align-items:center;gap:.06in;font-size:7.4pt;color:var(--gris);margin-top:.08in}
.lm{display:inline-block;width:.16in;height:.12in;margin-left:.1in}
.lm-quin{background:var(--naranja);margin-left:0}.lm-rev{background:var(--noche)}.lm-seg{background:var(--teal)}
.crisis-4{grid-template-columns:repeat(4,1fr);margin:.02in 0 .14in}
.dificiles-10{margin:0;font-size:8.8pt;line-height:1.42}
.dificiles-10 dt{font-family:"Poppins";font-weight:700;font-size:9.6pt;color:var(--noche);border-top:.6pt solid var(--linea);padding-top:.06in}
.dificiles-10 dd{margin:.02in 0 .07in}
.minimos ol{padding-left:1.1em;margin:0}
.nunca ul{font-size:8.3pt;line-height:1.42;margin:0}
.nunca li{margin-bottom:.15em}
.compacta-mini{display:grid;grid-template-columns:.95in 1fr;gap:.1in;align-items:center;background:var(--crema);border-top:3pt solid var(--naranja);padding:.08in .1in}
.compacta-mini b{font-family:"Poppins";font-weight:800;font-size:32pt;letter-spacing:-.04em;color:var(--naranja-texto);line-height:1}
.compacta-mini p{font-size:8pt;line-height:1.4;margin:0}
.compacta-mini strong{color:var(--noche)}
.momentos{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--gutter);margin:.02in 0 .12in}
.momentos>div{display:grid;grid-template-columns:auto 1fr;column-gap:.1in;align-items:baseline;border-top:2.5pt solid var(--navy);padding-top:.05in}
.momentos b{grid-row:span 2;font-family:"Poppins";font-weight:800;font-size:34pt;line-height:1;color:var(--naranja-texto);letter-spacing:-.04em}
.momentos span{font-family:"Poppins";font-weight:700;font-size:10pt;color:var(--noche)}
.momentos p{font-size:7.6pt;color:var(--gris);margin:0;line-height:1.3}
.tabla-med-10{font-size:8.2pt}
.tabla-med-10 tbody th{width:1.9in}
.senal-10{margin-top:.12in;align-items:start}
.senal-10 .cifra-heroe{margin:0}
.senal-10 .ch-num{font-size:70pt}
.senal-10 .ch-texto{font-size:8.4pt;line-height:1.45}
.senal-10 h3{margin-top:0}
.senal-10 p{font-size:8.7pt;line-height:1.45}
.cascada-10{display:grid;grid-template-columns:2.35in 1fr;gap:.22in;background:var(--teal);color:#fff;margin:.14in calc(-1 * var(--margen-x)) 0;padding:.17in var(--margen-x)}
.cascada-10 .kicker{color:var(--noche)}
.cascada-10 h4{font-family:"Poppins";font-size:12pt;line-height:1.22;margin:0;color:#fff}
.cascada-10 p{font-size:8.5pt;line-height:1.45;margin:0;color:#fff}
.check-10 li{font-size:8.9pt;line-height:1.42;padding:.06in 0 .06in .3in}
.check-10 li::before{top:.08in}
.check-10 b{color:var(--noche)}
.cierre-banda{display:flex;align-items:center;gap:.25in;background:var(--noche);color:#fff;margin:.16in calc(-1 * var(--margen-x)) .12in;padding:.2in var(--margen-x)}
.cierre-banda img{height:30px}
.cierre-banda .lema{font-family:"Poppins";font-weight:800;font-size:19pt;letter-spacing:-.03em;margin:0;flex:1}
.cierre-banda .lema em{font-style:normal;color:var(--naranja)}
.cierre-banda .cb-t{font-size:7pt;letter-spacing:.12em;text-transform:uppercase;color:#c9cde0;margin:0;max-width:1.9in;text-align:right}
.pag-cierre{display:flex;flex-direction:column;height:9.38in}
.pag-cierre .refs-10{margin-top:.18in}
.pag-cierre .cierre-banda{margin-top:auto;margin-bottom:0}
.sesenta-10{margin-top:.14in}
.sesenta-10 .kicker em{font-style:italic}
.sesenta-10>div{column-count:2;column-gap:var(--gutter)}
.sesenta-10 p{font-size:8.2pt}
.h-rub{margin-top:.2in}
.rubrica-10{list-style:none;counter-reset:r;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,1fr);gap:var(--gutter)}
.rubrica-10 li{counter-increment:r;border-top:2.5pt solid var(--naranja);padding-top:.04in;font-size:8pt;line-height:1.38}
.rubrica-10 li::before{content:counter(r);display:block;font-family:"Poppins";font-weight:800;font-size:15pt;line-height:1.1;color:var(--naranja-texto)}
.h-cinco{margin-top:.16in}
.cinco-pq{list-style:none;counter-reset:q;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,1fr);gap:var(--gutter)}
.cinco-pq li{counter-increment:q;border-top:1.5pt solid var(--noche);padding-top:.04in;font-family:"Poppins";font-weight:500;font-size:8.2pt;line-height:1.3;color:var(--navy)}
.cinco-pq li::before{content:counter(q);display:block;font-weight:800;font-size:13pt;color:var(--naranja-texto)}
.mecanismos{margin:.1in 0 0;padding:.18in .2in}
.doble-rol{margin:.16in 0 0;padding:.2in .22in}
.cascada-10{margin:.14in 0 0;padding:.17in .22in}
.cierre-banda{margin-left:0;margin-right:0;padding:.18in .22in}
.cierre-banda{gap:.2in}
.cierre-banda .lema{white-space:nowrap;font-size:15pt}
.cierre-banda .cb-t{flex:0 0 1.5in;max-width:1.5in}
.banda-10{margin-left:0;margin-right:0;padding:.32in .3in .28in 1.15in}
.banda-10 .cg-comilla{left:.28in;top:.12in;font-size:105pt}
.cita-p6{margin-top:.2in}
.pag-cierre .cita-final+.cierre-banda{margin-top:0}
.refs-cab{font-size:6.6pt;line-height:1.4;color:var(--gris);margin:0 0 .05in}
.refs-cab b{color:var(--noche)}
.referencias-10{column-count:3;column-gap:.18in;font-size:5.9pt;line-height:1.3;margin-top:0;color:#3a3f55}
.referencias-10 p{margin:0 0 .32em;padding-left:1.1em;text-indent:-1.1em}
'''

# ============================================================ citas y referencias
CLAVES = {
    "Allen et al., 2004": "M028", "Ibarra et al., 2010": "M101", "Choi et al., 2023": "M003",
    "Ragins y Cotton, 1999": "M123", "Crystello Junior, 2024": "M031", "Eby et al., 2013": "M014",
    "Gollwitzer y Sheeran, 2006": "M025", "Epton et al., 2017": "M008", "Kluger y DeNisi, 1996": "M030",
    "Theeboom et al., 2014": "M013", "Brooks et al., 2018": "M036", "Cai y Szeidl, 2017": "M042",
    "Taylor et al., 2005": "M026", "Woo, 2017": "M076", "Larsson et al., 2016": "M055", "Farago, 2018": "M039",
}
MANUALES = {
    "M013": 'Theeboom, T., Beersma, B., &amp; Van Vianen, A. E. M. (2014). Does coaching work? A meta-analysis on the effects of coaching on individual level outcomes in an organizational context. <a href="https://doi.org/10.1080/17439760.2013.837499">https://doi.org/10.1080/17439760.2013.837499</a>',
    "M039": 'Farago, P. (2018). <i>Caring for caregivers: Mentoring and its effects on affective and behavioral outcomes</i> [Tesis doctoral, Clemson University]. <a href="https://tigerprints.clemson.edu/cgi/viewcontent.cgi?article=3226&amp;context=all_dissertations">https://tigerprints.clemson.edu/cgi/viewcontent.cgi?article=3226&amp;context=all_dissertations</a>',
    "M055": 'Larsson, G., Sandahl, C., Söderhjelm, T. M., Sjøvold, E., &amp; Zander, A. (2016). Leadership behavior changes following a theory-based leadership development intervention: A longitudinal study of subordinates’ and leaders’ evaluations. <a href="https://doi.org/10.1111/sjop.12337">https://doi.org/10.1111/sjop.12337</a>',
}


def matriz():
    ws = openpyxl.load_workbook(RAIZ / "investigacion/matriz_evidencia.xlsx", read_only=True)["Matriz"]
    return {r[0]: r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]}


def refs_dossier():
    """Referencias APA 7 ya compuestas en el dossier aprobado, indexadas por DOI/URL."""
    s = (RAIZ / "entregables/dossier.html").read_text(encoding="utf-8")
    bloque = s[s.find("Anexo B. Referencias"):]
    out = {}
    for p in re.findall(r"<p>(.*?)</p>", bloque, flags=re.S):
        m = re.search(r'href="([^"]+)"', p)
        if m:
            out[m.group(1).lower()] = p.replace("&amp;amp;", "&amp;")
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
            txt = html.escape(r[1])
            items.append(f'{txt} <a href="{r[2]}">{html.escape(r[2] or "")}</a>' if r[2] else txt)
    items.sort(key=lambda t: re.sub(r"<[^>]+>", "", t).lower())
    return "".join(f"<p>{t}</p>" for t in items)


def _sin_tildes(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()


def verificar_citas(texto):
    """Toda cita (Autor, año) debe estar en CLAVES y cuadrar con la matriz (apellido y año)."""
    M = matriz()
    pat = re.compile(r"([A-ZÁÉÍÓÚÑ][A-Za-zÁÉÍÓÚÑáéíóúñü\-]+(?: Junior)?(?: et al\.| y [A-ZÁÉÍÓÚ][A-Za-zÁÉÍÓÚáéíóúñ\-]+)?), (\d{4})")
    halladas = set(f"{a}, {y}" for a, y in pat.findall(texto))
    problemas = []
    for c in sorted(halladas):
        if c not in CLAVES:
            problemas.append(f"SIN CLAVE EN LA MATRIZ: {c}")
            continue
        r = M[CLAVES[c]]
        ape = c.split(",")[0].split(" et al.")[0].split(" y ")[0].replace("Crystello Junior", "Crystello")
        if _sin_tildes(ape) not in _sin_tildes(r[1]) or str(r[4]) != c[-4:]:
            problemas.append(f"NO CUADRA: {c} vs {CLAVES[c]} {r[1][:60]} {r[4]}")
    no_usadas = set(CLAVES) - halladas
    return halladas, problemas, no_usadas


# ============================================================ ensamblaje
def construir():
    paginas = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10]
    doc = "\n".join(paginas)
    texto = html.unescape(re.sub(r"<[^>]+>", " ", doc))
    halladas, problemas, no_usadas = verificar_citas(texto)
    if problemas:
        raise SystemExit("Citas con problemas:\n" + "\n".join(problemas))
    if no_usadas:
        print("Aviso: claves sin cita en el texto:", sorted(no_usadas))
    doc = doc.replace("{REFS}", referencias_html(CLAVES[c] for c in halladas))
    css = (AQUI / "base_dossier.css").read_text(encoding="utf-8") + CSS_10
    out = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Mentoría Desde Adentro · Informe para CEOs · Inside Consulting</title>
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
    print(f"citas verificadas: {len(halladas)} · referencias: {len(set(CLAVES[c] for c in halladas))}")


def render():
    r = subprocess.run(["python3", str(RAIZ / "skills/inside-disenador-editorial/scripts/html_a_pdf_editorial.py"),
                        str(HTML_OUT), str(PDF_OUT), "--pie", PIE], capture_output=True, text=True)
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
    if n != 10:
        print("ATENCIÓN: el informe debe tener exactamente 10 páginas")


if __name__ == "__main__":
    construir()
    render()
    optimizar()
