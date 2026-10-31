# JC02 global pricing: independent derivation and supported reflection extension

Role: derivation contributor, not final independent reviewer. Scope: global canonical/reflected path pricing, exact PLQ attribution, arithmetic and representation contracts, and substantial improvements. Only this topic packet is written. No solver or timing work was performed.

## Mathematical input and authority

Let G=(V,E) be a simple undirected carrier graph on n physical source variables z_v in [0,1]. A rational linear functional L is given on 1, z_v, z_v^2 and z_u z_v for edges. Write m_v=L[z_v], Q_v=L[z_v^2], Q_uv=L[z_u z_v]. Require L[1]=1 and, for every node and edge,

- [[1,m_v],[m_v,Q_v]] is PSD and Q_v<=m_v;
- [[1,m_u,m_v],[m_u,Q_u,Q_uv],[m_v,Q_uv,Q_v]] is PSD;
- Q_uv, m_u-Q_uv, m_v-Q_uv, 1-m_u-m_v+Q_uv are nonnegative.

These are exact rational tests, including all principal minors for the constant-size PSD blocks, in O(n+|E|) operations. They imply 0<=m_v<=1 and 0<=Q_v<=m_v. They do not prove L is a joint moment law. There need be no dense matrix completion.

The strong version additionally promises one shared extension to all quadratic products such that its restriction to each triple is an exact compact graph moment law on [0,1]^3. Different triples may have different laws, but all agree on the same shared m,Q. For n<3 require the corresponding one-/two-variable law. Verifying that existential promise is outside the claimed pricing cost. Dense PSD alone does not supply it.

For the fan

h(a,b,g,d,e)=a^2+b^2+g^2+d^2+e^2-2ab-2bg-2gd-2de+2ag+2bd+2ge,

consider every ordered path (i,b,d,j) with four distinct PHYSICAL vertices and its three edges in E. For scales alpha,x,g,y,eta>=0, choose independently each slot literal ell_v in {z_v,1-z_v}; the family row is

h(alpha ell_i,x ell_b,g,y ell_d,eta ell_j)>=0.

The validity of h for nonnegative arguments must be supplied by the elementary fan identities in the main report. The global theorem below concerns detecting negative L evaluations in this family. It is not full convex-hull separation, norm-optimal violation or membership/recovery in the entire moment hull. On a true moment law every family row has nonnegative expectation. On an arbitrary relaxation query a negative evaluation yields a valid separating row after exact recovery/export.

The frozen source proves the canonical (unreflected slots) global theorem. The complete role-reflection extensions below are newly derived here and require the fresh complete reviews; they are not attributed to the old source acceptance.

## Literal transform formulas and preserved local hypotheses

Write ell_v^epsilon=c_epsilon+s_epsilon z_v with (c_0,s_0)=(0,1) and (c_1,s_1)=(1,-1). Then

M_v^epsilon=c_epsilon+s_epsilon m_v,
D_v^epsilon=c_epsilon^2+2c_epsilon s_epsilon m_v+s_epsilon^2 Q_v,
P_uv^{epsilon delta}=c_epsilon c_delta+c_epsilon s_delta m_v+s_epsilon c_delta m_u+s_epsilon s_delta Q_uv.

For u=v, replace Q_uv by Q_v. Thus mixed literals of a single variable use L[z_v(1-z_v)]=m_v-Q_v; all needed moments are already present. For different physical variables the edge 3x3 matrix of (1,ell_u,ell_v) is an affine congruence of the source edge block and hence PSD. The four pair RLT values merely permute under reflections. A node reflection has D_v^1=1-2m_v+Q_v<=1-m_v=M_v^1, and its 2x2 block is a congruence too. These facts apply to either endpoint literal independently of the middle literal; no dense carrier is introduced.

For a same-physical-variable pair, the affine image (1,ell_v^epsilon,ell_v^delta) of the node PSD block supplies its PSD block; m_v-Q_v>=0 supplies the only extra mixed product. The one-variable compact law implied by m_v^2<=Q_v<=m_v is enough for all its literal products.

## Why g=0 cannot be negative, including conflicting repeated literals

For global pricing temporarily allow endpoint physical repetitions while keeping the two physical middle vertices b!=d. The identity

h(a,b,0,d,e)=(a-b)^2+(d-e)^2+2bd

