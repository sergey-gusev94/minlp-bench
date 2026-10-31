<!-- page 1 -->

Math. Program., Ser. A (2010) 125:123–137 DOI 10.1007/s10107-008-0263-4 

~~FULL LENGTH PAPER~~ 

# **Global optimization problems and domain reduction strategies** 

**Alberto Caprara · Marco Locatelli** 

Received: 21 May 2007 / Accepted: 25 November 2008 / Published online: 20 January 2009 © Springer-Verlag 2009 

**Abstract** In this paper we discuss domain reduction strategies for global optimization problems with a nonconvex objective function over a bounded convex feasible region. After introducing a standard domain reduction and its iterated version, we will introduce a new reduction strategy. Under mild assumptions, we will prove the equivalence between the new domain reduction and the iterated version of the standard one, allowing a new interpretation of the latter and a new way of computing it. Finally, we prove that any “reasonable” domain reduction strategy is independent of the order by which variables are processed. 

**Mathematics Subject Classification (2000)** 90C26 

## **1 Introduction** 

In this paper we consider constrained global optimization problems in maximization form with a general (nonconcave) objective function and with a convex bounded (and closed) feasible region. We indicate explicitly the lower and upper bounds on the variables implied by the boundedness of the feasible region, considering problems of the form 



A. Caprara DEIS, Università di Bologna, Viale Risorgimento 2, 40136 Bologna, Italy e-mail: alberto.caprara@unibo.it 

M. Locatelli (B) Dipartimento di Informatica, Università di Torino, Corso Svizzera 185, 10149 Turin, Italy e-mail: locatelli@di.unito.it 

123

<!-- page 2 -->

A. Caprara, M. Locatelli 

124 

where _F_ ⊆ R<sup>_n_</sup> is a closed convex set, _f_ : R<sup>_n_</sup> → R, _x_ = _(x_ 1 _, . . . , xn)_ ∈ R<sup>_n_</sup> and _N_ = {1 _, . . . , n_ }, and 



is the box defined by the lower and upper bounds of the variables. These bounds might be either explicitly given in the definition of the problem or can be derived by minimizing and maximizing each variable in turn over the original feasible region, solving the associated convex problem. In any case, we will assume throughout the paper that, for each _k_ ∈ _N_ and _t_ ∈[ _lk, uk_ ], there exists _(x_ 1 _, . . . , xk_ −1 _, t, xk_ +1 _, . . . , xn)_ ∈ _F_ , observing that the bounds on _xk_ can be tightened if this is not the case. For the sake of simplicity, in the paper we will employ the following notation: 



These problems are difficult ones. Even maximizing a quadratic function over the unit simplex 



turns out to be strongly NP-hard (this follows from the continuous reformulation of the MAX-CLIQUE problem proposed in [11]). We refer, e.g. to [4,19] for more complexity results. 

In spite of their difficulty, these global optimization problems often have enough structure to be solved by deterministic approaches returning an optimal or, at least, approximate solution in a finite time (we refer to [7,8,12] for a review of such approaches and we mention software packages like BARON [15,17] that can solve problems of this kind). 

Among the solution approaches a prominent role is played by _branch-and-bound_ ones. These are based on: (a) _branching_ , which is the successive subdivision of the original problem (1) into smaller and smaller subproblems, generally corresponding to the subdivision of the original box _B_ into smaller and smaller subboxes; (b) the computation of a _lower bound_ , denoted in what follows with _ℓ_<sup>∗</sup> , on the optimal value of (1) (the best, i.e. highest, function value observed within the feasible region); (c) the computation of _upper bounds_ for the subproblems into which the original one is subdivided. 

We do not give here the details of branching and lower bounding, for which we refer, e.g. to [8], but we briefly discuss the upper bounding procedure. We restrict our attention to the computation of an upper bound for the original problem (1) because upper bounds over subboxes are obtained in a completely analogous way. 

First, we need an overestimator of _f_ over the box _B_ , i.e. a function _g_ such that 



123

<!-- page 3 -->

125 

Global optimization problems and domain reduction strategies 

The results of this paper apply to general overestimators, although the overestimators of interest are generally _concave_ functions, as discussed below. Note that it would be enough to have an overestimator over the feasible region _B_ ∩ _F_ but, except in special cases, this is much more difficult to obtain. As a result, the specific structure of _F_ will not play a relevant role in the strategies that we will discuss. 

_Remark 1_ Function _g_ usually depends on the box _B_ , i.e. on the lower and upper bounds of all variables. 

