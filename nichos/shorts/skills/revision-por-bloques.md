---
name: revision-por-bloques
description: Revisión visual corta que hace el editor MIENTRAS construye el video, por bloques de escenas, antes del render final. 3–4 paradas por video, 2 hojas de 24–30 cuadros cada una sacadas sin render, con una lista corta de errores visuales. Arregla en el generador sobre la marcha para que el render final salga limpio y no haga falta una ronda de corrección.
---

# Skill: revisión por bloques mientras se construye

**Por qué:** corregir después del render es lo más caro de un video (cada ronda vuelve a arrancar al agente, re-renderiza tramos y compara el video entero; en producciones reales llegó a ser ~30 % del coste). Un fallo que se ve en una foto antes del render se arregla en el generador y no cuesta ningún render.

**Coste previsto:** ≈ 8K por parada × 4 ≈ 32K, más 30–50K de arreglos ≈ **60–80K por video**. Suele evitar una ronda entera (300–450K). Si una parada pasa de 15K, la hoja tiene demasiados cuadros o demasiada resolución.

## 1 · Cuándo parar
- **3–4 paradas por video**, una al terminar cada bloque de escenas del generador (≈ 6–8 escenas, o 15–20 s de voz).
- **La parada es parte de construir el bloque.** No se empieza el bloque siguiente con el anterior sin revisar.
- La prueba de 10 s cuenta como la primera parada si cubre el primer bloque.
- Si un arreglo cambia código común, vuelve a mirar solo los cuadros afectados de los bloques ya revisados.

## 2 · Cómo sacar las hojas (sin render)
- Primero las **comprobaciones automáticas** del generador, si las tiene (bordes, textos, franja del subtítulo). **Lo que se puede detectar con un script no se mira con los ojos.** Si una comprobación falla, no se pasa al bloque siguiente. Cuando un error visual se repita en 2 videos, conviértelo en comprobación automática del generador (y guárdala en `biblioteca/reutilizables/comun/`).
- **2 hojas por parada, de 24–30 cuadros cada una**, con `herramientas/fotos.ts` (la instala el kit en el editor; ≈ 1.5 s por cuadro, sin render):
  `npx tsx herramientas/fotos.ts <edl> qa/bloques/b<N>_<a|b>.jpg --escala 0.75 --ancho 360 --cols 6 t1 t2 …` (`t@x:y:w:h` = recorte al 100 %).
- **Qué cuadros elegir:** primero y último de cada plano, el cuadro final de cada movimiento de cámara, el momento en que algo entra, sale o aparece, y el último cuadro de cada plano con texto.
- **Nunca 60 cuadros en una sola imagen** (las miniaturas quedan demasiado pequeñas). Nada de cuadros sueltos uno a uno: cada imagen se queda en el contexto y encarece lo que viene después.
- Si algo es dudoso, haz un recorte al 100 % solo de esa zona.

## 3 · Qué mirar (lista corta)
1. **Textos enteros:** carteles de pared, mesa y suelo completos en la zona segura o fuera del todo, también en el cuadro final de cada movimiento.
2. **Textos que aparecen:** no nacen tapados por otra capa ni pisan etiquetas.
3. **Texto en la mano de un personaje:** se lee hasta el último cuadro del plano.
4. **Franja del subtítulo:** no tapa caras, carteles ni lo que nombra la voz.
5. **Cuerpos y bordes:** nadie con medio cuerpo fuera ni cortado sin querer.
6. **Figuras junto a muebles y vehículos:** se leen delante, detrás o al lado, nunca «metidas dentro».
7. **Marcos con forma** (ventanas, pantallas): su contenido recortado, sin que nada asome.
8. **Lo que añada el canal:** los errores visuales de `errores-edicion.md` que se hayan repetido (añádelos aquí como puntos 9, 10…).

La sincronía, el audio y las especificaciones **no** se miran aquí: se comprueban una vez sobre el render final.

## 4 · Qué hacer con lo que encuentres
- Arréglalo en el generador o en la pieza **antes de seguir** y vuelve a sacar solo los cuadros arreglados.
- **Error nuevo:** añádelo a `errores-edicion.md` con el número siguiente y, si es visual, a la lista del §3.
- **Duda de diseño** (cambiar lo que dice el plan): no la decidas tú. Anótala para el informe y sigue.

## 5 · Registro
En `render-log.md`, una línea por parada:
`bloque N (E–E, t0–t1 s) · hojas b<N>_a/b · M hallazgos: #x …, arreglados / pendientes`
Y al final: «revisión por bloques: 4/4 paradas, M arreglos». El reviewer lo lee: un fallo de la lista del §3 que llegue al render final con su bloque marcado «sin hallazgos» es un error de proceso del editor y sube un nivel.
