<!-- page 1 -->

Mathematical Programming 45 (1989) 139-172 North-Holland 

139 

## **THE BOOLEAN QUADRIC POLYTOPE: SOME CHARACTERISTICS, FACETS AND RELATIVES** 

## Manfred **PADBERG** 

_Stern School of Business, New York University, Washington Square, New York, NY 10003, USA_ 

Dedicato ad Alan Hoffman in ammirazione per l'uomo e le sue opere. 

Received 8 March 1988 

Revised manuscript received 28 March 1988 

We study unconstrained quadratic zero-one programming problems having n variables from a polyhedral point of view by considering the Boolean quadric polytope QP" in _n(n+l)/2_ dimensions that results from the linearization of the quadratic form. We show that Qpn has a diameter of one, descriptively identify three families of facets of Qpn and show that Qpn is symmetric in the sense that all facets of QPn can be obtained from those that contain the origin by way of a mapping. The naive linear programming relaxation QP]'p of QP" is shown to possess the Trubin-property and its extreme points are shown to be {0, ½, l}-valued. Furthermore, O(n 3) facet-defining inequalities of QP" suffice to cut off all fractional vertices of QP~_p, whereas the family of facets described by us has at least 0(3") members. The problem is also studied for sparse quadratic forms (i.e. when several or many coefficients are zero) and conditions are given for the previous results to carry over to this case, Polynomially solvable problem instances are discussed and it is shown that the known polynomiality result for the maximization of nonnegative quadratic forms can be obtained by simply rounding the solution to the linear programming relaxation. In the case that the graph induced by the nonzero coefficients of the quadratic form is series-parallel, a complete linear description of the associated Boolean quadric polytope is given. The relationship of the Boolean quadric polytope associated to sparse quadratic forms with the vertex-packing polytope is discussed as well. 

_Key words:_ Unconstrained zero-one quadratic programming, polyhedral combinatorics, facets, polytopes, vertex-packing, series-parallel graphs, polynomial solvability. 

### 1. **Introduction** 

We consider the unconstrained quadratic zero-one program in n variables 



where c 1 is a (rational) vector of length n and Q~ is a (rational) matrix of size n x n. Observing that x~ = xi for xi c {0, 1}, one can always bring (1) into the form 

