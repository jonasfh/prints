# LilyGo T-SIMA7670E R2 Monteringsplattform med lokk

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Parametrisk monteringsplattform og beskyttelseslokk for **LilyGo T-SIMA7670E R2** (ESP32-WROVER-E + SIMCom A7670E LTE + 18650-batteriholder).

### Bunnplate (`Holder`)
Kortet monteres med ESP32, A7670E-modulen og **Reset/Boot-knappene opp**, slik at **18650-batteriholderen** på undersiden får god plass mellom kretskortet og sokkelen på holderen:
- **4 × ovale hjørnefester med fas-pinner (`5.5 × 3.9 mm`, `20.0 mm` klaring):** Gir ekstra breddeklaring (`23.81 mm` mellom støttene) for 18650-batteriholder og ledninger/antenne under kortet, og erstatter skruehull med presise pinner for kortets `Ø3.20 mm` monteringshull.
- **4 × fjærende PCB-klips:** Plassert ved `x = ±40.0 mm` slik at de går klar av USB-C, Micro-USB, JST-batteriinngang, TF-kortleser og batteribryter. Har `0.9 mm` fotavrunding i bunnen for økt styrke og `3.0 mm` gripefaner på toppen for enkel løsning med fingrene.
- **2 × trykknapp-klips på kortsidene:** Fjærende klipsarm (`8.0 mm` bred) på minimal endeforlengelse (`ant_ext = 3.5 mm`) med rund `Ø7.5 mm` konisk trykknapp (45° fas hele veien) som klikker inn i lokket.
- **4 × M3-festehull:** Plassert symmetrisk i bunnplaten (`±44.0 mm × ±9.0 mm`) for å skru plattformen fast i en ytterboks.
- **Hex-utsparing (honeycomb):** 19 sekskantede utsparinger i bunnplaten for lavere vekt og raskere 3D-printing.

### Lokk (`Lid`)
- **Samme lengde som bunnplaten (`128.04 mm` ytre):** Omslutter hele bunnplaten og kortet med `33.0 mm` innvendig høyde (`35.0 mm` ytre).
- **USB-C-utsparing:** U-formet åpning (`16.0 × 28.5 mm` ved `X = +2.0 mm`) helt ned til underkanten slik at lokket kan tas av og på med USB-C-kabelen koblet i.
- **Runde låsehull (`Ø7.5 mm`):** Runt hull med `0.3 mm` 45° fas i begge kortveggene (`0.25 mm` radiell klaring mot knappen) — printer rent og uten support.
- **Lukket topp:** Ingen SIM-kortåpning — klem inn trykknappene og løft av lokket ved behov.
- **Print-klar eksport:** `Lid` roteres `180°` automatisk i `deploy.yml` slik at STL/3MF eksporteres ferdig orientert med toppen ned mot byggeplaten.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `pcb_L` / `pcb_W` / `pcb_T` | `110.54` / `32.89` / `1.6 mm` | Kretskortets ytre mål og tykkelse |
| `standoff_H` | `20.0 mm` | Høyde under kretskortet (klaring for 18650-batteriholder mellom kort og sokkel) |
| `standoff_L` / `standoff_W` | `5.5` / `3.9 mm` | Ovale hjørnefester (lengde langs X, smal bredde langs Y) |
| `ant_ext` | `3.5 mm` | Minimal endeforlengelse på hver side for trykknapp-klips |
| `pcb_hole_D` / `pin_fit` | `3.2 mm` / `0.125 mm` | Hull i PCB og radiell klaring (`2.95 mm` pinnediameter; `0.05 mm` / `3.10 mm` i release) |
| `clip_T` / `clip_W` / `clip_hook` | `1.8` / `10.0` / `0.5 mm` | Tykkelse, bredde og låsehake på snap-klipsene |
| `clip_tab` / `clip_x_offset` | `3.0` / `40.0 mm` | Høyde på gripefane og X-plassering av klipsene fra senter |
| `mount_hole_x` / `mount_hole_y` | `44.0` / `9.0 mm` | Plassering av de 4 M3-festehullene i bunnplaten |
| `hex_flat` / `hex_rib` | `7.0` / `2.0 mm` | Størrelse og ribbetykkelse på honeycomb-utsparingen |
| `lid_inner_H` / `lid_wall` | `33.0` / `2.0 mm` | Innvendig høyde og veggtykkelse på lokket |
| `lid_usbc_W` / `lid_usbc_H` | `16.0` / `28.5 mm` | Bredde og høyde på U-utsparing for USB-C (`lid_usbc_x = 2.0 mm`) |

## Print-anbefalinger
- **Materiale:** PETG eller PLA (PETG anbefales hvis klipsene skal åpnes ofte)
- **Lagtykkelse:** 0.2 mm
- **Orientering:** `Holder` printes rett vei opp (`Z = 0` på byggeplaten). `Lid` eksporteres ferdig snudd `180°` med toppen ned mot byggeplaten.
- **Støtte (supports):** Nei (alle overheng på klips, pinner og runde låsehull er designet støttefritt)
- **Vegger / fyll:** 4 perimetere (gir solide 1.8 mm klipsarmer), 20 % infill

## Filer og nedlasting
- **Siste release (STL / 3MF):** [lilygo-t-sima7670e-v0.0.2](https://github.com/jonasfh/prints/releases/tag/lilygo-t-sima7670e-v0.0.2)
- **Kildefil:** [`lilygo-t-sima7670e-holder.sc`](lilygo-t-sima7670e-holder.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)

## Bilder og referanser
Animert karusell av ferdig plattform, teknisk skisse og kretskort:

![Bildegalleri](images/gallery.webp)
