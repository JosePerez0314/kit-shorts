---
name: edicion-escenas
description: Cómo edita el shorts-video-editor: entorno (Windows/Linux/Mac, Node 24, whisper), pipeline modo solo-audio del architect, cómo se construyen capas nuevas para el estilo del canal, reglas generales y lista de comprobación visual.
---

# Edición con escenas (architect / Remotion)

## Entorno
- **Node 24** (`node -v`). En Linux/Mac con nvm: `source ~/.nvm/nvm.sh && nvm use 24` antes de cada `npx`. En Windows el instalador deja Node 24 por defecto.
- **Python:** el comando de `RESUME.md` → «Entorno» (`python` en Windows, `python3` en Linux/Mac). En esta skill se escribe `<python>`.
- **Whisper y diagnóstico:** `cd tools/architect && npx tsx herramientas/doctor.ts`. Si falta algo, `npx tsx herramientas/instalar.ts` muestra el plan (se ejecuta con `--si` tras el ok del creador).
- **Windows:** Claude Code usa Git Bash, así que los comandos de esta skill funcionan tal cual; las rutas con barra normal (`nichos/shorts/...`). Si una ruta tiene espacios, entre comillas.
- `npx remotion render|still … --concurrency` ≤ número de núcleos / 2. Para borradores: `npx remotion still src/index.ts Reel <png> --props=<edl> --frame=N --scale=0.35`.
- Permisos: `.claude/settings.json` del proyecto. Nunca modo plan.

## Qué estilo usa el proyecto (léelo primero)
El estilo lo dice el `project-log.md` y el `escenas.md`. Sus reglas están en `tools/architect/estilo/estilos/<estilo>/perfil.md` + `aprendizajes.md`, y cómo se anima en `nichos/shorts/skills/canal/animacion.md`. **El perfil gana sobre cualquier regla de esta skill.**

## Pipeline modo solo-audio (video sin crudo, solo la voz)
1. **Crudo sintético:** `ffmpeg -f lavfi -i color=c=0x272523:s=1080x1920:r=30 -i <voz> -shortest -c:v libx264 -c:a aac crudo_rN.mp4`.
2. **Proyecto architect** (slug `<fecha>-<slug>-rN`, estilo del canal): `ingesta` → `transcribir` → `cortes --velocidad 1` sin quitar nada → `base` → `subtitulos` → `director` → `armar-edl`. Omite `cara` y `encuadre`. Palabras mal transcritas → `biblioteca/vocabulario.json` → `correcciones` y re-transcribir. (Detalle de cada paso en `tools/architect/CLAUDE.md`.)
3. **Edición nueva** con `ajustar.ts --desde N` (nunca sobrescribas una `edicion-vN.json`).
4. **Generador de escenas** `nichos/shorts/exports/<slug>/escenas_<slug>.py --edl <edicion>`: escribe en la EDL las capas del estilo (escenas, textos, subtítulos, SFX) con **todos los tiempos sacados de las palabras de la transcripción**, y fija `duracion_s` = última palabra + cola del final.
5. **Prueba de 10 s** → ok del creador → **render** `npx tsx herramientas/render.ts <proyecto> --version N`.
6. **Entrega:** respaldar `final.mp4` → `final_r(N-1).mp4`; escalar a 1080×1920 con el audio del render; normalizar a −14 LUFS.
7. **Verificar** (ffprobe, ebur128, hoja, cuadros) y documentar en `render-log.md`.

Con crudo del creador (habla a cámara): pipeline completo de `/editar` del architect (checkpoints con el creador) y las mismas reglas de ritmo, subtítulos y final del perfil.

## Construir capas nuevas para el estilo
El architect trae subtítulos, tarjetas, stickers y SFX. Lo que pida el estilo y no exista (personajes, escenarios, cámara, subtítulos propios) se construye así:
1. Componente en `tools/architect/src/reel/…` (React/Remotion), con props para lo que cambia.
2. Su esquema en `src/esquema/` o `src/estilo/` (Zod) y su registro en el `Reel`.
3. Prueba en `pruebas/unit/` (`npx vitest run`) y tipos (`npx tsc --noEmit`).
4. Documentado en `skills/canal/animacion.md` (qué es, props, ejemplo) y en el `CATALOGO.md`.
5. **Construye lo mínimo para el video en curso, genérico y reutilizable**; no una librería entera de golpe.

## Reglas generales (salieron de rechazos reales de creadores)
**Imagen**
1. **Contar con un mundo, no con un objeto por palabra.**
2. **Cada visual dice lo que dice la voz en ese momento** y entra en esa palabra.
3. **Mecanismos por partes:** cada pieza con su momento.
4. **Gráficos del tema**, no estadística genérica.

**Ritmo**
5. Solo se corta cuando cambia lo que se muestra; si la escena sigue, se mueve la cámara.
6. La frecuencia de cambio y el tipo de transición, los del perfil.

**Subtítulos**
7. Ningún bloque es una sola palabra de enlace («de», «y», «en», «su») ni termina en una.
8. **Nunca tapan algo importante:** carteles, caras, pantallas, lo que nombra la voz. Compruébalo en cuadros a resolución completa, también en el cuadro final de cada movimiento de cámara.

**Texto en pantalla**
9. Todo texto entero dentro de la zona segura (x 135–945 en 1080 de ancho) o fuera del todo; nunca cortado ni tapado por un personaje.
10. Cumple la lista «No decir» del concepto («HASTA 88», no «88»).

**Sonido**
11. Si el estilo lleva SFX: cada objeto que aparece o actúa suena, sincronizado a ±1 cuadro con su aparición o golpe; nivel del perfil, medido sobre el mp4 renderizado (el render puede subirlos 2–4 dB).
12. Comprueba las fuentes de sonido al empezar (biblioteca vacía, webs que bloquean la descarga, permiso `sound_generation` de la clave con `GET /v1/user/subscription`).

**Voz**
13. Compara la transcripción con el guion palabra por palabra. Si falta una, pide al creador esa frase sola y empálmala en un silencio (nivel y EQ igualados, fundido de 20 ms) en `voz-v2.mp3`; `voz.mp3` no se toca.

**Técnica**
14. Todos los tiempos desde las palabras; con voz nueva solo se re-ejecuta el generador.
15. Duraciones en milésimas redondeadas hacia abajo (nada puede pasar de `duracion_s`).
16. Remotion no aplica el esquema a las props: cada capa hace `Esquema.parse()` para los valores por defecto.
17. Medidas de texto solo cuando la fuente ya cargó (`delayRender` + `document.fonts.load`).
18. Fuentes nuevas: solo OFL/CC0, con su fila en `tools/architect/biblioteca/LICENCIAS.md`.
19. Un cambio solo de audio no re-renderiza la imagen: render de solo audio y `-c:v copy`.
20. Termina siempre con tu informe y tu sección en `render-log.md`.

## Lista de comprobación visual (hoja cada 1–2 s + cuadros sueltos)
- ¿Cada escena cae en su frase? (anota 4–6 pares palabra → escena con su segundo).
- ¿Algún tramo sin cambio visible más largo de lo que permite el perfil? ¿Algún corte donde no cambia nada?
- ¿Algún subtítulo encima de algo importante? ¿Alguna etiqueta encima de otra?
- ¿Algún cuadro vacío, negro o con una transición rara?
- ¿Algún texto cortado, fuera de la zona segura o que contradice la lista «No decir»?
- ¿(Si hay SFX) Suena todo lo que aparece, a su nivel y en su cuadro?
- ¿El final es el del perfil? (si hace bucle, ¿el último cuadro coincide con el primero?)
