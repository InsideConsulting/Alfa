# Notas del subagente A · Fundamentos teóricos y mecanismos (preguntas 1 y 6)

Tema: coaching de liderazgo para cambiar conductas · Fecha: 14-dic-2026 · Método: `skills/inside-investigador-mentoria/SKILL.md` (revisión exploratoria sistemática, jerarquía CEBMA).

Convenciones: **[H]** hecho reportado por la fuente · **[I]** interpretación de este subagente · N1–N5 = nivel de evidencia · (C) texto completo leído · (R) solo resumen.
Las cifras vienen solo del resumen o del texto completo que se leyó. Las fuentes señaladas como "fuera de coaching" son evidencia de mecanismos generales (psicología de metas, feedback, hábitos), no de coaching.

## Resumen de lo incluido

- 60 fuentes en `incluidas_A.jsonl`: N1 = 18 · N2 = 9 · N3 = 12 · N4 = 2 · N5 = 19 (conceptuales, fundacionales y críticas).
- Por pregunta: P1 = 22 · P6 = 38. Incluye 4 tesis doctorales: Grant 2001, Erdös 2021, Halton 2018 y Skews 2018. Otras seis tesis evaluadas se excluyeron (ver Exclusiones).
- Lectura: 4 en texto completo (Grover y Furnham 2016; Nicolau et al. 2023; Cannon-Bowers et al. 2023; van Zyl et al. 2020). En todos los casos fue una lectura dirigida de métodos y resultados sobre el texto extraído del PDF. Las otras 56 se leyeron en resumen. Ninguna se dejó solo con metadatos: las tres que solo tenían metadatos se excluyeron.
- Autoverificación: `verificar_referencias.py` sobre `incluidas_A.jsonl` → 60/60 verificadas (título y año ±1 contra OpenAlex/Crossref). El verificador E debe repetirla.

---

## Pregunta 1 · Concepto y teoría

### 1.1 Qué es el coaching ejecutivo o de liderazgo
- [H] La definición fundacional (Kilburg, 1996, N5, R) describe el coaching ejecutivo como una relación de ayuda con un directivo para mejorar su desempeño y la efectividad de la organización, dentro de un modelo de 17 dimensiones, y constata la escasez de investigación empírica. https://doi.org/10.1037/1061-4087.48.2.134
- [H] Sonesh et al. (2015, N1, R): "relación uno a uno en la que coach y coachee trabajan juntos para identificar y lograr metas de desarrollo beneficiosas para la organización, la profesión y la persona". https://doi.org/10.1080/17521882.2015.1071418
- [H] Grant (2001, tesis, N3, R): coaching como "proceso colaborativo, centrado en soluciones, orientado a resultados y sistemático" en el que el coach facilita el aprendizaje autodirigido, el crecimiento y el logro de metas del coachee. Theeboom (tesis, 2016) y la mayoría de los meta-análisis adoptan esta definición de Grant (2003).
- [H] Passmore y Lai (2019, N5, R): el coaching es una relación profesional de ayuda basada en acciones recíprocas; la motivación del coachee para cambiar es el antecedente esencial. https://doi.org/10.53841/bpsicpr.2019.14.2.69
- [H] Feldman y Lankau (2005, N5, R) y Passmore y Fillery-Travis (2011, N5, R): la práctica fue muy por delante de la teoría y de la investigación empírica.
- [I] Hay consenso operativo en tres rasgos: relación uno a uno, metas fijadas por el cliente y foco en el desempeño y desarrollo en el trabajo. El desacuerdo está en el énfasis: metas y conducta frente a desarrollo de la persona (Ives, 2008).

