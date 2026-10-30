# JC07 diagonal-source diagnostic: bounded acquisition deferral

The exact row-1 lower-only lead survives. The requested post-default LP query and live original/square ownership were **not acquired** with the inspected immutable facilities. This is an acquisition deferral, not evidence of redundancy, an unviolated row, an original optimum, infeasibility, or solver speed. No native solve was started. No production implementation, PR, dispatch, shared-report edit, solver edit, branch/default/baseline/tag change or native publication occurred. `ready_for_code=false`.

The separate diagnostic release and actual published report gate were verified before interface inspection. The ROOT report is PR https://github.com/sergey-gusev94/minlp-bench/pull/1 at a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548; supplied 957-page PDF SHA256 is 7303f9a43f6efee8e130db421271c9aefe3efdb1786effccf43389091caa6e51. The read local gate SHA256 is 150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f. The release SHA256 is 60ee486c9f2a48947b98e9c7fb991466fe2316f90ca490460cd6cc344572c50e. This diagnostic verifies the local publication-verification receipt; it does not independently repeat ROOT's 350/20/476 Git-blob publication audit or rebuild the shared report. The supplied descriptor pin and 22/43/13 ON/30 OFF accounting remain unchanged. Neither JC07 nor BT04 production gate is opened.

## Evidence boundary

The complete sealed `theory/budget-star-support` packet was read and copied unchanged under `inputs/budget-star-support`: 309 files including FINAL-SEAL.json, development.md, report-component.tex, both entire final reviews and their evidence, all source/observation/checker material, failed observations and old checks. All 274 scientific-manifest hashes and the fresh review hashes match its seal. Its scientific manifest is 90a3dec85764194cf28c78693661bc72ea9d3783bcf6a07ddad3bc049447822e. The new checker independently decodes the complete selected NL and checks only predefined source row 1; it does not renew the earlier 164-model scan or general budget-star theorem checker. No frozen checker or capture was rerun in place.

The source pins are Discopt 8740242d1688072bd9b444cc106a5b2370ccad86, SCIP ab5d7f0d7f94588f9112b5a2800e53da1a855bcf, harness 255831890a6a446257916e8f9e2df039976a9456. Additional source copies come exclusively from `git show <pin>:<path>`, never mutable HEAD. The existing solver checkouts were not built, edited or switched. Native facilities were inspected as metadata only with Python -B/PYTHONDONTWRITEBYTECODE=1 and single-thread environment variables. No model was created in the unauthenticated SCIP binding.

## Exact source and containing domain

The official `ex2_1_8.nl` is byte-identical to the sealed source. Its original 24 continuous coordinates z0,...,z23 have domains [0,100], objective sense minimize, objective offset zero and

    F(z) = sum_{i=0}^{23} (a_i z_i - b_i z_i^2),
    a = (300,270,460,800,740,600,540,380,300,490,380,760,
         430,250,390,600,210,830,470,680,360,290,400,310),
    b = (7,4,6,8,12,9,14,7,13,12,8,4,
         7,9,16,8,4,10,21,13,17,9,8,4).

There are no cross terms or constant. The ten equalities are `sum_{j=0}^3 z_{4r+j}=s_r` for r=0,...,5 with s=(8,24,20,24,16,12), and `sum_{r=0}^5 z_{4r+j}=d_j` for j=0,...,3 with d=(29,41,13,21). All stored constraint coefficients are exactly one; all nonlinear constraint bodies and objective gradient additions are zero. The nine NL start entries are not constraints or an original feasible-attainer certificate. Exponents such as `2.7e2` are parsed as exact rationals; integer-valued coefficients are also exact in binary64. No model-name or decimal heuristic determines this data.

Nonnegativity and each supply/demand equality imply unconditional upper bounds `u_i=min(s_floor(i/4),d_(i mod4))`. They reproduce default FBBT's saved caps. For zero-based source row 1 retain

    P = {x in R^4: 0<=x<=(24,24,13,21), x0+x1+x2+x3=24},
    q(x)=740x0-12x0^2+600x1-9x1^2+540x2-14x2^2+380x3-7x3^2,
    x=(z4,z5,z6,z7).

Every original feasible projection belongs to P; the other nine equalities are omitted only for a containing-domain lower bound. Normalization by individual caps leaves at least two nonpositive leaf weight types after any center choice. There is no nonzero center-leaf product. A generic planar/count engine or raised one-type cap is unnecessary for this diagnostic.

## Complete tiny-row proof and row-hull alternative

