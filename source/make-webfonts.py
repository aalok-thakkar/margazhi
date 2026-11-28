#!/usr/bin/env python3
"""Write WOFF2 and WOFF versions of the OTF fonts for the web.

  python3 source/make-webfonts.py

Reads fonts/otf/Margazhi-*.otf and writes fonts/web/Margazhi-*.woff2 and
.woff.  WOFF2 needs the brotli Python module.
"""

import glob
import os

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    web = os.path.join(ROOT, "fonts", "web")
    os.makedirs(web, exist_ok=True)
    for path in sorted(glob.glob(os.path.join(ROOT, "fonts", "otf", "Margazhi-*.otf"))):
        stem = os.path.splitext(os.path.basename(path))[0]
        for flavor in ("woff2", "woff"):
            font = TTFont(path)
            font.flavor = flavor
            target = os.path.join(web, f"{stem}.{flavor}")
            font.save(target)
            print(os.path.relpath(target, ROOT))


if __name__ == "__main__":
    main()
