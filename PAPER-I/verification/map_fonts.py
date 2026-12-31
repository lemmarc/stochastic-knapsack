# SPDX-License-Identifier: Apache-2.0
"""Restore search mappings for the actual CMEX glyph set. Run with
Python (pypdf, pypdfium2, Pillow), supplying the path to a Python
interpreter with fontTools, a fresh typeset PDF and a new output path."""
from io import BytesIO
from pathlib import Path
import sys, re, subprocess, json, os
from pypdf import PdfReader,PdfWriter
from pypdf.generic import DecodedStreamObject,NameObject
import pypdfium2 as pdf
from hashlib import sha256
os.umask(0o077)
if not __debug__ or len(sys.argv)!=4:
    raise SystemExit("usage: python map_fonts.py FONTTOOLS_PYTHON ORIGINAL.pdf OUTPUT.pdf")
lookup={'tildewide':'˜','ceilingleft':'⌈','ceilingright':'⌉','parenleft':'(', 'parenright':')', 'bracketleft':'[','bracketright':']',
 'braceleft':'{','braceright':'}','floorleft':'⌊','floorright':'⌋',
 'bracketlefttp':'⎡','bracketleftbt':'⎣','bracketrighttp':'⎤','bracketrightbt':'⎦','bracketleftex':'⎢','bracketrightex':'⎥','bracelefttp':'⎧','braceleftmid':'⎨','braceleftbt':'⎩','braceex':'⎪',
 'bracerighttp':'⎫','bracerightmid':'⎬','bracerightbt':'⎭','radical':'√',
 'summation':'∑','integral':'∫','product':'∏','hatwide':'ˆ','vextendsingle':'⏐'}
def encoding(cff):
    code="""from fontTools.cffLib import CFFFontSet
import io,json,sys
s=CFFFontSet()
s.decompile(io.BytesIO(sys.stdin.buffer.read()),None)
print(json.dumps(s[0].Encoding))"""
    enc=json.loads(subprocess.check_output([sys.argv[1],'-IB','-c',code],input=cff))
    glyphs={i:lookup[re.sub(r'(?:[bB]igg?|text|display)$','',n)] for i,n in enumerate(enc) if n!='.notdef'}
    assert 0<len(glyphs)<100
    print('CMEX10',sha256(cff).hexdigest(),glyphs)
    pairs='\n'.join(f'<{i:02X}> <{ord(v):04X}>' for i,v in glyphs.items())
    stream=DecodedStreamObject()
    stream.set_data(f"""/CIDInit /ProcSet findresource begin
12 dict begin begincmap
/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def
/CMapName /CMEX10-UCS def /CMapType 2 def
1 begincodespacerange
<00> <FF>
endcodespacerange
{len(glyphs)} beginbfchar
{pairs}
endbfchar
endcmap CMapName currentdict /CMap defineresource pop end end
""".encode('ascii'))
    return stream
def images(data):
    doc=pdf.PdfDocument(data)
    for page in doc:
        bmp=page.render(scale=1.5)
        yield sha256(bmp.to_pil().tobytes()).digest()
        bmp.close()
        page.close()
    doc.close()
def convert(path, target):
    raw=path.read_bytes()
    w=PdfWriter(clone_from=PdfReader(BytesIO(raw),strict=True))
    found=False
    for page in w.pages:
        for ref in page['/Resources']['/Font'].get_object().values():
            font=ref.get_object()
            if '/ToUnicode' in font: continue
            assert font['/BaseFont'].endswith('+CMEX10') and '/Encoding' not in font
            font[NameObject('/ToUnicode')]=w._add_object(encoding(font['/FontDescriptor']['/FontFile3'].get_data()))
            found=True
    if found:
        out=BytesIO()
        w.write(out)
        data=out.getvalue()
        assert list(images(data))==list(images(raw))
        print(path,'all pages visually identical at 108 dpi')
    else:
        data=raw
    with target.open('xb') as output:
        output.write(data)

if __name__=='__main__':
    convert(Path(sys.argv[2]),Path(sys.argv[3]))
