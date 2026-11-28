#!/usr/bin/env python3
"""Find letter pairs that sit too far apart and propose kerning.

  python3 source/kern-audit.py fonts/otf/Margazhi-Bold.otf [sheet.png]

For every pair of capitals the visible gap is the narrowest horizontal
distance between the two drawings, taken over the heights where both have
ink.  The gap of H followed by H (two straight sides) is the reference.  A
pair whose gap is at least STEP wider than the reference gets a proposed kern
that removes whole steps.  Lowercase letters have the same shapes, so the
same kerns apply to them.  With a second argument, writes a sheet of the
flagged pairs as set now, with half the extra space removed, and with all
of it removed.
"""

import string
import sys

import shapely
from fontTools.agl import UV2AGL
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

BAND = 10  # height of the horizontal bands, in font units
STEP = 50  # kerning is proposed in steps of half a pulli spacing
REFERENCE = ("H", "H")
PX_PER_UNIT = .12  # sheet scale


def glyph_region(font: TTFont, name: str):
    """The glyph as a shapely region (even-odd union of its contours)."""
    pen = DecomposingRecordingPen(font.getGlyphSet())
    font.getGlyphSet()[name].draw(pen)
    region, current = shapely.Polygon(), []
    for op, args in pen.value:
        if op == "moveTo":
            current = [args[0]]
        elif op == "lineTo":
            current.append(args[0])
        elif op == "closePath" and len(current) >= 3:
            region = region.symmetric_difference(shapely.make_valid(shapely.Polygon(current)))
    return region


def profiles(region, top: int) -> dict[int, tuple[float, float]]:
    """For each band (by its lower edge) with ink: the leftmost and rightmost ink."""
    result = {}
    for y in range(0, top, BAND):
        piece = region.intersection(shapely.box(-1000, y, 5000, y + BAND))
        if not piece.is_empty:
            result[y] = (piece.bounds[0], piece.bounds[2])
    return result


def pair_gap(left: tuple[int, dict], right: tuple[int, dict]) -> float | None:
    """The narrowest gap between two glyphs set side by side, or None if they share no band."""
    advance, left_profile = left
    gaps = [advance - left_profile[y][1] + right[1][y][0] for y in left_profile if y in right[1]]
    return min(gaps) if gaps else None


def audit(path: str) -> tuple[dict, dict, float]:
    """Glyph data by letter, proposed kerns by pair, and the reference gap."""
    font = TTFont(path)
    top = font["hhea"].ascent
    data = {}
    for letter in string.ascii_uppercase:
        name = UV2AGL[ord(letter)]
        data[letter] = (font["hmtx"][name][0], profiles(glyph_region(font, name), top))
    reference = pair_gap(data[REFERENCE[0]], data[REFERENCE[1]])
    kerns = {}
    for a in string.ascii_uppercase:
        for b in string.ascii_uppercase:
            gap = pair_gap(data[a], data[b])
            if gap is not None and gap - reference >= STEP:
                kerns[a + b] = -int((gap - reference) // STEP) * STEP
    return data, kerns, reference


def draw_pair(draw, font, pair: str, x: float, y: float, kern: int, advances: dict) -> float:
    """Draw a pair at (x, y) with the given kern; return the x after it."""
    draw.text((x, y), pair[0], font=font, fill="black")
    x += (advances[pair[0]] + kern) * PX_PER_UNIT
    draw.text((x, y), pair[1], font=font, fill="black")
    return x + advances[pair[1]] * PX_PER_UNIT


def half_kerns(kerns: dict) -> dict:
    """Kerns that remove half the extra space, in whole steps, at least one step."""
    return {pair: min(-STEP, -int(-value / 2 // STEP) * STEP) for pair, value in kerns.items()}


def write_sheet(path: str, otf: str, data: dict, kerns: dict) -> None:
    """A sheet with one cell per flagged pair: as set now, with half kerns, with full kerns."""
    size = round(1000 * PX_PER_UNIT)
    font = ImageFont.truetype(otf, size)
    label = ImageFont.load_default(size=22)
    advances = {letter: data[letter][0] for letter in data}
    pairs = sorted(kerns, key=lambda p: (kerns[p], p))
    half = half_kerns(kerns)
    columns = 3
    cell_w, cell_h = 860, 150
    rows = (len(pairs) + columns - 1) // columns
    image = Image.new("RGB", (columns * cell_w, rows * cell_h + 10), "white")
    draw = ImageDraw.Draw(image)
    for i, pair in enumerate(pairs):
        x0, y0 = (i % columns) * cell_w + 10, (i // columns) * cell_h + 10
        after = draw_pair(draw, font, pair, x0, y0, 0, advances)
        after = draw_pair(draw, font, pair, after + 30, y0, half[pair], advances)
        draw_pair(draw, font, pair, after + 30, y0, kerns[pair], advances)
        draw.text((x0, y0 + 118), f"{pair}:  none | half {half[pair]} | full {kerns[pair]}", font=label, fill="black")
    image.save(path)


def main(argv: list[str]) -> None:
    data, kerns, reference = audit(argv[1])
    print(f"reference gap {REFERENCE[0]}{REFERENCE[1]} = {reference:.0f}; {len(kerns)} pairs flagged")
    for pair in sorted(kerns, key=lambda p: (kerns[p], p)):
        print(pair, "full", kerns[pair], "half", half_kerns(kerns)[pair])
    if len(argv) > 2:
        write_sheet(argv[2], argv[1], data, kerns)


if __name__ == "__main__":
    main(sys.argv)
