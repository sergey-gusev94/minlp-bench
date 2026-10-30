Independent review A, round 1, 2026-10-26.

**Verdict: pass with minor corrections.** I independently re-derived FD0,
FD1, FD2 and FD4 and checked FD3's accounting. I found no invalid deletion,
cutoff crossing, tie case or completeness argument under the stated oracle
contracts. The protection implication is valid within its stated scope.
The structural oracle costs and their bit bounds remain conditional on the
antecedent results; this review does not promote those antecedents. Three
minor corrections below concern a summary's numerical call bound, the
description of tie independence, and a source locator. There is no blocking
mathematical objection to the main theorems.

**Scope and independence.** The reviewed target is only the frozen directory
`reviews/inputs/face-first-discovery-r1` under
`research-20261026-bound-tightening`. References to `main.md` below mean that
snapshot, not the producer's working draft. I read root `AGENTS.md` and this
research directory's `AGENTS.md`. I used only repository-local material,
did not use network services or subagents, did not inspect the paired new
review, and made no producer edits. This is one independent mathematical
review; it does not satisfy the required second review by itself.

The manifest verification passed for all three entries:

- `main.md`: `0a398209034a145846992dc4699038d02acdd9a095ff908aaa677da9bc48ccf5`.
- `check_exact.py`: `6bb7ed26dbdeb8ad3005c7139b3a5579066e5b4652fa6c9b965c1d3a43a6f550`.
- `VERIFICATION.md`: `63562f3d9cbcc2060e17457eba6a7863e1f975572b9d1e884f278dcc077bce76`.

The manifest itself has SHA-256
`efd90cfce0e9d805c4414bfd398d838a4495dc6d1a9fe3261c4a2d2e4af165a7`.

**Result-by-result mathematical coverage.**

1. **Model, deduplication and nestedness — PASS, conditional on the explicit
   oracle contract; no defect.** Equal original projections have the same
   repair fiber, so keeping separate old lifts at coincident projections
   cannot improve this problem. This relies on allowing fresh auxiliary
   values rather than requiring reuse of an old complete lift. Nestedness
   must concern the same lifted variables and fixed side rows. The argument
   needs neither convexity nor original nonlinear feasibility: it is valid
   for any such nested family with the stated exact oracle. A fixed affine
   row that excludes a projection is part of that oracle's obligation.
   Nestedness transports a lift to a larger box, never automatically to a
   smaller one. These qualifications are present in the snapshot.

2. **FD0, greatest self-consistent subpool — PASS; no defect.** For any
   point in a union of self-consistent subpools, take its lift from one
   constituent hull. That hull is contained in the union hull, so nestedness
   preserves the lift. The union is self-consistent. There are finitely
   many subpools, so their union is a member of the same finite family and
   contains every self-consistent subpool. If all nonempty candidates fail,
   the greatest subpool is empty. This is a greatest element under inclusion,
   not merely a maximal element or a maximum-cardinality selection. It is
   the existing greatest-subpool fact, correctly identified as background.

3. **FD1 deletion safety and termination — PASS; no defect.** Suppose
   `S* subset T`. If a tested point `x` in `S*` failed on `hull(T)`, its
   self-consistent lift on `hull(S*)` would contradict that failure after
   upward transport. Hence every certified deletion preserves the
   invariant. It is immaterial whether the deleted point has a tied
   coordinate and whether its deletion changes the hull. Each unsuccessful
   nonempty stage removes one distinct point. A successful last stage has
   at most `k-1` preceding deletions, so the total number of nonempty
   stages is at most `k`, not `k+1`. Each makes at most `2n` calls. Thus
   `2nk` is a valid numerical bound for FD1.

4. **FD1 exact greatest box, empty outcome and order independence — PASS;
   no defect.** On return, the checked face set `W` has the same hull as
   `T`. Therefore `W` itself is self-consistent and belongs to `S*`.
   Combining `W subset S* subset T` gives equality of all three box hulls.
   This also rules out a nonempty return when `S*` is empty. Conversely,
   deleting the whole reservoir forces `S*` empty by the invariant. These
   conclusions do not require testing every interior point. Arbitrary face
   ties, repeated point choices and test orders change possible witnesses
   or deletions, but cannot change the output box. Singleton and
   zero-width boxes still have nonempty face-attainer sets; coincident
   faces can use the same point. The greatest-box claim is precisely over
   hulls of self-consistent subpools of this fixed reservoir. It is not
   completeness over new projections, convex mixtures or all fixed boxes
   of the relaxation.

