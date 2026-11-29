# Changelog

## 1.101 (2026-11-29)

- S: the middle bar's top-right corner is rounded, and the red is 4 cells on
  the top and bottom bars, 3 on each side and 3 in the centre.
- U: both sides have red 3 over 3, so the letter is mirror symmetric.
- The other glyphs are unchanged.

## 1.100 (2026-11-29)

- Colour fonts, Regular and Bold: Margazhi Color (white strands, red ochre
  faces, earth-brown ground) and Margazhi Color Light (earth-brown strands,
  red ochre faces, no ground). COLR/CPAL layers over the plain outlines.
- Kerning for FJ, LT, LY, TJ, YJ, AT, DI, DT, FA, LV, PJ, QT, QV, QY, TA and
  VJ, in every case combination.
- The "Try it" box on the demo page draws any text in colour and saves it as
  PNG or SVG.
- The plain glyph outlines are unchanged.

## 1.000 (2026-11-28)

First public release.

- Margazhi Regular (1.5pt strands) and Margazhi Bold (2.5pt strands).
- A–Z filled, a–z outline, twelve geometric designs on `1`–`0`, `-`, `=`
  (outline) and their shifted keys (filled), space and no-break space.
- OTF, WOFF2 and WOFF files; CSS for the web.
- `margazhi.sty`: draws the letters and designs with TikZ in colour, with
  `\margazhi`, `\margazhidesign` and `\margazhisetup`.
