<!-- page 1 -->

Set-Valued Anal (2010) 18:467–482 DOI 10.1007/s11228-010-0157-5 

# **Convex Hull Algorithms for Piecewise Linear-Quadratic Functions in Computational Convex Analysis** 

**Bryan Gardiner · Yves Lucet** 

Received: 9 August 2010 / Accepted: 10 August 2010 / Published online: 25 August 2010 © Springer Science+Business Media B.V. 2010 

**Abstract** Computing the convex envelope is a core operation in nonsmooth analysis that bridges the convex with the nonconvex world. Although efficient algorithms to compute fundamental transforms of convex analysis have been proposed over the years, they are limited to convex functions until an efficient algorithm becomes available to compute the convex envelope of a piecewise linear-quadratic function (of one variable) efficiently. We present two such algorithms, one based on maximum and conjugate computation that is easy to implement but has quadratic time complexity, and another based on direct computation that requires more work to implement but has optimal (linear time) complexity. We prove their time (and space) complexity, and compare their performances. 

**Keywords** Computer-aided convex analysis **·** Computational convex analysis **·** Piecewise linear-quadratic functions **·** Quadratic spline **·** Moreau envelope **·** Legendre–Fenchel conjugate 

**Mathematics Subject Classifications (2010)** Primary 90C25; Secondary 26A51 **·** 26B25 **·** 47H05 **·** 52A41 

## **1 Introduction** 

Computational convex analysis, also named computer-aided convex analysis, focuses on designing efficient algorithms to compute fundamental transforms arising in convex analysis. The core idea is not to evaluate these operators at one specific value 

> B. Gardiner · Y. Lucet (B) Computer Science, I. K. Barber School #4, University of British Columbia Okanagan, Kelowna, British Columbia V1V 1V7, Canada e-mail: yves.lucet@ubc.ca 

B. Gardiner e-mail: khumba@interchange.ubc.ca

<!-- page 2 -->

468 

B. Gardiner, Y. Lucet 

but to compute their full graphs. In that context, the early idea of efficient numerical computation of convex transforms can be traced back to [23]. However, most of the development of efficient algorithms in computational convex analysis started with a note on the Fast Legendre Transform (FLT) [5], which was further developed in [6, 17] (and independently in [24, 26]). It was later improved to optimal complexity in [18]. More recent algorithms to compute numerically the conjugate have been based on parametrization [13], the computation of the Moreau envelope [20], or manipulation of graphs [10]. More complex operators can be built by combining addition, scalar multiplication and conjugacy (or Moreau envelope computation) such as the proximal average operator [1, 2] whose challenging computation motivated further research in computational convex analysis [14, 22]. 

We refer to [21] for a survey of numerous applications of computational convex analysis in a wide range of fields (image processing, partial differential equations, thermodynamics, robotics, etc.). 

The present work focuses on piecewise linear-quadratic (PLQ) functions, that have been well-known in convex analysis (the set of PLQ functions is closed under most common convex operators, see [25]). Their use in computational convex analysis was introduced in [22] with several algorithms, referred to as PLQ algorithms, to compute the core convex analysis operators (Legendre–Fenchel conjugate, Moreau envelope, addition, scalar multiplication) and their combinations like the proximal average. The PLQ algorithms have recently been improved by a new family of algorithms named GPH (for graph) algorithms [10]. The PLQ and GPH algorithms allow the computation of convex operators provided the initial function is convex. Should that assumption not be true, one is restricted to using the Linear-time Legendre-Transform (LLT) algorithm [18], which is intrinsically based on a piecewise linear model. Hence, all the advantages of PLQ functions outlined in [22] are not available. 

