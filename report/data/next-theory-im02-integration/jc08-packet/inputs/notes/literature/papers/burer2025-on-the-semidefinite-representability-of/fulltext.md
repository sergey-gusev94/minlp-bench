<!-- page 1 -->

# On the Semidefinite Representability of Continuous Quadratic Submodular Minimization With Applications to Pricing and Moment Problems 

Samuel Burer<sup>∗</sup> Karthik Natarajan<sup>†</sup> Rick Willemsen<sup>‡</sup> March 2026; Revised September 2026 

#### **Abstract** 

We study continuous quadratic submodular minimization with bounds and provide a polynomially sized semidefinite relaxation, which is provably tight for dimension _n ≤_ 3. Via an explicit counterexample for _n_ = 4, we show that the relaxation is not tight in general, although it remains empirically tight on randomly generated instances. We apply the relaxation to multi-product pricing and two moment problems arising in distributionally robust optimization and the computation of covariance bounds. Accordingly, this research advances the ongoing study of continuous submodular minimization and opens new application areas therein. 

## **1 Introduction** 

Submodular functions have long played an important role in discrete optimization [Lovász, 1983]. In recent years, their relevance for continuous optimization has also grown, for example, in the fields of machine learning and artificial intelligence [Bach, 2019, Bilmes, 2022, Bian et al., 2017, Bunton and Tabuada, 2022, Zhang et al., 2019, Staib and Jegelka, 2017]. A continuous function _f_ defined on R<sup>_n_</sup> is said to be _submodular_ when 

_f_ ( _x_ ) + _f_ ( _y_ ) _≥ f_ ( _x ∨ y_ ) + _f_ ( _x ∧ y_ ) _,_ 

> ∗Department of Management Sciences, University of Iowa, Iowa City, IA 52242-1994, USA. Email: samuelburer@uiowa.edu 

> †Engineering Systems and Design, Singapore University of Technology and Design, 8 Somapah Road, Singapore 487372. Email: karthik_natarajan@sutd.edu.sg 

> ‡Engineering Systems and Design, Singapore University of Technology and Design, 8 Somapah Road, Singapore 487372. Email: rick_willemsen@sutd.edu.sg 

1

<!-- page 2 -->

for all pairs of vectors _x, y ∈_ R<sup>_n_</sup> , where the _∨_ and _∧_ operators calculate component-wise maximums and minimums, respectively. If _f_ is twice differentiable, submodularity is equivalent to all mixed second partial derivatives being nonpositive. When the pure second partials are also nonpositive, _f_ is said to be _DR-submodular_ , where _DR_ stands for _diminishing returns_ . 

Generally speaking, studies on continuous submodular optimization fall into two types: those addressing the maximization of submodular functions, and those addressing minimization. Relatively more attention has been paid recently to maximization, as noted by Yu and Küçükyavuz [2025], and we refer the reader to this paper for an excellent, recent summary of the literature on optimization with submodular functions. In our paper, we focus on _continuous submodular minimization (CSM)_ . 

As discussed by Bach [2019] and Axelrod et al. [2020], many of the results for submodular minimization in discrete settings—in particular, minimization over the lattice _{_ 0 _,_ 1 _}_<sup>_n_</sup> —have natural extensions to CSM over the box [0 _,_ 1]<sup>_n_</sup> . Indeed, the property of submodularity is generally considered to make minimization easier due to a strong connection with convexity. Even still, a number of fundamental questions remain. 

In this paper, we specifically study the minimization of a submodular quadratic function over [0 _,_ 1]<sup>_n_</sup> , a problem which we call _quadratic submodular minimization over the box (QSMB)_ : 



where _Q_ is a symmetric matrix and _c_ is a column vector. We will often refer to (1) by its pair ( _Q, c_ ). Here, submodularity is equivalent to the off-diagonal entries of _Q_ being nonpositive, and we say that such a _Q_ is a _submodular matrix_ and that the pair ( _Q, c_ ) is _submodular_ . Note that, if the constraints were _x ∈_ [ _l, u_ ], then we could convert to the form (1) by a simple affine transformation of [ _l, u_ ] to [0 _,_ 1]<sup>_n_</sup> with a corresponding update to the objective function. This transformation preserves certain properties of the Hessian matrix, e.g., the signs of its eigenvalues and its submodularity. Another transformation which preserves submodularity is the flip operation _x �→−x_ . 

When _Q_ is completely arbitrary, problem (1) is NP-hard [Horst et al., 2000], but it is polynomial-time solvable in certain cases—for example, when _Q_ is positive semidefinite and hence (1) is convex. Submodularity also impacts the computational complexity. In particular, when ( _Q, c_ ) is submodular and also the diagonal entries of _Q_ are nonpositive, which is DR-submodularity as defined above, then the objective function is concave along each dimension and hence (1) reduces to a special instance of submodular minimization over the lattice _{_ 0 _,_ 1 _}_<sup>_n_</sup> , which is well-known to be solvable in polynomial time; see Proposition 

2

<!-- page 3 -->

1.1 in Staib and Jegelka [2017]. Problem (1) with DR-submodularity is in fact solvable using a polynomial sized linear program; see Proposition 10 in Padberg [1989]. Another important case occurs when ( _Q, c_ ) is submodular and _c ≤_ 0. In this case, Kim and Kojima [2003] build on the results of Zhang [2000] to show that (1) can be solved in polynomial time via its basic SDP relaxation; see Section 2 below. In addition, Axelrod et al. [2020] build on results in Bach [2019] to present a probabilistic algorithm for solving CSM over the box that includes QSMB. Their algorithm is linear in _n_ and polynomial in the ratio _L/ε_ , where _L_ is the submodular function’s Lipschitz parameter and _ε_ is the additive error in the final optimal value. In particular, the polynomial dependence on _L/ε_ makes their algorithm pseudo-polynomial. 

Table 1 provides a classification of the complexity of the minimization of quadratic functions versus the type of domain. Note that _QUBO_ stands for _quadratic unconstrained binary optimization_ , which is standard in the literature. In particular, this paper makes progress on quadratic submodular minimization over the continuous domain using an SDP-based approach. 

||_f_ convex|_f_ submodular|
|---|---|---|
|_{_0_,_1_}_<sup>_n_</sup>|NP-hard (QUBO)<br>Garey and Johnson [1979]<sup>1</sup>|P (LP)<br>Padberg [1989]|
|[0_,_1]<sup>_n_</sup>|P (convex QP)<br>Kozlov et al. [1980]|P (LP, when DR-submodular)<br>Padberg [1989]|
|||P (SDP, when _c ≤_0)<br>Kim and Kojima [2003]<br>P (SDP, when _n ≤_3)<sup>2</sup><br>This paper|



Table 1: Complexity of minimizing _f_ ( _x_ ) = _x_<sup>_T_</sup> _Qx_ + _c_<sup>_T_</sup> _x_ 

### **1.1 Motivating examples** 

We consider a few examples to motivate the applicability and study of QSMB. 

**Example 1** (Multi-product pricing) **.** _Consider n products with the price decision vector p ∈_ R<sup>_n_</sup> _, marginal cost vector m ∈_ R<sup>_n_</sup> _, and linear demand model given by d_ ( _p_ ) = _a − Bp_ 

> 1Over _{_ 0 _,_ 1 _}n_ , _xT Qx_ + _cT x_ = _xT_ ( _Q − λ_ min _I_ ) _x_ + ( _c_ + _λ_ min _e_ ) _T x_ from the identity _x_ 2 _i_<sup>=</sup><sup>_xi_where</sup><sup>_λ_minis</sup> the minimum eigenvalue of _Q_ . Since _Q − λ_ min _I_ is positive semidefinite, the hardness of minimizing a convex quadratic function over _{_ 0 _,_ 1 _}_<sup>_n_</sup> follows directly from the hardness of QUBO. 

> 2As we will show, tightness of the semidefinite relaxation is specific to _n ≤_ 3. In particular, Example 4 exhibits a submodular instance with _n_ = 4 for which the relaxation has a strictly positive gap. The complexity of minimizing a submodular quadratic over [0 _,_ 1]<sup>_n_</sup> for _n ≥_ 4 remains open. 

3

<!-- page 4 -->

_where a ∈_ R<sup>_n_</sup> _and B ∈_ R<sup>_n×n_</sup> _. The price vector p is chosen in the box_ [ _l, u_ ] _where we assume d_ ( _p_ ) _≥_ 0 _for all p ∈_ [ _l, u_ ] _. Then the multi-product pricing problem is formulated as the quadratic maximization problem_ 



_In this model, depending on the sign of the off-diagonal entries in the matrix B, the products might be substitutes or complements. We particularly focus on the pricing of substitute products such as grocery brands, similar electronic products, competing package sizes, or differentiated service plans. Demand models of substitutes require the off-diagonal entries of B to be nonpositive, so that the demand of product i increases as the price of product j increases for j̸_ = _i. The pricing problem with linear demand model and substitutable products is then an instance of QSMB, where we symmetrize the quadratic term by replacing B with_ ( _B_ + _B_<sup>_T_</sup> ) _/_ 2 _and minimize the negative of the profit. In the literature, tractability is ensured by assuming additionally that_ ( _B_ + _B_<sup>_T_</sup> ) _/_ 2 _is positive semidefinite, so that the pricing problem becomes a convex quadratic program. See Theorem 8.23 and related demand models in Chapter 8 of Gallego and Topaloglu [2019] for multi-product pricing with substitutes. A second route to tractability is to discretize. Ito and Fujimaki [2016] restrict each price to a finite set of candidate values and encode that choice with binary variables; substitutability then makes the gross profit supermodular, and the pricing problem becomes a submodular binary quadratic minimization. We employ neither convexity nor discretization, in which case solving the pricing problem to optimality requires the solution of QSMB._ 

**Example 2** (Ambiguity sets in distributionally robust optimization) **.** _A commonly used moment ambiguity set in distributionally robust optimization is the following Chebyshev ambiguity set (see Bertsimas and Popescu [2005], Kuhn et al. [2024]):_ 



_where the support of the random vector ξ_<sup>˜</sup> _is contained in_ Ξ _, the mean of the random vector is fixed to µ, and the second moment matrix is fixed to_ Σ _. The set P_ (Ξ) _denotes the set of all probability distributions with support contained in_ Ξ _. While the Chebyshev ambiguity set is computationally tractable for specific supports—such as when_ Ξ _equals_ R<sup>_n_</sup> _or is an ellipsoid—checking whether this ambiguity set is nonempty for_ Ξ = [0 _,_ 1]<sup>_n_</sup> _is known to be NP-hard in general._<sup>3</sup> _A tractable relaxation of this ambiguity set proposed in Delage and Ye_ 

> 3By setting the diagonal entries of Σ equal to those of _µ_ , the random variables in the ambiguity set are forced to be Bernoulli when Ξ = [0 _,_ 1]<sup>_n_</sup> . Checking if the ambiguity set is nonempty is then equivalent to testing membership in the correlation polytope; see Pitowsky [1991]. 

4

<!-- page 5 -->

_[2010] is_ 



_where the exact second moment matrix condition is relaxed to an upper bound in the positive semidefinite order. In this paper, we will propose an alternative relaxation to the Chebyshev ambiguity set given by_ 



_where the mean vector and the diagonal entries of the second moment matrix are exactly specified and the off-diagonal entries of the second moment matrix are constrained by entrywise lower bounds. Using duality between the theory of moments and nonnegative polynomials, we will show that QSMB is key to providing a characterization of this relaxed ambiguity set. We discuss the flexibility of modeling uncertainty with this ambiguity set and its application to distributionally robust optimization in Section 3._ 

**Example 3** (Covariance bounds) **.** _The Cauchy–Schwarz inequality provides a sharp upper bound on the covariance of a pair of random variables using only the variances of the random variables:_ 



_This bound can be sharpened when each random variable is known to lie in the interval_ [0 _,_ 1] _and the means are fixed (see Hössjer and Sjölander [2022]):_ 



_Again, by building on duality theory for moment problems and the connection of the dual formulation to QSMB, we will develop new covariance bounds for an arbitrary number of random variables, thus extending the above inequality._ 

### **1.2 Contributions and structure of the paper** 

The main contributions and the structure of the paper are as follows: 

- (a) In light of the existing literature, our first goal is to study a polynomial-time semidefinite programming relaxation of (1), which is inspired by Kim and Kojima [2003]. This relaxation is _tight_ (i.e., admits no relaxation gap) for _n ≤_ 3, a result which we prove in Section 2 making use of technical results established in Section 6. We further show that this result is sharp by exhibiting an explicit submodular instance with _n_ = 4 that 

5

<!-- page 6 -->

has a strictly positive relaxation gap. Nonetheless, the relaxation is empirically tight on a randomly generated panel of instances of varying sizes reported in Section 5. 

- (b) We then apply the semidefinite programming reformulation of QSMB to approximate— and in low dimensions, solve exactly—two optimization models involving moments of probability measures. 

   - In the first model discussed in Section 3, we consider a class of distributionally robust optimization (DRO) problems over the new ambiguity set. Our SDP for QSMB enables us to approximate this class of DRO problems efficiently for general _n_ providing an upper bound on the worst-case expected cost with an exact reformulation for _n_ = 3. 

   - In the second model discussed in Section 4, we compute an upper bound on the nonnegative weighted sum of covariances of random variables given only the means and the variances of the random variables, again supported in [0 _,_ 1]<sup>_n_</sup> . This extends the Cauchy–Schwarz inequality to bounded random variables in higher dimensions. We note that the SDP relaxation provides the sharpest upper bound possible in low dimensions ( _n ≤_ 3). In addition, we provide a new proof for the _n_ = 2 case and sharp closed form solutions in special cases for arbitrary number of random variables. 

- (c) In the numerical results in Section 5, we present our empirical evidence for practical tightness of the relaxation in higher dimensions. We also provide examples in dimension _n_ = 3 for multi-product pricing and a distributionally robust optimization problem arising in stratified sampling allocation to illustrate the applicability of QSMB and the value of the SDP formulation. We then compute moment bounds on the energy function defined by Laplacian matrices of graphs. Our results illustrate that the bounds from our approach can be stronger than bounds from existing SDP formulations such as that developed in Delage and Ye [2010] for some of these problems. 

