#!/usr/bin/env python3
r"""Write TikZ sources for a kolam font.

Each glyph is a bold (double-line) bitmap of pulli on the unit grid, named
like A.bold.  A gate rule decides which induced gates are open; words use the
channels rule, under which the red pieces listed in CHANNELS are the enclosed
faces.  Glyphs are not required to be one stroke; the number of strokes is
reported in a comment for each glyph.

  python3 source/kolam-glyphs.py word KOLAM > kolam.tex
  python3 source/kolam-glyphs.py sheet A.bold:channels:faces > a.tex
  python3 source/kolam-glyphs.py catalog catalog
  python3 source/kolam-glyphs.py sty > latex/margazhi.sty

The sty command writes the margazhi package, whose \margazhi{...} draws
uppercase letters filled and lowercase letters as outlines.  The installable
OTF with the same case rule is built by source/kolam-otf.py.

The catalog command writes one sheet per glyph and a README.md describing
each glyph into the given directory.

Add --paper=HEX to any command to set the ground colour (default 3B2A20), or
--paper=none to leave it transparent, and --ink=HEX to set the strand colour
(default FFFFFF).  Add --outline to draw bold words without the red fills,
and --line=PT to set the strand width (default 1.5pt; the bold weight of the
font uses 2.5pt).

A sheet entry is a glyph name (a letter, optionally with a variant suffix),
optionally followed by a colon and a gate rule, and optionally by :faces.
With :faces, every interior face that is not a single grid square is filled
with the kolam face style.  The token -- starts a new row.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("kolam_audit", HERE / "kolam-audit.py")
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)

# Rows run top to bottom; '#' is a pulli.  The bottom row sits on the baseline.
GLYPHS = {
    "A.bold": ["..###..",
               ".#####.",
               "###.###",
               "##...##",
               "#######",
               "#######",
               "##...##",
               "##...##",
               "##...##"],
    "L.bold": ["##....",
               "##....",
               "##....",
               "##....",
               "##....",
               "##....",
               "##....",
               "######",
               "######"],
    "O.bold": [".#####.",
               "#######",
               "##...##",
               "##...##",
               "##...##",
               "##...##",
               "##...##",
               "#######",
               ".#####."],
    "K.bold": ["##..###",
               "##..###",
               "##.###.",
               "##.###.",
               "#####..",
               "##.###.",
               "##.###.",
               "##..###",
               "##..###"],
    "S.bold": [".######",
               "#######",
               "##.....",
               "######.",
               "#######",
               ".....##",
               ".....##",
               "#######",
               "######."],
    "M.bold": [".########.",
               "##########",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##"],
    "Y.bold": ["##....##",
               "##....##",
               "##....##",
               ".##..##.",
               "..####..",
               "...##...",
               "...##...",
               "...##...",
               "...##..."],
    "N.bold": [".###..##",
               "####..##",
               "##.##.##",
               "##.##.##",
               "##.##.##",
               "##.##.##",
               "##..####",
               "##..####",
               "##..###."],
    "V.bold": ["##....##",
               "##....##",
               "##....##",
               "##....##",
               ".##..##.",
               ".##..##.",
               ".##..##.",
               "..####..",
               "...##..."],
    "I.bold": ["######",
               "######",
               "..##..",
               "..##..",
               "..##..",
               "..##..",
               "..##..",
               "######",
               "######"],
    "E.bold": ["######",
               "######",
               "##....",
               "#####.",
               "#####.",
               "##....",
               "##....",
               "######",
               "######"],
    "C.bold": [".#####",
               "######",
               "##....",
               "##....",
               "##....",
               "##....",
               "##....",
               "######",
               ".#####"],
    "R.bold": ["######.",
               "#######",
               "##...##",
               "##...##",
               "#######",
               "######.",
               "##.###.",
               "##..###",
               "##..###"],
    "B.bold": ["######.",
               "#######",
               "##...##",
               "######.",
               "#######",
               "##...##",
               "##...##",
               "#######",
               "######."],
    "H.bold": ["##...##",
               "##...##",
               "##...##",
               "##...##",
               "#######",
               "#######",
               "##...##",
               "##...##",
               "##...##"],
    "U.bold": ["##...##",
               "##...##",
               "##...##",
               "##...##",
               "##...##",
               "##...##",
               "##...##",
               "#######",
               ".#####."],
    "D.bold": ["#####..",
               "######.",
               "##..###",
               "##...##",
               "##...##",
               "##...##",
               "##..###",
               "######.",
               "#####.."],
    "G.bold": [".######",
               "#######",
               "##.....",
               "##.....",
               "##.###.",
               "##.####",
               "##...##",
               "#######",
               ".#####."],
    "P.bold": ["#####.",
               "######",
               "##..##",
               "##..##",
               "######",
               "#####.",
               "##....",
               "##....",
               "##...."],
    "T.bold": ["########",
               "########",
               "...##...",
               "...##...",
               "...##...",
               "...##...",
               "...##...",
               "...##...",
               "...##..."],
    "W.bold": ["##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##..##..##",
               "##########",
               ".########."],
    "X.bold": ["##...##",
               "##...##",
               "##...##",
               ".##.##.",
               "..###..",
               ".##.##.",
               "##...##",
               "##...##",
               "##...##"],
    "J.bold": ["....##",
               "....##",
               "....##",
               "....##",
               "....##",
               "##..##",
               "##..##",
               "######",
               ".####."],
    "Z.bold": ["########",
               "########",
               "....####",
               "...####.",
               "..####..",
               ".####...",
               "####....",
               "########",
               "########"],
    "F.bold": ["######",
               "######",
               "##....",
               "#####.",
               "#####.",
               "##....",
               "##....",
               "##....",
               "##...."],
    "Q.bold": [".#####..",
               "#######.",
               "##...##.",
               "##...##.",
               "##...##.",
               "##...##.",
               "##...##.",
               "########",
               ".#######"],
    "D01.bold": [".....",
                 ".....",
                 "#####",
                 "#####",
                 "#####",
                 "#####",
                 "#####",
                 ".....",
                 "....."],
    "D02.bold": [".....",
                 ".....",
                 "..#..",
                 ".###.",
                 "#####",
                 ".###.",
                 "..#..",
                 ".....",
                 "....."],
    "D03.bold": [".........",
                 ".........",
                 "..#...#..",
                 ".###.###.",
                 "#########",
                 ".###.###.",
                 "..#...#..",
                 ".........",
                 "........."],
    "D04.bold": ["....#....",
                 "...###...",
                 "..#####..",
                 ".#######.",
                 "#########",
                 ".#######.",
                 "..#####..",
                 "...###...",
                 "....#...."],
    "D05.bold": [".........",
                 ".........",
                 "....#....",
                 "...###...",
                 "..#####..",
                 ".#######.",
                 "#########",
                 ".........",
                 "........."],
    "D06.bold": ["....#....",
                 "...###...",
                 "..#####..",
                 ".#######.",
                 "#########",
                 ".#######.",
                 "..#####..",
                 "...###...",
                 "....#...."],
    "D07.bold": ["....#....",
                 "...###...",
                 "..#####..",
                 ".#######.",
                 "#########",
                 ".#######.",
                 "..#####..",
                 "...###...",
                 "....#...."],
    "D08.bold": ["....#....",
                 "...###...",
                 "..#####..",
                 ".###.###.",
                 "###...###",
                 ".###.###.",
                 "..#####..",
                 "...###...",
                 "....#...."],
    "D09.bold": [".............",
                 ".............",
                 "..#...#...#..",
                 ".###.###.###.",
                 "#############",
                 ".###.###.###.",
                 "..#...#...#..",
                 ".............",
                 "............."],
    "D10.bold": ["....#....",
                 "....#....",
                 "...###...",
                 "..#####..",
                 "#########",
                 "..#####..",
                 "...###...",
                 "....#....",
                 "....#...."],
    "D11.bold": ["....#....",
                 "...###...",
                 "..##.##..",
                 ".#######.",
                 "##.###.##",
                 ".#######.",
                 "..##.##..",
                 "...###...",
                 "....#...."],
    "D12.bold": ["..#..",
                 ".###.",
                 "#####",
                 ".###.",
                 "..#..",
                 ".###.",
                 "#####",
                 ".###.",
                 "..#.."],
}
DESCRIPTIONS = {
    "A.bold": "bold, 7 by 9",
    "L.bold": "bold, 6 by 9",
    "O.bold": "bold, 7 by 9",
    "K.bold": "bold, 7 by 9",
    "S.bold": "bold, 7 by 9",
    "M.bold": "bold, 10 by 9",
    "Y.bold": "bold, 8 by 9",
    "N.bold": "bold, 8 by 9",
    "V.bold": "bold, 8 by 9",
    "I.bold": "bold, 6 by 9",
    "E.bold": "bold, 6 by 9",
    "C.bold": "bold, 6 by 9",
    "R.bold": "bold, 7 by 9",
    "B.bold": "bold, 7 by 9",
    "H.bold": "bold, 7 by 9",
    "U.bold": "bold, 7 by 9",
    "D.bold": "bold, 7 by 9",
    "G.bold": "bold, 7 by 9",
    "P.bold": "bold, 6 by 9",
    "T.bold": "bold, 8 by 9",
    "W.bold": "bold, 10 by 9",
    "X.bold": "bold, 7 by 9",
    "J.bold": "bold, 6 by 9",
    "Z.bold": "bold, 8 by 9",
    "F.bold": "bold, 6 by 9",
    "Q.bold": "bold, 8 by 9",
    "D01.bold": "design, small square 5 by 5",
    "D02.bold": "design, small diamond 5 by 5",
    "D03.bold": "design, twin diamonds 9 by 5",
    "D04.bold": "design, flower 9 by 9",
    "D05.bold": "design, triangle 9 by 5",
    "D06.bold": "design, flower with red centre 9 by 9",
    "D07.bold": "design, star 9 by 9",
    "D08.bold": "design, diamond ring 9 by 9",
    "D09.bold": "design, three diamonds 13 by 5",
    "D10.bold": "design, diamond with loose pulli 9 by 9",
    "D11.bold": "design, square in a diamond ring 9 by 9",
    "D12.bold": "design, two diamonds stacked 5 by 9",
}
# Gates a glyph always opens, whatever its rule.  In a bold glyph they join
# the two lines at each free end of a stroke, so the channel between the lines
# is an enclosed face.
FIXED_OPEN = {
    "A.bold": [((0, 0), (1, 0)), ((5, 0), (6, 0))],
    "L.bold": [((0, 8), (1, 8)), ((5, 0), (5, 1))],
    "O.bold": [],
}
# Red segments for the channels rule.  Each segment is a list of unit cells,
# named by their lower-left pulli, that becomes one enclosed face: a gate is
# closed exactly when it lies between two cells of the same segment.  Every
# other gate is open, so cells outside the segments become one-square faces,
# which separate neighbouring segments.  Segments are 2 to 4 cells long.
CHANNELS = {
    "A.bold": [[(2, 7), (3, 7)],
               [(0, 4), (0, 5)], [(5, 4), (5, 5)],
               [(1, 3), (2, 3), (3, 3), (4, 3)],
               [(0, 0), (0, 1), (0, 2)], [(5, 0), (5, 1), (5, 2)]],
    "L.bold": [[(0, 5), (0, 6), (0, 7)], [(0, 1), (0, 2), (0, 3)],
               [(1, 0), (2, 0), (3, 0), (4, 0)]],
    "O.bold": [[(1, 7), (2, 7), (3, 7), (4, 7)],
               [(0, 4), (0, 5), (0, 6)], [(0, 1), (0, 2)],
               [(5, 5), (5, 6)], [(5, 1), (5, 2), (5, 3)],
               [(1, 0), (2, 0), (3, 0), (4, 0)]],
    "K.bold": [[(0, 6), (0, 7)], [(0, 3), (0, 4)], [(0, 0), (0, 1)],
               [(4, 7), (5, 7)], [(3, 5), (4, 5)],
               [(3, 2), (4, 2)], [(4, 0), (5, 0)]],
    "S.bold": [[(2, 7), (3, 7), (4, 7), (5, 7)], [(0, 4), (0, 5), (0, 6)],
               [(2, 4), (3, 4), (4, 4)],
               [(5, 1), (5, 2), (5, 3)], [(0, 0), (1, 0), (2, 0), (3, 0)]],
    "M.bold": [[(1, 7), (2, 7), (3, 7)], [(5, 7), (6, 7), (7, 7)],
               [(0, 4), (0, 5), (0, 6)], [(0, 0), (0, 1), (0, 2)],
               [(4, 4), (4, 5), (4, 6)], [(4, 0), (4, 1), (4, 2)],
               [(8, 4), (8, 5), (8, 6)], [(8, 0), (8, 1), (8, 2)]],
    "Y.bold": [[(0, 6), (0, 7)], [(6, 6), (6, 7)],
               [(3, 0), (3, 1), (3, 2), (3, 3)]],
    "N.bold": [[(0, 0), (0, 1), (0, 2)], [(0, 4), (0, 5), (0, 6)],
               [(1, 7), (2, 7)], [(3, 3), (3, 4), (3, 5)],
               [(6, 5), (6, 6), (6, 7)], [(6, 1), (6, 2), (6, 3)],
               [(4, 0), (5, 0)]],
    "V.bold": [[(0, 5), (0, 6), (0, 7)], [(1, 2), (1, 3)],
               [(6, 5), (6, 6), (6, 7)], [(5, 2), (5, 3)]],
    "I.bold": [[(0, 7), (1, 7)], [(3, 7), (4, 7)],
               [(2, 2), (2, 3), (2, 4), (2, 5)],
               [(0, 0), (1, 0)], [(3, 0), (4, 0)]],
    "E.bold": [[(0, 5), (0, 6), (0, 7)], [(2, 7), (3, 7), (4, 7)],
               [(1, 4), (2, 4), (3, 4)],
               [(0, 1), (0, 2), (0, 3)], [(1, 0), (2, 0), (3, 0), (4, 0)]],
    "C.bold": [[(1, 7), (2, 7), (3, 7), (4, 7)],
               [(0, 4), (0, 5), (0, 6)], [(0, 1), (0, 2)],
               [(1, 0), (2, 0), (3, 0), (4, 0)]],
    "R.bold": [[(0, 4), (0, 5), (0, 6)], [(0, 0), (0, 1), (0, 2)],
               [(1, 7), (2, 7), (3, 7)], [(5, 4), (5, 5), (5, 6)],
               [(1, 3), (2, 3)], [(3, 2), (4, 2)], [(4, 0), (5, 0)]],
    "B.bold": [[(0, 5), (0, 6), (0, 7)], [(0, 1), (0, 2), (0, 3)],
               [(2, 7), (3, 7), (4, 7)], [(1, 4), (2, 4), (3, 4)],
               [(5, 1), (5, 2), (5, 3)], [(1, 0), (2, 0), (3, 0)]],
    "H.bold": [[(0, 5), (0, 6), (0, 7)], [(0, 0), (0, 1), (0, 2)],
               [(5, 5), (5, 6), (5, 7)], [(5, 0), (5, 1), (5, 2)],
               [(1, 3), (2, 3), (3, 3), (4, 3)]],
    "U.bold": [[(0, 5), (0, 6), (0, 7)], [(0, 1), (0, 2), (0, 3)],
               [(5, 5), (5, 6), (5, 7)], [(5, 1), (5, 2), (5, 3)],
               [(1, 0), (2, 0), (3, 0), (4, 0)]],
    "D.bold": [[(1, 7), (2, 7), (3, 7)],
               [(0, 4), (0, 5), (0, 6)], [(0, 1), (0, 2)],
               [(5, 2), (5, 3), (5, 4), (5, 5)],
               [(1, 0), (2, 0), (3, 0)]],
    "G.bold": [[(1, 7), (2, 7), (3, 7), (4, 7)],
               [(0, 4), (0, 5), (0, 6)], [(0, 1), (0, 2)],
               [(3, 3), (4, 3)], [(5, 1), (5, 2)],
               [(1, 0), (2, 0), (3, 0), (4, 0)]],
    "P.bold": [[(0, 4), (0, 5), (0, 6)], [(0, 0), (0, 1), (0, 2)],
               [(1, 7), (2, 7), (3, 7)], [(4, 4), (4, 5), (4, 6)],
               [(1, 3), (2, 3), (3, 3)]],
    "T.bold": [[(0, 7), (1, 7), (2, 7)], [(4, 7), (5, 7), (6, 7)],
               [(3, 3), (3, 4), (3, 5)], [(3, 0), (3, 1)]],
    "W.bold": [[(1, 0), (2, 0), (3, 0)], [(5, 0), (6, 0), (7, 0)],
               [(0, 1), (0, 2), (0, 3)], [(0, 5), (0, 6), (0, 7)],
               [(4, 1), (4, 2), (4, 3)], [(4, 5), (4, 6), (4, 7)],
               [(8, 1), (8, 2), (8, 3)], [(8, 5), (8, 6), (8, 7)]],
    "X.bold": [[(0, 6), (0, 7)], [(5, 6), (5, 7)],
               [(0, 0), (0, 1)], [(5, 0), (5, 1)]],
    "J.bold": [[(4, 5), (4, 6), (4, 7)], [(4, 1), (4, 2), (4, 3)],
               [(1, 0), (2, 0), (3, 0)], [(0, 1), (0, 2)]],
    "Z.bold": [[(0, 7), (1, 7), (2, 7), (3, 7)], [(5, 7), (6, 7), (6, 6)],
               [(4, 5), (4, 4), (3, 4), (3, 3), (2, 3), (2, 2)],
               [(3, 0), (4, 0), (5, 0), (6, 0)], [(0, 1), (0, 0), (1, 0)]],
    "F.bold": [[(0, 5), (0, 6), (0, 7)], [(2, 7), (3, 7), (4, 7)],
               [(1, 4), (2, 4), (3, 4)], [(0, 0), (0, 1), (0, 2)]],
    "Q.bold": [[(1, 7), (2, 7), (3, 7), (4, 7)],
               [(0, 4), (0, 5), (0, 6)], [(0, 1), (0, 2)],
               [(5, 4), (5, 5), (5, 6)], [(5, 2), (5, 1), (5, 0), (6, 0)],
               [(1, 0), (2, 0), (3, 0)]],
    "D01.bold": [[(1, 3), (2, 3), (1, 4), (2, 4)]],
    "D02.bold": [[(1, 3), (2, 3), (1, 4), (2, 4)]],
    "D03.bold": [[(1, 3), (2, 3), (1, 4), (2, 4)],
                 [(5, 3), (6, 3), (5, 4), (6, 4)]],
    "D04.bold": [[(1, 3), (2, 3), (1, 4), (2, 4)],
                 [(5, 3), (6, 3), (5, 4), (6, 4)],
                 [(3, 1), (4, 1), (3, 2), (4, 2)],
                 [(3, 5), (4, 5), (3, 6), (4, 6)]],
    "D05.bold": [[(3, 3), (4, 3), (3, 4), (4, 4)],
                 [(1, 2), (2, 2)],
                 [(5, 2), (6, 2)]],
    "D06.bold": [[(1, 3), (2, 3)],
                 [(5, 4), (6, 4)],
                 [(4, 1), (4, 2)],
                 [(3, 5), (3, 6)],
                 [(3, 3), (4, 3), (3, 4), (4, 4)]],
    "D07.bold": [[(3, 3), (4, 3), (3, 4), (4, 4)],
                 [(3, 6), (4, 6)],
                 [(3, 1), (4, 1)],
                 [(1, 3), (1, 4)],
                 [(6, 3), (6, 4)]],
    "D08.bold": [[(3, 6), (4, 6)],
                 [(3, 1), (4, 1)],
                 [(1, 3), (1, 4)],
                 [(6, 3), (6, 4)]],
    "D09.bold": [[(1, 3), (2, 3), (1, 4), (2, 4)],
                 [(5, 3), (6, 3), (5, 4), (6, 4)],
                 [(9, 3), (10, 3), (9, 4), (10, 4)]],
    "D10.bold": [[(3, 3), (4, 3), (3, 4), (4, 4)]],
    "D11.bold": [[(3, 3), (4, 3), (3, 4), (4, 4)]],
    "D12.bold": [[(1, 1), (2, 1), (1, 2), (2, 2)],
                 [(1, 5), (2, 5), (1, 6), (2, 6)]],
}
MIN_SEGMENT, MAX_SEGMENT = 2, 4
SEGMENT_EXCEPTIONS = {"Z.bold": 6}  # glyphs allowed a longer red piece, with its largest size

# Gate rule of each bold glyph in a bold word.
BOLD_RULES = {name: "channels" for name in CHANNELS}
RULE_DESCRIPTIONS = {
    "all": "all gates open",
    "none": "all gates closed",
    "alternate": "every other gate open",
    "rows": "horizontal gates open",
    "columns": "vertical gates open",
    "grain": "gates along the strokes open",
    "checker": "checkerboard gates open",
    "channels": "gates between channel cells closed",
}
# How each glyph came about, for the catalog.  Words are the ones the glyph
# was first drawn for.
NOTES = {
    "A.bold": "It started from the fourth gate-pattern variant "
              "of the double-line A. One pulli was then dropped from the top so "
              "the apex row has three pulli, and the lowest two pulli of each leg "
              "were joined. Red: 2 cells at the apex, 2 over 3 on each leg, 4 on "
              "the crossbar.",
    "L.bold": "The stem is split into two 3-cell pieces, so no "
              "piece is longer than 4. The foot is one 4-cell piece.",
    "O.bold": "The sides are not mirror images: the left side "
              "is 3 over 2 and the right side is 2 over 3, so the longer pieces "
              "sit at the top left and bottom right. Top and bottom are 4 each.",
    "K.bold": "The first K had fat arms with no red. It was "
              "redrawn with thinner, steeper arms (v1 of ten alternatives), and "
              "each arm got 2-cell red pieces.",
    "S.bold": "The middle bar is one row above centre, as in "
              "the other bold letters with a middle stroke. Later the middle bar's "
              "top-right corner was rounded, and the red was set to 4 cells on the "
              "top and bottom bars (running to their ends, as in C), 3 on each side "
              "and 3 in the centre.",
    "M.bold": "Three stems under a top bar (v10 of ten "
              "alternatives). Each stem has two 3-cell pieces; the bar has a "
              "3-cell piece on each side of the middle stem.",
    "Y.bold": "The arms step in diagonally to a 2-wide stem. "
              "Red sits at the top of each arm and along the stem.",
    "N.bold": "Thin stepped diagonal with the top-left and "
              "bottom-right corners cut (v8 of ten alternatives). The red is "
              "symmetric under a half turn; the bottom-right piece is a 2-cell "
              "bar to match the top left.",
    "V.bold": "Y's arms continued down to a point. Red: 3 cells "
              "at the top of each arm and 2 on each diagonal step.",
    "I.bold": "A stem with a bar at the top and bottom. The bars "
              "have a 2-cell piece on each side of the stem; the stem has one "
              "4-cell piece.",
    "E.bold": "L with S's top bar and S's middle bar, at the "
              "same height as in S.",
    "C.bold": "O with the right side removed; the red on the "
              "top, bottom and left follows O. Later made one column narrower (6 wide), "
              "with the top and bottom red kept at 4 cells, running to the end as in E and L.",
    "R.bold": "A bowl on top of K's lower leg, with K's red "
              "pieces on the leg.",
    "B.bold": "Two bowls on a stem, with the middle bar at "
              "the height of E's, so the lower bowl is the larger. Red follows E "
              "on the stem and bars, plus a 3-cell piece on the lower bowl.",
    "H.bold": "A's legs and crossbar with straight stems. "
              "Each stem has a 3-cell piece above and below the crossbar, which "
              "is one 4-cell piece.",
    "U.bold": "O with the top removed. The sides were first "
              "offset as in O; since U is mirror symmetric, both sides are now "
              "3 over 3, as in H.",
    "D.bold": "The first D was O with square left corners and "
              "was too close to O, so the right side steps in at the top and "
              "bottom. Red: 3 on each bar, 3 over 2 on the stem, 4 down the right.",
    "G.bold": "Chosen from ten candidates (number 3). C with the lower-right corner rounded "
              "and an inward bar whose turn corner is removed, so the bar and the "
              "right side get separate 2-cell pieces that meet at a diagonal.",
    "P.bold": "R's bowl without the leg, made one column narrower "
              "than R on request.",
    "T.bold": "A top bar on a 2-wide stem, like I. The bar has a "
              "3-cell piece on each side of the stem; the stem is 3 over 2.",
    "W.bold": "M upside down: three stems on a bottom bar, with "
              "M's red mirrored.",
    "X.bold": "Chosen from ten candidates (number 7). 7 wide, with Y's 2-wide arm ends three "
              "rows long and a thin crossing. Red only at the four arm ends.",
    "J.bold": "U's right side and bottom with a short hook on the "
              "left.",
    "Z.bold": "Chosen after two rounds of ten candidates. A 4-wide "
              "staircase diagonal, whose cells join so it holds a 4-cell zigzag. "
              "The top-right and bottom-left corners have 3-cell L pieces. Later the "
              "bar pieces grew to 4 cells and the diagonal piece to 6 (one cell added "
              "above and below), the one piece allowed past 4 cells.",
    "F.bold": "E without the bottom bar; the lower stem piece runs "
              "to the foot, as in P.",
    "Q.bold": "Chosen from ten candidates (number 8). O with a flat tail: the bottom bar runs "
              "one pulli past the corner. Left is 3 over 2 as in O, the bottom is 3, "
              "and the lower right is a 4-cell L that runs out along the tail.",
    "D01.bold": 'Small square of pulli with its centre 2 by 2 cells as one red piece.',
    "D02.bold": 'Small diamond (rows of 1, 3, 5, 3, 1 pulli) with a red centre square.',
    "D03.bold": 'Two small diamonds sharing their middle row, each with a red centre '
                'square.',
    "D04.bold": 'Four small diamonds (as in D02) round a centre, forming a flower; each '
                'has a red centre square.',
    "D05.bold": 'Triangle of pulli rows 9, 7, 5, 3, 1, with a red square above two red '
                'bars.',
    "D06.bold": 'The D04 flower with a red centre square and a 2-cell red piece in each '
                'petal, turning round the centre.',
    "D07.bold": 'A 5 by 5 square with diamond tips: a red centre square and a red bar '
                'near each tip.',
    "D08.bold": 'A diamond of pulli rows 1 to 9 with its centre left open; a red bar on '
                'each axis.',
    "D09.bold": 'Three small diamonds joined at their side tips, for borders; each has '
                'a red centre square.',
    "D10.bold": 'A diamond of rows 1 to 7 with a red centre square, and a loose pulli '
                'beyond each tip.',
    "D11.bold": 'A 3 by 3 square with a red centre inside a diamond ring of pulli.',
    "D12.bold": 'Two small diamonds, one above the other, joined at their tips; each '
                'has a red centre square.',
}
DESIGN_KEYS = {  # design: (key for the outline, key for the filled design)
    "D01.bold": ('1', '!'),
    "D02.bold": ('2', '@'),
    "D03.bold": ('3', '#'),
    "D04.bold": ('4', '$'),
    "D05.bold": ('5', '%'),
    "D06.bold": ('6', '^'),
    "D07.bold": ('7', '&'),
    "D08.bold": ('8', '*'),
    "D09.bold": ('9', '('),
    "D10.bold": ('0', ')'),
    "D11.bold": ('-', '_'),
    "D12.bold": ('=', '+'),
}
WORDS = ["MARGAZHI", "MARGASHIRSHA", "AGRAHAYANA", "DHANU", "BRAHMA", "TIRUPPAVAI", "VAIKUNTHA", "EKADASHI", "KOLAM"]

GRAIN_RUN = 3  # a gate follows a stroke when its run of pulli is this long
GAP = 1  # empty columns between glyphs in a word
SHEET_GAP = 2  # empty columns between glyphs on a sheet
STY_LINE_WIDTH = r"\margazhi@linewidth"  # the strand width in margazhi.sty, set by its keys
LINE_WIDTH = "1.5pt"  # strand width; set with --line=PT (2.5pt for the bold weight)
SETUP = (r"\KolamSetup{turn radius=exact,line width=%s,dot size=4.1pt,"
         r"dot fill=kolamink,background=kolampaper}")
PAPER = "3B2A20"  # ground colour (earth brown); set with --paper=HEX, or --paper=none
INK = "FFFFFF"  # strand and pulli colour; set with --ink=HEX
FACE = "A43C0E"  # face fill colour; set with --face=HEX
FILL_FACES = True  # fill the larger faces of bold words; --outline turns it off
FACE_STYLE = "\n".join([
    r"\definecolor{kolamink}{HTML}{%(ink)s}",
    r"\definecolor{kolampaper}{HTML}{%(paper)s}",
    r"\colorlet{kolamTikZInk}{kolamink}",
    r"\definecolor{kolamface}{HTML}{%(face)s}",
    r"\tikzset{kolam face/.style={fill=kolamface}}",
])
QUARTER = .25  # offset of a tangent port from its pulli on each axis (exact radius)


def bitmap_dots(rows: list[str]) -> set[tuple[int, int]]:
    height = len(rows)
    return {(x, height - 1 - r) for r, row in enumerate(rows)
            for x, ch in enumerate(row) if ch == "#"}


def run_length(dots: set[tuple[int, int]], p: tuple[int, int],
               step: tuple[int, int]) -> int:
    """Number of consecutive pulli through p in the direction of step."""
    length = 1
    for sign in (1, -1):
        q = (p[0] + sign * step[0], p[1] + sign * step[1])
        while q in dots:
            length += 1
            q = (q[0] + sign * step[0], q[1] + sign * step[1])
    return length


def separated_cells(edge: tuple[tuple[int, int], tuple[int, int]]) -> list[tuple[int, int]]:
    """The two unit cells on either side of a gate, by lower-left pulli."""
    (x, y), (u, v) = edge
    if y == v:
        return [(x, y - 1), (x, y)]
    return [(x - 1, y), (x, y)]


def gate_is_open(rule: str, name: str, dots: set[tuple[int, int]],
                 edge: tuple[tuple[int, int], tuple[int, int]]) -> bool:
    """Whether the gate rule opens this induced gate of the named glyph."""
    (x, y), (u, v) = edge
    horizontal = y == v
    if rule == "all":
        return True
    if rule == "none":
        return False
    if rule == "alternate":
        return (x + y) % 2 == 0
    if rule == "rows":
        return horizontal
    if rule == "columns":
        return not horizontal
    if rule == "grain":
        step = (1, 0) if horizontal else (0, 1)
        return run_length(dots, (x, y), step) >= GRAIN_RUN
    if rule == "checker":
        return (x + y) % 2 == (0 if horizontal else 1)
    if rule == "channels":
        a, b = separated_cells(edge)
        return not any(a in segment and b in segment for segment in CHANNELS[name])
    raise SystemExit(f"unknown gate rule {rule}")


def open_gates(name: str, rule: str) -> tuple[set, list]:
    """The glyph's pulli and the gates its rule opens."""
    dots = bitmap_dots(GLYPHS[name])
    fixed_open = set(FIXED_OPEN.get(name, []))
    opened = [e for e in sorted(AUDIT.induced_edges(dots))
              if e in fixed_open or gate_is_open(rule, name, dots, e)]
    return dots, opened


