# Admission correction and restrictive automatic recognition

Status after R163: a real correctness defect was reproduced in older raw research entry points, and a new fail-closed boundary plus restrictive full-model recognizer is being tested. No production or frozen-v79 change has been made. The new paths are still OFF.

## Correctness defect, not a speed trade-off

The modeling API can store bulk linear rows in its builder without adding them to the ordinary expression-row list. Older whole-chain extractors checked only that ordinary list. On a three-stage stationary chain, adding a legitimate bulk row c0<=0 while c0 has lower bound one makes the original model infeasible, yet the old raw bounded-dual entry point returned a zero-gap certificate at c0=4. This was a false original-model certificate on that API path.

The reported benchmark models did not use that hidden-row path. Exporting the adversarial model to NL materializes the bulk row, after which the old checker declines; a dedicated regression test verifies this. This explains the evidence boundary, not an excuse to retain the unsafe raw entry as a general-model API.

model_guard1548.py now rejects opaque/bulk builders, bulk objectives, placeholder objectives, unhandled side-channel semantics, nonalgebraic rows and nonzero Constraint.rhs contracts. guarded_chain1549.py supplies protected entry points for existing chain operations. Old raw versions remain historical and must not be used on arbitrary models without the guard.

## Complete template recognition

block_recognizer1551.py first applies the necessary constant-work count gate from theory1535, then verifies the full original expression model. It recognizes disjoint half-power chains, fixed initial production, binary terminal relations, all block epigraphs, the exact cardinality/resource rows, every variable role and bound, and the actual objective weights/charges. Unsupported extra rows, hidden builder rows, forks, altered endpoints, nonpositive epigraph weights and nonzero objective constants decline.

The initial parser safely declined valid builder cases because their default continuous upper bound is a large finite sentinel while exported NL uses infinity. The correction does NOT equate arbitrary finite bounds with infinity. It uses the exact invariant: starting at 16, k<=64 implies F(k)<=64, and c>=1 implies the next capital<=63. Therefore declared capital uppers>=64, control uppers>=63 and interior production uppers>=16 are redundant for this template. Stricter bounds are not admitted.

The new resource core accepts the parsed positive weights, selector charges and cardinality limit instead of assuming the generator's coefficients. recognized_solve1555.py maps every conditional implicit-real witness to original variable indices, checks actual original bounds, resource/cardinality feasibility and objective accounting, and repeats admission before returning. A changed signature or hidden row causes refusal, not stale certificate reuse.

This is restrictive automatic template recognition, not general-purpose detection of arbitrary scalar networks. Extra redundant syntax can cause safe false negatives. Gate and fallback overhead, official negative controls and backend-specific timing remain to be measured. No universal no-slowdown or default-promotion claim follows from passing correctness tests.
