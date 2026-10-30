# Fixed-path derivation and numerical contract

This is a derivation contributor's packet, not an independent final review. All claims below are mathematical; no solver implementation, activation or timing is asserted.

## Objects and valid rows

Let four distinct physical variables be normalized to `x∈[0,1]^4`. The retained graph coordinates are their means `m_i`, four squares `Q_ii` and products `Q_12,Q_23,Q_34`. Their compact moment hull is the convex hull of atom vectors `(x_i,x_i²,x_1x_2,x_2x_3,x_3x_4)`. The square epigraph hull adds an independent nonnegative slack to each square coordinate. There are eleven nonconstant coordinates.

Define

`h(a,b,c,d,e)=a²+b²+c²+d²+e²−2(ab+bc+cd+de)+2(ac+bd+ce)`.

Expansion gives both identities

`h=(b−c+d−e)²+a²+2ac+2(e−a)b`,

`h=(a−b+c−d)²+e²+2ec+2(a−e)d`.

For nonnegative arguments choose the first when `e≥a`, the second when `a≥e`; every term is nonnegative. This derives validity without an external copositivity oracle. The fan matrix is an antecedent, credited in the current source to Shaked-Monderer, *SPN graphs: when copositive = SPN*, Lemma 7.1. No originality claim is made for the matrix or support enumeration.

For nonnegative scales `s=(α,β,γ,δ,ε)`, substitute `(a,b,c,d,e)=(αx_1,βx_2,γ,δx_3,εx_4)`. This gives

`q_s=γ²+α²x_1²+β²x_2²+δ²x_3²+ε²x_4²−2αβx_1x_2+2βδx_2x_3−2δεx_3x_4+2γ(αx_1−βx_2−δx_3+εx_4)≥0`.

The square coefficients are nonnegative. Thus validity extends from the compact graph to upward square epigraphs, for every fixed scale vector. This extension of validity does not transfer any compact-query global-pricing theorem.

## All sixteen physical reflections

Each `y_i=r_i+σ_i x_i`, `r_i∈{0,1}`, `σ_i=1−2r_i`, lies in `[0,1]`. Substituting these four physical literals in `q_s` gives all sixteen legal reflections of a distinct path. Compute

`m_i^y=r_i+σ_i m_i`,

`Q_ii^y=Q_ii+2r_iσ_i m_i+r_i`,

`Q_ij^y=r_i r_j+r_iσ_j m_j+r_jσ_i m_i+σ_iσ_j Q_ij`.

Each transformed square slack equals its original square slack; no product slack has been introduced. Each physical square coefficient remains its scale squared. Reflections preserve graph and square-epigraph validity and require only the same eleven coordinates. Exhausting these sixteen patterns is complete for this reflected fixed-embedding family. It is not a proof of all-role complement completeness of the faster global canonical pricing algorithm: that algorithm's endpoint lines and nonnegative cross coupling have additional assumptions.

## Exact support enumeration, including flat faces

For any rational query, define

```
B = [ Q11  -Q12   m1      0      0
     -Q12   Q22  -m2     Q23     0
       m1   -m2    1     -m3    m4
        0   Q23  -m3     Q33   -Q34
        0     0   m4    -Q34    Q44 ].
```

Its row value is exactly `sᵀBs`. Homogeneity means a negative nonnegative scale exists iff the minimum on `s≥0,1ᵀs=1` is negative. A zero scale is legal. For every nonempty support `S⊆{1,…,5}`, solve

`[ B_SS  −1 ; 1ᵀ  0 ][s_S;λ]=[0;1]`.

Skip singular systems. Retain nonsingular solutions with `s_S≥0`; each is simplex-feasible and has row value `λ`. The minimum of retained values is the true global minimum. To prove this, select a true minimizer of smallest positive support, which exists by compactness. Its relative-interior first-order equations are the bordered system. If this system were singular, take a nonzero null pair `(v,η)` satisfying `B_SS v=η1`, `1ᵀv=0`. Multiplication by the minimizer and stationarity give `η=sᵀBv=(Bs)ᵀv=λ1ᵀv=0`. Thus `v≠0`, `Bv=0`; moving in this zero-sum direction to a boundary of the positive support preserves the objective and feasibility while reducing support, a contradiction. This argument covers singular Hessians, nonunique minima and flat faces; it does not assume positive definiteness or strict convexity. Singleton systems guarantee at least one candidate. Evaluating feasible saddle points cannot create a false negative because any negative feasible point is a genuine violating scale vector.

