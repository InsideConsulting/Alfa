# Dirección de arte · Dossier CEO "Mentoría Desde Adentro"

Inside Consulting · Director de arte y diseño editorial · 14-dic-2026
Fuente de fondo: `modelo/modelo_mentoria_inside_12m.md` (v3) y `entregables/informe_ejecutivo_ceo.html` (esqueleto aprobado). No se cambian fondo, cifras ni citas.

## 1. Concepto: "la partitura del año"

Una mentoría de 12 meses no es una lista de tareas: es un ritmo. Quincenal en los meses 1 a 3 (6 sesiones), mensual en los meses 4 a 12 (9 sesiones), revisiones de 90 minutos en los meses 3, 6, 9 y 12, seguimiento en el 15. Dibujado sobre doce líneas verticales (los meses), ese ritmo se ve como una partitura: notas apretadas al inicio, que se espacian y se apagan hacia el final, cuando el directivo toma el control.

La partitura es el único motivo gráfico del dossier. Aparece completa en la portada, como "línea de tiempo memorable" en la Parte IV y, en miniatura, en cada apertura con el tramo de esa parte encendido. La CEO aprende la forma del año sin leerla.

- Lectora: CEO de nivel mundial, lee en vuelos y entre juntas. Debe entender cada página con el titular-conclusión y su pieza destacada; ejecutar sola con las fichas del final.
- Voz: "usted", la misma del informe ejecutivo aprobado. Titulares que concluyen, no que anuncian.

## 2. El cuento: cada capítulo abre una parte

Decisión: **los 7 capítulos del cuento abren las 7 partes**, en vez de agruparlos como "Parte I: la historia".

Por qué: (1) el cuento ("El café que se enfría") es cronológico, del mes 1 al 15, igual que el método: cada capítulo cae justo antes de la parte que explica lo que acaba de pasar en la historia; (2) cada parte arranca en la emoción (qué siente quien mentorea) y baja al cómo; (3) rompe la densidad técnica cada 4 o 6 páginas con una página que respira; (4) la línea "Lo que pasó aquí" de cada capítulo se compone como puente gráfico al método. La versión de 60 segundos va en el sumario, para quien solo hojea.

Correspondencia: cap. 1 "El café siempre caliente" → Parte 1 Por qué hacerlo · cap. 2 "Las tres puertas" → Parte 2 El modelo y el arranque · cap. 3 "Si pasa esto, entonces" → Parte 3 La conversación · cap. 4 "La línea que dice no" → Parte 4 El año · cap. 5 "Treinta minutos desde un aeropuerto" → Parte 5 Cuando se complica · cap. 6 "La mala noticia antes de que la pidan" → Parte 6 Soltar el control · cap. 7 "Sin aplausos" → Parte 7 Cerrar y medir con honestidad.

Tratamiento: apertura a sangre con el número gigante (01–07), la frase del capítulo (`cuento_citas.md`) como cita destacada y la partitura en miniatura con el tramo de meses del capítulo encendido; en la página siguiente el capítulo completo, sin recortes, a dos columnas de revista (Inter 9,6 pt), capitular naranja y la línea "Lo que pasó aquí" como puente. Marcadores `<!-- CUENTO_CAP_n -->` … `<!-- /CUENTO_CAP_n -->` en el HTML; `skills/inside-disenador-editorial/scripts/integrar_cuento.py` los llena desde `cuento.md` y `cuento_citas.md`.

## 3. Estructura por partes, paleta y ritmo

