# LilyGo T-Call A7670 Monteringsplattform med lokk

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Parametrisk monteringsplattform og beskyttelseslokk for **LilyGo T-Call A7670** (ESP32 + A7670E LTE), beregnet for montering både frittstående og inni en større boks.

### Bunnplate (`Box`)
Kortet monteres med A7670E-modulen og trykk-knappene opp, og USB-C/SIM-holderen ned mot bunnplaten:
- **4 × ovale hjørnefester med fas-pinner (`5.5 × 3.9 mm`, `7.5 mm` høyde):** Gir ekstra bredde- og høydeklaring (`20.94 mm` mellom støttene) for flat FPC-antenne under kortet uten å komme i konflikt med USB-C-porten, og erstatter skruehull med presise pinner for kortets `Ø3.00 mm` monteringshull.
- **Forlenget bunnplate (`ant_ext = 10.0 mm`):** Bunnplaten har `10 mm` ekstra lengde i begge ender slik at antennen hviler stødig på platen og lokket har en solid endekant å låse mot.
- **4 × fjærende PCB-klips:** Holder kortet trygt nede på pinnene, med `0.9 mm` fotavrunding i bunnen for økt styrke og `3.0 mm` gripefaner på toppen slik at kortet enkelt kan løsnes med fingrene.
- **2 × trykknapp-klips på kortsidene:** Fjærende klipsarm (`8.0 mm` bred) i begge ender med rund `Ø7.5 mm` konisk trykknapp (45° fas hele veien) som klikker inn i de runde `Ø7.5 mm`-hullene på lokket (`0.25 mm` radiell klaring) — klem inn med tommel og pekefinger for å løfte lokket rett av.
- **4 × M3-festehull:** Plassert symmetrisk i bunnplaten for å skru plattformen fast i en ytterboks.
- **Hex-utsparing (honeycomb):** 13 sekskantede utsparinger i bunnplaten for lavere vekt og raskere 3D-printing.

### Lokk (`Lid`)
- **Samme lengde som bunnplaten (`104.88 mm` ytre):** Gir `10 mm` ekstra beskyttet plass i begge ender til den flate FPC-antennen og coax-kabelen.
- **USB-C-utsparing:** U-formet åpning (`14.0 × 12.5 mm`) helt ned til underkanten slik at lokket kan tas av og på med USB-C-kabelen koblet i.
- **Runde låsehull (`Ø7.5 mm`):** Runt hull med `0.3 mm` 45° fas i begge kortveggene der bunnplatens runde trykknapper klikker inn — printer rent og uten support.
- **Lukket topp:** Ingen SIM-kortåpning — klem inn endeklipsene og løft av lokket ved behov.
- **Print-klar eksport:** `Lid` roteres `180°` automatisk i `deploy.yml` slik at STL/3MF eksporteres ferdig orientert med toppen ned mot byggeplaten.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `pcb_L` / `pcb_W` / `pcb_T` | `74.78` / `29.01` / `1.6 mm` | Kretskortets ytre mål og tykkelse |
| `standoff_H` | `7.5 mm` | Høyde under kretskortet (klaring for ESP32, SIM-holder og flat antenne) |
| `standoff_L` / `standoff_W` | `5.5` / `3.9 mm` | Ovale hjørnefester (samme X-bredde som original for USB-C-klaring, smal i Y for antenne) |
| `ant_ext` | `10.0 mm` | Ekstra lengde på hver side av bunnplate og lokk for antenne |
| `pcb_hole_D` / `pin_fit` | `3.0 mm` / `0.125 mm` | Hull i PCB og radiell klaring (`2.75 mm` pinnediameter) |
| `clip_T` / `clip_W` / `clip_hook` | `1.6` / `10.0` / `0.5 mm` | Tykkelse, bredde og låsehake på snap-klipsene |
| `clip_tab` | `3.0 mm` | Høyde på gripefane over låsehaken |
| `mount_hole_x` / `mount_hole_y` | `26.5` / `7.5 mm` | Plassering av de 4 M3-festehullene |
| `hex_flat` / `hex_rib` | `7.0` / `2.0 mm` | Størrelse og ribbetykkelse på honeycomb-utsparingen |
| `lid_inner_H` / `lid_wall` | `19.0` / `2.0 mm` | Innvendig høyde og veggtykkelse på lokket |
| `lid_usbc_W` / `lid_usbc_H` | `14.0` / `12.5 mm` | Bredde og høyde på U-utsparing for USB-C |

## Print-anbefalinger
- **Materiale:** PETG eller PLA (PETG anbefales hvis klipsene skal åpnes ofte)
- **Lagtykkelse:** 0.2 mm
- **Orientering:** `Box` printes rett vei opp (`Z = 0` på byggeplaten). `Lid` snus **opp-ned** (`180°` i sliceren) med toppen på byggeplaten.
- **Støtte (supports):** Nei (alle overheng på klips, pinner og snap-detents er designet støttefritt)
- **Vegger / fyll:** 4 perimetere (gir solide klipsarmer og lokkvegger), 20 % infill

## Filer og nedlasting
- **Siste release (STL / 3MF):** [lilygo-tcall-v0.0.3](https://github.com/jonasfh/prints/releases/tag/lilygo-tcall-v0.0.3)
- **Kildefil:** [`lilygo-tcall-a7670-box.sc`](lilygo-tcall-a7670-box.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)

## Bilder og referanser
Animert karusell av ferdig plattform, teknisk skisse og kretskort:

![Bildegalleri](images/gallery.webp)
