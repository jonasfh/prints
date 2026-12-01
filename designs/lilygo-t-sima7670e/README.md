# LilyGo T-SIMA7670E R2 Monteringsplattform

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Parametrisk monteringsplattform for **LilyGo T-SIMA7670E R2** (ESP32-WROVER-E + SIMCom A7670E LTE + 18650-batteriholder), beregnet for montering inni en større boks.

Kortet monteres med ESP32, A7670E-modulen og **Reset/Boot-knappene opp**, slik at **18650-batteriholderen** på undersiden får god plass mellom kretskortet og sokkelen på holderen:
- **4 × høye styrepinner med fas (`20.0 mm` klaring):** Gir plass til 18650-batteriholder og batteri under kortet, og erstatter skruehull med presise pinner for kortets `Ø3.20 mm` monteringshull.
- **4 × fjærende snap-klips:** Plassert ved `x = ±40.0 mm` slik at de går klar av USB-C, Micro-USB, JST-batteriinngang, TF-kortleser og batteribryter. Har `0.9 mm` fotavrunding i bunnen for økt styrke og `3.0 mm` gripefaner på toppen for enkel løsning med fingrene.
- **4 × M3-festehull:** Plassert symmetrisk i bunnplaten (`±44.0 mm × ±9.0 mm`) for å skru plattformen fast i en ytterboks.
- **Hex-utsparing (honeycomb):** 19 sekskantede utsparinger i bunnplaten for lavere vekt og raskere 3D-printing.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `pcb_L` / `pcb_W` / `pcb_T` | `110.54` / `32.89` / `1.6 mm` | Kretskortets ytre mål og tykkelse |
| `standoff_H` | `20.0 mm` | Høyde under kretskortet (klaring for 18650-batteriholder mellom kort og sokkel) |
| `pcb_hole_D` / `pin_fit` | `3.2 mm` / `0.125 mm` | Hull i PCB og radiell klaring (`2.95 mm` pinnediameter; `0.05 mm` / `3.10 mm` i release) |
| `clip_T` / `clip_W` / `clip_hook` | `1.8` / `10.0` / `0.5 mm` | Tykkelse, bredde og låsehake på snap-klipsene |
| `clip_tab` / `clip_x_offset` | `3.0` / `40.0 mm` | Høyde på gripefane og X-plassering av klipsene fra senter |
| `mount_hole_x` / `mount_hole_y` | `44.0` / `9.0 mm` | Plassering av de 4 M3-festehullene i bunnplaten |
| `hex_flat` / `hex_rib` | `7.0` / `2.0 mm` | Størrelse og ribbetykkelse på honeycomb-utsparingen |

## Print-anbefalinger
- **Materiale:** PETG eller PLA (PETG anbefales hvis klipsene skal åpnes ofte)
- **Lagtykkelse:** 0.2 mm
- **Støtte (supports):** Nei (alle overheng på klips og pinner er designet støttefritt)
- **Vegger / fyll:** 4 perimetere (gir solide 1.8 mm klipsarmer), 20 % infill

## Filer og nedlasting
- **Siste release (STL / 3MF):** [lilygo-t-sima7670e-v0.0.1](https://github.com/jonasfh/prints/releases/tag/lilygo-t-sima7670e-v0.0.1)
- **Kildefil:** [`lilygo-t-sima7670e-holder.sc`](lilygo-t-sima7670e-holder.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)

## Bilder og referanser
Animert karusell av ferdig plattform, teknisk skisse og kretskort:

![Bildegalleri](images/gallery.webp)
