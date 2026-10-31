I approve the Discopt resource-band feature at exact commit
`828db79b1e0b181e4330ec4697c3dd2e53ff7137` for the stated optional, conservative
scope. I found no remaining correctness or bounded-work blocker. This approval is
bound to that SHA. It is not a speed claim or an approval of broader source
coverage. The worktree was clean at final verification.

I did not author the feature or its repository tests. I read the complete original
five-file change from baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, the
relevant modeling and solver entry/finalization code, and both subsequent fix
deltas. I independently re-derived the mathematical argument and created the
external review oracle `independent_adversarial.py`; I made no feature edits.

The original revision `d1b3db2d11523bbd523366b0e8ffbe82c5e36d6a` had an API gate
gap: named `subnlp_backend`, `subnlp_options` and direct `solve_model` warm-start
options could invoke the proof despite the documented conservative option
contract. I reproduced that with a hook recorder stopped immediately after the
hook and reported it promptly. Commit
`621a2a3f0f0dcb3efe4decc302b083e40c285194` fixed it by deferring for nondefault
named spatial-search controls. I also reviewed that commit's restriction to the
actual supported unary `neg` opcode, including refusal under zero multipliers
and zero powers. The final commit adds the source-edge cap before traversal-stack
growth and allows later capacity directions after a local refusal. These fixes
are coherent and do not weaken publication checks.

The mathematical review established the following:

- Binary idempotence is used only after checking every original coordinate has
  the full declared binary or integer `[0,1]` domain. No source domains are
  changed. The exact parser reads every operand, including expressions erased
  algebraically by zero. It rejects unsupported syntax and foreign variables.
- A capacity comes from a containing upper side. Exact positive denominator
  scaling and a gcd produce primitive nonnegative integer weights. Flooring its
  exact rational right side is valid because every admitted resource is integral.
  A positive lower-only resource row cannot supply this upper capacity. An
  equality's selected upper side is a relaxation; every equality is still checked
  at the final original point.
- In minimization sense, one positive-weight pair determines positive curvature
  `A`, and every pair coefficient must equal `2 A w_i w_j`, including pairs with
  zero weights. Subtracting `A w_i²` from each binary linear coefficient gives
  the exact fees. The constant remains. Thus the complete admitted objective,
  rather than an approximate rank-one fit, is represented.
- The dense recurrence `v_k = v_0 + sum_{i<k} m_i v_i` gives
  `v_k/v_0 = product_{i<k}(m_i+1)`. These are mixed-radix place values, so group
  counts uniquely represent every resource from zero to the total. At fixed
  counts, each group's sorted cheapest prefix minimizes its fee. Equal-fee
  prefixes and zero-weight choices select the smallest original numeric mask.
- For an edge `q -> q+1`, the carry fee is the incremented group's next fee
  minus all lower-group fees. Its objective increment is
  `T q + O + Delta(q)`, with `T = 2 A v_0² > 0` and `O = A v_0²`.
  The implemented inclusive lower endpoint is
  `ceil(-(O + Delta_max)/T)` and upper endpoint is
  `floor((-O - Delta_min)/T)+1`. Every removed left vertex has a strictly better
  right neighbor; every removed right vertex has a strictly better left neighbor.
  Clamping these ordered endpoints to the current interval preserves that
  argument. Zero-increment ties retain both endpoints. A second contraction on
  the retained interval therefore preserves all global minimizing resources
  without any convexity assumption about the canonical fee curve.
- For place value `P` and radix `R`, internal carry edges correspond exactly to
  integers `t` in `[ceil((lo+1)/P), floor(hi/P)]` with nonzero residue modulo `R`.
  I checked the same-block and cross-block residue extrema separately. The code's
  endpoint formulas give the exact smallest and largest nonzero residues, and
  sorted fees turn these into exact carry-fee extrema.
- A relaxed optimum becomes an original-model certificate only when its selected
  original mask satisfies every original row exactly and the complete original
  objective attains the proven value. If the selected canonical mask is excluded
  while another tied mask might satisfy the rows, refusal is conservative. No
  original infeasibility or partial lower bound is published.

The final source and resource audit found finite, shared limits on variables,
rows, unique DAG nodes, DAG edges, sum fanout, polynomial records, rational sizes,
checkpoint work and capacity. The new edge cap bounds queued shared children
before `stack.extend`, rather than relying on the unique-node cap alone. Exact
arithmetic has checked rational operands and bounded intermediate operations;
small group sums additionally have the independent 32-variable cap. Parsing is
iterative and memoized, and it never asks a shared arithmetic DAG to recursively
infer shape. At most four directions share the same reader, work and deadline;
each direction performs at most two contractions and evaluates at most three
masks. Rechecking `reader.step()` after a local `_Decline` still aborts an
exhausted shared allowance.

Before publication, captured leaf payloads, operator/child identities, variable
domains and ownership, original row membership/senses/bodies, objective identity
and sense, and excluded semantic stores are rechecked. The reported objective
and bound must be the same exact, finite binary64 number strictly below the
shared bound sentinel in magnitude. `exact_search` is an accepted provenance
value. The normal `SolveResult` and public solve finalization remain active;
existing float-resolution guards can conservatively downgrade a correct exact
proof on poorly scaled expressions. This is a coverage limit.

Final verification used the baseline campaign environment with the candidate
Python source and the matching baseline native extension:

```text
env PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_resource_band.py
46 passed, 1 warning in 0.94s

env PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/resource-band/discopt/independent_adversarial.py
PASS, seed 991733, SHA checked before and after execution
```

The warning is the existing unrecognized pytest `timeout` configuration option.
`git diff --check` also passed. A separate fresh-process check with
`DISCOPT_RESOURCE_BAND=0` confirmed the feature module was absent from
`sys.modules` both before the solve and after passing its hook.

The independent oracle compared 2,947 generated dense kernels against 759,938
complete original masks, using an independently scaled integer objective for
enumeration. It varied multiplicities, shuffled groups, nonunit base weights,
zero weights, capacities, signed rational fees and positive rational curvature.
All 2,809 accepted cases matched both the exact minimum and smallest tied
original mask; 138 conservative refusals made no claim. During 316 global/local
extrema calls, tracing compared the returned extrema with every actual canonical
fee edge in the interval. All matched. Fourteen mutations during proof were
refused, covering literal/operator changes, variable metadata/ownership, row
changes, objective sense and newly added semantic stores. A shared zero DAG with
2,001 additional unique nodes was accepted with 8,235 checkpoints; its exponential
tree expansion was not traversed. Full output is in
`independent_adversarial.json`, bound to the final SHA.

The local NL activation and deterministic OFF records are qualification evidence
only. They do not establish whole-solver speed or meaningful benchmark source
coverage, and I make neither claim here.
