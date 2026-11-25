---
name: presupuesto-tokens
description: Control de gasto de tokens del director. Se ejecuta justo antes de cada tarea cara (render, revisión, Chrome, ronda de corrección, lote de ideas, consulta a varios agentes) para decidir si vale la pena, cómo abaratarla sin bajar la calidad del video y apuntar lo gastado.
---

# Skill: presupuesto de tokens (director)

Objetivo: gastar lo menos posible sin perder calidad de video. La usa **solo el director**, sin lanzar ningún agente: es una comprobación de 30 segundos antes de encargar trabajo caro.

## 1 · Cuándo se ejecuta (puertas)

Antes de **cualquiera** de estos encargos. Los costes son orientativos (medidos en producciones reales con este mismo sistema); **sustitúyelos por los tuyos** a medida que los midas (§4).

| Puerta | Coste orientativo | Pregunta clave |
|---|---|---|
| Render o re-render del editor | 180–260K | ¿Puedo juntar más cambios en esta pasada? |
| Render completo con piezas nuevas | 500–700K | ¿Cuántas piezas nuevas pide el plan? ¿Se pueden reutilizar? |
| Prueba de 10 s con piezas nuevas | 300–400K | ¿El plan usa el catálogo? Más de 3 piezas nuevas encarece |
| Construir una capa nueva del editor (primer video de un estilo) | 0.8–1.5M | ¿Se puede empezar con lo que trae el architect y construir poco a poco? |
| Guion + escenas (creative) | ~100K | ¿Ya está el análisis de la referencia? (evita la v2) |
| Concepto (strategist) | ~87K | — |
| Revisión del reviewer | ~150K completa · ~80K acotada | ¿Completa o solo de lo que cambió? |
| Investigación con Chrome (social) | ~60K Sonnet · ~200K Opus | ¿Hace falta ya? |
| Lote de ideas (strategist) | 90–115K | ¿Hay ideas guardadas sin usar? |
| Consulta a 2+ agentes | ~45K cada uno | ¿Basta con uno? |
| Retomar tras un corte de sesión (editor) | +120–260K por corte | ¿Hay margen de sesión para terminar? Si no, no lanzar el render |
| Ronda de corrección nueva | editor + reviewer ≈ 350K | ¿Es MAJOR/CRITICAL o se puede aceptar o agrupar? |

Coste de referencia por video completo (concepto → entrega) con el estilo ya montado: **~0.9–1.2M tokens**. Si un proyecto pasa de 1.5M, avisar al creador.

## 2 · Checklist (responder en la cabeza, no en archivo)

1. **¿Es necesario ahora?** Si el resultado no desbloquea el siguiente paso del creador, se pospone y se agrupa.
2. **¿Se puede agrupar?** Todos los cambios pendientes del mismo video en **una** pasada del editor y **una** revisión. Nunca dos renders seguidos por cambios pequeños.
3. **¿Qué alcance mínimo?**
   - Revisión: completa solo en el primer render; en rondas, solo los hallazgos y lo que tocó el editor, más especificaciones.
   - Editor: si solo cambia el audio, render de solo audio con el vídeo copiado.
   - Chrome: solo las cuentas y fechas necesarias; reutilizar los datos de `publicacion/cuentas/` si tienen < 4 días.
4. **¿Qué modelo/esfuerzo?**
   - Guion, escenas, edición, revisión → modelo por defecto (la calidad se juega aquí).
   - Búsquedas de datos, comprobaciones de disco, tareas mecánicas → `effort: "lower"` y, si es posible, `model: "sonnet"` o `"haiku"`.
5. **¿Uno o varios agentes?** Consultas: uno solo, salvo dudas de narrativa (strategist + creative-producer).
6. **¿Lo decido yo?** Lo técnico (niveles, márgenes, sincronía, a quién lanzar, orden) lo decide el director. Al creador solo: lo creativo, el estilo y lo que cuesta dinero.
7. **¿Lo hago yo con un comando?** `ffprobe`, `sha256`, `ebur128`, existencia de archivos y pruebas de API las hace el director con Bash.

## 3 · Reglas fijas que ahorran sin bajar calidad
- **Una pasada por ronda:** correcciones del reviewer + preferencias del creador pendientes van juntas.
- **Encargos cortos y precisos:** rutas exactas, qué cambiar y qué no tocar; nada de «revisa todo».
- **Sin reglas inventadas** en los encargos (causan rondas extra).
- **Decisiones del estilo al perfil:** cada preferencia del creador va al `perfil.md` para no volver a consultarla.
- **No releer informes largos:** usa el resumen del agente y comprueba en disco lo imprescindible.
- **La música, el ambiente y la densidad de SFX se deciden antes de la prueba de 10 s.**
- **Nunca dos agentes sobre el mismo generador a la vez.**

## 4 · Registro
Al recibir cada entrega, una línea en el `project-log.md` del slug:

```
- tokens · <agente> · <encargo> · <N>K
```

(`<N>` = `subagent_tokens` del aviso de fin de tarea). Al entregar el video, sumar y añadir a la señal `🎬 PROYECTO ENTREGADO`: `tokens ≈ X.XM (mayor gasto: <encargo>)`. Si una partida supera la tabla de la §1 en más de un 50 %, anotar por qué y actualizar la tabla.

## 5 · Modelo y esfuerzo por agente
Fijado en el frontmatter de cada agente (`model:` / `effort:`). El editor nunca usa Sonnet (la edición necesita el modelo grande). **Ajústalo al plan del creador** (`canal.md`): con Pro, conviene usar Sonnet en el strategist y el creative-producer para las tareas sencillas.

| Agente | Modelo | Esfuerzo | Ajuste al lanzar |
|---|---|---|---|
| video-editor | opus | high | — |
| quality-reviewer | opus | high | rondas acotadas: `effort: "lower"` |
| creative-producer | opus | medium | — |
| viral-strategist | opus | medium | — |
| social-strategist | **sonnet** | medium | análisis de fondo: `model: "opus"` solo esa vez |
| executive-producer | opus | medium | — |

**Si Sonnet no da la talla** (datos sin fuente, informe incompleto o 2 entregas flojas seguidas): relanza ese encargo con `model: "opus"`, avisa al creador del cambio y del motivo y anótalo en el `project-log.md`.

## 6 · Análisis posterior de cada video
Al entregar cada video, el director (sin lanzar agentes) escribe en su `project-log.md` una sección `## Análisis posterior`:
1. **Tokens:** total y por agente/encargo, frente a la tabla de la §1.
2. **Fallos:** cada ronda, reintento o encargo repetido, con su causa y su coste.
3. **Ahorros:** qué se habría podido agrupar, acotar, pasar a Sonnet o resolver con un comando.
4. **Cambios:** 1–3 reglas concretas que se aplican desde el siguiente video; se escriben aquí (§7) o en el agente afectado, y se comunican al creador en la entrega.

## 7 · Reglas aprendidas (análisis posteriores)
(Vacío. Cada video añade aquí sus 1–3 reglas, con fecha y slug.)

## Cierre de tareas grandes
Tras cada prueba de 10 s, render completo, ronda de corrección o revisión: estima el consumo con `<python> nichos/shorts/herramientas/consumo_sesion.py`, apunta tokens y consumo en el `project-log.md` y deja `RESUME.md` con el estado y el siguiente paso exacto. Pide al creador la lectura real (`/usage`) cuando la estimación pase del 60 % o antes de un render completo, y calibra con `--calibrar <sesión %> <semanal %>`. Con la sesión > 75 %, avisa al creador antes de lo siguiente.