We conclude in Section 7. Overall, this paper extends polynomial-time results for convex minimization to quadratic submodular minimization over the box (QSMB) via a provably exact SDP relaxation for _n ≤_ 3, shows by an explicit counterexample that exactness fails for _n ≥_ 4, and examines various applications of these results. As such, this paper lays the groundwork for further study of continuous submodular minimization and indeed can have important ramifications in areas such as robust and distributionally robust optimization. 

6

<!-- page 7 -->

### **1.3 Notations** 

We use R<sup>_n_</sup> to denote the space of real _n_ -dimensional vectors, S<sup>_n_</sup> to denote the space of symmetric real _n × n_ matrices, and R<sup>_m×n_</sup> to denote the space of real _m × n_ matrices. The vector _x_ is a column vector by default and _x_<sup>_T_</sup> is the transposed row vector. We use _e_ to denote the vector of ones, whose dimension is determined by the context in which it appears. We write _A ⪰_ 0 ( _A ≻_ 0) to denote that matrix _A_ is positive semidefinite (positive definite) and _A ⪰ B_ to denote _A − B ⪰_ 0. The vector formed with the diagonal entries of the matrix _A_ is given by diag( _A_ ), and the diagonal matrix formed with the entries of the vector _a_ is given by Diag( _a_ ). Given _A, B ∈_ R<sup>_m×n_</sup> , we let _A • B_ = trace( _A_<sup>_T_</sup> _B_ ). For vectors _x, y ∈_ R<sup>_n_</sup> , we use _x ◦ y_ to denote their componentwise (Hadamard) product. We use<sup>_√_</sup> _<u>x</u>_ to denote a vector with the square root of the entries of the vector _x_ . A random vector is denoted by _ξ_ ˜, and we use EP[ _·_ ] to denote the expectation with respect to the distribution P, Var[˜ _ξi_ ] to denote the variance of _ξ_<sup>˜</sup> _i_ , and Cov[ _ξ_<sup>˜</sup> _i, ξ_<sup>˜</sup> _j_ ] to denote the covariance of _ξ_<sup>˜</sup> _i_ and _ξ_<sup>˜</sup> _j_ . 

## **2 A Tight Semidefinite Relaxation for** _n ≤_ 3 

In this section, we establish our main theoretical result, namely that there exists a tight semidefinite relaxation of (1) for dimension _n ≤_ 3. We first review the relevant literature that motivates our approach. 

### **2.1 Existing results** 

Kim and Kojima [2003] proved the following result for QSMB for general _n_ with additional restrictions on _c_ : 

**Proposition 1** (Theorem 3.1 in Kim and Kojima [2003]) **.** _Let n be arbitrary, and suppose_ ( _Q, c_ ) _is submodular with c ≤_ 0 _. Then the optimal value of (1) equals the optimal value of the SDP relaxation_ 



In fact, the authors show that, if ( _x_<sup>_∗_</sup> _, X_<sup>_∗_</sup> ) is an optimal solution of the SDP, then the vector �diag( _X_<sup>_∗_</sup> ) is an optimal solution of (1). Furthermore, the positive semidefiniteness condition on the ( _n_ + 1) _×_ ( _n_ + 1) matrix can be relaxed to positive semidefiniteness of the _n_ ( _n_ +1) _/_ 2 principal submatrices of size 2 _×_ 2 without changing the conclusion of the theorem; 

7

<!-- page 8 -->

see Theorem 3.5 in Kim and Kojima [2003]. It is also straightforward to construct examples with _n_ = 2 and some _cj >_ 0 such that this SDP relaxation admits a gap. 

When _c_ is arbitrary, we can attempt to close the gap using a tighter SDP relaxation. A typical approach, which we adapt in this paper, is to include valid inequalities derived from the feasibility condition _x ∈_ [0 _,_ 1]<sup>_n_</sup> . Indeed, a common class of valid inequalities are the so-called _McCormick inequalities_ or _RLT (reformulation linearization technique) constraints_ , which are derived for each pair 1 _≤ i ≤ j ≤ n_ as follows [McCormick, 1976]: 



In matrix form, these valid constraints are expressed as 



Note that two of these matrix inequalities provide lower bounds on the components of _X_ , whereas the third provides upper bounds. In addition, the right-hand side of _X ≤ xe_<sup>_T_</sup> is nonsymmetric, and so this single inequality captures both _Xij ≤ xi_ and _Xij ≤ xj_ for all _i ≤ j_ . Also note that the diagonal inequalities of _X ≤ xe_<sup>_T_</sup> ensure diag( _X_ ) _≤ x_ , a strengthening of the constraint diag( _X_ ) _≤ e_ in Proposition 1. 

The SDP relaxation, which incorporates the RLT constraints, is known to be tight for _n_ = 2 for all data inputs ( _Q, c_ ): 

**Proposition 2** (Theorem 2 in Anstreicher and Burer [2010]) **.** _For n_ = 2 _and arbitrary_ ( _Q, c_ ) _, the SDP relaxation_ 



_is a tight relaxation of (1)._ 

However, the authors also show that this relaxation admits a gap for _n ≥_ 3 and general ( _Q, c_ ). 

8

<!-- page 9 -->

### **2.2 Additional background** 

Focusing our attention on the submodular case, we consider the following relaxation, which adds only the RLT upper bounds to the relaxation in Proposition 1: 



The intuition for only including the upper bounds comes from the submodularity of _Q_ , which implies that the objective function is nonincreasing in the off-diagonal entries of _X_ and hence the RLT lower bounds are less likely to be active at optimality. 

Our main result in Theorem 1 states that this relaxation is tight when _n ≤_ 3, for every submodular ( _Q, c_ ) and irrespective of the signs of the entries in _c_ . Example 4 below shows that this cannot be extended; tightness fails already at _n_ = 4. 

Two features of the relaxation (2) are worth emphasizing. First, compared to the full SDP-RLT relaxation of Proposition 2, it retains roughly half the number of linear inequalities. Second—and as a consequence—tightness of (2) as expressed in Theorem 1 is a stronger statement than tightness of the full SDP-RLT relaxation. Because the latter is at least as tight, its exactness follows from the exactness of (2). 

We continue by introducing some notation and important concepts. Define 



to be the symmetric matrix appearing in the SDP relaxation (2). In particular, _Y_ ( _x, X_ ) _⪰_ 0 is the positive semidefinite condition. Also define 



In words, _a_ ( _x, X_ ) is the number of active inequalities in the linear inequality condition _X ≤ xe_<sup>_T_</sup> of (2). In particular, _a_ ( _x, X_ ) _≤ n_<sup>2</sup> since there are _n_<sup>2</sup> inequalities in _X ≤ xe_<sup>_T_</sup> . 

The following lemma relates _r_ ( _x, X_ ) and _a_ ( _x, X_ ) at extreme points of (2). In particular, the number of active inequalities grows quadratically with the rank. 

**Lemma 1.** _Let_ ( _x, X_ ) _be an extreme point of the feasible set of (2). Define r_ := _r_ ( _x, X_ ) _and a_ := _a_ ( _x, X_ ) _. It holds that_ 



9

<!-- page 10 -->

_Thus, irrespective of n, the following low-rank combinations of r and a are possible: r_ = 1 _with a ≥_ 0 _; r_ = 2 _with a ≥_ 2 _; r_ = 3 _with a ≥_ 5 _; and r_ = 4 _with a ≥_ 9 _._ 

_Proof._ We recall a celebrated result due to Pataki [1998]: 

Consider an SDP feasible set in block standard form: _F_ := _{X_<sup>_j_</sup> _⪰_ 0 _, j_ = 1 _, . . . , p_ :<sup>�</sup><sup>_p_</sup> _j_ =1<sup>_A_</sup> _i_<sup>_j• Xj_=</sup><sup>_bi,i_=1</sup><sup>_, . . . , m}_.Let(</sup><sup>_X_1</sup><sup>_, . . . , Xp_)beanextreme</sup> point of _F_ , and define _rj_ := rank( _X_<sup>_j_</sup> ). Then<sup>�</sup><sup>_p_</sup> _j_ =1<sup>_rj_(</sup><sup>_rj_+ 1)</sup><sup>_≤_2</sup><sup>_m_.</sup> 

The feasible set of (2) can be expressed in block standard form with _p_ = _n_<sup>2</sup> + 1 blocks: one PSD block and _n_<sup>2</sup> slack-variables. Moreover, the number of equality constraints is _m_ = _n_<sup>2</sup> +1 with _n_<sup>2</sup> defining the slack variables and one defining the top-left entry of _Y_ ( _x, X_ ) to be 1. The formula now follows by applying Pataki’s result and noting that, for a slack-variable, _rj_ ( _rj_ + 1) = 0 if and only if the corresponding slack variable equals 0 and _rj_ ( _rj_ + 1) = 2 if and only if the slack variable is positive. In particular, if _s_ is the number of positive slacks such that _s_ + _a_ = _n_<sup>2</sup> , then we have 



The final statement of the lemma follows by considering different cases for the rank of _Y_ ( _x, X_ ). 

Next, we describe _completely positive programming_ , which provides a tool for proving tightness of SDP relaxations. Define the cone 



which is the homogenization of the unit box [0 _,_ 1]<sup>_n_</sup> , where _x_ 0 _∈_ R+ and _x ∈_ R<sup>_n_</sup> , and the _completely positive cone with respect to J_ : 



It is known that the optimal value of (1) equals that of the completely positive program min _{Q • X_ + _c_<sup>_T_</sup> _x_ : _Y_ ( _x, X_ ) _∈CP_ ( _J_ ) _}_ ; see Burer [2009, 2012]. 

The SDP relaxation (2) can be viewed as relaxing complete positivity to _Y_ ( _x, X_ ) _∈L_ , where 



10

<!-- page 11 -->

is the homogenization of the feasible set of (2). The following tightness criterion is used throughout the paper. 

**Lemma 2.** _CP_ ( _J_ ) _⊆L. Furthermore, if there exists an optimal solution_ ( _x, X_ ) _of (2) such that Y_ ( _x, X_ ) _∈CP_ ( _J_ ) _, then the SDP relaxation is tight._ 

Next, we classify the _n_<sup>2</sup> inequalities _Xij ≤ xi_ into three types based on their position in the non-symmetric matrix _X − xe_<sup>_T_</sup> : _s-lower inequalities_ ( _i > j_ ), _s-upper inequalities_ ( _i < j_ ), and _diagonal inequalities_ ( _i_ = _j_ ). The terms _s-lower_ and _s-upper_ are shorthand for “strictly lower” and “strictly upper.” 

Finally, given a feasible solution ( _x, X_ ) of (2), we consider permuting the rows and columns of _Y_ ( _x, X_ ) so that _x_ 1 _≤· · · ≤ xn_ , which we call _sorting by x_ . Sorting by _x_ preserves feasibility in _L_ , the rank _r_ ( _x, X_ ), the number of active inequalities _a_ ( _x, X_ ), and complete positivity with respect to _J_ . When ( _x, X_ ) is sorted by _x_ and _i < j_ , feasibility with respect to _L_ gives _Xij ≤ xi ≤ xj_ . Hence an active s-upper inequality ( _Xij_ = _xi_ ) need not force the s-lower inequality to be active, but an active s-lower inequality ( _Xij_ = _xj_ ) forces _xi_ = _xj_ and hence the s-upper inequality to be active as well. A precise consequence of these observations is recorded in Lemma 7 in Section 6. 

### **2.3 Our result** 

Theorem 1 is stated and proved below by combining several propositions, which are proved in Section 6. 

The first proposition addresses optimal solutions of rank 2: either the SDP relaxation is tight, or a proper face of the optimal face exists whose extreme points all have rank 3 or higher. 

**Proposition 3.** _If there exists an optimal solution_ ( _x, X_ ) _of (2) with r_ ( _x, X_ ) = 2 _, then: (i) the SDP relaxation is tight; or (ii) there exists a proper face of the optimal face in which all extreme points have rank 3 or higher._ 

Our next proposition establishes tightness related to active diagonal and s-upper inequalities. **Proposition 4.** _Let_ ( _x, X_ ) _be an optimal solution of (2). After sorting by x, suppose one of the following holds:_ 

- diag( _X_ ) = _x;_ 

- _all s-upper inequalities are active, and all diagonal inequalities are active except for a single Xjj < xj._ 

11

<!-- page 12 -->

_Then the SDP relaxation is tight._ 

The final proposition uses an inductive argument to handle active s-lower inequalities at optimality. 

**Proposition 5.** _Suppose the SDP relaxation (2) is tight when applied to all submodular instances of (1) in n −_ 1 _variables. For dimension n, let_ ( _x, X_ ) _be an optimal solution of (2) for a submodular instance_ ( _Q, c_ ) _. After sorting by x, suppose there exists at least one active s-lower inequality. Then the SDP relaxation is tight._ 

Using the three propositions above, we can now state and prove the main theorem. 

**Theorem 1.** _For n ≤_ 3 _, the SDP relaxation (2) is tight for all submodular data_ ( _Q, c_ ) _._ 

_Proof._ Let ( _x, X_ ) be an optimal extreme point of (2), and define _Y_ := _Y_ ( _x, X_ ), _r_ := _r_ ( _x, X_ ), and _a_ := _a_ ( _x, X_ ). We prove _n_ = 1, _n_ = 2, and _n_ = 3 in turn. 

When _n_ = 1, the feasibility condition _X ≤ xe_<sup>_T_</sup> amounts to a single inequality. Hence, _a ≤_ 1, and Lemma 1 implies _r_ = 1. It follows that _Y ∈CP_ ( _J_ ). Then the relaxation is tight by Lemma 2. 

When _n_ = 2, there are _n_<sup>2</sup> = 4 inequalities in _X ≤ xe_<sup>_T_</sup> . By Lemma 1, _r_ ( _r_ + 1) _≤_ 2( _a_ + 1) _≤_ 10, so _r ≤_ 2. If _r_ = 1, the relaxation is tight as above. If _r_ = 2, Proposition 3 implies either (i) the SDP relaxation is tight or (ii) there exists a proper face of the optimal face whose extreme points all have rank at least 3. Since any extreme point of a face is an extreme point of the feasible set, the bound _r ≤_ 2 applies throughout, ruling out case (ii). Hence the SDP relaxation is tight. 

