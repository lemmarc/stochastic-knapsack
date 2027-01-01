# Reproduction

## Prerequisites

Use Tectonic 0.17.0 with a trusted local v33 resource cache, including BibTeX and Computer Modern.

## Integrity

From the component root, run `shasum -a 256 -c SHA256SUMS.txt` before rebuilding. Every listed file should pass.

## Reproduction steps

Copy the editable contents of [the manuscript directory](manuscript/) to a fresh directory. Keep all TeX files, the bibliography and any nested directories in place. Omit the supplied PDFs. Run in the copy

~~~sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates manuscript.tex
tectonic --only-cached --untrusted --keep-logs --keep-intermediates summary.tex
~~~

## Expected results and limits

Expect 25 manuscript pages and a one-page summary. Check for resolved references, complete glyphs and correct page breaks. Different resource bundles or additional PDF search mappings can change the bytes. Compare rendered pages as well as extracted text.

See [Verification and evidence](VERIFICATION.md) for the scope of these checks.

## Historical materials

Download the [original v1.1.0 archive](https://github.com/lemmarc/stochastic-knapsack/releases/download/v1.1.0/stochastic-knapsack-1.1.0.zip). Verify SHA-256 `a6773f290cc8925a4b5b601a59622acc92afd10085027ff060e97c98106102c3` and extract the complete archive separately. Preserve its paths and original licensing terms.

For repository v2.0.0, Paper II 1.1.0, results 1–8, 18 and 22–27 — Read the original approval, assignment and access results. For the profit comparison and the construction without either oracle in Paper III 2.0.0, consult Theorems 1 and 18 of Paper II 1.1.0.

For repository v2.0.0, Paper III 1.0.0, results 1–13 — Compare the earlier ordered scan and output boundary. For sets, oracle access and conditional cases, see results 8–13.

For repository v2.0.0, Earlier route and assignment tests — Use the archived PAPER-II/REPRODUCE.md and PAPER-III/REPRODUCE.md for the original examples, stress tests, grids and scans.
