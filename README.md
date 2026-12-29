# Stochastic Knapsack, Packing and Paths

**Lemmarc · Repository version 1.0.0**

How much does it cost to decide before information arrives? In a risky knapsack, an inspection reveals how much space is left. In packing and routing, a decision may have to meet a capacity or deadline announced later.

## Main results

### The Value of Adaptivity and Feedback in Risky Stochastic Knapsack

**The limiting worst-case feedback gap is three.** In risky knapsack, strict overflow forfeits all reward. With independent nonnegative sizes and fixed nonnegative rewards, n − 1 inspections recover full value on every stock of n items. Yet the supremum of full over limited expected reward is at least three for every finite inspection budget k. We prove it tends to three with excess O(1/k), taking ratios over stocks with positive fixed-set value.

Without inspections the worst-case ratio satisfies **3.03 < G < 3.6** by exact computational bounds. For explicit finite rational inputs, we give a deterministic polynomial-time approximation scheme at unchanged capacity for each fixed budget.

### Simultaneous Approximation at Exact Capacities for Stochastic Packing and Paths

**One substitute per target works at every threshold.** For fixed dimensions and independent nonnegative sizes or lengths given by explicit finite rational tables, the optimal polynomial degree for explicit simultaneous lists in packing and static routing is **Θ(1/ε)**. No lower bound on atom probabilities is needed.

For subsets and matroid independent sets, a substitute preserves each nonnegative additive profit within relative error ε and loses at most ε in joint fit probability at every capacity vector. At a specified rational deadline, we find a static path within additive ε of the best on-time probability without extending the deadline. This answers Open Question 3 in Li and Liu’s December 23, 2015 author version for this input model.

## Papers and supporting materials

[Paper I](PAPER-I/README.md) · [Preprint](PAPER-I/manuscript/manuscript.pdf) · [LaTeX source](PAPER-I/manuscript/manuscript.tex) · [References](PAPER-I/manuscript/references.bib) · [Verification](PAPER-I/VERIFICATION.md) · [Reproduction](PAPER-I/REPRODUCE.md)

[Paper II](PAPER-II/README.md) · [Preprint](PAPER-II/manuscript/manuscript.pdf) · [LaTeX source](PAPER-II/manuscript/manuscript.tex) · [References](PAPER-II/manuscript/references.bib) · [Verification](PAPER-II/VERIFICATION.md) · [Reproduction](PAPER-II/REPRODUCE.md)

Each paper · Public manuscript and sources, with no additional reuse license.

## Evidence and scope

For feedback, Senge’s LAIF project obtained an asymptotic upper bound of four in general and three for small clipped means. Our unrestricted limit is analytical. The exact gap G without inspections remains open.

For packing and paths, the matching lower bounds concern lists of actual solutions. The construction has a computable but potentially prohibitive parameter factor. The complexity of optimizing a single query remains open.

[Collection verification](VERIFICATION.md) · [Collection reproduction](REPRODUCE.md) · [Prior work](PRIOR-ART.md) · [Checksums](PUBLIC-MANIFEST.sha256)

Preprints without external human peer review. [Contributions and AI use](AI-DISCLOSURE.md)

## Citation and reuse

- Lemmarc. *The Value of Adaptivity and Feedback in Risky Stochastic Knapsack*. Preprint, version 1.0.0, December 29, 2026. [BibTeX](PAPER-I/CITATION.bib)
- Lemmarc. *Simultaneous Approximation at Exact Capacities for Stochastic Packing and Paths*. Preprint, version 1.0.0, December 29, 2026. [BibTeX](PAPER-II/CITATION.bib)

[Citation records](CITATIONS.md) · [Licensing and attribution](LICENSING.md)

Research inquiries go to [research@lemmarc.org](mailto:research@lemmarc.org). Send mathematical corrections and attribution reports to [corrections@lemmarc.org](mailto:corrections@lemmarc.org).
