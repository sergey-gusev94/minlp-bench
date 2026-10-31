# JC02/JC03 rapid implementation preflight

Read-only audit by cuts_preflight, 2026-10-29 local. No solver executions, tests, scientific checkers, experiments, repository edits, checkout creation, or subagents. The only write is this memo. Read notes AGENTS.md, current report protocol §3–6, roadmap joint audit, current accepted source notes and mandatory path addendum, fixed-book algorithm source, actual Discopt baseline 8740242d sources and SCIP corrected baseline ab5d7f0d source objects. No external sources used.

## Recommendation

Start JC03 in both solver projects, with a narrow root separator using the fixed rational two-band book. It requires only center/leaf means, their squares, and center–leaf product carriers, whereas generic PSD clique cuts require all leaf–leaf products. This is a genuine mathematical coupling lane distinct from the measured exact structural presolvers. It has no demonstrated native speedup or even authenticated native activation yet. Source/carrier census must precede a production port; a dormant optional routine on a bypassed Python route is not an experiment-ready feature.

Do not implement the whole exact near-linear radical-envelope stack before useful activation. A bounded numerical embedding proposer plus independent exact rational fixed-embedding repricing is much simpler, sound, and potentially useful. Its report must say that completeness is only for each proposed embedding, not for all embeddings. Later full-envelope pricing is warranted only when missed rows or discovery overhead have a concrete diagnosis.

JC02 is the next independent cut lane. A fixed/modest-coefficient U=3 fan row is even simpler to validate, but discovery requires four-variable paths and existing square plus path-product carriers. Its globally complete pricing algorithm depends on substantial exact PLQ and radical infrastructure. No production stack exists in the notes, and the algorithm-operation theorem is not a runtime forecast. Prefer bounded fixed-embedding pricing or fixed-U proposals first.

## Fixed JC03 form and a short independent proof

Use

h(r,s,z)=7r²-5rs+s² + sum_j [d_j z_j²+2(e_j r+f_j s)z_j],

with (d,e,f) equal to

1. (1,-1/2,1/2)
2. (3,-9/2,3/2)
3. (3,3,-3/2)
4. (1,2,-1/2).

For nonnegative r,s,z, eliminate each z as z=max(0,-(e r+f s))/d. When r>0, divide by r² and set t=s/r. The minimized polynomial is:

- 0 on [0,1];
- (t-1)²/4 on [1,2];
- (-2t²+10t-11)/4 on [2,3], concave with both endpoint values 1/4;
- (t-4)²/4 on [3,4];
- 0 on [4,infinity).

For r=0, the coefficient of s² after eliminating negative-f roles is 1-(3/2)²/3-(1/2)²=0. Thus h>=0 everywhere in the nonnegative orthant. This is a complete elementary proof for this fixed form; no external SDP or unverified copositivity oracle is needed. It should receive independent whole-derivation review and a distinct arithmetic regression check in implementation.

For center t in [0,1], leaf literals ell_j in {y_i,1-y_i}, substitute r=alpha(1-t), s=beta t, z_j=gamma_j ell_j with nonnegative scales. A repeated leaf index is allowed because there are no z_j z_k cross terms. Every physical leaf-square coefficient is a sum of d_j gamma_j²>=0. The center-square coefficient is 7alpha²+5alpha beta+beta²>=0. Hence the inequality remains valid with upward square-epigraph slack, as well as on exact graph moments.

This exact form is in `research-20261026-joint-convexification/directions/nearlinear-book-cut-separation/note.md` §8 and its own accepted antecedents in book6-cone-structure/star4-flat-band-obstruction. Current whole acceptance of the pricing theorem is `parent-checks/nearlinear-book-acceptance/acceptance.json`; stale PROVISIONAL author headers are not live review status. A new solver derivation/implementation still needs fresh protocol reviews.

## Practical fixed-embedding rational separator

Given rational compact/epigraph query coordinates p=E(t), u=E(t²), m_i=E(y_i), Q_i=E(y_i²), V_i=E(t y_i), set Hrr=1-2p+u, Hrs=p-u, Hss=u.

For a positive literal, A_i=m_i-V_i, B_i=V_i, D_i=Q_i. For its complement, A_i=1-p-m_i+V_i, B_i=p-V_i, D_i=1-2m_i+Q_i.

For a fixed assignment of the four roles with D_i>0, normalize alpha=1-x, beta=x, 0<=x<=1. Put L_j(x)=e_j A_i+(f_j B_i-e_j A_i)x. Minimize each leaf scale as gamma_j=max(0,-L_j)/(d_j D_i). The remaining value is

F(x)=7 Hrr(1-x)²-5 Hrs x(1-x)+Hss x² - sum_j min(0,L_j(x))²/(d_j D_i).

