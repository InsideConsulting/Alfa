"""Paso a paso de cada sesión (Parte IV del informe CEO v2).

Fuente: modelo/modelo_mentoria_inside_12m.md v3, secciones 3.2 (línea de tiempo), 6.2 a 6.9 (rituales),
6.10 (formación), Anexo A (guion, menú de desacuerdo, rúbrica, guion de la persona de confianza) y
Anexo B (casos 7 y 8). Los ejemplos de "cómo suena" son ilustrativos; las frases del cuento vienen de
entregables/dossier_ceo/cuento.md (ficción). El reparto de minutos dentro de las sesiones 1 y del
seguimiento del mes 15 es criterio Inside.
"""
import html as _h

NOCHE, NART, AMA, TEAL, NAVY, GRIS = "#101A3F", "#C4580A", "#F9AA05", "#0F8E7C", "#1A2E6E", "#5d6278"


def g60(marcador, tema, ensayo, desacuerdo, cierre):
    return [(10, "Marcador", marcador, NOCHE), (30, "Tema", tema, NART), (10, "Ensayo", ensayo, AMA),
            (5, "Desacuerdo", desacuerdo, TEAL), (5, "Cierre", cierre, NAVY)]


def g90(marcador, datos, retro, ajuste, desacuerdo, cierre):
    return [(15, "Marcador del trimestre", marcador, NOCHE), (15, "Lo que dicen los datos", datos, GRIS),
            (10, "Retroalimentación a usted", retro, GRIS), (25, "Ajuste", ajuste, NART),
            (10, "Desacuerdo", desacuerdo, TEAL), (15, "Cierre", cierre, NAVY)]


