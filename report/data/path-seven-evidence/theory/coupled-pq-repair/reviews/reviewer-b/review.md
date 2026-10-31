# BT05 independent whole-packet review B, round 1

Reviewer: `/root/bt05_final_review_b`, inherited model `gpt-6.1-sol`. I did not author this development or read the other current review. I spawned no agents. All reviewer writes are confined to `reviews/reviewer-b/`; native solvers were not executed, and no source, shared report, build, branch or payload file was changed.

Verdict: **NEEDS CORRECTION / FAIL for the complete packet at this hash**, owing to one substantive SCIP source-indexing error. The abstract mathematics, retained exact certificates, two static Discopt certificates and their stated numerical-family limits pass my review. They do not authorize sealing the whole current packet as accepted until the false SCIP rejection explanation is corrected and the revised entire packet receives renewed review.

The exact target is `payload-manifest.json`, SHA-256 `c309b26d8170ba2f0c2013983f2a06e45d199a8677d08bf1663813c8cf22cf4d`, containing 184 payload files. I verified every listed content hash and independently compared all 14 frozen Git-source extracts with the named Git objects. The six selected NL files were also independently compared byte-for-byte with the source-pinned archive. The target hash remained unchanged at closeout of this review.

## Required correction B1: SCIP uses zero-based variable names

The assertion in `development.md` BT05-5, its BT05-6 disposition, `report.tex`'s separate-solver paragraph, and `packet.json` that SCIP's `t_x1` lower bound excludes the retained P patch is false.

Frozen `reader_nl.cpp`, the `OnHeader` variable-creation loop, uses `SCIPsnprintf(name, ..., "x%d", i)` for a continuous variable at zero-based index i when no column-names file is present. The official input path has only the `.nl` file. Thus `t_x1` is raw/Python coordinate 1, the second P proportion. The retained P patch is `(q[0],q[1])=(0,1)`, so its `t_x1` value is 1 and satisfies the displayed lower bound about 0.276531.

The saved transformed CIP independently makes this unambiguous:

- `t_x1` has bounds `[0.27653083673589,1]`.
- `t_x0` is in the FIXED/aggregated section with bounds `[0,0.72346916326411]` and expression `1 -1<t_x1>`.
- The retained P values 0 and 1 satisfy both bounds and that aggregation.

My reviewer-owned `check_scip_mapping.py` also replays all 33 saved original-coordinate CIP bounds on the retained P point: all pass. This does **not** prove feasibility in SCIP's complete live LP, whose cuts and auxiliary rows were not captured, nor does it make the still-nonphysical Q graph feasible. It does disprove the claimed particular bound-based rejection. The honest remaining SCIP disposition is missing complete live-LP mapping/witness/cost acquisition, with admission UNKNOWN; stronger numerical root duals alone must not supply the missing infeasibility explanation.

This is a source-mapping correction rather than a defect in the common-witness theorem. The author has acknowledged the finding and plans a new whole-packet round.

## Whole-packet coverage

I read the complete authored `development.md`, `report.tex`, `README.md`, `packet.json`, `verify_packet.py`, capture observer, command/limitation record, sparse and dense native-rebase programs; complete used RC derivation, PB exact/static checkers, PR exact checker, SR exact/retained checkers and the actual 444-line source decoder; the PB, corrected PR, RC, ER and SR expositions; prior failed PR findings/correction and the relevant acceptance bindings. I inspected the saved raw/native structures and relevant pinned reader/OBBT/builder owner source slices. All checking programs used by the final verifier were read, not only their outputs.

