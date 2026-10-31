# IM06 independent final whole-packet review B

Decision: accept the sealed packet as a bounded mathematical/source-audit deliverable and a documented deferral of both native implementations. No blocking finding requires a payload change. This acceptance does not qualify either native solver route, publish the report, accept DATA or establish a speed result. Both ready flags remain false.

Reviewer identity: canonical task `/root/im06_review_b`, independently assigned by `/root`; OpenAI Codex `gpt-6.1-sol`, inherited ultra reasoning effort and parent settings, with no provider/model/settings override. No subagent was spawned. I did not contact reviewer A or inspect reviewer A’s receipts. No separate opaque agent UUID is exposed by the native tool used here; the canonical task identity is the available full identity.

The reviewed manifest is `seals/payload-r2.json`, SHA256 `c2a644527d643e5e18aa106d138ace1b91d7c49bc15262422a2c642fb5a26ee9`. All 111 listed files matched their recorded byte counts and SHA256 values before and after this review. Review writes are confined to `reviews/b/`, which is outside the sealed payload. The acceptance binds these exact r2 bytes. Prior r1 files/seals and failures are supporting history, not an alternative final acceptance.

## Mathematical review

I read the complete final `development.md`, `report-theory.tex` and `check_packet.py`, both complete official NL snapshots, the supplied short theory/admission notes and recognized-source entry point, steady producer/handoff and the relevant growth chapter/source sections. I checked the stated final theorem independently rather than treating antecedent code or a fixture as proof.

The forward recursion is exact for prefix projections because a continuous increasing scalar transition maps an interval onto its endpoint interval, and subtraction of an independent interval is exact. Intersection with the next independent state box preserves this description. The backward test is exactly the condition that an allowed edge meets the next full-trajectory projection. An admitted predecessor has a prefix, and an admitted successor has a suffix. Since the constraint graph is a path with no other coupling, concatenation is valid. This proves exact state projections in real arithmetic under the complete compact-box hypotheses.

The control formula is also exact: the difference map on the product of adjacent state projections has interval image; every pair satisfying the edge-control box extends independently to a prefix and suffix. These marginal intervals do not jointly describe the feasible set. The report correctly separates marginal projections, actual backward reconstruction, interval overlap and an original feasible witness. It does not claim that an arbitrary selection of marginal midpoints works.

The treatment of Chakra’s infinite original uppers is sufficient. Its fixed finite initial root bounds every later state from above using c>=1 and monotonicity. The balances then bound each control. Intersecting with these redundant finite bounds permits the compact theorem. No attainment or closedness assertion at infinity is assumed without that reduction.

The polynomial inverse construction is correct for the chosen exponent only: k=z^4 gives k^(3/4)=z^3; transition inversion solves delta*z^4+a*z^3=s; production inversion solves z^3=y/a. The positive-coefficient polynomials are strictly increasing on the positive half-axis, with the unique nonnegative root at target zero handled by the same bracket argument. Exact sign checks prove enclosures. The stated O(T) real-oracle schedule does not overclaim uniform bit complexity or a runtime speedup.

The reduced-convexity observation is valid for the selected no-upper-control-cap model: c(k) is concave, c(k)>=1 is convex, and -w*c(k)^r is convex by the stated composition rule with 0<r<1. The packet correctly defers exact native elimination and independent objective certification as a separate contract. It does not silently turn the projection deliverable into that larger method.

I independently checked the adverse examples: sqrt(10)>3 gives the intermediate-cap midpoint violation; the fork equality model has s in [11/10,2] and cost -(7+2s), hence optimum -11, while its hypograph relaxation attains -18 at s=9,c=(1,1,8). Completing the square in sqrt(x) verifies the positive finite-price minimizer a^2/(4lambda^2) and failure of zero-face saturation. These examples support the stated exclusions without invalidating the path theorem.

## Source and numerical review

The whole Chakra grammar and row/column mapping are consistent with the raw file: 21 production equalities, 20 balances, 21 capital columns, 20 controls, 21 production columns, exact endpoint-production fixings, positive lower domains, 20 objective terms and zero affine gradients. There is no missing terminal control or balance. The Ramsey mapping retains all 11 production/resource equations, 10 accumulation rows, finite investment bounds, terminal growth inequality and 11 log terms. Refusing Ramsey under this one selected contract is justified. It is not a global rejection of all investment theory.

The numerical conversion binds binary64 values of the stored tokens. In particular .95 and .1 are not replaced by decimal rationals, while .75 is exactly 3/4. The endpoint-production equations determine implicit real capitals rather than the rounded starts. I independently compared every copied native/harness Git source against the immutable Git object named by its manifest origin, including blob identity, and compared the copied official NL, notes and baseline artifact bytes against their named source paths. These comparisons passed. They do not retroactively authenticate the NL input of the historical solver executions.