To motivate our focus on PLQ functions, consider the computation of the proximal average _f_ := � _(_ 1 − _λ)_ � _f_ 0 +<sup><u>1</u></sup> 2<sup>| · |2�∗+</sup><sup>_λ_</sup> � _f_ 1 +<sup><u>1</u></sup> 2<sup>| · |2�∗�∗</sup> −<sup><u>1</u></sup> 2<sup>| · |2oftwolinear</sup> functions _f_ 0 _(x)_ := − _x_ and _f_ 1 _(x)_ := _x_ (from [22]). The critical issue is that the conjugate of a piecewise linear functions with full domain has bounded domain, which is compounded when composing several transforms. Let us assume the approximation is exact on the grid, and only consider the convergence required due to unbounded domains. Then using piecewise linear functions results in the following approximation 



where _f_ 0 (resp. _f_ 1) is approximated with − _x_ + _I_ [− _b ,b_ ] _(x)_ (resp. _x_ + _I_ [− _b ,b_ ] _(x)_ ), and _b >_ 1. The function we are looking for is _(_ 2 _λ_ − 1 _)x_ − 2 _λ(_ 1 − _λ)_ which we obtain by considering the limit when _b_ →+∞. This is in sharp contrast with the PLQ

<!-- page 3 -->

Convex Hull Algorithms 

469 

framework that returns directly the exact result. As explained in [22], composing several transforms requires much technical knowledge when working with piecewise linear functions while PLQ functions are much easier to compose. The core reason is not the resulting increased accuracy but the fact that first the conjugate of a piecewise linear function with bounded domain has full domain, and second that the Moreau envelope of a piecewise linear function returns a PLQ function. 

We extend the PLQ and GPH algorithms to nonconvex functions by proposing two new numerical algorithms to compute the convex envelope of a PLQ function. Then the conjugate operator can be applied to any nonconvex PLQ function by first computing its convex envelope, and then applying any of the algorithms from computational convex analysis previously studied. (The idea of using the convex envelope as a preliminary step was first introduced in [18].) More specifically, the scalar multiplication, addition, pointwise maximum, and pointwise minimum operations are (trivially) extended to nonconvex functions. Computing the conjugate of a nonconvex function becomes possible by first computing its convex envelope then applying a (convex) conjugate algorithm, while computing the Moreau envelope can be reduced to a conjugate computation. Hence all core convex operators are extended to nonconvex PLQ (univariate) functions as soon as one can compute the convex envelope. 

The convex hull is a well-known operator in convex analysis that bridges the convex with the nonconvex world (see [12, III.1.4, X.1.5, X.2.6]). (We use the term convex hull for a set of points and the term convex envelope for a function.) It can be computed numerically using computational geometry algorithms such as the Beneath-Beyond algorithm [8], differential equations techniques (see [21] for a list of such numerical methods), or more algebraic methods [16]. Our focus is on using the special structure of PLQ functions to compute the convex envelope efficiently using ideas from computational geometry. 

The paper is organized as follows. Section 2 introduces our notations, Section 3 presents our first algorithm named plq_coSplit, Section 4 introduces our second algorithm named plq_coDirect, and Section 5 contains the numerical validation and comparison of both algorithms. Finally, Section 6 concludes the paper with suggestion for future work. 

## **2 Preliminaries** 

We adopt standard notations in the field of convex analysis [12]. A function _f_ : R<sup>_d_</sup> → R ∪{−∞ _,_ +∞} is said to be proper if _f_ is never equal to −∞ and _f_ is not identically +∞ (i.e. there is at least one point where _f_ is finite). The domain of _f_ , noted dom _f_ , is the set of points where _f_ is finite. The conjugate of a proper function _f_ will be denoted by 



where ⟨ _s, x_ ⟩ denotes the standard euclidean dot product (∥· ∥ will denote the euclidean norm). The Moreau envelope for _λ >_ 0 is written as

<!-- page 4 -->

B. Gardiner, Y. Lucet 

470 

Several computational convex analysis algorithms, which manipulate piecewise linear functions, can already handle nonconvex functions. The LLT and Parabolic Envelope (PE [9, 20]) algorithms can be used to compute the conjugate and the Moreau envelope of nonconvex piecewise linear functions with bounded domain. In fact, considering that the conjugate is always a convex function that depends only on the convex envelope 



