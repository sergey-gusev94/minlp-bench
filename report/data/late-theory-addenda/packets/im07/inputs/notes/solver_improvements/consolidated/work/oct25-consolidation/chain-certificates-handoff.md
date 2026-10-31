# Chain certificates implementation handoff

Only the new `features/chain_certificates/` package, its tests, and these
`chain-certificates-*` handoff/coverage files are owned by this change. D0/S0,
old source, evidence, reports, runtimes and defaults are preserved. No root
adapter, count/grid assignment, cycle/value, resource-band or transport code
was edited. No test, native import, solver, build, CI or heavy job ran.

## Delivered API

```python
from chain_certificates import (
    prepare, verify, prepare_steady_chain, verify_steady_chain, Refusal,
)

proposal = prepare(original_model, deadline=absolute_perf_counter,
                   omitted_indices=())
proposal = prepare_steady_chain(original_model, deadline=absolute_perf_counter)
# The owning finalizer replays the applicable proof immediately before use:
checked = verify(original_model, proposal.certificate,
                 deadline=absolute_perf_counter)
# Or verify_steady_chain(...), for a SteadyCertificate.
```

The caller explicitly selects a producer; there is no automatic solve detector,
backend selection, native mutation, implicit fallback, new importer or source
loading scheme. Modeling classes are imported lazily from the caller's existing
runtime. Archive modules are never imported. The private reader is restricted
to the two theorems and is not a general source framework.

`Preparation` contains `authority`, original-sense `bound`, full exact rational
original `point`, `certificate`, and `reason`. Authorities are `none`,
`exact_optimum`, `lower_bound`, `upper_bound`, and, for the steady-chain resource
contradiction, `infeasible`. A refusal has no point, bound or certificate.
Bound-only preparations have no original point. An infeasibility preparation
has neither a finite bound nor a point. Replay raises `Refusal` on invalid or
expired proof data; preparation returns a refused proposal.

Certificates are frozen, detached in-memory dataclasses. Full original source
syntax, object/coordinate identity, names, types, bounds, all ordered rows,
objective constant and objective sense remain bound to them. They are not a
cross-process wire format and cannot be rebound to a separately imported model
merely because its mathematics agrees. There is no hash-only acceptance or
global issuance registry. Replay freshly derives canonical theorem data and
compares it with the supplied data before accepting mathematical claims. All
authority checks use explicit branches and remain present under `python -O`.

## Exact selected classes and proofs

### Complete half-power chain: steady branch only

The source of authority is corrected `recognized_solve1613.py`,
`block_recognizer1551.py`, `model_guard1548.py` and `closed_form1586.py`, together
with `complete-model-admission-correction.md`. No old whole-chain extractor is
used. Full SHA256 identities are in `chain-certificates-coverage.json`.

The reader covers every capital, control, production, binary selector and
epigraph; every production, balance, terminal, epigraph, cardinality and resource
row; and the corrected original-domain invariants. It rejects hidden builders,
bulk objectives, placeholders, side-channel semantics and nonzero row RHS.
It preserves original finite bounds; it does not reinterpret a large upper
bound as infinity. Actual capture limits further restrict the archival class.

For a block of T stages, production is `y_t=2 sqrt(k_t)`, balances are
`k_(t+1)+c_t=3 k_t/4+y_t`, and endpoints imply `k_0=16`, `k_T=16-7b`.
Since `2 sqrt(k)-k/4 <= 4`, telescoping gives `sum(c_t)<=4T+7b`.
Cauchy gives `sum(sqrt(c_t))<=sqrt(T(4T+7b))`. Positive epigraph weight w
and selector charge q therefore favor b=0 whenever `q+2Tw>=0` and
`(q+2Tw)^2>=w^2 T(4T+7)`. Replay checks both inequalities exactly. For K=0,
selector dominance is unnecessary. The normalized floor is the original
constant minus `2T sum(w)`. Capitals 16, controls 4, production 8, selectors 0
and epigraphs -2T attain it when `B>=4n`; every original row and bound is
evaluated again. If `0<B<n`, the original first-control lower bounds one
contradict their resource row, yielding exact original infeasibility.

The additive constant and maximize-of-negative equivalent are safe explicit
extensions of the archival minimization/zero-constant recognizer. The proof
normalizes sense once and returns the bound in the original sense.

