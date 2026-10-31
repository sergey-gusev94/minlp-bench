# JC05: authenticated pump localizers, deferred for native efficacy and cost

Decision: **DEFER production implementation.** Original source reach PASSES; useful native marginal gain and total solve-work savings are NOT ESTABLISHED. This is a source/cost/efficacy deferral, not a theorem withdrawal, a claim of source absence, or a negative benchmark result. Implementation and measurement are **NOT STARTED** in either solver. `ready_for_code=false`; root report integration/build/readback and a new source-bound native efficacy/cost case remain prerequisites. `theory_ready` means conditional on two fresh whole-packet PASS receipts bound to the final manifest; it does not authorize implementation.

The practical reason is specific. The full official input contains the required graph carriers, but the known strict local witness has Euclidean-normalized violation only about 7.96e-8 for its established rational localizer row. The independently derived six-coordinate row is smaller in matrix dimension, yet has a smaller normalized margin, about 5.17e-8. The rounded cubic is about 4.82e-8. These are scale-aware diagnostics on one local witness, not measurements or proof of numerical uselessness on every LP point. A raw value below -0.9 is misleading without its roughly 1.22e7 coefficient norm. The full native network relaxation might already reject the witness, and no consequential native relaxation point with a robust new violation has been supplied.

A finite root-only library of one valid supplied direction per block would avoid all online PSD separation, so we considered that simpler alternative first. It still needs source recognition, graph substitution, error certification, LP rows and maintenance while offering no presently established native benefit. Discopt's Python relaxation row route does not imply a dynamic callback in its native Rust node loop. SCIP supplies row callbacks, but that interface cannot create efficacy. Do not start a dormant general separator to discover whether the admitted family is useful.

Reopen this topic only with (1) an exact or independently certified candidate for a consequential native relaxation point on the actual carrier map, surviving the chosen cheaper native baseline; (2) normalized violation exceeding the complete source/substitution/export allowance and the owning solver's acceptance threshold; (3) a bounded original-carrier root-only plan before any dynamic port; and (4) renewed whole-packet reviews and root report integration/build/readback. This packet does not ask a solver author to run or implement JC05 now. Source-only or mathematical standalone investigation remains distinct from a released feature.

The derivation below is self-contained. The source and improvement investigations are authored contributions, not the two final independent reviews. Original literature and historical internal acceptances are retained with exact hashes; neither establishes external priority or solver speed.

## Mathematical development

This file records a mathematical investigation, not an independent final whole-packet review. Implementation and measurement are NOT STARTED. Mathematical validity alone does not release the method for code. The native source/carrier gate and root report integration remain separate requirements.

### 1. Literal source implication, without fixed heads or gate pattern

Write `a=34.92732674`, `b=2.03724124`, `d0=63.61644904`, all exact source rationals. For either station-D pump in each of six waterno2_06 periods, the original graph has gate `z∈{0,1}`, `0.24z≤q≤0.58z`, common station speed `0.7≤w≤1`, total flow `Q=q1+q2≥q≥0`, and pump head `a w²+bqw−d0 q²`. When this pump is on its head equals station head `h+5Q²`. Static head `h=13+level3−level2` is 12.9 initially and at least 10 later (the relevant later level bounds give `level2≤5`, `level3≥2`). Therefore, for `d=d0+5`,

`C(q,w)=a w²+bqw−d q² ≥ 10`

holds on every source feasible point. For `z=1`, subtract `5q²` from the head equation, use `Q²≥q²`, and use `h≥10`. For `z=0`, `q=0` and `a(0.7)²>10`. This deduction does not assume equal active flows, a fixed head, one operating pump, or a fixed off-state speed. A pump can be off while the other pump runs at a higher shared speed. Bounds or head implications derived only at a branch node make the resulting cut node-local; the displayed original-source bounds give global scope.

The exact original GMS implication is not by itself an authenticated implication for an independently transformed NL reader or binary-coefficient model. Original decimal constants, parsed binary coefficients, surviving graph carriers, alias eliminations, presolve substitutions, and the owning row export must each be authenticated. A constant perturbation can require reducing the certified head threshold or adding a row error allowance. This file does not silently transfer the GMS proof to a different parsed model.

### 2. Cubic positivity and off-state lifting

