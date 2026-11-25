# Instalador de Kit Shorts para Windows 10/11.
# Se ejecuta con doble clic en instalar\instalar.bat (o: powershell -ExecutionPolicy Bypass -File instalar\instalar.ps1).
# Se puede repetir sin miedo: solo instala lo que falta.

$ErrorActionPreference = 'Stop'
$Raiz = Split-Path -Parent $PSScriptRoot
Set-Location $Raiz

# Versión del editor (video-editor-architect, MIT) con la que se probó este kit.
$ArchitectRepo = 'https://github.com/Hainrixz/video-editor-architect.git'
$ArchitectCommit = '9989115937553f890eb0f82b822a14271bd79ba2'
$KitRepo = 'https://github.com/JosePerez0314/kit-shorts.git'

function Paso($t) { Write-Host "`n==> $t" -ForegroundColor Cyan }
function Ok($t)   { Write-Host "    OK  $t" -ForegroundColor Green }
function Aviso($t){ Write-Host "    !!  $t" -ForegroundColor Yellow }

function Recargar-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
}
function Existe($cmd) { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Instalar-Winget($id, $nombre) {
    Write-Host "    Instalando $nombre (puede pedir permiso de administrador: pulsa Sí)..."
    winget install --id $id -e --accept-source-agreements --accept-package-agreements --silent | Out-Host
    Recargar-Path
}

Write-Host "Kit Shorts — instalación" -ForegroundColor White
Write-Host "Carpeta: $Raiz"

Paso 'Comprobando winget'
if (-not (Existe 'winget')) {
    Aviso 'No está winget. Abre la Microsoft Store, busca "Instalador de aplicación" (App Installer), instálalo y vuelve a ejecutar este instalador.'
    Read-Host 'Pulsa Enter para salir'; exit 1
}
Ok 'winget'

Paso 'Git'
if (-not (Existe 'git')) { Instalar-Winget 'Git.Git' 'Git' }
if (Existe 'git') { Ok (git --version) } else { Aviso 'Git no quedó instalado. Reinicia el ordenador y vuelve a ejecutar.'; exit 1 }

Paso 'Node.js (24 o más)'
$nodeOk = $false
if (Existe 'node') { $v = [int]((node -v).TrimStart('v').Split('.')[0]); $nodeOk = $v -ge 24 }
if (-not $nodeOk) { Instalar-Winget 'OpenJS.NodeJS.LTS' 'Node.js LTS' }
if (Existe 'node') { Ok ("Node " + (node -v)) } else { Aviso 'Node no quedó instalado. Reinicia el ordenador y vuelve a ejecutar.'; exit 1 }

Paso 'Python (3.11 o más)'
$py = $null
foreach ($c in 'python', 'py') {
    if (Existe $c) {
        try { $out = & $c --version 2>&1; if ($out -match 'Python 3\.(1[1-9]|[2-9]\d)') { $py = $c; break } } catch {}
    }
}
if (-not $py) { Instalar-Winget 'Python.Python.3.12' 'Python 3.12'; $py = 'python' }
Ok ("Python: " + (& $py --version 2>&1))

Paso 'VS Code (para editar el archivo .env con tu clave)'
if (-not (Existe 'code')) { Instalar-Winget 'Microsoft.VisualStudioCode' 'Visual Studio Code' }
if (Existe 'code') { Ok 'VS Code' } else { Aviso 'VS Code no quedó instalado; puedes bajarlo de code.visualstudio.com (no es imprescindible).' }

Paso 'Repositorio (para recibir actualizaciones del kit)'
if (-not (Test-Path (Join-Path $Raiz '.git'))) {
    git init -q -b main
    git remote add origin $KitRepo
    git fetch -q origin main 2>$null
    if ($LASTEXITCODE -eq 0) {
        git reset -q --mixed origin/main
        Ok 'Carpeta enlazada con GitHub (actualizar: git pull)'
    } else {
        Remove-Item -Recurse -Force (Join-Path $Raiz '.git')
        Aviso 'No se pudo enlazar con GitHub; no pasa nada, el kit funciona igual.'
    }
} else { Ok 'Ya es un repositorio git' }

Paso 'Editor de video (video-editor-architect)'
$Arch = Join-Path $Raiz 'tools\architect'
if (-not (Test-Path (Join-Path $Arch 'package.json'))) {
    New-Item -ItemType Directory -Force -Path (Join-Path $Raiz 'tools') | Out-Null
    git clone -q $ArchitectRepo $Arch
    if ($LASTEXITCODE -ne 0) { Aviso 'No se pudo descargar el editor. Revisa la conexión a internet y vuelve a ejecutar.'; Read-Host 'Enter para salir'; exit 1 }
    git -C $Arch checkout -q $ArchitectCommit
    Ok 'Editor descargado'
} else { Ok 'Editor ya descargado' }

Paso 'Plantillas del kit dentro del editor (catálogo de la biblioteca)'
$Plant = Join-Path $Raiz 'plantillas\architect'
Get-ChildItem -Path $Plant -Recurse -File | ForEach-Object {
    $rel = $_.FullName.Substring($Plant.Length + 1)
    $dest = Join-Path $Arch $rel
    if (-not (Test-Path $dest)) {
        New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
        Copy-Item $_.FullName $dest
    }
}
New-Item -ItemType Directory -Force -Path (Join-Path $Arch 'biblioteca\sfx\_originales') | Out-Null
Ok 'Plantillas copiadas (no se sobrescribe nada)'

Paso 'Dependencias del editor (npm ci, unos minutos)'
Push-Location $Arch
npm ci --no-audit --no-fund | Out-Host
if ($LASTEXITCODE -ne 0) { Aviso 'npm ci falló. Copia el error de arriba y pégaselo a Claude.'; Pop-Location; Read-Host 'Enter para salir'; exit 1 }
Ok 'npm ci'

Paso 'Resto de herramientas del editor (ffmpeg, yt-dlp, whisper, Chrome, fuentes)'
Write-Host '    El editor muestra lo que falta y lo instala. Los modelos de whisper pesan ~3 GB.'
npx tsx herramientas/instalar.ts --si | Out-Host
Recargar-Path
npx tsx herramientas/doctor.ts | Out-Host
Pop-Location

Paso 'Archivos personales'
if (-not (Test-Path (Join-Path $Raiz '.env'))) { Copy-Item (Join-Path $Raiz '.env.example') (Join-Path $Raiz '.env'); Ok '.env creado (la clave de ElevenLabs se pega después, te lo dirá Claude)' } else { Ok '.env ya existe' }
if (-not (Test-Path (Join-Path $Raiz 'RESUME.md'))) { Copy-Item (Join-Path $Raiz 'RESUME.example.md') (Join-Path $Raiz 'RESUME.md'); Ok 'RESUME.md creado' } else { Ok 'RESUME.md ya existe' }

Write-Host "`n¡Listo!" -ForegroundColor Green
Write-Host "Falta tu clave de ElevenLabs: abre la carpeta en VS Code (code .), abre el archivo .env"
Write-Host "y reemplaza pega_aqui_tu_clave por tu clave. Guarda con Ctrl+S." 
Write-Host "Ahora abre la app de Claude -> pestaña Code -> elige la carpeta:"
Write-Host "    $Raiz" -ForegroundColor White
Write-Host "y escribe: empecemos"
Read-Host "`nPulsa Enter para cerrar"
