# A uniform polynomial-coefficient native cut family for a middle pool band

AUTHOR theorem, zero OTHER votes. For every rational H,d>0,0<B<=H+2d and integer n>=6, this package gives a valid linear row in ALL native two-row pool entries and a rational feasible point of the specified continuous-diagonal full SDP that strictly violates it. The row is valid on the ENTIRE continuous physical source. Its coefficients are rational polynomials in H,d,B; its true minimum is explicit and attained by a physical source atom. Its feasible-point gap is BH*d²/[10(H+(5/2)d)]>0. The point is not asserted optimal for the SDP. This refutes one candidate, not other polynomial lifts, and does not solve the general native-X hull question. Three fresh OTHER ENTIRE reviews are required before promotion. Root/author/prior/admin votes are zero; no helper is assigned.

The complete UNIFORM FAMILY proof was saved before the initial family constructor. The separate pricing proof in Section9 was added after that initial constructor existed UNRUN, but before pricing implementation or any scientific execution. Original proof/constructor bytes, hashes and this staged chronology are preserved; the final combined theorem is not claimed to precede all code. It restates all needed old data, whole-domain polynomial validity, actual physical Gram rows and rational factors, so no unaccepted feasibility premise is imported from the frozen single-example package under review. The accepted R4 data/cut and fixed-dimensional physical geometry are credited as prior.

## 1. Source model and fixed hypotheses

Let n>=6 non-slack flows f_i lie in[0,d], with fixed slack f_h=H. The nonnegative rank-at-most-one matrix X has second-row total B, first-row bounds[K-B,K+d-B] and total bounds[K,K+d], where

    K=H+2d,        C=K+d,        D=K+d/2=H+(5/2)d.           (1)

All H,d,B are finite rationals with H,d>0 and0<B<=K. Thus the first-row bounds are nonnegative and every physical total F is positive, including B=K. Source matrices are exactly

    F=H+sum_i f_i,
    X2i=B f_i/F, X1i=f_i-B f_i/F,
    X2h=BH/F,   X1h=H-BH/F.                                (2)

Every F in[K,C] has a legal flow vector, for example two full leaves and one fraction; n>=6 supplies enough coordinates. Effective physical preprocessing leaves this interval unchanged. No bypass, quality, network, retained square/ratio/pair moment or extra support row is added.

Write normalized Y_i=f_i/d only for the polynomial proof and fixed old data. Put

    s=(F-K)/d in[0,1],       sum_i Y_i=2+s.                  (3)

Label the first six non-slack roles(a,y1,y2,y3,y4,y5), followed by n-6 other leaves. All are variables of the ORIGINAL model, with the same[0,d] bounds. They are not fixed to zero by the model. For the selected five normalized y leaves,

    sum_(j=1)^5 y_j<=2+s                                   (4)

because every other normalized flow is nonnegative. The witness will set padded leaves to zero, but validity will not require that.

This is genuinely outside the first/last-band exactness conditions: C=H+3d>H+d, while K=H+2d<H+d(n-1) for n>=6. It is a FIXED low-count slab[2,3]. Its ordinary fiber vertices have two full coordinates and one fractional coordinate. The established vertex/finite-curve mechanism therefore already gives an exact O(n^3) scalar-SOC disjunction for this physical class. The present claim concerns compact-candidate separation and a usable cut family, not absence of polynomial lifts or a new generic disjunction theorem.

## 2. Physical and normalized Gram coordinates are distinct

For a native probability measure mu use the POSITIVE projective measure

    d lambda=d mu/F.

The primary, PHYSICAL-flow retained coordinates are

    m=integral1 d lambda=E_mu1/F,
    T=integral F² d lambda=E_mu F,
    w_i=integral f_i d lambda=E_mu(f_i/F),
    q_i=integral F f_i d lambda=E_mu f_i.                    (5)

Since integral F d lambda=1, the full physical moment matrix and native map are

    M=[[m,1,w^T],[1,T,q^T],[w,q,Z]],
    X2i=B w_i, X1i=q_i-Bw_i,
    X2h=BHm,  X1h=H-BHm.                                   (6)

Every individual native entry is retained. In particular H,B>0 make m observable from X2h/(BH); w_i=X2i/B and q_i=X1i+X2i. No hidden matrix completion is part of the target.

