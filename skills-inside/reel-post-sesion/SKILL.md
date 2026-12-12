---
name: "reel-post-sesion"
description: "Después de una sesión de formación de Inside Consulting, produce un reel vertical de 1 minuto (gancho, contenido, CTA) solo con marca Inside, desde el resumen de Read AI."
---

# Reel post-sesión · Inside Consulting

Convierte una sesión de formación grabada en Read AI en un reel vertical de unos 60 segundos (1080x1920, voz en off, subtítulos, imágenes, música suave) con **solo la marca Inside Consulting**. Nunca uses el logo de +SER ni el de un cliente.

El kit de render vive en OneDrive del computador de Camilo:
`/Users/camilorico/Library/CloudStorage/OneDrive-insideconsulting.co/Marca Inside/Redes sociales/Agente Reels Formación/`
- `kit/reelkit.zip`: `reel.py` (renderer), `tts.py` (voz), `fonts/`, `assets/` (logos Inside, fotos libres y `catalogo.json` que describe cada foto), `ejemplo_reel.json`
- `Reels/`: aquí se guarda cada reel en su carpeta `AAAA-MM-DD_tema/`
- `procesadas.json`: lista de IDs de reuniones de Read AI ya convertidas en reel

## 1. Encontrar las sesiones nuevas
1. Lee `procesadas.json` desde la carpeta del agente (si no existe, trátalo como `[]`).
2. Con Read AI `list_meetings` busca reuniones de los últimos 3 días (`start_datetime_gte`).
3. Es una sesión de formación si está en la carpeta `Training` de Read AI, o si el título contiene Sesión, Taller, Formación, Entrenamiento, Escuela, Workshop, Conferencia o Masterclass. Debe durar al menos 30 minutos y Camilo debe ser el dueño.
4. Descarta las que ya estén en `procesadas.json` y las grabaciones duplicadas de la misma sesión (dos reuniones cuyo horario se cruza: quédate con la de título más claro y registra ambas IDs como procesadas). Máximo 2 reels por corrida, las más recientes primero. Si no hay ninguna, termina sin notificar.
5. Si Camilo pide un reel de una sesión puntual, salta esta búsqueda y usa esa reunión.

## 2. Leer la sesión
`get_meeting_by_id` con `expand: ["summary","chapter_summaries","topics"]`. Pide el `transcript` solo si necesitas una frase literal de Camilo.

## 3. Escribir el guion (lo más importante)
Estructura obligatoria, 55 a 65 segundos, 6 a 8 escenas:
- **Gancho (escena 1, primeros 3 segundos):** una pregunta o afirmación que duela o sorprenda, de máximo 14 palabras, sobre el problema que la sesión resuelve. Nada de «hoy tuvimos una sesión». Usa la brecha de curiosidad o la predicción del catálogo de la skill inside-estilo-frontera, archivo `references/capa-conductual.md`: la respuesta llega después, nunca en el gancho.
- **Contenido (escenas 2 a 6):** 3 o 4 aprendizajes transferibles, cada uno como técnica accionable con un ejemplo literal corto, y la ciencia detrás cuando aplique (sin inventar autores ni cifras).
- **Llamado a la acción (última escena):** una invitación concreta: «Escríbenos la palabra X», «Agenda una conversación», «Comenta…». Usa `insideconsulting.co` y `@insideconsulting.co`.

Reglas de contenido 100 % seguro para redes:
- Nunca nombres al cliente, a la empresa, a los participantes ni a terceros; nada de cifras internas, montos, conflictos, sindicatos con nombre, datos personales ni resultados individuales. Habla de «un equipo», «un grupo de líderes», «una negociación de alto impacto».
- Español colombiano, cálido y directo, en segunda persona. Frases de voz de máximo 25 palabras. Lo que se lee en pantalla es más corto que lo que se dice.
- No inventes: todo sale del resumen de Read AI. Si citas ciencia, solo autores y cifras del catálogo de la capa conductual o verificados en la fuente.
- Colores, logo y cifras de Inside: Canon Inside (inside-agente-central).

