#!/usr/bin/env python3
"""Render Excalidraw JSON to PNG (and optional SVG / mobile previews) with preset & DOM geometry lint.

Self-bootstraps Playwright + offline @excalidraw/excalidraw bundle inside ~/.cache/excalidraw-diagram/
so skill directories stay free of OS-specific .venv binaries.

Usage:
    python3 render_excalidraw.py <diagram.excalidraw> [--preset blog|blog-analogy|readme|arch|topology|sketch|social-card]
                                                      [--output out.png] [--svg out.svg] [--mobile-preview] [--no-lint]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CACHE_ROOT = Path(os.environ.get("EXCALIDRAW_SKILL_CACHE", Path.home() / ".cache" / "excalidraw-diagram"))
VENV_DIR = CACHE_ROOT / ".venv"
BUNDLE_JS = CACHE_ROOT / "excalidraw-bundle.min.js"

PRESETS: dict[str, dict] = {
    "blog": {
        "max_width": 1000,
        "max_aspect": 0.75,
        "min_display_px": 12.0,
        "display_col_px": 700.0,
        "min_raster_width": 1600,
        "svg_display_width": 700,
        "card_frame": True,
        "card_bg": "#f5f5f5",
        "card_border": "#e1e1e3",
        "padding": 24,
        "check_cjk_punct": True,
        "palette": {
            "transparent", "#ffffff", "#f5f5f5", "#e1e1e3", "#4f5d75",
            "#2d3142", "#7a8399", "#eb6c36", "#f3e9e5", "#e4e5e8",
        },
    },
    "blog-analogy": {
        "max_width": 1000,
        "max_aspect": 0.75,
        "min_display_px": 12.0,
        "display_col_px": 700.0,
        "min_raster_width": 1600,
        "svg_display_width": 700,
        "card_frame": True,
        "card_bg": "#f4f4f5",
        "card_border": "#e1e1e3",
        "padding": 24,
        "check_cjk_punct": True,
        "palette": {
            "transparent", "#ffffff", "#f4f4f5", "#f5f5f5", "#e1e1e3", "#2b2d3a",
            "#5b5f73", "#b8bccb", "#d9dbe6", "#cfe3ff", "#d5f0e3",
            "#ef8a3c", "#f3e9e5", "#e4e5e8",
        },
    },
    "readme": {
        "max_width": 1680,
        "max_aspect": 0.72,
        "min_display_px": 0.0,
        "display_col_px": 700.0,
        "min_raster_width": 0,
        "svg_display_width": 0,
        "card_frame": True,
        "card_bg": "#ffffff",
        "card_border": "#e2e8f0",
        "padding": 30,
        "check_cjk_punct": False,
        "palette": None,
    },
    "arch": {
        "max_width": 1480,
        "max_aspect": 0.78,
        "min_display_px": 0.0,
        "display_col_px": 700.0,
        "min_raster_width": 0,
        "svg_display_width": 0,
        "card_frame": True,
        "card_bg": "#f8fafc",
        "card_border": "#e2e8f0",
        "padding": 28,
        "check_cjk_punct": False,
        "palette": None,
    },
    "topology": {
        "max_width": 1560,
        "max_aspect": 0.80,
        "min_display_px": 0.0,
        "display_col_px": 700.0,
        "min_raster_width": 0,
        "svg_display_width": 0,
        "card_frame": True,
        "card_bg": "#f8fafc",
        "card_border": "#e2e8f0",
        "padding": 28,
        "check_cjk_punct": False,
        "palette": None,
    },
    "sketch": {
        "max_width": 1480,
        "max_aspect": 0.85,
        "min_display_px": 0.0,
        "display_col_px": 700.0,
        "min_raster_width": 0,
        "svg_display_width": 0,
        "card_frame": True,
        "card_bg": "#ffffff",
        "card_border": "#e2e8f0",
        "padding": 28,
        "check_cjk_punct": False,
        "palette": None,
    },
    "social-card": {
        "max_width": 1160,
        "max_aspect": 1.45,
        "min_display_px": 0.0,
        "display_col_px": 700.0,
        "min_raster_width": 0,
        "svg_display_width": 0,
        "card_frame": True,
        "card_bg": "#f8fafc",
        "card_border": "#e2e8f0",
        "padding": 36,
        "check_cjk_punct": True,
        "palette": None,
    },
}

CJK_ASCII_PUNCT_RE = re.compile(
    r"([\u4e00-\u9fff][,;:?!\"()]|[,;:?!\"()][\u4e00-\u9fff])"
)


def _find_tool(name: str) -> str | None:
    extra = [str(Path.home() / ".local" / "bin"), str(Path.home() / ".cargo" / "bin"), "/opt/homebrew/bin", "/usr/local/bin"]
    path_env = os.pathsep.join(extra + [os.environ.get("PATH", "")])
    return shutil.which(name, path=path_env)


def ensure_runtime_And_reexec() -> None:
    """Ensure Playwright venv and offline Excalidraw JS bundle exist in ~/.cache/excalidraw-diagram/."""
    try:
        import playwright.sync_api  # noqa: F401
        has_pw = True
    except ImportError:
        has_pw = False

    venv_py = VENV_DIR / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not has_pw:
        CACHE_ROOT.mkdir(parents=True, exist_ok=True)
        if not venv_py.exists():
            uv = _find_tool("uv")
            if uv:
                subprocess.run([uv, "venv", str(VENV_DIR)], check=True)
                subprocess.run([uv, "pip", "install", "--python", str(venv_py), "playwright>=1.40.0"], check=True)
            else:
                subprocess.run([sys.executable, "-m", "venv", str(VENV_DIR)], check=True)
                subprocess.run([str(venv_py), "-m", "pip", "install", "-q", "playwright>=1.40.0"], check=True)
            subprocess.run([str(venv_py), "-m", "playwright", "install", "chromium"], check=True)
        os.execv(str(venv_py), [str(venv_py), str(Path(__file__).resolve()), *sys.argv[1:]])

    if not BUNDLE_JS.is_file():
        CACHE_ROOT.mkdir(parents=True, exist_ok=True)
        npm = _find_tool("npm")
        if not npm:
            print("ERROR: npm is required once to build offline excalidraw-bundle.min.js", file=sys.stderr)
            sys.exit(1)
        npm_dir = str(Path(npm).parent)
        env = {**os.environ, "PATH": f"{npm_dir}{os.pathsep}{os.environ.get('PATH', '')}"}
        with tempfile.TemporaryDirectory(prefix="excalidraw-bundle-") as tmp:
            tmp_p = Path(tmp)
            subprocess.run([npm, "init", "-y"], cwd=tmp_p, env=env, stdout=subprocess.DEVNULL, check=True)
            subprocess.run(
                [npm, "install", "@excalidraw/excalidraw@0.17.6", "react@18.3.1", "react-dom@18.3.1", "esbuild"],
                cwd=tmp_p,
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True,
            )
            entry = tmp_p / "entry.js"
            entry.write_text(
                'import { exportToSvg, restoreElements } from "@excalidraw/excalidraw";\n'
                "window.ExcalidrawBundle = { exportToSvg, restoreElements };\n",
                encoding="utf-8",
            )
            esbuild = tmp_p / "node_modules" / ".bin" / ("esbuild.cmd" if os.name == "nt" else "esbuild")
            tmp_out = CACHE_ROOT / f".bundle.{os.getpid()}.js"
            subprocess.run(
                [
                    str(esbuild),
                    str(entry),
                    "--bundle",
                    "--format=iife",
                    "--platform=browser",
                    "--minify",
                    '--define:process.env.IS_PREACT="false"',
                    '--define:process.env.NODE_ENV="production"',
                    f"--outfile={tmp_out}",
                ],
                cwd=tmp_p,
                env=env,
                stdout=subprocess.DEVNULL,
                check=True,
            )
            os.replace(tmp_out, BUNDLE_JS)


def validate_json_and_preset(data: dict, preset_name: str) -> tuple[list[dict], list[dict]]:
    """Run static schema, palette, and CJK punctuation checks before browser render."""
    issues: list[dict] = []
    if data.get("type") != "excalidraw":
        issues.append({"code": "SCHEMA", "severity": "error", "elementId": "root", "message": f"Expected type 'excalidraw', got {data.get('type')!r}"})
        return [], issues
    raw_els = data.get("elements")
    if not isinstance(raw_els, list) or not raw_els:
        issues.append({"code": "SCHEMA", "severity": "error", "elementId": "root", "message": "Missing or empty 'elements' array"})
        return [], issues

    elements = [e for e in raw_els if isinstance(e, dict) and not e.get("isDeleted")]
    if not elements:
        issues.append({"code": "SCHEMA", "severity": "error", "elementId": "root", "message": "All elements are deleted"})
        return [], issues

    preset = PRESETS[preset_name]
    allowed_palette: set[str] | None = preset["palette"]

    # Collect dark evidence card rectangles so code text inside them skips CJK prose punctuation checks.
    code_cards = [
        (e.get("x", 0), e.get("y", 0), e.get("x", 0) + e.get("width", 0), e.get("y", 0) + e.get("height", 0))
        for e in elements
        if e.get("type") == "rectangle" and str(e.get("backgroundColor", "")).lower() == "#1e293b"
    ]

    for el in elements:
        eid = str(el.get("id", "<unnamed>"))
        if allowed_palette is not None:
            for key in ("strokeColor", "backgroundColor"):
                val = str(el.get(key, "transparent")).strip().lower()
                if val and val not in allowed_palette:
                    issues.append({
                        "code": "PALETTE_DRIFT",
                        "severity": "error",
                        "elementId": eid,
                        "message": f"Element '{eid}' {key}={val!r} is outside '{preset_name}' palette",
                    })
        if preset["check_cjk_punct"] and el.get("type") == "text" and el.get("fontFamily") != 3:
            tx, ty = el.get("x", 0), el.get("y", 0)
            in_code_card = any(cx1 <= tx <= cx2 and cy1 <= ty <= cy2 for cx1, cy1, cx2, cy2 in code_cards)
            if not in_code_card:
                txt = str(el.get("text", ""))
                m = CJK_ASCII_PUNCT_RE.search(txt)
                if m:
                    issues.append({
                        "code": "ASCII_PUNCT_NEAR_CJK",
                        "severity": "error",
                        "elementId": eid,
                        "message": f"Prose text '{eid}' mixes ASCII punctuation next to Chinese ({m.group(0)!r}); use fullwidth punctuation or fontFamily: 3 for code",
                    })

    return elements, issues


def compute_bounding_box(elements: list[dict]) -> tuple[float, float, float, float]:
    min_x, min_y, max_x, max_y = float("inf"), float("inf"), float("-inf"), float("-inf")
    for el in elements:
        x, y = float(el.get("x", 0)), float(el.get("y", 0))
        w, h = float(el.get("width", 0)), float(el.get("height", 0))
        if el.get("type") in ("arrow", "line") and isinstance(el.get("points"), list):
            for px, py in el["points"]:
                min_x = min(min_x, x + px)
                min_y = min(min_y, y + py)
                max_x = max(max_x, x + px)
                max_y = max(max_y, y + py)
        else:
            min_x = min(min_x, x)
            min_y = min(min_y, y)
            max_x = max(max_x, x + abs(w))
            max_y = max(max_y, y + abs(h))
    return (0, 0, 800, 600) if min_x == float("inf") else (min_x, min_y, max_x, max_y)


def render_and_lint(
    excalidraw_path: Path,
    preset_name: str,
    output_path: Path | None,
    svg_path: Path | None,
    scale: int,
    mobile_preview: bool,
    no_Card: bool,
) -> tuple[Path, list[dict]]:
    from playwright.sync_api import sync_playwright

    data = json.loads(excalidraw_path.read_text(encoding="utf-8"))
    elements, issues = validate_json_and_preset(data, preset_name)
    if not elements:
        return output_path or excalidraw_path.with_suffix(".png"), issues

    preset = PRESETS[preset_name]
    min_x, min_y, max_x, max_y = compute_bounding_box(elements)
    est_svg_w = max(max_x - min_x + 2 * preset["padding"], 320.0)
    eff_scale = scale
    if preset["min_raster_width"] > 0:
        import math
        eff_scale = max(scale, int(math.ceil(preset["min_raster_width"] / est_svg_w)))
    vp_width = max(int(max_x - min_x + 200), 960)
    vp_height = max(int(max_y - min_y + 200), 640)

    if output_path is None:
        output_path = excalidraw_path.with_suffix(".png")

    template_path = Path(__file__).resolve().parent / "render_template.html"
    payload = {
        "data": data,
        "options": {
            "cardFrame": False if no_Card else preset["card_frame"],
            "cardBg": preset["card_bg"],
            "cardBorder": preset["card_border"],
            "cardRadius": 10 if preset_name in ("blog", "blog-analogy") else 14,
            "exportPadding": preset["padding"],
            "svgDisplayWidth": preset["svg_display_width"],
        },
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            viewport={"width": vp_width, "height": vp_height},
            device_scale_factor=eff_scale,
        )
        page.goto(template_path.as_uri())
        page.add_script_tag(path=str(BUNDLE_JS))
        result = page.evaluate(f"window.renderDiagram({json.dumps(payload)})")
        if not result or not result.get("success"):
            browser.close()
            err = result.get("error", "Unknown render error") if result else "renderDiagram returned null"
            raise RuntimeError(f"Excalidraw render failed: {err}")

        svg_el = page.query_selector("#root svg")
        if svg_el is None:
            browser.close()
            raise RuntimeError("No <svg> produced after renderDiagram")

        output_path.parent.mkdir(parents=True, exist_ok=True)
        svg_el.screenshot(path=str(output_path))

        svg_markup: str = result["svgMarkup"]
        if svg_path is not None:
            svg_path.parent.mkdir(parents=True, exist_ok=True)
            svg_path.write_text(svg_markup + "\n", encoding="utf-8")

        if mobile_preview:
            for col_w, suffix in [(700, ".700w.png"), (343, ".343w.png")]:
                p2 = browser.new_page(viewport={"width": col_w + 32, "height": 1400}, device_scale_factor=2)
                p2.set_content(
                    f'<!doctype html><body style="margin:16px;background:#fff">'
                    f'<div id="box" style="width:{col_w}px">{svg_markup}</div>'
                    f'<style>#box svg{{width:100%!important;height:auto!important;display:block}}</style></body>'
                )
                p2.wait_for_timeout(80)
                box = p2.query_selector("#box")
                if box:
                    box.screenshot(path=str(output_path.with_name(output_path.stem + suffix)))
                p2.close()

        browser.close()

    dom_audit = result.get("audit") or {}
    svg_w = float(dom_audit.get("svgWidth") or 1.0)
    svg_h = float(dom_audit.get("svgHeight") or 1.0)
    issues.extend(dom_audit.get("issues") or [])

    if svg_w > preset["max_width"]:
        issues.append({
            "code": "CANVAS_TOO_WIDE",
            "severity": "error",
            "elementId": "canvas",
            "message": f"Rendered width {svg_w:.0f}px exceeds '{preset_name}' max_width {preset['max_width']}px",
        })

    aspect = svg_h / max(svg_w, 1.0)
    if aspect > preset["max_aspect"]:
        issues.append({
            "code": "ASPECT_RATIO",
            "severity": "error",
            "elementId": "canvas",
            "message": f"Aspect ratio {aspect:.2f} ({svg_w:.0f}x{svg_h:.0f}) exceeds '{preset_name}' limit {preset['max_aspect']:.2f}; widen layout or split diagram",
        })

    if preset["min_display_px"] > 0:
        display_factor = min(1.0, preset["display_col_px"] / max(svg_w, 1.0))
        for el in elements:
            if el.get("type") == "text" and str(el.get("text", "")).strip():
                fsize = float(el.get("fontSize", 16))
                eff_px = fsize * display_factor
                if eff_px + 0.05 < preset["min_display_px"]:
                    issues.append({
                        "code": "MOBILE_FONT_TOO_SMALL",
                        "severity": "error",
                        "elementId": str(el.get("id", "<text>")),
                        "message": (
                            f"Text '{el.get('id')}' fontSize={fsize:.0f}px scales to {eff_px:.1f}px "
                            f"at {preset['display_col_px']:.0f}px article column (< {preset['min_display_px']:.0f}px "
                            f"at canvas width {svg_w:.0f}px); increase fontSize (>=18px at 1000px width) or narrow canvas"
                        ),
                    })

    return output_path, issues


def main() -> None:
    ensure_runtime_And_reexec()

    parser = argparse.ArgumentParser(description="Render & lint Excalidraw diagrams across doc/blog presets")
    parser.add_argument("input", type=Path, help="Path to .excalidraw JSON file")
    parser.add_argument("--preset", "-p", choices=sorted(PRESETS.keys()), default="readme", help="Genre preset (default: readme)")
    parser.add_argument("--output", "-o", type=Path, default=None, help="Output PNG path (default: <input>.png)")
    parser.add_argument("--svg", type=Path, default=None, help="Optional standalone SVG output path")
    parser.add_argument("--scale", "-s", type=int, default=2, help="Device scale factor for PNG (default: 2)")
    parser.add_argument("--mobile-preview", action="store_true", help="Also emit .700w.png and .343w.png column previews")
    parser.add_argument("--no-card", action="store_true", help="Disable outer rounded card frame")
    parser.add_argument("--no-lint", action="store_true", help="Report geometry/preset issues without failing exit code")
    args = parser.parse_args()

    if not args.input.is_file():
        print(f"ERROR: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    png_path, issues = render_and_lint(
        excalidraw_path=args.input.resolve(),
        preset_name=args.preset,
        output_path=args.output.resolve() if args.output else None,
        svg_path=args.svg.resolve() if args.svg else None,
        scale=args.scale,
        mobile_preview=args.mobile_preview,
        no_Card=args.no_card,
    )

    print(f"rendered: {png_path}")
    if args.svg:
        print(f"svg:      {args.svg.resolve()}")
    if args.mobile_preview:
        print(f"previews: {png_path.with_name(png_path.stem + '.700w.png')} , {png_path.with_name(png_path.stem + '.343w.png')}")

    if not issues:
        print(f"audit[{args.preset}]: PASS (0 issues)")
        return

    print(f"audit[{args.preset}]: FAIL ({len(issues)} issue(s))", file=sys.stderr)
    for item in issues:
        print(f"  - [{item['code']}] {item['message']}", file=sys.stderr)

    if not args.no_lint:
        sys.exit(2)


if __name__ == "__main__":
    main()
