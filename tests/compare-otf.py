#!/usr/bin/env python3
"""Compare each OTF glyph (letters and designs) with its TikZ drawing, pixel by pixel.

  python3 tests/compare-otf.py fonts/otf/Margazhi-Regular.otf [CHARACTERS]
  python3 tests/compare-otf.py fonts/otf/Margazhi-Bold.otf [CHARACTERS]

The TikZ drawings use the strand width of the font's style (kolam-otf.py STYLES).

Both are rasterised at 100 pixels per pulli spacing (the TikZ PDF at 254 dpi,
the font at 1000 pixels per em), cropped to their ink, and compared.  The
score counts ink pixels of either image with no ink of the other within
TOLERANCE pixels, divided by the ink pixels of the TikZ render.  Prints one line per glyph.
"""

import importlib.util
import os
import subprocess
import sys
import tempfile

from fontTools.ttLib import TTFont

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

LINE_WIDTH = "1.5pt"  # set from the font's style name (Regular or Bold)
TOLERANCE = 2  # pixels; the strands are about 5 pixels wide
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location("kolam_otf", os.path.join(HERE, "..", "source", "kolam-otf.py"))
OTF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(OTF)


def ink(image):
    """The image as black-and-white, threshold at half grey, cropped to its ink."""
    mono = image.convert("L").point(lambda v: 0 if v < 128 else 255, "L")
    return mono.crop(ImageChops.invert(mono).getbbox())


def tikz_image(glyphs, name, filled, workdir):
    """Rasterise a glyph's TikZ drawing in black on white."""
    stem = name.split(".")[0] + ("-filled" if filled else "-outline")
    OTF.letter_svg(OTF.glyph_tex(glyphs, name, filled, LINE_WIDTH), workdir, stem)
    subprocess.run(["pdftoppm", "-png", "-singlefile", "-r", "254", stem + ".pdf", stem],
                   cwd=workdir, check=True)
    return Image.open(os.path.join(workdir, stem + ".png"))


def font_image(font, char):
    """Rasterise one character of the font in black on white."""
    image = Image.new("L", (2000, 1400), 255)
    ImageDraw.Draw(image).text((100, 100), char, font=font, fill=0)
    return image


def missing(a, b):
    """Ink pixels of a farther than TOLERANCE pixels from any ink pixel of b."""
    near = b.filter(ImageFilter.MinFilter(2 * TOLERANCE + 1))  # grows the black ink of b
    return sum(1 for pa, pb in zip(a.get_flattened_data(), near.get_flattened_data()) if pa == 0 and pb != 0)


def score(a, b):
    """Ink of either image not matched within TOLERANCE pixels by the other, over the ink of a.

    b is first resized to a's size, so a uniform scale error of a pixel or
    two does not count.
    """
    b = b.resize(a.size, Image.NEAREST)
    inked = sum(1 for v in a.get_flattened_data() if v == 0)
    return (missing(a, b) + missing(b, a)) / inked


def main(argv):
    global LINE_WIDTH
    LINE_WIDTH = OTF.STYLES[TTFont(argv[1])["name"].getDebugName(2)][0]
    font = ImageFont.truetype(argv[1], 1000)
    glyphs = OTF.load_glyphs()
    only = argv[2] if len(argv) > 2 else None
    worst = 0
    with tempfile.TemporaryDirectory() as workdir:
        for name, filled_key, outline_key in glyphs.font_glyphs():
            for char, filled in [(filled_key, True), (outline_key, False)]:
                if only and char not in only:
                    continue
                tikz, otf = ink(tikz_image(glyphs, name, filled, workdir)), ink(font_image(font, char))
                value = score(tikz, otf)
                worst = max(worst, value)
                print(f"{char}: {100 * value:5.2f}% unmatched  ink size tikz {tikz.size} font {otf.size}")
    print(f"worst {100 * worst:.2f}%")


if __name__ == "__main__":
    main(sys.argv)