There are 31 systems of order at most six; with all reflections, at most 496. Exact Gaussian elimination and sign tests in this fixed dimension take a constant number of rational arithmetic operations per support, polynomial bit work and polynomial output length in the input encoding length. Storage is constant rational words plus the input/output. These statements do not bound the cost of finding useful paths in a large graph. An algebraic global-pricing attainer may be repriced by this rational oracle on its selected embedding: existence of a negative real scale implies existence of a rational negative scale recovered by the oracle.

## Uniform scales: useful cheaper exact pricing

The uniform family `s=(U,U,1,U,U)`, `U≥0`, evaluates to

`q_U=1+U²Σx_i²+2U²(−x_1x_2+x_2x_3−x_3x_4)+2U(x_1−x_2−x_3+x_4)`.

At a rational query write `A=ΣQ_ii+2(−Q_12+Q_23−Q_34)` and `D=m_1−m_2−m_3+m_4`. Then `L(q_U)=1+AU²+2DU`. On any prescribed finite rational interval `[L,H]⊆[0,∞)`, compare both endpoints and `−D/A` when `A>0` and the vertex belongs to the interval. Linear, constant and concave cases need only endpoints. This is complete uniform-family pricing on that interval for arbitrary rational compact or square-epigraph queries, with no PSD assumption. It costs a constant number of rational operations, has constant storage and polynomial bit cost, and returns a rational valid row if negative. Applying sixteen reflections still has constant cost per chosen path.

If checked node/edge PSD and edge RLT hold, `A=L[(x_1−x_2)²]+L[(x_3−x_4)²]+2Q_23≥0`. If `A=0`, each term vanishes. In each incident PSD block a zero quadratic norm forces the means of the paired variables equal; hence `D=0`. Thus the unbounded uniform family on such queries has attained minimum at `U=max(0,−D/A)` for `A>0`, or constant value 1 for `A=0`. This is a practical supported strengthening of a fixed `U=3` row at less arithmetic cost than the five-scale oracle. It remains incomplete for independent scales and for global embedding discovery.

At `U=3`, the displayed row in the task follows directly and has maximum coefficient 18. Its minimum is zero, for example at `(0,1/3,0,0)`. Its coefficient L1 norm including the constant is `1+10U²+8U=115`. These are fixed-coordinate statements; neither raw gap nor coefficient norm is a coordinate-invariant conditioning measure.

The exact small-scale identity is

`q_U=(Ux_2−1+Ux_3−Ux_4)²+U²x_1²+2U²x_1(1−x_2)+2U(1−U)x_1+2U²x_2x_4`.

Therefore `0≤U≤1` is dominated by full Shor/RLT (including nonedge RLT), without triple constraints. This certificate requires the nonedge `x_2x_4` in the comparison baseline even though the final row does not. It should not be used to claim redundancy under a sparse path-only PSD/RLT baseline. The source companion proves that for every real `U>1` a strict full-Shor/RLT-plus-all-exact-triples gap exists. Its proof uses a closed sum of nonnegative-polynomial cones and separation, not an explicit rational witness for every U; adoption requires whole proof review. The modest U=3 explicit rational witness is sufficient for the speed-motivated theory and does not depend on that existence theorem.

## Exact witness and what it proves

The source point uses means `(21/200,69/250,69/250,21/200)` and full second matrix

```
[3/50       19/200     0       1/100
 19/200     181/1000   0       0
 0          0         181/1000 19/200
 1/100      0         19/200   3/50].
```

The full constant-first moment matrix is positive definite and its U=3 value is `−67/500`. Mixing by weight `1/1000` with the true all-one-half atom yields a positive definite query with all ordered pair RLT slacks positive, minimum `1/4000`, all four exact quadratic triple laws using shared means/second moments, and row value `−64183/500000<−1/8`. The independent checker here uses literal source law entries, computes their moments itself, verifies all four indexed laws, PD principal minors, strict RLT and the row value. It does not run a solver or establish a native source query.

The laws are separate probability measures for the four triples; they do not glue to a common four-variable law and do not claim shared higher moments. This is the actual mathematical increment beyond even a full Shor/RLT formulation with all exact triple quadratic hulls. Existing native mechanisms may enforce less or more on a particular carrier. Absence of a named fan routine does not prove a missing native consequence: native closure/source admission must be checked before a port. If all four variables are binary and the tree pair-marginal hull is represented, there is no increment. For binary nodes a mean fixes each Bernoulli marginal; pair products fix full pair distributions. Consistent pair distributions on a tree glue recursively by conditional probabilities (zero-probability conditioning can be arbitrary). Thus pair McCormick constraints already describe the exact retained moment hull, with `Q_ii=m_i`. Every valid fan path row is redundant there. This argument is specific to binary tree marginals and cannot be transferred to continuous variables where two moments do not fix a marginal law.