When _n_ = 3, if _r_ = 1, then we are done. If _r_ = 4, then _a ≥_ 9 by Lemma 1, so every inequality is active. In particular, diag( _X_ ) = _x_ , and Proposition 4 implies the SDP relaxation is tight. If _r_ = 2, then by Proposition 3 either the SDP relaxation is tight, or there exists a proper face of the optimal face whose extreme points all have rank 3 or higher; any such extreme point is handled by the _r_ = 3 case next. 

This leaves _r_ = 3, for which _a ≥_ 5 by Lemma 1. Assume without loss of generality that ( _x, X_ ) is sorted by _x_ . Let _l_ , _d_ , and _u_ be the number of active s-lower, diagonal, and s-upper inequalities, respectively. Then _l_ + _d_ + _u_ = _a ≥_ 5 with _l, d, u ≤_ 3. If _l ≥_ 1, Proposition 5 applies directly. If _l_ = 0, then _d_ + _u ≥_ 5 with _d, u ≤_ 3, so _d ≥_ 2. Either _d_ = 3 and diag( _X_ ) = _x_ , or _d_ = 2 and _u_ = 3, meaning all s-upper inequalities and all but one diagonal inequality are active. In both subcases, Proposition 4 applies. 

Figure 1 illustrates the geometry of Theorem 1 for _n_ = 3. Fixing the values of _x_ and diag( _X_ ) and treating the off-diagonals ( _X_ 12 _, X_ 13 _, X_ 23) as free, we project three feasible sets 

12

<!-- page 13 -->

onto the two-dimensional region defined by the auxiliary variables ( _X_ 12 + _X_ 13 _, X_ 13 + _X_ 23): (i) the exact hull _CP_ ( _J_ ), (ii) the full SDP-RLT relaxation, and (iii) our relaxation (2). A submodular objective maximizes a nonnegative combination of the off-diagonals, so its optimum lies on the “northeast” boundary, precisely where all three bodies coincide, making the relaxation tight even after the lower bounds on _Xij_ are discarded. A non-submodular objective would instead point toward a boundary where the bodies separate and hence a gap appears. 



Figure 1: Projection to ( _X_ 12 + _X_ 13 _, X_ 13 + _X_ 23) of three nested relaxations at fixed values of _x_ = diag( _X_ ) = (5 _/_ 8) _e_ : the exact hull _CP_ ( _J_ ), the full SDP-RLT relaxation, and our relaxation (2). The three bodies coincide on the “northeast” boundary optimized by submodular objectives and do not coincide elsewhere, where a non-submodular objective would incur a gap. 

**Remark 1** (Extending beyond _n_ = 3) **.** _To extend Theorem 1 to n_ = 4 _, in principle the same proof strategy could be applied. For n_ = 4 _, there are n_<sup>2</sup> = 16 _inequalities in X ≤ xe_<sup>_T_</sup> _, decomposed into_ 6 _s-lower,_ 4 _diagonal, and_ 6 _s-upper. Lemma 1 constrains the rank to r ≤_ 5 _._ 

13

<!-- page 14 -->

_Among the possible ranks, the cases r_ = 1 _, r_ = 2 _, r_ = 4 _, and r_ = 5 _are resolved by the existing propositions together with counting arguments. Specifically, Proposition 3 handles r_ = 2 _by reducing to higher rank; for r_ = 4 _and r_ = 5 _, the minimum number of active inequalities (a ≥_ 9 _and a ≥_ 14 _, respectively) is large enough that either an s-lower inequality must be active—invoking Proposition 5—or the diagonal and s-upper conditions of Proposition 4 are met._ 

_The bottleneck is r_ = 3 _, which requires only a ≥_ 5 _. When no s-lower inequality is active (l_ = 0 _), one needs d_ + _u ≥_ 5 _with d ≤_ 4 _and u ≤_ 6 _. For n_ = 3 _, the constraints d, u ≤_ 3 _left only two subcases—both covered by Proposition 4. For n_ = 4 _, many additional configurations arise (e.g., d_ = 2 _, u_ = 3 _) in which neither all diagonal nor all s-upper inequalities are active, and these are not covered by the current propositions. Resolving these rank-3 configurations with partial activity is the main obstacle to extending Theorem 1 to n_ = 4 _and beyond. Example 4 below shows that this obstacle does in fact occur. We find that the relaxation (2) is_ not _tight for n_ = 4 _, and the counterexample occupies precisely the rank-3 configuration just described._ 

**Example 4** (The relaxation is not tight for _n ≥_ 4) **.** _Let n_ = 4 _and consider the data_ 



_Every off-diagonal entry of Q is nonpositive, so_ ( _Q, c_ ) _is submodular, and Q is indefinite. The box-constrained problem (1) has optimal value_ 0 _, attained uniquely at x_ = 0 _, while the relaxation (2) has optimal value approximately −_ 0 _._ 1221 _. So (2) has a strictly positive gap, and Theorem 1 does not extend to n_ = 4 _. Padding_ ( _Q, c_ ) _with additional variables having zero objective coefficients preserves both optimal values, so the relaxation fails to be tight for every n ≥_ 4 _._ 

_The optimal solution of (2) for this instance has rank_ 3 _, with exactly two diagonal and five s-upper inequalities active and no s-lower inequality active. This is precisely the configuration that Remark 1 identifies as the obstacle to extending the proof beyond n_ = 3 _. Section 6.4 verifies these claims in exact rational arithmetic and examines whether standard cutting planes close the gap._ 

14

<!-- page 15 -->

## **3 Distributionally Robust Optimization** 

Consider the distributionally robust optimization problem 



where the decision vector _x_ is chosen from a set _X ⊆_ R<sup>_m_</sup> and the random vector _ξ_<sup>˜</sup> is _n_ - dimensional. The probability distribution of _ξ_<sup>˜</sup> , denoted by P, is ambiguous and lies in a set of probability distributions denoted by _P_ , commonly referred to as the _ambiguity set_ . The matrix _Ak_ ( _x_ ) _∈_ S<sup>_n_</sup> , the vector _bk_ ( _x_ ) _∈_ R<sup>_n_</sup> and the scalar _ck_ ( _x_ ) _∈_ R are assumed to depend affinely on _x_ for each _k_ = 1 _, . . . , K_ . We hence assume that the cost function _f_ ( _x, ξ_ ) is piecewise affine and thus convex in _x_ for a fixed _ξ_ and is piecewise quadratic but not necessarily convex in _ξ_ for a fixed _x_ . 

Solving (4) corresponds to finding the optimal decision _x_ that minimizes the worstcase expected cost computed over all distributions in the ambiguity set. In this section, our goal is to propose a new moment-based ambiguity set, which incorporates submodular minimization and guarantees a computationally tractable—and empirically tight—bound via the SDP relaxation (2). 

### **3.1 A new moment ambiguity set** 

Given fixed _µ ∈_ R<sup>_n_</sup> and Σ _∈_ S<sup>_n_</sup> , define 



As discussed in the Introduction, this ambiguity set can be viewed as a relaxation of the NP-hard Chebyshev ambiguity set, which fixes the means and the diagonal entries of the second moment matrix while relaxing the off-diagonal entries with entrywise lower bounds. Note that the matrix Σ is also not necessarily required to be positive semidefinite, which contrasts with the Delage-Ye relaxation also mentioned in the Introduction. This can be a modeling advantage. For example, when the pairwise moments are estimated using different subsets of observations or with missing entries scattered across observations, the estimated entries of Σ might not jointly form a positive semidefinite matrix; see Higham [2002]. 

We would like to identify tractable necessary and sufficient conditions on _µ_ and Σ that guarantee nonemptiness of _P_ . Let _M_ ([0 _,_ 1]<sup>_n_</sup> ) denote the set of all nonnegative finite Borel measures on [0 _,_ 1]<sup>_n_</sup> . As is standard, _P_ is nonempty if and only if (1 _, µ,_ Σ) _∈_ R _×_ R<sup>_n_</sup> _×_ S<sup>_n_</sup> is 

15

<!-- page 16 -->

a member of the following cone: 



We will now argue that _M_ 0 is semidefinite approximable. To this end, we start by defining some relevant convex cones. 

Define the _truncated moment cone of degree 2_ : 



We also define the _cone of nonnegative polynomials of degree 2_ on [0 _,_ 1]<sup>_n_</sup> as 



The cones _M_ 1 and _K_ 1 are full dimensional, closed, convex, pointed and dual to each other; see Karlin and Studden [1966], Laurent [2009], Schmudgen [2017]. Also define: 



and 



It is easy to check that the cones _M_ 2 and _K_ 2 are closed, convex and dual to each other. 

It is now self-evident that _M_ 0 = _M_ 1 + _M_ 2. Hence, _M_ 0 is clearly a full-dimensional, convex, pointed cone. Closedness of _M_ 0 follows from Corollary 1.12 in Dickinson [2013]. The dual cone of _M_ 0 is given by 



It follows that _M_ 0 = _K_ 0<sup>_∗_since</sup><sup>_M_0isaclosedconvexcone.Thisestablishesthefollowing</sup> proposition. 

16

<!-- page 17 -->

**Proposition 6.** _The cones M_ 0 _and K_ 0 _are dual to each other._ 

While the component cones _M_ 1 and _K_ 1 do not have tractable characterizations, we are nevertheless able to provide tractable semidefinite approximations of _M_ 0 and _K_ 0 using submodularity and the empirically tight SDP relaxation (2) of Section 2. 

**Proposition 7.** _Define_ 



_and_ 



_Then K_ SDP _⊆K_ 0 _and M_ 0 _⊆M_ SDP _with equality in both when n ≤_ 3 _._ 

_Proof._ Introducing an auxiliary variable _z_ 0, we first observe that 



Letting ( _y_ 0 _, y, Y, z_ 0) be an element of the right-hand side, to show ( _y_ 0 _, y, Y_ ) _∈K_ 0, we must demonstrate that _y_ 0 + _y_<sup>_T_</sup> _ξ_ + _ξ_<sup>_T_</sup> _Y ξ ≥_ 0 for all _ξ ∈_ [0 _,_ 1]<sup>_n_</sup> , which is equivalent to showing 



which in particular implies _y_ 0 _≥_ 0. We have 



where strong duality holds, for example, by Lemma 18 in Qiu and Yıldırım [2024]. Furthermore, _ν_ = _ν_ SDP holds when _n ≤_ 3 by Theorem 1. In particular, _ν ≥ ν_ SDP _≥_ 0 holds when 

17

<!-- page 18 -->

at least one dual solution has nonnegative objective value, which is true by assumption. The expression for _M_ SDP follows by standard dual constructions, giving _M_ 0 _⊆M_ SDP with equality for _n ≤_ 3. 

Note that the auxiliary square matrix _Z ∈_ R<sup>_n×n_</sup> used in _K_ SDP is not symmetric, while _W_ in _M_ SDP is symmetric. 

We summarize the foregoing discussion by concluding that the ambiguity set _P_ in (5) is nonempty only if there exists a matrix _W_ in S<sup>_n_</sup> such that 



For _n ≤_ 3, the converse also holds, so that (8) is a necessary and sufficient condition for nonemptiness of _P_ . 

### **3.2 Semidefinite approximation** 

The following proposition shows that the optimal value of the distributionally robust problem (4) can be bounded above in polynomial time by a semidefinite program when the ambiguity set _P_ is given by (5). Moreover, the bound is exact when _n ≤_ 3. 

**Proposition 8.** _Suppose:_ 

- _(a) X is semidefinite representable;_ 

_(b) −Ak_ ( _x_ ) _is submodular for each x ∈X and each k_ = 1 _, . . . , K._ 

_Then_ (4) _is bounded above in polynomial time by the SDP_ 



_where the decision variables are x ∈_ R<sup>_m_</sup> _,_ ( _y_ 0 _, y, Y_ ) _∈_ R _×_ R<sup>_n_</sup> _×_ S<sup>_n_</sup> _, and Zk ∈_ R<sup>_n×n_</sup> _for k_ = 1 _, . . . , K with equality holding for n_ = 3 _._ 

_Proof._ For fixed _x ∈X_ , denote the value of the inner supremum in (4) by 



18

<!-- page 19 -->

The dual is given by 



where _v_<sup>_∗_</sup> ( _x_ ) _≤ vd_<sup>_∗_(</sup><sup>_x_)holdsfromweakduality.Disaggregatingthedualconstraintsacross</sup> _k_ = 1 _, . . . , K_ gives 



Here _Y − Ak_ ( _x_ ) is submodular for each _k_ and _x_ . Replacing _K_ 0 with the inner approximation _K_ SDP _⊆K_ 0 from Proposition 7 gives 



where _v_<sup>_∗_</sup> ( _x_ ) _≤ vd_<sup>_∗_(</sup><sup>_x_)</sup><sup>_≤_</sup> _~~v~~_<sup>_~~∗~~_</sup> _d_<sup>(</sup><sup>_x_).Optimizingover</sup><sup>_x∈X_,weobtaintheSDPupperboundas</sup> claimed. Equality holds for _n ≤_ 3 due to Theorem 1 and Proposition 7. 

### **3.3 Comparison with an existing moment ambiguity set** 

A popular and tractable moment ambiguity set analyzed by Delage and Ye [2010] is 



Here, the support of the random vector _ξ_<sup>˜</sup> is contained in Ξ which is assumed to be convex and compact, the mean is fixed to _µ_ , and the second moment matrix is bounded from above by Σ in the positive semidefinite order. It is well-known that _Q_ is nonempty if and only if 



It is interesting to compare these conditions with the analogous ones (8) for our ambiguity set _P_ . These two sets express different phenomena, e.g., the matrix Σ in (10) needs to be positive semidefinite for _Q_ to be nonempty but not for _P_ to be nonempty. Furthermore, 

19

<!-- page 20 -->

when Ξ = [0 _,_ 1]<sup>_n_</sup> and the matrix _Ak_ ( _x_ ) is negative semidefinite for each _k_ , the distributionally robust optimization (4)—where _P_ is replaced by _Q_ —can be reformulated as an SDP using duality (see Delage and Ye [2010]): 



where the decision variables are _x ∈_ R<sup>_m_</sup> , ( _y_ 0 _, y, Y_ ) _∈_ R _×_ R<sup>_n_</sup> _×_ S<sup>_n_</sup> , and ( _zk, wk_ ) _∈_ R<sup>_n_</sup> _×_ R<sup>_n_</sup> for _k_ = 1 _, . . . , K_ . We provide a numerical comparison of the formulations (9) and (11) in Section 5 with two examples that arise in: (i) distributionally robust stratified sampling allocation; and (ii) moment bounds on the quadratic energy of Laplacian matrices where the matrices _−Ak_ ( _x_ ) are both positive semidefinite and submodular, which allows direct comparison of the SDP relaxations. 