Put `e=b/(2a)`, `R=d/a+e²>0`, `δ=10/a>0`, `s=w+eq`, `t=s+sqrt(R)q`, `u=s−sqrt(R)q`. Then `tu=C/a≥δ`. Since `q≥0,w>0,e>0`, `t>0`; thus `u>0` follows from the positive product. For `c>0`, define

`D_c=t³−6ct²+15c²t−20c³+(15c⁴/δ)u−(6c⁵/δ²)u²+(c⁶/δ³)u³`.

Let `φ(v)=v³−6v²+15v−10`. Its derivative `3((v−2)²+1)` is positive on the whole real line. With `x=t/c>0`, `y=cu/δ>0`, one has `xy≥1` and

`D_c/c³=φ(x)+φ(y)≥φ(x)+φ(1/x)=(x−1)⁶/x³≥0`.

The case `c=0` is separately `D_0=t³≥0`; it is a limit, not a division by zero in this proof. Negative `c` and nonpositive `δ` are outside the contract. If `z=0` forces `q=0`, then `t=u=w`. On this ray both partial derivatives of `D_c` are positive:

`∂D_c/∂t=3[(t−2c)²+c²]`,

`∂D_c/∂u=(3c⁴/δ)[(cu/δ−2)²+1]`.

Consequently `D_c(w,w)≥β_c:=D_c(w_L,w_L)` for `w≥w_L`, giving the valid lifting `D_c≥β_c(1−z)`. This proof allows either sign of `β_c`; it claims neither coefficient maximality nor hull exactness. For rational `δ,c,w_L`, `β_c` is rational even though `t,u` use a radical.

A useful prior-work boundary is the identity

`D_c=vᵀ M v+2c³(tu/δ−1)`,

where `M=[[t,1],[1,u/δ]]` and `v=(t−3c,3c²−c³u/δ)`. On the product domain `M⪰0`. Thus this cubic family lies within standard degree-three matrix-localizing inequalities plus the scalar product inequality. It is not a general new positivity theorem, and no increment over that stronger baseline follows from cubic validity.

### 3. Rational matrix localizer and complete graph authority

The radical-free affine matrix is

`N=[[s,Rq,δ],[Rq,Rs,0],[δ,0,δs]]`.

Its lower diagonal block `diag(Rs,δs)` is positive definite when `s>0`. Its Schur complement is

`s−Rq²/s−δ/s=(C/a−δ)/s≥0`.

Therefore `N⪰0` at every authenticated source point. For `bvec=(1,q,w)`, retaining all ten monomials through total degree three gives the 9-by-9 localizer

`L_(i,α),(j,β)=ell[N_ij bvec_α bvec_β]`.

At a real source point this is `N⊗(bvec bvecᵀ)⪰0`; integration preserves PSD. Any rational vector `V` therefore gives a valid affine inequality in the existing graph coordinates, `VᵀLV≥0`. Its polynomial degree is at most three. The retained ten coordinates are exactly `1,q,w,q²,qw,w²,q³,q²w,qw²,w³`. No new moment variable is needed only if these graph coordinates, or exact affine images of them, actually survive in the native solver's admitted representation.

A freely enlarged epigraph coordinate is not a graph coordinate. If graph coordinates are augmented by an upward recession ray `r`, a graph-valid inequality remains valid on that epigraph only if its coefficient vector has nonnegative pairing with `r` (for the displayed ≥ convention). For several coordinate rays all pairings must be nonnegative; general recession cones require nonnegative pairing with the whole cone. Thus a positive coefficient on an independently upward epigraph coordinate is safe for this ≥ convention, while a negative coefficient requires exact graph authority or a proved downward hypograph authority. A positive coefficient on a freely downward coordinate is unsafe. A localizer with negative coefficients on freely upward squares or cubes cannot simply be copied to such an epigraph. An unrelated objective-power epigraph causes no problem when the cut uses only exact graph moments; it cannot be substituted for `w³` or gated cost carriers. In particular `z*w³` cannot replace the ungated speed cube when this gate is off.

The localizer is necessary for the whole retained source graph hull. It is not asserted to be sufficient for its physical moment hull, for a variable-head band hull, or for the complete network. Integrality, the head equalities, power caps, and every omitted network constraint retain their own authority.

### 4. Exact rational PSD oracle, including singular cases

For a rational symmetric matrix `A`, the following elimination either proves PSD or produces a rational `v` with `vᵀAv<0`.