Once we have an overestimator _g_ , an upper bound for (1) is computed by solving the following problem 



In case _g_ is concave (3) is a convex problem and can be solved efficiently. 

_Remark 2_ In some cases we can use the _concave envelope_ of _f_ over _B_ , i.e. the best (smallest) concave overestimator of _f_ over _B_ , denoted by ConcEnv _f,B_ . Besides satisfying (2), the concave envelope also satisfies the following 



for any concave overestimator _g_ of _f_ over _B_ . 

It is well known that the efficiency of a branch-and-bound approach strongly depends upon the fathoming rule: _fathom a node (subproblem) if its upper bound is not larger than the current lower bound ℓ_<sup>∗</sup> _._ Therefore, it is important to compute upper bounds which are as low as possible. But how can we improve (reduce) the upper bound computed in (3)? Improving the concave overestimator over the current box _B_ is usually difficult, and even impossible if _g_ is already the concave envelope of _f_ over _B_ . Nevertheless, in view of the dependency of _g_ on the box _B_ , instead of trying to improve _g_ by keeping _B_ fixed, we can try to improve it by reducing the box _B_ . This finally leads us to the main subject of this paper: _domain reduction strategies_ . 

## **2 Domain reduction strategies** 

Domain reduction strategies aim at reducing the current box _B_ into a smaller one _B_ ˜ ⊆ _B_ . They can be classified into two broad classes: 

- _feasibility-based_ domain reductions, which reduce _B_ without losing feasible solutions, i.e. 

   - _B_ ∩ _F_ = _B_<sup>˜</sup> ∩ _F_ ; 

- _optimality-based_ domain reductions, which reduce _B_ without losing optimal solutions but (possibly) losing feasible ones, i.e. given the current lower bound _ℓ_<sup>∗</sup> , 

_B_ ˜ ∩{ _x_ ∈ _F_ : _f (x)_ ≥ _ℓ_<sup>∗</sup> } = _B_ ∩{ _x_ ∈ _F_ : _f (x)_ ≥ _ℓ_<sup>∗</sup> } _._ 

123

<!-- page 4 -->

126 

A. Caprara, M. Locatelli 

We can further classify domain reduction strategies into: 

- problem dependent; 

- general purpose. 

The former exploit the special structure of the problem at hand and cannot be generalized to other problems, while the latter are applicable to all the problems we are discussing. 

Many domain reduction strategies have been proposed in the literature (see, e.g. [5,6,10,14,21]). We also recall that in [18] a theory of domain reduction tools is developed and many earlier results are re-derived from it. 

The importance of domain reduction strategies is widely recognized in the literature. For instance, in [16, p. 23] it is stated that _a preprocessing of the problem in order to tighten the lower and upper bounds on the original problem variables can significantly enhance algorithmic performance_ . This fact has also been confirmed by personal experiences of the authors (see [2,9]). 

What we will show in this paper is that the iterated version of a well known (probably the best known) _optimality-based, general purpose_ domain reduction strategy is equivalent to a strategy based on parameterizing the problem with respect to the single variable whose domain we want to reduce. In this way, we will provide a new interpretation of this widely employed reduction tool. 

As a side result of this interpretation we will also observe that, for some subclasses of problems with a special structure, parametric analysis allows one to perform the domain reduction in a different way with respect to the iterated version (although the final result is the same). In particular, we will observe that, while the iterated version is just convergent to the final result after infinitely many iterations, parametric analysis may return such a result after a finite time. 

The paper is organized as follows. In Sect. 3 we will present the well known optimality-based, general purpose domain reduction strategy together with its iterated version, whereas in Sect. 4 we will introduce the new domain reduction strategy. In Sect. 5 we will prove, under mild assumptions, the equivalence between these two strategies, which, as pointed out above, allows a new interpretation of the former and a different way to apply it. These mild assumptions are shown to be verified when the overestimators used are the concave envelopes in Sect. 6. Finally, in Sect. 7 we discuss the (in)dependency of the results on the order in which the (domains of the) variables are processed, a fact that, to the authors’ knowledge, has not been explicitly stated in the literature. 

## **3 A customary reduction strategy** 

If a lower bound _ℓ_<sup>∗</sup> on the optimal value of (1) is available, then the best we can do in order to reduce the domain of variable _xk_ in order to exclude feasible points with objective function lower than _ℓ_<sup>∗</sup> is to solve the two problems 



