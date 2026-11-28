#!/usr/bin/env python3
"""Write the web fonts and the glyph data of the Try it box.

  python3 source/make-webfonts.py

Reads fonts/otf/Margazhi*.otf and writes a .woff2 and a .woff of each to
fonts/web.  Also writes fonts/web/margazhi-paths.json for the Try it box on
the demo page: for each weight, each character's advance width and the names
of its face and strand layers (from the COLR table of Margazhi Color), the
SVG path data of each layer once (font units, y up, relative coordinates),
and the kerning pairs.  WOFF2 needs the brotli
Python module.
"""

import glob
import json
import os

from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def relative_point(dx: int, dy: int) -> str:
    """A coordinate pair for SVG path data, with a space only where no minus sign separates the numbers."""
    return f"{dx}" + ("" if dy < 0 else " ") + f"{dy}"


def layer_path(font: TTFont, name: str) -> str:
    """Compact SVG path data of one glyph in font units: relative moves and lines, implicit repeats.

    The outlines are polygons (kolam-otf.py writes only straight segments), so
    each contour is one m followed by one l with every later point."""
    pen = RecordingPen()
    font.getGlyphSet()[name].draw(pen)
    parts, x, y, start = [], 0, 0, (0, 0)
    for op, args in pen.value:
        if op == "moveTo":
            (nx, ny), start = args[0], args[0]
            parts.append("m" + relative_point(round(nx - x), round(ny - y)))
            first = True
        elif op == "lineTo":
            nx, ny = args[0]
            dx, dy = round(nx - x), round(ny - y)
            separator = "l" if first else ("" if dx < 0 else " ")
            parts.append(separator + relative_point(dx, dy))
            first = False
        elif op == "closePath":
            parts.append("z")
            nx, ny = start
        else:
            raise ValueError(f"unexpected outline operation {op} in {name}")
        x, y = nx, ny
    return "".join(parts)


def kern_pairs(font: TTFont) -> dict[str, int]:
    """Kerning of pairs of characters, from the GPOS pair adjustments, keyed by the two characters."""
    if "GPOS" not in font:
        return {}
    by_name = {name: chr(code) for code, name in font.getBestCmap().items()}
    pairs = {}
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for table in lookup.SubTable:
            if table.Format != 1:
                continue
            for first, pair_set in zip(table.Coverage.glyphs, table.PairSet):
                for record in pair_set.PairValueRecord:
                    pairs[by_name[first] + by_name[record.SecondGlyph]] = record.Value1.XAdvance
    return pairs


def glyph_data(path: str) -> dict:
    """Advance, faces and strands of each mapped character of a Margazhi Color font, and its kerning."""
    font = TTFont(path)
    layers = font["COLR"].ColorLayers
    glyphs, paths = {}, {}
    for code, name in sorted(font.getBestCmap().items()):
        entry = {"advance": font["hmtx"][name][0]}
        for layer in layers.get(name, []):
            if layer.colorID in (1, 2):
                entry["face" if layer.colorID == 1 else "strand"] = layer.name
                if layer.name not in paths:
                    paths[layer.name] = layer_path(font, layer.name)
        glyphs[chr(code)] = entry
    return {"ascent": font["hhea"].ascent, "descent": -font["hhea"].descent, "glyphs": glyphs,
            "paths": paths, "kerning": kern_pairs(font)}


def main() -> None:
    web = os.path.join(ROOT, "fonts", "web")
    os.makedirs(web, exist_ok=True)
    data = {style.lower(): glyph_data(os.path.join(ROOT, "fonts", "otf", f"MargazhiColor-{style}.otf"))
            for style in ("Regular", "Bold")}
    target = os.path.join(web, "margazhi-paths.json")
    with open(target, "w") as handle:
        json.dump(data, handle, separators=(",", ":"))
    print(os.path.relpath(target, ROOT))
    for path in sorted(glob.glob(os.path.join(ROOT, "fonts", "otf", "Margazhi*.otf"))):
        stem = os.path.splitext(os.path.basename(path))[0]
        for flavor in ("woff2", "woff"):
            font = TTFont(path)
            font.flavor = flavor
            target = os.path.join(web, f"{stem}.{flavor}")
            font.save(target)
            print(os.path.relpath(target, ROOT))


if __name__ == "__main__":
    main()
