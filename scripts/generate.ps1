param(
    [Parameter(Mandatory = $true)]
    [string]$InputFile,

    [Parameter(Mandatory = $true)]
    [string]$OutputFile
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $Root ".venv\Scripts\python.exe"
$Model = Join-Path $Root "models\ro_RO-liana-medium\ro_RO-liana-medium.onnx"
$Config = "$Model.json"

if (-not (Test-Path $Python)) { throw "Lipsește mediul Python. Rulează mai întâi .\scripts\setup.ps1" }
if (-not (Test-Path $Model)) { throw "Lipsește modelul Liana. Rulează mai întâi .\scripts\setup.ps1" }
if (-not (Test-Path $Config)) { throw "Lipsește configurația modelului: $Config. Rulează din nou .\scripts\setup.ps1" }

$InputPath = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $InputFile))
$OutputPath = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $OutputFile))

if (-not (Test-Path $InputPath)) { throw "Fișierul text nu există: $InputPath" }
$Text = [System.IO.File]::ReadAllText($InputPath, [System.Text.Encoding]::UTF8).Trim()
if ([string]::IsNullOrWhiteSpace($Text)) { throw "Fișierul text este gol." }

New-Item -ItemType Directory -Force -Path (Split-Path -Parent $OutputPath) | Out-Null
$Piper = Join-Path $Root ".venv\Scripts\piper.exe"
if (-not (Test-Path $Piper)) { throw "Executabilul Piper nu a fost găsit: $Piper. Rulează din nou setup.ps1." }

# Piper încarcă automat fișierul .onnx.json aflat lângă model.
# Nu folosim --config: CLI-ul Piper documentează modelul și fișierul WAV ca argumente.
# PowerShell 5.1 folosește implicit ASCII pentru pipe către programe native.
# Forțăm UTF-8 fără BOM pentru ca ă, â, î, ș și ț să ajungă corect la Piper.
$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$OutputEncoding = $Utf8NoBom
[Console]::OutputEncoding = $Utf8NoBom
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

$Text | & $Piper --model $Model --output_file $OutputPath
if ($LASTEXITCODE -ne 0) { throw "Piper a returnat codul de eroare $LASTEXITCODE" }
if (-not (Test-Path $OutputPath)) { throw "Fișierul audio nu a fost creat." }
if ((Get-Item $OutputPath).Length -le 44) { throw "Fișierul audio este gol sau incomplet." }

Write-Host "Audio generat: $OutputPath" -ForegroundColor Green
