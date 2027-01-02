# Stochastic Knapsack, Packing and Paths

[![Repository version](https://img.shields.io/badge/Version-v3.0.0-blue?style=flat-square)](https://github.com/lemmarc/stochastic-knapsack/releases/tag/v3.0.0) · [![Academic status](https://img.shields.io/badge/Status-Preprint-grey?style=flat-square)](CITATIONS.md)

You can send a job now or wait to learn how much room the last job left. How much is that information worth if an overrun can wipe out the day's earnings? And what if you can see the remaining room but have no permission to change the order?

Start with [Paper I’s summary](PAPER-I/manuscript/summary.pdf) for the cost of limited feedback. Follow I → IV → VII to change the penalty for failure and the freedom to respond. For route planning, read III → II to go from counting approved routes to constructing feasible choices. Read V → VI for the value of feedback with many resources and the power of one order across capacities.

**Revised in this edition** · [II](PAPER-II/README.md) and [III](PAPER-III/README.md) 2.1.0 on search and approval costs · [V](PAPER-V/README.md) 2.0.0 on inventory and feedback.

**Quick links** · [Papers](#papers) · [Supplementary Material](#supplementary-material) · [Verification and Reproducibility](#verification-and-reproducibility) · [Formal Verification](#formal-verification) · [Citation](#citation) · [Licensing](#licensing)

## Main Results

**Paper I** · With independent sizes, fixed nonnegative rewards and complete forfeiture, compare full observation with $k$ inspections. For some absolute $K$ and every $k\ge K$, the supremum of this value ratio over stocks with positive fixed value is three. No finite stock attains it. For $n\ge k\ge K$, the shortfall of the $n$-item supremum is $\Theta((k/n)\log(en/k))$.

**Paper II** · A feasible decision must survive rounding at the original capacities. One representative preserves profits and meets every threshold test within the stated probability tolerance for subsets or one matroid. On paths, even finding one near-optimal route at a supplied deadline faces a conditional barrier matching the order of the construction exponent.

**Paper III** · Approve routes before learning the deadline law. Some networks need many approvals even when the request reveals the best route. Others have one optimal route for every request, yet constructing even an approximate menu can be hard. Both search bounds use the Strongish Planted Clique Hypothesis.

**Paper IV** · How much does feedback buy if some earnings survive overflow? The paper gives a sharp protection curve for designated compatible stocks with variable common mark risk. Against fixed lists the unrestricted scalar supremum exceeds the one-mark curve by more than $0.000022$ throughout the protection range $[0,0.11]$.

**Paper V** · Feedback lets a policy choose jobs that fit the space left over. At every interior retention level, suitably chosen exponential inventories beat the sharp subexponential benchmark. Successful loads must fit together, a constraint missed by attempt probabilities. Exploiting it gives stronger fixed lists against physical policies.

**Paper VI** · With permanent payment and independent scalar sizes, normalize the best fixed value at capacity one to at most one. A single deterministic permutation earns at least the adaptive optimum at $a$ minus $4(1-x+a)/3$ in expectation at capacity $x$, simultaneously for all $x,a$ in $[0,1]$. The computer-assisted proof gives a full-capacity ratio at most $7/3$ and extends the comparison to feasible lists under deletion closure.

**Paper VII** · A reading can reveal a profitable continuation while every approved order forbids it. Even the failed attempt must be authorized. On a specific geometric family in fixed dimension, a volume threshold determines when orders suffice to match the limiting value with readings alone in the stated joint scaling. The law is specific to that family.

## Papers

| Paper | Title | Resources |
| --- | --- | --- |
| [I](PAPER-I/README.md) | Finite Saturation and Inventory Laws for Risky Stochastic Knapsack | [PDF](PAPER-I/manuscript/manuscript.pdf) · [Summary](PAPER-I/manuscript/summary.pdf) · [Source](PAPER-I/manuscript/manuscript.tex) · [BibTeX](PAPER-I/CITATION.bib) |
| [II](PAPER-II/README.md) | Recovering Feasible Decisions at Exact Stochastic Capacities | [PDF](PAPER-II/manuscript/manuscript.pdf) · [Summary](PAPER-II/manuscript/summary.pdf) · [Source](PAPER-II/manuscript/manuscript.tex) · [BibTeX](PAPER-II/CITATION.bib) |
| [III](PAPER-III/README.md) | How Many Routes Must Be Approved Before the Deadline Law Is Known? | [PDF](PAPER-III/manuscript/manuscript.pdf) · [Summary](PAPER-III/manuscript/summary.pdf) · [Source](PAPER-III/manuscript/manuscript.tex) · [BibTeX](PAPER-III/CITATION.bib) |
| [IV](PAPER-IV/README.md) | Partial Protection and the Limits of Ordered Stochastic Knapsack | [PDF](PAPER-IV/manuscript/manuscript.pdf) · [Summary](PAPER-IV/manuscript/summary.pdf) · [Source](PAPER-IV/manuscript/manuscript.tex) · [BibTeX](PAPER-IV/CITATION.bib) |
| [V](PAPER-V/README.md) | The Value of Feedback in Stochastic Knapsack with Many Resources | [PDF](PAPER-V/manuscript/manuscript.pdf) · [Summary](PAPER-V/manuscript/summary.pdf) · [Source](PAPER-V/manuscript/manuscript.tex) · [BibTeX](PAPER-V/CITATION.bib) |
| [VI](PAPER-VI/README.md) | One Order for All Residual Capacities in Stochastic Knapsack | [PDF](PAPER-VI/manuscript/manuscript.pdf) · [Summary](PAPER-VI/manuscript/summary.pdf) · [Source](PAPER-VI/manuscript/manuscript.tex) · [BibTeX](PAPER-VI/CITATION.bib) |
| [VII](PAPER-VII/README.md) | Preapproved Orders and Paid Observations in Stochastic Knapsack | [PDF](PAPER-VII/manuscript/manuscript.pdf) · [Summary](PAPER-VII/manuscript/summary.pdf) · [Source](PAPER-VII/manuscript/manuscript.tex) · [BibTeX](PAPER-VII/CITATION.bib) |

## Supplementary Material

| Supplement | Parent | Title | Resources |
| --- | --- | --- | --- |
| [I-A](SUPPLEMENT-I-A/README.md) | [Paper I](PAPER-I/README.md) | Parallel Monitoring in Risky Stochastic Knapsack | [PDF](SUPPLEMENT-I-A/supplement/supplement.pdf) · [Source](SUPPLEMENT-I-A/supplement/supplement.tex) |
| [V-A](SUPPLEMENT-V-A/README.md) | [Paper V 1.0.0](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/manuscript/manuscript.pdf) | Rank Bounds and Fixed Orders Under Permanent Payment | [PDF](SUPPLEMENT-V-A/supplement/supplement.pdf) · [Source](SUPPLEMENT-V-A/supplement/supplement.tex) |

I-A 2.0.0 is optional. Paper I includes the induction. V-A 1.0.0 accompanies the original Paper V and preserves the earlier proofs, constructive guarantee and fixed-axis theorem used by VII. Paper V 2.0.0 is self-contained.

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