123

<!-- page 5 -->

Global optimization problems and domain reduction strategies 

127 

Unfortunately, these problems can be as difficult as the original problem (1); in particular they are nonconvex if _f_ is not a concave function. What we can do is to substitute _f_ with its overestimator _g_ . This leads to a quite popular domain reduction strategy, based on moving the objective function of (3) into the constraints by imposing it does not fall below _ℓ_<sup>∗</sup> , and then minimizing/maximizing in turn each variable _xk_ . Formally, the following two programs are solved for a given variable _xk_ : 



In case _g_ is concave, these are two convex programs. We call this standard domain reduction (SDR) and denote the corresponding new lower and upper bound for _xk_ respectively by _lk_<sup>_SDR_</sup> and _uk_<sup>_SDR_</sup> . 

An obvious way to improve the results of SDR is by iterating it (we stress that in the procedure below both _k_ and _ℓ_<sup>∗</sup> are fixed). 

## **Iterated standard domain reduction (ISDR)** 

Step 0 Set _lk_<sup>0=</sup><sup>_lk_,</sup><sup>_u_0</sup> _k_<sup>=</sup><sup>_uk_and</sup><sup>_i_= 0.</sup> Step 1 Solve the two programs 



where 



is the current box and _gi_ is the overestimator of _f_ with respect to _Bi_ , and denote by _lk_<sup>_i_+1</sup> and _u_<sup>_i_</sup> _k_<sup>+1</sup> respectively the new lower and upper bounds on _xk_ obtained. Step 2 If _lk_<sup>_i_+1</sup> = _lk_<sup>_i_and</sup><sup>_ui_</sup> _k_<sup>+1</sup> = _u_<sup>_i_</sup> _k_<sup>then stop. Otherwise, set</sup><sup>_i_=</sup><sup>_i_+ 1 and repeat Step</sup> 1. 

The above procedure either terminates after a finite number of iterations, or generates an infinite nondecreasing sequence { _lk_<sup>_i_} of lower bounds and an infinite nonin-</sup> creasing sequence { _u_<sup>_i_</sup> _k_<sup>} of upper bounds. In both cases the values</sup> 



define a valid domain reduction for variable _xk_ . 

In the next sections we will introduce a new domain reduction strategy and establish its relations with SDR and ISDR. 

## **4 A new reduction strategy** 

The new reduction strategy is based on the definition of a one-dimensional function _hk_ for each variable _xk_ . In order to define _hk_ , first we fix _xk_ = _t_ in (1), thus reducing by 

123

<!-- page 6 -->

A. Caprara, M. Locatelli 

128 

one the dimension of the problem and eliminating all the nonlinearities due to variable _xk_ . The latter fact justifies the name nonlinearities removal domain reduction (NRDR) of this domain reduction. By fixing _xk_ = _t_ we are led to the following problem: 



where 



is the box for the variables _x_ 1 _, . . . , xk_ −1 _, xk_ +1 _, . . . , xn_ , 



is the (closed and nonempty) convex set given by the projection of the intersection of _F_ with the hyperplane { _x_ ∈ R<sup>_n_</sup> : _xk_ = _t_ } on the subspace of the variables _x_ 1 _, . . . , xk_ −1 _, xk_ +1 _, . . . , xn_ , and 



is the associated restriction of _f_ . Then, we consider an overestimator _gk_<sup>_t_for</sup><sup>_f t_</sup> _k_<sup>over</sup> _B_<sup>−</sup><sup>_k_</sup> (again, _gk_<sup>_t_will be concave in most cases of interest). Finally, function</sup><sup>_hk_is defined</sup> as the upper bound for (7) derived as in (3), i.e. 



Once function _hk_ is available along with a lower bound _ℓ_<sup>∗</sup> on the optimal value of (1), we compute the values 



and 



Then, obviously, the domain of _xk_ can be reduced to [ _lk_<sup>_NRDR_</sup> _, u_<sup>_NRDR_</sup> _k_ ]. For the sake of precision, we point out that the two extremes in (10) and (11) are attained, namely, “inf” and “sup” can be replaced by “min” and “max”, if _hk_ is a continuous function, which is the case under mild assumptions, as we will show in Observation 3. 

Having defined the new domain reduction, we would like to establish its relation with SDR and ISDR. In order to establish the relation with SDR we introduce the following natural assumption. 

**Assumption 1** For each _t_ ∈[ _lk, uk_ ] and for each _x_ ∈ _B_ ∩ _F_ with _xk_ = _t_ , it holds that 



