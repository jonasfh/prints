#!/usr/bin/env python3
"""Verify that each design folder has a valid README.md and updated preview images."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import yaml

IMAGE_LINK_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
IMAGE_EXTS = {".png", ".webp", ".jpg", ".jpeg", ".svg"}
CAD_EXTS = {".sc", ".json"}
REQUIRED_HEADINGS = ("## Beskrivelse", "## Parametre", "## Print-anbefalinger")


def git_changed_files(base: str, design_dir: Path) -> set[str]:
    """Return repo-relative paths changed between base and HEAD inside design_dir."""
    if base == "0000000000000000000000000000000000000000" or not base:
        proc = subprocess.run(
            ["git", "ls-files", design_dir.as_posix()],
            capture_output=True,
            text=True,
            check=True,
        )
    else:
        proc = subprocess.run(
            ["git", "diff", "--name-only", base, "HEAD", "--", design_dir.as_posix()],
            capture_output=True,
            text=True,
            check=True,
        )
    return {line.strip() for line in proc.stdout.splitlines() if line.strip()}


def extract_local_images(readme_text: str, design_dir: Path) -> list[Path]:
    """Return resolved local image paths referenced in README.md."""
    images: list[Path] = []
    for raw_target in IMAGE_LINK_RE.findall(readme_text):
        target = raw_target.strip().split()[0].strip("<>")
        if target.startswith(("http://", "https://", "data:")):
            continue
        candidate = (design_dir / target).resolve()
        if candidate.suffix.lower() in IMAGE_EXTS:
            images.append(candidate)
    return images


def check_design(
    design_dir: Path,
    base: str | None = None,
    skip_image_check: bool = False,
) -> list[str]:
    """Validate README.md, image links, and image freshness for one design directory."""
    errors: list[str] = []
    readme_path = design_dir / "README.md"
    if not readme_path.is_file():
        return [f"{design_dir}: missing README.md (see .github/templates/DESIGN_README.md)."]

    readme_text = readme_path.read_text(encoding="utf-8")
    if not re.search(r"^#\s+\S+", readme_text, flags=re.MULTILINE):
        errors.append(f"{readme_path}: missing top-level '# <Designnavn>' heading.")

    for heading in REQUIRED_HEADINGS:
        if heading not in readme_text:
            errors.append(f"{readme_path}: missing required section '{heading}'.")

    deploy_path = design_dir / "deploy.yml"
    if not deploy_path.is_file():
        deploy_path = design_dir / "deploy.yaml"
    if not deploy_path.is_file():
        errors.append(f"{design_dir}: missing required deploy.yml manifest.")
    else:
        deploy_data = yaml.safe_load(deploy_path.read_text(encoding="utf-8")) or {}
        d_name = deploy_data.get("name")
        d_ver = deploy_data.get("version")
        if d_name and d_ver:
            expected_tag = f"{d_name}-v{d_ver}"
            if expected_tag not in readme_text:
                errors.append(
                    f"{readme_path}: must link to the current release tag '{expected_tag}' from {deploy_path.name}."
                )

    referenced = extract_local_images(readme_text, design_dir)
    if not referenced:
        errors.append(
            f"{readme_path}: must reference at least one local image in images/ (e.g. ![Forhåndsvisning](images/preview.png))."
        )
        return errors

    existing_images: list[Path] = []
    for img_path in referenced:
        try:
            rel_to_design = img_path.relative_to(design_dir.resolve())
        except ValueError:
            errors.append(f"{readme_path}: image path escapes design directory: {img_path}")
            continue
        if not img_path.is_file():
            errors.append(f"{readme_path}: referenced image does not exist: {rel_to_design}")
            continue
        if not rel_to_design.parts or rel_to_design.parts[0] != "images":
            errors.append(
                f"{readme_path}: image must be placed inside 'images/': {rel_to_design}"
            )
            continue
        existing_images.append(img_path)

    if base and not skip_image_check:
        changed = git_changed_files(base, design_dir)
        cad_changed = any(Path(p).suffix.lower() in CAD_EXTS for p in changed)
        if cad_changed:
            repo_root = Path.cwd().resolve()
            ref_rel_paths = {
                p.relative_to(repo_root).as_posix() for p in existing_images
            }
            if not (changed & ref_rel_paths):
                errors.append(
                    f"{design_dir}: CAD source changed, but none of the images referenced in README.md "
                    f"({', '.join(sorted(ref_rel_paths))}) were updated."
                )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Base git revision/SHA to check image freshness against.")
    parser.add_argument(
        "--skip-image-check",
        action="store_true",
        help="Skip checking that an image was updated when CAD files changed.",
    )
    parser.add_argument("designs", nargs="+", type=Path, help="Design directories to check.")
    args = parser.parse_args(argv)

    all_errors: list[str] = []
    for design_dir in args.designs:
        errs = check_design(
            design_dir,
            base=args.base,
            skip_image_check=args.skip_image_check,
        )
        all_errors.extend(errs)

    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: verified {len(args.designs)} design(s): {', '.join(str(d) for d in args.designs)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