FICHAS = [
    dict(n="S1", meta="Mes 1 · 60 minutos · Insight · presencial si se puede",
         obj="Conocerlo desde su historia y su aspiración, y dejar claras las reglas",
         antes="Él respondió la línea base (15′). Usted hizo su primer módulo (2 h) y releyó la hoja de trabajo. 10′ para repasar las preguntas.",
         guion=[(10, "Acuerdo", "Leen juntos la hoja de trabajo: reglas, límites de la confidencialidad, semáforo y quién es la persona de confianza.", NOCHE),
                (30, "Su historia", "Él cuenta su trayectoria y qué quiere poder hacer en 12 meses. Usted escucha y pregunta.", NART),
                (10, "Sus dudas", "Qué le preocupa del proceso y de hacerlo con su jefa.", AMA),
                (5, "Desacuerdo", "Una pregunta sobre cómo lo están planteando, o “paso”.", TEAL),
                (5, "Cierre", "Su primera tarea, escrita por él.", NAVY)],
         pq=["¿Qué quieres poder hacer dentro de doce meses que hoy no haces?",
             "¿Qué te preocupa de hacer esto conmigo, que soy tu jefa?",
             "¿Qué necesitas de mí para decirme las cosas de frente?"],
         suena="<b>Usted:</b> “Esto no es tu evaluación. Lo que me cuentes aquí no lo uso como evidencia ni lo cito. Si algo me preocupa como jefa, te lo digo de frente y en otro espacio.”",
         tarea="Pedir a tres personas (un par, un colaborador y alguien de otra área) una sugerencia de algo que podría hacer distinto. Escribir su aspiración en una línea."),
    dict(n="S2", meta="Mes 1 · 60 minutos · Insight",
         obj="Leer juntos lo que otros ven en él y elegir por dónde empezar",
         antes="Él trae las tres sugerencias y decide cuáles comparte. Usted repasa: dos preguntas antes de cualquier consejo.",
         guion=g60("¿Pudo pedir las sugerencias? ¿Qué le costó?",
                   "Lo que le dijeron y lo que él ve. Usted pregunta, no interpreta.",
                   "Solo si los dos quieren.", "Sobre el proceso.", "Su primer plan si-entonces.")),
    dict(n="S3", meta="Mes 2 · 60 minutos · Structure",
         obj="Convertir la aspiración en dos conductas que otros puedan ver, y un reto",
         antes="Usted hace el módulo 2 (el caso propio, 30′). Él trae dos conductas candidatas.",
         guion=g60("Cómo le fue con su plan.",
                   "Dos conductas foco, su jugada maestra (un reto de conducta, no una meta de negocio) y el chequeo de barreras: seis preguntas de sí o no.",
                   "Opcional.", "Sobre el proceso.", "Plan si-entonces de la conducta 1.")),
    dict(n="S4", meta="Mes 2 · 60 minutos · Structure",
         obj="Poner los escalones del año y estrenar el primer plan",
         antes="Usted hace el módulo 4 (cuando el tema es de desempeño, 30′). Él trae su plan de una página.",
         guion=g60("Su plan de la S3.",
                   "Los escalones por trimestre: del escenario más fácil al más difícil.",
                   "La primera situación real, si quieren.", "Sobre el proceso.", "Primer plan de la conducta 1, con día y lugar.")),
    dict(n="S5", meta="Mes 3 · 60 minutos · Práctica intensiva",
         obj="Practicar la conducta 1 en el escenario más fácil",
         antes="Usted hace el módulo 3 (el espacio de desacuerdo, 30′).",
         guion=g60("Qué pasó con el plan y qué lo facilitó o lo impidió.",
                   "El tema que él trae, siempre conectado con su conducta 1.",
                   "Una conversación real de la próxima semana; usted hace de contraparte.",
                   "Sobre el proceso.", "Plan si-entonces; retroalimentación sobre una conducta.")),
    dict(n="S6", meta="Mes 3 · 90 minutos · Primer encuentro de 90 minutos", t90=True,
         obj="Ver qué se movió en el trimestre, escucharlo sobre usted y ajustar el ritmo",
         antes="20′ de preparación. Él prepara su lectura del trimestre (10′). La persona de confianza habla con él (20′): primera elección. Y con usted (15′).",
         guion=g90("Él cuenta qué planes se volvieron costumbre y cuáles no.",
                   "Su propia lectura del trimestre. Usted pregunta.",
                   "Los cinco puntos de su lista, si él quiere. Usted agradece.",
                   "Qué escalón sube y si el ritmo funciona.", "Una pregunta del menú.", "Plan y acuerdo del trimestre.")),
    dict(n="S7", meta="Mes 4 · 60 minutos · Consolidación",
         obj="Llevar la conducta 1 a escenarios más difíciles; el desacuerdo pasa a sus decisiones",
         antes="10′ de preparación. Lea la línea de mitad de mes que él le envió.",
         guion=g60("Su plan y su línea de mitad de mes.",
                   "Un escenario difícil para la conducta 1.",
                   "Opcional.", "Ahora sobre sus decisiones como jefa.", "Plan para un escenario difícil.")),
    dict(n="S8", meta="Mes 5 · 60 minutos · Consolidación",
         obj="Arrancar la conducta 2 y aprender viendo a otros",
         antes="Él pidió retroalimentación a un par y habló con su segundo líder.",
         guion=g60("Su plan y lo que le dijo su par.",
                   "La conducta 2. Si sirve, usted cuenta un caso propio en 3 minutos.",
                   "Opcional.", "Sobre sus decisiones.", "Primer plan de la conducta 2.")),
    dict(n="S9", meta="Mes 6 · 90 minutos · Mitad del año", t90=True,
         obj="Medir la mitad, decidir si las conductas siguen y renovar el acuerdo",
         antes="Él responde el cuestionario (15′) y lee a sus observadores. Usted hace el módulo 5 (soltar y cerrar bien). Persona de confianza: segunda elección.",
         guion=g90("Él cuenta su semestre.", "Lo que él decida compartir de sus datos. Usted pregunta, no interpreta.",
                   "Los cinco puntos, si él quiere.", "Seguir o cambiar una conducta; repetir el chequeo de barreras si algo se estancó.",
                   "Una pregunta sobre sus decisiones.", "Acuerdo renovado para el segundo semestre.")),
    dict(n="S10", meta="Mes 7 · 60 minutos · Transferencia",
         obj="Usar las conductas donde más cuesta: junta, cliente global, negociación o crisis",
         antes="Pregúntele por escrito cuál es la situación de más alcance del mes.",
         guion=g60("Su plan y su línea.", "La situación de alto alcance que viene.",
                   "Recomendado: ensayan esa situación.", "Sobre sus decisiones.", "Plan para el escenario de alto alcance.")),
    dict(n="S11", meta="Mes 8 · 60 minutos · Transferencia",
         obj="Ampliar su red de desarrollo y hablar de carrera sin tocar la sucesión",
         antes="Él trae el mapa de su red en una página (15′).",
         guion=g60("Su plan.", "Su red y su carrera. Usted no promete ni insinúa nada sobre cargos.",
                   "Opcional.", "Sobre sus decisiones.", "Una relación de desarrollo para abrir o reactivar.")),
    dict(n="S12", meta="Mes 9 · 90 minutos · Él toma el control", t90=True,
         obj="Ver qué ya es hábito y pasarle la conducción",
         antes="Él prepara y conduce su propia lectura del trimestre. Persona de confianza: confirma con él y con usted.",
         guion=g90("Lo conduce él, completo.", "Su lectura; usted pregunta.", "Los cinco puntos, si él quiere.",
                   "Lo que falta para que conduzca solo.", "Una pregunta del menú.", "Él se da retroalimentación primero y cierra.")),
    dict(n="S13", meta="Mes 10 · 60 minutos · Autonomía",
         obj="Él conduce la sesión; usted acompaña",
         antes="Quien guarda los registros deja de enviarle recordatorios a él: ya los maneja solo.",
         guion=g60("Lo conduce él.", "Su tema; usted pregunta más y aconseja menos.", "Si él lo pide.",
                   "Sobre sus decisiones.", "Él formula su plan sin preguntas guía.")),
    dict(n="S14", meta="Mes 11 · 60 minutos · Preparar el cierre",
         obj="Escribir cómo se sostiene lo ganado cuando la estructura termine",
         antes="Recuerde: esta sesión vale lo mismo que la primera. No se aleje al final.",
         guion=g60("Lo conduce él.", "Su plan para sostenerlo: rituales, quién le da retroalimentación después y una nota para el mes 15.",
                   "Opcional.", "Sobre sus decisiones.", "Plan de sostenimiento, escrito por él.")),
    dict(n="S15", meta="Mes 12 · 90 minutos · Cierre · presencial si se puede", t90=True,
         obj="Medir, cerrar sin graduación, reconocer en privado y decidir qué sigue",
         antes="Él responde el cuestionario. Usted prepara qué cambió usted en el año. Persona de confianza: confirma. Después, su informe de una página (45′).",
         guion=g90("Él cuenta su año.", "Lo que decida compartir.", "Los cinco puntos, si él quiere.",
                   "Qué se volvió hábito y qué sigue: cerrar, verse cada trimestre o formar a otros.",
                   "La última pregunta del menú.", "Reconocimiento en privado, por conductas.")),
    dict(n="Mes 15", meta="45 minutos · Seguimiento · virtual válida", seg=True,
         obj="Ver qué se sostuvo sin la estructura",
         antes="Él responde el cuestionario y relee la nota que se escribió en el mes 11. 10′ de preparación.",
         guion=[(15, "Lo que se sostuvo", "Él cuenta qué sigue haciendo sin las sesiones.", NOCHE),
                (15, "Lo que se cayó", "Qué dejó de hacer y por qué.", NART),
                (10, "El entorno", "Qué tendría que cambiar alrededor para que vuelva.", TEAL),
                (5, "Cierre", "Un ajuste del entorno, con fecha.", NAVY)]),
]

