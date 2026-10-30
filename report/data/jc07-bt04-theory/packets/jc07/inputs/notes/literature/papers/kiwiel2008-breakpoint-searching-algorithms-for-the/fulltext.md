<!-- page 1 -->

Raport Badawczy Research Report 

RB/77/2002 

Breakpoint Searching AIgorithms for the Continuous Quadratic Knapsack Problem K.C. KiwieI 

Instytut Badań Systemowych ~. Polska Akademia Nauk C, SYI~ themAS Rdesearfchs ~nstitute **.** a,.. Po IS ca emy o ciences

<!-- page 2 -->

POLSKA AKADEMIA NAUK **Instytut** Badań **Systemowych** 

ul. Newelska 6 

01-447 Warszawa 

tel. : (+48) (22) 8373578 fax: (+48) (22) 8372772 

Kierownik Pracowni zgłaszający pracę: Prof. dr hab. inż. Krzysztof C. Kiwiel 

Warszawa 2002

<!-- page 3 -->

# Breakpoint searching algorithms for the continuous quadratic knapsack problem* 

Krzysztof C. Kiwiell 

December 30, 2002 

##### Abstract 

We give several linear time algorithms for the continuous quadratic knapsack problem. We show that, out of the seven existing linear time algorithms, two can be improved, and the remaining five faił on simpłe counterexamples. 

Keywords. Nonlinear programming, eonvex programming, quadratie programming, separabie programming, singly eonstrained quadratie program. 

### **1 Introduction** 

The eontinuous quadratie knapsaek problem is definedby 

P: min _f(x):= !x_<sup>_T_</sup> _Dx_ - _aTx_ s.t. _bTx_ = _r, l:5 x_ :5 _u, (1.1)_ 

where _x_ is an n-veetor of variables, _a, b,l, u_ E R<sup>n</sup> , _r_ E R, _D_ = diag(d) with _d_ > 0, so that theobjeetive _f_ is strietly eonvex. Assuming P is feasible, let _x*_ denote its unique solution. 

Problem P has applieations in resouree alloeation [BiH81, BrS97, HoH95], hierarehieal produetion planning [BiH81], network flows [Ven91], transportation problems [CoH94], multieommodity network flows [HKL80,· NiZ92, ShM90], eonstrained matrix problems [CDZ86], integer quadratie knapsaek problems [BSS95, BSS96], integer and eontinuous quadratie optimization over submodular eonstraints [HoH95], Lagrangian relaxation via subgradient optimization [HWC74], and quasi-Newton updates with bounds [CaM87]. 

