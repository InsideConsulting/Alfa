# Protocolo · Coaching de liderazgo para cambiar conductas

Inside Consulting · Investigador doctoral · **Revisión exploratoria sistemática** (orientada por PRISMA-ScR) · Método: `skills/inside-investigador-mentoria/SKILL.md` · Búsquedas y verificación: 14-dic-2026

## 1. Preguntas de investigación

Tomadas de `preguntas.md`:

1. **Concepto y teoría.** Qué es el coaching de liderazgo y ejecutivo, en qué se diferencia de la mentoría, la consultoría, la formación y la terapia, y qué teorías lo explican.
2. **Modelos y enfoques con evidencia de aplicación.** GROW y variantes, cognitivo-conductual, centrado en soluciones, ACT, 360 y stakeholders, conductual, jefe como coach, equipos, grupal, digital o con IA, y modelos de firmas.
3. **Resultados y fallas.** Qué produce, qué tamaños de efecto reportan los meta-análisis, cuáles son los ingredientes activos y cuándo falla o hace daño.
4. **Cambio de conducta del líder y su sostenimiento.** Evidencia de cambio observable medido por otros, transferencia, sostenimiento y papel del jefe, pares, colaboradores y contexto.
5. **Contexto.** América Latina y culturas de alta distancia de poder, como Colombia.
6. **Mecanismos conductuales.** Técnicas de cambio de conducta (BCT) y mecanismos (metas, intenciones de implementación, retroalimentación, autoeficacia, hábitos, práctica deliberada, seguridad psicológica, autorregulación), y afirmaciones populares sin evidencia.

## 2. Organización

Cuatro subagentes en paralelo, sin leer el trabajo de los demás, y un verificador posterior:

| Subagente | Preguntas | Registros identificados (`crudo_*.jsonl`) | Incluidos |
|---|---|---|---|
| A · Fundamentos y mecanismos | 1 y 6 | 916 | 60 |
| B · Modelos y enfoques | 2 | 1.050 | 60 |
| C · Resultados, fallas y cambio observable | 3 y 4 | 1.015 | 69 |
| D · América Latina y distancia de poder | 5 | 1.100 | 51 |
| **Total** | | **4.081** | **240** |

E · Verificador: comprobó cada referencia contra OpenAlex, Crossref o DOI (título y año ±1) y cada cifra contra el resumen o el texto completo leído.

## 3. Cadenas de búsqueda y bases, por fecha

Todas las búsquedas se hicieron el **14-dic-2026**. OpenAlex se consultó con `scripts/buscar_openalex.py` (25 resultados por consulta salvo que se indique).

### 3.1 Subagente A (preguntas 1 y 6), OpenAlex, 36 consultas

Con filtro `from_publication_date:2000-01-01` salvo indicación: executive coaching meta-analysis · workplace coaching meta-analysis · executive coaching systematic review · leadership coaching systematic review · coaching definition mentoring therapy distinction · cognitive-behavioural coaching randomized · solution-focused coaching randomized controlled · coaching goal attainment self-regulation · positive psychology coaching (`type:review`) · adult development coaching constructive-developmental · coaching behaviour change techniques taxonomy · coaching implementation intentions · coaching working alliance outcomes · coaching mechanisms of change self-efficacy · neuroscience coaching neurocoaching critique (3 resultados) · executive coaching (`type:dissertation`) · leadership coaching behavior change (`type:dissertation`) · coaching psychology theory (`type:review`) · brain-based coaching neuroscience leadership · neuromyths organizational training · coaching versus counselling therapy boundaries · manager as coach managerial coaching review · intentional change theory coaching · coaching feedback multisource 360 executive improvement · acceptance and commitment coaching workplace randomized · coaching transformative learning experiential learning leaders · coaching ejecutivo revisión · coaching liderazgo tesis doctoral · coaching executivo revisão sistemática · coaching self-reflection insight goal attainment · coaching habit formation behaviour maintenance · coaching psychological safety leader · self-determination theory coaching autonomy support workplace · behaviour change techniques leadership development intervention · behavior change technique coding coaching sessions · deliberate practice leadership development coaching.

Complementarias: OpenAlex por DOI (37 DOI de textos fundacionales; 35 hallados, 2 con 404) y por título (5 consultas); Europe PMC (`"executive coaching" AND (meta-analysis OR "systematic review")`, 83 resultados); Crossref (resúmenes de 9 DOI); Semantic Scholar por lotes (9 DOI); Unpaywall (18 DOI); búsqueda web (2 consultas).