### Equal-capacity shared products and category assignment

The reader follows `balanced_product1833.py` and corrected full-data binding
in `bound_data_core2102.py`/`full_model_guard2047.py`. The category structure
comes from `balanced_oracle1834.py`/`balance_choice1831.py`. The port restricts
the power to square root, the state polynomial to an affine or concave
quadratic, and all required endpoint roots to exact rationals.

The full class is `y_i=x_i z`, `0<=x_i<=M_i b_i`, `sum(w_i x_i)=R`,
`sum(b_i)<=K`, with equal positive effective weighted capacities `w_i M_i=H`.
Original variable upper bounds also enter effective M_i. The normalized
objective is `h(z)+sum(a_i sqrt(s_i+x_i)+c_i x_i+d_i y_i+q_i b_i)`, with
`a_i>0`, `s_i>=0` and concave quadratic h. Every original coordinate/row and
objective term must be assigned exactly once. Product domains must contain
the full relevant rectangle; restrictive product domains refuse.

Fix selectors and z. The activity objective is concave over its capped simplex,
so a minimum exists at a vertex. Its resource amounts comprise
`floor(R/H)` full items, one residual item when `R mod H>0`, and zeros.
Zero amounts may have either off or empty-on selectors; signed selector
charges make the empty category necessary. For fixed activities the state
objective is concave, so an endpoint suffices. These two reductions cover the
entire continuous/binary feasible core, not just a numerical neighborhood.

The producer exhausts category assignments at both state endpoints. Replay
does not call that enumeration: a separate forward dynamic program computes
the exact full/partial/selector-count minimum at each endpoint. Rational roots
are constructed and checked using integer square roots and exact squares;
there is no floating lower-bound authority. Original syntax is evaluated
separately to check the core attainer, all original bounds, and all original
rows. Both operands are parsed/evaluated before a zero factor or exponent can
discard them. Unsupported restricted operands cause refusal.

### Explicitly omitted affine rows

At most eight sorted distinct caller-selected affine rows may be omitted from
the shared-product relaxation, while staying in full original identity.
The complete core is recognized independently of the proof payload. Its exact
floor is a valid original lower bound in minimized units. If the core winner
violates an omitted row, the preparation retains only that floor, with no
original point or feasible upper bound. If every original row passes, exact
objective equality proves attainment and closes the original problem.
The implementation does not claim infeasibility merely because its relaxation
winner violates an original row, and does not invent a feasible attainer.

## Bounded resources

One absolute finite `perf_counter` deadline is required. A preparation and its
internal replay share the same 200,000-operation counter and deadline. A later
independent replay gets its caller's remaining absolute deadline. Every stage
refuses on exhaustion, with no partial-enumeration authority.

Fixed caps: 25 original variables, 32 original rows, eight activities/blocks,
chain lengths 2..7 subject to the 25-variable cap, eight omitted rows, 4,096
expression visits, depth 64, 256 characters per variable name, 512 polynomial
terms, degree two and 8,192-bit rational results. Original constants/bounds must
be finite binary64 scalars. Irrational endpoint roots, unbounded domains,
arbitrary powers and convex shared-state quadratics refuse. These are input
and arithmetic refusal limits, not new solver resource allowances. Python
imports and individual big-integer operations remain cooperative rather than
preemptible; the owning process watchdog remains necessary for a hard wall cap.

## Proposed consumer contract: both solvers, not implemented here

1. An explicitly selected existing fresh-model adapter owns the immutable raw
   source/column identity, original runtime/model and one absolute deadline.
   Preparation is opt-in, after complete source admission, never on all solves.
2. The current `source_admission.Capabilities` API admits affine NL rows only.
   These classes have nonlinear production/product rows. Therefore it cannot
   currently release either class from NL. Its owner must supply a reviewed
   capability for the complete nonlinear source closure, or another existing
   complete source boundary, before activation. Setting `powers=True` alone
   does not permit nonlinear constraint bodies.
3. Pass the original complete expression model into one explicit producer.
   Reject `none`; do not silently replace that result with another producer.
   Omitted-row indices are explicit configuration, not automatic discovery.