algorithms restricted to convex functions can be extended to nonconvex functions by first convexifying the function i.e. computing its convex envelope, then computing its conjugate since _(_ co _f )_<sup>∗</sup> = _f_<sup>∗</sup> (this is the principle of the LLT algorithm). That approach is the reverse of the usual method of computing twice the conjugate to obtain the convex envelope since co _f_ = _( f_<sup>∗</sup> _)_<sup>∗</sup> . 

The Moreau envelope (resp. conjugate) can then be easily deduced from the conjugate (resp. Moreau envelope) by using the following formulas (see [19]) 



where _f_ : R<sup>_d_</sup> → R ∪{+∞}, and _λ >_ 0. Hence, the PLQ algorithms can be extended to nonconvex functions as soon as one can compute the convex envelope of a PLQ function. 

Computing the convex envelope of a PLQ univariate function _f_ from Eq. 1 is a nonlinear nonconvex nonsmooth optimization problem in R<sup>2</sup> . (It is in fact a quadratically constrained quadratic programming problem.) In our very specific setting, though, the function _f_ is a nonsmooth piecewise quadratic univariate function which is continuous on the interior of its domain, and our two specialized algorithms not only guarantee the global optimality of the solution but also outperform general optimization algorithms. 

From now on we consider a PLQ function _f_ : R → ]−∞ _,_ +∞] defined by _f (x)_ = _aix_<sup>2</sup> + _b ix_ + _ci_ when _xi < x_ ≤ _xi_ +1 for _i_ = 0 _, . . . , n_ with −∞= _x_ 0 _< x_ 1 _<_ · · · _< xn < xn_ +1 = +∞, _ai_ , _b i_ ∈ R, and _ci_ ∈ ]−∞ _,_ +∞]. (Note that _ci_ can take the value +∞ to allow us to model function with bounded domains.) Since _f_ is a PLQ function it is assumed to be continuous on the interior of its domain. We will use the notation _fi_ to denote the restriction of _f_ on [ _xi, xi_ +1] i.e. _fi(x)_ = _aix_<sup>2</sup> + _b ix_ + _ci_ when _x_ ∈[ _xi, xi_ +1] and _fi(x)_ = +∞ everywhere else. Then _f_ = min _i fi_ . 

## **3 Computing the Convex Envelope Through Convex Analysis** 

We present here an algorithm, that we named plq_coSplit, to compute the convex envelope of an univariate PLQ function. The idea is to use the formula for the conjugate of the maximum

<!-- page 5 -->

Convex Hull Algorithms 

471 

to obtain 



where _f_ 1, _f_ 2 are lower semicontinuous (lsc) proper functions. Hence, if we decompose a PLQ function _f_ on R as _f_ = min _fi_ where _fi(x)_ = _f (x)_ on [ _xi, xi_ +1] and +∞ everywhere else, we obtain 



The only equality that needs to be proven is co min _fi_ = co min co _fi_ , which holds in a more general framework by [12, Proposition X.2.6.1]. Note that we reduce the computation of the convex envelope on R to computing the envelope co _fi_ of the restriction _fi_ of a (nonconvex) quadratic function to an interval (a trivial task), computing the conjugate of a (simple convex PLQ function) co _fi_ , computing the maximum of _n_ PLQ functions, and then another conjugate computation (of a convex function). We thereby obtain Algorithm 1 detailed below. 



While Algorithm 1 looks simpler than Algorithm 2 below, it relies on higher level algorithms, like computing the maximum and the conjugate. Since computing the conjugate can be done in linear time, lines 2–4, and 6 run in linear time. However, line 5 requires quadratic time to run (each _fi_<sup>∗has at most three pieces but we need</sup> to compute the maximum of _n_ of them). As for the space, we always store a linear number of pieces. 

**Proposition 3.1** _The plq_coSplit algorithm runs in quadratic time and uses linear space._ 