### 1.2 Diferencias con mentoría, consultoría, formación y terapia
- [H] Coaching vs. mentoría: comparten mucho, pero se tratan como campos separados; la falta de definiciones sólidas dificulta investigar antecedentes y resultados (Koopman et al., 2021, N5, R). https://doi.org/10.24384/3w69-k922
- [H] Coaching vs. terapia/counselling: la frontera es compleja; clientes y patrocinadores la manejan con pragmatismo, pero muchos coaches siguen confundidos (Bachkirova y Baker, 2018, N5, R). https://doi.org/10.4324/9781315820217-40
- [H] Gray (2006, N5, R) propone una red en la que coaches y psicoterapeutas colaboran, porque el coaching puede destapar ansiedades profundas que corresponden a la terapia. https://doi.org/10.1177/1350507606070221
- [H] Los paradigmas del coaching difieren: los orientados a metas conciben el rol del coach y el objetivo de manera distinta a los enfoques terapéuticos o de desarrollo personal (Ives, 2008, N5, R). https://doi.org/10.1177/174183050800600209
- [H] Coaching vs. formación y vs. psicología positiva: en un ECA con 393 estudiantes de MBA, solo el programa de psicología del coaching mejoró el logro de metas, el autoconocimiento y el pensamiento centrado en soluciones. Los autores lo atribuyen a la autorregulación orientada a metas (Grant y Atad, 2021, N2, R). https://doi.org/10.1080/17439760.2021.1871944
- [I] La distinción con la consultoría (el consultor aporta la respuesta experta) no se encontró tratada empíricamente en esta búsqueda: es un vacío. La distinción con la formación aparece de forma indirecta: el coaching individualiza las metas y acompaña la transferencia.
- Desacuerdo: algunos autores piden límites claros (por riesgo ético) y otros sostienen que la frontera es un continuo que se maneja caso a caso (Bachkirova y Baker, 2018).

### 1.3 Teorías que lo explican
- **Cognitivo-conductual y centrado en soluciones (SF-CB).** [H] Es el enfoque con más ECA: Green et al. (2006, N2, R), con 56 adultos, encontraron mejoras en esfuerzo hacia metas, bienestar y esperanza, mantenidas hasta 30 semanas. Grant et al. (2009, N2, R), con 41 ejecutivos, encontraron mejoras en logro de metas, resiliencia y bienestar y reducción de depresión y estrés. Wang et al. (2021, N1, R): los enfoques CB y de psicología positiva logran logro de metas g = 1.29 y autoeficacia g = 0.59, con mayor impacto en desempeño calificado por otros que en autorreporte. https://doi.org/10.1080/17439760902992456 · https://doi.org/10.1108/jwam-04-2021-0030
- **Teoría de metas y autorregulación.** [H] Locke y Latham (2002, N5, R) es la base. Grant (2012, N5, R) la integra en un modelo de coaching centrado en metas, con datos preliminares a favor del estilo centrado en metas frente al centrado en la persona. Theeboom et al. (2014, N1, R): el efecto más grande del coaching es en autorregulación dirigida a metas (g = 0.74).
- **Psicología positiva y fortalezas.** [H] van Zyl et al. (2020, N1, C) definen el coaching psicológico positivo como una relación de corto a mediano plazo para identificar y desarrollar fortalezas y recursos, con fijación socrática de metas, y encuentran ocho fases en los modelos. La revisión indica que no había consenso en la definición.
- **Autodeterminación (SDT).** [H] Spence y Oades (2011, N5, R) la proponen como marco. Taylor, Passarelli y Van Oosten (2019, N5, R) la integran con la teoría del cambio intencional: el cambio sostenido requiere satisfacer autonomía, vínculo y competencia. Burke y Linley (2007, N3, R): una sola sesión aumentó la autoconcordancia de la meta trabajada.
- **Desarrollo adulto (constructivo-evolutivo).** [H] Laske (2008, N5, R) propone evaluar el nivel de desarrollo (cognitivo y socioemocional) para ajustar el coaching. [I] Solo hay literatura conceptual: no se encontró ningún ECA que muestre que adaptar el coaching al estadio de desarrollo mejore los resultados.
- **Aprendizaje experiencial y transformador.** [H] Gray (2006, N5) y Halliwell et al. (2021, N3, R): el coaching de liderazgo se parece a la teoría del aprendizaje adulto; el coach apoya, escucha y desafía, y el líder gana autoconciencia, claridad y perspectiva.
- [I] Las meta-revisiones (Cannon-Bowers et al., 2023, N1, C; Jones, tesis 2016) coinciden en que la "ciencia del coaching" sigue siendo poco teórica: los enfoques se toman prestados de la psicoterapia, la psicología de metas y la psicología positiva, y no hay una teoría propia del coaching. **Confianza: media.**