## **4 Covariance Bounds** 

This section studies sharp upper bounds on covariance terms when only first and second moments are known and the support is [0 _,_ 1]<sup>_n_</sup> . We first formulate a moment problem and characterize feasibility, then derive an SDP upper bound that is exact for _n ≤_ 3 under submodularity. We then provide closed-form bounds and explicit extremal constructions for _n_ = 2 and then for general _n_ under an additional overlap condition on marginal moments. 

### **4.1 A moment problem and SDP relaxation** 

Given only the mean and variance of two random variables _ξ_<sup>˜</sup> 1 and _ξ_<sup>˜</sup> 2, with no restrictions on their support, a well-known upper bound on the pairwise moment is given by: 



This bound is known to be best possible. We consider a multivariate version of this problem and develop sharp covariance bounds for bounded random variables where the means and variances are known. 

20

<!-- page 21 -->

For _i_ = 1 _, . . . , n_ , suppose random variable _ξ_<sup>˜</sup> _i_ has support contained in [0 _,_ 1] with known mean _µi_ and standard deviation _σi_ , or equivalently the variance is _σi_<sup>2.Let(</sup><sup>_µ, σ_)represent</sup> the vector of means and standard deviations of the random vector _ξ_<sup>˜</sup> . Given a matrix _A ∈_ S<sup>_n_</sup> , consider the moment problem 



i.e., _v_<sup>_∗_</sup> is the best possible upper bound on the expectation of _ξ_<sup>˜</sup><sup>_T_</sup> _Aξ_<sup>˜</sup> given only the means and variances in _ξ_<sup>˜</sup> with support contained in the unit hypercube. 

The next lemma provides necessary and sufficient conditions for the feasibility of (13). 

**Lemma 3.** _The moment problem_ (13) _is feasible if and only if_ 0 _≤ σi ≤_ � _µi_ (1 _− µi_ ) _for all i_ = 1 _, . . . , n._ 

_Proof._ Necessity of _σi ≥_ 0 arises from EP[( _ξ_<sup>˜</sup> _i −_ EP[ _ξ_<sup>˜</sup> _i_ ])<sup>2</sup> ] _≥_ 0. Necessity of _σi ≤_ ~~�~~ _µi_ (1 _− µi_ ) arises from EP[ _ξ_<sup>˜</sup> _i_ (1 _− ξ_<sup>˜</sup> _i_ )] _≥_ 0 since _ξi ∈_ [0 _,_ 1]. Sufficiency follows from considering the two point random variable _ξ_<sup>˜</sup> _i_ : 



where _pi ∈_ [ _σi_<sup>2</sup><sup>_/_((1</sup><sup>_−µi_)2+</sup><sup>_σ_</sup> _i_<sup>2)</sup><sup>_, µ_2</sup> _i_<sup>_/_(</sup><sup>_µ_2</sup> _i_<sup>+</sup><sup>_σ_</sup> _i_<sup>2)]toensurethatthesupportoftherandom</sup> variable is in [0 _,_ 1] with EP[ _ξ_<sup>˜</sup> _i_ ] = _µi_ and EP[ _ξ_<sup>˜</sup> _i_<sup>2]=</sup><sup>_µ_2</sup> _i_<sup>+</sup><sup>_σ_</sup> _i_<sup>2.Therandomvector</sup><sup>_ξ_˜canbe</sup> constructed from the marginal distributions using independence. We next show that under the assumption that _−A_ is submodular, the covariance-bounding moment problem admits a tractable SDP upper bound, and this bound is exact in dimensions _n ≤_ 3. 

**Proposition 9.** _Suppose:_ 



_(b) the matrix −A is submodular._ 

21

<!-- page 22 -->

_Then the semidefinite program_ 



_where the decision variable is_ Σ _∈_ S<sup>_n_</sup> _, provides an upper bound v_<sup>_∗_</sup> _≤ v_ SDP<sup>_∗onthemoment_</sup> _problem_ (13) _, with equality for n ≤_ 3 _._ 

In (14), the diagonal constraint fixes the second moments, the componentwise inequality enforces Σ _ij ≤ µj_ , and the block positive-semidefinite constraint is the usual moment-matrix consistency condition. 

_Proof._ We proceed in four steps: dual reformulation of (13), replacement of the QSMB constraint by its SDP relaxation, dualization of the inner SDP, and recovery of the primal semidefinite program (14). 

**Step 1 (dual reformulation).** Assumption (a) and Lemma 3 imply (13) is feasible. Its dual is 



where the decision variables are _y_ 0 _∈_ R _, y ∈_ R<sup>_n_</sup> , and _z ∈_ R<sup>_n_</sup> . Then strong duality holds with _v_<sup>_∗_</sup> = _vd_<sup>_∗_becausethedualisstrictlyfeasible.Forexample,wecanset</sup><sup>_y_=</sup><sup>_z_=0andthen</sup> take _y_ 0 larger than the maximum value of _ξ_<sup>_T_</sup> _Aξ_ over _ξ ∈_ [0 _,_ 1]<sup>_n_</sup> . We next reformulate the dual as 



**Step 2 (SDP relaxation of QSMB).** Under assumption (b), Diag( _z_ ) _− A_ is submodular. Replacing the QSMB constraint with the SDP relaxation from Theorem 1 gives the following optimization: 



Note that _v_ ( _z_ ) _≥ ρ_ ( _z_ ) with equality for _n ≤_ 3 by Theorem 1, which means the SDP 

22

<!-- page 23 -->

constraint is more restrictive than the original QSMB constraint. Hence, _v_<sup>_∗_</sup> _≤ ρ_<sup>_∗_</sup> with equality for _n ≤_ 3. 

**Step 3 (dualization of the inner SDP).** Taking the dual of the minimization in the constraint, where both the primal and dual semidefinite programs are strictly feasible, and following a similar argument as in the proof of Proposition 8, we get 



Here, _λ_ is an auxiliary scalar variable that plays the role of _y_ 0. It arises as the top-left entry in the dual of the inner SDP, exactly as _z_ 0 does in the proof of Proposition 8, and the constraint _ρ_ ( _z_ ) _≥_ 0 forces _λ_ = _y_ 0 at optimality. In particular, the block positive-semidefinite constraint implies _λ ≥_ 0, consistent with _y_ 0 _≥_ 0. 

**Step 4 (recover the primal SDP).** The primal semidefinite formulation is then given by (14). In particular, _v_ SDP<sup>_∗_=</sup><sup>_ρ∗≥v∗_withequalityfor</sup><sup>_n ≤_3.</sup> 

### **4.2 Closed-form solution in dimension 2** 

We solve the moment problem (13) in closed form when _n_ = 2 and 



by explicitly constructing the extremal distribution that attains the upper bound. 

**Proposition 10.** _Consider (13) for n_ = 2 _and A given by (15). The upper bound is given by_ 



_and this bound is best possible for all feasible parameter values µi_ := EP[ _ξ_<sup>˜</sup> _i_ ] _and σi_ := � _Var_ [ _ξ_<sup>˜</sup> _i_ ] _for i_ = 1 _,_ 2 _._ 

_Proof._ For _n_ = 2, the semidefinite program (14) reduces to 



23

<!-- page 24 -->

Using the Schur complement theorem, we rewrite this as 



It follows that _v_<sup>_∗_</sup> = min _{µ_ 1 _, µ_ 2 _, µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _}_ . 

We now construct the extremal joint distribution using the two-point marginal distributions from Lemma 3 to show attainment of the bound. Define _<u>p</u>_ _~~i~~_<sup>=</sup><sup>_σ_</sup> _i_<sup>2</sup><sup>_/_((1</sup><sup>_−µi_)2 +</sup><sup>_σ_</sup> _i_<sup>2)and</sup> _~~p~~ i_ = _µ_<sup>2</sup> _i_<sup>_/_(</sup><sup>_µ_2</sup> _i_<sup>+</sup><sup>_σ_</sup> _i_<sup>2)for</sup><sup>_i_= 1</sup><sup>_,_2,andnotethat</sup><sup>_<u>p</u>_</sup> _~~i~~_<sup>_≤_</sup> _~~p~~ i_ for _i_ = 1 _,_ 2. 

**Case 1 (overlap).** Suppose the intervals [ _<u>p</u>_ ~~1~~<sup>_,_</sup> _~~p~~_ 1] and [ _<u>p</u>_ ~~2~~<sup>_,_</sup> _~~p~~_ 2] overlap, and let _p_ be any value in the overlapping region. Consider the two-point joint distribution with perfect positive dependence: 



In this case, 



To verify that this bound is attained, note that the overlap condition implies both _<u>p</u>_ 2<sup>_≤_</sup> _~~p~~_ 1 and _<u>p</u>_ ~~1~~<sup>_≤_</sup> _~~p~~_ 2, which are equivalent to _µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _≤ µ_ 1 and _µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _≤ µ_ 2, respectively. Hence _v_<sup>_∗_</sup> = min _{µ_ 1 _, µ_ 2 _, µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _}_ = _µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2, and the bound is attained. 

**Case 2 (non-overlap).** Suppose the intervals [ _<u>p</u>_ ~~1~~<sup>_,_</sup> _~~p~~_ 1] and [ _<u>p</u>_ ~~2~~<sup>_,_</sup> _~~p~~_ 2] do not overlap and, without loss of generality, suppose _~~p~~_ 1 _≤_ _<u>p</u>_ ~~2~~<sup>.Considerthethree-pointjointdistributionwith</sup> perfect positive dependence: 



In this case, EP _∗_ [ _ξ_<sup>˜</sup> 1 _ξ_<sup>˜</sup> 2] = _µ_ 1. Since _~~p~~_ 1 _≤_ _<u>p</u>_ ~~2~~<sup>,wehave</sup><sup>_µ_1</sup><sup>_≤µ_1</sup><sup>_µ_2+</sup><sup>_σ_1</sup><sup>_σ_2.</sup> On the other hand, the chain _<u>p</u>_ ~~1~~<sup>_≤_</sup> _~~p~~_ 1 _≤_ _<u>p</u>_ ~~2~~<sup>_≤_</sup> _~~p~~_ 2 shows that _<u>p</u>_ ~~1~~<sup>_≤_</sup> _~~p~~_ 2 holds, which is equivalent to _µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _≤ µ_ 2. Combining these two inequalities yields _µ_ 1 _≤ µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _≤ µ_ 2. Hence _v_<sup>_∗_</sup> = min _{µ_ 1 _, µ_ 2 _, µ_ 1 _µ_ 2 + _σ_ 1 _σ_ 2 _}_ = _µ_ 1, and the bound is attained. 

24

<!-- page 25 -->

The attainability of this upper bound for _n_ = 2 has also been recently shown in Hössjer and Sjölander [2022] (see Theorem 2 therein), although their proof technique differs from ours. 

The _n_ = 2 result above shows when the bivariate upper bound is attainable exactly. We now extend this perspective to general _n_ and identify a condition under which all pairwise upper bounds are simultaneously attainable. 

### **4.3 Closed-form solution in dimension** _n_ 

We can also solve problem (13) in closed form for general _n_ under additional moment conditions when 



by explicitly constructing the extremal distribution that attains the upper bound. 

**Proposition 11.** _Consider (13) for general n and A given by (17), where the marginal moments satisfy the condition_ 



_In words, condition_ (18) _guarantees that all intervals_ [ _<u>p</u>_ _~~i~~_<sup>_,_</sup> _~~p~~ i_ ] _have a common overlap, which allows one comonotone two-point construction to attain all pairwise upper bounds at once. Then the best possible upper bound is given by_ 



_Proof._ For general _n_ , an upper bound on _v_<sup>_∗_</sup> (not necessarily attained) is obtained by adding up the respective bivariate bounds from Proposition 10: 



We now construct the extremal joint distribution that attains this bound. Define _<u>p</u>_ _~~i~~_<sup>=</sup> _σi_<sup>2</sup><sup>_/_((1</sup><sup>_−µi_)2+</sup><sup>_σ_</sup> _i_<sup>2)and</sup> _~~p~~ i_ = _µ_<sup>2</sup> _i_<sup>_/_(</sup><sup>_µ_2</sup> _i_<sup>+</sup><sup>_σ_</sup> _i_<sup>2),andnotethat</sup><sup>_<u>p</u>_</sup> _i_<sup>_≤_</sup> _~~p~~ i_ . Under condition (18), the intervals [ _<u>p</u>_ _~~i~~_<sup>_,_</sup> _~~p~~ i_ ] overlap for _i_ = 1 _, . . . , n_ . Let _p_ be any value in the overlapping region. Consider the following two-point marginal distribution for each random variable with perfect 

25

<!-- page 26 -->

positive dependence: 



In this case for all ( _i, j_ ) with _i < j_ , we have: 



Since condition (18) ensures that the intervals [ _<u>p</u>_ _~~i~~_<sup>_,_</sup> _~~p~~ i_ ] overlap for all pairs ( _i, j_ ), the Case 1 analysis from Proposition 10 gives min _{µi, µj, µiµj_ + _σiσj}_ = _µiµj_ + _σiσj_ for each pair. Hence 



and the constructed distribution attains this bound, establishing equality. 

We have the following immediate corollary of Proposition 11 because the overlap condition (18) is satisfied when all _µi_ are equal and all _σi_ are equal. 

**Corollary 1.** _The bound in Proposition 11 is attained for all n when µi_ = _µ_ 0 _and σi_ = _σ_ 0 _for some µ_ 0 _and σ_ 0 _and all i_ = 1 _, . . . , n._ 

## **5 Numerical Results** 

In support of Sections 2, 3, and 4, we next investigate the numerical behavior of our SDP relaxation for QSMB. Specifically, we first examine its behavior in higher dimensions and then present numerical studies based on three examples in multi-product pricing, distributionally robust stratified sampling allocation, and moment bounds on the Laplacian quadratic energy. 

### **5.1 Empirical behavior of the relaxation when** _n ≥_ 4 

