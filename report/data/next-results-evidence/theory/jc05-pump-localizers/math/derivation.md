# JC05 independent mathematical derivation and certification contract

This file records a mathematical investigation, not an independent final whole-packet review. Implementation and measurement are NOT STARTED. Mathematical validity alone does not release the method for code. The native source/carrier gate and root report integration remain separate requirements.

## 1. Literal source implication, without fixed heads or gate pattern

Write `a=34.92732674`, `b=2.03724124`, `d0=63.61644904`, all exact source rationals. For either station-D pump in each of six waterno2_06 periods, the original graph has gate `z∈{0,1}`, `0.24z≤q≤0.58z`, common station speed `0.7≤w≤1`, total flow `Q=q1+q2≥q≥0`, and pump head `a w²+bqw−d0 q²`. When this pump is on its head equals station head `h+5Q²`. Static head `h=13+level3−level2` is 12.9 initially and at least 10 later (the relevant later level bounds give `level2≤5`, `level3≥2`). Therefore, for `d=d0+5`,

`C(q,w)=a w²+bqw−d q² ≥ 10`

holds on every source feasible point. For `z=1`, subtract `5q²` from the head equation, use `Q²≥q²`, and use `h≥10`. For `z=0`, `q=0` and `a(0.7)²>10`. This deduction does not assume equal active flows, a fixed head, one operating pump, or a fixed off-state speed. A pump can be off while the other pump runs at a higher shared speed. Bounds or head implications derived only at a branch node make the resulting cut node-local; the displayed original-source bounds give global scope.

The exact original GMS implication is not by itself an authenticated implication for an independently transformed NL reader or binary-coefficient model. Original decimal constants, parsed binary coefficients, surviving graph carriers, alias eliminations, presolve substitutions, and the owning row export must each be authenticated. A constant perturbation can require reducing the certified head threshold or adding a row error allowance. This file does not silently transfer the GMS proof to a different parsed model.

## 2. Cubic positivity and off-state lifting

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

## 3. Rational matrix localizer and complete graph authority

The radical-free affine matrix is

`N=[[s,Rq,δ],[Rq,Rs,0],[δ,0,δs]]`.

Its lower diagonal block `diag(Rs,δs)` is positive definite when `s>0`. Its Schur complement is

`s−Rq²/s−δ/s=(C/a−δ)/s≥0`.

Therefore `N⪰0` at every authenticated source point. For `bvec=(1,q,w)`, retaining all ten monomials through total degree three gives the 9-by-9 localizer

`L_(i,α),(j,β)=ell[N_ij bvec_α bvec_β]`.

At a real source point this is `N⊗(bvec bvecᵀ)⪰0`; integration preserves PSD. Any rational vector `V` therefore gives a valid affine inequality in the existing graph coordinates, `VᵀLV≥0`. Its polynomial degree is at most three. The retained ten coordinates are exactly `1,q,w,q²,qw,w²,q³,q²w,qw²,w³`. No new moment variable is needed only if these graph coordinates, or exact affine images of them, actually survive in the native solver's admitted representation.

A freely enlarged epigraph coordinate is not a graph coordinate. If graph coordinates are augmented by an upward recession ray `r`, a graph-valid inequality remains valid on that epigraph only if its coefficient vector has nonnegative pairing with `r` (for the displayed ≥ convention). For several coordinate rays all pairings must be nonnegative; general recession cones require nonnegative pairing with the whole cone. Thus a positive coefficient on an independently upward epigraph coordinate is safe for this ≥ convention, while a negative coefficient requires exact graph authority or a proved downward hypograph authority. A positive coefficient on a freely downward coordinate is unsafe. A localizer with negative coefficients on freely upward squares or cubes cannot simply be copied to such an epigraph. An unrelated objective-power epigraph causes no problem when the cut uses only exact graph moments; it cannot be substituted for `w³` or gated cost carriers. In particular `z*w³` cannot replace the ungated speed cube when this gate is off.

The localizer is necessary for the whole retained source graph hull. It is not asserted to be sufficient for its physical moment hull, for a variable-head band hull, or for the complete network. Integrality, the head equalities, power caps, and every omitted network constraint retain their own authority.

## 4. Exact rational PSD oracle, including singular cases

For a rational symmetric matrix `A`, the following elimination either proves PSD or produces a rational `v` with `vᵀAv<0`.

1. Any negative diagonal gives a coordinate vector.
2. If `A_ii=0` and `A_ij≠0`, all diagonals can be assumed nonnegative after step 1. Take `v_j=1`, `v_i=−(A_jj+1)/(2A_ij)`, all other components zero. Then `vᵀAv=−1` exactly.
3. A zero diagonal with zero row and column can be deleted.
4. Otherwise pivot on a positive diagonal `a`, write the remaining column `b`, and recurse on `S=C−bbᵀ/a`. A negative direction `y` lifts to `v=(−bᵀy/a,y)` with unchanged quadratic value. If `S⪰0`, completing the square proves `A⪰0`.

