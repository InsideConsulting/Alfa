# Modelo de Mentoría Inside — Plan de construcción

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Crear las cuatro skills de mentoría de Inside y correr la cadena hasta el dossier y la guía en PDF, con cuatro pausas de aprobación de Camilo.

**Architecture:** Cada skill es un `SKILL.md` con sus scripts de apoyo en `skills/<nombre>/`. Dos scripts Python hacen el trabajo mecánico y se prueban: buscar en OpenAlex y verificar referencias contra OpenAlex/Crossref/DOI. Un tercer script convierte HTML con la marca Inside a PDF. Las corridas de investigación y redacción las hacen subagentes que siguen los `SKILL.md`.

**Tech Stack:** Python 3 (requests, openpyxl, pytest), Playwright + Chromium preinstalado para el PDF, API de OpenAlex y Crossref.

**Spec:** `docs/superpowers/specs/2026-12-13-modelo-mentoria-inside-design.md`

## Global Constraints

- Marca escrita "Inside Consulting"; razones sociales Sapiens Strategy S.A.S. e Inside Transformación S.A.S.
- Colores: #101A3F, #1A2E6E, #F27405 (texto pequeño sobre blanco #C4580A), #0F8E7C, #F9AA05, #F7F5F0. Poppins títulos, Inter cuerpo. Logo, nunca el texto "Inside" como etiqueta.
- Español colombiano, títulos que dicen la conclusión, sin emojis.
- Mentor: el CEO a sus subalternos directos, luego en cascada. Inside no acompaña: la guía es autosuficiente. No se trata el canal de venta.
- Toda cita verificada (autor, año, título, DOI/URL). Lo no verificado se descarta.
- Tope de 150 a 250 fuentes incluidas; corte antes por saturación.
- Nada avanza tras una pausa (CONTROL 1–4) sin el sí explícito de Camilo.

## Review Focus

- DOI inexistente o que apunta a otro artículo: el verificador lo marca `verificado=no`, no lo acepta.
- API con respuesta 429 o caída: el script reintenta con espera y, al final, falla con mensaje claro; no devuelve una lista vacía como si no hubiera resultados.
- Fuente sin resumen ni texto abierto: la matriz la marca "solo metadatos" y no se usa para afirmar un tamaño de efecto.
- Tildes y eñes en títulos y en el PDF: se ven bien (UTF-8 y fuentes incrustadas).
- Logo no disponible: el PDF no se genera en silencio sin logo; el script exige la ruta del logo.

---

### Task 1: Skill investigadora y sus scripts

**Files:**
- Create: `skills/inside-investigador-mentoria/SKILL.md`
- Create: `skills/inside-investigador-mentoria/scripts/buscar_openalex.py`
- Create: `skills/inside-investigador-mentoria/scripts/verificar_referencias.py`
- Test: `skills/inside-investigador-mentoria/tests/test_scripts.py`

**Interfaces:**
- Produces: `buscar(consulta: str, filtros: str = "", por_pagina: int = 50, paginas: int = 1) -> list[dict]` con claves `id, doi, titulo, anio, autores, tipo, revista, citas, resumen, acceso_abierto_url`. CLI: `python buscar_openalex.py "<consulta>" --filtros "type:dissertation" --salida x.jsonl`.
- Produces: `verificar(ref: dict) -> dict` (entrada con `titulo`, `anio`, `autores`, `doi?`) que devuelve la ref con `verificado: bool`, `fuente_verificacion: str`, `doi_confirmado: str|None`. CLI sobre un `.jsonl`.

- [ ] **Step 1: Write the failing tests**

```python
def test_buscar_devuelve_campos():
    r = buscar("mentoring meta-analysis", por_pagina=5)
    assert len(r) == 5 and {"doi","titulo","anio","resumen"} <= r[0].keys()

def test_buscar_tesis():
    r = buscar("mentoring", filtros="type:dissertation", por_pagina=3)
    assert all(x["tipo"] == "dissertation" for x in r)

def test_verificar_referencia_real():
    # Allen, Eby, Poteet, Lentz & Lima (2004), J. Applied Psychology
    v = verificar({"titulo": "Career benefits associated with mentoring for proteges: a meta-analysis", "anio": 2004, "autores": ["Allen"]})
    assert v["verificado"] and v["doi_confirmado"]

def test_verificar_rechaza_inventada():
    v = verificar({"titulo": "Quantum mentoring in Martian enterprises", "anio": 2019, "autores": ["Nadie"], "doi": "10.9999/falso.123"})
    assert v["verificado"] is False

def test_reintento_429(monkeypatch):
    # simula 429 permanente: debe lanzar RuntimeError, no devolver []
    ...
```