Specialized algorithms for P solve its dual problem by finding a Lagrange multiplier _t;_ that solves the equation _g(t)_ = _r,_ where _g_ is a monotone pieeewise linear funetion with _2n_ breakpoints (ef. §2). The earliest _O(nlogn)_ methods [HWC74, HKL80] sort the breakpoints initially, whereas the _O(n)_ algorithms [Bru84, CalVI87, NldP89, PaK90, CoH94, HoH95, MMP97] use rnedians of breakpoint subsets (see [BI(P93, JvleT93] for extensions); [PaK90] also proposed an approximate median version with an average-ease 

"Research supported by the State Committee for Scientific Research under Grant 4TIIA00622. tSystems Research Institnte, Newolska 6,01-447 Warsaw, Poland (kiwiel<Oibspan. waw.pf.) 

1

<!-- page 4 -->

performance of _O(n)._ Another class ofmethods with worst-case performance of _O(n_<sup>_2_</sup> _)_ [BiH8l, Zip80, IvIic86, Ven9l, RJL92, BSS96] employs variable fixing [LuG75]. 

This paper focuses on linear time algorithms for P. We introduce a breakpoint searching framework that is conceptually simpler than those in [Bru84, CaM87, MdP89, PaI{90, CoH94, HoH95, MIvIP97]. Among other things, we give modifications of the first two methods [Bru84, CaivI87] (with more efficient g-evaluations), and simple counterexamples for the remaining methods [MdP89, PaK90, CoH94, HoH95, MMP97], showing that they may deliver wrong solutions. 

The paper is organized as follows. Basic properties of P are reviewed in §2. QUI' simplest algorithm is introduced in §3 together with the standard g-evaluation of [Bru84, CaM87]. A more refined g-evaluation is derived in §4, and a complementary one in §5 (the latter extends and corrects sorne ideas in [CoH94, HoH95]). To ease comparisons with related methods, in §6 we state simplifications for quadratic resource allocation. Extensions of the two median approach of [Bru84] and the additional breakpoint removal of [CaM87] are discussed in §§7 and 8, respectively. Section 9 presents our counterexamples for the rnethods of [MdP89, PaK90, CoH94, HoH95, MMP97]. Finally, prelirninary computational results for large-scale problems are reported in §10. 

## **2 Basic properties of the problem** 

Viewing _t_ E lR as a rnultiplier for the equality constraint of P in (1.1), consider the Lagrangian primal solution (the minimizer of _J(x)_ + _t(bTx_ - _r)_ s.t. _l_ :::;. _x_ :::; _u)_ 



(where the min and max are taken componentwise), its constraint value 



and the associated multipliers for the constraintsI - _x_ :::; °and _x_ - _u_ :::; 0, respectively, 

_j.L(t)_ := max _{Dl_ - _a +tb,_ O} and _v(t):=_ max _{a_ - _tb- Du,_ O}. (2.3) 

Solving P amounts to solving _g(t)_ = _r_ for a multiplier lying in the optimal dual set 

_T*_ := { _t_ : _g(t)_ = _r_ } . (2.4) 

Indeed, invoking the Karush-Kuhn-Tucker conditions for P as in [CaM87, Thm 2.1], [HKL80, §2], [NiZ92, §1.2], [PaK90, Thm 2.1] gives the following result. 

Fact 2.1. _x*_ = _x(t) iff t_ E _T*. Further, the set T* is nonempty, and t, j.L(t)_ , _v(t) are Lagrange rnultipliers oj_ P _whenevcr t_ E _Ti,_ 

As in [Bru84], we assume for simplicity that _b_ > 0, because if _b,_ = °then _x,_ may be eliminated _(xi_ = nlin{nlax[li, _ai/di],_ tLi}), whereas if _b,_ < Othen we may replace _{Xi, tu, bi , li, Ui}_ by _-{Xi, tu, bi , Ui, li}_ (in fact this transformation may be _implicit)._ 

2

<!-- page 5 -->

<!-- Start of picture text -->
~ slope  -bUd.<br>/ slope -b·/d· ł l l<br>l<br><; Il<br>I Xi(t) Il<br>I bi li - - - - - - : - - - - - - - l<br>li - - - - - -1- ---- -;::..,. - --<br>o ti t~ o t~ l<br>(a) (b)<br><!-- End of picture text -->

Figure 2.1: (a) Illustration of _Xi(t)_ := min{max[li, _(ai_ - _tbi)/di],Ui}'_ (b) Illustration of _biXi(t)_ = min{rrlax[bil i , _(aibi_ - _tb;)/di], biUi}_ (for _b,_ > O). 

By (2.1)-(2.2), the function _g_ has the following _breakpoints_ 



with _ti_ ~ t~ (from _li_ ~ _u;_ and _b;_ > O), and each _Xi(t)_ may be expressed as 



Thus _g(t)_ is a continuous, piecewise linear and _nonincreasing_ function of _t_ (cf. Fig. 2.1). Hence the optimal set _T*_ of (2.4) is an interval (possibly infinite) of the form 

_T*_ = [ti, _tu]_ nR with ti:= inf{ _t_ : _g(t)_ = _r}, tu :=_ sup{ _t_ : _g(t)_ = _r}, (2.7)_ 

with _g(tl)_ = _r_ if _tl_ > -00, _g(tu)_ = _r_ if _tu_ < 00; clearly, _g(t)_ > _r_ iff _t_ < _tl, g(t)_ < _r_ iff _tu_ < _t._ Denoting the minimal and maximai breakpoints by t~in := mini _ti_ and t~nax := maxi _tL_ we have _g(t)_ = _bTU_ 2: _r_ for all _t_ ~ t~lin' _g(t)_ = _bTl_ ~ _r_ for all _t_ 2: t~ax' 

### **3 The breakpoint searching algorithm** 

As shown in §2, the search for an optimal _t,_ in _T*_ can be restricted to the breakpoint interval [t~in' t~ax]' The algorithm below generates successive nondecreasing underestimates _tL_ of tl and nonincreasing overestimates _tu_ of _tu_ by evaluating _g_ at trial breakpoints in _(tL, tu)_ until _tt._ and _tu_ become two consecutive breakpoints; then _g_ is linear on _[tL, tu],_ and _t;_ is found by interpolation. Let _N_ := {1: _n}._ 

AIgorithm 3.1. 

Step O _(Initiai'ion)._ Set _To_ := {t~hEN U _{tiliEN, T_ := _To, ti._ := -00, _tu :=00._ Step 1 _(Breakpoint selection)._ Choose _i_ in _T._

<!-- page 6 -->

Step 2 _(Computing g(t))._ Caleulate _g(t)._ 

Step 3 _(Optimality check)._ If _g(_ t) = _r_ then stop with _t;_ := t. 

Step 4 _(Lower breakpoint removal)._ If _g(t)_ > _r_ then set _tt._ := t, _T_ := _{t ET_ : t < _t}._ Step 5 _(Upper breakpoint removal)._ If _g(t)_ < _r_ then set _tu_ := t, _T_ := _{t_ E _T_ : _t_ < _t}._ 

Step 6 _(Stopping criterion)._ If _T_ i- 0 then go to Step 1; otherwise, stop with 



The following eomments elarify .the nature of the algorithm. 

Remarks 3.2. (a) At eaeh iteration in Step 2 we have _tL_ < _tu, T*_ C _[tL, tul_ and _i_ E _T = To_ n _(tL,tu)_ (this follows by induetion from the properties of _g_ given in §2). 

(b) To compute _g( t)_ efficiently, we may partition the set _N_ into the following sets 



whieh are disjoint beeause _tL_ < _tu_ and _tiL_ ::; t~ _._ .Further, we have 

_I=IlUlu_ with Il:={i:t~E(tL,tu)},' _Iu:={i:tYE(tL,tu)},_ (3.3) and _T_ = {t~}iEIl U _{ti}iEl u ;_ henee III ::; ITI. Thus, by (2.2), (2.6) and (3.2), 



where 



Setting _I_ := _N, p, q,_ s := Oat Step O, at Step 6 we may update _I, p, q_ and s as follows: 

for i E _I_ do 



This update and the calculation of _g(t)_ require order III ::; ITI operations. 

(c) When _T_ beeomes empty, then _I_ = 0in (3.4), sa _gis_ linear on _[tL, tul_ and (3.1) yields _g(t*)_ = _r._ Note that _g(tL)_ and _g(tu)_ ITIUSt have been evaluated earlier; indeed, _tu_ = 00 would imply _tL_ = t~ax and _g{tL)_ = _bTZ_ ::; _r,_ eontradieting _g(tL)_ > _r;_ similarly _it._ = -00 would yield _tu_ = t~in and _g(tu)_ = _bTU_ ;?: _r,_ another eontradietion. Alternatively, (3.4) with _1=0_ shows that (3.1) is equivalent to 



(d) Sinee eaeh iteration reduees the set _T,_ Algoritlun 3.1 must terminate with _t;_ E _T*;_ then _x*_ = _x(t*)_ (ef. Faet 2.1) is reeovered via (2.1) in order _n_ operations (cf. (2.6)). 

4

<!-- page 7 -->

The choice of _i_ in _T_ at Step 1 is crucial for efficiency, as explained below. 

Remarks 3.3. (a) For an arbitrary choice of _i,_ AIgoritlun 3.1 requires order _n_<sup>_2_</sup> operations in the worst case. The complexity can be improved to order _n_ by selecting _i_ ·as the median of _T,_ which requires order _ITI_ operations; see, e.g., [AHU74, §3.6], [CLR9D, §10.3), [BFP+72, SPP76]. Thus the complexity of each iteration is _O(ITI)._ Since _ITI_ is originally _2n_ and is halved at each iteration, the algoritlun makes O(logn) iterations in time _O(n)._ 

(b) As suggested by [PaI<9D], in practice it may be preferable to choose _i_ in _T_ at random, with an expected number of iterations of O(logn) in an expected time _O(n),_ which can be derived as in [AHU74, Thm 3.11], [CLR90, _§lD.2]._ 

We now briefly describe several useful rnodifications. 

Remarks 3.4. (a) Step O may set tŁ := t~lin' _tu_ := t~ax' _T_ := _To_ n (tŁ, _tu),_ terminating with _t;_ := _tt._ if g(tŁ) = _r,_ Ol' _t;_ := _tu_ if _g(tu)_ = _r,_ Ol' _t;_ given by (3.8) if _T_ = 0. 

(b) If the set of fixed variables _L_ = := {i : _li_ = _Ui}_ is nonempty, at Step O we may set _I_ := _N_ \ _L=, T_ := {tL _ti}iE],_ with _L_ replaced by _L_ U _L=_ in (3.2) and (3.6) and _M, U, I_ modified accordingly, terminating with _t;_ given by (3.8) if _T_ = 0. 

(c) An extension to infinite bounds is easy, sinee t~ = 00 iff _li_ = -00, _ti_ = -00 iff _ii,_ = 00. Starting with _it._ := -"00, _tu_ := 00 (Ol' _ii._ := t~in' _tu_ := t~ax as in (a)), Step O may set _T_ := {t~hE/1 U {ti}iE/u with Ił, _111,_ given by (3.3), terminating with _t;_ given by (3.8) if _I_ = 0. Thus infinite breakpoints are effectively ignored. 

## 4 More **refined updates** 

In a simple implementation based on (3.4)-(3.7), certain sums of (3.5) are repeated in (3.7). We now give a more refined version of Algorithm 3.1 that eliminates these redundancies. Our refinement consists in using the following partition of _I_ (cf. (3.3)) 





with _I_ = _i;_ U Jł U _i;_ Ił = _i:_ U Jł, _lu_ = _i;_ U _i:_ Thus _i;_ = Ił n _lu,_ Jł = Ił \ _lu_ and _J u_ = _lu_ \ Ił index the middle, left and right breakpoints of _T_ = {t~}iEJmU.J1 U {ti}iEJmUJu' To shorten notation, for any subsets _!VI, L,_ (; of _N,_ we let 



Algorithm 4.1. 

Step O _(Initiation)._ Set _t t._ := -00, _tu_ := 00 (Ol' _tt._ := t~liIP _tu_ := t~nax asin Rems, 3.4(a,c)), _T_ := {t~hEJmUJI U {ti'}iEJmUJu with _Jm , JI, J u_ given by (4.1), _p_ := _p(1\1)_ , _q_ := _q(A1),_ 8 := _81(L)_ + _8 u (U)_ with 1\1, _L, U_ given by (3.2). If _I_ = 0, stop with _t;_ given by (3.8). Step 1 _(Breakpoint selectiotu,_ Choose _i_ in _T._ 

5

<!-- page 8 -->

Step 2 _(Computing g(t))._ Set _.il m_ :== {i _EJm_ : _ti_ :::; t :::; t~}, _NIL_ :== {i E _Ji_ : t ::; t~}, _ilu_ :== {i E _L;_ : _ti_ :::; _t}, L_ :== {i E _I,_ : t~ < _t}, U_ :== {i E _lu_ : _t_ < _ti}, fi_ :== _p_ + _p(NIm )_ + _p(M 1)_ + _p(N/u )_ , _ij_ :== _q_ + _q(!\lm )_ + _q(!\1 1)_ + _q(N/u), s_ :== _s_ + _sl(L)_ + _Su(U), g(t)_ == _(fi_ - _tij)_ + _s._ 

Step 3 _(Optimality check)._ If _g(i)_ == _r_ then stop with _t;_ :== _t._ 

Step 4 _(Lower breakpoint removal)._ If _g(t)_ > _r_ then set _tL_ :== _t, T_ :== {t E _T :i_ < _t}, p_ :== _p_ + _p(1\lu )_ , _q_ :== _q_ + _q(NIu )_ , _il_ :== {i E _lt_ : t~ == _t},_ s :== s + _sl(L)_ + _sl(ii)._ 

Step 5 _(Upper breakpoint removal)._ If _g(t)_ < _r_ then set _tu_ :== _t, T_ :== {t E _T_ : t < _t}, p_ :== _p_ + _p(1\1t), q_ :== _q_ + _q(Ml), t;_ :== {i E _lu_ : _ty_ == _t},_ s :== s + _su(U)_ + _su(iu)._ Step 6 _(Stopping criterion)._ If _T =10_ then go to Step 1, else stop with _t;_ given by (3.8). 

The sums in Step 2 require a single sean of _I_ == _J m_ U _Ji_ U _J u ;_ another sean suffiees for updating _J m ,_ Jland _J u_ at Step 4 or 5 (ef. (4.1); for brevity, explieit updates are omitted). The work of Step 2 is eomparable to that in using (3,.4)-(3.5); however, relative to (3.7), Steps 4 and 5 save the work needed for (re)eomputing the sums _p(M u ) , q(M u ) ,_ etc., available from Step 2. Thus the effieieney estimates of Remarks 3.3 remain valid for Algorithm 4.1. It remains to show that the algorithm is eorreet. 

Theorem 4.2. _AIgorithm_ 4.1 _terminates witk_ t*E _T*._ 

Proof. To validate the ealeulation of _g(t)_ at Step 2, suppose _t_ E _(tL,tu)_ and (3.6) holds (this is true initially; ef. Step O). Then (3.3) and (4.~) imply that _Mm' Mt_ and _Mu_ form a partition of _M_ :== {i E _I_ : _ti_ ::; _t_ :::; t~}, with _Mm_ == M n _Jm, Mt_ == _M_ n _Ji, Mu_ == M n _Je,_ whereas _M_ together with _L_ == {i E _I_ : t~ < _t}_ and _U_ == {i E _I_ : _t_ < _ty}_ (use _t-t._ :::; _t_ :::; _tu)_ form a partition of _I._ Henee (3.5) and (4.2) yield 

L _biXi(i)_ == _p(it)_ - _tq(M)_ + _stel)_ + _Su(U)_ iEl 

== _p(Mm)_ + _p(Mt)_ + _p(Mu)_ - _t [q(Mm)_ + _q(Mt)_ + _q(Mu)_ ] + _stel)_ + _Su(U)._ 

Comblning this with (3.4) and (3.6)shows that Step 2 eomputes _g(t)_ eorreetly. 

Thus, as long as (3.6) holds, Algoritlun 4.1 may be identified with Algorithm 3.1. We now show that (3.6) is maintained by the updates of Steps 4 and 5, using superseript + for the updated quantities, e.g., _»'._ 

First, suppose tŁ == _E_ at Step 4. Sinee _tt._ ::; tt and _tu_ doesn't ehange, _U+_ == _U_ by (3.2) and _I_ \ _I+_ splits into 1\/+ \ 1\/ and _L_ + \ _L._ The first set _NI+_ \ _NI_ eonsists of i E 1 sueh that _ti_ :::; _t_ ::; t~ and _ti_ :::; _tu_ ::; tL so, sinee _ti_ < _tu_ Vi E _I,_ it eoineides with the interseetion of _M_ and {i E _I_ : _tu_ :::; t~} == _J u_ (ef. (4.1)), whieh is _Mu._ The second set _L+_ \ _L_ equals _L_ :== {i E _I_ : t~ :::; _t} (t!_ == i), with _L_ == {i E _Ii_ : t~ ~ _E}_ (using _t_ < _tu_ in (3.3)). Thus _M+_ == 1\1 U _itu_ with _M_ n _Mu_ == 0, _L+_ == _L_ U _L_ with _L_ n t == 0, _U+_ == _U._ Furthel', t == _L_ U _t,_ with _L_ n _i l_ == 0. Combining the preeeding relations with (3.6) and (4.2) gives _p+_ == _p(1\/)_ + _p(1\lu )_ == _p(Jv/+), q+_ == _q(Jv/)_ + _q(ilu )_ == _q(M+), s+_ == _sl(L) +su(U)+sl(L)_ == _sl(L+)+su(U+)._ Thus (3.6) holds for the updated quantities. 

6

<!-- page 9 -->

Next, suppose _tt_ = Eat Step 5. Since _tt_ ::; _tu_ and _ti._ doesn"t change, _L+_ = _L_ by (3.2) and _I_ \ _I+_ splits into _1\11+_ \ _A;J_ and _U+_ \ _U._ The first set _1\11+_ \ _1\;J_ consists of i E _I_ such that _ti_ ::; E::; t~ and _ti_ ::; _tL_ ::; t~, so, since _tL_ < t~ Vi _El,_ it coincides with the intersection of _lVI_ and {i E _I_ : _ti_ ::; t _L}_ = _Ji_ (cf. (4.1)), which is _lVIl._ The second set _U+_ \ _U_ equals _U_ := {i E _I_ : E::; _ti} (tt_ = _E),_ with _U_ = {i E _lu_ : E::; _ti}_ (using _tt._ < _i_ in (3.3)). Thus _M"_ = _1\11_ U _lVIl_ with _1\11_ n _lVIl_ = 0, _U+_ = _U_ u _U_ with _U_ n _U_ = 0, _L+_ = _L._ Further, _U_ = _U_ u _t,_ with _U_ n _t;_ = 0. Combining the preceding relations with (3.6) and (4.2) gives _p+_ = _p(M)_ + _p(lCifl)_ = _p(1\II+), q+_ = _q(A!f)_ + _q(lVIl)_ = _q(1\;J+),_ s+ = _sl(L)+su(U)+su(U)_ = sł(L+)+su(U+)' Thus (3.6) holds for the updated quantities. It follows by induction that (3.6) always holds at Steps 2 and 6. 

Upon termination with _T_ = 0, _t;_ E _T*_ by Remark 3.2(c). D 

### **5 Decrementing updates** 

Algorithm 4.1 works with the quantities _p_ = _p(M), q_ = _q(M),_ s = Sł _(L)_ + Su _(U),_ incrementing them when _M, L_ and _U_ grow. Using the set (cf. (3.2), (3.3)) 

_1 111_ := { i : _tL_ < t~ and ty _<tu}_ = 1 U _M_ = Ił U _lu_ U _Aif, (5.1)_ 

we now describe a version of Algorithm 3.1 that employs the redefined quantities 

_p_ = _P (IlvI_ ), _q_ = _q(llvI_ ) and s = _sl(L)_ + _su(U),_ (5.2) 

decrementing _p_ and _q_ when _IlvI_ shrinks. 

AIgorithm 5.1. 

Step O _(lnitiation)._ Set _ti._ := -00, _tu_ := 00 (Ol' _tL_ := t~lin' _tu_ := t~ax as in Rems. 3.4(a,c)), _T_ := {t~}iEIl U _{ti}iElu_ with _li, lu_ given by (3.3), set _p, q,_ s via (5.1)-(5.2) with _I,M, L, U_ given by (3.2). If _I_ = 0 then stop with _t;_ given by (3.8). 

Step 1 _(Breakpoint seleciioti)._ Choose _i_ in _T._ 

Step 2 _(Computing g(t))._ Set _L_ := {i 'E Ił : t~ < _i}, U_ := {i E _lu_ : _t_ < _ti}, fi_ := _p_ - _p(t)_ - _p(U), ij_ := _q_ - _q(L)_ - _q(U), s_ := 8 + 8ł(t) + _8u(U), g(t)_ = ('fi - _tij)_ + _s._ 

Step 3 _(Optimality check)._ If _g(_ i) = _r_ then stop with _t;_ := _i._ 

Step 4 _(Lower breakpoint removal)._ If _g(t)_ > _r_ then set _tL_ := _t, T_ := _{t_ E _T_ : E< _t},_ ił := {i E Ił : t~ = _E}, p_ := _p_ - _p(t)_ - _p(il), q_ := _q_ - _q(L)_ - q(ił), _s_ := _s_ + sł(L) + sl(ił), Ił := {i E _I l_ : E< t~}, _t;_ := {i E _lu_ : E< _ti}._ 

Step 5 _(Upper breakpoint removal)._ If _g(i)_ < _r_ theri set _tu_ := E, _T_ := {t E _T_ : t < _i}, i;_ := {i E _lu_ : _ti_ = _t}, p:= p-p(U) -p(iu ) , q_ := _q- q(U)_ - _q(iu ) , s_ := _s+ su(U)_ + _su(iu),_ Ił := {i E _I l_ : t~ < _E}, lu_ := {i E _lu_ : _ti_ < _E}._ 

Step 6 _(Stopping criterion)._ If _T#-0_ then go to Step 1, else stop with _t;_ given by (3.8). 

The work of Step 2 in computing 'fi, _ij_ is proportional to _ILI_ + _IUI,_ whereas that of Algorithm 4.1 is proportional to IJVfl, with I _lVII_ + Iti + IUI = III (cf. the proof of Tlun 4.2). Hence again the efficiency estimates of Remarks 3.3 remain valid, and we only need to show that the algoritlun is correct. 

7

<!-- page 10 -->

Theorem 5.2. _Algorithm_ 5.1 _terminates uiiih. t;_ E _T*._ 

Proof. To validate the calculation of _g(t)_ at Step 2, suppose _i_ E _(tL,tu)_ and (5.2) holds (this is true initially; cf. Step O). Using (2.6), (3.2), (3.3), (4.2), (5.1) and (5.2), we may express _g (t)_ : = ~iEN _bix, (i)_ as 



where in the notation of Step 2 (with _L, U_ C _IlvI, L_ n _U_ = 0 from _ti_ ~ tD we have 



Relations (5.3) and (5.2) show that Step 2 computes _g(t)_ correctly. 

Thus, as long as (5.2) holds, Algorithm 5.1 may be identified with Algorithm 3.1. We now show that (5.2) is maintained by the updates of Steps 4 and 5, using superscript + for the updated quantities, e.g., _p+._ 

First, suppose _tt_ = _E_ at Step 4. Let _L_ := {i E Ił : t~ ~ i}. Then _IM_ = _rJj_ U _L_ with _rt_ = {i : _E_ < t~ and _ti_ < _tu}_ and _rJj_ n _L_ = 0 by (5.1) and (3.3), whereas the partition (3.2) yields _L_ U _U_ = _N_ \ _IM_ and _L+_ U _U+_ = _N_ \ _rJj_ with _U+_ = _U_ and _L_ n _U_ = 0, so _L+_ = _LUL_ with _LnL_ = 0. Further, _L_ = _Lot,_ with _i.r.t,_ = 0 at Step 2. Combining the preceding relations with (5.2) and the rules of Step 4 gives _p+_ = _p(IM)_ - _pel)_ = _pelt), q+_ = _q(IM)_ - _q(L)_ = _q(lt),_ s+ = sł(L) + _Su(U)_ + sł(L) == sł(L+) + _su(u+),_ Thus (5.2) holds for the updated quantities. 

Next, suppose _tt_ = _i_ at Step 5. Let (; := {i E _lu_ : _i_ ~ _ti}._ Then _IM_ = _lt_ U (; with _lt_ = {i : _tt._ < t~ and _ti_ < _E}_ and _rt_ n (; = 0 by (5.1) and (3.3), whereas the partition (3.2) yields _L_ U _U_ = _N\ IM_ and _L+_ U _U+_ = _N_ \ _It_ with _L+_ = _L_ and (; n _L_ = 0, so _u:_ = _U_ U (; with _U_ n _U_ = 0. Further, (; = _u_ U _t;_ with _U_ n _t;_ = 0 at Step 2. Combining the preceding relations with (5.2) and the rules of Step 5 gives _p+_ = _P(IM)-P(U) =p(l"t), q+_ = _q(IM)_ - _q(i))_ = _q(lt),_ s+ = _sl(L)_ + _Su(U)_ + _Sl(i))_ = _sl(L+)_ + _Su(U+)._ Thus (5.2) holds for the updated quantities. 

Thus, by induction, (5.2) always holds at Steps 2 and 6. 

When _T_ = {t~}iEIL U _{ti}iElu_ becomes empty, Ił = _lu_ = 0. Then (3.3) and (5.1) show that (5.2) with _IM_ = _M_ reduces to(3.6), so _t;_ E _T*_ by Remark 3.2(c). D 

Remark 5.3. An _asymmetric_ version of Algorithm 5.1 is obtained by replacing _L_ with _t_ := {i E _Ii:_ t~ ::; _E}_ at Steps 2 and 4 with ił omitted; alternatively we may replace _U_ by _i)_ := {i E _lu_ : _E_ ~ _tit},_ omitting _pfiu),_ etc. In fact both replacements may be used whenever _l_ < _u_ (since (5.3b) with _L, U_ replaced by _L,_ (; only needs _L_ n (; = 0). 

8

<!-- page 11 -->

## 6 Sirnplifications for quadratic resource allocation 

The quadratic resource allocation (QRA) problem is a special instance of P with _li_ = O and _u;_ = 00 for all i. In this case Algoritlun 4.1 simplifies as follows (cf. Rem, 3.4(c)). 

AIgorithm 6.1 (for QRA: _li_ = O, _u;_ = 00 Vi E _N)._ Step O _(Initiation)._ Set _tt._ := ""-00, _tu_ := 00, _I_ := _N, T_ := {t~}iEN, _p_ := O, _q_ := O, _s_ := O. 

Step 1 _(Breakpoint selection)._ Choose _t_ in _T._ 

Step 2 _(Computing g(t))._ Set _M_ := {i E _I_ : _t_ :s; t~}, fi := _p_ + _p(NI), ij_ := _q_ + _q(M), g(t)_ = fi - tą. 

Step 3 _(Optimality check)._ If _g(_ i) = _r_ then stop with _t;_ := _t._ 

Step 4 _(Lower breakpoint removal)._ If _g(t)_ > _r_ then set _t L_ := _t, T_ := _{t_ E _T_ : _t_ < _t}, I_ : = {i E _I_ : _t_ < t~}. 

Step 5 _(Upper breakpoint removal)._ If _g(t)_ < _r_ then set _tu_ := _t, T_ := _{t_ E _T_ : _t_ < _t}, p:=_ fi, _q:= ij, I_ := {i E _I:_ t~ < _t}._ 

Step 6 _(Stopping criterion)._ If _T i=_ 0 then go to Step 1, else stop with _t;_ given by (3.8). 

Also Algorithm 5.1 may be simplified as follows. 

Algorithm 6.2 (for QRA: _li_ = O, _Ui_ = 00 Vi E _N)._ Step O _(Initiation)._ Set _ti._ := -00, _tu_ := 00, _I_ := _N, T_ := {t~}iEN, _p:= peN), q_ := _q(N), s:=_ O. 

Step 1 _(Breakpoint selection)._ Choose _t_ in _T._ 

Step 2 _(Computing g(i))._ Set t := {i E _I_ : t~ < _t},_ fi := _p_ - _p(L),_ ą := _q_ - _q(L), g(t)_ = fi - tą. 

Step 3 _(Optimality check)._ If _g(t)_ = _r_ then stop with _t;_ := _t._ 

Step 4 _(Lower breakpoint removal)._ If _g(t)_ > _r_ then set _tt._ := _t, T_ := _{t_ E _T_ : _t_ < _t}, l_ := {i E _I_ : t~ = _t}, p_ := fi - _pel), q_ := _Ej_ - _q(l), I_ := {i E _I_ : _t_ < t~}. 

Step 5 _(Upper breakpoint r'emoval)._ If _g(t)_ < _r_ then set _tu_ := _t, T_ := _{t_ E _T_ : _t_ < _t}, I_ := {i E _I_ : t~ < _t}._ 

Step 6 _(Stopping criterion)._ If _T i=_ 0 then go to Step 1, else stop with _t;_ given by (3.8). 

Note the complementary features of both algorithms, and their modifications discussed below. 

Remarks 6.3. (a) For _Nr_ := _{'i_ E _I_ : _t_ < t~} and _l_ := {i E _I_ : t~ = _t},_ we have _NI_ = _il_ U _l_ with _NI_ n _l_ = 0, and _pel)_ - _tq(l)_ = Ofrom _(ai_ - t~bi)/di = _li_ = OVi E _l;_ thus _p(NI)_ - _tq(NI)_ = _p(NI)_ - _tq(l\l)._ Hence _NI_ may replace _NI_ at Step 2 of Algorithm 6.1, but then Step 5 must set _p_ ':= fi + _pel), q_ := ą + _q(l)._ 

(b) In the asymmetric version of Algoritlun 6.2 (cf. Rem, 5.3), _L_ := {i E _I_ : t~ :s; _t}_ replaces t at Step 2, and Step 4 sets _p_ := fi, _q_ := _Ej._ 

g

<!-- page 12 -->

### 7 **A double-median approach** 

In the spirit of [Bru84, §3], we now consider a modification of AIgoritlun 3.1 in which Steps 1-5 are replaced by a call to the following procedure that may update both _tL_ and _tu._ 

Procedure 7.1. 

Step o: Set _i:=_ median{t~hEI' If _tu_ ~ _i_ then go to Step 4. 

Step 1: If _g( i)_ = _r_ then stop with _t;_ := _i._ 

Step 2: If _g(i)_ > _'I'_ then set _ii._ := _i_ and exit, else set _tu_ := _i._ 

Step 3: Set _G:=_ {i E 1: _tLty_ ~ _(tL,tU)}'_ If IGI ~ łl11 then exit. 

Step 4: Set _t:=_ median{tY}iEb where _j_ := {i E 1 : _i_ ~ t~}. 

Step 5: If _g(t)_ = _r_ then stop with _t;_ := _t._ 

Step 6: If _g(t)_ > _r_ then set _tt._ := _t,_ else set _tu_ := t. 

After _tL, tu_ are updated to _tt, tt,_ 1 is updated to 1+ via (3.3). 

Lemma 7.2. _Procedute_ 7.1 _eitherterminates or finds n, tt suchthat_ 11+1 ~ ~111. 

Proof. At Step 0, _tt._ < _i_ because _t t:_ < t~ Vi E 1by (3.2). If Step 2 exits with tt = _i,_ then {i E 1 : t~ ~ _i}_ C _L_ + C 1 \ 1+; otherwise, _tu_ is decreased to _i._ If Step 3 exits then C = _I_ \ _1+._ If Step 4 is entered from Step 3, then _t_ E _(tL, tu)._ Indeed, _t_ ~ _tL_ would imply _CM_ := {i Ej: ty ~ _t}_ C _C_ using _tu_ = _i,_ with ICMI ~ ~Ijl ~ łlII, whereas _tu_ .~ _t_ would yield _Cu_ := {i _Ej: t_ ~ _ty}_ C _C_ with _ICul_ ~ ~Ijl ~ ł111, contradicting ICI < łlII· Also _t_ E _(tL,tu)_ if Step 4 is entered from Step 1 with _tu_ ~ _i,_ since by (3.3), _tu_ ~ _i_ ~ t~ Vi E _j_ implies ty E _(tL,tu)_ Vi E _j_ and hence _t_ E _(tL,tu)._ If _tt_ = _t_ at Step 6 then _CM_ := {i Ej: ty ~ _t}_ C _NI+_ from _j_ C {i E _I_ : _tt_ ~ t~}, with ICMI ~ łlII. Otherwise _tt_ = _t_ yields _Ch:=_ {i Ej: _t_ ~ _ty}_ C _U+_ with I _Gh·1_ ~ ł111. In each case _1\1+_ contains a set of cardinality at least ł111; hence 11+1 ~ ~III. D 

Remarks 7.3. (a) The exits in Steps 2 and 3 of Procedure 7.1 are intended to save work in finding _t_ and _g(t)._ Note that ICI is easily determined while computing _g(i)._ Both exits may be replaced by an exit at Step 4 when _t_ ~ _(tL, tu),_ still ensuring 11+1 ~ ~111; this version corresponds to the algorithm in [Bru84, §3]. 

(b) Procedure 7.1 requires order _III_ operations for _g(i)_ and _g(t)_ computed via (3.4)(3.7) as in [Bru84, §3], 01' as in Algorithms 4.1 and 5.1. Of course, _I_ =' 0 serves as the stopping criterion. Since III is initially _n_ and is reduced by at least a quarter at each iteration, the overall complexity is _O(n)_ as in the single median versions of Algorithms 3.1,4.1 and 5.1. 

10

<!-- page 13 -->

## 8 Removing more breakpoints at each iteration 

Consider the following modification of Algorithm 3.1 which removes rnore breakpoints from the set _T_ as in [CalvI87, Alg. 2.3]. Replace Steps 4 and 5 by 

Step 4' _(Lower breakpoint removal)._ If _g(t)_ > _r_ then find the right adjacent breakpoint _l_ : = min _{t_ E _T_ : t < _t};_ if _l_ < 00 and _g(l)_ > _r_ then set _t L_ := _l, T_ := _{t_ E _T_ : _l_ < _t},_ else set _t t._ := t, _tu_ := rnin{tu, _l}_ and stop with _t;_ given by (3.1), Ol' (3.8) if _tu_ = 00. 

Step 5' _(Upper breakpoint removal)._ If _g(t)_ < _r_ then find the left adjacent breakpoint _l_ := lnax{t E _T_ : t < _t};_ if _l_ > -00 and _g(l)_ < _r_ then set _tu_ := _l, T_ := {t E _T_ : t < _l},_ else set _tt. >_ max{tL, _l}, tu :=t_ and stop with _t;_ given by (3.1), Ol' (3.8) iftL = -00. 

By (2.6) and (3.4), because t and _l_ are _consecutive_ breakpoints, we may compute 



in order III operations. Thus the complexity estimates of Remarks 3.3 remain valid. Vet, relative to the original version, this modification will typically rernove only one more breakpoint; it is not elear whether this is worth the additional effort in finding _l_ and _g(l)._ The version of [CaM87, Alg. 2.3] is less aggressive, setting _T_ := {t E _T_ : _l_ :::; _t}_ in Step 4' and _T_ := {t E _T_ : t :::; _l}_ in Step 5'. 

Ałgorithms 4.1 and 5.1 may be modified similarIy, using 



for _ij_ available from Step 2. Of course, _l_ replaces t in Steps 4 and 5. More specifically, let ił := {i E Ił : t~ = _l}, i;_ := {i E _lu: ti_ = _l},_ Jł : = {i E _Ji_ : ti = _l},_ Ju := {i E _J u_ : _ti_ = _l}._ In AIgorithm 4.1, _p, q, s_ increase by _p(Ju ) , q(Ju ) ,_ sł(ił) in Step 4, and by p(Jł), _q(Jl ) ,_ sł(iu ) in Step 5, respectively. In Algorithm 5.1, subtract p(ił), q(ił) from _p, q,_ and add sł(ił) to s in Step 4, and do the same in Step 5 with ił replaced by _i;_ The derivation of these updates and of (8.2) is quite long, and hence omitted. 

## 9 Relations with other methods 

#### 9.1 Dangerous modifications 

Steps 4 and 5 of Algorithm 3.1 reduce _T independently_ of how _i_ E _T_ is chosen. The following examples (cf. Figs. 9.1-9.2) illustrate the need for such reductions when _i_ := median(T) at Step 1. Let _e_ := (1, ... , 1) E lR<sup>n</sup> denote the unit vector. 

Example 9.1. Suppose Steps 4 and 5 of AIgorithm 3.1 set _T_ := _T_ n _[tL, tu]._ For the problem with _n_ = 3, _d_ = _b_ = e, _a_ = 0, _r_ = -1, _l_ = (O, -1, -2), _u_ = 0, we have _T*_ = {0.5}' and _To_ = {O, 1,2,0,0, O}, but this version willloop infinitely with t == O, _g(t)_ = o. 

11

<!-- page 14 -->

<!-- Start of picture text -->
o 2 XI(t) =0<br>Xl  (t) = X2(t)<br>X3(t) = l<br>X2(t)<br>-l X4(t)  = X5(t)<br>X3(t) -1 O<br>-2 ---------<br>O t; 2<br>g(t)<br>-3 ---------~-----<br>(a) (b)<br><!-- End of picture text -->

Figure 9.1: (a) Illustration of Example 9.1. (b) Illustration of Example 9.2. 



<!-- Start of picture text -->
--------- 0.2 2<br>X2(t)<br>0.1 X3(t) xl(t)=:---- X3(t)<br>Xl(t) X2(t) , ,<br>-0.2 -0.1 O 0.1 0.2 -1 O 2<br>I ----------- 1  =1' I 5<br>l ,<br>l I<br>Il 0.3 g(t) II 2<br>t:  : 0.1 :1'= 1<br>-0.2 -0.1 O 0.1 0.2 -1 O t; = 1 2<br>(a) (b)<br><!-- End of picture text -->

Figure 9.2: (a) Illustration of Example 9.3. (b) Illustration of Example 9.4. 

12

<!-- page 15 -->

Example 9.2. Consider QRA with _n_ = 5, _d_ = _b_ = e, _a_ = (1,1,0, O, O), _r_ = 1, _T* =_ {0.5}. Algorithm 6.2, starting with _T_ = {l, 1, O, O, O}, generates _tL_ = _i_ = 0, _T_ = {l, l}, _I_ = {l, 2}, then _tu_ = _E_ = 1, _T_ = 0, tenninating with _t;_ = 0.5. Now, suppose Step 5 sets _T_ := _{t_ E _T_ : _t_ :::; _E}, I_ := {i E _I_ : t~ :::; _E},_ and Step 6 stops if _ITI:::;_ 1. This version loops infinitely with _tu_ == _E_ == 1, _T_ = {l, l}. 

Example 9.3. Consider QRA with _n_ = 3, _d_ = _b_ = e, _a_ == (0,0.1,0.2), _r_ = 1, _T*_ = {-~}. Algorithm 6.1, starting with _T_ = {O, 0.1, 0.2}, generates _tu_ = _i_ == 0.1, _T_ = {O}, _P_ = 0.3, _q_ = 2, then _tu_ = _t_ = O, _T_ == 0, _p_ = 0.3, _q_ = 3, terminating with _i;_ = _-lo._ Now, suppose that when _E_ = t~ł, at Step 1 for some m E _I,_ Step 4 sets _T:= {t_ E _T: t_ < _t}U{i}, I_ := {i E _I_ : _i_ < t~} U { m }, Step 5 sets _T_ : = _{t_ E _T_ : _t_ < E} U { _E}, I_ := {i E _I·:_ t~ < _t}_ U _{m},_ and Step 6 stops if _ITI:::;_ 2. Then the first iteration terminates with _t;_ = -~. 

As will be seen, several methods faił on the following simple example. 

Example 9.4. Consider QRA with _n_ = 3, _d_ = _b_ = e, _a_ = (O, O, 2), _r_ = 1, _T*_ = {l}. Algorithms 6.1 and 6.2, starting with _T_ = {O, O, 2}, generate _tt._ = _t_ = O, _T_ = {2}, then _tu_ = _i_ = 2, _T_ = 0, terminating with _t;_ = 1. 

#### 9.2 The algorithm of Pardalos and Kovoor 

In our notation, the algorithrn of [PaK90, §2], starting with _T_ := _To_ U {-oo, oo}, sets _i_ := medianfF}, computes _g(E)_ via (3.4), sets _tt._ := _t_ if _g(E)_ ~ _r, tu_ := _E_ if _g(t)_ :::; _r, T_ := _T_ n _[tL, tu),_ updating _p, q, s_ as in (3.7) until _I_ = 0. First, without reducingT, it loops on Exarnple 9.1. Second, the updates of (3.7) are _not_ valid when _tt._ = _tu;_ this makes it failon the following example. 

Example 9.5. For _n_ = 2, let _d_ = _b_ = e, _a_ == 0, _r_ = -2, _l_ = (-2, -2), _u_ = (-1, O). Then _T*_ = {1} (cf. Fig. 9.3) and _x*_ = (-1, -1), but the algorithm of [PaK90, §2] delivers the wrong solution (-0.5, -0.5). 

#### 9.3 The algorithm of Cosares and Hochbaum 

In our notation, the algorithm of [CoH94, §1.2J differs from Algoritlun 6.2 in two (crucial) aspects. First, assumming implicitly that _III_ = 1 in Step 4, it fails on Example 9.4 (producing _t;_ = -0.5). Second, it employs the modification of Example 9.2; hence it cycles on that example. 

#### 9.4 The algorithm ofMaculan and de Paula 

In our notation, the algorithm of [MdP89] differs from Algoritlun 6.1 in two aspects (note that Step 3 in [:rvIdP89, §3]should set _S_ := _{xilj_ E _J})._ First, it employs the modification of Example 9.3, but only stopping in Step 4 if ITI :::; 2, or in Step 5 if _ITI_ :::; 1; hence it cycles on that example (assuming medianjO, O.l} = 0.1). Second, its calculation of _g(t)_ is wrong: it tenninates on Example 9.4 with _t;_ = -1. 

13

<!-- page 16 -->

<!-- Start of picture text -->
o 2 ------~~~~-------------- 3<br>ł I<br>:  X2(t):<br>-1 I I<br>I<br>I<br>I<br>Xl(t) l<br>-2 --------- I<br>O t; = 1 2 -5 -4 -3 - 2 -1 O<br>ł<br>ł<br>-1 I ł ------------------------ 9<br>ł I ------------------- 8<br>I<br>ł I -------------- 6<br>r'  =-2 ł<br>I ł g(t)<br>II ł 3<br>-3 Il II I 2=r<br>I I I 1<br>ł g(t)<br>-4 --------- I -5 -4 -3 -2 t; -1 O<br>(a) (b)<br><!-- End of picture text -->

Figure 9.3: (a) Illustration of Example 9.5. (b) Illustration ofExample 9.6. 

#### 9.5 'I'he algorithm of Maculan, Minoux and Plateau 

In our notation, the algorithm of [MMP97] differs from AIgorithm 6.1 in three aspects (note that _P-, Pl_ should be swapped with _q-,_ ql in calculating _a_ in [MMP97, §3]). First, employing the modification of Example 9.3, it fails on that example (producing _i;_ = -~). Second, it fails on instances where _g(i)_ < _r_ never occurs, such as Example 9.4 (producing _t,_ = -5)' Third, for _n_ ~ 2, it only yields _t;_ = -5' 

#### 9.6 The algorithm of Hochbaum and Hong 

The algorithm of [HoH95, §3] is cłose in spirit to the asymmetric version of AIgorithm 5.1 of Remark 5.3 (with _L_ repłaced by _L),_ modified as in Exampłe 9.2. However, its updates of _P, q, s_ and the finał formuła for _t;_ are wrong; hence it fails on the following exampłe. 

Example 9.6. For _n_ = 3, łet _d_ = _b_ = e, _a_ = (O, -l, -2), _r_ = 2, _l_ = O, _u_ = _3e;_ then _T*_ = {-~} (cf. Fig. 9.3). The asymmetric version of Algoritlun 5.1, starting with _T_ = {O,-1, -2, -3, -4, -5}, generates tŁ = _i_ = -2, _T_ = {O,-l}, then _tu_ = _i_ = -1, _T_ = 0, terminating with _t;_ = -~. The algorithm of [HoH95, §3] stops with _t;_ = 1 or _t;_ = O, depending on how medians are chosen. 

14

<!-- page 17 -->

Table 10.1: Average, maximum and minimum run times in seconds for uncorrelated, weakly correlated and strongly correlated problems with exact medians, 

||un|corrola|ted|wc|akly co|rrel.|stro|ngly co|rrel.||overall||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|_n_|avg|max|min|avg|max|min|avg|max|min|avg|max|min|
|50000|0.22|0.28|0.16|0.21|0.22|0.16|0.21|0.33|0.16|0.21|0.33|0.16|
|100000|0.42|0.49|0.38|0.39|0.44|0.38|0.40|0.50|0.33|_OAO_|0.50|0.33|
|500000|1.79|1.87|1.75|1.81|1.87.|1.75|1.82|1.92|1.75|1.81|1.92|1.75|
|1000000|3.57|3.79|3.40|3.59|3.84|3.40|3.58|3.85|3.40|3.58|3.85|3.40|
|1500000|5.35|5.66|5.11|5.39|5.72|5.16|5.37|5.76|5.11|5.37|5.76|5.11|
|2000000|7.24|9.23|6.81|7.23|7.85|6.86|7.17|7.75|6.86|7.22|9.23|6.81|



Table 10.2: Average, max:imum and minimum run times in seconds for uncorrelated, weakly correlated and strongly correlated problems with approxirnate medians. 

||un|correlat|ed|we|akly cor|rel,|stro|ngly co|rrel.||overall||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|_n_|avg|max|min|avg|max|min|avg|max|min|avg|max|min|
|50000|0.29|0.39|0.16|0.26|0.39|0.16|0.24|0.44|0.11|0.26|0.44|0.11|
|100000|0.45|0.82|0.33|0.45|0.77|0.27|0.45|0.77|0.28|0.45|0.82|0.27|
|500000|1.60|2.20|0.99|2.04|3.40|0.99|1.96|3.07|1.21|1.87|3.40|0.99|
|1000000|3.82|5.83|1.98|3.83|6.26|1.65|3.55|4.94|1.70|3.73|6.26|1.65|
|1500000|5.47|8.57|3.08|5.47|7.74|2.80|5.91|9.77|2.42|5.62|9.77|2.42|
|2000000|7.20|14.88|3.73|7.24|11.21|3.57|7.47|11.64|3.90|7.30|14.88|3.57|



### **10 Numerical results** 

Two versions of Algorithm 4.1 were programmed in Fortran 77 and run on a notebook PC (Pentium II 400 MHz, 256 MB RAM) under MS Windows 98. The first version computed exact medians of _T_ via subroutine dsel.f of Lin and Morć (available as part of the incomplete Cholesky factorization code ICFS [LiM99] from www.mcs.anl.gov/Cmcre/icfs}. The seconcl version chose _i_ in _T_ at random (cf. Rem. 3.3). 

Our test problems were randomly generated with _n_ ranging between 50000 and 2000000 (to avoid memory swapping). As in [BSS95, §2], all parameters were distributed uniformly In the intervals of the following three problem classes: (1) uncorrelated: _ai, bi,di_ E [10,25]; (2) weakly correlated: _bi_ E [10,25], _ai, di_ E _[bi_ - 5, _b,_ + 5]; (3) strongly correlated: _b,_ E _[10,25], ai_ = _d,_ = _bi_ + 5; further, _li, Ui_ E [1,15], i E _N, r_ E _[bTl, bTu]._ For each problem size, 20 instances were generated in each class. 

Tables 10.1 and 10.2 report the average, maximum and minimum run times over the 20 instances for each of the listed problem sizes and classes, as wellas overall statistics. The average run times grow linearly with the problem size. The relatively good performance of the exact median version is due to the high efficiency of dsel.f. 

More extensive numerical tests and comparisons with variable fixing methods [I<iw02] are given in [I<iw03]. 

Acknowledgment. I would like to thank Jorge Morć for providing subroutine dsel.f. 

15

<!-- page 18 -->

## References 

- [AHU74] A. V. Aho, J. E. Hopcroft and J. D. Ullman, _The Design and Analysis of Computer Algorithms,_ Addison-Wesley, Roading, IvIA, 1974. 

- [BFP+72) ivI. R. BImu, R. W. Floyd, V. R. Pratt, R. L. Rivost and R. E. Tarjan, _Time bounds jor selection,_ J. Comput. System ScL 7 (1972) 448-461. 

- [BiH81) G. R. Bitran and A. C. Hax, _Disaggregation and resource allocation using convex knapsack problems with bounded variables,_ Management Sci, 21 (1981) 431-441. 

- [BKP93] P. Berman, N. Kovoor and P. M, Pardalos, _Alqorithms for ihe least-distance problem,_ in Complcxity in Numerical Optimization, P. lVI. Pardalos, ed., World Sciontific, Singapore, 1993, pp. 33-56. 

- [BrS97) K. M. Bretthauer and B. Shetty, _Quadratic resource allocation with generalized upper bounds,_ Oper. Res. Lett. 20 (1997) 51-57. 

- [Bru84) P. Brucker, _An O(n) algorithm for quadratic knapsack problems,_ Oper. Res. Lett. 3 (1984) 163-166. 

- [BSS95) K. M. Brctthauer, B. Shetty and S. Syam, _A braneh and bound algorithm for iuteqer quadratie knapsack problems,_ ORSA J. Comput. 1 (1995) 109-116. 

- [BSS96] , _A projection method for ihe integer quadratie knapsack problem"_ .l. Oper. Res. Soc. 47 (1996) 457-462. 

- [CaM87] P. H. Calamai and J. J. Morć, _Quasi-Newton updates with bounds,_ SIAM J. Numer. Anal. 24 (1987) 1434-1441. 

- [CDZ86] R. W. Cottle, S. G. Duvall and K. Zikan, _A Lagmngean relaxation algorithm for the eonstrained matrix problem,_ Naval Ros. Logist. Quart. 33 (1986) 55-76. 

- [CLR90] T. H. Cormen, C. E. Leiserson and R. L. Rivest, _Introduetion to Algorithms,_ MIT Press, Cambridge, MA, 1990. 

- [CoH94) S. Cosares and D. S. Hochbaum, _Strongly polynomial algorithms for the quadratic transportation problem, with a fixed number of sources,_ Math. Oper. Res. 19 (1994) 94-111. 

- [HKL80] K. Helgason, J. Kermington and H. LaIl, _A polynomially bounded alqoriihsti for a singly eonstrained quadratic proqram;_ Math, Programming 18 (1980) 338-343. 

- [HoH95] D. S. Hochbaum and S. P. Hong, _About strongly polynomial time algorithms for quadratie optimization over submodular eonstraints,_ Math. Programming 69 (1995) 269-309. 

- [HWC74] M. Held, P. Wolfe and H. P. Crowder, _Validation oj subgradient optimization,_ Math. Programming 6 (1974) 62-88. 

- [Kiw02) K. C. Kiwiel, _Variable fixing algorithms for the eontinuous quadratie knapsaek problem,_ Tech. report, Systems Research Institute, Warsaw, 2002. 

- [Kiw03) , _Bracketinq methods for the eontinuous quadratie knapsaek problem,_ Tech. report, Systems Roscarch Institute, Warsaw, 2003. 

- [LiM99] C.-J. Lin and J. J. Morć, _Ineomplete Cholesky jaetorizations with limited memory,_ SIAM J. Sci. Statist. Comput. 21 (1999) 24-45. 

- [LuG75] H. Luss and S. K. Gupta, _Allocation oj effort resources among eompeting aetivities,_ Oper. Res. 23 (1975) 360-366. 

- [MdP89) N. Maculan and G. G. do Paula, Jr., _A linear-time median-finding algorithm jor projecting a uecior on ihe simplex oj H",_ Oper. Res. Lett. 8 (1989) 219-222. 

- [lVIeT93] N. Megiddo and A. Tarnir, _Linear time algorithms for some separoble quadratic programming problems,_ Oper. Res. Lett. 13 (1993) 203-211. 

- [IvIic86) C. Michelot, _A finite olqorithm f 01' find'ing the projeciion oj a point onto ihe canonical simplex oj R",_ J. Optim. Theory Appl. 50 (1986) 195-200. 

- [lVIivIP97] N. Maculan, IvI. Jvlinoux and G. Platcau, _An O(n) alqoritluti jor projecting a uecior on the intersection oj a lurperplane and R+,_ RAIRO Rcch. Opór. 31 (1997) 7-16. 

16

<!-- page 19 -->

- [NiZ92] S. S. Niclsen and S. A. Zenios, _lvlassively parollei algorithms for singly constrained convex proqrams,_ ORSA J. Comput. 4 (1992) 166-181. 

- [PaK90] P. M. Pardalos and N. Kovoor, _An algorithm for a singly constrained class of quadratic proqrams subject to upper and louier bounds,_ Math, Programming 46 (1990) 321-328. 

- [RJL92) A. G. Robinson, N. Jiang and C. S. Lenne, _On the coniinuous quadratic knapsack problem,_ Math. Programming 55 (1992) 99-108. 

- [ShM90] B. Shetty and R. Muthukrishnan, _A parollei projeciion for the multicornmodity network model,_ J. Oper. Res. Soc. 41 (1990) 837-842. 

- [SPP76] A. Schónhage, M. Paterson and N. Pippengcr, _Finding the median,_ J. Comput. System Sci, 13 (1976) 184-199. 

- [Ven91) J. A. Ventura, _Computational development of a Lagrangian dual approacli for quadratic netuiorks,_ Networks 21 (1991) 469-485. 

- [Zip80] P. H. Zipkin, _Simple ranking methods for allocation of one resource,_ Management Sci. 26 (1980) 34-43. 

17

<!-- page 20 -->



<!-- page 21 -->



<!-- page 22 -->



<!-- page 23 -->



<!-- page 24 -->


