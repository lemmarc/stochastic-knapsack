# Reproduction

## Prerequisites

For the mathematical checks use Python 3.10 or later with assertions enabled. They use only the standard library and generate all inputs locally. The reference run took about six seconds on CPython 3.14.10.

Use Tectonic 0.17.0 with a complete, trusted cache for bundle version 33 (bundle `6ffe055852f8faf66c0acbe1a7fb27f87b869a90bad1204f3bf4d9683f597c7c`). Reference builds used CPython 3.12.16 with pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0 for PDF processing, and CPython 3.14.10 with fontTools 4.69.1 for font decoding.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

### Check the mathematics

From this paper’s directory run the following commands. Each must exit successfully.

```sh
python3 -ISB verification/routes.py
python3 -ISB verification/peel.py
```

Read the small grid test alongside the opposite-order construction. Check the scan by comparing the retained witnesses with explicit paths at each integer cut.

### Rebuild the PDFs

Set `ROOT` to the absolute path of the extracted collection, `PDFPY` to the PDF interpreter and `FONTPY` to the fontTools interpreter. Work outside the collection in a fresh directory for each build. Copy the paper's `manuscript` TeX files and bibliography there. For the one-page overview, copy only `summary.tex` and set `stem=summary` instead.

~~~sh
stem=manuscript
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates "$stem.tex"
"$PDFPY" -IB "$ROOT/PAPER-I/verification/map_fonts.py" "$FONTPY" "$stem.pdf" mapped.pdf
shasum -a 256 mapped.pdf
~~~

## Expected results and limits

Expect 256 routes on the smallest grid and 73 and 289 cases on the other grids. Ten networks have 512 paths and eight cuts each. The multi-mark test covers 18,000 prefixes, including 376 grouped additions. The binary test covers 1,248 cases.

Compare the hash of `mapped.pdf` with the distributed PDF's entry in the checksums. Where needed, the mapping step adds Unicode extraction information and checks that rendered pages are unchanged at 108 dpi. A different typesetter, font bundle or PDF library can change the bytes.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.
