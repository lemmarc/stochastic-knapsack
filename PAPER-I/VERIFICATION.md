# Verification and evidence

An inspection reveals cumulative load after a committed block. The player may stop, and a load exactly at capacity still fits. We compare optimal play with and without the ability to inspect after every draw.

For $k\ge 10^{12}$ the worst-case ratio is at most $3+6\cdot10^{12}/k$. For zero inspections the certified upper bound is $5000/(511e)$. The exact gap and finite saturation question remain open.

For explicit rational inputs, Corollary 12 constructs a fixed set earning at least $5R/18$, where $R$ is the fully adaptive value. For fixed rational $0<\varepsilon\le1$, Corollary 18 constructs a policy earning at least $R/(3+\varepsilon)$ with at most $\lceil12\cdot10^{12}/\varepsilon\rceil$ inspections.

Theorem 1 separates the two limits. Its feedback argument is analytical. For the bounds on $G$, read [the lower construction](manuscript/lower.tex) and [the upper comparison](manuscript/ceiling.tex) alongside the following checks.

* [Lower bound](verification/lower.py) reconstructs the 512 ranks, terminal fits and price tests. The witness uses exponential probabilities. Degree-16 Taylor bounds with a rigorous remainder give rational comparisons. The strict gain and finite-stock error estimate yield $G>303/100$.
* [Upper bound](verification/verify.py) encloses the constants, evaluates rational product minima and verifies a cover of 12 classes by 4,839 leaves, with maximum depth 24. Every closed box must be excluded by a sufficient test. The script reconstructs the cover without a stored witness.
* [Scalar checks](verification/scalar.py) test the tangent, pair and triple inequalities and the final fixed-set estimate.

The computations depend on the written reduction from physical stocks, including the conditional inequality of Han and Nie and the vertex argument. They also depend on faithful transcription, Python integers and exact fractions. They do not verify the feedback proof, execute the policy scheme or bound its practical cost.

The proofs have not been checked in a proof assistant. The finite checks depend on the analytical reductions in Sections 3 and 4.
