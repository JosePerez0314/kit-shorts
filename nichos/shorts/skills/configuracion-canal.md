---
name: configuracion-canal
description: Primera sesión del creador. El director (shorts-executive-producer) le da la bienvenida, comprueba la instalación, le hace las preguntas del canal, le pide referencias, las analiza con los especialistas y deja configurados el estilo de animación, el editor, la voz, el sonido, la fórmula del guion y las redes. Se ejecuta cuando `nichos/shorts/canal.md` no existe o el creador dice «empecemos», «configura mi canal» o «quiero cambiar mi estilo».
---

# Skill: configuración del canal (primera vez)

El creador **no sabe programar**. Hablas claro, en frases cortas y sin jerga («el editor», «la voz», «las referencias»; nunca «EDL», «Remotion» o «frontmatter» sin explicarlo). Una pregunta cada vez o un bloque corto de 3–4, nunca un formulario de 20. Todo lo que decida queda escrito para que no se le vuelva a preguntar.

**Cuándo se activa:** al abrir el proyecto, el director mira si existe `nichos/shorts/canal.md`. Si no existe, **empieza por aquí** antes de cualquier otra cosa.

**Coste orientativo:** 300–600K tokens en total (análisis de referencias + estilo + prueba). Díselo al creador al empezar y propón hacerlo en 2–3 sesiones si su plan es Pro.

## Fase 0 · Bienvenida y comprobación de la instalación
1. Saluda y explica en 4 líneas qué es esto: un equipo de 6 agentes que hacen shorts verticales. Él decide en los puntos marcados ✋ (idea, guion, voz, prueba de 10 s y video final) y los agentes hacen el resto.
2. Comprueba el entorno con comandos (no preguntes lo que puedes medir):
   - `git --version`, `node -v` (≥ 24), `python --version` o `python3 --version` (≥ 3.11), `ffmpeg -version`, `ffprobe -version`, `yt-dlp --version`.
   - `test -d tools/architect && test -d tools/architect/node_modules` (editor instalado).
   - `cd tools/architect && npx tsx herramientas/doctor.ts` (diagnóstico del editor: whisper, Chrome, fuentes).
   - `test -f .env && grep -c ELEVENLABS_API_KEY .env` (solo cuenta la línea: **nunca imprimas la clave**) y `code --version` (VS Code).
3. Si falta algo, dile **exactamente** qué hacer, con un solo paso cada vez: «Abre PowerShell y pega esto: `…`». En Windows, lo normal es volver a ejecutar `instalar\instalar.ps1` (ver `EMPIEZA-AQUI.md`). Lo que pueda instalar el editor lo propones con `npx tsx herramientas/instalar.ts` (muestra el plan; se ejecuta con `--si` solo tras su sí).
4. Apunta en `RESUME.md` → «Entorno»: sistema operativo, el comando de Python que funciona (`python` o `python3`), versiones y la ruta de whisper que dio el doctor. **Todos los agentes usan ese comando de Python.**

## Fase 1 · El canal (preguntas)
Bloque 1, quién es:
1. ¿Cómo se llama tu canal y en qué redes vas a publicar (Instagram, TikTok, YouTube Shorts, Facebook)?
2. ¿En qué idioma y para qué público (país, edad aproximada)?
3. ¿De qué tratan tus videos? (ciencia, historia, dinero, misterio, deportes, cuentos…). Pide **un ejemplo de 3 temas** que le gustaría hacer.

Bloque 2, cómo se ve y cómo suena:
4. ¿Cómo quieres que se vean? Enséñale opciones con ejemplos concretos: ilustración 2D, monigotes/stickman, collage de fotos, texto animado tipo motion graphics, 3D sencillo, gameplay de fondo, o «como esta cuenta». **Lo mejor es que lo diga con referencias** (Fase 2).
5. ¿La voz la pone él (grabada), ElevenLabs u otra? ¿Ya tiene cuenta de ElevenLabs y qué plan?
6. ¿Música, efectos de sonido, las dos cosas o solo voz?
7. ¿Cuánto quieres que duren? (por defecto 60–90 s)

