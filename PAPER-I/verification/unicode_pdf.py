"""Add extraction information to this edition's Tectonic output.

Use pypdf 6.21.4. The first argument is the original typeset PDF. The
second must be a new file. The tables refer only to the named subsets
identified by their embedded CFF bytes. A new build with different
subsets requires a new inspection of the encodings.
"""
from hashlib import sha256
from pathlib import Path
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject

# Code positions from the embedded Type 1C encodings. The extension
# pieces are individual glyphs. They do not each mean a full delimiter.
TABLES = {'CMEX10': ('bf15e91259a387906193f4b06d861208c4705c4550c1a15e7aa57c17c7201a20',
            {0: '(',
             1: ')',
             2: '[',
             3: ']',
             8: '{',
             9: '}',
             18: '(',
             19: ')',
             22: '⌊',
             23: '⌋',
             26: '{',
             27: '}',
             32: '(',
             33: ')',
             40: '{',
             56: '⎧',
             58: '⎩',
             60: '⎨',
             62: '⎪',
             80: '∑',
             82: '∫',
             88: '∑',
             89: '∏',
             90: '∫',
             98: 'ˆ',
             104: '[',
             105: ']'})}


def cmap(name, glyphs):
    pairs = [f"<{code:02X}> <{char.encode('utf-16-be').hex().upper()}>"
             for code, char in sorted(glyphs.items())]
    text = "\n".join([
        "/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
        "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def",
        f"/CMapName /{name}-UCS def", "/CMapType 2 def",
        "1 begincodespacerange", "<00> <FF>", "endcodespacerange",
        f"{len(pairs)} beginbfchar", *pairs, "endbfchar", "endcmap",
        "CMapName currentdict /CMap defineresource pop", "end", "end", ""
    ])
    stream = DecodedStreamObject()
    stream.set_data(text.encode("ascii"))
    return stream


def main(source, target):
    original = PdfReader(source, strict=True)
    writer = PdfWriter(clone_from=original)
    used = set()
    for number, page in enumerate(writer.pages, 1):
        for ref in page["/Resources"]["/Font"].get_object().values():
            font = ref.get_object()
            if "/ToUnicode" in font:
                continue
            name = font["/BaseFont"].split("+")[-1]
            expected, table = TABLES[name]
            data = font["/FontDescriptor"]["/FontFile3"].get_data()
            if sha256(data).hexdigest() != expected or "/Encoding" in font:
                raise ValueError("Unexpected font encoding")
            font[NameObject("/ToUnicode")] = writer._add_object(cmap(name, table))
            used.add(name)
    if used != TABLES.keys():
        raise ValueError("Unexpected font inventory")
    with Path(target).open("xb") as output:
        writer.write(output)


if __name__ == "__main__":
    main(*sys.argv[1:])