123

<!-- page 7 -->

Global optimization problems and domain reduction strategies 

129 

The assumption simply states that, after fixing the value of variable _xk_ to _t_ , we are able to find an overestimator _gk_<sup>_t_of</sup><sup>_f_whichisbetter(i.e.smalleror,atleast,notlarger)</sup> than _g_ . 

Under this assumption we can prove that NRDR dominates SDR. 

**Observation 1** _Under Assumption 1, it holds that_ 



_Proof_ We just prove that _lk_<sup>_SDR_</sup> ≤ _lk_<sup>_NRDR_</sup> . The other inequality is proved in a completely analogous way. We notice that proving _lk_<sup>_SDR_</sup> ≤ _lk_<sup>_NRDR_</sup> is implied by proving that 



For all feasible solutions of (1) with _xk < lk_<sup>_SDR_</sup> it holds, by definition, that _g(x) < ℓ_<sup>∗</sup> . Moreover, also in view of Assumption 1, it holds that 



which combined with _g(x) < ℓ_<sup>∗</sup> gives (12) and then the desired result. 



Actually, strict dominance holds, as it can be seen through simple examples. The dominance of NRDR with respect to SDR can also be extended to ISDR, if the following extension of Assumption 1 holds 

**Assumption 2** For each _i_ , for each _t_ ∈[ _lk_<sup>_i, ui_</sup> _k_<sup>], and for each</sup><sup>_x_∈</sup><sup>_B_∩</sup><sup>_F_with</sup><sup>_xk_=</sup><sup>_t_,</sup> it holds that 



Indeed,ifAssumption 2 holds,theproofofObservation 1 canbeimmediatelyextended to show that each intermediate bound _lk_<sup>_i_computed by ISDR is dominated by</sup><sup>_l_</sup> _k_<sup>_NRDR_</sup> . Then, we have also the following dominance result. 

**Observation 2** _Under Assumption 2, it holds that_ 



But the above result can actually be strengthened: under mild assumptions we will prove in the next section that equality holds. We will also show in Sect. 6 that these assumptions are verified when _gi_ and _gk_<sup>_i_are the concave envelopes of</sup><sup>_f_and</sup><sup>_f i_</sup> _k_<sup>in the</sup> respective domains. 

This result is of theoretical interest because it allows a new interpretation of ISDR. Indeed, it states the non obvious fact that iterating the standard domain reduction has the same effect as removing all the nonlinearities involving variable _xk_ in (1) and studying the resulting relaxation. Moreover, the result also shows that we can substitute the iterative solutions of problems performed by ISDR with the direct analysis of function 

123

<!-- page 8 -->

A. Caprara, M. Locatelli 

130 

_hk_ performed by NRDR. Of course, the latter requires to know how function _hk_ is defined, which depends on the particular problem at hand. Special cases for which _hk_ is defined are discussed in [1]. 

## **5 Equivalence between ISDR and NRDR** 

Recall that at iteration _i_ of the ISDR procedure we need to solve (5) to compute _lk_<sup>_i_+1</sup> and _u_<sup>_i_</sup> _k_<sup>+1</sup> . We introduce the following two, quite reasonable, assumptions. **Assumption 3** The functions _gk_<sup>_t_arecontinuousbothwithrespecttothevariables</sup> _x_ 1 _, . . . , xk_ −1 _, xk_ +1 _, . . . , xn_ and with respect to the parameter _t_ ∈[ _lk, uk_ ]. 

Assumption 3 immediately implies the following continuity result for _hk_ , whose proof is reported below in order to make the paper self contained, but which could also be derived from other results already existing in the literature [3,13,20]. 

**Observation 3** _Under Assumption 3, function hk is continuous over_ [ _lk, uk_ ] _._ 

_Proof_ Given _ε >_ 0 and _<u>t</u>_ ∈[ _lk, uk_ ], we have to prove that there exists _δ >_ 0 such that 



for each _t_ ∈[ _lk, uk_ ] with | _t_ − _<u>t</u>_ <u>| ≤</u> _δ_ . Since _B_<sup>−</sup><sup>_k_</sup> is compact, all continuous functions on _B_<sup>−</sup><sup>_k_</sup> are uniformly continuous. Hence Assumption 3 implies that there exists _δ_<sup>′</sup> _>_ 0 such that 



