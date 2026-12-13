# Modelo de Mentoría Inside — Diseño

Fecha: 13-dic-2026 · Dueño: Camilo Rico (Director General, Inside Consulting) · Estado: para aprobación

## 1. Intención

Inside Consulting (marca; razones sociales Sapiens Strategy S.A.S. e Inside Transformación S.A.S.) necesita un **producto de mentoría ejecutiva** propio, basado en evidencia doctoral y postdoctoral y diseñado con ciencias del comportamiento. Se vende a empresas y se entrega a CEOs, C-levels y líderes en general.

**Quién mentorea a quién (decidido por Camilo).** El mentor principal es el CEO, que mentorea a sus subalternos directos. El mismo modelo se usa en cascada: esos subalternos lo aplican luego como mentores de sus propios equipos u otras personas. Por ahora Inside **no acompaña** el proceso: la guía tiene que bastarse sola, con la preparación del mentor, la autoevaluación y la medición incluidas. El canal de venta queda fuera de este trabajo.

Para construirlo se crean **cuatro agentes reutilizables (skills)** que corren en cadena: investigar, construir el modelo, atacarlo y redactarlo. Los agentes deben servir de nuevo para actualizar el modelo o investigar otros temas.

## 2. Entregables

| # | Entregable | Para quién | Formato |
|---|---|---|---|
| E1 | Cuatro skills nuevas (sección 5) | Camilo, uso interno repetible | `skills/<nombre>/SKILL.md` en este repositorio |
| E2 | Matriz de evidencia | Interno (respaldo del producto) | Excel `.xlsx` + síntesis `.md` |
| E3 | **Dossier ejecutivo** del Modelo de Mentoría Inside | CEOs, C-levels, comprador | PDF con marca Inside |
| E4 | **Guía paso a paso** para que CEOs y líderes mentoreen a sus ejecutivos, con recomendaciones específicas | El CEO/líder que hace de mentor | PDF con marca Inside |

## 3. Objetivos, no objetivos y antiobjetivos

**Objetivos**
- Una visión global, trazable y actual de la investigación sobre mentoría y de los modelos de mentoría empresarial con evidencia de aplicación.
- Un modelo propio y vendible, donde cada componente se apoya en evidencia y en un mecanismo conductual explícito.
- Una guía que un CEO sin formación en mentoría pueda seguir sesión por sesión.

**No objetivos**
- No es un programa de coaching profesional certificado. Se distingue mentoría de coaching y de sponsorship, y se dice dónde se cruzan.
- No se crea plataforma tecnológica ni software.
- No se diseña la propuesta comercial, el precio ni el canal de venta.
- No se diseña acompañamiento de Inside (por ahora el modelo se aplica sin consultor).

**Antiobjetivos (fracaso aunque "funcione")**
- Citas inventadas, mal atribuidas o sin verificar.
- Un modelo genérico de manual (GROW o el ciclo de Kram reetiquetados) sin diferencial Inside.
- Una guía que le pide al CEO más tiempo del que realmente tiene.
- Recomendaciones que culpan a personas en vez de leer el sistema, o que deciden sobre personas (lente consultora).
- Métricas de satisfacción en lugar de indicadores de negocio y de conducta.

## 4. Restricciones