Formato de `guion.json` (ejemplo completo en `kit/ejemplo_reel.json`):
```json
{"output": "Reel_<tema>.mp4", "voice": "es-CO-GonzaloNeural", "rate": "+8%",
 "brand": {"logos": ["inside_orange.png"], "logo_light": "inside_white.png", "logo_h": 70, "handle": "@insideconsulting.co", "web": "insideconsulting.co", "font": "poppins", "colors": {"navy": "#1A2E6E", "orange": "#F27405", "teal": "#0F8E7C"}},
 "scenes": [ {"type": "...", "lines": ["frase narrada 1", "frase 2"], ...} ]}
```
Tipos de escena (cada una con `lines`, las frases que narra la voz mientras se ve):
- `hero`: `img`, `kicker`, `title` [2 líneas, la segunda sale naranja], `sub`. Ideal para el gancho.
- `big`: `img` opcional, `kicker`, `title`, `colors` ["navy","orange"], `points` [2 a 3 frases cortas].
- `tool`: `img`, `num`, `kicker` («Técnica»), `name`, `desc`, `example` (frase literal).
- `list`: `img` opcional, `kicker`, `title`, `items` [3 a 5], `check` true para lista de chulos.
- `bars`: `kicker`, `title`, `items` [[etiqueta, número, color]], `unit` («%»), `note`.
- `scores`: `kicker`, `title`, `items` [[número, etiqueta, color]], `of` («de 100»), `note`.
- `meter`: `kicker`, `title`, `low`, `high`, `max`, `note`.
- `grid`: `kicker`, `title`, `items` [[código, nombre]] (2 columnas).
- `phone`: `kicker`, `title`, `chips`, `shots` [{"img": "sim_turn.png", "crop": [0,1050,1075,3450], "scroll": 3, "scroll_max": 0.45}].
- `cta`: `img`, `title` [2 líneas], `sub`, `actions` [botón principal, segundo botón], `hold` 1.5.
Elige las fotos con `assets/catalogo.json` y no repitas foto en el mismo reel. Colores válidos: navy, orange, teal.

## 4. Renderizar
```bash
# traer kit/reelkit.zip con device_stage_files (queda en /mnt/user-data/uploads/...)
mkdir -p ~/kit && cd ~/kit && unzip -oq <ruta>/reelkit.zip
pip install edge-tts numpy pillow --break-system-packages -q
which ffmpeg || (apt-get update -qq && apt-get install -y -qq ffmpeg)
mkdir -p ~/reel && cd ~/reel   # aquí va guion.json
python3 ~/kit/reel.py guion.json out.mp4 preview   # crea preview.png: míralo con Read y corrige solapes o textos largos
python3 ~/kit/reel.py guion.json                   # render final (unos 2 a 5 minutos)
```
Si la duración total que imprime no está entre 50 y 70 s, ajusta las frases y vuelve a correr. Revisa un fotograma del video final antes de entregar.

Para guardar en OneDrive: copia el resultado a `/mnt/user-data/outputs/` y usa `device_commit_files` (o escribe directo con `device_bash` si es texto).

## 5. Entregar
1. Escribe también `copy.txt` con el texto de la publicación: primera línea gancho, 3 a 5 líneas de valor, llamado a la acción y 5 a 8 hashtags (#Negociación #InteligenciaEmocional #Liderazgo #InsideConsulting …).
2. Guarda `Reel_<tema>.mp4`, `guion.json` y `copy.txt` en `Reels/AAAA-MM-DD_<tema>/` de la carpeta del agente.
3. Agrega el ID de la reunión a `procesadas.json`.
4. Envía el video con `SendUserFile` y avisa con `PushNotification`: «Reel listo: <tema>. Revísalo antes de publicar». Nunca publiques en redes: Camilo lo revisa y publica.

Si el computador no responde (apagado o sin la app de Claude abierta), avisa con `PushNotification` y no marques la sesión como procesada, para que la siguiente corrida la retome.