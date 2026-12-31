# Reproduction

## Prerequisites

Use Paper I version 1.1.0 from the complete collection for the model, preliminary results and numerical checks.

Use Tectonic 0.17.0 with a complete, trusted cache for bundle version 33 (bundle `6ffe055852f8faf66c0acbe1a7fb27f87b869a90bad1204f3bf4d9683f597c7c`). Reference builds used CPython 3.12.16 with pypdf 6.21.4, pypdfium2 5.13.0 and Pillow 13.0.0 for PDF processing, and CPython 3.14.10 with fontTools 4.69.1 for font decoding.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

Check Theorem S18 against both subdivisions in S3, then compare the five upper bounds and two floors in S5 with the output for Theorem S27. From this supplement’s directory run the following commands with Python 3.10 or later, using the standard library and assertions enabled.

```sh
python3 -ISB ../PAPER-I/verification/crossing.py
python3 -ISB ../PAPER-I/verification/crossing_rational.py
python3 -ISB ../PAPER-I/verification/refinement.py
```

The [full instructions](https://github.com/lemmarc/stochastic-knapsack/blob/v1.1.0/PAPER-I/REPRODUCE.md) also cover the parent’s zero-inspection bound.

### Rebuild the PDF

Set `ROOT` to the absolute path of the extracted collection, `PDFPY` to the PDF interpreter and `FONTPY` to the fontTools interpreter. Work outside the collection in a fresh directory for each build. Copy all TeX files and the bibliography from the supplement directory.

~~~sh
stem=supplement
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates "$stem.tex"
"$PDFPY" -IB "$ROOT/PAPER-I/verification/map_fonts.py" "$FONTPY" "$stem.pdf" mapped.pdf
shasum -a 256 mapped.pdf
~~~

### Required companion editions

Paths are relative to the cited work.

- Lemmarc. *The Value of Adaptivity and Feedback in Risky Stochastic Knapsack*, version 1.1.0, December 30, 2026. Model, preliminary estimates and unprefixed statements. File `manuscript/manuscript.pdf`, SHA-256 `1fe689008fbb5cf48041e439dfc61409a0427afb9b2867e63295573f95455967`.

## Expected results and limits

The integer and rational covers close at 936 and 782 leaves. In S5 the first late price is 0.359986, the largest shared-test upper numerator is 999995987046432 at denominator $10^{15}$ and the gain floor is 30631336756 in units of $10^{-12}$. The unrounded lower estimate strictly exceeds 3.030627306126. The calculation relies on the physical case split in S5.

Compare the hash of `mapped.pdf` with the distributed PDF's entry in the checksums. Where needed, the mapping step adds Unicode extraction information and checks that rendered pages are unchanged at 108 dpi. A different typesetter, font bundle or PDF library can change the bytes.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.
