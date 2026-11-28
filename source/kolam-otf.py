#!/usr/bin/env python3
"""Build the installable Margazhi font family from the TikZ kolam glyphs.

Usage (from the repository root):

  python3 source/kolam-otf.py fonts/otf [Regular|Bold ...]

writes fonts/otf/Margazhi-Regular.otf (strands 1.5pt, as in the TikZ glyphs) and
fonts/otf/Margazhi-Bold.otf (strands 2.5pt), one family with two weights; name
styles to build only those.

Uppercase A-Z are the filled glyphs (faces solid in the text colour) and
lowercase a-z the outline glyphs (strands and pulli only).  The geometric
designs follow the same rule: 1 2 3 4 5 6 7 8 9 0 - = give outlines and the
same keys with shift (US layout) give the filled designs.  Each glyph is
written by kolam-glyphs.py in black on white, compiled with LaTeX, converted
to SVG with pdftocairo, and the SVG is replayed in paint order: black paint
adds to the glyph, white paint removes from it.  Needs latexmk, pdftocairo,
fontTools and shapely.
"""

import importlib.util
import math
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import shapely
import shapely.affinity
from shapely.geometry import LineString, Polygon
from shapely.geometry.polygon import orient
from fontTools.agl import UV2AGL
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib.tables.O_S_2f_2 import Panose
from fontTools.pens.t2CharStringPen import T2CharStringPen

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "latex")
UNIT = 100  # font units per pulli spacing
MARGIN = .6  # grid units of bounding box around the pulli in kolam-glyphs.py documents
FLATNESS = .3  # largest distance in font units between a curve and its polyline
SPACE = 400  # advance width of the space
DESCENT = 150  # line gap below the baseline, in font units
ASCENT = 920  # above the tallest glyph of either weight, so both weights share line metrics
FAMILY = "Margazhi"  # the font family name
COPYRIGHT = "Copyright 2026 Aalok Thakkar"
PROJECT_URL = "https://github.com/aalok-thakkar/margazhi"
USE_TYPO_METRICS = 0x80  # fsSelection bit 7: line spacing from the typo metrics, so winDescent can be 0 (no outline goes below the baseline)
STYLES = {"Regular": ("1.5pt", 400, 0x40, 0), "Bold": ("2.5pt", 700, 0x20, 1)}  # line width, weight class, fsSelection, macStyle
NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def load_glyphs():
    """Import source/kolam-glyphs.py as a module."""
    spec = importlib.util.spec_from_file_location("kolam_glyphs", os.path.join(HERE, "kolam-glyphs.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def glyph_tex(glyphs, name: str, filled: bool, line_width: str = "1.5pt") -> str:
    """The TikZ document for one glyph (a letter or a design) in black on white."""
    glyphs.PAPER, glyphs.INK, glyphs.FACE = "FFFFFF", "000000", "000000"
    glyphs.FILL_FACES = filled
    glyphs.LINE_WIDTH = line_width
    return glyphs.glyphs_tex([name], f"{name} for the OTF")


def letter_svg(tex: str, workdir: str, stem: str) -> str:
    """Compile a TikZ document and return the SVG text of its page."""
    with open(os.path.join(workdir, stem + ".tex"), "w") as handle:
        handle.write(tex)
    env = dict(os.environ, TEXINPUTS=TEX + os.pathsep)
    subprocess.run(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", stem + ".tex"],
                   cwd=workdir, env=env, check=True, capture_output=True)
    subprocess.run(["pdftocairo", "-svg", stem + ".pdf", stem + ".svg"], cwd=workdir, check=True)
    with open(os.path.join(workdir, stem + ".svg")) as handle:
        return handle.read()


def parse_matrix(text: str) -> tuple:
    """The affine matrix (a, b, c, d, e, f) of an SVG transform attribute."""
    if not text:
        return (1, 0, 0, 1, 0, 0)
    return tuple(float(v) for v in NUMBER.findall(text.split("matrix", 1)[1]))


def apply_matrix(m: tuple, x: float, y: float) -> tuple[float, float]:
    """Map a point through an affine matrix."""
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def cubic_points(p0, p1, p2, p3, scale: float) -> list[tuple[float, float]]:
    """Points along a cubic Bezier, after p0, close enough to the curve."""
    hull = math.dist(p0, p1) + math.dist(p1, p2) + math.dist(p2, p3)
    steps = max(2, math.ceil(math.sqrt(hull * scale / FLATNESS) * 1.5))
    points = []
    for i in range(1, steps + 1):
        t = i / steps
        u = 1 - t
        points.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                       u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return points


def subpaths(d: str, m: tuple, scale: float) -> list[tuple[list, bool]]:
    """Polylines of an SVG path (only M, L, C, Z, as pdftocairo writes) with closed flags."""
    tokens = re.findall(r"[MLCZ]|" + NUMBER.pattern, d)
    result, current, i = [], [], 0
    while i < len(tokens):
        op = tokens[i]
        if op == "M":
            if len(current) > 1:
                result.append((current, False))
            current = [apply_matrix(m, float(tokens[i + 1]), float(tokens[i + 2]))]
            i += 3
        elif op == "L":
            current.append(apply_matrix(m, float(tokens[i + 1]), float(tokens[i + 2])))
            i += 3
        elif op == "C":
            ctrl = [apply_matrix(m, float(tokens[i + k]), float(tokens[i + k + 1])) for k in (1, 3, 5)]
            current += cubic_points(current[-1], *ctrl, scale)
            i += 7
        elif op == "Z":
            if len(current) > 1:
                result.append((current, True))
            current = [current[0]] if current else []
            i += 1
        else:
            raise ValueError(f"unexpected path token {op}")
    if len(current) > 1:
        result.append((current, False))
    return result


def fill_shape(paths: list[tuple[list, bool]], even_odd: bool):
    """The region an SVG fill paints; nonzero is taken as the union of the subpaths."""
    shape = shapely.Polygon()
    for points, _ in paths:
        if len(points) < 3:
            continue
        ring = shapely.make_valid(Polygon(points))
        shape = shape.symmetric_difference(ring) if even_odd else shape.union(ring)
    return shape


def stroke_shape(paths: list[tuple[list, bool]], width: float):
    """The region an SVG stroke paints, with round caps to close the joints between pieces."""
    pieces = [LineString(points + ([points[0]] if closed else [])).buffer(width / 2, quad_segs=16)
              for points, closed in paths if LineString(points).length > 0]
    return shapely.union_all(pieces) if pieces else shapely.Polygon()


def colour_value(text: str | None) -> str | None:
    """'black' or 'white' for an SVG colour, None when not painted."""
    if text is None or text == "none":
        return None
    values = [float(v) for v in NUMBER.findall(text)]
    if all(v == 0 for v in values):
        return "black"
    if all(v == 100 for v in values):
        return "white"
    raise ValueError(f"unexpected colour {text}")


def paint_region(svg: str, scale: float):
    """Replay the SVG paths in order and return the black region in SVG points."""
    root = ET.fromstring(svg)
    region = shapely.Polygon()
    for element in root.iter("{http://www.w3.org/2000/svg}path"):
        if element.get("d") is None or element.get("clip-rule") is not None:
            continue
        paths = subpaths(element.get("d"), parse_matrix(element.get("transform")), scale)
        fill = colour_value(element.get("fill", "rgb(0%,0%,0%)"))
        if fill:
            shape = fill_shape(paths, element.get("fill-rule") == "evenodd")
            region = region.union(shape) if fill == "black" else region.difference(shape)
        stroke = colour_value(element.get("stroke"))
        if stroke:
            width = float(element.get("stroke-width")) * abs(parse_matrix(element.get("transform"))[0])
            shape = stroke_shape(paths, width)
            region = region.union(shape) if stroke == "black" else region.difference(shape)
    return region


def font_region(svg: str, columns: int, rows: int):
    """The glyph region in font units, the bottom-left pulli at (UNIT, UNIT / 2)."""
    root = ET.fromstring(svg)
    width_pt = float(root.get("viewBox").split()[2])
    height_pt = float(root.get("viewBox").split()[3])
    per_unit = width_pt / (columns - 1 + 2 * MARGIN)
    scale = UNIT / per_unit
    region = paint_region(svg, scale)
    # SVG y runs down from the top of the bounding box at grid y = rows - 1 + MARGIN.
    region = shapely.affinity.affine_transform(
        region, [scale, 0, 0, -scale, UNIT - MARGIN * UNIT, (height_pt * scale) - MARGIN * UNIT + UNIT / 2])
    return shapely.set_precision(shapely.make_valid(region), 1)


def charstring(region, advance: int):
    """A CFF charstring for a region; exteriors counter-clockwise, holes clockwise."""
    pen = T2CharStringPen(advance, None)
    polygons = getattr(region, "geoms", [region])
    for polygon in polygons:
        if polygon.geom_type != "Polygon" or polygon.is_empty:
            continue
        polygon = orient(polygon, 1.0)
        for ring in [polygon.exterior, *polygon.interiors]:
            points = [(round(x), round(y)) for x, y in ring.coords[:-1]]
            pen.moveTo(points[0])
            for point in points[1:]:
                pen.lineTo(point)
            pen.closePath()
    return pen.getCharString()


def notdef_charstring():
    """A plain box for characters the font lacks."""
    pen = T2CharStringPen(600, None)
    for ring in [[(50, 0), (550, 0), (550, 800), (50, 800)], [(100, 50), (100, 750), (500, 750), (500, 50)]]:
        pen.moveTo(ring[0])
        for point in ring[1:]:
            pen.lineTo(point)
        pen.closePath()
    return pen.getCharString()


def build(directory: str, style: str) -> None:
    """Render every letter and design, filled and as an outline, and write Margazhi-<style>.otf."""
    line_width, weight, selection, mac_style = STYLES[style]
    glyphs = load_glyphs()
    charstrings = {".notdef": notdef_charstring(), "space": T2CharStringPen(SPACE, None).getCharString()}
    metrics = {".notdef": (600, 50), "space": (SPACE, 0)}
    cmap = {32: "space", 0xA0: "space"}
    order = [".notdef", "space"]
    with tempfile.TemporaryDirectory() as workdir:
        for source, filled_key, outline_key in glyphs.font_glyphs():
            rows = glyphs.GLYPHS[source]
            columns = len(rows[0])
            advance = (columns + glyphs.GAP) * UNIT
            for key, filled in [(filled_key, True), (outline_key, False)]:
                name = UV2AGL[ord(key)]
                svg = letter_svg(glyph_tex(glyphs, source, filled, line_width), workdir, name)
                region = font_region(svg, columns, len(rows))
                if region.bounds[3] > ASCENT:
                    raise SystemExit(f"{style} {name}: top {region.bounds[3]} above ASCENT {ASCENT}")
                charstrings[name] = charstring(region, advance)
                metrics[name] = (advance, int(region.bounds[0]))
                cmap[ord(key)] = name
                order.append(name)
                print(f"{style} {key} {name}: {len(getattr(region, 'geoms', [region]))} part(s), "
                      f"bounds {[int(v) for v in region.bounds]}", file=sys.stderr)
    ps_name = f"{FAMILY}-{style}"
    fb = FontBuilder(1000, isTTF=False)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    names = {"familyName": FAMILY, "styleName": style, "uniqueFontIdentifier": ps_name,
             "fullName": f"{FAMILY} {style}", "psName": ps_name, "version": "Version 1.000",
             "copyright": COPYRIGHT, "designer": "Aalok Thakkar",
             "licenseDescription": "This Font Software is licensed under the SIL Open Font License, "
                                   "Version 1.1. This license is available with a FAQ at: "
                                   "https://openfontlicense.org",
             "licenseInfoURL": "https://openfontlicense.org",
             "manufacturer": "Aalok Thakkar", "vendorURL": PROJECT_URL, "designerURL": PROJECT_URL,
             "sampleText": "MARGAZHI margazhi 4$7&"}
    fb.setupCFF(ps_name, {"FullName": f"{FAMILY} {style}", "FamilyName": FAMILY, "Weight": style,
                          "Notice": COPYRIGHT},
                {name: charstrings[name] for name in order}, {})
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ASCENT, descent=-DESCENT)
    fb.setupNameTable(names, mac=False)
    panose = Panose()
    panose.bFamilyType = 4  # decorative
    fb.setupOS2(sTypoAscender=ASCENT, sTypoDescender=-DESCENT, sTypoLineGap=0, usWinAscent=ASCENT,
                usWinDescent=0, version=4, sCapHeight=ASCENT, sxHeight=ASCENT, usWeightClass=weight,
                fsSelection=selection | USE_TYPO_METRICS, fsType=0, achVendID="NONE", panose=panose,
                ulUnicodeRange1=0b11,  # Basic Latin and Latin-1 Supplement (the no-break space)
                ulCodePageRange1=1)  # Latin 1
    fb.setupPost()
    fb.updateHead(macStyle=mac_style)
    os.makedirs(directory, exist_ok=True)
    fb.save(os.path.join(directory, ps_name + ".otf"))


if __name__ == "__main__":
    if len(sys.argv) < 2 or any(style not in STYLES for style in sys.argv[2:]):
        raise SystemExit(__doc__)
    for style in sys.argv[2:] or list(STYLES):
        build(sys.argv[1], style)