The advantage of Algorithm 1 is it requires minimum amount of effort to implement as soon as the conjugate, and max operators are implemented. The price of such minimal work is the higher computational cost. The next section proposes a linear time algorithm.

<!-- page 6 -->

B. Gardiner, Y. Lucet 

472 

## **4 Computing the Convex Envelope Directly** 

First, we make the following observation on how _f_ can fail to be convex. We note _fi_<sup>′</sup><sup>_(xi)_(resp.</sup><sup>_f_</sup> _i_<sup>′</sup><sup>_(xi_+1</sup><sup>_)_) the right (resp. left) derivative of</sup><sup>_fi_i.e.</sup><sup>_f_</sup> _i_<sup>′</sup><sup>_(xi)_= 2</sup><sup>_aixi_+</sup><sup>_b i_(resp.</sup> _fi_<sup>′</sup><sup>_(xi_+1</sup><sup>_)_= 2</sup><sup>_aixi_+1 +</sup><sup>_b i_).</sup> 

**Fact 4.1** _Assume f is a PLQ function defined as above. Then f is nonconvex if, and only if, there is i_ ∈{0 _, . . . , n_ } _with ai <_ 0 _or there is j_ ∈{1 _, . . . , n_ } _with f j_<sup>′</sup> −1<sup>_(x j) >_</sup> _f j_<sup>′</sup><sup>_(x j)._</sup> 

Next we note that the values of _f_ on the intervals ] _x_ 0 _, x_ 1] and [ _xn, xn_ +1[ determine whether _f_ is proper or not. 

**Proposition 4.2** _Assume f is a PLQ function as defined above. Then_ co _f is identically_ −∞ _if, and only if, one or more of the following conditions are satisfied_ 

(i) _c_ 0 _is finite on_ ] _x_ 0 _, x_ 1] _with a_ 0 _<_ 0 _,_ 

