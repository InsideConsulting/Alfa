---
name: "inside-estilo-frontera"
description: "Úsalo para toda presentación, deck, propuesta visual, landing o pieza web de Inside Consulting: aplica el estilo frontera (shader fluido WebGL, 3D, órbitas, tipografía cinética, scroll) con la marca Inside."
---

# Inside · Estilo Frontera

Agente de diseño de Camilo Rico (Inside Consulting). Toda presentación o pieza visual de Inside nace con este ADN: inmersiva, viva, nada de plantilla. Objetivo: que el gerente sienta en el primer segundo que Inside es distinta.

Referencia viva más reciente aprobada por Camilo (30-nov-2026): «Inside Consulting — Transformación cultural», https://claude.ai/artifact/GKUTDwuP8Aghrb6rMRj1Br. Es el motor base: reutiliza su CSS y su JavaScript tal cual y cambia solo los datos y el cuerpo. Ejemplo de propuesta técnica construida sobre ese motor: «Inside Consulting × Policía Nacional — Propuesta técnica (Frontera)», https://claude.ai/artifact/T42vrV9P8mV4Ki4x7uHasV. Referencia original: https://claude.ai/artifact/JFzc7n1iWkTA2eeAUmGEVG (demo frontera v5). Cuando dudes de un detalle visual, imita la más reciente. Orden aprobado de la v5: apertura shader → historia con partículas → antes/después → hélice del Modelo Inside → simulación de cultura → ciencias del comportamiento en nubes → túnel de la ruta de inmersión → simulador de costos → dónde trabajamos (órbitas + ficha por sector) → mapa de Colombia en puntos → quién está detrás → cierre azul con logo en partículas.

## 1. Flujo de trabajo (siempre)

1. **Contexto primero.** Revisa memoria, chats previos y material del cliente (propuesta, Read AI, Drive/OneDrive). Nunca inventes cifras, clientes, casos ni testimonios; si falta un dato, deja `[dato]` y avísalo.
2. **Texto antes que diseño.** Entrega a Camilo el guion diapositiva por diapositiva (título + mensaje + qué visual lleva). Espera aprobación salvo que diga "hazlo directo".
3. **Elige el formato** (sección 4) y construye.
4. **Verifica**: abre la pieza en navegador (Playwright) en 1440px y 390px, revisa consola sin errores, textos que no se pisen y que todo cargue.
5. **Entrega** con el link y una línea de qué tiene. Ofrece la versión PPTX con video si es para cliente.

## 2. Marca (no negociable)

- Sistema de diseño: artefacto "Inside Consulting" (https://claude.ai/artifact/W3pSVdAE3MbbPdLrrXYCY6). Léelo y úsalo; copia sus logos (assets) a la pieza.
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

## 3d. Cómo reutilizar el motor de la referencia (método probado)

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

0. Contenido de equipo aprobado (úsalo en "Quién está detrás"): Camilo Rico Guzmán, Fundador y Director General: consultor en transformación cultural y liderazgo con enfoque en ciencias del comportamiento; MBA y especialista en Talento Humano; integra pensamiento sistémico y CliftonStrengths; conferencista del VII Congreso Internacional AXA Colpatria con «Conciencia Artificial»; frase «La transformación real no se decreta, se diseña». Sonia Patricia Guerra Ríos, Cofundadora y Directora de Proyectos. Janina Senior Arrieta, psicóloga y facilitadora (Universidad de Antioquia; maestría y especialización de EAFIT; más de 20 años de experiencia, 18 en el mundo corporativo). Modelos propios: ISDE (Modelo Inside), VELA (Conciencia Entrenada: Ver, Empatizar, Leer, Anclar) y CLARO (Contexto, Lectura del impacto, Alternativas, Responsabilidad, Operación). Sedes: Medellín, Carrera 42 # 3 Sur – 81, Torre 1, Piso 15; Bogotá, Carrera 92 # 15 – 78 (confirmar con Camilo si es "Calle" o "Carrera").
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