I reran the checker once into the disjoint `reviews/b/rerun-01`. All four scientific JSON files reproduced the final author run05 byte for byte. I then used a separate 192-bit dyadic-lattice root implementation in `reviews/b/independent_checks.py`; it does not import the producer checker or solver modules. It checked all 227 saved root receipts by exact rational polynomial signs, independently recomputed narrower state/control/production enclosures with 223 root calls, and confirmed containment in every reported outer marginal. It reconstructed the implicit witness from the original decoded capital-start tokens and independently computed shared exact endpoint roots. Every capital, production and control lower bound passed strictly. The reported witness-control intervals contain the independently reconstructed values. This is finite source-specific corroboration, not a proof of general completeness.

The audit reader intentionally handles only these source records/opcodes and exact source shape. It is not a production admission framework, arbitrary-NL safety theorem or native mutation interface. The generic type/budget/unsupported-syntax qualification work remains deferred as the packet states. The checker makes no objective-bound claim from its feasible point. Its outward hulls remain wide and no solve completion follows.

The final standalone TeX log records a six-page successful build without overfull boxes or undefined references/warnings. I reviewed the final TeX exposition and its saved readback. This is a leaf build only; the actual integrated report has not been reviewed or published by this receipt. Earlier layout and checker failures remain present in the sealed history.

## Native owners, baseline and cost assessment

The frozen Discopt owner observations are supported: f64 parsing, explicit suffix/complementarity side channels, builder-only row ownership and nonlinear-path materialization, reverse-AD bound writeback, and fractional-exponent refusal in `_propagate_power`. Existing FunctionCall monotone equality and defined-variable forward rules remain relevant competitors. A skipped inverse in that one path does not establish a global native capability gap or actual activation. The report preserves that limitation and does not bypass original result/feasibility ownership.

The frozen SCIP reader installs nonlinear expressions, affine parts, sides and original bounds, and introduces an objective epigraph. The nonlinear constraint handler owns interval activities/reverse propagation and bound delivery. `reversepropPow` uses `SCIPintervalPowerScalarInverse` for nontrivial bounded power ranges. OBBT/generalized bound owners provide additional competitors. No SCIP route is automatically qualified merely because the mathematics matches Discopt’s proposed inference.

Both historical self-run CSV rows and run metadata match the text. The saved historical harness/worker sources support the recorded command routes, threading, process placement and hard timeout. They do not supply per-instance NL digests. The report correctly treats the named historical instances as leads rather than proof of difficulty for the exact sealed NL coefficients. The native-source differences and the historical Discopt limit make a later Chakra bound readback plausible, while SCIP’s existing inversion and easy root solves oppose a port without more evidence.

No live native solve, source edit, build, experiment, watch, PR, default change or shared report write was performed for this review. The local checker runtime is not a speed comparison. Native post-presolve bounds, exact-input baseline difficulty, incremental pruning, inference/admission cost and completed-solve benefit remain unknown. Preserving these unknowns is necessary to this acceptance.

## Improvement and disposition assessment

The packet selected an appropriate small output and incorporates meaningful cheap refinements: transfer every production lower bound, preserve the repeated capital dependence through fused inversion, exploit the exact 3/4 exponent with bounded-degree polynomial brackets, derive redundant finite uppers, and schedule the path in two passes. It also investigates the stronger reduced convex formulation and explains why native endpoint/objective/certificate ownership would make that a distinct release.

Deferring Ramsey interval-valued transitions, generic exponent engines, prices, tables, faces, cutoffs and caches is justified by scope, proof/cost obligations and retained adverse research evidence. The prior direct-price/near-face/long-proposal regressions are preserved as source-reported negatives with absent raw-record limitations. Nothing in the review licenses a broader portfolio or claims no future improvement is possible.

The concrete next gate remains a separately authorized immutable-source readback on the sealed Chakra NL, with exact process/build/dependency identity, complete admission cost and native post-presolve bounds. Hold code in both solvers until ROOT’s actual report integration/build/readback/reviews and separate release; a matching native hull or no credible completed-solve payoff should stop this lane. Mathematical acceptance of this narrow packet supplies no DATA or speed recommendation.

## Commands and evidence

Actual targeted execution commands, from the packet directory:

```
PYTHONDONTWRITEBYTECODE=1 python3 check_packet.py --out reviews/b/rerun-01
PYTHONDONTWRITEBYTECODE=1 python3 reviews/b/independent_checks.py
```

The second script records the exact immutable Git/source correspondence and independent numerical procedure; it invokes `git -C REPOSITORY show COMMIT:PATH` and `git -C REPOSITORY rev-parse COMMIT:PATH` for each origin named in `inputs-manifest.json`, never current HEAD. The script source, stdout, result JSON and rerun outputs are retained. Read-only `cat`, `sed`, `rg` and JSON inspection covered the full final authored files, complete official NL sources, relevant complete antecedents and named native owners. Manifest checks before/after used exact SHA256 plus recorded byte counts for all 111 entries; their receipts are retained. I did not rebuild the report or any solver and ran no project-wide tests.

No blocking or nonblocking payload correction is requested. The limitations above are release gates already expressed in the final bytes, not missing qualifications to be assumed later.
