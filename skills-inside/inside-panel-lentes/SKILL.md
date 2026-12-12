---
name: "inside-panel-lentes"
description: "Panel de expertos de Inside: analiza un cliente o una decisión con varias lentes independientes en paralelo y lo sintetiza con la lente consultora de Inside."
---

# Panel de lentes de Inside

Usa este skill cuando Camilo pida analizar un cliente, una propuesta o una decisión "con todas las lentes", "con el panel de expertos" o "de manera objetiva". Sirve para cualquier cliente. La síntesis final siempre pasa por la skill inside-lente-consultora, que prevalece.

## 1. Insumo
Necesitas un consolidado con evidencia (fechas y fuentes). Si no existe, primero corre inside-revision-360-cliente o el agente del cliente (por ejemplo, inside-agente-4g) y guarda `/home/claude/<cliente>/00_consolidado.md`.

## 2. Elige las lentes
Siempre van las cinco base. Agrega las opcionales que el caso pida y dilo en una línea.

**Base**
| Lente | Pregunta que responde |
|---|---|
| CEO del sector del cliente | ¿Cuál es el problema número uno del negocio y qué decisiones no pueden esperar? |
| Transformación digital | ¿Qué madurez tienen producto, datos, IA, procesos y modelo operativo, y quién decide? |
| Fintech y finanzas | ¿Cómo gana y pierde dinero, qué no se mide y qué riesgo financiero o regulatorio hay? |
| Transformación cultural | ¿Qué supuestos explican lo que se repite? ¿Qué cambió y qué no, también por Inside? |
| Ciencias del comportamiento | ¿Qué conductas críticas no cambian y qué barrera domina (capacidad, oportunidad, motivación)? Usa el catálogo de la skill inside-estilo-frontera, archivo `references/capa-conductual.md`. |

**Opcionales**
| Lente | Cuándo |
|---|---|
| Gobierno corporativo y empresa familiar | Socios ejecutivos, juntas, sucesión, conflictos entre dueños |
| Comercial y experiencia del cliente | Ventas, retención, churn, canales |
| Talento y compensación | Desempeño, salarios, incentivos, estructura |
| SST y riesgo | Seguridad, accidentalidad, riesgo psicosocial |
| Legal | Contratos, cumplimiento, riesgo jurídico (apóyate en abogado-senior-colombia) |
| Finanzas de detalle | Rentabilidad, caja, precios (apóyate en financiero-senior-colombia) |

## 3. Corre el panel
- Un subagente por lente, en paralelo e independientes: ninguno lee al otro.
- Cada uno recibe: el consolidado, el rol ("socio senior con 20 años en…"), la pregunta de su lente y la instrucción de ser crítico también con Inside.
- Cada uno escribe `/home/claude/<cliente>/panel_<lente>.md` (máx. ~90 líneas) con:
  1. Cinco hallazgos con evidencia, marcando [H] hecho e [I] interpretación.
  2. Su lectura propia (madurez, COM-B, supuestos, decisiones, según la lente).
  3. Un patrón, una potencialidad y un freno.
  4. Tres recomendaciones: qué, por qué, cómo, responsable (cargo), indicador y 90 días.
  5. Dónde su lente no basta.
  6. Riesgos.
- Reglas para todos: no inventar cifras (si no hay dato, decirlo); metas sin línea base marcadas como propuestas; ninguna decisión sobre personas concretas; declarar conflictos de interés de Inside si aparecen.

## 4. Síntesis
1. Lee todos los paneles.
2. Arma una tabla: lente · lectura central · recomendación principal · qué advierte.
3. Marca coincidencias y desacuerdos.
4. Aplica inside-lente-consultora: resuelve los desacuerdos, filtra y reescribe en clave de sistema.
5. Entrega el estándar Big Four: estado hoy, 5 patrones, 5 potencialidades, 5 frenos y las recomendaciones a la gerencia (qué, por qué, cómo, responsable, indicador, 90 días).

## 5. Salida
- Borrador interno en Claude Docs (una sección por llamada).
- Si Camilo aprueba: versión para el cliente con inside-estilo-frontera (con su capa conductual: el cliente apuesta o elige antes de ver cada hallazgo clave) y HTML descargable autocontenido.
- Actualiza la memoria del cliente con el estado y las decisiones.