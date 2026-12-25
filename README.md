# Stardrift Dark

A dark Firefox theme with a slowly drifting starfield.

**[Get it on Firefox Add-ons](https://addons.mozilla.org/en-US/firefox/addon/stardrift-dark/)**

![Stardrift Dark in Firefox](docs/preview.png)

## Features
- Black and neutral gray interface with an animated star background
- Clear active tab, bookmark separators and address bar focus
- Horizontal and vertical tabs, with stars down the whole sidebar
- No scripts, permissions or data collection

Requires desktop Firefox 142 or newer.

## Build from source
    python3 scripts/build.py

This creates two packages in `dist/`: the animated theme, and a still **Lite**
version (not on the store). To try one, open
`about:debugging#/runtime/this-firefox`, choose **Load Temporary Add-on** and
select the zip.

## License and credits
This project’s own work is [MIT](LICENSE). Based on
[Dark Space](https://github.com/nicoth-in/Dark-Space-Theme) by Artyom Polyanskiy.
His colors and the CC0 star imagery are covered in [CREDITS.md](CREDITS.md).