5. **Protection consequence and endpoint ceilings — PASS under its stated
   update restrictions; no defect.** Let the current box contain the
   returned `P`. At a scalar cutoff at least the certificate cutoff, all
   face lifts remain feasible on the containing box. A relaxation-sound
   bound update retains their projections, hence its new box contains
   their hull `P`. Induction proves protection for all such updates.
   The possible increase of a lower endpoint is at most its distance to
   the corresponding lower endpoint of `P`; the analogous upper-endpoint
   decrease is bounded by the distance to the upper endpoint of `P`.
   Neither the actual limit nor a useful small ceiling follows merely
   from nonemptiness. The prohibition on replacing the search domain by
   `P` is essential and correct. New cuts, rounding, branching domains
   that exclude a witness, and different row meanings are outside this
   implication unless separately checked.

6. **FD2 full greatest-subpool recovery — PASS; no defect in the theorem.**
   Every member of `S*` lies in `P` and is feasible on `P`, giving one
   inclusion in `S_out`. Conversely the final face witnesses belong to
   `S_out`, so its hull is exactly `P`. Its defining feasibility tests
   then make it self-consistent and give the reverse inclusion. Testing
   only the fixed-cutoff FD1 terminal active set is sufficient: any
   previously deleted point failed on a box containing `P`, so cannot
   become feasible on `P`. Testing all of `V` with containment checks is
   also valid and uses at most `k` further oracle calls. Full witness
   output must be stored or streamed as stated. For an FD4 query this
   recovery means testing `V` on the selected saved box; the final empty
   FD4 active set is not a substitute for that scan.

7. **FD3 sorting and box-maintenance cost — PASS as an implementable upper
   bound; no defect.** There are `n` sorted ID lists and two monotone
   pointers per list. Across all deletions each pointer skips each list
   position at most once. Reading endpoints/attainers costs `O(n)` per
   nonempty stage, and there are at most `k` stages. Distinct selected
   IDs can be collected in `O(n)` time using an ID-indexed seen array
   with stage stamps, avoiding an extra pairwise deduplication factor.
   Initialization of this array costs `O(k)`. Thus sorting uses
   `O(nk log(2+k))` comparisons and all subsequent geometry/bookkeeping
   uses `O(nk)` work. The author's checker deliberately uses set scans
   and list membership; it is not the complexity implementation.

8. **FD3 arithmetic and memory accounting — PASS, with conditional oracle
   substitutions.** The total is the number of calls times their uniform
   cost plus sorting/bookkeeping, giving
   `O(nk H + nk log(2+k))`. The FD2 scan adds `O(kH+nk)` work. The
   compatible-sign and forest feasibility specializations require all
   of their structure assumptions, including the cutoff where applicable;
   the dense-cutoff optimization specialization uses the more expensive
   conditional `O(H^2 log(2+H))` cost. Constant rows and all relevant
   nonzeros must be included in the oracle's size. Sorted IDs plus stored
   original coordinates use `O(nk)` memory. At most `2n` retained final
   auxiliary lifts use `O(nq)` further rationals; retaining all FD2 lifts
   uses `O(kq)` instead. Model and oracle workspace are additional. A
   separate slack bank is unnecessary. Comparisons are arithmetic-model
   operations here, not constant-time machine operations on arbitrary
   rational encodings.

9. **FD3 bit-time transfer — PASS as a conditional statement.** No hull
   computation introduces new coordinate values: every queried endpoint
   is selected from `V`. Each oracle input therefore has polynomial
   encoding length in the original reservoir/model input. Polynomially
   many uniform polynomial-bit-time calls with polynomial-size outputs,
   together with rational sorting, give polynomial bit time. This does
   not prove those oracle premises. In the linear specialization, the
   assertion that finite minima/lifts are rational presupposes rational
   model and objective data. Query bit-time statements apply to encoded
   rational cutoffs, or to an explicitly supplied exact comparison
   representation; the theorem's arbitrary-real-cutoff correctness is
   an order-theoretic statement, not an algorithm for reading unspecified
   real numbers. These are scope qualifications, not a counterexample to
   the stated conditional transfer.

10. **FD4 exact minimization premise and monotonicity — PASS under FD5;
    no defect.** For a retained point, the smaller-box fiber is contained
    in the larger-box fiber, so its minimum cannot decrease. A finite
    exact attained minimum makes `q(P,x)<=U` equivalent to feasibility
    at the scalar cutoff, including equality. Compact rational LP fibers
    and an affine rational objective provide the stated attainment and
    rationality. Approximate objective values or feasible upper bounds
    alone cannot certify failure or exact thresholds. `+infinity` means
    an empty fiber, not a very large finite objective; `-infinity` is
    excluded by the attained-minimum contract. FD4 correctly restricts
    its queries to finite cutoffs: treating `q=+infinity` as feasible at
    a query `U=+infinity` would be wrong.

