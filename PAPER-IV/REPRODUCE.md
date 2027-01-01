# Reproduction

## Prerequisites

Use Tectonic 0.17.0 with a trusted local v33 resource cache, including BibTeX and Computer Modern. The finite check uses Python 3.14 with assertions enabled, its standard library, a POSIX shell and diff.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

From the component root, inspect [the instructions](verification/README.md) and [the program](verification/code/intervals.py). Compare the output with the supplied record. Require success from both processes.

~~~sh
python3 -ISB verification/code/intervals.py | diff -u verification/certificates/intervals.txt -
~~~

### Rebuild the PDFs

Copy the editable contents of [the manuscript directory](manuscript/) to a fresh directory. Keep all TeX files, the bibliography and any nested directories in place. Omit the supplied PDFs. Run in the copy

~~~sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates manuscript.tex
tectonic --only-cached --untrusted --keep-logs --keep-intermediates summary.tex
~~~

## Expected results and limits

Expect no differences from [the reference output](verification/certificates/intervals.txt). Expect 330 closed cells and 119,808 terminal choices. The proof in §4 supplies the reduction to these comparisons.

Expect 14 manuscript pages and a one-page summary. Check for resolved references, complete glyphs and correct page breaks. Different resource bundles or additional PDF search mappings can change the bytes. Compare rendered pages as well as extracted text.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.

## Historical materials

Download the [original v1.1.0 archive](https://github.com/lemmarc/stochastic-knapsack/releases/download/v1.1.0/stochastic-knapsack-1.1.0.zip). Verify SHA-256 `a6773f290cc8925a4b5b601a59622acc92afd10085027ff060e97c98106102c3` and extract the complete archive separately. Preserve its paths and original licensing terms.

For repository v2.0.0, Paper I 1.1.0 and Paper IV 1.0.0 — For the scalar and binary precedents see Paper I, Section 1 and results 6 and 9, and Paper IV, Example 1 and Theorems 2–4. See Paper IV, results 5–16, for the moving and weighted laws, perturbations, peeling, batching and policy approximation.

For repository v2.0.0, Paper IV 1.0.0, settlement and weighted examples — Use the earlier PAPER-IV/REPRODUCE.md for settlement, weighted and batch checks. The current separation has a separate interval certificate.
