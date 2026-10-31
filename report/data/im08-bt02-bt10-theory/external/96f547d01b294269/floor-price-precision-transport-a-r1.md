# Independent full review A: floor-price precision transport, r1

2026-10-27. **Terminal FULL PASS. No required correction or unresolved
mathematical objection.** This is a fresh complete review of PT0–PT5 and
every supporting proof, helper, example, boundary, validation, cache,
normalization, cost, encoding, source and history claim in the frozen
`floor-price-precision-transport-r1` packet. Earlier section/certificate
reviews are prerequisites, not transferred votes. This report supplies
one independent full vote, not the required second vote.

Reviewer: `/root/coupled_inc_review_a`. I read root/topic AGENTS.md, all six
frozen producer files and the outer manifest, the relevant prerequisite
proofs and local/older/primary source sections. I wrote only this report
and `checks/floor-price-precision-transport-a-r1/`. I did not consult
reviewer B, spawn children, edit producer/frozen/parent/sibling files,
use external sources, install anything, inspect CI or run project-wide
checks. I ran no numerical optimizer, LP, price/basis/matrix/endpoint
search or acquisition. I created no extra example or actual-data fixture
and did not run the frozen checker's --output mode.

## Coverage, bindings and actual targeted commands

| Unit | Complete review A verdict |
|---|---|
|PT0|PASS: compact finite-box matched LP, nonempty K, supplied same-d section, constants, strict premises and normalized floor price|
|PT1|PASS: full sigma, same-d strict-slack construction, every branch/endpoint, nonemptiness/attainment and equal support minima|
|PT2|PASS: completed residual/sign/slack identity, true endpoint gap, eta bound, all exact optimal completed certificates eta0, equality/degeneracy scope|
|PT3|PASS: delete only designated floor price, unchanged upper/base prices, residual/RHS/constants, recompleted L0, positive-part actual loss and allowance, admitted non-strict replacement semantics|
|PT4|PASS: whole eta interval and both sharp constants, all authorized sample data, repeated within-family theta1 checks, upper-equality constant-query and section-equality boundaries|
|PT5|PASS: full untrusted validation, paid section/oracle data, trusted dense/sparse residual kernels, flat price-copy/output, bit/gcd/source-buffer/repetition/history costs and operational limits|
|All helpers/data/sources|PASS: complete helper behavior, exact saved report, every six-file live/frozen and 17-source identity, prerequisite/source comparison and qualified disposition|

Initially and finally I independently checked all six frozen/live file
pairs, the outer manifest, and all 17 source pins totaling 857,167 bytes.
All remain unchanged. The manifest SHA-256 is
`6e29d8141fc6ae66ec0f562ea13ae715aeb34436b27c74cd3a75cfe1241eee1d`.
The largest pinned file is 316,700 bytes, agreeing with the helper's
whole-file buffer record. My independent-report.json contains every
pinned path, size and hash.

| Frozen file and identical live counterpart | SHA-256 |
|---|---|
|RESULTS.md|`823ddbbe32f5674c4d3f53f8c5bf6723cae8d273946912538e9fa591120d115b`|
|LOCAL-AUDIT.md|`87255c09954518579538ebbf12794b2b34747fc06e864fd31c437eeb06a5ef34`|
|VERIFICATION.md|`999728c2f487926a6544621f7b558fbc9cd775f92816f5db5337c7b437bb6dc7`|
|check_exact.py|`a5f5b24f0c8a23217619598529aa72f3473205f943b34f5f811864367f38de13`|
|checks.json|`e5cb76159040d000f382baf16522e2f48cd304c626b609d62416a645d19b0a63`|
|sources.sha256|`9e79689512fbdd6ef7d8bb3b379a018170f19e9b36b03c53520c1764d06b1e40`|

I wrote a separate standard-library checker,
`checks/floor-price-precision-transport-a-r1/independent.py`. It imports
no author helper. It formally expands the general constant/sign/residual
identity, the only-floor residual reversal and interpolation numerator
identity. It represents every sharpness-family residual and bound as an
affine polynomial in eta, deriving the formulas for the entire interval
rather than inferring them from samples. It separately replays only the
three authorized eta values and the two authorized boundaries, and checks
their saved data. There is no vertex enumeration or new parameter/example
selection. The mathematical sign, superadditivity and optimal-certificate
proofs below are independent analytic work, not consequences of an
author-checker PASS.