11. **FD4 face maximum, running minima and crossing proof — PASS; no
    defect.** Fix a finite cutoff `U`. Before the first running-minimum
    crossing, each deleted point has its actual cost `m_i>U`. Inductively
    `S*(U)` remains in the current active set, since any smaller-hull
    feasible lift for such a deleted point would contradict that cost.
    At the first crossing the actual face maximum equals the new running
    minimum and is at most `U`. Every selected face point is then
    feasible on the current hull. The resulting face set is itself
    self-consistent, giving the opposite hull inclusion and exact box
    equality. The crossing is a strict new running minimum and is saved.
    If there is no crossing, every deletion is valid for this cutoff,
    proving emptiness. Crucially the proof does not claim that deletions
    after a crossing are valid for that same cutoff. Choosing the maximum
    among selected faces suffices; maximizing over all active points is
    unnecessary for this box contract.

12. **FD4 record/query semantics, ties and degeneracy — PASS for decoded
    box answers; minor clarification M2 below.** Strictly decreasing saved
    levels make the first record with `level<=U` the crossing record.
    Equality is included; between levels its already saved lifts remain
    feasible. The lookup does not depend on previous query order. A stage
    with any infinite-cost selected face has maximum `+infinity`, produces
    no new record and deletes an empty-fiber point; this includes mixed
    finite/infinite face sets as well as all-infinite ones. A finite
    maximum means every selected face has a minimizing lift available to
    save. All-infeasible reservoirs save nothing. Repeated face IDs,
    degenerate boxes and tied maximizers do not change the crossing
    argument. The decoded map `U -> hull(S*(U))` is independent of ties;
    the literal record list need not be.

13. **FD4 calls, storage, search and bit time — PASS under the same cost
    model.** Exactly one point is removed per nonempty stage, so there
    are `k` such stages and at most `2nk` minimizations, independent of
    the number of later queries. There are at most `k` saved records.
    Box/ID bookkeeping and comparisons take
    `O(nk log(2+k))` work with the FD3 lists. Records store `O(nk)` box
    coordinates, levels and face IDs, plus `O(nkq)` auxiliary coordinates;
    points are referenced rather than copied per face. Oracle output
    generation must be charged to oracle work; retaining owned immutable
    lift outputs can be done by references without an uncharged second
    copy of every lift. Binary search uses `O(log(2+k))` comparisons and
    returning a materialized result costs its output size. A full-subpool
    query adds up to `k` fresh calls. Endpoints still come from `V`, and
    running minima select existing oracle values rather than recursively
    manufacture new rationals, giving the conditional polynomial-bit
    transfer already described.

14. **Box history versus full point-survival history — PASS; no defect.**
    The affine interior example below is enough to distinguish them.
    A point with empty fiber can be inside a certified hull forever; it
    can later be deleted after the running level has become finite.
    Attaching that running level to it as a survival label would be
    false. Likewise a deletion suffix need not be a self-consistent
    subpool. The snapshot explicitly forbids these interpretations.
    FC4's full-pool labels and FD4's box records have different outputs.

15. **Affine interior counterexample — PASS; no defect.** With the fixed
    equality `x1=x2`, the projections `(0,0)` and `(1,1)` are feasible
    and attain all faces of `[0,1]^2`. The point `(1/4,3/4)` violates
    the equality on every box. Therefore FD1 may return the entire
    active reservoir while the greatest self-consistent subpool is
    exactly the two diagonal endpoints. Their hull is still the full
    square. For the all-cutoff version, a constant zero objective gives
    this same certified hull at every nonnegative cutoff and the
    interior point never survives. This is an actual affine relaxation,
    not a claim that every point of a protected box is feasible.

16. **Exact failures and discarded successes — PASS; no defect.** A
    heuristic false failure can delete a genuine member of `S*`, so it
    destroys the invariant even if later checks are exact. A cheaply
    checked feasible lift is sufficient for success; exactness is needed
    for failure and complete classification. As a concrete stale-success
    check, take a square lift `y` at `x=1/2` with fixed row `y<=0`.
    On `[0,1]`, `y=0` satisfies the square McCormick rows. On
    `[1/4,3/4]`, the endpoint tangents require `y>=3/16`, so no lift
    satisfies that fixed row. Hence restarting and checking final face
    lifts on their actual box is necessary. The snapshot does so.