4. Before publication, revalidate the raw receipt, original column association,
   deadline and complete unchanged source; replay the appropriate certificate.
   Replay neither trusts local Newton/primal/price proposals nor uses native
   statuses as exact-bound authority. This package accepts no such proposals.
5. SCIP's existing guarded finalizer must check reader objective equivalence,
   objective offset, native column mapping, finite/outward bound materialization
   and original full-point acceptance. Bound-only results permit only the
   corresponding objective inequality. `exact_optimum` gives one attainer,
   not uniqueness; it does not by itself authorize arbitrary presolve fixing.
6. Discopt's existing guarded finalizer must check original validation, exact
   point representability, objective relation, current result/source ownership
   and remaining deadline before accepting closure or an objective floor.
   Never round rational points and retain exact-closure authority unchecked.
7. Infeasibility requires the exact replayed resource contradiction and an
   existing finalized-source publication path. Native infeasible/unbounded
   statuses, omitted-row witness rejection and proof refusal do not substitute.

There are no installed consumers, no established SCIP/Discopt activation or
parity, and no new performance/default-promotion evidence. Existing root
adapter owners retain their publication contracts and implementation ownership.

## Exact omissions

- G01: the common-cap concave vertex ingredient is used for this G03 source
  class. General concave-resource projections, ordered capacities, reciprocal
  geometry and moment kernels are not ported. `reciprocal_geometry1268` needs
  `support_cardinality1178.exact`, `near_local1208._root_bounds` and
  `upper_loss1234.upper_loss_bounds`, plus original moment/resource binding.
  `moment_slice1295` also needs `curvature_log1167.minimum`, directed mapped
  root bounds and explicit cutoff-dependent versus unconditional scope.
  These are source-class gaps, not claims about novelty of classical inequalities.
- G02: `recognized_solve1613`'s nonsteady branches remain unported:
  `near_face1581 -> face_core1575`, and `resource_saturated1609` with
  `growth_newton1409`, `probe_endpoints1510`, `priced_newton1521`,
  `choice_table1508`, `saturated_oracle1608` and `repair_resource1537`.
  They need independent directed conditional lower bounds, implicit-real
  witness reconstruction and original point association. `n<=B<4n` refuses
  here even though the corrected source can handle parts of that region.
- G03: arbitrary rational/binary64 powers need directed `power_tangent1375`
  and independent `audit_zero_shift_power1821` checks. Quartic state minima
  need explicit-check replacements for `polynomial_min1778`'s Bernstein-leaf
  validator. Fast category masters (`compressed_choice1918`,
  `flow_balance1858`, `ranked_balance1846`, `monge_choice1902`), stable endpoint
  reuse (`reuse_endpoint1979`, `reuse_endpoint_core1980`, `reuse_oracle1978`,
  `balance_slope1876`), interval-resource cores (`interval_product2009`,
  `heap_monotone_endpoint2036`, `audit_monotone_state2027`), bounded duals,
  candidate-specific K=1 product-domain clipping (`single_active2100`),
  component discovery/dominance and polishing are not claimed. They were not
  replaced by imports into old source or by a false all-G03 coverage claim.

No category method here is the separately owned new grid/count assignment.
No reciprocal/moment bound here is presented as general growth-chain coverage.

## Verification and proposed checks

Only targeted static AST parsing was executed on the six new Python files.
All parse, and package implementation files contain zero `assert` statements.
Read-only source SHA256 checks against the r243 manifest are recorded in the
coverage JSON. No test file or project/native module was imported by those
checks. No tests were run, including the authored optimized-Python subprocess.
No CI status/logs were inspected and no project-wide verification was run.

Proposed checks are the two new `tests/test_*.py` files, in the existing pinned
package/modeling environment after root authorizes execution. They cover small
independent allocation enumeration, analytic monotonicity, signed empty
categories, weighted capacities, full/partial/zero resource, both objective
senses and constants, original row/domain/expression changes, a coherent altered
core retaining original identity, a feasible higher-cost forged optimum,
zero-factor/zero-exponent restricted operands, hidden bulk rows, the known
`c0<=0` with `c0>=1` branch, expired/refused proofs, complete steady-chain
attainment/resource contradiction, and coherent corruption under `python -O`.
No proposed check is a native solve, export, build or benchmark. Native consumer
checks remain a separate unrun requirement with the adapter owner.