Theorem 1 establishes that the SDP relaxation (2) is tight for _n ≤_ 3 but generally inexact for _n ≥_ 4. To investigate how empirical tightness extends to higher dimensions, we conducted a numerical study using 1,000 randomly generated submodular instances with dimensions _n_ sampled uniformly from _{_ 4 _,_ 5 _, . . . ,_ 20 _}_ . 

Each instance is constructed as follows. A symmetric matrix _Q ∈_ R<sup>_n×n_</sup> is generated by drawing entries from the standard normal distribution and symmetrizing, after which all off-diagonal entries are replaced by _−|Qij|_ to enforce the submodular structure _Qij ≤_ 0 for 

26

<!-- page 27 -->

_i̸_ = _j_ . A cost vector _c ∈_ R<sup>_n_</sup> is drawn independently from the standard normal distribution. Note that no restrictions are placed on the signs of _c_ or the diagonal of _Q_ , so that these instances are not covered by the existing polynomial-time results of Kim and Kojima [2003] (which require _c ≤_ 0) or those for DR-submodular functions (which require diag( _Q_ ) _≤_ 0). 

For each instance, we solve the QP (1) to global optimality using Gurobi [Gurobi Optimization, LLC, 2024] and then solve the SDP relaxation (2) using Mosek [MOSEK ApS, 2024], both with stringent solver tolerances (10<sup>_−_8</sup> for the QP and 10<sup>_−_10</sup> for the SDP). We measure the quality of the relaxation via the relative gap 



where _p_<sup>_∗_</sup> is the optimal value of the QP and _d_<sup>_∗_</sup> is the dual objective value of the SDP. We use the dual objective because it provides a rigorous lower bound via weak duality. By weak duality, _p_<sup>_∗_</sup> _≥ d_<sup>_∗_</sup> , so the relative gap is nonnegative, and a gap of zero indicates tightness. 

Figure 2 displays the distribution of relative gaps across all 1,000 instances using a kernel density estimate with gap values plotted on a logarithmic (base-10) scale. The gaps range from approximately 10<sup>_−_14</sup> to 10<sup>_−_9</sup> , with the density peaking near 10<sup>_−_10</sup> . These values are well within solver precision, indicating that the SDP relaxation (2) is tight to machine accuracy for every instance tested. In particular, every relative gap is several orders of magnitude below 10<sup>_−_4</sup> , a conservative threshold for declaring numerical tightness. 

While these results suggest tightness occurs often for every _n_ , Example 4 of course shows that tightness is not a generic property. The experiment is therefore best understood as evidence that violations of tightness are rare. 

A further search at each fixed dimension _n ∈{_ 4 _,_ 5 _,_ 6 _,_ 7 _}_ , comprising 34 _,_ 000 instances generated by the same random submodular construction, likewise produced no relative gap exceeding the 10<sup>_−_4</sup> threshold. These runs also reveal a structural regularity. In all but one of the 34 _,_ 000 instances the optimal SDP solution satisfied rank( _Y_ ( _x, X_ )) = 1, and no s- lower inequality was active at any of them. Any rank-one solution lies in _CP_ ( _J_ ), so tightness follows immediately from Lemma 2, without recourse to the more delicate rank arguments of Propositions 3–5. In particular, none of the higher-rank configurations identified in Remark 1 arose in any of these randomly generated instances even though, by Example 4, such configurations do occur and can produce a gap. That configuration is therefore highly nongeneric, which explains how the relaxation can fail in principle while being tight on every instance sampled here. 

27

<!-- page 28 -->

Figure 2: Distribution of relative gaps between the QP optimal value and the SDP dual bound over 1,000 random submodular instances with _n_ sampled uniformly from _{_ 4 _, . . . ,_ 20 _}_ . All gaps are within solver precision. Example 4 shows that tightness nevertheless fails for some submodular instances. 

28

<!-- page 29 -->

|Bundle|Marginal|cost|Baseline|price|Baseline demand|Price range|
|---|---|---|---|---|---|---|
|10 GB||$3||$8|400|[$6_,_$10]|
|50 GB||$8||$18|180|[$14_,_$22]|
|100 GB||$14||$32|98.5|[$24_,_$36]|



Table 2: Data for the product pricing problem where demand is measured in thousands. 

|Bundle|Optimal|price|Optimal demand|Optimal margin|Profit (in millions)|
|---|---|---|---|---|---|
|10 GB||10|428|$7|$2.996|
|50 GB||22|169.5|$14|$2.373|
|100 GB||30|117.5|$16|$1.880|



Table 3: Optimal prices, demands, margins and product-level profits. 

### **5.2 Pricing with** _n_ = 3 **products** 

We consider a pricing problem faced by a mobile data provider, who sells three prepaid data bundles of 10 GB, 50 GB and 100 GB. The linear demand model is given by _d_ ( _p_ ) = _a − Bp_ , where 



The price variable _p_ is measured in dollars, and demand _d_ ( _p_ ) is measured in thousands of bundles. The marginal costs in dollars, baseline prices in dollars, baseline demands in thousands per month, and admissible price ranges are provided in Table 2. Over the admissible price ranges, the demands are nonnegative. The matrix ( _B_ + _B_<sup>_T_</sup> ) _/_ 2 is indefinite, and so the pricing problem is not directly solvable as a convex quadratic program. The baseline profit, i.e., before optimization, equals $5.573 million per month. Since _n_ = 3, Theorem 1 guarantees that the SDP relaxation (2) is tight, and solving it returns the exact optimum of the pricing problem: 



The corresponding optimal profit equals $7.249 million per month, an increase of approximately 30 _._ 07% over the baseline profit. The product-level profit calculation is shown in Table 3, where the optimal margin is the optimal price less the marginal cost, and the profit is the margin times the optimal demand, expressed in millions of dollars per month. In the optimal solution, the prices of the small and medium bundles are raised to their upper bounds, while the price of the largest bundle is lowered $2 from its baseline. 

29

<!-- page 30 -->

### **5.3 Distributionally robust stratified sampling allocation** 

Allocation problems in stratified sampling are solvable using optimization methods; see Neyman [1934], Srikantan [1963]. In this subsection, we focus on a distributionally robust variant. Consider a population of individuals where each individual is associated with a random Bernoulli outcome variable and the probability of the Bernoulli outcome taking a value of 1 is itself random. Such random variables are typically modeled using the Beta-Bernoulli distribution, but we consider a distributionally robust approach instead of requiring the probability to follow a Beta distribution. 

Assume the population is divided into _n_ strata indexed by _i_ . Let _ξ_<sup>˜</sup> _i ∈_ [0 _,_ 1] denote the probability of the Bernoulli outcome taking a value of 1 in stratum _i_ , which is itself random. Conditional on _ξ_<sup>˜</sup> _i_ , the Bernoulli outcome for individual _j_ from stratum _i_ is 



When the outcomes are conditionally independent within each stratum and across strata, the sample-proportion estimator is given by 



where _mi_ is the number of samples allocated to stratum _i_ . The conditional mean and variance of the estimator for stratum _i_ are given by 



Suppose the decision maker has a sampling budget _B_ , and suppose _ci >_ 0 is the unit sampling cost for stratum _i_ . When the joint distribution of the probability vector _ξ_<sup>˜</sup> is known and given by P, one can find an optimal allocation which minimizes the ex-ante maximum variance by solving 



See Krause et al. [2008] for similar models that minimize the maximum posterior variance in Gaussian process regression. Further, we consider a distributionally robust version of this problem where the joint distribution of the probabilities is unknown and the moment 

30

<!-- page 31 -->

ambiguity set _P_ is defined as in (5): 



For comparison, we also solve the problem with the ambiguity set _Q_ defined in (10). 

Since Ξ = [0 _,_ 1]<sup>_n_</sup> , the ambiguity sets _P_ and _Q_ are relevant in this context. The objective function inside the expectation is given by the maximum of _n_ random quadratic terms where the corresponding _Ai_ matrices are defined by diagonal matrices with negative entries along the diagonals. This satisfies the sufficient conditions discussed in Section 3 for both ambiguity sets. It is also straightforward to see that the formulation is convex in _m_ by a simple transformation where we replace 1 _/mi_ by _mi_ . 

For a fixed allocation _m_ , the inner worst-case expectation is precisely a moment problem of the form studied in Section 3, and we evaluate it by solving the associated semidefinite program. Since _n_ = 3 and the objective is submodular, Theorem 1 guarantees that this semidefinite program returns the exact worst-case value rather than a bound. The outer minimization over _m_ is then handled by enumeration. Although (22) is convex in _m_ after the substitution just described, sample sizes must in practice be integers, and for the instance below there are only 406 integer allocations to consider, so we simply solve the inner semidefinite program at each of them and select the best. 

For a numerical example, consider _n_ = 3 strata with equal sampling costs _c_ = (1 _,_ 1 _,_ 1)<sup>_T_</sup> and budget _B_ = 30. The _µ_ vector and the Σ matrix are given by 



We enumerate over all possible positive sampling integer allocations with _m_ 1 + _m_ 2 + _m_ 3 = 30, which yields 



Table 4 reports the worst-case objective value for each ambiguity set at each of these two allocations: a row indexes the ambiguity set over which the worst case is taken, and a column indexes the allocation at which it is evaluated. The diagonal entries, shown in bold, are the optimal values. Each off-diagonal entry is what one model delivers when the other model’s allocation is used. 

31

<!-- page 32 -->

|Ambiguity set|_m_<sup>_∗_</sup><br>_P_|_m_<sup>_∗_</sup><br>_Q_|
|---|---|---|
|_P_|**0**_._**0210**|0_._0250|
|_Q_|0_._0625|**0**_._**0250**|



Table 4: Objective functions for a given ambiguity set and given sampling allocation (optimal solutions are highlighted in bold). 

The two allocations differ because the two ambiguity sets encode different information. Under _P_ , the diagonal second moments are specified exactly, so the expected conditional variance in each stratum is known exactly as well: 



Stratum 1 is an extreme case. Its probability _ξ_<sup>˜</sup> 1 varies a great deal across the population, with Var[ _ξ_<sup>˜</sup> 1] = 0 _._ 24, and yet conditional on _ξ_<sup>˜</sup> 1 the Bernoulli outcome is nearly deterministic, so very few samples are needed there. The allocation _m_<sup>_∗_</sup> _P_<sup>= (4</sup><sup>_,_13</sup><sup>_,_13)reflectspreciselythis,</sup> moving samples away from stratum 1 and toward strata 2 and 3. 

Under _Q_ , by contrast, only the positive semidefinite bound EP[ _ξ_<sup>˜</sup> _ξ_<sup>˜</sup><sup>_T_</sup> ] _⪯_ Σ is imposed, and the deterministic distribution placing all of its mass at _ξ_<sup>˜</sup> = (0 _._ 5 _,_ 0 _._ 5 _,_ 0 _._ 5) is feasible, because Σ _−_ 0 _._ 25 _ee_<sup>_T_</sup> _⪰_ 0. Under that distribution every stratum attains the largest conditional variance possible, _ξ_<sup>˜</sup> _i_ (1 _− ξ_<sup>˜</sup> _i_ ) = 1 _/_ 4, so all strata look equally noisy and the equal allocation _m_<sup>_∗_</sup> _Q_<sup>=(10</sup><sup>_,_10</sup><sup>_,_10)isoptimal.Thesamedistributionaccountsforthe</sup><sup>_Q_rowofTable4.At</sup> any allocation it gives max _i_ 1 _/_ (4 _mi_ ), which is 0 _._ 0625 at _m_<sup>_∗_</sup> _P_<sup>and0</sup><sup>_._0250at</sup><sup>_m∗_</sup> _Q_<sup>.</sup> 

Two features of Table 4 deserve comment. First, at _m_<sup>_∗_</sup> _P_<sup>thetwomodelsdifferbya</sup> factor of three, so the additional information encoded in _P_ translates into a materially better allocation. Second, the two models agree exactly at _m_<sup>_∗_</sup> _Q_<sup>.Thisisnotacoincidence:</sup> max _i ξ_<sup>˜</sup> _i_ (1 _− ξ_<sup>˜</sup> _i_ ) _≤_ 1 _/_ 4 holds for every distribution supported on [0 _,_ 1]<sup>_n_</sup> , so 1 _/_ (4 _·_ 10) = 0 _._ 0250 is an upper bound at the equal allocation for _any_ ambiguity set, and both _P_ and _Q_ contain a distribution attaining it. In other words, the equal allocation is the one place where the extra information in _P_ cannot help. Taken together, the example shows that the new ambiguity set can deliver strictly tighter bounds, and correspondingly better decisions, than the existing one. 

### **5.4 Quadratic energy of Laplacian matrices** 

Let _G_ = ( _V, E_ ) be a simple undirected graph, where _V_ is the set of vertices and _E_ is the set of edges. We focus on unweighted graphs, but the results extend directly to nonnegative edge weights. The Laplacian matrix _L_ associated with _G_ is a symmetric _|V | × |V |_ matrix 

32

<!-- page 33 -->

with diagonal entries _Lii_ = deg( _i_ ) for _i ∈ V_ and off-diagonal entries _Lij_ = _−_ 1 when _i_ is adjacent to _j_ and 0 otherwise. The Laplacian is submodular. It is also diagonally dominant, and therefore positive semidefinite. 

Associated with graph _G_ is the _quadratic energy_ defined by 



where _ξ ∈_ R<sup>_|V |_</sup> . Minimization of _E_ ( _ξ_ ) under appropriate constraints on _ξ_ has found applications in graph machine learning and spring and resistor networks, and there are fast algorithms available to solve these problems [Spielman, 2010]. 

In spring and resistor networks, it is natural to _ground_ some of the vertices, that is, to hold them at a fixed reference value. In a resistor network, a grounded vertex is held at zero potential, while in a spring network, it is a fixed anchor point rather than a free mass. Accordingly, given a subset _S ⊆ V_ of grounded vertices, let _GS_ denote the graph _G_ augmented with a single ground vertex _g_ joined to every _i ∈ S_ , and pin _ξg_ = 0. Eliminating the pinned coordinate, the energy of _GS_ becomes the _grounded quadratic energy_ 



where _χS ∈{_ 0 _,_ 1 _}_<sup>_|V |_</sup> is the indicator vector of _S_ . Grounding alters the diagonal only, so _LS_ still has nonpositive off-diagonal entries and is still diagonally dominant, and hence is again both submodular and positive semidefinite. The ungrounded case is recovered by taking _S_ = _∅_ , for which _L∅_ = _L_ and _E∅_ = _E_ . Grounding does, however, change the null space: if _G_ is connected and _S̸_ = _∅_ , then _LS_ is positive definite, whereas _L_ is always singular along the constant vector _ξ_ = _te_ . This distinction drives Example 5 below. 

