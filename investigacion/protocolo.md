# Protocolo · Revisión exploratoria sistemática sobre mentoría empresarial

Inside Consulting · Investigador doctoral · Marco de referencia: PRISMA-ScR · Fecha de búsqueda y cierre: 2026-12-13

Esta es una **revisión exploratoria sistemática**. No pretende cubrir toda la literatura: sigue un método explícito y reproducible, con límites que se declaran al final.

## 1. Preguntas de investigación

1. **Concepto y teoría.** ¿Qué es la mentoría y en qué se diferencia del coaching, el sponsorship y la tutoría? ¿Qué teorías la explican?
2. **Modelos y formatos empresariales.** ¿Qué existe (formal e informal, desarrollo vs. patrocinio, inversa, entre pares, grupal, virtual, redes de desarrollo, ejecutiva o de CEO) y qué tiene evidencia de aplicación?
3. **Resultados y fallas.** ¿Qué produce para el mentorado, el mentor y la organización? ¿Qué tamaño de efecto reportan los meta-análisis? ¿Qué la hace fallar?
4. **Mentoría de la alta dirección.** ¿Qué dice la evidencia sobre CEOs y directivos que mentorean a sus subalternos directos, el doble rol jefe-mentor y la mentoría en cascada?
5. **Contexto.** ¿Cómo cambia en América Latina y en culturas de alta distancia de poder, como Colombia?
6. **Mecanismos de cambio.** ¿Qué mecanismos conductuales explican que la mentoría cambie conductas?

Reparto: subagente A (preguntas 1 y 6), B (2), C (3 y 4), D (5), trabajando en paralelo y sin leer el trabajo de los otros; E verificó después.

## 2. Criterios de inclusión y exclusión

**Inclusión**
- Contexto laboral u organizacional; también académico o de otro tipo si informa sobre mecanismos.
- Con datos o síntesis de datos. Las tesis doctorales entran si tienen método explícito.
- Ventana 2000–2026, más textos fundacionales anteriores (por ejemplo, Kram 1983 y 1985, Bandura 1977).
- Idiomas: inglés, español y portugués.
- Prioridad a los niveles 1 a 3 de la jerarquía CEBMA (1 meta-análisis y revisiones sistemáticas · 2 experimentos y cuasiexperimentos · 3 longitudinales · 4 transversales · 5 casos, cualitativos, teoría y literatura profesional).
- Modelos de firmas y consultoras: entran como "con evidencia" en el catálogo solo si hay evidencia publicada de aplicación con resultados medidos.

**Exclusión (motivos registrados por los subagentes)**
- Fuera del contexto laboral y sin aporte sobre mecanismos: la mayor parte de los registros (mentoría juvenil, escolar, universitaria descriptiva, enfermería y residencia médica, chatbots). Se retuvo DuBois et al. (2002) por su hallazgo sobre efectos adversos de la mala implementación.
- Sin método explícito o sin datos: editoriales, libros prácticos, planes de negocio y "tesis" de producto; tesis de Colombia (Universidad del Rosario, "Mentes valientes"), Perú, Ecuador, Brasil y Portugal que proponen programas sin reportar resultados.
- Sin resumen accesible y diseño no verificable: quedaron fuera para no afirmar sin leer (por ejemplo, Smith-Jentsch et al. 2008; Ogliastri et al. 1999; Hu, Pellegrini y Scandura 2011).
- No verificable: el estudio longitudinal de Clutterbuck sobre mentoría de desarrollo (no se confirmó autor, año ni editorial).
- Duplicados (versiones de congreso y de revista, registros repetidos).
- Por cupo y foco: estudios válidos y redundantes recortados para mantener el tope por subagente; quedan en los `crudo_*.jsonl`.
- Temas ajenos que llegaron por coincidencia de palabras (paternalismo político, sucesión de CEO sin mentoría, desempeño financiero de CEO).

## 3. Fuentes y cadenas de búsqueda

Todas las búsquedas se hicieron el **2026-12-13**. La herramienta principal fue OpenAlex con `scripts/buscar_openalex.py`. Los totales de OpenAlex son altos porque su búsqueda por relevancia trae coincidencias parciales; se cribaron solo los primeros resultados de cada consulta (normalmente 25).