# Preguntas, cómo suena y tarea de las fichas con guion estándar
DETALLE = {
    "S2": (["¿Qué te sorprendió de lo que te dijeron?", "¿Cuál de esas sugerencias te daría más si la practicaras?", "¿Qué cambiarías de cómo hacemos estas sesiones?"],
           "<b>Él:</b> “Dos me dijeron que decido muy rápido y no escucho.” <b>Usted, sin aconsejar:</b> “¿Dónde lo ves tú?”",
           "Ejecutar su plan y pensar dos conductas candidatas para la S3."),
    "S3": (["¿Qué haría distinto alguien que ya domina eso? ¿Qué se vería?", "¿Sabes cómo hacerlo? ¿Tu agenda lo permite? ¿Tu entorno lo facilita o lo castiga?", "¿Cuál sería tu jugada maestra este año?"],
           "<b>Él:</b> “Mi jugada maestra: en la junta del trimestre, presento una mala noticia antes de que me la pidan.”",
           "Escribir su plan de desarrollo en una página; escoger a su segundo líder y a dos observadores."),
    "S4": (["¿Cuál es el escenario más fácil para empezar?", "¿Y el más difícil que te imaginas para el trimestre 3?", "Escribe tu plan: si pasa…, entonces vas a…, el…"],
           "<b>Él escribe:</b> “Si en el comité del lunes alguien de mi equipo propone algo, entonces hago dos preguntas antes de opinar.”",
           "Ejecutar el primer plan y anotar en una línea cómo le fue."),
    "S5": (["¿Qué lo hizo fácil o difícil?", "¿Qué opciones ves?", "¿Ensayamos la reunión del jueves? Yo hago del cliente."],
           "<b>Él:</b> “No lo hice. Me ganó la urgencia.” <b>Usted:</b> “¿Qué versión más pequeña sí harías esta semana?”",
           "Dos planes ejecutados y anotados; preparar su lectura del trimestre (10′)."),
    "S6": (["¿Qué planes se volvieron costumbre y cuáles no?", "¿Qué cambiarías de cómo hacemos estas sesiones?", "¿Qué escalón subimos el próximo trimestre?"],
           "<b>Él:</b> “En la tercera sesión me aconsejaste antes de preguntar.” <b>Usted:</b> “Gracias. Lo voy a cuidar.” Y no lo rebate.",
           "Plan del trimestre. Desde ahora: una sesión al mes y una línea escrita a mitad de mes."),
    "S7": (["¿Dónde te costó más esta vez?", "¿Qué decisión mía te está costando en tu área?", "¿Qué te frena?"],
           "<b>Él:</b> “El recorte de viajes me dejó sin visitar a dos clientes.” <b>Usted:</b> “Gracias por decírmelo. ¿Qué más debería saber?”",
           "Un uso de la conducta 1 en un escenario difícil; su línea de mitad de mes."),
    "S8": (["¿A quién has visto hacer bien tu conducta 2?", "¿Qué te dijo tu par?", "Si sirve: “Te cuento algo que me pasó…”"],
           "<b>Usted, en 3 minutos:</b> “La primera vez que delegué una negociación grande, me metí a mitad de camino y le quité autoridad a quien la llevaba. Aprendí a…”",
           "Pedir retroalimentación a un par; observar a un líder en una reunión real; primer plan de la conducta 2."),
    "S9": (["¿Qué de tus datos quieres contarme?", "¿Qué crees que yo no estoy viendo?", "¿Seguimos con las mismas dos conductas o cambiamos una?"],
           "<b>Él:</b> “El entorno eres tú. En el comité me interrumpes.” <b>Usted:</b> “Gracias. ¿Me das el ejemplo más reciente?”",
           "Acuerdo renovado. Él decide con la persona de confianza si quiere formar a otros desde el mes 7."),
    "S10": (["¿Cuál es la situación de más alcance que viene este mes?", "¿Ensayamos? Yo hago de la junta.", "¿Qué harás si te interrumpen?"],
            "<b>Usted, como miembro de junta:</b> “¿Y por qué nos enteramos hasta ahora?” <b>Él</b> practica su respuesta dos veces.",
            "Un plan en un escenario de alto alcance."),
    "S11": (["¿Qué de tu carrera quieres trabajar aquí?", "¿Quién más te está ayudando a crecer?", "¿Qué relación quieres abrir o reactivar?"],
            "<b>Él:</b> “¿Me estás preparando para tu cargo?” <b>Usted:</b> “No. Esto desarrolla conductas; la sucesión la decide la junta por otro proceso. ¿Qué de tu carrera quieres trabajar?”",
            "Conversar con su segundo líder; una relación de desarrollo nueva o reactivada."),
    "S12": (["Tú llevas el marcador hoy.", "¿Qué ya te sale sin pensarlo?", "¿Qué retroalimentación te das tú primero?"],
            "<b>Él abre:</b> “Hoy empiezo yo. De los tres planes del trimestre, dos ya son costumbre.” <b>Usted</b> escucha y pregunta.",
            "Escribir solo el plan del trimestre."),
    "S13": (["¿Qué te dirías tú?", "¿Qué necesitas de mí hoy, si algo?", "¿Cómo vas a saber que lo hiciste bien?"],
            "<b>Él, al final:</b> “Llevo un rato hablando y no me has interrumpido.” <b>Usted</b> sonríe y pregunta: “¿Y qué te dirías tú?”",
            "Un plan formulado sin preguntas guía."),
    "S14": (["¿Qué rituales te quedas?", "¿Quién te dará retroalimentación después del mes 12?", "¿Qué nota te escribes para leer en el mes 15?"],
            "<b>Él:</b> “Los lunes reviso mi plan de la semana y cada dos meses hablo con mi segundo líder.”",
            "Plan de sostenimiento de una página y nota para sí mismo."),
    "S15": (["¿Qué se volvió hábito y qué sigue?", "¿Qué quieres que pase después del mes 12?", "¿Qué te gustaría que yo siguiera haciendo?"],
            "<b>Usted:</b> “En la junta de octubre presentaste la mala noticia antes de que te la pidieran. Y yo cambié algo por lo que me dijiste: ya no te interrumpo en el comité.”",
            "Agendar el seguimiento del mes 15."),
    "Mes 15": (["¿Qué se sostuvo, qué se cayó y qué necesita el entorno?", "¿Qué dice la nota que te escribiste?", "¿Qué ajuste haría la diferencia?"],
               "<b>Él:</b> “Las dos preguntas antes de opinar se quedaron. La mala noticia a tiempo se me cayó cuando cambió el comité.”",
               "Un ajuste del entorno, con fecha. Si los dos quieren, una conversación por trimestre después."),
}
for f in FICHAS:
    if f["n"] in DETALLE:
        f["pq"], f["suena"], f["tarea"] = DETALLE[f["n"]]