The SAME continuous-diagonal candidate in physical coordinates is

    M PSD,             1/C<=m<=1/K,
    (K+C)-T-KCm>=0,                                         (7)
    q_i-Kw_i>=0, Cw_i-q_i>=0,
    d-q_i-K(dm-w_i)>=0,
    C(dm-w_i)-(d-q_i)>=0,                                   (8)
    Z_ij>=0, d*w_i-Z_ij>=0, d*w_j-Z_ij>=0,
    d²m-d*w_i-d*w_j+Z_ij>=0                     (i<=j),      (9)
    M*(-H,1,-1,...,-1)^T=0.                                (10)

All continuous diagonals remain free with Z_ii<=d*w_i, not binary diagonal equalities. There is ONE full(n+2)-by-(n+2) matrix, n+2 entire kernel equations and2n²+6n+3 scalar inequalities. The GLOBAL cap and both inverse bounds are mandatory. Every true physical law supplies(7)-(10) by its integral Gram; every scalar row is an interval/literal product on the physical support.

For comparison only, normalized coordinates are w^Y=w/d,q^Y=q/d,Z^Y=Z/d², and M^Y=LML with L=diag(1,1,1/d,...,1/d). Its kernel is(-H,1,-d,...,-d), its interval complements use1-q^Y-K(m-w^Y), and its pair rows use w^Y_i-Z^Y_ij and m-w^Y_i-w^Y_j+Z^Y_ij. This invertible congruence is exact because d>0. The physical interval rows are d times normalized rows, and physical pair rows d² times normalized rows. Their scaling factors below MUST NOT be mixed.

## 3. Whole continuous-domain polynomial validity

Use the accepted R4 row Q_old and its zero-anchor tilt

    Q=s²+31/16-47s/16+(-1+8s)y1
         +(-15/16+3s/2)y4+(-15/16+15s/16)y5
      =Q_old+6s*y1.                                       (11)

We prove Q>=0 for EVERY s in[0,1], y in[0,1]^5 satisfying(4), not merely binary leaves or the old count-two face.

For s>=1/8, the y1 coefficient is nonnegative. Drop that term and minimize the remaining affine function over the FULL square(y4,y5) in[0,1]^2, ignoring its count. Its four endpoint polynomials are

    (1-s)(31/16-s), (1-s)²+9s/16,
    (1-s)²,        (s-1/4)²,                               (12)

in order00,10,01,11. All are nonnegative, and interpolation covers the entire continuous square.

For0<=s<=1/8 the three occurring leaf coefficients are nonpositive. The other two coefficients vanish, so ignoring their resource use can only decrease the minimum. The minimum over y1+y4+y5<=2+s fills the two most negative coefficients to1 and the remaining one to s. This follows by transferring available mass from a larger coefficient to a smaller one until a bound is reached. All coefficient orders and ties are explicit:

    c5<=c4, with equality at0,
    c1-c5=(113s-1)/16,
    c1-c4=(104s-1)/16.

The closed orders are c1<=c5<=c4 on[0,1/113], c5<=c1<=c4 on[1/113,1/104], and c5<=c4<=c1<=0 on[1/104,1/8]. At1/113 the two FULL leaves swap, leaving the minimizing vector unchanged. At1/104 the full/fractional leaves tie. At1/8 the last coefficient becomes zero. Thus the exact minimum is

    (5/2)s²+(81/16)s>=0              on[0,1/104],
    9(s-1/12)²>=0                   on[1/104,1/8].           (13)

The first uses(y1,y4,y5)=(1,s,1), the second(s,1,1). They agree at their boundary and remain valid at all ties. Equations(12)-(13) prove(11) throughout(4). Therefore(11) holds on every physical source point, with ANY permitted nonzero padded flows. No binaryization or hidden-pair recovery is assumed.

## 4. Explicit native row, polynomial cost and exact physical minimum

Let

    E=16K²+47Kd+31d²,       b0=32K+47d.                     (14)

At a native atom, direct expansion of16d²Q/F using s=(F-K)/d gives the valid native-only row

    16F +128(X1,y1+X2,y1)-(128K+16d)X2,y1/B
         +24(X1,y4+X2,y4)-(24K+15d)X2,y4/B
         +15(X1,y5+X2,y5)-(15K+15d)X2,y5/B
         +E X2h/(BH) >= b0.                               (15)

