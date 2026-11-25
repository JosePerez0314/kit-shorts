---
name: reutilizacion-materiales
description: Reutilizar escenarios, personajes, atrezo, SFX y scripts de videos anteriores en vez de empezar de cero. Al cerrar cada video se cataloga lo nuevo y lo más usado pasa a la parte común; al empezar un video se consulta solo el catálogo, no todos los proyectos.
---

# Skill: reutilización de materiales (la biblioteca)

Cada video deja piezas (personajes, escenarios, objetos, sonidos, scripts) que el siguiente puede usar. Cuanto más crece la biblioteca, más baratos y rápidos salen los videos.

**Índice único:** `tools/architect/biblioteca/reutilizables/CATALOGO.md`. Es lo **único** que se lee al empezar; no se recorren los `exports/` ni los archivos de otros videos salvo que el catálogo apunte a una pieza concreta.

## 1 · Al empezar un video (editor, antes de la prueba de 10 s)
1. Lee `CATALOGO.md` y el `escenas.md` del video.
2. El `escenas.md` trae cada pieza marcada `[catálogo]` / `[nueva]` (lo hace el creative-producer): parte de esas marcas. Corrige una marca solo si la pieza del catálogo no sirve (dilo en el informe).
3. Construye **solo** lo nuevo. Importa lo común desde su sitio; no lo copies dentro del archivo del video.
4. **SFX, antes de todo:** repasa el «Inventario de SFX» del catálogo y reutiliza todo lo que sirva tal cual, recortado o retocado (tono, velocidad, filtro). Genera con ElevenLabs solo lo que no tenga equivalente, y anota en `render-log.md` cada SFX nuevo con el motivo y la cifra «SFX: N reutilizados, M nuevos».
5. En el informe de la prueba, di cuántas piezas se reutilizaron y cuántas fueron nuevas.

## 2 · Al cerrar un video (editor, en el mismo encargo del render final)
1. Añade al catálogo cada pieza nueva: nombre, archivo, estilo, qué es, video y usos = 1.
2. Suma 1 a «Usos» de cada pieza reutilizada y añade el video.
3. **Promoción (usos ≥ 2):** si una pieza se ha usado en 2 o más videos y todavía vive en un archivo de un video, **cópiala** a la parte común:
   - componentes → `tools/architect/src/reel/escenas/comun/<Pieza>.tsx` (con props para lo que cambia: colores, textos, atrezo);
   - SFX → `tools/architect/biblioteca/sfx/comun/` (con su fila en `LICENCIAS.md`);
   - scripts → `tools/architect/biblioteca/reutilizables/plantillas/`.
   El original se queda donde está para no romper renders antiguos; los videos nuevos importan desde `comun/`. Pasa `npx vitest run` tras mover código.
4. Actualiza la fecha del catálogo y apunta en `render-log.md`: «catálogo: N nuevas, M reutilizadas, K promovidas».
5. Ejecuta `<python> tools/architect/biblioteca/reutilizables/comprobar_catalogo.py`: debe decir «CATALOGO al día». Detecta piezas y SFX sin catalogar y promociones pendientes. Si lista algo, complétalo antes de la señal.

## 3 · Reglas
- Nada de pieza nueva si una del catálogo sirve con un cambio de props.
- Una pieza promovida debe verse igual en el video original (comprueba un cuadro).
- Los SFX generados se registran en el catálogo con su origen (ElevenLabs, propio, CC0…).
- El director revisa las cifras de reutilización en el análisis posterior: menos piezas nuevas = menos tokens de editor.
- **Primero que el video quede bien:** (1) pieza reutilizable si el video queda igual de bien; (2) si hacerla genérica empeora el video o no da tiempo, hazla a medida, anótala en `render-log.md` como «a generalizar» y generalízala al cerrar el video, sin cambiar cómo se ve.
- **Atrezo genérico, no del video:** mesas, sillas, puertas, estantes y demás objetos comunes van como piezas sueltas con props, no dentro del archivo del video. En el archivo del video solo queda lo exclusivo de esa historia.
- **Poses y gestos nuevos de un personaje** se añaden a su componente base, nunca a un archivo del video.