for all _u, v_ ∈[ _lk, uk_ ], _y_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> ∩ _Fk_<sup>_u_,</sup><sup>_z_−</sup><sup>_k_∈</sup><sup>_B_−</sup><sup>_k_∩</sup><sup>_F_</sup> _k_<sup>_v_with</sup> 



We let _<u>x</u>_ − _k_ ∈ _B_ − _k_ ∩ _Fkt_<sup>besuchthat</sup><sup>_hk(_</sup> _<u>t)</u>_ = _gt (x_ − _k)_ . Moreover, we define the required _δ >_ 0 so that, for each _t_ ∈[ _lk, uk_ ] with | _t_ − _<u>t</u>_ <u>| ≤</u> _δ_ , letting _x_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> ∩ _Fk_<sup>_t_</sup> be such that _hk(t)_ = _g_<sup>_t_</sup> _(x_<sup>−</sup><sup>_k_</sup> _)_ , the following hold: 

(i) there exists _y_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> ∩ _Fk_<sup>_t_such that</sup> 



(ii) there exists _z_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> ∩ _Fkt_<sup>such that</sup> 



Note that the convexity and closedness of _F_ guarantees the existence of such a _δ >_ 0. The proof now follows from 



123

<!-- page 9 -->

Global optimization problems and domain reduction strategies 

131 

and 



⊓⊔ 

**Assumption 4** There exists some _η_<sup>∗</sup> _>_ 0 such that for each _i_ , for each _t_ ∈[ _lk_<sup>_i, ui_</sup> _k_<sup>],</sup> and for each _x_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> ∩ _F_<sup>_t_</sup> _k_ 



Assumption 4 simply states that the gap between _gi_ and _gk_<sup>_t_cannotgrowtoofast</sup> as we move away from the borders of the current domain [ _lk_<sup>_i, ui_</sup> _k_<sup>]for</sup><sup>_xk_.Inpartic-</sup> ular, the assumption implies _gklk_<sup>_i(x_−</sup><sup>_k)_=</sup><sup>_gi(x(k)(l_</sup> _k_<sup>_i))_and</sup><sup>_g_</sup> _ku_<sup>_i_</sup> _k_<sup>_(x_−</sup><sup>_k)_=</sup><sup>_gi(x(k)(ui_</sup> _k_<sup>_))_</sup> for _x_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> . Note that Assumptions 2 and 4 together give rise to the following bracketing property 



Under the above assumptions we can state the announced equivalence result. **Theorem 1** _Under Assumptions_ 2, 3 _and_ 4 _, it holds that_ 



_Proof_ We just prove that _lk_<sup>_NRDR_</sup> = _lk_<sup>_ISDR_</sup> . The proof that _u_<sup>_NRDR_</sup> _k_ = _u_<sup>_ISDR_</sup> _k_ is completely analogous. Let us assume, by contradiction, that _lk_<sup>_ISDR_</sup> _< lk_<sup>_NRDR_</sup> . Then, in view of the continuity of _hk_ , established in Observation 3, and in view of the definition (10) of _lk_<sup>_NRDR_</sup> , we must have 



for some _ρk >_ 0 small enough and for each _i_ . In view of Assumption 4 we have that 



for each _x_ ∈ _B_ ∩ _F_ with _xk_ = _t_ . By definition we also have that there exists a feasible (in fact, optimal) solution _(x_ 1 _, . . . , xn)_ of problem (5) with _xk_ = _lk_<sup>_i_+1</sup> . Then 



from which 



which contradicts the boundedness of the sequence { _lk_<sup>_i_}.</sup> ⊓⊔ 

123

<!-- page 10 -->

A. Caprara, M. Locatelli 

132 

## **6 Concave envelope overestimators** 

In this section we prove that Assumptions 2, 3 and 4 hold if the original objective function _f_ is Lipschitzian and the overestimators considered are the concave envelopes, i.e. if, for each _i_ , 



with _Bi_ defined by (6), and, for each _t_ ∈[ _lk, uk_ ], 



with _Bk_<sup>_t_defined by (8).</sup> 

**Assumption 5** Function _f_ is Lipschitzian over the box _B_ with (possibly unknown) Lipschitz constant _L_ , i.e. for all _x, y_ ∈ _B_ 



**Observation 4** _If gi , gk_<sup>_tare as in_(13)</sup><sup>_,_(14)</sup><sup>_, then Assumption_2</sup><sup>_holds._</sup> **Observation 5** _Under Assumption_ 5 _, if gk_<sup>_tis as in_(14)</sup><sup>_, then Assumption_3</sup><sup>_holds._</sup> 

