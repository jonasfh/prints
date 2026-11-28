#!/usr/bin/env python3
"""Slice STL files into G-code using UltiMaker CuraEngine CLI."""

from __future__ import annotations

import argparse
import contextlib
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any, Iterator

import yaml

PRINTERS_CONFIG_PATH = Path(__file__).resolve().parent.parent / "slicer" / "printers.yml"


def load_printers_config(config_path: Path = PRINTERS_CONFIG_PATH) -> dict[str, Any]:
    """Load printer presets and default CuraEngine settings from YAML."""
    if not config_path.is_file():
        return {"default_settings": {}, "printers": {}}
    data = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    return {
        "default_settings": data.get("default_settings") or {},
        "printers": data.get("printers") or {},
    }


def _find_appimage(explicit_appimage: Path | None = None) -> Path | None:
    """Locate an UltiMaker Cura AppImage on the local machine."""
    if explicit_appimage:
        return explicit_appimage if explicit_appimage.is_file() else None

    env_appimage = os.environ.get("CURA_APPIMAGE")
    if env_appimage:
        p = Path(env_appimage).expanduser()
        if p.is_file():
            return p

    patterns = [
        str(Path.home() / "opt" / "ultimaker" / "UltiMaker-Cura-*.AppImage"),
        str(Path.home() / "Applications" / "UltiMaker-Cura-*.AppImage"),
        "/opt/**/UltiMaker-Cura-*.AppImage",
    ]
    for pattern in patterns:
        matches = sorted(glob.glob(pattern, recursive=True), reverse=True)
        if matches:
            return Path(matches[0])
    return None