|max{cx +_xTOxlx C_{0, 1}"},<br>(2)|
|---|



Partial support under NSF Grant Nos. DMS-8508955 and ECS-8615438 and ONR Grant No. R&T41663.

<!-- page 2 -->

140 

_M. Padberg / The Boolean quadric polytope_ 

where c = (cl, • •., cn) is a vector of length n and Q is a n × n upper-triangular matrix with zero-diagonal, see e.g. Fortet (1959 and 1960), Hammer and Rosenberg (1964), Hammer (1965). If _Q=O,_ then problem (2) is trivially solvable. Hence we can assume that Q ~ 0. 

To "linearize" the quadratic terms _x~xj_ we introduce new variables 



that are zero-one valued and satisfy the following sets of contraints: 

_x~+xj_ -y~ ~< 1, (4) 







x~ integer, _y~:_ integer, (8) 

for all **1 ~ i <j-<** n; see Padberg (1978). Similar linearization "tricks" are well-known from the literature; see Fortet (1959 and 1960), Lawler (1963), Balas (1964) and others, see e.g. Hansen (1979) for a survey. They apply to higher-order polynomials in the variables xl,..., xn as well, but here we restrict ourselves to the special case of a quadratic function. 

Problem (1) thus becomes the following linear program in zero-one variables: 



which we study in this paper from a polyhedral point of view. 

Other recent approaches to unconstrained quadratic zero-one programming include works by Hammer, Hansen and Simeone (1984), Williams (1985), Barahona, Jfinger and Reinelt (1987), Conforti, Rao and Sassano (1987) and Balas and Mazzola (1984) who study the more general case of higher-order polynomials in n zero-one variables. With the exception of the papers by Barahona et al. who show that (1) is equivalent to a _maximum-cut_ problem and use polyhedral methods to attack the latter problem, we are not aware of any attempt to solve (1) directly by polyhedral methods. Conforti et al. address a related problem, the equipartition problem, by polyhedral methods. 

It is well known that (2) is NP-hard in general. However, in the special case in which Q is a non-negative matrix and c is arbitrary the problem is solvable in polynomial time, see Balinski (1970b), Rhys (1970), Picard and Ratliff (1975), Hansen (1979). 

To analyze (QP) we associate to our problem a complete graph K, = (V, E) with n vertices and m = _n(n-_ 1)/2 edges. Every vertex ic V corresponds to a variable xl and every edge e = (i, j) to a variable Ye or yo; we use a single or a double index whenever desirable to index an edge e = (i, j).

<!-- page 3 -->

141 

_M. Padberg / The Boolean quadric polytope_ 

Clearly, the a priori disadvantage of the linearization (QP) of problem (1) lies in the introduction of the _n(n -_ 1)/2 "new" variables. However, neither the number of constraints nor the number of variables worry us, see e.g. Padberg and Rinaldi (1987) for the "implicit" treatment of huge constraints sets in millions of variables in the context of symmetric travelling salesman problems. Also, whenever qo = 0 for some _i<j,_ then an edge e = (i, j) need not to be considered and we can work on a _sparse_ subgraph of K~. Indeed, this latter observation will permit us to characterize several instances of (QP) where (1) is solvable in polynomial time. 

# **2. The polytopes QP" and QP[p** 

Since we are dealing with the Boolean quadratic form (2), we denote the convex hull of solutions to (4),..., (8), 



the _Boolean quadrie_ polytope and 

QP[p = {(x, _y) ~ Rn~"+'~/21(x , y)_ satisfies (4),..., (7)} (10) 

the _linear relaxation_ of QPn. We simply write (x, y) rather than (x, y)T for notational convenience and we assume throughout the paper that n >~ 2. 

**Proposition** 1. _If_ (x, y) ~ QP[p, _then 0<~ x~ <~ 1 and y~ <~ 1 for all 1 <~ i < j <~ n._ 

**Proof.** Trivial. 

It follows that Qpn and QP[p are _bounded_ polyhedra, i.e. they are "polytopes" as designated by their definitions and clearly, Qpn has exactly 2 n vertices while QP[p has in general many more vertices. 

**Proposition** 2. Qpn _and_ QPLP _are full-dimensional, i.e._ dim QP" =dimQP[p= _n(n+l)/2._ 

**Proof.** Trivial. 

It follows that each facet-defining inequality is unique up to multiplication by a positive scalar. We denote by ui the n-vector having all components zero except the i-th one which equals 1, and by v~ the _n(n -_ 1)/2-vector having all components zero except the (i,j)-th one which equals 1; we assume the natural order 12, 13,..., 1 n, 23,... for the indexing of the vectors v and y. Furthermore, positions (i, j) and (L i) are considered identical under this indexing.

<!-- page 4 -->

_M. Padberg / The Boolean quadric polytope_ 

142 

**Proposition 3.** _The inequalities Yo >~ 0 define facets of_ QP" _and_ QP~p _for all 1 <~ i < j<~n._ 

**Proof.** Let F = {(x, y) c Qpn lY~ = 0}. Suppose there exists an inequality _b(x, y) <~ bo_ valid for QW such that every point (x, y) ~ F satisfies _b(x, y) = bo._ 

   - (i) Since 0 ~ F it follows that b0 = 0. 

   - (ii) Since _(ui, O) c F_ it follows that bg = 0 for i = 1,..., n. 

- (iii) Since _(Ug+Uk, Vik)eF_ for _k~j,_ it follows that _bik=O_ for all _l<~j<k<~n,_ 

- _k¢j;_ similarly, bkg=0 for all _l<~k<i<~n; bjk=O_ for all _l<~j<k<~n; bkj=O_ for all _l <-k <j<~n, k# i._ 

- (iv) Since _(Uh + Uk, Vhk)C F_ for h ~ i and _k#j_ it follows that _bhk_ =0 for h = 

- 1,...,n,k=l,...,n,h#i,k¢j. 

Hence, _b ( x, y) <~ bo_ becomes _bjgj <~ O._ Now, since (ui + Ui, v~) satifies _b ( x, y) <~ bo_ we have bq ~< 0 and hence ba < 0. The proposition follows. 

**Proposition** 4. The _inequalities Y~i <~ xg and y~j <~ xj define facets of_ QP" _and QP~p for all l<~i<j<~n._ 

Proof. Let F = {(x, y) c QP" [Y0 = x~}. Suppose there exists an inequality _b(x, y) <~ bo_ valid for QP" such that every point (x, y) c F satisfies _b(x, y) = bo._ 

   - (i) Since 0 c F it follows that b0 = 0. 

- (ii) Since (uk, 0) ~ F for k ~ i it follows that bk = 0 for k = 1,..., n, k ~ i. 

- (iii) Since _(ug + uj, vgj) ~ F_ it follows that bg + b(i = 0, that is _bgj = -bg._ (iv) Since _(uh + uk, Vhk) E F_ for h ~ i it follows that _bhk_ = 0 for all 1 ~< h < k~ < n, 

- _h¢i._ 

- (v) Since _(u~ + uj + uk, v~j + vik + Vjk) C F_ it follows that _bg - bz + bik = O,_ that is 

- _bik_ = 0 for all 1 <~ i < k ~< n, k ~j; similarly, bkg - 0 for all 1 <~ k < i ~< n. 

- Hence, _b(x, y) <~ bo_ becomes _bgxi- biYik <~ O._ Now, bi ~ 0 since there exists an 

- (x, y) c Qpn such that _b(x,_ y) < O. It follows that y~j <~ xi define facets of Qpn and QP~p. Similarly, one shows that _y~ <~ x;_ define facets of QP" and QP~p. 

**Proposition** 5. The _inequalities xg + xj - y~j <~ 1 define facets of_ QP" _and_ QP[p _for all l<~i<j<~n._ 

- **Proof.** Let F = {(x, y) ~ QP" Ix~ +xj-y~j = 1}. Suppose there exists an inequality _b(x, y) <~ bo_ valid for QP" such that every point (x, y) c F satisfies _b(x, y) = bo._ 

   - (i) Since _(ui, O) c F_ it follows that b~ = bo; similarly, _bj = bo._ 

   - (ii) Since _(Ug + uj, vo)c F_ it follows that bq = -bo. 

- (iii) Since _(ug + Uk, Vik ) C F_ for k ~j it follows that bo+ bk + bgk = O, that is _bik -~ -bk_ 

- for all _l<~i<k<~n, k~j;_ similarly, _bkg=--bk_ for all _l<~k<i<~n; bjk=--bk_ for all _l <~j<k<~n; bkj=-bk_ for all _l <~k <j<~n, k ¢ i._ 

- (iv) Since _( ui + uj + Uk, V~ + Vgk + Vjk) ~ F_ it follows that bo+ bo+ _bk -- bo - bk -- bk =_ 

- b0, that is _bk_ =0 for k= 1,..., _n, kS i, k~j._

<!-- page 5 -->

_M. Padberg / The Boolean quadric polytope_ 

143 

(v) Since _( ui + uj + Uh + Uk, Vii + V~h + V~k + Vjh + Vjk + Vhk) C F_ it follows that bo + _bo - bo + bhk = bo,_ that is bhk = 0 for all 1 <~ h < k ~< n, h ~ i. 

Hence, _b( x, y) <~ bo_ becomes _box~ + boxj - boyo <~ bo._ Now, bo ~> 0 since 0 c Qpn, and hence b0> 0. 

We summarize the results concerning the facial structure of QP" and QP[p obtained in this section in the following: 

**Theorem** 1. (i) dimQP" = dim QP[p = _n(n +_ 1)/2. 

(ii) The _inequalities_ (4),..., (7) _define all facets of_ QP[p. 

(iii) The _inequalities_ (4),..., (7) _define "trivial" facets of_ QP'. 

For n = 2, we have Qp2= QPLP. The polytope QPLP, however, has exactly the 2 3 following four additional "fractional" vertices: 

_PI: xl=-x2=x3 =1,_ Yij =0, l~<i<J <~3, 

e2:x1 ~-- x2 ~ x3 = 1 Y12 ~- Y13 = 1 Y23 = 0, 

P3:Xl=X2=X3 _=1,_ Y12 = Y23 =1, Ya3 =0, 

P4:x1 = x2 = x3 = 1, Y13 = Y23 = 1, Y12 = 0. 

Thus additional facets are needed to cut off these vertices of Qp3p: P1 is cut off by the inequality 



and P2, P3 and P4 are cut off by the following inequalities: 



_- x2 + Yl2 - Y13 + Y23 <~ O,_ (13) 

_-x3-yx2+y13+y23<~O,_ (14) 

that show a certain common "structure". We will call inequalities (11),..., (14) the _triangle inequalities._ All of (11),..., (14) define facets of Qp3 and, moreover, 

Qp3 = Qp3p c~ {(x, _y) c R'('+'~/21(x , y)_ satisfies (I 1),..., (14)}. 

However, for n ~> 4 the structure ofQP" is far more complicated. Before investigating further facets of QP" and the vertices of QP[p we give two additional characteristics of QP" and QP[p. 

For any polytope P, we call the collection of its vertices (0-faces) and its edges (1-faces) the 1-skeleton of _P._ Let Q be a polytope that is contained in P. We say that P has the _Trubin-property_ (with respect to Q) if the l-skeleton of Q is a subset of the 1-skeleton of P, see Trubin (1969), Balas and Padberg (1972 and 1976), and also Girlich and Kowaljow (1981) and Yemelichev, Kovalev and Kraftsov (1985) who call a polytope P with this property "quasi-integral". If P has the Trubinproperty, then all vertices of Q are vertices of P and those facets of Q that define

<!-- page 6 -->

_M. Padberg / The Boolean quadric polytope_ 

144 

_invalid_ inequalities for P do not create any new "adjacencies" among the vertices of Q. It is far from true that Q c p implies the Trubin-property. Given two vertices z ~, z 2 of a polytope Q denote _d(z ~, z 2)_ the minimum number of edges of Q in a "path" on Q connecting z ~ and z 2. The _diameter_ of Q is the maximum _d(z 1, z 2)_ over all pairs of vertices of Q. 

Let S___ V and define _z s = (x s, yS) c_ QW by 



where 

_E(S) = {e c E[e_ has both end points in S}. (15) 

Furthermore, for T c V-S we denote 

_(S: T)={(i,j)e E[icS, je T}._ (16) 

Theorem 2. (i) The _diameter of_ Qpn _equals 1._ 

(ii) QP~p _has the Trubin-property with respect to_ Qpn. 

Proof. To prove (i) and (ii) we show that any two vertices _z s, Z T_ c QP" with S # T are adjacent vertices on _QP~e,_ i.e. that they are connected by an edge of QP~p. More precisely, we show that 

_½(zS+zr)+wcQP~e_ implies _w=A(zS-z r)_ forsomeacR 

for any _w c R "~"+1)/2._ Since _~(z s + z T) ± w ~_ QP[p, (4),..., (7) are satisfied and we have 

wi=0 _ViE V-Su T,_ 

- _We=O VecE(V-SuT)u(SuT: V-S~T)._ 

- Furthermore, we obtain the following equations: **(i)** **_we - wi_ = 0,** _w~-wj_ =0, _Ve = (i, j) c E(S - T),_ 

- **(ii) we - wi = 0,** _we - wj = O, W e -- W i -- Wj : O, Ve=(i,j)e E(Sc~ T)),_ 

- **(iii) we - w~ = 0,** _We--Wi--14]j~-O, Ve=(i,j)~(ST:Sn T),_ **(iv) we-w~=0,** _we-wj=O, Ve=(i,j) cE(T-S),_ (v) w~-wi=0, _we-wi-wj=O, Ve=(i,j)c(T-S: Tc~S),_ 

- (vi) w~ = 0, _we - w~ - wj = O, Ve=(i,j)c(ST: T-S)._ 

Furthermore, we obtain the following equations:

<!-- page 7 -->

145 

_M. Padberg / The Boolean quadric polytope_ 

By transitivity, it follows that 

_w~=w~=wj=A, Ve=(i,j)~E(S-T), w~=w~=wj=O, Ve=(i,j)eE(Sc~ T), w~ =h, Vee (S- T:Sc~ T), w~=w~=wj=7, Ve=(i,j)~E(T-S),_ w~=y, _Vec(T-S:Sc~ T),_ A+y=0, _Vet(S-T: T-S),_ 

and thus _w=A(zS-z r)_ for some A eR. Consequently, all vertices of QP" are mutually adjacent on QP[p and hence, they are mutually adjacent on QP'. The theorem follows. 

### **3. Three families of facets of QP"** 

In this section we introduce three families of facet-inducing inequalities for Qpn. The first one generalizes the triangle inequality (11), the second one generalizes the inequalities (12), (13), (14); the third one is obtained by a "symmetry" argument. Like in Section 2 we write z=(x,y) and a~ for a component of _aeR ~+1)/2_ corresponding to i e V, ae or _a o_ for a component of a corresponding to e = (i, j) e E. For any valid inequality _az<~ ao_ of Qpn we denote _G(a) = (V(a), E(a))_ its _support graph_ where _E(a)_ = {e e E ] a~ ¢ 0} and _V(a)_ is the subset of nodes of V spanned by _E(a)._ Furthermore, _Sc V(a)_ is a _disconnecting set_ (or articulation set) if the graph obtained from _G(a)_ by removing S and all edges in _E(S)u_ (S: _V(a)-S)_ has one more connected component than _G(a)._ The following lemma states some elementary properties of the support graph of facet-defining inequalities of QPn. 

**Lemma** 1. _If az<~ ao defines a facet of_ QP~, _then:_ 

- (i) _ae¢ 0 for at least one e ~ E._ 

- (ii) _az<~ ao is an inequality of the form_ (4),..., (7) _if_ IV(a)[<~2. 

- (iii) _G(a) is connected._ 

- (iv) _G(a) is 2-connected if_ ]V(a)l~>3. 

- (v) _no (u, v)e E(a) defines a disconnecting set of G(a) if_ IV(a)[~>3. 

Proof. (i) Suppose not. Then _az = bx_ where b e R ". Since _max{bxl(x , y) e_ QP'} = ~ v max{0, bi}, it follows that ao/> ~i~ v max{0, bi}. Hence _az <~ ao_ is implied by a linear combination of the constraints -xi ~< 0 and x~ ~< 1 for i e V. By Proposition 1, these inequalities are implied by (4),..., (7) and hence so is _az <~ ao._ 

(ii) ]V(a)l=l is impossible by (i). So let _IV(a)l=2_ and _az=aix~+ajxj+aoy U._ Since _az <~ ao_ is different from (4) it follows that ao = 0, since it is different from (5) and (6) we have _a~ =aj_ =0 and since it is different from (7) a~ =0, which is a contradiction.

<!-- page 8 -->

_M. Padberg / The Boolean quadric polytope_ 

146 

(iii) Suppose the contrary, let G1 = ( V1, El) be a connected component of _G(a)_ and G2-- _(V(a) - V1, E(a)-EO._ Define 

_a~=ai Vic V1,_ a~=0 _•ic V- V1,_ 

_al.=ae VecE,_ al~=0 _VecE-E1,_ 

and _a2=a-a 1._ Let 

a~ = max{a/z I z c QP'} 

and z i ~ QP" be such that _aiz ~ = a~o_ for i = 1, 2. Since G 1 and G 2 are disjoint partial subgraphs of _G(a)_ it follows that z 1 and z 2 can be chosen such that za+ z2c QW. It follows that a01+ ao2<~ ao. On the other hand, let z c QP" be such that _az = ao._ By construction, ao ~< a~ + ao 2 and thus ao = a~ + a~. Consequently, every z ~ QP" satisfying _az = ao_ satisfies _a'z = ao_ . i for i = 1, 2, which is a contradiction. 

(iv) Suppose that _G(a)_ has a cutnode u, i.e a node whose removal disconnects _G(a)._ Let (Vk, Ek) for k= 1,2 be the two resulting subgraphs of _G(a)_ where _Vl(-) V2=bl._ By part (ii) we have [V(a)[~>3 and thus _Vie{u}# V2_ and E1¢0#E 2. Let 



and let _z k~_ be a corresponding maximizing vertex of Qpn where k = 1 or 2 and 6 = 0 or 1. Define 



where k = 1 or 2. It follows that _akz <~ ako °_ is a valid inequality for QP". Adding the two inequalities we obtain 

_(al+a2)z=az+~ao_ , 10-- _±ao -ao_ 20 11--a21 _- a.)x,,- ~ao ~-ao. lo20_ 

Since _az <~ ao_ defines a facet of QW there exist points z c QW with _az = ao_ such that x~=l and x,=0, respectively. Consequently, _ao<~a~o°+a~ °_ and a0 ~< aollq_ ao -~a,. On the other hand, we can choose z ka such that zl°+z2°eQW and 21 , z ~1 + z 12 e QP", where in the latter case we set the component of the sum corresponding to node u equal to 1. Consequently, ao ~-ao <~ao and m- 20 a~l _+ao +au<~ao._ 2~ It follows that _az = ao_ if and only if _alz = a~ °_ and _a2z_ = a 2°, which is a contradiction. (v) Suppose that f= (u, _v) c E(a)_ is a disconnecting set of _G(a),_ i.e. _V(a) = V1_ V2 with V1 c~ V2 = { u, v }; E (a) = E1 w E2 where E~ = E (V~) for i = 1, 2 and E1 n E2 = _f;_ and _Vl-{U, v}¢0# V2-{u, v}._ We define

<!-- page 9 -->

_M. Padberg / The Boolean quadrie polytope_ 

147 

where _Gk = ( Vk, Ek), k c_ {1, 2} and ~, h c {0, 1} and let z TM c QP" be a corresponding maximizer. Define a k as follows: 



It follows that _akg<~ a k°°_ are valid inequalities for QPn and that 

_( al + a2)z= az + ( a~°° + ao2°° - ao11°_  a~lO au)xu_ 



100 -- 200 a o t a o . 

Using the maximizers _z TM_ and modifying them as necessary we get 



On the other hand, since _az <~ ao_ is different from (4),..., (7), there exist z c QP~ such that _az=ao_ and x,=x~=ys=O; xu=l, x,=ys=O; x~=yf=O, x~=l and _x~, = x~ = yf=_ 1, respectively, since any subset of three or less implies that _az <- ao_ is one of the facets (4) .... , (7). It follows that 

_(al+a2)z=az<~ao_ 1 O0 -- _±ao_ 200 =ao 

and thus that _az = ao_ if and only if _akz_ = a k°° for k = 1 and 2, which is a contradiction. The lemma follows. 

It would be interesting to know if Lemma 1, part (v), can be generalized to disconnecting complete subgraphs of _G(a)_ of cardinality greater than two. Let _a(x, y) <~ ao_ be a valid inequality for Qpn. Its _canonical extension a*(x, y) <~ ao_ to QpN for N > n is given by 





where V={1 .... , n} and V 1={1,..., N}. Note that we use the same (generic) symbol to denote vectors in QP" and QpN. Likewise, let _b(x, y)<~ bo_ be a valid inequality for QpN. Its _canonical restriction b(x, y)<~ bo_ to Qpn is obtained by discarding from b all components bi with i c V 1- V and all components _be_ with e c E ( V 1 - V) w ( V: V 1 - V). Clearly, the canonical restriction of a point (x, y) 6 Qpu

<!-- page 10 -->

148 

_M. Padberg / The Boolean quadrie polytope_ 

(defined correspondingly) yields a point (x, y)~ QP". To every point (x, y)c QW there correspond exactly 2 ~-~ points (x, y)~ QpN that are obtained as follows: 

_X i : X i V i c V,_ xi6{0, 1} _Vi~V1-V, Ye=Ye Ve~E(V), ye=X~Xj Ve=(i,j) 6E(V1-V)~(V:V'-V)._ 

It follows that the canonical extension of a valid inequality for QP" is valid for Qpu and that the canonical restriction of a valid inequality for QpN is valid for QW. 

**Theorem 3** (Lifting Theorem). **_If a(x, y)_** _<- ao defines a facet of_ QW _then its canonical extension a*(x, y)<~ ao defines a facet of QpN for all N > n._ 

**Proof.** By the remarks above a*(x, y)~< ao is a valid inequality for QpN for all N> n. We prove the assertion for N= n +1 and then use induction. Let (x i, y~), 1 ~< i ~< k, be any k points of QW satisfying _a(x, y) = a~x + a2y = ao._ With every point (x ~, y~) we associate two points in Qp~+l as above, namely _(£i, fi)_ and (2~, fz) where £~ - (x ~, 0), ~ = (x ~, 1), y = _(yi,_ 0), and )~a = (yi, x~). The 2k new points satisfy _a*(x,y)=ao._ Suppose there exists a hyperplane _b(x,y)=bo_ different from a*(x, y) = a0 passing through the 2k points. Let 

_b(x, y) = blx + b2y = bo_ 

where 

_b I = (~1, b~+,) c R n+l, [)lc R n,_ b 2 = (/~2,/~2) ~ _R,~n+l)/2, ~2 ~ Rn~n-l~/2,_ 

i.e./~ = (/~1,/~2) is the canonical restriction of b to Qpn and defines a valid inequality for QW. Since (yi, y), i = 1,..., k, satisfy both _a(x, y) = ao_ and /~(x, y) = bo, it follows that/~1 = Aa 1,/~2 = Aa 2 and bo = Aao for some A/> 0, since _a(x, y) <~ ao_ defines a facet of QP'. Furthermore, since (~, y) for i = 1,..., k satisfy _b(x, y) = bo,_ it follows that 

_ha lxi ~- b ln+l + Aa 2y i + [)2xi_ = hao. 

But _halx~+ha2y i=_ Aao and hence, bln+l =-/~2xg. Since _a(x, y)<~ ao_ defines a facet of QW, it follows from the full-dimensionality of QW that bl,+~ = _I~ao, ~2 = _l~a 1_ and 0 =/~a 2 for some/z. Now, if/~ ~ 0 it follows that a 2 = 0 and thus, by Lemma 1 part (i), _a(x, y)<~ ao_ does not define a facet of QP", which is a contradiction. Thus, /~ =0, b~n+l =0, /~2= 0, and (b, b0)= h(a*, ao) with A ~>0. The theorem follows. 

For any S _~ V, we define

<!-- page 11 -->

_M. Padberg / The Boolean quadric polytope_ 

149 

Lemma 2. _For any S c V with IS] >~ 2 and integer a, 1 <- oz <-_ IS]- 1, _the clique-inequality_ 



_is valid for_ QW. 

Proof. Let R ~ V, k = IS ~ R] and set f(k) = _az R - a(a +_ 1)/2. It follows that f(k) = _-(oz - k)(a + 1 - k)/2_ and thusf(k) ~< 0 for all 0 <~ k <~ oz + 1 <~ Isl. The lemma follows. 

Note that for oz = 1 and IS I = 3 the clique-inequalities (17) are precisely the triangle inequalities (11). 

Theorem 4. _For any Sc_ V with_ 1s[~3 _and integer a,_ l~<oz~<lS[-2 , _the cliqueinequality_ (17) _defines a facet of_ QP'. The _number of distinct facets of_ QP" _defined this way equals (n -_ 4)2"- 1 + n + 2. 

Proof. We prove the assertion for S = V and then use the Lifting Theorem. Let F = {(x, y) ~ QP" [ ozx(V) _-y(E) = oz(a +_ 1)/2}, and let R be any subset of V of size oz or oz +1. Then from the proof of Lemma 2 it follows that _(x n,_ yR)~ F. Let _b(x, y) <~ bo_ be any inequality valid for QW such that (x, y) c F implies _b(x, y) = bo._ Denote _Fb_ = {(x, y) ~ Qpn _I b(x,_ y) = b0} the face of QP" defined by this inequality. Let i e V and R_~ V-i with ]R I= oz. Then the points _(x R,yR)_ and (x R+~,yR+~) belong to _F ~ F6._ Hence, differencing yields 



Similarly, let R 1 = R -j q- h, where h e V- R and j c R, which is a subset of V of size oz. By the same argument, we obtain 



and hence, b 0 = _b~h_ for allj ~ h. By transitivity, bo =/x for all i Cj. Therefore bi = -a/z for all i ~ V. Since (x R+~, yR+,) e F ~ Fb, it follows that 



and hence, /x = _-2bo/ a (a +_ 1). Therefore, _b(x, y) <~ bo_ reads _bo(ax( V) - y(E)) a (a + 1)bo/2._ Now, since 0 c QW, it follows that bo 1> 0 and hence bo > 0. Hence, for S = V the inequalities (17) define facets of Qpn. Consider now a subset S of V. We know that the inequalities (17) define facets of Qpn for n = IS[. By the Lifting Theorem it follows that they define facets of QpN for all N ~> n. Clearly, no two distinct clique-inequalities are identical. Since Qpn is full-dimensional, they define distinct facets of Qpn and the rest of the theorem follows by a counting argument.

<!-- page 12 -->

_M. Padberg / The Boolean quadric polytope_ 

150 

Lemma 3. _For any S ~ V with ]SI>~ 1 and T c_ V- S with_ [TI~>2 _the cut-inequality_ 

_az_ := _-x(S) -y(E(S))_ +y(S: _T) -y(E(T)) <~ 0_ (18) 

_is valid for_ QP'. 

Proof. Let R be any subset of V and let zR = (xR, yR) C QW. Set lR c~ S I = _r, lR c~ T[ =_ k, s - ISl, t = I r[, and _f(k, r) = az R._ It follows that _f(k, r) = -½(k - r)(k - r-_ 1) ~< 0 for all 0 ~< k ~ t and 0 ~< r ~< s, since _(k-r)(k-r-1)<_ 0 is impossible for integer values of k and r. The lemma follows. 

> Note that for ISI = l and Irl=2 the inequalities (18) are precisely the triangle inequalities (12), (13), (14). 

Theorem 5. _For any S c V with IS] >~ 1 and T c V- S with I TI >~ 2 the cut-inequality_ (18) _defines a facet of_ QP". The _number of distinct facets of_ QP" _defined this way equals 3"-(n+4)2"_ l+n+l. 

> Proof. Let F = {(x, y) 6 QP" _I-x(S)-y(E(S))_ +y(S: _T) -y(E(T))_ = 0}. Suppose there exists an inequality _b(x, y) <~ bo_ valid for QP" such that every point (x, y) c F satisfies _b(x, y) = bo._ 

   - (i) Since 0 c F it follows that bo = 0. 

   - (ii) Since _(uj, O)cF_ for allj~ S, it follows that _bj=O_ for allj~ S. 

- (iii) Since _(Uj+Uk, Vjk)CF_ for allj~ T, _k~Su T,_ it follows that _bjk=O_ for all 

- _jc T, kf!Su T._ 

- (iv) Since _(Uk+Uh, Vkh)~F_ for all _k, hc:Su T,_ it follows that _bkh=O_ for all 

- _k,h~SuT._ 

- (v) Since _(ui + uj, vo) c F_ for all i ~ S, j c T, it follows that _bij = -bi_ for all i c S, 

- jeT. 

- (vi) Since _(ui + uj + Uk, V~ + V~k + Vjk) C F_ for all i ~ S, j c T, k ~ S u T, it follows 

- that _bik_ = 0 for all i ~ S, k ~ S u T. 

(vii) Since _(U~+Uj+Uk, VO+Vik+Vjk)CF_ for all _i~S,j,k~T,_ it follows that _bjk = bi_ for all i c S, j ,k c T. Hence, bh = b~ for all i, h ~ S, i ~ h. 

- (viii) Since _(Ui+Uh+Uj+Uk, Vih+Vo+Vik+Vhj+Vhk+Vjk)~F_ for all _i, hcS,_ 

- j, k c T, it follows that _b~h = b~_ for all i, h c S. 

Hence, _b(x, y) = bo_ reads _bi(x(S ) + y(E(S)) - y(S : T) + y(E( T))) <~ O._ Now, since (u~, 0)~ QP', it follows that b~ ~0, and hence b~ <0. Clearly, no two distinct cutinequalities are identical. Since Qpn is full-dimensional, they define distinct facets of QP" and the rest of the theorem follows by a counting argument. 

The following theorem shows that the "vertex-figures" for any pair _z R, z s_ of vertices of Qpn are identical _modulo a_ transformation, where R, S_c V and by "vertex-figure" of a vertex _z R ~_ QP" we mean the _cone_ that is formed by all facets of QP" that contain _z R._

<!-- page 13 -->

151 

_M. Padberg / The Boolean quadric polytope_ 

Theorem 6 (Symmetry Theorem). _For any R, S ~_ V and any facet az <~ ao of_ QP~ _such that az R -~ a 0 there exists a unique facet dz <~ d o of_ Qpn _such that dz s_ = d o. 

Proof. For any M_ V consider the mapping ~bM given by 





~bM is one-to-one and maps R n(~+1)/2 onto itself. For M = fl the mapping ~M is the identity. One verifies that for any R _~ V we have _~M(Z R) = Z RaM,_ where 

_RAM_ **_= (R -_** _M) • (M - R)_ 

is the symmetric difference of R and M, and furthermore that 4,M(QPn)=QW. Moreover, using the inverse mapping one verifies that a facet-defining inequality _az <~ ao_ for QW is mapped into the facet-defining inequality dz ~< do where 



_do = ao- a(M) - a(E(M))._ 

To prove the theorem one applies the mapping ~M with M--RAS that maps z R into _z s_ since _R/I(RAS)~-S._ 

Applying the Symmetry Theorem with M = V to the clique-inequalities we find that this family of facets is mapped onto itself. However, for the cut-inequalities this is not the case and we have 

Corollary 1. _For any S ~_ V with s = IS[ >~ 1 and T ~_ V- S with t = iT[ >~ 2 the generalized cut-inequality_ 

_(s - t)x(S) + (t - s -_ 1)x(T) _- y(E(S)) + y(S : T) - y(E(T))_ 



_defines a facet of_ Qpn. 

For t = s or t = s+ 1 the generalized cut-inequality (20) is a cut-inequality (18). The rest define facets of QW that are distinct from the facets defined by the clique

<!-- page 14 -->

152 

_M. Padberg / The Boolean quadric polytope_ 

and cut-inequalities. Indeed, using the mapping 4'M of the Symmetry Theorem for arbitrary M _~ S w T one can construct "more complex" facets of Qpn starting from the facets described thus far. We thus know that at least 0(3 n) linear inequalities are needed to describe the Boolean quadric polytope. 

## 4. **The vertices of** QP[p 

In this section we show that all vertices of QP[p are {0, ½, 1}-valued, we give a valid inequality that cuts off fractional vertices of QP~p and show that the inequalities (11),..., (14) suffice to cut off all fractional vertices of QP[p. Denoting L the constraint matrix given by (4), (5), (6) we can write L as follows: 

where A is the edge-node incidence matrix of Kn, I is the identity matrix of size _m =n(n-1)/2. F_ and G are matrices of size m x n having exactly one -1 entry per row. We denote compatibly dimensioned zero-matrices by O. 

Lemma 4. _Every nonsingular submatrix B of L has a determinant of ±2 p where p is a non-negative integer._ 

Proof. Let B be any nonsingular submatrix of L of size k x k having a determinant different from +1. We can assume without restriction of generality that every row and column of B contains at least two non-zero entries. Suppose that B contains a row having three non-zero entries. It follows that B contains the configuration: 

- **0... 0 1 1 -1** 0 ... 0 0... 0 0 -1 1 0... 0 

By an elementary row operation we get a unit row. Since such an operation does not alter the absolute value of the determinant we can delete the row and the appropriate column, delete any other unit rows or columns, and repeat the argument if necessary. It follows that B has a determinant equal to ±1 (if the preceding operations render the matrix empty) or that it contains a nonsingular submatrix having exactly two non-zero entries per row and at least two non-zeroes per column whose determinant equals the determinant of B in absolute value. We denote this submatrix again by B and counting its non-zeroes, it follows that every row and every column of B has exactly two non-zero entries. Denote _G(B)_ the bipartite graph (I/'1, V2, F) defined as follows: Every row of B defines a node of V1, every column of B defines a node of V2. Node i c V1 is joined to node j ~ V2 if the element bq of B is non-zero and the edge (i, j) c F gets the weight bq. Since every node of

<!-- page 15 -->

_M. Padberg / The Boolean quadric polytope_ 

153 

_G(B)_ has degree two and I Vll--Iw2h it follows that _G(B)_ is a collection of disjoint (simple) cycles and hence B decomposes correspondingly as 



where Bi corresponds to the i-th cycle of _G(B)_ and p/> 1 is some integer. Since B is Eulerian and nonsingular, it follows that every Bi is nonsingular and Eulerian. Consequently (see e.g. Example 6 in Padberg (1984)) every B~ has a determinant of ~2 and the lemma follows. 

Remark 1. A theorem by Camion (used implicitly in the proof of Lemma 4) permits one to characterize the "kernels" of fractionalities of QP~p as follows: Consider any Bi in the decomposition (21) and call it again B. Using the "structure" of L it follows that B can be partitioned as follows: 



where Bll is of size r I × k I and contains exactly two +1 entries per row, B22 is of size r2 × k2 and contains exactly two -1 entries per column, Be3 is of size r 2 × k 3 and contains exactly one +1 per row, B31 is of size r 3 × k 1 and contains exactly one -1 entry per row, B33 is of size r3 × k3 and contains exactly one +1 entry per row, and 0 are zero-matrices. BH is non-empty with kl ~> 2, while the others submatrices may be empty. By Camion's theorem (1965), see e.g. Padberg (1984, Theorem 15), the sum of the entries of B is not divisible by four and hence, it follows that rl ~> 1 is odd. In the complete graph K, associated with (QP) we have thus the configurations shown in Figure 1 and in terms of the constraint matrix L the submatrices shown in Figure 2 that give rise to the nonsingular submatrices of L with a determinant 

**o 1** 



<!-- Start of picture text -->
5e  o2  lo  3  1<br>4o  o3  2o  4  3<br>(a)  (b)  (c)<br>Fig. 1. Fractional configurations in G.<br><!-- End of picture text -->

<!-- page 16 -->

_M. Padberg / The Boolean quadric polytope_ 

154 



Fig. 2. Nonsingular submatrices of L. 

different from ± 1: In Figure 1 (a) we display an _odd_ set of vertices and its associated submatrix of L in Figure 2(a). Figure l(b) shows an (odd or even) cycle having an odd number of edges "missing" and Figure 2(b) the corresponding submatrix. Likewise, part (c) of the two figures shows the third possibility. In Figure 2(a) we have B = BI~ in terms of the partitioning (22), in 2(b) B22 and B23 are empty, while 2(c) shows a general case. The "missing" edges of the cycles in Figure 1 correspond to the Bn part of the partitioning (22). In summary, every (odd or even) simple cycle in Kn having an _odd_ number of edges missing gives rise to a nonsingular submatrix of L having a determinant different from +1. 

### **Theorem** 7. _Every vertex z c_ QP[p _is_ {0,1, _1}-valued._ 

Proof. Let z be any vertex of QPLP, let N be the set of indices corresponding to the _positive_ components of z and I be the index set of the rows of L that are satisfied at equality by z. Denote L* the submatrix of L having its columns in N and its rows in I. Since L* corresponds to a vertex of QP~p, L* has full column rank. If L* contain a unit column, then we drop both the column and its corresponding row from L* and continue to do so until L* has no more such columns. This process is clearly correct if the corresponding row is an equation of the form -xi +Yi = O. If the equation is of the form xi + xj-y~ = 1 and the unit column corresponds to xi, then L* contains the row -xj + y~ = 0 since L* has full column rank. Consequently, xg = 1 and the process is correct. If the unit column corresponds to y•, then the values of x~ and Xi uniquely determine the value of y~ and the process is justified as well. We call the matrix that results again L*. If it is empty, then z is {0, 1}-valued. Otherwise, every column of L* has at least two non-zeroes and suppose that L* contains a unit row. The corresponding variable x~ has value +1 and its elimination changes a row of L* of the form 

_x~+ xj-yo = 1_ 

into a row of the form xi - yij = 0 which is (up to its sign) a duplicate row that can be dropped from L*. The elimination changes a row of the form 

_--Xi + Yik = 0_

<!-- page 17 -->

_M. Padberg / The Boolean quadric polytope_ 

155 

to a row of the form _Y~k_ = 1. By feasibility of z and construction of L* it follows that L* contains a row corresponding to the equation _--Xk +Y~k_ = 0. We replace this equation by the equation _Xk_ ---- 1 and drop the column corresponding to _Yik_ and all rows containing _Y~k._ The resulting (smaller) matrix L* and its associated equation system are of exactly the same form as the original equation system and thus we can repeat the above argument. If after finitely many steps the resulting matrix is empty, then the vertex z is {0, 1}-valued. Otherwise, we either repeat the whole process or the resulting matrix L* has at least two non-zero entries in each column and each row. We now proceed as in the proof of Lemma 4. The observations concerning the elimination of variables remain correct for the operations performed in the first part of the proof of Lemma 4. It follows that z is {0, 1}-valued if these operations render the matrix empty. Else denote L* the resulting p x k matrix. It follows that L* has exactly two nonzeroes per row and that L* has rank k. By feasibility and the previous operations the resulting equation system has a +1 entry on the left-hand side of an equation having two +1 entries and a zero entry for an equation having a + 1 and - 1 entry. Consequently, all components of z corresponding to the columns of L* have the value ½. The other variables in N assume values of 1 or 1 and the theorem follows. 

Since the defining equation system of a fractional vertex of Qpn contains a nonsingular submatrix of L having a determinant different from ±1, Lemma 4 and Remark 1 permit one to give a valid inequality for QP" which cuts off those vertices: Let C ~_ E be any (simple) cycle of Kn, ]C[ ~> 3, and M _ C be any subset of odd cardinality of C, m = ]M I ~> 1. Denote by S the set of nodes of C, 







Then the _odd-cycle-inequality_ 



is valid for QP" and cuts off the vertex of QP~p given by 

_xi=½ VieS,_ 



ye=0 _VeE(E-C)w M,_ 

since Icl-= 21MI-ISol + Is21. This vertex corresponds to one of the components Bi of (21). The definition of (24) and its validity for Qpn follow by a standard argument from the partitioning (22) with M being the set of "missing" edges. Inequalities (24) do, however, not define facets of QP" if IC 1/> 4 and n/> 4.

<!-- page 18 -->

156 

_M. Padberg / The Boolean quadric polytope_ 

**Proposition** 6. _Every odd-cycle inequality_ (24) _can be written as a sum of a number of inequalities_ (12), (13), (14) _plus exactly_ [m/2J _inequalities_ (11). 

**Proof.** The assertion of the proposition is true for IcI =3. So assume it is true for all cycles of length p~>3 and let C have length p+l. If Is0[~> 1, let j~ So and i, k be the two neighbours of j in C. Define C ~ = C w (i, k)-{(i, _j),j, k)}, M 1 : M -_ {(i, j), (j, k)} and So 1, $2 ~ as in (23) with C and M replaced by C 1 and M 1. It follows that (24) is the sum of the two inequalities 

_xi + xj + xk - yo - Yik - Yjk ~ 1,_ 

_x(Slo) -x(S~)_ +y(C 1- M ~) -y(M 1) ~< [(m - 2)/2J. 

Since [C ~] =p, the induction hypothesis applies to C 1 and the proposition follows. If Is21 >1, _letjcS2_ and i, k be the two neighbors ofj in C. Define C 1, S~, S~ as above and M ~= M. It follows that (24) is the sum of the two inequalities 

-xj +y~ +Yjk --Yik <~ 0, 

_x( S 1 ) - x( S~) + y( C ~ - M 1)_ -y(M 1) <~ [m/Z], 

and the proposition follows as before. Finally, assume that both So and $2 are empty. Consequently, ]cl>~6 and every edge of C that is in M is followed by an edge in C-M. We index the nodes of C consecutively and such that edge (1, 2) is in M. Define _C1=Cw(1,4)-{(1,2),_ (2,3), (3,4)}, MI=M-{(1,2), (3,4)} and S~, S 1 as before. It follows that (24) is the sum of the three inequalities 

_X l+x2+x4-y12-y14-y24_ ~< 1, 

--X2 +Y23 +Y24 --Y34 ~ 0, 

_x(S~) - x(S~) + y(C' -_ M 1) - _y(M 1) <~_ [(m - 2)/2J. 

Since ]C ~] =p -2, the induction hypothesis applies to C ~ and the proposition follows in this case as well. 

Since every fractional vertex of QP~p contains at least one "odd" cycle as defined above, Proposition 6 implies in particular that the triangle inequalities (11),..., (14) suffice to cut off all fractional vertices of QP~p. Since the family of facets (17), (18) and (20) described in Section 3 is considerably richer than those of (11),..., (14) we can expect it to give good results in computational practice, provided that we can _algorithmically_ identify a sufficiently large number of its members. 

## **5. Problem (QP) in sparse graphs** 

In this section we consider the case where G = ( V, E) is the sparse graph on n nodes that are spanned by the edges e = (i, j) given by the _nonzero_ coefficients q~j of the quadratic form and/or the coefficients ci of its linear part. We use the same notation as in the previous sections _mutatis mutandis._ Without loss of generality we assume that G has no isolated nodes. It follows that we need to consider the constraints

<!-- page 19 -->

157 

_M. Padberg / The Boolean quadric polytope_ 

(4),..., (8) for all (i, j)c E only. We denote the corresponding convex hull of solutions 

QpG = conv{(x, _y) c RV+~l(x, y)_ satisfies (4),..., (8) for all (i, j) c E} the Boolean quadric polytope associated with G and 

QpLGp = {(X, _y) ~ RV+~l(x , y)_ satisfies (4),..., (7) for all (i, j) c E} 

its linear relaxation. For simplicity we write _R v+E_ rather than R Ivl+lEI and denote the associated unconstrained quadratic zero-one problem by (QPo). 

Problem (QP~) in a sparse graph can, of course, always be viewed as a problem in the corresponding complete graph by adding all edges not in E to G and assigning them weights of zero. It follows that Qpo and QPLCp can be obtained from QP" and QP[p, respectively, by "projecting out" the variables Ye with e ~ E. See Balas and Pulleyblank (1985) for a technique to calculate the corresponding projection. Furthermore, since the constraint set of QPLGp is a (proper) subset of the constraint set of QP[p it follows that the extreme point characterization of QP[p remains correct for QPLP. The dimension of QpG and QPLCp is I VI + [E I and Theorem 1 remains true o with the necessary minor changes. The diameter of QpG is not necessarily equal to 1, however, since for _z s, zTcQP G_ with S# T~_ V we have 

_1 S--1 T 1 SuT--1 Sc~T ~Z ~-~Z :~Z ~c~Z_ 

if _(S- T: T-S)_ :0. Thus if G has two connected components or more, then QpG and QpLGp have non adjacent zero-one vertices and the diameter of QpG is at least two. Denote 

_SA T=(S-T)u(T-S)_ 

the symmetric difference of S, T c V and let co(S) denote the _number_ of connected components of the subgraph of G induced by So_ V with the convention that **co(0) : 0.** 

Theorem 8. (i) _For S, T c_ V the face F s of minimal dimension of_ QPLGp _containing the vertices z s and z r of_ QpG _has zero-one vertices only and_ dim F s = co(S h T). (ii) QpLGp _has the Trubin-property with respect to_ QpG. 

Proof. We adapt Trubin's argument to our problem in order to prove the theorem. The equation system defining F s is given by 

_-xi+ye=O, -xj+ye=O,_ 

_Ve=(i, j)~ E( V- Su T)u E(S c~ T)o E(S- T) u E( T- S),_ 

**_-xi + Ye = 0_** 

_Ve:(i,j)c(ST:S~ T)~(T-S:Sc~ T)u(VSu T:Su T), xi + xj - ye = 1_ 

_Ve=(i,j)c E(S~_ T)u _(Sc~ T: V- S~ T)w(ST: T-S),_ 

ye=0 _Ve=(i,j)cE(V-SuT)w(SuT:V-SuT)u(S-T:T-S)._

<!-- page 20 -->

_M. Padberg / The Boolean quadric polytope_ 

158 

In order to prove (i) we need to determine the rank r0 of this equation system. Simplifying this system by eliminating unit rows and doing related elementary row operations reduces it to 

-xi+ye = 0, _--xj+Ye=O, Ve=(i,j)~E(S-T)uE(T-S),_ 

_xi+xj=l Ve=(i,j)e(S-T:T-S)._ 

Furthermore, _xi_ = 1 for all i e S c~ T, Ye = 1 for all e e E (S c~ T) and all other variables (except those of the reduced equation system) assume the value zero. Denote L* the constraint matrix of the reduced equation system and rl the rank of L*. By the previous operations it follows that 

ro= _IVI+IEI-IS A TI-IE(S- T)I-IE( T- S)I+ r,._ 

Define the following graph _G(L*)=(V1, V2,_ H): To every _icS-T_ and every _eeE(T-S)_ there corresponds a node ue V1 and to every _ic T-S_ and every _eeE(S-T)_ a node ve ~. Node ue V1 is joined to node ve V2 by an edge in H if the corresponding columns of L* have a non-zero inner product. It follows that _G(L*)_ is bipartite or empty if S = T. Let B be any k x k submatrix of L* having at least two non-zeroes per row and column. It follows that B has exactly two non-zero entries per row and column and that it corresponds to a collection of disjoint (simple) cycles in _G(L*)._ Furthermore, B is Eulerian. Since every node u of _G(L*)_ that corresponds to e e _E(S - T) ~ E(T- S)_ is joined to exactly two nodes of _G(L*)_ it follows that every simple cycle in _G(L*)_ has an even number of edges of _G(L*)_ that correspond to edges e c (S- T: T- S). It follows that the sum of all entries of B is divisible by four and hence, by Camion's theorem (1965), that B is singular and that L* is totally unimodular. Likewise, it follows that the number of connected components of _G(L*)_ equals co(S A T) and that the rank rl of L* is given by 

_r,=]S A T[+IE(S- T)I+IE(T-S)]-co(S A_ T), 

since every submatrix of L* corresponding to a connected component of _G(L*)_ with p nodes has rank p - 1. Consequently, we have 

dimF s=]V I+]EI-r0=co(sAT). 

Because of the linealities in the solution set of the reduced equation system we intersect it with the constraints xi ~ 1 for all i ~ S A T and Ye ~> 0 for all e e E (S - T) u **E (T-S)** in order to obtain points in QPLP- It follows from the total unimodularity o of L* that all basic solutions to this system are {0, 1}-valued and thus (i) follows. Part (ii) of the theorem follows immediately from (i). 

**Remark** 2. In the case of a complete graph we have co(S A T) = 1 for all S # T c V and Theorem 8 implies Theorem 2 whose proof, however, is more direct and simpler. Moreover, it follows from Theorem 8 that two vertices _z s_ and z T of Qpc are adjacent if and only if the subgraph of G induced by S A T is connected.

<!-- page 21 -->

_M. Padberg / The Boolean quadric polytope_ 

159 

Clearly, every valid inequality for QpG is valid for Qpn, whereas valid inequalities for Qpn are in general not valid for QpG when they are "restricted" to R v+z in a straighforward way. More generally, consider two graphs G= (V, E) and G*= ( V*, E*) such that G is a subgraph of G*, i.e. G is either a partial subgraph or an induced subgraph of G*, see e.g. Berge (1973). The _restriction to Qpc_ of a valid inequality _a*z <~ ao_ for QpG* is obtained by discarding from a* all components ai with i c V* - V and ae with e c E*- E. The _extension_ to QpG* of a valid inequality _az<~ ao_ for QpG is obtained by adding to a the new components ai = 0 for all ic V*- V and _ae_ =0 for all e~ _E*-E._ One proves readily the following 

Proposition 7. (i) _If G is a subgraph of G*, then the extension of any valid inequality for_ QpG _is valid for_ QpG*. 

(ii) The _restriction of a valid inequality for_ QpG* _is valid for_ QpG _if G is an induced subgraph of G*._ 

(iii) The _restriction of a facet-defining inequality az <~ ao for_ Qpo _defines a facet of_ Qpo~a) _where G(a) is the support graph of a._ 

Proposition 7(ii) is false if we permit G to be any partial subgraph of G* because "projection" is different from the above process of "restriction". However, as part (iii) states, the restriction to the support graph of a facet-defining (or valid) inequality always works independently of whether it is an induced subgraph or not. The proof of Lemma 1 does not utilize the completeness of the underlying graph and thus the support graph of a facet-defining inequality of QpG has the same elementary properties as described in Section 3. More importantly, Theorem 3 like Theorem 6 do not use the completeness of the underlying graph either and hence we have in particular the following 

Corollary 2. _If az <~ ao defines a facet of_ QpG, _then its extension defines a facet of_ QpG* _for all graphs G* that contain G as an induced subgraph._ 

Since a sparse graph G may very well contain locally the complete subgraphs induced by the clique and cut-inequalities, the corollary implies in particular that QpG "inherits" in general many of the facets described in Section 3. 

Theorem 9. _An odd-cycle inequality_ (24) _defines a facet of_ QpG _if and only if C is a chordless cycle of G. Moreover, if C is a chordless cycle, then_ 

Qpc = QpLcpc~ {(x, _y) c R 2c_ [(x, _y) satisfies all inequalities_ (24)}. 

Proof. Suppose C has a chord f~ E. The chord divides C into two subcycles C 1 and C 2 both of which contain f Without loss of generality, suppose 

]C~c~Ml~0 mod2 and IC2c~M[~l mod2.

<!-- page 22 -->

_M. Padberg / The Boolean quadric polytope_ 

160 

Define M 1 =fw (C~c~ m), M 2= C2c~ M and S~, S 2, S~, S~ as done in (23) using M ~, M 2 for M, respectively. Then (24) is the sum of the two odd-cycle-inequalities 

_x( S 1) - x( S~) + y( C' -_ M l) _- y( M 1) <~_ [m,/23, 

_x( S 2) -x($22) + y( C 2-_ M 2) _- y( M 2) <~_ [m2/2]. 

where ml = IMll and m2= IM21. Consequently, inequality (24) does not define a facet of QpG. On the other hand, let C be a chordless cycle in G. By Corollary 2 it suffices to show that the inequality (24) defines a facet of Qpc for any choice of M c C with IMI ~ l mod 2. By Theorem 7 Qpcp has exactly as many fractional vertices as there are distinct odd-cycle inequalities (24), i.e. QPL c has exactly 2 Ic1-1 fractional vertices. Moreover, dim Qpc = 21Ci ' every fractional vertex of Qpcp is nondegenerate and thus has exactly 21C I adjacent vertices. Let M1¢ M2_c C and z ~, _z 2_ be the fractional vertices of QPL c defined by (23) using M 1, M 2 for M, respectively. Since M 1 ~ M 2 we can assume without loss of generality that there exists _geM ~, g~M 2._ Define _wcR 2c_ by setting _wi=O_ for all _itS, We=O_ for all _e cC-g_ and wg = e where ~>e>0. It follows that _½(z~+z2)+wcQP~p._ By definition, w ¢ 0. Suppose that w = A(z ~ - z 2) for some )t 6 R. It follows that M ~ = M2u g, which is a contradiction since both IM'I and IM21 are odd. Consequently, z I and z 2 are not adjacent on QpCp and every fractional vertex has dim Qpc adjacent integer vertices. Consider the fractional vertex of QPLCp given by (25). Let I denote the index set of all constraints of QPL c and Sk the slack variable associated with constraint k. Define 

_It={kEIlxi+xj--ye+Sg=l, e=(i,j)cM},_ 

_h={kcII-xi+ye+sk=O, e~ C-M}._ 

Note that I2 contains for every edge e ~ C - M the two constraints that correspond to the endpoints of edge e. I~ u/2 is the index set of constraints that define the fractional vertex and summing up we find 

2(x(So) - _x( S2) + y( C - M) ) - y( M) + s( I,_ u/2) = IMI. 

Note that IMI + IL 1+1/21-- 21 c l. Since the fractional vertex is nondegenerate it follows that every adjacent vertex on Qpep has exactly one variable _Ye_ with e c M or one variable sk with k c I~ u I~ positive and that all adjacent vertices are obtained this way. Since all adjacent vertices are zero-one valued it follows that they satisfy the associated odd-cycle-inequality (24) at equality; see e.g. Padberg (1972b) for a related argument. Thus the intersection of QpCp with (24) does not create any new vertices and the theorem follows. 

By Corollary 2 we thus have that every cycle C without chords of the graph G defines 2 Icl 1 distinct facets of Qpc. Moreover, the Symmetry Theorem applies to sparse graphs as well, but the family of facets given by (24) is mapped into itself.

<!-- page 23 -->

_M. Padberg / The Boolean quadric polytope_ 

161 

## **6. Polynomially solvable cases of (QP)** 

In this section we discuss several cases where (QPG) (and hence, the problem (QP)) can be solved in polynomial time. This is clearly the case when (QPG) can be solved by solving its associated linear program 

max{cx + _qyl(x, y) c_ QPLGp} (QLPG) 

where q is the vector with components qe for all e c E, since the size of the constraint set of (QPL~p) is polynomial in Iwl; see Khachiyan (1979) and Karmarkar (1984). The next proposition is an immediate consequence of the extreme point characterization of QPL% that follows from the results of Section 4. 

**Proposition** 8. QpG = QpLOp if _and only if G is an acyclic graph._ 

Thus (QLPG) soves (QPG) for all choices of _c ~ R v_ and q c R e if and only if G is a forest, i.e. a collection of trees. However, QpG# QpL~p does not imply that (QLPG) does not solve (QPG) for certain _c c R v_ and q ~ R ~. 

Remark 3. Denote q+ the vector with components max{0, qe} and q- the vector with components rain{0, qe} for all e ~ E. Let (x, y) be an optimal solution to (QLPG) and set 



If _qe < 0_ for some e ~ E (S), then Ye = 0 because otherwise ye = ½ and setting Ye equal to zero yields a feasible solution with a better objective function value, which contradicts the optimality of (x, y). Likewise, it follows that _qe_ > 0 for some e ~ _E(S)_ implies _Ye=½._ If qe=0 for some _eeE(S)_ then we can set y~=½ in any optimal solution to (QLPc) without loss of generality. By feasibility of (x, y) it follows that Ye = ½ for all e c (S : T). By Theorem 7 the optimal objective function value of (QLPG) is thus given by 

_cx + qy = ¢(T) +½c(S) +½q+(E (S))_ +½q(S : _T) + q(E (T))._ 

Of course, S or T or both may be empty in an optimal solution to (QLPG). 

**Proposition** 9. _Let (x, y) be an optimal solution to_ (QLPG) _and S and T be defined as in_ (26). _Then z s~r is an optimal solution to_ (QPG) _if and only if_ 

_c(S) + q+(E(S)) + q(S: T) >1 -2q-(E(S))._ (27) 

_z T is an optimal solution to_ (QPG) _if and only if_ 

_c(S)+q+(E(S))+q(S: T)~O._ 

_Furthermore, if q >1 0 then_ (27) _is always satisfied._

<!-- page 24 -->

_M. Padberg / The Boolean quadric polytope_ 

162 

Proof. We show that the objective function value of _z s~r_ is greater than or equal to the optimum value _ex + qy_ if and only if (27) is satisfied: 

_e(Su T)+q(E(Su T))=e(S)+c(T)+q(E(S))+q(S: T)+q(E(T))_ 

_= c(S) + q+(E(S)) + q-(E(S))_ 

+q(S: _T)+c(T)+q(E(T))_ 

_>~½c(S)+½q+(E(S))+½q(S: T)+c(T)+q(E(T))_ 

_= ex+qy_ 

The last equation follows from Remark 3. The second part of Proposition 9 follows likewise. Furthermore, z T is a feasible (suboptimal) solution in any case and comparing its objective function to the optimal one shows that the condition (27) is always satisfied if q ~> 0. The proposition follows. 

Proposition 9 states sufficient conditions that guarantee polynomial solvability of (QP). It implies, in particular, the result of Picard and Ratlitt (1975) as regards the complexity of (QP) in the case where q ~> 0 and gives an alternative way to compute an optimal solution for these instances of (QP) in polynomial time. (This result can also be obtained by observing that q ~> 0 implies that constraints (4) can be dropped from the formulation of (QP~p) and that the constraint matrix consisting of (5) and (6) is totally unimodular. Of course, in this case the upperbound constraints xi <~ 1 for all i ~ V have to be added.) Since every maximum-cut problem can be expressed as an unconstrained quadratic zero-one problem, see Hammer (1965), it also gives a very general sufficient condition for the maximum-cut problem to be solvable in polynomial time. 

**Proposition 10.** **_Let_ G -- (** VI, V2, _E) be a bipartite graph and_ **_qe <_** _O for all_ **_e c 17,._** _Then every optimal solution to_ (QLPc) _is zero-one valued._ 

Proof. Let _(x,y)_ be an optimal solution to (QLP~) and assume that S= _{i~ VlW V2lxi=½}_ is nonempty. Since qe<0 for all _ecE_ it follows that ye=0 for all e ~ _E(S)_ in any optimal solution. Hence by Remark 1 the partial subgraph of G induced by S and the set of "missing" edges contains at least one odd cycle. This a contradiction, since G is bipartite. 

Every vertex-packing problem can be expressed as an unconstrained quadratic program with negative coefficients in the quadratic form, see Hammer Rosenberg (1964). Thus Proposition 10 implies the well-known result that vertex-packing in bipartite graphs is polynomially solvable. Furthermore, the assumption qe < 0 for all e c E in Proposition 10 can evidently be relaxed to qe <~ 0 for all e c E. In this case the assertion of Proposition 10 has to be modified to read that there exists an optimal solution to (QLP~) that is zero-one valued. To find an optimal zer0-one

<!-- page 25 -->

_M. Padberg / The Boolean quadric polytope_ 

163 

solution in this case one solves the problem (QLP~.) on the graph G* obtained from G by dropping all zero-weight edges and all resulting isolated vertices, if any. The only other case in which we know (QPG) to be solvable in polynomial time is the case where G is a series-parallel graph, see Barahona (1986). By a result of Padberg and Rao (1981), see also GrStschel, Lovasz and Schrijver (1981), we thus know that the problem of _algorithmic_ facet-identification for the associated Boolean quadric polytope can be done in polynomial time as well. The nice structure of series-parallel graphs, see e.g. Mahjoub (1988), suggests one to conjecture that the odd-cycle inequalities and the trivial facets describe the polytope QP~ completely. This is indeed the case and generalizing an argument due to Mahjoub (1988), we prove the following. 

**Theorem** 10. _If G is a series-parallel graph, then every nontrivial facet of_ QP~ _is an odd-cycle inequality_ (24). 

We start by proving the following two lemmata which are true for arbitrary graphs G of the type considered in this paper. 

- Lemma 5. _Let az <~ ao define a nontrivial facet of_ QP~, _let u ~ V have degree two and p, q be the two neighbors of u in the support graph G(a) of az<~ ao._ 

   - (i) _If_ a. < 0, _then a. + a.v = a~ + auq = O._ 

   - (ii) _If aup %0 and a~q <O, then a. + a~v= a~ + a~q=O._ 

   - (iii) _If a.p > 0 and a.q < O, then a. = 0 and a.p + auq = O._ (iv) _If a~>O, then a~+aup=au+auq_ =0. 

   - (V) _If aup > 0 and auq > O, then a~ + a~p = a~ + auq = O._ 

Proof. We let _Fo = {z c QPGlaz_ = ao}. By Proposition 7, part (iii), we can assume without loss of generality that G = _G(a)_ is the support graph of the inequality **_az_** _<~ ao._ 

(i) Suppose that all z c QpG with xu = _Xp_ = 1, x o = 0 satisfy _az < ao._ Then there exists z I c F. such that xu = 1, Xp = x, = 0, since otherwise _-xu + Yuq_ = 0 for all z c Fa. But then z 2 obtained from z 1 by setting xu = 0 is feasible and _az 2= az ~- au > ao,_ which is a contradiction. Consequently, there exists a z ~ Fa with xu = _xp = 1, xq = O._ The point z 1 obtained from z by setting _xu =yup_ =0 is also feasible and thus _au + aup ~ O._ By symmetry, we have _au + auq ~ O._ Suppose now that _au + aup > O._ Then all z c QpG such that _Xp_ = 1, xu = Xq = 0, satisfy _az < ao_ since otherwise we set _xu = y.p_ = 1 and get z a c Qpc with _az ~ = ao+ au + a.p > ao,_ which is a contradiction. But then there exists z ~ ~ Fa such that _Xp = Xq_ = 1, xu = 0, since otherwise -xp + y.p = 0 for all z c F.. Consequently, the point z 2 obtained from z I by setting xu = y.p = _Yuq = 1_ is feasible and hence we have _a. + aup -F auq ~ O._ But _a. < O, a. + aup ~ O, a. + auq ~ 0_ and _a~ + a.p + a.q <~ 0_ is impossible and consequently, _au + aup_ = 0. By symmetry, we have _a. + auq_ = 0 as well.

<!-- page 26 -->

164 

_M. Padberg / The Boolean quadric polytope_ 

(ii) By part (i) it follows that au/> 0. Suppose that au = 0. If there exists z 6 Fa such that _xp = xu = 1, Xq_ = 0, then the point Z 1 obtained from z by setting x, = yup = 0 is feasible and _az ~= ao-au p > ao,_ which is a contradiction. If there exists z c Fa such that _xp = x~ = Xq_ = 1, then setting xu = _y,p = Yuq_ = 0 we get a similar contradiction. But then all z c Fa satisfy _Yup_ = 0 which is also a contradiction. Consequently, au > 0 and applying the Symmetry Theorem with M={u} the assertion follows from part (i). 

(iii) Suppose a, ¢ 0. Then by part (i) we have a~ > 0. Now we apply the mapping 0M of the Symmetry Theorem with M = {u}. Then we get a facet _dz <~ do_ of QP~ with d, =-a, < 0, _d,p =-aup ~ 0_ and _duq ~--auq_ > 0. By part (i) this is impossible and thus a~ = 0. If there exists _z ~ Fa_ such that _xp = 0, x, = Xq_ = 1, then z ~ obtained from z by setting x, = _Yuq_ = 0 is feasible and cut off by _az <~ ao,_ which is a contradiction. Consequently, all z c QpG with _Xp = 0, x~ =Xq_ = 1, satisfy _az < ao._ It follows that there exists z 6 F, such that x, = _xp = Xq_ = 1 since otherwise _y~p_ = 0 for all z c F,. Hence Z 1 obtained from z by setting x. = y~p = _Yuq_ = 0 is feasible and thus _aup d- auq_ O. If _a.p+a.q_ >0, then all zc Qpc with x. =0, _xp =Xq_ = 1, satisfy _az< ao._ Consequently, there exists _z c Fo_ with xp = 1, x. = _Xq_ = O, since otherwise _-xp +yup = 0_ for all _z ~ Fo._ But then z ~ obtained from z by setting _x. =y.p_ ~-1 satisfies _az 1=_ ao+ a.p > ao, which is a contradiction. Consequently, _aup + a.q = O._ 

(iv) and (v) follow from (i) and (ii), respectively, using the Symmetry Theorem with M = {u} and thus the lemma follows. 

Lemma 6. _Let az <~ ao define a nontrivial facet of_ QP~ _and let G( a ) be its corresponding support graph. If G(a) contains a cycle C without chords such that at most two nodes of C have degree greater than two, then az <~ ao is an odd-cycle inequality_ (24). 

Proof. If C has no nodes of degree greater than two, then the assertion follows from Lemma 1, part (iii), and Theorem 9. By Lemma 1, part (iv), _G(a)_ cannot contain exactly one node of degree greater than two. So assume that C has exactly two nodes p and q that have degree greater than two. Then there exist two paths with edge sets L1 and L2 in _G(a)_ that connect p and q and C = L1 u L2. Denote by P1, P2 the respective (intermediate) node sets of the two paths excepting p and q. Then every node in P~ has degree two in _G(a)_ for i = 1, 2. By Lemma 1, part (v), it follows that [Li]/> 2 and thus ]Pd ~> 1 for i = 1, 2. Since the odd-cycle inequalities (24) are mapped into themselves under the mapping ~PM of the Symmetry Theorem, the assertion of the lemma remains unchanged if we subject _az <~ ao_ to this mapping. It follows from Lemma 5 that we can assume without loss of generality that ai = c~ > 0 for all i c P1 and _ae_ =--a for all e c L1, by applying the mapping 0M with M = {i} for i c P1 ~ {P, q} if necessary. Let u c P2 be the neighbor of p and v c P2 be the neighbor of q in C. By the preceding we determine the sign of aue and _a~p_ as well. However, as before we can assume without loss of generality that a~ =/3 > 0 for all _icP2-{u,v}_ and _ae=-fl_ for all _e~L2-{(u,p),(v,q)}._ As for the remaining coefficients we have three distinct cases:

<!-- page 27 -->

_M. Padberg / The Boolean quadric polytope_ 

165 

Case a: au, > 0 and _avp > O._ In this case we can assume u # v and thus au = a~ = O, _aup = avq = [3._ 

Case b: aup > 0 and a~p < 0. Then we have aup =/3, a~ = 0, avv =-/3 and a~ = fi if _u~v._ 

Case c: aup < 0 and a~p < 0. Then we have _aup = %p_ = -]3 and a~ = a~ =/3. Of course, this leaves the coefficients _ap_ and aq still undefined. Adding the inequalities _xi + xj - yij_ <~ 1 for (i, j) ¢ L1 we obtain 

2x(P1) - _y(L,) <~_ [L,]- xp - Xq 

and thus all (x, y) e Qpo satisfy 



Moreover, there exists (x, y) 6 Qpc such that (28) holds at equality for all possible 1 choices of _xp, XqC{O,_ 1}. To prove this, let _(u, p), (v, q)cLl_ and set xf=5 for all _i c P~, y,p = xp/2, y~q = Xq/2_ and _Ye_ = 0 for e ¢ L~ otherwise. Applying Proposition 8 to the graph _G*=(P1u{p, q}, L~)_ we find that the maximum of _x(P1)-y(L1)_ over QP~* is precisely the right-hand of (28) since it is integer and at least (]L~] - xp - _Xq -_ 1)/2. Let z 6 F, and suppose that (28) holds as a strict inequality. Change x~, Y/2 for i c P~ and (i, j) ¢ L1 leaving the remaining components of z unchanged such that the resulting point z ~ e QPO satisfies (28) at equality. But then 

_az ~ ~- aa l z 1 q- a * z 1 ~ aa lz + a * z = az = ao ,_ 

where a* is obtained from the vector a by setting all components with index in P~ u L~ equal to zero, shows the contradiction. Thus all z c F, satisfy (28) at equality. Case a: Adding the inequalities _x, +xj_ -yq ~< 1 for all (i, j) 6 L2- {(u, p), (v, q)}, _--Xu q- Yup ~ O, --X v q- yup <~ O, --X~ + y~q <~ O, --Xq + Yvq <~ 0_ we find that 



holds for all (x, y) 6 Qpc where L* = L2-{(u, p), (v, q)}. One proves as before that there exist (x, y)e Qpc satisfying (29) at equality for all possible choices of xp, _Xq C_ {0, 1} and thus as before every z e F~ satisfies (29) at equality. If IL~[ + [L*] is odd, then every z c F~ satisfies 

_(al q- a2)z = [([L,l-xpXq)/2 j + t(lg*l+ xp + Xq)/2]_ 



and thus _az<~ ao_ is the odd-cycle inequality (24) given by a~+ a e and the corresponding right-hand side. Suppose now that ILd+ [L*I is even. Then every z 6 F~ satisfies 

_(a '-a2)z = {(ILd-xpXq)/2] - [([L*l+ xp + x,)/2]_ = ([L, l-[L2*[)/2 - _(xp + Xq)_

<!-- page 28 -->

_M. Padberg / The Boolean quadric polytope_ 

166 

_xp -~- Xq ~-_ (a I - _a2)z_ = (ILll- ]L*])/2. (30) 

and thus 

Since Qpo is full-dimensional, every facet-defining inequality is unique up to multiplication by a positive scalar and thus every equation that is satisfied by all points of a facet is unique up to multiplication by a scalar y, say. Since _aup > 0_ and a2e < 0 we thus have y < 0. But letting i c PI be the neighbor of p we have _aip < O, a ip_ <0 and thus y>0. Consequently, IZll+lt~*l cannot be even and the lemma follows in this case. 

Case b: Adding the inequalities xi + xj - y,s ~ 1 for all _( i, j) c L2 - (u, p), -x,, + Yup <~_ 0 and _-xp+y,,p <~0_ one obtains the valid inequality corresponding to (29) to be given by 

_a2z_ := _x(P2 - u) + Xq + Yu,, - y(L*2) <~_ {(IL y] _+ xp + Xq)/2J,_ 

and as before all z ¢ Fa satisfy this inequality as an equation, where L* = L2-(u, p). If ILI[+ ILY[ is odd, we obtain as before that _az <~ ao_ is the odd-cycle inequality, 

_x(Pl ~ 1'2 - u) + Xq -{-Yup --y(L, w L*) <~_ [(]L,I + IL2*l/2J, 

while the case where Itll+lt~*l is even leads to a contradiction as in the first case. Case c: Adding the inequalities _xi +x~-yo_ ~< 1 for all (i, j)¢ L2 one obtains the valid inequality corresponding to (29) to be given by 

_a Zz_ := _x( P2) - y( L2) <~_ {(IL2l-xp-Xq)/2J 

and as before all z¢ F, satisfy this inequality as an equation. If [Lll+lL2P is odd then for all _xp, Xq ¢_ {0, 1} we have 

[(lAd-x,-Xq)/2] _+_ [(IL=l-x,-xq)/2J = _[ (ILlI+IL21)/2] - Xp- Xq_ 

and thus _az <~ ao_ is the odd-cycle inequality given by 

_xp + xq + x( P1 ~_ P2) - _y( L, u L2) <~_ [(ILl[+ Itzl)/2J • 

If ILd+lL21 is even, then we find 

L([L,]-xn _-Xq)/2h -_ L([L21 -xp - x~)/2] = ([Ell- IL2l)/2 

and we contradict as before. The lemma follows. 

Proof of Theorem 10. Let _az <~ ao_ be a nontrivial facet of Qpc and _G(a)_ its support graph. Then the restriction of _az <~ ao_ defines a facet of Qpc(a), _G(a)_ is series-parallel and thus we can assume without loss of generality that G = _G(a)._ By Lemma 1,

<!-- page 29 -->

_M. Padberg / The Boolean quadric polytope_ 

167 

part (iv), it follows that G is biconnected and hence, see Mahjoub (1988), G contains a cycle C satisfying the condition of Lemma 6. The theorem follows. 

## **7. Relatives of the Boolean quadric polytope** 

The results that we have obtained so far are remindful of similar results obtained along polyhedral lines for other problems such as the vertex-packing polytope, see Balas and Padberg (1976) and Padberg (1979) for surveys; the cut-polytope, see Barahona and Mahjoub (1986); the bipartite-subgraph polytope (i.e. the "monotonization" of the cut-polytope), see Barahona, Gr6tschel and Mahjoub (1985); the clique-partitioning polytope, see Gr6tschel and Wakabayashi (1987); the equipartition polytope, see Conforti, Rao and Sassano (1987); and possibly, polytopes associated with other _structured_ zero-one linear programming problems as well. Rather than attempting to explore all possible relations at this time, we restrict ourselves here to the most obvious relative of the Boolean quadric polytope: the vertex-packing polytope. 

Let G = ( V, E) be a finite undirected graph. Then 

VP G =conv{x~{0, _1}Vlxi+xj<~_ 1 for all (i, j)c E} 

is the _vertex-packing_ polytope associated with G and 

VP~p={xc _RV[xi+xj<~_ 1 for all (i,j)~ E, xi~>0 for all ic V} 

its linear relaxation. Since 

VP G _=QPGc~{(x,y)cRV+Elye=O_ for all _e~E},_ 

VP~p = QP~p ~ {(x, y) ~ R v+e lYe = 0 for all e ~ E}, 

we have the following: 

**Proposition** 11. VP G (VP~p) _is a [VI-dimensionalface of_ QpG (Qp~p). 

It follows that all results of this paper have their counterpart on VP ~ and VP~p, respectively. Thus the extreme-point characterization of QP~p (Theorem 7) implies the extreme-point characterization of VP~p due to Balinski (1970a), see also Padberg (1971) and Trotter (1973). Theorem 8 implies the adjacency characterization on VP a due to Padberg and Rao (1974) and Chvfital (1975). The first part of Theorem 9 becomes false and the second part quasi obvious when stated for VP c, see Padberg (1973). Theorem 10 implies the characterization of VP G when G is a series-parallel graph due to Boulala and Uhry (1979), see also Mahjoub (1988). This characterization of VP G was formulated by Chvfital as a conjecture after he succeeded in

<!-- page 30 -->

_M. Padberg / The Boolean quadric polytope_ 

168 

demolishing a related more general conjecture of Padberg (1972a), see Chv~tal (1972). It would be interesting to know if Chv~ital's theorem (1975, Theorem 3.1) concerning the characterization of VP ° when G is a perfect graph which was known to Ray Fulkerson, see Trotter (1973, Theorem 3.18), and Padberg's theorem regarding _almost_ perfect graphs (1976, Theorem 1.5) have their equivalents for the polytope Qpo. In the case of a perfect graph, all nontrivial facets of VP ° are obtained from the _maximal_ cliques of G. As regards the polytope QpG, we know by Theorem 4 that for every _complete_ subgraph of G of size s ~> 3 we have s - 2 distinct facets of QpG. When QP~ is intersected with Ye = 0 for all e e E, then evidently all but the inequalities related to maximal cliques are "dominated". Moreover, since the complete graph Kn is perfect, we need a complete description of QW. Thus it is _prima facie_ most unlikely that perfection of G leads to another "solvable" case of (QPG). For perfect G, however, the packing problem over VP G is solvable in polynomial time, see Gr6tschel, Lovasz and Schrijver (1984). Another question that is of interest is to decide whether or not the "fixing" result of Nemhauser and Trotter (1975) for the vertex-packing problem generalizes to the problem considered here. Their result states that all variables that assume the value 1 in an optimal solution over VP~p for a given c c R+ assume the value 1 in an optimal solution over VP a for the same v vector c. As we can assume that c~ > 0 for all i c V, it follows that all nodes i c V with xi = 1 or xs = 0 in an optimal solution over VP~p can be fixed and dropped from the problem. At present we do not know whether or not this result carries over to the polytopes Qpc and QP~p. 

With respect to finding a larger class of facets of QpG than described in this paper, several avenues are worth pursuing. It is clear, however, that the sequential lifting procedure of Padberg (1973 and 1975) and the simultaneous lifting procedure of Zemel (1978) for general zero-one problems can be adapted to produce facets of QpG from the (known) facets of VP G. We give here a simplified construction of this kind as an example. Define 

_fie =max{axlx c VP G e, xi_ =xj = 1} 

where e --- (i, j) c E and _ax <~ ao_ is some nontrivial valid inequality for VP G. Clearly, we can assume that a~ > 0 for all i e V and we have 



**Proposition 12.** _Let ax <~ ao define a nontrivial facet of_ VP G _such that ai > 0 for i c V._ 

(i) The _inequality_ 

_ax-by:=_ ~ _aixi~_ min{ai,aj}yij<~a0 (32) _i~ V (i,.j)c E_ 

_is valid for_ Qpo. 

(ii) _If equality holds in_ (31) _for all e c E, then_ (32) _defines a facet of_ QpG.

<!-- page 31 -->

_M. Padberg / The Boolean quadric polytope_ 

169 

(iii) _If the subgraph induced by N(i)-j or by N(j)i is a complete graph for all_ (i, _j) c E, then_ (31) _is always satisfied at equality, where N ( i ) are the neighbors of i ~ V._ 

**Proof.** (i) Let R _~ V. Then we have 



S _~ V is an independent (or stable) set in G, i.e. i ¢j c S implies (i, j) Z E, because for any pair i #j c R with _(i, j) c E(R)_ the minimum of ai and a~ is subtracted from the sum of all ai with i~ R. Consequently, the last inequality follows from the validity of _ax <~ ao_ for VP c and thus (32) defines a valid inequality for QpG. 

(ii) Since _ax<~ ao_ defines a nontrivial facet of VP c, there exist [vl linearly independent points (x, y)c QP~ satisfying _ax = ao_ and Ye : 0 for all e c E. If (31) holds as an equation for all e ~ E, then for each e c E there exists a point (x, y) ~ QP~ satisfying (32) at equality and having Ye : 1, Xt = 0 for all fc E- e. This gives additional IEI points of Qpc that are linearly independent among themselves and of the Iv[ previous points. 

(iii) Let e = (i, j)c E and suppose that we have inequality in (31). Then every point x c VP c with xj = 1 that satisfies _ax = ao_ also satisfies 



or every point _x ~ VP ~_ with x/= 1 that satisfies _ax = ao_ also satisfies the same equation with _N(i)-j_ replaced by _N(j)-i_ and x~ replaced by xj. It follows that either G is a clique (in which case inequality in (31) does not hold) or that _ax <~ ao_ does not define a facet of VP G, which is a contradiction. The proposition follows. 

It follows that many (but not all) facets of VP c give rise to facets of Qpc and thus QpG shares all the complexities of the vertex-packing polytope, see Trotter (1975), Wolsey (1976), Padberg (1977). It is clear, on the other hand, that every facet-defining inequality _ax-by <~ ao_ gives rise to the valid inequality _ax <~ ao_ of VP ~ which, however, is generally not facet-defining for VP G. The precise relationship between the facets of VP ~ and Qpc as well as the relationship of QP~ to the polytopes mentioned earlier is left for future work. 

#### **Acknowledgements** 

Some of the results of Section 3 (in particular, Theorems 3 and 4) were obtained jointly with C. De Simone whose visit to New York University (September 1, 1987-January 31, 1988) I supported under NSF Grant No. ECS-8615438. I would like to thank M. Jiinger and G. Reinelt who rekindled my interest in quadratic zero-one programming during a visit to New York University in the spring of 1987,

<!-- page 32 -->

170 

_M. Padberg / The Boolean quadric polytope_ 

my students Ting-Yi Sung and Her-Jiun Sheu for their enthusiastic help in getting this work done and Arie Tamir for a careful reading and helpful remarks. 

### **Notes added in Proof** 

(1) Alvin Klevorick pointed out to us that our particular linearization (4),..., (8) of the quadratic term _xixj_ was also used by him in his Ph.D. thesis (Economics Department, Princeton, 1967). Using the fact that the integratity requirement on the y~ variables can be dropped, one obtains a mixed-integer programming formulation of (QP) that he proposed to solve algorithmically using Bender's decomposition. (2) Since this paper was written we found (May, 1988) that the Boolean quadric polytope Qpc is in one-to-one correspondence with the cut polytope CP(G+x) studied by Barahona and Mahjoub (1986) where x is a node not in G that is joined to all nodes of G. Thus some of our results can be interpreted on the cut polytope defined with respect to G + x and vice versa. 

### **References** 

- E. Balas, "Ext6nsion de l'algorithme additif 5~ la programmation en nombres entiers et fi la programmation non lin6aire," _C.R. Acad. Sci. Paris._ 258 (1967) 5136-5139. 

- E. Balas and J. Mazzola, "Nonlinear 0-1 programming: Parts I & II," _Mathematical Programming_ 30 (1984) 1-45. 

- E. Balas and M. Padberg, "On the set covering problem," _Operations Research_ 20 (1972) 1152-1161. 

- E. Balas and M. Padberg, "Set partitioning: A survey," _SIAM Review_ 18 (1976) 710-760. 

- E. Balas and W. Pulleyblank, "The perfectly matchable subgraph polytope of a bipartite graph," _Networks_ 13 (1983) 495-516. 

- M. Balinski, "On maximum matching, minimum covering and their connections," in: H. Kuhn (ed.), _Proceedings of the Princeton Symposium on Mathematical Programming_ (Princeton U. Press, Princeton, New Jersey, 1970a) pp. 303-312. 

- M. Balinski, "On a selection problem," _Management Science_ 17 (1970b) 230-231. 

- F. Barahona, "A solvable case of quadratic 0-1 programming," _Discrete Applied Mathematics_ 13 (1986) 23-26. 

- F. Barahona, M. Gr6tschel and R. Mahjoub, "Facets of the bipartite subgraph polytope," _Mathematics of Operations Research_ 10 (1985) 340-358. 

- F. Barahona, M. Jfinger and G. Reinelt, "Experiments in quadratic 0-1 programming," Report no. 7, Institut fiir Mathematick, Universit~it Augsburg, November 1987. 

- F. Barahona and R. Mahjoub, "On the cut polytope," _Mathematical Programming_ 36 (1986) 157-173. 

- C. Berge, _Graphs and Hypergraphs_ (North-Holland, Amsterdam, 1973). 

- M. Boulala and J. Uhry, "Polytope des ind6pendants d'un graphe s6rie-parallble," _Discrete Mathematics_ 7 (1979) 225-243. 

- P. Camion, "Characterisation of totally unimodular matrices," _Proceedings American MathematicalSociety_ 6 (1965) 1068-1073. 

- V. Chvfital, "On certain polytopes associated with graphs," Centre de Recherches Math6matiques-238, Universit6 de Montreal, October 1972. 

- V. Chvfital, "On certain polytopes associated with graphs," _Journal of Combinatorial Theory B_ 18 (1975) 138-154. 

- M. Conforti, M.R. Rao and A. Sassano, "The equipartition polytope: Parts I & II," R. 194/195, IASI-CNR, Roma (Italy), October 1987.

<!-- page 33 -->

171 

_M. Padberg / The Boolean quadric polytope_ 

- R. Fortet, "L'algbbre de Boole et ses applications en recherche op6rationelle," _Cahiers du Centre d'Etudes de Recherche Op~rationelle_ 1 (1959) 5-36. 

- R. Fortet, "Applications de l'alg~bre de Boole en recherche op6rationelle," _Revue Francaise de Recherche Opdrationelle_ 4 (1960) 17-26. 

- E. Girlich and M. Kowaljow, _Nichtlineare Diskrete Optimierung_ (Akademie-Verlag, Berlin, 1981). 

- M. Grgtschel, L. Lovasz and A. Schrijver, "The ellipsoid method and its consequences in combinatorial optimization," _Combinatorica_ 1 (1981) 169-191. 

- M. Gr6tschel, L. Lovasz and A. Schrijver, "Polynomial algorithms for perfect graphs, _"Annals" of Discrete Mathematics_ 21 (1984) 325-356. 

- M. Gr/Stschel and Y. Wakabayashi, "Facets of the clique-partitioning polytope," Report no. 6, Institut fiir Mathematik, Universit~it Augsburg, June 1987. 

- P. Hammer (lvanescu), "Some network flow problems solved with pseudo-boolean programming," _Operations Research_ 13 (1965) 388-399. 

- P. Hammer (Ivanescu) and Y. Rosenberg, "Application of pseudo-boolean programming to the theory of graphs," _Zeitschrift fiir Wahrscheinlichkeitstheorie und Verwandte Gebiete_ 3 (1967) 163-176. 

- P. Hammer, P. Hansen and B. Simeone, "Roof duality, complementation and persistency in quadratic 0-1 programming," _Mathematical Programming_ 28 (1984) 121-155. 

- P. Hansen, "Methods of nonlinear 0-1 programming," _Annals of Discrete Mathematics_ 5 (1979) 53-70. N. Karmarkar, "A new polynomial-time algorithm for linear programming," _Combinatorica_ 4 (1984) 373-395. 

- L. Khachiyan, "A polynomial algorithm in linear programming," _Soviet Math. Doklady_ 20 (1979) 191-194. E. Lawler, "The quadratic assignment problem," _Management Science_ 9 (1963) 586-599. 

- R. Mahjoub, "On the stable set polytope of a series-parallel graph," _Mathematical Programming_ 40 (1988) 53-57. 

- G. Nemhauser and L. Trotter, "Vertex packings: Structural properties and algorithms," _Mathematical Programming_ 8 (1975) 232-248. 

- M. Padberg, "Essays in integer programming," PhD thesis, GSIA, Carnegie-Mellon University, Pittsburgh, April 1971. 

- M. Padberg, "On the facial structure of set packing polyhedra," Report 1-13, International Institute of Management, Berlin (West), April 1972a. 

- M. Padberg, "On the adjacent vertices cut," International Institute of Management, Berlin (West), May 1972b. 

- M. Padberg, "On the facial structure of set packing polyhedra," _Mathematical Programming_ 5 (1973) 199-216. 

- M. Padberg, "A note on zero-one programming," _Operations Research_ 23 (1975) 833-83% 

- M. Padberg, "Almost integral polyhedra related to certain combinatorial optimization problems," _Linear Algebra and Its Applications_ 15 (1956) 69-88. 

- M. Padberg, "On the complexity of set packing polyhedra," _Annals' of Discrete Mathematics_ 1 (1977) 421-434. 

- M. Padberg, "Zero-one decision problems," GBA-Report No. 76-29, April 1976, New York University. Published (in German) in: M. Beckmann et al. (eds.), _HandwiSrterbuch der Mathematischen Wirtschaftswissenschaften_ (Gabler-Verlag, Wiesbaden, 1978) pp. 187-229. 

- M. Padberg, "Covering, packing and knapsack problems," _Annals of Discrete Mathematics_ 4 (1979) 265-287. 

- M. Padberg, "Total unimodularity and the Euler-subgraph problem," _Operations Research Letters 7_ (1988) 173-179. 

- M. Padberg and M.R. Rao, "The travelling salesman problem and a class of polyhedra of diameter two," _Mathematical Programming_ 7 (1974) 32-45. 

- M. Padberg and M.R. Rao, "The Russian method for linear inequalities IIl: Bounded integer programming," July 1981. Report 81-39, GBA, New York University, New York. 

- M. Padberg and G. Rinaldi, "Optimization of a 532-city symmetric traveling salesman problem by branch-and-cut," _Operations Research Letters_ 6 (1987) 1-7. 

- J. Picard and D. Ratliff, "Minimum cuts and related problems," _Networks_ 5 (1975) 357-370. 

- J. Rhys, "A selection problem of shared fixed costs and networks," _Management Science_ 7 (1970) 200-207. L. Trotter, "Solution characteristics and algorithms for vertex packings," PhD thesis, Dept. for Operations Research, Cornell University, Ithaca, NY, January 1973.

<!-- page 34 -->

172 

   - _M. Padberg / The Boolean quadric polytope_ 

- L. Trotter, "A class of facet-producing graphs for vertex packing polytopes," _Discrete Mathematics_ 12 (1975) 373-391. 

- V. Trubin, "On a method of solution of integer linear programming problems of a special kind," _Soviet Mathematics Doklady_ 10 (1969) 1544-1546. 

- A. Williams, "Quadratic 0-1 programming using the roof dual with computational results," RUTCOR Report 8-85, Rutgers University, New Brunswick, N J, 1985. 

- L. Wolsey, "Further facet generating procedures for vertex packing polytopes," _Mathematical Programming_ 11 (1976) 158-163. 

- V. Yemelichev, M. Kovalev and M. Kraftsov, _Polytopes, Graphs and Optimization_ (Cambridge University Press, Cambridge, 1985). 

- E. Zemel, "Lifting the facets of zero-one polytopes," _Mathematical Programming_ 15 (1978) 268-277.