### 3.1 Subagente A (preguntas 1 y 6)

**OpenAlex** (25 descargados por cadena salvo indicación):
mentoring coaching sponsorship distinction · mentoring meta-analysis protege outcomes (type:review) · mentoring functions career psychosocial (desde 2000) · developmental networks mentoring · mentoring social exchange theory · mentoring self-determination theory · mentoring social learning role modeling · mentoring self-efficacy (desde 2000) · mentoring psychological safety · mentoring feedback deliberate practice · implementation intentions workplace behavior change (type:review) · relational mentoring theory · sponsorship career advancement women · coaching versus mentoring definition · mentoring (type:dissertation) · mentoring self-efficacy (type:dissertation) · mentoría revisión sistemática · mentoria organizacional · mentoring systematic review workplace (type:review) · high-quality mentoring relationships · mentoría concepto coaching tutoría (language:es) · mentoría organizaciones (language:es) · mentoria conceito coaching tutoria (language:pt) · mentoria organizações desenvolvimento (language:pt) · mentoring (type:dissertation, language:es) · mentoria (type:dissertation) · mentoring social exchange (type:dissertation) · mentoring psychological safety (type:dissertation) · developmental network (type:dissertation) · mentoring self-determination autonomy support (desde 2005) · mentoring implementation intentions (15 de 134.091) · mentor feedback behavior change randomized (15 de 131.134) · mentoring vicarious learning observational learning workplace (15 de 5.028).

**OpenAlex por título** (`title.search`, 3 por consulta): unas 45 consultas para localizar textos fundacionales y meta-análisis conocidos; 3 sin resultados.

**Semantic Scholar** (por DOI): resumen para 2 trabajos y TLDR para otros 2. **Europe PMC** (6 consultas por título): resumen de 2 trabajos. **PubMed (MCP)**: sin texto completo. **Búsqueda web**: 3 consultas, solo fragmentos de un resumen.

### 3.2 Subagente B (pregunta 2)

**OpenAlex** (cadena · filtro · total en OpenAlex · descargados 25):
formal informal mentoring outcomes · desde 2000 · 203.573 | formal mentoring program evaluation organization · desde 2000 · 281.920 | reverse mentoring · desde 2000 · 177.476 | peer mentoring workplace · desde 2000 · 149.183 | group mentoring employees · desde 2000 · 273.874 | e-mentoring · desde 2000 · 1.153.909 | virtual mentoring program evaluation · desde 2000 · 156.460 | developmental networks mentoring · desde 2000 · 154.575 | executive mentoring · desde 2000 · 223.477 | CEO mentoring · desde 2000 · 61.854 | sponsorship career advancement women · desde 2000 · 19.357 | mentoring program meta-analysis · desde 2000 · 204.884 | mentoring · type:review, desde 2000 · 28.204 | workplace mentoring program · type:dissertation, desde 2000 · 43.708 | reverse mentoring · type:dissertation · 71.049 | mentoría empresarial · — · 9.365 | mentoria organizacional · — · 11.867 | developmental mentoring Clutterbuck · — · 1.922 | speed mentoring · desde 2000 · 203.803 | mentoring circles · desde 2000 · 207.368 | entrepreneur mentoring start-up outcomes · desde 2000 · 76.106 | mentoring program randomized employees · desde 2000 · 83.997 | mentoria empresas programa avaliação · — · 6.485 | programa de mentoría evaluación empresa · — · 6.245 | executive mentoring senior managers study · desde 2000 · 70.549 | mentoring new chief executive officers · desde 2000 · 46.676 | corporate mentoring program evaluation outcomes employees · type:dissertation, desde 2000 · 20.559 | reverse mentoring outcomes employees study · type:article, desde 2015 · 13.212.

Además, unas 40 búsquedas por título en OpenAlex (2 o 3 resultados por consulta).

**Crossref**: verificación de 14 DOI y una consulta ("executive mentoring program evaluation", 2.906.781 resultados brutos). **Europe PMC**: resúmenes de 2 trabajos; tiempo agotado en otras consultas. **ERIC**: "reverse mentoring", 26 resultados, sin inclusiones nuevas. **Búsqueda web**: 4 consultas.

### 3.3 Subagente C (preguntas 3 y 4)

