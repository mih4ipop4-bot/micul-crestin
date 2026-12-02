# Micul Creștin Ortodox — progres

Acest fișier urmărește etapele proiectului. O etapă este bifată numai după verificarea efectivă.

## Etapa 1 — Audit și stabilizarea generatorului audio
- [x] Verificarea funcționării Piper 1.8.0 pe Windows 11
- [x] Revizuirea scripturilor PowerShell existente
- [x] Corectarea apelului CLI Piper: configurația .onnx.json este păstrată lângă model și încărcată automat
- [x] Testarea manuală a generării WAV cu --input-file, inclusiv text românesc lung și diacritice
- [x] Testarea scriptului generate.ps1 actualizat pe Windows 11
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
- [x] Documentarea regulilor de verificare a surselor și licențelor în texts/SOURCES.md
- [x] Identificarea unei surse istorice candidate și înregistrarea ei cu statut neaprobat
- [x] Adăugarea rugăciunii „Tatăl nostru” ca fișier text și intrare draft în manifest
- [ ] Verificarea textului exact, a diacriticelor și a provenienței/licenței
- [ ] Confirmarea statutului juridic în România/UE pentru formularea românească
- [ ] Generarea și verificarea fișierului audio
- [ ] Aprobarea materialului pentru distribuire

## Etapa 3 — Calitatea audio
- [x] Testarea pronunției diacriticelor românești cu vocea Liana
- [ ] Stabilirea volumului și a pauzelor standard pentru toate categoriile
- [x] Ascultarea și aprobarea testului de pronunție și a lecturii lungi
- [x] Confirmarea redării corecte a fișierului generat prin generate.ps1
- [x] Selectarea profilului Liana High pentru rugăciunea „Tatăl nostru”, confirmată auditiv de utilizator
- [ ] Verificarea tehnică și arhivarea fișierului audio final al rugăciunii

## Etapa 4 — Pregătirea integrării Android
- [ ] Definirea structurii finale de export și a numelor fișierelor
- [ ] Integrarea citirii manifestului în aplicația Android
- [ ] Verificarea licențelor modelului și ale materialelor înainte de distribuire

## Starea curentă
**Etapa 1 — FINALIZATĂ.**

**Etapa 2 — ÎN LUCRU:** infrastructura de catalog și validare este pregătită. Rugăciunea „Tatăl nostru” există în texts/rugaciuni/tatal_nostru.txt și în audio/manifest.json cu statutul draft. Drepturile asupra formulării românești nu sunt încă verificate; materialul nu este aprobat pentru distribuire.

**Etapa 3 — ÎN LUCRU:** utilizatorul a ascultat testul Liana High și a confirmat că sună bine. Pentru „Tatăl nostru” sunt consemnate setările de probă --length-scale 1.30 --sentence-silence 0.8. Vocea implicită globală a catalogului rămâne Liana Medium; Liana High este suprascrierea selectată pentru această rugăciune. Fișierul audio final trebuie verificat tehnic și arhivat înainte de bifarea generării.

Cartea „Cantorul și Apostolul creștin” (Detroit, 1918) rămâne o sursă istorică doar candidată, neaprobată pentru utilizare.

**Următorul pas imediat:** verificarea tehnică a fișierului WAV Liana High generat local, apoi actualizarea metadatelor audio și continuarea verificării provenienței și a drepturilor textului.