Because _LS_ is both submodular and positive semidefinite for every _S ⊆ V_ , it provides a natural setting in which to apply the results of Sections 3 and 4. We present two examples: the first concerns distributionally robust subquantile bounds on the energy of a grounded graph (illustrating Section 3), and the second concerns minimum expected energy of an ungrounded graph under marginal moment information (illustrating Section 4). Moment bounds on the Laplacian energy of graphs have also been studied in the signal processing community; see Wang et al. [2022]. 

**Example 5.** _Given a distribution_ P _for ξ_<sup>˜</sup> _and a parameter α ∈_ [0 _,_ 1) _, the expectation in the lower_ (1 _− α_ ) _-tail distribution (or_ (1 _− α_ ) _-subquantile) of the quadratic energy is given by the_ 

33

<!-- page 34 -->

_optimal value (see Rockafellar and Uryasev [2000])_ 



_Intuitively, the_ (1 _− α_ ) _-subquantile captures the expected energy in the lower tail of the distribution. When α_ = 0 _, the optimal value is the expected value_ EP[ _ES_ ( _ξ_<sup>˜</sup> )] _and when α ↑_ 1 _, the optimal value converges to the minimum value of ES_ ( _ξ_ ) _over all ξ in the support._ 

_Now assume the distribution_ P _lies in the ambiguity set_ 



_where the support of ξ_<sup>˜</sup> _is contained in_ [0 _,_ 1]<sup>_n_</sup> _, the mean is fixed at µ, and the second moment matrix is fixed at_ Σ _. Then the worst-case_ (1 _− α_ ) _-subquantile is given by the optimal value of_ 



_Solving this DRO problem with ambiguity set R is computationally intractable. However, we can use P defined in (5) and Q defined in (10) as tractable approximations of R. These yield independently computed lower bounds on the worst-case_ (1 _− α_ ) _-subquantile._ 

_We compare the two bounds on the path graph_ 1 _−_ 2 _−· · · −_ 50 _with n_ = 50 _vertices, grounded at its two endpoints, that is, with S_ = _{_ 1 _,_ 50 _}. In the spring and resistor network interpretation, this anchors the two ends of the path. We set µ and_ Σ _to the first two moments of the independent uniform random vector on_ [0 _,_ 1]<sup>_n_</sup> _. To apply the framework of Section 3, we rewrite_ (25) _equivalently as_ 



_and all conditions of Section 3 apply, because the grounded Laplacian LS is both submodular and positive semidefinite. Hence, we use the SDPs in_ (9) _and_ (11) _for the relaxed ambiguity sets P and Q, respectively, to obtain the corresponding lower bounds on_ (25) _. The results for different values of α are shown in Figure 3. For α ≤_ 0 _._ 2 _, the bound from P is stronger; for α >_ 0 _._ 2 _, it is weaker. Thus, while both ambiguity sets provide tractable relaxations, neither subsumes the other._ 

_One could also combine P and Q to develop tighter bounds for R. Such an approach using infimal convolution has been adopted in the DRO literature [Wiesemann et al., 2014], but we leave a detailed analysis for future research._ 

Our next example illustrates the results of Section 4 by comparing the full SDP bound to 

34

<!-- page 35 -->

Figure 3: Lower bounds on the worst-case (1 _− α_ )-subquantile for ambiguity sets _Q_ and _P_ . the simpler sum of bivariate bounds, showing how the gap between them varies with graph type and size. 

**Example 6.** _Given the mean µ and standard deviation σ of the random vector ξ_<sup>˜</sup> _, we compute the minimum expected energy e_<sup>_∗_</sup> _over all distributions supported on the unit hypercube:_ 



_Here we take S_ = _∅, so that the energy is the ungrounded E_ ( _ξ_ ) = _ξ_<sup>_T_</sup> _Lξ and decomposes as a pure sum over edges. The results of Section 4 can be used to calculate e_<sup>_∗_</sup> _via the problem_ (13) _with A_ = _−L where L is the Laplacian of the graph. For comparison, since the Laplacian energy decomposes as a sum over edges, a lower bound_ _<u>e∗</u> of e∗ can be obtained by independently bounding each edge term_ ( _ξ_<sup>˜</sup> _i − ξ_<sup>˜</sup> _j_ )<sup>2</sup> _using the bivariate result of Proposition 10 and summing._ 

_In the following numerical experiments, we consider three types of graphs—the path graph, the star graph, and the complete graph, each with n_ = 2 _,_ 10 _,_ 20 _, and_ 50 _vertices. We generated 1000 random instances for each type of graph and each value of n, where the mean vector µ and the standard deviation vector σ are randomly generated to satisfy the feasibility conditions in Lemma 3._ 

_In Table 5, we report the percentage gap between the e_<sup>_∗_</sup> _and its lower bound_ _<u>e∗,</u> i.e.,_ 

35

<!-- page 36 -->

( _e_<sup>_∗_</sup> _−_ _<u>e∗</u>_ ) _/e∗ ×_ 100% _. The results show that, for the star and complete graphs, the gap grows as the size of the graph grows, while for the path graph it remains roughly constant near_ 0 _._ 6% _. Moreover, at every size the average gap is highest for the complete graph, followed by the star graph and then the path graph._ 

||Path|Star<br>Com|plete|
|---|---|---|---|
|_n_= 2|0 (0)|0 (0)<br>0|(0)|
|_n_= 10|0.577 (0.872)|1.253 (2.007)<br>1.765|(1.052)|
|_n_= 20|0.628 (0.603)|1.501 (1.892)<br>2.094|(0.746)|
|_n_= 50|0.609 (0.345)|1.776 (2.046)<br>2.329|(0.455)|



Table 5: Mean (standard deviation) of the percentage gap<sup><u>(</u></sup><sup>_e∗_</sup> _e_<sup>_−∗e_</sup> _∗_ <u>)</u> _×_ 100% computed over 1000 instances. 

## **6 Additional Proofs** 

In this section, we present proofs of Propositions 3, 4, and 5, which are used to establish Theorem 1. 

### **6.1 Proof of Proposition 3** 

To prove Proposition 3, we need two lemmas. We start by showing that a rank-2 feasible solution _Y_ ( _x, X_ ), which satisfies an additional (nonlinear) inequality condition, is completely positive with respect to _J_ . 

**Lemma 4.** _Let_ ( _x, X_ ) _be feasible for (2) with r_ ( _x, X_ ) = 2 _and X ≥ xx_<sup>_T_</sup> _. Then Y_ ( _x, X_ ) _∈ CP_ ( _J_ ) _._ 

_Proof._ Denote _Y_ := _Y_ ( _x, X_ ). It is well-known that rank( _Y_ ) = rank( _X − xx_<sup>_T_</sup> ) + 1, which implies rank( _X −xx_<sup>_T_</sup> <u>) = 1.</u> Combining _X−xx_<sup>_T_</sup> _⪰_ 0 and _X −xx_<sup>_T_</sup> _≥_ 0, we see _X −xx_<sup>_T_</sup> = _ww_<sup>_T_</sup> where _w_ = �diag( _X_ ) _− x ◦ x ≥_ 0. (Indeed, a rank-1 PSD matrix can be written as _ss_<sup>_T_</sup> ; entrywise nonnegativity then implies all entries of _s_ have the same sign, and we take _w_ = _|s|_ .) Then 



We wish to apply an orthogonal rotation of the form 



36

<!-- page 37 -->

Note that _α_ = cos _θ >_ 0 and _β_ = sin _θ >_ 0 for _θ ∈_ (0 _, π/_ 2). This rotation would establish that _Y ∈CP_ ( _J_ ) because this construction ensures 



It thus remains to show that system (26) is feasible by demonstrating 0 _≤ u ≤ α e_ and 0 _≤ v ≤ β e_ , which are equivalent to 



Because 0 _≤ x ≤ e_ and _β/α >_ 0, two of these four vector inequalities necessarily hold; the remaining ones to verify are 



Whenever _wi_ = 0, both vector inequalities hold. Furthermore, when _xi ∈{_ 0 _,_ 1 _}_ , we must have _x_<sup>2</sup> _i_<sup>=</sup><sup>_Xii_=</sup><sup>_xi_andhence</sup><sup>_wi_=</sup> � _Xii − x_<sup>2</sup> _i_<sup>= 0.Sowemayassume</sup><sup>_w>_0and0</sup><sup>_< x < e_</sup> without loss of generality in which case the two inequalities read 



where inverses are componentwise and are well-defined because 0 _< x < e_ and _w >_ 0, and where _β/α_ = tan _θ_ . Define 



Then it suffices to show _L ≤ U_ , i.e., (1 _− xi_ )<sup>_−_1</sup> _wi ≤ xjwj_<sup>_−_1</sup> for all ( _i, j_ ), which is true because 

_wiwj_ = _Xij − xixj ≤ xj − xixj_ = (1 _− xi_ ) _xj,_ 

where _Xij ≤ xj_ follows from symmetry and feasibility: _Xij_ = _Xji ≤ xj_ since _X ≤ xe_<sup>_T_</sup> . Hence _L ≤ U_ , and we can choose tan _θ ∈_ [ _L, U_ ], which yields a feasible _θ ∈_ (0 _, π/_ 2). 

Our next lemma considers what happens when the nonlinear condition _X ≥ xx_<sup>_T_</sup> of the previous lemma is not satisfied. 

**Lemma 5.** _Let_ ( _x, X_ ) _be feasible for (2) with r_ ( _x, X_ ) = 2 _and X̸ ≥ xx_<sup>_T_</sup> _. Then there exists_ 

37

<!-- page 38 -->

_another feasible_ (ˆ _x, X_<sup>ˆ</sup> ) _with no worse objective value such that one of the following holds:_ 

_(i) r_ (ˆ _x, X_<sup>ˆ</sup> ) = 3 _and a_ (ˆ _x, X_<sup>ˆ</sup> ) _> a_ ( _x, X_ ) _;_ 

_(ii) r_ (ˆ _x, X_<sup>ˆ</sup> ) = 2 _and X_<sup>ˆ</sup> _≥ x_ ˆ _x_ ˆ<sup>_T_</sup> _._ 

_Proof._ Our proof strategy is to construct a line segment _{Y_ ( _λ_ ) : _λ ∈_ [0 _,_ 1] _}_ , which starts at _Y_ (0) := _Y_ := _Y_ ( _x, X_ ) and ends at another rank-2, positive semidefinite matrix _Y_ (1). In addition, _Y_ ( _λ_ ) is feasible for (2) for sufficiently small _λ >_ 0 and has non-increasing objective value along the segment. Furthermore, rank( _Y_ ( _λ_ )) = 3 for all _λ ∈_ (0 _,_ 1). Then we define _λ_<sup>_∗_</sup> to be the supremum of _λ ∈_ [0 _,_ 1] such that _Y_ ( _λ_ ) is feasible and show that _Y_ ( _λ_<sup>_∗_</sup> ) satisfies either (i) or (ii). 

To construct the line segment, we first identify the symmetric set of indices where _Xij < xixj_ , which is nonempty by assumption: 



Also, 



so the corresponding linear inequalities _Xij ≤_ min _{xi, xj}_ are inactive on _S_ . 

As in the proof of Lemma 4, since rank( _Y_ ) = 2, we have rank( _X − xx_<sup>_T_</sup> <u>)</u> = 1 and _X − xx_<sup>_T_</sup> _⪰_ 0, so _X − xx_<sup>_T_</sup> = _ww_<sup>_T_</sup> for some vector _w_ with _|w|_ = ~~�~~ diag( _X_ ) _− x ◦ x_ . Then 



and since _X̸ ≥ xx_<sup>_T_</sup> , the vector _w_ must have mixed signs. 

For _λ ∈_ [0 _,_ 1], define the desired line segment via the convex combination 



These relationships can be equivalently expressed via the definitions 



Note that _Y_ (1) is positive semidefinite and rank-2 and satisfies _X_ (1) _≥ x_ (1) _x_ (1)<sup>_T_</sup> . Note also that the _x_ ( _λ_ ) is fixed along the segment, while _X_ ( _λ_ ) changes. In particular, let _P_ := _{i_ : _wi >_ 0 _}_ and _N_ := _{i_ : _wi <_ 0 _}_ . Since _Xij_ = _xixj_ + _wiwj_ , we have _Xij < xixj_ if and only if 

38

<!-- page 39 -->

_wiwj <_ 0, i.e., ( _i, j_ ) _∈ P × N ∪ N × P_ . Hence _S_ = _P × N ∪ N × P,_ and in particular no diagonal pair belongs to _S_ . Moreover, 



This ensures that _X_ ( _λ_ ) _ij_ is strictly increasing in _λ_ for ( _i, j_ ) _∈S_ , while all other entries of _X_ ( _λ_ ) remain fixed. 

We investigate the feasibility of _Y_ ( _λ_ ). Because _Y_ ( _λ_ ) is a convex combination of _Y_ and _Y_ (1), which are both positive semidefinite, _Y_ ( _λ_ ) is positive semidefinite for all _λ ∈_ [0 _,_ 1]. Furthermore, because _w_ has mixed signs, _w_ and _|w|_ are linearly independent, so (1 _− λ_ ) _ww_<sup>_T_</sup> + _λ|w||w|_<sup>_T_</sup> has rank 2 for every _λ ∈_ (0 _,_ 1). By the standard Schur complement rank identity, it follows that 



With regards to the linear inequalities defining the feasible region, the sign pattern of ∆ discussed in the prior paragraph as well as the fact that _Xij <_ min _{xi, xj}_ for all ( _i, j_ ) _∈S_ ensures _X_ ( _λ_ ) _≤ x_ ( _λ_ ) _e_<sup>_T_</sup> = _xe_<sup>_T_</sup> for sufficiently small _λ >_ 0. We conclude that, for sufficiently small _λ >_ 0, _Y_ ( _λ_ ) is feasible. 

Next we consider the change in objective value along the line segment. Since _x_ ( _λ_ ) = _x_ is constant, the change in objective value is determined by 



