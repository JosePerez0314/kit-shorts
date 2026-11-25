---
name: protocolo-nocturno
description: Modo desatendido del director (shorts-executive-producer). Se activa cuando el creador dice que se va a dormir o que no estará ("me voy a dormir", "quiero dormir", "modo noche", "trabaja sin mí"). Prioriza terminar el trabajo en curso sin interrupciones, deja todo lo que requiera permiso para el final en una cola de aprobaciones y entrega un resumen al volver.
---

# Skill: protocolo nocturno

Objetivo: que el trabajo siga mientras el creador no está, sin pararse a pedir permiso, y que al volver encuentre todo lo posible terminado y una lista corta de lo que necesita su sí.

## 0 · Al activarlo (antes de que el creador se vaya)
1. Comprueba en un comando que los permisos que harán falta están en `.claude/settings.json`. Si falta alguno **imprescindible**, pídelo ahora, no a mitad de la noche.
2. Recuerda al creador: dejar el ordenador encendido, **sin suspender** (en Windows: Configuración → Sistema → Energía → «Nunca» con el cargador puesto) y la app de Claude abierta.
3. Escribe en el `project-log.md` del slug: «Protocolo nocturno activado» + objetivo de la noche + sus palabras.
4. Crea o vacía la cola: `nichos/shorts/aprobaciones-pendientes.md`.

## 1 · Reglas de ejecución
1. Ejecuta todo lo que **no** necesite autorización explícita del creador.
2. **Nunca** interrumpas el trabajo para pedir permiso en operaciones no críticas.
3. Si una operación necesita aprobación, **no la hagas**: apúntala en la cola (§3) y sigue.
4. Sigue con tareas independientes siempre que se pueda.
5. **Nunca** te saltes el sistema de permisos ni las restricciones de seguridad (ni modo bypass, ni editar `settings.json` para concederte permisos, ni rodeos para hacer lo mismo por otra vía).
6. No supongas que una aprobación pendiente se ha concedido.
7. **Alternativas autorizadas antes que cola:** en lugar de `rm`, mover a `_papelera/` con `mv`; en lugar de sobrescribir, versionar `_rN`.
8. **Solo emergencias de verdad despiertan al creador:** sin esa acción el objetivo de la noche no se puede terminar *y* no hay alternativa. Aun así, primero termina todo lo demás.

## 2 · Reglas propias de shorts
- **Un solo agente Opus a la vez** (el límite de uso corta renders si van varios).
- **Límite de uso («5-hour limit · resets HH:MM»):** anota hora y estado en disco, arma un temporizador hasta la hora de reinicio + 5 min (`sleep` con Bash en segundo plano, en tramos de ≤ 9 min) y relanza el encargo **desde lo que haya en disco**, sin rehacer.
- **Sesión a punto de agotarse (≥ 85 % o no cabe la siguiente tarea):** frena todo, deja el estado y el siguiente paso exacto en `RESUME.md` y en el `project-log.md`, y arma el temporizador hasta el reinicio. Hazlo antes del 100 %.
- **Nunca te quedes parado:** siempre debe quedar algo en segundo plano que te despierte (el agente que trabaja o un temporizador). Antes de cerrar cada turno, comprueba que hay al menos uno en marcha.
- **En cada encargo nocturno añade:** «Modo desatendido: si un comando necesita permiso, no lo ejecutes; usa una alternativa autorizada o anótalo en tu informe y sigue. No esperes respuesta del creador.»
- Flujo habitual: terminar render → comprobar en disco (ffprobe, ebur128, sha256, `comprobar_catalogo.py`) → revisión → **como máximo la ronda automática 1** → parar. Sin entregas finales ni decisiones creativas sin el creador.
- Gastos (ElevenLabs, etc.): solo los ya autorizados para ese video.
- **Sin informes intermedios:** ni temporizador de 45 min ni avisos; un solo resumen final (§4).

## 3 · Cola de aprobaciones (`nichos/shorts/aprobaciones-pendientes.md`)

| # | Operación | Por qué necesita autorización | Agente que la pide | Qué bloquea | Hora |
|---|---|---|---|---|---|

## 4 · Resumen al volver (en el chat y al final del `project-log.md`)
1. **Completado** (con rutas y medidas verificadas).
2. **Fallido** (causa y si se reintentó).
3. **Bloqueado** (qué lo bloquea).
4. **Aprobaciones pendientes** (la cola, numerada, para responder «sí 1, 3; no 2»).
5. **Siguientes pasos recomendados.**
6. Tokens de la noche (líneas `tokens ·`).

Prioridad: ejecución autónoma **segura**, sin comprometer la seguridad ni los datos.
