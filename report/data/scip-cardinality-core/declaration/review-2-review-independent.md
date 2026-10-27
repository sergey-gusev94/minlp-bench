# Independent review of native SCIP cardinality-core

Reviewer: `/root/singleton_repair/singleton_tests`.
The reviewer did not author the native feature, its tests, or its mathematical
design. This is a complete native source and mathematical review, extending
the earlier comparison with discopt into the full SCIP integration contract.

Disposition: **accepted after correction at commit
`f16c99e1a160f4fdf04f6318dd9b70032cb8b5c6`; no unresolved blocking finding**.
The earlier acceptance of `f12aceea426ac2b22324efa4c7a6876364b3c8bc` was
withdrawn after a concrete transformed-only inactive-owner counterexample.
That historical acceptance remains withdrawn and is preserved in
`review-independent-f12aceea-withdrawn.md`. The additional ownership guard,
complete source-storage justification and targeted regression have now been
independently checked as described below. This acceptance applies only to the
corrected commit.
The baseline is `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The full baseline
diff was read, including Makefile/CMake registration, default plugin inclusion,
the exported plugin header, exact kernel, native adapter and Criterion tests.
The worktree was clean at the final identity check.

Exact reviewed principal source hashes:

| File | SHA-256 |
| --- | --- |
| `src/scip/cardinalitycore_internal.hpp` | `84499dd13967583fbe311b9342bd1a03bfa44e0fe39b4888c1107601fd7d0240` |
| `src/scip/presol_cardinalitycore.cpp` | `ebb33aff029c41132e61acddf8706ffc67748ff0b0f416b66acbe4fa420fc6a9` |
| `src/scip/presol_cardinalitycore.h` | `d28c331a8d77f031d9e8be1c9f9d8b5b22fa13df98b2459988ae30615a4c58f5` |
| `tests/src/presol/cardinalitycore.c` | `973b202edc422fead1e139dd01c0addb3f6417d8fded297654059add6b6f32c5` |
| `tests/src/presol/cardinalitycore_core.cpp` | `a4bdb8eac4d2e294d7d30100db14214d8b073c5ac4e2b3b2ee2c695fe6194983` |

## Mathematics checked independently

For the binary slice `sum(x)=k`, let
`F=C+sum(l_i*x_i)+sum(q_ij*x_i*x_j)`, with each unordered pair appearing once.
For arbitrary doubled potentials `P_i`, define `R_ij=2*q_ij-P_i-P_j`.
Each selected vertex has exactly `k-1` selected partners, which gives

`2*F=2*C+sum([2*l_i+(k-1)*P_i]*x_i)+sum(R_ij*x_i*x_j)`.

For a residual vertex cover `S`, there is no residual edge outside `S`.
Fixing its bits leaves a linear objective on the other vertices, whose count
must be exactly `k-sum(bits)`. Selecting that many smallest exact scores is
optimal for the fixed branch. The implementation counts core-core costs once,
includes all core-outside contributions, and exhausts all feasible core bit
assignments. Replaying the winner against the original quadratic checks its
objective; parity of the doubled value is also checked. The boundary slices
`k=0,n` each contain one point and are handled correctly.

The cover search is complete for each attempted target size: an uncovered
edge forces at least one endpoint into every cover. The greedy matching gives
a valid lower bound, and failed recursive branches restore their chosen bits.
Increasing target sizes through ten yields a minimum cover for that proposal.
No partial search result can be published after a refusal.

Three anchors fit all three mutual pair coefficients exactly. When at least
thirteen source vertices are available and some weak-sum representation has a
residual cover of size at most ten, at least three prefix vertices are outside
that cover. Their proposal recovers the true potentials outside the cover and
leaves that same cover valid. For 3–13 vertices the complement of any anchor
triangle has size at most ten; for two vertices zero potentials need at most
one cover vertex. This explains the proposal family, while the shared finite
budget can still cause refusal before a useful proposal is reached.

For native carrier objective direction `c in {-1,1}` and nonlinear row
`L <= p(x)+a*z <= U`, `a in {-1,1}`, the improving side is `L` when `c*a>0`
and `U` otherwise. Its exact inequality is
`c*z >= c*a*(side-p(x))`. The kernel minimizes the right side and reconstructs
`z` with the inverse sign. Both original and current carrier boxes are checked.
The unused ranged side is satisfied because `L<=U`. Original objective offsets
remain under SCIP's ownership and do not alter the carrier reduction.

## Exact arithmetic and native source authority

Stored binary64 coefficients are decoded by `frexp` into exact dyadics. The
finite binary64 significand conversion fits signed 64-bit storage. Every
alignment, addition and multiplication is checked before it can overflow.
The guards short-circuit before taking the absolute value of `INT64_MIN`.
Dyadic numerator/exponent limits may conservatively refuse valid models;
they never round coefficients into an apparent weak-sum identity.

The final scaled source coefficient absolute sum is below `2^40`, while
kernel operations remain checked inside `(-2^58,2^58)`. The minimum's integer
magnitude is below `2^40`. Applying the common power-of-two scale, whose
denominator is at most `2^30`, therefore produces an exactly representable
finite binary64 carrier value. All matrix row shapes are validated before any
symmetric cross-row access in the final revision.

The adapter checks the complete original source and directly mapped active
current variables. Full binary boxes, types and objective coefficients must
agree. Both original rows must map to the two current active, enabled rows;
their handlers, cardinality slice, nonlinear sides and complete canonical
polynomials must agree exactly. Static checked/enforced/nondeleted row guards
exclude unsupported authority. Global cliques, implication/variable-bound
tables, and original/global/local domain holes are refused. Active pricing,
Benders decomposition and reoptimization are refused. These checks prevent a
proof for a larger Boolean slice from being published on a restricted current
model without covering its semantics.

The corrected adapter also requires `SCIPgetNFixedVars(scip)==0`. The prior
original/active array count equality was insufficient: a transformed-only
bounded owner can be multiaggregated away while retaining a domain restriction
on active variables. In the stored counterexample, `y in [0,1]` and
`y=x0+x1` exclude `x0=x1=1`; the unrestricted quadratic optimum is -11 but the
restricted optimum is -6. The old adapter could submit the invalid -11 point
and tighten the carrier. This was a genuine answer-correctness defect missed
by the earlier review, not a timing artifact or a reference-data issue.

The new zero-fixed-owner guard is conservative and sufficient for this stored
owner class. I checked the solver's owning implementation:
`SCIPprobVarChangedStatus` inserts FIXED, AGGREGATED, MULTAGGR and NEGATED
problem variables into `transprob.fixedvars`, and these entries remain until
problem release. `SCIPgetNFixedVars` reads that count during presolve.
`SCIPvarIsActive` tests a nonnegative problem index, and
`SCIPprobDelVar` refuses removal of direct original counterparts. Thus the
existing direct active source mapping plus active-count equality and an empty
fixed-owner array cover both active and retained inactive problem owners.
The earlier clique, implication, variable-bound and hole guards remain needed.

The exact construction already establishes the source witness and bound.
SCIP's full current and original feasibility checks provide additional
numerical checks before submission. Only a checked incumbent and the justified
global carrier bound are submitted; individual binary coordinates are not
fixed. Solution ownership is released on failed checking or cancellation.

The default-off callback returns after reading its switch. Source and kernel
work share bounded counters within their respective phases. Cooperative
cancellation polls on source-extractor entry and every 256 charged operations,
and on kernel entry, every 1,024 charged operations and final return. The
adapter checks again before witness construction, after checking and before
bound publication. This is cooperative cancellation, not a hard wall-time
guarantee. A checked incumbent may already have been submitted before a later
stop request; no partial certificate or incomplete enumeration is submitted.

The Makefile/CMake and plugin lifecycle changes are consistent with the
existing build conventions. The final kernel uses C++11-compatible function
signatures, constructor initialization and comparator parameters.

## Corrections reviewed

The final review includes the independently identified and author-reconciled
corrections for row checked/enforced/enabled authority, hidden domain tables,
cooperative stop requests, validation of every matrix row before symmetric
access, and the Makefile's C++11 build floor. These were not all findings of
this reviewer. Their final code and regression cases were read and retested;
no unresolved defect remains within the declared source and resource scope.

A subsequent P1 correctness finding invalidated this review's original
acceptance: the transformed-only multiaggregated owner described above was
outside the original/active arrays. The fixed-owner refusal and its regression
were reviewed as a focused complete delta, with the unchanged kernel retained
at its exact previously reviewed hash. The new regression requires no feature
bound change and no submitted incumbent. The historical failed approval and
counterexample outputs remain preserved. The corrected feature must not be
identified with the previously accepted faulty commit.

## Targeted verification

Both canonical matching-library targets were rebuilt and run on the final
revision:

```sh
cmake --build /home/sgusev/work/minlp-campaign/cardinality-core/scip/build \
  --target unittest-presol-cardinalitycore unittest-presol-cardinalitycore_core -j2
env LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib:/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2/lib \
  ctest --test-dir /home/sgusev/work/minlp-campaign/cardinality-core/scip/build \
  -R '^unittest-presol-cardinalitycore(_core)?$' --output-on-failure
```

Both targets passed: five core and three integration test functions, including
the 1,260 exhaustive count-slice comparisons and seventeen native solver cases.
Logs are `review-independent-build.log` and `review-independent-ctest.log`.
The local ctest emits an existing libcurl version-information warning.

The reviewer also compiled `review-boundaries.cpp` against the final header
with `-std=c++11 -D_GLIBCXX_ASSERTIONS -fsanitize=undefined
-fno-sanitize-recover=all`. All 440 independent structured signed-core
exhaustive comparisons passed. Unsafe signed arithmetic, a malformed final
matrix row and cancellation during residual construction were refused.

A separate reviewer-authored native executable, `review-carrier.cpp`, linked
against the matching feature library, checked eight combinations of objective
sense, positive/negative carrier coefficient, and binary/integer `[0,1]`
source declarations. It placed the carrier before the binary variables,
used a negative common cardinality coefficient, dyadic coefficients, a finite
ranged carrier row and a nonzero original objective offset. Every case
activated the presolver and matched an independently enumerated original
primal and dual optimum. Its output is in `review-carrier.log`.

After the owner correction, both canonical targets were rebuilt and rerun:
**both passed**, including the added seventeenth native guard case. The
unchanged-header 440-oracle C++11/UBSan receipt remains applicable. The eight
extra native carrier/source cases were rerun against the corrected library
and passed. I separately rebuilt the original public-API owner counterexample
against that library. Both switch arms now left the primal and dual endpoints
unset, made zero feature bound changes and submitted no incumbent; see
`review-fixed-owner-independent.log`. An independent enumeration verified
unrestricted minimum -11 versus restricted minimum -6.

`git diff --check` passed. No project-wide tests or CI checks were run.
These results support mathematical correctness, implementation and activation.
They do not establish a solver-speed improvement; the official `cardqp_iqp`
arithmetic refusal and the need for the protocol's benchmark remain explicit.
