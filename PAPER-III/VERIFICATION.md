# Verification and evidence

A dispatcher approves paths first, learns a deadline law next and selects one path before travel times are drawn. [Theorem 1.2](manuscript/manuscript.pdf#page=3) uses the infimum of admissible growth exponents for the catalogue. Selection can depend on the announced law. Paper II requires one substitute before the thresholds are specified. [Theorem 1.3](manuscript/manuscript.pdf#page=4) distinguishes atom and quantile locations. The representation bound alone gives no matching efficient construction. Supplied-query hardness has its own hypotheses.

**Can one approval be hard to find?** Some networks need many approvals even though the request identifies an optimal response. In others, distinct deadlines test exactly the same event. One optimal path then serves every law. Yet for two deadlines, even at fitting width two, [Theorem 8.1](manuscript/manuscript.pdf#page=21) rules out a uniform deterministic algorithm printing an explicit $\varepsilon$-approximation menu in worst-case bit time $f(r)N^{o(r)}$ for any computable $f$ under the Strongish Planted Clique Hypothesis. Here $r=1/\varepsilon$. Unlimited time to choose from the printed list cannot help. The proof adapts the search obstruction shared with [Paper II](../PAPER-II/README.md).

Check the order of approval, request, dispatch and random draws. Compare the restricted activation width with unrestricted width, and the mass of an atom with the mass on each closed side of a quantile. Keep the conditional computational lower bounds separate from representation.

The proofs have not been formally verified in a proof assistant.
