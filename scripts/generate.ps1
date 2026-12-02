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
$Piper = Join-Path $Root ".venv\Scripts\piper.exe"

if (-not (Test-Path $Python)) { throw "Lipsește mediul Python. Rulează mai întâi .\scripts\setup.ps1" }
if (-not (Test-Path $Model)) { throw "Lipsește modelul Liana. Rulează mai întâi .\scripts\setup.ps1" }
if (-not (Test-Path $Config)) { throw "Lipsește configurația modelului: $Config. Rulează din nou .\scripts\setup.ps1" }
if (-not (Test-Path $Piper)) { throw "Executabilul Piper nu a fost găsit: $Piper. Rulează din nou setup.ps1." }

$InputPath = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $InputFile))
$OutputPath = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $OutputFile))

if (-not (Test-Path $InputPath)) { throw "Fișierul text nu există: $InputPath" }
$Text = [System.IO.File]::ReadAllText($InputPath, [System.Text.Encoding]::UTF8).Trim()
if ([string]::IsNullOrWhiteSpace($Text)) { throw "Fișierul text este gol." }

New-Item -ItemType Directory -Force -Path (Split-Path -Parent $OutputPath) | Out-Null

# Citim direct din fișierul UTF-8. Astfel evităm conducta PowerShell,
# care poate modifica diacriticele când transmite text către programe native.
# Piper încarcă automat configurația .onnx.json aflată lângă model.
& $Piper --model $Model --input-file $InputPath --output-file $OutputPath
if ($LASTEXITCODE -ne 0) { throw "Piper a returnat codul de eroare $LASTEXITCODE" }
if (-not (Test-Path $OutputPath)) { throw "Fișierul audio nu a fost creat." }
if ((Get-Item $OutputPath).Length -le 44) { throw "Fișierul audio este gol sau incomplet." }

Write-Host "Audio generat: $OutputPath" -ForegroundColor Green