def glyph_tex(name: str, dx: int, dy: int, rule: str = "all") -> list[str]:
    """Declarations for one glyph under a gate rule, shifted by (dx, dy)."""
    dots, opened = open_gates(name, rule)
    report = AUDIT.audit(dots, {e: "open" for e in opened})
    lines = [f"    % {name}, rule {rule}: {len(dots)} pulli, {len(opened)} open gates, "
             f"{report['components']} stroke(s)"]
    for x, y in sorted(dots, key=lambda p: (-p[1], p[0])):
        lines.append(f"    \\KolamPulli{{{x + dx}}}{{{y + dy}}}")
    for a, b in opened:
        lines.append(f"    \\KolamOpenGate{{{a[0] + dx}}}{{{a[1] + dy}}}"
                     f"{{{b[0] + dx}}}{{{b[1] + dy}}}")
    return lines


def cell_corners(cell: tuple[int, int]) -> list[tuple[int, int]]:
    """The four pulli positions at the corners of the unit cell with lower-left corner cell."""
    x, y = cell
    return [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]


def cell_neighbours(cell: tuple[int, int]) -> list[tuple[tuple[int, int], tuple]]:
    """Each adjacent cell with the grid edge the two cells share."""
    x, y = cell
    return [((x + 1, y), ((x + 1, y), (x + 1, y + 1))),
            ((x - 1, y), ((x, y), (x, y + 1))),
            ((x, y + 1), ((x, y + 1), (x + 1, y + 1))),
            ((x, y - 1), ((x, y), (x + 1, y)))]