### 3.2 Subagente B (pregunta 2), OpenAlex, 42 consultas

GROW model coaching · cognitive behavioral coaching randomized controlled · solution-focused cognitive-behavioural coaching randomised · acceptance and commitment coaching workplace · multisource feedback executive coaching · 360-degree feedback coaching leadership improvement · stakeholder centered coaching · managerial coaching meta-analysis · manager as coach employee outcomes · supervisory coaching behavior · team coaching effectiveness · group coaching leadership development · digital coaching artificial intelligence coach (desde 2015) · AI coaching chatbot goal attainment (desde 2015) · executive coaching program evaluation leadership behavior · leadership coaching randomized · executive coaching y leadership coaching program evaluation (`type:dissertation`) · workplace coaching meta-analysis · coaching systematic review organizations · online coaching versus face-to-face (desde 2010) · peer coaching leadership · behavioral coaching executives · coaching de liderazgo · coaching executivo · positive psychology coaching intervention randomized · Center for Creative Leadership coaching · Goldsmith feedforward leadership follow-up coaching · managerial coaching systematic review · team coaching meta-analysis · group coaching randomized controlled trial · acceptance commitment therapy coaching randomized employees · solution-focused coaching workplace controlled study · coaching skills training managers randomized · virtual coaching leaders effectiveness · mindfulness-based coaching randomized leaders · immunity to change coaching · internal coaching program organization evaluation · coaching transfer of training leadership program · coaching psychology meta-analysis randomized · motivational interviewing coaching managers · coaching ejecutivo efectividad.

Complementarias: Crossref (27 consultas de verificación por autor y título); Unpaywall (15 DOI); Europe PMC (2 textos completos); ERIC (`title:"executive coaching"`, 24 resultados); búsqueda web (Goldsmith; evaluación de coaching de CCL).

### 3.3 Subagente C (preguntas 3 y 4), OpenAlex

Con filtro `from_publication_date:2000-01-01`: coaching meta-analysis workplace · executive coaching meta-analysis · leadership coaching meta-analysis · executive coaching systematic review outcomes · coaching effectiveness meta-analysis working alliance · negative effects of coaching · executive coaching randomized controlled trial · multisource feedback coaching leadership behavior change · executive coaching 360 feedback longitudinal · coaching transfer of training sustainability · internal versus external coach · manager supervisor support executive coaching outcomes · coaching efectividad liderazgo · coaching executivo resultados · coaching leader behaviour subordinates ratings · coaching follow-up maintenance leadership. Con `type:dissertation`: executive coaching dissertation · leadership coaching behavior change · Comparing feedback, training, and executive coaching on leadership behavior. Otras: coaching relationship outcomes meta-analysis (desde 2010) · health coaching meta-analysis (desde 2015, para excluir) · coaching outcomes moderators meta-analysis (desde 2014) · títulos con "meta-analysis" (desde 2014 y 2018) y "systematic review" (desde 2014). Búsquedas por título conocido: 42 consultas. Ronda de saturación (15 por página): 7 consultas de 2010–2024 en adelante.

Complementarias: Semantic Scholar por lotes; Crossref (resúmenes por DOI); Unpaywall; búsqueda web (4 consultas, cifras secundarias no usadas); texto completo de frontiersin.org y journals.plos.org.

### 3.4 Subagente D (pregunta 5), OpenAlex, 44 consultas

executive coaching y coaching con `authorships.countries:CO` · coaching ejecutivo · coaching de liderazgo · coaching gerencial · coaching executivo · coaching de liderança · executive coaching (BR, MX, CL) · leadership coaching (AR) · coaching (PE, desde 2005) · executive coaching culture power distance · cross-cultural coaching · coaching Latin America · coaching collectivist culture · coaching y coaching ejecutivo (`type:dissertation`, CO) · coaching (ES, desde 2005) · managerial coaching (CO, MX, BR, CL, AR, PE) · managerial coaching culture · coaching power distance · paternalistic leadership Latin America · liderazgo paternalista · GLOBE leadership Latin America culture · cultura y liderazgo organizacional América Latina · coaching Hofstede · supervisor coaching employee performance Latin America · coaching psicología regulación profesión · coaching ontológico · coaching evaluación eficacia directivos · coaching autoeficacia ejecutivos · coaching (tesis MX, CL, AR, PE, BR) · leadership development program evaluation Colombia · liderazgo Colombia distancia de poder · líder coach empleados percepción · coaching sales managers frontline employees self-regulation · y 7 búsquedas por título conocido (El Jefe; Pousa; paternalismo; coaching ontológico; regulación en Brasil; GLOBE Colombia; silencio organizacional en Colombia).