- [ ] **Step 2: Run** `pytest skills/inside-investigador-mentoria/tests -v` → FAIL (módulos no existen).
- [ ] **Step 3: Implement both scripts.** OpenAlex con `mailto` genérico (sin datos de Camilo), reconstruye el resumen desde `abstract_inverted_index`; reintento exponencial ante 429/5xx (4 intentos) y luego `RuntimeError`. Verificación: por DOI en OpenAlex y Crossref; sin DOI, búsqueda por título con similitud ≥ 0.9 y año ±1.
- [ ] **Step 4: Write `SKILL.md`** con el rol, las 6 preguntas, el protocolo, los subagentes A–E y las salidas de la sección 5.1 del spec; reutilizable cambiando las preguntas.
- [ ] **Step 5: Run tests** → PASS.
- [ ] **Step 6: Commit.**

### Task 2: Skills arquitecto, comité rojo y redactor, con el generador de PDF

**Files:**
- Create: `skills/inside-arquitecto-mentoria/SKILL.md`
- Create: `skills/inside-comite-rojo-mentoria/SKILL.md`
- Create: `skills/inside-redactor-mentoria/SKILL.md`
- Create: `skills/inside-redactor-mentoria/scripts/html_a_pdf.py`
- Create: `skills/inside-redactor-mentoria/plantilla/marca_inside.css`
- Test: `skills/inside-redactor-mentoria/tests/test_pdf.py`

**Interfaces:**
- Produces: `html_a_pdf(html: Path, pdf: Path, logo: Path) -> int` (número de páginas); lanza `FileNotFoundError` si falta el logo. Tamaño carta, márgenes 18 mm, fuentes incrustadas.

- [ ] **Step 1: Failing tests:** un HTML de prueba con "Mentoría, año, señal" genera un PDF de ≥1 página cuyo texto extraído contiene "Mentoría" y "señal"; sin logo lanza `FileNotFoundError`.
- [ ] **Step 2: Run** → FAIL.
- [ ] **Step 3: Implement** `html_a_pdf` con Playwright (`page.pdf(format="Letter")`) y `marca_inside.css` con los colores y fuentes de Global Constraints.
- [ ] **Step 4: Write the three `SKILL.md`** según las secciones 5.2, 5.3 y 5.4 del spec, incluidos el doble rol jefe-mentor, la cascada, la guía autosuficiente y las tres lentes del comité (CEO escéptico, académico, ejecutivo mentorado).
- [ ] **Step 5: Run tests** → PASS.
- [ ] **Step 6: Empaquetar** cada skill en `skills/dist/<nombre>.zip` y comprobar con `unzip -l` que trae `SKILL.md` en la raíz de su carpeta.
- [ ] **Step 7: Commit.**

### Task 3: Corrida de investigación → CONTROL 1

**Files:**
- Create: `investigacion/protocolo.md`, `investigacion/matriz_evidencia.xlsx`, `investigacion/sintesis.md`, `investigacion/catalogo_modelos.md`, `investigacion/interno_inside.md`

- [ ] **Step 1:** Lanzar en paralelo los subagentes A, B, C y D siguiendo `skills/inside-investigador-mentoria/SKILL.md`. Cada uno escribe `investigacion/crudo_<letra>.jsonl` y `investigacion/notas_<letra>.md`.
- [ ] **Step 2:** En paralelo, búsqueda interna (inside-agente-central) de material Inside sobre liderazgo y mentoría → `interno_inside.md`. Si una fuente no está conectada, se anota y se sigue.
- [ ] **Step 3:** Subagente E: `verificar_referencias.py` sobre todo lo citado, más una revisión de que cada hallazgo corresponde a su fuente.
- [ ] **Step 4:** Consolidar la matriz (`openpyxl`, columnas del spec 5.1), la síntesis por pregunta con nivel de confianza, el catálogo y el protocolo con los conteos por base.
- [ ] **Step 5: Check:** el 100 % de las filas incluidas tiene `verificado=sí`; hay entre 150 y 250 incluidas o una nota de saturación; cada pregunta tiene respuesta y nivel de confianza.
- [ ] **Step 6: Commit y CONTROL 1:** entregar la síntesis y el catálogo a Camilo. **Pausa.**

### Task 4: Modelo y comité rojo → CONTROL 2 (después del sí de Camilo)

- [ ] Arquitecto → `modelo/modelo_mentoria_inside.md`; comité rojo con 3 subagentes independientes → `modelo/comite_rojo.md`; el arquitecto corrige y registra los cambios. Check: cada componente cita una fila de la matriz o dice "propuesta Inside". Commit y **CONTROL 2** (modelo y nombre).

### Task 5: Texto de dossier y guía → CONTROL 3

- [ ] El redactor escribe `entregables/dossier.html` y `entregables/guia.html`; pasan por inside-lente-consultora. Check: estructura de la sección 5.4 completa y sin citas fuera de la matriz. Commit y **CONTROL 3**.

### Task 6: PDF final → CONTROL 4

- [ ] Logo desde el Design System o OneDrive (Marca Inside); `html_a_pdf` para ambos; revisión visual con capturas a 2x de páginas muestra (texto que no se pisa, logo, cortes de página). Entregar los PDF y **CONTROL 4**.
