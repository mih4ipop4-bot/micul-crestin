# Micul Creștin Ortodox — progres

Acest fișier urmărește etapele proiectului. O etapă este bifată numai după verificarea efectivă.

## Etapa 1 — Audit și stabilizarea generatorului audio
- [x] Verificarea funcționării Piper 1.8.0 pe Windows 11
- [x] Revizuirea scripturilor PowerShell existente
- [x] Corectarea apelului CLI Piper: configurația `.onnx.json` este păstrată lângă model și încărcată automat
- [x] Testarea manuală a generării WAV cu `--input-file`, inclusiv text românesc lung și diacritice
- [ ] Testarea scriptului `generate.ps1` actualizat pe Windows 11
- [ ] Verificarea fișierului WAV rezultat prin script (durată, rată de eșantionare, redare)

## Etapa 2 — Organizarea conținutului educativ
- [ ] Stabilirea categoriilor de texte (rugăciuni, povestiri, lecții, cântece)
- [ ] Stabilirea formatului comun pentru metadatele fiecărui material
- [ ] Verificarea textelor și a diacriticelor românești

## Etapa 3 — Calitatea audio
- [x] Testarea pronunției diacriticelor românești cu vocea Liana
- [ ] Stabilirea volumului și a pauzelor standard
- [x] Ascultarea și aprobarea testului de pronunție și a lecturii lungi

## Etapa 4 — Pregătirea integrării Android
- [ ] Definirea structurii de export și a numelor fișierelor
- [ ] Pregătirea manifestului audio pentru aplicația Android
- [ ] Verificarea licențelor modelului și ale materialelor înainte de distribuire

## Starea curentă
**În lucru:** Etapa 1 — testarea scriptului `generate.ps1` actualizat.

**Ultima modificare:** `scripts/generate.ps1` folosește acum `--input-file` și `--output-file`, evitând transmiterea textului prin conducta PowerShell. Scriptul verifică în continuare mediul Python, modelul, configurația, executabilul Piper, textul de intrare și fișierul WAV rezultat.

**Verificări efectuate:** Piper 1.8.0 a generat manual fișiere WAV pentru un test de diacritice și pentru lectura lungă; utilizatorul a confirmat că pronunția se aude corect.

**Limitare de verificare:** noua versiune a scriptului a fost publicată în repository, dar încă nu a fost executată prin `generate.ps1` pe Windows 11. Etapa 1 rămâne deschisă până la acest test și verificarea metadatelor WAV.