Complementarias: Crossref (7 DOI); SciELO Brasil (1 PDF leído completo); búsqueda web (8 consultas).

## 4. Criterios

**Inclusión.**
- Coaching de liderazgo, ejecutivo, laboral o gerencial en contexto organizacional; también académico o de salud si informa sobre mecanismos o es evidencia análoga declarada (p. ej., C006 sobre BCT en coaching de salud).
- Con datos o síntesis de datos; tesis doctorales con método explícito; textos conceptuales y fundacionales para la pregunta 1 y críticas para la 6.
- Fuentes de mecanismos generales fuera del coaching (metas, intenciones de implementación, feedback, hábitos), marcadas como tales en la matriz.
- Ventana 2000–2026 más textos fundacionales anteriores (p. ej., Kilburg, 1996; Kluger y DeNisi, 1996).
- Jerarquía CEBMA, con prioridad a los niveles 1–3.

**Exclusión** (motivo registrado):
- Coaching deportivo, docente o instruccional, de pacientes, de salud o quirúrgico sin foco en liderazgo o mecanismos.
- Textos sin datos ni aporte conceptual; opinión o divulgación.
- Tesis de pregrado y especialización sin método empírico (unas 40 en la región).
- Registros sin resumen ni texto accesible (no sostienen hallazgos): p. ej., de Haan et al. (2016), Ely et al. (2010), Tomoiagă y David (2023), Montaña Narváez (2024), Mateus Jiménez (2024).
- Revisiones regionales de baja calidad metodológica; protocolos sin resultados; duplicados y versiones de conferencia.
- Exclusión por tope de cada subagente o por superposición entre subagentes.

## 5. Conteo tipo PRISMA

| Etapa | n |
|---|---|
| Registros identificados en OpenAlex (líneas de `crudo_*.jsonl`: A 916 · B 1.050 · C 1.015 · D 1.100) | **4.081** |
| Más registros de bases complementarias (Europe PMC, ERIC, Crossref, Semantic Scholar, SciELO, web) | no totalizado por todos los subagentes |
| Únicos dentro de cada subagente (A 810 · B 611 tras la primera ronda · C 651 · D 968) | no deduplicado entre subagentes antes del cribado |
| Revisados por título y resumen como potencialmente pertinentes (A ≈ 300 · B no registrado · C ≈ 150 · D ≈ 180) | aproximado |
| Evaluados en detalle (A 85 · B 89 · C y D no registrado) | parcial |
| **Incluidos por los subagentes** (A 60 · B 60 · C 69 · D 51) | **240** |
| Verificados en la primera pasada | 234 / 240 |
| Corregidos (2): Jones et al. (2016), la tesis se reemplazó por el meta-análisis publicado en *Journal of Occupational and Organizational Psychology*, misma obra (DOI 10.1111/joop.12119); MacKie (2015), título completado | 2 |
| Descartados por no verificables (4): tres tesis sin DOI ni identificador verificable y una guía del Colegio Colombiano de Psicólogos (2026) sin identificador (hoja "Excluidas (no verificadas)") | −4 |
| Verificados | 236 |
| Duplicados entre subagentes eliminados | −51 |
| **Fuentes en la matriz final** | **185** |

**Matriz final (C001–C185).** Lectura: 12 en texto completo (C001, C004, C005, C013, C024, C037, C040, C045, C051, C076, C097, C158), 167 en resumen y 6 solo en metadatos (C048, C055, C119, C129, C178, C183). Nivel de evidencia: N1 = 32 · N2 = 37 · N3 = 36 · N4 = 28 · N5 = 52. Por pregunta (una fuente puede servir a varias): P1 = 22 · P2 = 60 · P3 = 43 · P4 = 22 · P5 = 50 · P6 = 38. Tesis: 12.

