The value-oracle port has an unresolved base dependency closure. No executable
feature API, tests, native adapter or default was added. The assignment explicitly
requires resolving the exact base before porting and forbids substituting an
unverified class. Only the `value-oracles-*` work files were authored. Corrected
D0/S0, source bytes, historical studies, failures, snapshots and reports were
left unchanged.

[value-oracles-closure.json](value-oracles-closure.json) records exact source
hashes, historical signatures, import locations, source-index identities and
the local search. [value-oracles-closure.py](value-oracles-closure.py) reproduces
that static inspection using the standard library and `rg`; it does not import
or execute project modules.

The inspected r243 manifest has 4,231 payload entries. The Discopt layered base
has 19,636 file entries, and its target manifest has 19,714. None names a required
base dependency. The local midpoint research ZIP's 9,170 central-directory
entries also contain no required dependency filename; its members were neither
extracted nor executed. A workspace filename scan, excluding `.git`,
`node_modules`, `target`, `snapshot`, `provenance` and `reviews` directories,
found only unrelated `envelope.py`, `test_envelope.py` and `certificates.py`
candidates. Their top-level AST definitions do not provide the required APIs.
This is a scoped local closure result, not an assertion about every retained
snapshot or remote archive.

All 26 Addendum47 manifest members match their recorded SHA-256 values. That
manifest explicitly requires Addendum46 Drive identifier
`15mC45CNQU_cayi7HQp_KWHO8IWjEBGEX` and names raw bounded-study supplement
`1PcFu09a1fcXnhn67v2_Q8ySHPndGKpcl`. Neither was fetched. A Drive identifier is
not a content hash or evidence that its missing implementation has been verified.

The unresolved first boundary is precise:

- `budget_family`: `BudgetFamily`.
- `uniform_cycle_dp`: `derive`, `combine_rational_fibers`, `Invalid`, `rat`,
  `bounded`. `combine_rational_fibers` and the aliased `DPInvalid` are imported
  but unused in the available bounded prototype; that does not resolve the
  remaining imports or establish their contracts.
- `envelope`: `build`, `VerifiedDataEnvelope`.
- `certificates`: `Decline`; `faces`: `bounded`.
- `curvature_envelope`: `put`, `encode`.
- `epigraph_source`: `fixed_substitution`.
- `schur_residual`: `verify_residual`; `propose_residual`: `propose_residual`.
- `tight_fibers`: `full_source`, `evaluate`; `packing`: `signed_energy`.
  The imported `evaluate` is unused in the available bounded prototype.
- Independent verification and fixtures additionally require
  `test_budget_family.model`, `test_envelope.oracle`, `point_dag.verify`,
  `family_model.model`, and `cycle_dp_source.propose/verify`.

Every missing owner's verified path and SHA-256 is `null` in the JSON. The
transitive closure cannot be enumerated truthfully until these source files and
their owning immutable index are available. Runtime directory hints in
`runtime-paths.json` are recorded evidence, not a replacement for those files.
In particular, the independent radical oracle and source-model factory are
missing, so the saved 16/22-test receipts do not establish local replayability.

The available historical APIs are
`BoundedBudgetFamily(model, upper)`, `.solve(beta)`,
`.verify_result(beta, result)`, `verify_family(model, family)`,
`ValueFamily(model)`, `.value(beta)`, `.verify_value(beta, result)`, and
`.bracket(beta, D)`. Their exact method signatures and lines are in the JSON.
They are research-source APIs, not installed consolidated interfaces.
`ValueFamily` constructs the missing full `BudgetFamily`; it is not the bounded
family's symbolic wrapper. Combining the two is new implementation work.

Selected exact SHA-256 identities are:

- `bounded_family.py`:
  `e297a79d3c06727c980617ac85987f943210cefe141ddb5df616cb5a701f6505`.
- `value_oracle.py`:
  `72fce318ce5d48327e254788b5506d850327421ce322ba336c32f094058d7405`.
- `AFFINE_NORM_DOMINANCE_SHORTCUT.md`:
  `7abe5a4276e3d373c86abae82dcb5b43b59f74b9448f36fbc30a7bd8830f7678`.