_Proof_ We first prove continuity of the _gk_<sup>_t_functions with respect to parameter</sup><sup>_t_. Con-</sup> sider _t_ ¯ ∈[ _lk, uk_ ] and the associated _gk_<sup>_t_¯.Weshowthatforany</sup><sup>_ε>_0andforany</sup> _t_ ∈[ _lk, uk_ ] such that | _t_ −¯ _t_ | ≤ _ε/L_ , we have 



for all _x_<sup>−</sup><sup>_k_</sup> ∈ _B_<sup>−</sup><sup>_k_</sup> . Indeed, the relation 



implies that the function _gk_<sup>_t_¯</sup><sup>_(x_−</sup><sup>_k)_+</sup><sup>_ε_is a concave overestimator of</sup><sup>_f t_</sup> _k_<sup>over</sup><sup>_B_−</sup><sup>_k_, i.e.</sup> _gk_<sup>_t(x_−</sup><sup>_k)_≤</sup><sup>_g_</sup> _k_<sup>_t_¯</sup><sup>_(x_−</sup><sup>_k)_+</sup><sup>_ε._</sup> 

Analogously, 



implies 



showing (15) and hence the continuity with respect to _t_ . 

123

<!-- page 11 -->

Global optimization problems and domain reduction strategies 

133 

We complete the proof by observing that the concave envelope _g_ of a Lipschitzian function _f_ over the box _B_ is continuous. Suppose this is not the case. Since any concave function over an open convex set is continuous, the only discontinuity can arise at a boundary point, say without loss of generality _<u>x</u> (k)(lk)_ , such that 



Let _gk_<sup>_lk_betheconcaveenvelopeof</sup><sup>_f l_</sup> _k_<sup>_k_over</sup><sup>_B_−</sup><sup>_k_,forwhich</sup><sup>_g_</sup> _k_<sup>_lk(x_</sup> − _k)_ ≤ _g(x (k)(lk))_ since the map _x_<sup>−</sup><sup>_k_</sup> �→ _g(x_<sup>_(k)_</sup> _(lk))_ is concave over _B_<sup>−</sup><sup>_k_</sup> . We have, for each _x_ ∈ _B_ , 



i.e. the right-hand side is a concave overestimator of _f_ over _B_ , implying 



Putting _xk_ = _lk_ and _x_<sup>−</sup><sup>_k_</sup> = _<u>x</u>_ − _k_ , we arrive at 



But then the new function 



is a concave overestimator of _f_ over _B_ such that 



i.e. a better overestimator than _g_ , which is a contradiction. 



**Observation 6** _Under Assumption_ 5 _, if gi , gk_<sup>_tare as in_(13)</sup><sup>_,_(14)</sup><sup>_, then Assumption_4</sup> _holds._ 

_Proof_ First we note that, in view of Assumption 5, for each _x_ ∈ _Bi_ it holds that 



In view of the same assumption it also holds that for each fixed _t_ ∈[ _lk_<sup>_i, ui_</sup> _k_<sup>]</sup> 



Then, combining the two inequalities above, we get 



123

<!-- page 12 -->

A. Caprara, M. Locatelli 

134 

Since _gk_<sup>_t_overestimates</sup><sup>_f t_</sup> _k_<sup>, we have that over the whole box</sup><sup>_Bi_</sup> 



where the right-hand side is a concave overestimator of _f_ over _Bi_ and, consequently (recalling that _t_ is fixed) 



In a completely similar way we can also prove that 



Then, for each _x_<sup>_(k)_</sup> _(t)_ ∈ _Bi_ we have 



proving Assumption 4 with _η_<sup>∗</sup> = 2 _L_ . 

Therefore, we have the following corollary of Theorem 1: 

**Corollary 1** _Under Assumption_ 5 _, if gi , gk_<sup>_tare as in_(13)</sup><sup>_,_(14)</sup><sup>_, it holds that_</sup> 



In [1] three special classes of problems are considered for which Assumption 5 holds and for which we can compute _gi_ and _gk_<sup>_t_as in (13), (14), implying that the equivalence</sup> result stated in the previous section holds. For each of these classes, function _hk_ is provided in [1]. 

## **7 Iterating domain reduction over all the variables** 

In this section we consider a broad family of domain reduction procedures, which includes the procedures considered so far, and prove that, by applying any procedure in the family to all the variables (and iterating), the final outcome does not depend on the order in which the variables are considered. 

