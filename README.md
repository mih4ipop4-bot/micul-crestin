# Micul Creștin Ortodox — Audio Generator

Workspace separat pentru generarea locală a materialelor audio folosite de aplicația Android principală (păstrată în celălalt cont GitHub).

## Motor vocal

- Piper TTS
- Voce: `ro_RO-liana-medium` (Liana, română)
- Generare locală pe Windows; fișierele modelului nu se versionază în Git.
- Ieșire WAV; conversia în MP3 este opțională.

Model: [eduardem/piper-liana-romanian](https://huggingface.co/eduardem/piper-liana-romanian)

**Licență:** modelul este publicat sub CC BY-NC 4.0. Verificați condițiile înainte de distribuirea aplicației sau folosirea într-un proiect comercial. Acest depozit conține numai scripturi și texte de test, nu greutățile modelului.

## Configurare Windows 11

1. Instalați Python 3.11 (64-bit) și bifați „Add Python to PATH”.
2. Deschideți PowerShell în directorul clonat.
3. Rulați:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\scripts\setup.ps1
```

4. Testați vocea:

```powershell
.\scripts\generate.ps1 -InputFile .\texts\test-voce.txt -OutputFile .\output\test-liana.wav
```

Modelul și configurația se descarcă în `models/ro_RO-liana-medium/` și sunt excluse din Git.

## Structură

- `scripts/setup.ps1` — instalare și descărcare model.
- `scripts/generate.ps1` — generare WAV dintr-un text.
- `texts/` — texte sursă, organizate ulterior pe categorii.
- `output/` — audio generat local; nu se sincronizează automat cu GitHub.
- `models/` — modelul ONNX și fișierul JSON aferent; nu se urcă în GitHub.

## Fluxul proiectului

1. Finalizăm interfața și funcționalitățile aplicației principale în celălalt depozit.
2. Definitivăm inventarul de texte/audio.
3. Generăm și ascultăm fișierele audio pe PC.
4. Verificăm pronunția, volumul, pauzele și formatul.
5. Exportăm fișierele aprobate pentru integrarea în aplicația Android.

Nu considerați fișierele generate automat ca fiind aprobate până nu sunt ascultate și verificate.