EXTRAS = [
    dict(n="5′", meta="Meses 4 a 12 · a mitad de mes · por mensaje o nota de voz", seg=True,
         obj="La línea de mitad de mes: que el hilo no se corte entre sesiones",
         antes="Él la envía; usted responde desde donde esté. No se archiva ni se revisa.",
         guion=[(3, "Él escribe", "“Plan: hecho / a medias / no. Obstáculo: … Ajuste: …”", NOCHE),
                (2, "Usted responde", "Una pregunta o un reconocimiento breve. Nunca una evaluación.", TEAL)],
         pq=["¿Qué ajuste vas a probar?", "¿Qué necesitas para el jueves?"],
         suena="<b>Él:</b> “Plan: no. Obstáculo: me ganó la urgencia. Ajuste: no sé.” <b>Usted:</b> “Gracias por decirlo. ¿Qué versión más pequeña cabe esta semana?”",
         tarea="Llevar el ajuste a la siguiente sesión."),
    dict(n="20′", meta="Meses 3, 6, 9 y 12 · la persona de confianza con él, sin usted", seg=True,
         obj="La conversación de la persona de confianza: que él tenga una salida que no depende de usted",
         antes="La persona de confianza no ve notas ni resultados. Después habla 15′ con usted, solo sobre el proceso.",
         guion=[(3, "Encuadre", "“Esta conversación es entre los dos. A la CEO solo le llevo lo que autorices, en mis palabras.”", NOCHE),
                (7, "Las reglas", "¿Se está respetando la separación entre la mentoría y tu evaluación?", NART),
                (5, "La elección", "¿Seguir con la CEO, pasar a tu segundo líder o pausar? (meses 3 y 6; luego, confirmar)", TEAL),
                (5, "El proceso", "¿Algo de horarios, lugar o ritmo que quieras que le transmita?", NAVY)],
         pq=["¿Ha pasado algo que te haga dudar?", "En el mes 6: ¿quieres abrir la opción de formar a otros?"],
         suena="<b>A usted:</b> “La mentoría sigue. Mensaje de proceso: conviene que las sesiones no caigan después de los comités de resultados. Ningún reclamo.”",
         tarea="Usted conoce la decisión, nunca los motivos."),
]