Any domain reduction procedure can be viewed as a procedure that takes on input a given variable _xk_ and the current domain [ _l j , u j_ ] for all the variables _x j_ , and returns a new, possibly reduced, domain for _xk_ , i.e. 



A common practice is to fix some order _P_ of the variables, to reduce the domain of each variable in the given order, and to iteratively repeat this procedure until there are reductions (in practical implementations, large enough reductions) from one iteration to the next. The procedure is the following. 

123

<!-- page 13 -->

135 

Global optimization problems and domain reduction strategies 

## **Multiple domain reduction** 

Step 0 Let _P_ = { _x j_ 1 _, . . . , x jn_ } be a given order of the variables. Set _l_<sup>0</sup> _j_<sup>=</sup><sup>_l j_,</sup><sup>_u_0</sup> _j_<sup>=</sup><sup>_u j_</sup> for _j_ ∈ _N_ and _i_ = 0. 

Step 1 For _k_ = 1 _, . . . , n_ set 



Step 2 If _l_<sup>_i_</sup> _j_<sup>+1</sup> = _l_<sup>_i_</sup> _j_<sup>and and</sup><sup>_ui_</sup> _j_<sup>+1</sup> = _u_<sup>_i_</sup> _j_<sup>for</sup><sup>_j_∈</sup><sup>_N_then stop. Otherwise, set</sup><sup>_i_=</sup><sup>_i_+ 1</sup> and repeat Step 1. 

**Assumption 6** Domain reduction procedure domain reduction is _monotone_ , i.e. given domains [ _l_<sup>˜</sup> _j , u_ ˜ _j_ ] and [ _l j , u j_ ] that satisfy 



we have that, for any variable _xk_ , 

domain reduction _(xk_ ; [ _l_<sup>˜</sup> _j , u_ ˜ _j_ ] _, j_ ∈ _N )_ ⊆ domain reduction _(xk_ ; [ _l j , u j_ ] _, j_ ∈ _N )._ 

Note that the domain reduction procedures of the previous sections are monotone, as well as all reasonable domain reductions we can think of. 

**Proposition 1** _Under Assumption_ 6 _, the domains computed by_ Multiple domain reduction _satisfy_ : 



_and the limits l_<sup>¯</sup> _j and u_ ¯ _j do not depend on the order P of the variables._ 

_Proof_ Let _P_ = { _x j_ 1 _, . . . , x jn_ } and _P_<sup>′</sup> = { _xk_ 1 _, . . . , xkn_ } be two distinct orderings of the variables. We denote by _l_<sup>_q_</sup> _j_<sup>_(P)_and</sup><sup>_uq_</sup> _j_<sup>_(P)_(</sup><sup>_lq_</sup> _j_<sup>_(P_′</sup><sup>_)_and</sup><sup>_uq_</sup> _j_<sup>_(P_′</sup><sup>_)_) the lower and upper</sup> bound for variable _x j_ after _q_ executions of Step 1 when ordering _P_ ( _P_<sup>′</sup> ) is employed. Note that lower and upper bounds are initialized independently of the ordering of the variables. It follows from the monotonicity condition that 



Next a further application of the monotonicity condition leads to 



Iterating the above results we can prove that for any _q_ = 1 _, . . . , n_ 



123

<!-- page 14 -->

136 

A. Caprara, M. Locatelli 

Therefore, after _n_ iterations of the iterative procedure with variable ordering _P_<sup>′</sup> , the domain of each variable is at least as tight as its domain after one iteration with variable ordering _P_ , i.e. 



Next we can iterate the proof to show that for each _ν_ = 1 _,_ 2 _, . . ._ , after at most _νn_ iterations with variable ordering _P_<sup>′</sup> , the domain of each variable is at least as good as its domain after _ν_ iterations with variable ordering _P_ . Symmetrically we have that after at most _νn_ iterations with variable ordering _P_ , the domain of each variable is at least as good as its domain after _ν_ iterations with variable ordering _P_<sup>′</sup> . This is only possible if 



and the above limits do not depend on variable orderings. ⊓⊔ 

## **8 Conclusions** 

In this paper we have discussed domain reduction strategies for nonconvex problems over convex domains and box constraints. We proved that, under mild assumptions, the iterated version of a well known domain reduction strategy is equivalent to a domain reduction strategy based on fixing the value of the variable whose domain has to be reduced, thus removing all the nonlinearities introduced by this variable. The result is of theoretical interest because it allows a new interpretation of the results for the iterated version of the standard domain reduction. Moreover, it also allows a different way to compute such results by direct analysis of the function _hk_ , on which the new reduction strategy depends and whose definition is strictly related to the particular problem at hand (see [1]). 