The empty matrix is PSD. These cases cover semidefinite rank loss, zero mass, and zero pivots without inverses of singular blocks. In fixed order nine, rational operations, intermediate integer bit lengths, and the output encoding are polynomial in the input bit length; this does not mean bounded-precision floating computation is exact. The standalone `check_math.py` exercises negative diagonals, zero-diagonal off-diagonal failures, rank-one PSD, positive-pivot indefinite, zero matrices, and congruence-transformed cases. Proof completeness comes from the four-case argument, not those test counts.

An approximate eigenvector is only a proposal. Round or reconstruct it as a rational vector, expand `VᵀLV` exactly or enclose every coefficient and product with proved outward bounds, and certify the final exported row. A floating eigenvalue threshold is not an exact PSD oracle; failure to certify a negative direction means no published consequence. A finite exact snapshot of stored binary64 LP coordinates can be treated as an exact rational evaluation point after verifying that every value is finite. This says nothing about exact feasibility of that snapshot.

## 5. Sparse Schur improvement, with singular fallback

Let `A=ell[s bvec bvecᵀ]`, `B=ell[q bvec bvecᵀ]`, `H=ell[bvec bvecᵀ]`. The exact block structure is

`L=[[A,RB,δH],[RB,RA,0],[δH,0,δA]]`.

For positive definite `A`, completing the square in the two lower blocks shows equivalence to

`S=A−R B A⁻¹ B−δ H A⁻¹ H⪰0`.

A negative direction `u` of `S` lifts to

`V=(u,−A⁻¹B u,−A⁻¹H u)`

with `VᵀLV=uᵀSu<0`. No commutativity between `A,B,H` is needed. This reduces the full decision to small blocks while retaining the entire 9-by-9 relaxation. The separate checker verifies the identity on noncommuting rational blocks and the lifted negative direction. If `A` is singular, the displayed inverse is unavailable. Range/kernel compatibility conditions and restriction to the range could extend this reduction, but the simplest robust current contract is the complete exact elimination above. A positive-definiteness failure is a fallback to that oracle, not rejection of the source or a PSD verdict.

Checking a bounded menu of small principal blocks is a cheaper sufficient separation screen, not a complete PSD test. The independently reconstructed historical fixture passes every principal minor through order five but fails some order-six minors. Thus diagonal, 2-by-2, and 3-by-3 screens alone miss its known increment. Selecting one certified order-six direction for an admitted source is justified as a cheap candidate; universal completeness or efficacy is not implied. Exhaustively checking all 511 nonempty principal subsets is unnecessary once exact elimination or the structured Schur route is available.

## 6. Honest baselines and improvement limits

The historical six-atom construction lies in the entire joint graph hull of the degree-three monomials over the sharp coordinate box of the fixed-head bare curve, with its pointwise bounded power epigraph. It also satisfies `ell[g]=ell[qg]=ell[wg]=0` for `g=C−10`, every resulting affine head multiplier, the bare two-dimensional input-curve hull on the first moments, and the named degree-three head-band RLT rows. A certified localizer direction separates it. This is a strict local increment over that explicitly stated intersection, not over a full physical-curve/power moment hull or native complete-network relaxation.

Because its monomial coordinates come from an actual probability law on that box, the fixture satisfies every pointwise box-valid polynomial inequality retained in those degree-three coordinates, including scalar interval localizers. The physical quadratic `g≥0` at degree zero gives only `ell[g]≥0`. Multiplying it by nonnegative affine box factors gives degree-three scalar RLT inequalities; the fixture passes these because its three affine multiplier residuals vanish. A matrix localizer `ell[g*bvec*bvecᵀ]` would require degree-four carriers and is outside the claimed ten-monomial representation. No extra moment can be smuggled in under the no-new-moments claim. Other quadratic or native nonlinear facilities can still dominate the chosen row; source ownership and genuine marginal strength must be checked separately.

The ordered/selectable-contact family in `pump-order-anchor-strength/note.md` concerns a different ordered-gate source block, including a fixed endpoint off law and shared gate moments. That note proves one ordinary 2-by-2 ordered-gap localizer dominates the entire family. It is not an alternative source of new head-band speed benefit. The established dominance is a reason to stop that branch, not to claim that an untested head-band localizer is dominated by the same matrix.

The mandatory `SOURCE-ADDENDUM-parent.md` corrects the Huang comparison: Example 5.41 has different pump coefficients and bounds. One may compare with the correctly instantiated box-underestimator method; its printed numerical cuts cannot be transplanted to station D. Further physics-restricted underestimators are not automatically contained in the box baseline. The matrix-localizing ingredient is classical. Neither external priority nor improved network solve speed follows.

