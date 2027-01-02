# Rank Bounds and Fixed Orders Under Permanent Payment

Lemmarc · Version 1.0.0 · January 1, 2027

All three permanent-payment claims in Theorem 2.6 of [Paper V 1.0.0](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/manuscript/manuscript.pdf) need [these proofs](supplement/supplement.pdf). Read V §5 before V-A §2. Check the two corners used for the denominator bound, then reproduce the [512 strips](REPRODUCE.md). The grid gives a strict upper bound below $9/8$ for the physical ratio’s dimension-normalized limit superior. Section 3 gives the separate $4d/3+774$ algorithm. Section 4 proves the fixed-axis upper bound for $d\ge3$. Neither uses the enclosure.

[Paper V 2.0.0](../PAPER-V/README.md) is self-contained. This supplement provides essential proofs for [When Attempt Probabilities Overstate Adaptivity in Stochastic Knapsack](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/README.md), version 1.0.0.

## Main Results

Theorem 2.1 uses the rank comparison and integer enclosure. Section 3 gives a deterministic polynomial-time algorithm on the stated rational inputs. Section 4 matches the lower bound of $d+1$ for predetermined axes when $d\ge3$. These last two arguments are independent of the enclosure.

## Supplementary Material

[PDF](supplement/supplement.pdf) · [Source](supplement/supplement.tex) · [References](supplement/references.bib)

## Verification and Reproducibility

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](SHA256SUMS.txt) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

From this component directory, run `shasum -a 256 -c SHA256SUMS.txt` before reproduction. Verify every listed file.

## Citation

Cite the [parent paper](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/CITATION.bib) with this supplement’s title, edition and result locator.

## Licensing

No additional reuse license is granted for the scientific supplement and its editable sources. Applicable research software is licensed under the Apache License 2.0. [Full licensing guide](LICENSING.md)

## Contributions and AI Use

[Contributions, review and limitations](AI-DISCLOSURE.md)

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)
