---
name: design-deploy
description: Create or update `designs/<project-name>/deploy.yml` manifests for automated 3D print exports (STL/3MF) and GitHub Releases, and validate/test them locally.
---

# Design Deploy (`deploy.yml`)

Every design folder under `designs/<project-name>/` **must** include a `deploy.yml` manifest.

## Manifest structure
Always include the schema header and follow `.github/schemas/deploy.schema.json`:

```yaml
# yaml-language-server: $schema=../../.github/schemas/deploy.schema.json
name: <project-name>
version: 0.0.1
source: <design-file>.sc
formats:
  - stl
  - 3mf
pieces:
  - body: <BodyName>
```

- `name`: Lowercase alphanumeric with hyphens (`^[a-z0-9][a-z0-9-]*$`). Used in exported filenames and release tags (`<name>-v<version>`).
- `version`: SemVer (`0.0.1`). **Always bump** `version` (e.g. `0.0.1` -> `0.0.2`) when modifying a `.sc`/`.json` source or `deploy.yml` in a PR (enforced by `.github/scripts/check_version_bump.py`).
- `pieces`: List of bodies/variants to export. Omit `body` to export all bodies, or specify `body`, optional `label`, `formats`, and `params` overrides.

## Syncing with README & testing locally
1. Whenever `version` is created or bumped, update the `<name>-v<version>` release link in `designs/<project-name>/README.md` and the **Siste release** column in the root `README.md`.
2. Test the build locally before committing:
   ```bash
   python3 .github/scripts/build_designs.py designs/<project-name>/deploy.yml --out-dir dist
   ```
3. Verify `check_design_docs.py` and `check_version_bump.py` pass:
   ```bash
   python3 .github/scripts/check_design_docs.py --base origin/main designs/<project-name>
   ```
