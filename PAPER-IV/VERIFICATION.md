# Verification and evidence

Overflow leaves a guaranteed fraction of previously earned rewards. The order condition constrains which sets fit. The player still chooses the order of attempts.

[Direct enumeration](verification/settlement.py) compares the unit-reward record formula with dynamic programming on ordered stocks. At zero salvage, [weighted checks](verification/weighted.py) compare the score with a direct optimization on peelable stocks. [Batch tests](verification/batches.py) compare the deadline recurrence with explicit assignments. The limiting laws, stability estimates and approximation claims require the proofs.

The proofs have not been formally verified in a proof assistant.
