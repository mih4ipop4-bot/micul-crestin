# Biblioteca de texte — Micul Creștin Ortodox

Textele sursă sunt păstrate în UTF-8. Fiecare material aprobat are un identificator stabil, un fișier text și, după generare și ascultare, un fișier audio asociat.

## Categorii

- `rugaciuni/` — rugăciuni și rânduieli de rugăciune.
- `povestiri/` — povestiri cu tematică creștină, pentru copii și familie.
- `cateheza/` — explicații și lecții despre credința și tradiția ortodoxă.
- `indrumari/` — îndrumări practice pentru viața creștină.
- `colinde/` — colinde și texte de sezon numai dacă avem drepturi de utilizare sau sunt în domeniul public.
- `sunete/` — efecte sonore; acestea au un flux separat de generarea vocii.

## Convenția de denumire

Folosiți nume simple, fără spații și fără diacritice în numele fișierelor. Păstrați diacriticele în conținut.

Exemplu: `rugaciuni/rugaciunea_de_dimineata.txt`

Fișierul audio asociat va păstra același identificator: `rugaciunea_de_dimineata.wav`.

## Metadate comune

Manifestul bibliotecii va conține câte un obiect pentru fiecare material:

```json
{
  "id": "rugaciunea_de_dimineata",
  "title": "Rugăciunea de dimineață",
  "category": "rugaciuni",
  "language": "ro-RO",
  "text_file": "rugaciuni/rugaciunea_de_dimineata.txt",
  "audio_file": "rugaciunea_de_dimineata.wav",
  "voice": "ro_RO-liana-medium",
  "audio_format": "wav",
  "sample_rate_hz": 22050,
  "channels": 1,
  "status": "draft",
  "source": "",
  "license": ""
}
```

Câmpurile `source` și `license` trebuie completate pentru fiecare material înainte de distribuire. Starea unui material poate fi `draft`, `generated`, `reviewed` sau `approved`. Numai materialele ascultate și verificate pot ajunge la `approved`.

## Reguli de validare

- Fișierele text trebuie salvate în UTF-8.
- Verificați diacriticele românești: ă, â, î, ș, ț.
- Nu modificați textul unei înregistrări aprobate fără regenerarea și reverificarea audio.
- Respectați drepturile de autor și condițiile licențelor pentru texte și materiale audio.
- Fișierele generate local se păstrează în directorul de ieșire și nu sunt considerate aprobate automat.
