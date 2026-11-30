# Cascade Sans

Cascade Sans is the MyCSS name for **TikTok Sans**, the default typeface of
MyCSS since tokens v2.20.

- Copyright 2024 TikTok Inc. (https://github.com/tiktok/TikTokSans)
- Licensed under the SIL Open Font License, Version 1.1. The full text is in
  `OFL.txt` in this folder and must stay with the font file.
- MyCSS is not affiliated with or endorsed by TikTok.

## What is in the file

`cascade-sans-variable.woff2` is a modified build of the upstream variable
font `TikTokSans[opsz,slnt,wdth,wght].ttf`, Version 4.000:

| | Upstream | This file |
|---|---|---|
| Weight (`wght`) | 300-900 | 300-900 |
| Optical size (`opsz`) | 12-36 | 12-36 |
| Width (`wdth`) | 75-150 | fixed at 100 |
| Slant (`slnt`) | -6-0 | -6-0 |
| Glyphs | 1,181 | 1,181 (not subset) |
| Format | TTF, 762 KB | WOFF2, 231 KB |

The name "Cascade Sans" exists only in CSS (`@font-face`). The font's internal
names, copyright and licence strings are unchanged. Upstream declares no
Reserved Font Name.

Italic is the font's own 6 degree oblique (the same letterforms, slanted), not
a separately drawn italic. The `@font-face` declares
`font-style: oblique 0deg 6deg`, so `font-style: italic` and `<em>` use the
slant axis and are not synthesised by the browser.

## Rebuild

`packages/design/build/build_fonts.py` (needs `pip install fonttools brotli`).
The source file, its commit and its SHA-256 are recorded at the top of that
script.
