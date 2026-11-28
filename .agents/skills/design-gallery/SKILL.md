---
name: design-gallery
description: Organize reference/development images in `designs/<project-name>/images/` and generate an animated `images/gallery.webp` carousel for `README.md`.
---

# Design WebP Gallery (`images/gallery.webp`)

When a design has multiple images (e.g. `images/preview.png`, extra camera angles, technical sketches, or reference photos), combine them into a single looping animated `.webp` carousel for GitHub Markdown.

## Procedure
1. Place all source images inside `designs/<project-name>/images/`.
2. Generate `images/gallery.webp` using `.github/scripts/make_gallery.py`:
   ```bash
   python3 .github/scripts/make_gallery.py \
     designs/<project-name>/images/preview.png \
     designs/<project-name>/images/<other-image-1> \
     designs/<project-name>/images/<other-image-2> \
     -o designs/<project-name>/images/gallery.webp
   ```
   - Optional flags: `--width 1200`, `--height 800`, `--duration 2500` (ms per frame).
3. Reference the gallery at the bottom of `designs/<project-name>/README.md` under `## Bilder og referanser`:
   ```markdown
   ## Bilder og referanser
   ![Bildegalleri](images/gallery.webp)
   ```
4. Keep `![Forhåndsvisning](images/preview.png)` as the single main static image at the top of `README.md`.
