---
name: design-preview
description: Capture high-resolution, tightly cropped, well-angled `images/preview.png` renders for 3D designs using SolidCraft `screenshot` and `.github/scripts/crop_preview.py`.
---

# Design Preview Image (`images/preview.png`)

Every design under `designs/<project-name>/` needs a clear, well-framed `images/preview.png` (960×640, 3:2). Plain `screenshot {"source": "model", "view": "iso", "width": 960, "height": 640}` often leaves the part tiny in a sea of empty background or hides front/side details from a steep top-down angle.

## Procedure

### 1. Choose the camera angle intentionally
- **User already framed the model in SolidCraft:** Call `screenshot` **without** `"view"` or `"camera"` (using `"source": "model"`). This preserves the user's current camera angle in the app while still rendering cleanly at high resolution.
- **Setting the camera programmatically:** Prefer a **low front-3/4 angle** rather than a steep top-down `iso` view so openings, screw holes, lips, clips, and chamfers are clearly visible:
  - Target the part's bounding-box center `[cx, cy, cz]` (from `measure`).
  - Use `pitch` around `0.35`–`0.55` rad (20°–32° above horizontal) and `yaw` around `0.55`–`0.85` rad (30°–50° off-axis, choosing the quadrant that faces the main features).
  - Pick a `distance` large enough that the entire part fits comfortably inside the 1920×1280 frame without clipping—the crop script will zoom in afterward.

### 2. Capture at high resolution without grid or axes
Call SolidCraft `screenshot` at `1920×1280` with `grid: false` and `axes: false` so the background is uniform and `crop_preview.py` can detect the exact model bounds:

```json
{
  "source": "model",
  "width": 1920,
  "height": 1280,
  "grid": false,
  "axes": false,
  "path": "designs/<project-name>/images/preview.png"
}
```
*(Add `"camera": {"target": [cx, cy, cz], "yaw": 0.65, "pitch": 0.45, "distance": ...}` when setting the angle programmatically, or omit `"view"` / `"camera"` to keep the user's active view.)*

### 3. Tight-crop and fit to 960×640
Run `.github/scripts/crop_preview.py` to find the 3D model's bounding box, add ~9% margin on each side (so the model fills ~82% of the frame), and center it on a `960×640` canvas:

```bash
python3 .github/scripts/crop_preview.py designs/<project-name>/images/preview.png
```

Optional flags: `--margin 0.09` (8–10% recommended), `--width 960`, `--height 640`, `--threshold 12`, `-o <output>`.

### 4. Visual quality check (required)
Always open `designs/<project-name>/images/preview.png` (e.g., via `read_file`) and inspect it:
- Does the part fill ~80–90% of the frame and sit centered without clipped edges?
- Are the key functional features (holes, slots, clips, lips, chamfers) clearly visible?
- If the angle hides important details or the silhouette is awkward, adjust `yaw`/`pitch` and re-capture.