Commands actually run from the repository root:

```
python3 -S -B research-20261026-bound-tightening/checks/floor-price-precision-transport-a-r1/independent.py
python3 -S -B research-20261026-bound-tightening/reviews/inputs/floor-price-precision-transport-r1/check_exact.py
```

Both pass. The frozen command is read-only, compares its complete report
with checks.json, and writes no bytecode. My independent output is written
only in my own scratch. No --output invocation of the frozen checker was
used. Source bindings were independently rechecked after all work.

## PT0–PT1: strict same-d slack with exact scalar boundaries

The setting explicitly fixes one compact polyhedral R inside the full
finite current box X, its true rows/equalities, actual affine economic
objective v=c*x+c0, query d=h*x+d0, upper cutoff U and designated lower
floor T. K is required nonempty. The supplied section is feasible in
uncut R, preserves d for every p in K and satisfies a uniform economic
lower value b>T. Its construction, complete row/box feasibility and
value-bound proof are paid premises; no arbitrary LP section oracle is
provided by this packet. The section itself can lie above U and can be
LP-only.

With U>T as well, sigma=min(b-T,U-T) is strictly positive and
H=T+sigma is at most b and U. There is no need to halve sigma. If p
already satisfies v(p)>=H it is kept. Otherwise v(p)<H<=v(s), so the
denominator v(s)-v(p) is positive and theta lies in (0,1]. The mixture
lies in convex uncut R and has economic value H, unchanged d and floor
slack exactly sigma. Equality v(s)=H permits theta1; v(p)=H takes the
keep branch and avoids division. A section above U is harmless because
the mixture is exactly at H<=U.

Thus every point of K has a same-d representative in B with floor slack
at least sigma. B subset K gives equality of min d, and compactness plus
nonempty K gives both attainment and nonempty B. An exact K minimizer
therefore has a B minimizer with that strict floor slack. No continuity
of the section, unique basis, full interior or slack for other rows is
needed. Empty K has no supplied primal, delta or finite attained endpoint
claim and is explicitly outside PT0.

The designated normalized row is -c*x<=c0-T, with minimization price
-eta and eta>=0. Its contribution to the normal is eta*c and to the
priced RHS is eta*(T-c0). If its stored row is scaled by kappa>0, the
same product is represented by eta=kappa*eta_hat. The bound is on this
normalized eta, not an unchanged numeric multiplier after row scaling.
The retained affine c0,d0 and true row RHS constants are material. q or
other direct economic coefficients need no special zero-cost assumption.

## PT2: completed gap and every exact optimal certificate

Let Y_a=sum_i y_i*a_i and Y_beta=sum_i y_i*beta_i for all base rows,
equalities and the upper row, excluding only the designated floor.
I independently expand

```
r=h-Y_a-eta*c,
L=d0+Y_beta+eta*(T-c0)+m_X(r).
```

Substituting h=Y_a+eta*c+r into d(x)-L gives exactly

```
sum_i y_i*(a_i*x-beta_i)
 +eta*(c*x+c0-T)+r*x-m_X(r).
```

For inequalities y_i<=0 and beta_i-a_i*x>=0, the first terms equal
(-y_i) times nonnegative slacks. True equality terms vanish with either
price sign. The floor term is eta*(v(x)-T), not eta times a differently
normalized slack. Box completion gives each coordinate term
r_j*x_j-min(r_j*l_j,r_j*u_j), nonnegative for every x in X, including
r_j=0 and zero-width boxes. For r_j>=0 it is r_j*(x_j-l_j); for r_j<0
it is (-r_j)*(u_j-x_j). These facts establish both validity of L and
the complete nonnegative decomposition without exact stationarity.
Explicit bound rows may also have prices; using X again is harmless
duplication of valid constraints.

