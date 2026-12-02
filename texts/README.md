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
Catalogul aplicației este definit în `audio/manifest.json`, iar structura sa este descrisă în `audio/manifest.schema.json`. Pentru fiecare material, manifestul păstrează identificatorul, titlul, categoria, limba, căile către text și audio, vocea, caracteristicile tehnice, starea, sursa, licența și informațiile de verificare.

Vocea din `default_voice` este vocea implicită a catalogului. Un material poate suprascrie această valoare prin câmpul `voice`. Pentru rugăciunea „Tatăl nostru” a fost aleasă Liana High după ascultarea de către utilizator. Profilul de probă este `--length-scale 1.30 --sentence-silence 0.8`; aceste setări nu sunt încă un standard pentru toate categoriile.

## Generarea audio în Windows
Scriptul `scripts/generate.ps1` acceptă vocile `ro_RO-liana-medium` și `ro_RO-liana-high`, precum și parametrii de ritm și pauză. Exemplu pentru rugăciunea „Tatăl nostru”:

```powershell
.\scripts\generate.ps1 -InputFile .\texts\rugaciuni\tatal_nostru.txt -OutputFile .\audio\files\tatal_nostru.wav -Voice ro_RO-liana-high -LengthScale 1.30 -SentenceSilence 0.8
```

Dacă parametrii nu sunt specificați, scriptul folosește Liana Medium, ritm normal (`1.0`) și pauză de `0.2` secunde. Modelul și fișierul său de configurare trebuie să existe în `models\<voice>\`.

## Verificarea manifestului
Din directorul principal al proiectului, cu Python 3.11:
```powershell
.\.venv\Scripts\python.exe .\scripts\validate_manifest.py
```
Validatorul verifică structura de bază, identificatorii duplicați, categoriile, stările și existența fișierelor indicate. Pentru materialele `approved` solicită și datele audio, sursa, licența și data verificării.

## Verificarea textelor și a codării
```powershell
.\.venv\Scripts\python.exe .\scripts\validate_texts.py
```
Validatorul verifică existența fișierelor declarate în `text_file`, decodarea strictă UTF-8, conținutul nevid și caracterele corupte. Semnalează și textele care nu sunt normalizate Unicode NFC. Nu certifică ortodoxia, corectitudinea editorială sau drepturile de autor.

## Surse și drepturi de utilizare
Înainte de distribuire, documentați sursa exactă, autorul/traducătorul, ediția, licența sau permisiunea și dreptul de a distribui și versiunea audio. Consultați [registrul surselor și al drepturilor](SOURCES.md). Nu presupuneți că o traducere românească este liberă de drepturi doar pentru că textul original este vechi.

## Convenția de denumire
Folosiți nume simple, fără spații și fără diacritice în numele fișierelor. Păstrați diacriticele în conținut. Exemplu text: `texts/rugaciuni/rugaciunea_de_dimineata.txt`; exemplu audio: `audio/files/rugaciunea_de_dimineata.wav`.

## Stările unui material
- `draft` — text introdus, încă neverificat.
- `generated` — audio generat, încă neascultat/aprobat.
- `reviewed` — textul și audio au fost verificate.
- `approved` — materialul este verificat, are sursa/licența documentate și poate fi pregătit pentru distribuire.

## Reguli
- Fișierele text trebuie salvate în UTF-8; verificați diacriticele ă, â, î, ș, ț.
- Nu modificați textul unei înregistrări aprobate fără regenerarea și reverificarea audio.
- Respectați drepturile de autor și condițiile licențelor pentru texte și materiale audio.
- Fișierele generate local nu sunt considerate aprobate automat.