def interior_faces(dots: set, opened: list) -> list[set]:
    """Faces of the drawing that lie between pulli, as sets of unit cells.

    A face is a union of unit cells.  Two neighbouring cells lie in the same
    face unless an open gate's crossing separates them.  A face is interior
    when all of its cells have pulli at every corner; the outside and the
    letter's counter always contain a cell with a missing corner.
    """
    opened_set = set(opened)
    xs = [p[0] for p in dots]
    ys = [p[1] for p in dots]
    cells = {(x, y) for x in range(min(xs) - 1, max(xs) + 1)
             for y in range(min(ys) - 1, max(ys) + 1)}
    faces, unseen = [], set(cells)
    while unseen:
        start = unseen.pop()
        face, todo = {start}, [start]
        while todo:
            current = todo.pop()
            for nxt, edge in cell_neighbours(current):
                if nxt in unseen and AUDIT.key(*edge) not in opened_set:
                    unseen.discard(nxt)
                    face.add(nxt)
                    todo.append(nxt)
        faces.append(face)
    return [face for face in faces
            if all(corner in dots for cell in face for corner in cell_corners(cell))]


def petal_path(dots: set, opened_set: set, p: tuple[int, int], dx: int, dy: int) -> str:
    """Closed TikZ path around the region enclosed near pulli p.

    The region is bounded by the open-gate tracks, which meet at the gate
    midpoints, and by cap arcs of the exact radius on the other sides.
    """
    x, y = p[0] + dx, p[1] + dy
    q = QUARTER
    sides = [((1, 0), -45, (x + .5, y), (x + q, y + q)),
             ((0, 1), 45, (x, y + .5), (x - q, y + q)),
             ((-1, 0), 135, (x - .5, y), (x - q, y - q)),
             ((0, -1), 225, (x, y - .5), (x + q, y - q))]
    path = f"({x + q},{y - q})"
    for (sx, sy), angle, midpoint, end in sides:
        neighbour = (p[0] + sx, p[1] + sy)
        if AUDIT.key(p, neighbour) in opened_set:
            path += f" -- ({midpoint[0]},{midpoint[1]}) -- ({end[0]},{end[1]})"
        else:
            path += (f" arc[start angle={angle},end angle={angle + 90},"
                     f"radius=\\KolamExactRadius cm]")
    return path + " -- cycle"