(ii) _cn is finite on_ [ _xn, xn_ +1[ _with an <_ 0 _,_ (iii) _f is finite on_ ] _x_ 0 _, x_ 1] ∪[ _xn, xn_ +1[ _with a_ 0 = _an_ = 0 _and f_ 0<sup>′</sup><sup>_(x_1</sup><sup>_) >f_</sup> _n_<sup>′</sup><sup>_(xn)._</sup> 

_In all the other cases,_ co _f is a proper PLQ function._ 

Based on the previous results,weproposeAlgorithm 2,thatwename plq_coDirect, to compute co _f_ . The algorithm relies on the computation of functions which are the minimum of convex functions. When the function is piecewise linear with bounded domain, the algorithm reduces to the one dimensional Beneath-Beyond convex hull algorithm [8]. However, when the domain is unbounded or the function is piecewise quadratic with no restriction on the domain, the algorithm considers different cases. The core difference lies in computing the convex envelope of the restriction of two quadratic functions (Q-Q case), a quadratic and a linear (Q-L and L-Q case) instead of the single case of the restriction of two linear functions (L-L case). Moreover, the algorithm detects the quadratic-linear-quadratic (Q-L-Q) case directly and reduces it to a Q-Q case when the linear part does not appear in the convex envelope. While directly handling the Q-L-Q case destroys the simplicity of the Beneath-Beyond algorithm, it is necessary to ensure the linear-time complexity of the algorithm. 

Algorithm plq_coDirect starts with handling improper convex envelopes on lines 2–4. Then concave parts are replaced by their convex envelopes on lines 5–9. The main loop, on lines 10–24, goes through each interval in the partition from left to right. The convex envelope of the leftmost part with the part just before is computed on line 12. Based on the result of that computation, the algorithm either considers the next part on line 21 or recursively considers the previous part on line 18. Note the newly computed parts need to be re-indexed on lines 13 (resp. line 17) when a new partition point is added (resp. when we need to consider previous parts). Figure 1 illustrates the algorithm. Figure 1c illustrates line 18 and shows that a single pass may not produce a convex function.

<!-- page 7 -->

Convex Hull Algorithms 

473 



The only remaining step required by the algorithm is the ability to compute the convex envelope co _( fk, fk_ +1 _)_ of a continuous piecewise quadratic function defined on two connected intervals. The algorithm considers four cases: Q-Q, Q-L, L-Q, and L-L. 

First, we consider the Q-Q case. Given two strictly convex quadratic functions _fi_ −1 and _fi_ with domain [ _xi_ −1 _, xi_ +1], partitioned at _xi_ , the following system of equations with unknowns _xα_ and _xβ_ , has an explicit solution since it reduces to finding the roots of a quadratic polynomial.

<!-- page 8 -->

B. Gardiner, Y. Lucet 

474 



(a) 

(b) 



(c) 

(d) 



(e) 



<!-- Start of picture text -->
(f)<br><!-- End of picture text -->

**Fig. 1** The above sequence of images illustrates the steps of the PLQ convex hull algorithm. We see from Fig. 1c that it is necessary to backtrack at most once per iteration 

The convex envelope co _( fi_ −1 _, fi)_ is given by 



Figure 2 illustrates the Q-Q case.Notethattheexistence(and unicity) of the solutions is guaranteed by the strict convexity of the functions and the fact _fi_ −1 _(xi)_ = _fi(xi)_ .

<!-- page 9 -->

475 

Convex Hull Algorithms 



**Fig. 2** The convex envelope of a piecewise “quadratic-quadratic” function. The “ _dashed_ ” function is co _f (x)_ , and the partition points _xα_ and _xβ_ are where the affine function _fi_<sup>′</sup> −1<sup>_(xα)(x_−</sup><sup>_xβ)_+</sup><sup>_fi(xβ)_</sup> bridges the gap between the _left quadratic fi_ −1 _(x)_ , and the _right quadratic fi(x)_ 

Note also that the Q-Q case may introduce new points in the _xi_ partition. For example, in Fig. 2 we started with three points ( _xi_ −1, _xi_ , and _xi_ +1) and ended up with four points ( _xi_ −1, _xα_ , _xβ_ , and _xi_ +1). That is why we reindex the parts to always have parts numbered from 0 to the current part. 

For the L-Q case, we consider one linear function _fi_ −1 and one strictly convex quadratic function _fi_ defined on the interval [ _xi_ −1 _, xi_ +1] with _fi_ −1 _(xi)_ = _fi(xi)_ . We find an _xβ_ such that 



Then the convex envelope is given by 



Figure 3 illustrates the L-Q case. Note that _xβ_ may be −∞ as shown on Fig. 3b. 

The Q-L case is symmetric to the above and is handled similarly. The L-L case is handled as in the Beneath-Beyond algorithm for bounded intervals and is easily extended to unbounded intervals as illustrated by Fig. 4. 

Finally, we handle the Q-L-Q case. It involves a linear function sandwiched between two quadratics when the linear part does not appear in the convex envelope (if the linear part appears in the convex envelope, it is a Q-L case followed by a L-Q case). In that configuration, a direct application of the algorithm triggers a convergence process that breaks the linear running time of the algorithm. Consider Fig. 1d. The function is composed of a quadratic, a linear, and a quadratic part. At that point, we compute the convex envelope of the linear-quadratic part, and obtain a quadratic-linear-quadratic function. However, the first breakpoint is not a minimum

<!-- page 10 -->

476 

B. Gardiner, Y. Lucet 





<!-- Start of picture text -->
(a) (b)<br><!-- End of picture text -->

**Fig. 3** The convex envelope of a piecewise “linear-quadratic” function. The “ _dashed_ ” function is co _f (x)_ , and the partition point at _xβ_ is where the affine function _fi_<sup>′</sup> −1<sup>_(xβ)(x_−</sup><sup>_xi_+1</sup><sup>_)_+</sup><sup>_fi(xi_+1</sup><sup>_)_on the</sup> _left_ joins the quadratic _fi(x)_ on the _right_ 

so the quadratic-linear part is not convex, we need to backtrack. After we convexify the first two parts, we once again have a quadratic-linear-quadratic function. Since none of the breakpoints are at a minimum, the function is not convex. The algorithm then iterates and converges toward the convex envelope. However, its linear running 



<!-- Start of picture text -->
(a)<br><!-- End of picture text -->



<!-- Start of picture text -->
(b)<br><!-- End of picture text -->

(c) 

**Fig. 4** The convex envelope of a piecewise “linear-linear” function

<!-- page 11 -->

Convex Hull Algorithms 

477 

time is not guaranteed. In practice the convergence is too fast to plot. Consider the PLQ function 



plotted on Fig. 5. The algorithm generates the following sequence of PLQ matrices 





**Fig. 5** Q-L-Q case: the convex envelope of a piecewise “quadratic-linear-quadratic” function can be reduced to the Q-Q case by removing the linear part in between. The “ _dashed_ ” function is co _f (x)_

<!-- page 12 -->

B. Gardiner, Y. Lucet 

478 

to obtain the convex envelope 



The solution is to explicitly detect the Q-L-Q case, remove the linear piece and compute its convex envelope with the Q-Q case. The iterates for the above example become. 





and finally 



Each of the cases, Q-Q, Q-L, L-Q, L-L, Q-L-Q, is handled in constant time. Hence, the resulting algorithm runs in linear time. 

We note that the plq_coDirect algorithm has optimal space complexity using a list structure to store piecewise functions. It also runs in optimal time complexity. 

**Proposition 4.3** _The plq_coDirect algorithm runs in linear time and space._ 

_Proof_ When the function _f_ is piecewise linear with bounded domain, this is the Beneath-Beyond algorithm, which is known to run in linear time [8]. Unbounded domains are handled by Proposition 4.2. So the only remaining case is when _f_ contains a piece with _ai >_ 0 i.e. is a strictly convex quadratic function on an interval [ _xi, xi_ +1]. 

We count the number of times a part [ _xi, xi_ +1] is considered. If the function _f_ restricted to that part is linear, then the part is added once and maybe removed once. So it is considered at most twice. If the restriction is concave ( _ai <_ 0), it is replaced by a linear part and is handled as in the previous case. The only remaining case is when the restriction is strictly convex ( _ai >_ 0). Then it is added once, removed at most once, but can also be split with the addition of a new partition point. However, there can only be a linear number of new partition points as at most two such points are created at each iteration of the algorithm. Consequently, the algorithm runs in linear time. ⊓⊔ 

## **5 Numerical Experiments** 

All numerical experiments were performed on an IBM T60 with two cores running at 1.8 GHz and 2 GB memory under Scilab 5.1.0.

<!-- page 13 -->

Convex Hull Algorithms 

479 



**Fig. 6** Running times for the plq_coDirect and the plq_coSplit algorithms for the function _f (x)_ = _x_<sup>2</sup> _/_ 2 on interval [− _n/_ 2 _, n/_ 2] using _n_ pieces 

Numerical experiments that validate the linear complexity of both algorithms plq_coDirect and plq_coSplit are presented in Figs. 6 and 7b. Figure 6 illustrates the quadratic worst case complexity for plq_coSplit when _f (x)_ = _x_<sup>2</sup> _/_ 2 on [− _n/_ 2 _, n/_ 2]. 

On the other hand, Fig. 7b shows plq_coSplit runs in linear time when applied to the PLQ function shown in Fig. 7a. In both cases, the plq_coDirect algorithm clearly outperforms the plq_coSplit algorithm. This fact is not surprising since plq_coSplit uses several high level algorithms that could be further tuned (especially our computation of the maximum). Both algorithms have their own advantages: plq_coDirect is faster in practice but requires a tedious implementation to handle 





<!-- Start of picture text -->
(a)<br><!-- End of picture text -->



<!-- Start of picture text -->
(b)<br><!-- End of picture text -->

**Fig. 7** Runtime performance of plq_coDirect and plq_coSplit algorithms for a piecewise linear PLQ function

<!-- page 14 -->

B. Gardiner, Y. Lucet 

480 



**Fig. 8** Nonconvex proximal averages computed using the plq_coDirect algorithm coupled with (convex) PLQ algorithms. Each curve with parameter _λ_ is displayed with a different color 

several special cases, while plq_coSplit is easier to implement (since it builds on previous algorithms) at the price of a slower (quadratic) running time. 

We conclude this section with a couple of pictures of nonconvex proximal averages. The proximal average [1, 2] of two functions _f_ 0 and _f_ 1 with parameter _λ_ is defined by 



It has been extended to nonconvex functions with a slightly different definition [11]. Figure 8a and b show nonconvex proximal averages computed using the plq_coDirect algorithm. 

## **6 Conclusion** 

We extended the computational convex analysis (CCA) numerical toolbox to nonconvex functions by adding two algorithms to compute the convex envelope. The first one is easy to implement but has a quadratic complexity, while the second has optimal linear time complexity but requires more effort to implement. Both algorithms outperform general nonsmooth nonconvex nonlinear optimization algorithms on two key points: they guarantee the global optimality of the solution, and they run much faster. 

We note the following directions for future research. New convex analysis transforms, like the kernel average [3], have been recently introduced that require extension of current algorithms. While some transforms like the Moreau envelope and the Fenchel conjugate can be computed efficiently for convex and nonconvex functions, the efficient computation for others is limited to convex functions. The inf-convolution is one such operator, although sub-quadratic algorithms exist for its computation their optimality is unknown [4]. 

There are also important applications that require the computation of the closest closed convex function of a nonconvex function i.e. to compute the projection on the

<!-- page 15 -->

Convex Hull Algorithms 

481 

cone of closed convex functions [15]. As far as we know, such projections cannot be achieved using the convex envelope. 

Finally, the search for a convex hull algorithm for bivariate PLQ functions is the subject of active research. Algorithm plq_coSplit will be difficult to extend as the maximum of two bivariate PLQ functions is not always a PLQ function e.g. max _(x_<sup>2</sup> _,_ 1 _)_ is equal to _x_<sup>2</sup> outside the unit circle but to 1 inside. Since the unit circle is not polygonal, the maximum is not a PLQ function. Another challenge is that even adding two bivariate PLQ functions can no longer be achieved in linear time as it is equivalent to the map overlay problem which has quadratic worst-case time complexity [7]. 

**Acknowledgements** Yves Lucet was partially supported by a Discovery grant from the Natural Sciences and Engineering Research Council of Canada. The authors would like to thank M. Trienis for a preliminary implementation of algorithm plq_coDirect [27]. 

## **References** 

1. Bauschke, H.H., Goebel, R., Lucet, Y., Wang, X.: The proximal average: basic theory. SIAM J. Optim. **19** , 768–785 (2008) 

2. Bauschke, H.H., Lucet, Y., Trienis, M.: How to transform one convex function continuously into another. SIAM Rev. **50** , 115–132 (2008) 

3. Bauschke, H.H., Wang, X.: The kernel average of two convex functions and its application to the extension and representation of monotone operators. Trans. Am. Math. Soc. **361** , 5947–5965 (2009) 

4. Bremner, D., Chan, T.M., Demaine, E.D., Erickson, J., Hurtado, F., Iacono, J., Langerman, S., Taslakian, P.: Necklaces, convolutions, and _X_ + _Y_ . In: Algorithms—ESA 2006. Lecture Notes in Computer Science, vol. 4168, pp. 160–171. Springer, Berlin (2006) 

5. Brenier, Y.: Un algorithme rapide pour le calcul de transformées de Legendre–Fenchel discrètes. C. R. Acad. Sci. Paris Sér. I Math. **308** , 587–589 (1989) 

6. Corrias, L.: Fast Legendre–Fenchel transform and applications to Hamilton–Jacobi equations and conservation laws. SIAM J. Numer. Anal. **33** , 1534–1558 (1996) 

7. de Berg, M., van Kreveld, M., Overmars, M., Schwarzkopf, O.: Algorithms and applications. In: Computational Geometry, 3rd edn. Springer, Berlin (2008) 

8. Edelsbrunner, H.: Algorithms in Combinatorial Geometry. EATC Monographs on Theoretical Computer Science. Springer (1987) 

9. Felzenszwalb, P.F., Huttenlocher, D.P.: Distance Transforms of Sampled Functions. Tech. Rep. TR2004-1963, Cornell Computing and Information Science (2004) 

10. Gardiner, B., Lucet, Y.: Graph-Matrix Calculus for Computational Convex Analysis. Fixed-Point Algorithms for Inverse Problems in Science and Engineering. Springer Verlag series Optimization and Its Application (2010, in press) 

11. Hare, W.: A proximal average for nonconvex functions: a proximal stability perspective. SIAM J. Optim. **20** , 650–666 (2009) 

12. Hiriart-Urruty, J.-B., Lemaréchal, C.: Convex analysis and minimization algorithms. In: Grundlehren der Mathematischen Wissenschaften [Fundamental Principles of Mathematical Sciences], vols. 305–306. Springer, Berlin (1993); Vol I: Fundamentals. Vol II: Advanced Theory and Bundle Methods 

13. Hiriart-Urruty, J.-B., Lucet, Y.: Parametric computation of the Legendre–Fenchel conjugate. J. Convex Anal. **14** , 657–666 (2007) 

14. Koch, V., Johnstone, J., Lucet, Y.: Convexity of the proximal average. J. Optim. Theory Appl. (2010, in press) 

15. Lachand-Robert, T., Oudet, É.: Minimizing within convex bodies using a convex hull method. SIAM J. Optim. **16** , 368–379 (2005, electronic) 

16. Laraki, R., Lasserre, J.B.: Computing uniform convex approximations for convex envelopes and convex hulls. J. Convex Anal. **15** , 635–654 (2008) 

17. Lucet, Y.: A fast computational algorithm for the Legendre–Fenchel transform. Comput. Optim. Appl. **6** , 27–57 (1996)

<!-- page 16 -->

B. Gardiner, Y. Lucet 

482 

18. Lucet, Y.: Faster than the fast Legendre transform. The linear-time Legendre transform. Numer. Algorithms **16** , 171–185 (1997) 

19. Lucet, Y.: A linear Euclidean distance transform algorithm based on the linear-time Legendre transform. In: Proceedings of the Second Canadian Conference on Computer and Robot Vision (CRV 2005), pp. 262–267, Victoria BC. IEEE Computer Society Press (2005) 

20. Lucet, Y.: Fast Moreau envelope computation I: numerical algorithms. Numer. Algorithms **43** , 235–249 (2006) 

21. Lucet, Y.: What shape is your conjugate? A survey of computational convex analysis and its applications. SIAM J. Optim. **20** , 216–250 (2009) 

22. Lucet, Y., Bauschke, H.H., Trienis, M.: The piecewise linear-quadratic model for computational convex analysis. Comput. Optim. Appl. **43** , 95–118 (2009) 

23. Moreau, J.-J.: Proximité et dualité dans un espace Hilbertien. Bull. Soc. Math. Fr. **93** , 273–299 (1965) 

24. Noullez, A., Vergassola, M.: A fast Legendre transform algorithm and applications to the adhesion model. J. Sci. Comput. **9** , 259–281 (1994) 

25. Rockafellar, R.T., Wets, R.J.-B.: Variational Analysis. Springer, Berlin (1998) 

26. She, Z.-S., Aurell, E., Frisch, U.: The inviscid Burgers equation with initial data of Brownian type. Commun. Math. Phys. **148** , 623–641 (1992) 

27. Trienis, M.: Computational Convex Analysis: From Continuous Deformation to Finite Convex Integration. Master’s Thesis, University of British Columbia (2007)
