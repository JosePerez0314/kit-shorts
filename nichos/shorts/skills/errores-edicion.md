---
name: errores-edicion
description: Memoria de errores de edición del canal. Lista única de los errores que ya se cometieron, con cómo evitarlos (editor) y cómo detectarlos (QA). El editor la lee al empezar cada video y la recorre antes de entregar; el reviewer la usa como lista de comprobación. Empieza con unos pocos errores generales y crece con cada video.
---

# Skill: errores de edición conocidos (que no se repitan)

**Cómo se usa**
- **Editor, al empezar** cualquier video o ronda: lee esta lista entera (una vez) y aplica la columna «Evitar» mientras construye. En las paradas por bloque basta la lista corta de `revision-por-bloques.md` §3.
- **Editor, al entregar** (`render-log.md`, sección «Errores propios»): todo lo que encontró y arregló él mismo, con su `#N` o `NUEVO`. Los nuevos los añade aquí. Marca «errores-edicion: N/N revisados».
- **QA, en cada revisión** (`review.md`, sección «Errores del video»): **todos** los hallazgos, también cosméticos y los que vio el creador, cada uno `#N repetido` o `NUEVO`.
  - **Nuevo:** fila nueva aquí (número siguiente) y en `aprendizajes.md` del estilo.
  - **Repetido:** sube un nivel la severidad, añade el slug a «Repetido en» y **hace más concreta la columna «Evitar»**: qué falló de la regla anterior y qué comprobación (mejor automática) lo habría cazado.
- **Director, al entregar:** comprueba las dos secciones, añade la fila del video al «Registro por video» y, si un `#N` se repite en 2 videos, propone convertirlo en comprobación automática del generador.

## A · Generales (valen para cualquier estilo)
| # | Error | Evitar (editor) | Detectar (QA) | Sev. | Repetido en |
|---|---|---|---|---|---|
| 1 | Falta o sobra una palabra de la voz (ElevenLabs se come palabras cortas) | Comparar transcripción con guion palabra por palabra; empalmar la frase en `voz-v2.mp3` | Comparar palabras en orden | CRITICAL | |
| 2 | Escenas desfasadas de la voz por planear con un ritmo estimado | Todos los tiempos salen de la transcripción, nunca de una estimación | 6–8 pares palabra → escena | MAJOR | |
| 3 | Subtítulo encima de un cartel, cara o pantalla | Mirar la franja en el primer y el último cuadro de cada plano y de cada movimiento | Cuadros a resolución completa | MAJOR | |
| 4 | Cartel cortado por el borde o tapado por un personaje al final de un movimiento de cámara | Medir el cuadro final de cada movimiento; zona segura x 135–945 | Cuadro final de cada movimiento | MINOR | |
| 5 | Bloque de subtítulo de una sola palabra de enlace o que termina en una | Pegar la palabra de enlace al bloque siguiente | Leer los bloques | MINOR | |
| 6 | Rótulo que contradice la lista «No decir» («88» en vez de «hasta 88») | Repasar cada rótulo contra la lista antes de renderizar | Igual que la voz | MINOR / CRITICAL si es falso | |
| 7 | Objeto que aparece en pantalla sin su SFX (si el estilo los lleva) | Columna de SFX del plan; cada objeto que actúa suena | Recorrer los objetos y oír | MAJOR | |
| 8 | SFX demasiado altos tras el render (el render los sube 2–4 dB) | Diseñar con margen y medir sobre el mp4 | Medir sobre el mp4 | MAJOR | |
| 9 | Final que corta en seco | Cola tras la última palabra según el perfil | Último segundo | MAJOR | |
| 10 | Agente parado horas esperando un permiso (`rm` dentro de un comando) | Nunca `rm`: `mv` a `_papelera/`, `: > archivo` para vaciar | — | proceso | |

## B · Del estilo del canal
| # | Error | Evitar (editor) | Detectar (QA) | Sev. | Repetido en |
|---|---|---|---|---|---|
| (vacío: se llena con los videos del canal; el primero será #11) | | | | | |

## Registro por video
| Video | Fecha | Errores nuevos | Repetidos | Notas |
|---|---|---|---|---|
