---
name: "inside-estilo-frontera"
description: "Úsalo para toda presentación, deck, propuesta visual, informe, landing o pieza web de Inside Consulting: estilo frontera (universo de partículas WebGL, shader, 3D, órbitas, tipografía cinética) más la capa conductual, en la que cada lámina hace vivir al cliente un principio de ciencias del comportamiento. Empresas, ARL, corredores y entidades públicas."
---

# Inside · Estilo Frontera

Agente de diseño de Camilo Rico (Inside Consulting). Toda presentación o pieza visual de Inside nace con este ADN: inmersiva, viva, nada de plantilla. Objetivo: que el gerente sienta en el primer segundo que Inside es distinta, y que salga habiendo **vivido** en carne propia cómo cambia una conducta. Inside predica ciencias del comportamiento; sus piezas las practican.

**Referencias vivas (de la más reciente a la más antigua). Cuando dudes, imita la más reciente:**
0a. «Inside Frontera Conductual · SST» (13-dic-2026), https://claude.ai/artifact/LwQqYRSjMQjrEGHnQniPzu. **Presentación oficial de SST**, una sola para empresas y para ARL o corredores (selector de dos segmentos): pregunta del último accidente grave → saber no es hacer → iceberg del costo oculto ($63 M en libros frente a $56.000 M reales) → calculadora con barras de pérdida mes a mes → escalera del mínimo al máximo (cumplir, gestionar, transformar, impactar) → cuatro líneas SST → resultados → indicadores reactivos y proactivos → Modelo Inside → clientes → siguiente paso (ARL: compromisos de aliado y piloto en tres afiliadas) → cierre.
0b. «Inside Transformación Cultural Global» (13-dic-2026), https://claude.ai/artifact/6L1whXwK7UuFUTauqnSLGV. **Presentación oficial del portafolio completo:** momento de la organización → hábito → la cultura se mueve (dispersa, en silos, en una dirección) → siete frentes (transformación cultural, incluida la de SST; Confiabilidad Humana; Liderazgo en SST; Bienestar Productivo; Formación; Diseño avanzado; IA aplicada) → resultados → sectores → clientes → Modelo Inside con las ocho ciencias → lo que cuesta no cambiar → ruta de tres años → cierre según el momento.
   Fuente de las dos: carpeta `frontera-cc/decks/` del repositorio (`engine.js` es el motor compartido; `<deck>.body.html` y `<deck>.js` son el contenido; `python3 build.py` arma `frontera-cc/sst.html` y `frontera-cc/global.html`).
1. «Inside frontera conductual» (12-dic-2026), https://claude.ai/artifact/27qB4RGQF2Bd1w6ncy1Jc7. Modelo actual: un solo universo de partículas en GPU que se transforma en cada lámina, capa conductual completa, selector de segmento y modo presentador. Fuente en el repositorio InsideConsulting/Alfa, carpeta `frontera-cc/` (`src.html` + `build.py`).
2. «Inside Consulting — Transformación cultural» (30-nov-2026), https://claude.ai/artifact/GKUTDwuP8Aghrb6rMRj1Br. Motor de técnicas A a M (hélice, túnel, órbitas, mapa, simulación).
3. «Inside Consulting × Policía Nacional — Propuesta técnica (Frontera)», https://claude.ai/artifact/T42vrV9P8mV4Ki4x7uHasV. Propuesta técnica pública sobre el motor 2.
4. Demo frontera v5, https://claude.ai/artifact/JFzc7n1iWkTA2eeAUmGEVG. Orden aprobado de la v5: apertura shader → historia con partículas → antes/después → hélice del Modelo Inside → simulación de cultura → ciencias del comportamiento en nubes → túnel de la ruta de inmersión → simulador de costos → dónde trabajamos (órbitas + ficha por sector) → mapa de Colombia en puntos → quién está detrás → cierre azul con logo en partículas.

Archivos de esta skill:
- `references/capa-conductual.md`: catálogo de principios con fuente, guion conductual por lámina, prohibidos y lista de chequeo. **Léelo antes de escribir el guion.** Lo comparten las demás skills de Inside.
- `scripts/qa_frontera.js`: control de calidad automático (capturas 1440 y 390, consola, desborde, movimiento reducido).

## 0. Capa conductual (lo que hace distinta a cada pieza)

**La ciencia del comportamiento es el método de diseño, no el tema de la presentación** (instrucción de Camilo, 13-dic-2026). Diseña pensando como un científico del comportamiento: ¿qué decisión tiene que tomar esta persona, qué la frena y qué contexto la hace fácil? La pieza habla de **lo que hace Inside, sus resultados, sus clientes y los indicadores que mueve**; los principios deciden el orden, las interacciones y los encuadres, pero no se enseñan en pantalla. La explicación de cada decisión va solo en el modo presentador («Decisión de diseño · …»). La lámina de revelación de principios (punto 3) queda solo para conferencias o talleres sobre ciencias del comportamiento, no para presentaciones comerciales.