---

## Pregunta 6 · Mecanismos y técnicas de cambio de conducta

### 6.1 Efecto global y efecto sobre la conducta (contexto de los mecanismos)
- [H] Efecto moderado: de Haan y Nilsson (2023, N1, R), con 37 ECA y n = 2.528, encuentran g = 0.59 con indicios de sesgo de publicación, y efectos mayores en resultados autorreportados que en resultados observados. Nicolau et al. (2023, N1, C), con 20 estudios con grupo control y coach externo, encuentran g global = 0.43 (IC 0.35–0.50), mayor en conductas (g = 0.73) que en actitudes (g = 0.34). Jones et al. (2016, N1, R): δ = 0.36 global. Cannon-Bowers et al. (2023, N1, C): efecto moderado y homogéneo. https://doi.org/10.5465/amle.2022.0107 · https://doi.org/10.3389/fpsyg.2023.1089797 · https://doi.org/10.1111/joop.12119
- [H] Conducta medida por otros: Smither et al. (2003, N2, R), con 1.361 gerentes senior, encontraron que quienes tuvieron coach mejoraron más en las calificaciones de jefes y subordinados, pero con efecto pequeño (d = .17). https://doi.org/10.1111/j.1744-6570.2003.tb00142.x
- Desacuerdo: Jones et al. (2016) hallaron efectos **menores** cuando se usaba feedback multifuente y **mayores** con coaches internos. Wang et al. (2021) hallaron mayor impacto en el desempeño calificado por otros. de Haan y Nilsson (2023) hallaron lo contrario: los efectos son más bajos cuando los califican observadores.

### 6.2 Mecanismos con evidencia
1. **Fijación de metas y autorregulación dirigida a metas.** [H] Es el resultado con mayor efecto en Theeboom et al. (2014, N1). Smither et al. (2003): quienes tuvieron coach fijaron metas más específicas (d = .16) y pidieron más ideas de mejora a sus jefes (d = .36). Mühlberger et al. (2024, N3, R): la autorregulación aumenta con el coaching y predice el logro de metas. https://doi.org/10.1111/joop.12543 · **Confianza: alta.**
2. **Autoeficacia.** [H] En Grover y Furnham (2016, N1, C), todos los estudios que evaluaron autoeficacia encontraron apoyo total o parcial. Nicolau et al. (2023): g = 0.31. Wang et al. (2021): g = 0.59. Evers et al. (2006, N2, R): el coaching aumentó la autoeficacia para fijar metas propias. Baron y Morin (2009, N3, R): la relación media el efecto del coaching sobre la autoeficacia. Bozer y Jones (2018, N1, R) la sitúan entre los siete determinantes de la efectividad. **Confianza: alta como resultado; media como mediador causal.**
3. **Alianza de trabajo (factor común).** [H] Graßmann et al. (2019, N1, R), con 27 muestras, encuentran r = .41 con los resultados y r = –.29 con los efectos negativos. de Haan et al. (2019, N2, R), con 180 coachees, la identifican como el mejor predictor y mediador (efectos de hasta d = 1.1). [H] **Desacuerdo**: de Haan, Molyn y Nilsson (2020, N3, R) encuentran en un ECA longitudinal que la alianza solo se asocia con la efectividad desde el inicio y no con la mejora a lo largo de las sesiones. Erdös (2021, tesis) la ve como moderador más que como mediador. Grant (2014, N3, R): la relación **centrada en metas** predice mejor el éxito que la satisfacción con la relación. **Confianza: media.**
4. **Insight y reflexión no rumiativa (metacognición).** [H] Grant (2003, N3, R): con el coaching baja la autorreflexión y sube el insight. Grant y Atad (2021, N2): el coaching aumenta el autoconocimiento. **Confianza: media-baja** (muestras pequeñas).
5. **Reestructuración cognitiva.** [H] Junker et al. (2020, N2, R), con 44 estudiantes: solo el coaching CB (y no la mera formulación de metas) cambió la valoración del estrés, y ese cambio medió la reducción del estrés crónico. **Confianza: media-baja** (muestra no directiva).
6. **Procesos de aprendizaje en sesión.** [H] Antoni y Tatar (2025, N3, R), con 55 díadas y más de 335 sesiones: la clarificación de significado y el dominio/afrontamiento median el efecto de las intervenciones del coach sobre el logro de metas; la activación de la implementación lo hace en menor medida. https://doi.org/10.1111/joop.70004
7. **Autonomía y autoconcordancia (SDT).** [H] Burke y Linley (2007, N3). [I] Hay propuestas conceptuales sólidas (Taylor et al., 2019), pero pocos datos de coaching de liderazgo.
8. **Competencias del coach evaluadas por otros.** [H] Boyatzis et al. (2023, N3, R), con 240 díadas a 2 años: las competencias emocionales y sociales del coach predijeron el cambio conductual del cliente; la capacidad mental general no. https://doi.org/10.1177/00218863231204050
9. **Persistencia de los efectos.** [H] McInerney et al. (2021, N1, R), con 16 estudios: los efectos persisten meses y algunos aparecen después de terminar el coaching. Green et al. (2006): ganancias mantenidas hasta 30 semanas.

