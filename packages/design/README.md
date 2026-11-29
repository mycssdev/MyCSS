# MyCSS Design

## Default typeface: Cascade Sans

Since tokens v2.20 the default typeface is **Cascade Sans**, loaded by
`dist/css/mycss.css` from `dist/fonts/cascade-sans/`. Keep the `css/` and
`fonts/` folders side by side when you copy `dist/`.

Cascade Sans is the MyCSS name for TikTok Sans, Copyright 2024 TikTok Inc.,
licensed under the SIL Open Font License 1.1. See
[`dist/fonts/cascade-sans/`](dist/fonts/cascade-sans/README.md) for the
licence and what the file contains. MyCSS is not affiliated with or endorsed
by TikTok.

Other built-in typefaces (`data-typeface="montserrat|inter|geist|roboto|system"`)
are not shipped as files; load them yourself or they fall back to the system font.