def check_segments(name: str, faces: list[set]) -> None:
    """Stop unless the filled faces are exactly the glyph's segments, each of allowed length."""
    segments = [set(segment) for segment in CHANNELS[name]]
    for segment in segments:
        if not MIN_SEGMENT <= len(segment) <= SEGMENT_EXCEPTIONS.get(name, MAX_SEGMENT):
            raise SystemExit(f"{name}: segment {sorted(segment)} has {len(segment)} cells")
    if sorted(map(sorted, faces)) != sorted(map(sorted, segments)):
        raise SystemExit(f"{name}: faces {sorted(map(sorted, faces))} differ from its segments")


def transparent() -> bool:
    """Whether the ground is left unpainted."""
    return PAPER == "NONE"


def faces_tex(name: str, dx: int, dy: int, rule: str) -> list[str]:
    """Fills for the interior faces that are larger than one grid square.

    Each face is filled as the union of its cells, then the regions around
    its corner pulli are painted in the paper colour; the strands drawn later cover the
    boundary between the two fills.
    """
    dots, opened = open_gates(name, rule)
    faces = [face for face in interior_faces(dots, opened) if len(face) > 1]
    if rule == "channels":
        check_segments(name, faces)
    if not faces:
        return []
    cells = sorted(set().union(*faces))
    corners = sorted({c for cell in cells for c in cell_corners(cell)})
    opened_set = set(opened)
    lines = [f"  % {name}, rule {rule}: {len(faces)} face(s) larger than one square"]
    rectangles = [f"    ({x + dx},{y + dy}) rectangle ({x + dx + 1},{y + dy + 1})"
                  for x, y in cells]
    petals = [f"    {petal_path(dots, opened_set, p, dx, dy)}" for p in corners]
    if transparent():
        # No ground to paint the petals with: clip to the cells and fill
        # everything except the petals.
        x0, y0 = min(x for x, _ in cells) + dx - 1, min(y for _, y in cells) + dy - 1
        x1, y1 = max(x for x, _ in cells) + dx + 2, max(y for _, y in cells) + dy + 2
        return lines + ["  \\begin{scope}", "  \\clip", *rectangles[:-1], rectangles[-1] + ";",
                        "  \\fill[kolam face,even odd rule]",
                        f"    ({x0},{y0}) rectangle ({x1},{y1})", *petals[:-1], petals[-1] + ";",
                        "  \\end{scope}"]
    return lines + ["  \\fill[kolam face]", *rectangles[:-1], rectangles[-1] + ";",
                    "  \\fill[kolampaper]", *petals[:-1], petals[-1] + ";"]