**Minor corrections and exact fixes.**

- **M1 — low severity, numerical scope of the summary bound.**
  `main.md:34-37` can be read as including optional full-subpool recovery
  within `2nk` calls. The detailed FD1 and FD2 statements correctly give
  `2nk` and up to `k` further calls separately. The stronger reading is
  false for a permitted implementation: take the three feasible points
  `(0,0),(1,0),(0,1)` and seven points `(1,j/8)`, `j=1,...,7`, with
  fixed affine row `x1+x2<=1`. The hull stays the unit square. At each
  failed stage choose the three feasible points and one bad point as the
  four distinct face attainers, testing the three successes first. The
  seven failures cost 28 calls and the successful last stage costs 3.
  A permitted all-`V` FD2 scan adds 10 calls: 41 exceeds `2nk=40`.
  This does not contradict either detailed theorem. Replace the summary
  with: “FD1 recovers the greatest box with at most `2nk` repair calls;
  an optional FD2 scan recovers the full greatest subpool with at most
  `k` additional calls.” The combined stated bound is `(2n+1)k`, still
  `O(nk)`. Optimizations need not be invoked to fix this sentence.

- **M2 — low severity, specify what is independent of ties.**
  `main.md:253-255` should explicitly refer to decoded answers rather
  than literal record levels. On the four corners of the unit square,
  with no side restrictions and objective `x1+x2`, selecting the diagonal
  pair first can save levels `2,1,0`; selecting the antidiagonal pair
  first can save `1,0`. Both decode to the full square for `U>=1`, the
  singleton `(0,0)` for `0<=U<1`, and EMPTY below zero. Thus a redundant
  record's level and the number of records can depend on face choices.
  Replace those lines with: “The decoded cutoff-to-box map, including
  equality at its transition cutoffs, is independent of tie choices.
  Saved levels, record counts and witnesses may differ because redundant
  records with the same box can occur.” The proof already establishes
  exactly this decoded-map statement.

