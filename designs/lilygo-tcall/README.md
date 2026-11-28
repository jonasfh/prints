# LilyGo T-Call A7670 Monteringsplattform

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Parametrisk monteringsplattform for **LilyGo T-Call A7670** (ESP32 + A7670E LTE), beregnet for montering inni en større boks.

Kortet monteres med A7670E-modulen og trykk-knappene opp, og USB-C/SIM-holderen ned mot bunnplaten:
- **4 × styrepinner med fas:** Erstatter skruehull og passer presist i kortets `Ø3.00 mm` monteringshull.
- **4 × fjærende snap-klips:** Holder kortet trygt nede på pinnene, med `0.9 mm` fotavrunding i bunnen for økt styrke og `3.0 mm` gripefaner på toppen slik at kortet enkelt kan løsnes med fingrene.
- **4 × M3-festehull:** Plassert symmetrisk i bunnplaten for å skru plattformen fast i en ytterboks.
- **Hex-utsparing (honeycomb):** 13 sekskantede utsparinger i bunnplaten for lavere vekt og raskere 3D-printing.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `pcb_L` / `pcb_W` / `pcb_T` | `74.78` / `29.01` / `1.6 mm` | Kretskortets ytre mål og tykkelse |
| `standoff_H` | `6.0 mm` | Høyde under kretskortet (klaring for ESP32, SIM-holder og skruehoder) |
| `pcb_hole_D` / `pin_fit` | `3.0 mm` / `0.125 mm` | Hull i PCB og radiell klaring (`2.75 mm` pinnediameter) |
| `clip_T` / `clip_W` / `clip_hook` | `1.6` / `10.0` / `0.5 mm` | Tykkelse, bredde og låsehake på snap-klipsene |
| `clip_tab` | `3.0 mm` | Høyde på gripefane over låsehaken |
| `mount_hole_x` / `mount_hole_y` | `26.5` / `7.5 mm` | Plassering av de 4 M3-festehullene |
| `hex_flat` / `hex_rib` | `7.0` / `2.0 mm` | Størrelse og ribbetykkelse på honeycomb-utsparingen |

## Print-anbefalinger
- **Materiale:** PETG eller PLA (PETG anbefales hvis klipsene skal åpnes ofte)
- **Lagtykkelse:** 0.2 mm
- **Støtte (supports):** Nei (alle overheng på klips og pinner er designet støttefritt)
- **Vegger / fyll:** 4 perimetere (gir solide 1.6 mm klipsarmer), 20 % infill

## Filer og nedlasting
- **Siste release (STL / 3MF):** [lilygo-tcall-v0.0.2](https://github.com/jonasfh/prints/releases/tag/lilygo-tcall-v0.0.2)
- **Kildefil:** [`lilygo-tcall-a7670-box.sc`](lilygo-tcall-a7670-box.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)

## Bilder og referanser
Animert karusell av ferdig plattform, teknisk skisse og kretskort:

![Bildegalleri](images/gallery.webp)