1. Any negative diagonal gives a coordinate vector.
2. If `A_ii=0` and `A_ij≠0`, all diagonals can be assumed nonnegative after step 1. Take `v_j=1`, `v_i=−(A_jj+1)/(2A_ij)`, all other components zero. Then `vᵀAv=−1` exactly.
3. A zero diagonal with zero row and column can be deleted.
4. Otherwise pivot on a positive diagonal `a`, write the remaining column `b`, and recurse on `S=C−bbᵀ/a`. A negative direction `y` lifts to `v=(−bᵀy/a,y)` with unchanged quadratic value. If `S⪰0`, completing the square proves `A⪰0`.

The empty matrix is PSD. These cases cover semidefinite rank loss, zero mass, and zero pivots without inverses of singular blocks. In fixed order nine, rational operations, intermediate integer bit lengths, and the output encoding are polynomial in the input bit length; this does not mean bounded-precision floating computation is exact. The standalone `check_math.py` exercises negative diagonals, zero-diagonal off-diagonal failures, rank-one PSD, positive-pivot indefinite, zero matrices, and congruence-transformed cases. Proof completeness comes from the four-case argument, not those test counts.

An approximate eigenvector is only a proposal. Round or reconstruct it as a rational vector, expand `VᵀLV` exactly or enclose every coefficient and product with proved outward bounds, and certify the final exported row. A floating eigenvalue threshold is not an exact PSD oracle; failure to certify a negative direction means no published consequence. A finite exact snapshot of stored binary64 LP coordinates can be treated as an exact rational evaluation point after verifying that every value is finite. This says nothing about exact feasibility of that snapshot.

### 5. Sparse Schur improvement, with singular fallback

Let `A=ell[s bvec bvecᵀ]`, `B=ell[q bvec bvecᵀ]`, `H=ell[bvec bvecᵀ]`. The exact block structure is

`L=[[A,RB,δH],[RB,RA,0],[δH,0,δA]]`.

For positive definite `A`, completing the square in the two lower blocks shows equivalence to

`S=A−R B A⁻¹ B−δ H A⁻¹ H⪰0`.

A negative direction `u` of `S` lifts to

`V=(u,−A⁻¹B u,−A⁻¹H u)`

with `VᵀLV=uᵀSu<0`. No commutativity between `A,B,H` is needed. This reduces the full decision to small blocks while retaining the entire 9-by-9 relaxation. The separate checker verifies the identity on noncommuting rational blocks and the lifted negative direction. If `A` is singular, the displayed inverse is unavailable. Range/kernel compatibility conditions and restriction to the range could extend this reduction, but the simplest robust current contract is the complete exact elimination above. A positive-definiteness failure is a fallback to that oracle, not rejection of the source or a PSD verdict.

Checking a bounded menu of small principal blocks is a cheaper sufficient separation screen, not a complete PSD test. The independently reconstructed historical fixture passes every principal minor through order five but fails some order-six minors. Thus diagonal, 2-by-2, and 3-by-3 screens alone miss its known increment. Selecting one certified order-six direction for an admitted source is justified as a cheap candidate; universal completeness or efficacy is not implied. Exhaustively checking all 511 nonempty principal subsets is unnecessary once exact elimination or the structured Schur route is available.

### 6. Honest baselines and improvement limits

The historical six-atom construction lies in the entire joint graph hull of the degree-three monomials over the sharp coordinate box of the fixed-head bare curve, with its pointwise bounded power epigraph. It also satisfies `ell[g]=ell[qg]=ell[wg]=0` for `g=C−10`, every resulting affine head multiplier, the bare two-dimensional input-curve hull on the first moments, and the named degree-three head-band RLT rows. A certified localizer direction separates it. This is a strict local increment over that explicitly stated intersection, not over a full physical-curve/power moment hull or native complete-network relaxation.

Because its monomial coordinates come from an actual probability law on that box, the fixture satisfies every pointwise box-valid polynomial inequality retained in those degree-three coordinates, including scalar interval localizers. The physical quadratic `g≥0` at degree zero gives only `ell[g]≥0`. Multiplying it by nonnegative affine box factors gives degree-three scalar RLT inequalities; the fixture passes these because its three affine multiplier residuals vanish. A matrix localizer `ell[g*bvec*bvecᵀ]` would require degree-four carriers and is outside the claimed ten-monomial representation. No extra moment can be smuggled in under the no-new-moments claim. Other quadratic or native nonlinear facilities can still dominate the chosen row; source ownership and genuine marginal strength must be checked separately.

