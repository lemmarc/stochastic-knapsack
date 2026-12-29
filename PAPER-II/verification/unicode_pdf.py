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
TABLES = {'CMEX10': ('72ed61cf23276a6e5f06dae67ec5a78583a1783b760672c85b8cb8ce558e2817',
            {0: '(',
             1: ')',
             6: '⌈',
             7: '⌉',
             8: '{',
             9: '}',
             12: '⏐',
             16: '(',
             17: ')',
             32: '(',
             33: ')',
             40: '{',
             50: '⎡',
             51: '⎤',
             52: '⎣',
             53: '⎦',
             80: '∑',
             88: '∑',
             89: '∏',
             98: 'ˆ',
             101: '˜',
             112: '√'}),
 'CMSY10': ('3ff818c5dcb96333c3124a19ef1c2e317479ffafe8a1d3a5181c4fb794e32b33',
            {0: '−',
             1: '·',
             2: '×',
             3: '∗',
             6: '±',
             18: '⊆',
             20: '≤',
             21: '≥',
             33: '→',
             49: '∞',
             50: '∈',
             54: '̸',
             55: '|',
             59: '∅',
             70: 'ℱ',
             91: '∪',
             92: '∩',
             98: '⌊',
             99: '⌋',
             100: '⌈',
             101: '⌉',
             102: '{',
             103: '}',
             104: '⟨',
             105: '⟩',
             106: '|',
             107: '‖',
             110: '\\',
             112: '√'})}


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


def mark_compounds(writer, page, number):
    # TeX draws the slash and equality sign in that order, and draws
    # the vertical stem of the maps-to arrow separately. Give readers
    # supporting ActualText the exact text of each compound run.
    runs = {
        7: (rb"[(6)]TJ /F9 10.909088 Tf 0 0 Td[(=)-277(0\))]TJ", "≠ 0)"),
        9: (rb"[(6)]TJ /F9 10.909088 Tf 0 0 Td[(=)-277(0\))]TJ", "≠ 0)"),
        12: (b"[(7!)]TJ", "↦"),
        22: (b"[(6)]TJ /F9 10.909088 Tf 0 0 Td[(=)]TJ", "≠"),
    }
    if number in runs:
        run, symbol = runs[number]
        content = page.get_contents().get_data()
        if content.count(run) != 1:
            raise ValueError("Unexpected compound operator")
        text = symbol.encode("utf-16-be").hex().encode("ascii")
        wrapped = b"/Span << /ActualText <FEFF" + text + b"> >> BDC " + run + b" EMC "
        stream = DecodedStreamObject()
        stream.set_data(content.replace(run, wrapped))
        page[NameObject("/Contents")] = writer._add_object(stream.flate_encode())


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
        mark_compounds(writer, page, number)
    if used != TABLES.keys():
        raise ValueError("Unexpected font inventory")
    with Path(target).open("xb") as output:
        writer.write(output)


if __name__ == "__main__":
    main(*sys.argv[1:])
