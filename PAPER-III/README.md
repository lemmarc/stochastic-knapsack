# How Many Routes Must Be Approved Before the Deadline Law Is Known?

Lemmarc · Version 2.0.0 · January 1, 2027

Approve a menu, learn the deadline law, then choose a route before travel times are drawn. With at most $k$ possible deadlines and error $\varepsilon$ fixed, degree is the infimum of exponents $D$ for which the worst minimum menu size is $O(N^D)$ in input length $N$. The menu must come within $\varepsilon$ of optimal expected success for every such law. Unlike Paper II’s representative, the chosen route may depend on the request.

**How many delays can matter?** An arc activates when its travel time exceeds its minimum. On a public interval, fitting width at most $a$ means that every realization arriving by the upper endpoint has at most $a$ activations. All requested deadlines must lie in that interval. Fix the width bound before the input grows.

For sufficiently large $r=1/\varepsilon$ and integers $k\ge 2$, $a\ge 1$, [Theorem 1.2](manuscript/manuscript.pdf#page=2) gives degree $\Theta(\min(ak,g))$ at width at most $a$ and $\Theta(g)$ without that restriction, where $g=\min(r,k\log(2r)/\log(2k))$. The same orders hold if one route must match a target simultaneously to within the one-sided tolerance at each requested deadline. Menu size alone gives no matching efficient construction.

**Why can a median cost more?** In the separate orthant model of [Theorem 1.3](manuscript/manuscript.pdf#page=3), fix dimension $d\ge 2$. Independent rows have finite rational vector laws. Designate a support point in each marginal so their coordinate sums are common to all feasible sets. A heavy atom puts mass at least $\beta$ on the point. A quantile needs that much on each closed side. Even a support median can have arbitrarily little mass itself. For one test and fixed $0\lt\beta\le 1/2$, the degree grows logarithmically in $r$ under the atom condition and quadratically under the quantile condition.

## Main Results

Approve routes before learning the deadline law. Degree measures how the smallest menu grows with input length. In layered networks with independent rational travel-time tables, one unknown deadline needs degree zero. Without a width restriction, two need degree $\Theta(\log(1/\varepsilon))$ for small error $\varepsilon$. Matching bounds cover every deadline count and fitting width. A separate multidimensional result explains why a median can require much larger menus than a heavy atom.

## Manuscript

[Preprint](manuscript/manuscript.pdf) · [One-page summary](manuscript/summary.pdf) · [LaTeX source](manuscript/manuscript.tex) · [References](manuscript/references.bib) · [BibTeX](CITATION.bib)

## Verification and Reproducibility

[Verification](VERIFICATION.md) · [Reproduction](REPRODUCE.md) · [Checksums](SHA256SUMS.txt) · [Prior work](PRIOR-ART.md)

## Formal Verification

Not formalized.

## Citation

Cite the manuscript as version 2.0.0 using the BibTeX entry above.

## Licensing

No additional reuse license is granted for the manuscript and its editable sources. [Full licensing guide](LICENSING.md)

## Contributions and AI Use

[Contributions, review and limitations](AI-DISCLOSURE.md)

## Contact

Research inquiries · [research@lemmarc.org](mailto:research@lemmarc.org)  
Corrections and attribution · [corrections@lemmarc.org](mailto:corrections@lemmarc.org)