- **Marca.** Design System "Inside Consulting" (https://claude.ai/artifact/W3pSVdAE3MbbPdLrrXYCY6). Colores: navy-deep #101A3F, navy #1A2E6E, naranja #F27405 (texto pequeño sobre blanco #C4580A), teal #0F8E7C, amarillo #F9AA05, crema #F7F5F0. Tipografía: Poppins títulos e Inter cuerpo. Logo: siempre el logo, nunca el texto "Inside" como etiqueta. Si el logo no se consigue, se avisa antes de entregar.
- **Visión Inside.** Ciencias del comportamiento (COM-B, EAST, arquitectura de decisiones, hábitos), psicología cognitivo-conductual y aprendizaje experiencial. El modelo de mentoría se integra al **Modelo Inside: Insight → Structure → Develop → Evaluate + Consultoría de Inmersión**, no compite con él.
- **Filtro final.** Todo pasa por `inside-lente-consultora` antes de entregarse.
- **Idioma y voz.** Español colombiano, directo, estándar McKinsey/EY, títulos que dicen la conclusión, sin emojis.
- **Fuentes.** Acceso habilitado a OpenAlex, Crossref, Semantic Scholar, Unpaywall, CORE, BASE, OATD, ProQuest, ERIC, Europe PMC, PubMed, arXiv, OSF, SciELO, Redalyc, Dialnet, editoriales (APA, Sage, Wiley, Elsevier, Springer, T&F, Emerald, AOM, OUP, Cambridge), CEBMA, Campbell, Cochrane, EMCC, ICF, CIPD, CCL, ATD, SHRM, BIT, OCDE, McKinsey, Gallup y WEF. Crossref y Semantic Scholar limitan la velocidad (respuestas 429): se consultan despacio, reintentando con espera. Muchos textos completos están detrás de pago: se trabaja con resumen y metadatos y se marca que no se leyó el texto completo.
- **Aprobación.** Nada se ejecuta sin aprobación explícita de Camilo. Hay puntos de control entre etapas (sección 7).

## 5. Los agentes

### 5.1 `inside-investigador-mentoria` (orquestador de investigación)

**Rol.** Investigador doctoral que hace un barrido con el rigor de una revisión sistemática exploratoria (PRISMA-ScR). Reutilizable para otros temas cambiando las preguntas.

**Preguntas de investigación (por defecto, para mentoría)**
1. ¿Qué es la mentoría y en qué se diferencia del coaching, el sponsorship y la tutoría? ¿Qué teorías la explican (Kram, Ragins, Higgins y Kram, intercambio social, aprendizaje social, autodeterminación)?
2. ¿Qué modelos y formatos de mentoría empresarial existen (formal e informal, desarrollo vs. patrocinio, inversa, entre pares, grupal, virtual, redes de desarrollo, ejecutiva/CEO) y cuáles tienen evidencia de aplicación?
3. ¿Qué resultados produce para el mentorado, el mentor y la organización? ¿Qué tamaño de efecto reportan los meta-análisis? ¿Qué la hace fallar (mentoría disfuncional, emparejamiento, falta de tiempo)?
4. ¿Qué dice la evidencia sobre la mentoría de CEOs y altos directivos a sus ejecutivos?
5. ¿Cómo cambia en América Latina y en culturas de alta distancia de poder, como Colombia?
6. ¿Qué mecanismos conductuales explican que la mentoría cambie conductas (práctica deliberada, retroalimentación, intenciones de implementación, modelado, seguridad psicológica)?

**Protocolo**
- Búsquedas en inglés, español y portugués, con sinónimos (mentoring, mentorship, developmental relationship, executive mentoring, reverse mentoring, peer mentoring, sponsorship…).
- Fuentes: sección 4. Tesis doctorales vía OpenAlex (`type:dissertation`), OATD y ProQuest.
- Jerarquía de evidencia (CEBMA): meta-análisis y revisiones sistemáticas > experimentos y cuasiexperimentos > longitudinales > transversales > casos y literatura profesional. Se prioriza 2000–2026, sin excluir los textos fundacionales (p. ej., Kram 1985).
- Modelos de consultoría o de firmas: entran **solo si tienen evidencia publicada de aplicación** (estudio, evaluación o caso documentado con resultados). Los demás van en una lista aparte de "modelos sin evidencia".
- Se detiene por saturación: cuando nuevas búsquedas ya no aportan conceptos ni modelos nuevos.

**Subagentes (en paralelo)**
- A. Fundamentos teóricos (preguntas 1 y 6).
- B. Modelos y formatos empresariales con evidencia (pregunta 2).
- C. Resultados, tamaño de efecto, fallas y mentoría de CEOs (preguntas 3 y 4).
- D. América Latina y Colombia (pregunta 5).
- E. **Verificador** (después de A–D): comprueba cada referencia contra OpenAlex, Crossref o DOI. Confirma autor, año, título, revista y que el hallazgo citado corresponde a la fuente. Lo que no se verifica se descarta.

**Salida**
- `investigacion/matriz_evidencia.xlsx`: una fila por fuente. Columnas: referencia (APA 7), DOI/URL, tipo, país/región, muestra, diseño, nivel de evidencia, hallazgo clave, tamaño de efecto si hay, pregunta a la que responde, leído completo o solo resumen, verificado (sí/no).
- `investigacion/sintesis.md`: respuesta por pregunta, con nivel de confianza (alta, media o baja) y las citas que la sostienen.
- `investigacion/catalogo_modelos.md`: los modelos con evidencia y sin evidencia, más una tabla comparativa.
- `investigacion/protocolo.md`: cadenas de búsqueda, fechas, número de resultados por base y criterios usados (trazabilidad tipo PRISMA).

### 5.2 `inside-arquitecto-mentoria`

**Rol.** Diseñador de intervenciones con ciencias del comportamiento. Toma la investigación y el material interno de Inside y construye el modelo.

**Entrada.** Las salidas de 5.1 más lo que encuentre `inside-agente-central` sobre metodologías Inside de liderazgo y mentoría (Drive, OneDrive, Outlook, Read AI).

**Qué construye**
1. Nombre provisional y promesa del modelo (Camilo aprueba el nombre).
2. Principios de diseño (5 a 7), cada uno con su evidencia.
3. Arquitectura: fases alineadas al Modelo Inside (Insight → Structure → Develop → Evaluate), roles (CEO mentor, ejecutivo mentorado y, en cascada, el ejecutivo como mentor de su equipo), duración y cadencia. El modelo funciona sin acompañamiento de Inside.
3b. Manejo del doble rol jefe-mentor: qué se separa de la evaluación de desempeño, la confidencialidad y cómo se protege la seguridad psicológica.
3c. Cascada: cómo el mentorado se vuelve mentor (cuándo está listo, qué cambia en la guía y cómo se sostiene la calidad sin un tercero).
4. Rituales y herramientas: diagnóstico inicial, acuerdo de mentoría, estructura de sesión, tareas entre sesiones, revisión de mitad de ciclo y cierre.
5. **Mapa conductual:** por cada conducta objetivo (del mentor y del mentorado), la barrera COM-B y la técnica de cambio de conducta (taxonomía BCT v1 de Michie) que la ataca, con su evidencia.
6. Diseño del contexto (visión contextualista): qué debe cambiar en agenda, incentivos, rituales de gerencia y gobierno para que la mentoría se sostenga sola.
7. Métricas por niveles: conducta, resultados del ejecutivo, indicadores de negocio y un método de retorno para el cliente (Kirkpatrick/Phillips), con línea base.
8. Diferenciales frente a los modelos del catálogo.

**Salida.** `modelo/modelo_mentoria_inside.md`. Cada componente lleva la referencia o la fila de la matriz que lo justifica. Lo que no tenga evidencia se marca como "propuesta Inside".

### 5.3 `inside-comite-rojo-mentoria`

**Rol.** Ataca el modelo antes de que llegue a un cliente. Tres lentes independientes, en paralelo, que no se leen entre sí:
- **CEO colombiano escéptico, sin tiempo:** ¿lo haría? ¿Cuánto tiempo pide? ¿Qué lo haría abandonar en el mes dos?
- **Académico exigente (revisor de revista):** ¿la evidencia sostiene lo que se afirma? ¿Hay saltos, citas débiles o efectos exagerados?
- **Ejecutivo mentorado (subalterno del CEO):** ¿me siento seguro de hablar con franqueza a mi jefe? ¿Qué me haría fingir avances? ¿Lo podría replicar con mi propio equipo?

**Salida.** `modelo/comite_rojo.md`: las fallas ordenadas por gravedad (crítica, alta, media), cada una con una corrección propuesta. El arquitecto corrige y registra qué cambió y qué no, con su razón.

### 5.4 `inside-redactor-mentoria`

**Rol.** Redactor ejecutivo y diseñador editorial de Inside. Convierte el modelo corregido en los dos PDF.

**E3 Dossier ejecutivo (estructura propuesta, ~25–35 páginas)**
1. Resumen ejecutivo en una página.
2. Por qué la mentoría ejecutiva importa: evidencia con cifras y fuentes.
3. Qué sabemos: síntesis de la investigación mundial (mapa de teorías y modelos).
4. Qué funciona y qué falla.
5. El Modelo de Mentoría Inside: principios, arquitectura y mapa conductual (con diagramas).
6. Cómo se mide el impacto.
7. Cómo se implementa en una organización (ruta y roles).
8. Anexo: metodología de la investigación y referencias.

**E4 Guía paso a paso (estructura propuesta, ~30–45 páginas)**
Es autosuficiente: el CEO la aplica sin consultor. Sirve igual para el ejecutivo que después mentorea a su equipo.
1. Cómo usar esta guía y qué se le pide al mentor (tiempo real por mes). Autodiagnóstico y preparación del mentor.
2. Antes de empezar: elegir a quién mentorear, conversación de arranque y acuerdo de mentoría (plantilla).
3. El ciclo completo, mes a mes (6 a 12 meses según el modelo): objetivo, guion de cada sesión, preguntas poderosas, tarea entre sesiones y señal de avance.
4. Herramientas: plantillas, listas de chequeo y registro de sesión.
5. Situaciones difíciles: el mentorado que no avanza, conflicto de rol jefe-mentor, temas personales, confidencialidad.
6. Recomendaciones específicas (qué hacer y qué no) con su porqué.
7. Cómo medir el avance y cerrar el ciclo (autoevaluación de mentor y mentorado, sin depender de un tercero).
8. La cascada: cómo pasar el modelo a la siguiente línea de líderes.

**Producción del PDF.** HTML con la marca Inside, convertido a PDF con el Chromium instalado (Playwright), en tamaño carta. Antes de entregar se revisa que el texto no se pise, que las imágenes no salgan pixeladas, que el logo esté y que las páginas corten bien.

## 6. Agentes existentes que entran en la cadena

- `inside-agente-central`: búsqueda interna de material Inside sobre liderazgo y mentoría. Si una fuente no está conectada en esta sesión, lo dice y sigue.
- `inside-lente-consultora`: filtro final de E3 y E4.
- El Design System Inside y el logo, para los PDF (vía `inside-agente-central`, sección Marca).

## 7. Flujo y puntos de control

```
1. Investigador (A–D en paralelo → E verificador)  ┐
   + búsqueda interna (agente central)             ┘ → CONTROL 1: Camilo revisa la síntesis y el catálogo
2. Arquitecto → 3. Comité rojo → 2'. Arquitecto corrige → CONTROL 2: Camilo aprueba el modelo y su nombre
4. Redactor: texto de E3 y E4 → lente consultora → CONTROL 3: Camilo aprueba el texto
5. Diseño y PDF → verificación visual → CONTROL 4: entrega final
```

Cada control es una pausa real: no se avanza sin el sí de Camilo.

## 8. Enfoques considerados

| Enfoque | Ventaja | Desventaja | Decisión |
|---|---|---|---|
| **A. Cuatro skills en cadena** con subagentes paralelos en la investigación | Reutilizable por partes, revisión entre etapas, comité independiente | Más archivos y más corridas | **Elegido por Camilo** |
| B. Una sola skill que hace todo | Simple de invocar | No se puede reusar el investigador ni revisar etapas; el comité no es independiente | Descartado |
| C. Sin skills: investigación ad hoc en esta sesión | Rápido de arrancar | Nada queda reutilizable, contra lo que pidió Camilo | Descartado |

## 9. Decidido por Camilo

- El modelo es un producto vendible, con informe y metodología para entregar a CEOs, C-levels y líderes.
- Las skills son reutilizables.
- Se desbloquean las bases académicas (hecho el 13-dic-2026).
- Formato final: PDF con el look and feel de Inside Consulting.
- Entregables: dossier completo y guía paso a paso con recomendaciones específicas.
- Mentor: el CEO a sus subalternos directos; luego en cascada, los subalternos a sus equipos u otras personas.
- Inside no acompaña el proceso por ahora: la guía es autosuficiente.
- El canal de venta no se trata.

## 10. Propuesto por Claude (corregible)

- Marca escrita "Inside" (Camilo dicta "Insight"; las skills registran "Inside").
- Duración del ciclo: la define el arquitecto con la evidencia (rango esperado de 6 a 12 meses).
- Ubicación de archivos: `skills/`, `investigacion/`, `modelo/` y `entregables/` en este repositorio, rama de trabajo.

## 10b. Aclaraciones tras la revisión del constructor

- **Alcance del plan.** Cubre las dos cosas: construir las cuatro skills (E1) y correr la cadena completa hasta E2–E4, con las cuatro pausas de la sección 7.
- **Dónde viven las skills (propuesta Claude).** Se escriben en `skills/<nombre>/SKILL.md` en este repositorio y además se empaquetan en un `.zip` por skill. Camilo las sube a sus skills de claude.ai, como las demás `inside-*`, para que carguen en cualquier sesión. Mientras no se suban, esta sesión las ejecuta leyendo el archivo.
- **Acceso real a fuentes (propuesta Claude).** La columna vertebral son las fuentes abiertas: OpenAlex, Crossref, Semantic Scholar, Unpaywall, CORE, BASE, Europe PMC, SciELO, Redalyc y Dialnet. Las bases de pago (ProQuest, editoriales) se usan para metadatos y resúmenes. Si no hay texto completo abierto, la matriz lo marca "solo resumen". La promesa al cliente se escribe así: "revisión exploratoria sistemática de literatura académica", no "revisión exhaustiva".
- **Presupuesto de la investigación (propuesta Claude).** Hasta 5 subagentes de investigación, más el verificador y el comité. Tope orientativo: entre 150 y 250 fuentes incluidas en la matriz, y se corta antes si hay saturación. El protocolo reporta cuántas fuentes se revisaron y cuántas se incluyeron.

## 11. Queda a criterio del constructor

- La redacción exacta de las cadenas de búsqueda y el orden de consulta por base.
- El diseño visual de cada página dentro de la marca.
- La herramienta concreta para el Excel y para la conversión a PDF.