**OpenAlex** (25 resultados salvo indicación):
mentoring outcomes meta-analysis (desde 2000) · career benefits mentoring protege meta-analysis · mentoring meta-analysis youth academic workplace · mentoring and protege outcomes meta-analysis (type:review) · benefits of mentoring for mentors meta-analysis · mentoring organizational outcomes commitment turnover (desde 2000) · formal mentoring programs effectiveness (desde 2000) · formal versus informal mentoring outcomes · negative mentoring experiences · dysfunctional mentoring relationships · mentoring relationship quality protege perceptions (desde 2000) · mentor protege matching similarity (desde 2000) · supervisory mentoring · supervisor as mentor career outcomes · CEO mentoring · executive mentoring senior managers · developmental leadership subordinates · trickle-down mentoring · mentoring systematic review workplace (type:review, desde 2010) · mentoring dissertation outcomes protege (type:dissertation) · supervisory mentoring dissertation (type:dissertation) · mentoring functions meta-analysis career psychosocial role modeling · mentoring ethics leadership trickle · executive mentoring (type:dissertation) · mentoring workplace meta-analysis 2020 (desde 2018).

Con 5 a 15 resultados: combined effect of mentoring quantitative review Kammeyer-Mueller Judge · antecedents of mentoring support meta-analysis · mentoring research review dynamic process model · Mentor functions and outcomes: a comparison of men and women in formal and informal mentoring relationships · marginal mentoring formal program design satisfaction · formal mentorships comparison mentoring functions contrast with nonmentored counterparts · longitudinal examination mentoring turnover organizational commitment · maximizing returns on mentoring subsequent protege performance · are bad experiences stronger than good ones in mentoring relationships · career success outcomes associated with mentoring others · mentoring annual review organizational psychology · first-time directors mentoring CEOs board · CEO mentor firm performance (desde 2000) · mentoring new CEOs · supervisor mentoring trickle-down subordinates mentoring · mentoring received mentoring provided supervisors cascade · leader developmental behavior subordinate development (desde 2005) · managerial coaching employee outcomes meta-analysis · supervisor career mentoring newcomer (desde 2005) · mentor supervisory status mentoring outcomes supervisor versus non-supervisor mentor · personal learning mentoring relationships job satisfaction · mentoring dissimilar dyads deep-level similarity · mentoring time constraints barriers mentors willingness to mentor · entrepreneur mentoring outcomes (desde 2005) · quantitative review of mentoring research test of a model · Mentoring access denied low mentoring women minority first-time directors · mentoring and protege outcomes review annual review (desde 2018) · trickle-down effect mentoring (desde 2010) · mentors social learning mentoring received by mentors from their supervisors · mentoring meta-analysis turnover intention (desde 2015) · mentoring meta-analysis employee well-being burnout (desde 2015) · abusive supervision mentoring protege · mentoring CEO succession · chief executive officer mentor advice seeking · prior experience as protege willingness to mentor others · burden or blessing expected costs benefits of being a mentor · supervisor mentoring role modeling protege work-to-family · leader as coach and mentor dual role subordinate (desde 2000) · mentoring by top management team executives subordinates (desde 2000).

**Semantic Scholar** (12 DOI): resumen de 1 trabajo y TLDR de otro. **Crossref** (9 DOI): sin resúmenes. **Unpaywall** (13 DOI): una sola versión abierta. **PubMed (MCP)**: `Eby LT[Author] AND mentoring`, 14 resultados; se tomaron 5 resúmenes. **Búsqueda web**: 4 consultas, un resumen.

### 3.4 Subagente D (pregunta 5)