@contextlib.contextmanager
def resolve_cura_runtime(
    cura_appdir: Path | None = None,
    cura_appimage: Path | None = None,
) -> Iterator[tuple[Path, Path | None]]:
    """
    Yield (appdir_or_engine_dir, engine_binary_or_none) for CuraEngine execution.

    Search order:
    1. Explicit --cura-appdir or CURA_APPDIR env var
    2. Already-mounted Cura AppImage under /tmp/.mount_UltiMa*
    3. System CuraEngine binary in PATH or standard OS paths
    4. Local UltiMaker-Cura-*.AppImage mounted via --appimage-mount (or extracted fallback)
    """
    # 1. Explicit appdir
    env_dir = os.environ.get("CURA_APPDIR")
    candidate_dir = cura_appdir or (Path(env_dir).expanduser() if env_dir else None)
    if candidate_dir and (candidate_dir / "CuraEngine").is_file():
        yield candidate_dir, candidate_dir / "CuraEngine"
        return

    # 2. Already mounted AppImage
    for mount_str in sorted(glob.glob("/tmp/.mount_UltiMa*")):
        mount_path = Path(mount_str)
        if (mount_path / "CuraEngine").is_file():
            yield mount_path, mount_path / "CuraEngine"
            return

    # 3. System CuraEngine
    system_candidates = [
        shutil.which("CuraEngine"),
        "/usr/share/cura/CuraEngine",
        "/opt/cura/CuraEngine",
        "/Applications/UltiMaker Cura.app/Contents/Resources/CuraEngine",
    ]
    for cand in system_candidates:
        if cand and Path(cand).is_file():
            p = Path(cand)
            yield p.parent, p
            return

    # 4. AppImage mount or extract
    appimage = _find_appimage(cura_appimage)
    if not appimage:
        raise FileNotFoundError(
            "Could not find CuraEngine or UltiMaker-Cura AppImage. "
            "Set CURA_APPDIR, CURA_APPIMAGE, or pass --cura-appdir / --cura-appimage."
        )

    proc = subprocess.Popen(
        [str(appimage), "--appimage-mount"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    mount_point: Path | None = None
    try:
        if proc.stdout:
            line = proc.stdout.readline().strip()
            if line and Path(line).is_dir():
                mount_point = Path(line)

        if mount_point and (mount_point / "CuraEngine").is_file():
            yield mount_point, mount_point / "CuraEngine"
            return

        # FUSE unavailable (e.g. container/CI): fall back to --appimage-extract
        proc.terminate()
        proc.wait(timeout=5)
        with tempfile.TemporaryDirectory(prefix="cura-extract-") as tmpdir:
            subprocess.run(
                [str(appimage), "--appimage-extract"],
                cwd=tmpdir,
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            extracted = Path(tmpdir) / "squashfs-root"
            if not (extracted / "CuraEngine").is_file():
                raise FileNotFoundError(f"CuraEngine not found in extracted AppImage: {appimage}")
            yield extracted, extracted / "CuraEngine"
            return
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()


def build_cura_engine_cmd(appdir: Path, engine_bin: Path, args: list[str]) -> list[str]:
    """Build command list, using AppImage's bundled ld-linux when present."""
    ld_linux = appdir / "runtime" / "compat" / "lib64" / "ld-linux-x86-64.so.2"
    if ld_linux.is_file():
        lib_dirs = [
            appdir,
            appdir / "runtime" / "compat",
            appdir / "runtime" / "compat" / "lib" / "x86_64-linux-gnu",
            appdir / "runtime" / "compat" / "lib64",
            appdir / "runtime" / "compat" / "usr" / "lib" / "x86_64-linux-gnu",
            appdir / "usr" / "lib" / "x86_64-linux-gnu",
            appdir / "lib" / "x86_64-linux-gnu",
            appdir / "usr" / "lib",
        ]
        lib_path = ":".join(str(d) for d in lib_dirs if d.exists())
        return [str(ld_linux), "--library-path", lib_path, str(engine_bin), *args]
    return [str(engine_bin), *args]


def find_resources_dirs(appdir: Path) -> tuple[Path, Path]:
    """Return (definitions_dir, extruders_dir) inside a Cura installation."""
    candidates = [
        appdir / "share" / "cura" / "resources",
        appdir / "resources",
        Path("/usr/share/cura/resources"),
    ]
    for base in candidates:
        defs = base / "definitions"
        exts = base / "extruders"
        if defs.is_dir() and exts.is_dir():
            return defs, exts
    raise FileNotFoundError(f"Could not locate Cura definitions/extruders under {appdir}")


def _format_setting_value(val: Any) -> str:
    """Format a Python setting value for CuraEngine -s key=value."""
    if isinstance(val, bool):
        return "true" if val else "false"
    return str(val)


def get_printer_output_format(printer_name: str, config: dict[str, Any]) -> str:
    """Return configured output format ('gcode' or 'ufp') for a printer preset."""
    preset = (config.get("printers") or {}).get(printer_name) or {}
    fmt = str(preset.get("format") or "gcode").lower().lstrip(".")
    if fmt not in ("gcode", "ufp"):
        raise ValueError(f"Unsupported slice output format '{fmt}' for printer '{printer_name}'")
    return fmt


def package_ufp(gcode_path: Path, ufp_path: Path) -> None:
    """Package a G-code file into an UltiMaker Format Package (.ufp) OPC archive."""
    types_el = ET.Element(
        "Types",
        xmlns="http://schemas.openxmlformats.org/package/2006/content-types",
    )
    ET.SubElement(
        types_el,
        "Default",
        Extension="rels",
        ContentType="application/vnd.openxmlformats-package.relationships+xml",
    )
    ET.SubElement(
        types_el,
        "Default",
        Extension="gcode",
        ContentType="text/x-gcode",
    )
    content_types_xml = ET.tostring(types_el, encoding="utf-8", xml_declaration=True)

    rels_el = ET.Element(
        "Relationships",
        xmlns="http://schemas.openxmlformats.org/package/2006/relationships",
    )
    ET.SubElement(
        rels_el,
        "Relationship",
        Id="rel0",
        Target="/3D/model.gcode",
        Type="http://schemas.ultimaker.org/package/2018/relationships/gcode",
    )
    rels_xml = ET.tostring(rels_el, encoding="utf-8", xml_declaration=True)

    ufp_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ufp_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types_xml)
        zf.writestr("_rels/.rels", rels_xml)
        zf.write(gcode_path, arcname="3D/model.gcode")


def slice_stl(
    stl_path: Path,
    output_gcode: Path,
    printer_name: str,
    appdir: Path,
    engine_bin: Path,
    config: dict[str, Any],
    settings_override: dict[str, Any] | None = None,
    verbose: bool = False,
) -> dict[str, Any]:
    """Slice a single STL file with CuraEngine and package as .gcode or .ufp."""
    defs_dir, extruders_dir = find_resources_dirs(appdir)
    printers = config.get("printers") or {}
    preset = printers.get(printer_name)
    output_format = get_printer_output_format(printer_name, config)

    if preset:
        def_file = defs_dir / preset["definition"]
        ext_file = extruders_dir / preset["extruder"]
    else:
        # Allow passing a raw Cura definition name (e.g. ultimaker2_plus)
        raw_name = printer_name.removesuffix(".def.json")
        def_file = defs_dir / f"{raw_name}.def.json"
        ext_cand = extruders_dir / f"{raw_name}_extruder_0.def.json"
        ext_file = ext_cand if ext_cand.is_file() else (defs_dir / "fdmextruder.def.json")

    if not def_file.is_file():
        raise FileNotFoundError(f"Printer definition not found: {def_file}")
    if not ext_file.is_file():
        raise FileNotFoundError(f"Extruder definition not found: {ext_file}")

    merged_settings: dict[str, Any] = {}
    merged_settings.update(config.get("default_settings") or {})
    if preset:
        merged_settings.update(preset.get("settings") or {})
    if settings_override:
        merged_settings.update(settings_override)

    output_gcode.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="cura-gcode-") as tmp_gcode_dir:
        engine_gcode_path = (
            Path(tmp_gcode_dir) / "model.gcode"
            if output_format == "ufp"
            else output_gcode
        )

        engine_args = [
            "slice",
            "-d",
            f"{defs_dir}:{extruders_dir}",
            "-j",
            str(def_file),
            "-e0",
            "-j",
            str(ext_file),
        ]
        for key, val in merged_settings.items():
            engine_args.extend(["-s", f"{key}={_format_setting_value(val)}"])
        engine_args.extend(["-l", str(stl_path), "-o", str(engine_gcode_path)])

        cmd = build_cura_engine_cmd(appdir, engine_bin, engine_args)
        start = time.monotonic()
        proc = subprocess.run(cmd, capture_output=True, text=True)
        elapsed = time.monotonic() - start

        combined_output = (proc.stdout or "") + "\n" + (proc.stderr or "")
        if verbose:
            print(combined_output)

        if proc.returncode != 0:
            raise RuntimeError(
                f"CuraEngine failed (exit {proc.returncode}) for {stl_path.name} [{printer_name}]:\n"
                f"{combined_output.strip()}"
            )

        if not engine_gcode_path.is_file() or engine_gcode_path.stat().st_size == 0:
            raise RuntimeError(
                f"CuraEngine did not produce a valid G-code file at {engine_gcode_path}.\n"
                f"{combined_output.strip()}"
            )

        if output_format == "ufp":
            package_ufp(engine_gcode_path, output_gcode)

    if not output_gcode.is_file() or output_gcode.stat().st_size == 0:
        raise RuntimeError(
            f"Slicer did not produce a valid {output_format.upper()} file at {output_gcode}."
        )

    print_time = None
    m_time = re.search(r"Print time \(s\):\s*(\d+)", combined_output)
    if m_time:
        secs = int(m_time.group(1))
        mins, rem = divmod(secs, 60)
        hrs, mins = divmod(mins, 60)
        print_time = f"{hrs}h {mins}m {rem}s" if hrs else f"{mins}m {rem}s"

    return {
        "stl": str(stl_path),
        "output": str(output_gcode),
        "gcode": str(output_gcode),
        "format": output_format,
        "printer": printer_name,
        "size_bytes": output_gcode.stat().st_size,
        "print_time": print_time,
        "slice_seconds": round(elapsed, 2),
    }


def parse_setting_pairs(pairs: list[str]) -> dict[str, Any]:
    """Parse CLI --setting key=value arguments."""
    parsed: dict[str, Any] = {}
    for item in pairs:
        if "=" not in item:
            raise ValueError(f"Invalid --setting '{item}', expected key=value")
        k, v = item.split("=", 1)
        if v.lower() in ("true", "false"):
            parsed[k] = v.lower() == "true"
        else:
            try:
                parsed[k] = int(v) if v.isdigit() else float(v)
            except ValueError:
                parsed[k] = v
    return parsed


def slice_from_manifest(
    manifest_path: Path,
    dist_root: Path,
    appdir: Path,
    engine_bin: Path,
    config: dict[str, Any],
    cli_printers: list[str] | None = None,
    cli_settings: dict[str, Any] | None = None,
    verbose: bool = False,
) -> list[dict[str, Any]]:
    """Slice STL outputs generated for a deploy.yml manifest."""
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    name = str(manifest["name"])
    version = str(manifest["version"])
    design_dir = (dist_root / f"{name}-{version}").resolve()

    top_slice = manifest.get("slice") or {}
    default_printers = cli_printers or top_slice.get("printers") or []
    top_settings = dict(top_slice.get("settings") or {})

    results: list[dict[str, Any]] = []
    for piece in manifest.get("pieces") or []:
        piece_slice = piece.get("slice") or {}
        printers = cli_printers or piece_slice.get("printers") or default_printers
        if not printers:
            continue

        body = piece.get("body")
        label = piece.get("label")
        name_parts = [name, version]
        if body:
            name_parts.append(str(body))
        if label:
            name_parts.append(str(label))
        stem = "-".join(name_parts)
        stl_path = design_dir / f"{stem}.stl"
        if not stl_path.is_file():
            raise FileNotFoundError(
                f"Expected STL not found for slicing: {stl_path}. "
                f"Run build_designs.py first."
            )

        merged_override = dict(top_settings)
        merged_override.update(piece_slice.get("settings") or {})
        if cli_settings:
            merged_override.update(cli_settings)

        for printer in printers:
            fmt = get_printer_output_format(printer, config)
            out_path = design_dir / fmt / printer / f"{stem}-{printer}.{fmt}"
            res = slice_stl(
                stl_path=stl_path,
                output_gcode=out_path,
                printer_name=printer,
                appdir=appdir,
                engine_bin=engine_bin,
                config=config,
                settings_override=merged_override,
                verbose=verbose,
            )
            results.append(res)
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stl_files", nargs="*", type=Path, help="STL files to slice.")
    parser.add_argument(
        "--manifest",
        type=Path,
        nargs="+",
        help="Slice STL outputs corresponding to deploy.yml manifest(s) in --dist-dir.",
    )
    parser.add_argument(
        "--dist-dir",
        type=Path,
        default=Path("dist"),
        help="Root directory where build_designs.py outputs live (default: dist).",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        help="Output directory for G-code when slicing standalone STL files.",
    )
    parser.add_argument(
        "--printer",
        "-p",
        nargs="+",
        help="Printer preset(s) from printers.yml (e.g. ultimaker2_plus ultimaker2_plus_connect).",
    )
    parser.add_argument("--layer-height", type=float, help="Override layer_height (mm).")
    parser.add_argument("--infill", type=int, help="Override infill_sparse_density (%%).")
    parser.add_argument(
        "--support",
        dest="support_enable",
        action="store_true",
        default=None,
        help="Enable support structures.",
    )
    parser.add_argument(
        "--no-support",
        dest="support_enable",
        action="store_false",
        help="Disable support structures.",
    )
    parser.add_argument("--adhesion", help="Override adhesion_type (brim, skirt, raft, none).")
    parser.add_argument(
        "--setting",
        "-s",
        action="append",
        default=[],
        help="Additional CuraEngine setting override as key=value (repeatable).",
    )
    parser.add_argument("--cura-appdir", type=Path, help="Path to extracted/mounted Cura AppDir.")
    parser.add_argument("--cura-appimage", type=Path, help="Path to UltiMaker-Cura AppImage.")
    parser.add_argument("--list-printers", action="store_true", help="List configured printer presets and exit.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Print CuraEngine output.")
    args = parser.parse_args(argv)

    config = load_printers_config()

    if args.list_printers:
        printers = config.get("printers") or {}
        print("Configured printer presets:")
        for key, info in printers.items():
            fmt = info.get("format", "gcode")
            print(f"  - {key}: {info.get('name', key)} ({info.get('definition')}, .{fmt})")
        return 0

    if not args.stl_files and not args.manifest:
        parser.error("Provide STL file(s) or --manifest <deploy.yml>.")

    cli_settings = parse_setting_pairs(args.setting)
    if args.layer_height is not None:
        cli_settings["layer_height"] = args.layer_height
    if args.infill is not None:
        cli_settings["infill_sparse_density"] = args.infill
    if args.support_enable is not None:
        cli_settings["support_enable"] = args.support_enable
    if args.adhesion is not None:
        cli_settings["adhesion_type"] = args.adhesion

    with resolve_cura_runtime(args.cura_appdir, args.cura_appimage) as (appdir, engine_bin):
        assert engine_bin is not None
        all_results: list[dict[str, Any]] = []

        if args.manifest:
            for m in args.manifest:
                all_results.extend(
                    slice_from_manifest(
                        manifest_path=m.resolve(),
                        dist_root=args.dist_dir.resolve(),
                        appdir=appdir,
                        engine_bin=engine_bin,
                        config=config,
                        cli_printers=args.printer,
                        cli_settings=cli_settings,
                        verbose=args.verbose,
                    )
                )

        if args.stl_files:
            printers = args.printer or list((config.get("printers") or {}).keys())[:1]
            if not printers:
                parser.error("Specify --printer when slicing standalone STL files.")
            for stl in args.stl_files:
                stl_resolved = stl.resolve()
                if not stl_resolved.is_file():
                    raise FileNotFoundError(f"STL file not found: {stl_resolved}")
                for printer in printers:
                    fmt = get_printer_output_format(printer, config)
                    out_dir = (args.out_dir or stl_resolved.parent / fmt / printer).resolve()
                    out_path = out_dir / f"{stl_resolved.stem}-{printer}.{fmt}"
                    all_results.append(
                        slice_stl(
                            stl_path=stl_resolved,
                            output_gcode=out_path,
                            printer_name=printer,
                            appdir=appdir,
                            engine_bin=engine_bin,
                            config=config,
                            settings_override=cli_settings,
                            verbose=args.verbose,
                        )
                    )

    for res in all_results:
        time_info = f" ({res['print_time']})" if res["print_time"] else ""
        print(f"Sliced [{res['printer']}]: {res.get('output') or res['gcode']}{time_info}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