Every division is by a strictly positive original model parameter. F is the sum of native entries, so the row remains affine on any native convex combination. For example its projective expansion before native substitution is

    16T-b0+E m
      +128q_y1-(128K+16d)w_y1
      +24q_y4-(24K+15d)w_y4
      +15q_y5-(15K+15d)w_y5.                              (16)

It equals16d² integral Q d lambda. This formula uses PHYSICAL q,w, not normalized moments. In normalized moments the coefficients of q^Y carry an additional d and those of w^Y an additional d.

For the primary family multiply(15) by BH>0. Define a2-by-(n+1) cost matrix C_poly by starting EVERY entry at16BH, then adding these modifications:

    row1,y1: +128BH,
    row2,y1: +128BH-H(128K+16d),
    row1,y4: +24BH,
    row2,y4: +24BH-H(24K+15d),
    row1,y5: +15BH,
    row2,y5: +15BH-H(15K+15d),
    row2,h:  +E.                                          (17)

All other entries keep the base value. The exact valid inequality is

    <C_poly,X> >= b_poly:=BH(32K+47d).                       (18)

Its coefficients are rational POLYNOMIALS of degree at most2 in B,H,d, with a degree3 right side. Thus no division by B or H occurs in the generated polynomial coefficients. Rational parameter spellings may still have denominators; a positive common coefficient/right-side denominator can be cleared with its full output bit cost charged. No primitive or best-normalized row claim is made.

An endpoint source attainer has F=K, normalized y1=y5=1 and every other non-slack normalized flow zero, with slack H. Hence its nonzero physical flows are d,d,H. Construct its native X by(2). All capacities hold, its first row is K-B>=0, and Q=0. An interior attainer uses s=1/12,y1=1/12,y4=y5=1,other non-slacks0,slack H and F=K+d/12. It also gives Q=0. Consequently the TRUE native objective minimum in(18) is exactly b_poly, including B=K where the endpoint has a zero first row.

By permutation symmetry the same row is valid for any ordered triple of distinct non-slack columns occupying roles(y1,y4,y5). The present constructor may emit one chosen labeling; it does not claim an optimal separator or free all-row generation. All O(n^3) ordered triples can be represented with the common total coefficient plus three column corrections; explicitly materializing every dense2-by-(n+1) coefficient row costs O(n^4) entries, which must be charged if requested. This simple relabeling is not an additional lift theorem.

## 5. Fixed rational R4 data and actual physical transformation

The raw OLD matrix N on(1,s,Y1,...,Y5) is defined completely by

    N00=1, N0s=1/2, Nss=u=69/160,
    p=(1/4,1/4,1/4,1/2,3/4),
    v=(0,1/4,1/4,1/12,5/12),
    N=[[1,1/2,p^T],[1/2,u,v^T],[p,v,Gamma]].                 (19)

Gamma has diagonal p and only these nonzero off-diagonal entries:

    Gamma14=1/6, Gamma15=1/12, Gamma45=1/3,
    Gamma23=1/12, Gamma25=1/6, Gamma35=1/6.                   (20)

It is the ACTUAL indicator-pair law on pairs14,15,45,23,25,35 with weights1/6,1/12,1/3,1/12,1/6,1/6. Gamma*ones=2p and sum v=1. Thus the FULL vector(-2,0,1,1,1,1,1) is in N's Gram kernel, including its scalar column.

Here is a direct rational PSD factorization, not an inherited feasibility verdict. On those six pair indicators use scalar factor labels

    beta=(-1/10,1/5,3/10,6/5,9/10,9/10).

Sum their positive pair weights times[1,beta,Y][1,beta,Y]^T and add(1/160)e_s e_s^T. Their scalar-square sum is17/40; with the last factor it becomes69/160. The scalar means/star entries are exactly1/2,v, and the indicator block is(20). These factor labels include values outside[0,1], so they are PSD factors, NOT physical scalar/source atoms. The distinct accepted TRUE R4 attainer uses scalar labels0,0,1/4,1,1,1 on those same pairs and has square7/16. The current pseudomoment is69/160, not that true square or an unrelated epigraph benchmark.

For each allowed model apply the actual PHYSICAL linear transformation

    (1,s,Y) -> (1,F=K+d*s, f_a=d*s,
                    f_y=d*Y, zero padded physical flows).    (21)

Let A_phys denote this(n+2)-by-7 matrix and put

    kappa=1/D,       M_phys=kappa*A_phys*N*A_phys^T.           (22)

