# Recovering Feasible Decisions at Exact Stochastic Capacities

Lemmarc · Version 2.1.0 · January 2, 2027

A distributional sketch cannot be dispatched down a road. The list must contain actual choices. The profit coordinates are part of the input. Without a profit requirement even the empty set would meet every nonnegative weak capacity bound. Loads are independent across labels and may be dependent within a label. Choose the representative before seeing the thresholds. The guarantee covers any mix of strict and weak coordinate tests.

[Theorems 1.1–1.2](manuscript/manuscript.pdf#page=2) give the construction and a lower bound on the cost of printing a list. That bound alone says nothing about the cost of optimizing a single supplied query. Both results carry over from the earlier edition (§1.4).

For paths, [Theorem 1.4](manuscript/manuscript.pdf#page=3) gives one listed route per target that loses at most $\varepsilon/2$ in on-time probability at every deadline. At a supplied rational deadline one can get within $\varepsilon$ of optimal.

**How hard is one answer?** Printing every representative can be costly simply because the list is long. [Theorem 11.1](manuscript/manuscript.pdf#page=38) asks for just one path at one supplied positive integer deadline. Even on layered directed graphs with two times per arc, the Strongish Planted Clique Hypothesis (SPCH) rules out a uniform deterministic algorithm achieving additive error $\varepsilon$ in worst-case bit time $f(r)N^{o(r)}$ for any computable $f$. Here $r=1/\varepsilon$ and $N$ is the binary input length. The constructive input exponent $O(r)$ therefore matches in order for paths.

## Main Results

For every feasible target, one listed feasible set simultaneously preserves the specified nonnegative additive profit coordinates within factors $1\pm\varepsilon$. The same set loses at most $\varepsilon$ in success probability across all tests at the original capacities. This holds for all subsets or the independent sets of one matroid, with independent rational load tables and fixed load and profit dimensions.

For these hereditary systems the deterministic construction takes $2^{\mathrm{poly}(r)}N^{O(r)}$ bit work, with at most as many independence queries. Deletion can absorb a rounding error. When a choice is compulsory, minimizing an exact scalar translation gives recovery for matroid bases with a fixed number of prescribed class counts and for static paths.

## Manuscript

[Preprint](manuscript/manuscript.pdf) · [One-page summary](manuscript/summary.pdf) · [LaTeX source](manuscript/manuscript.tex) · [References](manuscript/references.bib) · [BibTeX](CITATION.bib)

## Verification and Reproducibility

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](SHA256SUMS.txt) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

## Citation

Cite the manuscript as version 2.1.0 using the BibTeX entry above.

## Licensing

No additional reuse license is granted for the manuscript and its editable sources. [Full licensing guide](LICENSING.md)

## Contributions and AI Use

[Contributions, review and limitations](AI-DISCLOSURE.md)

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)