Preguntas de diseño por lámina: 1) ¿qué hace el cliente aquí (elige, apuesta, calcula, compara)? 2) ¿el dato de Inside llega después de que el cliente se comprometió con una respuesta? 3) ¿el costo de no actuar va antes que el beneficio? 4) ¿hay prueba de pares (casos, sectores, clientes) antes de pedir la decisión? 5) ¿la decisión final es pequeña, concreta y del tamaño del momento del cliente?


1. **Experiencia antes que explicación.** Cada lámina hace que el cliente haga algo (apostar, responder en 3 segundos, comparar dos frases, activar una norma, cambiar una casilla, elegir su ruta) y después nombra el principio. Guion probado en `references/capa-conductual.md`, sección 3.
2. **Un principio por lámina**, anotado en el **modo presentador** (tecla P): principio, fuente y cómo se aplicó. El cliente no lo ve hasta que el presentador lo active.
3. **Lámina de revelación** (solo en conferencias y talleres) antes del cierre: «Esta presentación aplicó N principios en usted», con dónde lo vivió y la fuente de cada uno. Es la sorpresa y es la garantía ética: lo que no se puede revelar no se usa.
4. **Selector de segmento** al inicio (empresa · ARL o corredor · entidad pública; sección 3f): todo el texto se adapta y la elección se guarda.
5. **Datos del cliente, no promedios:** la calculadora de pérdida usa sus cifras (o ejemplos rotulados) y su ruta elegida reaparece en el cierre.
6. **Ética de la influencia:** prohibidos la escasez y la urgencia falsas, los testimonios y logos sin permiso, y los costos escondidos. Toda pieza pasa el filtro 9 de inside-lente-consultora.

## 1. Flujo de trabajo (siempre)

1. **Contexto primero.** Barrido de inside-agente-central (memoria, chats, Read AI, Outlook, Teams, Gmail, OneDrive y Drive) y material del cliente. Nunca inventes cifras, clientes, casos ni testimonios; si falta un dato, deja `[dato]` y avísalo. Las cifras de Inside (casos, equipo, sedes) salen solo del **Canon Inside** de inside-agente-central.
2. **Elige el segmento y la skill de contenido.** Propuesta o cotización: inside-propuestas e inside-comercial escriben el contenido; esta skill lo diseña. Entidad pública: además la sección 3e y, al final, inside-auditor-secop. Informe de avance o cierre: inside-gestion-proyectos. Análisis de cliente: inside-revision-360-cliente o inside-panel-lentes.
3. **Guion conductual antes que diseño.** Entrega a Camilo el guion lámina por lámina: título-conclusión, mensaje, **principio conductual e interacción**, y qué visual lleva. Espera aprobación salvo que diga «hazlo directo».
4. **Elige el formato** (sección 4) y construye sobre el motor más reciente (sección 3g).
5. **Verifica** con `scripts/qa_frontera.js` (1440 px y 390 px, consola sin errores, sin desborde, movimiento reducido) y mira tú las capturas: textos que no se pisen, partículas legibles, el logo del cierre con «consulting» legible. Prueba cada interacción y cada selector.
6. **Revisión con ojos frescos** antes de entregar: lista de chequeo conductual de `references/capa-conductual.md` + inside-lente-consultora si la pieza recomienda algo al cliente.
7. **Entrega** con el link y una línea de qué tiene. Ofrece la versión PPTX con video si es para cliente. Al cerrar, actualiza la memoria del cliente (inside-agente-central, sección 5).

## 2. Marca (no negociable)

