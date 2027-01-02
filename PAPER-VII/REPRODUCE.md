# Reproduction

## Prerequisites

Use Tectonic 0.17.0 with a trusted local v33 resource cache, including BibTeX and Computer Modern. The finite check uses Python 3.14 with assertions enabled, its standard library, a POSIX shell and diff.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

From the component root, inspect [the instructions](verification/README.md) and [the program](verification/code/finite.py). Compare the output with the supplied record. Require success from both processes.

~~~sh
python3 -ISB verification/code/finite.py | diff -u verification/results/finite.txt -
~~~

### Rebuild the PDFs

Copy the editable contents of [the manuscript directory](manuscript/) to a fresh directory. Keep all TeX files, the bibliography and any nested directories in place. Omit the supplied PDFs. Run in the copy

~~~sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates manuscript.tex
tectonic --only-cached --untrusted --keep-logs --keep-intermediates summary.tex
~~~

### Required companion editions

Use [the original Paper V](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/manuscript/manuscript.pdf) and [Supplement V-A](../SUPPLEMENT-V-A/supplement/supplement.pdf) for Corollary 2.2. Paths are relative to the cited work.

- Lemmarc. *When Attempt Probabilities Overstate Adaptivity in Stochastic Knapsack*, version 1.0.0, January 1, 2027. Theorem 2.6(iii), fixed-axis clause only, Corollary 2.2 upper bound. File `manuscript/manuscript.pdf`, SHA-256 `70585195197310f776ee57365ebbd59af2fd499435a8c3c284d22a8b0eb82f56`.
- Lemmarc. *Rank Bounds and Fixed Orders Under Permanent Payment*, version 1.0.0, January 1, 2027. Theorem 4.1, upper bound only for full retention and predetermined axes in dimension at least three. File `supplement/supplement.pdf`, SHA-256 `7d6b504d8c6ec7132d81cd8feca3bd69f95e2b4b6ff65b718919e305117f7a0e`.

## Expected results and limits

Expect no differences from [the reference output](verification/results/finite.txt). Check the printed payments for each stock. The three-order row evaluates one witness. The examples do not prove the limits.

Expect 20 manuscript pages and a one-page summary. Check for resolved references, complete glyphs and correct page breaks. Different resource bundles or additional PDF search mappings can change the bytes. Compare rendered pages as well as extracted text.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.

## Historical materials

Download the [original v1.1.0 archive](https://github.com/lemmarc/stochastic-knapsack/releases/download/v1.1.0/stochastic-knapsack-1.1.0.zip). Verify SHA-256 `a6773f290cc8925a4b5b601a59622acc92afd10085027ff060e97c98106102c3` and extract the complete archive separately. Preserve its paths and original licensing terms.

For repository v2.0.0, Paper I 1.1.0 and Paper IV 1.0.0 — For the scalar and binary precedents see Paper I, Section 1 and results 6 and 9, and Paper IV, Example 1 and Theorems 2–4. See Paper IV, results 5–16, for the moving and weighted laws, perturbations, peeling, batching and policy approximation.