holds formally. Each square uses either one node block or one edge block, possibly after separate literal transforms; its L evaluation is nonnegative by PSD. The last term is 2xy L[ell_b ell_d]>=0 by the middle edge RLT conditions. Therefore g=0 cannot yield negative evaluation even when a repeated physical endpoint uses the opposite literal to another role. Every violation has g>0 and homogeneity permits g=1.

The same identity proves the physical square coefficients of the repeated-role row are nonnegative. After collecting a physical variable, the diagonal coefficient contributed by each square is the square of that variable's signed linear coefficient. The 2bd term has no diagonal term because the two middle physical vertices are distinct. Terms involving g are affine in physical variables. This is an explicit proof for conflicting literal repetitions; the source's unreflected statement alone would not justify the extension.

Consequently these repeated-role rows are still valid with upward physical square epigraph slack. This row-validity observation does not make the GLOBAL PRICING theorem an epigraph theorem: its analytical hypotheses and compact literal bounds remain the conditions above.

## Endpoint elimination and finite normalization

Fix middle literal r=(v,epsilon), D_r>0. Let A_r be a nonempty permitted endpoint list of literal labels (i,delta). For each endpoint s with D_s>0, the part depending on its scale alpha is

D_s alpha^2+2(M_s-t P_sr)alpha,

so its exact minimum is -(t P_sr-M_s)_+^2/D_s, attained at alpha=(t P_sr-M_s)_+/D_s. Define

E_r(t)=max(0,max_{s in A_r,D_s>0}(t P_sr-M_s)/sqrt(D_s)),
f_r(t)=D_r t^2-2M_r t-E_r(t)^2.

A zero line is retained with an actual legal endpoint identifier, even when every endpoint square vanishes. If D_s=0, node PSD forces M_s=0 and pair PSD forces P_sr=0; that endpoint contributes zero and is omitted from divisions. If a middle literal has D_r=0, it contributes nothing and its coupling to the other middle literal is zero; the other f is >=-1, so the full value is nonnegative. Skip such middle literals.

For one positive-square endpoint define

g_s(t)=D_r t^2-2M_r t-(tP_sr-M_s)_+^2/D_s,

g_0(t)=D_r t^2-2M_r t.

Then f_r=min_s g_s and 1+g_s(t)=min_{alpha>=0}L[(t ell_r-1-alpha ell_s)^2]>=0, so f_r>=-1. Every g_s has a rational clipping threshold M_s/P_sr if P_sr>0. On the active tail its coefficients are

A_s=D_r-P_sr^2/D_s>=0,
B_s=-2M_r+2P_sr M_s/D_s,
C_s=-M_s^2/D_s.

If A_s=0, the edge PSD Gram relation ell_r=(P_sr/D_s)ell_s in the Gram space forces M_r=P_sr M_s/D_s, hence B_s=0. The tail is constant, not a decreasing affine tail. If P_sr=0 the clipped branch never matters because M_s>=0. The same conclusions hold for opposite literals on the same physical variable using the node Gram space.

Compute the minimum of each rational quadratic branch over its rational interval by testing its finite endpoints and its rational vertex when A>0 and the vertex belongs to the interval; a constant tail uses its finite left endpoint. Include g_0. Taking the best of O(|A_r|+1) candidates gives a rational global minimizer t_r and its rational value, because min_t min_s g_s=min_s min_t g_s. No envelope is needed for this preliminary step.

Moreover t_r>0 for every retained middle literal: compactness gives M_r>=D_r>0, f_r(0)=0, whereas f_r(M_r/D_r)<=-M_r^2/D_r<0. Thus the rational compact working interval [0,t_r] is nondegenerate, as required by the exact PLQ source.

For middle literals r=(b,epsilon), w=(d,delta), let c=2P_rw>=0. Endpoint independence gives the exact enlarged-family minimum

min_{x,y>=0} [1+f_r(x)+f_w(y)+cxy].

For x>t_r, replace x by t_r: f_r does not increase because t_r is a global minimizer, and cxy decreases. Do likewise for y. Hence a minimizer exists on the rational rectangle [0,t_r]x[0,t_w]. This argument does not assume either f is globally convex or monotone and includes flat tails.

## PLQ construction, exact source contract and recovery