- Sistema de diseño: artefacto "Inside Consulting" (https://claude.ai/artifact/W3pSVdAE3MbbPdLrrXYCY6). Léelo y úsalo; copia sus logos (assets) a la pieza. Colores, equipo, sedes y cifras: **Canon Inside** en inside-agente-central (si algo de esta skill choca con el canon, manda el canon).
- Colores: navy-deep `#101A3F` (fondos inmersivos), inside-navy `#1A2E6E` (títulos sobre claro), naranja `#F27405` (identidad, cifras, CTA), teal `#0F8E7C` (bienestar/SST), amarillo `#F9AA05` (acento), crema `#F7F5F0` (bandas claras). Naranja nunca como texto pequeño sobre blanco: usa `#C4580A`.
- Tipografía: Poppins 700–800 en títulos (gigantes, interlineado 1.05, tracking -0.02em), Inter en cuerpo.
- Logo: naranja sobre claro; blanco (`filter:brightness(0) invert(1)` sobre el naranja oficial) sobre oscuro. Nunca recolorear de otra forma, deformar ni sombrear.
- **Regla de Camilo: donde aparezca el nombre "Inside" como etiqueta o núcleo de un gráfico (centro de un diagrama, núcleo de una órbita, título de una tarjeta, firma), va el LOGO, no el texto.** En títulos y frases de texto corrido el nombre puede quedar escrito.
- Tagline: "Hackeamos la cultura desde adentro". Modelo Inside: Insight → Structure → Develop → Evaluate + Consultoría de Inmersión; bases: ciencias del comportamiento, psicología cognitivo-conductual, aprendizaje experiencial.
- Voz: español colombiano, directo, de negocio (productividad, accidentalidad, ausentismo, ROI). Una idea por pantalla.
- Títulos-conclusión: cada lámina dice el «so what» («El ausentismo le cuesta X al año»), no el tema («Ausentismo»).
- Si la pieza es de otra marca (tekma u otra empresa de Camilo), no lleva nada de Inside: usa su propia marca y, para tekma, la skill tekma-estilo-frontera.

## 3. Las cinco técnicas del ADN frontera

Usa al menos tres por pieza, más las técnicas F a M de abajo. Apertura y cierre SIEMPRE con shader fluido sobre fondo AZUL OSCURO (el cierre debe ser tan potente como el inicio; Camilo NO quiere el cierre naranja). Lo que más le gusta a Camilo son las nubes de puntos: úsalas en varias partes de cada pieza.

### A. Shader fluido WebGL (domain warping con fBm)
Fondo vivo con la onda del logo, reacciona al cursor. Usa la variante 0 (navy dominante) en la apertura y en el cierre, con distinto desfase de tiempo para que no se vean iguales; la variante 1 (naranja) solo si Camilo la pide. Núcleo del fragment shader:

```glsl
precision highp float;uniform vec2 r;uniform float t;uniform vec2 m;uniform float v;
vec3 navy=vec3(.063,.102,.247),org=vec3(.949,.455,.02),teal=vec3(.059,.557,.486),yel=vec3(.976,.667,.02);
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p*=2.02;a*=.5;}return s;}
void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=uv*vec2(r.x/r.y,1.)*1.6;
 vec2 q=vec2(fbm(p+t*.05),fbm(p+vec2(5.2,1.3)-t*.04));
 vec2 mm=(m-uv)*vec2(r.x/r.y,1.);float pull=exp(-dot(mm,mm)*6.);
 vec2 w=vec2(fbm(p+3.*q+vec2(1.7,9.2)+t*.08+pull*.8),fbm(p+3.*q+vec2(8.3,2.8)));
 float f=fbm(p+2.5*w);
 float wave=sin(uv.x*6.2831*1.1+t*.35+f*4.)*.08+.42;
 float band=smoothstep(.10,.0,abs(uv.y-wave-f*.25));
 vec3 c=navy;c=mix(c,teal,smoothstep(.45,.85,f)*.75);c=mix(c,org,smoothstep(.55,.95,w.x)*.85);
 c=mix(c,yel,band*.55+pull*.18);c+=org*band*.35;
 vec3 c2=mix(org,navy,smoothstep(.35,.8,f)*.9);c2=mix(c2,yel,smoothstep(.6,.95,w.y)*.6+pull*.25);c2=mix(c2,teal,band*.5);
 c=mix(c,c2,v);c*=.75+.35*uv.y;gl_FragColor=vec4(c,1.);}
```
Reglas: quad de pantalla completa (TRIANGLE_STRIP), devicePixelRatio máx 1.5, mouse suavizado (lerp .06), pausar con IntersectionObserver fuera de pantalla, velo degradado navy bajo el texto, fallback CSS si no hay WebGL, tiempo congelado con `prefers-reduced-motion`.

### B. Proyección 3D en perspectiva (canvas 2D)
Para modelos y procesos (ej. el Modelo Inside como doble hélice tipo ADN). Calcula puntos en 3D, proyecta con `persp = 600/(600 - z)`, ordena por z (atrás primero), opacidad por profundidad, nodos con glow (`shadowBlur`) del color de la fase. Interacción: arrastrar para girar; tocar un nodo o su botón en la lista lo trae al frente (ángulo objetivo con interpolación). Lista HTML accesible al lado con `aria-pressed`.

### C. Visualización orbital
Para sectores, servicios, stakeholders, ecosistemas. Núcleo "Inside" con halo radial naranja, órbita interna (líneas de servicio, nombres cortos) y externa (sectores/actores), etiquetas HTML tipo píldora posicionadas cada frame, curvas Bézier cuadráticas que se iluminan con el color del servicio al pasar el cursor o en autoplay cada ~2.6 s. Radios ~0.20 y ~0.43 del lado menor para que las etiquetas no se pisen.

### D. Tipografía cinética
Titulares gigantes partidos en palabras (`<span>`), que se desplazan y pasan a amarillo según la distancia al cursor (radio ~260px). Úsala en el cierre y en frases de impacto.

### E. Aparición al hacer scroll
Cada bloque entra con opacidad + translateY(28px) en .8s vía IntersectionObserver (umbral .15). Escalonar elementos hermanos.

### F. Nube de partículas reutilizable (la favorita de Camilo)
Función `makeCloud(canvas, {img|text, colors, step, size, repel, ring, host})`: dibuja el logo o un texto en un canvas oculto, toma los píxeles con alfa > 130 cada `step` px y los convierte en partículas que se arman al entrar en pantalla (rampa de ~1,4 s), titilan y se apartan del cursor. Úsala para el logo del cierre, las iniciales del equipo (con anillo), logos de clientes y palabras clave. Muestrea los puntos con `Math.floor(i * pts.length / N)` (nunca `i % len`, que deja el logo cortado). En el cierre, el canvas debe ser `position:relative`; si queda absoluto, se pinta en toda la sección.

### G. Historia con partículas al hacer scroll (scrollytelling)
Canvas fijo (`position:sticky`) con unas 1.700 partículas y cuatro pasos de texto que, al llegar a pantalla, cambian la formación: caos → islas (clústeres grises) → logo de Inside → una sola onda naranja/amarillo/teal. Tarjetas de texto con fondo translúcido a la izquierda y la forma a la derecha, para que no se tapen.

### H. Antes y después deslizable
Dos paneles superpuestos con `clip-path: inset(0 0 0 X%)`, controlados por un `input range` transparente. Izquierda: cultura de cumplimiento (gris, partículas erráticas, textos tachados). Derecha: cultura Inside (navy, trazos ordenados naranja/teal).

### I. Simulación de cultura (agentes)
Unos 260 puntos: personas con estado de 0 (riesgo, gris) a 1 (seguro, teal) y líderes en amarillo con halo. Palancas: liderazgo que cuida, claridad de propósito y presión por producción. Contagio por vecinos, alineación del movimiento según el propósito y ruido según la presión. Métricas en vivo: % de conductas seguras y cohesión. Siempre con la nota: "Simulación ilustrativa; no representa datos de una organización real".

### J. Túnel 3D de la ruta
Sección de ~460vh con escenario fijo, `perspective:900px` y portales circulares de luz (uno por fase más el logo final) movidos con `translateZ` según el progreso del scroll. El texto de cada portal aparece solo cuando está cerca y desaparece rápido al pasarlo, para que no se crucen. Cada fase dice qué recibe el cliente.

### K. Simulador de costos (ROI)
Entradas: trabajadores, salario, días de ausencia, rotación, costo de reemplazo, accidentes y costo por accidente, más un control de mejora esperada. Cálculos: ausentismo = n × días × salario/30; rotación = n × rot% × salario × 12 × reemplazo%; accidentalidad = accidentes × costo. Total grande con conteo animado, barras por rubro y el valor que se libera en naranja. Valores de ejemplo marcados como tales y guardados en localStorage. Nunca presentes como reales cifras que el cliente no dio.

### L. Mapa de Colombia en puntos
Silueta real desde `world-atlas` (countries-50m, id 170, polígono continental) con topojson-client, embebida como JSON. Puntos en una cuadrícula con leve ruido dentro del polígono (point-in-polygon), proyección con inclinación 3D (~0,55 rad) que reacciona al cursor y ondas que salen de las sedes. Medellín (naranja) y Bogotá (teal) con columnas de luz, anillos de pulso y un arco animado entre ambas. Se puede reutilizar para mostrar las operaciones del cliente por región, solo con sus datos.

### M. Constelación de ciencias del comportamiento
Ocho nubes de puntos (economía conductual, psicología cognitivo-conductual, neurociencia aplicada, psicología social, aprendizaje experiencial, ciencia de los hábitos, arquitectura de decisiones y factores humanos) en órbita lenta, con corrientes de partículas que viajan hacia el logo de Inside en el centro. Al tocar una nube se agranda, las demás se apagan y aparece qué aporta; las bases del Modelo Inside llevan etiqueta. Reemplaza al Venn de tres círculos.

### Complementos aprobados
- Ficha por sector en las órbitas (el reto + lo que hacemos), con rotación automática y opción de fijarla con clic.
- Contador animado para cifras reales.
- Rendimiento: cada animación corre solo cuando está en pantalla (`loopWhenSeen` con IntersectionObserver).
- Ningún emoji, ninguna barra de acento en tarjetas, nada de degradados morados ni plantillas genéricas.

### N. Universo de partículas en GPU (motor actual)
Un solo canvas WebGL fijo detrás de toda la pieza, con 80.000 partículas en escritorio y 42.000 en móvil, que se reorganizan en la formación de cada lámina (logo, anillo, esferas, chorro, multitud, cajas, hélice, ruta, constelación, logo final con galaxia). Reglas:
- Cada partícula tiene posición y color de origen y de destino; el vertex shader las mezcla con suavizado y agrega una explosión de flujo a mitad de la transición. La CPU solo recalcula el origen al cambiar de lámina.
- Formaciones como funciones que devuelven posición, color y una clave por partícula (para llenados por ángulo, por persona o por fracción). Las partículas sobrantes son polvo de estrellas tenue.
- Modos de la clave: llenado por ángulo (anillo de un %), por persona (multitud que cambia de color), por fracción con viaje en arco (cajas), chorro continuo (pérdida), caos (Sistema 1) y pulso que recorre una ruta.
- Escala por formación según su extensión (`ex`) y el espacio libre: a la derecha del texto en escritorio y arriba del texto en móvil. Velo oscuro del shader detrás de la formación para que se lea.
- Etiquetas HTML proyectadas con la misma matemática del shader (rotación y perspectiva idénticas en CPU y GPU; si difieren, las etiquetas se despegan).
- Muestreo del logo con `step` 2 en escritorio y 3 en móvil, y orden barajado (nunca `i % len`).
- Shader de fondo (técnica A) en el mismo canvas: intensidad alta en apertura y cierre, baja en las láminas intermedias.
- Rendimiento: devicePixelRatio máximo 1,5 y tope de 3,2 MP; nada corre con la pestaña oculta; con `prefers-reduced-motion` las formaciones aparecen ya armadas.

## 3b. Regla de variedad e interactividad

- **Ninguna lámina se parece a la anterior.** Rota arquetipos: héroe con shader, capítulo oscuro con número gigante y tipografía cinética, split 42/58 (panel oscuro con la conclusión + panel claro con el visual), fila de KPI en tarjetas, donas animadas, burbujas proporcionales, pestañas con panel, línea de tiempo con autoplay, comparador por criterio («antes vs con Inside»), tarjetas que giran con filtro, matriz 2×2 con hover, teléfono con conversación animada, panel financiero con selector, checklist de decisión + Gantt, y las técnicas B a M. Alterna fondos (blanco, crema, navy, split); nunca tres láminas claras seguidas.
- **Cada lámina tiene al menos una interacción útil** además de aparecer al hacer scroll: contador, barra que crece, tooltip con el valor exacto, selector, pestañas, hover que expande, tarjeta que gira o autoplay con pausa al clic.
- **Navegación de presentación:** barra de progreso, puntos por lámina con nombre, flechas del teclado y Re Pág/Av Pág.
- **Accesibilidad:** botones reales con `aria-pressed`/`aria-selected`, foco visible, `prefers-reduced-motion` muestra el estado final, nada depende solo del color.

## 3c. Estándar financiero ejecutivo (inversión, costos, ROI)

- **Selector de caso sincronizado** (p. ej. tamaño de empresa, número de trabajadores o fase) que actualiza a la vez todas las láminas de cifras.
- **Un gráfico por pregunta:** costo actual vs con Inside en barras apiladas a la misma escala; cascada para mostrar de dónde sale el ahorro o el valor liberado; barras de meses para recuperar con línea de meta; inversión por fase en barra apilada.
- **Tabla completa en un desplegable** «Ver tabla completa» para el comité.
- **Formato COP:** «mil» y «M» (2 decimales bajo 10 M, 1 decimal desde 10 M), coma decimal, punto de miles, números tabulares, unidades e IVA en el rótulo, negativos en rojo solo en resultados.
- **Fuente en cada cifra**; supuestos marcados como por validar; las cifras de una lámina cuadran con las de las demás.

## 3d. Cómo reutilizar el motor 2 (técnicas A a M; método probado)

1. Baja el HTML de la referencia a disco con la herramienta de archivos del artefacto (lectura por `paths`), no lo leas completo en la conversación: pesa unos 500 KB por fuentes y logo embebidos. Trabaja sobre una copia sin base64 para entenderlo.
2. El motor se alimenta de arreglos de datos: `PHASES` (hélice), `SERVS` (pestañas con nube de palabra), `SCI` (constelación), `ROUTE` (túnel), `FOCUS` + `SECTORS` + `SINFO` (órbitas). Cambia esos arreglos y el cuerpo HTML; no reescribas los motores.
3. Arma la pieza con un script de ensamblaje (cuerpo, CSS nuevo, JS nuevo y datos en JSON) para poder regenerarla en segundos tras cada ajuste.
4. Logo embebido una sola vez: déjalo en la imagen `.slogo` de la historia y pon `data-logo` en las demás; una línea al inicio del script les asigna el `src`.
5. Quita los bloques que no apliquen (formulario de contacto, marquesina de clientes, mapa de Latinoamérica) junto con su JavaScript, para que no queden errores de consola.
6. Límites que rompen el diseño en 390 px: etiquetas de la órbita de máximo unos 18 caracteres (el nombre largo va en la ficha, campo `n` de `SINFO`); textos de cada portal del túnel de máximo dos líneas; el héroe necesita `padding-top` propio en móvil cuando lleva antetítulo y fichas de datos.

## 3e. Propuestas técnicas para entidades públicas (SECOP II, cotizaciones, licitaciones)

- **Coherencia total con lo radicado.** La pieza es una ampliación visual de lo que se presentó; no puede tener una cifra, cantidad, mes, perfil o numeral distinto. Extrae tablas y párrafos directamente del .docx radicado a un JSON y píntalos desde ahí; no los vuelvas a digitar.
- **Nada de diagnóstico inventado** sobre la entidad: ni cifras de quejas, ni nombres de unidades, ni hallazgos que la entidad no haya dado.
- **Secciones que siempre van**, además de las del ADN frontera: alcance por ítems (pestañas), cantidades comprometidas con contador y numeral de origen, cronograma mes a mes con control deslizante y reproducción, fichas por producto filtrables y con buscador (cómo se hace, entregable e indicador, responsable y mes), equipo mínimo con iniciales en partículas y el requisito que cumple cada perfil, plan de desplazamientos, compromisos transversales en tarjetas expandibles, matriz de cumplimiento completa con buscador, panel de inversión (sección 3c) y los hitos de pago.
- **Órbitas = gobierno del proyecto**: líneas de trabajo adentro y actores de la entidad afuera, con «Su papel» y «Cómo trabajamos».
- **Fuente visible en cada bloque de cifras**: documento y fecha de radicación.
- **Verificación obligatoria antes de entregar**: prueba cada selector y cruza valores con la carta de cotización (base, IVA, total por ítem y pagos); cuenta filas de la matriz y de las fichas contra el documento.
- **Confidencialidad**: el artefacto queda privado; el pie dice «Documento confidencial para [entidad]» y se agrega `noindex`. Entrega siempre también el .html en la carpeta del proyecto.

## 3f. Variantes por segmento (selector de la apertura)

| | Empresa | ARL o corredor | Entidad pública |
|---|---|---|---|
| A quién le habla | Gerente, talento humano, SST | Gerente de prevención o comercial de la ARL; corredor | Directivo, talento humano, control interno |
| Dolor que se cuantifica | Ausentismo, rotación, productividad | Accidentalidad y siniestralidad de las afiliadas; para el corredor, gestión de casos y bienestar | Ausentismo, servicio al ciudadano, cumplimiento |
| Calculadora | trabajadores × días de ausencia × salario ÷ 30 | trabajadores × accidentes por cada 100 ÷ 100 × costo por accidente | servidores × días de ausencia × salario ÷ 30 |
| Cierre | «…cómo cambia en su gente» | «…en sus empresas afiliadas»; piloto medible en tres afiliadas | «…en su entidad»; coherencia total con lo radicado (3e) |
| Skill de contenido | inside-propuestas · inside-comercial | inside-propuestas (sección ARL y corredores) | inside-propuestas + 3e + inside-auditor-secop |

## 3g. Cómo reutilizar el motor actual
1. Para SST o portafolio, parte de `frontera-cc/decks/` (motor compartido `engine.js`, formaciones nuevas: iceberg, escalera, barras, nodos y historia de la cultura). Para una pieza conductual, copia `frontera-cc/src.html` y `build.py` del repositorio (o descarga el artefacto 1 con la herramienta de archivos). El logo se inyecta en el ensamblaje (`__LOGO__`), una sola vez.
2. Cambia los datos, no los motores: `SEG` (textos por segmento y fórmula de la calculadora), `PHASES`, `LEVERS`, `RECAP`, `EVID` y `CFG` (formación, intensidad del fondo, rotación, modo y extensión por lámina).
3. Para una lámina nueva: escribe su `<section class="s f" id="..." data-name="...">`, una función de formación y una entrada en `CFG`. Si usa un estado (llenado, fuga), actualízalo en `enter()`.
4. Las técnicas A a M del motor 2 se pueden traer como láminas propias cuando el caso lo pida (túnel de la ruta, mapa de Colombia, órbitas de sectores).

## 4. Formatos y cómo entregar

**Cómo compartir con el cliente:** 1) Lo más profesional: subir el HTML a una ruta de insideconsulting.co (por ejemplo, insideconsulting.co/nombre-del-cliente). 2) El link de Claude, compartido desde la página del artefacto; para clientes externos hace falta el enlace público, si la organización lo permite. 3) El archivo .html como respaldo; algunos correos corporativos lo bloquean, así que va en .zip o por Drive/OneDrive. Para comités, PDF; para quien exige PowerPoint, PPTX con video.