| # | Parte | Apertura (fondo · acento) | Contenido | Págs. aprox. |
|---|---|---|---|---|
| — | Portada | Noche #101A3F · partitura naranja | Título, bajada, edición privada | 1 |
| — | Cómo usar · Sumario · En una página | Blanco · naranja | Sumario, leyenda evidencia/criterio, 4 cifras héroe, 5 reglas de oro | 2 |
| 1 | Por qué hacerlo | Noche · naranja | Evidencia en 30 segundos (cifras con fuente), por qué 12 meses con honestidad, qué no se promete | 1 + cuento + 2 |
| 2 | El modelo y el arranque | Navy #1A2E6E · naranja | Promesa, 7 principios, 4 fases (Modelo Inside: Insight → Structure → Develop → Evaluate), 5 roles, mapa de horas, las dos primeras semanas | 1 + cuento + 3 |
| 3 | La conversación | Naranja · noche | Ciclo de sesión de 60 min (y 30 en crisis), guion, preguntas, menú de desacuerdo, rúbrica | 1 + cuento + 2 |
| 4 | El año | Teal #0F8E7C · amarillo | Partitura completa de 12 meses, escalones, mes a mes (usted, él, pregunta del mes, señal), revisiones de 90 min | 1 + cuento + 5 |
| 5 | Cuando se complica | Noche · naranja | Doble rol, semáforo, protocolo amarillo, protección sin anonimato, sucesión, resto del equipo, situaciones difíciles, preguntas frecuentes, modo crisis, mínimos, versión compacta | 1 + cuento + 4 |
| 6 | Soltar el control | Crema #F7F5F0 · naranja texto | Retirar el andamio (meses 9 a 11), módulo 5, cascada | 1 + cuento + 2 |
| 7 | Cerrar y medir con honestidad | Amarillo #F9AA05 · noche | Cierre, mes 15, quién ve qué, señal de cambio, medición, informe de una página, termómetro de evidencia, límites y riesgos | 1 + cuento + 3 |
| — | Caja de herramientas | Crema, fichas con línea de corte | 6 fichas desprendibles: tarjeta de sesión, hoja de la díada, política, diagnóstico y plan, guiones (garante, anuncio, sesión 1, asincrónico), calendario e informe | 6 |
| — | Referencias · Contraportada | Blanco · noche | APA 7 a dos columnas; logo blanco y lema | 3 |

Ritmo: nunca dos páginas de solo texto seguidas. Cada página tiene un punto focal (cifra héroe, infografía, cita o ficha). Patrón por parte: apertura oscura o de color → cuento que respira → página-infografía → página densa con lateral → página de guion.

## 4. Sistema tipográfico

- Poppins ExtraBold 800: titulares-conclusión 26–34 pt, números de apertura (330 pt), cifras héroe (60–118 pt). Interletra negativa (-0,035 em).
- Poppins SemiBold 600: citas destacadas 14–25 pt, títulos de ficha.
- Inter 400/600: cuerpo 9,8 pt / 1,62; entradilla 12,5 pt navy; notas y fuentes 7–7,6 pt gris #5d6278.
- Antetítulo en versalitas solo como marcador de parte (color de la parte), no sobre cada bloque.
- Nada de texto naranja pequeño sobre blanco: se usa #C4580A.

## 5. Infografías (SVG nativo, sin raster)

1. **Partitura del año** (portada, aperturas y Parte IV): 12 meses + mes 15, 15 sesiones, revisiones de 90 min como notas grandes, garante, mediciones, asincrónicos, fases como bandas.
2. **Ciclo de la sesión**: anillo de 60 minutos en cinco arcos proporcionales (10/30/10/5/5) y versión de 30.
3. **Mapa de horas**: barras pareadas CEO (#C4580A) y directivo (#0F8E7C) por mes, promedio de 2,3 h como referencia, etiquetas directas. Paleta validada con `dataviz/scripts/validate_palette.js` (pasa las cinco pruebas en modo claro).
4. **Escalones del año**: cuatro escalones por trimestre.
5. **Revisión de 90 min**: barra segmentada 15/15/10/25/10/15.
6. **Semáforo**: verde, amarillo, rojo siempre con palabra, nunca solo color.
7. **Quién ve qué**: círculos concéntricos (solo él · usted · garante · junta).
8. **Termómetro de evidencia**: firmeza de cada parte del modelo en escala ordinal de un solo tono (de "sin evidencia" a "media-alta").

## 6. Producción

Resultado: 48 páginas carta (10 a sangre sin pie). HTML `entregables/dossier_ceo/dossier_ceo.html` → `skills/inside-disenador-editorial/scripts/html_a_pdf_editorial.py` (páginas a sangre sin pie: portada, aperturas, contraportada; pie con logo y folio par/impar en el flujo) → `entregables/Dossier_CEO_Mentoria_Desde_Adentro.pdf`. Revisión de cada página a 45 ppp.