def document(comment: str, underlay: list[str], body: list[str], labels: list[str],
             width: int, top: int, bottom: float) -> str:
    """A standalone TikZ document holding one kolam environment."""
    return "\n".join([
        f"% {comment}; generated by source/kolam-glyphs.py.",
        "\\documentclass[tikz,border=0pt]{standalone}",
        "\\usepackage{kolam-tikz}",
        FACE_STYLE % {"paper": INK if transparent() else PAPER, "ink": INK, "face": FACE},
        "",
        "\\begin{document}",
        "\\begin{tikzpicture}[kolam grid]",
        f"  \\path[use as bounding box] (-.6,{bottom}) rectangle ({width - 1 + .6},{top - 1 + .6});",
        *([] if transparent() else
          [f"  \\fill[kolampaper] (-.6,{bottom}) rectangle ({width - 1 + .6},{top - 1 + .6});"]),
        *underlay,
        "  \\begin{kolam}",
        f"    {SETUP % LINE_WIDTH}",
        *body,
        "    \\KolamRender",
        "  \\end{kolam}",
        *labels,
        "\\end{tikzpicture}",
        "\\end{document}",
        "",
    ])


def glyphs_tex(names: list[str], comment: str) -> str:
    """Bold glyphs side by side; a gap column keeps them apart.

    Glyphs use their entry in BOLD_RULES, with their larger faces filled
    unless --outline is given.
    """
    underlay, body, dx = [], [], 0
    for name in names:
        rule = BOLD_RULES[name]
        if FILL_FACES:
            underlay += faces_tex(name, dx, 0, rule)
        body += glyph_tex(name, dx, 0, rule)
        dx += len(GLYPHS[name][0]) + GAP
    height = max(len(GLYPHS[name]) for name in names)
    return document(comment, underlay, body, [], dx - GAP, height, -.6)