**OpenAlex** (cadena · filtro · descargados · total en OpenAlex), 72 cadenas. Principales:
mentoring · countries:CO · 25 · 6.866 | mentoría · — · 25 · 29.892 | mentoring · countries:BR · 25 · 35.950 | mentoring · countries:MX · 25 · 7.124 | mentoring · countries:CL · 25 · 3.980 | mentoring · countries:AR · 25 · 4.867 | mentoring · countries:PE · 25 · 4.931 | mentoring power distance · — · 25 · 244.907 | mentoring cross-cultural Hofstede · — · 25 · 9.311 | mentoring collectivism culture protégé · — · 25 · 442 | mentoring Latin America · — · 25 · 101.863 | paternalistic leadership Latin America · — · 25 · 11.050 | mentoría empresarial · — · 25 · 9.365 | mentoring employees organization · countries:MX/CO/CL/AR/PE, desde 2000 · 25 · 1.969 | mentoría liderazgo organizaciones Colombia · — · 25 · 2.595 | GLOBE leadership Latin America · — · 25 · 60.098 | power distance Latin America leadership employees · — · 25 · 43.717 | paternalismo liderazgo · — · 25 · 5.222 | supervisory mentoring culture moderation meta-analysis · — · 25 · 1.984 | mentoring national culture cross-national comparison · — · 25 · 186.474 | Hofstede Colombia cultura organizacional · — · 25 · 1.190 | programa de mentoría empresa Colombia · — · 25 · 4.059 | mentoring Colombia · — · 25 · 43.810 | mentoría · type:dissertation, countries:CO/MX/CL/AR/PE · 25 · 2.627 | mentoria · type:dissertation, countries:BR · 25 · 2.437 | mentoring meta-analysis national culture moderator · — · 20 · 17.447 | supervisor mentoring subordinates dual role · — · 15 · 19.883 | liderazgo paternalista Colombia · — · 15 · 4.228 | coaching ejecutivo Colombia · — · 15 · 2.336 | Hofstede dimensiones culturales Colombia distancia al poder · — · 15 · 839 | mentoring workplace · countries:CO · 15 · 468. La lista completa de las 72 cadenas está en `notas_D.md`, sección 4.

**Crossref**: accesible ("mentoring Colombia": 154.708 resultados brutos), sin resúmenes adicionales. **Semantic Scholar**: accesible, sin resúmenes para 11 DOI de Elsevier y Springer. **Dialnet**: respondió 1 de 5 consultas ("mentoría organizaciones", 28 resultados, casi todos de educación). **Búsqueda web**: 5 consultas para completar resúmenes.

### 3.5 Bases que fallaron o quedaron bloqueadas

| Base o sitio | Qué pasó | Subagente |
|---|---|---|
| SciELO (search.scielo.org) | Bloqueado por la red de la sesión (403). Sus artículos entraron solo vía OpenAlex | A, C, D |
| Redalyc | 403 del servidor. Solo vía OpenAlex | D |
| Dialnet | Falla parcial: 1 de 5 consultas respondió; ninguna inclusión nueva | D |
| Semantic Scholar (búsqueda) | 429 por límite de velocidad en 3 consultas; el lote por DOI respondió sin resúmenes | B |
| Europe PMC (texto completo) | Error 500; búsquedas con tiempo agotado | B, C |
| PMC (pmc.ncbi.nlm.nih.gov) | Bloqueado; sin texto completo de Eby et al. (2008) | A, B, C |
| ScienceDirect | 403 | C |
| Wiley | 403 | B |
| Repositorios abiertos (NBER, eScholarship, LSE, UNL, CWU, JCU, KU Leuven, IESE, UNAL, EAFIT, Unimagdalena, Drexel, gs.ucdenver.edu, leadershipinacademia.com, clutterbuck-cmi.com) | Bloqueados por la red de la sesión; impidieron toda lectura de texto completo | A, B, C, D |
| CIPD, ATD, EMCC, CEBMA | No consultados por la misma restricción de red | B |
| CORE, BASE | No consultados directamente | A |

## 4. Conteo tipo PRISMA

| Etapa | A | B | C | D | Total |
|---|---|---|---|---|---|
| Registros identificados (líneas en `crudo_*.jsonl`) | 892 | 840 | 980 | 1.405 | **4.117** |
| Únicos dentro de cada subagente (según sus notas) | 808 | 758 | 731 + 2 de PubMed | ~1.250 | ~3.549 |
| Evaluados en resumen como candidatos (aprox., según notas) | 73 (de ~120 candidatos) | ~110 | ~110 | ~140 | ~433 |
| **Incluidos por subagente** | 60 | 60 | 60 | 47 | **227** |

Después de la inclusión:

