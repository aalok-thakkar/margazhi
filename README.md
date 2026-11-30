# Margazhi

![MARGAZHI](specimen/words/margazhi.png)

A typeface drawn as pulli kolam, the South Indian floor drawing in which a
strand loops around a grid of dots (pulli). It is named after Margazhi, the
Tamil month (mid-December to mid-January) when kolams are drawn in front of
homes every morning.

Each letter is a kolam on a grid ten pulli tall (the designs are nine),
generated from a rule: a gate between two pulli is closed exactly when it lies
between two cells of the same channel, and every closed channel of two or more
cells is filled.

![Specimen](specimen/specimen.png)

- **Uppercase** letters are filled: the enclosed channels are solid.
- **Lowercase** letters are outlines: strands and pulli only.
- **Designs**: twelve geometric kolams sit on the number row. The plain key
  gives the outline and the same key with Shift gives the filled design.
- **Two weights**: Margazhi Regular (thin strands) and Margazhi Bold (thicker
  strands). The Bold button in most apps switches between them.
- **Colour fonts**: Margazhi Color has white strands and red ochre faces on an
  earth-brown ground that fills the line. Margazhi Color Light has earth-brown
  strands and red ochre faces with no ground, for white pages. Both come in
  Regular and Bold. Apps without colour font support show them in one colour.
- **Kerning** for sixteen pairs such as LT, TA and FJ, in every case
  combination.

Version 2.000. The font has A–Z, a–z, the twelve designs and the space; it has
no digits or punctuation as such.