### 6.3 Técnicas de cambio de conducta (BCT) aplicadas al coaching
- [H] La taxonomía BCTv1 tiene 93 técnicas en 16 grupos (Michie et al., 2013, N5, R). https://doi.org/10.1007/s12160-013-9486-6
- [H] **No se encontró ninguna revisión que codifique las BCT en el coaching de liderazgo o ejecutivo.** La evidencia más cercana viene de la salud: en el coaching para diabetes tipo 2 se usan en promedio 4.5 BCT, sobre todo fijación de metas y resolución de problemas, y el número de BCT no predijo la efectividad (Almulhim et al., 2023, N1, R). https://doi.org/10.1186/s12889-022-14874-3
- [H] Hay técnicas aisladas probadas en experimentos de coaching: preguntas centradas en soluciones frente a MCII. Ambas aumentan en grado similar el avance percibido y la autoeficacia (Martenstyn y Grant, 2021, N2, R; muestra de estudiantes).
- [H] Evidencia de mecanismos generales (fuera de coaching, N1): intenciones de implementación d = .65 (Gollwitzer y Sheeran, 2006); brecha intención-conducta, en la que un cambio de intención d = 0.66 produce un cambio de conducta d = 0.36 (Webb y Sheeran, 2006); feedback d = .41, con más de un tercio de las intervenciones que empeoran el desempeño, sobre todo cuando el feedback apunta al yo y no a la tarea (Kluger y DeNisi, 1996). Hábitos: la automaticidad tarda entre 18 y 254 días (Lally et al., 2010, N3).
- [I] Para el diseño: el coaching produce cambios en metas, autoeficacia y autorregulación. Para que esos cambios se conviertan en conducta observable y sostenida, la evidencia general apunta a añadir planes "si-entonces", feedback centrado en la tarea (no en la persona) y repetición en contexto durante meses. Esto es una **extrapolación**, no un resultado probado en coaching de liderazgo.
- [H] La práctica deliberada y la seguridad psicológica como mecanismos del coaching de liderazgo **no tienen estudios empíricos** en esta búsqueda (vacío).

### 6.4 Afirmaciones populares sin evidencia ("neurocoaching" y afines)
- [H] Grant (2015, N5, R): no hay apoyo empírico convincente para una base neurocientífica del coaching. Lo que se atribuye a la neurociencia ya estaba establecido en las ciencias de la conducta, y el "neurocoaching" no es una metodología original. https://doi.org/10.53841/bpstcp.2015.11.1.21
- [H] Bachkirova y Borrington (2025, N5, R): critican a los coaches que se presentan como intérpretes de la neurociencia para reclamar más validez, y señalan los límites de la neurociencia para explicar la acción, el cambio y el contexto. https://doi.org/10.24384/rz9t-5g86
- [H] Lindebaum y Zundel (2013, N5, R): la neurociencia aplicada al liderazgo descansa en un reduccionismo no resuelto, con riesgo de orientar mal la práctica. https://doi.org/10.1177/0018726713482151
- [H] PNL: sus prácticas propias tienen escaso respaldo de la investigación (Passmore y Rowson, 2019, N5, R). https://doi.org/10.53841/bpsicpr.2019.14.1.57
- [H] Boyatzis, Smith y Blaize (2006, N5, R) proponen que coachear con compasión renueva psicofisiológicamente al líder. Es una hipótesis conceptual. Un experimento pequeño (Howard, 2015, n = 18; excluido por tope) prueba parte de la teoría del cambio intencional.
- [I] Conclusión: llamar "neuro" a un programa no añade evidencia. Los efectos del coaching se explican con constructos conductuales y cognitivos (metas, autoeficacia, autorregulación). **Confianza: media** (las críticas son conceptuales; no hay pruebas empíricas que refuten o confirmen el neurocoaching como método).

