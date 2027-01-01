# Reproduction

## Prerequisites

Use Tectonic 0.17.0 with a trusted local v33 resource cache, including BibTeX and Computer Modern.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

Copy the editable contents of [the supplement directory](supplement/) to a fresh directory. Keep all TeX files, the bibliography and any nested directories in place. Omit the supplied PDFs. Run in the copy

~~~sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates supplement.tex
~~~

### Required companion editions

Paths are relative to the cited work.

- Lemmarc. *Finite Saturation and Inventory Laws for Risky Stochastic Knapsack*, version 2.0.0, January 1, 2027. Sections 8–10, including Corollary 8.8 and Proposition 9.1. File `manuscript/manuscript.pdf`, SHA-256 `3dd4a6150bd47b25f554d749d1e9e369eb1f5717ac7e4a559ff4edc524066753`.

## Expected results and limits

Expect 4 supplement pages. Check for resolved references, complete glyphs and correct page breaks. Different resource bundles or additional PDF search mappings can change the bytes. Compare rendered pages as well as extracted text.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.

## Historical materials

Download the [original v1.1.0 archive](https://github.com/lemmarc/stochastic-knapsack/releases/download/v1.1.0/stochastic-knapsack-1.1.0.zip). Verify SHA-256 `a6773f290cc8925a4b5b601a59622acc92afd10085027ff060e97c98106102c3` and extract the complete archive separately. Preserve its paths and original licensing terms.

For repository v2.0.0, Paper I 1.1.0 and Supplement I-A 1.0.0 — Read the two archived PDFs together. Compare S1–9 with results 7.1–7.9 in Paper I 2.0.0 and S10–17 with results 8.1–8.8. S28 continues as Supplement I-A 2.0.0, Theorem 1.1.

For repository v2.0.0, Earlier fixed benchmark and Supplement I-A results S18–27 — Follow PAPER-I/REPRODUCE.md and SUPPLEMENT-I-A/REPRODUCE.md in the earlier archive. For S18–26 use both crossing programs. For S27 use refinement.py with its physical case split. Use Python 3.10 or later with assertions enabled.
