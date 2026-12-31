# Verification and evidence

A dispatcher must choose a single route before observing travel times. The deadline may be known at commitment or drawn later from two announced values.

[Route checks](verification/routes.py) test two-cut agreement, a three-hit construction and exact scans. The smallest grid is exhaustive. Larger grids test only single-group changes from one assignment. [Peeling checks](verification/peel.py) compare a binary two-hit calculation with explicit enumeration, including ties and skipped decisions. These finite tests establish neither hardness nor the general approximation bounds.

The proofs have not been formally verified in a proof assistant.