## Source bounds and directed numerical publication

Original variable `z_i∈[ℓ_i,u_i]`, width `w_i=u_i−ℓ_i>0`, yields normalized `x_i=(z_i−ℓ_i)/w_i`. Exact carriers obey

`m_i^x=(m_i^z−ℓ_i)/w_i`,

`Q_ii^x=(Q_ii^z−2ℓ_i m_i^z+ℓ_i²)/w_i²`,

`Q_ij^x=(Q_ij^z−ℓ_i m_j^z−ℓ_j m_i^z+ℓ_iℓ_j)/(w_iw_j)`.

The bound and carrier semantics must be proved for the active source representation: original variable, transformed variable, explicit auxiliary variable, or an exact affine defining expression. Names alone do not establish identities. Equality product carriers are required unless a directed product-slack argument for each used sign is separately proved; fan rows have mixed product signs. Upward square carriers are allowed only in the orientation that makes the physical square coefficient nonnegative. Fixed-width-zero variables should be substituted, otherwise refused; missing/infinite bounds, unavailable carriers, scope mismatch or unsupported expressions require refusal.

Global bounds and globally valid definitions permit global rows. Local bounds/definitions permit only rows local to the bound/definition lifetime. A transformed/presolved row must be mapped through the solver's established row conversion, preserving equalities and publication scope. Local data cannot be promoted to global authority. Floating stored data should be interpreted as their actual dyadic rationals; intended decimals are not proof inputs.

For an exact valid row `aᵀz≥b` and proposed finite floating coefficients `â`, let finite scope-correct coordinate intervals be `[L_k,U_k]`. Compute exactly or with outward rounding

`ρ≤Σ_k min{(â_k−a_k)L_k,(â_k−a_k)U_k}`,

and publish a downward-rounded `b̂≤b+ρ`. Then `âᵀz≥aᵀz+ρ≥b+ρ≥b̂`. Conversion errors must be measured after affine substitution and aggregation into actual solver columns. If `b+ρ` is unrepresentable, reject the row. If upward square epigraphs are unbounded, an error `â_k−a_k<0` on such a square gives no finite box reserve: round that coefficient upward, obtain a finite valid carrier bound, or refuse. A nonnegative error on a coordinate with finite lower bound and infinite upper bound has reserve `(â_k−a_k)L_k`; analogous one-sided cases can be used only with proved bounds. Applying a finite graph range to an uncapped epigraph LP coordinate is unsound.

Scale caps, coefficient range/ratio caps, exact-bit budgets, violation after reserve, existing-row checks, row-count/storage budgets and interruption/deadline refusal protect solver work without changing validity. A rejected proposal means only no row was published. Floating scores have proposal authority only; exact independent repricing plus directed export grants publication authority. If a reserve destroys the violation, skip the row. No feasibility tolerance repairs an invalid rounded inequality.

## Improvement dispositions

* **Adopted:** all sixteen physical reflections for fixed embeddings; exact uniform-U interval pricing as a cheap family between a fixed row and the full five-scale oracle; exact 31-support repricing including singular faces; positive common row scaling and normalization reserves.
* **Adopted as theory, staged for practical use:** full independent-scale pricing is constant dimension but 31/496 systems per embedding. Whether it pays beyond uniform-U discovery is unknown.
* **Dominated on full Shor/RLT:** uniform `0≤U≤1`; the displayed SOS/RLT certificate supplies the reason. Do not extend to sparse baselines.
* **Deferred:** complete global all-reflection search via brute-force enumeration is supported (at most all ordered distinct paths times 496 systems) but can be quartic in dense graphs and ignores path sharing. It is an available completeness reference, not a practical default. The faster canonical global theorem must keep its scope restrictions.
* **Deferred:** best row-normalized global violation is a different optimization problem. The algorithms certify existence/recover a row; no evidence here requires a more expensive normalized-optimum oracle.
* **Open/outside established method:** the family is not proved equal to the full path hull. Adding further copositive forms or box generators could strengthen it but has no justified native cost/benefit case yet. No claim of maximality among future cuts is appropriate.
* **Not pursued:** finite-lift impossibility and group-ring power substitutions explain representational limits in predecessor notes but do not help the stated near-term whole-solver work mechanism. They are not prerequisites for these valid rows or separation algorithms.

The expected speed mechanism is fewer weak-relaxation nodes/LP rounds on bounded nonbinary quadratic paths using existing carriers, weighed against discovery, exact arithmetic, added LP rows and numerical reserve cost. Only native experiments after the root theory/report gate can settle that tradeoff.
