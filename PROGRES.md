# Micul Creștin Ortodox — progres

Acest fișier urmărește etapele proiectului. O etapă este bifată numai după verificarea efectivă.

## Etapa 1 — Audit și stabilizarea generatorului audio
- [x] Verificarea funcționării Piper 1.8.0 pe Windows 11
- [x] Revizuirea scripturilor PowerShell existente
- [x] Corectarea apelului CLI Piper cu --input-file și --output-file
- [x] Testarea generării WAV cu text românesc lung și diacritice
- [x] Testarea scriptului generate.ps1 actualizat pe Windows 11
- [x] Verificarea tehnică a unui fișier WAV: durată, rată de eșantionare, canale și adâncime
- [x] Confirmarea auditivă a pronunției și redării corecte

## Etapa 2 — Organizarea conținutului educativ
- [x] Stabilirea categoriilor și formatului comun pentru metadate
- [x] Crearea manifestului JSON și a schemei sale
- [x] Crearea validatorului manifestului și rularea lui în Windows
- [x] Crearea validatorului UTF-8 și rularea lui în Windows
- [x] Documentarea regulilor de verificare a surselor și licențelor
- [x] Identificarea unei surse istorice candidate, păstrată neaprobată
- [x] Adăugarea rugăciunii „Tatăl nostru” ca fișier text și intrare draft în manifest
- [ ] Verificarea textului exact, a diacriticelor și a provenienței/licenței
- [ ] Confirmarea statutului juridic în România/UE pentru formularea românească
- [x] Generarea fișierului audio cu Liana High și verificarea tehnică WAV (35,25 s; 22050 Hz; mono; 16-bit)
- [ ] Aprobarea materialului pentru distribuire

## Etapa 3 — Calitatea audio
- [x] Testarea pronunției diacriticelor românești cu vocea Liana
- [x] Confirmarea auditivă a profilului Liana High pentru „Tatăl nostru”
- [x] Extinderea scriptului de generare pentru selectarea Liana Medium/High și reglarea ritmului/pauzelor
- [ ] Verificarea tehnică și arhivarea fișierului audio final al rugăciunii
- [ ] Stabilirea volumului și a pauzelor standard pentru toate categoriile

## Etapa 4 — Pregătirea integrării Android
- [ ] Definirea structurii finale de export și a numelor fișierelor
- [ ] Integrarea citirii manifestului în aplicația Android
- [ ] Verificarea licențelor modelului și ale materialelor înainte de distribuire

## Starea curentă
**Etapa 1 — FINALIZATĂ.**

**Etapa 2 — ÎN LUCRU:** catalogul și validatorii sunt pregătiți. „Tatăl nostru” rămâne în starea `draft`; drepturile asupra formulării românești nu sunt confirmate, deci nu este aprobat pentru distribuire.

**Etapa 3 — ÎN LUCRU:** utilizatorul a ascultat Liana High și a confirmat că sună bine. Profilul de probă pentru rugăciune: `--length-scale 1.30 --sentence-silence 0.8`. Scriptul a fost extins pentru a selecta explicit vocea și ritmul; testul local prin script a reușit; WAV-ul are 35,25 s, 22050 Hz, mono, 16-bit. Fișierul este încă doar local și trebuie adăugat în repository.

Cartea „Cantorul și Apostolul creștin” (Detroit, 1918) rămâne o sursă istorică doar candidată, neaprobată pentru utilizare.

**Următorul pas imediat:** arhivarea fișierului `audio/files/tatal_nostru.wav` în repository. Materialul rămâne `draft` până la verificarea provenienței/licenței textului.