Its height/F entry is kappa*(K+d/2)=1. Its explicit seven PSD factors are the six weights kappa times the pair weights at vectors

    (1,K+d*beta,d*beta,d*Y,0 padding),

plus weight kappa/160 at(0,d,d,0,...,0). All entries and factors are rational. Its rank remains6; zeros added by padding do not claim strict positive definiteness. The normalized matrix is exactly the congruence from Section2, with anchor coordinate s and ordinary Y coordinates, not the physical matrix silently renamed.

Use the unified normalized first/star vectors

    p_bar=(1/2,p,zero padding),
    v_bar=(u,v,zero padding).

The PHYSICAL retained values are

    m=kappa,
    T=kappa*(K²+Kd+d²u),
    w_i=d*kappa*p_bar_i,
    q_i=d*kappa*(K*p_bar_i+d*v_bar_i),
    Z=d²*kappa*the corresponding old(s,Y) second block.      (23)

All padded w,q and Gram rows/columns are zero in this WITNESS. The original padded MODEL flows still have the full[0,d] interval.

## 6. Every physical candidate row, cap and kernel holds

The explicit reciprocal bounds are

    m-1/C=d/(2CD)>0,       1/K-m=d/(2KD)>0.                 (24)

The mandatory GLOBAL cap is

    (K+C)-T-KCm=kappa*d²*(1/2-u)=11kappa*d²/160>0.           (25)

For a y leaf the four PHYSICAL interval rows(8) are kappa*d² times

    v_i, p_i-v_i, 1/2-v_i, 1/2-p_i+v_i,                    (26)

all nonnegative from the displayed rational data. For the anchor a=s their four products are kappa*d² times(u,1/2-u,1/2-u,u). A zero padded leaf has interval slacks(0,0,kappa*d²/2,kappa*d²/2). This scaling follows because the physical leaf is d times its normalized value while F-K=d*s; normalized interval rows instead scale as kappa*d.

Every physical y-y pair row(9) is kappa*d² times an actual indicator-pair literal product from(20), including diagonals. The anchor-y pair rows are kappa*d² times the four old scalar/y products. Anchor-diagonal products are kappa*d² times(u,1/2-u,1/2-u,u), so Z_aa=d²*kappa*u<d*w_a=d²*kappa/2, as a continuous diagonal should allow. Pair rows involving a zero padded leaf reduce to zeros and nonnegative d²*kappa*p_bar_j or d²*kappa*(1-p_bar_j); two padded leaves give only d²*kappa in the double-complement row. Thus EVERY diagonal/complement/pair row is on the same M_phys and passes. Normalized pair rows scale only as kappa, by the explicit congruence.

The physical kernel pulls back through(21) to

    F-H-f_a-sum f_y-sum f_pad
      = d*(2-sum Y).

Its entire Gram row is zero by(19)-(20), so ALL n+2 equations in(10) hold, including scalar, active leaf and padded columns. No mere mean-link substitution is used. Positive scaling and congruence prove PSD. Equations(24)-(26) and the literal pair argument cover every stated affine candidate constraint; no numerical solver, old program or old feasibility verdict is required.

## 7. All native entries and the strict gap

Map the candidate by(6). For every non-slack active role,

    X2i=Bd*kappa*p_bar_i,
    X1i=d*kappa*((K-B)*p_bar_i+d*v_bar_i),                   (27)

and for slack,

    X2h=BH*kappa,       X1h=H-BH*kappa.                      (28)

Padding is zero in both native rows. Since B<=K<D and p_bar,v_bar>=0, all entries are nonnegative, including B=K. Every non-slack column mean q_i lies in[0,d], either from(8)-(9) or from p<=1,0<=v<=min(p,1/2) and D=K+d/2. The row2 sum is B because sum p_bar=5/2 and D=H+(5/2)d; slack flow is H. Its total lies in the required interval, as

    T-K=kappa*d*(K/2+d*u)>0,
    C-T=kappa*d*(K/2+d*(1/2-u))>0.                          (29)

Thus both original row/total mean bounds hold. Mean feasibility alone would not prove SDP membership; the full matrix and every row were already proved in Section6.

Under the raw fixed data, E Q_old=u-7/16=-1/160 and E(sY1)=v1=0. Therefore

    integral Q d lambda=-1/(160D).                          (30)

