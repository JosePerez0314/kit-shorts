#!/usr/bin/env python3
"""Comprueba que el catálogo de reutilizables está al día.
Lista SFX de sfx/_originales/ y componentes de src/reel/escenas/ que no aparecen en CATALOGO.md.
Uso: python tools/architect/biblioteca/reutilizables/comprobar_catalogo.py  (sale con código 1 si falta algo)"""
import os, re, sys
raiz = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # tools/architect
cat = open(os.path.join(raiz, 'biblioteca/reutilizables/CATALOGO.md'), encoding='utf-8').read()
faltan = []
sfx = os.path.join(raiz, 'biblioteca/sfx/_originales')
for d in (sorted(os.listdir(sfx)) if os.path.isdir(sfx) else []):
    p = os.path.join(sfx, d)
    if os.path.isdir(p):
        for f in sorted(os.listdir(p)):
            if f.endswith(('.mp3', '.wav')) and f"{d}/{f}" not in cat:
                faltan.append(f"SFX  {d}/{f}")
esc = os.path.join(raiz, 'src/reel/escenas')
for base, _, fs in (os.walk(esc) if os.path.isdir(esc) else []):
    for f in fs:
        if f.endswith('.tsx'):
            for n in re.findall(r'^export (?:const|function) ([A-Z][A-Za-z0-9_]+)', open(os.path.join(base, f), encoding='utf-8').read(), re.M):
                if n not in cat and not n.isupper():
                    faltan.append(f"PIEZA {os.path.relpath(os.path.join(base, f), esc)}:{n}")
# Promociones pendientes: usos >= 2 que siguen sin copia en comun/
for linea in cat.splitlines():
    celdas = [c.strip() for c in linea.strip().strip('|').split('|')]
    if len(celdas) < 3 or not linea.startswith('|'):
        continue
    m = re.match(r'(\d+)', celdas[-1])
    if not m or int(m.group(1)) < 2:
        continue
    if linea.lstrip('| ').startswith('`') and '_originales' not in linea and '/' in celdas[0]:
        # fila del inventario de SFX: debe estar marcada comun/ y existir la copia
        f = re.search(r'`([^`]+)`', celdas[0]).group(1)
        if 'comun/' not in celdas[-1] or not os.path.exists(os.path.join(raiz, 'biblioteca/sfx/comun', os.path.basename(f))):
            faltan.append(f"PROMOVER SFX {f} (usos {m.group(1)}) → biblioteca/sfx/comun/")
    elif re.search(r'`(Escenarios|Piezas)[A-Z]\w*\.tsx`', linea):
        faltan.append(f"PROMOVER PIEZA {celdas[0]} (usos {m.group(1)}) → src/reel/escenas/comun/")
print("\n".join(faltan) if faltan else "CATALOGO al día")
sys.exit(1 if faltan else 0)
