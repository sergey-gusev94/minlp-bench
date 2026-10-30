# R141: a local proof's validity footprint can be smaller than the full model

Status: derived only. Current prototypes still bind to the full original-model fingerprint and rebuild conservatively.

For R140 interface-preserving identity replacement, the proof depends on private-variable constraints/bounds, local objective terms, the interface domain used in the proof, and the completeness of the private-variable incidence boundary. It does not depend on the detailed outside function F(z,w) or outside constraints containing no private variables.

Therefore certain changes preserve a previously checked local reduction:
- Changing F(z,w) without introducing private-variable dependence preserves the pointwise local comparison for a single minimization objective.
- Adding or removing outside constraints involving only z,w preserves local replacement, provided the interface variable bounds stay within the proved domain.
- Tightening the interface domain within the proved domain preserves coverage.
By contrast, widening the interface domain, changing private costs/constraints/bounds, or adding a private-variable occurrence outside the verified component requires rechecking. Private-bound changes are conservatively invalidating because they may remove a replacement target or introduce source states.

A native incremental implementation could use stable variable/constraint IDs, versioned incidence lists and modification events to invalidate only affected component proofs. Integer positions, object-address reuse or a caller's claimed signature are not adequate identities. The incidence index itself must be complete and trusted as part of the solver's model state.

This is a mathematical dependency statement and a proposed cache contract, not an implemented replacement for full-data binding. Arbitrary callbacks, hidden objectives, lazy constraints and external model mutations remain outside the current explicit-model contract. Reusing a proof after an objective sense or solution-enumeration mode change is not justified.

Potential benefit: avoid repeated full-model scans/proof rebuilding when a larger model changes only outside the local component. Potential risk: a missed invalidation can make a previously valid reduction unsound. The current conservative full-fingerprint policy remains mandatory until a complete tested invalidation mechanism exists.
