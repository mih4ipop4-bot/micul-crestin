# Micul Creștin Ortodox — progres

Acest fișier urmărește etapele proiectului. O etapă este bifată numai după verificarea efectivă.

## Etapa 1 — Audit și stabilizarea generatorului audio
- [x] Verificarea funcționării Piper 1.8.0 pe Windows 11
- [x] Revizuirea scripturilor PowerShell existente
- [x] Corectarea apelului CLI Piper: configurația `.onnx.json` este păstrată lângă model și încărcată automat
- [x] Testarea manuală a generării WAV cu `--input-file`, inclusiv text românesc lung și diacritice
- [x] Testarea scriptului `generate.ps1` actualizat pe Windows 11
- [x] Verificarea tehnică a fișierului WAV rezultat prin script: durată, rată de eșantionare, canale și adâncime
- [x] Confirmarea auditivă a pronunției și redării corecte

## Etapa 2 — Organizarea conținutului educativ
- [x] Stabilirea categoriilor de texte
- [x] Stabilirea formatului comun pentru metadatele fiecărui material
- [x] Crearea manifestului JSON inițial al bibliotecii
- [x] Definirea schemei JSON pentru validarea manifestului
- [x] Crearea validatorului Python pentru manifest și fișierele asociate
- [x] Rularea cu succes a validatorului în mediul Windows al proiectului
- [x] Crearea validatorului UTF-8 pentru fișierele text din manifest
- [x] Rularea cu succes a validatorului de texte în Windows (manifest gol: 0 fișiere, 0 avertismente)
- [x] Documentarea regulilor de verificare a surselor și licențelor în `texts/SOURCES.md`
- [x] Identificarea unei surse istorice candidate și înregistrarea ei cu statut neaprobat
- [ ] Verificarea textelor reale, a diacriticelor și a provenienței/licențelor
- [ ] Confirmarea statutului juridic în România/UE pentru primul pasaj ales
- [ ] Adăugarea primelor materiale reale după verificarea surselor și a drepturilor de utilizare

## Etapa 3 — Calitatea audio
- [x] Testarea pronunției diacriticelor românești cu vocea Liana
- [ ] Stabilirea volumului și a pauzelor standard
- [x] Ascultarea și aprobarea testului de pronunție și a lecturii lungi
- [x] Confirmarea redării corecte a fișierului generat prin `generate.ps1`

## Etapa 4 — Pregătirea integrării Android
- [ ] Definirea structurii finale de export și a numelor fișierelor
- [ ] Integrarea citirii manifestului în aplicația Android
- [ ] Verificarea licențelor modelului și ale materialelor înainte de distribuire

## Starea curentă

**Etapa 1 — FINALIZATĂ.**

**Etapa 2 — ÎN LUCRU:** categoriile, metadatele, manifestul, schema JSON și ambii validatori sunt pregătiți. Validatorul manifestului și validatorul textelor au fost rulate cu succes în mediul Windows. Ultimul rezultat: `Verificare texte reușită: 0 fișier(e) UTF-8 citit(e), 0 avertisment(e).` Acest rezultat confirmă rularea corectă pe un catalog încă gol; nu reprezintă verificarea unor texte reale.

Am adăugat `texts/SOURCES.md`, registrul care descrie verificările de autor, traducător, ediție, sursă, licență și permisiuni. Am înregistrat ca sursă candidat cartea `Cantorul și Apostolul creștin` (Detroit, 1918), catalogată și digitizată de Library of Congress. Biblioteca declară cartea în domeniul public pentru colecția sa, dar acest lucru nu confirmă automat statutul fiecărui text în România/UE. Sursa este marcată explicit **NEAPROBATĂ**; nu am copiat pasaje și nu am adăugat materiale în manifest.

Manifestul `audio/manifest.json` pornește intenționat cu zero materiale, pentru a nu declara drept aprobate texte sau înregistrări inexistente. Schema se află în `audio/manifest.schema.json`, iar validatorii în `scripts/validate_manifest.py` și `scripts/validate_texts.py`.

**Verificări finale Etapa 1:** utilizatorul a confirmat că pronunția românească este corectă și că audio se aude bine. Fișierul `test-script-corectat.wav` a fost verificat: 40,83 secunde, 22.050 Hz, mono, 16 biți.

**Generator:** `scripts/generate.ps1` folosește `--input-file` și `--output-file`, evitând transmiterea textului prin conducta PowerShell. Verifică mediul Python, modelul, configurația, executabilul Piper, textul de intrare și fișierul WAV rezultat.

**Următorul pas imediat:** verificarea conținutului și a statutului juridic al unui pasaj concret din sursa candidat, înainte de transcrierea în fișier și generarea audio.
