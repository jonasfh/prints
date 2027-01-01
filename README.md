# Prints

Samling av parametriske 3D-modeller og deler laget med **SolidCraft** for 3D-printing, inkludert automatisert eksport og release-bygging via GitHub Actions.

## Design i repoet

| Miniatyrbilde | Design | Beskrivelse | Kildefil | Dok. | Konfig | Siste release |
| --- | --- | --- | --- | --- | --- | --- |
| <img src="designs/motor-sleeve/images/preview.png" width="96" alt="motor-sleeve"> | `motor-sleeve` | Todelt hylse med sammenlåsende fingre og kulelåser for gammel Johnson 9.9Hp utenbordsmotor (90-tallet) | [`motor-sleeve.sc`](designs/motor-sleeve/motor-sleeve.sc) | [`README.md`](designs/motor-sleeve/README.md) | [`deploy.yml`](designs/motor-sleeve/deploy.yml) | [`v0.0.8`](https://github.com/jonasfh/prints/releases/tag/motor-sleeve-v0.0.8) |
| <img src="designs/lilygo-tcall/images/preview.png" width="96" alt="lilygo-tcall"> | `lilygo-tcall` | Monteringsplattform og snap-fit-lokk for LilyGo T-Call A7670 med ovale hjørnefester, antenneplass, USB-C-åpning og hex-utsparing | [`lilygo-tcall-a7670-box.sc`](designs/lilygo-tcall/lilygo-tcall-a7670-box.sc) | [`README.md`](designs/lilygo-tcall/README.md) | [`deploy.yml`](designs/lilygo-tcall/deploy.yml) | [`v0.0.3`](https://github.com/jonasfh/prints/releases/tag/lilygo-tcall-v0.0.3) |
| <img src="designs/lilygo-t-sima7670e/images/preview.png" width="96" alt="lilygo-t-sima7670e"> | `lilygo-t-sima7670e` | Monteringsplattform og trykknapp-lokk for LilyGo T-SIMA7670E R2 med 20 mm klaring for 18650-batteriholder, ovale hjørnefester, USB-C-åpning og hex-utsparing | [`lilygo-t-sima7670e-holder.sc`](designs/lilygo-t-sima7670e/lilygo-t-sima7670e-holder.sc) | [`README.md`](designs/lilygo-t-sima7670e/README.md) | [`deploy.yml`](designs/lilygo-t-sima7670e/deploy.yml) | [`v0.0.2`](https://github.com/jonasfh/prints/releases/tag/lilygo-t-sima7670e-v0.0.2) |
| <img src="designs/showcase-m10-bolt-nut/images/preview.png" width="96" alt="showcase-m10-bolt-nut"> | `showcase-m10-bolt-nut` | Test/showcase-design: parametrisk M10 skrue og mutter med 45° printbare gjenger, klaring og automatisk Cura-slicing | [`showcase-m10-bolt-nut.sc`](designs/showcase-m10-bolt-nut/showcase-m10-bolt-nut.sc) | [`README.md`](designs/showcase-m10-bolt-nut/README.md) | [`deploy.yml`](designs/showcase-m10-bolt-nut/deploy.yml) | [`v0.0.1`](https://github.com/jonasfh/prints/releases/tag/showcase-m10-bolt-nut-v0.0.1) |
| <img src="designs/telia-tv-bracket/images/preview.png" width="96" alt="telia-tv-bracket"> | `telia-tv-bracket` | Side- og klikkbrakett i én del (med to kryssbjelker) for å henge Telia TV-boks (`119.5 × 119.5 × 25 mm`) oppunder lav hylle | [`telia-tv-bracket.sc`](designs/telia-tv-bracket/telia-tv-bracket.sc) | [`README.md`](designs/telia-tv-bracket/README.md) | [`deploy.yml`](designs/telia-tv-bracket/deploy.yml) | [`v1.0.6`](https://github.com/jonasfh/prints/releases/tag/telia-tv-bracket-v1.0.6) |
| <img src="designs/yd-esp32-s3-case/images/preview.png" width="96" alt="yd-esp32-s3-case"> | `yd-esp32-s3-case` | Kompakt todelt snap-fit-kabinett for YD-ESP32-S3 (uten pinheaders) med trykknapp-klips, dobbel USB-C, RGB-LED-vindu og trykk-klaffer for BOOT/RST | [`yd-esp32-s3-case.sc`](designs/yd-esp32-s3-case/yd-esp32-s3-case.sc) | [`README.md`](designs/yd-esp32-s3-case/README.md) | [`deploy.yml`](designs/yd-esp32-s3-case/deploy.yml) | [`v0.0.2`](https://github.com/jonasfh/prints/releases/tag/yd-esp32-s3-case-v0.0.2) |

---

## Mappestruktur

```text
.
├── .github/
│   ├── schemas/deploy.schema.json       # JSON Schema for validering av deploy.yml
│   ├── scripts/
│   │   ├── build_designs.py             # Byggeskript som kjører solidcraft-cli
│   │   ├── slice_designs.py             # CLI-slicing til G-code med CuraEngine
│   │   ├── check_design_docs.py         # PR-sjekk av README.md og oppdaterte bilder
│   │   ├── check_version_bump.py        # PR-sjekk av SemVer-bump i deploy.yml
│   │   └── make_gallery.py              # Lager animert .webp-karusell av bilder
│   ├── slicer/
│   │   └── printers.yml                 # Ferdigdefinerte printer-presets (Ultimaker 2+ m.fl.)
│   ├── templates/DESIGN_README.md       # Felles README-mal for alle design
│   └── workflows/deploy-designs.yml     # GitHub Action for PR-artefakter og Releases
├── designs/
│   └── <prosjektnavn>/
│       ├── images/
│       │   ├── preview.png              # Hovedbilde av 3D-designet
│       │   └── gallery.webp             # Valgfri animert bildekarusell
│       ├── <del>.sc                     # Parametrisk kildefil i SolidCraft
│       ├── README.md                    # Dokumentasjon basert på DESIGN_README.md
│       └── deploy.yml                   # Deklarativ eksport- og versjonskonfigurasjon
├── AGENTS.md                            # Instruksjoner for AI-agenter (SolidCraft MCP)
├── LICENSE                              # CC0 1.0 Universal
└── README.md
```

---

## Automatisk eksport og release (`deploy.yml`)

Hver designmappe under `designs/` kan inneholde en `deploy.yml`-fil som beskriver hvilke kropper, parameter-overstyringer og filformater som skal eksporteres.

### Eksempel (`designs/motor-sleeve/deploy.yml`)

```yaml
# yaml-language-server: $schema=../../.github/schemas/deploy.schema.json
name: motor-sleeve
version: 0.0.1
source: motor-sleeve.sc
formats:
  - stl
  - 3mf
pieces:
  - body: Half_A
    label: inner_diameter_14mm
    params:
      ID: 14 mm
  - body: Half_A
    label: inner_diameter_15mm
    params:
      ID: 15 mm
```

- **Validering:** Strukturen valideres mot [`.github/schemas/deploy.schema.json`](.github/schemas/deploy.schema.json) både i editor (via `yaml-language-server`-kommentaren) og automatisk når `build_designs.py` kjøres.
- **Pull Request:** Endrede design bygges automatisk i GitHub Actions og lastes opp som **Workflow Artifacts** (`design-exports`).
- **Merge til `main`:** Endrede design publiseres som en **GitHub Release** med tag `<name>-v<version>` (f.eks. `motor-sleeve-v0.0.1`) og ferdige `.stl`/`.3mf`-filer vedlagt.

### Teste bygging lokalt

```bash
python3 .github/scripts/build_designs.py designs/motor-sleeve/deploy.yml
```

De genererte filene havner i `dist/<name>-<version>/` (som er ignorert av Git).

---

## Slicing fra kommandolinjen (UltiMaker CuraEngine)

Repoet støtter slicing av `.stl`-filer til `.gcode` via CuraEngine CLI (`.github/scripts/slice_designs.py`), og finner automatisk din lokale `UltiMaker-Cura-*.AppImage` (eller systeminstallert `CuraEngine`).

### Tilgjengelige printer-presets (`.github/slicer/printers.yml`)
- `ultimaker2_plus` (**Ultimaker 2+**)
- `ultimaker2_plus_connect` (**Ultimaker 2+ Connect**)

Standardinnstillinger: `0.15 mm` laghøyde, `40%` infill, `brim` og `support` (`buildplate`).

### Eksempler på bruk

```bash
# List konfigurerte printere
python3 .github/scripts/slice_designs.py --list-printers

# Slice én eller flere STL-filer
python3 .github/scripts/slice_designs.py dist/motor-sleeve-0.0.6/*.stl --printer ultimaker2_plus

# Slice med overstyrte innstillinger
python3 .github/scripts/slice_designs.py dist/lilygo-tcall-0.0.1/lilygo-tcall-0.0.1-Box.stl \
  --printer ultimaker2_plus_connect --layer-height 0.2 --infill 20 --no-support

# Bygg og slice et design i én kommando
python3 .github/scripts/build_designs.py designs/motor-sleeve/deploy.yml --slice --printer ultimaker2_plus
```

### Valgfri automatisk slicing i `deploy.yml`
Du kan legge til et valgfritt `slice`-felt i `deploy.yml` (på toppnivå og/eller per `piece`, på samme måte som `params`). Når `slice` er konfigurert, vil både `build_designs.py` og GitHub Actions automatisk generere `.gcode`-filer for de valgte printerne:

```yaml
slice:
  printers:
    - ultimaker2_plus
    - ultimaker2_plus_connect
  settings:
    layer_height: 0.15
    infill_sparse_density: 40
    adhesion_type: brim
    support_enable: true
```

---

## Oppsett av SolidCraft (GUI, CLI og MCP)

SolidCraft er et parametrisk 3D CAD-verktøy med støtte for skripting via `solidcraft-cli` og AI-assistert modellering via **MCP (Model Context Protocol)**.

### Ressurser
- **Nettside og nedlasting:** [solidcraft.io](https://solidcraft.io) / [solidcraft.io/download](https://solidcraft.io/download)
- **Dokumentasjon:** [docs.solidcraft.io](https://docs.solidcraft.io/)
- **Kildekode og releases:** [github.com/tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft)

### Sette opp `solidcraft-cli` og MCP
Etter at SolidCraft er installert (f.eks. via `.deb`, `.AppImage` eller annen pakke fra GitHub Releases), følger `solidcraft` og `solidcraft-cli` med i `PATH`.

1. **Automatisk oppsett for støttede AI-klienter:**
   ```bash
   # Legger til solidcraft MCP-server (legg til --dry-run for å forhåndsvise)
   solidcraft-cli mcp setup

   # Eller med --live for å koble direkte til et kjørende SolidCraft-vindu:
   solidcraft-cli mcp setup --live
   ```
   Støttede klienter i `mcp setup`: `opencode`, `claude-desktop`, `claude-code`, `cursor`.

2. **Manuell MCP-konfigurasjon (f.eks. Antigravity eller andre MCP-klienter):**
   ```json
   {
     "command": "solidcraft-cli",
     "args": ["mcp", "--allow-path", "/sti/til/prints"]
   }
   ```
   - `--allow-path`: Lar MCP-serveren lagre `.sc`-filer og eksporter direkte i repoet.
   - **Live-visning i SolidCraft:** Start SolidCraft-appen *før* du starter en ny AI/MCP-økt — da kobler MCP-serveren seg automatisk til det åpne vinduet (`127.0.0.1:27878`) slik at du ser modellen bygges opp live.

---

## AI-assistert modellering og lisens

- Se [AGENTS.md](AGENTS.md) for arbeidsflyt, navnekonvensjoner og retningslinjer for 3D-printing med SolidCraft MCP.
- Dette repoet er lisensiert under **CC0 1.0 Universal** — se [LICENSE](LICENSE).
