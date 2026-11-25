#!/usr/bin/env bash
# Instalador de Kit Shorts para Linux y macOS. Uso: bash instalar/instalar.sh
# Se puede repetir: solo instala lo que falta. No usa sudo (lo que lo necesite se imprime para que lo ejecutes tú).
set -euo pipefail
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"; cd "$RAIZ"
ARCH_REPO=https://github.com/Hainrixz/video-editor-architect.git
ARCH_COMMIT=9989115937553f890eb0f82b822a14271bd79ba2

paso(){ printf '\n\033[36m==> %s\033[0m\n' "$1"; }
ok(){ printf '    \033[32mOK\033[0m  %s\n' "$1"; }
falta(){ printf '    \033[33m!!\033[0m  %s\n' "$1"; FALTA=1; }
FALTA=0

paso 'Git, Node 24+, Python 3.11+'
command -v git >/dev/null && ok "$(git --version)" || falta 'Instala git (apt install git / brew install git)'
if command -v node >/dev/null && [ "$(node -v | sed 's/v//;s/\..*//')" -ge 24 ]; then ok "Node $(node -v)"
else falta 'Instala Node 24+: https://github.com/nvm-sh/nvm → nvm install 24 && nvm alias default 24'; fi
command -v python3 >/dev/null && ok "$(python3 --version)" || falta 'Instala Python 3.11+ (apt install python3 / brew install python)'
[ "$FALTA" = 1 ] && { echo; echo 'Instala lo que falta y vuelve a ejecutar.'; exit 1; }

paso 'Editor de video (video-editor-architect)'
if [ ! -f tools/architect/package.json ]; then
  mkdir -p tools; git clone -q "$ARCH_REPO" tools/architect; git -C tools/architect checkout -q "$ARCH_COMMIT"; ok 'Editor descargado'
else ok 'Editor ya descargado'; fi

paso 'Plantillas del kit dentro del editor'
( cd plantillas/architect && find . -type f ) | while read -r f; do
  d="tools/architect/${f#./}"; [ -e "$d" ] || { mkdir -p "$(dirname "$d")"; cp "plantillas/architect/${f#./}" "$d"; }
done
mkdir -p tools/architect/biblioteca/sfx/_originales; ok 'Plantillas copiadas (no se sobrescribe nada)'

paso 'Dependencias del editor'
( cd tools/architect && npm ci --no-audit --no-fund && npx tsx herramientas/instalar.ts --si && npx tsx herramientas/doctor.ts ) || falta 'Revisa el mensaje de arriba (lo que pida sudo, ejecútalo tú y repite)'

paso 'Archivos personales'
[ -f .env ] || { cp .env.example .env; ok '.env creado'; }
[ -f RESUME.md ] || { cp RESUME.example.md RESUME.md; ok 'RESUME.md creado'; }

printf '\n\033[32mListo.\033[0m Abre Claude en esta carpeta (%s) y escribe: empecemos\n' "$RAIZ"
