# When Attempt Probabilities Overstate Adaptivity in Stochastic Knapsack

Lemmarc · Version 1.0.0 · January 1, 2027

**Can the policy reach the next item?** A relaxation can credit an attempt even when earlier loads would prevent the policy from reaching it. The linear program LP budgets expected clipped loads in total and on each axis. LP+ also limits the expected number of attempts that would fail even on an empty knapsack. Neither constraint system records which successful loads must coexist.

Let $\alpha$ be the fraction of earlier rewards kept on overflow. For each dimension $d$ and $0\le\alpha\le1$, [Theorem 2.3](manuscript/manuscript.pdf#page=6) takes separate suprema for LP, LP+ and the optimal adaptive policy over finite stocks. The common relaxation curve is $1/M(\alpha)$. For all sufficiently large $d$, a single positive gap separates the normalized physical supremum from that curve for every $\alpha$. Matching examples for both relaxations rule out closing this gap by improving the analysis of their objective values alone. The exact unrestricted physical coefficient remains open.

See Theorem 2.5 on page 7 for restricted regimes and page 8 for the proof guide. The constructive guarantee uses LP on explicit rational joint tables at fixed rational retention and error. All three parts of [Theorem 2.6](manuscript/manuscript.pdf#page=7) require [V-A](../SUPPLEMENT-V-A/README.md). See [build and reproduction](REPRODUCE.md).

## Main Results

Attempt probabilities forget which earlier successes must fit together. For independent vector loads, take separate worst-case ratios to the best fixed list (with positive value) and divide by dimension. As dimension grows, the ratios for both attempt LPs, with and without the failure budget, converge uniformly to the same sharp curve over all reward retention levels. The normalized supremum for physical adaptive policies stays below it by a uniform positive gap. At full retention the curve equals $4/3$ and the physical ratio has limit superior below $9/8$. This bound is existential. Theorem 2.6 requires Supplement V-A.

## Manuscript

[Preprint](manuscript/manuscript.pdf) · [One-page summary](manuscript/summary.pdf) · [LaTeX source](manuscript/manuscript.tex) · [References](manuscript/references.bib) · [BibTeX](CITATION.bib)

## Supplementary Material

- [Rank Bounds and Fixed Orders Under Permanent Payment](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/SUPPLEMENT-V-A/README.md) · version 1.0.0 · essential proofs

## Verification and Reproducibility

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](SHA256SUMS.txt) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

From this component directory, run `shasum -a 256 -c SHA256SUMS.txt` before reproduction. Verify every listed file.

### Required companion editions

Paths are relative to the cited work.

- Lemmarc. *Rank Bounds and Fixed Orders Under Permanent Payment*, version 1.0.0, January 1, 2027. All three parts of Theorem 2.6 require the supplement. Its first part uses the preceding reduction in Paper V, Section 5. File `supplement/supplement.pdf`, SHA-256 `7d6b504d8c6ec7132d81cd8feca3bd69f95e2b4b6ff65b718919e305117f7a0e`.

## Citation

Cite the manuscript as version 1.0.0 using the BibTeX entry above.

## Licensing

No additional reuse license is granted for the manuscript and its editable sources. [Full licensing guide](LICENSING.md)

## Contributions and AI Use

[Contributions, review and limitations](AI-DISCLOSURE.md)

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)

## Historical materials

Download the [original v1.1.0 archive](https://github.com/lemmarc/stochastic-knapsack/releases/download/v1.1.0/stochastic-knapsack-1.1.0.zip). Verify SHA-256 `a6773f290cc8925a4b5b601a59622acc92afd10085027ff060e97c98106102c3` and extract the complete archive separately. Preserve its paths and original licensing terms.

For repository v2.0.0, Paper I 1.1.0 and Paper IV 1.0.0 — For the scalar and binary precedents see Paper I, Section 1 and results 6 and 9, and Paper IV, Example 1 and Theorems 2–4. See Paper IV, results 5–16, for the moving and weighted laws, perturbations, peeling, batching and policy approximation.