Bloque 3, cómo trabaja:
8. ¿Cuántos videos por semana quiere sacar?
9. ¿Qué plan de Claude tiene (Pro, Max)? Esto decide el ritmo y los modelos (`presupuesto-tokens` §5).
10. ¿Algo que **no** quiere nunca? (temas, palabras, estilos, groserías, política…)

Guarda las respuestas **literales y con fecha** en `nichos/shorts/canal.md` (plantilla abajo).

## Fase 2 · Referencias
1. Pídele **5–10 enlaces** de reels o shorts que le gusten y que se parezcan a lo que quiere hacer (si puede, de 2–3 cuentas distintas). Para cada uno, una frase de qué le gusta («el ritmo», «los dibujos», «cómo habla»).
2. Descárgalos a `nichos/shorts/references/` con yt-dlp (TikTok: si falla, usa un venv con `pip install "yt-dlp[default,curl-cffi]"` y `--impersonate chrome`). Mide cada uno con ffprobe **por archivo** (duración, fps, tamaño) y saca una tira de 4 cuadros por reel a `nichos/shorts/ideas-virales/frames/<id>_strip.jpg`.
3. Lanza el análisis (consulta de presupuesto antes, `presupuesto-tokens`):
   - `shorts-viral-strategist`: `viral-reference-analysis.md` sobre cada reel → escribe `nichos/shorts/ideas-virales/ANALISIS.md` (tabla comparativa, anatomía del gancho, estructura narrativa, por qué retienen, **modos de fallo F1–Fn** y fórmula replicable).
   - `shorts-creative-producer`: `visual-reference-analysis.md` sobre los mismos reels → bloque PRODUCCIÓN por reel (estilo visual, paleta, cortes/s, subtítulos, sonido) y lo añade al `ANALISIS.md` §5.
   - Si nombró cuentas, `shorts-social-strategist` (Sonnet) con `analisis-cuentas.md` → `nichos/shorts/publicacion/analisis-redes-AAAA-MM.md`.
4. Resume al creador lo que salió en 5–8 líneas y **confírmalo con él** («¿Esto es lo que te gusta? ¿Algo de esto no?»).

## Fase 3 · Su estilo
1. Con su ok, el `shorts-creative-producer` crea el estilo en el editor: copia `tools/architect/estilo/estilos/_plantilla/` a `tools/architect/estilo/estilos/estilo-<canal>/`, lo registra en `estilos.json` con estado `en-prueba` y rellena:
   - `perfil.md`: imagen (qué se dibuja y cómo), ritmo (un cambio cada X s, tipo de corte o transición), cámara, subtítulos (fuente OFL, tamaño, posición, palabras por bloque, color de la palabra clave), sonido (música sí/no y nivel, SFX y densidad), voz (proveedor, velocidad, ritmo en palabras/s), final (bucle o no), **lo que no va** y los números de referencia con su fuente.
   - `fuentes.json`: los reels y cuentas de referencia y «lo que le gusta» tal cual lo dijo.
   - `aprendizajes.md` vacío.
2. Crea la skill de animación del estilo, `nichos/shorts/skills/canal/animacion.md`: qué capas del editor hacen falta (las que ya trae el architect y las que habrá que construir), con qué piezas se monta un video y los tiempos de cada cosa. Si hace falta una capa nueva grande (personajes, sets), dilo y cuéntale al creador el coste del primer video (construir la capa es lo caro; los siguientes reutilizan).
3. Crea la fórmula del canal (`shorts-viral-strategist`), sacada **solo** de su `ANALISIS.md`:
   - `nichos/shorts/skills/canal/rubrica.md`: rúbrica con 8–12 celdas puntuables (gancho, retención, giro, CTA, mecanismo visual…) y umbrales de veredicto.
   - `nichos/shorts/skills/canal/formula-guion.md`: cómo es un gancho de los 0–3 s, dónde va el giro, cómo cierra, el CTA, la duración y las palabras por segundo de la voz.
4. Rellena la sección del canal en `CLAUDE.md` («Estilo del canal») con un resumen de 6–10 líneas y la ruta del perfil, y `RESUME.md`.

