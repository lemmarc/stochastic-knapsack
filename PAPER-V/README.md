# The Value of Feedback in Stochastic Knapsack with Many Resources

Lemmarc · Version 2.0.0 · January 2, 2027

**Which job should come next?** Suppose a job fills one of two resources at random. With feedback you can choose the job that uses the free resource. A fixed list must commit in advance. With many resources, the gain from observing the outcome depends on whether the inventory offers a suitable continuation for each pattern of remaining space.

Write $C$ and $D_0>0$ for the optimal adaptive and fixed expected payments in dimension $d$. On overflow a fraction $\alpha$ of earlier earnings survives. For independent vector loads and subexponentially many jobs, the sharp asymptotic worst case of $C/(dD_0)$ is $1/L$, where $L=\alpha+(1-\alpha)e^{-1/(1-\alpha)}$ for $\alpha<1$ and $L=1$ at full retention.

[Theorem 2.3](manuscript/manuscript.pdf#page=7) shows that at each fixed $0<\alpha<1$ the unrestricted worst case strictly exceeds this benchmark even in the limit inferior. For every sufficiently small fixed $\delta>0$, the minimum inventory attaining $LC/(dD_0)\ge 1+\delta$ grows exponentially in $d$. The construction also uses exponentially many bits for some loads. Convergence and the exact unrestricted coefficient remain open.

## Main Results

If one success nearly fills a resource, every other success on that run must share the space left over. Relaxations that credit attempts at their isolated values miss this constraint, even with a budget for failures in isolation. The proof uses compatibility to select a fixed list.

On explicit rational tables with rational retention as input, [Theorem 2.4](manuscript/manuscript.pdf#page=8) gives a deterministic polynomial bit-time construction. Against physical adaptive policies its approximation factor saves an absolute positive multiple of $d$ over the sharp leading loss against either relaxation, up to an additive constant, uniformly in retention.

At permanent payment, the relaxation coefficient is $4/3$. [Theorem 2.5](manuscript/manuscript.pdf#page=8) gives a leading factor below $9/8$ against the physical optimum for sufficiently small fixed rational tolerance. A lower-degree algorithm gives $1.32d+O(1)$ by enumerating only singleton and pair outcomes exactly. Appendix D calibrates the rank bound analytically. Unknown additive constants and large searches limit practical conclusions.

## Manuscript

[Preprint](manuscript/manuscript.pdf) · [One-page summary](manuscript/summary.pdf) · [LaTeX source](manuscript/manuscript.tex) · [References](manuscript/references.bib) · [BibTeX](CITATION.bib)

## Historical Supplement

[Supplement V-A](../SUPPLEMENT-V-A/README.md) accompanies [Paper V 1.0.0](https://github.com/lemmarc/stochastic-knapsack/blob/v2.0.0/PAPER-V/manuscript/manuscript.pdf). The current article is self-contained. The supplement retains the earlier rank proof and rectangle enclosure, the explicit $4d/3+774$ guarantee and the fixed-axis theorem used in [Paper VII](../PAPER-VII/README.md).

## Verification and Reproducibility

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](SHA256SUMS.txt) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

From this component directory, run `shasum -a 256 -c SHA256SUMS.txt` before reproduction. Verify every listed file.

## Citation

Cite the manuscript as version 2.0.0 using the BibTeX entry above.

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