The ordered/selectable-contact family in `pump-order-anchor-strength/note.md` concerns a different ordered-gate source block, including a fixed endpoint off law and shared gate moments. That note proves one ordinary 2-by-2 ordered-gap localizer dominates the entire family. It is not an alternative source of new head-band speed benefit. The established dominance is a reason to stop that branch, not to claim that an untested head-band localizer is dominated by the same matrix.

The mandatory `SOURCE-ADDENDUM-parent.md` corrects the Huang comparison: Example 5.41 has different pump coefficients and bounds. One may compare with the correctly instantiated box-underestimator method; its printed numerical cuts cannot be transplanted to station D. Further physics-restricted underestimators are not automatically contained in the box baseline. The matrix-localizing ingredient is classical. Neither external priority nor improved network solve speed follows.

The expensive variable-band exact-support and controlled outer-SOCP constructions establish mathematical alternatives. They do not supply a known point passing this localizer while failing the larger formulation. Their existing strict witness is already rejected by a single localizer row, and the conservative coordinate tolerance needed to retain that witness can require tens of thousands of ray intervals (more when cost shares the tolerance). A general support oracle also does not automatically give a cheap separation algorithm. Defer these larger constructions pending a source-bound marginal-benefit/cost case. A finite ray or finite head union is an inner hull until certified enlargement; it cannot be used directly as a relaxation of the full variable-head source.

### 7. Numerical source and row publication contract

The proof consumes exact constants and finite coordinate ranges. A future implementation must first authenticate the parsed native source and propagate any decimal/binary differences into a valid conservative physical threshold. One admissible approach interprets every actually loaded finite binary coefficient and bound as an exact rational, encloses every discrepancy and source-row residual used in the full head implication, and obtains `C_exact(q,w)≥H*:=10−E_src>0` at every point feasible for that loaded source. Then the theorem uses `δ=H*/a`, with all other assumptions authenticated on the same loaded source. It is insufficient to bound only `|C_native−C_exact|`: a loaded-model feasible point need not satisfy the original decimal constraints. Alternatively, derive the entire head implication anew from the loaded rational coefficients. The direction of every perturbation and the actual parsed head equations matter; neither schematic route is a completed native proof. If source coefficient, row-residual, or bound errors are not enclosed, refuse. Solver feasibility tolerances are a separate acceptance contract and do not make mathematically invalid cuts valid.

For coefficient export, let `p(x)=c0+Σc_i x_i≥0` be the exact valid row, `p_hat` the actual exported binary coefficients, and `|x_i|≤M_i` finite valid bounds. The bound

`ρ≥|c0_hat−c0|+Σ|c_i_hat−c_i| M_i`

implies `p_hat(x)+ρ≥p(x)≥0`. The final constant must itself be rounded outward so the allowance survives export. Tighter signed interval compensation is possible but not needed for correctness. The snapshot violation must exceed this loss plus the implementation's chosen efficacy margin before adding the row. A floating normalization does not preserve an exact certificate unless its error is included. Missing finite bounds or untracked local-bound scope causes refusal.

For the radical cubic family on nonnegative graph monomials, certified coefficient ceilings give a pointwise larger polynomial. Exact quadratic-field sign comparison can certify each ceiling. A nearest decimal, a floating radical, or rounding the printed coefficients without a proved enclosure is insufficient. The rational localizer avoids this radical compiler but still needs actual binary export compensation. Extremely large denominator/bit growth, nonfinite inputs, weak certified violation, missing carriers, an unavailable source owner, or exhausted separation budget must fail closed. No cutoff, bound update, or cut may be published after such failure.

### 8. Work, storage, scheduling, and practical gate

There are twelve original station-D blocks in this instance. A complete matrix uses at most 45 symmetric entries assembled from ten shared moment coordinates per block; the block structure can reduce storage to three symmetric 3-by-3 matrices. A fixed rational direction needs at most ten coefficients and a small dot product. Full exact rational elimination is fixed-dimension work but its integer bit cost depends on candidate, source, and direction encoding. Model recognition must charge every row/expression read; this theorem does not make a global source scan free. No ratio-grid, SDP, or degree-four moment lift is necessary for the localizer itself.