The native row(15) has feasible-point residual

    -d²/(10D),

and its polynomial-cost version(18) has residual

    -Delta,       Delta=BHd²/(10D)>0.                        (31)

Its feasible value is b_poly-Delta, while the TRUE native optimum is b_poly from the actual source attainers. This is a strict ACTUAL native projection gap: (18) uses only individual native entries and excludes EVERY physical law/auxiliary completion of this target. No hidden-matrix mismatch, restricted binary face or unavailable higher moment substitutes for separation.

At H=B=d=1,n=6, K=3,D=7/2,E=316,b_poly=143 and Delta=1/35. The native matrix/cost reduce exactly to the frozen single-example data. This identity can be checked by reading its JSON, without executing its frozen constructor. The single example's review status is not a premise; every factor, interval, native row and source-domain argument is reconstructed here.

## 8. Boundary scope and exact encoding

B=K is INCLUDED. The endpoint attainer has row1=0 and all other formulas stay finite; no strict first-row positivity is assumed. Arbitrarily small positive B,H,d are allowed with their exact rational spellings; no epsilon floor is used. H=0 is EXCLUDED because m is no longer observable from the zero slack native entry; multiplying by BH would give a trivial row. This proof makes no H=0 inference. d=0 and B=0 are also outside the family; d defines the normalization and B is the original positive row. n<6 has no asserted witness or minimality conclusion. No zero total occurs because F>=K>=B>0.

The family point/row proof is uniform, not a finite-fixture claim. A new exact constructor can emit full actual native bounds, M_phys, normalized congruence for checking, seven factors, every scalar/kernel/native output, C_poly/b_poly and physical attainers using O(n²) rational operations/entries; all matrices are constant-width transformations of the fixed7-by-7 data. There are2n²+6n+3 physical scalar rows, n+2 kernel rows,7(n+2) factor-vector entries,2(n+1) native entries and the same number of dense cut entries. A literal verifier checks the full factor products in O(n²) arithmetic for seven factors, plus O(n²) scalar/kernel work. Complete dense maps, dimensions and row labels/indices are charged, not hidden inside the constant old core.

Let L charge EVERY supplied parameter/numeric-string byte, dimensions/indices and the actual native model arrays. If n is supplied compressed as an integer, construction/output costs are polynomial in L+n, not merely log n; the native output dimension is explicit. Every transformed entry has a fixed-degree rational expression with denominator D and the fixed old denominators. Polynomial cut coefficients have degree<=2 and right side degree3. Their numerator/denominator heights, any positive common denominator for an integer row, and all gap/source outputs have polynomial bit length in the full raw input and dimension. Tiny positive D,B,H,d can affect numerical magnitudes but their encoded bits are charged. No unknown solver output, generic tolerance, optimizer or arbitrary rational-target feasible-lift denominator is assumed.

The gap in(31) is positive but not uniformly bounded away from zero under scaling or fixed row normalization. No normalized efficacy, maximal gap, candidate optimum, best denominator clearing, minimal dimension, exact-SDP algorithm, solver benefit or general polynomial-lift barrier is claimed. This model already has the finite-curve benchmark noted in Section1. The remedy is the explicit valid native cut family, not a proof that appending it makes the candidate exact.

## 9. Exact linear-time separation over all ordered distinct triples

For every ordered triple of distinct non-slack indices(i,j,k), put those three columns in roles(y1,y4,y5) in(17). The proof needs only their combined normalized count<=2+s; all other flows are nonnegative. Thus EVERY such row is valid on the whole physical native hull. Fix one allowed model and let a query X be ANY rational2-by-(n+1) array, including signed/infeasible entries. No moment completion or feasibility assumption is needed to evaluate a row.

Define the common query base and role scores

    b(X)=16BH*sum_all_entries X + E*X2h-BH(32K+47d),
    S1(l)=128BH*(X1l+X2l)-H(128K+16d)*X2l,
    S4(l)=24BH*(X1l+X2l)-H(24K+15d)*X2l,
    S5(l)=15BH*(X1l+X2l)-H(15K+15d)*X2l.                   (32)

The EXACT row residual for(i,j,k) is b(X)+S1(i)+S4(j)+S5(k). Therefore separation of this fixed finite row family is minimum assignment of three roles to distinct indices. It is NOT arbitrary-normal native-hull separation or a general optimization oracle.

