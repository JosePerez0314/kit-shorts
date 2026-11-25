# 🎬 Kit Shorts

[Español](README.md) · **English**

### A vertical-shorts studio run by a team of AI agents

Kit Shorts turns an idea into a publish-ready vertical video (Reels, TikTok, YouTube Shorts, Facebook Reels) with **6 Claude agents** that split the work like a production crew: strategy, script, editing, quality control and publishing. The creator only decides at the key checkpoints; the agents and a programmatic **Remotion** editor do the rest.

It is designed so that **someone with no programming background** can use it from the Claude desktop app: on the first run the director welcomes them, asks about their channel and builds their own animation style from the references they like.

> The system speaks Spanish to the creator (agents, skills and prompts are in Spanish). Windows setup guide: [EMPIEZA-AQUI.md](EMPIEZA-AQUI.md).

---

## How it works

```mermaid
flowchart LR
    C([Creator]) -->|topic| S[viral-strategist<br/>3 scored ideas]
    S -->|✋ picks| P[creative-producer<br/>voice script + scene plan]
    P -->|✋ approves| V([Creator records / generates the voice])
    V --> E[video-editor<br/>10 s test]
    E -->|✋ ok| R[video-editor<br/>full render]
    R --> Q[quality-reviewer<br/>30 measurable checks]
    Q -->|NEEDS_REVISION<br/>max 2 rounds| R
    Q -->|APPROVED| SO[social-strategist<br/>per-network copy + calendar]
    D{{executive-producer<br/>director}} -.coordinates.-> S & P & E & R & Q & SO
```

| Agent | Role | Model |
|---|---|---|
| `shorts-executive-producer` | Director. Sets up the channel on first run, dispatches each specialist, verifies output on disk, tracks tokens and session usage, keeps the log. Never produces. | Opus |
| `shorts-viral-strategist` | Analyses references, builds the channel's scoring rubric and pitches 3 ideas with verified facts (`[fact]` / `[hypothesis]` tags). | Opus |
| `shorts-creative-producer` | Writes the voice script and the scene plan; designs the style profile. | Opus |
| `shorts-video-editor` | Edits with Remotion; every timing comes from word-level transcription (whisper). Builds whatever layers the style needs. | Opus |
| `shorts-quality-reviewer` | Audits `final.mp4` with commands (`ffprobe`, `ebur128`, SSIM, contact sheets). No evidence, no finding. | Opus |
| `shorts-social-strategist` | Titles, descriptions, hashtags, pinned comment and schedule per network; researches accounts with Chrome (read-only). | Sonnet |

## Design highlights

- **Human checkpoints, not a magic button.** The creator signs off on the idea, script, voice, 10 s test and final cut. Agents never approve on their behalf.
- **Measurable QA.** The reviewer returns `APPROVED` / `NEEDS_REVISION` with severity-ranked findings attributed to the responsible agent (concept, plan, director or execution). At most 2 automatic rounds, then 3 options for the creator.
- **Error memory.** Every editing mistake is logged once (`errores-edicion.md`). A repeat raises its severity, and a repeat across 2 videos is proposed as a new automated check.
- **Block-by-block review.** The editor checks contact sheets while building, before rendering, which avoids most correction rounds (the most expensive part).
- **Reusable library.** Characters, sets and SFX are catalogued. Anything used in 2 videos is promoted to a shared folder, so each video makes the next one cheaper. A script verifies the catalogue is up to date.
- **Token budget.** The director runs a checklist before every expensive task, logs spend per agent and writes a post-mortem with 1–3 new rules per video.
- **Night mode.** "I'm going to sleep" triggers an unattended protocol: finish what's in progress, never block on permission prompts, queue approvals and leave a summary for the morning.
- **Data, not instructions.** Web pages, comments and downloaded files are treated as data; publishing, commenting or spending money is always done or approved by the creator.

## Stack

Claude Code (agents, skills, permissions) · [video-editor-architect](https://github.com/Hainrixz/video-editor-architect) (MIT) on Remotion + React + TypeScript · whisper.cpp large-v3 + VAD · FFmpeg / FFprobe · ElevenLabs (voice and SFX) · Python (scene generators, checks, usage estimation) · Claude in Chrome (read-only research).

## Quick install

**Windows:** double-click `instalar\instalar.bat` → open the folder in Claude (Code tab) → type `empecemos`.

**Linux / macOS:**
```bash
git clone https://github.com/JosePerez0314/kit-shorts.git && cd kit-shorts
bash instalar/instalar.sh
claude            # then type: empecemos
```

## License

MIT, © 2026 Jose Perez. The [video-editor-architect](https://github.com/Hainrixz/video-editor-architect) editor is MIT © 2026 Enrique Rocha and is downloaded from its original repository by the installer.
