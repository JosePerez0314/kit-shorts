#!/usr/bin/env python3
"""PDF de una ronda de aprendizaje de nichos (skill aprendizaje-nichos).

Uso:  python3 informe_aprendizaje_pdf.py <informe.json> <salida.pdf>

El JSON lo escribe el agente al terminar la ronda. Solo `titulo`, `buenos` y `malos` son obligatorios;
cada página sale si su dato existe:
{
  "titulo": "Aprendizaje de nichos · historias sueltas",  "fecha": "2026-12-08",
  "resumen": ["línea", "**línea en negrita**", ...],
  "palabras_creador": ["cita literal", ...],
  "corpus": [{"g": "A", "canal": "x", "vistas": 620200, "dur": 56.4, "luz_0a3": 88, "ppm": 152, "titulo": "..."}],
  "separadores": [{"nombre": "Idea falsa creída hasta el giro", "buenos": 10, "malos": 1, "n_buenos": 10, "n_malos": 10}],
  "retencion": {"buenos": {"slug": [1.0, 0.93, ...]}, "malos": {"slug": [...]}},
  "conclusiones": ["línea", ...],
  "buenos": ["criterio", ...],  "malos": ["error", ...]
}
Grupos del corpus: A = virales de la competencia, B = fallidos, C = nuestros buenos, D = nuestros malos.
Las retenciones son fracciones por segundo (1.0 = 100 %), como las da TikTok Studio.
"""
import json, sys, textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

VERDE, ROJO, GRIS = "#1b7a3a", "#c62828", "#444"
COLOR_G = {"A": "#e3f2e5", "C": "#e3f2e5", "B": "#fbe3e3", "D": "#fbe3e3"}


def limpio(s):  # sin emojis (la fuente no los tiene)
    return "".join(ch for ch in str(s) if ord(ch) < 0x2600)


def k(v):
    v = float(v)
    return f"{v/1e6:.1f}M" if v >= 1e6 else (f"{v/1e3:.1f}K" if v >= 1e3 else f"{v:.0f}")


