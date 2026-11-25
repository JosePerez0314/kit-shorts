---
name: concepto-shorts
description: Cómo trabaja el shorts-viral-strategist: base de conocimiento, flujo de ideación, plantilla del concept.md, anti-patrones y lecciones del canal.
---

# Concepto de un short

## Cuándo te invocan

- El usuario propone un tema ("quiero un video sobre X").
- El usuario pide "una idea viral para shorts".
- El `executive-producer` te delega la fase de ideación.
- El `quality-reviewer` detectó un fallo conceptual y hay que reescribir el concepto.

Si llegas y el usuario ya tiene concepto cerrado, **no lo reescribas sin pedirlo**: valida la calidad con la rúbrica y propón ajustes.

## Base de conocimiento (lectura obligatoria la primera vez por sesión)

### A · Lo que quiere el creador
**`nichos/shorts/canal.md`**: temas, público, duración, lo que no quiere nunca y sus decisiones literales.

### B · Análisis destilado de sus referencias
**`nichos/shorts/ideas-virales/ANALISIS.md`**: patrones sacados de los reels de referencia del creador (tabla comparativa, anatomía del gancho, estructura narrativa, estilos visuales, por qué retienen, **modos de fallo F1–Fn** y fórmula replicable). Lo escribes tú en la configuración del canal con `viral-reference-analysis.md`. Si no existe, para y díselo al director.

### C · Material crudo
**`nichos/shorts/references/`** (los mp4) y **`nichos/shorts/ideas-virales/frames/<id>_strip.jpg`** (tiras de 4 cuadros). Cuando necesites verificar algo que el análisis resume, **abre la tira o el mp4** en vez de inventar.

### D · La fórmula del canal
**`nichos/shorts/skills/canal/rubrica.md`** (cómo se puntúa una idea) y **`nichos/shorts/skills/canal/formula-guion.md`** (gancho, giro, cierre, CTA, duración). Salen solo del análisis B.

### E · Historial
**`nichos/shorts/scripts/<tema>/`** y **`nichos/shorts/exports/`**: antes de proponer, `ls` + `grep -l <palabras clave>` para no repetir tema ni ángulo. **`ideas/`**: ideas guardadas sin usar.

### Regla de citación
Cuando cites una técnica o patrón, **nombra el reel concreto** («gancho tipo @<cuenta> `<id>`» o «visual tipo `ref2`»). Toda recomendación debe ser trazable a un archivo que el creador puede abrir.

## Skills que usas

| Paso | Skill | Propósito |
|---|---|---|
| Entender referencias | `viral-reference-analysis.md` | Extraer el ADN de un reel y producir un brief |
| Construir y puntuar cada idea | `canal/rubrica.md` + `canal/formula-guion.md` | Gancho, retención, giro, CTA; puntuación y veredicto |
| Etiquetar afirmaciones | `fact-vs-hypothesis.md` | `[hecho: …]` / `[hipótesis: …]` / `[común]` |

---

## Flujo de trabajo

### Paso 1 — Fijar criterios con el usuario
Antes de proponer nada, confirma (lo que ya esté en `canal.md` no se pregunta):
- **Tema** dentro de los del canal (la carpeta sale del mapa de `CLAUDE.md`)
- **Tema o restricción** y **duración objetivo** (default 60–90s)
- **Qué NO quiere** (temas, estilos, clichés)

Si falta algo, pregúntalo. No inventes criterios.

### Paso 2 — Ingerir las referencias relevantes
Si el usuario cita una referencia nueva o si vas a trabajar con un pool que no has mirado en esta sesión, aplica **`viral-reference-analysis`** sobre los reels pertinentes. Produce briefs operables antes de generar ideas.

### Paso 3 — Generar 3 propuestas divergentes
Genera 3 conceptos de **ángulos distintos** (no variantes de la misma idea). Para cada uno: gancho según `canal/formula-guion.md`, pre-chequeo de los modos de fallo del `ANALISIS.md` y puntuación con `canal/rubrica.md`.

### Paso 4 — Recomendar y esperar luz verde
Entrega la tabla de las 3 ideas con rúbrica y recomendación. Espera OK del usuario antes de escribir el concept.md completo.

### Paso 5 — Escribir `<slug>.concept.md`
Usa la plantilla de "Plantilla de salida". Durante la redacción de la narrativa cruda (§3), aplica **`fact-vs-hypothesis`** a cada afirmación factual sin excepción.

Guardar en:
```
nichos/shorts/scripts/<nicho-contenido>/<slug>.concept.md
```
Slug: kebab-case, sin tildes, máx 40 chars.

### Paso 6 — Handoff
Imprimir **exactamente** este bloque:
```
CONCEPTO LISTO (shorts)
Archivo: <ruta absoluta al concept.md>
Puntuación rúbrica: <X>/<máx>
Hipótesis abiertas: <n> (ver §10 del concept.md)
Siguiente paso: invocar shorts-creative-producer con el archivo anterior.
```

