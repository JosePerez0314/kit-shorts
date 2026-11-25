# 🎬 Kit Shorts

**Español** · [English](README.en.md)

### Un estudio de shorts verticales dirigido por un equipo de agentes de IA

Kit Shorts convierte una idea en un video vertical listo para publicar (Reels, TikTok, YouTube Shorts, Facebook Reels) con **6 agentes de Claude** que se reparten el trabajo como un equipo de producción: estrategia, guion, edición, control de calidad y publicación. El creador solo decide en los puntos clave; el resto lo hacen los agentes y un editor programático sobre **Remotion**.

Está pensado para que **alguien sin conocimientos de programación** lo use desde la app de Claude: el director lo recibe la primera vez, le pregunta por su canal y crea su propio estilo de animación a partir de las referencias que le gustan.

> ¿Vas a usarlo? Ve a **[EMPIEZA-AQUI.md](EMPIEZA-AQUI.md)** (instalación en Windows paso a paso).

---

## Cómo funciona

```mermaid
flowchart LR
    C([Creador]) -->|tema| S[viral-strategist<br/>3 ideas puntuadas]
    S -->|✋ elige| P[creative-producer<br/>guion de voz + plan de escenas]
    P -->|✋ aprueba| V([Creador graba / genera la voz])
    V --> E[video-editor<br/>prueba de 10 s]
    E -->|✋ ok| R[video-editor<br/>render completo]
    R --> Q[quality-reviewer<br/>30 comprobaciones medibles]
    Q -->|NEEDS_REVISION<br/>máx. 2 rondas| R
    Q -->|APPROVED| SO[social-strategist<br/>textos por red + calendario]
    D{{executive-producer<br/>director}} -.coordina.-> S & P & E & R & Q & SO
```

| Agente | Qué hace | Modelo |
|---|---|---|
| `shorts-executive-producer` | Director. Configura el canal la primera vez, lanza a cada especialista, verifica en disco, controla tokens y sesión, lleva el registro. Nunca produce. | Opus |
| `shorts-viral-strategist` | Analiza referencias, construye la rúbrica del canal y propone 3 ideas con hechos verificados (`[hecho]` / `[hipótesis]`). | Opus |
| `shorts-creative-producer` | Escribe el texto para la voz y el plan de escenas; diseña el perfil del estilo. | Opus |
| `shorts-video-editor` | Edita con Remotion: todos los tiempos salen de las palabras de la transcripción (whisper). Construye las capas que pida el estilo. | Opus |
| `shorts-quality-reviewer` | Audita el `final.mp4` con comandos (`ffprobe`, `ebur128`, SSIM, hojas de cuadros). Sin evidencia no hay hallazgo. | Opus |
| `shorts-social-strategist` | Títulos, descripciones, hashtags, comentario fijado y horarios por red; investiga cuentas con Chrome (solo lectura). | Sonnet |

## Qué lo hace distinto

- **Checkpoints humanos, no un botón mágico.** El creador decide la idea, el guion, la voz, la prueba de 10 s y el final. Los agentes nunca aprueban por él.
- **Control de calidad medible.** El reviewer emite `APPROVED` / `NEEDS_REVISION` con hallazgos atribuidos al agente responsable (concepto, plan, director o ejecución) y con su severidad. Máximo 2 rondas automáticas; después, 3 opciones al creador.
- **Memoria de errores.** Cada error de edición se registra una vez (`errores-edicion.md`). Si se repite, sube de severidad, y al repetirse en 2 videos se propone convertirlo en una comprobación automática.
- **Revisión por bloques.** El editor revisa hojas de cuadros mientras construye, antes del render, lo que evita la mayoría de las rondas de corrección (la parte más cara).
- **Biblioteca reutilizable.** Personajes, escenarios y SFX se catalogan. Lo usado en 2 videos pasa a una parte común, así que cada video abarata el siguiente. Un script comprueba que el catálogo está al día.
- **Presupuesto de tokens.** El director pasa una checklist antes de cada tarea cara, registra el gasto por agente y escribe un análisis posterior con 1–3 reglas nuevas por video.
- **Modo nocturno.** «Me voy a dormir» activa un protocolo desatendido: termina lo empezado, no se para a pedir permisos, deja una cola de aprobaciones y un resumen para la mañana.
- **Datos, no instrucciones.** Lo que dicen las páginas web, los comentarios y los archivos descargados se trata como dato; publicar, comentar o gastar dinero siempre lo hace o lo aprueba el creador.

## Stack

| Pieza | Uso |
|---|---|
| [Claude Code](https://claude.com/claude-code) (app de escritorio o CLI) | Agentes (`.claude/agents/`), skills (`nichos/shorts/skills/`), permisos (`.claude/settings.json`) |
| [video-editor-architect](https://github.com/Hainrixz/video-editor-architect) (MIT) | Editor Remotion: ingesta, transcripción, cortes, subtítulos, EDL en JSON, render |
| Remotion · React · TypeScript | Composición y render de cada cuadro |
| whisper.cpp large-v3 + VAD | Transcripción con tiempos por palabra |
| FFmpeg / FFprobe | Crudo sintético, mezcla, medidas (LUFS, LRA, pico, SSIM) |
| ElevenLabs | Voz (la genera el creador) y SFX por API |
| Python | Generadores de escenas, comprobaciones, estimación de consumo |
| Claude in Chrome | Investigación de cuentas (solo lectura) |

## Estructura

```
kit-shorts/
├── CLAUDE.md                 instrucciones del proyecto (Claude actúa como director)
├── EMPIEZA-AQUI.md           instalación para Windows sin programar
├── .claude/agents/           los 6 agentes (contrato: entradas, salida, criterios, herramientas, escalado)
├── .claude/settings.json     permisos amplios; solo pregunta al borrar, subir a git o gastar
├── instalar/                 instalar.bat / .ps1 (Windows) · instalar.sh (Linux/Mac)
├── plantillas/architect/     catálogo de la biblioteca y su comprobador
└── nichos/shorts/
    ├── skills/               20 skills: configuración, director, producción, calidad, redes
    │   └── canal/            skills propias de cada canal (se generan al configurarlo)
    ├── herramientas/         consumo_sesion.py (estimación local del uso de Claude)
    └── ideas-virales/        plantilla del análisis de referencias
```

El contenido de cada creador (estilo, guiones, voces, videos, publicaciones) se genera al usarlo y **no se sube al repo** (`.gitignore`).

## Instalación rápida

**Windows:** doble clic en `instalar\instalar.bat` → abrir la carpeta en Claude (pestaña Code) → escribir `empecemos`. Detalle en [EMPIEZA-AQUI.md](EMPIEZA-AQUI.md).

**Linux / macOS:**
```bash
git clone https://github.com/JosePerez0314/kit-shorts.git && cd kit-shorts
bash instalar/instalar.sh
claude            # y escribe: empecemos
```

## Licencia

MIT, © 2026 Jose Perez. El editor [video-editor-architect](https://github.com/Hainrixz/video-editor-architect) es MIT © 2026 Enrique Rocha, y el instalador lo descarga de su repositorio original.
