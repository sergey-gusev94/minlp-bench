# Independent whole-feature review: integer aggregate row API correction

**PASS** exact clean candidate
`93c4e3070c02f75ccd2cb9a5f4b3563e9b8629b5`, based on frozen Discopt
`8740242d1688072bd9b444cc106a5b2370ccad86`, with predecessor
`32625d85c40617f7976871ee53bfb7a08f90db8b`. No unresolved correctness,
mathematical, numerical, ownership, option-forwarding or tested-contract
finding remains in this review.

Reviewer: `/root/alias_revision_independent/aggregate_fix_independent_review`.
I authored neither the implementation nor this correction. I reviewed the
complete feature diff from baseline, the complete current helper, both owning
solve hooks and their actual consumers, all committed feature tests, and the
final local records. A separate read-only subreview independently traced the
default nested-call exemption. I did not edit solver source or report W, run
tests/solves, or perform server, publication or PR actions. Review and
qualification remain separate from root's publication decision.

## Correction and actual consumer

The confirmed predecessor defect was specific: binding a full explicitly
supplied prefix and forwarding `bound.args` could turn a named non-None
`highs_options` into a positional argument before the inner
`_scoped_highs_options` consumer. That consumer reads the keyword, validates
it and installs the context consumed by HiGHS routes. Passing the same value
only to the solve body's formal parameter did not install that context.
This occurred even when recognition yielded zero cuts.

The final helper's correction at
`python/discopt/_integer_aggregate_row.py:338–345` is narrowly correct.
It enters only when the original `kwargs` contains a non-None
`highs_options` and canonical `bound.kwargs` would omit that name. A copy of
the bound mapping has this one entry removed. Consequently its positional
prefix stops before `highs_options`; the option is passed explicitly by
keyword and all following supplied parameters remain in the copied
`kwargs`. The original bound mapping and caller's request are not modified
by this correction. The prior time-budget deduction remains in its original
location and operates as before.

The guard's false branch retains the exact predecessor invocation
`fn(*bound.args, **bound.kwargs)`. No signature default is filled, wrapper
order changed, new dependency introduced, or mathematics/recognition/work
policy modified. Originally positional HiGHS options are outside this
targeted correction: the guard requires a keyword in the incoming call.
Sparse direct requests already retain the keyword and use the original
branch. `Model.solve` carries HiGHS options in its `**kwargs`, so these also
remain unchanged. Direct deterministic keywords are consumed by the outer
determinism scope before the feature; `Model.solve` re-emits its formal
deterministic value by keyword.

The relevant actual consumer path is unchanged:
`solver.py:13481–13485` places determinism outside the feature and HiGHS
scope inside it; `12420,12429–12436` reads, validates and publishes the
HiGHS request; `12461–12482` applies its pairs; `17384/17440` consumes that
context on the pure LP/MILP routes. The correction restores this contract
without blanket rewriting of ordinary calls.

## Whole mathematical and owner review

For an admitted normalized row, the exact rational coefficient checks prove
`M=alpha*r*r^T`, `alpha>0`, and `l=l_p*r`. The polynomial is therefore
identically `alpha*(r^T*x)^2+l_p*(r^T*x)+c`. Positive LCM/GCD scaling
produces primitive integer weights and an integer aggregate `t`, followed by
an exact integer polynomial `a*t^2+b*t+c<=0`, `a>0`. The recognizer checks
the entire matrix and aligned linear vector; it does not infer rank from a
tolerance or inspect only one row of the matrix.

With `D=b*b-4*a*c`, the identity
`4*a*(a*t*t+b*t+c)=(2*a*t+b)^2-D` justifies the integer endpoint rule.
For `D>=0`, integer `2*a*t+b` has magnitude at most `sqrt(D)` exactly when
its magnitude is at most `isqrt(D)`. The implemented signed floor/ceiling
formulas therefore give the exact allowed interval of integer aggregate
values, including irrational roots and negative endpoints. An empty
interval is an implied contradiction. Attainability of every intermediate
aggregate value is unnecessary. An equality supplies only necessary
sublevel information and is retained, so its original two-root condition
is not discarded.

Capture uses exact Fractions of finite binary64 constants and validates
model-owned declared integer/binary coordinates, including scalar array
indices. Both children are parsed before zero multiplication or a zero
power can erase unsupported syntax. Coordinate, term, depth, bit and work
limits and the deadline bound the admitted calculation. Exported integer
weights/endpoints are at most `2^53` in magnitude and are exactly
representable as binary64 values. The original nonlinear constraints and
objective remain native authorities; these implications are not a separate
proof of the ordinary solver's numerical result.

