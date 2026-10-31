# Independent whole-feature review

Reviewed exact commit `bb9f4cced732d331468299eac8872596b9d754f8` in `/home/sgusev/worktrees/minlp-discopt-potts`, relative to frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: accepted for the protocol decision run. No blocking mathematical, source-authority, search-completeness or implementation issue was found. This is independent of the author and supplies no performance endorsement.

I read every changed production/test line and the complete `docs/dev/potts-elimination.md` derivation. I checked the signed Potts matrix gauge identity algebraically: subtracting the first row/column gives the documented residual `w*(I[a=b]-I[a=0]-I[b=0]+1)`, with `w=R(1,1)/2`; substituting the unary and constant shifts reconstructs every source coefficient exactly. For two labels this covers all pair matrices; for more labels the explicit residual equality is necessary. Boolean idempotence and within-group cross-product removal preserve the complete exactly-one feasible set.

I checked labeled bucket elimination and reconstruction, then the common-label-permutation quotient independently. Restricted-growth boundary strings are complete equality-pattern representatives; used labels plus one new label are exactly the conditional orbits of an eliminated label. Factor canonicalization follows scope order. Reverse reconstruction maps each stored orbit name to its actual boundary color and has a fresh color available exactly when the forward step allowed one. Signed weights do not affect this symmetry argument. Constant unary rows are removed only in the symmetric path; nonconstant rows use the full labeled path. Disconnected/isolated groups, tied minimizers and both objective senses are handled correctly.

Source recognition covers all declared columns and every row. Exactly-one rows have disjoint complete column support, constant-equal nonzero coefficients, equal group size and full original integer/binary [0,1] boxes. Unsupported nodes are visited before zero simplification; nonconstant denominators refuse. Builder-only rows and nonalgebraic/side rows refuse. Identity/name/type/shape/box, objective and row snapshots are recaptured before publication. Completed output checks the reconstructed point against all original exact polynomials and requires an exactly binary64 representable objective. The root hook follows existing selector validation and preserves explicit engines, nondefault NLP backends and callbacks. The off branch reads its switch only.

Resource checks bound parsing, polynomial degree/terms, arithmetic data, table states, transitions, source dimensions and wall time. Shared expressions are memoized and work is checked before parsing expansion. State/work/deadline refusal yields no partial certificate. Large-source arithmetic may conservatively refuse; this does not change the completeness claim of an issued proof.

Validation executed independently:

- `PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_potts_elimination.py -q`: 28 passed. Warnings were the missing pytest-timeout plugin configuration and the expected callback-owned Python spatial route.
- A separate fresh 64-case exhaustive original-formula comparison used four groups, 2–5 labels, scalar variables, negative scaled exactly-one rows, arbitrary signed integer Potts weights, independently random row/column gauges and both senses. Every exact proof and original witness matched exhaustive optimization. This tests a different construction from the committed vector-model test builder.

These local checks establish correctness/activation contracts only. Benchmark speed, new wrong results, losses and decision thresholds remain the separate full-set server decision.