---

## Vacíos y desacuerdos
1. **Teoría propia:** el coaching toma prestadas sus teorías; casi no hay pruebas comparativas entre enfoques. Cannon-Bowers et al. (2023) no hallaron diferencias entre el coaching orientado al proceso y el orientado al resultado.
2. **Mediación causal:** la mayoría de los estudios sobre mecanismos son correlacionales o transversales. Hay pocos análisis de mediación con diseño longitudinal (excepciones: Antoni y Tatar, 2025; de Haan et al., 2019).
3. **Alianza:** hay un desacuerdo abierto sobre si es causa, marcador inicial o moderador.
4. **Medición por otros frente a autorreporte:** los resultados de los meta-análisis son contradictorios (ver 6.1).
5. **BCT en coaching de liderazgo:** no hay codificación sistemática. Práctica deliberada, seguridad psicológica y formación de hábitos no se han estudiado dentro del coaching de liderazgo.
6. **Desarrollo adulto:** solo hay literatura conceptual.
7. **Coaching vs. consultoría:** no hay estudios.
8. **Muestras:** muchos ECA de mecanismos usan estudiantes o adultos no directivos (Green 2006; Junker 2020; Martenstyn 2021; Grant y Atad 2021), lo que limita la generalización a líderes.
9. **Sesgo de publicación:** de Haan y Nilsson (2023) lo encuentran. Nicolau et al. (2023) no.

## Cadenas de búsqueda (14-dic-2026)

OpenAlex (`buscar_openalex.py`, 25 por consulta, añadidas a `crudo_A.jsonl`):

| Fecha | Base | Consulta | Filtro | Resultados |
|---|---|---|---|---|
| 2026-12-14 | OpenAlex | executive coaching meta-analysis | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | workplace coaching meta-analysis | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | executive coaching systematic review | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | leadership coaching systematic review | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching definition mentoring therapy distinction | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | cognitive-behavioural coaching randomized | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | solution-focused coaching randomized controlled | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching goal attainment self-regulation | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | positive psychology coaching | type:review | 25 resultados |
| 2026-12-14 | OpenAlex | adult development coaching constructive-developmental | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching behaviour change techniques taxonomy | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching implementation intentions | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching working alliance outcomes | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching mechanisms of change self-efficacy | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | neuroscience coaching neurocoaching critique | from_publication_date:2000-01-01 | 3 resultados |
| 2026-12-14 | OpenAlex | executive coaching | type:dissertation | 25 resultados |
| 2026-12-14 | OpenAlex | leadership coaching behavior change | type:dissertation | 25 resultados |
| 2026-12-14 | OpenAlex | coaching psychology theory | type:review | 25 resultados |
| 2026-12-14 | OpenAlex | brain-based coaching neuroscience leadership | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | neuromyths organizational training | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching versus counselling therapy boundaries | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | manager as coach managerial coaching review | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | intentional change theory coaching | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching feedback multisource 360 executive improvement | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | acceptance and commitment coaching workplace randomized | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching transformative learning experiential learning leaders | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching ejecutivo revisión |  | 25 resultados |
| 2026-12-14 | OpenAlex | coaching liderazgo tesis doctoral |  | 25 resultados |
| 2026-12-14 | OpenAlex | coaching executivo revisão sistemática |  | 25 resultados |
| 2026-12-14 | OpenAlex | coaching self-reflection insight goal attainment | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching habit formation behaviour maintenance | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | coaching psychological safety leader | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | self-determination theory coaching autonomy support workplace | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | behaviour change techniques leadership development intervention | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | behavior change technique coding coaching sessions | from_publication_date:2000-01-01 | 25 resultados |
| 2026-12-14 | OpenAlex | deliberate practice leadership development coaching | from_publication_date:2000-01-01 | 25 resultados |

