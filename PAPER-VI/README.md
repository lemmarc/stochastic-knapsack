# One Order for All Residual Capacities in Stochastic Knapsack

Lemmarc · Version 1.0.0 · January 1, 2027

The order is chosen before either residual is specified. Both policies must obey the same nonempty family of lists closed under deletion, including failed attempts. Without side constraints the list extends to a permutation. The exact gap and an efficient construction remain open.

The [proof of exclusion](manuscript/manuscript.pdf#page=13) starts from necessary inequalities. Follow Appendix A with the [rule map](VERIFICATION.md#from-the-theorem-to-the-programs) and [exact commands](REPRODUCE.md). The two implementations share this reduction. Check each against its own transcript.

## Main Results

With permanent payment and independent scalar sizes, normalize the best fixed value at capacity one to at most one. A single deterministic permutation earns at least the adaptive optimum at $a$ minus $4(1-x+a)/3$ in expectation at capacity $x$, simultaneously for all $x,a$ in $[0,1]$. The computer-assisted proof gives a full-capacity ratio at most $7/3$ and extends the comparison to feasible lists under deletion closure.

## Manuscript

[Preprint](manuscript/manuscript.pdf) · [One-page summary](manuscript/summary.pdf) · [LaTeX source](manuscript/manuscript.tex) · [References](manuscript/references.bib) · [BibTeX](CITATION.bib)

## Verification and Reproducibility

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](SHA256SUMS.txt) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

From this component directory, run `shasum -a 256 -c SHA256SUMS.txt` before reproduction. Verify every listed file.

## Citation

Cite the manuscript as version 1.0.0 using the BibTeX entry above.

## Licensing

No additional reuse license is granted for the manuscript and its editable sources. Applicable research software is licensed under the Apache License 2.0. [Full licensing guide](LICENSING.md)

## Contributions and AI Use

[Contributions, review and limitations](AI-DISCLOSURE.md)

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)

## Historical materials

Download the [original v1.1.0 archive](https://github.com/lemmarc/stochastic-knapsack/releases/download/v1.1.0/stochastic-knapsack-1.1.0.zip). Verify SHA-256 `a6773f290cc8925a4b5b601a59622acc92afd10085027ff060e97c98106102c3` and extract the complete archive separately. Preserve its paths and original licensing terms.

For repository v2.0.0, Paper I 1.1.0, Section 5.1 — Compare the conditioned replay under forfeiture with the changing fitting cutoff in Paper VI.
