# Micul Creștin Ortodox — progres

Acest fișier urmărește etapele proiectului. O etapă este bifată numai după verificarea efectivă.

## Etapa 1 — Audit și stabilizarea generatorului audio
- [ ] Verificarea instalării Piper pe Windows 11
- [x] Revizuirea scripturilor PowerShell existente
- [x] Corectarea apelului CLI Piper: configurația `.onnx.json` este păstrată lângă model și încărcată automat
- [ ] Test complet setup + generare WAV pe Windows 11
- [ ] Verificarea fișierului WAV rezultat (durată, rată de eșantionare, redare)

## Etapa 2 — Organizarea conținutului educativ
- [ ] Stabilirea categoriilor de texte (rugăciuni, povestiri, lecții, cântece)
- [ ] Stabilirea formatului comun pentru metadatele fiecărui material
- [ ] Verificarea textelor și a diacriticelor românești

## Etapa 3 — Calitatea audio
- [ ] Testarea pronunției și a ritmului vocii Liana
- [ ] Stabilirea volumului și a pauzelor standard
- [ ] Ascultarea și aprobarea fiecărui fișier audio

## Etapa 4 — Pregătirea integrării Android
- [ ] Definirea structurii de export și a numelor fișierelor
- [ ] Pregătirea manifestului audio pentru aplicația Android
- [ ] Verificarea licențelor modelului și ale materialelor înainte de distribuire

## Starea curentă
**În lucru:** Etapa 1 — audit și stabilizarea generatorului audio.

**Ultima modificare:** corectat `scripts/generate.ps1` pentru a folosi CLI-ul Piper fără parametrul `--config`; scriptul verifică acum existența modelului, configurației, executabilului și a fișierului WAV rezultat.

**Limitare de verificare:** modificarea a fost revizuită la nivel de cod, dar nu a fost încă executată pe Windows 11. Etapa rămâne deschisă până la testul real.
