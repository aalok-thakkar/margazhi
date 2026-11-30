# Changelog

## 2.000 (2026-11-30)

- Every capital is redrawn on a grid ten pulli tall instead of nine, and the
  lowercase outlines with them. Middle bars (A, B, E, F, G, H, P, R, S) sit on
  the two centre rows, so the counters above and below are equal and the bars
  line up across a word. The red pieces are redrawn to match.
- Kerning: PJ is -150 (was -50); the other fifteen pairs are unchanged.
- The twelve designs are unchanged and stay nine pulli tall.
- Line metrics: the ascent is 1020 units (was 920), so lines are taller.
- `margazhi.sty`: every box is ten rows tall, so the designs keep their size
  beside the letters.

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
