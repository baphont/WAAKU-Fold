"""Build the WAAKU Fold SemiBold desktop and web fonts from editable sources.
Copyright 2026 JC.WAAKU. Licensed under the SIL Open Font License 1.1.
"""
from pathlib import Path
from array import array
from io import BytesIO
from fontTools.ttLib.ttFont import reorderFontTables
import json
import lzma
from fontTools.ttLib import TTFont, newTable, woff2
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphCoordinates, GlyphComponent
from fontTools.ttLib.tables.ttProgram import Program

ROOT = Path(__file__).resolve().parent
STEM = "WAAKUFold-SemiBold"


def make_glyph(row):
    glyph = Glyph()
    if "component" in row:
        c = GlyphComponent()
        c.glyphName, c.x, c.y, c.flags = row["component"]
        glyph.numberOfContours = -1
        glyph.components = [c]
        return glyph
    glyph.numberOfContours = len(row["contours"])
    glyph.coordinates = GlyphCoordinates()
    glyph.flags = array("B")
    glyph.endPtsOfContours = []
    glyph.program = Program()
    glyph.program.fromBytecode(b"")
    for ring in row["contours"]:
        if not ring:
            raise ValueError("Empty contour in " + row["name"])
        for x, y, on_curve in ring:
            glyph.coordinates.append((x, y))
            glyph.flags.append(on_curve)
        glyph.endPtsOfContours.append(len(glyph.coordinates) - 1)
    return glyph


def save_web(font, path):
    # Buffer growing streams in place for a large CJK font with fontTools 4.69.1.
    original = woff2.WOFF2GlyfTable._encodeGlyph
    compress = woff2.brotli.compress

    def encode(table, index):
        if index == 0:
            for stream in table.subStreams:
                setattr(table, stream, bytearray())
        original(table, index)

    try:
        woff2.WOFF2GlyfTable._encodeGlyph = encode
        woff2.brotli.compress = lambda data, mode: compress(data, mode=mode, quality=5)
        font.flavor = "woff2"
        font.save(path)
    finally:
        woff2.WOFF2GlyfTable._encodeGlyph = original
        woff2.brotli.compress = compress
        font.flavor = None


def build():
    out = ROOT / "build"
    out.mkdir(exist_ok=True)
    font = TTFont(recalcTimestamp=False)
    font.importXML(ROOT / "layout.ttx")
    # XML parsing trims the final newline of the embedded license.
    font["name"].setName((ROOT / "OFL.txt").read_text(encoding="utf-8"), 13, 3, 1, 1033)
    font["loca"] = newTable("loca")
    glyf = font["glyf"] = newTable("glyf")
    glyf.glyphOrder = font.getGlyphOrder()
    glyf.glyphs = {}
    plain = ROOT / "outlines.jsonl"
    stream = (plain.open(encoding="utf-8") if plain.is_file() else
              lzma.open(ROOT / "outlines.jsonl.xz", "rt", encoding="utf-8"))
    with stream:
        for line in stream:
            row = json.loads(line)
            key = row["name"]
            if key in glyf.glyphs:
                raise ValueError("Duplicate glyph " + key)
            glyf.glyphs[key] = make_glyph(row)
    if set(glyf.glyphs) != set(glyf.glyphOrder):
        raise ValueError("Outline names must match GlyphOrder in layout.ttx")
    print(len(glyf.glyphOrder), "glyphs", len(font.getBestCmap()), "code points", flush=True)
    raw = BytesIO()
    font.save(raw, reorderTables=False)
    raw.seek(0)
    with (out / (STEM + ".ttf")).open("wb") as desktop:
        order = sorted(k for k in font.keys() if k != "GlyphOrder")
        reorderFontTables(raw, desktop, tableOrder=order)
    save_web(font, out / (STEM + ".woff2"))
    print("Built", out)


if __name__ == "__main__":
    build()
