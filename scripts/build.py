#!/usr/bin/env python3
"""Builds both editions from one palette. Run: python3 scripts/build.py"""
import json, pathlib, shutil, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "1.1.0"
# Colors come from the original Dark Space manifest. Only tab_selected (0.10 -> 0.13)
# tab_line (0.05 -> 0.14), toolbar_field_border_focus (#303030 -> #505050) and
# toolbar_vertical_separator (0.06 -> 0.16) are changed.
COLORS = {
    "button_background_active": "#333333",
    "button_background_hover": "#282828",
    "bookmark_text": "rgba(255, 255, 255, 0.8)",
    "frame": "#000000",
    "frame_inactive": "#000000",
    "icons": "rgba(255, 255, 255, 0.8)",
    "icons_attention": "#9400ff",
    "ntp_background": "#000000",
    "ntp_text": "rgba(255, 255, 255, 0.8)",
    "popup": "#101010",
    "popup_border": "#303030",
    "popup_highlight": "#303030",
    "popup_highlight_text": "white",
    "popup_text": "rgba(255, 255, 255, 0.8)",
    "sidebar": "#101010",
    "sidebar_border": "#303030",
    "sidebar_highlight": "#303030",
    "sidebar_highlight_text": "white",
    "sidebar_text": "rgba(255, 255, 255, 0.8)",
    "tab_background_text": "#aaaaaa",
    "tab_loading": "white",
    "tab_selected": "rgba(200, 200, 200, 0.13)",
    "tab_text": "#ffffff",
    "tab_line": "rgba(255, 255, 255, 0.14)",
    "toolbar": "rgba(18, 18, 18, 0.8)",
    "toolbar_bottom_separator": "#101010",
    "toolbar_field": "#000000",
    "toolbar_field_border": "transparent",
    "toolbar_field_border_focus": "#505050",
    "toolbar_field_focus": "#111111",
    "toolbar_field_highlight": "#333333",
    "toolbar_field_highlight_text": "white",
    "toolbar_field_text": "rgba(255, 255, 255, 0.8)",
    "toolbar_field_text_focus": "white",
    "toolbar_top_separator": "rgba(18, 18, 18, 0.0)",
    "toolbar_vertical_separator": "rgba(255, 255, 255, 0.16)"
}

EDITIONS = {
    "stardrift": ("Stardrift Dark", "stardrift@arslan.themes", "img/stars.png",
                  "A readable dark theme with a slowly drifting starfield."),
    "stardrift-lite": ("Stardrift Dark Lite", "stardrift-lite@arslan.themes", "img/stars-still.png",
                       "A readable dark theme with a still starfield. No animation."),
}

def manifest(name, addon_id, image, description):
    return {
        "manifest_version": 2, "name": name, "version": VERSION,
        "description": description, "author": "Arslan",
        "icons": {"64": "icon-64.png", "128": "icon.png"},
        "browser_specific_settings": {"gecko": {
            "id": addon_id, "strict_min_version": "142.0",
            "data_collection_permissions": {"required": ["none"]}}},
        "theme": {
            "images": {"additional_backgrounds": [image]},
            "properties": {
                "additional_backgrounds_alignment": ["right top"],
                "additional_backgrounds_tiling": ["repeat"],
                "color_scheme": "dark", "content_color_scheme": "system"},
            "colors": COLORS},
    }

dist = ROOT / "dist"
shutil.rmtree(dist, ignore_errors=True)
for slug, args in EDITIONS.items():
    out = dist / slug
    (out / "img").mkdir(parents=True)
    (out / "manifest.json").write_text(json.dumps(manifest(*args), indent=2) + "\n")
    for rel in ("icon.png", "icon-64.png", args[2]):
        shutil.copy(ROOT / "src" / rel, out / rel)
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    with zipfile.ZipFile(dist / f"{slug}-{VERSION}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(out.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out))
    print("built", slug)