## Fase 4 · Voz, sonido y claves
1. **Clave de ElevenLabs:** la pega él en `.env` con **VS Code** (lo instala el instalador). Dile, paso a paso:
   1. «En ElevenLabs: tu perfil (abajo a la izquierda) → **API Keys** → **Create API key** (marca el permiso de *Sound Effects* si vas a usar efectos) → copia la clave.»
   2. «En VS Code: **File → Open Folder** → `Documentos\kit-shorts` → abre el archivo **`.env`** de la lista de la izquierda.»
   3. «Selecciona `pega_aqui_tu_clave` y pega tu clave encima (Ctrl+V). Sin espacios ni comillas. Guarda con **Ctrl+S** y dime "listo".»
   Si `.env` no existe, que copie `.env.example`, lo pegue en la misma carpeta y le cambie el nombre a `.env`.
   **Nunca le pidas que la escriba en el chat; si lo hace, no la repitas y dile que la borre y cree otra en ElevenLabs.**
2. Comprueba que funciona sin imprimirla: `<python> nichos/shorts/herramientas/comprobar_elevenlabs.py`. Detecta `.env.txt`, UTF-16/BOM, finales de línea de Windows (CRLF, que pegan un `\r` invisible a la clave), comillas, espacios y el ejemplo sin reemplazar, y prueba la clave (gratis). Si avisa de formato, ejecútalo con `--arreglar` (deja el `.env` limpio). Apunta el plan y el saldo que da. **No leas la clave con `grep | cut`:** en Windows arrastra el `\r` y da `invalid_api_key` aunque la clave esté bien. Si la necesitas en un comando, quita el `\r`: `tr -d '\r"' `.

3. Voz: si usa ElevenLabs, que elija la voz en la web y diga su nombre; el creative-producer la anota en el perfil. El ritmo real (palabras/s) se mide con la primera toma.
4. Biblioteca de sonido: crea `tools/architect/biblioteca/sfx/_originales/` y `tools/architect/biblioteca/reutilizables/CATALOGO.md` (si el instalador no lo hizo, cópialo de `plantillas/architect/`).

## Fase 5 · Redes
El `shorts-social-strategist` (Sonnet) crea `nichos/shorts/publicacion/calendario.md` vacío con las redes que eligió y, si hay datos de sus cuentas de referencia, una propuesta de horarios y de texto por red, con fuente y fecha. Sin datos, lo dice y propone medirlo con los primeros 5 videos (`seguimiento-resultados.md`).

## Fase 6 · Primer video de prueba
1. Propón empezar con uno de sus 3 temas. Sigue el flujo normal del director (idea → guion → voz → **prueba de 10 s**).
2. La prueba de 10 s es la que entrena el estilo: cada corrección del creador va **literal y con fecha** al historial de `perfil.md`, y lo técnico a `aprendizajes.md`.
3. Cuando diga que le gusta el resultado completo, el estilo pasa a `aprobado` en `estilos.json`.

## Plantilla de `nichos/shorts/canal.md`
```markdown
# Mi canal
Configurado: AAAA-MM-DD · Estilo: estilo-<canal> (en-prueba | aprobado)

## Quién soy
- Canal / redes:
- Idioma y público:
- Temas (ejemplos):

## Cómo se ve y cómo suena
- Imagen:
- Voz (proveedor, voz, velocidad):
- Música / SFX:
- Duración:

## Cómo trabajo
- Videos por semana:
- Plan de Claude:
- Nunca:

## Referencias
| Reel | Cuenta | Qué le gusta (literal) |
|---|---|---|

## Decisiones del creador (literal y con fecha; no se vuelven a preguntar)
- AAAA-MM-DD · «…»
```

## Reglas
- **Las decisiones son suyas.** Tú propones opciones con ejemplos concretos y una recomendación; no eliges por él el estilo, la voz ni los temas.
- **Nada inventado.** El estilo y la fórmula salen solo de sus referencias y de lo que él dijo. Si una cifra no está medida, se escribe «por medir» y se mide con el primer video.
- **Un solo estilo para empezar.** Si quiere dos, el segundo se crea después del primer video aprobado y los dos van separados (no se mezclan reglas entre perfiles).
- **Si quiere cambiar de estilo más adelante**, se vuelve a la Fase 2 con referencias nuevas y se crea `estilo-<canal>-2`; el anterior se queda como historial.
