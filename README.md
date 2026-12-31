# Stochastic Knapsack, Packing and Paths

[![Repository version](https://img.shields.io/badge/Version-v1.1.0-blue?style=flat-square)](https://github.com/lemmarc/stochastic-knapsack/releases/tag/v1.1.0) · [![Academic status](https://img.shields.io/badge/Status-Preprint-grey?style=flat-square)](CITATIONS.md)

How much does it cost to commit before uncertainty clears? Papers I and IV ask when to inspect a knapsack and how much reward survives overflow. Papers II and III ask which routes to approve in advance and when a dispatcher needs to know the deadline.

This edition revises Papers I and II and adds Papers III and IV. The technical companion contains essential proofs for Paper I.

**Quick links** · [Papers](#papers) · [Supplementary Material](#supplementary-material) · [Verification and Reproducibility](#verification-and-reproducibility) · [Formal Verification](#formal-verification) · [Citation](#citation) · [Licensing](#licensing)

## Main Results

**Paper I** · When overflow erases all reward, a sufficiently large fixed number of load inspections guarantees one third of the fully observed value. The factor three is sharp across inventories. Every finite stock of positive fixed-set value does strictly better.

**Paper II** · With independent loads, one list can approximate every feasible target across all thresholds without enlarging capacity. On some networks even randomized advance approval needs a polynomial degree proportional to inverse error, although the announced optimum is easy to find.

**Paper III** · On layered paths with ordered independent binary delays of common probability, suppose every single delay fits and no three fit. One known deadline admits exact polynomial optimization. For two equally likely deadlines, the stated Clique hypothesis rules out a deterministic efficient polynomial-time approximation scheme even for one route.

**Paper IV** · In an ordered binary stock with a common probability of a high draw, the worst ratio for any fixed inspection budget falls from three to two as more earned reward is protected. Near full protection the finite-stock correction changes scale, even after optimizing over reward weights.

## Papers

| Paper | Title | Resources |
| --- | --- | --- |
| [I](PAPER-I/README.md) | The Value of Adaptivity and Feedback in Risky Stochastic Knapsack | [PDF](PAPER-I/manuscript/manuscript.pdf) · [Summary](PAPER-I/manuscript/summary.pdf) · [Source](PAPER-I/manuscript/manuscript.tex) · [BibTeX](PAPER-I/CITATION.bib) |
| [II](PAPER-II/README.md) | Simultaneous Approximation at Exact Capacities for Stochastic Packing and Paths | [PDF](PAPER-II/manuscript/manuscript.pdf) · [Summary](PAPER-II/manuscript/summary.pdf) · [Source](PAPER-II/manuscript/manuscript.tex) · [BibTeX](PAPER-II/CITATION.bib) |
| [III](PAPER-III/README.md) | One Deadline or Two? Choosing a Stochastic Path Before the Deadline Is Revealed | [PDF](PAPER-III/manuscript/manuscript.pdf) · [Summary](PAPER-III/manuscript/summary.pdf) · [Source](PAPER-III/manuscript/manuscript.tex) · [BibTeX](PAPER-III/CITATION.bib) |
| [IV](PAPER-IV/README.md) | Feedback and Partial Forfeiture in Binary Stochastic Knapsack | [PDF](PAPER-IV/manuscript/manuscript.pdf) · [Summary](PAPER-IV/manuscript/summary.pdf) · [Source](PAPER-IV/manuscript/manuscript.tex) · [BibTeX](PAPER-IV/CITATION.bib) |

## Supplementary Material

| Supplement | Parent | Title | Resources |
| --- | --- | --- | --- |
| [I-A](SUPPLEMENT-I-A/README.md) | [Paper I](PAPER-I/README.md) | Technical companion to The Value of Adaptivity and Feedback in Risky Stochastic Knapsack · essential proofs | [PDF](SUPPLEMENT-I-A/supplement/supplement.pdf) · [Source](SUPPLEMENT-I-A/supplement/supplement.tex) |

## Scope and Limitations

The first sufficient inspection budget and the exact worst ratios with zero or one inspection remain open. Paper IV’s settlement formula requires its ordered binary model. Paper II separates list size from computation for a single query. Its explicit algorithms can be expensive even when the degree is optimal. Paper III states the complexity hypotheses for each lower bound.

The Prior work guides for Papers I and II explain the revisions, including the clarification about exceptional high outcomes in Paper I.

## Verification and Reproducibility

The papers give mathematical proofs. See each paper for the code used in the computational checks.

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](PUBLIC-MANIFEST.sha256) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

## Citation

Cite each paper by its own edition. [Citation guide](CITATIONS.md)

## Licensing

No additional reuse license is granted for the manuscripts, supplementary materials and their editable sources. Applicable research software is licensed under the Apache License 2.0. File-specific terms take precedence for `PAPER-I/verification/unicode_pdf.py` (Excluded from project grants) and `PAPER-II/verification/unicode_pdf.py` (Excluded from project grants). [Full licensing guide](LICENSING.md)

## Contributions and AI Use

See [contributions and review limitations](AI-DISCLOSURE.md) for human responsibility, AI contributions and the scope of the checks.

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)
