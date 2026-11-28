---
name: design-readme
description: Create or update `designs/<project-name>/README.md` using `.github/templates/DESIGN_README.md`, capture `images/preview.png`, sync release links, and update the root `README.md` table.
---

# Design README & Preview Image

Every design folder under `designs/<project-name>/` **must** have a `README.md` and `images/preview.png`.

## Procedure
1. **Capture/update the main preview image (`images/preview.png`)**:
   - Use SolidCraft `screenshot` (`{"source": "model", "width": 960, "height": 640}`) and save it to `designs/<project-name>/images/preview.png`.
   - Always update `images/preview.png` whenever a `.sc` or `.json` file is created or modified (enforced by `.github/scripts/check_design_docs.py`).
2. **Create/update `designs/<project-name>/README.md`**:
   - Follow `.github/templates/DESIGN_README.md` (in Norwegian).
   - Keep `![Forhåndsvisning](images/preview.png)` at the top.
   - Include `## Beskrivelse`, `## Parametre` (table of key parametric dimensions), `## Print-anbefalinger`, and `## Filer og nedlasting`.
   - Ensure `## Filer og nedlasting` links to the exact release tag `<name>-v<version>` matching `deploy.yml`:
     `https://github.com/jonasfh/prints/releases/tag/<name>-v<version>`.
3. **Update root `README.md`**:
   - Add or update the row in the **Design i repoet** table with `Bilde` (`<img src="designs/<project-name>/images/preview.png" width="96" alt="<project-name>">`), `Design`, `Beskrivelse`, `Kildefil`, `Dokumentasjon`, `Deploy-konfigurasjon`, and `Siste release`.
4. **Verify**:
   ```bash
   python3 .github/scripts/check_design_docs.py --base origin/main designs/<project-name>
   ```
