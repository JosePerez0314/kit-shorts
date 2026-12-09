---
name: aprendizaje-nichos
description: Método para sacar criterios de un formato viendo video por video qué se repite en todos — en los que funcionan y en los que fallan, de la competencia y del propio canal — y convertirlo en reglas concretas (lo que siempre hacen los buenos / lo que siempre hacen los malos), con un análisis completo, un archivo de criterios y un PDF. Se repite por rondas y mejora con cada video nuevo. Dueño, el viral-strategist.
---

# Aprendizaje de nichos · sacar criterios de lo que se repite

**Dueño:** `shorts-viral-strategist` (analiza y propone). El `shorts-creative-producer` escribe con los criterios ya aprobados; el director lleva cada ronda al creador ✋. **Ningún criterio entra en vigor sin el ok del creador**, y sus palabras literales mandan sobre cualquier resumen.

## 1 · De dónde sale el método (palabras del autor, sin tocar)

El método lo inventó un creador a mano, viendo videos, y así sacó la estructura de sus shorts. Sus palabras son la referencia de cómo se hace:

> «¿Qué fue lo que yo hice? Fue comparar, video por video, las coincidencias que tenían todos. Por ejemplo: Todos los videos, los cortos, empezaban con el mismo tipo de ganchos. Todos los videos, en el segundo más o menos 10, ya te explicaban el contexto completo del video. Ya en el segundo 35, 40, todos ya te habían dado lo que ellos querían que tú entendieras del video y la explicación o giro de trama ya venía después. Todos seguían estos mismos pasos. […] Así que todos los aspectos de todo, que toditos se parezcan, todo lo que se parezca, todo lo que se repita, hay que hacerlo con un nuevo criterio.»

> «Es ver todos los videos y de todos esos videos, lo primero es ver qué se repite en cada uno, desde el principio al final. Y de ahí tú vas a sacar todas tus conclusiones a nivel de gancho, por qué retiene, todo eso.»

> «No hay que limitarla simplemente a los videos que funcionan. También hay que llevarla más allá, llevarlo también para ver los videos que no funcionan, incluso ver los mismos patrones que se repiten en los videos que no funcionan. Tomar tipo 10 videos que funcionan virales, 10 tipos de videos que no funcionaron, y luego tomar los videos que funcionaron de mi canal y los que no funcionaron de mi canal y hacer el mismo análisis […] igualito.»

> «Lo ideal sería ver diferentes puntos de vista y que no se limite a los mismos canales. Y preferiblemente, obviamente, siempre tienen que ser del mismo nicho. Y mientras más nuevos los canales, mejor. […] si está entre los primeros 90 días, mucho mejor. Aunque siempre hay excepciones con videos que realmente hayan reventado mucho. […] eso va a ser por rondas y cuando yo se lo indique.»

> «Propon cosas que concretas, algo que hacen siempre los buenos y cosas que siempre hacen los malos, y así que se repitan.»

**Lo que dio la primera vez** (historias animadas de 60–70 s en TikTok, 20 videos de la competencia + 9 propios): el guion ya estaba bien cubierto por los pasos del creador; lo que faltaba era **la pantalla** (luz en el arranque, protagonista y objeto del gancho en el cuadro 0, mismo escenario hasta el s 10, escaladas que se ven, cortes al arrancar). Por eso el barrido mira **todo**: lo que se dice y lo que se ve.

## 2 · El método, paso a paso

1. **Corpus en 4 grupos, analizados igualito.** Todos del **mismo nicho, formato y duración**:
   - **A · Virales de la competencia** (≈ 10).
   - **B · Fallidos de la competencia** (≈ 10), de esos mismos canales si se puede (así se compara por parejas). Fallido = ≤ 25 % de la mediana de vistas del canal en 90 días y con más de 4 días publicado.
   - **C · Los del canal que funcionaron** y **D · los que no**, con su curva de retención (TikTok Studio / YouTube Studio: retención por segundo, % que lo termina, vistas).
   - **Cómo se eligen:** varios canales y puntos de vista (como mucho ≈ 3 videos por canal y grupo); lo más nuevo posible, **últimos 90 días**; excepción: un video más antiguo que reventó y encaja perfecto (se marca «excepción» con su fecha).
   - Si el canal aún no tiene videos del formato, se hacen A y B, y C y D se llenan con cada publicación.
   - Por video: id, canal, vistas, me gusta, comentarios, fecha y duración con `ffprobe` (no la del título).
   - **Por rondas, cuando el creador lo diga.** Nunca los 4 grupos a la vez: el creador dice nicho y grupo, el agente hace **solo ese**, entrega y **pregunta** si sigue con el siguiente.
