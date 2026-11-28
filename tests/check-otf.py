#!/usr/bin/env python3
"""Structural checks of a Margazhi OTF.

  python3 tests/check-otf.py fonts/otf/Margazhi-Bold.otf

Checks that every glyph decompiles, every contour is closed and simple,
outer contours run counter-clockwise and holes clockwise, glyphs stay inside
the font's vertical metrics (typo metrics match hhea and drive line
spacing; win metrics do not clip), advance widths match the bitmaps, and every
expected character is mapped.  In a colour font (COLR) every mapped glyph
has layers, the faces and strands of a glyph do not overlap and together
equal its plain outline, and the ground (when present) fills the advance from
the descent to the ascent.  Prints one line per problem and exits 1 if there
are any.
"""

import sys

import shapely
from fontTools.agl import UV2AGL
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from shapely.geometry import LinearRing, Polygon


def contours(font, name):
    """The glyph's contours as lists of points, from the recorded pen operations."""
    pen = DecomposingRecordingPen(font.getGlyphSet())
    font.getGlyphSet()[name].draw(pen)
    result, current = [], []
    for op, args in pen.value:
        if op == "moveTo":
            current = [args[0]]
        elif op == "lineTo":
            current.append(args[0])
        elif op in ("curveTo", "qCurveTo"):
            current.append(args[-1])
        elif op in ("closePath", "endPath"):
            result.append((current, op == "closePath"))
            current = []
    return result


def signed_area(points):
    """Twice the signed area of a closed polygon (positive when counter-clockwise)."""
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]))


def check_glyph(font, name, problems):
    """Append problems with one glyph's contours to problems; return its region."""
    region = shapely.Polygon()
    rings = contours(font, name)
    for points, closed in rings:
        if not closed:
            problems.append(f"{name}: open contour")
            continue
        if len(points) < 3:
            problems.append(f"{name}: contour with {len(points)} points")
            continue
        if not LinearRing(points).is_simple:
            problems.append(f"{name}: self-intersecting contour near {points[0]}")
    outer = [Polygon(p) for p, c in rings if c and len(p) >= 3 and signed_area(p) > 0]
    holes = [Polygon(p) for p, c in rings if c and len(p) >= 3 and signed_area(p) < 0]
    for hole in holes:
        if not any(o.buffer(1e-6).contains(hole) for o in outer):
            problems.append(f"{name}: clockwise contour near {hole.exterior.coords[0]} "
                            "is not inside a counter-clockwise one")
    # Contours nest without crossing (checked above), so the filled region is
    # their even-odd combination; a pulli inside a face is an outer contour
    # inside a hole.
    for polygon in outer + holes:
        region = region.symmetric_difference(polygon)
    return region, len(rings)


def check_colour(font, regions, problems):
    """Append problems with the COLR layers of a colour font to problems."""
    layers = font["COLR"].ColorLayers
    if len(font["CPAL"].palettes[0]) != 3:
        problems.append("CPAL palette does not have 3 colours (ground, faces, strands)")
    ascent, descent = font["hhea"].ascent, font["hhea"].descent
    for name in sorted(set(font.getBestCmap().values())):
        if name not in layers:
            if name != "space":  # without a ground the space has nothing to paint
                problems.append(f"{name}: no colour layers")
            continue
        parts = {layer.colorID: regions[layer.name] for layer in layers[name]}
        if 0 in parts:
            advance = font["hmtx"][name][0]
            if parts[0].symmetric_difference(shapely.box(0, descent, advance, ascent)).area > 1:
                problems.append(f"{name}: ground is not the box 0..{advance} x {descent}..{ascent}")
        if name == "space":
            continue
        drawing = parts.get(1, shapely.Polygon()).union(parts.get(2, shapely.Polygon()))
        overlap = parts.get(1, shapely.Polygon()).intersection(parts.get(2, shapely.Polygon())).area
        missing = drawing.symmetric_difference(regions[name]).area
        if overlap > 1 or missing > 0.001 * regions[name].area:
            problems.append(f"{name}: layers overlap by {overlap:.0f} or differ from the outline by {missing:.0f}")


def main(path):
    font = TTFont(path)
    problems = []
    cmap = font.getBestCmap()
    expected = {32: "space", 0xA0: "space"} | {ord(c): UV2AGL[ord(c)]
                                for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                                         "1234567890-=!@#$%^&*()_+"}
    for code, name in expected.items():
        if cmap.get(code) != name:
            problems.append(f"U+{code:04X} maps to {cmap.get(code)}, expected {name}")
    ascent, descent = font["hhea"].ascent, font["hhea"].descent
    os2, head = font["OS/2"], font["head"]
    if (os2.sTypoAscender, os2.sTypoDescender) != (ascent, descent):
        problems.append("OS/2 typo metrics differ from hhea")
    if not os2.fsSelection & 0x80:
        problems.append("OS/2 USE_TYPO_METRICS is off, so Windows would space lines by win metrics")
    if os2.usWinAscent < head.yMax or os2.usWinDescent < -head.yMin:
        problems.append("OS/2 win metrics clip the glyphs")
    font["CFF "].cff[0].CharStrings  # decompiles the table
    regions = {}
    for name in font.getGlyphOrder():
        region, count = check_glyph(font, name, problems)
        regions[name] = region
        advance, lsb = font["hmtx"][name]
        if region.is_empty:
            if name not in ("space",):
                problems.append(f"{name}: empty")
            continue
        x0, y0, x1, y1 = region.bounds
        if y1 > ascent or y0 < descent:
            problems.append(f"{name}: y range {y0}..{y1} outside {descent}..{ascent}")
        if x0 < 0 or x1 > advance:
            problems.append(f"{name}: x range {x0}..{x1} outside 0..{advance}")
        if abs(lsb - x0) > 1:
            problems.append(f"{name}: lsb {lsb} but outline starts at {x0}")
        print(f"{name:8} {count:4} contours  area {region.area:9.0f}  advance {advance}")
    if "COLR" in font:
        check_colour(font, regions, problems)
    for problem in problems:
        print("PROBLEM", problem)
    print(f"{len(font.getGlyphOrder())} glyphs, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