For each role retain its THREE cheapest DISTINCT indices, ordered by(score,index), with smaller index breaking ties. Compute the lists in one scan: insert a new(score,index) into the ordered list of at most three current entries and keep the best three of at most four. Each input index is scanned once per role, so equal scores do not collapse distinct indices. No global sort or vertex enumeration is needed.

Some optimal triple is contained in these lists. To prove this, take an optimal triple. If one chosen index is outside that role's three cheapest, at most two of the three cheaper indices are occupied by the other roles. Replace it by an unused one without increasing cost. Repairing another role does not change the already repaired roles, so all three can be repaired. For the exact stable tie contract, choose the lexicographically first globally minimum ordered triple. If one role were outside its top three, the unused replacement has a smaller(score,index) key. A strictly lower score contradicts optimality; an equal score has a smaller index, and only that coordinate changes, contradicting lexicographic minimality. Thus the globally lexicographically first minimum itself is among the lists.

Enumerate at most27 combinations of the three retained lists, reject repeated indices, and choose minimum(sum score,i,j,k). A valid distinct combination exists since each list has three distinct indices. Adding b(X) gives the exact minimum residual over ALL n(n-1)(n-2) ordered distinct triples, with the stated stable global tie rule. A negative residual returns a concrete violated valid native row. A nonnegative residual certifies ONLY that the query satisfies this row family; it is NOT a native membership or SDP-exactness certificate. The row is not efficacy-normalized.

The routine uses O(n) rational operations/comparisons after reading the full query, plus constant27 candidate evaluations. It can emit one dense winning native coefficient array in O(n) additional arithmetic/output entries, or the three-index descriptor. It does not call the O(n²) witness/Gram constructor. Top-three lists need only constant many rational words; storing the parsed query and dense returned row costs O(n). All input numeric-string bytes, n/index bits, signed query entries, model parameters, residual and dense output are charged. Score expressions have fixed rational degree in model/query entries; a sum of n query rationals and exact comparisons have bit lengths polynomial in the FULL parameter-plus-query encoding and explicit dimension. Hence exact bit work/output are polynomial, without a floating tolerance, unknown optimizer denominator or unit-cost rational assumption.

The top-three/at-most-two-exclusions mechanism and stable index ties are established antecedents, used explicitly by accepted R4 pricing (general-cardinality-anchor/note.md Section5 and its exact receipt) and the earlier R14 role-pricing lineage identified by root. No generic role-assignment algorithm or new pricing complexity principle is claimed. The current content is the correct NATIVE score decomposition, uniform coefficients, complete signed-query/tie contract and actual exact separation API for this family. The original uniform proof preceded its initial constructor; this separate pricing proof precedes pricing implementation/execution. Fresh whole reviews must include BOTH stages and their actual tests.

## 10. Prior credit, source status and review contract

The fixed old R4 physical/pseudomoment vectors, true7/16 attainer,69/160 square and Q_old row are accepted prior at their exact source pins. Positive projective measure changes, scalar moments, physical fiber vertices, finite disjunction and existing support oracles are established mechanisms. The successful tilted Q validity and single native gap have a separately frozen prior author package under its own reviews. This generalization is a parameter-scaled/padded technical cut/witness extension, zero automatic new groups; it does not count that earlier numerical gap twice as a discovery or inherit its votes.

The accepted fixed-image receipt's saved attaining_compact_model_values is an EPIGRAPH assignment (observed u65/112, auxiliary square7/16,surplus1/7), not the current literal69/160 pseudomoment or a compact minimizer. The accepted first/last-band receipt preserves its separate expanded-input framing provenance; that exactness theorem is compatible with this middle-band gap. All historical qualifications and exact versions must be pinned, with no silent transfer of hidden pairs, benchmark labels or live packing versions. The current proof does not rely on any of those unused benchmark fields.

Root proposed the family and discussed/cross-checked the expansion as a coauthor with zero OTHER votes. The author/prior/admin likewise supply zero; no helper/child is assigned. All old owners/current reviews are immutable. Every new mkdir/write/scratch/output/seal must assert this exact canonical owner first. No original frozen scientific program, network, solver, install, project-wide verification, CI or commit is used. The entire standalone proof/new code/literal certificates/independent verifier/source/bit/history/commands/seal needs THREE fresh OTHER ENTIRE reviews before promotion. General full-native-X polynomial liftability remains open.