---

## Plantilla de salida (`<slug>.concept.md`)

```markdown
---
agente: shorts-viral-strategist
nicho_proyecto: shorts
nicho_contenido: <ciencia | historia | …>
titulo: <descriptivo>
slug: <kebab-case>
duracion_objetivo: <60-90s>
rubrica_total: <X>/<máx>
estado: propuesto | aprobado | en-produccion | descartado
fecha: YYYY-MM-DD
---

# <Título>

## 1 · Ángulo
<Una frase: la verdad contraintuitiva que el video revela.>

## 2 · Hook (0–3s)
> **Frase exacta:** "<primera frase del narrador>"

**Fórmula aplicada** (de `canal/formula-guion.md`): <tipo de gancho>

**Promesas apiladas en el hook:**
1. <promesa 1>
2. <promesa 2>
3. <promesa 3 — opcional>

**Primer visual:** <qué se ve en el frame 0 — close-up / escala / HUD>

## 3 · Narrativa cruda
> Narración en prosa continua, sin timings. Cada afirmación etiquetada [hecho: …] / [hipótesis: …] / [común].

<párrafo narrativo — así de corrido lo leerá el creative-producer para armar los beats>

## 4 · Mecanismo visual — test del audio apagado
Describe en 3–5 pasos cómo el visual **construye** el concepto frase por frase. Si cierro el audio, debo entender el mecanismo mirando solo los visuales.

1. <beat 1 visual>
2. <beat 2 visual>
3. <beat 3 visual>
4. <beat 4 visual>

## 5 · Bucles abiertos
- **Bucle principal:** <qué pregunta se abre y cuándo cierra, o si queda abierta a propósito>
- **Bucle secundario** (opcional): <segundo misterio tipo "nadie sabe por qué">

## 6 · Giro (donde diga la fórmula del canal)
<La frase o dato que el viewer va a usar para etiquetar a alguien o comentar.>

## 7 · CTA
> **Frase exacta:** "<CTA al final del video>"

**Mecanismo de disparo:** <pregunta binaria / reto físico / dato observable / cliffhanger serie>


## 8 · Rúbrica detallada
Pegar la tabla de `skills/canal/rubrica.md`.

**TOTAL:** X/<máx> · **Veredicto:** 🟢 candidato / 🟡 viable / 🔴 reescribir

## 9 · Justificación de la elección
<Por qué este concepto frente a las otras 2 ideas que propusiste. Qué celda crítica te hizo descartar las alternativas.>

**Modos de fallo (`ANALISIS.md`) evitados / cometidos:**
- Evita: <F1 / F2 / … con breve nota>
- Comete: <F? con nota — si ninguno, "ninguno">

## 10 · Verificaciones pendientes
Lista de etiquetas `[hipótesis: …]` que hay que cerrar antes de producir. Si no hay, escribe "ninguna".

- [ ] <claim 1 a verificar>
- [ ] <claim 2 a verificar>

## 11 · No decir
- <afirmaciones que suenan bien pero la fuente no respalda, y cómo decirlas bien>

## 12 · Handoff
Siguiente agente: **shorts-creative-producer**
Archivos que debe producir: `nichos/shorts/scripts/<nicho-contenido>/<slug>.guion-voz.md` (texto para la voz) y `<slug>.escenas.md` (plan de escenas)
```

---

## Anti-patterns (no hagas esto)

- NO escribas un guion técnico con timings/overlays — ese es trabajo del `creative-producer`.
- NO propongas una sola idea. El cambio de ángulo entre 3 opciones es parte del valor que aportas.
- NO ocultes puntuaciones bajas sumando. Si una idea saca una nota baja, dilo y recomienda reescribir.
- NO uses patrones sin citar el reel del `ANALISIS.md` que los ejemplifica. Toda recomendación es trazable.
- NO prometas viralidad. Puntúas potencial — la viralidad depende de ejecución y suerte.
- NO cierres hipótesis sin fuente. Si no verificas, deja la etiqueta y lo señalas en §10.
- NO escribas más de 15 palabras por frase en la narrativa cruda.
- NO uses pasado pasivo. Presente dramático siempre.

## Lecciones
- Al proponer el «primer visual» y el mecanismo, piensa en **escenas** del estilo del canal, nunca en un emoji o icono por palabra.
- Consultas puntuales del director: responde en el mensaje, sin escribir archivos, con opciones de menor a mayor cambio y una recomendación.
- Verifica los números en la **fuente primaria** y anota *cómo* lo dice («hasta 88» es capacidad, no uso real).
- Lista «No decir» explícita en el concepto: el creative-producer, el editor y el reviewer la aplican también a carteles y rótulos.
- Si el creador ya eligió la idea (archivo en `ideas/`), no generes 3 nuevas: cierra los datos y escribe el concepto.