Sort the O(|A_r|+1) normalized endpoint lines by slope, deleting dominated equal-slope lines and using deterministic endpoint-label ties. A monotone upper-envelope stack yields E_r. Intersections of two nonparallel normalized lines lie in Q(sqrt(D_s D_t)); zero-line crossings are rational. Each original knot therefore has a quadratic-algebraic representation with polynomial-size rational data. Equal-slope rational-square and concurrent-event degeneracies use exact comparison and grouping. Lines active only at a single point can be omitted; continuity preserves the value.

On each active line f_r has the rational quadratic coefficients (A_s,B_s,C_s) above, with A_s>=0. The zero line has (D_r,-2M_r,0). At a positive-envelope switch,

f'_right-f'_left=-2 E_r (E'_right-E'_left)<0;

a zero-envelope switch is C1, since E_r=0. Coalesce identical neighboring polynomial pieces. Thus f_r restricted to [0,t_r] is continuous rational-carrier PLQ with concave kinks and original quadratic-algebraic knots.

Put phi_r(s)=f_r(t_r s), 0<=s<=1. Its coefficients (A t_r^2,B t_r,C) are rational; its knots are the original knots divided by positive rational t_r; concave derivative jumps retain their sign. This exactly meets the independent univariate class-Q hypotheses of Del Pia–Khajavirad, *Treewidth and the complexity of box-constrained quadratic programs*, Section 2.2, Lemmas 16–18 (local primary stored PDF/fulltext). Lemma 17 supplies a linear exact original-contact sweep; Lemma 18 with nonzero rational coupling t_r yields

F_r(p)=min_{0<=s<=1}[phi_r(s)+t_r p s]
      =min_{0<=t<=t_r}[f_r(t)+pt].

Restrict to p>=0 and reverse its ordered list if necessary. Gardiner–Lucet's PLQ convex-envelope algorithm is the real-arithmetic antecedent. Its stack count alone does not prove this exact representation bound; Del Pia–Khajavirad supplies the required exact original-carrier invariant. These are antecedents, not new JC02 lemmas.

For explanatory completeness, the invariant stores each surviving contact piece by its ORIGINAL rational quadratic arc index, with endpoints and bridges recorded separately. The incoming arc is compared to prior contacts; failed contacts and their bridge are popped. A replacement bridge comes from a common tangent of two original parabolas, a tangent from an ORIGINAL knot to an original parabola, or the line through original knots. A truncated surviving contact does not create a new carrier or a new point primitive. Its interior endpoint, even if temporarily generated, contacts its original parabola and is treated by that original tangency. Temporary endpoints involve at most two nested square roots of bounded-degree rational expressions. Each contact is created/popped O(1) times. Do not recursively feed a generated bridge's radical coefficients into a new bridge construction.

The final value-function open arcs have rational coefficients. On a positive-curvature arc At^2+Bt+C,

F_r(p)=C-(B+p)^2/(4A), t=-(B+p)/(2A).

A domain endpoint t0 contributes f_r(t0)+p t0, with rational t0=0 or t_r. No strict downward kink can be an interior affine-support contact: its necessary slope inequalities f'_left<=s<=f'_right are inconsistent. C1 zero switches are rational. Linear contact pieces create isolated price events. Every final price breakpoint separates distinct rational polynomials, so it has a fresh rational polynomial equation of degree at most two; identify the correct root using the temporary contact record, then discard nested temporary expressions. This is the exact anti-degree-growth rule, not merely an assertion that the final envelope has few pieces.

Minima over f_r and its lower convex envelope have equal affine support values. At a bridge-price tie, select an actual ORIGINAL contact endpoint, never an arbitrary interior bridge point; an interior point may fail to attain the original f_r objective. This produces a genuine endpoint literal and scale.

If c=0, the middle minimum is the rational number 1+min f_r+min f_w. Otherwise merge ordered pieces of f_r(x) and F_w(cx) over [0,t_r]. Each merged cell carries a rational quadratic. Check its closed endpoints and, only for positive curvature, its rational stationary vertex if contained in the cell. Linear/constant/concave pieces need only endpoints. Group concurrent boundaries and include isolated domain endpoints. Continuity makes either adjacent polynomial value valid at ties. There are O(|A_r|+|A_w|+1) merged cells.

