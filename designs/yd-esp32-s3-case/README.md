# YD-ESP32-S3 Snap-Fit Case (Doorman-kontroller)

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Kompakt, parametrisk todelt snap-fit-kabinett for **YD-ESP32-S3 (N16R8)** uten loddede pinheaders (`70,79 × 39,74 × 10,60 mm` ytre mål), tilpasset bruk som Doorman-kontroller med tydelig status-LED, tilgjengelige knapper og dobbel USB-C.

### Bunn (`Base`)
- **Flat underside (`1,6 mm`):** Beregnet for enkel montering med dobbeltsidig teip (ingen utstikkende festeører).
- **Støtteskinner og antenneklaring:** Kretskortet hviler langs ytterkantene med `1,6 mm` klaring under kortet og full `6,24 mm` lengdeklaring for PCB-antennen.
- **2 × trykknapp-klips på langsidene:** Fjærende klipsarmer (`8,0 mm` brede) med runde `Ø6,5 mm` koniske trykknapper (`45°` fas) i samme stil som `lilygo-tcall` — klem inn på langsidene for å løfte lokket rett av uten å komme i konflikt med USB-C-portene.

### Lokk (`Lid`)
- **Dobbel USB-C-utsparing:** To U-formede åpninger (`11,5 × 8,8 mm` ved `Y = ±7,05 mm`) helt ned til bunnkanten slik at lokket kan tas av og på med kablene koblet i.
- **Tydelig RGB-LED-vindu med lysskjerm:** `Ø5,8 mm` åpning med `0,6 mm` `45°` fas rett over WS2812 RGB-LED-en (`20,5 mm` fra bunnkant, `Y = +5,49 mm`), kombinert med en `1,0 mm` sylindrisk **skjermkant** (`2,4 mm` ned mot kortet til `Z = 6,6 mm`) som skjermer bort strølys fra nærliggende status-LED-er.
- **Integrerte trykk-klaffer (living hinges) med merking:** To `4,6 mm` brede fjærende klaffer med `1,4 mm` godstykkelse og `Ø3,0 mm` innvendige trykktapper rett over **BOOT** (`27,4 mm` fra bunnkant, `Y = -5,52 mm`) og **RST** (`34,9 mm` fra bunnkant, `Y = -6,08 mm`) for enkel BLE-provisjonering uten verktøy. Tydelig nedsenket (`0,4 mm`) **`BOOT`**- og **`RST`**-merking på nedsiden/oversiden av respektive klaff (`Y = -8,5 mm`).
- **Tynn antennesone (`0,8 mm`):** Innvendig utsparing i taket over PCB-antennen for minimal signaldemping.
- **Innvendige hold-down-ribber:** Fire små ribber holder kretskortet stabilt på plass uten skruer.
- **Print-klar eksport:** `Lid` roteres `180°` automatisk i `deploy.yml` slik at STL/3MF eksporteres ferdig orientert med toppen ned mot byggeplaten.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `pcb_L` / `pcb_W` / `pcb_T` | `57.15` / `27.94` / `1.6 mm` | Kretskortets PCB-mål og tykkelse |
| `pcb_ant_ext` | `6.24 mm` | Utstikk for PCB-antenne (totallengde `63,39 mm`) |
| `fit_clr` | `0.25 mm` | Radiell/sideveis passformklaring |
| `base_floor` / `under_clr` | `1.6` / `1.6 mm` | Bunnplatetykkelse og klaring under PCB |
| `wall_T` / `lid_inner_H` | `1.6` / `9.0 mm` | Veggtykkelse og innvendig høyde på lokket |
| `clip_W` / `clip_T` / `clip_gap` | `8.0` / `1.6` / `0.6 mm` | Bredde, tykkelse og friklaring på snap-klipsene |
| `btn_D` / `btn_H` / `btn_z` | `6.5` / `1.85` / `5.0 mm` | Diameter, utstikk og høydeplassering for trykknapper |
| `usbc_y` / `usbc_W` / `usbc_H` | `7.05` / `11.5` / `8.8 mm` | Senteravstand, bredde og høyde på USB-C-utsparinger |
| `led_x_usb` / `led_y` / `led_win_D` | `20.5` / `5.49` / `5.8 mm` | Plassering og diameter på RGB-LED-vindu |
| `led_shield_wall` / `led_shield_drop` | `1.0` / `2.4 mm` | Veggtykkelse og høyde ned mot PCB på RGB-lysskjermen |
| `boot_x_usb` / `boot_y` | `27.4` / `-5.52 mm` | Senterplassering for BOOT-knapp |
| `rst_x_usb` / `rst_y` | `34.9` / `-6.08 mm` | Senterplassering for RST-knapp |
| `ant_wall_T` | `0.8 mm` | Gjenværende veggtykkelse over PCB-antenne |

## Print-anbefalinger
- **Materiale:** PETG (anbefales for holdbare trykk-klaffer og snap-fit) eller PLA
- **Lagtykkelse:** 0.2 mm
- **Orientering:** `Base` printes rett vei opp (`Z = 0` på byggeplaten). `Lid` eksporteres ferdig snudd `180°` med toppen ned mot byggeplaten.
- **Støtte (supports):** Nei (alle overheng, koniske knapper, fas og trykk-klaffer er designet støttefritt)
- **Vegger / fyll:** 4 perimetere, 20 % infill

## Filer og nedlasting
- **Siste release (STL / 3MF):** [yd-esp32-s3-case-v0.0.2](https://github.com/jonasfh/prints/releases/tag/yd-esp32-s3-case-v0.0.2)
- **Kildefil:** [`yd-esp32-s3-case.sc`](yd-esp32-s3-case.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)

## Bilder og referanser
Animert karusell av kabinettet og YD-ESP32-S3-kortet:

![Bildegalleri](images/gallery.webp)
