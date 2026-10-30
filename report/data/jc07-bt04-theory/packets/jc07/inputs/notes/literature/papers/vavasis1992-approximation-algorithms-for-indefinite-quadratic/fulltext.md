<!-- page 1 -->

Mathematical Programming 57 (1992) 279-311 

279 

North-Holland 

# **Approximation algorithms for indefinite quadratic programming** 

## Stephen A. Vavasis 

_Department of Computer Science, Cornell University, Ithaca, NY, USA_ 

Received 4 September 1991 

Revised manuscript received 15 March 1992 

We consider e-approximation schemes for indefinite quadratic programming. We argue that such an approximation can be found in polynomial time for fixed e and t, where t denotes the number of negative eigenvalues of the quadratic term, Our algorithm is polynomial in 1/e for fixed t, and exponential in t for fixed e. 

We next look at the special case of knapsack problems, showing that a more efficient (polynomial in t) approximation algorithm exists. 

### **1. Nonconvex quadratic programming** 

Quadratic programming is a nonlinear optimization problem of the following form: 

|minimize<br>_½x T Hx + h T x_|(1)|
|---|---|



subject to _Wx >~ b._ 

In this formulation, x is the n-vector of unknowns. The remaining variables stand for data in the problem instance: H is an n x n symmetric matrix, h is an n-vector, W is an m x n matrix, and b is an m-vector. The relation "~>" in the constraint _Wx >1 b_ is the usual componentwise inequality. 

Quadratic programming, a generalization of linear programming, has applications in economics, planning, and many kinds of engineering design. In addition, more complicated kinds of nonlinear programming problems are often simplified into quadratic programming problems. 

No efficient algorithm is known to solve the general case of (1). The lack of an efficient algorithm is not surprising, since quadratic programming is known to be NP-hard, a result due to Sahni (1974). More recently, Vavasis (1990) showed that the decision version of the problem lies in NP, and hence is NP-complete. 

_Correspondence to:_ Dr. Stephen A. Vavasis, Department of Computer Science, Cornell University, Ithaca, NY 14853, USA. 

Part of this work was done while the author was visiting Sandia National Laboratories, Albuquerque, New Mexico, supported by the U.S. Department of Energy under contract DE-AC04-76DP00789. Part of this work was also supported by the Applied Mathematical Sciences Program (KC-04-02) of the Office of Energy Research of the U.S. Department of Energy under grant DE-FG02-86ER25013.A000 and in part by the National Science Foundation, the Air Force Office of Scientific Research, and the Office of Naval Research, through NSF grant DMS 8920550.

<!-- page 2 -->

_S.A. Vavasis / Approximation algorithms_ 

280 

Many avenues for addressing (1) have been pursued in the literature. For example, efficient algorithms are known for the special case in which H is positive semidefinite, known as the _convex_ case. See Kozlov, Tarasov and Ha~ijan (1979) for the first polynomial-time algorithm for the convex case. See Kapoor and Vaidya (1986) or Ye and Tse (1989) for efficient interior point algorithms for this problem. Active set methods (see Gill, Murray and Wright, 1981), a commonly-used class of methods for (1), are a combination of local search and heuristics. 

A very successful way to address NP-hard combinatorial optimization problems has been approximation algorithms. In this report, we investigate e-approximation algorithms for quadratic programming. In previous work (Vavasis, 1992a) we considered the _concave_ case, that is, the case that H is negative semidefinite. The concave case, like the general case, is NP-hard. 

First it is necessary to give a definition of e-approximation: 

Definition 1. Consider an instance of quadratic programming written in the form (1). Let f(x) denote the objective function _½xTHx+ hTx._ Let x* be an optimum point of the problem. We say that x ° is an e-approximate solution if there exists another feasible point x # such that 

