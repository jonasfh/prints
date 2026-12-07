# Telia TV-boks hyllefeste (side- og klikkbrakett)

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Parametrisk festebrakett i **6 flate deler uten behov for support** (`Right_Rail`, `Left_Rail`, 2× `Top_Crossbar` og 2× `Bottom_Clip_Bar`) for **Telia TV-boks** (`119.5 × 119.5 × 25.0 mm`), designet for å henge boksen flatt opp mot undersiden («taket») i en lav hylle uten å blokkere kabler bak eller foran:

- **To sideskinner (`Right_Rail` / `Left_Rail`):** Printes **liggende flatt på yttersiden av sideveggen** (`4,0 mm` veggtykkelse). Dette gir null 90°-overheng og gjør sideveggene langt sterkere enn vertikal lagdeling.
- **To topp-kryssbjelker med rett svalehale (`Top_Crossbar_Front` / `Top_Crossbar_Rear`):** Rette `10,0 mm` dype svalehaler med stram pasning (`0,15 mm` klaring per side, uten Z-skråning) som settes rett inn i lommene i toppflensen og kan limes med superlim eller epoxy. Printes flatt på byggeplaten (`rotate: [180, 0, 0]`) med 0 % support og full `2,4 mm` massiv tykkelse.
- **To U-klips bunnstag (`Bottom_Clip_Bar_Front` / `Bottom_Clip_Bar_Rear`):** Griper rundt utsiden av sideveggene i bunnplanet med **45° skråskjærte låseknotter** (`2,0 mm` utstikk, `3,0 mm` høye) som klikker inn i rektangulære spor (`2,5 mm` dype) i sideveggene – helt uten support ved 3D-printing, og hindrer veggene i å sprike uten å ta plass inne i boksens høyde.
- **Helt symmetrisk (venstre = høyre):** Kan monteres inntil enten høyre eller venstre sidevegg. Begge sider har **45° glideskinne** i hele lengden (`116 mm`) og en **62 × 24,5 mm portåpning** (`Y = 36–98 mm`) for fri tilgang til USB og Micro SD.
- **Skruefester i hylletaket (begge sider):** **2 + 2 stk 4 mm senkehodehull** ytterst i forkant (`Y = 9 mm` og `19 mm`) for å skru rett opp i hylletaket.
- **Skruefester mot sidevegg (begge sider):** **2 + 2 stk gjennomgående 4,2 mm skruehull med 90° forsenkning** (`8,4 mm` forsenkning fra innsiden i `4,0 mm` vegg, `Y = 18 mm` og `107 mm`, midt på boksens høyde), klare for 4 mm treskruer uten oppboring.
- **Hjørneforsterkninger mellom tak og vegg:** **4 + 4 stk 45° forsterkningstrekanter** mellom toppflensen og sideveggene.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `box_w` | `119.5 mm` | Bredde/lengde på Telia TV-boksen |
| `box_h` | `25.0 mm` | Høyde/tykkelse på Telia TV-boksen |
| `clearance_x` | `1.0 mm` | Sideveis pasningsklaring |
| `clearance_z` | `1.0 mm` | Vertikal pasningsklaring |
| `top_plate` | `2.4 mm` | Tykkelse på toppflens mot hylletaket |
| `wall_r` | `4.0 mm` | Veggtykkelse på høyre brakett |
| `wall_l` | `4.0 mm` | Veggtykkelse på venstre side (speilet med `wall_r`) |
| `right_len` | `116.0 mm` | Lengde på høyre brakett |
| `left_len` | `116.0 mm` | Lengde på venstre brakett (med 62 mm portåpning i midten) |
| `right_lip` | `6.0 mm` | Innvendig bredde på bæreleppene (gjelder begge sider; `left_lip = right_lip`) |
| `screw_d` | `4.2 mm` | Klaring for 4 mm treskruer |
| `csk_d` | `8.4 mm` | Forsenkning (90°) for skruehode |
| `gusset_size` | `3.0 mm` | Lengde på 45° hjørneforsterkning mellom tak og vegg |
| `gusset_thick` | `3.0 mm` | Bredde (Y) på hjørneforsterkningene |
| `bottom_bar_w` | `8.0 mm` | Bredde (Y) på bunnstøttene mellom leppene |
| `bottom_bar_thick` | `3.0 mm` | Tykkelse (Z) på bunnstøttene mellom leppene |
| `bottom_bar_front_y` | `26.0 mm` | Y-posisjon for fremre bunnstøtte |
| `dovetail_depth` | `10.0 mm` | Dybde på svalehalefestet i toppflensen |
| `dovetail_clearance` | `0.15 mm` | Pasningsklaring per side for svalehale (lim-/presspasning) |

## Print-anbefalinger
- **Orientering:** Alle 6 deler printes **flatt** (se `rotate` i [`deploy.yml`](deploy.yml)): `Right_Rail` og `Left_Rail` legges flatt på yttersiden av sideveggen, `Top_Crossbar` flatt på `Z = 0`, og `Bottom_Clip_Bar` på siden.
- **Materiale:** PLA eller PETG.
- **Lagtykkelse:** 0.20 mm (gir sterk lagbinding; **~4 t 16 min** totalt for alle 6 deler på Ultimaker 2+ med 0.4 mm dyse).
- **Støtte (supports):** Ingen (0 % support).
- **Vegger / infill:** 5 vegger (gjør 4,0 mm sidevegger helt massive), 30 % gyroid infill, 1.0 mm topp/bunn.

## Filer og nedlasting
- **Siste release (STL / 3MF):** [telia-tv-bracket-v1.0.6](https://github.com/jonasfh/prints/releases/tag/telia-tv-bracket-v1.0.6)
- **Kildefil:** [`telia-tv-bracket.sc`](telia-tv-bracket.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)
