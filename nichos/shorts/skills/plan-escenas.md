---
name: plan-escenas
description: Cómo planear las escenas de un short y el formato de los dos archivos que entrega el creative-producer (`<slug>.guion-voz.md` y `<slug>.escenas.md`). La usan el creative-producer para escribirlos, el editor para construir el generador de escenas y el reviewer para comprobar que se cumplió.
---

# Plan de escenas

El video se cuenta con **un mundo**, no con un objeto por palabra. Cómo es ese mundo (dibujo, ritmo, cámara, subtítulos, sonido) lo dice el **perfil del estilo del canal** (`tools/architect/estilo/estilos/<estilo>/perfil.md`) y la skill `nichos/shorts/skills/canal/animacion.md`. Si chocan con algo de aquí, **manda el perfil**.

## Pasos
1. **Elegir el mundo:** escenario + personaje(s) + hora + paleta, según el perfil. Si el estilo hace bucle, debe poder volver al final al primer cuadro.
2. **Cortar el guion de voz en tramos de idea** (5–25 por video). Cada tramo = una escena con su frase literal.
3. **Para cada tramo, elegir la escena** que lo muestra literalmente: el personaje actuando, un esquema del mecanismo, un gráfico del tema o la pantalla que usaría el personaje. Si no existe en el catálogo, márcala **[nueva]** y descríbela.
4. **Dentro de cada escena, decidir qué cambia** (un gesto, una pieza, una etiqueta) y cómo se mueve la cámara, con la frecuencia de cambio del perfil. Solo se cambia de escena cuando cambia lo que se muestra.
5. **Subtítulos:** posición y tamaño del perfil; marca las tomas donde algo importante cae en la franja del subtítulo para moverlo o mover lo importante.
6. **Sonido:** si el perfil lleva SFX, columna de SFX (cada objeto que aparece o actúa suena); si lleva música, fuente, tramos y nivel.
7. **Final:** el del perfil (bucle al primer cuadro, CTA en pantalla, corte…). Nunca un final que corte en seco a mitad de palabra.

## Formato de `<slug>.escenas.md`
```markdown
---
slug: <slug>
estilo: <estilo del canal>
aprobado_fecha: YYYY-MM-DD   # solo tras el ok del creador
---
## Cabecera
- Mundo: <escenario, personaje, paleta, hora; referencia que lo justifica>
- Sonido: ambiente <nivel> · SFX <densidad ev/s> · música <sí/no, fuente, nivel>
- Voz: <proveedor, voz, velocidad, palabras/s medidas>

## Escenas
| # | Frase (literal) | Escena [catálogo/nueva] | Qué se ve y qué cambia | Cámara | Texto en pantalla (exacto) | Subtítulos | SFX |
|---|---|---|---|---|---|---|---|

## Vestuario y atrezo por escena
| Personaje | E1 | E2 | … | Por qué |
|---|---|---|---|---|

## Final
## Piezas nuevas (qué son, por qué no sirve una del catálogo)
```

## Formato de `<slug>.guion-voz.md`
Título, una línea de qué es, y si el video adapta otro, el bloque «Original» con sus enlaces. Después, **un único bloque de código** con el texto hablado completo en párrafos cortos (uno por idea), sin tiempos ni notas dentro. Debajo:
- **Ajustes de la voz** (si es ElevenLabs: modelo multilingüe más reciente, idioma, voz, velocidad y estabilidad del perfil). Aviso: si el texto acaba en coma, ElevenLabs puede inventar una sílaba al final y hay que cortarla; las palabras muy cortas («o», «y») a veces se las come.
- **Cómo cumple la fórmula del canal** (`skills/canal/formula-guion.md`): gancho, giro, cierre y CTA, en una tabla corta.
- Última línea: «Pega el mp3 en `nichos/shorts/assets/audios/<slug>/voz.mp3`». Esa carpeta la crea el creative-producer (`mkdir -p`).

## Criterios generales del guion (valen para cualquier estilo)
- **Sin momentos muertos:** en los primeros 3 s nada estático y varios cambios; ninguna toma larga sin algo nuevo en pantalla (el umbral exacto lo da el perfil).
- **El gancho en 0–3 s** dice de qué va y por qué quedarse; lo que está en juego se ve en pantalla desde el cuadro 0.
- **Cada frase hace avanzar la historia** o siembra una pista; cero relleno.
- **La revelación o el giro, tarde** (donde diga la fórmula del canal), con las pistas sembradas a la vista.
- **Datos con fuente** (`fact-vs-hypothesis.md`); lo dudoso se dice como dudoso. Lista «No decir» del concepto, también en carteles.
- **Copias:** si se calca otro video, se copia la estructura (funciones, tiempos), nunca las palabras, la situación ni los personajes.
- **Duración con la voz real:** palabras = duración objetivo × palabras/s medidas de esa voz.
- Un solo archivo por guion; no se toca un guion aprobado sin que el creador lo pida.

## Prohibido (salvo que el perfil del canal lo pida)
Un emoji o icono por palabra · texto plano como visual principal · pantalla vacía · iconos de relleno que no se están diciendo · cortes donde no cambia nada · final que corta en seco.

## Antes de entregar el plan
- Cada frase del guion tiene su escena; ninguna es «un objeto por palabra».
- Ninguna escena se queda más tiempo del que permite el perfil sin un cambio planeado.
- Cada pieza marcada `[catálogo]`/`[nueva]` (`reutilizacion-materiales.md`); con más de 3 nuevas, justificado.
- Sonido y voz en la cabecera; si el perfil no los dice, la pregunta va al creador en el mismo ✋ del guion.
- Tabla de vestuario con lógica de la vida real.
- Con el creador ya contento: cambios mínimos, de menor a mayor, y una recomendación.
