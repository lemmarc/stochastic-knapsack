# Reproduction

This guide concerns *Rank Bounds and Fixed Orders Under Permanent Payment*, version 1.0.0, accompanying [the article](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/manuscript/manuscript.pdf), version 1.0.0. Run commands from the directory containing this guide.

## Prerequisites

Python 3.10 or later with its standard library suffices for all computations. The reference run used CPython 3.14.10 on arm64. No network, random seed, external data, optimizer or nonstandard arithmetic package is needed. The comparison commands use a POSIX shell and diff.

## Integrity

The [enclosure script](verification/code/enclosure.py) uses exact integer arithmetic. Read it before execution. The expected results are [the total](verification/results/enclosure.txt) and [all 512 rows](verification/results/strips.csv). Use exact text comparison. The first line of the CSV identifies its columns.

## Reproduction steps

```sh
python3 -ISB verification/code/enclosure.py
python3 -ISB verification/code/enclosure.py | diff -u verification/results/enclosure.txt -
python3 -ISB verification/code/enclosure.py --strips | diff -u verification/results/strips.csv -
python3 -ISB verification/code/finite_checks.py | diff -u verification/results/finite_checks.txt -
```

Each comparison should produce no differences with both processes exiting successfully. In a shell supporting it, `set -o pipefail` propagates failure of either command.

## Expected results and limits

**Essential calculation for Theorem 2.1 only.** Section 2.3 of the [supplement](supplement/supplement.pdf) proves a lower bound for the denominator on a whole rectangle using opposite corners for its two terms. This is an enclosure of a continuum. For each of N = 512 horizontal intervals the script scans P = 4096 parameter intervals, comparing integer cross products. A row gives the zero-based strip, first minimizing column (−1 if no improvement over the initial cap of one), unreduced numerator and denominator of the capped minimum, and its reciprocal minus one rounded upward in units of 1/10,000,000. The scan checks positivity and both inequalities defining the ceiling. A retained minimizing column alone cannot certify the other 4095 comparisons. Regenerate all of them.

```text
rectangles 2097152
strip sum 636017514
upper bound 5756017514/5120000000
margin below 9/8 1991243/2560000000
```

Add one to the strip sum divided by 512 times 10,000,000. This is a one-sided physical upper bound. The general strict separation needs no numerical certificate.

**Optional calculations.** [Finite checks](verification/code/finite_checks.py) compare permanent-payment values from exact adaptive recursion and exhaustive lists for three scalar stocks and two small diagonals. They check the inclusion score for all 16 subsets on one four-label stock at three retentions, including its conditional means, and verify the four rounding thresholds by rational arithmetic. [Expected output](verification/results/finite_checks.txt) gives the five optima, number of masks across retentions and the exact arithmetic. These tiny, partly exhaustive routines illustrate individual steps. They do not implement the polynomial approximation algorithms or establish general claims by testing.

## Typesetting

Use the [source](supplement/supplement.tex), its sections and references.bib in a fresh copy of the supplement directory without PDFs. From that copy, with Tectonic 0.17.0 and a populated v33 cache, run

```sh
TZ=UTC SOURCE_DATE_EPOCH=1798588800 tectonic --only-cached --untrusted --keep-logs --keep-intermediates supplement.tex
```

Tectonic runs BibTeX and repeats typesetting. The reference build uses Computer Modern and checks font maps, links, page geometry and pixel equality for any added text mappings. Different engines, caches and PDF search maps can change output bytes. The scientific inputs are local. The mathematical use of the article's Section 5 is independent of the typesetting build.
