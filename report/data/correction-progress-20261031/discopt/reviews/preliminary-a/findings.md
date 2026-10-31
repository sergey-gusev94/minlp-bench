# Preliminary affected-source architecture findings

This is read-only implementation advice, not an affected-source PASS review. I
read the released TASK and ROOT-release and the reviewed development and owner
map, then inspected affected Python and binding owners. I ran no build, native
import, solver or test and changed no source. The source binding is recorded in
`source-binding.json`. No report corpus was re-reviewed.

## Source capture is the first necessary condition

The existing `model_to_repr` binding (`expr_bindings.rs:1598`) executes with the
GIL, but its repeated `getattr` and conversions call Python descriptors. Its
`convert_expr` dispatch (`:2017`) trusts the class name rather than an exact
registered class identity. These permit subclass or descriptor behavior during
capture. Exact supported class identities, raw built-in container and attribute
storage, owner/column checks, and no Python callback during capture are needed
before the GIL is an exclusive-access argument.

Concrete raw fields for supported scalar capture are Variable `_shape`, `_size`,
`_lb`, `_ub`, `model`, `name`, `var_type`; Constant `value`; ordinary arithmetic
node fields; ordered model `_variables`, `_parameters`, `_constraints` and
`_objective`; Constraint `body`, `sense`, `rhs`; Objective `expression`, `sense`.
`Variable.shape` is an inherited property and `size`, `lb`, `ub` are properties;
reading those by `getattr` executes Python. Constraint `name` is also a property
installed after its dataclass; first access can format indexed keys through
Python (`core.py:4105`). The scalar adapter can refuse lazy indexed names or
capture inert naming metadata without invoking arbitrary key formatters.

`Constant.value` is a writable ndarray even when construction received a Python
float (`core.py:1334`). NumPy native threads can change its bytes without the
GIL. Bounds are owned frozen views (`core.py:1419`), but the code expressly
acknowledges that their ndarray base can have writeability re-enabled. A model
lock used only by `solve` does not constrain direct object/array writes. Entry
and exit matching cannot exclude a mutate-and-restore interleaving.

A feasible narrow route is immutable bytes-backed scalar Constant and bound
storage (with assignment creating new immutable storage), exact built-in class
validation, and one callback-free GIL-held Rust capture over raw fields and
immutable buffers. Copies and unpickle must preserve or re-establish this
storage contract. This is a recommendation requiring actual implementation and
review; the present source does not supply it. Arbitrary subclasses, custom
buffer owners and mutable/unsupported metadata must refuse. A Python graph walk
plus a lock that not all writes observe is insufficient.

## The public boundary is outside solve_model

`Model.solve` (`core.py:9438`) is decorated by `_solve_leaves_model_unchanged`
(`:6153`), whose `_solve_owns_model` (`:6077`) snapshots/restores bounds and
lists. It lends the original mutable model to the solver. Restoration supplies
no source lock, detached callbacks or proof lineage.

Before calling `solver.solve_model`, `Model.solve` can recenter, run an explicit
backend or native kernel and attempt the convex kernel. After it returns,
`Model.solve` can merge a fallback dual bound, repair the point and recompute
the objective. The correction context must enter before these consequential
routes, last through result publication, and also own direct `solve_model`
calls. Protecting only `solve_model` or only `readonly_model_repr` is incomplete.

`_withhold_unverified_certificate` (`core.py:10268`) intentionally leaves a dual
bound standing. It checks a numerical incumbent, not whether an earlier
exclusion or bound used the admitted source. It cannot contain source refusal.
Refusal must clear every bound/gap/root/proof/termination field, including
subsequent fallback merges, or prevent those routes from running at all.

## Exact forms and fallback must have one owner

The fresh root conversion at `solver.py:16807` is inside a broad exception
handler that proceeds without native presolve. `classify_problem` (`problem_classifier.py:70`)
can turn representation refusal into NLP/MINLP. `_model_repr_or_decline` (`:492`)
repackages conversion errors as an extraction decline; `extract_lp_data`
(`:2083`) then tries algebraic, tape, vectorized and AD collectors. A distinct
source refusal must pass these adapters unchanged. Returning `None` or an
ordinary representability exception is a fallback invitation.

The arena-tape admission (`_arena_tape.py:441`) catches all ordinary exceptions
from representation and returns `None`. Python tape `try_compile`
(`_nl_expr_compiler.py:1718`) and evaluator `try_build` convert tape capability
refusal into `None`. The evaluator selector then uses the JAX route. A source
refusal must not use any of these capability-decline channels.

`_repr_cache` omits Constant contents, `cached_by_fingerprint`
(`_evaluator_cache.py:179`) keys compiled objects by identities, and
`PointEvaluator` (`_point_eval.py:94`) keys expressions by identity and only
watches parameter bytes. Bypass these caches across operations; a call-local
immutable context is a sound cache owner. Existing parameter-watching tape
callbacks also consult live source and rebuild (`_tape_nlp_evaluator.py:245`),
which is outside the reviewed detached callback contract.

## Smallest coherent useful numerical route

For fully admitted scalar affine models, build LP data directly from shared
native forms, with exact side-minus-constant export, original row/column maps,
objective constant and current private box. The existing LP/MILP backend may
then be a separately qualified affine consumer. Do not feed a certified form
back through a floating collector. `_lp_rows_from_repr` (`problem_classifier.py:1580`)
currently performs a binary64 `rhs_val - g_at_zero`; that subtraction needs
native exact authority too. It also groups equality and inequality rows, so
retain and qualify an explicit attribution map if reusing it. `_highs_std_form`
(`solver.py:36701`) changes sentinel bounds to infinity; admitted declared
domains must not silently acquire that conversion authority.

The retained fixture has a reciprocal objective and integer columns. An
affine-only certificate path cannot certify its objective from the reviewed
grammar. A detached numerical search may still return an independently checked
incumbent, without bound, certified gap, optimal/infeasible verdict or exhaustion
proof. Existing `solver='pounce'` has local-result semantics, but explicitly
rejects integer columns (`solver.py:26695`), so merely selecting that route is
not a complete availability solution. The implementation must actually show
useful retained-model operation and preserve the 4000 witness; a blanket
unsupported result or a relabeled run of the old exclusion mechanism does not
qualify.

## Required qualification boundaries

The narrow useful design still needs both tape arms to emit canonical rows and
direct gradients; all standalone affected inference APIs to consume exact forms
or suspend; private boxes with parent/child lineage; repeated/copy/mutation
controls; shared cumulative budgets across every root and fallback; and result
provenance through the outer Model.solve tail. These are material source
obligations. This preliminary inspection supplies no final review vote and no
production readiness claim.
