# Stochastic Knapsack, Packing and Paths

[![Repository version](https://img.shields.io/badge/Version-v2.0.0-blue?style=flat-square)](https://github.com/lemmarc/stochastic-knapsack/releases/tag/v2.0.0) · [![Academic status](https://img.shields.io/badge/Status-Preprint-grey?style=flat-square)](CITATIONS.md)

You can send a job now or wait to learn how much room the last job left. How much is that information worth if an overrun can wipe out the day's earnings? And what if you can see the remaining room but have no permission to change the order?

Start with [Paper I’s summary](PAPER-I/manuscript/summary.pdf) for the cost of limited feedback. Follow I → IV → VII to change the penalty for failure and the freedom to respond. For route planning, read III → II to go from counting approved routes to constructing feasible choices. For rewards that survive failure, read V → VI to compare what an optimization model promises with what one order can achieve.

In this edition, I–IV and I-A are revised to 2.0.0. V–VII and V-A debut at 1.0.0. **I-A is optional.** Paper I now includes the induction. **V-A is essential** for all three parts of Paper V, Theorem 2.6.

**Quick links** · [Papers](#papers) · [Supplementary Material](#supplementary-material) · [Verification and Reproducibility](#verification-and-reproducibility) · [Formal Verification](#formal-verification) · [Citation](#citation) · [Licensing](#licensing)

## Main Results

**Paper I** · With independent sizes, fixed nonnegative rewards and complete forfeiture, compare full observation with $k$ inspections. For some absolute $K$ and every $k\ge K$, the supremum of this value ratio over stocks with positive fixed value is three. No finite stock attains it. For $n\ge k\ge K$, the shortfall of the $n$-item supremum is $\Theta((k/n)\log(en/k))$.

**Paper II** · For every feasible target, one listed feasible set simultaneously preserves the specified nonnegative additive profit coordinates within factors $1\pm\varepsilon$. The same set loses at most $\varepsilon$ in success probability across all tests at the original capacities. This holds for all subsets or the independent sets of one matroid, with independent rational load tables and fixed load and profit dimensions.

**Paper III** · Approve routes before learning the deadline law. Degree measures how the smallest menu grows with input length. In layered networks with independent rational travel-time tables, one unknown deadline needs degree zero. Without a width restriction, two need degree $\Theta(\log(1/\varepsilon))$ for small error $\varepsilon$. Matching bounds cover every deadline count and fitting width. A separate multidimensional result explains why a median can require much larger menus than a heavy atom.

**Paper IV** · How much does feedback buy if some earnings survive overflow? The paper gives a sharp protection curve for designated compatible stocks with variable common mark risk. Against fixed lists the unrestricted scalar supremum exceeds the one-mark curve by more than $0.000022$ throughout the protection range $[0,0.11]$.

**Paper V** · Attempt probabilities forget which earlier successes must fit together. For independent vector loads, take separate worst-case ratios to the best fixed list (with positive value) and divide by dimension. As dimension grows, the ratios for both attempt LPs, with and without the failure budget, converge uniformly to the same sharp curve over all reward retention levels. The normalized supremum for physical adaptive policies stays below it by a uniform positive gap. At full retention the curve equals $4/3$ and the physical ratio has limit superior below $9/8$. This bound is existential. Theorem 2.6 requires Supplement V-A.

**Paper VI** · With permanent payment and independent scalar sizes, normalize the best fixed value at capacity one to at most one. A single deterministic permutation earns at least the adaptive optimum at $a$ minus $4(1-x+a)/3$ in expectation at capacity $x$, simultaneously for all $x,a$ in $[0,1]$. The computer-assisted proof gives a full-capacity ratio at most $7/3$ and extends the comparison to feasible lists under deletion closure.

**Paper VII** · A reading can reveal a profitable continuation while every approved order forbids it. Even the failed attempt must be authorized. On a specific geometric family in fixed dimension, a volume threshold determines when orders suffice to match the limiting value with readings alone in the stated joint scaling. The law is specific to that family.

## Papers

| Paper | Title | Resources |
| --- | --- | --- |
| [I](PAPER-I/README.md) | Finite Saturation and Inventory Laws for Risky Stochastic Knapsack | [PDF](PAPER-I/manuscript/manuscript.pdf) · [Summary](PAPER-I/manuscript/summary.pdf) · [Source](PAPER-I/manuscript/manuscript.tex) · [BibTeX](PAPER-I/CITATION.bib) |
| [II](PAPER-II/README.md) | Recovering Feasible Decisions at Exact Stochastic Capacities | [PDF](PAPER-II/manuscript/manuscript.pdf) · [Summary](PAPER-II/manuscript/summary.pdf) · [Source](PAPER-II/manuscript/manuscript.tex) · [BibTeX](PAPER-II/CITATION.bib) |
| [III](PAPER-III/README.md) | How Many Routes Must Be Approved Before the Deadline Law Is Known? | [PDF](PAPER-III/manuscript/manuscript.pdf) · [Summary](PAPER-III/manuscript/summary.pdf) · [Source](PAPER-III/manuscript/manuscript.tex) · [BibTeX](PAPER-III/CITATION.bib) |
| [IV](PAPER-IV/README.md) | Partial Protection and the Limits of Ordered Stochastic Knapsack | [PDF](PAPER-IV/manuscript/manuscript.pdf) · [Summary](PAPER-IV/manuscript/summary.pdf) · [Source](PAPER-IV/manuscript/manuscript.tex) · [BibTeX](PAPER-IV/CITATION.bib) |
| [V](PAPER-V/README.md) | When Attempt Probabilities Overstate Adaptivity in Stochastic Knapsack | [PDF](PAPER-V/manuscript/manuscript.pdf) · [Summary](PAPER-V/manuscript/summary.pdf) · [Source](PAPER-V/manuscript/manuscript.tex) · [BibTeX](PAPER-V/CITATION.bib) |
| [VI](PAPER-VI/README.md) | One Order for All Residual Capacities in Stochastic Knapsack | [PDF](PAPER-VI/manuscript/manuscript.pdf) · [Summary](PAPER-VI/manuscript/summary.pdf) · [Source](PAPER-VI/manuscript/manuscript.tex) · [BibTeX](PAPER-VI/CITATION.bib) |
| [VII](PAPER-VII/README.md) | Preapproved Orders and Paid Observations in Stochastic Knapsack | [PDF](PAPER-VII/manuscript/manuscript.pdf) · [Summary](PAPER-VII/manuscript/summary.pdf) · [Source](PAPER-VII/manuscript/manuscript.tex) · [BibTeX](PAPER-VII/CITATION.bib) |

## Supplementary Material

| Supplement | Parent | Title | Resources |
| --- | --- | --- | --- |
| [I-A](SUPPLEMENT-I-A/README.md) | [Paper I](PAPER-I/README.md) | Parallel Monitoring in Risky Stochastic Knapsack | [PDF](SUPPLEMENT-I-A/supplement/supplement.pdf) · [Source](SUPPLEMENT-I-A/supplement/supplement.tex) |
| [V-A](SUPPLEMENT-V-A/README.md) | [Paper V](PAPER-V/README.md) | Rank Bounds and Fixed Orders Under Permanent Payment · essential proofs | [PDF](SUPPLEMENT-V-A/supplement/supplement.pdf) · [Source](SUPPLEMENT-V-A/supplement/supplement.tex) |

## Scope and Limitations

Overflow erases earlier rewards in the Risky model, preserves them in the Non-Risky model and leaves a fraction under partial protection. Paper II prepares static choices. In VII a policy can respond to readings only along approved prefixes. The exact gap between full feedback and a fixed list under forfeiture, the unrestricted leading physical coefficient in V and several intermediate menu regimes in VII remain open.

The reviews used OpenAI Codex. There has been no independent human mathematical verification or external human peer review.

## Verification and Reproducibility

The papers give mathematical proofs. See Paper IV, Supplement V-A, Paper VI and Paper VII for the code and recorded output used in the computational checks.

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](PUBLIC-MANIFEST.sha256) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

## Citation

Cite each paper by its own edition. [Citation guide](CITATIONS.md)

## Licensing

No additional reuse license is granted for the manuscripts, supplementary materials and their editable sources. Applicable research software is licensed under the Apache License 2.0. [Full licensing guide](LICENSING.md)

## Contributions and AI Use

See [contributions and review limitations](AI-DISCLOSURE.md) for human responsibility, AI contributions and the scope of the checks.

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)
