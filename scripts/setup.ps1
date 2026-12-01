$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$ModelDir = Join-Path $Root "models\ro_RO-liana-medium"
$VenvDir = Join-Path $Root ".venv"
$Python = Join-Path $VenvDir "Scripts\python.exe"

Write-Host "== Micul Creștin Ortodox | Piper Liana setup ==" -ForegroundColor Cyan

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Python Launcher (py) nu este găsit. Instalează Python 3.11 x64 și activează opțiunea Add Python to PATH."
}

if (-not (Test-Path $Python)) {
    py -3.11 -m venv $VenvDir
}

if (-not (Test-Path $Python)) {
    throw "Nu am putut crea mediul virtual Python 3.11."
}

& $Python -m pip install --upgrade pip
& $Python -m pip install piper-tts

New-Item -ItemType Directory -Force -Path $ModelDir | Out-Null
$Model = Join-Path $ModelDir "ro_RO-liana-medium.onnx"
$Config = "$Model.json"

$ModelUrl = "https://huggingface.co/eduardem/piper-liana-romanian/resolve/main/voices/liana-medium/ro_RO-liana-medium.onnx"
$ConfigUrl = "https://huggingface.co/eduardem/piper-liana-romanian/resolve/main/voices/liana-medium/ro_RO-liana-medium.onnx.json"

if (-not (Test-Path $Model)) {
    Write-Host "Descarc modelul vocal Liana Medium (~64 MB)..."
    Invoke-WebRequest -Uri $ModelUrl -OutFile $Model
}
if (-not (Test-Path $Config)) {
    Write-Host "Descarc configurația modelului..."
    Invoke-WebRequest -Uri $ConfigUrl -OutFile $Config
}

Write-Host ""
Write-Host "Configurare terminată." -ForegroundColor Green
Write-Host "Model: $Model"
Write-Host "Rulează testul cu:"
Write-Host ".\scripts\generate.ps1 -InputFile .\texts\test-voce.txt -OutputFile .\output\test-liana.wav"