**Download:** the latest zip is on the
[releases page](https://github.com/aalok-thakkar/margazhi/releases). Try it in
the browser on the [demo page](https://aalok-thakkar.github.io/margazhi/),
where you can type any text and save it in colour as PNG or SVG.

## Designs

| Outline key | Filled key (US layout) | Design |
| --- | --- | --- |
| `1` | `!` | small square |
| `2` | `@` | small diamond |
| `3` | `#` | twin diamonds |
| `4` | `$` | flower of four diamonds |
| `5` | `%` | triangle |
| `6` | `^` | flower with a filled centre |
| `7` | `&` | star |
| `8` | `*` | diamond ring |
| `9` | `(` | three diamonds, for borders |
| `0` | `)` | diamond with four loose pulli |
| `-` | `_` | square in a diamond ring |
| `=` | `+` | two diamonds stacked |

## Installing

The fonts are in `fonts/otf` (in the zip and in this repository).

- **macOS**: double-click `Margazhi-Regular.otf` and `Margazhi-Bold.otf` (and
  the `MargazhiColor` and `MargazhiColorLight` files for colour) and choose
  Install, or copy them to `~/Library/Fonts`.
- **Windows**: right-click each file and choose Install (or Install for all
  users).
- **Linux**: copy them to `~/.local/share/fonts` and run `fc-cache -f`.

Restart any app that was open, then choose "Margazhi", "Margazhi Color" or
"Margazhi Color Light" from its font menu.

The colour fonts use COLR/CPAL layers. They show in colour in Pages, Keynote,
TextEdit, Microsoft Office, Figma and current web browsers. The ground of
Margazhi Color fills the line from its descent to its ascent, so lines touch
at single line spacing and show brown stripes between them at wider spacing.

## On the web

Copy `fonts/web` to your site and add:

```html
<link rel="stylesheet" href="fonts/web/margazhi.css">
<p style="font-family: Margazhi">MARGAZHI margazhi 4$7&amp;</p>
```

`font-weight: 700` selects Margazhi Bold. The same CSS defines
`font-family: "Margazhi Color"` and `"Margazhi Color Light"`. `index.html` is a
sample page.

## In LaTeX

With LuaLaTeX or XeLaTeX, use the installed fonts through fontspec:

```latex
\usepackage{fontspec}
\newfontfamily\margazhifont{Margazhi}[HyphenChar=None]
... {\margazhifont MARGAZHI margazhi} {\margazhifont\bfseries MARGAZHI} ...
```

`HyphenChar=None` stops TeX from hyphenating words set in Margazhi: the font
has no hyphen, and the `-` key is a design.

LuaLaTeX shows the colour fonts in colour with the `colr` feature:
`\newfontfamily\margazhicolor{Margazhi Color}[HyphenChar=None,RawFeature=+colr]`.

The `latex` folder also has `margazhi.sty`, which draws the letters with TikZ
(through `kolam-tikz.sty`) in colour, with red channels by default. It works
with pdfLaTeX, LuaLaTeX and XeLaTeX:

```latex
\usepackage{margazhi}
\margazhi{MARGAZHI margazhi}               % filled and outline letters
\margazhi[bold,height=2em]{MARGAZHI}       % thicker strands, larger
\margazhi[ink=blue,face=orange]{4\$7\&}    % colours; escape # $ % & _
\margazhidesign*{4}                        % design 4, filled
```

Keys: `ink` (strands and pulli, default the text colour), `face` (channels,
default #A43C0E), `height` (default 1em), `bold`, `regular`, and
`line width`; `\margazhisetup{...}` sets them for the rest of the document.
See `latex/margazhi-example.tex`.

To use it, put `latex/margazhi.sty` and `latex/kolam-tikz.sty` next to your
document or in your local `texmf` tree.

pdfLaTeX and LuaLaTeX are the best engines for `margazhi.sty`. XeLaTeX keeps
every new letter, colour and weight in memory until its page is finished, so a
page with more than about 25 of them stops with "TeX capacity exceeded". Run
XeLaTeX with more memory in that case:

```bash
extra_mem_bot=30000000 xelatex file.tex
```

## Building from source

Every glyph is generated. `source/kolam-glyphs.py` holds the pulli bitmap and
the channels of each glyph; it writes TikZ drawings that `latex/kolam-tikz.sty`
renders. kolam-tikz, a TikZ package for pulli kolam, is developed at
[github.com/aalok-thakkar/kolam-tikz](https://github.com/aalok-thakkar/kolam-tikz).
`source/kolam-otf.py` compiles each drawing, converts it to SVG with
pdftocairo, and replays the paint as filled outlines (with shapely) to make the
OTF files. The glyph-by-glyph notes are in [catalog/README.md](catalog/README.md).

Requirements: Python 3 with `fonttools`, `shapely` and `brotli`; TeX Live with
`latexmk`, `pdflatex`, `lualatex` and `xelatex`; poppler (`pdftocairo`,
`pdftoppm`).

```bash
make fonts      # fonts/otf: Margazhi, Margazhi Color, Margazhi Color Light
make web        # fonts/web (WOFF2, WOFF and the glyph data of the Try it box)
make sty        # latex/margazhi.sty
make catalog    # catalog/: one sheet and notes per glyph
make samples    # specimen/words: the sample words in colour
make specimen   # specimen/specimen.pdf and .png
make test       # structural checks of all fonts, LaTeX test in three engines
make test-full  # also compares every glyph with its TikZ drawing, pixel by pixel
make release    # dist/Margazhi-<version>.zip
```

`tests/check-otf.py` checks contours, metrics, the character map and the
colour layers; `source/kern-audit.py` measures the gap of every capital pair
and proposes the kerning;
`tests/compare-otf.py` renders each glyph from the font and from TikZ and
reports pixels that do not match.

## Sample words

![MARGASHIRSHA](specimen/words/margashirsha.png)
![TIRUPPAVAI](specimen/words/tiruppavai.png)
![KOLAM](specimen/words/kolam.png)

## Related work

Kolam has inspired other typefaces. The Typecraft Initiative's
[Kolam](https://www.typecraftinitiative.org/), founded by Ishan Khosla, is a
decorative typeface based on sikku kolam and made with craft communities.
Margazhi is a separate design, generated from a pulli grid and a gate rule.

## License

The fonts (`fonts/`) are licensed under the SIL Open Font License 1.1; see
`OFL.txt`. You may use them for any purpose, including commercial work, and
embed them in documents and websites. The code (`source/`, `tests/`) and the
LaTeX files (`latex/`) are under the MIT License; see `LICENSE`.

Copyright 2026 Aalok Thakkar.