Take a rigorously validated p in K or B and apply PT1 as needed to
obtain the strict-slack p+ with identical d. Then
delta=d(p)-L=d(p+)-L>=eta*(v(p+)-T)>=eta*sigma. Dividing by the
positive sigma proves eta<=delta/sigma. This delta belongs to the
specific endpoint/query task. An economic-root bracket, primal violation
norm, numerical status or tolerance is not a substitute. Approximate
optimality is allowed through a certified bracket, but approximate
feasibility and wrong inequality-price signs are not repaired by finite
box residual completion. Sign validation must precede the identity.

For any exact optimal completed certificate, choose an attained K
minimizer and its strictly slack B representative. Its d value is the
common exact optimum. Pairing it with that certificate makes delta=0,
so eta*sigma<=0 forces eta=0. This holds for **every** such exact optimal
completed certificate, not merely one selected dual basis. It needs no
unique basis or strict complementarity and does not bound equality or
other row multipliers. Standard finite-box LP duality supplies an
attaining row/bound certificate for this nonempty bounded LP; the
packet's all-optimal conclusion also applies directly to any completed
record that attains the common optimum. Equalities/redundancies/zero-width
boxes cause no Slater exception to this argument.

## PT3: only-floor deletion, actual loss and replacement semantics

The operation retains all other signed prices, including the upper cutoff,
true equality prices and any explicit bound-row prices. Deleting only
the designated floor reverses its normal/RHS contribution. Thus
`r0=r+eta*c=h-Y_a` and `L0=d0+Y_beta+m_X(r0)`. This is a valid
completed no-floor lower bound on the same K, even when its residual
has changed signs. The old implicit box support terms must be recomputed;
preserving them unchanged would be a different and unjustified operation.
Keeping an explicit true bound-row price is allowed because its row and
sign remain valid.

Direct subtraction gives
`L0-L=-eta*(T-c0)+m_X(r+eta*c)-m_X(r)`. For every x in the same box,
r*x>=m_X(r) and eta*c*x>=eta*m_X(c), since eta>=0. Taking the minimum
of the sum proves
`m_X(r+eta*c)>=m_X(r)+eta*m_X(c)`. Consequently
`L0-L>=-eta*(T-v_boxmin)`, with the economic constant included in
`v_boxmin=c0+m_X(c)`. No row feasibility beyond the box is needed for
this conservative auxiliary minimum.

Writing loss=max(L-L0,0) handles every sign correctly. If T-v_boxmin<0,
the lower change bound is positive, so L0>=L and loss0. Otherwise loss
is at most eta*(T-v_boxmin). Combining with PT2 gives the stated
positive-part allowance. L0 can improve on L; no negative loss is
required. Since L0 is valid on K, delta0=d(p)-L0>=0 and
`delta0=delta+(L-L0)<=delta+loss` gives the advertised new bracket
allowance. The actual L0 and loss must still be computed. A small delta
can yield an unhelpful allowance if sigma is tiny or the economic box
minimum is very low.

The replacement-floor claim concerns this **new flat completed bound**.
It embeds with zero price on any new floor and remains valid by inclusion.
To retain the old primal query value, a separately admitted same-d
semantic gate at the same R,U must retarget the old p to that new band.
That new gate may be non-strict; it need not reproduce the old sigma.
The old computed L0 and allowance then bracket the same old d(p).
This does not preserve the old floor-priced vector, its implicit bound
prices, a basis/LVB normalization or a certificate across changed rows,
box/objective data or upper cutoff.

## PT4: entire sharpness family and both distinct strictness failures

On the authorized unit box, v=-x-z, T=-3/2,U=-1/2,d=-x, and base
row -z<=0, the section (x,0) is uncut feasible for every K point,
preserves d and has v>=-1=b. Hence sigma1/2. The true endpoint optimum
is -1 from the box x<=1, attained at p=(1,0), whose floor slack is1/2.

For **every** eta in[0,1], the two prices -eta on base and floor and
zero on upper give residual (-1+eta,0). Since -1+eta<=0 throughout
that interval, the completed bound is L=-1-eta/2. The point's exact gap
is eta/2, so eta=delta/sigma. Deleting only the floor leaves the same
base price, residual (-1,-eta) and L0=-1-eta. The full-box economic
minimum is -2, so T-v_boxmin=1/2, actual loss eta/2 equals the entire
allowance. Both unit constants are therefore sharp throughout the
authorized family, including eta0 and eta1. At eta0 the old record is
exact and its floor price zero, agreeing with the all-optimal statement.

