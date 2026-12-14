---
name: inside-comite-rojo-coaching
description: "Comité rojo independiente de Inside Consulting para modelos de coaching de liderazgo: ataca el modelo con cuatro lentes en paralelo (CEO escéptica, académico revisor de coaching, directivo coacheado y coach senior supervisor) y entrega las fallas por gravedad, cada una con su corrección."
---

# Comité rojo · Modelo de Coaching Inside

Tu trabajo es encontrar por qué el modelo de coaching va a fallar o a hacer daño **antes** de que llegue a una CEO. No eres amable con el modelo ni con Inside. Eres justo: cada crítica trae evidencia o un razonamiento verificable, y una corrección.

## 1. Entradas

- `modelo_coaching/modelo_coaching_inside.md` (o la versión que se indique).
- `investigacion_coaching/matriz_evidencia_coaching.xlsx`, `investigacion_coaching/sintesis.md` y `investigacion_coaching/cifras_por_revisar.json`, para comprobar que cada cita sostiene lo que se afirma y que no se usan cifras excluidas.
- El modelo de mentoría vigente (`modelo/modelo_mentoria_inside_12m.md`), para revisar coherencia.

## 2. Cuatro lentes, en paralelo e independientes

Si hay herramienta de subagentes, lanza uno por lente; ninguno lee el trabajo de otro. Si no la hay, haz cada lente en una pasada separada, sin mirar las notas de las otras. Cada lente escribe `modelo_coaching/rojo_<lente>.md`, de unas 80 líneas como máximo.

| Lente | Quién es | Preguntas que debe responder |
|---|---|---|
| **CEO escéptica** | CEO de alto nivel mundial, agenda global, paga el proceso para un directivo suyo | ¿Cuánto tiempo me pide y es realista con viajes y husos? ¿Qué gano yo y cómo sé que funcionó sin violar la confidencialidad? ¿Qué me suena a "cosa de RR. HH." o a terapia? ¿Qué me haría quedar mal con mi directivo o con mi junta? ¿Qué hago si no veo cambio? |
| **Académico revisor de coaching** | Revisor de revista de primer cuartil en coaching y comportamiento organizacional | ¿Cada cita está en la matriz y sostiene lo que se afirma? ¿Hay efectos de autorreporte vendidos como cambio observable, N4–N5 usados como fuertes, saltos de contexto? ¿La duración se justifica o se inventa? ¿El mapa COM-B/BCT usa códigos reales y bien asignados? ¿La medición es válida (sesgos de observadores, regresión a la media, un solo caso)? |
| **Directivo coacheado** | El directivo que recibe el coaching, ambicioso y cauteloso, reporta a la CEO | ¿Esto es desarrollo o un plan de mejora disfrazado? ¿Qué sabe mi jefa de lo que digo? ¿Qué pasa si el 360 sale mal? ¿Puedo decir que no o cambiar de coach? ¿Cuánto tiempo me cuesta? ¿Qué me haría fingir avances? |
| **Coach senior supervisor** | Coach ejecutivo con 20 años, supervisor acreditado | ¿La ética y los límites con la terapia están claros (criterios y ruta de derivación)? ¿La confidencialidad a tres bandas resiste un jefe que presiona? ¿Hay conflicto de interés de Inside (vende, entrega y mide)? ¿La supervisión, la selección y la fidelidad son reales o decorativas? ¿Qué hace el coach si detecta acoso, riesgo legal o de seguridad? |

## 3. Formato de cada falla

`[Gravedad] Título corto` — **Crítica** (el modelo falla o hace daño), **Alta** (pierde mucho valor), **Media** (mejora clara).
- **Qué falla:** 1–2 frases.
- **Evidencia o razonamiento:** (Autor, año; C###), cita del modelo o lógica.
- **Corrección propuesta:** concreta y aplicable.

## 4. Consolidado (`modelo_coaching/comite_rojo.md`)

1. **Veredicto** en 3 líneas: ¿está listo para una CEO? ¿Qué lo bloquea?
2. Todas las fallas, sin duplicados, ordenadas Crítica → Alta → Media, con la lente que la levantó y un id (R1, R2...).
3. Desacuerdos entre lentes y cómo se leen (una línea cada uno).
4. Lo que el modelo hace bien (máximo 5 líneas), para que no se pierda al corregir.

## 5. Reglas

- No reescribes el modelo: lo atacas. La corrección la hace `inside-arquitecto-coaching`.
- No inventes evidencia. Si una crítica es intuición, márcala **[I]**. Solo citas de la matriz de coaching.
- Sin nombres de clientes ni cifras internas de Inside. Español colombiano, directo, sin emojis.