def word_tex(word: str) -> str:
    """The word in the bold glyphs."""
    return glyphs_tex([letter + ".bold" for letter in word], f"The word {word} in the bold kolam font")


def font_glyphs() -> list[tuple[str, str, str]]:
    """(glyph, key for the filled form, key for the outline) for every letter and design."""
    letters = sorted(name for name in GLYPHS if len(name) == len("A.bold") and name[0].isupper())
    return ([(name, name[0], name[0].lower()) for name in letters] +
            [(name, filled, outline) for name, (outline, filled) in DESIGN_KEYS.items()])


def sheet_rows(entries: list[str]) -> list[list[tuple[str, str, bool]]]:
    """Split sheet entries at -- into rows of (glyph, rule, faces) triples."""
    rows: list[list[tuple[str, str, bool]]] = [[]]
    for entry in entries:
        if entry == "--":
            rows.append([])
            continue
        fields = entry.split(":")
        faces = fields[-1] == "faces"
        if faces:
            fields = fields[:-1]
        rule = fields[1] if len(fields) > 1 else "all"
        rows[-1].append((fields[0], rule, faces))
    return [row for row in rows if row]


def entry_label(name: str, rule: str, rules_vary: bool) -> str:
    """Label text: the rule when a sheet compares rules, otherwise the glyph size."""
    if rules_vary or rule != "all":
        return f"{name}: {RULE_DESCRIPTIONS[rule]}"
    return f"{name}: {DESCRIPTIONS.get(name, '')}"


def sheet_tex(entries: list[str]) -> str:
    """Rows of glyphs on common baselines, each labelled underneath.

    Rows are stacked top to bottom; integer row offsets keep every pulli on
    the integer grid, and a blank row separates neighbouring rows.
    """
    rows = sheet_rows(entries)
    rules_vary = len({rule for row in rows for _, rule, _ in row}) > 1
    underlay, body, labels, width, base = [], [], [], 0, 0
    for row in reversed(rows):
        dx = 0
        for name, rule, faces in row:
            glyph_width = len(GLYPHS[name][0])
            if faces:
                underlay += faces_tex(name, dx, base, rule)
            body += glyph_tex(name, dx, base, rule)
            labels.append(f"  \\node[font=\\small\\sffamily,text=white] at "
                          f"({dx + (glyph_width - 1) / 2},{base - 1.05}) "
                          f"{{{entry_label(name, rule, rules_vary)}}};")
            dx += glyph_width + SHEET_GAP
        width = max(width, dx - SHEET_GAP)
        base += max(len(GLYPHS[name]) for name, _, _ in row) + 2
    names = ", ".join(f"{n}:{r}" for row in rows for n, r, _ in row)
    return document("Glyph variants " + names, underlay, body, labels, width, base - 2, -1.4)


def glyph_file(name: str) -> str:
    """File stem for a glyph's catalog image, such as A-bold."""
    return name.replace(".", "-")


def glyph_entry(name: str) -> str:
    """Sheet entry that draws the glyph the way words use it."""
    rule = BOLD_RULES.get(name)
    return f"{name}:{rule}:faces" if rule else name


def catalog_section(name: str) -> list[str]:
    """Markdown section for one glyph: image, bitmap, gate rule, red segments, notes."""
    rule = BOLD_RULES.get(name, "all")
    lines = [f"## {name}", "", f"![{name}]({glyph_file(name)}.png)", "",
             f"{DESCRIPTIONS[name].capitalize()}; gate rule: {RULE_DESCRIPTIONS[rule]}.", "",
             NOTES.get(name, ""), "", "Bitmap (`#` is a pulli, top row first):", "",
             "```", *GLYPHS[name], "```", ""]
    if name in FIXED_OPEN and FIXED_OPEN[name]:
        gates = ", ".join(f"{a}-{b}" for a, b in FIXED_OPEN[name])
        lines += [f"Gates always open: {gates}.", ""]
    if name in CHANNELS:
        lines += ["Red segments (cells named by their lower-left pulli, origin at "
                  "the bottom-left pulli):", ""]
        lines += [f"- {len(seg)} cells: " + " ".join(f"({x},{y})" for x, y in seg)
                  for seg in CHANNELS[name]]
        lines.append("")
    return lines