My independent checker derives these residual/bound/gap/loss formulas as
affine polynomials in eta and uses the interval's sign directly. Its
authorized eta0,2/5,1 evaluations supplement that whole-family proof:
old bounds are -1,-6/5,-3/2; flat bounds -1,-7/5,-2; gaps/losses
0,1/5,1/2. Every saved residual and gap term replays exactly. At each
sample the specified within-family starting point (1,1/2) retargets to
(1,0) with theta1 and unchanged d. The helper repeats this same theta1
check three times; it is not three extra actual-data fixtures or endpoint
acquisitions.

For the upper-strictness boundary T=U=-1 on the same unit box, the query
is deliberately the constant affine d=0. The section (0,0) preserves
that query and has b0>T. Opposite floor/upper normals and RHSs priced
-M,-M cancel for every M>=0, giving residual0 and exact bound0. The band
contains (1,0), yet the normalized designated floor price is arbitrarily
large. Thus U>T cannot simply be removed from this general affine-query
contract. Sigma0; no positive-denominator estimate is licensed. I checked
the formal M cancellation and only the authorized M=7/3 sample. This is
not a nonconstant ordinary endpoint example, and the packet expressly
states that limitation.

For the independent section-margin boundary x in[0,1], v=d=-x,
T=b=-1,U=0, the identity section preserves d but has no strict lower
section margin. Floor x<=1 with price -1 and upper price0 gives residual0,
exact bound -1 and attainer x1, with eta1 at exact optimality. U>T
still holds, so this isolates failure of b>T. Neither boundary refutes
non-strict semantic transfer; they remove strict premises needed to force
positive floor slack and control its price. No extra example was needed
or instantiated.

## PT5: helper behavior and complete paid costs

I inspected every helper: dot's dimensions; finite-box minimum;
complete's row/price/box dimensions, sign guard, RHS/residual accumulation;
feasible's bounds/row senses; gap's full nonnegative row/box terms;
sharpness's exact price and flat update; both boundary helpers; and main's
source validation/report comparison/output branch. The code is a literal
authorized-example checker, not a generic LP input validator or native
transport implementation. General equality/constant/normalization and
all-interval claims are proved analytically; no additional toy is falsely
advertised as checking them.

An untrusted general record must pay complete row IDs/senses/prices/signs,
constants, current objective/floor/box identity, scope and old residual
replay, O(H+N) after expanded input. The sparse O(Hr+N) statement is
limited to residual coefficient arithmetic after trusted indexing/sign
validation. It is not the cost of validating arbitrary rows, reading a
full price vector or verifying a section oracle. Full primal replay is
separately O(H+N). Uniform section feasibility/value certification and
its acquisition remain prerequisites, with no free strict interior or
unseen endpoint optimizer assumed.

Given a trusted dense point and section evaluation, scalar objective/gap/
margin/interpolation work is O(N) plus actual section evaluation and
materialization of N fields. Given a trusted cached residual/RHS record,
updating r0, the economic box minimum, new completed bound and actual
loss/allowance takes O(N) rational work and O(N) residual entries plus
the actual encoded objective/floor support. Sparse c permits touched
support-term maintenance under trusted indices; neither full validation
nor dense output becomes sublinear. The kernel assumes a handle to the
retained row prices. Copying/printing a complete flat price vector also
pays all retained entries, row-ID/normalization encodings and output
bytes, as explicitly stated. This avoids treating unchanged printed
prices as free output.

k dense residual/witness outputs cost at least kN fields and actual
encoded bytes. A scalar result can refer to already validated/paid
provenance, but it does not acquire that provenance, a flat basis,
optimized dual, LVB form or precision refinement. No actual retained
point or priced record is constructed here.

Direct sums of t products of B-bit encoded rationals have conservative
O(tB)-bit intermediate lengths. Sigma/theta use evaluated value lengths;
division pays the strict margin's numerator/denominator lengths, including
a very small rational sigma. Residual-update products and full box sums
pay eta/c/current bounds and N-term growth; comparisons/gcds pay actual
integer lengths. Arithmetic counts are not near-linear bit-time or a
guarantee of a favorable numerical margin.