_f( x <>) - f(x*) <~ e[f(x #)_ -f(x*) ]. 

Notice that we may as well take x # in Definition 1 to be the point where the objective function is maximized. Thus, another way to interpret this definition is as follows. Let P denote the feasible region, and let interval [a, b] be f(P). Then f(x ~) should lie in the interval [a, _a + e(b -_ a)]. 

Observe that any feasible point is a 1-approximation by this definition, and only the optimum is a 0-approximation. Thus, the definition makes sense only for e in the interval (0, 1). Our definition of approximation has been used in our earlier work, and also appears in other places such as Nemirovsky and Yudin (1983). 

This definition has some useful properties. First, it is insensitive to translations or dilations of the objective function. In other words, if the objective function _f(x)_ is replaced by a new function _g(x)= af(x)+ b_ where a > 0, a vector x * that was previously an e-approximation will continue to have that property. A second useful property is that e-approximation is preserved under affine linear transformations of the feasible region. 

We now state the first main theorem of this paper. 

Theorem 2. _Consider the indefinite case of_ (1). _Assume that the feasible region_ {x: _Wx >~ b} is compact. Let t be the number of negative eigenvalues of H. There is an algorithm to find an e-approximate solution to_ (1) _in_ 

**o( [n(n + ~)/,/ZI'I)**

<!-- page 3 -->

_S.A. Vavasis / Approximation algorithms_ 

281 

_steps. In this formula, l denotes the time to solve a convex quadratic programming problem of the same size as_ (1). 

We remark that 1 grows polynomially with the size of the input, as mentioned above. The best asymptotic bound known for I in the special case of linear programming is due to Vaidya (1989). The assumption that the feasible region is compact is discussed further in the next section. 

The algorithm we propose is based on covering the feasible region with small sets, and then enumerating those sets. Many covering algorithms have appeared in the literature. In particular, we refer the reader to Pardalos and Rosen (1987). 

In Section 2 we provide the algorithm and prove Theorem 2. In Section 3 and Section 4 we describe a more efficient approximation algorithm for concave knapsack problems. This is extended to indefinite knapsack problems in Section 5. The knapsack problem has received attention in the literature because it is a simple special case of quadratic programming that exhibits many features of the general case. In Section 6 we indicate why polynomial dependence on 1/e and exponential dependence on t in Theorem 2 is expected. In Section 7 we discuss open questions raised by this work. 

The definition of approximation used for combinatorial optimization differs from out definition and is usually stated as follows. A feasible point x • is an e-approximation if 

]f(x ~') -f(x*)] ~< e" _f(x*)._ 

See, for example, Papadimitriou and Steiglitz (1982) for an extensive discussion of approximation for combinatorial optimization. This definition does not work for nonlinear optimization because it is not preserved when a constant is added to the objective function. In particular, the definition because useless in the case that _f(x*) <~ O._ 

#### **2. Proof of Theorem 2** 

The first part of the proof is a sequence of basis changes. First, we test whether the constraint set {x: _Wx >>- b}_ is full dimensional. This can be done by solving a single linear programming problem as shown by Freund, Roundy and Todd (1985). If not, a linear change of basis lowers the dimension of the problem and ensures without loss of generality that the feasible set is full dimensional. Note that this change of basis does not increase t, the number of negative eigenvalues of H (but it may cause t to decrease). 

Let P denote the constraint set P = {x: _Wx >~ b}._ For the rest of this section, we assume that set P is compact. The difficulty if P is not compact is that we are not able to easily determine whether the original problem is unbounded. Indeed, Murty

<!-- page 4 -->

_S.A. Vavasis / Approximation algorithms_ 

282 

and Kabadi (1987) showed that it is NP-hard to determine whether an indefinite quadratic problem is unbounded. Let us state that as an assumption: 

**Assumption.** We assume P is compact. 

The next step is to compute a _weak L6wner-John_ pair for set P. Recall that a _L6wner-John_ pair for a convex body P c R n is a pair of concentric ellipsoids El, E2 such that E1 c p c E2 and El is obtained from E2 by shrinking each dimension by _1/n._ Such a pair always exists. A weak L6wner-John pair is defined analogously, except that the shrinking factor is 1/((n+l)~). Lovfisz (1986) shows how to compute a weak Lfwner-John pair for a convex body in polynomial time. 

Let us assume that the interior and exterior ellipsoids are defined by 

E l={xC~n: _(x--c)TM(x--c)<~l},_ 

_E2 = {x c 0~": (x - c)TM(x -- C) <~ (n +_ 1)2n}, 

where M is a symmetric positive definite matrix, and e is some n-vector. 

The next change of basis is to translate x by c, thereby centering the L6wner-John pair at the origin. This does not affect the quadratic term of the objective function. Next, find a nonsingular n x n matrix X such that _XTMX = I_ (where I denotes the identity) and such that _XTHX_ is diagonal. Such a matrix exists because M is positive definite, and it can be computed using standard eigenvalue methods. (See Golub and Van Loan (1989).) 

Then change the basis again, replacing x by X ix. After this transformation, we can now make the following assumptions: 

**Assumption.** The objective function has the form 

_½xT Dx + h Tx_ 

where D is diagonal. 

**Assumption.** The constraint set, which we will continue to write as P = {x: _Wx >-_ b}, satisfies the containments S1 c p c $2 where 

Sl={x:xTx<~l} and S2={x:xXx<~n(n+l)2}. 

The basis transformation by X does not change the signature of H, so we can assume that D has t negative diagonal entries. Let us split the vector x into two subvectors, y ~ ~' and z 6 Nn t, such that y corresponds to the negative entries of D. Then we can rewrite the problem as 

minimize _~y Ky + kTy +½zTLz + ITz_ 1 T 



subject to _Ay + Bz >~ b_

<!-- page 5 -->

_S.A. Vavasis / Approximation algorithms_ 

283 

where K is negative definite diagonal and L is positive semidefinite, and (A, B) represents a partitioning of the columns of W. Now, let /3 be the projection of P onto y-space, that is 

_/3={y: Ay+Bz>>-b_ for some zc•"-'}. 

Let $1, $2 be the projections of $1, $2 in y-space, that is 

S,={y:yTy~<l} and _S2={y:yTy<~n(n+l)2}._ 

Clearly S~ c/3 c $2 since projection preserves containment. 

Now we define the "projection" of the convex part of the objective function for y~/3: 

_¢b(y) = min{½zT Lz + ITz: Z ~ ~"-', Ay + BZ >1 b }._ 

With this definition of ¢, the original problem can now be expressed simply as 

minimize _q(y) + ¢(y)_ subject to yc/3 (3) 

where 

_q(y) = ½yT Ky + kT y._ 

This is equivalent to (2). In particular, for any y~ feasible for (2), _q(yl) + qS(y~)_ will be the value of the minimum possible objective function value among all feasible vectors of the form (y~, z). 

We let R c W be the smallest rectangle containing $2, that is, 

**R = [ - (n + 1)x/n, (n + 1)x/n] ×. • • × [ - (n + 1),,/n, (n + 1)x/n]** 

t times 

The next step of the algorithm is to divide R into _m'_ subcubes. The integer rn will be a number on the order of _n2/v~;_ the exact formula is given below. Note that each subcube has side length 2(n + _1),f-n/m._ 

Let the subcubes be denoted R1,. • •, Rp, where p = mt. An example of the sets /3, $1, $2, R and RI,..., Rp in the case t = 2, m = 10 is illustrated in Figure 1. 

We next compute a linear approximation to the function _q(y)_ on each subcube. Let those linear approximations be denoted by hi, • .., hp. These linear approximations are interpolated from the vertices. In particular, focusing on a particular subcube Rj, which may be written as (say) 

_[al, bl] x. • • x [at, b,],_ 

we define 

A,(yl,..., Yt) = ~ _[1Kz( aj + bj)yj + cjyj - ½kjjajb~]_ j=l 

where _Kjj,kj, yj_ denote the components of K, k, y respectively.

<!-- page 6 -->

_S.A. Vavasis / Approximation algorithms_ 

284 

Fig. 1. Sets used by the approximation algorithm. 

Next, we minimize Ai(y)+ 4~(Y) on Ri for each i = 1,..., p. This is equivalent to the following convex quadratic programming problem: 

minimize A~(y) +~zXLz _+ lVz_ 

subject to _Ay + Bz >1 b,_ 

yc R~. 

Let (y~, z ~) be the pair with the minimum objective function value taken over all p convex quadratic programs of this form. 

Let 0 be the maximum absolute difference between A~ and q in R~. One easily checks (see, for example, Vavasis, 1992a) that 



Note that the factor on the right is one eighth of the square of the width of a subcube. We claim that _q(y•) + ~b(y ~)_ is at most 0 greater than optimal. This follows because y~ is a minimizer of the function A (y) + 4~ (Y)- Here, A is defined piecewise to agree with Ai on R~. The pointwise difference between q + ~b and A + ~b is at most 0. Therefore, the difference between their minima is also at most 0. 

Now, the next step is to show the existence of two points whose objective function values differ by at least 0/e. 

We first prove the following lemma about quadratic functions of one variable before addressing the general case. This lemma is also used later on in the discussion of knapsack problems.

<!-- page 7 -->

285 

_S.A. Vavasis / Approximation algorithms_ 

Lemma 3. _Let qo( x ) = ax 2 + bx + c be a quadratic function defined on interval_ [zl, z2] c _~. Let I and u be the minimum and maximum values attained by qo on this interval. Then_ 

_u - l~lla] •_ (z:- z,):. 

Proof. We assume without loss of generality that a t> O, since the claim made in the lemma is preserved if -qo is substituted for qo. Consider the point z' = ~(Z1 .qL Z2). 1 Then some algebra shows that 

_qo(z,) +_ qo(z2) -2qo(Z') = ½a (z:- zl):. 

Next, suppose that _qo(ZO >I_ qo(z2) (the opposite case is similar). Then the previous inequality implies that 

2qo(z0 - 2qo(Z') I> )a (z2 - zl) 2. 

Now the lemma follows, since u >i qo(zl) and _l<~ qo(z'). []_ 

Now we return to the problem at hand. Let /z be the index such that [K~,[ is maximized. Thus, we can estimate from (4) that 



Consider the vector parameterized by a, 



where a occurs as the/xth entry. 

Note that (y(a), 0) lies in S~ for all a c [-1, 1], and hence in P. If we define f(a) to be the objective function in (2) evaluated at (y(a), 0), then we see that f is a quadratic function of one variable whose leading coefficient is ½K~.. Therefore, by Lemma 3, f varies by at least ½1K.. I. This quantity is therefore a lower bound on the range of values of the objective function. 

Thus, if we want to be assured that (y<>, z ~) is an e-approximate minimum, then it suffices to show that 

From (5), it suffices to establish the inequality 



The preceding inequality is solved by taking 

m = [(n + 1)x/-nT/x/-~]. 

This proves Theorem 2. []

<!-- page 8 -->

286 

_S.A. Vavasis / Approximation algorithms_ 

In practice, a more efficient version of the algorithm proposed in this section would construct a hierarchy of subdivisions of R. For example, suppose that m is divisible by 2. Then we could partition R into a mesh with lm grid cells in each dimension and carry out the algorithm of this section. The point returned by the algorithm from the coarse grid would not necessarily be an e-approximate optimum, but the results would give good upper and lower bounds on the value of the objective function in each cube. We could then use these bounds to determine which grid cells need to be further subdivided. Applying these ideas in a hierarchical fashion would lead to a branch-and-bound style algorithm. See Pardalos and Rosen (1987) for algorithms for this style; see Papadimitriou and Steiglitz (1982) for a general description of branch and bound. 

There are also possible improvements to the analysis of the algorithm. For example, instead of enumerating every rectangle Ri in R, we could limit attention to the rectangles that are contained or partly contained in ,~2. This would yield a better running time estimate, but still exponential in t. 

### **3. The quadratic knapsack problem: Exact solution** 

In this section and the next two sections we show that a more efficient algorithm is possible for the quadratic knapsack problem. "More efficient" means polynomial in t and 1/e. The algorithm we propose has the disadvantage that it is only weakly polynomial in the problem size (i.e., the number of arithmetic operations depends on the number of bits in the problem). This is in contrast to other algorithms for knapsack problems mentioned below. 

The quadratic knapsack problem has the following form: 



Here, D is a diagonal matrix. Thus, the objective function is _separable,_ that is, it can be written in the form 

ql(Xl)+"" _"+qn(xn)_ 

where each qi is a quadratic function of one variable. It will be necessary below to make an explicit reference to the coefficients of qi. Accordingly, we write those coefficients as 



In other words, d~ is the ith diagonal entry of matrix D, and e~ is the ith component of vector c. 

The quadratic knapsack problem arises in resource allocation applications. It also arises as a subproblem in algorithms for more general optimization problems. See

<!-- page 9 -->

_S.A. Vavasis / Approximation algorithms_ 

287 

Cottle, Duvall and Zikan (1986) for an application and further references. The convex case of this problem, that is, the case in which all the diagonal entries of D are nonnegative, can be solved in O(n log n) as shown by Helgason, Kennington and Lall (1980). This bound was improved to O(n) by Brucker (1984). The nonconvex case is NP-hard, as proved by Sahni (1974). Polynomial-time algorithms for finding local minima for nonconvex cases have been given by Mor6 and Vavasis (1991) and Vavasis (1992b). 

In this section we propose an approximation algorithm for solving (6) based on _dynamic programming_ (see Bellman, 1957). The observation that knapsack-type problems are amenable to approximation is not novel: see Papadimitriou and Steiglitz (1982) for a dynamic programming approach to a combinatorial knapsack problem. Our contribution is to show that a particular dynamic programming approach is an efficient approximation algorithm for the sense of approximation proposed in Definition 1. 

We start by focusing on the concave case of (6), that is, the case that all the diagonal entries of D are nonpositive. In Section 5 we show how to extend the algorithm to the fully indefinite case. 

Before describing the approximation algorithm, we first give an exact dynamic programming algorithm for the concave case of (6). This algorithm is exponential time, but will serve as the basis for a polynomial-time approximation algorithm. 

First, we start with an assumption to simplify the notation: we assume that the vector a in (6) is actually the vector of all l's, so that (6) may be rewritten: 



This assumption is made without loss of generality because we can always scale variable xi by _1/ai_ to put the problem in this form. (Note that if a~ =0, then xi is decoupled from the rest of the problem and may be deleted and optimized separately. Note also that scaling x~ by _1/a~_ does not affect the sign of the corresponding diagonal entry in D regardless of the sign of a~, so that this transformation does not change the concavity or convexity of the problem.) 

We also assume that l~ < u~ for i = 1,..., n, since if li = u~ for some i, then x~ is uniquely determined and may be deleted. If l~ > u~, then (7) is infeasible. 

The exact algorithm is based on constructing a sequence of real-valued functions /x (k) of one variable. The domain of /x ~k~ is the interval Ig=[ll+'" "+Ik, _Ul +" • • + Uk]._ Let the endpoints of _Ik_ be denoted as Ak and o)k. The actual definition of/z~k~(~ ") for ff c Ik is as follows: 

/z~k~(ff) = minimum of _q,(x~) +''' + qk(xk)_ subject to _XI-~-. • .-~- Xk = ~,_ **(8)** _li<~xi~ui, i=l,...,k._

<!-- page 10 -->

288 

_S.A. Vavasis / Approximation algorithms_ 

Notice that the optimal solution to (7) is exactly/x~n)(3,). Thus, if we had an exact representation of function/z ~n~ available, (7) would be solved. 

The algorithm constructs an exact representation of/x ~k+l) inductively from/x ~k). Clearly it is easy to compute/~1~: function tz~l)(~ ") is a concave quadratic function of one variable (equal to function ql)- The next theorem shows how it is possible to obtain/z ~k+l~. 

Theorem 4. _Each function [~ (k) is a continuous piecewise quadratic function with a finite number of breakpoints; the pieces are always concave. Moreover, for k>_ 1, _/z (k~(~) is equal to either:_ 

- (i) /z~k-1)(b) _+ qk(~-- b), where b is some breakpoint of tx ~k-r~, or_ 

- (ii) _I~(k-l~(~ - t)+qk(t), where t is either lk or Uk._ 

Remarks. 1. We consider the endpoints of Ik-1 (namely, /~k 1 = 11 +" " " + _lk-1_ and _tOk-1 = Ul +" " " + Uk-1)_ as breakpoints of ~(k-l~ for case (i) in the theorem. 

2. An example of a function/z ~n) is plotted in Figure 2. This example was generated from a random instance of (8) with n = 6. 

Proof of Theorem 4 _(Sketch)._ First, notice that/.£(k) can be entirely determined from /.z (k-l) because of the "principal of optimality" common to many dynamic programming approaches. We omit the argument, but provide the recursive formula 

_Iz~k)(~)=min{tx(k-l~(~--t)+qk(t): t~[lk, Uk],~--t~[Ak--l,tOk_ 1]}. 

(9) 



<!-- Start of picture text -->
0  I  i  i  i  ,  i<br>-0.05<br>-0.1<br>-0.15<br>-0.2<br>-0.25<br>-0.3<br>-0.35<br>-0.4<br>-0.45<br>-0.5<br>0  0.5  1  1.5  2  2.5  3  3.5<br><!-- End of picture text -->

Fig. 2. An example of/x ('°.

<!-- page 11 -->

289 

_S.A. Vavasis / Approximation algorithms_ 

Once this equation is established, everything stated in the theorem follows from the well-known fact that the minimizer of a concave function defined on an interval is always achieved at one of the endpoints of the interval. The full proof of this theorem appears in Vavasis (1991). [] 

The preceding theorem suggests an algorithm for finding an explicit representation for Ix(k) from Ix(k-l). Specifically, write down the finite list of piecewise quadratic functions of ff defined either by the formula in case (i) or in case (ii). These are functions of ff defined on subintervals of _Ik._ Then compute their pointwise minimum by scanning the pieces from left to right and computing intersections. We call the algorithm for constructing /x (k) from _Ix(k 1) Scan-Breakpoint._ We call the entire minimization algorithm _Exact DP_ (here, DP stands for dynamic programming). We discuss efficient implementations of Scan-Breakpoint in the next section. 

Exact DP is exponential-time in the worst case because the number of breakpoints in Ix(k) can grow exponentially with k. (It should not be a surprise that the algorithm is not polynomial-time--minimizing (7) in the concave case is NP-hard.) 

Below we propose an approximation algorithm called _Approx DP_ based on Exact DP. The basic idea of Approx DP is straightforward: instead of computing the sequence of functions IX(l), IX(Z), . . . , we compute approximations: ~(1), 7r(2), .... 

The main idea underlying the approximation scheme is that tx (k) on a sufficiently small interval may be replaced by a linear interpolation without introducing too much error. The reason for the interpolation is to bound the number of breakpoints that occur in ~r (k). Because of the way "approximation" is defined by Definition 1, the bound on the error from linear interpolation must have the form that the difference between Ix(k)(ff) and a linear approximation to it is bounded above by a (small) constant multiplied by the range of the objective function in (8). 

Providing such a bound is the purpose of the upcoming theorem, the main result of this section. In order to state the theorem, we need a function to describe the objective function range in (8). Let 



Thus, the definition of _p(k)_ is identical to the definition of Ix(k) except we take a maximum instead of a minimum. We remark that _p(k)_ has considerably more structure than Ix(k); it is globally concave, has a linear number of breakpoints, and can be computed in polynomial time. We return to this subject later. 

The main theorem about approximation with linear interpolation requires two more lemmas about quadratic functions of one variable. The first lemma says that if q is an initially increasing concave quadratic function that stays positive, then it must have a certain range.

<!-- page 12 -->

290 

_S.A. Vavasis / Approximation algorithms_ 

Lemma 5. _Let q(x) be a concave quadratic function such that q(O) = O, q'(O) = b with b >! O. Suppose r >i 0 and suppose that q is nonnegative on_ [0, r]. _Then the maximum value of q on_ [0, r] _is at least ]br._ 

Proof. We can write _q(x)= ax2+ bx,_ where a is some nonpositive real number and b is as in the lemma. If a = O, then the result is obvious since _q(r) = br._ Similarly, if r = 0 or b = 0 then the result is immediate. Thus, assume that a < O, r > O, b > O. The fact that q is nonzero on [0, r] means that _ar2+ br >~ O._ Since q is concave, its maximum value overall is attained at _-b/(2a)._ 

On interval [0, r] the maximum is attained either at _-b/(2a)_ or at r, whichever is smaller. Suppose the maximum is attained at r so that _r~-b/(2a),_ i.e., a~ > _-b/(2r)._ Then we compute that 

_q(r) = ar 2 + br >I -b/(2r) •_ r2+ _br >I ½br._ 

Thus, the lemma is proved in this case. 

If the maximum is attained at _-b/(2a),_ then we compute that 

_q(-b/(Za)) = a. (-b/(2a))2 + b. (-b/(2a))=-b2/(4a)._ 

Now we use the fact that _ar2+ br~ O,_ i.e., _a >i -b/r_ to obtain _q(-b/(2a)) >~br. []_ 

The next lemma gives a lower bound on the leading coefficient of a concave quadratic function in the case that its rate of increase drops by a factor of ½ or more. 

Lemma 6. _Let q(x) be a concave quadratic function of one variable, and v, w two real numbers such that 0 < v < w. Let p denote q(v) - q(O), and suppose that p > O, and suppose also that_ 

_q(w) - q(O) <~ ~v "_<sup>_p._</sup> 

_Then the leading coefficient of q is at least p/[2v(w-_ v)] _in absolute value._ 

Proof. Let _q(x) = ax2+ bx + c,_ with a ~< 0 by assumption. Then the inequality in the lemma becomes 



i.e., 

_awe + ½bw - ½avw <- O._ 

Now, p = _av~+ by,_ so _b =p/vav,_ thus we have 

_aw2 + ½( p / v - av ) w -½avw <~ O._ 

Simplifying and solving for a gives the result. [~

<!-- page 13 -->

291 

_S.A. Vavasis / Approximation algorithms_ 

Now we state the key theorem about approximating/z (k). Inequality (13) below bounds the difference between iz (g) and a linear approximation to this function in terms of the range of the objective function. 

Theorem 7. _Let b~ , b2 be two points in Ik such that bl < b2. Suppose_ ~c[bl, b2]; _in particular, write_ 



_for ch ~_ [0, 1]. _Let us also make the following assumptions._ 



_and_ 

(ii) _For each j=_ 1,..., k, 



_(in particular,_ k > 1). 

_Let h denote the value of l ~ (~) interpolated linearly from bl, b2 evaluated at ~, i.e.,_ 

**_h = (1 - 4~)~(b~) + 4~(b2)._** 

_Then_ 



_where_ 



Remarks. Before proving the theorem, we make a few remarks about its contents. Observe that the parenthesized expression on the right-hand side of (13) is the range of the objective function in (8). Notice also, that in order for (11) to hold, and for y to remain small in (14), the size of the interval [bl, b2] must shrink as the interval approaches either endpoint of [Ak, tOk]. In other words, the linear approximation must become finer near the endpoints of Ik. This is because range of the objective function shrinks at these points, so we would expect that the approximation must be more accurate in an absolute sense. In the extreme case, tx~k~(Ak) = p(k)(Ak) and similarly for tOk. 

The final remark concerns the condition that uj -/j be no more than half OJk -- Ak. This condition makes the approximation process (described below) more complicated. Unfortunately, this condition is necessary because the theorem becomes false if it is dropped. (See Vavasis (1991) for a counterexample.) 

**Proof** of Theorem 7. We introduce more notation. We assume k is fixed, and let f denote the objective function in (8) (i.e., _f(x) = ql(xl) +" • • + qk(Xk))._ Let v denote

<!-- page 14 -->

292 

_S.A. Vavasis / Approximation algorithms_ 

the optimizer when ~" is taken to be b~ in (8). In other words, _f(v)=/x(k~(ba), v~ +" • • + Vk = b~,_ and li ~< v~ <~ u~ for i = 1,..., k. Let z be the optimal vector in (8) for ~', and let w be the vector corresponding to _tx(k)(b2)._ 

The theorem defines h to be the linear interpolation off(v) and f(w): 

h = (1 - _q~)f(v) + Of(w)._ 

Thus, the goal is to bound _If(z)hi._ 

We consider several cases. In each case, we find two feasible points for (8) whose difference in objective function values is a multiple of _If(z) - hi._ The proofs in each of the cases seem to be fairly technical; we have not identified a principle underlying this theorem. 

_Case 1,f(z)<<- h._ We claim that there is at least one component, say z~, of z such that _u~-z~ >>-(OOk- ~)/k._ This follows immediately when we notice that the sum of u~ - z~ for i = 1,..., k is exactly _Wk -- ~._ Similarly, there is at least one component, say z~, such that _z~-l~>~(~-hk)/k._ 

If we relax the conditions for o- and ~-, and require only that 



and 



then we can assume without loss of generality that o- ¢ z. The reason for this is as follows. Suppose that only one index o- satisfies (15). Then by summing up the values of ui - zi for i ¢ ~r, we can deduce that _u~ - z~ >~(Wk -- ~)._ Similarly, supposing that only one index r satisfies (16) leads to the conclusion that _z,--l,>~(~--Ak)._ Finally, assuming that o- = T, we add the two preceding inequalities to obtain 

Uo - -- lo " I> ~(wk - ,~k ). 2 

But this contradicts (12). 

Thus, we assume cr¢ z. Next, we introduce the following real-valued quadratic function: 



Here, e~ is the vector in ~k whose entry in position ~r is 1, and whose other entries are zeros. Vector e, is defined similarly. 

Note that the vector _z + re~ - re,_ is feasible for (8) for r between 0 and r~, where 

rl = min(u~ - z~, z, - 1~). 

In particular, the components of _z + re~ + re,_ add up to ~', and each component is between li and u~. 

Thus, _g(r) >~ 0_ for all r ~ [0, rl] because _f(z)_ is the minimizer in (8).

<!-- page 15 -->

293 

_S.A. Vavasis / Approximation algorithms_ 

Next, observe that we can come up with an explicit formula for _g(r)_ using the notation introduced earlier for the coefficients of the q/s, 

_g(r) = (c~ + 2d~z~ - c, -2d,z~)r+ (d~ + d,)r 2._ (18) 

We now obtain a lower bound on the linear coefficient in _g(r)._ Observe that 

_f(z + (b2 - ()e,~) -f(w) >! 0_ (19) 



Now we analyze the o- component of z + (b2- ~')eo- Once again we use (11) as well as (15) and (20). 

_z,~+ b2-~ <~ z~+ b2-bl_ 



This proves (19). We can rewrite (19) as 

_(c,~ + 2d,~z,~)(b2 - ~) + d,~(b2 -_ ~.)2 _>~ f(w) -f(z)._ 

By comparing _f(z(~-_ bl)e,) to _f(v)_ we obtain in a similar fashion the inequality 

- (c~ + 2d, z~)(~"- bl)+ _d,((- b,) 2 >~f(v) -f(z)._

<!-- page 16 -->

294 

_S.A. Vavasis / Approximation algorithms_ 

If we divide the first inequality by b2- ~" and the second by ~'- bl and add them together, we obtain 

_c~ + 2d~z~ - G - 2d~z~ + d~(b2- ~) + d~(~ -_ bl) _>f(w) -f(z) 4_<sup>**_f(v)_**</sup><sup>_~ f ( z )_</sup> _b2- ~ ~- bi_ 

Now we observe that the last two terms on the left-hand side are both negative, so dropping them does not change the truthfulness of the inequality. On the right-hand **side, we can take a common denominator, plug in the definition of qS, and rearrange** to obtain 







Notice that the expression in square brackets is exactly _h -f(z),_ where h was defined above as the interpolation off(v) and _f(w)._ Thus, we have 







Notice that the expression on the left-hand side of this inequality is the linear coefficient of _g(r)._ 

Thus, we have a lower bound on the linear coefficient of g (r) (nonnegative because the hypothesis for this case is that _h>~f(z)),_ and we also know that _g(r)_ is nonnegative on [0, rl] and zero at the origin. Therefore, we can apply Lemma 5 to conclude that g attains a value of at least 



Recall that _g(r)+f(z)_ corresponds to a feasible value for (8) on [0, rl]. Thus, 



Now we notice that 



is at least 4/(b2-bl). Also, r~ (defined above) is at least min(w k -if, ~-Ak)/(3k) by choice of or and ~-. Thus, 



Now we apply (20) and its analog for if-}k k to conclude that 



This proves the theorem.

<!-- page 17 -->

_S.A. Vavasis / Approximation algorithms_ 

295 

_Case 2, f(z) >1 h._ (This case will be subdivided into Cases 3, 4, 5 and 6.) Again, we start this case by identifying particular subscripts o" and ~'. Define two index sets J and K as follows: 



Note that an averaging argument similar to the argument of Case 1 shows that J, K are both nonempty. 

_Case 3, f( z ) >- h, and there exists either a o- ~ J such that w~ - v~ >~ ½( u~ - v~), or a cr c K such that w~- v~ >~½(v~-l~)._ Note that in either choice for this subcase, we can conclude that 



by definition of J and K. 

In this case, let 

g, = (1 - _6)f(v + (~ - b~)e,~) + 6f(w - (b2 - ~)e,~)._ 

Notice that g~ is the weighted average of f evaluated at two points (namely, _v+(~-bl)e,,_ and _w-(b2-~)e,,)_ feasible for (8). The fact that _w-(b2-~)e,~_ is feasible for (8) is proved as follows (the proof for _v + (~-bl)e,~_ is similar). Clearly the components sum to if, and all components are between li and ui except possibly the cr component. Now we have a calculation for this component analogous to (21) using (11) and (22): 



Therefore, gl ~f(z). We can come up with an explicit expression for gl in terms of the objective function coefficients: 

gl = h + 2d~(be- _bl)(v~ -_ w~) q5 (1 - ~b) + d~b (1 - 4~)(b2 - bl) 2 

~< h + 2d~(b2- _bl)(v,~ -_ w~)th (1 - tb). 

Note that the last term of the right-hand side of the first line is negative and hence was dropped. 

Now we define 

g2 =f((1 - ~b)v + 6w).

<!-- page 18 -->

_S.A. Vavasis / Approximation algorithms_ 

296 

Once again, observe that the argument tof is feasible for (8). Therefore, _g2 <- p(k)(~)._ We can write an explicit expression for g2 as follows: 





Notice that all terms of the summation are negative. 

Comparing the inequalities for gl and g2, we conclude that 



Plugging in other inequalities so far including (22) gives 



Subtract /~(k)(~.)_ h from both sides to obtain 



Using (11), the numerator can be simplified to obtain 



_Case 4, f(z)>~h, and for all it J, Wi--vi~l(ui--Vi) and for all icK, wi-vi<~_ ½(vi - li). We select a o- ~ J and a ~" c K. We claim that without loss of generality, we may assume o- ~ ~-. Suppose to the contrary that J = K = {or}; we will argue that this leads to a contradiction. 

We note by definition of J that the sum of ui- vi for i~ J is at most _~(Wk- ba)._ On the other hand, the sum of u; - v~ overall is equal to _Wk -- b~._ Therefore, if J = {o-} we conclude that 



Similar reasoning from the premise that K = {~r} shows that 

w. - t,~ ~> 32(b2 - ak). 

Adding the two preceding inequalities shows that 



Now we obtain an upper bound on w~-v,~. Note that since tr~ J c~ K, by the hypothesis for this case, 

_w~-v~<~(u~-v~)_ 

and 

_w.-v.<~k(w~-l~)._

<!-- page 19 -->

297 

_S.A. Vavasis / Approximation algorithms_ 

Adding these two inequalities and simplifying yields 

_w~-v~ ~'~(u~-l~)._ 

Now we combine this inequality with (23) to obtain 

6(u~ - 1~) ~>~(w~ -'~k)- 

But this contradicts (12). Thus, without loss of generality, o-~ r. 

Now, define two concave quadratic functions of one variable r as follows: 

gl(r)=(1--~)f ~-I-1_~ eo- +q~f 

and 

_g2(r)_ =f((1 _- qS )v + 49w + r(e~ - e,))._ 

We make several observations about these functions. First, observe that _g2(r) >i gl(r)_ for all values of r because f is a concave function (gl corresponds to a weighted average of f at two points, g2 corresponds to f evaluated at the weighted average of the points). 

Second, note that gl(0) = h; this follows from the definition of h. Define 

_r, = ~b(1- ch )( b2- b,)._ 

Note that 0 ~< rl ~< 2( b2 - bl). The third observation is that _g~ (ra) >-f(z)._ This is because gl(rl) corresponds to a weighted average off evaluated at two points feasible for (8), namely, _v+rle~/(1-¢)_ and _w-rle~/¢._ In particular, the sums of the components at each of these points is equal to ~'. Also, each component of these two vectors is between li and u~. For example, we can check on component o- of _v+r~e~/(1-c~)_ which is /~q-(~-bl): 

_v~+(~-b,)<-u~-(u~-v~)+(b2-b,)_ 



I,/o-. 

Thus, the weighted average _g~(r~)_ must be greater than or equal to f(z), which is the minimum for (8). 

Next, define 

r2 = min(u~ - ((1 - ~b)v~ + ~bw~), (1 - ~b)v, + q~w~ - l~). 

Observe that (1-~b)v+c~w+r(e~-e,) is feasible for (8) for all r between 0 and 1"2 (i.e., the components add to ~" and are between li and _ui)._ Thus, g2(r) _~f(z)_ for all

<!-- page 20 -->

298 _S.A. Vavasis / Approximation algorithms_ 

r c [0, r2]. Notice also that 

_u~-((1-ch )v~+ 6w~)= u~- v~ + 4~(v~- w,~)_ 



> 2(tOk - _b,)/(9k)._ 

This puts a lower bound on the first term in the definition of r2. A lower bound in terms of b2-Ak is similarly obtained for the second term. Note that in the above chain of inequalities, we used the hypothesis for Case 4, the definition of J, and the fact that th <~ 1. 

Thus, we conclude that 

1"2>/2 min(wk - bl, b 2 - ak)/(9k). 

Let p = _gl(rl)- h;_ by the observations above, _p >~f(z)- h._ We now take two subcases. 

_Case 5, same assumption as Case 4, and_ 



Then we also know that 



this follows from plugging in the inequality for p and also the fact that g2 ~> gl- But recall that g2(r2) corresponds to a feasible point in (8), and therefore _p(k)(~) >!_ g2(r2)Thus, we have the bound 



Subtract _f(z)- h_ from both sides to obtain 



Plugging in the upper bound for r~ and lower bound for r2 yields 



Using (11) yields 



This proves the theorem.

<!-- page 21 -->

299 

_S.A. Vavasis / Approximation algorithms_ 

_Case 6, same assumption as Case 4, and_ 



In this case, we can apply Lemma 6 to conclude that the leading coefficient of gl is at least _p/(rl • (r2- r~))_ in magnitude: We can write an explicit formula for this coefficient; it is equal to 



Thus we have the inequality 



Multiply both sides by 4,(1 -05) and substitute the definition of rl to obtain 





Next, observe that the leading coefficient of g2 is equal to d~ + d~. Clearly we have _-d~-d~_ -4,d~ - (1 - 4,)d~ 

since d~, dr are nonpositive. Thus, 



Now we apply Lemma 3 to conclude that the range of g2 on interval [0, r2] is at least 



The range of g2 is a lower bound on p(k>(~,)_f(z), so 



Now we use the fact that _p >~f(z) - h_ and the lower bound on r2 to obtain 



This concludes the proof of the theorem; all cases have been covered• [] 

### **4. The quadratic knapsack problem: Approximation** 

We now turn to the approximation algorithm Approx DP. The construction of the functions ~.(k) is fairly complicated; the various conditions in the theorem of the last section suggest that a simple-minded approximation scheme for tx (k) might fail.

<!-- page 22 -->

300 

_S.A. Vavasis / Approximation algorithms_ 

Recall that function ~(k) is an approximation to /x (k). The construction of 7r (k) is inductive: ~(1) is set to ~(1), and ~(k) is constructed from ~.(k-l). 

We assume that the variables are sorted so that 

Ul -- 11 ~< u2-/2 <~" " " <~ U. -- I,. (24) 

(Note that no such assumption was necessary for Exact DP.) Function ~r (k) will be piecewise quadratic and continuous, with each piece concave. Most pieces will be linear (which is a special case of concave). To construct ~(k), we first construct an intermediate function ~.(k) using Algorithm Scan-Breakpoint described in the last section. Scan-Breakpoint is applied to ¢r (k-~) and _qk;_ thus, 

_~r(k)(~)=min{~(k-1)(~--t)q-qk(t): tC[lk, Uk],~--tE[Ak_l,tOk_l] }._ (25) 

Algorithm Scan-Breakpoint is applicable because, by the induction hypothesis, function ,/./.(k--I) is piecewise concave quadratic and continuous. Note that if we establish an upper bound on the number of breakpoints of ~.(k-~), then we can also bound the running time of Scan-Breakpoint. Running times will be discussed below. 

From ~.(k) we construct 7r (k) by making linear approximations. There are two cases: the first case is that (12) is satisfied when we take j = k. 

In this case, we divide _Ik_ with breakpoints. Specifically, we place a breakpoint at the center of _Ik" ,_ call this bo. Thus, bo = 1(Ak + tOk). Note that for an interval [bl, b2] to the left of bo, (Ok-bl will exceed _b2--Ak_ in (11). The opposite holds to the right of bo. Thus, the two halves are treated separately. First we place a series of breakpoints b~, b2,..., _bt_ between bo and _tog_ geometrically spaced. Let 3 > 0 be a small parameter proportional to _e/n 2_ (the exact formula for 6 is given below). Define p = 1 - 6, and let 

b~ _= bo+~(Wk_ --Xk) • (1 _pi). 

Notice that as i tends to infinity, p~ goes to zero and hence b, tends to tOk. Notice also that 



whereas 



Thus, 



We continue the sequence until we reach _bt_ such that 



How large does t have to be to satisfy this inequality? A calculation shows that if we pick

<!-- page 23 -->

301 

_S.A. Vavasis / Approximation algorithms_ 

then we have bt large enough. Using the facts that p = 1 -8 and ]ln(1- 8)[/> 8 we can have the following upper bound on the right-hand side of the previous inequality: 

• j • 

Once b~,..., b, are constructed, we change the value of b, so that (27) holds as an equation. Note that this adjustment cannot increase the distance from bt_ 1 to _b t._ Thus, for this interval, (26) holds if "=" is replace by "~< ". We will need only the inequality form of (26). 

We construct a second sequence of breakpoints, /~1,.-.,/~ defined by 

_b~ = bo--l(tok --_ Ak)" (1 _pl). 

Similar inequalities as in the last paragraph hold for /~1 ..... /~,. Notice that with the same choice of t as above, 

~ ~ Akd- b/l-- / 1 . 

Again, we adjust /~ so that this inequality holds as an equation. 

Once the breakpoints are selected, we define ~r(k)(~) to be the piecewise linear function interpolated from ~.(k)(~) at the breakpoints {/~ .... ,/~1, b0, bl,..., bt}. In the interval [hk, /~t] and the interval [bt, tOk] we set 7/" (k) exactly equal to ~(k) (no interpolation). See Figure 3 for an example of this construction. The algorithm to obtain 7r (k) from 7~ "(k) by introducing breakpoints in this manner is called _Linearize._ Note that the function ¢r (k) is continuous and piecewise concave quadratic. 



<!-- Start of picture text -->
-0.1<br>-0.2<br>-0.3 ¸<br>-0.4<br>-0.5<br>-0.6<br>I  I<br>-0.7  2.5<br>0  o5  1  1:5<br><!-- End of picture text -->

Fig. 3. Construction of "/T (k) (dotted) from ~.(k) (solid).

<!-- page 24 -->

302 _S.A. Vavasis / Approximation algorithms_ 

The second case is that (12) is not satisfied for variable _Xk._ (Note that if (12) fails to be satisfied for a variable xj; then we must have j = k because of assumption (24).) In this case we construct 7r (k) in three pieces. 

In the first piece, we artificially constrain _Xk_ to lie between _lk_ and u~, where 

k-1 _U'k=lk + • (ui--li). i--I_ 

Note that (12) is satisfied with this bound on _Xk._ Notice also that if ~" lies between Ak and m, where 

_m = ul + " " " -l- u k l q- lk_ 

then no value of _Xk_ larger than u~ is feasible in (8). Thus, for ~" in the interval [Ak, m], this artificial upper bound on xk is not actually a restriction (in particular, _tx(k), p(k),_ and ~.(k) are unchanged). 

This interval [Ak, m] is the first piece. We use Linearize to construct a piecewiselinear 7r (k) from ~.(k) in the interval _[;tk,_ W~], where 

_O~'k = ul +" • "+ Uk-l + U'k._ 

A calculation shows that bo chosen by the Linearize algorithm turns out to be exactly m in the previous paragraph. Once Linearize is finished, we discard the breakpoints to the right of bo, and define 7r (k) on [Ak, m] as the resulting piecewise-linear function. The second piece is the interval Ira, m'] where 

_m'=l~+'''+lk_ l+ug. 

(Note that m' ~> m: this follows from the assumption that (12) fails.) In this interval, we define ¢r (k) to be equal to ~.(k). 

The third piece is the interval [m', ~Ok]. In this piece we artificially constrain x~ to lie between l~, and _Uk,_ where 



Once again, with this definition (12) is satisfied. Notice moreover that if ~" E [m', Wk] then no value of _Xk_ smaller than l~ could actually be feasible for (8). Thus, as before, the restriction Of Xk to [l~,, _Uk]_ does not affect tz (k), _p(k)_ or ~(k) for ff c[m', _Wk]._ We apply algorithm Linearize to come up with ~.(k) on the interval [A ~,, _Wk],_ where 

A~,= 1,+.. _"+lk-a+l'k._ 

Notice that b0 constructed by Linearize is coincident with m'. On the interval [m', _Wk]_ we define 7r (k) to be the linear function constructed by Linearize on the restricted problem. 

The algorithm for constructing 7r (k) from ~.(k) in the case that (12) fails is called _Linearize-3._ Thus, Linearize-3 is the algorithm described in the last few paragraphs that works in three pieces. An example of Linearize-3 is illustrated in Figure 4.

<!-- page 25 -->

_S.A. Vavasis / Approximation algorithms_ 

303 



<!-- Start of picture text -->
0<br>-1<br>-2<br>-3<br>-4<br>-5<br>-6<br>-70  1  2  4  5<br><!-- End of picture text -->

Fig. 4. Construction of zr (g~ (dotted) from 7~ (k) (solid) when (12) fails. 

The goal of this construction is to show that 77" (k) approximates /z (k) in some sense. Before proving the main theorem, we first consider what happens to ratios when their numerators and denominators are interpolated• The proof of the following lemma is straightforward and appears in Vavasis (1991). 

Lemma 8. _Let nl,_ n2, dx, d2 _be real numbers such that d~, d2 are positive. Suppose_ t h 6 [0, 1]. _Then_ 



Theorem 9. _We have the following bound for_ ~(k~, k = 1,..., n, _and ~ ~ Ik:_ 



_where_ 

- S k = 144kn~, 

_provided k, n, 6 are such that 144kn6 <~ 1._ 

Proof. This will be proved by induction on k. The base case k = 1 is trivial, since ~r(l~, p(l), and ~(.~(1) are identical functions. We now address the case k~ > 2, where (28) is assumed to hold in the k- 1 case. First, we examine the difference between

<!-- page 26 -->

304 

_S.A. Vavasis / Approximation algorithms_ 

~.(k) and/x (k). Fix a particular ~'e _Ik._ Referring to (9), suppose the minimum for ~" is achieved at a particular tl, i.e., 



Since ~.(k) is defined by (25), there is a t2 such that 



NOW we do a calculation, taking into account the inductive hypothesis and also the fact that t I is chosen to be a minimizer: 







Next, we bound the bracketed expression above: 

_o(~-'(~-_ **_tm) - ~ (k-,(~_ t=) =_** _(o ~ "(~-_ **_t~) + qk( t~) )_** 



Combining the two previous chains of inequalities shows that 

A similar bound is proved symmetrically for ~.(k)(~) _ tt(k)(~.). Thus, we conclude that 

Thus, we have a bound on the difference between/~(k) and ~.(k). If ~" does not lie in the linear pieces constructed by Linearize or Linearize-3, then the two values ~.(k)(~.) and ,k(k)(~ ") are identical. Thus, if ~(k)(~)= ~.(k)(~-) then (29) proves the theorem, since _Sk-, <~ Sk._ 

The more complicated situation is that ~ happens to lie between two consecutive breakpoints, say bl and bm. Choose ~b ~ [0, 1] so that 

~" = (1 - ¢9)b, + ~bbm. 

Let h denote the interpolated value of/z (~), that is, h = (1- ~b)/z(~)(b~)+ ~b/z(k)(bm). Note that by definition of ~-(~) we have the relation 

~r(k)(~ ") = (1 - 4))~'(k)(bl) + ~b~(~)(b2).

<!-- page 27 -->

305 

_S.A. Vavasis / Approximation algorithms_ 

We first take the case when (12) holds and Linearize was used. By construction of the breakpoints, we know that 





Therefore by Theorem 7 we conclude that 



Notice that in (29) we showed that 





for i = 1, 2. The same bound holds if the two terms in the numerator are interchanged, also for i = 1, 2. We can interpolate the numerator and denominator of the left-hand side of the preceding inequality between bl and b2, applying Lemma 8, to conclude that 



where pl = (1- _qS)p(k)(bl)+ 4)p(k)(b2)._ Rewriting this, we have 

_[h--~r(k)(C)l<~Sk 1" (p,-h)._ 

NOW we add _Sk-l(h _p(k)(~))_ on the right-hand side, using (30). We also note that since _p(k)_ is globally concave, pl ~< p(k)(~). Thus, we obtain 

]h - ~r(k~(~)l ~ _Sk-l(p(k)(~) -- h)_ 



Since the assumption stated in the theorem is that _Sk-1_ ~ 1, we have 

_Sk_ 1(1 + 72k~) ~ _Sk-i +_ 72k& 

Now we add (30) and (31), applying the triangle inequality on the left, to obtain 



which proves the theorem, by definition of _Sk._ 

The last case is ¢ lies between two breakpoints, _b~, b2,_ linearized by Linearize-3, say for example, in the first piece computed by Linearize-3 (the third piece is handled analogously, and the second piece needs no further analysis since zr (k)= ~.(k) on the second piece). In this case, all the calculations of the previous case hold, except the derivation of (30) is more complicated. Specifically, we can obtain (30) by

<!-- page 28 -->

_S.A. Vavasis / Approximation algorithms_ 

306 

applying Theorem 7 to the problem in which _Xk_ is restricted to _[lk, U'k]_ where u~, was defined above in the description of Linearize-3. For the restricted problem, (12) holds. Moreover, the breakpoint distances are defined in terms of the restricted problem, so we get (30) for the restricted problem. Finally, we observe (as noted above) that jt~(k) and _p(k)_ are unchanged when _Xk_ is restricted. [] 

Recall that the goal of this whole procedure was to show that 7r(')(y) is within e .(p(')('y)-/z(')(y)) of/x(')(y). This bound will hold, according to the preceding theorem, provided that 3 is chosen so that 

e 1> 144n26, 

i.e., _a <~ e/(144n2)._ 

This completes the description of algorithm Approx DP for the concave case of (6). In the next section we discuss the extension to the indefinite case. We cover two additional topics in this section for the concave case: identification of the vector x ° and running time. 

First, we discuss the construction of x ~. Note that algorithm Approx DP returns only an approximate value of the optimum solution, not an approximation vector. There is a standard technique in dynamic programming to obtain the optimizing vector from the optimal solution. Specifically, the DP algorithm is augmented so that it tags the data items computed at each step with their source from the previous step. In the particular case of Approx DP, the tags take the form of a vector _x(k)(bi),_ such that the optimal objective function of (8) is approximately attained at this vector when ~ = bi. Here, b/is a breakpoint of zr (k). Thus, by saving one vector per breakpoint, an approximately optimal solution may be constructed. 

Some technical difficulties are encountered in the analysis of how far _f(x(k)(b~))_ lies from ~r(k)(b~). These difficulties stem from the fact that no bound has been derived on ] ~.(k)(~.) _ ~.(k)(~.)l in the preceding analysis. This requires the construction of _x(k)(b~)_ to be more complicated than might be expected. The details are in Vavasis (1991). 

The last topic before turning to the indefinite case is the running time. The main work of Approx DP is n calls to Scan-Breakpoint. A straightforward implementation of Scan-Breakpoint would require time proportional to r 2 log r, where r is the number of breakpoints of ~.(k-1). In this implementation, the various concave quadratic functions on [hk, ~Ok] would be written out explicitly--their number would be proportional to the number of breakpoints of 7r (k 1). Then the pairwise intersection between every pair would be computed (at most O(r 2) intersections) to determine new breakpoints. The new list of breakpoints would be sorted (requiring r 2 log r steps), and then ~(k) would be written down. 

It turns out that Scan-Breakpoint can be implemented much more efficiently using an algorithm by Hershberger (1989), which finds the lower envelope of parabolic segments. The running time obtained by Hershberger is O(n. _a(n) •_ log n), where _a(n)_ denotes the "inverse Ackerman function". This function grows extremely

<!-- page 29 -->

307 

_S.A. Vavasis / Approximation algorithms_ 

slowly; for any problem size that might ever be computed, it is safe to assume a(n)<~6. Hershberger also gives more detail about a straightforward divide-andconquer approach, including running time estimates. 

Thus, to bound the running time it suffices to bound the number of breakpoints in ~.(k~. There are three kinds of breakpoints in ~.(k~; we will bound each kind separately. 

The Type I breakpoints are those introduced by Linearize or Linearize-3. An upper bound on the number of these breakpoints was derived above; the bound is 



The Type II breakpoints are those occurring in the intervals _[hk,_ /~] and [bt, tog]. We claim that there are at most O(k) of these breakpoints. We skip the details of this argument (see Vavasis, 1991). Type III breakpoints are the breakpoints of zr (k) occurring between m and m' in Linearize-3. It can be shown using an argument analogous to Theorem 4 that zr(k)(~) for ~c (m, m') will have the form 



where b is a breakpoint of 7r (k 1). It cannot have the form _~r(k-~)(~--b)+ qk(b),_ where b = _lk_ or b = _Uk,_ because ~'-b ~ [hk_l, Wk_l] in this case. For example, we can compute that 

_~-- lk > m -- lk >~ Ul + " • " -~ Uk_ 1_ 

by definition of m. Thus, ~.(k)(~.) is one of I possible concave quadratic functions, where 1 is the number of breakpoints of ¢r (k-~). A more careful analysis shows that each quadratic function can occur in only one piece, so that the total number of Type III breakpoints is bounded by 1, and, moreover, that b in (32) cannot be a Type II or Type III breakpoint of zr (k-~) (only a Type I breakpoint). The details are in Vavasis (1991). 

Thus, the total number of breakpoints is asymptotically dominated by r, the number of Type I breakpoints. The running time of Scan-Breakpoints is proportional to _ra (r)log_ r, and the total running time is dominated by n calls to Scan-Breakpoints. This gives a total running time estimate of 

_O(nra(r)_ log r) 

where 



If we also want to compute the vector x(")(y), another term of the form _n2r_ is added to the running time.

<!-- page 30 -->

308 

_S.A. Vavasis / Approximation algorithms_ 

We remark that this running time is bounded by a polynomial in _n/e_ and in the size of the problem. In particular, the logarithmic factor is bounded by the number of bits to write the problem assuming that all the input data for the problem is integral. This is known as a "weakly polynomial" algorithm, meaning that the number of arithmetic operations depends on the number of bits in the problem. 

### **5. The quadratic knapsack problem: Indefinite problems** 

Our next task is to extend Approx DP to handle general indefinite problems. Given an indefinite instance of (6), we split the variables into two vectors y and z, convex and concave, as follows: 



Here, C is a positive semidefinite matrix and D is a negative semidefinite matrix. Note that the linear variables (those whose quadratic coefficients are zero) may be assigned to either y or z. 

The next step is to compute an approximation for the concave part. This is done using the algorithm in the last section. In particular, we obtain a function ~-(~') defined on the interval 

**[I~+...+1" 2, u', +... + u'2]** 

such that 

||1~(~')|- ~(,|;')1 ~<~.(p(~')-|<br>_~(~))_|
|---|---|---|---|---|
|where|||||
||/x(~')|=|minimum of|_zTDz +dTZ_|
||||subject to|_zl +" • • + zn 2 = ~,_|
|||||_l~ ~ zi ~ u~ ,_<br>_i = l, . . . , n2,_|
|and|||||
||p(~')|=|maximum of|_zTDz+dTz_|
||||subject to|Zl +" • • + zn2 = if,|
|||||_l~ <~ zi <~ u~ ,_<br>_i = l, . . . , n2._|
|Once|we hav|e ~r,|then we also c|ompute a function tp for the convex part defined|
|by|||||



|41(0)<br>=<br>minimum of|_yVCy+cVy_||
|---|---|---|
|subject to|_Yl q- " " " q- Ynl_|_= O,_|
||_li<-yi<~ui,_|_i=l,...,nl._|

<!-- page 31 -->

_S.A. Vavasis / Approximation algorithms_ 

309 

We remark that ~0 can be exactly computed in O(nl log n~) time. Function qJ has the following properties: it is piecewise quadratic and (globally) convex, with O(n0 breakpoints. The algorithm to compute ~ is described in detail in Vavasis (1992b). Briefly, the idea is as follows. For a fixed 0, this problem is a convex minimization problem and hence is solved when the KKT conditions are satisfied. There is only on KKT multiplier of importance, namely, the multiplier A for the equation constraint. It is possible to deduce values for all of the variables, and hence also for the objective function, given A. Moreover, it is possible to explicitly solve this problem (first observed by Helgason, Kennington and Lall, 1980) by solving for A. If 0 is indeterminate, then one can write down an explicit monotonic dependence of A upon 0, and hence of the optimal objective function upon 0 -- this dependence is the function ~0. 

From ~r and ~0 we now can approximately solve the indefinite problem (33). Specifically, we have to minimize the sum 

~-(~) + q,(~,- ~) 

for all choices of ~" feasible for ~r such that y- ~" is feasible for ~0. This is done by looping over the breakpoints of ~-. 

When the minimizer ~.o is identified in the preceding formula, we can claim that we have an e-approximate minimum for the whole problem. Write the approximate minimum as qO: 

qO= 7r(~o) + ~O(y_ ~.o). 

This is an overall e-approximate minimum. See Vavasis (1991) for the details of this claim. Thus, we have proved the following theorem: 

**Theorem** 10. _Consider an indefinite quadratic knapsack problem of the form_ (33). _Then an e-approximate minimum can be computed in time proportional to_ 

O(nl log _nl + nera(r)_ log r) 

_where_ 



#### **6. Dependence of the running time on the parameters** 

In this section we discuss our two main theorems (Theorem 2 and Theorem 10). We give some indication why the dependence on e and t or n that we obtained in the main theorems might be expected.

<!-- page 32 -->

_S.A. Vavasis / Approximation algorithms_ 

310 

First, we address the dependence of Theorem 2 on e. To simplify this discussion, let us restrict attention to the case t = 1, for example, a quadratic objective function of the form _cy 2 +fTz,_ where y is a scalar unknown and c < 0. Suppose that we were able to obtain an approximation algorithm with running time dependence on e better than 1/e. Suppose, for example, that we had an approximation algorithm whose running time were polynomial in Ilog el. It is known that if a point is sufficiently close to optimal for an instance of quadratic programming-- in particular, within 2 -°(L) of optimal I then an exact optimum may be found in polynomial time. Here, L denotes the number of bits needed to write the problem. If there were an approximation algorithm whose running time were polynomial in Ilog el, then we set e = 2 -°(L) and in polynomial time come up with an exact solution to the concave problem with objective function _cy 2 +fTz._ 

This would seem to contradict recent results by Pardalos and Vavasis (1991), who proved that problems of this form are NP-hard. Thus, assuming P ~ NP, polynomial dependence on Ilog e[ is not expected, and therefore polynomial dependence on 1/e seems like it might be the best possible. 

The same remarks apply to Theorem 10. If it were possible to obtain polynomial time dependence on Ilog e[ and polynomial in the rest of the problem size, then concave quadratic knapsack problems could be solved in polynomial time, apparently contradicting Sahni's result that these problems are NP-hard. 

Next, we investigate the exponential dependence on t in Theorem 2. We would prefer to have polynomial dependence on n (and therefore t also), as in Theorem 10. Suppose there were an approximation algorithm for the general indefinite problem whose running time were polynomial in t and 1/e. The existence of such an algorithm would imply that P= NP; the proof of this was given by Vavasis (1992a). This suggests that polynomial dependence on t is not possible for the general case. 

### **7. Open questions** 

Probably the most interesting question is whether the results on the knapsack problem extend to more general optimization problems. One promising area is nonconvex discrete-time optimal control, in which the problem can be decomposed into steps in the same way we decomposed the knapsack problem. 

Another open question is whether the running-time bound in Section 5 can be improved to a strongly polynomial bound. 

### **Acknowledgement** 

The author wishes to thank the anonymous referee who suggested the use of simultaneous diagonalization to strengthen the original version of Theorem 2.

<!-- page 33 -->

_S.A. Vavasis / Approximation algorithms_ 

_311_ 

#### **References** 

- R.E. Bellman, _Dynamic Programming_ (Princeton University Press, Princeton, N J, 1957). 

- P. Brucker, "An O(n) algorithm for quadratic knapsack problems," _Operations Research Letters_ 3 (1984) 163-166. 

- R.W. Cottle, S.G. Duvall and K. Zikan, "A Lagrangean relaxation algorithm for the constrained matrix problem," _Naval Research Logistics Quarterly_ 33 (1986) 55-76. 

- R.M. Freund, R. Roundy, and M.J. Todd, "Identifying the set of always active constraints in a system of linear inequalities by a single linear program," Working Paper 1674-85, Sloan School of Management, MIT (Cambridge, MA, 1985). 

- P.E. Gill, W. Murray and M.H. Wright, _Practical Optimization_ (Academic Press, London, 1981). 

- G.H. Golub and C.F. Van Loan, _Matrix Computations_ (Johns Hopkins University Press, Baltimore, MD, 1989, 2nd ed.). 

- R. Helgason, J. Kennington and H. Lall, "A polynomially bounded algorithm for a singly constrained quadratic program," _Mathematical Programming_ 18 (1980) 338-343. 

- J. Hershberger, "Finding the upper envelope of n line segments in O(n log n) time," _Information Processing Letters_ 33 (1989) 169-174. 

- S. Kapoor and P.M. Vaidya, "Fast algorithms for convex quadratic programming and multicommodity flows," in: _Proceedings of the 18th Annual ACM Symposium on Theory of Computing_ (ACM Press, New York, 1986) pp. 147-159. 

- M.K. Kozlov, S.P. Tarasov and L.G. Ha~ijan, "Polynomial solvability of convex quadratic programming," _Doklad Akademii Nauk SSSR_ 248 (1979) 1049-1051. [Translated in: _Soviet Mathematics Doklady_ 20 (1979) 1108-1111.] 

- L. Lov~sz, _An Algorithmic Theory of Numbers, Graphs and Convexity_ (SIAM, Philadelphia, PA, 1986). J.J. Mor6 and S.A. Vavasis, "On the solution of concave knapsack problems," _Mathematical Programming_ 49 (1991) 397-411. 

- K.G. Murty and S.N. Kabadi, "Some NP-complete problems in quadratic and nonlinear programming," _Mathematical Programming_ 39 (1987) 117-129. 

- A.S. Nemirovsky and D.B. Yudin, _Problem Complexity and Method E~ciency in Optimization_ (Wiley, Chichester, 1983). [Translated by E.R. Dawson from _Slozhnost" Zadach i Effektivnost" Metodov Optimizatsii_ (1979).] 

- C.H. Papadimitriou and K. Steiglitz, _Combinatorial Optimization:Algorithms and Complexity_ (PrenticeHall, Englewood Cliffs, NJ, 1982). 

- P.M. Pardalos and J.B. Rosen, _Constrained Global Optimization: Algorithms and Applications,_ Lecture Notes in Computer Science No. 268 (Springer, Berlin, 1987). 

- P.M. Pardalos and S.A. Vavasis, "Quadratic programming with one negative eigenvalue is NP-hard," _Journal of Global Optimization_ 1 (1990) 15-22. 

- S. Sahni, "Computationally related problems," _SIAM Journal on Computing_ 3 (1974) 262-279. 

- P.M. Vaidya, "Speeding-up linear programming using fast matrix multiplication (extended abstract)," _Proceedings of the 30th Symposium on Foundations of Computer Science_ (ACM Press, New York, 1989) pp. 332-337. 

- S.A. Vavasis, "Quadratic programming is in NP," _Information Processing Letters_ 36 (1990) 73-77. S.A. Vavasis, "Approximation algorithms for indefinite quadratic programming," Technical Report 91-1228, Department of Computer Science, Cornell University (Ithaca, NY, 1991). 

- S.A. Vavasis, "On approximation algorithms for concave quadratic programming," in: C.A. Floudas and P.M. Pardalos, eds., _Recent Advances in Global Optimization_ (Princeton University Press, Princeton, NJ, 1992a) pp. 3-18. 

- S.A. Vavasis, "Local minima for indefinite quadratic knapsack problems," _Mathematical Programming_ 54 (1992b) 127-153. 

- Y. Ye and E. Tse, "An extension of Karmarkar's projective algorithm for convex quadratic programming," _Mathematical Programming_ 44 (1989) 157-179.