Partition [0,1] at the at-most-four rational zeros of L_j. On each of at most five cells, F is a rational quadratic. Check both endpoints and its vertex if curvature is positive and the vertex lies in the cell. These are at most eleven distinct candidate points. A strictly negative exact value gives rational alpha,beta,gamma and an exact sparse valid row. Zero/ineligible square values can initially refuse rather than invoke ill-conditioned formulas; refusal is not a claim that no cut exists.

A practical proposer can sample a small fixed x grid, choose favorable literals/roles by floating scores, then send each embedding to the independent rational repricer. Cap centers, candidate embeddings, exact-bit work, row range and accepted rows. This preserves validity without pretending sampled discovery is complete. The float proposer has no publication authority. Independent rational repricing must reconstruct from actual stored binary64 values interpreted as dyadic rationals, not intended decimal data.

A numerical row exporter must bound coefficient-conversion error over the original graph coordinate ranges. For exact a·z>=b and exported a', publish a downward-rounded b' no larger than b+min_box (a'-a)·z, or otherwise provide an equally strong directed validity proof. All used ranges must be finite and scope-correct. Cap poor coefficient ratios/large scales and refuse on overflow or excessive exact bit work. Do not round a valid rational row directly and assume solver feasibility tolerance repairs validity.

## Representation and execution hooks

### SCIP corrected AB5

Use a dedicated optional separator/plugin or a clearly owned extension; do not entangle the feature with unrelated RLT behavior. `src/scip/sepa_interminor.c:295` (detectMinors) is a concrete model for discovering existing lifted entries after auxiliary generation:

- find nonlinear conshdlr;
- traverse nonlinear constraint expression DAGs with SCIP_EXPRITER;
- obtain `SCIPgetExprAuxVarNonlinear(expr)`;
- recognize power-2 nodes and two-child coefficient-one product nodes;
- map child auxiliary variables to square/product carriers;
- capture/release retained SCIP_VARs and clean maps at exitsol/free.

`src/scip/cons_nonlinear.h` provides `SCIPgetBilinTermsNonlinear` and related lookup APIs, including a union distinction between explicit carrier vars and implicit auxiliary expressions. Do not interpret an implicit affine aux expression as an explicit product column. `SCIPexprGetQuadraticData`, `SCIPexprGetQuadraticQuadTerm` and `SCIPexprGetQuadraticBilinTerm` are further supported inspection hooks. `sepa_rlt.c` shows existing bilinear registry use and LP-separation callbacks.

Require finite nonfixed bounds for each normalized source variable. For x in [l,u], normalize t=(x-l)/(u-l), t²=(x²-2lx+l²)/(u-l)², and t*y=(xy-l_x*y-l_y*x+l_x*l_y)/(w_x*w_y), all with scope-correct bounds. Existing aux definitions must actually identify these expressions; extra affine scale/product coefficients need exact accounting or refusal. Row validity on graph extensions and the nonnegative square-epigraph coefficients must match how aux variables are used. Local bounds yield local rows; do not install them globally or retain them after local scope expires. A root-only first feature with global source bounds has a simpler lifetime proof.

Baseline source is AB5, not checked-out old main a767. New feature branch must start from baseline, target `baseline/corrected-20261028`, keep enabled FALSE, and read no feature data when disabled beyond the switch. Verify holding remote head before publication. SCIP C source/build/test registration changes all belong to whole-source code reviews.

Existing local build facilities include `/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/build_feature.py` and corresponding per-feature release/debug build receipts under `.../C/final-ab5/...`. Example inspected release binary path: `.../C/final-ab5/assignment-flow/release/bin/scip` (this is a feature binary, NOT a pristine baseline reference). CMakeCache examples also exist under `/home/sgusev/build-scip/minlp-campaign-20261027/`; those earlier builds are historical and must not be mislabeled AB5. Reuse dependency/configuration information only after checking source SHA and linkage. Do not reuse an existing feature's mutated build tree.

### Discopt baseline 8740242d

The existing Python moment map is explicit in `python/discopt/_relax/psd_cuts.py`:

- `info['original'][i]` for original columns;
- `info['bilinear'][(min(i,j),max(i,j))]` for products;
- `info['monomial'][(i,2)]` or `info['univariate_square'][(i,2)]` for squares;
- `_diag_col` allows original columns only for genuine binary vars (x²=x).

A star separator needs no dense leaf–leaf map; gather bounded stars around each candidate center. `MccormickLPRelaxer._separate_psd` (`mccormick_lp.py` around 3402) demonstrates per-round LP-point access, cut append/re-solve, deadline handling and nonoptimal-result fallback; follow the ownership contract rather than copying that implementation. `solve_at_node` owns this route. `solver.py` around 18775 constructs the McCormick LP relaxer and around 19153 builds a root-inherited cut pool. Read the exact native-route dispatch before choosing the owner: the Python PSD module by itself does not prove activation in the normal benchmark route. A new environment switch must genuinely reach the selected native route; do not silently enable unrelated PSD/RLT/tuning flags merely to make the fixture activate.

Discopt already has many optional cut families and native routes. A Python-only extra separator can be a valid scoped feature only when the harness default actual models execute that owner and local exact-options activation proves it. Otherwise put the method into the genuine owning Rust relaxation/cut callback or identify a real reachable model class first. Do not implement another generic lifting infrastructure without necessity.

The default-off switch should be independent (`DISCOPT_BOOK_CUTS=1` as a proposed name, subject to convention check), with deterministic refusal/work budgets. Build from 8740242d and use deterministic off-check with concurrent MILP cross disabled, no binding wall budgets and a node limit, exactly as protocol requires. Local toolchains/build receipts can be reused as configuration evidence but need source-bound baseline/candidate binaries.

## JC02 fallback/next topic

The modest valid path row is

1+9(sum_{i=1}^4 x_i²)-18x1x2+18x2x3-18x3x4+6(x1-x2-x3+x4)>=0

on [0,1]^4. It follows from the five-argument fan h(a,b,c,d,e) with scales (3x1,3x2,1,3x3,3x4). Nonnegativity has the two elementary identities in `directions/path-cut-normalization-followup/note.md` §1, chosen by e>=a versus a>=e. Coefficients are at most18 and all square coefficients positive; it is valid on upward square epigraphs. Its exact constructed point violates by >1/8 beyond shared full Shor/RLT plus all exact triples, but this is not a native-solver performance result.

The general fixed-embedding family can be priced with at most31 rational stationary systems per orientation (496 for all16 box reflections) using a five-scale simplex support enumeration; singular/flat-face cases and normalization must be covered. A first implementation can start with the fixed-U member and bounded path proposals, or implement exact fixed-embedding pricing when a useful target warrants its cost. Full global all-path pricing uses checked compact node/edge PSD/RLT data and a mandatory exact PLQ source-addendum contract; it does not apply directly to arbitrary epigraph LP points or arbitrary rolewise complements. Its accepted source is `parent-checks/global-path-acceptance/acceptance.json`, main hash b86cde9... and addendum hash d8ca24c... . Read actual files, not stale provisional headers.

## Source reach and useful targets

The pinned local benchmark corpus is present at `/home/sgusev/minlp-bench-data/minlplib/nl/` with instancedata.csv alongside it. `/home/sgusev/data/minlplib/nlraw/` is another copy; bind to the pinned harness checksums. NVS17's inspected literal NL has7 bounded [0,200] nonlinear integer variables and quadratic structure, so it is a plausible normalization/carrier probe, NOT established native admission. nvs19/nvs24 and other bounded nonbinary QCQPs are sensible scans. Pumping/pooling bilinear models may lack the required squares entirely.

Important cheap negative gate: if all variables in the local path/star are binary and the ordinary pair McCormick/tree-local marginal hull is represented, that local retained pair hull is exact. A box-valid path/star row cannot improve it. Do not use dense all-binary QAP connectivity as the sole speed case just because binary diagonals exist. Mixed or nonbinary bounded quadratic structures are more plausible. Existing exact four-leaf hull enforcement also implies every book row, so a redundant cut owner is not a new strength contribution.

Before substantial production code: read actual native relaxation carrier maps on a structural cohort, record center degree/square completeness, source bounds/types, existing closure and queried gaps; construct one original-model activation target and one genuine pinned-library target if possible. This is a static/source or bounded local qualification census, not server speed evidence. An empty actual cohort should reject/defer the port. Do not invent an official affected set from improved outcomes.

## Required checks and report boundaries

Two independent whole mathematical derivation and production/test source reviews, including gpt-6.1-sol, are required before server dispatch; exact source revisions renew applicable reviews/checks. Tests should independently verify fixed-form validity/recovery/export, boundary and malformed cases, affine normalization, scale/refusal/overflow and feature-off behavior; do not merely mirror implementation. Exact-options activation must exercise the real published environment/SCIP parameter and actual owning route. Deterministic source-bound baseline/candidate off-checks must match statuses/objectives/bounds/nodes (and SCIP LP iterations), with nonbinding time limits.

Declare structural affected subset before one full1609/60s decision run per ready PR,24 workers/automatic cpus/no fresh_base. User has preauthorized server comparisons in current instruction but not merges. Queue every independently qualified ready solver candidate; save artifacts immediately; review losses/wrong flags/quality/process costs and both full/affected views before judgment. Concrete profitable revisions may justify another reviewed run; retain all prior evidence. No one can promise a version incapable of considerable future improvement; stop a topic when supported material improvements are exhausted and report remaining uncertainty honestly.
