# Verification and evidence

An inspection reveals the cumulative load after a block of attempts. Read the summary for the guarantees by budget and the paper with its [essential proof companion](https://github.com/lemmarc/stochastic-knapsack/blob/v1.1.0/SUPPLEMENT-I-A/supplement/supplement.pdf) for the inventory argument.

The finite saturation, inventory and monitoring arguments are analytical. Read the paper together with the [technical companion](https://github.com/lemmarc/stochastic-knapsack/blob/v1.1.0/SUPPLEMENT-I-A/README.md). Its first two sections supply the induction and path estimates. The numerical work concerns separate comparisons.

* Theorem 9 uses the [512-rank example](verification/lower.py). Companion Theorem S27 strengthens the global lower bound to $G>3.030627306126$. Its [three-gate certificate](verification/refinement.py) reconstructs four price lists at 5,000 ranks and checks the finite payment bounds using integer Taylor enclosures and rational arithmetic.
* Theorem 10 uses [scalar inequalities](verification/scalar.py) and a [closed box cover](verification/verify.py) for the upper bound $5000/(511e)$. Companion Theorem S18 uses a different crossing for one inspection, checked with [integer](verification/crossing.py) and [rational](verification/crossing_rational.py) subdivisions. Both rely on the same written reduction.
* [Local checks](verification/local_checks.py) test the terminal scope, one transfer and implementation margins. [Monitoring examples](verification/monitoring.py) test a fractional trigger and overlapping reports. These are diagnostics only.

The programs do not prove the physical case splits, the external conditional product bound or the reductions to the tested inequalities. They do not establish sharp constants or implement the general approximation schemes.

The proofs have not been formally verified in a proof assistant.