- **M3 — low severity, incorrect local source locator.**
  `main.md:30-31` attributes primal filtering to Gleixner 2017 Section
  2.3. In the local primary source
  `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
  Section 2.3 is “The LVB Graph”; Section 3.2, “Filtering Bounds”,
  contains the relevant feasible-point filtering statement. Replace
  “Section 2.3” with “Section 3.2 (‘Filtering Bounds’)” for that local
  version, or identify a different local version if one is intended.
  The substantive antecedent attribution is correct.

**Contribution and practical value.** I compared the local antecedents
directly, rather than treating the absence of matching text as priority
evidence:

- `paper-adaptive-obbt/sections/certificates.tex`, `thm:protected`,
  `prop:fixed-box`, `prop:join`, `prop:round-check`, `sec:cert-cost`:
  face witnesses, short certificates, persistence and proposed-hull
  checking already exist. These are not new FD results.
- `paper-adaptive-obbt/sections/cutoff.tex`, `prop:face-threshold`,
  `prop:box-threshold` and the cached-pool discussion already give face
  thresholds and distinguish fixed stored lifts from exact face optima.
  FD4 adds a deletion procedure across changing reservoir hulls, not a new
  general cutoff-threshold principle.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R4/R4a/R4b,
  and `theory/certificates.py:270` already give cutoff reuse, mixing,
  cached-convex-pool frontiers and endpoint-proposal hull checking. The
  implementation can fail on proposed stored lifts; it does not perform
  the arbitrary-reservoir face-only exact deletion contract reviewed here.
- `research-20260922/iterated-obbt/theory.md`, Section 1, and its local
  `literature.md` already discuss monotonicity, fixed points and classical
  domain reduction. The finite deletion invariant is a specialization,
  not a new fixed-point theorem. I also read the relevant primal-filtering
  passage in the local Gleixner primary source and the corresponding
  entries in `paper-adaptive-obbt/evidence/literature-audit.md`.
- The concurrent witness-discovery R1/R4 already formulate full-subpool
  peeling and its quadratic upper bound. The concurrent forest-cutoff
  FC3/FC4 already supply the conditional dense-cutoff oracle and full
  point-survival preprocessing. They are local candidate antecedents,
  not reviewed publications whose authority this review assumes.

The useful increment is therefore specific: exact finite-reservoir box
discovery with face-only queries, plus an optional exact full-subpool scan;
and the corresponding all-cutoff box preprocessing contract. The worst-case
oracle upper bound improves from `O(k^2)` to `O(nk)` when `k/n` grows.
When `k=O(n)`, or when full-pool peeling succeeds in its first scan, this
does not establish a gain. Face-first discovery can repeat successful
queries. Oracle repair may itself be expensive or unavailable for the
model's row structure. Reservoir quality can leave a protected hull too far
inside the current box to provide useful stopping ceilings. No bound here
establishes fewer search nodes, faster total solution, optimal preprocessing
complexity, or publication priority. Local source comparison cannot prove
absence from the wider literature. These limits are substantially already
stated in the candidate.

**Targeted checks actually run.** All new check artifacts are under
`research-20261026-bound-tightening/checks/face-first-discovery-a-r1/`.
No project-wide verification or CI inspection was performed.

1. Ran a local `python3 -B -` manifest verifier using `json`, `pathlib` and
   `hashlib.sha256`, comparing every manifest entry against the frozen
   bytes. Exit 0; all three passed. Evidence: `manifest-check.txt`. A
   second local hash calculation recorded the manifest's own hash above.
   Rechecked all three entries at completion; again exit 0, 3/3 passed.

2. Ran
   `python3 -B research-20261026-bound-tightening/reviews/inputs/face-first-discovery-r1/check_exact.py`.
   Exit 0. Evidence: `producer-check.txt`. I reproduced all reported
   author counts: 300 abstract fixed-cutoff families with 206 successful
   subpools; 90 two-square McCormick fixed-cutoff families with 184
   successful subpools; 90 abstract all-cutoff families with 268 threshold
   comparisons; and 24 McCormick all-cutoff families with 82 threshold
   comparisons. The stated boundary fixtures passed.

3. Wrote and ran the independent checker
   `python3 -B research-20261026-bound-tightening/checks/face-first-discovery-a-r1/independent_check.py`.
   It imports no producer code. Ran it once, then again after adding the
   summary-bound fixture; both runs exited 0. Final evidence:
   `independent-check.txt`. It exhaustively enumerates all 2,000 monotone
   cost tables with values `{0,1,+infinity}` on a three-point tied-face
   geometry, and all 1,296 monotone Boolean tables on the four square
   corners. For every table it explores every distinct face-attainer set
   and permitted failed/maximizer deletion using a state graph. It also
   checks 150 independently seeded families with ties, interior points
   and degeneracy, and two explicit mathematical boundary families.
   Total: 3,448 families, 64,457 reachable fixed-cutoff states, 28,084
   reachable all-cutoff states, 43,187 all-cutoff face-set choices,
   27,623 tested crossing comparisons and 13,283 empty-terminal
   comparisons; all passed. Exhaustive subpool enumeration independently
   supplies the expected greatest subpool/hull. Tests include equality,
   between-threshold cutoffs, negative levels, finite/infinite mixtures,
   complete failure and call bounds. The state graph merges histories
   with the same active set/running level; it checks all first-crossing
   transitions rather than listing every redundant saved-record history.

4. The same independent checker tested 120 sorted-list deletion sequences
   across dimensions 1 through 6, comparing pointer endpoints to direct
   active-set minima/maxima. It made 9,664 total pointer advances and
   checked the `2nk` bound per sequence. It independently confirms M1's
   `31+10=41` call example, M2's differing raw record levels, the affine
   interior exclusion, the stale square-lift example, and an actual square
   objective `-y` whose stage maximum increases after deletion. All passed.

Scoped `sed`/`rg` source reads supplied the comparisons above. Early broad
file/text searches produced truncated output, and one source-location
search included nonexistent guessed directories and returned status 2.
These searches are not evidence for novelty or verification; I replaced
them with direct reads of the explicit local sources. They did not affect
any target file or check result.

**Checking limits and final disposition.** The author checker tests two
global tie orders rather than all face selections, uses small finite
families, and has no sorted-list complexity implementation. Its actual
McCormick checks use two square lifts with an explicit nonnegativity lower
bound and a tiny exact two-dimensional vertex oracle; they do not establish
general forest-oracle complexity or arbitrary-dimensional LP behavior.
The independent table checks cover substantially more tie/deletion choices
but remain small finite instances. The pointer simulation checks endpoint
maintenance, not elapsed-time or memory scaling. General correctness and
cost bounds therefore rest on the arguments reviewed above, not the sample
counts. I did not independently establish FC1/FC2 or witness R2/R3 as part
of this target; their use remains conditional as the snapshot states.

FD0–FD4 and all supporting claims/examples in the frozen target have been
covered by this review. Apply M1–M3 as minor text corrections. No substantive
algorithm/proof revision is requested, and no blocking mathematical
objection remains from reviewer A. Retain the requirement for a second
independent review and fresh review of any substantive later revision.