Búsquedas complementarias:
- **OpenAlex por DOI** (script propio en el scratchpad): 37 DOI de textos fundacionales y meta-análisis conocidos (Theeboom 2014, Sonesh 2015, Bozer y Jones 2018, Grant et al. 2009, Smither 2003, Kilburg 1996, Michie 2013, Gollwitzer y Sheeran 2006, etc.): 35 encontrados y 2 con 404 (un DOI mal recordado de Bono et al. 2009 y uno de Lindebaum, que luego se resolvió con el DOI correcto). Bono et al. (2009) quedó sin localizar y **no se incluyó**.
- **OpenAlex por título**: 5 consultas (Bono 2009, Lindebaum y Zundel, neuroliderazgo ×2, Cerni 2010).
- **Europe PMC** (REST): `"executive coaching" AND (meta-analysis OR "systematic review")` → 83 resultados; aportó sobre todo literatura de salud y confirmó las meta-revisiones ya halladas. También se usó para obtener el resumen completo de Almulhim et al. 2023.
- **Crossref** (REST, con pausas): consulta de resúmenes de 9 DOI → ningún resumen disponible.
- **Semantic Scholar**: búsqueda "neurocoaching" y "neuroscience coaching evidence" → **429 Too Many Requests** (dos intentos). La consulta en lote (`/paper/batch`, 9 DOI) **funcionó** y aportó los resúmenes de Athanasopoulou y Dopson 2018, Taylor et al. 2019 y Gollwitzer y Sheeran 2006.
- **Unpaywall**: estado de acceso abierto de 18 DOI de nivel 1.
- **WebSearch**: (1) "neuroscience coaching critique neuro-coaching peer-reviewed" → llevó a Bachkirova y Borrington 2025, Grant 2015 y Passmore y Rowson 2019; (2) resumen de de Haan et al. 2016 → no se encontró el resumen.

Conteo tipo PRISMA (subagente A): registros identificados en OpenAlex = 916 líneas (810 registros únicos) + Europe PMC 25 vistos + búsquedas web → cribado por título y resumen de unos 300 registros sobre coaching organizacional → 85 elegibles evaluados → **60 incluidos**.

## Exclusiones

**Criterios de exclusión en el cribado:** coaching deportivo (relación coach-atleta, desarrollo de entrenadores), coaching docente o escolar sin foco en mecanismos, coaching clínico o de salud (salvo dos fuentes análogas sobre BCT y definición), artículos sobre neuromitos en educación (son contexto, no coaching), chatbots o IA (corresponde a P2) y textos sin datos ni aporte conceptual.

