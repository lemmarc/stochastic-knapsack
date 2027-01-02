# Reproduction

*The Value of Feedback in Stochastic Knapsack with Many Resources*, version 2.0.0.

## Prerequisites

The proof uses finite stocks with independent vector laws. The algorithmic statements concern explicit rational joint tables. No simulation or numerical optimizer enters the general separation proof. For typesetting, the reference build uses Tectonic 0.17.0 with its v33 resource bundle, BibTeX and Computer Modern fonts.

## Integrity

Keep the [article source](manuscript/manuscript.tex), [summary source](manuscript/summary.tex), [bibliography](manuscript/references.bib) and [section files](manuscript/sections/) together. Include the [editable figure](manuscript/figures/coin.tex). Run `shasum -a 256 -c SHA256SUMS.txt` from the component directory.

## Reproduction steps

From a fresh working copy of the manuscript directory containing just the editable sources, with the trusted v33 cache populated, run

```sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates manuscript.tex
tectonic --only-cached --untrusted --keep-logs --keep-intermediates summary.tex
```

Tectonic handles bibliography processing and reruns. Appendix D supplies the analytical bound. The [historical enclosure](../SUPPLEMENT-V-A/REPRODUCE.md) belongs to the [original article](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/manuscript/manuscript.pdf).

## Expected results and limits

Expect a 45-page [article](manuscript/manuscript.pdf) and a one-page [summary](manuscript/summary.pdf). Check that all references resolve and that the logs contain no missing glyphs or box warnings. Different engines or resource bundles may change page breaks. Verify searchable font maps and check pixel equality if missing mappings are supplied. An ordinary TeX reconstruction need not have the same PDF bytes.

The deterministic list algorithms are specified and proved mathematically. Small examples are reproducible checks on specific steps. They provide no evidence of practical running time or of efficient adaptive optimization.