def catalog_markdown() -> str:
    """The catalog page listing every glyph."""
    bold = sorted(GLYPHS)
    lines = ["# Margazhi glyphs", "",
             "Generated by `python3 source/kolam-glyphs.py catalog catalog`; edit "
             "the glyph data and NOTES in `source/kolam-glyphs.py`, not this file.", "",
             "Style: white strands, line width 1.5pt, on earth brown (#3B2A20). "
             "Bold glyphs are double-line: the enclosed channels that are longer "
             "than one square are filled with #A43C0E. Each red piece is "
             f"{MIN_SEGMENT} to {MAX_SEGMENT} cells (Z's diagonal piece is 6); a gate is closed exactly when "
             "it lies between two cells of the same piece, and every other gate is "
             "open, so the cells between pieces become one-square white faces.", "",
             "Sample words: " + ", ".join(WORDS) + ".", "",
             "Glyphs: " + ", ".join(bold) + ".", "",
             "## Using the font", "",
             "Both forms follow one case rule: uppercase letters are filled, "
             "lowercase letters are outlines.", "",
             "- Installable font: `python3 source/kolam-otf.py fonts/otf` writes the family "
             "Margazhi in two weights, `Margazhi-Regular.otf` (1.5pt strands, as in the TikZ "
             "glyphs) and `Margazhi-Bold.otf` (2.5pt strands); an app's Bold style switches "
             "between them. It needs latexmk, pdftocairo, fontTools and shapely. The font is "
             "one colour, the text colour, with the faces solid. It has A-Z, a-z, the "
             "designs below and the space. `specimen/specimen.tex` and "
             "`fonts/otf/kolam-otf-test.tex` (LuaLaTeX) typeset samples.",
             "- LaTeX: `python3 source/kolam-glyphs.py sty > latex/margazhi.sty`, then "
             "`\\usepackage{margazhi}` and `\\margazhi[ink=..., face=..., "
             "height=...]{MARGAZHI margazhi}`. The faces are red by default, the ground "
             "is transparent, `height` is the height of a letter's box (default "
             "1em), and `bold` draws the strands 2.5pt wide as in Margazhi Bold (`line width` sets any width). `tests/margazhi-test.tex` is a test document. With XeLaTeX, each "
             "new letter or colour holds memory until its page is shipped, so a page "
             "can hold about 25 different ones; pdfLaTeX and LuaLaTeX have no such limit.",
             f"- Designs: D01 to D{len(DESIGN_KEYS):02d} sit on the keys " + " ".join(o for o, _ in DESIGN_KEYS.values()) +
             " as outlines and on " + " ".join(f for _, f in DESIGN_KEYS.values()) +
             " (the same keys with shift on a US layout) filled, in the OTF and in "
             "`\\margazhi`. `\\margazhidesign{n}` and `\\margazhidesign*{n}` draw design n by number, "
             "which avoids escaping # $ % & _ (inside `\\margazhi` write `\\#`, `\\$` and so on).",
             "- With fontspec, load the OTF with `HyphenChar=None`: the font has no hyphen, "
             "and the - key is a design, so TeX must not hyphenate words set in it.", ""]
    for name in bold:
        lines += catalog_section(name)
    return "\n".join(lines)


def write_catalog(directory: str) -> None:
    """Write one TikZ sheet per glyph and the catalog page into the directory."""
    out = Path(directory)
    out.mkdir(parents=True, exist_ok=True)
    for name in GLYPHS:
        (out / f"{glyph_file(name)}.tex").write_text(sheet_tex([glyph_entry(name)]))
    (out / "README.md").write_text(catalog_markdown())


STY_HEAD = r"""%% margazhi.sty: the Margazhi kolam letters drawn with kolam-tikz; generated by source/kolam-glyphs.py.
%% Copyright 2026 Aalok Thakkar.  SPDX-License-Identifier: MIT
%%
%% \margazhi[keys]{MARGAZHI margazhi} draws uppercase letters with filled faces
%% and lowercase letters as outlines.  Geometric designs sit on the keys
%% %(outline_keys)s as outlines and on the same keys with shift
%% (US layout: %(filled_keys)s) filled; \margazhidesign{n} and
%% \margazhidesign*{n} draw design n as an outline or filled.
%% Keys, also accepted by \margazhisetup:
%%   ink=<colour>     strands and pulli (default: the current text colour)
%%   face=<colour>    filled faces (default: margazhired, A43C0E)
%%   height=<length>  height of a letter's box (default: 1em)
%%   bold, regular    strand width 2.5pt or 1.5pt, as in Margazhi Bold and Margazhi
%%                    Regular (default: regular)
%%   line width=<length>  any strand width, measured before scaling to height
%% The ground is left transparent.
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{margazhi}[2026/11/28 v1.000 Margazhi kolam letters drawn with kolam-tikz]
\RequirePackage{kolam-tikz}
\RequirePackage{graphicx}
\definecolor{margazhired}{HTML}{A43C0E}
\pgfkeys{/margazhi/.cd,
  ink/.code={\def\margazhi@ink{#1}},
  face/.code={\def\margazhi@face{#1}},
  height/.code={\def\margazhi@height{#1}},
  line width/.code={\def\margazhi@linewidth{#1}},
  regular/.style={line width=1.5pt},
  bold/.style={line width=2.5pt},
  ink=., face=margazhired, height=1em, regular}
\newcommand\margazhisetup[1]{\pgfkeys{/margazhi/.cd,#1}}
\ExplSyntaxOn
\msg_new:nnn {margazhi} {missing} {No~kolam~glyph~for~'#1';~skipped.}
\bool_new:N \l__margazhi_first_bool
\dim_new:N \l__margazhi_unit_dim
%% Glyph macros are named by character code.  A backslash is skipped, so
%% \#, \$, \%%, \&, \_, \{ and \} give the designs on those keys.
\cs_new_protected:Npn \margazhi_char:n #1
  {
    \str_if_eq:nnTF {#1} {~}
      {
        \skip_horizontal:n { %(space)s \l__margazhi_unit_dim }
        \bool_set_true:N \l__margazhi_first_bool
      }
      {
        \str_if_eq:nVF {#1} \c_backslash_str
          { \exp_args:Ne \__margazhi_glyph:nn { \int_eval:n { `#1 } } {#1} }
      }
  }
\cs_new_protected:Npn \__margazhi_glyph:nn #1#2
  {
    \cs_if_exist:cTF {margazhi@glyph@#1}
      {
        \bool_if:NF \l__margazhi_first_bool
          { \skip_horizontal:n { %(gap)s \l__margazhi_unit_dim } }
        \margazhi_box:n {#1}
        \resizebox{!}{\margazhi@height}
          { \use:c { margazhi@form@ #1 @ \l__margazhi_colours_tl } }
        \bool_set_false:N \l__margazhi_first_bool
      }
      { \msg_warning:nnn {margazhi} {missing} {#2} }
  }
\tl_new:N \l__margazhi_colours_tl
%% Each letter is drawn once per ink colour, face colour and strand width.  With pdfTeX or LuaTeX
%% making a PDF, and with XeTeX, it becomes a PDF form object that later uses
%% refer to; otherwise (DVI output) it is kept in a global box and copied.
\box_new:N \l__margazhi_glyph_box
\cs_new_protected:Npn \__margazhi_save_box:n #1
  {
    \box_new:c { g__margazhi_ #1 _box }
    \box_gset_eq:cN { g__margazhi_ #1 _box } \l__margazhi_glyph_box
    \cs_gset:cpn {#1} { \box_use:c { g__margazhi_ #1 _box } }
  }
\cs_new_protected:Npn \__margazhi_save_pdftex:n #1
  {
    \tex_immediate:D \pdfxform \l__margazhi_glyph_box
    \cs_gset:cpx {#1} { \exp_not:N \pdfrefxform \int_use:N \pdflastxform \scan_stop: }
  }
\cs_new_protected:Npn \__margazhi_save_luatex:n #1
  {
    \tex_immediate:D \saveboxresource \l__margazhi_glyph_box
    \cs_gset:cpx {#1}
      { \exp_not:N \useboxresource \int_use:N \lastsavedboxresourceindex \scan_stop: }
  }
\int_new:N \g__margazhi_form_int
\box_new:N \l__margazhi_form_box
%% xdvipdfmx: the drawing between bxobj and exobj becomes the form; it is
%% typeset once in a box of zero size, and later uses refer to it by name.
\cs_new_protected:Npn \__margazhi_save_xetex:n #1
  {
    \int_gincr:N \g__margazhi_form_int
    \hbox_set:Nn \l__margazhi_form_box
      {
        \tex_special:D
          {
            pdf:bxobj ~ @margazhi \int_use:N \g__margazhi_form_int \c_space_tl
            width ~ \dim_use:N \box_wd:N \l__margazhi_glyph_box \c_space_tl
            height ~ \dim_use:N \box_ht:N \l__margazhi_glyph_box \c_space_tl
            depth ~ \dim_use:N \box_dp:N \l__margazhi_glyph_box
          }
        \box_use:N \l__margazhi_glyph_box
        \tex_special:D { pdf:exobj }
      }
    \box_set_wd:Nn \l__margazhi_form_box { 0pt }
    \box_set_ht:Nn \l__margazhi_form_box { 0pt }
    \box_set_dp:Nn \l__margazhi_form_box { 0pt }
    \box_use_drop:N \l__margazhi_form_box
    \cs_gset:cpx {#1}
      {
        \hbox_to_wd:nn { \dim_use:N \box_wd:N \l__margazhi_glyph_box }
          {
            \tex_special:D { pdf:uxobj ~ @margazhi \int_use:N \g__margazhi_form_int }
            \tex_vrule:D width ~ 0pt
              height ~ \dim_use:N \box_ht:N \l__margazhi_glyph_box
              depth ~ \dim_use:N \box_dp:N \l__margazhi_glyph_box
            \tex_hfil:D
          }
      }
  }
\cs_new_eq:NN \__margazhi_save:n \__margazhi_save_box:n
\hook_gput_code:nnn { begindocument / end } { margazhi }
  {
    \sys_if_output_pdf:TF
      {
        \sys_if_engine_pdftex:T { \cs_set_eq:NN \__margazhi_save:n \__margazhi_save_pdftex:n }
        \sys_if_engine_luatex:T { \cs_set_eq:NN \__margazhi_save:n \__margazhi_save_luatex:n }
      }
      { }
    \sys_if_engine_xetex:T { \cs_set_eq:NN \__margazhi_save:n \__margazhi_save_xetex:n }
  }
\cs_new_protected:Npn \margazhi_box:n #1
  {
    \cs_if_exist:cF { margazhi@form@ #1 @ \l__margazhi_colours_tl }
      {
        \hbox_set:Nn \l__margazhi_glyph_box { \use:c {margazhi@glyph@#1} }
        \__margazhi_save:n { margazhi@form@ #1 @ \l__margazhi_colours_tl }
      }
  }
\cs_new_protected:Npn \__margazhi_setup:n #1
  {
    \leavevmode
    \margazhisetup{#1}
    \colorlet{kolamink}{\margazhi@ink}
    \colorlet{kolampaper}{kolamink}
    \colorlet{kolamTikZInk}{kolamink}
    \colorlet{kolamface}{\margazhi@face}
    \tikzset{kolam~face/.style={fill=kolamface}}
    \extractcolorspec{kolamink}\l__margazhi_ink_tl
    \extractcolorspec{kolamface}\l__margazhi_face_tl
    \tl_set:Nx \l__margazhi_colours_tl
      { \tl_to_str:N \l__margazhi_ink_tl / \tl_to_str:N \l__margazhi_face_tl / \margazhi@linewidth }
    \dim_set:Nn \l__margazhi_unit_dim { \margazhi@height * 10 / %(rows)s }
    \bool_set_true:N \l__margazhi_first_bool
  }
\NewDocumentCommand \margazhi { O{} m }
  {
    \group_begin:
    \__margazhi_setup:n {#1}
    \str_map_inline:nn {#2} { \margazhi_char:n {##1} }
    \group_end:
  }
%% \margazhidesign{n} draws design n (1 to %(designs)s) as an outline, \margazhidesign*{n} filled.
\clist_const:Nn \c__margazhi_outline_clist { %(outline)s }
\clist_const:Nn \c__margazhi_filled_clist { %(filled)s }
\cs_new_protected:Npn \__margazhi_design:Nn #1#2
  { \exp_args:Ne \__margazhi_glyph:nn { \clist_item:Nn #1 {#2} } { design~#2 } }
\NewDocumentCommand \margazhidesign { s O{} m }
  {
    \group_begin:
    \__margazhi_setup:n {#2}
    \IfBooleanTF {#1}
      { \__margazhi_design:Nn \c__margazhi_filled_clist {#3} }
      { \__margazhi_design:Nn \c__margazhi_outline_clist {#3} }
    \group_end:
  }
\ExplSyntaxOff
"""