2. **Ver todos los videos enteros.** Transcripción con tiempos (subtítulos `.vtt` si existen; si no, Whisper) y hoja de cuadros (1 cada 2 s en un short; 1 cada 10 s en un largo). Una línea de tiempo por video, en segundos **y en %**: qué se dice, qué se ve, qué se oye y qué texto sale en pantalla.
3. **Barrido de lo que se repite, tramo a tramo.** Todos los videos a la vez, ventana por ventana (short: de 5 en 5 s; largo: cada 5 %), preguntando **¿qué hacen todos aquí?** Mínimo a localizar en cada video:
   - el gancho (palabras exactas de 0–5 s) y **el cuadro 0** (luz, quién sale, qué cara pone, qué objeto se ve);
   - cuándo ya está el **contexto completo** (quién, dónde, qué está en juego, la regla o el plazo);
   - la **idea que te hacen creer** y hasta cuándo dura;
   - cada **giro** (segundo exacto) y lo que queda después;
   - las **escaladas** y si **se ven** (cifras, relojes, contadores);
   - el **final** (remate, pregunta, moraleja, botones);
   - la forma: voz (persona, palabras por minuto), **cortes** (en 0–3 s, 0–10 s y por minuto), cambios de escenario, luz media, música y SFX, subtítulos.
   Lo que se repite y no esperabas también cuenta: la lista es el mínimo, no el límite.
4. **Tabla de coincidencias**, por grupo y entre grupos. Filas = todo lo del barrido; columnas = videos A · B · C · D, cada celda con su tiempo.
   - **Patrón** = en ≥ 70 % de un grupo.
   - **Separador** = en los que funcionan (A, C) y no en los que fallan (B, D). Es lo que más vale.
   - **Antipatrón** = en los que fallan y casi no en los que funcionan: el **porqué no funcionan**.
   - **Solo del canal** = lo hacen C y D pero no A ni B (marca propia).
   - 1–2 videos = anécdota: se apunta, no es criterio.
5. **Conclusiones: el porqué.** Por qué engancha, por qué retiene, por qué lo terminan, por qué comentan y **por qué NO funcionan**, cada una con los videos y segundos que la sostienen y marcada [M] (medido) o [H] (hipótesis). Con curvas propias: dónde se cae la gente frente a lo que hacen los demás en ese tramo.
6. **Criterios en dos listas**, cortos y concretos:
   > **Criterio propuesto N · <nombre>** — En **X de Y** videos, <algo concreto> pasa entre el **s A y el s B** (o del A % al B %). → **Criterio:** <qué hacer y cuándo>. Prueba: <videos y segundos>. [M]/[H]. ¿Nuevo, refuerza o choca con uno vigente?
   - **«Lo que siempre hacen los buenos»** (a cumplir) y **«Lo que siempre hacen los malos»** (a evitar).
   - Si la competencia y el canal no coinciden en algo, se apunta la diferencia y **decide el creador**.
7. **Llevarlo al creador ✋.** Sus palabras se copian **literales** arriba del archivo de criterios; lo aprobado pasa a `nichos/shorts/skills/canal/formula-guion.md` con fecha.
8. **Cerrar el ciclo.** Cada video publicado del formato se mide contra los criterios: ¿cumplió cada punto?, ¿dónde se cayó la curva? Un fallo que se repite en 2 videos → criterio nuevo o comprobación automática.

## 3 · Qué entrega cada ronda (los tres)

1. **Análisis completo:** `nichos/shorts/ideas-virales/ANALISIS-<formato>-<fecha>.md` — corpus, línea de tiempo por video, barrido, tabla y conclusiones. Es la memoria: la siguiente ronda parte de aquí.
2. **Criterios:** `nichos/shorts/ideas-virales/CRITERIOS-<formato>-<fecha>.md` — corto: tabla del corpus y las dos listas. Es lo que lee el creador.
3. **PDF con el análisis**, para leerlo y compartirlo:
   - El agente escribe `nichos/shorts/ideas-virales/raw/<formato>-<fecha>/datos/informe.json` (formato en la cabecera de la herramienta: resumen, palabras literales del creador, corpus, separadores, curvas, conclusiones y las dos listas).
   - Corre `python3 nichos/shorts/herramientas/informe_aprendizaje_pdf.py <informe.json> nichos/shorts/publicacion/informes/aprendizaje-<formato>-<fecha>.pdf` (necesita `pip install matplotlib numpy`).
   - Lo comprueba (`pdfinfo` y una mirada a cada página) antes de entregar.

Los videos descargados van en `nichos/shorts/ideas-virales/raw/<formato>-<fecha>/` (mp4, `.info.json`, `.vtt`).

## 4 · Reglas

- Mide, no supongas: tiempos de la transcripción, duración por `ffprobe`, vistas con su fecha de lectura.
- Estructura sí, copia no: se toman funciones y tiempos, nunca frases ni escenas de la competencia.
- No prometas vistas: «los que rinden hacen X», no «si haces X vas a rendir».
- Nada de descargas ni gastos que el creador no haya aprobado (modelos, APIs de pago).
- Coste orientativo: ≈ 200–350K tokens por ronda de 10 videos con subtítulos.

## 5 · Registro de rondas

| Fecha | Formato | Corpus | Resultado | Ok del creador |
|---|---|---|---|---|
| | | | | |
