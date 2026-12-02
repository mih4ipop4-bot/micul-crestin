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
- [x] Adăugarea rugăciunii „Tatăl nostru” ca fișier text și intrare `draft` în manifest
- [ ] Verificarea textului exact, a diacriticelor și a provenienței/licenței
- [ ] Confirmarea statutului juridic în România/UE pentru formularea românească
- [ ] Generarea și verificarea fișierului audio
- [ ] Aprobarea materialului pentru distribuire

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

**Etapa 2 — ÎN LUCRU:** infrastructura de catalog și validare este pregătită. Rugăciunea „Tatăl nostru” a fost adăugată în `texts/rugaciuni/tatal_nostru.txt` și în `audio/manifest.json` cu statutul `draft`. Referința folosită pentru forma ortodoxă românească este consemnată în `texts/SOURCES.md`. Drepturile asupra formulării românești nu sunt încă verificate; materialul nu este aprobat pentru distribuire și nu are încă fișier audio.

Cartea `Cantorul și Apostolul creștin` (Detroit, 1918) rămâne o sursă istorică doar candidată, neaprobată pentru utilizare.

Manifestul și validatorii sunt pregătiți. Testul anterior al validatorului de texte a fost făcut pe manifest gol și nu trebuie confundat cu verificarea textului nou introdus; următoarea verificare locală va rula validatorii pe această intrare reală.

**Verificări finale Etapa 1:** utilizatorul a confirmat că pronunția românească este corectă și că audio se aude bine. Fișierul `test-script-corectat.wav` a fost verificat: 40,83 secunde, 22.050 Hz, mono, 16 biți.

**Generator:** `scripts/generate.ps1` folosește `--input-file` și `--output-file`, evitând transmiterea textului prin conducta PowerShell. Verifică mediul Python, modelul, configurația, executabilul Piper, textul de intrare și fișierul WAV rezultat.

**Următorul pas imediat:** verificarea manifestului și a textului pe calculatorul Windows, apoi generarea fișierului WAV pentru „Tatăl nostru” și ascultarea lui.
