# Biblioteca de texte — Micul Creștin Ortodox

Textele sursă sunt păstrate în UTF-8. Fiecare material aprobat are un identificator stabil, un fișier text și, după generare și ascultare, un fișier audio asociat.

## Categorii
- `rugaciuni/` — rugăciuni și rânduieli de rugăciune.
- `povestiri/` — povestiri cu tematică creștină, pentru copii și familie.
- `cateheza/` — explicații și lecții despre credința și tradiția ortodoxă.
- `indrumari/` — îndrumări practice pentru viața creștină.
- `colinde/` — colinde și texte de sezon numai dacă avem drepturi de utilizare sau sunt în domeniul public.
- `sunete/` — efecte sonore; acestea au un flux separat de generarea vocii.

## Catalog și manifest
Catalogul aplicației este definit în `audio/manifest.json`, iar structura sa este descrisă în `audio/manifest.schema.json`. Manifestul pornește intenționat cu lista `materials` goală: nu adăugăm materiale fictive sau neverificate.

Pentru fiecare material, manifestul va păstra identificatorul, titlul, categoria, limba, calea către text și audio, vocea, caracteristicile tehnice, starea, sursa, licența și informațiile de verificare.

Vocea din `default_voice` este vocea implicită a catalogului. Un material poate suprascrie această valoare prin câmpul `voice`. Pentru rugăciunea „Tatăl nostru” a fost aleasă Liana High după ascultarea de către utilizator; profilul de probă este `--length-scale 1.30 --sentence-silence 0.8`. Aceste setări sunt specifice acestei probe și nu reprezintă încă un standard pentru toate categoriile.

## Verificarea manifestului
Din directorul principal al proiectului, cu Python 3.11:
```powershell
.\.venv\Scripts\python.exe .\scripts\validate_manifest.py
```
Validatorul folosește numai biblioteca standard Python. Verifică structura de bază, identificatorii duplicați, categoriile, stările și existența fișierelor indicate. Pentru materialele `approved` solicită și datele audio, sursa, licența și data verificării.

## Verificarea textelor și a codării
Rulați separat:
```powershell
.\.venv\Scripts\python.exe .\scripts\validate_texts.py
```
Validatorul parcurge fișierele `text_file` declarate în manifest și verifică dacă există, pot fi decodate strict ca UTF-8 și nu sunt goale sau conțin caractere corupte (U+FFFD) ori NUL. Semnalează și textele care nu sunt normalizate Unicode NFC. Avertismentele trebuie revizuite înainte de generarea audio; validatorul nu certifică ortodoxia, corectitudinea editorială sau drepturile de autor ale textului.

## Surse și drepturi de utilizare
Înainte de a introduce un material, documentați sursa exactă, autorul/traducătorul, ediția, licența sau permisiunea și dreptul de a distribui și versiunea audio. Consultați [registrul surselor și al drepturilor](SOURCES.md). Nu presupuneți că o traducere românească este liberă de drepturi doar pentru că textul original este vechi.

## Convenția de denumire
Folosiți nume simple, fără spații și fără diacritice în numele fișierelor. Păstrați diacriticele în conținut.
Exemplu: `texts/rugaciuni/rugaciunea_de_dimineata.txt`
Fișierul audio asociat va păstra același identificator: `audio/files/rugaciunea_de_dimineata.wav`.

## Stările unui material
- `draft` — text introdus, încă neverificat.
- `generated` — audio generat, încă neascultat/aprobat.
- `reviewed` — textul și audio au fost verificate.
- `approved` — materialul este verificat, are sursa/licența documentate și poate fi pregătit pentru distribuire.

## Reguli de validare
- Fișierele text trebuie salvate în UTF-8.
- Verificați diacriticele românești: ă, â, î, ș, ț.
- Nu modificați textul unei înregistrări aprobate fără regenerarea și reverificarea audio.
- Respectați drepturile de autor și condițiile licențelor pentru texte și materiale audio.
- Fișierele generate local se păstrează în directorul de ieșire și nu sunt considerate aprobate automat.