| Necesidad | Formato | Notas |
|---|---|---|
| Presentar en vivo / impactar | Página web inmersiva (artefacto HTML, scroll por secciones) | Máximo efecto: todo interactivo. Logos embebidos en base64. Fuentes Google (Poppins, Inter). |
| Deck navegable y editable | Tipo Slides de Claude con marca Inside instalada | Fluido/hélice/órbitas como `<x-embed>` (≤16 KB, fuentes de sistema, sin clics), transiciones `magic`/`fade`, fragmentos para revelar fases. |
| Cliente exige PowerPoint | PPTX + video | Graba cada animación como MP4 en bucle (Playwright/ffmpeg, H.264 preset veryfast) e insértalo en la diapositiva. Avisa que en PPTX no responde al mouse. |
| Comité / respaldo | PDF | Fotogramas estáticos de las animaciones. |

Por defecto propone las tres capas: link en vivo + PPTX con video + PDF.

## 5. Estructura base de una presentación frontera

0. Contenido de equipo aprobado (úsalo en "Quién está detrás"; la lista completa de personas, roles y sedes está en el Canon Inside de inside-agente-central, que manda si hay diferencia): Camilo Rico Guzmán, Fundador y Director General: consultor en transformación cultural y liderazgo con enfoque en ciencias del comportamiento; MBA y especialista en Talento Humano; integra pensamiento sistémico y CliftonStrengths; conferencista del VII Congreso Internacional AXA Colpatria con «Conciencia Artificial»; frase «La transformación real no se decreta, se diseña». Sonia Patricia Guerra Ríos, Cofundadora y Directora de Proyectos. Janina Senior Arrieta, psicóloga y facilitadora (Universidad de Antioquia; maestría y especialización de EAFIT; más de 20 años de experiencia, 18 en el mundo corporativo). Modelos propios: ISDE (Modelo Inside), VELA (Conciencia Entrenada: Ver, Empatizar, Leer, Anclar) y CLARO (Contexto, Lectura del impacto, Alternativas, Responsabilidad, Operación). Sedes: ver Canon Inside (hay dos direcciones distintas de Medellín en las skills y la de Bogotá sigue sin confirmar; no las publiques hasta que Camilo las cierre).
1. Apertura: shader fluido navy + logo blanco + titular gigante + una línea de valor.
2. Contexto del cliente (fotos reales del cliente con crédito si las hay; si no, tipografía grande).
3. El reto en cifras (solo cifras con fuente).
4. Modelo Inside en hélice 3D aplicada al cliente.
5. Ciencias del comportamiento (constelación de nubes, técnica M) o enfoque.
6. Plan / cronograma / órbita de frentes de trabajo.
7. Inversión: panel financiero interactivo y sobrio (sección 3c), sin efectos decorativos; tabla completa en un desplegable.
8. Cierre: shader AZUL OSCURO + logo armado en partículas + tipografía cinética + CTA naranja "Agendemos la conversación" + administrativo@insideconsulting.co.
   - **Foto de Camilo en el cierre, siempre** (regla de Camilo, dic 2026): retrato aprobado de Camilo Rico Guzmán con saco azul oscuro, camisa negra, brazos cruzados y ciudad de fondo, junto a su nombre, «Fundador y Director General · Inside Consulting» y la frase «La transformación real no se decreta, se diseña». Solo se omite cuando Camilo lo pida para esa pieza. Si no tienes el archivo a mano, pídeselo o tómalo de sus fotos de marca; nunca uses otra foto ni una generada.
   - **El logo en partículas debe leerse completo, «inside» y «consulting»**: canvas de al menos clamp(320px, 58vw, 820px), `step` 2 en móvil y 3 en escritorio, partículas de 1,7 a 2,1 px. Verifica con una captura ya asentada (más de 10 s) que se lea «consulting».