def _e(t):
    return t  # el contenido ya viene en HTML seguro (comillas tipográficas y <b>)


def ficha_html(f):
    clase = "ficha f90" if f.get("t90") else ("ficha fseg" if f.get("seg") else "ficha")
    total = sum(m for m, *_ in f["guion"])
    barra = "".join(f'<span style="--m:{m};background:{c}"></span>' for m, _, _, c in f["guion"])
    guion = "".join(f'<li><b>{m}′</b><span><strong>{nom}.</strong> {_e(t)}</span></li>' for m, nom, t, _ in f["guion"])
    pqs = "".join(f'<p class="fi-pq">“{_h.escape(q).replace("“", "").replace("”", "")}”</p>' if not q.startswith("Si sirve") and not q.startswith("En el mes") else f'<p class="fi-pq">{q}</p>' for q in f["pq"])
    return f'''<article class="{clase}">
  <div class="fi-cab"><span class="fi-n">{f["n"]}</span><div><p class="fi-meta">{f["meta"]}</p><h3>{f["obj"]}</h3></div>
    <div><p class="fi-meta" style="text-align:right">{total} minutos</p><div class="fi-barra">{barra}</div></div></div>
  <p class="fi-antes"><b>Antes:</b> {f["antes"]}</p>
  <div class="fi-cuerpo">
    <div><h5>Guion</h5><ul class="fi-guion">{guion}</ul></div>
    <div class="fi-voz"><h5>Preguntas textuales</h5>{pqs}<p class="suena">{f["suena"]}</p></div>
  </div>
  <p class="fi-tarea"><b>Tarea de él:</b> {f["tarea"]}</p>
</article>'''