The feasibility implication remains valid under arbitrary extra rows,
continuous variables, objectives and hidden restrictions, so the full-cube
guards needed by objective-fixing methods are not needed here. The feature
adds rows, not a global bound or standalone solution. Its two lazy hooks run
inside the existing model-ownership scope. The same-model active marker
prevents duplicate augmentation, and the outer owner restores source
constraints/domains on return or exception. Stronger-row diagnostics are
withheld after augmentation. Presolve=False, warm-start duals, explicit
sensitivity and invalid time limits retain their documented ordinary paths.
The off wrapper still returns after reading its environment switch.

## Tests and matching local qualification

The six new cases provide distinct observable coverage: full-prefix, sparse
direct and Model entrypoints reach the actual HiGHS route with logging
enabled; reserved HiGHS options are rejected with the feature both on and
off; the actual HiGHS scope retains a supplied option and trailing parameter
without mutating the request. The tests exercise the real validator/context
and route, rather than duplicating the corrected condition in assertions.

The retained predecessor run of these six cases has three expected failures
and three passes. The failures are precisely missing full-prefix HiGHS
output, missing enabled reserved-key validation, and an empty actual options
scope. The unchanged sparse, Model and disabled controls pass there. The
matching final suite reports **33 passed**, including all 27 prior
mathematical, owner, deadline and public-hook contracts. Its only warning is
the existing unavailable pytest-timeout configuration; no test failed or
was skipped. Author lint/format checks pass; I independently checked the
final diff for whitespace errors.

I independently compared all saved raw local RECORD lines with
`local-results.json` and `qualification-summary-v1.json`: sixteen OFF
records match status, objective, bound and nodes exactly across two baseline
and two candidate solves on each of four models. Deterministic mode, one
thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, node cap one and nonbinding time
limit 1000 are recorded. Three activation targets each add one interval and
solve to approximately 8, 17 and -18; the worker asserts source constraint
restoration. These are local correctness/activation checks, not timings.

I rehashed all **157** preserved old-evidence paths listed in
`before-identity-and-evidence.json`; none changed. The final worktree remains
clean at the exact SHA above. No independent runtime experiment was needed
to duplicate the matching suite; the additional confidence from this review
is the complete proof/consumer trace, raw-record audit and nested-default
source analysis.

## Independent experiment-impact verdict: PASS exemption

The saved feature comparison `40623523333` and supplementary control
`40644002760` do not request the nondefault option needed by the correction.
The worker at `solvers/discopt_worker.py:31` calls only
`Model.solve(time_limit=..., threads=1)`. The clean environment at
`bench.py:198–204` excludes ambient user solver settings. The feature run
adds only `DISCOPT_INTEGER_AGGREGATE_ROW=1`; the control uses empty arm
options. Both saved run records name harness
`255831890a6a446257916e8f9e2df039976a9456`. I compared its `bench.py` and
Discopt worker bytes with the inspected files; both match exactly.

The absence remains true in default nested routes, including a nested call
that supplies a full prefix. `Model.solve`'s primary call
(`modeling/core.py:10907–10926`) forwards no custom HiGHS request. The
cheap-first probe forwards the existing formal value, initially None
(`solver.py:13551,16658,10915`). Lift-race captures/copies entry arguments
and changes budgets, preserving None (`14032,11259–11275`). Relaxation,
RENS and LNS calls omit HiGHS options (`12119,28029–28035` and
`_relax/primal_heuristics.py:3332–3341`). The complete production search
found no default constructor of a non-None `highs_options` request. The
separate subreview reached the same conclusion independently.

Thus the new condition is false on those saved benchmark/default nested
paths, and their existing forwarding/computation remains in the unchanged
branch. The additional guard read is not a new timing measurement. This
supports the requested source-bound exemption from a repeat merely for this
API correction. It is not a claim that wall times are identical or that
arbitrary user option combinations are exempt.

The old feature data, recommendations and review files remain evidence for
measured source `32625d85`. Control `40644002760` remains a comparison of
baseline `8740242d` with itself. Candidate `93c4e307` has completed local
qualification and these source reviews, but no new protocol timing result.
There is no baseline, default, merge or performance recommendation in this
approval. Root retains the concrete publication decision; report metadata
must preserve this source distinction.

I also read the frozen author assessment
`experiment-impact-exemption-v1.md`, SHA256
`f2c184523995e3e9d94333818060880ccb5fec048a0217ce432a01d8a28ffef1`.
Its precise guard, nested-call argument, evidence roles, local qualification
and limits agree with this independent review.
