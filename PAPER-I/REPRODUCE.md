# Reproduction

## Prerequisites

For the mathematical checks use Python 3.10 or later with assertions enabled. Only the standard library is needed. The reference run used CPython 3.14.10 on macOS. No random inputs, network calls or external solver are involved.

For typesetting, use Tectonic 0.17.0 with a complete cached TeX bundle including the article class, geometry, AMS packages, booktabs, hyperref, Latin Modern, Computer Modern, AMSFonts and plain BibTeX. To reproduce the extraction maps also install pypdf 6.21.4 in the Python environment. These tools are independent of the mathematical checks.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

### Check the numerical bounds

From this directory run the three scripts. From the collection root enter `PAPER-I` first.

```sh
python3 -ISB verification/lower.py
python3 -ISB verification/scalar.py
python3 -ISB verification/verify.py
```

Read Sections 2–4 in parallel. Each program must exit successfully with all assertions active. No certificate download is needed. To follow the limiting feedback proof separately, use Lemma 2, Section 2, Lemmas 7 and 9, and Sections 5–6.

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

The first late price is `11233/31250`. The lower gain floor in units of $10^{-12}$ is `30074455807`, strictly above `30074000000`. The scalar test reports rows `[8216, 4602, 2683]` and `[30807, 537, 828]` and ends with `PASS`. The box check ends with `PASS 12 classes 4839 leaves 24 max depth`. These values check Sections 3–4 and a scalar estimate in Section 7. The reference PDF has 29 pages.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.
