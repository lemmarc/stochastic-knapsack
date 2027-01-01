# Verification guide

[Theorem 2.2](manuscript/manuscript.pdf) constructs one deterministic feasible word and gives a permutation without side constraints. Corollary 2.3 uses scaling. The lower limit is recalled from Argmina. The lottery and geometric estimates in Lemmas 3.1–3.2 are analytical. Neither program optimizes an inventory or samples its possible realizations. There is no proof-assistant certification.

## From the theorem to the programs

Failure of (4.3) with the fixed inductive suffix would imply all conditions of Lemma 7.1. The programs exclude these on the closed outer box for c, r, θ, Q by enclosing integrals, means and consequences of the scalar constraints. The lemma is a relaxation. Only necessity is used. The [Appendix A source](manuscript/exclusion.tex) gives the mathematical specification.

| Proof obligation | [C++](verification/code/boxes.cpp) | [C](verification/code/panels.c) |
|---|---|---|
| Outward products and division | 19–39 | 15–26 |
| Integral lower series (A.2), geometric loss (3.2) | 42–70 | 29–45 |
| Mass, G, J, strict start (A.1)–(A.3), small θ | 79–105 | 53–73 |
| Chords and area (6.1), (6.3), (6.4), (A.4) | 104–152 | 74–103 |
| Rank loss, secants, charges and means (5.1)–(5.3), (A.5)–(A.7) | 153–195 | 47–50, 104–142 |
| Closed subdivision, limits, input and output | 197 to end | 146 to end |

In both sources v and V bound the scaled excess V below and above. Neither is the first item's price. Code d and D bound the child surplus strictly below and weakly above. C++ M is the strict lower bound m on the virtual optimum, Wmax its current cap and maxW the bad mean cap. C uses m, cap and W respectively. The beta interval is beta through betamax or b through B. J in the programs is a lower good-rank integral. A and AU or topA bound the comparator charge. C++ average clipping at ten is redundant under the cap of two.

## Reading the transcripts

[The first output](verification/results/boxes.txt) counts rejected leaves by the integer in each return through done. Reasons 0–5 concern the initial domain and charges, 6–9 and 18 propagated intervals and chords, 13–15 good charges and the panel test, 16–17 the shifted chord, 36 crossed intervals after a pass and 37–38 the area test. Absent codes have zero rejections. The counts sum to 362,328. A full binary tree with this many leaves has 724,655 nodes.

[The second output](verification/results/panels.txt) reports 360,879 leaves and checks the depth-weight sum exactly. Maximum depth is 37 in both. The first counts 112,380,908 panel evaluations and the second 136,999,072, including repeated passes. The second implementation uses a different scale, series evaluator, reciprocal averages, updates and split rules. It was written after inspection of the first. Both share the analytical inequalities. Neither count equality nor disparity establishes correctness. See Appendix A.4 for coverage.

[Commands and acceptance criteria](REPRODUCE.md) · [Source and transcript digests](verification/results/files.sha256). Check each run against its own reference output. Also check the physical implications, each rejection with its rounding direction and the child endpoints throughout both programs.