P is nonempty and compact. A vertex has at most one coordinate strictly between its bounds: if two are interior, a small two-sided displacement (+epsilon,-epsilon) preserves the sum and box, so the point is not extreme. Conversely, fixing three coordinates at bounds fixes the fourth; the three independent bound equalities and sum identify a vertex. Each vertex is therefore covered by choosing one exceptional coordinate and setting the other three to endpoints, including endpoint exceptions. There are exactly 4*2^3=32 patterns, 14 feasible patterns with duplicates, and eight distinct vertices. Their objective values are:

| x | q(x) |
| --- | ---: |
| (0,0,3,21) | 6387 |
| (0,0,13,11) | 7987 |
| (0,3,0,21) | 6612 |
| (0,11,13,0) | 10165 |
| (0,24,0,0) | 9216 |
| (3,0,0,21) | 7005 |
| (11,0,13,0) | 11342 |
| (24,0,0,0) | 10848 |

q is concave, since its diagonal Hessian has strictly negative entries. Any x in P is a convex combination of vertices; concavity gives `q(x)>=sum lambda_v q(v)>=min_v q(v)`. Thus `min_P q=6387` with slice attainer (0,0,3,21). No original optimizer or infeasibility follows. This proof is complete without an original attainer.

The simpler exact epigraph row hull is

    lambda_v>=0, sum lambda_v=1,
    x=sum lambda_v v, t>=sum lambda_v q(v).

It is exactly `conv{(x,t):x in P,t>=q(x)}`. One inclusion holds because every displayed point is a convex combination of vertex epigraph points (allocate any excess t to one positive-weight vertex). For the other, express x in vertices: concavity puts (x,q(x)) above the resulting vertex interpolation, and upward closure includes its entire epigraph. Convexity then includes the convex hull of all original epigraph points. Equivalently the envelope is the minimum vertex interpolation at each x. This describes an epigraph, not the square graph-moment hull. It implies the scalar support t>=6387 and can be stronger at other x. It does not imply dominance over every native cut.

At the **historical early** saved LP query the original row coordinates already equal (0,0,3,21), while the lifted block cost is 5967. Its square auxiliaries can differ from graph squares. Exact enumeration of all 70 four-column interpolation bases (singular bases refused; 27 feasible including degeneracy) gives envelope value 6387, attained with all mass on this vertex. Hence the row hull and scalar support give the same threshold at that query. A nonempty bounded interpolation polytope has an extreme optimum with at most four positive weights, since the independent affine constraints are sum lambda and three coordinates; a smaller support can be padded to an independent four-column basis because the eight vertices affinely span the three-dimensional P. This justifies exhaustive basis checking. This is a saved-query comparison, not a new native LP query, complete LP optimum after adding a row, or post-default gap measurement. Exact rational interpretation of a supplied numerical point alone never establishes feasible LP optimality. The copied earlier certificate separately proves the early 116-row LP bracket near 14439; it is not a current root certificate.

## Original/square ownership, numerical and scope contracts

The physical graph inequality is

    740z4+600z5+540z6+380z7-12S4-9S5-14S6-7S7 >=6387,
    S_i=z_i^2.

For actual one-sided columns `S_i<=z_i^2`, every negative-square contribution is at least its graph contribution, so this same row remains valid. Both-sided graph equality also suffices. For upward slacks `S_i>=z_i^2` it is not valid in general: at the minimizer increase S7 from 441 to 442, which stays inside its [0,10000] original-box square range, and the left side becomes 6380. A tighter actual auxiliary box might reject that particular assignment, but names, finiteness and upward slack alone still do not establish the row. The checker preserves this sign counterexample. A valid graph row must not be exported on a guessed map. A completion argument would need the solver's actual publication authority and all affected constraints; none is certified here.