Finally, we also proved that, under the natural monotonicity assumption, the result of applying domain reduction strategies to all the variables in a given order and iterating until reductions are observed does not depend on the order in which the variables are considered. 

**Acknowledgments** We are grateful to Andrea Cassioli, Nick Sahinidis, Fabio Schoen and Fabio Tardella for helpful discussions on the subject and to two anonymous referees for their comments. Michele Monaci contributed to this work with some useful observations but still asked (or, better, pretended) not to be a co-author; in absence of explicit laws that force people who deserve it to be included as co-authors we had to remove his name eventually. 

## **References** 

> 1. Caprara, A., Locatelli, M.: Domain reduction strategies: general theory and special cases. Technical Report, Dipartimento di Informatica, Università di Torino (2008) 

2. Caprara, A., Monaci, M.: Bidimensional packing by bilinear programming. Math. Program. (to appear) 

3. Choquet, G.: Outlis topologiques et métriques de l’analyse mathématique. Technical Report, Centre de documentation universitaire et SEDES, Paris (1969) 

123

<!-- page 15 -->

Global optimization problems and domain reduction strategies 

137 

4. de Klerk, E.: The complexity of optimizing over a simplex, hypercube or sphere: a short survey. CentER Discussion Paper Series No. 2006-85 (2006) 

5. Hamed, A.S.E., McCormick, G.P.: Calculation of bounds on variables satisfying nonlinear inequality constraints. J. Global Optim. **3** , 25–47 (1993) 

6. Hansen, P., Jaumard, B., Lu, S.-H.: An analytical approach to global optimization. Math. Program. **52** , 227–254 (1991) 

7. Horst, R., Pardalos, P.M., Thoai, N.V.: Introduction to Global Optimization. Kluwer, Dordrecht (1995) 

8. Horst, R., Tuy, H.: Global Optimization: Deterministic Approaches, 3rd edn. Springer, Berlin (1996) 

9. Locatelli, M., Raber, U.: Packing equal circles into a square: a deterministic global optimization approach. Discrete Appl. Math. **122** , 139–166 (2002) 

10. Maranas, C.D., Floudas, C.A.: Global optimization in generalized geometric programming. Comp. Chem. Eng. **21** , 351–370 (1997) 

11. Motzkin, T.S., Straus, E.G.: Maxima for graphs and a new proof of a theorem of Turan. Can. J. Math. **17** , 533–540 (1965) 

12. Neumaier, A.: Complete search in continuous global optimization and constraint satisfaction. Acta Numer. **13** , 271–369 (2004) 

13. Rockafellar, R.T.: Integrals which are convex functionals. Pacific J. Math. **39** , 439–469 (1971) 

14. Ryoo, H.S., Sahinidis, N.V.: A branch-and-reduce approach to global optimization. J. Global Optim. **8** , 107–139 (1996) 

15. Sahinidis, N.V.: BARON: A general purpose global optimization software package. J. Global Optim. **8** , 201–205 (1996) 

16. Sherali, H.D.: Tight relaxations for nonconvex optimization problems using the Reformulation-Linearization/Convexification Technique (RLT). In: Pardalos, P.M., Romeijn, H.E. (eds.) Handbook of global optimization, vol. **2** , pp. 1–64. Kluwer, Dordrecht (2002) 

17. Tawarmalani, M., Sahinidis, N.V.: BARON on the Web, http://archimedes.scs.uiuc.edu/cgi/run.pl 

18. Tawarmalani, M., Sahinidis, N.V.: Global optimization of mixed-integer nonlinear programs: a theoretical and computational study. Math. Program. **99** , 563–591 (2004) 

19. Vavasis, S.A. Complexity issues in gobal optimization: a survey. In: Horst, R., Pardalos, P.M. (eds.) Handbook of Global Optimization. Kluwer, Dordrecht (1995) 

20. Wets, R.J.-B.: On inf-compact mathematical programs. Lect. Notes Comp. Sci. **5** , 426–436 (1974) 

21. Zamora, J.M., Grossmann, I.E.: A branch and contract algorithm for problems with concave univariate, bilinear and linear fractional terms. J. Global Optim. **14** , 217–249 (1999) 

123