def sty_glyph(name: str, key: str, filled: bool) -> list[str]:
    """The macro that draws one glyph, filled or as an outline, at the origin."""
    rule = BOLD_RULES[name]
    width, height = len(GLYPHS[name][0]), len(GLYPHS[name])
    return [f"\\expandafter\\def\\csname margazhi@glyph@{ord(key)}\\endcsname{{%",
            "\\begin{tikzpicture}[kolam grid]",
            f"  \\path[use as bounding box] (-.6,-.6) rectangle ({width - 1 + .6},{height - 1 + .6});",
            *(faces_tex(name, 0, 0, rule) if filled else []),
            "  \\begin{kolam}",
            f"    {SETUP % STY_LINE_WIDTH}",
            *glyph_tex(name, 0, 0, rule),
            "    \\KolamRender",
            "  \\end{kolam}",
            "\\end{tikzpicture}}"]


def sty_tex() -> str:
    """The margazhi package: uppercase letters filled, lowercase as outlines.

    Letter boxes run .6 past the outer pulli, so a gap of .8 units keeps the
    pulli of neighbouring letters as far apart as in word_tex.
    """
    global PAPER
    PAPER = "NONE"
    rows = round(10 * (len(GLYPHS["A.bold"]) - 1 + 1.2))  # tenths of a unit
    keys = list(DESIGN_KEYS.values())
    lines = [STY_HEAD % {"space": 4, "gap": round(2 * GAP - 1.2, 3), "rows": rows, "designs": len(keys),
                         "outline": ", ".join(str(ord(o)) for o, _ in keys),
                         "filled": ", ".join(str(ord(f)) for _, f in keys),
                         "outline_keys": " ".join(o for o, _ in keys),
                         "filled_keys": " ".join(f for _, f in keys)}]
    for name, filled, outline in font_glyphs():
        lines += sty_glyph(name, filled, True) + sty_glyph(name, outline, False)
    return "\n".join(lines + ["\\endinput", ""])


def main(argv: list[str]) -> int:
    global PAPER, INK, FACE, FILL_FACES, LINE_WIDTH
    if "--outline" in argv:
        FILL_FACES = False
        argv = [a for a in argv if a != "--outline"]
    for arg in [a for a in argv if a.startswith("--paper=")]:
        PAPER = arg.split("=", 1)[1].upper()
        argv = [a for a in argv if a != arg]
    for arg in [a for a in argv if a.startswith("--ink=")]:
        INK = arg.split("=", 1)[1].upper()
        argv = [a for a in argv if a != arg]
    for arg in [a for a in argv if a.startswith("--line=")]:
        LINE_WIDTH = arg.split("=", 1)[1]
        argv = [a for a in argv if a != arg]
    for arg in [a for a in argv if a.startswith("--face=")]:
        FACE = arg.split("=", 1)[1].upper()
        argv = [a for a in argv if a != arg]
    if len(argv) >= 3 and argv[1] == "word":
        sys.stdout.write(word_tex(argv[2].upper()))
    elif len(argv) == 2 and argv[1] == "sty":
        sys.stdout.write(sty_tex())
    elif len(argv) == 3 and argv[1] == "catalog":
        write_catalog(argv[2])
    elif len(argv) >= 3 and argv[1] == "sheet":
        sys.stdout.write(sheet_tex(argv[2:]))
    else:
        sys.stderr.write(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
