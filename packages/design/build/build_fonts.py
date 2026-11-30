#!/usr/bin/env python3
"""Build the Cascade Sans web font shipped with MyCSS.

Cascade Sans is the MyCSS name for TikTok Sans (Copyright 2024 TikTok Inc.,
SIL Open Font License 1.1, no Reserved Font Name). The name lives in CSS only
(@font-face font-family); the font's own name table is left as upstream wrote
it, so the copyright and licence strings stay inside the file.

What this does to the upstream variable font:
  - pins width (wdth) at 100, removing that axis
  - keeps weight (wght 300-900), optical size (opsz 12-36) and slant (slnt -6-0)
  - compresses to WOFF2
The glyph set is not subset.

Optical size is kept on purpose: upstream's default is opsz 36 (the display
cut) and the text cut at opsz 12 sets about 12% wider. Pinning the axis would
make either body text too tight or headings too loose. Browsers pick the
optical size from the font size on their own (font-optical-sizing: auto).

Slant is kept so italic text gets the designed 6 degree oblique and not a
browser-synthesised one. The @font-face in src/scss/_fonts.scss declares
font-style: oblique 0deg 6deg, which maps font-style: italic onto the axis.

Usage (needs: pip install fonttools brotli):
  python build_fonts.py "<TikTokSans[opsz,slnt,wdth,wght].ttf>" <OFL.txt> <out dir>

Source used for the committed file:
  https://github.com/google/fonts  ofl/tiktoksans  (commit 5026800714d0, 2026-11-26)
  upstream https://github.com/tiktok/TikTokSans commit 1cfe2b707a03, font Version 4.000
  sha256 0e7f0a3e924c9a86478fc6fc2946de2e4ab8fc704ed72ee40434ade94bb9b0c6
"""
import hashlib
import shutil
import sys
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

SOURCE_SHA256 = "0e7f0a3e924c9a86478fc6fc2946de2e4ab8fc704ed72ee40434ade94bb9b0c6"
OUT_NAME = "cascade-sans-variable.woff2"


def main(src, ofl, out_dir):
    src, ofl, out_dir = Path(src), Path(ofl), Path(out_dir)
    digest = hashlib.sha256(src.read_bytes()).hexdigest()
    if digest != SOURCE_SHA256:
        print(f"note: source sha256 {digest} differs from the recorded one; "
              "update SOURCE_SHA256 and the README if this is a newer upstream release")
    font = TTFont(src)
    font = instancer.instantiateVariableFont(font, {"wdth": 100})
    axes = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue) for a in font["fvar"].axes}
    assert set(axes) == {"wght", "opsz", "slnt"}, axes
    out_dir.mkdir(parents=True, exist_ok=True)
    font.flavor = "woff2"
    font.save(out_dir / OUT_NAME)
    shutil.copyfile(ofl, out_dir / "OFL.txt")
    size = (out_dir / OUT_NAME).stat().st_size
    print(f"wrote {out_dir / OUT_NAME} ({size / 1024:.0f} KB) axes {axes}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