**Cifras.** Toda cifra de la síntesis se comprobó en el resumen o en el texto completo. Las cifras no halladas en el resumen de OpenAlex (`cifras_por_revisar.json`) se aceptaron solo cuando la fuente se leyó completa (C004, C005, C045, C051, C158) o se confirmaron después (C029, d = 0,65). El 84,6 % de difusión de Hermans et al. (2011, C128) no se confirmó y no se usa; de esa fuente solo se usa el hallazgo cualitativo.

**Saturación.** Las rondas finales de A, B, C y D aportaron estudios nuevos (2024–2026, inmunidad al cambio, coaching grupal) pero ningún meta-análisis nuevo de coaching de liderazgo ni modelos nuevos con evidencia. Los subagentes pararon por saturación o por el tope de 60 del encargo (C llegó a 69 porque la pregunta 4 exigía estudios con medición por otros).

## 6. Bases que fallaron o se limitaron

- **Semantic Scholar:** búsqueda por palabra clave con 429 (límite de velocidad) en A, B y D; el endpoint por lotes funcionó tras esperar (A y C).
- **Crossref:** respondió, pero sin resúmenes para los DOI consultados; algunas respuestas no JSON que se reintentaron.
- **Repositorios institucionales bloqueados por el proxy de red (403 o DNS):** Surrey, Reading, Aston, Oxford ORA, Oxford Brookes, UvA, Open Universiteit, Cardiff, City, Konstanz, Liverpool, CORE, Goldsmiths, Western Michigan, KU Leuven, Lakehead, hdl.handle.net, econbiz, entre otros. Impidieron leer completos Jones et al. (2016), Theeboom et al. (2014), Bozer y Jones (2018), Athanasopoulou y Dopson (2018) y otros.
- **Bases regionales:** search.scielo.org y redalyc.org (403); repositorios de la U. de Chile, U. del Rosario e Icesi bloqueados; Dialnet y CORE respondieron en portada pero no se usaron a fondo.
- **Sitios profesionales:** marshallgoldsmith.com, instituteofcoaching.org, heighpubs.org, research portal de la ICF y hofstede-insights.com bloqueados.
- **Editoriales** (Sage, Taylor & Francis, Emerald, Wiley): devolvieron HTML de control en vez de PDF.
- **No consultadas:** ProQuest, OATD, APA PsycNet en texto completo y Scopus o Web of Science (sin acceso).

## 7. Limitaciones

1. **Lectura mayoritariamente de resúmenes.** Solo 12 de 185 fuentes se leyeron completas. Los moderadores, los intervalos y las limitaciones de la mayoría de los meta-análisis no se pudieron revisar.
2. **Búsqueda centrada en OpenAlex.** Sin Scopus, Web of Science, PsycINFO ni ProQuest; los conteos de las bases complementarias no se totalizaron. No es una revisión completa: es exploratoria sistemática.
3. **Conteo PRISMA incompleto en las etapas intermedias.** La deduplicación se hizo dentro de cada subagente y después en la matriz; los números de cribado de B, C y D son aproximados o no se registraron.
4. **Cribado por un solo revisor por subagente**, sin doble codificación ni medida de acuerdo.
5. **Discrepancias menores entre notas y matriz.** Por ejemplo, las cifras de proceso frente a resultado de Cannon-Bowers et al. (2023, C005) difieren entre subagentes; en la síntesis solo se usan las cifras consistentes (global, por evaluador y por formato). Los efectos de Wang et al. (2021) que no están en la matriz no se usan.
6. **Tesis.** De las tres tesis descartadas por no verificables, la de Saling (2005) entró a la matriz con su versión de repositorio institucional (C067).
7. **Sesgo de publicación** reconocido en la literatura (C003) y no corregido en la síntesis salvo donde la fuente lo reporta (C004).
8. **América Latina:** base empírica escasa y débil; casi todo es de nivel 3 a 5, con autorreporte. Pendientes de leer: Montaña Narváez (2024), Mateus Jiménez (2024) y el capítulo de Colombia en GLOBE.
9. **Modelos de firma** no buscados de forma dirigida (Co-Active, CLEAR, OSCAR); el coaching ontológico solo aparece por su crítica.
10. **Codificación BCT:** no se codificaron BCT en los estudios incluidos; la afirmación de que no existe esa codificación para coaching de liderazgo se limita a lo hallado en esta búsqueda.
