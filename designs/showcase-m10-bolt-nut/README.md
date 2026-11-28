# Showcase: M10 Skrue og Mutter (Test/Showcase)

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Test- og showcase-design av en parametrisk **M10-skrue og mutter** laget for pålitelig FDM 3D-printing uten støtte (supports) og med automatisk CLI-slicing via CuraEngine.

Gjengene er konstruert med **45° flankevinkel** og avkortet topp, slik at overhenget holder seg innenfor 45° og ikke renner under printing. Mutteren har parametrisk klaring (`clearance = 0.25 mm` radielt og aksielt), og skruetoppen har en avfasing for enkel entring.

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `thread_d` | `10 mm` | Nominell utvendig gjengediameter (M10) |
| `pitch` | `1.5 mm` | Gjengestigning |
| `bolt_len` | `24 mm` | Lengde på gjenget stamme |
| `head_h` | `6.4 mm` | Høyde på sekskanthode |
| `hex_af` | `17 mm` | Nøkkelvidde (across flats) for skruehode og mutter |
| `nut_h` | `9 mm` | Høyde på sekskantmutter |
| `clearance` | `0.25 mm` | Radiell og aksiell printeklaring mellom skrue og mutter |
| `thread_depth` | `0.65 mm` | Gjengedybde (45° flanker) |
| `nut_offset_x` | `26 mm` | X-plassering av mutteren ved siden av skruen |

## Print-anbefalinger
- **Materiale:** PLA / PETG
- **Lagtykkelse:** 0.15 mm (for rene gjenger)
- **Støtte (supports):** Nei (45° gjengeflanker og flat bunn på `Z = 0`)
- **Adhesion:** Brim
- **Fyll (infill):** 40 %

## Filer og nedlasting
- **Siste release (STL / 3MF / G-code):** [showcase-m10-bolt-nut-v0.0.1](https://github.com/jonasfh/prints/releases/tag/showcase-m10-bolt-nut-v0.0.1)
- **Kildefil:** [`showcase-m10-bolt-nut.sc`](showcase-m10-bolt-nut.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)