A cost-conscious route is authenticated source/carrier discovery once per owning model, a bounded sparse candidate menu, finite numeric screening as proposals, exact certification only for promising proposals, and full structured separation only if narrower routes miss a documented useful gap. Bound changes require scope tracking and may require regenerating rows. LP enlargement, row density, coefficient scale, numerical rejection, and repeated separation cost count against any saved nodes or LP iterations. There is no theorem promising positive net work savings.

The practical gate therefore requires an actual admitted native graph carrier map in each solver, an owning export route, a comparison against cheaper existing relaxation facilities on those same coordinates, a strictly violated certified candidate at a consequential native relaxation point, and a bounded-cost plan. If carriers or a plausible marginal-native-gain route are absent, precise source/cost deferral is the correct outcome. Correctness of the local theorem cannot excuse a dormant implementation.

### 9. Targeted verification

Command actually run:

`python3 -B /home/sgusev/work/minlp-theory-speed-20261030/theory/jc05-pump-localizers/math/check_math.py`

Result: PASS, 13 oracle boundary/congruence cases, 81 rational cubic identity/positivity instances, one noncommuting Schur certificate identity, and finite-box export compensation `2/175`. The output is `check-results.json`. This standard-library checker writes only inside this math directory. It is a focused arithmetic complement to the derivation; no solver build, solver execution, benchmark, CI check, or shared-report edit was performed.


## Complete original and official source authority

The captured GMS source has SHA-256 `114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a`; official NL SHA-256 is `412f0e464d6895a6b7be36a6dc91b36fbeda97327efd7fcb498268e0b7935f02`. The standalone semantic census matches every one of the 1,234 constraint polynomials, all 996 original variable bounds, 54 binary declarations, and the objective after eliminating the GMS objective variable. These are exact comparisons of decimal rational source data; the separate loaded-binary coefficient contract remains mandatory. The full map is `source-gate/full-source-map.json`, with every original variable and row, each block's graph-defining rows, NL indices, and native reader naming conventions. Full frozen owning sources are captured under `source-gate/inputs/`, not excerpt-only maps or links to changing checkouts.

Period numbering below is 1 through 6 (the first is the fixed-initial-head period). Each cell gives original GMS identifier / zero-based official NL column. Original GMS names must not be confused with Discopt's generated x<column> names or SCIP's nameless-file x<column>/i<column> conventions. Runtime names and presolve survival require actual identity mapping, not string matching.

| Period/pump | gate | q | w | qw | q² | w² | qw² | q²w | q³ | ungated w³ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1/1 | b44/240 | x362/60 | x542/90 | x147/343 | x926/138 | x986/186 | x766/866 | x767/867 | x927/984 | x987/187 |
| 1/2 | b50/246 | x374/66 | x542/90 | x171/367 | x938/144 | x986/186 | x796/896 | x797/897 | x939/990 | x987/187 |
| 2/1 | b45/241 | x364/61 | x543/91 | x153/349 | x928/139 | x988/188 | x771/871 | x772/872 | x929/985 | x989/189 |
| 2/2 | b51/247 | x376/67 | x543/91 | x175/371 | x940/145 | x988/188 | x801/901 | x802/902 | x941/991 | x989/189 |
| 3/1 | b46/242 | x366/62 | x544/92 | x155/351 | x930/140 | x990/190 | x776/876 | x777/877 | x931/986 | x991/191 |
| 3/2 | b52/248 | x378/68 | x544/92 | x178/374 | x942/146 | x990/190 | x806/906 | x807/907 | x943/992 | x991/191 |
| 4/1 | b47/243 | x368/63 | x545/93 | x160/356 | x932/141 | x992/192 | x781/881 | x782/882 | x933/987 | x993/193 |
| 4/2 | b53/249 | x380/69 | x545/93 | x180/376 | x944/147 | x992/192 | x811/911 | x812/912 | x945/993 | x993/193 |
| 5/1 | b48/244 | x370/64 | x546/94 | x164/360 | x934/142 | x994/194 | x786/886 | x787/887 | x935/988 | x995/195 |
| 5/2 | b54/250 | x382/70 | x546/94 | x184/380 | x946/148 | x994/194 | x816/916 | x817/917 | x947/994 | x995/195 |
| 6/1 | b49/245 | x372/65 | x547/95 | x169/365 | x936/143 | x996/196 | x791/891 | x792/892 | x937/989 | x997/197 |
| 6/2 | b55/251 | x384/71 | x547/95 | x187/383 | x948/149 | x996/196 | x821/921 | x822/922 | x949/995 | x997/197 |

