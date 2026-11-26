#!/usr/bin/env python3
"""Comprueba la clave de ElevenLabs del .env sin mostrarla.

Uso (desde la carpeta del kit):
  python nichos/shorts/herramientas/comprobar_elevenlabs.py            # diagnóstico
  python nichos/shorts/herramientas/comprobar_elevenlabs.py --arreglar # además deja el .env limpio
  python nichos/shorts/herramientas/comprobar_elevenlabs.py --clave ELEVENLABS_API_KEY_2

Detecta lo que suele romperla en Windows: archivo guardado como .env.txt, UTF-16 o BOM,
finales de línea CRLF (un «\\r» invisible pegado a la clave), comillas, espacios y el texto
de ejemplo sin reemplazar. Después prueba la clave con GET /v1/user/subscription (gratis).
Nunca imprime la clave: solo su largo y sus 3 primeros caracteres.
Salida: 0 = funciona · 1 = algo falla (dice qué hacer).
"""
import argparse, json, os, sys, urllib.error, urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ENV = os.path.join(RAIZ, '.env')
EJEMPLO = 'pega_aqui_tu_clave'


def leer(ruta):
    raw = open(ruta, 'rb').read()
    avisos = []
    if raw.startswith(b'\xff\xfe') or raw.startswith(b'\xfe\xff'):
        texto = raw.decode('utf-16'); avisos.append('estaba guardado en UTF-16 (Bloc de notas «Unicode»)')
    elif raw.startswith(b'\xef\xbb\xbf'):
        texto = raw[3:].decode('utf-8', 'replace'); avisos.append('tenía BOM al principio')
    else:
        texto = raw.decode('utf-8', 'replace')
    if '\r' in texto:
        avisos.append('tenía finales de línea de Windows (CRLF)')
    return texto.replace('\r\n', '\n').replace('\r', '\n'), avisos


def limpiar(valor):
    v = valor.strip().strip('﻿').strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in '"\'':
        v = v[1:-1].strip()
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--clave', default='ELEVENLABS_API_KEY')
    ap.add_argument('--arreglar', action='store_true', help='reescribe .env limpio (UTF-8, LF, sin comillas ni espacios)')
    a = ap.parse_args()

    if not os.path.exists(ENV):
        for alt in ('.env.txt', '.env.example.txt', 'env', 'env.txt'):
            if os.path.exists(os.path.join(RAIZ, alt)):
                print(f'✗ No hay .env, pero sí «{alt}». Cámbiale el nombre a «.env» exactamente (sin .txt).')
                print('  En el Explorador: Vista → Mostrar → Extensiones de nombre de archivo, para ver el .txt.')
                return 1
        print('✗ No existe .env en la carpeta del kit. Copia .env.example, pégalo y renómbralo a «.env».')
        return 1

    texto, avisos = leer(ENV)
    lineas = texto.split('\n')
    valor, n_linea, encontradas = None, None, 0
    for i, l in enumerate(lineas):
        if l.lstrip().startswith('#') or '=' not in l:
            continue
        k, _, v = l.partition('=')
        if k.strip().lstrip('﻿') == a.clave:
            encontradas += 1
            if valor is None:
                bruto = v
                valor, n_linea = limpiar(v), i
                if bruto != bruto.strip():
                    avisos.append('había espacios alrededor de la clave')
                if bruto.strip()[:1] in '"\'':
                    avisos.append('la clave estaba entre comillas')
    if encontradas > 1:
        avisos.append(f'{a.clave} aparece {encontradas} veces (se usa la primera)')
    if valor is None:
        print(f'✗ No encuentro la línea «{a.clave}=…» en .env.'); return 1
    if not valor or valor == EJEMPLO or EJEMPLO in valor:
        print('✗ La clave sigue siendo el ejemplo (pega_aqui_tu_clave) o está vacía: pega tu clave real y guarda con Ctrl+S.'); return 1
    if any(c.isspace() for c in valor):
        print('✗ La clave tiene espacios o saltos de línea dentro: vuelve a copiarla de ElevenLabs y pégala en una sola línea.'); return 1

    for x in avisos:
        print(f'! {x}')
    print(f'· Clave: {a.clave} · empieza por «{valor[:3]}» · {len(valor)} caracteres')

    req = urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers={'xi-api-key': valor})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            d = json.load(r)
        print(f"✓ Funciona · plan {d.get('tier')} · usados {d.get('character_count')} de {d.get('character_limit')} caracteres")
        ok = True
    except urllib.error.HTTPError as e:
        try:
            det = json.load(e).get('detail', {})
        except Exception:
            det = {}
        msg = det.get('message', '') if isinstance(det, dict) else str(det)
        estado = det.get('status', '') if isinstance(det, dict) else ''
        print(f'✗ ElevenLabs responde {e.code} {estado}: {msg[:160]}')
        if 'permission' in (msg + estado).lower():
            print('  La clave es válida pero le falta un permiso: en ElevenLabs → API Keys, edítala y activa «User: Read» (y «Sound Effects» si vas a usar efectos).')
        elif e.code in (400, 401) or 'invalid_api_key' in estado:
            print('  La clave no es válida: crea una nueva en ElevenLabs → API Keys, cópiala entera y pégala otra vez.')
        ok = False
    except urllib.error.URLError as e:
        print(f'✗ No hay conexión con ElevenLabs ({e.reason}). Revisa internet o el antivirus.'); ok = False

    if a.arreglar and avisos:
        lineas[n_linea] = f'{a.clave}={valor}'
        with open(ENV, 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(lineas).rstrip('\n') + '\n')
        print('✓ .env reescrito limpio (UTF-8, finales LF, sin comillas ni espacios).')
    elif avisos and not a.arreglar:
        print('  Para dejar el archivo limpio: vuelve a ejecutar con --arreglar.')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