The expensive variable-band exact-support and controlled outer-SOCP constructions establish mathematical alternatives. They do not supply a known point passing this localizer while failing the larger formulation. Their existing strict witness is already rejected by a single localizer row, and the conservative coordinate tolerance needed to retain that witness can require tens of thousands of ray intervals (more when cost shares the tolerance). A general support oracle also does not automatically give a cheap separation algorithm. Defer these larger constructions pending a source-bound marginal-benefit/cost case. A finite ray or finite head union is an inner hull until certified enlargement; it cannot be used directly as a relaxation of the full variable-head source.

## 7. Numerical source and row publication contract

The proof consumes exact constants and finite coordinate ranges. A future implementation must first authenticate the parsed native source and propagate any decimal/binary differences into a valid conservative physical threshold. One admissible approach interprets every actually loaded finite binary coefficient and bound as an exact rational, encloses every discrepancy and source-row residual used in the full head implication, and obtains `C_exact(q,w)≥H*:=10−E_src>0` at every point feasible for that loaded source. Then the theorem uses `δ=H*/a`, with all other assumptions authenticated on the same loaded source. It is insufficient to bound only `|C_native−C_exact|`: a loaded-model feasible point need not satisfy the original decimal constraints. Alternatively, derive the entire head implication anew from the loaded rational coefficients. The direction of every perturbation and the actual parsed head equations matter; neither schematic route is a completed native proof. If source coefficient, row-residual, or bound errors are not enclosed, refuse. Solver feasibility tolerances are a separate acceptance contract and do not make mathematically invalid cuts valid.

For coefficient export, let `p(x)=c0+Σc_i x_i≥0` be the exact valid row, `p_hat` the actual exported binary coefficients, and `|x_i|≤M_i` finite valid bounds. The bound

`ρ≥|c0_hat−c0|+Σ|c_i_hat−c_i| M_i`

implies `p_hat(x)+ρ≥p(x)≥0`. The final constant must itself be rounded outward so the allowance survives export. Tighter signed interval compensation is possible but not needed for correctness. The snapshot violation must exceed this loss plus the implementation's chosen efficacy margin before adding the row. A floating normalization does not preserve an exact certificate unless its error is included. Missing finite bounds or untracked local-bound scope causes refusal.

For the radical cubic family on nonnegative graph monomials, certified coefficient ceilings give a pointwise larger polynomial. Exact quadratic-field sign comparison can certify each ceiling. A nearest decimal, a floating radical, or rounding the printed coefficients without a proved enclosure is insufficient. The rational localizer avoids this radical compiler but still needs actual binary export compensation. Extremely large denominator/bit growth, nonfinite inputs, weak certified violation, missing carriers, an unavailable source owner, or exhausted separation budget must fail closed. No cutoff, bound update, or cut may be published after such failure.

## 8. Work, storage, scheduling, and practical gate

There are twelve original station-D blocks in this instance. A complete matrix uses at most 45 symmetric entries assembled from ten shared moment coordinates per block; the block structure can reduce storage to three symmetric 3-by-3 matrices. A fixed rational direction needs at most ten coefficients and a small dot product. Full exact rational elimination is fixed-dimension work but its integer bit cost depends on candidate, source, and direction encoding. Model recognition must charge every row/expression read; this theorem does not make a global source scan free. No ratio-grid, SDP, or degree-four moment lift is necessary for the localizer itself.

A cost-conscious route is authenticated source/carrier discovery once per owning model, a bounded sparse candidate menu, finite numeric screening as proposals, exact certification only for promising proposals, and full structured separation only if narrower routes miss a documented useful gap. Bound changes require scope tracking and may require regenerating rows. LP enlargement, row density, coefficient scale, numerical rejection, and repeated separation cost count against any saved nodes or LP iterations. There is no theorem promising positive net work savings.

The practical gate therefore requires an actual admitted native graph carrier map in each solver, an owning export route, a comparison against cheaper existing relaxation facilities on those same coordinates, a strictly violated certified candidate at a consequential native relaxation point, and a bounded-cost plan. If carriers or a plausible marginal-native-gain route are absent, precise source/cost deferral is the correct outcome. Correctness of the local theorem cannot excuse a dormant implementation.

## 9. Targeted verification

Command actually run:

`python3 -B /home/sgusev/work/minlp-theory-speed-20261030/theory/jc05-pump-localizers/math/check_math.py`

Result: PASS, 13 oracle boundary/congruence cases, 81 rational cubic identity/positivity instances, one noncommuting Schur certificate identity, and finite-box export compensation `2/175`. The output is `check-results.json`. This standard-library checker writes only inside this math directory. It is a focused arithmetic complement to the derivation; no solver build, solver execution, benchmark, CI check, or shared-report edit was performed.