- Both `AFFINE_NORM_PARAMETRIC_TWO_PHASE.md` copies:
  `d438fc644176bae4e15691558e470af4ba04eb2240d4b5f2083041019614314c`.
- `ROLLING_COUNT_VALUE_CERTIFICATES.md`:
  `28066883338de2ab384cd11641dace765bcc569a3501d0fecf1f32c54108f985`.

The useful next implementation remains the decreasing-norm shortcut, subject
to exact original-source admission. For binary cycle variables `b` and free
continuous coordinates `y`, write the source row as
`p(b) + sum_t d_t*(y_t+a_t(b)/(2*d_t))^2 <= beta`, with every `d_t>0`.
The Schur remainder must equal `g*V(b)` exactly, with `g>0` and `V` the violation
count of one full connected signed simple cycle. The full original source,
domains, sense, coordinate map and row constants must be bound to that identity.
All source rows must be accounted for. Extra rows or binary fixings are outside
this shortcut's unrestricted attainment theorem.

For objective `q(b)+sum_t c_t(b)*y_t`, the two further identities are
`H(b)=q(b)-sum_t c_t(b)*a_t(b)/(2*d_t)=a+bcoef*V(b)` and
`N(b)=sum_t c_t(b)^2/d_t=alpha+sigma*V(b)`. They require exact coefficient
comparison after canonical binary-cube reduction, including all monomials;
sampling is insufficient. Require `sigma<0` and nonnegative norms on all
reachable counts. For a full unfixed cycle, parity gives the minimum count
`r=0` or `r=1`, and propagation gives a witness. The sign-aware acceptance
predicate is `bcoef>=0`, or, only when `bcoef<0`,
`bcoef*bcoef<=-g*sigma`. For maximization, first apply a consistent objective
negation; the displayed predicate is for minimization.

For `beta>=g*r`, the resulting exact minimum value is
`a+bcoef*r-sqrt((beta-g*r)*(alpha+sigma*r))`. For `beta<g*r`, the source energy
is infeasible. This value formula requires unrestricted original-fiber
attainment; a relaxation bound does not establish source attainment. If a
winning norm is zero, use the feasible fiber center without division by that
norm. A negative norm is a refusal, not a numerical truncation to zero.

An explicit extra-row warning can be retained without running a solver. In the
theory's inconsistent four-cycle with `g=1`, `alpha=4`, `sigma=-1` and `H=0`,
the minimum count is 1. Add original row `V>=3` and set `beta=3`. Count 3 has a
feasible fiber center and value 0, while the discarded count-1 formula would
give `-sqrt(6)`. Thus failure to attain a small-count bound with ignored rows
does not license discarding larger counts. Active binary fixings similarly
invalidate full-cube parity admission. This is an analytic counterexample,
not an executed test.

The available Addendum47 adapter supports only constant continuous objective
gradients, strictly positive constant norm, complete binary domains, free
continuous fibers, a single original `<=` energy row, and full coordinate
coverage. It enforces `3<=n<=64`. It rejects mixed/quadratic continuous
objectives. Therefore it does not already implement the variable-gradient
affine-norm theorem or its zero-norm cases. The required extension cannot be
inferred from the constant-norm adapter's saved tests.

A bounded symbolic implementation must bind the declared rational upper
budget `B>=0` in the immutable family identity. It may drop counts above
`floor(B/g)` only while every query satisfies `beta<=B`; a later larger query
must refuse or build a separately verified family. It must bind the original
row's budget offset as well as its coefficients, so a query changes precisely
the intended budget and no other source semantics. A family hash alone is not
a detached source certificate. Source mutation and proof tampering require
explicit validation, including under optimized Python.

An exact value result can contain the selected count, rational center,
nonnegative rational radicand and support sign. At a rational query budget
such as `21/8`, the winning square root may be irrational. That result proves
an exact symbolic value and analytic existence under the source theorem; it
does not provide an explicit native primal or an optimal floating-point pair.
Even rational coordinates require exact binary64 representability and a check
against all original domains, rows and objective before publication as an
original candidate. A rational point is not automatically representable.