The checker reads/hash-validates each of 17 pinned files once before
the toy checks per invocation, totaling 857,167 bytes. There is no claimed
author before/after duplicate hash pass. It uses whole-file byte buffers,
with largest single buffer316,700 bytes; transient source memory is
explicitly charged in addition to decoded/check data and output storage.
The assignment may temporarily retain a previous source buffer, which
does not change the stated O(Bmax) buffer accounting; no streaming or
exact-total-peak claim is made. checks.json is exactly2,723 bytes.

The author history is one output capture and one final default replay,
each repeating three eta evaluations, three within-family theta1 checks
and two boundaries. No algebraic correction, failed price proposal or
actual-data acquisition is reported or hidden. The optional output branch
writes only when requested; default compares with checks.json and writes
nothing. My frozen replay and final file bindings confirm that behavior.
These costs and repetitions remain paid rather than becoming a runtime
comparison from a zero-LP count.

## Source comparison and final scope

I read the pinned CCFP/CFB-r2 section feasibility/cost/projection proofs,
and DS/FP/LI's section and cache scopes. They supply possible same-query
sections and non-strict semantic support transfer; strict b>T and U>T
remain new checked PT premises. Their warnings about arbitrary old
floor-priced vectors are preserved: PT deletes one such price, recompletes
and quantifies a possible loss, rather than automatically preserving the
original raw vector. No review approval is transferred to PT.

The adaptive numerical-validation appendix's prop:dual-residual is the
same finite-box minimization bound with bound multipliers eliminated.
The constraints section's corrected-dual and primal/dual bracket proofs
already separate current rows, rigorous residual correction and validated
feasibility. The cutoff mixing and certificate-cost sections already
supply convex interpolation and price acquisition/validation. October3
remaining-benefit R1–R4 and September iterated-OBBT Section1 already keep
matched support statements separate from protected all-future conclusions
and policy/runtime. PT changes none of those scopes.

Frozen amortized-dual-r2 B0/S1 already maintains residual/RHS/support terms
under row deletion as replacement by0<=0, with trusted incidence indices,
full initial validation and requested output costs. PT3's kernel is a
particular deletion/completion use of that baseline, not a new compiler.
Gleixner2017 §2.1/Theorem1 explicitly derives aggregation and complementary
slackness; its filtering/dual-information and warm-LP distinctions prevent
equating a formal certificate transfer with an operational saving.

Guigues2020 §3/Proposition3.1 explicitly bounds epsilon-optimal dual
solutions under a Slater-type margin and discusses unbounded equality
null directions. The retained Vujanic et al. Appendix A.4 uses a Slater
margin to bound multiplier size in its performance proof. These are
direct primary antecedents for the margin/price mechanism. PT controls
one normalized floor coefficient from one same-d strict slack, assumes
no full Slater condition and makes no bound on every equality/row price.
Its exact optimal eta0 conclusion is ordinary gap-based complementarity
with that strictly slack optimal primal.

Neumaier–Shcherbina2004 §§3–5 supplies rigorous multiplier/residual bounds,
finite variable-box correction and validation of the actual formulated
rows, including rounding considerations. PT's superadditivity estimate is
elementary support arithmetic applied after deleting one price. The local
motivating floor-price-slack source audit is an opinion, not a theorem
premise or independent review vote; its historical status descriptions do
not override the exact pinned mathematical dependency versions.

The packet accurately remains a supporting analytic clarification of
classical margin/complementarity and residual completion. It supplies no
relevant actual endpoint record with nonzero floor price, native workload,
useful margin/box minimum, measured precision retention, support acquisition,
new general dual method, publication priority or operational gain. Under
its strict premises exact optimal completed records already have eta0;
the possible quantitative use concerns rigorously completed approximate
records, whose existence/usefulness is not manufactured here.

**All PT0–PT5 units and every supporting helper/example/boundary/cost/source
claim pass this full independent review in the declared scope. No producer
change, additional example or further acquisition is required.**