A negative algebraic candidate identifies four literal labels and actual negative scales. Freeze these labels and invoke the rational fixed-embedding simplex stationary-support repricer (31 nonempty supports; bordered systems of order<=6). Its separate minimal-support argument must cover singular/flat faces. It returns rational scales and negative exact rational evaluation, with no approximation of algebraic scales and no new indices. g must remain positive by the g=0 proof. Expanding the fixed reflected row uses only source means, four square carriers and the three path-product carriers; the reflected products expand affinely in those same coordinates. Rational output size is polynomial in input bit length.

## Complete distinct-physical-path theorems, including all role reflections

Define T(G)=n+sum_v deg(v)^2+|E| log(n+1).

### Strong promise: O(T(G)) operations for all 16 role reflections

For each physical middle vertex v and each of its two literals, preprocess f_(v,epsilon),F_(v,epsilon) with endpoint list

A_(v,epsilon)={(i,delta): i in {v} union N(v), delta in {0,1}}.

Thus there are two records per physical vertex and at most 2(deg(v)+1) endpoint labels per record. All pair data needed, including self opposite literals, are already available as proved above. Scan each physical middle edge and its four middle-literal combinations. The endpoint lists allow the endpoint reflection choices to be minimized independently; no four-role reflection enumeration is needed beyond these bounded factors.

Every enlarged candidate row is box-valid. If its four role labels involve at most THREE physical variables, it is a quadratic polynomial in those physical variables whose evaluation is the expectation under their promised shared exact triple law (or one-/two-variable restriction). Therefore its value cannot be negative, even when the same variable appears with both literals. Every negative row recovered by the kernel consequently has four distinct PHYSICAL vertices. Conversely every distinct path, every choice of its four literals, and every nonnegative scale vector belongs to one enlarged kernel problem. Thus the kernel is complete for the full reflected family under the exact-triple promise.

Preprocessing is O(n+|E| log(n+1)) operations and O(n+|E|) words. The middle scans cost O(sum_{bd in E}(deg(b)+deg(d)+1))=O(sum_v deg(v)^2+|E|), with only constant factors for literal duplication. This proves O(T(G)) arithmetic/comparison/fixed-degree-algebraic operations and O(n+|E|) additional words. Dense graphs yield O(n^3) operations. The exact-triple promise check is expressly excluded.

This derivation is stronger than the frozen canonical source. It does NOT assume a single global reflection can realize arbitrary independently selected endpoint literals; it instead checks all needed local literal moments and uses the physical triple promise to rule out repeated-physical negative rows. That distinction is essential.

### Local checked input: O(T(G) log^3(n+1)) operations for all 16 reflections

Label PHYSICAL vertices by distinct binary strings of length L=ceil(log2(max(2,n))). Every four distinct labels are separated by at most three bit positions: begin with one class and repeatedly choose a bit distinguishing a pair still in a common class; each step increases the number of classes until four classes exist. Enumerate subsets of at most three positions, giving O(log^3(n+1)) colorings with at most eight colors.

For each coloring enumerate ordered choices of four distinct role colors. Restrict b,d to their two middle colors, use endpoints only from the corresponding endpoint colors, and skip empty endpoint lists. Physical role colors force four distinct physical indices. Canonical source pricing now applies to the restricted lists.

A particularly transparent proof for all-reflections completeness is to enumerate the 16 reflection patterns for these four distinct color roles. Reflect EVERY vertex of each chosen role color by its role bit; reflect other colors arbitrarily (for example not at all). This is one globally consistent affine reflection map on G, so the checked compact node/edge conditions are preserved by congruence and RLT permutation. Run the canonical kernel on that transformed query. The resulting selected path uses exactly the intended four role reflections. Conversely every reflected distinct physical path is separated in one of the distinguishing colorings and its matching role/color/reflection pass. This proof needs no claim about conflicting repeated-role reflections because color classes are disjoint.

An equivalent cheaper constant-factor organization duplicates endpoint literals and middle literals as in the strong theorem within the color-restricted lists. The same local formulas justify it; one can avoid 16 separate transformed-query passes. This changes constants only. The simple color-consistent proof is sufficient for the stated asymptotic bound and easier to audit.

Process colorings and role-color/reflection choices sequentially, reusing memory and computing transformed moments on the fly from source records. At most 8*7*6*5 ordered role-color choices and 16 reflection patterns are hidden constants, which can be large. Each pass costs O(T(G)); storage remains O(n+|E|). For n<4 return no violation after input checks. The result is a complete reflected family separator on checked local compact input with O(T(G) log^3(n+1)) operations.

