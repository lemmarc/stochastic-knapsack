# Reproduction

*When Attempt Probabilities Overstate Adaptivity in Stochastic Knapsack*, version 1.0.0.

## Prerequisites

The proof uses finite stocks with independent vector laws. The algorithmic statements concern explicit rational joint tables. No simulation or numerical optimizer enters the general separation proof. For typesetting, the reference build uses Tectonic 0.17.0 with its v33 resource bundle, BibTeX and Computer Modern fonts.

## Integrity

Keep the [article source](manuscript/manuscript.tex), [summary source](manuscript/summary.tex), [bibliography](manuscript/references.bib) and [section files](manuscript/sections/) together. The scientific supplement *Rank Bounds and Fixed Orders Under Permanent Payment*, version 1.0.0, contains essential proofs for Theorem 2.6. Its build is separate.

## Reproduction steps

From a fresh working copy of the manuscript directory containing just the editable sources, with the trusted v33 cache populated, run

```sh
export TZ=UTC SOURCE_DATE_EPOCH=1798588800
tectonic --only-cached --untrusted --keep-logs --keep-intermediates manuscript.tex
tectonic --only-cached --untrusted --keep-logs --keep-intermediates summary.tex
```

Tectonic handles bibliography processing and reruns. For the [supplement](../SUPPLEMENT-V-A/supplement/supplement.pdf) follow its [build and verification guide](../SUPPLEMENT-V-A/REPRODUCE.md). Only the improved physical bound at permanent payment requires the integer enclosure. The required inputs and expected outputs are included there.

## Expected results and limits

For the [article](manuscript/manuscript.pdf), the one-page [summary](manuscript/summary.pdf) and the separately built supplement, check that all references resolve and that the logs contain no missing glyphs or box warnings. Different engines or resource bundles may change page breaks. Verify searchable font maps and check pixel equality if missing mappings are supplied. An ordinary TeX reconstruction need not have the same PDF bytes.

The deterministic list algorithms are specified and proved mathematically. The included small examples are reproducible checks on specific steps. They provide no evidence of practical running time or of efficient adaptive optimization.
