---
name: revision-calidad
description: Las comprobaciones medibles del shorts-quality-reviewer (cada una sale de un error real de edición) y cómo atribuir cada hallazgo. Las de estilo se miden contra el perfil del canal.
---

# Revisión de calidad de un short

Recorre además `nichos/shorts/skills/errores-edicion.md` (errores ya cometidos en este canal, con su severidad). Un error de esa lista que se repite sube un nivel y se marca «repetido: #N».

Severidad sugerida entre corchetes. Usa la EDL para saber en qué segundo se dice cada palabra. **Donde pone «según el perfil», la regla exacta la da el `perfil.md` del estilo del proyecto.**

**A · Specs** — `ffprobe` y `ebur128` literales.
1. 1080×1920, 30 fps, h264 + aac, duración dentro del rango de `CLAUDE.md` (o del perfil). [CRITICAL si falla]
2. I = −14 ± 0.5 LUFS, LRA ≤ 2.5 LU (o el del perfil), Peak ≤ −0.7 dBFS. [MAJOR]

**B · Audio y texto**
3. La voz es la del creador (`assets/audios/<slug>/voz*.mp3`) sin regenerar ni acelerar: compara palabras con `guion-voz.md` en orden. Falta o sobra una palabra. [CRITICAL]
4. Ningún dato en pantalla sin fuente; ninguna `[hipótesis:]` sin cerrar del concepto. [CRITICAL]

**C · Sincronía**
5. Cada escena entra en la palabra que la nombra: 6–8 pares palabra → escena (cuadro a ese segundo y 0.5 s después). Desfase > 0.5 s. [MAJOR]
6. Subtítulos sincronizados: p95 del desfase ≤ 0.1 s. [MAJOR]

**D · Qué se ve**
7. Sin pantalla vacía ni cuadro negro (hoja cada 1 s; busca cuadros casi uniformes). [MAJOR]
8. Sin lo prohibido por el perfil (por defecto: un emoji o icono por palabra, texto plano como visual principal, iconos de relleno). [MAJOR]
9. Los gráficos son del tema, no estadística genérica. [MINOR]
10. Los mecanismos se muestran por partes, cada una en su momento. [MINOR]
10b. Cada figura junto a un mueble o vehículo se lee delante, detrás o al lado (nunca «metida dentro»); todo marco con forma recorta su contenido. Recórtalos al 100 %. [MAJOR / MINOR]
10c. Todo texto de atrezo, también el tumbado en mesas o suelos, se lee entero; el que sostiene un personaje, hasta el último cuadro. [MAJOR si es repetido]

**E · Ritmo y transiciones (según el perfil)**
11. Ningún tramo sin cambio visible más largo de lo que permite el perfil (mide comparando cuadros cada 0.5 s; `select='gt(scene,…)'` no sirve con movimientos de cámara). [MAJOR]
12. No hay cortes donde no cambia lo que se muestra. [MINOR]
13. Las transiciones son las del perfil (corte seco, fundido, barrido…); sin bajones a negro que el perfil no pida (`signalstats` YAVG). [MAJOR]

**F · Subtítulos y legibilidad (según el perfil)**
14. Estilo de subtítulos del perfil (fuente, tamaño, posición, palabras por bloque, color de la clave). [MAJOR si es otro estilo]
15. Ningún subtítulo tapa un gráfico, cartel, cara o pantalla: cuadros a resolución completa. [MAJOR]
16. Ninguna etiqueta se solapa con otra ni se sale de la zona segura (x 135–945). [MINOR]
17. Ningún bloque es una sola palabra de enlace ni termina en una. [MINOR]

**G · Final (según el perfil)**
18. No corta en seco: hay cola tras la última palabra. [MAJOR]
19. Si el perfil pide bucle: SSIM entre el primer y el último cuadro ≥ 0.95, sin subtítulos ni etiquetas en el último. [MINOR]
20. Si el perfil pide CTA en pantalla: está, se lee y dura lo que dice el perfil. [MAJOR]

**H · Contrato con el plan y el concepto**
21. Gancho en los primeros 3 s con la acción del concepto; giro y CTA presentes donde dice la fórmula del canal. [MAJOR si falta uno]
22. Cada escena del `escenas.md` aprobado está en el video, en su orden. Escena cambiada sin aprobación. [MAJOR, atribución ejecución]

**I · Sonido y texto en pantalla (si el perfil lleva SFX o música)**
23. Hay SFX de lo que pasa en pantalla con la densidad del perfil; música solo si el perfil la pide, a su nivel. [MAJOR]
24. Sincronía de SFX a ±1 cuadro con su objeto. [MINOR; MAJOR si son varios]
25. Ningún SFX ni la música enmascara la voz (nivel del perfil, medido sobre el mp4), **y ningún objeto importante queda mudo** por una regla que no venga del perfil ni del creador. [MAJOR]
26. Cada rótulo cumple la lista «No decir» del concepto, igual que la voz. [MINOR; CRITICAL si es un dato falso]
27. Ningún cartel cortado por el encuadre ni tapado, medido en el cuadro final de cada movimiento de cámara. [MINOR]
28. Empalmes de voz (`voz-v2.mp3`…): sin clic y nivel ±1 dB. [MAJOR si hay clic]

## Errores del video (siempre)
Al final de cada `review.md`: todos los hallazgos con `#N repetido` / `NUEVO`, y `errores-edicion.md` actualizado (nuevos como fila; repetidos con «Evitar» más concreto).

## Atribución
- **Concepto** (strategist): la idea o el dato fallan aunque se ejecuten bien.
- **Plan** (creative-producer): el guion o el plan piden algo que contradice el perfil o no se entiende.
- **Director** (executive-producer): el encargo metió una regla que no sale del creador, del perfil ni de las referencias. Atribúyelo así aunque el editor la ejecutara bien.
- **Ejecución** (video-editor): el plan era correcto y el video no lo cumple. Atribución por defecto de C, D, E, F y G.