**Elegibles excluidos en la depuración final (por tope de 60, por superposición o por falta de resumen):**
- Burt (2017). The unsolved value of executive coaching: A meta-analysis of outcomes  — 10.1177/174183051701500203
- Graßmann (2020). Understanding what drives the coaching working alliance: A systematic  — 10.53841/bpsicpr.2020.15.2.99
- Haan (2019). A systematic review of qualitative studies in workplace and executive  — 10.1037/cpb0000144
- Wolever (2013). A Systematic Review of the Literature on Health and Wellness Coaching: — 10.7453/gahmj.2013.042
- Spence (2007). Professional and peer life coaching and the enhancement of goal strivi — 10.1080/17439760701228896
- Solms (2022). Simply effective? The differential effects of solution-focused and pro — 10.3389/fpsyg.2022.895439
- Corbu (2021). Positive Psychology Micro-Coaching Intervention: Effects on Psychologi — 10.3389/fpsyg.2021.566293
- MacKie (2014). The effectiveness of strength-based executive coaching in enhancing fu — 10.1037/cpb0000005
- Cerni (2010). Executive coaching can enhance transformational leadership — 10.53841/bpsicpr.2010.5.1.81
- Nieminen (2013). What does an executive coaching intervention add beyond facilitated mu — 10.1002/hrdq.21152
- Howard (2015). Coaching to vision versus coaching to improvement needs: a preliminary — 10.3389/fpsyg.2015.00455
- Molyn (2021). The impact of common factors on coaching outcomes — 10.1080/17521882.2021.1958889
- Grant (2014). The efficacy of executive coaching in times of organisational change — 10.1080/14697017.2013.805159
- Calasso (2025). Coaching in action: investigating actual coaching behaviour over time — 10.1080/17521882.2025.2457690
- Kampa-Kokesch (2001). Executive coaching: A comprehensive review of the literature — 10.1037/1061-4087.53.4.205
- Ely (2010). Evaluating leadership coaching: A review and integrated framework — 10.1016/j.leaqua.2010.06.003
- Grant (2017). The third 'generation' of workplace coaching: creating a culture of qu — 10.1080/17521882.2016.1266005
- Butler (2017). Organizational cognitive neuroscience – potential (non-) implications  — 10.1108/lodj-07-2015-0163
- Boyatzis (2018). The neuroscience of coaching — 10.1037/cpb0000095
- Kampa-Kokesch (2001). Executive Coaching as an Individually Tailored Consultation Interventi — None
- Spence (2006). New directions in the psychology of coaching: The integration of mindf — None
- Jones (2016). The effectiveness of workplace coaching: A meta-analysis of learning a — 10.48780/publications.aston.ac.uk.00028541
- Theeboom (2016). Workplace coaching: Processes and effects — None
- Mbokota (2019). The Process of Transformative Learning in Executive Coaching: a Realis — None
- Parppei (2008). Business coaching itsesäätelyn kehitysinterventiona [Business coaching — None

Motivos: tres solo tenían metadatos (Kampa-Kokesch y Anderson 2001; Ely et al. 2010; Boyatzis y Jack 2018) y no sostienen hallazgos. Hay tesis que duplican artículos ya incluidos (Jones 2016; Theeboom 2016). Hay estudios pertinentes sobre todo para P2 a P4 (MacKie 2014; Nieminen et al. 2013; Grant 2017; Spence y Grant 2007; Grant 2014 sobre cambio organizacional; Burt y Talati 2017; de Haan 2019 cualitativo), que se recomienda que los recojan los subagentes B o C. Hay muestras muy pequeñas (Cerni et al. 2010, n = 14; Howard 2015, n = 18). Y hay resúmenes sin resultados (Solms et al. 2022; Calasso et al. 2025).

Tampoco se incluyeron, por falta de resumen verificable: de Haan et al. 2016 (estudio grande; una fuente web no verificada lo describe con 1.895 clientes, cifra que **no se usa**), Ladegård y Gjerde 2014 e Ianiro et al. 2014.

## Bases que fallaron
- **Semantic Scholar**, búsqueda por palabra clave: 429 (límite de velocidad) en dos intentos. El endpoint por lotes sí funcionó.
- **Crossref**: respondió, pero sin resúmenes para los DOI consultados.
- **Repositorios institucionales bloqueados por el proxy de red (403)** al buscar texto completo: research.ou.nl, centaur.reading.ac.uk, orca.cardiff.ac.uk, openaccess.city.ac.uk, kops.uni-konstanz.de y la Universidad de Surrey (Jones 2016), además de ora.ox.ac.uk (Athanasopoulou y Dopson 2018). Por eso Bozer y Jones 2018, Michie 2013, Gollwitzer y Sheeran 2006, Lindebaum y Zundel 2013, Passmore y Rowson 2019 y Evers et al. 2006 se leyeron solo en resumen. radar.brookes.ac.uk (Bachkirova y Borrington 2025) también estaba bloqueado.
- La descarga desde Emerald (Wang et al. 2021) devolvió HTML en vez de PDF: quedó en resumen.
- No se consultaron ProQuest, OATD, SciELO, Redalyc ni Dialnet por alcance: la P5 (América Latina) corresponde al subagente D.

## Nota sobre años
Para algunos artículos se usa el año de la edición impresa (APA), que difiere en un año del año en línea de OpenAlex: Theeboom 2014 (OpenAlex 2013), Jones et al. 2016 (2015), Lally 2010 (2009) y Grant 2014 (2013). Ambos están dentro de la tolerancia de ±1 del verificador.