All eight row coefficients and RHS are small exactly representable integers. If exported identically, no coefficient-rounding reserve is needed. After arbitrary scaling or affine substitution, for rational row a'z>=v and binary64 ahat, prove on actual column bounds `E>=sum |ahat_i-a_i| max(|l_i|,|u_i|)` and round RHS downward to `vhat<=v-E`. Then `(ahat-a)'z>=-E`, proving validity. A graph bound cannot stand in for an unbounded auxiliary bound. Refuse unsupported source/ownership, nonfinite error bounds, unresolved rational comparisons, bit/work exhaustion and incomplete enumeration; none grants a partial lower bound, original feasibility or infeasibility. A floating violation needs an error reserve and the solver's efficacy test before publication.

The [0,100] boxes and the supply/demand-derived caps above hold unconditionally for all original feasible points; the support is globally valid in original graph coordinates. Later global SCIP bounds can still depend on excluding solutions worse than the incumbent. A node box supplies node scope; an incumbent-cutoff box supplies only that objective sublevel scope. Neither becomes unconditional because a root event or CIP labels it global. A future exporter must retain the objective sense/offset, original/transformed substitutions, fixed variables and cutoff value/history. No live cutoff or complete current box was acquired here, so no local/global/cutoff native row is published.

## Discopt source, native baseline and cost owner

Fresh hashing confirms all 377 installed Python files, 139 immutable Rust/Cargo/build inputs, the built wheel and installed extension against the sealed source/build chain. Extension SHA256 is 8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224. This is saved source/build-log/wheel provenance, not a reproducible-toolchain proof. Default solver routing and options were not changed. The copied producer owns the original/auxiliary column layout, monomial terms, fixed rows, real-box bounds and `sign*(internal+offset)` conversion. Its source recognizer already accepts this model in the historical early capture. That is not proof of the live post-OBBT map after seed, cutoff tightening or reformulation.

The default orchestrator calls the native spatial kernel. The public result exposes `incumbent_x`, `root_bound` and `root_status`; `incumbent_x` is not an LP primal. The existing optional `node_observer` has matrix/box/objective/basis-status metadata but no result x or complete final basis. More seriously, its matrix is freshly assembled from spec and box and does not carry the separation loop's inherited/generated cut rows, whereas its reported result can follow those cuts. The native tree callback occurs after node solving/separation/retry and before applying returned OBBT tightenings to the child box; this is not automatically a consistent final post-OBBT LP snapshot. The Python binding does not export the Rust `node.x`. Recovering a new LP optimum from its matrix would fabricate the requested current query. Adding a callback through Model.solve can change routing; monkeypatching a call to inject an observer would not fix its missing data and is outside this stop rule. No observer was installed, no route forced and no solve performed merely to obtain another root scalar.

Source gates: the exact row is reached in original/default-reader evidence; the actual live original/square map and current primal are unavailable. The owner of a future fixed row is the spatial producer only after a graph-safe completion/export proof and a globally valid scope check. The existing native spatial root solver owns post-default LP/cut/OBBT cost. Ordinary final-root strengthening may already remove the early 420 violation; it was not queried and is unknown. The existing source exposes no authenticated earlier native-default primal for a narrower publication opportunity either; the 5967 value remains an early reconstructed native-equivalent LP observation.

Paid hypothetical cost for this one predefined row is source recognition, four bounds plus eight objective coefficients, 32 endpoint patterns, eight distinct exact objective evaluations, bit checks and eight output coefficients. LP insertion, factorization, propagation and total saved work remain unmeasured. Instrumentation that materializes full sparse matrices has additional cost and is unnecessary for a future narrow consumer. No current cost pilot is qualified on Discopt.

## SCIP source, native baseline and cost owner

Fresh hashing matches the immutable AB5 release executable b5cef6077b523e2267f1e41590571dba1ae358b08e6ea572699bfaf6fbbdb006 and its saved approved snapshot receipt. It is a PIE executable with SCIP core linked into it; the inspected immutable release snapshot has no shared library. No new link, build, injection or observer was attempted.

The currently installed PySCIPOpt 6.2.1 exposes useful read-only LP/event APIs, but loads bundled `libscip-d031042e.so.10.0`, SHA256 dc58901251b10aaf5a9fb5f85c3009cd57fd59ef69e7858797832c2f02bd1a6c. Direct metadata APIs report SCIP 10.0.2 and `NoGitInfo`. There is no AB5 source/build identity chain for it. It was refused before constructing a model. File-name searches for `*pyscip*` in baseline-transition-20261028 and minlp-theory-speed-20261030 found zero files. The earlier facility inventory also listed shared libraries and venv configuration files under build-scip and baseline-transition; those filenames alone authenticate none as AB5. This finite search is not a claim that no suitable binding exists anywhere.

The authenticated default CLI can print current LP quality and best primal/transformed solutions, or write text problem representations. These do not expose a bit-preserving complete current LP primal/owner map. `display solution`/`display transsolution` concern the best primal; they cannot supply the requested LP query. The copied dialog source supports that distinction. No fresh CLI solve was run because the missing interface was already established. Text CIP/LP was not substituted for current live columns and values.

SCIP's NL reader owns the objective carrier: minimize F becomes minimize `nlobjvar` with F-nlobjvar<=0. For this source F has offset zero; the default transformed objective remains carrier-owned. Nonlinear handler `getExprAbsOrigViolation` enforces `aux<=expr` when negative locks are present and `expr<=aux` when positive locks are present. `propagateLocks` swaps signs for decreasing children; a negative square coefficient under an upper-bounded objective expression therefore suggests the safe `S<=z^2` relation in the uncomplicated tree. Extra locks can require equality. However presolve can change expression identity, aggregation and locks, so that source implication is a conditional sign proof, not authentication of the historical names `auxvar_pow_*` or any current owned columns. `SCIPvarMarkRelaxationOnly` also prevents treating such columns as arbitrary persistent original variables or constraints. A future native separator must use actual expression/auxiliary ownership and the legal relaxation-row API at a valid event, preserving scope. No runtime square locks or original-to-active column substitutions were acquired here.

The sealed prior default one-node CLI observation remains genuine but limited: initial LP bound 14439, final root dual bound 14797.8705410201, incumbent objective 15638.9998909301, four cuts and 137 total LP iterations (55 root dual LP and 82 diving/probing). It proves ordinary strengthening happened, not how row 1 behaves after it. Its transformed CIP has no current LP primal. The failed earlier menu command read no model despite exit zero and is retained. No saved event in this packet supplies the narrower authentic native-default primal/owner opportunity permitted by the user. No current SCIP cost pilot is qualified.

The nonlinear handler and root LP/separation machinery own native cut and LP costs. The same 32-pattern exact source calculation may be cheap, but recognizing a live owner, adding a row or an eight-vertex epigraph lift, processing LP rows and avoiding duplicate/default consequences can dominate it. No runtime observation or bound comparison estimates saved solve work.

## Improvement dispositions and decision

Adopt the tiny-row vertex proof/checker for this diagonal lead; it removes the generic planar engine and exact type-count machinery. Retain the stronger x-dependent eight-vertex epigraph hull as a comparison, not an implemented solver feature. At the only exact saved early x it has the same 6387 threshold, so it supplies no additional observed benefit there. An explicit lift adds eight lambda columns, linking rows and publication ownership; it is not justified just to obtain the scalar row. A facet or priced affine epigraph row would need its own exact certificate and live consumer; no generic facet/direction engine is added.

Keep the capped one-type JC07 proposal deferred. Do not raise its cap to disguise this diagonal specialization, invent a new family/count, demand a whole-model attainer to justify this support, or infer original optimum/infeasibility. No nonzero center-leaf product was authenticated. All copied scan refusals, failed native commands, rounding corrections, historical row-hull invalid cuts and adverse slowdowns remain evidence; they are neither erased nor current-baseline performance.

The possible speed mechanism remains conditional: one useful legal row could reduce root relaxation error and later spatial branching or repeated LP work. It could also be redundant after ordinary strengthening, cost more than it saves, or require unavailable publication authority. Rows, a 420 early-query violation, exact arithmetic cost and an LP gap do not establish speed. No new ON/OFF recommendation is made.

Recommended ROOT decision: preserve the lead and close this bounded diagnostic as **ACQUISITION_DEFERRED**, with code and dispatch gates closed. There is no qualified final-byte native consumer/cost pilot to release from these observations. A future acquisition-only reopening would require an already authenticated AB5 binding exposing a legal current LP event plus expression-owner maps, or an already available Discopt default-route interface carrying actual final LP x, its matching rows and original/square map. This is a description of missing evidence, not authorization to compile such a framework. When available, first compare this same row at the requested post-OBBT/final-root state; if only an earlier authentic default event is available, record its legal publication opportunity and relation to subsequent ordinary strengthening. A later ROOT decision may consider a narrow default-OFF one-row tiny-diagonal consumer, separate from code release. No hypothetical complete separator closure or original optimum is required; an actual query, safe export scope and plausible paid-cost case still are.

## Targeted verification and final binding

`check_diagnostic.py` independently parses all 24 domains, all ten rows, the complete 48-term stored objective, sense and zero offset; derives unconditional caps; enumerates row-1 vertices and the 70 early row-hull bases; checks auxiliary signs; verifies all copied antecedent bytes and successful Git captures; and confirms the facility evidence. It runs no solver. Its output is `evidence/exact-check.json`. Source and evidence contracts are also recorded in `source-cost-gates.json`, `source-map.json` and `commands.md`. Finite checks corroborate the stated proofs and saved data; they are not formal verification or native efficacy qualification.

Two fresh independent reviewers must review this entire final diagnostic, proofs, source/numerical/ownership/improvement/cost claims, checker and all evidence, bind the same content-manifest hash and retain any findings and corrections. Final readiness is recorded by FINAL-SEAL.json after both receipts; historical packet reviews are not fresh diagnostic votes. The scientific manifest excludes review output and final administrative seals to avoid circularity. No shared publication is performed here.
