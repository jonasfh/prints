# Motor Sleeve (Johnson 9.9Hp)

![Forhåndsvisning](images/preview.png)

## Beskrivelse
Todelt hylse med sammenlåsende fingre og kulelåser for en gammel **Johnson 9.9Hp utenbordsmotor fra 90-tallet**.

Designet er parametrisk slik at indre diameter (`ID`) enkelt kan tilpasses ulike akslinger/rør via [`deploy.yml`](deploy.yml) (`12 mm`, `13 mm`, `14 mm` og `15 mm` varianter bygges automatisk).

## Parametre
| Parameter | Standardverdi | Beskrivelse |
| --- | --- | --- |
| `ID` | `12–15 mm` | Indre diameter på hylsen (konfigurert per variant i `deploy.yml`) |
| `detent_height` | `0.3 mm` | Hvor langt låsekulen (`Detent_Dimple`) stikker opp over fingerflaten |
| `bump_offset` | `0.1 mm` | Hvor mye dypere `Detent_Bump` sitter sammenlignet med `Detent_Dimple` (klaring) |

## Print-anbefalinger
- **Materiale:** PETG, ASA eller Nylon (bør tåle fukt og utendørs bruk på båtmotor)
- **Lagtykkelse:** 0.16–0.20 mm (for presis pasning i fingre og kulelåser)
- **Støtte (supports):** Ja (eksporteres liggende på ryggen slik at støtte kun trengs på utsiden av røret, mens fingrene printes vertikalt uten støtte)
- **Fyll (infill):** 30–50 % (mekanisk belastet del)

## Filer og nedlasting
- **Siste release (STL / 3MF):** [motor-sleeve-v0.0.7](https://github.com/jonasfh/prints/releases/tag/motor-sleeve-v0.0.7)
- **Kildefil:** [`motor-sleeve.sc`](motor-sleeve.sc)
- **Deploy-manifest:** [`deploy.yml`](deploy.yml)