## Exact operation, bit, storage and output contracts

An operation means rational arithmetic/comparison or exact extraction/comparison of roots of rational polynomials of universal bounded degree. No arbitrary many-radical-sum oracle is assumed. Individual transformed moment records use a constant number of source rational operations. Primitive line records have one square-root normalization; original knots are quadratic algebraic; temporary PLQ contacts use bounded nested depth recomputed from original primitives. Final F breakpoints and merged-cell endpoints again have fresh quadratic defining equations. Every rational polynomial coefficient arises from a constant number of rational input records. Rational fixed-embedding recovery uses bounded-dimensional linear algebra.

Thus polynomial input bit length implies polynomial bit lengths for all rational/algebraic records, polynomial total bit work for the polynomial number of graph/PLQ operations, and polynomial output length. The conservative global theorem is NOT a cubic bit-time theorem, nor an upgrade to a claimed elementary-rational-operation count for a complete implementation. The literature's exact local rational accounting does not alone certify every global comparison implementation. O(n+|E|) words means rational/algebraic records, not linear bits. Supplied dense input storage is not extra working storage; unused nonedges need not be scanned. The output is one violated rational sparse row, not all infinitely many scaled rows.

## Substantial-improvement disposition

- ADOPT: all-role reflections for fixed embeddings and the colored complete global oracle, with the explicit color-consistent congruence proof. This enlarges useful discovery at constant asymptotic cost and no new carriers.
- ADOPT: all-role reflections for the strong exact-triple O(T) oracle, with literal-labeled endpoint preprocessing and the physical-triple repetition argument. This is a supported mathematical strengthening; its large practical infrastructure cost remains separate.
- ADOPT: duplicate literal endpoint/middle records to share computations rather than rerun every reflection pass; same method and proof, smaller constant work. A first practical bounded port can choose only a few orientations.
- ADOPT: use rational minimizer compactification before PLQ construction; it resolves flat tails and removes unbounded-domain implementation cases.
- DOMINATED for few proposed embeddings: global PLQ by exact 31-support rational repricing. The latter is complete at the fixed embedding on arbitrary rational degree-two query data, including epigraph points; it needs no compact PSD/RLT admission. Path discovery remains bounded.
- DEFERRED: full production global PLQ stack, pending evidence of useful candidate reach and of misses/cost in bounded pricing. The theorem is a workload bound, not a measured speed result; exact radical/contact software is substantial.
- OPEN/outside established theorem: arbitrary epigraph query global pricing with the same cost; compact literal caps and exact-triple graph-law promises cannot be replaced by observed square slack. Individual row validity remains true because square coefficients are nonnegative.
- DEFERRED: norm-optimal row selection over all paths/scales. The g=1 normalization decides sign only; optimizing an export norm changes the coupled objective and has no supported cheaper algorithm here. Validity and fixed-U/bounded repricing need no such theorem.
- DEFERRED: complete box-quadratic hull separation or arbitrary copositive families. These are larger problems; no supported speed mechanism or required proof follows from this fan method.
- ADOPT practical contract: fixed/modest U and bounded fixed-embedding proposals, followed by independent exact repricing and directed finite-range export; reject excessive bit work/conditioning. This avoids building global discovery before a reachable nonredundant source class is shown.
- DOMINATED on a pure-binary physical tree with its pair marginal hull already represented: every box-valid retained path row. This is a separate classical marginal-gluing fact, not a numerical absence of violations on one example.

No unresolved mathematical objection was found to the two reflected extensions above. They must be assessed by the independent complete final reviews; this author derivation is not a final review receipt. Practical speed remains an unmeasured hypothesis.

## Read sources and exact identities

Read complete current global note, mandatory exact-source addendum, source notes AGENTS, primary Del Pia–Khajavirad Section 2.2/2.4 and metadata. Their hashes are to be captured by the packet's shared source manifest; this file does not substitute notes HEAD for untracked contents. Primary exact-source PDF full SHA256 from stored metadata: bcf59499917e40562ebecd00c7cee4ee966abe058054ce5f0662822079d99169 (must be checked against actual bytes by packet owner).