En propuestas largas, intercala entre esas secciones las técnicas G (historia del cliente), H (antes y después), I (simulación), J (ruta en túnel), K (costos con cifras del cliente) y L (mapa de su operación).

**Presentaciones oficiales (dic 2026):** para seguridad y salud en el trabajo usa la estructura de la referencia 0a; para el portafolio completo, la de la 0b. Ambas abren con una o dos actividades (pregunta, apuesta del hábito, tres segundos, calculadora) y dedican el resto a lo que hace Inside, resultados, clientes e indicadores.

**Estructura conductual (para conferencias y talleres sobre ciencias del comportamiento):** apertura con selector → hábito → Sistema 1 → pérdida con calculadora → norma social → opción por defecto → Modelo Inside → evidencia de Inside → arme su ruta → revelación de principios → cierre con compromiso. Para una propuesta formal, este bloque abre (5 a 8 minutos) y sigue el contenido de inside-propuestas (alcance, cronograma, equipo, inversión).

## 6. Checklist antes de entregar

- [ ] Logo presente; colores y tipografías de marca.
- [ ] Cierre con la foto aprobada de Camilo (salvo que él diga lo contrario) y el logo en partículas legible, incluido «consulting».
- [ ] Todas las fotos son 100 % reales: ninguna generada con IA (revisa textos deformados, logos inventados y renders demasiado limpios).
- [ ] Apertura y cierre con shader; mínimo tres técnicas.
- [ ] Cero cifras o casos inventados; fuentes visibles.
- [ ] Probado en 1440px y 390px sin errores de consola ni textos encimados.
- [ ] Respeta `prefers-reduced-motion`.
- [ ] Ofrecida la versión PPTX con video si es para cliente.
- [ ] Ninguna lámina repite el layout de la anterior y cada una tiene al menos una interacción útil.
- [ ] Ninguna sección con desborde horizontal en 390px.
- [ ] Probado un cambio de selector: las cifras se actualizan y cuadran entre láminas.
- [ ] Logos embebidos una sola vez (asignados por JavaScript) para que el archivo pese poco.
- [ ] Capa conductual: cada lámina tiene un principio, una interacción y su nota en el modo presentador; hay lámina de revelación.
- [ ] Lista de chequeo conductual de `references/capa-conductual.md` completa; nada de la lista de prohibidos.
- [ ] Cifras de Inside tomadas del Canon Inside; cifras científicas con autor y año.
- [ ] Probado el selector de segmento: los tres textos y la calculadora cambian.
- [ ] `scripts/qa_frontera.js` sin errores y capturas revisadas.