| Unit | Assessment |
| --- | --- |
| BT05-0 | Pass: complete disjoint rectangles, all selected nonlinear occurrences, finite nonnegative factor boxes, all affine/immutable rows, full objective/offset/cutoff, exact supplied point/floor, malformed/unsupported distinction. Original W and generated aux columns are explicitly linked in the native case. |
| BT05-1 | Pass: outlet containment follows from `c*q <= W <= d*q` and simplex; q-only narrowed-box containment uses the separate `a*y <= W <= b*y` inequalities and checked columns. Positive-throughput uniqueness is restricted correctly; zero/empty and new-versus-old-fiber boundaries are sound. |
| BT05-2 | Pass: raw affine deltas with constants in baseline activities, every row side/cutoff and direct q/y economics, exact selected-union and all-subset sign extrema, noncomposition counterexample, additive cost test and conditional fixed capacity-RLT statement. |
| BT05-3 | Pass: canonical nesting/common-witness induction under only selected q/y changes and immutable complement/W/fixed rows. Original integrality and original-valid deductions are explicitly separated. The weaker native upper-difference statement correctly omits monotonicity and still requires future witness authority. No protected box becomes replacement search bounds. |
| BT05-4 | Pass within the stated explicit-input model: row-local touched-pool accounting supports O(H+P) rational/index work; full output and certificate acquisition remain separately paid. Polynomial encoding argument is deliberately loose and is not a linear bit/conditioning claim. Residual-box dual floor sign and offset are correct. |
| BT05-5 retained | Pass: reconstructed 130 rows/source boxes, exact L, feasible original incumbent, inverse/slack rank-one gap proof, P success, Q and five ER plus five SR failures; historical tolerance vectors are not transferred as certificates. |
| BT05-5 Discopt | Pass for two captured current states: 53 columns/175 rows, complete layout/product/source/column binding and actual row/box replay, dyadic source rebasing, valid residual-corrected floors, old decimal failure, and no arbitrary future or native-activation claim. |
| BT05-5 SCIP | **Fail B1:** the bound-exclusion argument maps `t_x1` to the wrong proportion. Dynamic-LP readiness remains unacquired, but this point is not rejected by the cited bounds. |
| BT05-6 | Supplied-basis and sparse-evaluation improvements are sound for their explicitly supplied/statically checked states. No unknown-basis acquisition or net speed guarantee is claimed. The SCIP disposition must be corrected as B1; remaining implementation gates should stay false. |
| Report / manifests | Report reproduces the same scoped mechanism and limitations, but also repeats B1. Exact payload and source bindings pass. All production/native readiness flags correctly remain false. |

## Independent mathematical and numerical checks

For `Az<=b`, lambda nonnegative gives `v = c0-lambda^T b + r^T z + lambda^T(b-Az)`, where `r=c+A^T lambda`; taking the actual finite-box minimum of `r^T z` proves the exported floor. I independently recomputed this identity from all captured dyadic rows rather than calling the author rebase helper. I replayed each saved P witness against all 175 inequalities and 53 bounds, checked its P graph products and all 20 W/aux links, and independently obtained the same floor and exact gap, below `1.8e-15`. Both saved builder LPs equal their respective actual sweep-start LPs; no unrecorded carried-bound difference was hidden in this source case. The extra retained diagnostic cutoff is also satisfied. This does not certify the complete evolving SCIP LP or a future Discopt rebuilt family.

The canonical theorem's requirements are material. In native outer-row families the represented lower-plane slack could permit slightly negative W or altered ratio containment; the author does not incorrectly rely on canonical automatic membership for arbitrary such inputs. It constructs and validates these two concrete points instead. Likewise full baseline sweeps alter W and unselected bounds, outside the persistence theorem; this limitation is retained rather than converting static certificates into a stock-sweep stop.

I rechecked the gap derivation's priced-slack inverse argument: for e<=6 its positive lower product exceeds the upper product, contradicting a required original rank-one minor. The complete original incumbent replay uses every affine row/box and all graph equalities. The original-integrality qualification that failed earlier PR review is present throughout the new all-pool conclusion.

## Improvements and costs

Replacing known terminal-basis enumeration by two exact 5-by-5 solves plus complete replay is a justified substantial reduction for supplied bases; discovery of unknown bases is still paid. Sparse evaluation avoids zero rational multiplications and preserves every scientific output. The saved dense and sparse costs are author observations for different checker variants, not native solver A/B performance. Exact point recovery, copies, source decoding and repeated validation can consume much of the observed warm sweep; the deferral does not assume fewer probes imply speed. Classical ratio plus sparse filtering is correctly identified as an equal-information baseline. ER null-circuit and dense SR variants do not gain authority from failed proposals, and broad BT01/scheduler/optimal-subset machinery is reasonably deferred. I found no additional demanded large abstraction or unchecked substantial extension that would repair the missing native acquisition/cost evidence.

## Commands and actual outcomes

All commands exited 0:

```
sha256sum payload-manifest.json
python -B verify_packet.py > reviews/reviewer-b/verification.json
python -B reviews/reviewer-b/check_independent.py > reviews/reviewer-b/independent.json
python -B reviews/reviewer-b/check_scip_mapping.py > reviews/reviewer-b/scip-mapping.json
```

The targeted verifier replays RC derivation, SR retained proposals, PB/PR fixtures, five-source features and sparse native rebasing, compares all scientific output to frozen results and validates payload/source hashes. Its success does not replace the source review: it did not test the false SCIP narrative claim. My independent program verifies all 184 payload hashes, 14 immutable Git objects, the six pinned archive inputs, complete native P feasibility/graph/links and residual floors; the separate SCIP map checker exposes B1. Evidence is saved alongside this review.

No global suite, CI, native solve, build, external research, agent delegation or shared mutation was used. Preserve this failed whole review when correcting the packet. A new complete final review must bind the revised manifest; this receipt is not one of the required passing final pair.