These are graph coordinates, including when a pump gate is zero. The gated power carrier is deliberately excluded. The full source proof uses pump heads e44–e55, gated bounds e168–e179/e222–e233, total flows e75–e80/e516–e521, level/head equations e240–e251/e264–e269/e282–e287, network squares e720–e731, and active-head rows e564–e575/e618–e629. Definitions and original bounds are not replaced by a fixed-head or fixed-gate fragment. The semantic census is a bounded-source check, not a general AMPL or GAMS parser, a presolve run, a whole-network relaxation witness, or an activation test.

## Mandatory source addendum and accepted antecedents

`inputs/notes/research-20261026-joint-convexification/directions/pump-head-band-cuts/SOURCE-ADDENDUM-parent.md` is included in full (SHA-256 `7b2f900db4880a0ff61b6362fa8cc2ba49eb109c30f4fa6867721d456065f2b1`). Huang Example 5.41 uses approximately (25.9267,18.1348,22.1276,-42.6895), speed [0.85,1], flow [0.4,0.7]. Its printed numerical cuts cannot be copied to station D. Only valid box underestimators correctly instantiated for the station-D polynomial/box are contained in the joint box/power hull used here. Physics-restricted underestimators require their own comparison.

The accepted head-band note hash is `03851bd6d7ad29d230cf951e7ef45e2b1d444201d4bc5a8d93e54cab4ddef14a`; accepted 1,024-line exact-band report hash is `6197f74ffb942ee4da925094a94b0f74c8a985c968cd5b0046b8e300becaa4b3`. Six historical whole reviews and the exact-band parent acceptance are captured in the input manifest, with full RESULTS and PARENT-CHECKS context. They are antecedent evidence, never replacements for the final two fresh reviews. Actual bytes are frozen because the dated notes are commonly untracked; the notes HEAD is context only. Exact SHA-256 values for every captured acceptance/source are in `input-manifest.json` and the final content manifest.

## Solver-specific dispositions

Discopt is assessed only at frozen source `8740242d1688072bd9b444cc106a5b2370ccad86`. The source investigation records reader reconstruction, original relaxation-column ownership, sparse fixed-row export and the Python/native distinction. A static global row must use actual original columns or verified affine substitutions and remain a fixed, non-envelope row; an artificial probe box cannot certify physical source validity. Dynamic Python separation is not automatically native node-loop separation. No implementation, switch, branch, PR, qualification, solve, off-check or benchmark exists for JC05. Decision: DEFER pending native efficacy/cost evidence and root gate.

SCIP is assessed only at frozen source `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. Original NL variables require transformed/aggregated mapping; exact linear-sum substitution is available, while row cleanup needs finite bound compensation. Existing nonlinear quadratic/bilinear/SOC, RLT and minor facilities are stronger context than independent monomial envelopes; syntactic absence of a named station-D handler proves no noncontainment. No JC05 implementation or measurement has started. Decision: DEFER on the same evidence gap, independently of Discopt.

Joint decision: preserve the valid local theory and the sparse/Schur refinements, reject the dominated contact-family branch, defer expensive exact-band/ray variants, and do not dispatch or recommend ON/OFF from this packet. The native source census covers this official waterno2_06 input only. Other waterno instances are not an affected cohort without their own source identities and maps. No whole-network bound, external novelty, speed gain, completion gain or combined-feature result is established.

## Verification and closure

`COMMANDS.md` records the exact targeted commands and scope. `check_packet.py` validates captured hashes and runs only standalone mathematical/source checks; it never imports a solver or changes a checkout. `CONTENT-MANIFEST.json` binds all final theory, report, checker, fixture and captured-source bytes. Each of the final independent whole reviews binds that exact manifest hash. Review receipts and the final seal are outside that manifest to avoid a circular hash dependency. The seal binds them back to the reviewed content. Any theory/report/checker edit requires a new manifest and two fresh complete reviews; a passing historical review cannot bless later bytes. Root integration changes the report and therefore needs its own integration/build/readback gate.
