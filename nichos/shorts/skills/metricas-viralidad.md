---
name: metricas-viralidad
description: Definiciones y fórmulas con las que el social strategist mide «viral», «consistente» y «cuenta que despegó rápido». Evita comparar manzanas con peras entre redes y cuentas. Los umbrales se ajustan al tamaño del canal.
---

# Métricas de viralidad y consistencia

## Umbrales por defecto (ajústalos en `canal.md` si el creador quiere otros)
- **Viral** = ≥ 100K vistas. **Muy viral** = ≥ 1M.
- **Pico aislado** = máx/mediana > 20, o ≥ 10× la mediana con el resto bajo.
- Para un canal que empieza, lo útil es **su propia mediana**: un video a ≥ 10× la mediana del canal es su «viral» aunque no llegue a 100K.

## Fórmulas por cuenta (sobre los últimos 30–40 videos)
1. Fecha del primer video de la muestra (TikTok: `id >> 32` da el timestamp; YouTube: `upload_date`).
2. **Ventana 28 d** desde ese video: `n`, mediana, % ≥ 100K, nº ≥ 1M.
3. Mediana global, máx/mediana, videos/día.
4. Etiqueta: **Arranque rápido** (cuenta nueva, ≥ 60 % ≥ 100K en 28 d) · **Madura consistente** (≥ 80 % ≥ 100K) · **Picos** (el resto).
5. Excluir **anclados** al calcular la mediana, pero anotarlos (suelen ser los picos).

## Referencias medidas del canal
(Vacío. Cada cuenta de referencia que se mida se apunta aquí con fecha, n y fuente.)

## Límites que se dicen siempre
Vistas acumuladas ≠ primeras 48 h · cuentas homónimas en otras redes pueden no ser la misma · el `view_count` de yt-dlp en listados está redondeado · una muestra sin el pico antiguo subestima el techo.