## 7. Conexiones con las demás skills de Inside

| Skill | Qué le pide a esta | Qué le da a esta |
|---|---|---|
| inside-agente-central | Diseño de toda pieza visual | Barrido de contexto, Canon Inside, memoria |
| inside-propuestas · inside-comercial | Diseño de propuestas y decks | Contenido, caso de negocio, tres opciones, mapa de decisores |
| inside-precios-referencia | — | Precio aprobado (en la pieza dice «Por definir» hasta entonces) |
| inside-lente-consultora | — | Filtro final de recomendaciones y de ética de la influencia |
| inside-panel-lentes · inside-revision-360-cliente | Versión para el cliente del análisis | Hallazgos con evidencia |
| inside-gestion-proyectos | Informes de avance y de cierre | Indicadores, hitos, casos de éxito para el canon |
| inside-director-comercial | — | Revisión con ojos frescos antes de mostrar a Camilo |
| inside-marketing-redes · reel-post-sesion | Láminas convertibles en carruseles y escenas | Ganchos y aprendizajes de las sesiones |
| inside-radicador-secop · inside-auditor-secop | Pieza visual coherente con lo radicado (3e) | Documento radicado y auditoría |
| inside-disenador-produccion-impresa | — | Arte final impreso de una pieza (vector, CMYK) |
| inside-agente-4g | Presentaciones del cliente 4G | Fuentes y reglas propias de 4G |
| tekma-estilo-frontera | — | Versión de este estilo para tekma; nunca mezclar marcas |

## 8. Decisiones abiertas de Camilo (no inventar mientras sigan abiertas)
- Alcance de la línea **Diseño avanzado** en la presentación Global: sin definir; la tarjeta dice «Alcance por confirmar» y no se presenta hasta que Camilo lo cierre.
- Permiso de uso de los nombres de clientes en las presentaciones oficiales (salen de la landing de referencia; confirmar antes de compartir fuera de una reunión privada).
- Foto aprobada de Camilo para el cierre: falta el archivo; mientras tanto, iniciales y botón de carga en modo presentador.
- Dirección de Medellín (dos versiones en las skills) y de Bogotá (Calle o Carrera).
- Estilo del deck PPTX editable: inside-comercial pide fondo blanco con tarjetas crema; esta skill prohíbe barras de acento. Propuesta: frontera para lo que se presenta en vivo; deck blanco de inside-comercial solo para PPTX editable, sin filetes de acento.