and therefore the sign pattern of ∆ _≥_ 0 discussed above, which is supported only on offdiagonal indices in _S_ , implies _Q •_ ∆ _≤_ 0 by submodularity. So the objective value is non-increasing along the segment. 

Now define 



and set (ˆ _x, X_<sup>ˆ</sup> ) := ( _x, X_ ( _λ_<sup>_∗_</sup> )). If _λ_<sup>_∗_</sup> _<_ 1, then at least one inequality indexed by _S_ is active at (ˆ _x, X_<sup>ˆ</sup> ), so _a_ (ˆ _x, X_<sup>ˆ</sup> ) _> a_ ( _x, X_ ), and since _λ_<sup>_∗_</sup> _∈_ (0 _,_ 1) we have _r_ (ˆ _x, X_<sup>ˆ</sup> ) = 3; this is case (i). If _λ_<sup>_∗_</sup> = 1, then _X_ (1) _≥ xx_<sup>_T_</sup> and rank( _Y_ (1)) = 2 as noted above; this is case (ii). 

By combining the above two lemmas, we can now prove Proposition 3. 

_Proof of Proposition 3._ If _X ≥ xx_<sup>_T_</sup> , then Lemma 4 implies that _Y_ ( _x, X_ ) is completely positive with respect to _J_ , and hence by Lemma 2, the relaxation is tight. On the other hand, if _X̸ ≥ xx_<sup>_T_</sup> , Lemma 5 implies that there exists an alternative optimal solution (ˆ _x, X_<sup>ˆ</sup> ) with 

39

<!-- page 40 -->

either _r_ (ˆ _x, X_<sup>ˆ</sup> ) = 2 and _X_<sup>ˆ</sup> _≥ x_ ˆ _x_ ˆ<sup>_T_</sup> or _r_ (ˆ _x, X_<sup>ˆ</sup> ) = 3 and more active inequalities. In the former case, Lemma 4 again implies that the relaxation is tight. 

In the latter case, consider the minimal face defined by (ˆ _x, X_<sup>ˆ</sup> ), which necessarily excludes ( _x, X_ ) because there are more active inequalities. Within that face, consider an extreme point with rank at most 2. If such a point exists, repeat the same argument at that new rank-2 point: either the SDP relaxation is tight, or we obtain another rank-3 optimal point with more active inequalities. Since the number of inequalities is finite, this process terminates, yielding a proper subface of the optimal face in which all extreme points have rank at least 3. 

### **6.2 Proof of Proposition 4** 

We start with a key lemma showing that _Y_ ( _x, X_ ) is completely positive with respect to _J_ whenever all s-upper inequalities are active and at most one diagonal inequality is inactive. We remark that the first statement in the lemma does not assume _Y_ ( _x, X_ ) _⪰_ 0. 

**Lemma 6.** _Let_ ( _x, X_ ) _be sorted by x with all s-upper inequalities active. If all diagonal inequalities are active, then Y_ ( _x, X_ ) _∈CP_ ( _J_ ) _. The same conclusion holds if_ ( _x, X_ ) _is feasible for (2) and all diagonal inequalities are active except for a single Xjj < xj._ 

_Proof._ Let _Y_ := _Y_ ( _x, X_ ). We have _Xij_ = min _{xi, xj}_ for all index pairs except possibly for a single _Xjj < xj_ . We prove the result by induction on _n_ . 

For the base case _n_ = 1, if _X_ 11 = _x_ 1, we verify that 



If _X_ 11 _< x_ 1 and _x_<sup>2</sup> 1<sup>=</sup><sup>_X_11,then</sup><sup>_Y_isrank-1andhencein</sup><sup>_CP_(</sup><sup>_J_).If</sup><sup>_X_11</sup><sup>_< x_1and</sup><sup>_x_</sup> 1<sup>2</sup><sup>_< X_11,</sup> then _Y ≻_ 0, and choosing _ϵ >_ 0 maximally such that _Yϵ_ := _Y − ϵ ee_<sup>_T_</sup> _⪰_ 0 with _e_ := (1 _,_ 1)<sup>_T_</sup> yields _Yϵ_ = _uu_<sup>_T_</sup> for some vector _u_ . The linear inequalities in _L_ are preserved as _Y_ shifts to _Yϵ_ because _ee_<sup>_T_</sup> satisfies all inequalities in _L_ with equality. Hence, _Yϵ ∈L_ , and thus _u ∈J_ , which in turn implies _Yϵ_ = _uu_<sup>_T_</sup> + _ϵ ee_<sup>_T_</sup> _∈CP_ ( _J_ ). 

Now consider _n >_ 1. If _x_ 1 = 1, then _x_ = _e_ and _Y_ = �1 _e_ ��1 _e_ � _T ∈CP_ ( _J_ ). Suppose _x_ 1 _<_ 1 and either all diagonal inequalities are active or _j̸_ = 1, where _j_ is the index of the inactive diagonal. In both situations, _X_ 11 = _x_ 1, and so the second column of _Y_ equals _x_ 1 _e_ . Define _x_ ˜ _i_ := ( _xi − x_ 1) _/_ (1 _− x_ 1) for _i_ = 2 _, . . . , n_ . Then 



40

<!-- page 41 -->

where _Y_<sup>˜</sup> has zero second row and column. After deleting them, _Y_<sup>˜</sup> satisfies the conditions of the lemma with respect to _x_ ˜ (note 0 _≤ x_ ˜2 _≤· · · ≤ x_ ˜ _n ≤_ 1): when all diagonals are active, _Y_<sup>˜</sup> again has all diagonals active; when at most one diagonal is inactive, the inactive diagonal persists in _Y_<sup>˜</sup> ; and _Y_<sup>˜</sup> _⪰_ 0 because _Y − x_ 1 _ee_<sup>_T_</sup> is the Schur complement of _X_ 11 = _x_ 1 in _Y ⪰_ 0. By the induction hypothesis, _Y_<sup>˜</sup> _∈CP_ ( _J_ ), and since _ee_<sup>_T_</sup> _∈CP_ ( _J_ ), the result follows. 

Finally, suppose _x_ 1 _<_ 1 and there exists an inactive diagonal inequality at _j_ = 1. Note _x_ 1 _>_ 0, since feasibility gives _X_ 11 _≥ x_<sup>2</sup> 1<sup>and</sup><sup>_X_11</sup><sup>_<x_1forces</sup><sup>_x_1</sup><sup>_>_0.If</sup><sup>_xn_=1,thefirst</sup> and last rows of _Y_ coincide because _Xnn_ = _xn_ = 1 and _Xin_ = _xi_ for all _i_ . Then the result follows by induction on the reduced matrix. If _xn <_ 1, the difference of the first and last columns of _Y_ is (1 _− xn_ ) _v_ with _v_ := (1 _,_ 0 _, . . . ,_ 0)<sup>_T_</sup> , so _v_ is in the range space of _Y_ . Choosing _ϵ >_ 0 maximally so that _Y − ϵ vv_<sup>_T_</sup> _⪰_ 0 reduces the rank while changing only the topleft entry, preserving all linear inequalities in _L_ . After rescaling by the top-left entry, the resulting matrix retains the same structure, so the process can be repeated until the rank reaches 1—giving _Y ∈CP_ ( _J_ ) by construction—or _xn_ = 1 after rescaling, which is handled above. 

We are now ready to prove Proposition 4. 

_Proof of Proposition 4._ Given optimal ( _x, X_ ) with diag( _X_ ) = _x_ , assume ( _x, X_ ) is sorted by _x_ without loss of generality. Define (ˆ _x, X_<sup>ˆ</sup> ) by _x_ ˆ := _x_ and _X_<sup>ˆ</sup> _ij_ := min _{xi, xj}_ for all _i, j_ , so that all s-upper and diagonal inequalities are active for (ˆ _x, X_<sup>ˆ</sup> ). Then _Y_ (ˆ _x, X_<sup>ˆ</sup> ) is completely positive with respect to _J_ by Lemma 6 and hence feasible for (2). Moreover, since (ˆ _x, X_<sup>ˆ</sup> ) differs from ( _x, X_ ) only in the off-diagonal entries of _X_<sup>ˆ</sup> such that offdiag( _X_ ) _≤_ offdiag( _X_<sup>ˆ</sup> ), the submodularity of _Q_ implies (ˆ _x, X_<sup>ˆ</sup> ) is optimal for (2) as well. This proves the proposition by Lemma 2. The second case follows directly from Lemma 6. 

### **6.3 Proof of Proposition 5** 

The proof of Proposition 5 relies on the following lemma, which shows that if an s-lower inequality is active, then the corresponding columns of _Y_ ( _x, X_ ) are identical. 

**Lemma 7.** _Let_ ( _x, X_ ) _be feasible for (2). After sorting by x, suppose that, for i < j, the s-lower inequality Xij ≤ xj is active. Then the columns of Y_ ( _x, X_ ) _indexed by i and j are identical._ 

_Proof._ Since _Xij_ = _xj_ and _Xij ≤ xi ≤ xj_ , we have _xi_ = _xj_ = _Xij_ . The 3 _×_ 3 principal 

41

<!-- page 42 -->

submatrix of _Y_ := _Y_ ( _x, X_ ) indexed by 0 _, i, j_ becomes 



Positive semidefiniteness gives _XiiXjj ≥ xi_<sup>2,whilethediagonalinequalitiesgive</sup><sup>_Xii≤xi_</sup> and _Xjj ≤ xi_ . Together, _Xii_ = _Xjj_ = _xi_ . Now let _v_ := _ei − ej ∈_ R<sup>_n_+1</sup> , where _ei_ and _ej_ are standard basis vectors in the index space of _Y_ . Then 



Since _Y ⪰_ 0, this implies _Y v_ = 0, which gives the result. 

_Proof of Proposition 5._ By assumption, after sorting by _x_ , there exists _i < j_ such that the s-lower inequality _Xij ≤ xj_ is active. By Lemma 7, the columns of _Y_ ( _x, X_ ) indexed by _i_ and _j_ are identical. 

Define the ( _n −_ 1)-dimensional data ( _Q,_<sup>ˆ</sup> ˆ _c_ ) by merging indices _i_ and _j_ . In particular, set _Q_ ˆ _ii_ := _Qii_ + _Qjj_ +2 _Qij_ , _Q_ ˆ _ik_ := _Qik_ + _Qjk_ for _k̸_ = _i, j_ , and other entries of _Q_ ˆ unchanged. Also set _c_ ˆ _i_ := _ci_ + _cj_ , while keeping other entries of _c_ ˆ unchanged. Then delete index _j_ throughout. Since the off-diagonal entries of _Q_ are nonpositive, ( _Q,_<sup>ˆ</sup> ˆ _c_ ) is submodular. Let (ˆ _x, X_<sup>ˆ</sup> ) denote the reduced pair obtained from ( _x, X_ ) by deleting index _j_ . Then (ˆ _x, X_<sup>ˆ</sup> ) is feasible for the ( _n −_ 1)-dimensional SDP relaxation with data ( _Q,_<sup>ˆ</sup> ˆ _c_ ). In particular, _Y_ (ˆ _x, X_<sup>ˆ</sup> ) is a principal submatrix of _Y_ ( _x, X_ ) _⪰_ 0, and _X_<sup>ˆ</sup> _≤ xe_ ˆ<sup>_T_</sup> is inherited from _X ≤ xe_<sup>_T_</sup> , where abusing notation _e_ is the vector of all ones of the appropriate size in each case. 

Let _ρn_ and _ρn−_ 1 denote the optimal SDP values in dimensions _n_ and _n −_ 1 for data ( _Q, c_ ) and ( _Q,_<sup>ˆ</sup> ˆ _c_ ), respectively. Also let _vn_ and _vn−_ 1 denote the corresponding optimal values of the underlying nonconvex QPs. The duplicate structure ensures _Q_<sup>ˆ</sup> _•X_<sup>ˆ</sup> +ˆ _c_<sup>_T_</sup> _x_ ˆ = _Q•X_ + _c_<sup>_T_</sup> _x_ = _ρn_ , so _ρn−_ 1 _≤ ρn_ . Since the reduced QP is equivalent to minimizing _x_<sup>_T_</sup> _Qx_ + _c_<sup>_T_</sup> _x_ over [0 _,_ 1]<sup>_n_</sup> with _xi_ = _xj_ , we have _vn−_ 1 _≥ vn_ . By the induction hypothesis, _ρn−_ 1 = _vn−_ 1. Therefore, 



and all inequalities are equalities. In particular, _ρn_ = _vn_ , so the SDP relaxation is tight. 

42

<!-- page 43 -->

### **6.4 Verification of the counterexample** 

This section verifies Example 4 for the instance (3). Throughout, all arithmetic is exact and carried out over the rational numbers, except where a floating-point solver is used. 

**Proposition 12.** _For the data_ ( _Q, c_ ) _of (3), problem (1) has optimal value_ 0 _, attained uniquely at x_ = 0 _, while the relaxation (2) has optimal value at most −_ 109 _/_ 1024 _. In particular, the relaxation gap is positive._ 

_Proof._ Every global minimizer of (1) is a KKT point, and every KKT point has an activeset pattern assigning each variable to _{_ 0 _}_ , _{_ 1 _}_ , or the open interval (0 _,_ 1). Enumerating all 3<sup>4</sup> = 81 patterns and solving each stationarity system over the rationals is therefore exhaustive. Four of the 81 reduced Hessians are singular, but in each of those cases the stationarity system is inconsistent, so no face carries a degenerate set of stationary points.<sup>4</sup> The minimum over all KKT points equals 0 and is attained only at _x_ = 0. 

For the relaxation it suffices to exhibit a single feasible point of negative objective value. Take 



All sixteen inequalities _X_<sup>¯</sup> _ij ≤ x_ ¯ _i_ hold, and the leading principal minors of _Y_ (¯ _x, X_<sup>¯</sup> ) are all strictly positive. Hence _Y_ (¯ _x, X_<sup>¯</sup> ) _≻_ 0 by Sylvester’s criterion, and (¯ _x, X_<sup>¯</sup> ) is feasible for (2). Its objective value is exactly _c_<sup>_T_</sup> _x_ ¯ + _Q • X_<sup>¯</sup> = _−_ 109 _/_ 1024. 

