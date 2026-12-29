# Verification and evidence

A route that is never uniquely best at any deadline can become the best choice after an independent onward trip. We ask for a list from which each target can be replaced once, before the threshold is known.

The deterministic bit bound for fixed dimensions is $f(\varepsilon)N^{O(1/\varepsilon)}$. Here $N$ is binary input length, $0<\varepsilon<1$ is fixed and rational, and the computable prefactor may be prohibitive. Matroid oracle calls satisfy the same bound. Coordinates of an item may be dependent. For each feasible target in a finite chance-constrained system, the list preserves the profit factors $1\pm\varepsilon$ at unchanged capacities with at most additive ε extra failure probability per test.

For each static path, one listed simple path loses at most ε/2 at all real deadlines simultaneously. The single-deadline algorithm spends the remaining ε/2 on evaluation. Equality counts as on time.

The proofs are analytical. Read [Theorems 1–4](manuscript/manuscript.pdf#page=2), then Sections 2–7 for packing and Sections 8–9 for routes. The unconditional lower bounds match the order of the exponent for **explicit simultaneous physical lists**. They leave open faster single-query optimization and implicit representations.

A menu that only tracks the highest on-time probability may use different routes at different deadlines. Even an existential menu of size $O(1/\varepsilon)$ can approximate this envelope. Section 1 shows why it can omit a route needed after an independent continuation.

The [finite examples](verification/examples.py) enumerate layered paths, compare exact distribution functions and test rounding and cycle removal. These checks illustrate particular instances. They implement neither the general parameter search nor an optimization solver.

The proofs have not been checked in a proof assistant. The finite examples illustrate the results and are independent of their proofs.
