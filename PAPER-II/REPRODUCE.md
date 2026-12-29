# Reproduction

## Prerequisites

For the mathematical checks use Python 3.10 or later with assertions enabled. Only the standard library is needed. The reference run used CPython 3.14.10 on macOS. No random inputs, network calls or external solver are involved.

For typesetting, use Tectonic 0.17.0 with a complete cached TeX bundle including the article class, geometry, AMS packages, booktabs, hyperref, Latin Modern, Computer Modern, AMSFonts and plain BibTeX. To reproduce the extraction maps also install pypdf 6.21.4 in the Python environment. These tools are independent of the mathematical checks.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

### Check the finite examples

From this directory run the following command. From the collection root enter `PAPER-II` first.

```sh
python3 -ISB verification/examples.py
```

The script enumerates all routes in seven small layered graphs, compares ordered pairs at exact cuts, and tests an envelope menu, signed increments, cycle erasure and dispersion. Check the analytical argument separately. Sections 5–6 give the common construction. For the simpler specified-deadline route, read Section 2, Section 8 and the opening of Section 9.

### Rebuild the manuscript

Start in the paper directory with no existing `build` directory. Review the sources and use a fresh copy to preserve the distributed PDF.

```sh
mkdir build
cp manuscript/*.tex manuscript/references.bib build/
(
  cd build
  TZ=UTC SOURCE_DATE_EPOCH=1798502400 tectonic --only-cached --untrusted --keep-logs --keep-intermediates manuscript.tex
)
python3 -IB verification/unicode_pdf.py build/manuscript.pdf build/mapped.pdf
cmp manuscript/manuscript.pdf build/mapped.pdf
```

Tectonic runs BibTeX and resolves the references. The last two commands reproduce and compare the searchable PDF. The mapping step checks the actual embedded font subsets before adding extraction information. With another bundle or engine, compare the rendered formulas and references independently. A different subset needs its own mapping review. The original LaTeX is the reliable source for copying mathematics, particularly stacked indices, accents and multipart symbols.

## Expected results and limits

Expect successful exit with seven graph rows. Together they cover 361 paths and 29,074 ordered pairs. The final graph has 128 paths, minimum worst deficit 1/8, menu size 9 and envelope loss 1/16. The signed example uses 133 pairs and 140 cuts. The final two rows check a repeated edge and dispersion. These finite cases establish no asymptotic bound. The reference PDF has 28 pages.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.
