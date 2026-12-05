# Telia TV-boks hyllefeste (side- og klikkbrakett)

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Parametrisk festebrakett i **én del** (`Telia_TV_Bracket`) for **Telia TV-boks** (`119.5 × 119.5 × 25.0 mm`), designet for å henge boksen flatt opp mot undersiden («taket») i en lav hylle uten å blokkere kabler bak eller foran:

- **To topp-kryssbjelker** (`3 mm` tykke opp mot hylletaket) holder høyre og venstre side sammen i eksakt avstand (`120 mm`), slik at monteringen blir superenkel.
- **To bunnstøtter mellom leppene** (`8 × 3 mm` tverrstag helt bakerst ved `Y = 108–116 mm` og foran portåpningen ved `Y = 26–34 mm`) binder leppene sammen i bunnplanet så sideveggene ikke sprer seg under vekten av boksen. Støttene ligger i bunn under boksens høyde, så boksen fortsatt kan skyves rett inn forfra.
- **Helt symmetrisk (venstre = høyre):** Kan monteres inntil enten høyre eller venstre sidevegg. Begge sider har **6 mm bred 45° glideskinne** i hele lengden (`116 mm`) og en **62 × 24,5 mm portåpning** (`Y = 36–98 mm`) for fri tilgang til USB og Micro SD.
- **Skruefester i hylletaket (begge sider):** **2 + 2 stk 4 mm senkehodehull** ytterst i forkant (`Y = 9 mm` og `19 mm`) for å skru rett opp i hylletaket.
- **Skrueforsenkninger mot sidevegg (begge sider):** **2 + 2 stk ikke-gjennomgående 90° forsenkninger** (`4,0 mm` diameter / `0,8 mm` dybde i `2,5 mm` vegg, `Y = 18 mm` og `107 mm`, midt på boksens høyde), slik at du selv kan bore gjennom på den siden som står mot hyllevegget mens den andre siden forblir helt glatt utvendig.
- **Hjørneforsterkninger mellom tak og vegg:** **4 + 4 stk 45° forsterkningstrekanter** (`3 × 3 mm`, `3 mm` brede) langs hjørnet mellom toppflensen og sideveggene (ved forkant, fremre kryssbjelke, bakre portkant og bakkant) som stiver av veggene uten ekstra støtte ved 3D-printing.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `box_w` | `119.5 mm` | Bredde/lengde på Telia TV-boksen |
| `box_h` | `25.0 mm` | Høyde/tykkelse på Telia TV-boksen |
| `clearance_x` | `1.0 mm` | Sideveis pasningsklaring |
| `clearance_z` | `1.0 mm` | Vertikal pasningsklaring |
| `top_plate` | `2.4 mm` | Tykkelse på toppflens mot hylletaket |
| `wall_r` | `2.5 mm` | Veggtykkelse på høyre brakett |
| `wall_l` | `2.5 mm` | Veggtykkelse på venstre side (speilet med `wall_r`) |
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

## Print-anbefalinger
- **Orientering:** Printes opp-ned med toppflensen flatt på byggeplaten (`Z = 0`, slik modellen er lagret).
- **Materiale:** PETG eller PLA (PETG gir litt seigere fleks i venstre klikkarm, men PLA fungerer også fint).
- **Lagtykkelse:** 0.24–0.28 mm (rask print, 45° overheng klarer seg fint)
- **Støtte (supports):** Ingen (de to bunnstøttene printes som rette ~110 mm broer/bridges øverst når delen ligger opp-ned; god kjøling anbefales).
- **Vegger / infill:** 3–4 vegger, 20–30 % infill.

## Filer og nedlasting
- **Siste release (STL / 3MF):** [telia-tv-bracket-v1.0.3](https://github.com/jonasfh/prints/releases/tag/telia-tv-bracket-v1.0.3)
- **Kildefil:** [`telia-tv-bracket.sc`](telia-tv-bracket.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)