1. **Verificación (E):** las 227 referencias incluidas se verificaron contra OpenAlex **antes de deduplicar**: **206 por DOI** y **21 por título**. Ninguna quedó como no verificada (la hoja "Excluidas (no verificadas)" de la matriz está vacía).
2. **Duplicados entre subagentes eliminados:** **38**.
3. **Fuentes en la matriz:** **189**, todas con `verificado = sí` (**189/189**).

Notas: los únicos y los evaluados por subagente son aproximaciones de las propias notas; los duplicados entre subagentes no se calcularon antes del cribado, solo después de la inclusión.

**Composición de las 189 fuentes**
- Por nivel de evidencia: N1 = 30 · N2 = 17 · N3 = 15 · N4 = 68 · N5 = 59.
- Por pregunta (una fuente puede servir a varias): P1 = 38 · P2 = 60 · P3 = 38 · P4 = 22 · P5 = 47 · P6 = 22.
- Por lectura: **180 en resumen** y **9 solo en metadatos** (M012, M022, M024, M043, M046, M105, M115, M160, M188). **Ninguna en texto completo.**

**Saturación.** B registró saturación de formatos (no de estudios): las rondas finales sobre mentoría inversa, CEO y programas en español y portugués no aportaron formatos nuevos. C paró por saturación: en las rondas 3 y 4 no aparecieron conceptos nuevos sobre fallas ni sobre el doble rol.

**Cifras.** El verificador revisó que cada cifra estuviera en el resumen. Gollwitzer y Sheeran (2006), d = 0,65, quedó confirmado en el resumen (Semantic Scholar). Eby et al. (2008) no tiene cifra verificada y se reporta como "efecto pequeño", sin número. Las cifras clásicas de Allen et al. (2004), Underhill (2006), Kammeyer-Mueller y Judge (2008), Ghosh y Reio (2013) y Ghosh (2014) no se usan porque no se vieron en los resúmenes.

## 5. Limitaciones

1. **Ninguna fuente se leyó en texto completo.** 180 se leyeron en resumen y 9 solo en metadatos. Las conclusiones dependen de lo que dicen los resúmenes; matices, moderadores y cifras del cuerpo de los artículos no se revisaron. Las fuentes en metadatos no sostienen ninguna cifra ni hallazgo.
2. **Faltan los coeficientes de los meta-análisis clásicos de mentoría** (Allen et al., 2004; Eby et al., 2008; Underhill, 2006; Kammeyer-Mueller y Judge, 2008; Ghosh y Reio, 2013; Ghosh, 2014). Para cerrarlos hay que habilitar los dominios bloqueados o conseguir acceso institucional.
3. **La literatura regional es de nivel bajo.** En América Latina predominan casos, tesis de maestría y mentoría académica o de emprendedores; hay un solo experimento (Chile, emprendimiento). La evidencia sobre distancia de poder viene casi toda de China y Taiwán.
4. **Vacío Colombia.** No se encontró ningún estudio empírico de mentoría intraorganizacional en empresas colombianas, ni jefe→subalterno ni del CEO, con método explícito.
5. **Cobertura de bases incompleta.** SciELO, Redalyc y Dialnet fallaron total o parcialmente, y la literatura profesional (CIPD, ATD, EMCC, CEBMA) no se consultó. Parte de la literatura iberoamericana pudo quedar fuera.
6. **Dependencia de OpenAlex** para la búsqueda y la verificación: su búsqueda por relevancia trae coincidencias parciales y solo se cribaron los primeros resultados de cada cadena, así que pudieron quedar estudios pertinentes más abajo en los listados.
7. **Tope por subagente** (40 a 60 fuentes): algunos estudios válidos se recortaron por cupo y quedan disponibles en los `crudo_*.jsonl`.
8. **Evidencia trasladada.** Los mecanismos de mayor efecto (intenciones de implementación, metas, retroalimentación, modelado) tienen respaldo meta-analítico fuera de la mentoría; aplicarlos a la mentoría es una inferencia.
9. **Pocos ensayos en empresa.** La mayoría de los experimentos son de la academia o del emprendimiento; el experimento de campo de mentoría facilitada en organizaciones (M046) y el meta-análisis de programas corporativos (M024) solo se verificaron en metadatos.
10. **Cribado sin doble revisor.** Cada subagente cribó solo; no hubo un segundo revisor independiente ni medida de acuerdo.