For radicand `s=u/v>=0` and positive integer denominator `D`, set
`k=isqrt((u*D*D)//v)`, `L=k/D`, and `U=L` when `L*L==s`, otherwise
`U=(k+1)/D`. Exact validation requires `L*L<=s<=U*U`. The minimization interval
is `[h-U,h-L]`; maximization uses `[h+L,h+U]`. The available value prototype
limits `D.bit_length()` to 1,024 and rejects booleans and noninteger `D`.
The missing `bounded` implementations prevent recovering their rational-bit
and work limits. No substitute cap or original deadline contract is claimed.
A future port must enforce a finite absolute deadline and bounded work at
every source, arithmetic, DP, query and verification stage, with explicit
refusals that remain active under `python -O`.

The two-phase theorem remains separate. For `i<j`, the interior derivative
sign of `F_j-F_i` is the sign of
`-(j-i)*(sigma*beta+g*alpha)`. When `sigma<0`, all counts activate by the common
turn `beta0=-g*alpha/sigma`; winners may increase and then decrease. The
`2m-1` piece bound is structural, not a completed construction algorithm.
Any crossing eliminant requires activation, original unsquared equality,
sign and zero-norm guards. Exact algebraic breakpoint ordering remains
unimplemented. The shortcut should precede that general machinery.

After closure is resolved, narrow independent tests should use complete
enumeration of at most 64 binary assignments and analytic continuous fibers:

- Four- and six-cycles, both signed parities and both objective senses. Compare
  source energies, Schur centers, norms, reachable counts and winning values
  with independently formed original expressions.
- The inconsistent four-cycle switchback: `g=1`, `alpha=4`, `sigma=-1`,
  `h_1=0`, `h_3=-9/4`; budgets `3,4,8` select `1,3,1`. Use exact radical signs,
  not sampled floating comparisons or the production comparator.
- Predicate boundary `bcoef=-1` accepts, `-9/8` refuses for `-g*sigma=1`;
  positive `bcoef=2` accepts despite its squared magnitude. Include zero.
- A consistent four-cycle with `N=4-V`, `H=-2*V`, `g=1`, `beta=4` has a
  winning count 4 with zero norm. Its center is a valid witness. This tests the
  general symbolic path; a minimum-count shortcut must decline this slope.
- Rational budget with irrational winning root, exact-square bracket collapse,
  minimization interval reversal, and rational coordinates that fail binary64
  representability. No symbolic-only result may fabricate a floating primal.
- Same source and different `B` produce different identities; changing `B` in
  a detached family or querying above `B` refuses. Query budget offsets must
  agree with direct original-row evaluation.
- Coherent source/proof tampering, extra rows, active binary fixings and missing
  coordinate coverage refuse. Repeat invalid-proof checks in a separate normal
  and optimized Python subprocess using regular imports, without loader or
  `sys.modules` substitution.

These are proposed checks only. No tests were authored against a fabricated
implementation; there are no executable unrun test commands for this feature.
The original Addendum47 test runners also remain unrun and lack their base
files; their path-injection scaffolding is not a proposed consolidated API.

Rolling count DP is deferred with the base closure. The supplied theory
proposes previous/current `(last_bit,count)` cost layers, with each closing
edge counted exactly once. Its claimed `O(K)` is working DP state, excluding
source storage, retained per-count witnesses, proof objects, bit sizes and
optional reconstruction. The existing witness-carrying `BudgetFamily` cannot
be relabeled as a total-`O(K)` value implementation.

The targeted command actually executed is
`python solver_improvements/consolidated/work/oct25-consolidation/value-oracles-closure.py`.
It completed successfully, confirmed zero Addendum47 hash mismatches and zero
base-dependency matches in all four indexes, and wrote the JSON. Other work
used scoped `rg`, file reads and standard-library AST/JSON/hash inspection.
No project imports, tests, builds, native jobs, solver jobs, project-wide
verification or CI inspection ran. Static inspection is not a passing feature
test or a qualified original-source theorem implementation.