Solving (2) numerically with Mosek [MOSEK ApS, 2024] gives an optimal value of approximately _−_ 0 _._ 1220566, and the computed optimal solution satisfies rank( _Y_ ( _x, X_ )) = 3. Its vector _x_ is already increasing, so no sorting is required, and exactly seven of the sixteen inequalities _Xij ≤ xi_ are active: the first and last diagonal inequalities, and five of the six s-upper inequalities, the pair (1 _,_ 4) being the only slack one. In the notation of Section 2, 



and the counting bound of Lemma 1 is comfortably satisfied, since _r_ ( _r_ +1) = 12 _≤_ 2( _a_ +1) = 16. This configuration lies outside the hypotheses of every proposition used in the proof of Theorem 1, and it is precisely the rank-3 configuration with partial activity anticipated in Remark 1. 

> 4Had such a set existed, it would have been harmless: on an affine set of stationary points _f_ is constant, since a null direction _v_ of the reduced Hessian satisfies both _∇f · v_ = 0 and _v_<sup>_T_</sup> _Qv_ = 0. 

43

<!-- page 44 -->

It is natural to ask whether the gap can be closed by strengthening (2). For 1 _≤ i < j < k ≤ n_ the triangle inequalities 



are valid for the Boolean quadric polytope [Padberg, 1989], and hence valid on _CP_ ( _J_ ) as well; see Burer and Letchford [2009], extending Yajima and Fujie [1998]. Table 6 reports the optimal value of (2) strengthened successively by the full RLT inequalities and by all sixteen triangle inequalities available at _n_ = 4. 

|Relaxa|tion||Optimal value|
|---|---|---|---|
|PSD +|RLT upper|bounds, i.e. (2)|_−_0_._1220566|
|PSD +|full RLT||_−_0_._1220566|
|PSD +|full RLT +|triangle inequalities|_−_0_._0001432|



Table 6: Optimal values of successively stronger relaxations for the instance (3). The true optimal value of (1) is 0. The triangle inequalities remove more than 99 _._ 9% of the gap but do not close it. 

We see that the gap is not an artifact of having discarded the RLT lower bounds in (2); the point (¯ _x, X_<sup>¯</sup> ) of Proposition 12 satisfies the lower bounds _Xij ≥_ 0 and _Xij ≥ xi_ + _xj −_ 1 as well, so the full SDP-RLT relaxation of Proposition 2 attains the same value. In addition, the triangle inequalities remove most, but not all, of the gap. This surviving gap deserves an exact certificate. Mixing the computed optimum with the strictly feasible point _x_ = _e/_ 2, _X_ = 4<sup><u>1</u></sup><sup>_eeT_+</sup><sup><u>1</u></sup> 8<sup>_I_androundingtodenominator108yieldsarationalpointsatisfying,exactly,</sup> the semidefiniteness condition, all sixteen RLT inequalities in both directions, and all sixteen triangle inequalities, with objective value 



Since the optimal value of (1) is 0 by Proposition 12, the relaxation strengthened by the full RLT and triangle inequalities retains a positive gap on this instance. 

Figure 4 depicts this instance in a two-dimensional projection that makes both the size of the gap and the effect of the triangle inequalities visible at once. Rather than fixing marginals as in Figure 1, it projects the full bodies onto the two affine functionals 



44

<!-- page 45 -->

the second of which is the slack of one of the two violated triangle inequalities. Both are affine, so the projection is linear and the inclusion _CP_ ( _J_ ) _⊆L_ is preserved in the image. The horizontal dimension is then self-interpreting: the leftmost point of each shadow is the optimal value of the corresponding problem, so the horizontal offset between the two tips is exactly the relaxation gap. Vertically, the exact hull lies entirely above the line _g_ = 0, since the triangle inequality is valid on _CP_ ( _J_ ), whereas the relaxation protrudes below it. 



Figure 4: The instance (3) projected onto (objective value, triangle-inequality slack). Adding the triangle inequalities cuts the body at _g_ = 0 and removes more than 99 _._ 9% of the gap, but not all of it. Inset (magnified roughly 1000 _×_ ): the strengthened relaxation still reaches _−_ 1 _._ 43 _×_ 10<sup>_−_4</sup> , whereas the exact hull stops at 0. 

## **7 Conclusions** 

We now return to the complexity landscape summarized in Table 1 of the Introduction, characterizing the complexity of minimizing a general quadratic function _f_ ( _x_ ) := _x_<sup>_T_</sup> _Qx_ + _c_<sup>_T_</sup> _x_ over the sets _{_ 0 _,_ 1 _}_<sup>_n_</sup> and [0 _,_ 1]<sup>_n_</sup> . In particular, the polynomial-time solvable submodular case over _{_ 0 _,_ 1 _}_<sup>_n_</sup> is well-known as discussed in the Introduction, while the complexity over [0 _,_ 1]<sup>_n_</sup> has not been fully established. Two special cases where polynomial time solvability is known over [0 _,_ 1]<sup>_n_</sup> is when additional restrictions are imposed on the signs of the diagonal entries of _Q_ 

45

<!-- page 46 -->

or the entries of _c_ . This paper adds to this landscape by establishing new tractability for the submodular case over [0 _,_ 1]<sup>_n_</sup> when _n ≤_ 3 by removing these additional restrictions. Example 4 delimits that contribution precisely. The relaxation (2) is not tight for _n ≥_ 4, and the gap it exhibits is closed neither by the RLT lower bounds nor by the triangle inequalities. What fails at _n ≥_ 4 is therefore this particular semidefinite certificate, not necessarily tractability itself. The complexity of minimizing a submodular quadratic over [0 _,_ 1]<sup>_n_</sup> for _n ≥_ 4 remains open, and settling it will require either a different certificate or a hardness reduction. The experiments of Section 5.1 indicate that instances exhibiting a gap are highly non-generic, so the relaxation continues to perform well in practice even though it is not tight in general. 

Finally, it is natural to ask whether sparsity in _Q_ can be exploited to simplify the relaxation (2). Since the entry _Xij_ enters the objective only through _Qij_ , the RLT upper bound _Xij ≤_ min _{xi, xj}_ is intuitively unnecessary whenever _Qij_ = 0. When _Q_ is block separable, this holds exactly: the problem decomposes across blocks, and only the within-block bounds are needed. For general sparse _Q_ , our experiments indicate that dropping the bounds associated with zero entries of _Q_ preserves the optimal value in the large majority of instances, though not always. A precise characterization of when such bounds are redundant—and hence of the smallest sufficient set of RLT inequalities—is a promising direction for future work. 

### **Acknowledgements** 

We thank Shaoning Han for pointing out an error in an earlier version of this paper. 

## **References** 

- K. M. Anstreicher and S. Burer. Computable representations for convex hulls of lowdimensional quadratic forms. _Mathematical Programming (series B)_ , 124:33–43, 2010. 

- B. Axelrod, Y. P. Liu, and A. Sidford. Near-optimal approximate discrete and continuous submodular function minimization. In _Proceedings of the Fourteenth Annual SIAM Symposium on Discrete Algorithms (SODA)_ , pages 837–853, 2020. 

- F. Bach. Submodular functions: from discrete to continuous domains. _Mathematical Programming_ , 175(1):419–459, 2019. 

- D. Bertsimas and I. Popescu. Optimal inequalities in probability theory: A convex optimization approach. _SIAM Journal on Optimization_ , 15(3):780–804, 2005. 

46

<!-- page 47 -->

- A. Bian, K. Levy, A. Krause, and J. M. Buhmann. Continuous dr-submodular maximization: Structure and algorithms. In _Proceedings of the 31st International Conference on Neural Information Processing Systems_ , volume 30, pages 486–496, 2017. 

- J. Bilmes. Submodularity in machine learning and artificial intelligence, 2022. URL `https: //arxiv.org/abs/2202.00132` . 

- J. Bunton and P. Tabuada. Joint continuous and discrete model selection via submodularity. _Journal of Machine Learning Research_ , 23(329):1–42, 2022. 

- S. Burer. On the copositive representation of binary and continuous nonconvex quadratic programs. _Mathematical Programming_ , 120:479–495, 2009. 

- S. Burer. _Copositive Programming_ , pages 201–218. Springer US, New York, NY, 2012. ISBN 978-1-4614-0769-0. doi: 10.1007/978-1-4614-0769-0_8. URL `https://doi.org/ 10.1007/978-1-4614-0769-0_8` . 

- S. Burer and A. N. Letchford. On nonconvex quadratic programming with box constraints. _SIAM Journal on Optimization_ , 20(2):1073–1089, 2009. doi: 10.1137/080729529. 

- E. Delage and Y. Ye. Distributionally robust optimization under moment uncertainty with application to data-driven problems. _Operations Research_ , 58(3):595–612, 2010. 

- P. Dickinson. _The Copositive Cone, the Completely Positive Cone and their Generalisations_ . PhD thesis, University of Groningen, 2013. 

- G. Gallego and H. Topaloglu. _Revenue management and pricing analytics_ , volume 279 of _International Series in Operations Research and Management Science_ . Springer, 2019. 

- M. R. Garey and D. S. Johnson. _Computers and Intractability: A Guide to the Theory of NP-Completeness_ . Freeman, San Francisco, 1979. 

- Gurobi Optimization, LLC. _Gurobi Optimizer Reference Manual_ , 2024. URL `https://www. gurobi.com` . 

- N. Higham. Computing the nearest correlation matrix—a problem from finance. _IMA Journal of Numerical Analysis_ , 22(3):329–343, 2002. 

- R. Horst, P. M. Pardalos, and N. V. Thoai. _Introduction to global optimization_ , volume 48 of _Nonconvex Optimization and its Applications_ . Kluwer Academic Publishers, Dordrecht, second edition, 2000. 

- O. Hössjer and A. Sjölander. Sharp lower and upper bounds for the covariance of bounded random variables. _Statistics and Probability Letters_ , 182, 2022. 

- S. Ito and R. Fujimaki. Large-scale price optimization via network flow. In D. Lee, M. Sugiyama, U. Luxburg, I. Guyon, and R. Garnett, editors, _Advances in Neural Information Processing Systems_ , volume 29. Curran Associates, Inc., 2016. URL `https://proceedings.neurips.cc/paper_files/paper/2016/file/ cb79f8fa58b91d3af6c9c991f63962d3-Paper.pdf` . 

47

<!-- page 48 -->

- S. Karlin and K. Studden. _Tchebycheff systems: With Applications in Analysis and Statistics_ . Interscience Publisher, 1966. 

- S. Kim and M. Kojima. Exact solutions of some nonconvex quadratic optimization problems via SDP and SOCP relaxations. _Computational Optimization and Applications_ , 26(2): 143–154, 2003. 

- M. K. Kozlov, S. P. Tarasov, and L. G. Khachiyan. The polynomial solvability of convex quadratic programming. _USSR Computational Mathematics and Mathematical Physics_ , 20(5):223–228, 1980. 

- A. Krause, H. B. McMahan, C. Guestrin, and A. Gupta. Robust submodular observation selection. _Journal of Machine Learning Research_ , 9(93):2761–2801, 2008. 

- D. Kuhn, S. Shafiee, and W. Wiesemann. Distributionally robust optimization. _Acta Numerica_ , 2024. 

- M. Laurent. Sums of squares, moment matrices and optimization over polynomials. _Emerging applications of algebraic geometry_ , pages 157–270, 2009. 

- L. Lovász. Submodular functions and convexity. _Mathematical Programming The State of the Art: Bonn 1982_ , pages 235–257, 1983. 

- G. P. McCormick. Computability of global solutions to factorable nonconvex programs. I. Convex underestimating problems. _Math. Programming_ , 10(2):147–175, 1976. 

MOSEK ApS. _MOSEK Optimization Toolbox_ , 2024. URL `https://www.mosek.com` . 

- J. Neyman. On the two different aspects of the representative method: The method of stratified sampling and the method of purposive selection. _Journal of the Royal Statistical Society_ , 97(4):585–625, 1934. 

- M. Padberg. The boolean quadric polytope: Some characteristics, facets and relatives. _Mathematical Programming_ , 45:139–172, 1989. 

- G. Pataki. On the rank of extreme matrices in semidefinite programs and the multiplicity of optimal eigenvalues. _Math. Oper. Res._ , 23:339–358, 1998. 

- I. Pitowsky. Correlation polytopes: Their geometry and complexity. _Mathematical Programming_ , 50:395–414, 1991. 

- Y. Qiu and E. A. Yıldırım. On exact and inexact RLT and SDP-RLT relaxations of quadratic programs with box constraints. _Journal of Global Optimization_ , 90(2):293–322, 2024. 

- R. T. Rockafellar and S. Uryasev. Optimization of conditional value-at-risk. _Journal of Risk_ , 2:21–42, 2000. 

- K. Schmudgen. _The Moment Problem_ . Graduate Texts in Mathematics (GTM, volume 277). Springer, 2017. 

48

<!-- page 49 -->

- D. Spielman. Algorithms, graph theory, and linear equations in laplacian matrices. In _Proceedings of the International Congress of Mathematicians_ , 2010. 

- K. S. Srikantan. A problem in optimum allocation. _Operations Research_ , 11(2):265–273, 1963. doi: 10.1287/opre.11.2.265. 

- M. Staib and S. Jegelka. Robust budget allocation via continuous submodular functions. In _Proceedings of the 34th International Conference on Machine Learning_ , volume 70, pages 3230–3240, 2017. 

- X. Wang, Y.-M. Pun, and A. M.-C. So. Distributionally robust graph learning from smooth signals under moment uncertainty. _IEEE Transactions on Signal Processing_ , 70:6216–6231, 2022. 

- W. Wiesemann, D. Kuhn, and M. Sim. Distributionally robust convex optimization. _Operations Research_ , 62(6):1358–1376, 2014. 

- Y. Yajima and T. Fujie. A polyhedral approach for nonconvex quadratic programming problems with box constraints. _Journal of Global Optimization_ , 13(2):151–170, 1998. doi: 10.1023/A:1008230200679. 

- Q. Yu and S. Küçükyavuz. On constrained mixed-integer dr-submodular minimization. _Mathematics of Operations Research_ , 50(2):871–909, 2025. 

- M. Zhang, L. Chen, H. Hassani, and A. Karbasi. Online continuous submodular maximization: From full-information to bandit feedback. In _33rd Conference on Neural Information Processing Systems_ , volume 32, 2019. 

- S. Zhang. Quadratic maximization and semidefinite relaxation. _Mathematical Programming_ , 87(3):453–465, 2000. doi: 10.1007/s101070050006. 

49