def main(src, out):
    J = json.load(open(src, encoding="utf-8"))
    pie = f"{J.get('titulo', '')} · {J.get('fecha', '')} · skill aprendizaje-nichos"
    pdf = PdfPages(out)

    def page(title, sub=None):
        fig = plt.figure(figsize=(11.69, 8.27))
        fig.suptitle(limpio(title), fontsize=18, fontweight="bold", x=0.04, ha="left", y=0.965)
        if sub:
            fig.text(0.04, 0.915, limpio(sub), fontsize=10, color=GRIS)
        fig.text(0.04, 0.012, limpio(pie), fontsize=7, color="#777")
        return fig

    def save(fig):
        pdf.savefig(fig); plt.close(fig)

    def texto(title, lineas, sub=None, ancho=120, fs=10.5):
        """Escribe líneas; si no caben, sigue en otra página."""
        fig = page(title, sub); y = 0.86
        for ln in lineas:
            bold = ln.startswith("**"); ln = limpio(ln.strip("*"))
            for i, w in enumerate(textwrap.wrap(ln, ancho) or [""]):
                if y < 0.06:
                    save(fig); fig = page(title + " (sigue)"); y = 0.86
                fig.text(0.05 + (0.015 if i else 0), y, w, fontsize=fs, fontweight="bold" if bold else "normal")
                y -= 0.03
        save(fig)

    def lista(title, items, col, sub):
        por_pag = 20
        for p in range(0, len(items), por_pag):
            fig = page(title + (" (sigue)" if p else ""), sub); y = 0.86
            for i, s in enumerate(items[p:p + por_pag], p + 1):
                fig.text(0.05, y, f"{i:>2}.", fontsize=11, color=col, fontweight="bold")
                for j, w in enumerate(textwrap.wrap(limpio(s), 125)):
                    fig.text(0.085, y, w, fontsize=10.5); y -= 0.028 if j == 0 else 0.026
                y -= 0.012
            save(fig)

    # 1 portada
    texto(J["titulo"], J.get("resumen", []), J.get("fecha"))
    # 2 palabras literales
    if J.get("palabras_creador"):
        texto("Palabras literales del creador", [f"«{c}»" for c in J["palabras_creador"]], "Copiadas sin tocar: mandan sobre cualquier resumen.")
    corpus = J.get("corpus", [])
    # 3 tabla del corpus
    if corpus:
        cab = ["Grupo", "Canal", "Vistas", "Duración"] + [c for c in ("luz_0a3", "ppm") if any(c in x for x in corpus)] + ["Título"]
        for p in range(0, len(corpus), 24):
            fig = page("Corpus", "A = virales · B = fallidos · C = nuestros buenos · D = nuestros malos"); ax = fig.add_axes([0.04, 0.06, 0.92, 0.82]); ax.axis("off")
            rows = []
            for x in corpus[p:p + 24]:
                r = [x.get("g", ""), limpio(x.get("canal", "")), k(x.get("vistas", 0)), f"{float(x.get('dur', 0)):.0f} s"]
                r += [x.get(c, "") for c in cab[4:-1]] + [textwrap.shorten(limpio(x.get("titulo", "")), 60, placeholder="…")]
                rows.append(r)
            t = ax.table(cellText=rows, colLabels=[c.replace("luz_0a3", "Luz 0–3 s") for c in cab], loc="upper center", cellLoc="left",
                         colWidths=[.05, .13, .07, .07] + [.07] * (len(cab) - 5) + [1 - .32 - .07 * (len(cab) - 5)])
            t.auto_set_font_size(False); t.set_fontsize(8.5); t.scale(1, 1.45)
            for i, x in enumerate(corpus[p:p + 24], 1):
                for j in range(len(cab)):
                    t[i, j].set_facecolor(COLOR_G.get(x.get("g"), "white"))
            save(fig)
        # 4 gráficos: luz y duración frente a vistas
        bue = [x for x in corpus if x.get("g") in ("A", "C")]; mal = [x for x in corpus if x.get("g") in ("B", "D")]
        fig = page("Arranque y duración", "Verde = funcionan (A/C) · rojo = no funcionan (B/D)")
        if all("luz_0a3" in x for x in corpus):
            ax = fig.add_axes([0.06, 0.12, 0.4, 0.72])
            ax.boxplot([[x["luz_0a3"] for x in bue], [x["luz_0a3"] for x in mal]], tick_labels=["Funcionan", "No funcionan"], widths=.5)
            for j, g, col in [(1, bue, VERDE), (2, mal, ROJO)]:
                ax.scatter(np.full(len(g), j) + np.random.default_rng(1).uniform(-.12, .12, len(g)), [x["luz_0a3"] for x in g], color=col, zorder=3)
            ax.set_ylabel("Luz media 0–3 s (0–255)"); ax.set_title("Luz en los 3 primeros segundos")
        ax2 = fig.add_axes([0.56, 0.12, 0.4, 0.72])
        for g, col, lab in [(bue, VERDE, "Funcionan"), (mal, ROJO, "No funcionan")]:
            ax2.scatter([x["dur"] for x in g], [max(x["vistas"], 1) for x in g], color=col, s=60, label=lab)
        ax2.set_yscale("log"); ax2.set_xlabel("Duración (s)"); ax2.set_ylabel("Vistas (log)"); ax2.legend(); ax2.set_title("Duración frente a vistas")
        save(fig)
    # 5 separadores
    sep = J.get("separadores", [])
    if sep:
        fig = page("Lo que hacen los que funcionan y no los que fallan", "Número de videos de cada grupo que lo cumplen")
        ax = fig.add_axes([0.38, 0.08, 0.58, 0.8]); yy = np.arange(len(sep))[::-1]
        nb = max(s.get("n_buenos", 10) for s in sep)
        ax.barh(yy + .18, [s["buenos"] for s in sep], .36, color=VERDE, label="Funcionan")
        ax.barh(yy - .18, [s["malos"] or 0 for s in sep], .36, color=ROJO, label="No funcionan")
        for yi, s in zip(yy, sep):
            if s["malos"] is None:
                ax.text(0.1, yi - .18, "sin dato", va="center", fontsize=8, color=ROJO)
        ax.set_yticks(yy); ax.set_yticklabels([limpio(s["nombre"]) for s in sep], fontsize=9.5); ax.set_xlim(0, nb); ax.legend(loc="lower right")
        save(fig)
    # 6 retención
    ret = J.get("retencion", {})
    if ret:
        fig = page("Curvas de retención (nuestros videos)", "Verde = buenos · rojo = malos · línea en el segundo 10")
        ax = fig.add_axes([0.06, 0.1, 0.88, 0.75])
        for grupo, col in [("buenos", VERDE), ("malos", ROJO)]:
            for slug, r in ret.get(grupo, {}).items():
                r = np.array(r) * 100; ax.plot(np.arange(len(r)), r, color=col, lw=1.6, alpha=.85)
                ax.text(len(r) - 1, r[-1], " " + limpio(slug)[:14], fontsize=7, color=col, va="center")
        ax.axvline(10, ls="--", color="#999"); ax.set_xlabel("Segundo"); ax.set_ylabel("% de espectadores"); ax.set_ylim(0, 100)
        save(fig)
    # 7 conclusiones
    if J.get("conclusiones"):
        texto("Conclusiones: el porqué", J["conclusiones"])
    # 8-9 criterios
    lista("Lo que siempre hacen los buenos", J["buenos"], VERDE, "Criterios a cumplir. Ninguno entra en vigor sin el ok del creador.")
    lista("Lo que siempre hacen los malos", J["malos"], ROJO, "Errores a evitar.")
    pdf.close(); print(out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
