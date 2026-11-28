#!/usr/bin/env python3
"""Zip the files a user needs into dist/Margazhi-<version>.zip.

  python3 source/make-release.py

The zip holds the fonts (OTF and web), the LaTeX package, the specimen, the
demo page, the README, FONTLOG and the licenses.  The version comes from the
Regular font's name table.
"""

import os
import zipfile

from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ["README.md", "OFL.txt", "LICENSE", "FONTLOG.txt", "CHANGELOG.md", "index.html", "glyphs.html"]
FOLDERS = ["fonts", "latex", "specimen", "webpage_files"]
SKIP = (".DS_Store", ".aux", ".log", ".fls", ".fdb_latexmk")


def version() -> str:
    """The version string of Margazhi Regular, such as 1.000."""
    font = TTFont(os.path.join(ROOT, "fonts", "otf", "Margazhi-Regular.otf"))
    return font["name"].getDebugName(5).split()[-1]


def members() -> list[str]:
    """Paths relative to the repository root that go into the zip."""
    paths = list(FILES)
    for folder in FOLDERS:
        for directory, _, files in os.walk(os.path.join(ROOT, folder)):
            paths += [os.path.relpath(os.path.join(directory, name), ROOT)
                      for name in files if not name.endswith(SKIP)]
    return sorted(paths)


def main() -> None:
    name = f"Margazhi-{version()}"
    os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
    target = os.path.join(ROOT, "dist", name + ".zip")
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in members():
            archive.write(os.path.join(ROOT, path), os.path.join(name, path))
    print(os.path.relpath(target, ROOT))


if __name__ == "__main__":
    main()
