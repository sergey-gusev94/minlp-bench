<!-- page 1 -->

Treewidth and the complexity of box-constrained quadratic programs 

Alberto Del Pia<sup>∗</sup> Aida Khajavirad<sup>†</sup> 

#### **Abstract** 

We consider the problem of minimizing a sparse quadratic function over the unit hypercube. In binary quadratic programming, treewidth of the interaction graph is a central parameter for tractability: bounded treewidth yields polynomial-time solvability. Motivated by this fact, we investigate whether treewidth plays a similar role when the binary domain is replaced by the unit hypercube. We show that the situation is strikingly different. If the interaction graph is a forest, we give a strongly polynomial-time algorithm based on dynamic programming and a structural analysis of the resulting univariate value functions, which are shown to be concave and piecewise quadratic with linearly many pieces. However, the problem becomes strongly _NP_ -hard already when the interaction graph has treewidth two. We then identify substantially more general polynomial-time solvable classes whose interaction graphs may have unbounded treewidth. Our approach exploits the fact that there exists an optimal solution in which every variable with a nonpositive coefficient for its square term is binary-valued, thereby separating the problem into a combinatorial part and a genuinely continuous part. We show that tractability can be recovered by controlling the complexity of these two parts and their interaction, rather than the treewidth of the entire interaction graph. 

_Keywords:_ box-constrained quadratic programming, sparsity, treewidth, dynamic programming, polynomial-time algorithm. 

# **1 Introduction** 

We consider a box-constrained quadratic program: 



where _c ∈_ Q<sup>_n_</sup> and _Q_ = ( _qij_ ) _∈_ Q<sup>_n×n_</sup> is a symmetric matrix. It is well known that Problem (QP) is _NP_ -hard in general, as it contains the maximum cut problem as a special case [21]. In this paper, we are interested in obtaining sufficient conditions under which Problem (QP) can be solved in polynomial time. Throughout this paper, we consider the standard Turing bit model as our model of computation. If the number of variables is fixed, then the problem can be solved in strongly polynomial time using a simple face enumeration argument [40, 10]. If _Q_ is positive semidefinite, then Problem (QP) is a convex optimization problem, and can be solved in polynomial time using the ellipsoid method [39]. If _Q_ is positive semidefinite and tridiagonal, Pang and Han [31] give a 

> ∗Department of Industrial and Systems Engineering & Wisconsin Institute for Discovery, University of WisconsinMadison. E-mail: `delpia@wisc.edu` . 

> †Department of Industrial and Systems Engineering, Lehigh University. E-mail: `aida@lehigh.edu` . 

1

<!-- page 2 -->

strongly polynomial algorithm for Problem (QP). In [20], the authors prove that Problem (QP) can be solved in polynomial time if the rank of _Q_ is fixed. If _qii ≤_ 0 for some _i ∈_ [ _n_ ] := _{_ 1 _, . . . , n}_ , then it can be checked that there exists an optimal solution _x_<sup>_∗_</sup> of Problem (QP) at which _x_<sup>_∗_</sup> _i_<sup>_∈{_0</sup><sup>_,_1</sup><sup>_}_.</sup> It then follows that if _qii ≤_ 0 for all _i ∈_ [ _n_ ], to find an optimal solution of Problem (QP), we can solve the _binary quadratic program_ : min _x_<sup>_⊤_</sup> _Qx_ + _c_<sup>_⊤_</sup> _x_ (BQP) s _._ t _. x ∈{_ 0 _,_ 1 _}_<sup>_n_</sup> _._ 

Problem (BQP) has been extensively studied by the discrete optimization community [30, 8, 4]. If the objective function is submodular, i.e., _qij ≤_ 0 for all 1 _≤ i < j ≤ n_ , then Problem (BQP) can be solved in strongly polynomial time [36]. An important line of research exploits the sparsity of the objective function of Problem (BQP) to obtain sufficient conditions for its polynomial-time solvability. To this end, we define, for Problem (QP) or Problem (BQP), the _interaction graph_ as the graph _G_ = ( _V, E_ ) with vertex set _V_ := [ _n_ ], containing one vertex _i_ for each variable _xi_ , and with edge set _E_ , where two distinct vertices _i_ and _j_ are adjacent if and only if _qij̸_ = 0. The most general result in this literature states that if the graph _G_ has bounded treewidth, then Problem (BQP) can be solved in strongly polynomial time [8]. In fact, the results of [5, 11] imply that bounded treewidth is essentially a necessary and sufficient condition for polynomial-time solvability of Problem (BQP). See [7, 28, 32, 9] for additional classes of polynomial-time solvable binary quadratic programs. 

These results naturally raise the question of whether treewidth plays a similar role when the binary domain is replaced by the unit hypercube. Our goal is therefore to understand _the relationship between the treewidth of the interaction graph and the computational complexity of sparse box-constrained quadratic programs_ . The work most closely related to ours is Khajavirad [22], who studies polynomial-time solvability of sparse polynomial optimization problems over the unit hypercube. Specializing to quadratic objectives, the paper observes that variables with nonpositive diagonal quadratic coefficients can be restricted to binary values at optimality, and exploits this structure to separate the problem into a discrete part and a collection of continuous components. The continuous components are eliminated individually under a condition controlling their degree of nonconvexity, yielding a structured binary quadratic optimization problem. Polynomial-time solvability is then obtained under suitable bounds on the treewidth of the resulting interaction graph. In this paper, we substantially extend this result. See [24, 37, 33, 12, 23] for sufficient conditions under which certain semidefinite programming relaxations of Problem (QP) are tight; namely, the optimal value of the relaxation coincides with that of the original problem. 

Our main contributions can be summarized as follows. 

- ( _i_ ) We prove that Problem (QP) can be solved in strongly polynomial time if its interaction graph has treewidth at most one, that is, if it is a forest. Our algorithm is based on dynamic programming over the forest and a structural analysis of the resulting univariate value functions, which are shown to be concave and piecewise quadratic with linearly many pieces. The resulting algorithm performs _O_ ( _n_<sup>2</sup> ) arithmetic operations and comparisons (see Theorem 1). 

- ( _ii_ ) We prove that the above tractability result is essentially sharp with respect to treewidth: Problem (QP) is strongly _NP_ -hard when the interaction graph has treewidth two. The hardness result holds even when all coefficients are integral and uniformly bounded, namely _∥Q∥_ max _≤_ 5 and _∥c∥∞ ≤_ 4 (see Theorem 3). 

- ( _iii_ ) We obtain more general sufficient conditions for polynomial-time solvability of Problem (QP) that apply to interaction graphs of potentially unbounded treewidth. We first exploit the fact that there exists an optimal solution in which every variable with a nonpositive diagonal 

2

<!-- page 3 -->

quadratic coefficient is binary-valued, thereby separating the problem into a combinatorial part and a continuous part. We then derive tractability conditions based on the complexity of the connected components induced by these two parts and on the structure of their interaction (see Theorem 4 and Theorem 6). 

Our results reveal a sharp transition in the role of treewidth for box-constrained quadratic programs: if the interaction graph is a forest, the problem is strongly polynomial-time solvable, while strong _NP_ -hardness already arises at treewidth two. This contrasts with binary quadratic programming, which is polynomial-time solvable on graphs of bounded treewidth. This difference can be attributed to the genuinely continuous part of the problem: variables with nonpositive square coefficients can be chosen binary at optimality, whereas variables with positive square coefficients cannot, in general, be reduced in this way. This simple observation separates the problem into a combinatorial part and a genuinely continuous part. Our results then show that tractability can be recovered by controlling the complexity of these two parts and their interaction, rather than the treewidth of the entire graph. Perhaps surprisingly, our results indicate that, at treewidth two, enlarging the feasible set from _{_ 0 _,_ 1 _}_<sup>_n_</sup> to [0 _,_ 1]<sup>_n_</sup> while keeping the same quadratic objective function can turn a polynomial-time solvable problem into a strongly _NP_ -hard one. 

It is important to note that all of the results in this paper extend directly to the mixed-binary setting; that is, the problem of minimizing a quadratic function over _xi ∈_ [0 _,_ 1] for all _i ∈ I_ 1 and _xi ∈{_ 0 _,_ 1 _}_ for all _i ∈ I_ 2, where _I_ 1 and _I_ 2 partition [ _n_ ]. Indeed, consider a binary variable _xi_ for some _i ∈ I_ 2. Replace _qiix_<sup>2</sup> _i_<sup>+</sup><sup>_cixi_intheobjectivefunctionby(</sup><sup>_qii_+</sup><sup>_ci_+ 1)</sup><sup>_xi −x_2</sup> _i_<sup>,andrelax</sup> _xi ∈{_ 0 _,_ 1 _}_ to _xi ∈_ [0 _,_ 1]. Apply this transformation successively to all binary variables. It can be checked that the set of optimal solutions of the original mixed-binary problem coincides with that of the box-constrained quadratic program. The key to this transformation is that since we only modify diagonal and linear coefficients, the interaction graph remains unchanged. 

**Organization.** The remainder of the paper is structured as follows. In Section 2 we present a strongly polynomial-time algorithm for box-constrained quadratic programs whose interaction graph is a forest. In Section 3, we show that if the treewidth of the interaction graph is two, then Problem (QP) is strongly _NP_ -hard, in general. In Section 4 we obtain sufficient conditions for polynomial-time solvability of box-constrained quadratic programs whose interaction graphs may have unbounded treewidth. 

**Notation.** Throughout the paper, we make use of the following notation. For two subsets _S, S_<sup>_′_</sup> _⊆_ [ _n_ ], we denote by _QS,S′_ the submatrix of _Q_ with rows indexed by _S_ and columns indexed by _S_<sup>_′_</sup> , and we abbreviate _QS_ := _QS,S_ for the principal submatrix of _Q_ indexed by _S_ . In particular, for _i ∈_ [ _n_ ], the vector _QS,i_ is the column of _Q_ indexed by _i_ , restricted to the rows in _S_ . For _S ⊆_ [ _n_ ], we denote by _cS_ and _xS_ the restriction of _c_ and _x_ , respectively, to the coordinates in _S_ . Given a graph _G_ = ( _V, E_ ) and _S ⊆ V_ , we denote by _GS_ the subgraph of _G_ induced by _S_ . We denote by _⟨·⟩_ the _lengths_ (also known as encoding lengths or sizes) of rational numbers, vectors and matrices, as defined in [19, 35]; the _input length_ of Problem (QP) is _L_ := _⟨Q⟩_ + _⟨c⟩_ . Throughout the paper, log denotes the base-2 logarithm. 

# **2 Treewidth one: A strongly polynomial-time algorithm** 

In this section, we focus on the case where the interaction graph _G_ of Problem (QP) has treewidth at most one, that is, _G_ is a forest, and we present a strongly polynomial-time algorithm for it. Recall that an algorithm is _strongly polynomial_ when the number of arithmetic operations and comparisons 

3

<!-- page 4 -->

that it performs is bounded by a polynomial in the number of input numbers, independently of their values, and every intermediate number has length polynomial in the input length. 

**Theorem 1.** _Assume that the interaction graph G is a forest. Then an optimal solution of Problem_ (QP) _can be found by a strongly polynomial algorithm that performs O_ ( _n_<sup>2</sup> ) _arithmetic operations and comparisons._ 

Theorem 1 is proved by a leaf-to-root dynamic programming algorithm whose univariate value functions are concave and piecewise quadratic, with a number of arcs that adds, rather than multiplies, at vertices with several children. The algorithm performs only arithmetic operations (+ _, −, ×, ÷_ ) and comparisons on rational numbers; throughout this section, an _operation_ is one of these. The value functions are described by rational numbers and by algebraic numbers of degree at most two over Q, which are in general irrational and are represented exactly as _τ_ 0 + _τ_ 1 _√D_ with rational _τ_ 0 _, τ_ 1 _, D_ ; auxiliary numbers of degree at most four, represented by nested square roots, arise while a single value function is computed and are discarded afterwards. No root is ever extracted: comparing any two of these numbers takes _O_ (1) operations. 

We denote by _f_ ( _x_ ) the objective function of Problem (QP). Problem (QP) decomposes on the connected components _V_ 1 _, . . . , Vk_ of _G_ , and since _G_ is a forest, each resulting subproblem is an instance of Problem (QP) whose interaction graph is a tree. As these components can be identified with _O_ ( _n_<sup>2</sup> ) operations and<sup>�</sup><sup>_k_</sup> _i_ =1<sup>_|Vi|_2</sup><sup>_≤n_2,itsufficestoproveTheorem1when</sup><sup>_G_isatree.</sup> Henceforth, we assume that _G_ is a tree, and we write _T_ = ( _V, E_ ) := _G_ . 

The rest of this section is organized as follows. Section 2.1 sets up the dynamic program; Section 2.2 is a self-contained study of convex envelopes of piecewise quadratic functions with concave kinks; Section 2.3 proves that the value functions are piecewise quadratic with a linear number of arcs, whose coefficients are rationals of polynomial length; Section 2.4 shows how to compute them exactly and proves Theorem 1. Section 2.5 relates our approach to the literature, and in particular compares it with that of [1]. Finally, Section 2.6 shows that a similar tractability result does not hold for higher degree polynomials; namely, minimizing a quartic over the unit hypercube is strongly _NP_ -hard even when the interaction graph is a path. 

## **2.1 Value functions and the dynamic program** 

Root _T_ at an arbitrary vertex _r_ ; for _v̸_ = _r_ , write _p_ ( _v_ ) for the _parent_ of _v_ , write ch( _v_ ) := _{u ∈ V_ : _p_ ( _u_ ) = _v}_ for the set of _children_ of _v_ , and write _Tv_ for the vertex set of the subtree rooted at _v_ . The _depth_ of _u_ is the number of edges on the path from _u_ to _r_ , and the _height_ of _v_ is the largest number of edges on a path from _v_ to a vertex of _Tv_ . Separate _f_ along the tree: 



We abbreviate _sv_ := 2 _qp_ ( _v_ ) _v_ for _v̸_ = _r_ , which is nonzero since _{p_ ( _v_ ) _, v}_ is an edge of _G_ , and set _sr_ := 0. For _v ∈ V_ let _ev ∈_ R<sup>_Tv_</sup> be the _v_ -th unit vector, and define 



Then _Fv_ ( _·_ ; _t_ ) is the objective of the subproblem on the subtree rooted at _v_ , with the parent variable set to _t_ , and _Fr_ ( _y_ ; 0) = _f_ ( _y_ ). Since the sets _Tj_ , _j ∈_ ch( _v_ ), partition _Tv \ {v}_ , and the edges of _T_ between _v_ and _Tv \ {v}_ are the edges _{v, j}_ , _j ∈_ ch( _v_ ), we have 



4

<!-- page 5 -->

We define two families of univariate functions, by induction on the height of _v_ : the _value function µv_ , one for each _v̸_ = _r_ , and an auxiliary function _φv_ , one for each _v ∈ V_ , given by 



The functions _φv_ are defined on all of R, but only their restriction to [0 _,_ 1] enters (3). 

We will need some terminology for univariate functions. We call a continuous function _g_ : _I →_ R on an interval _I ⊆_ R (possibly unbounded) _piecewise quadratic_ (pw-quadratic) if _I_ splits into finitely many nondegenerate intervals ( _arcs_ ), each closed in _I_ and possibly unbounded, on each of which _g_ is a polynomial of degree _≤_ 2; the shared arc endpoints interior to _I_ are _breakpoints_ . We always take the arcs to be maximal, so that no two consecutive ones carry the same polynomial; the breakpoints are then exactly the points of _I_ at which _g_ fails to be a polynomial of degree _≤_ 2 on a neighborhood, and the decomposition into arcs is unique. A breakpoint _x_ is a _kink_ if _g_<sup>_′_</sup> ( _x_<sup>_−_</sup> ) _̸_ = _g_<sup>_′_</sup> ( _x_<sup>+</sup> ); a kink is _concave_ if _g_<sup>_′_</sup> ( _x_<sup>_−_</sup> ) _> g_<sup>_′_</sup> ( _x_<sup>+</sup> ). An arc is _strictly convex_ , _affine_ , or _strictly concave_ according to the sign of its quadratic coefficient. 

We first record a standard fact about concave functions; see Theorems 10.1 and 24.1 in [34], applied to _−g_ . 

**Lemma 1.** _A concave function g_ : R _→_ R _is continuous, has one-sided derivatives everywhere, and satisfies g_<sup>_′_</sup> ( _x_<sup>_−_</sup> ) _≥ g_<sup>_′_</sup> ( _x_<sup>+</sup> ) _for every x._ 

**Lemma 2.** _For every v ∈ V , the function φv of_ (3) _is continuous on_ R _. For every v̸_ = _r and every t ∈_ R _, the minimum in_ (3) _is attained, and µv_ : R _→_ R _is concave._ 

_Proof._ Induction on the height of _v_ . Let _v ∈ V_ and assume the lemma for all _j ∈_ ch( _v_ ), a vacuous assumption if _v_ is a leaf. Each _µj_ is then continuous by Lemma 1, hence so is _φv_ , and the minimum in (3) is attained by compactness of [0 _,_ 1]. Moreover, _µv_ is the pointwise minimum of the affine functions _t �→ φv_ ( _x_ ) + _svtx_ , _x ∈_ [0 _,_ 1], and it is finite, hence concave. 

The next lemma justifies the recursion (3). 

**Lemma 3.** _For every v̸_ = _r and every t ∈_ R _,_ 



_and_ min _x∈_ [0 _,_ 1] _n f_ = min _x∈_ [0 _,_ 1] _φr_ ( _x_ ) _._ 

_Proof._ Induction on the height of _v_ . By (2), minimizing _Fv_ ( _y_ ; _t_ ) over _y ∈_ [0 _,_ 1]<sup>_Tv_</sup> amounts to fixing _yv_ = _x ∈_ [0 _,_ 1] and minimizing each _Fj_ ( _·_ ; _x_ ) over [0 _,_ 1]<sup>_Tj_</sup> separately, the blocks _Tj_ , _j ∈_ ch( _v_ ), being disjoint; by the inductive hypothesis the _j_ -th of these minima is _µj_ ( _x_ ), so that the whole minimum equals min _x∈_ [0 _,_ 1][ _φv_ ( _x_ ) + _svtx_ ] = _µv_ ( _t_ ) by (3). The root identity is this computation for _v_ = _r_ , where _sr_ = 0 and _Fr_ ( _y_ ; 0) = _f_ ( _y_ ). 

## **2.2 The convex envelope of a piecewise quadratic function with concave kinks** 

This subsection is self-contained univariate convex analysis, with no reference to the tree: the results below concern the class _Q_ of pw-quadratic functions _φ_ : [0 _,_ 1] _→_ R all of whose kinks are concave, and the symbols _φ_ and _µ_ no longer refer to the specific _φv_ and _µv_ of (3). 

We recall that the _convex envelope_ env _φ_ of a continuous function _φ_ : [0 _,_ 1] _→_ R is the greatest convex function _≤ φ_ on [0 _,_ 1], and we say that _x_ 0 _∈_ [0 _,_ 1] is a _contact point_ of _φ_ if (env _φ_ )( _x_ 0) = 

5

<!-- page 6 -->

_φ_ ( _x_ 0); the set of all contact points is the _contact set_ of _φ_ . The _conjugate_ of a continuous function _g_ : [0 _,_ 1] _→_ R is _g_<sup>_∗_</sup> ( _σ_ ) := max _x∈_ [0 _,_ 1] � _σx − g_ ( _x_ )�, _σ ∈_ R, which is the Fenchel conjugate of _g_ extended by + _∞_ outside [0 _,_ 1]. These notions, and all the results of this subsection, hold verbatim on an arbitrary compact interval [ _λ, ρ_ ] with _λ < ρ_ : the affine bijection _x_ = _λ_ + ( _ρ − λ_ )ˆ _x_ onto [0 _,_ 1] preserves convexity, arcs, kinks and their concavity. 

We first collect the basic properties of the convex envelope and describe its contact set with _φ_ ; we then use this description for the function obtained by minimizing _φ_ ( _x_ ) + _stx_ over [0 _,_ 1], which depends on _φ_ only through env _φ_ (Lemma 9). We conclude with two facts used in Section 2.4: where the minimum of a function of _Q_ is attained (Lemma 10), and the replacement of strictly concave arcs by their chords (Lemma 11). 

**Lemma 4.** _Let φ_ : [0 _,_ 1] _→_ R _be continuous and H_ := env _φ. Then H is continuous on_ [0 _,_ 1] _, H_ (0) = _φ_ (0) _, H_ (1) = _φ_ (1) _, and_ 



_On every maximal open interval on which H < φ, H is affine, and H_ = _φ at the endpoints of that interval._ 

_Proof._ Extend _φ_ by + _∞_ outside [0 _,_ 1], so that _H_ is the convex hull of _φ_ in the sense of [34]. By Corollary 17.1.5 in [34], applied with _n_ = 1, _H_ ( _x_ ) is the infimum of _ωφ_ ( _x_ 1) + (1 _− ω_ ) _φ_ ( _x_ 2) over all _ω ∈_ [0 _,_ 1] and _x_ 1 _, x_ 2 _∈_ [0 _,_ 1] with _ωx_ 1 + (1 _− ω_ ) _x_ 2 = _x_ , and the infimum is attained since _φ_ is continuous on the compact interval [0 _,_ 1]; this is (4). Since _φ_ is real-valued and continuous on the compact set [0 _,_ 1], Corollary 17.2.1 in [34] shows that _H_ is a closed proper convex function, and [0 _,_ 1] is a segment, hence a locally simplicial subset of the effective domain of _H_ ; by Theorem 10.2 in [34], _H_ is continuous relative to [0 _,_ 1]. In (4) with _x_ = 0, every point carrying a positive weight equals 0, since 0 is an extreme point of [0 _,_ 1]; hence _H_ (0) = _φ_ (0), and similarly _H_ (1) = _φ_ (1). 

Now let ( _α, β_ ) be a maximal open interval with _H < φ_ , and _x_ 0 _∈_ ( _α, β_ ). Let ( _ω, x_ 1 _, x_ 2) attain the minimum in (4) at _x_ = _x_ 0, labelled so that _x_ 1 _≤ x_ 2; then _ω ∈_ (0 _,_ 1) and _x_ 1 _< x_ 0 _< x_ 2, since otherwise _H_ ( _x_ 0) = _φ_ ( _x_ 0). Let _ℓ_ be the affine function with _ℓ_ ( _xi_ ) = _φ_ ( _xi_ ), _i_ = 1 _,_ 2; then _H_ ( _x_ 0) = _ℓ_ ( _x_ 0). By (4), for every _x ∈_ [ _x_ 1 _, x_ 2], _H_ ( _x_ ) _≤ ℓ_ ( _x_ ) (take the combination of _x_ 1 _, x_ 2 realizing _x_ ), while _ℓ_ ( _x_ 0) = _H_ ( _x_ 0) _≤ ωH_ ( _x_ 1) + (1 _− ω_ ) _H_ ( _x_ 2) _≤ ωφ_ ( _x_ 1) + (1 _− ω_ ) _φ_ ( _x_ 2) = _ℓ_ ( _x_ 0) forces _H_ ( _x_ 1) = _φ_ ( _x_ 1), _H_ ( _x_ 2) = _φ_ ( _x_ 2), and, by the equality case of convexity at the interior point _x_ 0, _H_ = _ℓ_ on [ _x_ 1 _, x_ 2]. In particular _x_ 1 _≤ α_ and _x_ 2 _≥ β_ , as _x_ 1 _, x_ 2 are contact points, so _H_ is affine on [ _α, β_ ]; and _H_ = _φ_ at _α_ and _β_ by the maximality of ( _α, β_ ) and the continuity of _H_ and _φ_ . 

By Lemma 4, for continuous _φ_ the contact set is closed, being the zero set of the continuous function _φ −_ env _φ_ , and its complement in [0 _,_ 1] is an at most countable union of open intervals on each of which env _φ_ is affine; we call the closures of these intervals _bridges_ . If moreover _φ_ is pw-quadratic, we call _contact piece_ any nonempty intersection of a maximal interval of the contact set of _φ_ with an arc of _φ_ ; a contact piece is _degenerate_ if it is a single point. 

**Lemma 5.** _Let λ < ξ < ρ, let g_ : [ _λ, ρ_ ] _→_ R _be continuous, and set H_ 1 := env � _g|_ [ _λ,ξ_ ]� _, H_ 2 := env � _g|_ [ _ξ,ρ_ ]� _and H_ := env( _g_ ) _. Then there exist η ∈_ [ _λ, ξ_ ] _and ζ ∈_ [ _ξ, ρ_ ] _such that H_ = _H_ 1 _on_ [ _λ, η_ ] _, H is affine on_ [ _η, ζ_ ] _, and H_ = _H_ 2 _on_ [ _ζ, ρ_ ] _. Moreover, let w ∈_ ( _λ, ξ_ ] _be such that H_ 1<sup>_′_(</sup><sup>_w−_)</sup><sup>_isfinite,_</sup> _and let ℓ_ 0 _be the line through_ ( _w, H_ 1( _w_ )) _with slope H_ 1<sup>_′_(</sup><sup>_w−_)</sup><sup>_.ThenH_=</sup><sup>_H_1</sup><sup>_on_[</sup><sup>_λ, w_]</sup><sup>_ifandonlyif_</sup> _ℓ_ 0 _≤ g on_ [ _ξ, ρ_ ] _._ 

_Proof._ By Lemma 4 we have _H_ 1( _ξ_ ) = _g_ ( _ξ_ ) = _H_ 2( _ξ_ ), so the function _H_<sup>˜</sup> equal to _H_ 1 on [ _λ, ξ_ ] and to _H_ 2 on [ _ξ, ρ_ ] is well defined and continuous. We claim env _H_<sup>˜</sup> = _H_ . Indeed _H_<sup>˜</sup> _≤ g_ , so env _H_<sup>˜</sup> _≤ H_ ; 

6

<!-- page 7 -->

conversely _H_ is convex with _H ≤ g_ , so its restriction to [ _λ, ξ_ ] is a convex function _≤ g|_ [ _λ,ξ_ ], and therefore _H ≤ H_ 1 there, and similarly _H ≤ H_ 2 on [ _ξ, ρ_ ], that is _H ≤ H_<sup>˜</sup> , so _H ≤_ env _H_<sup>˜</sup> . Apply now Lemma 4 to _H_<sup>˜</sup> : on every maximal open interval on which _H < H_<sup>˜</sup> , the function _H_ is affine and agrees with _H_<sup>˜</sup> at the endpoints. Suppose such a component ( _α_ 1 _, β_ 1) were contained in [ _λ, ξ_ ]. Then _H_ is the chord of _H_ 1 over [ _α_ 1 _, β_ 1], and since _H_ 1 is convex that chord is at least _H_ 1 = _H_<sup>˜</sup> on [ _α_ 1 _, β_ 1], contradicting _H < H_<sup>˜</sup> there. The same argument excludes components contained in [ _ξ, ρ_ ]. Hence every such component contains _ξ_ , so there is at most one; taking [ _η, ζ_ ] to be its closure, or _η_ = _ζ_ = _ξ_ if there is none, proves the first part. 

For the second part, suppose first that _ℓ_ 0 _≤ g_ on [ _ξ, ρ_ ]. By convexity, _ℓ_ 0 _≤ H_ 1 on [ _λ, ξ_ ], and _ℓ_ 0 _≤ H_ 2 on [ _ξ, ρ_ ] since _ℓ_ 0 is affine and _ℓ_ 0 _≤ g_ there; so _ℓ_ 0 _≤ H_<sup>˜</sup> and hence _ℓ_ 0 _≤ H_ ; thus _H_ ( _w_ ) = _H_ 1( _w_ ). If _w > η_ , then _H_ is affine on [ _η, w_ ] and agrees with the convex function _H_ 1 _≥ H_ at _η_ and _w_ , so _H_ = _H_ 1 on [ _η, w_ ]; in either case _H_ = _H_ 1 on [ _λ, w_ ]. Conversely, suppose that _H_ = _H_ 1 on [ _λ, w_ ], and let _ℓ_ be a supporting line of _H_ at _w_ , which exists as _w < ρ_ . Its slope is at least _H_<sup>_′_</sup> ( _w_<sup>_−_</sup> ) = _H_ 1<sup>_′_(</sup><sup>_w−_),and</sup><sup>_ℓ_(</sup><sup>_w_) =</sup><sup>_ℓ_0(</sup><sup>_w_),so</sup><sup>_ℓ_0</sup><sup>_≤ℓ≤H≤g_on[</sup><sup>_w, ρ_]</sup><sup>_⊇_[</sup><sup>_ξ, ρ_].</sup> 

**Lemma 6.** _Let φ ∈Q, let H_ := env _φ, and let x_ 0 _∈_ (0 _,_ 1) _be a contact point of φ. Then_ 



_In particular, φ and H are differentiable at x_ 0 _, with H_<sup>_′_</sup> ( _x_ 0) = _φ_<sup>_′_</sup> ( _x_ 0) _._ 

_Proof._ The function _H_ is convex and finite on [0 _,_ 1] and _x_ 0 _∈_ (0 _,_ 1), so _∂H_ ( _x_ 0) _̸_ = _∅_ by Theorem 23.4 in [34]. Let _m ∈ ∂H_ ( _x_ 0) and let _ℓ_ ( _x_ ) := _H_ ( _x_ 0) + _m_ ( _x − x_ 0) be the corresponding supporting line, so that _ℓ ≤ H ≤ φ_ , and _ℓ_ ( _x_ 0) = _H_ ( _x_ 0) = _φ_ ( _x_ 0) because _x_ 0 is a contact point. Hence _φ_ ( _x_ ) _− φ_ ( _x_ 0) _≥ m_ ( _x − x_ 0) for every _x ∈_ [0 _,_ 1]; dividing by _x − x_ 0 and letting _x → x_ 0 on either side yields (5), the one-sided derivatives existing because _φ_ is pw-quadratic. 

Since _∂H_ ( _x_ 0) _̸_ = _∅_ , (5) forces _φ_<sup>_′_</sup> ( _x_<sup>_−_</sup> 0<sup>)</sup><sup>_≤φ′_(</sup><sup>_x_+</sup> 0<sup>).Akinkofafunctionof</sup><sup>_Q_isconcave,thatis,it</sup> satisfies _φ_<sup>_′_</sup> ( _x_<sup>_−_</sup> 0<sup>)</sup><sup>_> φ′_(</sup><sup>_x_+</sup> 0<sup>);so</sup><sup>_x_0isnotakink,and</sup><sup>_φ_isdifferentiableat</sup><sup>_x_0.Thetwoboundsin(5)</sup> then coincide, so _∂H_ ( _x_ 0) is the singleton _{φ_<sup>_′_</sup> ( _x_ 0) _}_ ; by Theorem 25.1 in [34], _H_ is differentiable at _x_ 0 with _H_<sup>_′_</sup> ( _x_ 0) = _φ_<sup>_′_</sup> ( _x_ 0). 

**Lemma 7.** _Let φ ∈Q. Then no contact point of φ lies in the interior of a strictly concave arc._ 

_Proof._ Write _H_ := env _φ_ and suppose, for a contradiction, that some contact point _x_ 0 lies in the interior of an arc on which _φ_ ( _x_ ) = _ax_<sup>2</sup> + _bx_ + _d_ with _a <_ 0; let _N ⊆_ (0 _,_ 1) be a neighborhood of _x_ 0 contained in that arc. By Lemma 6, _m_ := _φ_<sup>_′_</sup> ( _x_ 0) is a subgradient of _H_ at _x_ 0, so _H_ ( _x_ ) _≥ φ_ ( _x_ 0) + _m_ ( _x − x_ 0) for all _x ∈_ [0 _,_ 1], as _H_ ( _x_ 0) = _φ_ ( _x_ 0). For _x ∈ N \ {x_ 0 _}_ , since _φ_ is quadratic on _N_ , _φ_ ( _x_ ) _− H_ ( _x_ ) _≤ φ_ ( _x_ ) _− φ_ ( _x_ 0) _− m_ ( _x − x_ 0) = _a_ ( _x − x_ 0)<sup>2</sup> _<_ 0, contradicting _H ≤ φ_ . 

**Lemma 8.** _Let φ ∈Q, H_ := env _φ, and let A be an arc of φ with nonnegative quadratic coefficient. If x_ 1 _< x_ 2 _are contact points of φ in A, then H_ = _φ on_ [ _x_ 1 _, x_ 2] _. Consequently, the contact set of φ meets every arc with nonnegative quadratic coefficient in a single (possibly empty or degenerate) closed interval._ 

_Proof._ Suppose, for a contradiction, that _H_ ( _x_ 0) _< φ_ ( _x_ 0) for some _x_ 0 _∈_ ( _x_ 1 _, x_ 2), and let ( _α, β_ ) be the maximal open interval containing _x_ 0 on which _H < φ_ . Since _x_ 1 and _x_ 2 are contact points, neither belongs to ( _α, β_ ), so that 



and in particular [ _α, β_ ] _⊆_ [ _x_ 1 _, x_ 2] _⊆ A_ . By Lemma 4, _H_ is affine on [ _α, β_ ] and _H_ = _φ_ at _α_ and at _β_ ; that is, _H_ coincides on [ _α, β_ ] with the chord of _φ_ over that interval. But _φ_ is convex on _A_ , so its 

7

<!-- page 8 -->

chord over [ _α, β_ ] is at least _φ_ there. Hence _H ≥ φ_ on ( _α, β_ ), contradicting _H < φ_ there. The final sentence follows, since the contact set is closed and, by the first assertion, its intersection with an arc of nonnegative quadratic coefficient is convex. 

**Lemma 9.** _Let φ ∈Q have K arcs, let H_ := env _φ, let s ∈_ R _\ {_ 0 _}, and define_ 



_Then µ is a concave pw-quadratic function on_ R _with at most K_ + 2 _arcs. Specifically, µ_ ( _t_ ) = _φ_ (0) _for −st ≤ H_<sup>_′_</sup> (0<sup>+</sup> ) _, µ_ ( _t_ ) = _φ_ (1) + _st for −st ≥ H_<sup>_′_</sup> (1<sup>_−_</sup> ) _, and, for each nondegenerate contact piece_ [ _w_ 1 _, w_ 2] _inside a strictly convex arc on which φ_ ( _x_ ) = _ax_<sup>2</sup> + _bx_ + _d,_ 



_These ranges of t cover_ R _except for finitely many points, at most one for each maximal nondegenerate interval on which H is affine._ 

_Proof._ We first observe that 



The last equality holds because an affine function lies below _φ_ if and only if it lies below _H_ : extending _φ_ by + _∞_ outside [0 _,_ 1], its closed convex hull is _H_ , and Corollary 12.1.1 in [34] applies. Hence _φ_<sup>_∗_</sup> = _H_<sup>_∗_</sup> , and it suffices to describe _H_<sup>_∗_</sup> . 

By Lemma 4 and Lemmas 6–8, _H_ is convex and pw-quadratic: it coincides with _φ_ on the contact set (which meets each arc with nonnegative quadratic coefficient in at most one interval and avoids the interiors of strictly concave arcs and all kinks) and is affine on the bridges in between. By Lemma 6, every contact point in (0 _,_ 1) is a point at which _φ_ is differentiable and _H_ is differentiable with _H_<sup>_′_</sup> = _φ_<sup>_′_</sup> ; on bridges _H_ is affine; hence _H_ is differentiable on (0 _,_ 1) and _H_<sup>_′_</sup> is continuous and nondecreasing, strictly increasing on contact pieces inside strictly convex arcs (where _H_<sup>_′_</sup> ( _x_ ) = 2 _ax_ + _b_ ) and constant on intervals on which _H_ is affine. 

Fix _σ ∈_ � _H_<sup>_′_</sup> (0<sup>+</sup> ) _, H_<sup>_′_</sup> (1<sup>_−_</sup> )�. Since _H_<sup>_′_</sup> is continuous and nondecreasing on (0 _,_ 1), _σ_ = _H_<sup>_′_</sup> ( _x_ ) for some _x ∈_ (0 _,_ 1), and _x_ lies in a nondegenerate contact piece inside a strictly convex arc or in a maximal nondegenerate interval on which _H_ is affine, as _H_ is affine on bridges and on contact pieces inside affine arcs, and an isolated contact point in (0 _,_ 1) lies between two bridges, which have the same slope by Lemma 6. The maximum of the concave function _x �→ σx − H_ ( _x_ ) is attained exactly on _{x_ : _σ ∈ ∂H_ ( _x_ ) _}_ = _{x_ : _H_<sup>_′_</sup> ( _x_ ) = _σ}_ . If _σ_ lies in the interior of the slope range [2 _aw_ 1 + _b,_ 2 _aw_ 2 + _b_ ] of a contact piece inside a strictly convex arc, the maximizer _x_ = ( _σ − b_ ) _/_ 2 _a_ is unique, and since _H_ = _φ_ there, _H_<sup>_∗_</sup> ( _σ_ ) = _σx −_ ( _ax_<sup>2</sup> + _bx_ + _d_ ) =<sup><u>(</u></sup><sup>_σ−_</sup> 4 _a_<sup>_b_</sup><sup><u>)2</u></sup> _− d_ : one quadratic arc of _H_<sup>_∗_</sup> per such contact piece. If _σ_ is the slope of a maximal nondegenerate interval on which _H_ is affine, the maximizer set is that interval, which equals _∂H_<sup>_∗_</sup> ( _σ_ ) by Corollary 23.5.1 in [34]; thus _σ_ contributes no arc of _H_<sup>_∗_</sup> , and is a kink of _H_<sup>_∗_</sup> . Distinct such intervals and distinct contact pieces occupy slope ranges with disjoint interiors, consecutively ordered, since _H_<sup>_′_</sup> is nondecreasing; so the arcs of _H_<sup>_∗_</sup> on � _H_<sup>_′_</sup> (0<sup>+</sup> ) _, H_<sup>_′_</sup> (1<sup>_−_</sup> )� are exactly one per nondegenerate strictly convex contact piece. For _σ ≤ H_<sup>_′_</sup> (0<sup>+</sup> ), _x_ = 0 is a maximizer and _H_<sup>_∗_</sup> ( _σ_ ) = _−H_ (0) = _−φ_ (0); for _σ ≥ H_<sup>_′_</sup> (1<sup>_−_</sup> ), _x_ = 1 is a maximizer and _H_<sup>_∗_</sup> ( _σ_ ) = _σ − H_ (1) = _σ − φ_ (1) (using Lemma 4 for the endpoint values): the two unbounded affine arcs. 

Thus _H_<sup>_∗_</sup> is convex pw-quadratic, with at most two arcs more than the number of strictly convex arcs of _φ_ , each of which contains at most one contact piece by Lemma 8, hence with at most _K_ + 2 

8

<!-- page 9 -->

arcs. Substituting _σ_ = _−st_ and negating yields the statement, including (6); concavity of _µ_ is immediate since _t �→ H_<sup>_∗_</sup> ( _−st_ ) is convex. 

**Lemma 10.** _Let φ ∈Q have arcs_ [ _ξj−_ 1 _, ξj_ ] _, j ∈_ [ _K_ ] _, where_ 0 = _ξ_ 0 _< ξ_ 1 _< · · · < ξK_ = 1 _, with φ_ ( _x_ ) = _ajx_<sup>2</sup> + _bjx_ + _dj on the j-th arc. Then φ attains its minimum over_ [0 _,_ 1] _at_ 0 _, at_ 1 _, or at −bj/_ (2 _aj_ ) _for some j with aj >_ 0 _and −bj/_ (2 _aj_ ) _∈_ [ _ξj−_ 1 _, ξj_ ] _._ 

_Proof._ Let _M_ be the set of minimizers of _φ_ over [0 _,_ 1], which is nonempty and compact by continuity, and let _x_<sup>_⋆_</sup> := max _M_ . If _x_<sup>_⋆_</sup> _∈{_ 0 _,_ 1 _}_ we are done, so assume _x_<sup>_⋆_</sup> _∈_ (0 _,_ 1). Then _x_<sup>_⋆_</sup> is not a kink of _φ_ : all kinks are concave, that is _φ_<sup>_′_</sup> ( _x_<sup>_⋆−_</sup> ) _> φ_<sup>_′_</sup> ( _x_<sup>_⋆_+</sup> ), whereas minimality in the interior gives _φ_<sup>_′_</sup> ( _x_<sup>_⋆−_</sup> ) _≤_ 0 _≤ φ_<sup>_′_</sup> ( _x_<sup>_⋆_+</sup> ). Hence _φ_ is differentiable at _x_<sup>_⋆_</sup> and _φ_<sup>_′_</sup> ( _x_<sup>_⋆_</sup> ) = 0. Let [ _ξj−_ 1 _, ξj_ ] be the arc immediately to the right of _x_<sup>_⋆_</sup> , that is, the arc with _ξj−_ 1 = _x_<sup>_⋆_</sup> if _x_<sup>_⋆_</sup> is a breakpoint and the arc containing _x_<sup>_⋆_</sup> in its interior otherwise; thus 2 _ajx_<sup>_⋆_</sup> + _bj_ = 0. If _aj <_ 0 then _φ_ is strictly decreasing immediately to the right of _x_<sup>_⋆_</sup> , contradicting minimality; if _aj_ = 0 then _bj_ = 0 and _φ_ is constant on that arc, so every point of [ _x_<sup>_⋆_</sup> _, ξj_ ] is a minimizer, contradicting the maximality of _x_<sup>_⋆_</sup> . Hence _aj >_ 0 and _x_<sup>_⋆_</sup> = _−bj/_ (2 _aj_ ) _∈_ [ _ξj−_ 1 _, ξj_ ]. The last result of this subsection allows us to dispense with strictly concave arcs when computing convex envelopes. 

**Lemma 11.** _Let φ ∈Q have arcs_ [ _ξj−_ 1 _, ξj_ ] _, j ∈_ [ _K_ ] _, where_ 0 = _ξ_ 0 _< ξ_ 1 _< · · · < ξK_ = 1 _, and let φ_ ˆ _be obtained from φ by replacing every strictly concave arc by its chord. Then φ_ ˆ _∈Q, φ_ ˆ _is strictly convex or affine on each_ [ _ξj−_ 1 _, ξj_ ] _, φ_ ˆ( _ξj_ ) = _φ_ ( _ξj_ ) _for every j, and_ env( ˆ _φ|_ [0 _,ξj_ ]) = env( _φ|_ [0 _,ξj_ ]) _for every j ∈_ [ _K_ ] _._ 

_Proof._ Clearly _φ_ ˆ is continuous, agrees with _φ_ at every _ξj_ , and is strictly convex or affine on each [ _ξj−_ 1 _, ξj_ ]; its breakpoints are among the _ξj_ . On a strictly concave arc [ _α, β_ ], the slope _γ_ of the chord satisfies _φ_<sup>_′_</sup> ( _α_<sup>+</sup> ) _> γ > φ_<sup>_′_</sup> ( _β_<sup>_−_</sup> ). Hence at every breakpoint _ξ_ of _φ_ the left derivative of _φ_ ˆ is at least _φ_<sup>_′_</sup> ( _ξ_<sup>_−_</sup> ) and the right derivative is at most _φ_<sup>_′_</sup> ( _ξ_<sup>+</sup> ); as _φ_<sup>_′_</sup> ( _ξ_<sup>_−_</sup> ) _≥ φ_<sup>_′_</sup> ( _ξ_<sup>+</sup> ), every kink of _φ_ ˆ is concave, and _φ_ ˆ _∈Q_ . Finally fix _j_ . Since _φ_ ˆ _≤ φ_ , we have env( ˆ _φ|_ [0 _,ξj_ ]) _≤_ env( _φ|_ [0 _,ξj_ ]). Conversely, env( _φ|_ [0 _,ξj_ ]) is convex and at most _φ_ = _φ_ ˆ at the endpoints of every arc, hence at most every chord, and so at most _φ_ ˆ on [0 _, ξj_ ]; therefore env( _φ|_ [0 _,ξj_ ]) _≤_ env( ˆ _φ|_ [0 _,ξj_ ]). 

## **2.3 Structure of the value functions** 

We now apply the results of Section 2.2 to the value functions of (3). We write _Kv_ for the number of arcs of _φv|_ [0 _,_ 1]. 

**Proposition 1.** _For every v ∈ V , the restriction of φv to_ [0 _,_ 1] _is pw-quadratic with Kv ≤_ 2 _|Tv|−_ 1 _arcs and all its kinks are concave; that is, φv|_ [0 _,_ 1] _∈Q. Moreover, for every v̸_ = _r, the value function µv is a concave pw-quadratic function on_ R _with at most_ 2 _|Tv|_ + 1 _arcs._ 

_Proof._ Induction on the height of _v_ . Let _v ∈ V_ and assume the proposition for all _j ∈_ ch( _v_ ), a vacuous assumption if _v_ is a leaf. Each _µj_ is then pw-quadratic on R with at most 2 _|Tj|_ breakpoints, so _φv|_ [0 _,_ 1] is pw-quadratic and its breakpoints are among the breakpoints of the _µj_ lying in (0 _,_ 1), of which there are at most<sup>�</sup> _j∈_ ch( _v_ )<sup>2</sup><sup>_|Tj|_= 2(</sup><sup>_|Tv| −_1);hence</sup><sup>_Kv≤_2</sup><sup>_|Tv| −_1.Ateverybreakpoint,</sup> the jump of _φ_<sup>_′_</sup> _v_<sup>isthesumofthejumpsofthe</sup><sup>_µ′_</sup> _j_<sup>,eachnonpositivebyLemmas2and1;soevery</sup> kink of _φv_ is concave, and _φv|_ [0 _,_ 1] _∈Q_ . 

Let now _v̸_ = _r_ . By (3), _µv_ is the function _µ_ of Lemma 9 for ( _φ, s_ ) = ( _φv|_ [0 _,_ 1] _, sv_ ), where _sv̸_ = 0. Hence _µv_ is a concave pw-quadratic function with at most _Kv_ +2 _≤_ 2 _|Tv|_ +1 arcs, which completes the induction. 

9

<!-- page 10 -->

_Remark_ 1 _._ The bounds of Proposition 1 are attained, even when _Q ≻_ 0. For _n ≥_ 2 and _wi_ := 4<sup>_i−_1</sup> , let the objective of Problem (QP) be<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_−_1</sup><sup>_wi_(</sup><sup>_xi −_3</sup><sup>_xi_+1 + 1)2 +</sup><sup>_wn_(</sup><sup>_xn −_</sup><sup><u>1</u></sup> 2<sup>)2minusitsconstant</sup> term, so that the interaction graph is the path 1 _,_ 2 _, . . . , n_ , which we root at _n_ . It can be checked that every _φi_ is strongly convex and every breakpoint of _µi_ lies in (0 _,_ 1), and hence that _Ki_ = 2 _i −_ 1 for every _i ∈_ [ _n_ ] and _µi_ has 2 _i_ + 1 arcs for every _i < n_ . In particular,<sup>�</sup> _v∈V_<sup>_Kv_=</sup><sup>_n_2.</sup> 

We next show that all arcs produced by the recursion (3) have rational coefficients. 

**Lemma 12.** _Every arc of every µv, v̸_ = _r, and of every φv|_ [0 _,_ 1] _has rational coefficients. Every breakpoint τ of µv is a root of π_ 1 _− π_ 2 _, where π_ 1 _̸_ = _π_ 2 _are the polynomials of the two arcs of µv meeting at τ ; this is a nonzero polynomial of degree at most two with rational coefficients, which we call the_ defining quadratic _of τ . Every breakpoint of φv|_ [0 _,_ 1] _is a breakpoint of some µj, j ∈_ ch( _v_ ) _, and we take its defining quadratic to be that of this breakpoint of µj._ 

_Proof._ By Proposition 1 these functions are pw-quadratic. We argue by induction on the height of _v_ . Each arc of _φv|_ [0 _,_ 1] coincides on a nondegenerate subinterval, and hence as a polynomial, with the sum of _qvvx_<sup>2</sup> + _cvx_ and of one arc of each _µj_ , _j ∈_ ch( _v_ ), so it has rational coefficients by induction; and the breakpoints of _φv|_ [0 _,_ 1] are breakpoints of the _µj_ . By Lemma 9, each arc of _µv_ is _φv_ (0), or _φv_ (1) + _svt_ , or _−_<sup><u>(</u></sup><sup>_svt_</sup> 4<sup><u>+</u></sup> _a_<sup>_b_</sup><sup><u>)2</u></sup> + _d_ with ( _a, b, d_ ) the coefficients of an arc of _φv_ ; since _φv_ (0) and _φv_ (1) are values of arcs of _φv_ at 0 and 1, and _sv ∈_ Q, it has rational coefficients. Let now _τ_ be a breakpoint of _µv_ and let _π_ 1 _, π_ 2 be the polynomials of the two arcs of _µv_ meeting at _τ_ . They have rational coefficients by what we just proved, and _π_ 1 _̸_ = _π_ 2 because arcs are maximal. By continuity of _µv_ , _π_ 1( _τ_ ) = _π_ 2( _τ_ ), so _τ_ is a root of the nonzero polynomial _π_ 1 _−π_ 2, which has rational coefficients and degree at most two. 

We represent a real number _τ_ of degree at most two over Q by rationals _τ_ 0 _, τ_ 1 _, D_ with _D ≥_ 0 and _τ_ = _τ_ 0 + _τ_ 1 _√D_ , and call ( _τ_ 0 _, τ_ 1 _, D_ ) a _representation_ of _τ_ . If _τ_ is a root of a nonzero polynomial _π_ of degree at most two with rational coefficients, a representation of _τ_ is obtained from the coefficients of _π_ by the quadratic formula with _O_ (1) operations, once it is known which root of _π_ is _τ_ ; this fixes the sign of _τ_ 1. 

We next record an observation that holds for every box-constrained quadratic program, not only on trees; in it, the empty matrix is regarded as positive definite. It is implicit in the proof of NP membership of quadratic programming by Vavasis [40]. 

**Lemma 13.** _Let Q ∈_ R<sup>_n×n_</sup> _be symmetric and c ∈_ R<sup>_n_</sup> _. Then_ min _{x_<sup>_⊤_</sup> _Qx_ + _c_<sup>_⊤_</sup> _x_ : _x ∈_ [0 _,_ 1]<sup>_n_</sup> _} has an optimal solution x_<sup>_⋆_</sup> _such that QS ≻_ 0 _, where S_ := _{i ∈_ [ _n_ ] : 0 _< x_<sup>_⋆_</sup> _i_<sup>_<_1</sup><sup>_}._</sup> 

_Proof._ Write _f_ ( _x_ ) := _x_<sup>_⊤_</sup> _Qx_ + _c_<sup>_⊤_</sup> _x_ . Among the optimal solutions, which exist by compactness, let _x_<sup>_⋆_</sup> have the largest number of coordinates in _{_ 0 _,_ 1 _}_ , and let _S_ be as in the statement. For every _d ∈_ R<sup>_n_</sup> with _d_ [ _n_ ] _\S_ = 0, the point _x_<sup>_⋆_</sup> + _td_ is feasible for all _t_ in a neighborhood of 0, and _f_ ( _x_<sup>_⋆_</sup> + _td_ ) = _f_ ( _x_<sup>_⋆_</sup> ) + _t ∇f_ ( _x_<sup>_⋆_</sup> )<sup>_⊤_</sup> _d_ + _t_<sup>2</sup> _d_<sup>_⊤_</sup> _S_<sup>_QSdS_;optimalityof</sup><sup>_x⋆_forces</sup><sup>_∇Sf_(</sup><sup>_x⋆_):=(</sup><sup>_∇f_(</sup><sup>_x⋆_))</sup><sup>_S_=0</sup> and _d_<sup>_⊤_</sup> _S_<sup>_QSdS≥_0,so</sup><sup>_QS⪰_0.If</sup><sup>_QS_weresingular,pick0</sup><sup>_̸_=</sup><sup>_dS∈_ker</sup><sup>_QS_,extendedbyzerooutside</sup> _S_ . Then _f_ ( _x_<sup>_⋆_</sup> + _td_ ) = _f_ ( _x_<sup>_⋆_</sup> ) for every _t_ . Let _t_<sup>¯</sup> be the largest _t ≥_ 0 with _x_<sup>_⋆_</sup> + _td ∈_ [0 _,_ 1]<sup>_n_</sup> , which is finite as _d̸_ = 0; then _x_<sup>_⋆_</sup> + _td_<sup>¯</sup> is an optimal solution with more coordinates in _{_ 0 _,_ 1 _}_ than _x_<sup>_⋆_</sup> , a contradiction. Hence _QS ≻_ 0. 

We now give a closed-form description of the arcs of the value functions, which bypasses the recursion, along which lengths could a priori double at every level. In it, _S_ collects the coordinates that are left free, while the coordinates outside _S_ are fixed at the bounds prescribed by _β_ . 

10

<!-- page 11 -->

|**Lemma 14.** _For every v̸_ =_r, every arc of µv coincides, as a polynomial in t, with the function_|
|---|



|_t �−→_min<br>|�<br>_Fv_(_y_;_t_)|: _y ∈_R<sup>_Tv_</sup>|_, yTv\S_ =_β_<br>�|(7)|
|---|---|---|---|---|



|_for some S ⊆Tv with QS ≻_0 _and some β ∈{_0_,_1_}_<sup>_Tv\S_</sup>_._|
|---|



|_Proof._ For_S ⊆Tv_ with_QS ≻_0 and_β ∈{_0_,_1_}_<sup>_Tv\S_</sup>, denote by <sup>¯</sup>_FS,β_ the function (7). The restriction|
|---|
|of _Fv_(_·_;_t_) to _{y_ : _yTv\S_ = _β}_ is a strictly convex quadratic in _yS_ whose coefficients are affine in _t_,<br>so <sup>¯</sup>_FS,β_ is a polynomial in _t_ of degree at most two.|



|Now fix_t ∈_R. By Lemma 13, applied to the matrix_QTv_ and the vector_cTv_+_svtev_, the problem|
|---|
|min_{Fv_(_y_;_t_) : _y ∈_[0_,_1]<sup>_Tv_</sup>_}_ has a minimizer _y_<sup>_⋆_</sup>with _QS ≻_0 for _S_ := _{u ∈Tv_ : 0 _< y_<sup>_⋆_</sup><br>_u _<sup>_<_ 1</sup><sup>_}_; put</sup><br>|
|_β_ := _y_<sup>_⋆_</sup><br>_Tv\S _<sup>_∈{_0</sup><sup>_,_ 1</sup><sup>_}Tv\S_. Since</sup> <sup>_y⋆_is a minimizer and</sup> <sup>_y⋆_</sup><br>_S_ <sup>lies in the interior of [0</sup><sup>_,_ 1]</sup><sup>_S_, we have</sup>|
|_∇SFv_(_y_<sup>_⋆_</sup>;_t_) = 0; as _QS ≻_0, the point _y_<sup>_⋆_</sup>minimizes _Fv_(_·_;_t_) over _{y ∈_R<sup>_Tv_ </sup>: _yTv\S_ = _β}_, so<br><sup>¯</sup>|
|_µv_(_t_) =_Fv_(_y_<sup>_⋆_</sup>;_t_) = _FS,β_(_t_) by Lemma 3.|
|Finally, let _π_ be an arc of _µv_, a polynomial of degree at most two that coincides with _µv_ on a|
|nondegenerate interval _I_. As there are finitely many pairs (_S, β_) and infinitely many _t ∈I_, some|
|pair satisfies _π_(_t_) = <sup>¯</sup>_FS,β_(_t_) for infinitely many _t_, and then _π_ = <sup>¯</sup>_FS,β_ as polynomials.|



|We can now bound the lengths of all the numbers that describe the value functions.|
|---|



|**Lemma 15.** _All arc coefficients of all µv and φv|_[0_,_1]_, and the coefficients of the defining quadratics_<br>_and the representations of their breakpoints, are rationals of length polynomial in L._|
|---|
|_Proof._ All the quantities in question are rational by Lemma 12; it remains to bound their lengths.|
|We use that sums and products of polynomially many rationals of length polynomial in _L_ have<br>length polynomial in _L_.|
|Consider first an arc of a value function _µv_ with _v̸_ = _r_, and let _S_ and _β_ be as furnished by|
|Lemma 14. Fixing _yTv\S_ = _β_ in (1) and separating the terms according to whether they involve|
|the free block or not, we obtain|



|_Fv_(_y_;_t_)|=_y_<sup>_⊤_</sup><br>_S _<sup>_QS_</sup> <sup>_yS_</sup> <sup>+</sup><br>�<br>_θ_+_tψ_<br>|�_⊤yS_ +<br>|�<br>_γ_0+_γ_1_t_<br>�|for every _y ∈_R<sup>_Tv_ </sup>with _yTv\S_ =_β,_|
|---|---|---|---|---|



|where, for _u ∈S_,|
|---|



|_θu_ =_cu_+<br>�<br>_w∈Tv\S_<br>_{u,w}∈E_<br>2_quw βw,_|_ψ_ =|�<br>_sv_ <br>0|(_ev_)_S_|_v ∈S,_<br>_v /∈S,_|
|---|---|---|---|---|



|and _γ_0_, γ_1 are obtained from the data and from _β_ in the same manner. Each _βw_ lies in _{_0_,_1_}_, so|
|---|
|each entry of _θ_, _ψ_, _γ_0 and _γ_1 is, up to a factor two, a sum of at most 2_n_<sup>2 </sup>entries of _Q_ and _c_, and|
|therefore has length polynomial in _L_.|



|Since _QS ≻_<br>min<br>|0, the minimum in <br>�<br>_Fv_(_y_;_t_) : _y ∈_R<sup>_Tv_</sup>|(7) is attaine<br>_, yTv\S_ =_β_<br>�|d at _yS_ =_−_<sup>1</sup><br>2<sup>_Q−_1</sup><br>_S_ <sup>(</sup><sup>_θ_ +</sup><sup>_tψ_)</sup><br><br>=_γ_0+_γ_1_t −_<sup>1</sup><br>4<br>�<br>_θ_+_tψ_<br>�_⊤_|<sup>, and</sup><br>_Q−_1<br>_S_<br>�|<sup>the arc formula is</sup><br><br>_θ_+_tψ_<br>�<br>_._<br>(8)|
|---|---|---|---|---|---|



|By Corollary 3.2a in [35], the entries of_Q_<sup>_−_1</sup><br>_S_<br>have length polynomial in the length of_QS_, a submatrix|
|---|
|of _Q_, and hence polynomial in _L_. Expanding (8), each coefficient of the arc is a sum of at most|
|_n_<sup>2 </sup>+ 1 products of at most three such rationals, and therefore has length polynomial in _L_. The<br>same bound holds for the arcs of_φv_, since by (3) each of them is a sum of the quadratic_qvvx_<sup>2 </sup>+_cvx_|
|and of at most _n_ arc formulas of value functions. Finally, by Lemma 12 the defining quadratic|
|of a breakpoint is the difference of two arc polynomials, so its coefficients have length polynomial|
|in _L_ as well, and so do the rationals of a representation, which are obtained from them by _O_(1)<br>operations.|



|11|
|---|

<!-- page 12 -->

## **2.4 Exact computation of the value functions** 

Computing the value functions requires comparing their breakpoints, and also auxiliary numbers, obtained from them by one further square root, that arise while a single value function is computed (Lemma 17). The next lemma covers both; it is folklore, and we include a proof for completeness. 

**Lemma 16.** _Let k and d be fixed positive integers. Let E_ 1 _∈_ Q _and, for i_ = 2 _, . . . , k, let Ei be a polynomial of total degree at most d with rational coefficients in_<sup>_√_</sup> _E_ 1 _, . . . ,_<sup>_√_</sup> _Ei−_ 1 _, where every Ei is a nonnegative real number. Then the sign of a polynomial of total degree at most d with rational coefficients in_<sup>_√_</sup> _E_ 1 _, . . . ,_<sup>_√_</sup> _Ek can be determined with O_ (1) _arithmetic operations and comparisons on rational numbers, starting from E_ 1 _and the coefficients of the given polynomials._ 

_Proof._ Using<sup>_√_</sup> _Ei_ 2 = _Ei_ , every such polynomial _α_ can be written as _α_ = _P_ + _R_<sup>_√_</sup> _Ek_ , where _P_ and _R_ are polynomials with rational coefficients in<sup>_√_</sup> _E_ 1 _, . . . ,_ ~~�~~ _Ek−_ 1; recursively, _α_ is represented by 2<sup>_k_</sup> rational numbers, and sums and products of such numbers cost _O_ (1) operations. As all the given polynomials have total degree at most _d_ , these representations are obtained with _O_ (1) operations. We argue by induction on _k_ , the case _k_ = 0 being a comparison of a rational number with zero. Let _k ≥_ 1 and determine the signs of _P_ and _R_ by induction. If _R_ = 0, or if _P_ and _R_ are both positive or both negative, the sign of _α_ is that of _P_ . If _P_ = 0 _̸_ = _R_ , the sign of _α_ is the product of the signs of _R_ and _Ek_ , and the sign of _Ek_ is determined by induction. Otherwise _P_ and _R_ have opposite signs, and 



since for _P >_ 0 _> R_ we have _P_ + _R_<sup>_√_</sup> _Ek >_ 0 if and only if _P > −R_<sup>_<u>√</u>_</sup> _Ek_ <u>,</u> that is _P_<sup>2</sup> _> R_<sup>2</sup> _Ek_ , and symmetrically for _P <_ 0 _< R_ . As _Ek_ is a polynomial in<sup>_√_</sup> _E_ 1 _, . . . ,_ ~~�~~ _Ek−_ 1, so is _P_<sup>2</sup> _− R_<sup>2</sup> _Ek_ , and its sign is determined by induction. Altogether the number of operations is bounded by a constant depending only on _k_ and _d_ . 

We compute a value function from the corresponding function _φ_ in two steps: first the convex envelope of _φ_ , then the value function itself. For _φ ∈Q_ with arcs [ _ξj−_ 1 _, ξj_ ], let _φ_ ˆ be as in Lemma 11, so that env _φ_ = env _φ_ ˆ. By Lemmas 4 and 6–8, applied to _φ_ ˆ, this envelope is determined by the contact pieces of _φ_ ˆ, consecutive ones being either adjacent or joined by a bridge. We call _envelope list_ of _φ_ the list of these contact pieces in increasing order, each given by the index _j_ of the arc containing it and by its two endpoints; the _carrier_ of such a contact piece is the polynomial of degree at most two that coincides with _φ_ ˆ on the arc _j_ , that is, the polynomial of the arc _j_ of _φ_ , or its chord if that arc is strictly concave. The sweep in the proof below follows the scheme of the linear-time convex envelope algorithm of Gardiner and Lucet [17] for univariate piecewise linear-quadratic functions, which is designed for real arithmetic. What the next lemma adds is that, for functions of _Q_ with rational data, the sweep can be organized so that every endpoint it computes is obtained from the data with at most two nested square roots; this is what allows it to be carried out exactly, with _O_ (1) operations on rational numbers per step. 

**Lemma 17.** _Let φ ∈Q have K arcs with rational coefficients and breakpoints given by representations. Then the envelope list of φ can be computed with O_ ( _K_ ) _arithmetic operations and comparisons on rational numbers. Each endpoint in it is given as a polynomial with rational coefficients in at most two square roots, nested to depth at most two._ 

_Proof._ Throughout, every comparison performed is the determination of the sign of a polynomial of bounded degree with rational coefficients in a bounded number of square roots, nested to depth at most two, of the kind described in the next paragraph; each of them costs _O_ (1) operations and comparisons on rational numbers by Lemma 16, and we do not repeat this below. Some of these 

12

<!-- page 13 -->

tests involve quotients, such as slopes of lines through two stored points; their signs are obtained from those of numerators and denominators. 

Write 0 = _ξ_ 0 _< · · · < ξK_ = 1 for the endpoints of the arcs of _φ_ , with representations _ξi_ = _ξi,_ 0 + _ξi,_ 1 _√Di_ , and ( _aj, bj, dj_ ) _∈_ Q<sup>3</sup> for the coefficients of its _j_ -th arc. We work with _φ_ ˆ throughout, which is strictly convex or affine on each arc, and represent the convex envelopes _Hj_ := env( _φ|_ [0 _,ξj_ ]) = env( ˆ _φ|_ [0 _,ξj_ ]) computed below by lists of contact pieces of _φ_ ˆ _|_ [0 _,ξj_ ], as in the envelope list. Every carrier is determined by the index of its arc, so no new coefficients are stored; the chord of a strictly concave arc _j_ is used only through the points ( _ξj−_ 1 _, φ_ ( _ξj−_ 1)) and ( _ξj, φ_ ( _ξj_ )). The endpoints are of three kinds: breakpoints _ξi_ of _φ_ ; abscissae of the tangency points of a common tangent of two parabolas with rational coefficients, which are again of the form _τ_ 0 + _τ_ 1 _√D_ with _τ_ 0 _, τ_ 1 _, D ∈_ Q; and abscissae _η_ of the tangency point of the tangent from a point ( _ξi, φ_ ( _ξi_ )) to a parabola _y_ = _ax_<sup>2</sup> + _bx_ + _d_ with rational coefficients, which satisfy _aη_<sup>2</sup> _−_ 2 _aξiη_ + _φ_ ( _ξi_ ) _− bξi − d_ = 0 and are therefore of the form _η_ = _ξi ± √_ ∆with ∆a polynomial with rational coefficients in _ξi_ , hence in<sup>_√_</sup> _Di_ . We store every endpoint as such an expression. It is then a polynomial with rational coefficients in at most two square roots nested to depth at most two, and every test below is a polynomial in the square roots of _O_ (1) endpoints, which can be ordered so that each radicand is a polynomial in the preceding ones, as Lemma 16 requires. Every endpoint is computed from the arc coefficients and the breakpoints of _φ_ alone, never from previously computed endpoints, so the depth of nesting never exceeds two. The endpoints computed during the sweep may have degree four over Q. 

We compute _H_ 1 _, . . . , HK_ in turn by a sweep over the arcs from left to right; _HK_ = env _φ_ . The envelope _H_ 1 is _φ_ ˆ on the arc 1. For the update, apply Lemma 5 to _g_ := _φ_ ˆ _|_ [0 _,ξj_ +1] with _ξ_ := _ξj_ ; the three envelopes of that lemma are then _Hj_ , the restriction of _φ_ ˆ to the arc _j_ + 1, which is convex, and _Hj_ +1. Hence there are _η ≤ ξj ≤ ζ_ with 



In particular the update deletes the contact pieces and bridges of _Hj_ lying to the right of _η_ and leaves the rest untouched. The arc _j_ + 1, which we call the incoming arc, is the graph of a strictly convex parabola or a segment. We scan the contact pieces of _Hj_ from right to left. Let _P_ be the rightmost contact piece, lying in the arc _i_ , and let _w_ be its left endpoint. If _w_ = 0, then _P_ survives. Otherwise let _ℓ_ 0 be the line through ( _w, Hj_ ( _w_ )) with slope _Hj_<sup>_′_(</sup><sup>_w−_),whichisthelineofthebridge</sup> ending at _w_ if there is one, and the tangent to the preceding contact piece at _w_ otherwise. By Lemma 5, _Hj_ +1 = _Hj_ on [0 _, w_ ] if and only if _ℓ_ 0 lies below the incoming arc, a test of _O_ (1) sign determinations: a line lies below the graph of a strictly convex parabola or of an affine function over a compact interval if and only if it does so at the two endpoints and, for a parabola, at the point of the interval where the two slopes agree, if there is one. If it does, _P_ survives. Otherwise _Hj_ +1 differs from _Hj_ somewhere on [0 _, w_ ], so _η < w_ , and _P_ is popped, together with the bridge ending at _w_ if there is one; the scan then continues with the preceding contact piece. 

If _P_ survives, the new bridge is the common supporting line _ℓ_ from below of the carrier of _P_ over [ _w, ξi_ ] and of the incoming arc, both of which are the graph, over a compact interval, of a strictly convex parabola with rational coefficients or of an affine function. Indeed, the line of _Hj_ +1 on [ _η, ζ_ ] lies below _Hj ≤ φ_ ˆ and below the incoming arc, and touches both; and a line with these properties is unique, since between its two contact points it coincides with the convex envelope of the union of the two graphs, unless both contacts are at a common endpoint _ξi_ = _ξj_ , in which case _η_ = _ζ_ and no bridge is needed. The line _ℓ_ touches each of them at an interior point, where it is tangent, or at an endpoint, and it is found among _O_ (1) candidates by _O_ (1) sign determinations: the common tangent of the two parabolas; the tangent from an endpoint ( _ξj, φ_ ( _ξj_ )) or ( _ξj_ +1 _, φ_ ( _ξj_ +1)) of the incoming arc to the parabola carrying _P_ ; the tangent from ( _ξi, φ_ ( _ξi_ )), or from (0 _, φ_ (0)) if _w_ = 0, 

13

<!-- page 14 -->

to the incoming parabola; and the line through one of these points on each side. Here a contact with the carrier of _P_ at a point of (0 _, ξi_ ) is a tangency, even at _w_ , because such a point is a contact point of _Hj_ , where _Hj_ is differentiable by Lemma 6. If _ℓ_ touches the carrier of _P_ or the incoming arc on a nondegenerate interval, which happens only if that carrier or arc is affine, we take _η_ as large and _ζ_ as small as possible, that is, _η_ = _ξi_ or _ζ_ = _ξj_ in the respective case, so that the contact pieces stored are maximal. In every case _ℓ_ touches the carrier of _P_ at a point _η ∈_ [ _w, ξi_ ] and the incoming arc at a point _ζ_ , both endpoints of the three kinds listed above; moreover _η ∈ P_ , since _ℓ_ lies below _Hj_ and _ℓ_ ( _η_ ) = _φ_ ˆ( _η_ ), so that _η_ is a contact point of _Hj_ , and, by Lemma 8, the contact set of _φ_ ˆ _|_ [0 _,ξj_ ] meets the arc _i_ only in _P_ . Then _P_ is replaced by [ _w, η_ ], the incoming arc contributes the contact piece [ _ζ, ξj_ +1], and _ℓ_ is the bridge between them, unless _η_ = _ζ_ , in which case no bridge is stored; this completes the update. 

It remains to count the operations. Each contact piece is created once and popped at most once during the whole sweep, and each survival test, pop, and bridge computation costs _O_ (1) arithmetic operations and _O_ (1) comparisons on rational numbers, so the sweep costs _O_ ( _K_ ) of each. 

The second step reads off the value function from the envelope list. 

**Lemma 18.** _Let φ ∈Q have K arcs with rational coefficients and breakpoints given by representations, and let s ∈_ Q _\ {_ 0 _}. Then the arcs of µ_ ( _t_ ) = min _x∈_ [0 _,_ 1][ _φ_ ( _x_ ) + _stx_ ] _can be computed exactly with O_ ( _K_ ) _arithmetic operations and comparisons on rational numbers. The arcs produced have rational coefficients, and each breakpoint produced is given by its defining quadratic and a representation. Moreover the arcs of µ are produced in the order of their breakpoints, increasing if s <_ 0 _and decreasing if s >_ 0 _._ 

_Proof._ By Lemma 17, the envelope list of _φ_ , which describes _H_ := env _φ_ , can be computed with _O_ ( _K_ ) operations; as there, every comparison below costs _O_ (1) operations by Lemma 16. We read off _µ_ from _H_ by Lemma 9, applied to the function _φ_ ˆ of Lemma 11, which has the same convex envelope and the same values at 0 and 1 as _φ_ , hence the same _µ_ : each nondegenerate contact piece contained in a strictly convex arc _j_ , with coefficients ( _aj, bj, dj_ ), nondegeneracy being one comparison, contributes the arc _µ_ ( _t_ ) = _−_<sup><u>(</u></sup><sup>_st_</sup> 4<sup>+</sup> _a_<sup>_b_</sup> _j_<sup>_<u>j</u>_</sup><sup><u>)2</u></sup> + _dj_ ; each bridge, and each contact piece in the list that is degenerate or whose carrier is a segment, contributes at most a breakpoint; and the two unbounded arcs are _µ_ ( _t_ ) = _φ_ (0) and _µ_ ( _t_ ) = _φ_ (1) + _st_ . This yields the arcs of _µ_ , in order and with rational coefficients, with _O_ ( _K_ ) further operations. Consecutive arcs produced carry distinct polynomials, so no two need to be merged: two consecutive quadratic arcs come from contact pieces either in consecutive arcs of _φ_ , which carry distinct polynomials, or separated by an interval on which _H_ is affine, whose line is tangent to both parabolas at two distinct points, so that the parabolas differ; a quadratic arc has _t_<sup>2</sup> -coefficient _−s_<sup>2</sup> _/_ (4 _aj_ ) _̸_ = 0, while the two unbounded arcs are affine and distinct as _s̸_ = 0. A breakpoint _τ_ of _µ_ separates two consecutive arcs with polynomials _π_ 1 _̸_ = _π_ 2, and by continuity of _µ_ it is a root of _π_ 1 _− π_ 2, which we call its defining quadratic, as in Lemma 12. Moreover _τ_ = _−σ/s_ , where _σ_ is the slope of _H_ at the corresponding endpoint in the envelope list, or on the corresponding bridge, so deciding which root of _π_ 1 _− π_ 2 equals _τ_ is one comparison, after which a representation of _τ_ is obtained with _O_ (1) operations; the nested radicals are then discarded. Lastly, the contact pieces in the envelope list are ordered by increasing _x_ , hence in increasing order of the slope _σ_ = _H_<sup>_′_</sup> , and the arc of _µ_ that a contact piece contributes is indexed by _t_ = _−σ/s_ ; the arcs of _µ_ are therefore produced in the order of their breakpoints, increasing if _s <_ 0 and decreasing if _s >_ 0. 

It remains to recover an optimal solution of Problem (QP). 

14

<!-- page 15 -->

**Lemma 19.** _Problem_ (QP) _admits an optimal solution x_<sup>_⋆_</sup> _∈_ Q<sup>_n_</sup> _, with ⟨x_<sup>_⋆_</sup> _⟩ polynomial in L, computable by backtracking from the functions φv of_ (3) _with O_ �� _v_<sup>_Kv_</sup> � _additional operations._ 

_Proof._ Consider first the root problem min _x∈_ [0 _,_ 1] _φr_ ( _x_ ). By Lemma 10, applied to _φr|_ [0 _,_ 1] _∈Q_ , the minimum is attained at one of the at most _Kr_ + 2 points listed there, which we call candidates. Each candidate is 0, 1, or is obtained from the coefficients of one arc by _O_ (1) operations, and whether it belongs to its arc is decided by two comparisons against the endpoints of the arc, which are given by representations. Evaluating _φr_ at the admissible candidates and comparing the values exactly selects _x_<sup>_⋆_</sup> _r_<sup>.</sup> 

Now descend. Given the value already chosen for the parent, _t_<sup>_⋆_</sup> := _x_<sup>_⋆_</sup> _p_ ( _v_ )<sup>,wechoose</sup><sup>_x_</sup> _v_<sup>_⋆_as</sup> a minimizer of _φv_ ( _x_ ) + _svt_<sup>_⋆_</sup> _x_ over [0 _,_ 1]. Since adding an affine function changes no one-sided derivative jump, _x �→ φv_ ( _x_ ) + _svt_<sup>_⋆_</sup> _x_ lies in _Q_ , with the same arcs as _φv|_ [0 _,_ 1] and with _b_ replaced by _b_ + _svt_<sup>_⋆_</sup> on each arc, so Lemma 10 applies to it, and _x_<sup>_⋆_</sup> _v_<sup>isselectedasattheroot.Thetotal</sup> operation count is _O_ �� _v_<sup>_Kv_</sup> �. The resulting _x_<sup>_⋆_</sup> is optimal. Indeed, by induction on the height of _v̸_ = _r_ , the point _x_<sup>_⋆_</sup> _Tv_ minimizes _Fv_ ( _·_ ; _x_<sup>_⋆_</sup> _p_ ( _v_ )<sup>) over [0</sup><sup>_,_1]</sup><sup>_Tv_:by(2),the inductive hypothesis and Lemma 3,</sup><sup>_Fv_(</sup><sup>_x_</sup> _T_<sup>_⋆_</sup> _v_<sup>;</sup><sup>_x⋆_</sup> _p_ ( _v_ )<sup>) =</sup> _φv_ ( _x_<sup>_⋆_</sup> _v_<sup>) +</sup><sup>_svx⋆_</sup> _p_ ( _v_ )<sup>_x_</sup> _v_<sup>_⋆_,whichequals</sup><sup>_µv_(</sup><sup>_x⋆_</sup> _p_ ( _v_ )<sup>)bythechoiceof</sup><sup>_x_</sup> _v_<sup>_⋆_and(3).Attheroot,thesame</sup> computation with _sr_ = 0 gives _f_ ( _x_<sup>_⋆_</sup> ) = _Fr_ ( _x_<sup>_⋆_</sup> ; 0) = _φr_ ( _x_<sup>_⋆_</sup> _r_<sup>) = min</sup> _x∈_ [0 _,_ 1]<sup>_φr_(</sup><sup>_x_),whichistheoptimal</sup> value by Lemma 3. 

All candidates are rational. To bound their lengths, write _h_ ( _α_ ) := max _{⌈_ log2( _|ν|_ +1) _⌉, ⌈_ log2( _δ_ + 1) _⌉}_ for a rational _α_ = _ν/δ_ in lowest terms, so that _⟨α⟩≤_ 2 _h_ ( _α_ ) + 2. By Lemma 15, the arc coefficients have _h_ bounded by some _κ_ polynomial in _L_ , and we may take _κ_ so large that _h_ ( _sv_ ) _≤ κ_ for all _v_ . At the root, every candidate therefore has _h_ = _O_ ( _κ_ ). At a child, writing _t_<sup>_⋆_</sup> = _ν/δ_ , the candidate _−_ ( _b_ + _svt_<sup>_⋆_</sup> ) _/_ (2 _a_ ) is a quotient of integers whose absolute values are at most 2<sup>_O_(</sup><sup>_κ_)</sup> max _{|ν|, δ}_ and 2<sup>_O_(</sup><sup>_κ_)</sup> _δ_ , so its _h_ exceeds _h_ ( _t_<sup>_⋆_</sup> ) by _O_ ( _κ_ ). Hence _h_ ( _x_<sup>_⋆_</sup> _v_<sup>) =</sup><sup>_O_(</sup><sup>_nκ_) for every</sup><sup>_v_,and</sup> _⟨x_<sup>_⋆_</sup> _⟩_ is polynomial in _L_ , and so are the values compared when selecting each _x_<sup>_⋆_</sup> _v_<sup>, which are obtained</sup> from the candidates, _t_<sup>_⋆_</sup> and the arc coefficients by _O_ (1) operations. 

### We are now ready to prove Theorem 1. 

_Proof of Theorem 1._ We first bound the number of operations. Process vertices leaf-to-root, and let _dv_ := _|_ ch( _v_ ) _|_ denote the number of children of _v_ . Let _mv_ denote the total number of breakpoints of the _µj_ , _j ∈_ ch( _v_ ); by Proposition 1, _mv ≤_<sup>�</sup> _j∈_ ch( _v_ )<sup>2</sup><sup>_|Tj|_= 2(</sup><sup>_|Tv| −_1).ByLemma18thearcsof</sup> each child value function _µj_ are produced in the order of their breakpoints, up to a global reversal according to the sign of _sj_ , so that the _dv_ breakpoint lists are available in increasing order, after reversing some of them, at a cost of _O_ ( _mv_ ). Forming _φv_ amounts to merging them, discarding the breakpoints outside (0 _,_ 1); each comparison of two breakpoints costs _O_ (1) operations by Lemma 16. We merge by a single scan that repeatedly selects the smallest among the _dv_ current heads, at a cost of _O_ ( _dvmv_ ) comparisons, while maintaining the sum of the arc coefficients incrementally: crossing a breakpoint of a child _µj_ updates the running sum by subtracting the coefficients of the arc of _µj_ that ends there and adding those of the arc that begins, at a cost of _O_ (1) operations, the initial sum costing _O_ ( _dv_ ). Several children may have a breakpoint at the same point, in which case all their updates are performed there; and consecutive intervals of the merged list carrying the same polynomial are coalesced, so that the arcs of _φv_ are maximal. The merge thus costs _O_ ( _dvmv_ + _dv_ ) operations and comparisons, including the _O_ ( _mv_ ) for reversing. For _v̸_ = _r_ , computing _µv_ then costs _O_ ( _Kv_ ) operations by Lemma 18 applied to ( _φv|_ [0 _,_ 1] _, sv_ ); its hypotheses hold because _φv|_ [0 _,_ 1] _∈Q_ (Proposition 1), its arcs have rational coefficients and its breakpoints are breakpoints of the _µj_ (Lemma 12), whose representations are provided by Lemma 18, and _sv_ = 2 _qp_ ( _v_ ) _v ∈_ Q _\ {_ 0 _}_ . By 

15

<!-- page 16 -->

Proposition 1, _Kv ≤_ 2 _|Tv| −_ 1, and 



because depth( _u_ ) _≤ n−_ 1 for every _u_ ; hence<sup>�</sup> _v∈V_<sup>_Kv_=</sup><sup>_O_(</sup><sup>_n_2).The merging is equally cheap:since</sup> _mv ≤_ 2( _|Tv|−_ 1) _≤_ 2 _n_ and<sup>�</sup> _v∈V_<sup>_dv_=</sup><sup>_n−_1, we have �</sup> _v∈V_<sup>(</sup><sup>_dvmv_+</sup><sup>_dv_)</sup><sup>_≤_(2</sup><sup>_n_+1)(</sup><sup>_n−_1) =</sup><sup>_O_(</sup><sup>_n_2).</sup> Adding the _O_ (<sup>�</sup> _v_<sup>_Kv_)operationsofthebacktrackingofLemma19,thetotalis</sup><sup>_O_(</sup><sup>_n_2)arithmetic</sup> operations and comparisons. Lemma 19 then returns an optimal solution. 

We now bound the lengths of the numbers involved. The following rationals have length polynomial in _L_ : the entries of _Q_ and _c_ ; the arc coefficients of the _φv_ and _µv_ , the coefficients of their defining quadratics and the rationals of the representations of their breakpoints, by Lemma 15; the partial sums of at most _n_ arc coefficients formed during a merge, as sums of at most _n_ such rationals; and the coordinates of _x_<sup>_⋆_</sup> and the values compared when selecting them, by Lemma 19. Every other number computed by the algorithm is obtained from these by _O_ (1) arithmetic operations: this holds for the rationals representing the auxiliary nested radicals of Lemma 17, since every endpoint there is computed from arc coefficients and breakpoints alone, and for the rationals computed within a sign determination of Lemma 16. Hence every number computed has length polynomial in _L_ . 

Finally, the operation count depends on _n_ alone and every intermediate number has length polynomial in the input length, so the algorithm is strongly polynomial. 

## **2.5 Relation to the literature** 

Kolmogorov, Pock and Rolinek [25] consider problems over a tree of the form 



and solve them by dynamic programming when the terms _hv_ are (truncated) total variation terms; Kuric, Ahmetspahic and Pock [27] extend this type of algorithm to piecewise quadratic _gv_ and _hv_ , motivated by total generalized variation models. Up to the fact that in [27] these terms are finite on R, Problem (QP) is of this form when its interaction graph is a tree: by the identity _svxp_ ( _v_ ) _xv_ = 2<sup><u>1</u></sup><sup>_sv_(</sup><sup>_x_2</sup> _p_ ( _v_ )<sup>+</sup><sup>_x_</sup> _v_<sup>2)</sup><sup>_−_</sup><sup><u>1</u></sup> 2<sup>_sv_(</sup><sup>_xv−xp_(</sup><sup>_v_))2,onecantake</sup><sup>_hv_(</sup><sup>_d_)=</sup><sup>_−_</sup> 2<sup><u>1</u></sup><sup>_svd_2,and</sup><sup>_gv_(</sup><sup>_x_)=</sup> � _qvv_ + � _u_ : _{u,v}∈E_<sup>_quv_</sup> � _x_<sup>2</sup> + _cvx_ on [0 _,_ 1] and _gv_ ( _x_ ) = + _∞_ elsewhere. The message sent from _v_ to _p_ ( _v_ ) by the dynamic program of [27] is then _µv_ ( _t_ ) _− qp_ ( _v_ ) _vt_<sup>2</sup> . For nonconvex terms, the algorithm of [27] has exponential worst-case time and memory complexity, whereas, for the terms arising from Problem (QP), the value functions have linearly many arcs (Proposition 1), and Theorem 1 gives a strongly polynomial algorithm performing _O_ ( _n_<sup>2</sup> ) operations. 

A second, more closely related, line of work concerns _convex quadratic optimization with indicator variables,_ that is, the problem 



where _Q ≻_ 0 and _λ >_ 0. When the interaction graph of _Q_ is a tree, Bhathena, Fattahi, G´omez and K¨u¸c¨ukyavuz [1] give an _O_ ( _n_<sup>2</sup> ) algorithm based on a parametric analysis of the value functions of a dynamic program over the tree. For positive definite _Q_ whose interaction graph has bounded treewidth, the same authors give a parametric dynamic program over a tree decomposition [2], whose complexity depends on structural and numerical parameters, including treewidth, volume 

16

<!-- page 17 -->

growth, conditioning and a margin parameter, and is linear in _n_ when the relevant parameters are bounded appropriately; Problem (QP), instead, is strongly _NP_ -hard already when the interaction graph has treewidth two (Theorem 3). The technique of [1] is closely related to ours. 

**Similarities.** Both algorithms process the tree from the leaves to the root. Their _parametric cost_ at _v_ , the optimal value of the subproblem on the subtree rooted at _v_ as a function of _xv_ , plays the role of our _φv_ , and their recursion is the analogue of (3): for _v̸_ = _r_ , minimizing the parametric cost at _v_ plus _qp_ ( _v_ ) _v xp_ ( _v_ ) _xv_ over _xv_ yields a function of _xp_ ( _v_ ), expressed in [1] through a Fenchel conjugate, which corresponds to our value function _µv_ . Both analyses isolate a class of piecewise quadratic functions preserved by the recursion, their _consistent_ functions, up to an indicator term, and our class _Q_ , and share three ingredients: conjugation adds at most two arcs ([1, Proposition 1] and Lemma 9); the conjugate is computed by a linear-time sweep ([1, Proposition 2, Theorem 3] and Lemmas 17 and 18); and every arc has a closed form ([1, Lemma 1] and Lemma 14). In both, the number of arcs adds at vertices with several children, which yields _O_ ( _n_<sup>2</sup> ) operations. 

**Differences.** The two works differ in the problem solved, in the role of convexity, and in the model of computation; the last two are where the main difficulties of our analysis lie. 

- ( _i_ ) _Problem structure._ Neither problem is a special case of the other. The problem of [1] is mixed-integer, with unbounded continuous variables whose support is chosen by the binary variables and penalized by _λ_<sup>_⊤_</sup> _z_ ; Problem (QP) is continuous, with variables confined to a box. Accordingly, the coordinates that are not free in Lemma 14 sit at either endpoint of their range, whereas in [1] they are all equal to zero. 

- ( _ii_ ) _Nonconvexity._ In [1], _Q ≻_ 0, so every arc of every parametric cost, up to the indicator term, is a strongly convex quadratic [1, Lemma 1], and this is why consistency is preserved along the recursion. We make no assumption on _Q_ : an arc of _φv_ may be strictly convex, affine or strictly concave, and consistency fails. What survives is the weaker property that every kink is concave (Proposition 1), which defines _Q_ and holds for the restriction to [0 _,_ 1] of every consistent function. Contact must then be excluded from the interior of strictly concave arcs (Lemma 7), and the sweep must replace every strictly concave arc by its chord (Lemma 11); both steps are vacuous in the convex setting. The count of at most one arc of _µv_ per arc of _φv_ (Lemmas 7 and 8) is the analogue of the monotonicity of their indexing function [1, Lemma 5], and holds here for arcs of any curvature. Finally, the positive definiteness of the free block becomes a conclusion instead of a hypothesis: in Lemma 14, _QS ≻_ 0 follows from Lemma 13, which makes the length bounds of Lemma 15 available. 

- ( _iii_ ) _Model of computation._ The bound _O_ ( _n_<sup>2</sup> ) of [1] counts arithmetic operations on real numbers and does not estimate the lengths of the numbers; already the normalization _qii_ = 1 made there, by _xi ← xi/_<sup>_√_</sup> _<u>qii</u>_ , takes the data out of Q. We work in the Turing model. In both settings the breakpoints are irrational already for rational data, for instance slopes of common tangents to two parabolas; we compute and compare them exactly, with _O_ (1) operations on rational numbers and no root extraction (Lemma 16), whereas [1, Section 4] reports that in floating-point arithmetic their computation becomes unstable on large trees and gives a correction step. That the numbers produced along the recursion have polynomial length is not evident from the recursion itself; we obtain it from the closed form of Lemma 14, which exhibits every arc as the value of an unconstrained quadratic minimization with a positive definite matrix (Lemma 15). 

We believe that our techniques can be applied to prove that the algorithm of [1] is in fact strongly polynomial, once we remove the normalization _qii_ = 1. Namely, by [1, Lemma 1], every 

17

<!-- page 18 -->

arc of their parametric costs is also the value of an unconstrained quadratic minimization with a positive definite matrix, so the argument of Lemma 15 bounds the lengths of its coefficients, and their breakpoints can be computed and compared exactly as in Lemma 16. 

## **2.6 Higher degree box-constrained polynomial optimization** 

Theorem 1 shows that a box-constrained quadratic program can be solved in strongly polynomialtime when the interaction graph is a forest. It is therefore natural to ask whether a similar tractability result continues to hold for polynomials of higher degree under the same sparsity assumption. The next result shows that this is not the case: already for quartic objectives, the problem becomes strongly _NP_ -hard even when the interaction graph is a path. Thus, the quadratic structure of Problem (QP), and not only the acyclicity of its interaction graph, is essential to our tractability result. 

Let _f_ ( _x_ ) =<sup>�</sup> _α∈_ Z<sup>_n_</sup> _i_ =1<sup>_xα_</sup> _i_<sup>_i_.Wedefinethe</sup><sup>_interaction_</sup> _≥_ 0<sup>_cαxα_beapolynomial,where</sup><sup>_xα_:=�</sup><sup>_n_</sup> _graph_ of _f_ as the graph _G_ = ( _V, E_ ) with vertex set _V_ = [ _n_ ], containing one vertex for each variable _xi_ , and with _{i, j} ∈ E_ for some _i̸_ = _j ∈_ [ _n_ ] if and only if there exists _α_ with _cα̸_ = 0 such that _αi >_ 0 and _αj >_ 0. Namely, two distinct vertices are adjacent if and only if the corresponding variables appear together in a monomial with nonzero coefficient. 

**Theorem 2.** _Minimizing a polynomial of degree four with integer coefficients over the unit hypercube is strongly NP-hard even when its interaction graph is a path._ 

_Proof._ Consider the decision version of the problem: given a degree four polynomial _f_ ( _x_ ) with integer coefficients and _γ ∈_ Q, decide whether 



To prove the statement, it suffices to show that this decision problem is strongly _NP_ -hard. We give a polynomial-time reduction from the strongly _NP_ -complete Product Partition problem [29]. Given positive integers _a_ 1 _, . . . , an_ , the Product Partition problem asks whether there exists a subset _S ⊆_ [ _n_ ] such that 



Define _P_ :=<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_ai_,introducethevariables</sup><sup>_x_1</sup><sup>_, . . . , x_2</sup><sup>_n∈_[0</sup><sup>_,_1],andlet</sup><sup>_x_0:=1.Considerthe</sup> polynomial 







Clearly, _f_ ( _x_ ) is a polynomial of degree four with integer coefficients. We first prove that the minimum of _f_ ( _x_ ) over [0 _,_ 1]<sup>2</sup><sup>_n_</sup> is zero if and only if the given Product Partition instance is feasible. First, suppose that _x ∈_ [0 _,_ 1]<sup>2</sup><sup>_n_</sup> satisfies _f_ ( _x_ ) = 0. Since every term in (10)–(12) is nonnegative, every squared term must vanish. From (10) we obtain _aixi_ = _xi−_ 1 for all _i ∈_ [ _n_ ]. Using _x_ 0 = 1 recursively gives 



18

<!-- page 19 -->

and in particular 



Next, from (11), for every _i ∈_ [ _n_ ] we obtain 

( _xn_ + _i − xn_ + _i−_ 1)( _xn_ + _i − a_<sup>2</sup> _i_<sup>_xn_+</sup><sup>_i−_1) = 0</sup><sup>_._</sup> 

Hence, for each _i ∈_ [ _n_ ], either _xn_ + _i_ = _xn_ + _i−_ 1 or _xn_ + _i_ = _a_<sup>2</sup> _i_<sup>_xn_+</sup><sup>_i−_1.Let</sup><sup>_S⊆_[</sup><sup>_n_]bethesetofindices</sup> for which _xn_ + _i_ = _a_<sup>2</sup> _i_<sup>_xn_+</sup><sup>_i−_1.Using(14),weobtain</sup> 



Moreover, from (12) we obtain _x_ 2 _n_ = 1, implying that 



Since all _ai_ s are positive, we deduce that<sup>�</sup> _i∈S_<sup>_ai_=�</sup> _i∈_ [ _n_ ] _\S_<sup>_ai_.</sup> Thus _S_ solves the Product Partition instance. 

Conversely, suppose that _S ⊆_ [ _n_ ] satisfies (9). Define 



Since _aj ≥_ 1 for all _j ∈_ [ _n_ ], we have _xi ∈_ (0 _,_ 1] for all _i ∈_ [ _n_ ]. For each _i ∈_ [ _n_ ], define 



Since _aj ≥_ 1, we have<sup>�</sup> _j∈S, j≤i_<sup>_a_</sup> _j_<sup>2</sup><sup>_≤_�</sup> _j∈S_<sup>_a_</sup> _j_<sup>2.From(9)itfollowsthat�</sup> _j∈S_<sup>_a_</sup> _j_<sup>2=</sup><sup>_P_.Therefore,</sup> 0 _< xn_ + _i ≤_ 1, for all _i ∈_ [ _n_ ]. We then have _x ∈_ [0 _,_ 1]<sup>2</sup><sup>_n_</sup> . From (16) it follows that 



implying that every term in (10) vanishes. Furthermore, from (17) it follows that 



Therefore, every term in (11) also vanishes. Finally, by construction we have _x_ 2 _n_ = 1, so (12) vanishes as well. Therefore _f_ ( _x_ ) = 0. 

We next examine the interaction graph of _f_ ( _x_ ). Expanding the objective function gives 



19

<!-- page 20 -->

where _x_ 0 := 1. It is then simple to see that the interaction graph of _f_ ( _x_ ) is the path _x_ 1 _−x_ 2 _−· · ·−x_ 2 _n_ . 

Finally, we verify strong _NP_ -hardness. The polynomial _f_ ( _x_ ) has 2 _n_ variables and _O_ ( _n_ ) monomials after expansion. Let _a_ max := max _i∈_ [ _n_ ] _ai_ . It follows from the above expansion that every coefficient of _f_ ( _x_ ) has absolute value at most 6 _a_<sup>4</sup> max<sup>.SinceProductPartitionisstrongly</sup><sup>_NP_-</sup> complete [29], we may restrict attention to instances for which _a_ max is polynomially bounded in _n_ . Hence all numerical coefficients of the constructed instance are polynomially bounded in its number of variables. The box bounds are 0 and 1, and we set the decision threshold to _γ_ := 0. The construction is clearly polynomial in the encoding length of the Product Partition instance. Therefore, the decision problem is strongly _NP_ -hard. 

# **3 Treewidth two: Strong** _NP_ **-hardness** 

In this section, we show that Problem (QP) is strongly _NP_ -hard even when the interaction graph has treewidth two. This result in turn implies that Theorem 1 is sharp with respect to the treewidth. Let us first give a formal definition of treewidth. Given a graph _G_ = ( _V, E_ ), a _tree decomposition_ of _G_ is a pair ( _X , T_ ), where _X_ = _{X_ 1 _, . . . , Xm}_ is a family of subsets of _V_ , called _bags_ , and _T_ is a tree with _m_ vertices, the _i_ -th vertex being associated with the bag _Xi_ , such that: 

1. _V_ =<sup>�</sup> _i∈_ [ _m_ ]<sup>_Xi_.</sup> 

2. For every edge _{u, v} ∈ E_ , there is a bag _Xi_ , _i ∈_ [ _m_ ], with _u, v ∈ Xi_ . 

3. For each vertex _v ∈ V_ , the set of all bags containing _v_ induces a connected subtree of _T_ . 

The _width_ of a tree decomposition ( _X , T_ ) is the size of its largest bag _Xi_ minus one. The _treewidth_ tw( _G_ ) of a graph _G_ is the minimum width among all possible tree decompositions of _G_ . 

We are now ready to present our _NP_ -hardness result. 

**Theorem 3.** _Problem_ (QP) _is strongly NP-hard even when the interaction graph has treewidth two. Moreover, the result holds for instances satisfying_ 



_where ∥Q∥_ max := max _p,q |Qpq| and n is the number of variables of the instance._ 

It is well-known that quadratic programming is in _NP_ [40]. Therefore, Theorem 3 implies that Problem (QP) is strongly _NP_ -complete, even if the interaction graph has treewidth two. 

_Proof._ Consider the decision version of Problem (QP): given symmetric _Q ∈_ Q<sup>_n×n_</sup> , _c ∈_ Q<sup>_n_</sup> , and _γ ∈_ Q, decide whether 



To prove the statement, it suffices to show that this decision problem is strongly _NP_ -hard. We give a polynomial-time reduction from Subset Sum [18]. Throughout this proof, _n_ denotes the number of items of the Subset Sum instance, and _N_ the number of variables of the constructed instance of Problem (QP). Given integers _a_ 1 _, . . . , an ∈_ Z _≥_ 0 and a target _T ∈_ Z _≥_ 0, the Subset Sum asks whether there exists _x ∈{_ 0 _,_ 1 _}_<sup>_n_</sup> such that 



20

<!-- page 21 -->

<!-- Start of picture text -->
B 1 B 2 Bn<br>· · ·<br>z 1 ℓ z 2 ℓ znℓ<br>· · · · · ·<br>s 1 s 2 sn− 1 sn wℓ wℓ− 1 w 1<br>(a)<br>xi 1 xi 2 xi 3 xiℓ<br>· · ·<br>ziℓ<br>· · ·<br>zi 1 zi 2 zi 3 zi,ℓ− 1<br>si− 1 si<br>(b)<br><!-- End of picture text -->

Figure 1: The interaction graph of the instance of Problem (QP) constructed in the proof of Theorem 3, drawn for _bik_ = 1 for all _i ∈_ [ _n_ ] and _k ∈_ [ _ℓ_ ]; if _bik_ = 0, the two edges of _xik_ incident to _zi,k−_ 1 and _zik_ are absent. In (a), the vertices _s_ 1 _, . . . , sn_ form a path, the vertices _w_ 1 _, . . . , wℓ_ form a path attached to _sn_ , and, for _i ≥_ 2, the vertex _ziℓ_ forms a triangle with _si−_ 1 and _si_ , while _z_ 1 _ℓ_ is adjacent to _s_ 1 alone. In either case _ziℓ_ is the unique vertex through which the block _Bi_ , depicted in (b), is attached to the rest of the graph, and the two edges leaving _ziℓ_ upwards lead to _zi,ℓ−_ 1 and _xiℓ_ . 

Define 



The cases with _T_ = 0, _U_ = 0, and _T > U_ can be decided trivially. We therefore assume that 1 _≤ T ≤ U_ . Define 



In particular, we have _D > U_ . For each _i ∈_ [ _n_ ], write the binary expansion of _ai_ as 



Similarly, write the binary expansion of _T_ as 



We construct an instance of Problem (QP) as follows. Introduce the following variables: 

- _si ∈_ [0 _,_ 1] for all _i ∈_ [ _n_ ], 

- _wk ∈_ [0 _,_ 1] for all _k ∈_ [ _ℓ_ ], 

- _xik, zik ∈_ [0 _,_ 1] for all _i ∈_ [ _n_ ] and all _k ∈_ [ _ℓ_ ]. 

21

<!-- page 22 -->

We further define _zi_ 0 := 0 for all _i ∈_ [ _n_ ], _s_ 0 := 0, and _w_ 0 := 0. Consider the following quadratic function: 



See Figure 1 for the interaction graph of the resulting instance. Every term in (20)–(24) is nonnegative over the unit box. Consequently, Ψ( _x, z, s, w_ ) _≥_ 0 for every feasible point. We first show that the minimum of Ψ is zero if and only if the original Subset Sum instance is feasible. Suppose that Ψ( _x, z, s, w_ ) = 0. Since all the terms in (20)–(24) are nonnegative over the unit box, each of them vanishes. The first term in (20) implies that _xi_ 1 _∈{_ 0 _,_ 1 _}_ for all _i ∈_ [ _n_ ]. The remaining terms in (20) imply that 



Thus, for every _i_ , there exists _x_ ¯ _i ∈{_ 0 _,_ 1 _}_ such that 



From (21), we get _zik_ =<sup><u>1</u></sup> 2<sup>(</sup><sup>_zi,k−_1 +</sup><sup>_bikx_¯</sup><sup>_i_)forall</sup><sup>_i ∈_[</sup><sup>_n_]andall</sup><sup>_k∈_[</sup><sup>_ℓ_],whichtogetherwith</sup><sup>_zi_0= 0</sup> implies that 



In particular, from (18) it follows that 



Similarly, from (23) we get _wk_ =<sup><u>1</u></sup> 2<sup>(</sup><sup>_wk−_1 +</sup><sup>_tk_)forall</sup><sup>_k∈_[</sup><sup>_ℓ_],whichtogetherwith</sup><sup>_w_0= 0implies:</sup> 



In particular, from (19) it follows that 



From (22) we get _si_ = _si−_ 1 + _ziℓ_ for all _i ∈_ [ _n_ ]. Using _s_ 0 = 0 and (25), we obtain 

22

<!-- page 23 -->

Finally, from (24) we deduce that 



Combining (26), (27), and (28) gives<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_aix_¯</sup><sup>_i_=</sup><sup>_T_.Hence</sup><sup>_x_¯</sup><sup>_∈{_0</sup><sup>_,_1</sup><sup>_}n_is a solution of the Subset</sup> Sum instance. 

Conversely, suppose that _x_ ¯ _∈{_ 0 _,_ 1 _}_<sup>_n_</sup> satisfies<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_aix_¯</sup><sup>_i_=</sup><sup>_T_.Set</sup><sup>_xik_:=</sup><sup>_x_¯</sup><sup>_i_forall</sup><sup>_i∈_[</sup><sup>_n_]and</sup> all _k ∈_ [ _ℓ_ ], and define 



It can be checked that substituting these values in (20)–(24), we get Ψ = 0. They also belong to the unit box. Indeed, for every _i_ and _k_ , 



and the same argument applies to _wk_ . Moreover, 0 _≤ si ≤ D_<sup>_<u>U</u><_1.Wehaveestablishedthatthe</sup> minimum value of Ψ( _x, z, s, w_ ) is zero if and only if the Subset Sum instance is feasible. 

We next express the objective function in the form required by Problem (QP), which does not include an additive constant. The only constant terms produced by expanding Ψ occur in (23). Since _tk ∈{_ 0 _,_ 1 _}_ , their sum is 



Define _F_ ( _x, z, s, w_ ) := Ψ( _x, z, s, w_ ) _− C_ . After expansion, _F_ can be written as 



for a symmetric integral matrix _Q_ and an integral vector _c_ , where _y ∈_ [0 _,_ 1]<sup>_N_</sup> collects all the introduced variables. Note that _Q_ is integral because every product of two distinct variables arises from squaring an affine expression and therefore has an even coefficient in _F_ . We then have 



if and only if the original Subset Sum instance is feasible. Thus, we define the decision threshold as _γ_ := _−C_ . 

We now verify strong _NP_ -hardness. The constructed instance of Problem (QP) has _N_ = 2 _nℓ_ + _n_ + _ℓ_ variables. Since 



23

<!-- page 24 -->

the constructed instance has length polynomial in the length of the Subset Sum instance. Moreover, all numerical coefficients in the resulting quadratic optimization problem are bounded independently of the Subset Sum instance. To see this, observe that each squared affine expression has coefficients in _{−_ 1 _,_ 0 _,_ 1 _,_ 2 _}_ , and every variable occurs in only a constant number of such expressions. A direct inspection of (20)–(24) gives _∥Q∥_ max _≤_ 5 and _∥c∥∞ ≤_ 4. Furthermore, _|γ|_ = _C ≤ ℓ ≤ N_ . Thus every number appearing in the constructed instance is bounded by a polynomial in the number of variables, and the decision version of Problem (QP) is therefore strongly _NP_ -hard [18]. 

It remains to establish the treewidth bound. We describe a tree decomposition for a graph that contains the interaction graph of Problem (QP) as a subgraph. Since deleting edges cannot increase treewidth, this suffices even if some quadratic coefficients cancel after expansion. For each _i ∈_ [ _n_ ], define the bag 



Arrange these bags in the path _A_ 1 _− A_ 2 _−· · · − An_ . For each _i ∈_ [ _n_ ] and _k ∈_ [ _ℓ_ ], define the bag 



Moreover, for each _i ∈_ [ _n_ ] and _k ∈_ [ _ℓ −_ 1], define the bag 



For each fixed _i_ , arrange these bags in the path _Pi_ 1 _− Ri_ 1 _− Pi_ 2 _− Ri_ 2 _−· · ·− Ri,ℓ−_ 1 _− Piℓ_ , and attach _Piℓ_ to _Ai_ . Define the bags 



and arrange these bags in the path _H_ 1 _− H_ 2 _−· · · − Hℓ_ . Finally, introduce the bag _E_ := _{sn, wℓ}_ , and attach _E_ to both _An_ and _Hℓ_ . First, it is simple to check that every variable _x, z, s, w_ appears in at least one of the bags defined above, implying that Property 1 of a tree decomposition is satisfied. Second, the variables corresponding to every quadratic term in Ψ are contained in at least one of these bags, implying that Property 2 of a tree decomposition is satisfied. It remains to verify Property 3. We do so by explicitly identifying, for each variable, all bags in which it occurs. The following cases arise: 

- ( _i_ ) variables _xik_ , _i ∈_ [ _n_ ], _k ∈_ [ _ℓ_ ]: if _k_ = 1 and _ℓ ≥_ 2, then _xi_ 1 occurs in the bags _Pi_ 1 and _Ri_ 1, which are adjacent along a path. For 2 _≤ k ≤ ℓ −_ 1, the variable _xik_ occurs in _Ri,k−_ 1, _Pik_ and _Rik_ . These three bags occur consecutively along a path as _Ri,k−_ 1 _− Pik − Rik_ . Finally, _xiℓ_ occurs exactly in _Ri,ℓ−_ 1 and _Piℓ_ , which are adjacent. If _ℓ_ = 1, then _xi_ 1 occurs only in _Pi_ 1, and the claim is immediate. 

- ( _ii_ ) variables _zik_ , _i ∈_ [ _n_ ], _k ∈_ [ _ℓ_ ]: for 1 _≤ k ≤ ℓ −_ 1, _zik_ occurs in the three bags _Pik_ , _Rik_ , and _Pi,k_ +1, which appear consecutively as _Pik − Rik − Pi,k_ +1. The variable _ziℓ_ occurs in _Piℓ_ and _Ai_ . By construction, _Piℓ_ is adjacent to _Ai_ . 

- ( _iii_ ) variables _si_ , _i ∈_ [ _n_ ]: for _i ∈_ [ _n −_ 1], the variable _si_ occurs in the two bags _Ai_ and _Ai_ +1, which are adjacent along the path _A_ 1 _− A_ 2 _−· · · − An_ . The variable _sn_ occurs in _An_ and _E_ which are adjacent by construction. 

- ( _iv_ ) variables _wk_ , _k ∈_ [ _ℓ_ ]: for _k ∈_ [ _ℓ−_ 1], the variable _wk_ occurs in _Hk_ and _Hk_ +1, which are adjacent in the path _H_ 1 _− H_ 2 _−· · · − Hℓ_ . The variable _wℓ_ occurs in _Hℓ_ and _E_ which are adjacent by construction. 

Hence property 3 of the tree decomposition holds. Every bag has cardinality at most three, and therefore the interaction graph has treewidth at most two and this completes the proof. 

24

<!-- page 25 -->

_Remark_ 2 _._ The machinery in the proof of Theorem 3 is needed to establish _strong NP_ -hardness. If one were interested only in _NP_ -hardness, a substantially simpler construction would suffice. Indeed, given a Subset Sum instance _a_ 1 _, . . . , an, T_ , one may set _U_ :=<sup>�</sup><sup>_n_</sup> _i_ =1<sup>_ai_,introduceonly</sup> variables _xi, si ∈_ [0 _,_ 1], with _s_ 0 := 0, and consider the problem of minimizing 



The objective function has minimum value zero if and only if the Subset Sum instance is feasible, and its interaction graph has treewidth at most two, with bags _{si−_ 1 _, si, xi}_ , _i ∈_ [ _n_ ]. This construction, however, uses the integers _ai_ and _U_ directly as coefficients and therefore establishes only weak _NP_ -hardness. The bit-serial construction used in the proof of Theorem 3 replaces these large numerical coefficients by polynomially many local relations with bounded coefficients, thereby transferring the information contained in the binary representations of the input integers from coefficient magnitude to the combinatorial structure of the instance. This idea is closely related to the bounded-coefficient encoding used by Eisenbrand et al. [16] in their study of integer programming (Section 5.2 of [16]). 

Cifuentes and Parrilo [6] show that checking the feasibility of quadratic polynomial systems is _NP_ -hard even when the interaction graph is a path, using a reduction from Subset Sum (Example 1 in [6]). Their construction retains the potentially large Subset Sum integers as coefficients and therefore yields only weak _NP_ -hardness. Note that the technique used in the proof of Theorem 3 does not directly strengthen their result while preserving treewidth at most one: each bit-serial relation induces a triangle in the associated graph. Namely, the resulting construction has treewidth two. However, interestingly, the proof technique of Theorem 2 can be used to prove that checking the feasibility of quadratic polynomial systems is strongly _NP_ -hard even when the interaction graph is a path. There is also a close connection between our result and the construction of Bienstock and Mu˜noz [3]. Their construction yields weak _NP_ -hardness for a polynomial-feasibility problem whose interaction graph has treewidth two. In fact, replacing the large coefficients in the Bienstock–Mu˜noz construction by the bit-serial encoding used in Theorem 3, we deduce that their polynomial-feasibility problem is strongly _NP_ -hard. 

# **4 Larger treewidths: A polynomial-time solvable class** 

In this section, we obtain sufficient conditions for the polynomial-time solvability of Problem (QP) for classes of instances whose interaction graphs may have unbounded treewidth. The key idea is that there always exists an optimal solution to Problem (QP) in which every variable with a nonpositive quadratic coefficient is binary. This allows us to separate the problem into a combinatorial part and a continuous part, and to exploit the tractability of the corresponding components together with suitably simple interactions between them. We first introduce some terminology and tools that will be used in the proofs of our results. 

We make use of the following celebrated result in discrete optimization that is concerned with tractability of binary optimization problems whose interaction graph has bounded treewidth. In the following, by poly( _x, y_ ) we mean a polynomial function in _x, y_ . 

**Proposition 2** ([8]) **.** _Consider a binary optimization problem_ 



25

<!-- page 26 -->

_where Sℓ ⊆ V and fℓ_ : _{_ 0 _,_ 1 _}_<sup>_Sℓ_</sup> _→_ Q _for every ℓ ∈_ [ _m_ ] _. Define the interaction graph G_ = ( _V, E_ ) _by letting {i, j} ∈ E whenever i, j ∈ Sℓ for some ℓ ∈_ [ _m_ ] _. If_ tw( _G_ ) = _κ, then the problem can be solved by dynamic programming in_ 2<sup>_O_(</sup><sup>_κ_)</sup> poly( _|V |, m_ ) _operations, provided that the functions fℓ can be evaluated in polynomial time. In particular, if κ ∈ O_ (log poly( _|V |, m_ )) _, then the problem can be solved in polynomial time._ 

## **4.1 Hyperplane arrangements and the essential rank** 

Hyperplane arrangements [38] are a useful geometric tool to partition the space into finitely many polyhedral regions. When the geometry of the hyperplanes is sufficiently low-dimensional, the number of such regions can be polynomial rather than exponential. We use this idea to reduce the number of cases that must be considered in our algorithm. In the following, we provide a brief overview of the results that we need to prove our result. 

Let _H_ = _{H_ 1 _, . . . , HM }_ be a collection of hyperplanes in R<sup>_d_</sup> , where _Hi_ = _{x ∈_ R<sup>_d_</sup> : _a_<sup>_⊤_</sup> _i_<sup>_x_=</sup><sup>_bi}_</sup> and _ai̸_ = 0. The _arrangement_ generated by _H_ , denoted by _A_ ( _H_ ), is the collection of connected components of 



The elements of _A_ ( _H_ ) are called the _cells_ of the arrangement. For every cell _R ∈A_ ( _H_ ), the sign of _a_<sup>_⊤_</sup> _i_<sup>_x −bi_isconstanton</sup><sup>_R_forevery</sup><sup>_i ∈_[</sup><sup>_M_].Consequently,</sup> 



for suitable signs _σi ∈{−_ 1 _,_ +1 _}_ . In particular, every cell is an open polyhedron. Moreover, by Lemma 2.5 in [14] the number of cells satisfies 



By Theorem 3.3 in [14], an arrangement _A_ ( _H_ ) of hyperplanes in R<sup>_d_</sup> can be constructed in time _O_ ( _M_<sup>_d_</sup> ). This implies that if _d ∈ O_ (1), then the cells of the arrangement can be computed in polynomial time. The upper bound on the number of cells given by (29) can be improved using the concept of essential rank. The _essential rank_ of _H_ , denoted by _ρ_ , is the dimension of the linear space spanned by the normals of the hyperplanes in the arrangement [38]. Define _W_ := span _{ai_ : _i ∈_ [ _M_ ] _}_ . We then have _ρ_ := dim( _W_ ). An arrangement is essential when _ρ_ is equal to the dimension of the ambient space. It then follows that _HW_ := _{H ∩ W_ : _H ∈H}_ is an essential arrangement in _W_ . Stanley [38] shows that the number of cells of _H_ is equal to the number of cells of _HW_ . This together with (29) implies that 



## **4.2 A sufficient condition for polynomial-time solvability** 

Let _G_ = ( _V, E_ ) be a graph. Recall that for a subset _S ⊆ V_ , we denote by _GS_ the subgraph of _G_ induced by _S_ . Consider a vertex _v ∈ V_ . We define the _neighborhood_ of _v_ in _G_ as 



26

<!-- page 27 -->

<!-- Start of picture text -->
(a) (b)<br><!-- End of picture text -->

Figure 2: Two families of interaction graphs illustrating the application of Theorem 4. In both cases, _V_<sup>+</sup> consists of a single black vertex, the vertices in _NG_ ( _V_<sup>+</sup> ) are depicted in gray, and the remaining vertices are depicted in white. Moreover, we assume that _|NG_ ( _V_<sup>+</sup> ) _| ∈_ Θ( _|V |_ ). In (a), each connected component _D_ of _GV −_ is a path. Therefore, tw( _GV −_ ) = 1 and for each connected component _D_ we have _|D ∩ NG_ ( _V_<sup>+</sup> ) _|_ = 2. Thus all the assumptions of Theorem 4 are satisfied. In (b), _GV −_ is connected with a unique connected component _D_ , and therefore _|D ∩ NG_ ( _V_<sup>+</sup> ) _|_ = _|NG_ ( _V_<sup>+</sup> ) _| ∈_ Θ( _|V |_ ), implying that Theorem 4 does not apply. Part (a) also satisfies the assumptions of Corollary 3 because _|V_<sup>+</sup> _|_ = 1. 

Similarly, for a subset _S ⊆ V_ , we define the neighborhood of _S_ in _G_ as: 



We are now ready to present the main result of this section. Figure 2 demonstrates the application of the theorem. 

**Theorem 4.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _}, and V_<sup>_−_</sup> := _V \ V_<sup>+</sup> _. Suppose that the following conditions hold:_ 

_1._ tw( _GV −_ ) _∈ O_ (log _|V |_ ) _and for every connected component D of GV −, we have_ 



_2. For every connected component C of GV_ + _and every d ∈_ Q<sup>_C_</sup> _, the optimization problem_ 



_can be solved in time polynomial in L_ + _⟨d⟩._ 

_3._ rank( _QV_ + _,NG_ ( _V_ +)) _∈ O_ (1) _._ 

_Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ It can be checked that there exists an optimal solution _x_<sup>_∗_</sup> of Problem (QP) with _x_<sup>_∗_</sup> _i_<sup>_∈{_0</sup><sup>_,_1</sup><sup>_}_</sup> for all _i ∈ V_<sup>_−_</sup> . Therefore, it suffices to solve the following mixed-binary quadratic program: 



27

<!-- page 28 -->

Denote by _f_ ( _x_ ) the objective function of Problem (32). Let _D_ 1 _, . . . , Dp_ denote the connected components of _GV −_ and for each _k ∈_ [ _p_ ], define _Ak_ := _Dk ∩ NG_ ( _V_<sup>+</sup> ) and _Fk_ := _Dk \ Ak_ . Since _D_ 1 _, . . . , Dp_ are the connected components of _GV −_ , there are no bilinear terms _xixj_ in _f_ ( _x_ ) with _i ∈ Dk_ , _j ∈ Dℓ_ with _k̸_ = _ℓ ∈_ [ _p_ ]. Hence the objective function can be written as: 



where 



and 



Now fix _xV_ + _∈_ [0 _,_ 1]<sup>_V_+</sup> . Then minimizing over the binary variables _xV −_ decomposes over the connected components _Dk_ , _k ∈_ [ _p_ ]: 



where 

Fix _k ∈_ [ _p_ ]. For each _z ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> , define 

where _gk_ ( _z, w_ ) denotes the value of _gk_ ( _xDk_ ) after letting _xAk_ = _z_ and _xDk\Ak_ = _w_ . More explicitly, 

_gk_ ( _z, w_ ) = _w_<sup>_⊤_</sup> _QFk w_ + ( _cFk_ + 2 _QFk,Ak z_ )<sup>_⊤_</sup> _w_ + _z_<sup>_⊤_</sup> _QAk z_ + _c_<sup>_⊤_</sup> _Ak_<sup>_z._</sup> 

Therefore, the interaction graph of the binary quadratic optimization problem in (33) is _GFk_ . Since _GFk_ is a subgraph of _GDk_ , from assumption 1 it follows that tw( _GFk_ ) _≤_ tw( _GDk_ ) _≤_ tw( _GV −_ ) _∈ O_ (log( _|V |_ )). Therefore, by Proposition 2, for every fixed _z ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> , the value _µk_ ( _z_ ) can be computed in time polynomial in the input length. Moreover, since by assumption 1, we have _|Ak| ∈ O_ (log _|V |_ ), all values of _µk_ ( _z_ ), _z ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> can be computed in time polynomial in _|V |_ . Finally, since _p ≤|V |_ , values of _µk_ ( _z_ ), _z ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> for all _k ∈_ [ _p_ ] can be computed in polynomial time. 

For each _z ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> , define 



Then we have 



Therefore, Problem (32) is equivalent to the following optimization problem: 



So far, for _k ∈_ [ _p_ ], we denoted by _z_ a point in _{_ 0 _,_ 1 _}_<sup>_Ak_</sup> . From now on, it will be useful to keep explicitly the dependence on _k_ and we denote it instead by _zk_ . 

28

<!-- page 29 -->

**Claim 1.** _We can compute in time polynomial in |V | a set_ 



_of cardinality polynomial in |V | such that Problem_ (35) _is equivalent to the following optimization problem:_ 



_Proof of claim._ The function _θk_ ( _xV_ +) is the minimum of finitely many affine functions of _xV_ +. We partition R<sup>_V_+</sup> into regions over which, for each _k ∈_ [ _p_ ], the minimizing affine function is fixed. Such changes can occur only at points where two affine functions become equal. Therefore, for each _k ∈_ [ _p_ ] and every distinct pair _zk, zk_<sup>_′∈{_0</sup><sup>_,_1</sup><sup>_}Ak_,wedefinethehyperplane</sup> 



If _bk_ ( _zk_ ) = _bk_ ( _zk_<sup>_′_)then</sup><sup>_Hk,z_</sup> _k_<sup>_,z_</sup> _k_<sup>_′_eitherdefinestheemptysetorisallofR</sup><sup>_V_+,andthereforedoesnot</sup> create a cell boundary. Hence, in the arrangement, we keep only the pairs for which _bk_ ( _zk_ ) _̸_ = _bk_ ( _zk_<sup>_′_).</sup> Thus, let 



Define 



Then 



For any _zk̸_ = _zk_<sup>_′∈{_0</sup><sup>_,_1</sup><sup>_}Ak_,from(34)itfollowsthat</sup> 



Since _Ak ⊆ NG_ ( _V_<sup>+</sup> ), it follows that _bk_ ( _zk_ ) _− bk_ ( _zk_<sup>_′_)</sup><sup>_∈L_.Thus,everyhyperplanenormalinthe</sup> arrangement belongs to _L_ , implying that the essential rank _ρ_ of _H_ is upper bounded by _r_ . Therefore, by Lemma 2.5 in [14] and Section 1.1 of [38] it follows that 



From (37) and (38), it follows that _|H| ≤_<sup>�</sup><sup>_p_</sup> _k_ =1 �2 _|Ak_ 2 _|_ �. Since by assumption 1, we have _|Ak| ∈ O_ (log _|V |_ ) for all _k_ , and _p ≤|V |_ , we deduce that _|H| ∈|V |_<sup>_O_(1)</sup> . Moreover, by assumption 3, we have _r ∈ O_ (1). Therefore, the number of cells of _A_ ( _H_ ) is polynomial in _|V |_ . Let _W_ denote the linear space spanned by the normals of the hyperplanes in _H_ . Then dim( _W_ ) = _ρ ≤ r_ . By the essentialization argument given above, the cells of _A_ ( _H_ ) are in one-to-one correspondence with the cells of the essentialized arrangement _HW_ := _{H ∩ W_ : _H ∈H}_ . Since _ρ ∈ O_ (1) and _|H| ∈|V |_<sup>_O_(1)</sup> , by Theorem 3.3 in [14], applied to the arrangement _HW_ in the _ρ_ -dimensional space _W_ , these cells can be computed in time polynomial in _|V |_ . 

29

<!-- page 30 -->

Next, fix one cell _R ∈A_ ( _H_ ). By definition of the arrangement, for every _k ∈_ [ _p_ ], the ordering of the affine functions _µk_ ( _zk_ ) + _bk_ ( _zk_ )<sup>_⊤_</sup> _xV_ +, _z ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> , is constant on _R_ . Hence, for every _k ∈_ [ _p_ ], there exists _z_ ˜ _k ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> such that 



For each cell _R ∈A_ ( _H_ ) we then add (˜ _z_ 1 _, . . ._ ˜ _zp_ ) _∈{_ 0 _,_ 1 _}_<sup>_A_1</sup> _× · · · × {_ 0 _,_ 1 _}_<sup>_Ap_</sup> to the set _Z_ . Since _|Z| ≤|A_ ( _H_ ) _|_ , it follows that _|Z| ∈|V |_<sup>_O_(1)</sup> and since _ρ ∈ O_ (1), the cells and hence _Z_ can be computed in polynomial time. We now show that this construction of _Z_ yields the equivalence between Problems (35) and (36). Fix _xV_ + _∈_ [0 _,_ 1]<sup>_V_+</sup> . Define 



and 



for _z_ = ( _z_ 1 _, . . . , zp_ ) _∈ Z_ , so that _φ_ is the objective value of Problem (35) and _ψz_ , for _z ∈ Z_ , is the inner objective value of Problem (36). For every _k ∈_ [ _p_ ] and every _zk ∈{_ 0 _,_ 1 _}_<sup>_Ak_</sup> , by definition of _θk_ we have 



Summing over _k_ and adding _f_ +( _xV_ +) gives _ψz_ ( _xV_ +) _≥ φ_ ( _xV_ +) for all _z ∈ Z_ . Denote by _R_ the closure of the cell _R_ . Since 



there is a cell _R_ with _xV_ + _∈ R_ . Let _z_ ˜ = (˜ _z_ 1 _, . . . ,_ ˜ _zp_ ) _∈ Z_ be the tuple added to _Z_ for this cell _R_ , which by construction satisfies _θk_ ( _y_ ) = _µk_ (˜ _zk_ ) + _bk_ (˜ _zk_ )<sup>_⊤_</sup> _y_ for all _y ∈ R_ and for all _k ∈_ [ _p_ ]. Both sides of this identity are continuous functions of _y_ , so the identity extends from _R_ to its closure _R_ , and in particular it holds at _y_ = _xV_ +. Hence _φ_ ( _xV_ +) = _ψz_ ˜( _xV_ +). Therefore, 



Taking the minimum with respect to _xV_ + _∈_ [0 _,_ 1]<sup>_V_+</sup> on both sides, and using that _Z_ is finite so that the minimum over _xV_ + and the minimum over _z ∈ Z_ can be interchanged, we obtain 



which is exactly the statement that Problems (35) and (36) are equivalent. 

Therefore, for every _z_ = ( _z_ 1 _, . . . , zp_ ) _∈ Z_ , we solve the inner box-constrained quadratic program in (36), namely: 

and we denote by _fz_<sup>_∗_itsoptimalvalue.Forfixed</sup><sup>_z∈Z_,define</sup> 



30

<!-- page 31 -->

Then Problem (40) can be written as 



Let _C_ 1 _, . . . , Cs_ denote the connected components of _GV_ +. Since there are no bilinear terms _xixi′_ with _i ∈ Cj_ and _i_<sup>_′_</sup> _∈ Cℓ_ for _j̸_ = _ℓ_ , we have 



Therefore, the optimal value _fz_<sup>_∗_ofProblem(40)isgivenby</sup> 



The length of _dz_ is polynomial in the input length, since _dz_ is obtained by summing polynomially many rational vectors whose entries are coefficients of the objective function. Hence, by assumption 2, each of the above box-constrained quadratic programs can be solved in time polynomial in the input length. Since _s ≤|V |_ , it follows that _fz_<sup>_∗_canbecomputedinpolynomialtimeforevery</sup> _z ∈ Z_ . The optimal value _f_<sup>_∗_</sup> of Problem (35) is then given by 



Since _|Z| ∈|V |_<sup>_O_(1)</sup> , we conclude that Problem (QP) can be solved in polynomial time in the input length. 

The three assumptions of Theorem 4 control three different sources of complexity in Problem (QP). Assumption 1 concerns the _combinatorial_ part of the problem. The subgraph induced by the binary variables has logarithmic treewidth, and each of its connected components _D_ interacts with the continuous variables through only _|D ∩ NG_ ( _V_<sup>+</sup> ) _| ∈ O_ (log _|V |_ ) binary variables. Consequently, after fixing these interface variables, the remaining binary subproblem on each component can be solved in polynomial time. Assumption 2 concerns the _continuous_ part. Once the binary choices are fixed, the problem over _V_<sup>+</sup> decomposes over the connected components _C_ of _GV_ +, and the box-constrained quadratic problem associated with each such component must remain polynomial-time solvable under an arbitrary perturbation of its linear term. Finally, assumption 3 controls the _interaction_ between the binary and continuous parts. Although the binary variables may interact with many variables in _V_<sup>+</sup> , the vectors describing these interactions span a space of constant dimension. This low-dimensional coupling is what allows the exponentially many possible combinations of binary choices to be reduced, through the hyperplane-arrangement argument, to polynomially many relevant combinations. Assumptions 1 and 3 of Theorem 4 are structural conditions that can be verified directly from the interaction graph and the matrix _Q_ , respectively. In contrast, assumption 2 is less explicit, as it requires polynomial-time solvability of a family of box-constrained quadratic programs for every choice of the linear term. A simple sufficient condition for assumption 2 is _QC ⪰_ 0 for every connected component _C_ of _GV_ +, in which case each of these problems is convex. We next identify additional sufficient conditions under which assumption 2 holds. To this end, we use the following result from [22]. 

31

<!-- page 32 -->

**Lemma 20** ([22]) **.** _Consider Problem_ (QP) _and let κ ∈{_ 0 _, . . . , n −_ 1 _} be the smallest integer such that every_ ( _n − κ_ ) _×_ ( _n − κ_ ) _principal submatrix of Q is positive semidefinite. If no such integer exists, set κ_ := _n. Then Problem_ (QP) _can be solved in time_ 



_if κ ≥_ 1 _, and in time_ poly( _L_ ) _if κ_ = 0 _._ 

Notice that _κ_ = 0 in Lemma 20 corresponds to the convex case, while if _κ ≥_ 1, then Problem (QP) is not convex. Lemma 20 implies that if _κ ∈ O_ (1), then Problem (QP) can be solved in polynomial time. We then obtain the following corollary of Theorem 4. 

**Corollary 1.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _}. Let C_ 1 _, . . . , Cs denote the connected components of GV_ + _. For each j ∈_ [ _s_ ] _, let κj be the parameter defined in Lemma 20 for the matrix QCj . Suppose that assumptions 1 and 3 of Theorem 4 are satisfied. Moreover, assume that for each j ∈_ [ _s_ ] _, at least one of the following conditions holds:_ 





_Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ To prove the statement, it suffices to verify assumption 2 of Theorem 4. Fix _j ∈_ [ _s_ ] and an arbitrary _d ∈_ Q<sup>_Cj_</sup> , and consider the problem 



If part (a) holds; i.e., rank( _QCj_ ) _∈ O_ (1), then by Theorem 1 in [20], Problem (42) can be solved in polynomial time. If part (b) holds; i.e., _GCj_ is a tree, then by Theorem 1, Problem (42) can be solved in polynomial time. Suppose now that condition (c) holds. Notice that _κj_ depends only on the quadratic matrix _QCj_ and is therefore unchanged when the linear coefficient is replaced by the arbitrary vector _d_ . If _κj_ = 0, Lemma 20 implies that Problem (42) can be solved in time polynomial in _L_ + _⟨d⟩_ . Suppose that _κj ≥_ 1. By Lemma 20, Problem (42) can be solved in time 



Since _κj ≤|Cj|_ , we have _κj_ + 1 _≤_ 2<sup>_κj_</sup> _≤_ �1 +<sup>_<u>|C</u>_</sup> _κj_<sup>_<u>j|</u>_</sup> <u>�</u> _κj_ . Moreover, setting _t_ := _|Cj|/κj ≥_ 1, we have 2 _et ≤_ 8 _t ≤_ (1 + _t_ )<sup>3</sup> , and hence 1 +<sup>_<u>|Cj|</u>_</sup> � 2 _eκ|Cj_ _<u>j |</u>_ � _κj ≤_ � _κj_ �3 _κj_ . Therefore, 



By condition (c), 1 +<sup>_<u>|Cj|</u>_</sup> � _κj_ �4 _κj ∈|V |O_ (1). It then follows that for every _j ∈_ [ _s_ ] and every _d ∈_ Q _Cj_ , Problem (42) can be solved in time polynomial in _L_ + _⟨d⟩_ , implying that assumption 2 of Theorem 4 is satisfied and this completes the proof. 

32

<!-- page 33 -->

Consider condition (c) of Corollary 1. As detailed in [22], this condition has a natural interpretation in terms of the value of _κj_ relative to the size of _Cj_ . In particular, condition (c) is automatically satisfied if _|Cj| ∈ O_ (log _|V |_ ), regardless of the value of _κj_ , and it is also automatically satisfied if _κj ∈ O_ (1) regardless of the size of _|Cj|_ . 

Clearly, assumption 3 of Theorem 4 depends on the matrix _Q_ . We next obtain a sufficient condition that is independent of the coefficients of the objective function. Let _H_ be the bipartite graph with bipartition _V_<sup>+</sup> and _NG_ ( _V_<sup>+</sup> ) and edge set 



Thus, the edges of _H_ correspond to the nonzero entries of _QV_ + _,NG_ ( _V_ +). Let _ν_ ( _H_ ) denote the cardinality of a maximum matching of _H_ . By Theorem 1 in [15], we have 



Since _H_ is bipartite, K¨onig’s theorem (see Theorem 2.1.1 in [13]) implies _ν_ ( _H_ ) = _τ_ ( _H_ ), where _τ_ ( _H_ ) denotes the minimum cardinality of a vertex cover of _H_ . Therefore, we obtain the following result: 

**Corollary 2.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _}. Let H be the bipartite graph with bipartition V_<sup>+</sup> _and NG_ ( _V_<sup>+</sup> ) _and with the edge set defined by_ (43) _. Suppose that assumptions 1 and 2 of Theorem 4 are satisfied. Moreover, suppose that the minimum cardinality τ_ ( _H_ ) _of a vertex cover of H satisfies τ_ ( _H_ ) _∈ O_ (1) _. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

By construction we have 



Therefore, in the special case where _|V_<sup>+</sup> _| ∈ O_ (1), the assumptions of Theorem 4 can be simplified to obtain the following result: 

**Corollary 3.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _}. Suppose that |V_<sup>+</sup> _| ∈ O_ (1) _and that assumption 1 of Theorem 4 is satisfied. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ It suffices to show that assumptions 2 and 3 of Theorem 4 are satisfied. Since _|V_<sup>+</sup> _| ∈ O_ (1), every connected component _C_ of _GV_ + has constant size. Hence, by Lemma 20 the boxconstrained quadratic problem associated with _C_ can be solved in polynomial time for every linear coefficient, and assumption 2 of Theorem 4 is satisfied. Finally, rank( _QV_ + _,NG_ ( _V_ +)) _≤|V_<sup>+</sup> _| ∈ O_ (1), so assumption 3 is also satisfied. The result then follows. 

The following results are concerned with special cases where the vertex sets _V_<sup>+</sup> and _V_<sup>_−_</sup> are highly structured. 

**Corollary 4.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Suppose that V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _} is a vertex cover of G. Suppose that assumptions 2 and 3 of Theorem 4 are satisfied. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ It suffices to show assumption 1 of Theorem 4 holds. Since _V_<sup>+</sup> is a vertex cover, _V_<sup>_−_</sup> := _V \ V_<sup>+</sup> is a stable set. Hence, every connected component _D_ of _GV −_ consists of a single vertex, implying that tw( _GV −_ ) = 0 and _|D ∩ NG_ ( _V_<sup>+</sup> ) _| ≤_ 1 for every connected component _D_ of _GV −_ . 

33

<!-- page 34 -->

**Corollary 5.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Suppose that V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _} is a stable set of G. Suppose that assumptions 1 and 3 of Theorem 4 are satisfied. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ It suffices to show that assumption 2 of Theorem 4 is satisfied. Since _V_<sup>+</sup> is a stable set, every connected component _C_ of _GV_ + consists of a single vertex. The result then follows. Consider a bipartite graph _G_ with bipartition _V_<sup>+</sup> _, V_<sup>_−_</sup> . Then both _V_<sup>+</sup> and _V_<sup>_−_</sup> are stable sets, and every connected component of both _GV_ + and _GV −_ consists of a single vertex. Therefore, the following result is immediate from Corollary 1. **Corollary 6.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _} and V_<sup>_−_</sup> := _V \ V_<sup>+</sup> _. Suppose that G is bipartite with bipartition V_<sup>+</sup> _, V_<sup>_−_</sup> _and_ rank( _QV_ + _,NG_ ( _V_ +)) _∈ O_ (1) _. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

The next result considers the case where every vertex in _V_<sup>_−_</sup> has degree at most two in _G_ . 

**Corollary 7.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _} and V_<sup>_−_</sup> := _V \ V_<sup>+</sup> _. Suppose that every vertex in V_<sup>_−_</sup> _has degree at most two in G. Moreover, assume that assumptions 2 and 3 of Theorem 4 are satisfied. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ It suffices to show that assumption 1 of Theorem 4 is satisfied. Let _D_ 1 _, . . . , Dp_ denote the connected components of _GV −_ and as before, for each _k ∈_ [ _p_ ], define _Ak_ := _Dk ∩ NG_ ( _V_<sup>+</sup> ). Since every vertex in _V_<sup>_−_</sup> has degree at most two in _G_ , every connected component _Dk_ of _GV −_ is either a path, a cycle, or an isolated vertex. If _Dk_ is a cycle, then every vertex of _Dk_ has two neighbors in _Dk_ . Therefore, no vertex of _Dk_ can be adjacent to a vertex in _V_<sup>+</sup> , since otherwise its degree in _G_ would be at least three. Hence, in this case _Ak_ = _∅_ . If _Dk_ is a path, then only the endpoints of the path can be adjacent to vertices in _V_<sup>+</sup> . Indeed, every internal vertex of the path already has two neighbors in _Dk_ and therefore cannot have an additional neighbor in _V_<sup>+</sup> . Hence, in this case _|Ak| ≤_ 2. Finally, if _Dk_ is an isolated vertex, then _|Ak| ≤_ 1. Therefore, _|Ak| ≤_ 2 for all _k ∈_ [ _p_ ]. Moreover, since every _Dk_ is a path, a cycle, or an isolated vertex, we have tw( _GV −_ ) _≤_ 2. Therefore, assumption 1 of Theorem 4 is satisfied and this completes the proof. 

The following example demonstrated that our sufficient conditions establish polynomial-time solvability of some class of nonconvex box-constrained quadratic programs for which the Hessian is full-row rank and the treewidth of the interaction graph is unbounded. 

**Example 1.** For each _m ≥_ 1, consider an instance of Problem (QP) with 



where _Im_ is an _m × m_ identity matrix, _Jm_ is an _m × m_ matrix of all ones, and _c_ is an arbitrary rational vector. It can be checked that _Q_ is indefinite and has full-row rank 2 _m_ . The interaction graph in this case is the complete bipartite graph _Km,m_ with bipartition _V_<sup>+</sup> and _V_<sup>_−_</sup> . We then have tw( _Km,m_ ) = _m_ . Moreover, _QV_ + _,V −_ = _Jm_ , implying that rank( _QV_ + _,V −_ ) = 1. Therefore, all assumptions of Corollary 6 are satisfied and hence, Problem (QP) can be solved in polynomial time in the input length. 

34

<!-- page 35 -->

## **4.3 A more general scheme** 

In [22], the author obtains a sufficient condition under which Problem (QP) can be solved in polynomial time. Next we state this result in a slightly more general form. The proof however follows directly from the proof of Theorem 1 in [22]. 

**Theorem 5** ([22]) **.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _} and V_<sup>_−_</sup> := _V \ V_<sup>+</sup> _. Let C_ 1 _, . . . , Cs denote the connected components of GV_ + _. Let G_<sup>¯</sup> _be the graph on V_<sup>_−_</sup> _obtained from GV − by making NG_ ( _Cj_ ) _a clique for every j ∈_ [ _s_ ] _. Suppose that the following conditions hold:_ 

_1._ tw( _G_<sup>¯</sup> ) _∈ O_ (log _|V |_ ) _._ 

_2. For each j ∈_ [ _s_ ] _and every d ∈_ Q<sup>_Cj_</sup> _, problem_ (42) _can be solved in time polynomial in L_ + _⟨d⟩. Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Remark_ 3 _._ Theorems 4 and 5 are incomparable. First, assumption 2 of Theorem 4 and that of Theorem 5 are identical. Second, assumption 1 of Theorem 5 implies that _|NG_ ( _Cj_ ) _| ∈ O_ (log _|V |_ ) for all _j ∈_ [ _s_ ]. To see this, observe that each _NG_ ( _Cj_ ) is a clique in _G_<sup>¯</sup> and hence we have _|NG_ ( _Cj_ ) _| ≤_ tw( _G_<sup>¯</sup> )+1 _∈ O_ (log _|V |_ ). That is, all continuous components have _small neighborhoods_ , an assumption that does not need to hold in Theorem 4. To see this, for each _m ≥_ 1, let _V_<sup>+</sup> = _{u}_ and _V_<sup>_−_</sup> = _{v_ 1 _, . . . , vm}_ . Assume that _V_<sup>_−_</sup> is a stable set and _u_ is adjacent to every vertex in _V_<sup>_−_</sup> . The connected components of _GV −_ are the singletons _{vi}_ , and hence tw( _GV −_ ) = 0 and _|D ∩ NG_ ( _V_<sup>+</sup> ) _|_ = 1 for every connected component _D_ of _GV −_ . The unique connected component of _GV_ + is the singleton _{u}_ , and rank( _QV_ + _,NG_ ( _V_ +)) _≤_ 1. Thus, all assumptions of Theorem 4 are satisfied. Now consider Theorem 5. We have _NG_ ( _V_<sup>+</sup> ) = _NG_ ( _u_ ) = _V_<sup>_−_</sup> , implying that _G_<sup>¯</sup> = _Km_ . Therefore, tw( _G_<sup>¯</sup> ) = _m −_ 1, so assumption 1 of Theorem 5 is violated. Consequently, Theorem 4 does not follow from Theorem 5. Conversely, for each _m ≥_ 1, let _V_<sup>+</sup> := _{p_ 1 _, . . . , pm}_ and _V_<sup>_−_</sup> := _{z_ 1 _, . . . , zm_ +1 _}_ . Let _GV −_ be the path _z_ 1 _− z_ 2 _−· · · − zm_ +1, let _V_<sup>+</sup> be a stable set, and let _pi_ be adjacent to _zi_ and _zi_ +1 for every _i ∈_ [ _m_ ]. The connected components of _GV_ + are the singletons _Ci_ := _{pi}_ , and _NG_ ( _Ci_ ) = _{zi, zi_ +1 _}_ . Since _{zi, zi_ +1 _}_ is already an edge of _GV −_ , making _NG_ ( _Ci_ ) a clique adds no edge to _GV −_ . Hence _G_ ¯ = _GV −_ , and therefore tw( ¯ _G_ ) = 1. Moreover, each _Ci_ is a singleton, so assumption 2 of Theorem 5 is satisfied. Thus, Theorem 5 applies. On the other hand, _GV −_ is connected, so it has a single connected component _D_ = _V_<sup>_−_</sup> . Moreover, every vertex of _V_<sup>_−_</sup> is adjacent to a vertex in _V_<sup>+</sup> , and hence _D ∩ NG_ ( _V_<sup>+</sup> ) = _V_<sup>_−_</sup> . Therefore, _|D ∩ NG_ ( _V_<sup>+</sup> ) _|_ = _m_ + 1 = Θ( _|V |_ ), and assumption 1 of Theorem 4 is violated. Consequently, Theorem 5 does not follow from Theorem 4. 

The proof techniques of Theorems 4 and 5 are fundamentally different. To prove Theorem 4, we first eliminate each binary component _Dk \ Ak_ , _k ∈_ [ _p_ ] and subsequently add a clique on _Ak_ . This is a polynomial-time operation thanks to the two key facts in assumption 1. In contrast, to prove Theorem 5, the author first eliminates each continuous component _Cj_ , _j ∈_ [ _s_ ] and subsequently adds a clique _NG_ ( _Cj_ ) to graph _G_ . This step can be performed in polynomial time, because from assumption 1 of Theorem 5, it follows that _|NG_ ( _Cj_ ) _| ∈ O_ (log _|V |_ ) for all _j ∈_ [ _s_ ]. The incomparability of Theorems 4 and 5 suggests combining the two elimination schemes. Namely, for an instance of Problem (QP) that does not satisfy the assumptions of either theorem, we first eliminate a subset of continuous components _Cj_ of _GV_ + with _|NG_ ( _Cj_ ) _| ∈ O_ (log _|V |_ ) using the technique of Theorem 5 and then apply Theorem 4 to the remaining graph. 

**Theorem 6.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _} and V_<sup>_−_</sup> := _V \ V_<sup>+</sup> _. Let C_ 1 _, . . . , Cs denote the connected components of GV_ + _. Suppose that the following conditions hold:_ 

35

<!-- page 36 -->

_1. There exists a subset J ⊆_ [ _s_ ] _such that, letting R_ := _V_<sup>+</sup> _\_<sup>�</sup> _j∈J_<sup>_CjandlettingG_�</sup><sup>_bethegraph_</sup> _on V_<sup>_−_</sup> _obtained from GV − by making NG_ ( _Cj_ ) _a clique for every j ∈ J, we have:_ 

   - _(i)_ tw( _G_<sup>�</sup> ) _∈ O_ (log _|V |_ ) _, and |D ∩ NG_ ( _R_ ) _| ∈ O_ (log _|V |_ ) _for every connected component D of G_<sup>�</sup> 

   - _(ii)_ rank� _QR,NG_ ( _R_ )� _∈ O_ (1) _._ 

_2. For every j ∈_ [ _s_ ] _and every d ∈_ Q<sup>_Cj_</sup> _, the optimization problem_ (42) _can be solved in time polynomial in L_ + _⟨d⟩._ 

_Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ We first eliminate the continuous components _Cj_ , _j ∈ J_ , using the proof technique of Theorem 1 in [22]. Since _NG_ ( _Cj_ ) is a clique in _G_<sup>�</sup> , assumption 1 implies that _|NG_ ( _Cj_ ) _| ∈ O_ (log _|V |_ ) for every _j ∈ J_ . Therefore, by assumption 2, all such components can be eliminated in polynomial time. We are then left with an optimization problem of the form 



where _g_ is a binary objective function whose interaction graph is _G_<sup>�</sup> . We now apply the proof technique of Theorem 4, with _R_ in place of _V_<sup>+</sup> . The only difference is that the binary objective _g_ ( _xV −_ ) need not be quadratic. However, when the variables in _D ∩ NG_ ( _R_ ) are fixed, for a connected component _D_ of _G_<sup>�</sup> , the remaining binary subproblem has interaction graph contained in _G_<sup>�</sup> _D_ . Hence, by assumption 1 and Proposition 2, each such subproblem can still be solved in polynomial time. Since _|D ∩ NG_ ( _R_ ) _| ∈ O_ (log _|V |_ ), all required values can be computed in polynomial time. The remainder of the proof of Theorem 4 applies unchanged: condition 1(ii) yields the required constant-rank bound for the hyperplane-arrangement argument, while assumption 2 guarantees polynomial-time solvability of the remaining continuous components under arbitrary linear perturbations. Therefore, Problem (QP) can be solved in polynomial time. 

Theorems 4 and 5 are special cases of Theorem 6. Namely, letting _J_ = _∅_ , we get _G_<sup>�</sup> = _GV −_ and _R_ = _V_<sup>+</sup> ; therefore, Theorem 6 reduces to Theorem 4. Alternatively, letting _J_ = [ _s_ ], we get _R_ = _∅_ and _G_<sup>�</sup> = _G_<sup>¯</sup> . So assumption (i) reduces to tw( _G_<sup>¯</sup> ) _∈ O_ (log _|V |_ ) and assumption (ii) becomes vacuous. We thus recover Theorem 5. Notice that the key to the power of Theorem 6 is a careful selection of the subset _J_ . A simple rule is to let _J_ consist of the index set of all continuous components with a logarithmic-size neighborhood. The following example shows that this rule is not sufficient. Namely, in general, among the continuous components having logarithmic-size neighborhoods, it may be necessary to eliminate only a proper subset in the first phase. 

**Example 2.** Let _G_ = ( _V, E_ ) be the interaction graph of Problem (QP). For each integer _m ≥_ 4, let _ℓ_ := _⌈_ log2 _m⌉_ . Let _W_ := _{w_ 1 _, . . . , wm}_ and suppose that _GW_ is the path _w_ 1 _− w_ 2 _−· · · − wm_ . Moreover, for each _i ∈_ [ _ℓ_ ], let _Di_ := _{vi_ 1 _, . . . , viℓ}_ and suppose that _GDi_ is the path _vi_ 1 _−vi_ 2 _−· · ·−viℓ_ . Assume that _W, D_ 1 _, . . . , Dℓ_ are pairwise disjoint and define _V_<sup>_−_</sup> := _V \ V_<sup>+</sup> = _W ∪ D_ 1 _∪· · · ∪ Dℓ_ . Moreover, suppose that _W, D_ 1 _, . . . , Dℓ_ are the connected components of _GV −_ . Define _V_<sup>+</sup> := _{u, c}∪ {b_ 1 _, . . . , bm}_ , and suppose that _V_<sup>+</sup> is a stable set. In addition to the edges of _GV −_ specified above, suppose that _G_ contains exactly the following edges: _{bj, wj}_ for every _j ∈_ [ _m_ ], _{u, w_ 1 _}_ , _{u, vij}_ for every _i, j ∈_ [ _ℓ_ ], and _{c, vi_ 1 _}_ for every _i ∈_ [ _ℓ_ ]. We then have _|V |_ = 2 _m_ + _ℓ_<sup>2</sup> + 2 = Θ( _m_ ), implying that _ℓ_ = Θ(log _|V |_ ), while _m ∈/ O_ (log _|V |_ ). We first show that neither Theorem 4 nor Theorem 5 applies to this instance. Consider first Theorem 4. Recall that _W_ = _{w_ 1 _, . . . , wm}_ is a connected component of _GV −_ and every _wj_ is adjacent to _bj ∈ V_<sup>+</sup> . Hence _W ∩ NG_ ( _V_<sup>+</sup> ) = _W_ , and therefore 

36

<!-- page 37 -->

_|W ∩ NG_ ( _V_<sup>+</sup> ) _|_ = _m ∈/ O_ (log _|V |_ ). Thus assumption 1 of Theorem 4 is violated. Next consider Theorem 5; By construction, _NG_ ( _u_ ) = _{w_ 1 _} ∪ D_ 1 _∪· · · ∪ Dℓ_ , and hence _|NG_ ( _u_ ) _|_ = 1 + _ℓ_<sup>2</sup> . In the graph _G_<sup>¯</sup> , the set _NG_ ( _u_ ) is a clique. Therefore, tw( _G_<sup>¯</sup> ) _≥|NG_ ( _u_ ) _| −_ 1 = _ℓ_<sup>2</sup> _._ Since _ℓ_ = Θ(log _|V |_ ), we have _ℓ_<sup>2</sup> _∈/ O_ (log _|V |_ ), and hence Theorem 5 does not apply. 

We now consider the strategy of first eliminating every connected component _C_ of _GV_ + satisfying _|NG_ ( _C_ ) _| ∈ O_ (log _|V |_ ) and then applying Theorem 4. Since _V_<sup>+</sup> is a stable set, its connected components are _{u}, {c}, {b_ 1 _}, . . . , {bm}_ . For every _j ∈_ [ _m_ ], _NG_ ( _bj_ ) = _{wj}_ , while _NG_ ( _c_ ) = _{v_ 11 _, v_ 21 _, . . . , vℓ_ 1 _}_ . Hence _|NG_ ( _bj_ ) _|_ = 1 and _|NG_ ( _c_ ) _|_ = _ℓ_ = _O_ (log _|V |_ ). On the other hand, _|NG_ ( _u_ ) _|_ = 1 + _ℓ_<sup>2</sup> _∈/ O_ (log _|V |_ ). Thus this strategy eliminates _{bj}_ , _j ∈_ [ _m_ ], together with _{c}_ , while retaining _{u}_ . Eliminating _{bj}_ creates no interaction between distinct binary variables, since _NG_ ( _bj_ ) = _{wj}_ . We next consider the elimination of _c_ . In this case, _{v_ 11 _, . . . , vℓ_ 1 _}_ becomes a clique in the resulting graph _G_<sup>¯</sup> and therefore the components _D_ 1 _, . . . , Dℓ_ are joined into a single connected component _D_<sup>_∗_</sup> := _D_ 1 _∪· · · ∪ Dℓ_ . Since _u_ is adjacent to every vertex in _D_<sup>_∗_</sup> , we have _|D_<sup>_∗_</sup> _∩ NG_ ( _u_ ) _|_ = _|D_<sup>_∗_</sup> _|_ = _ℓ_<sup>2</sup> = Θ((log _|V |_ )<sup>2</sup> ). Thus the resulting instance still violates assumption 1 of Theorem 4. 

Finally, consider eliminating only the collection _E_ := _{{bj}_ : _j ∈_ [ _m_ ] _}_ . Since each _bj_ has the single neighbor _wj_ , eliminating these components creates no interaction between distinct binary variables. Hence the connected components of the resulting binary interaction graph remain _W, D_ 1 _, . . . , Dℓ_ . We then have _|W ∩ NG_ ( _{u, c}_ ) _|_ = 1 and _|Di ∩ NG_ ( _{u, c}_ ) _|_ = _|Di|_ = _ℓ_ = _O_ (log _|V |_ ) for every _i ∈_ [ _ℓ_ ]. Moreover, _GW_ and _GDi_ , _i ∈_ [ _ℓ_ ] are paths, and hence tw( _GV −_ ) = 1. Thus assumption 1 of Theorem 4 is satisfied. The retained positive components _{u}_ and _{c}_ are singletons, so assumption 2 of Theorem 4 is satisfied. Finally, rank � _Q{u,c},NG_ ( _{u,c}_ )� _≤_ 2, and hence assumption 3 is satisfied as well. Thus, eliminating all continuous components having logarithmic-size neighborhoods does not suffice, whereas eliminating the proper subset _E_ and then applying Theorem 4 yields a polynomial-time algorithm for solving Problem (QP). 

The next proposition indicates that the subset _J_ whose existence is required in condition 1 of Theorem 6 can be constructed in polynomial time. 

**Proposition 3.** _Under the notation of Theorem 6, whenever condition 1 of that theorem holds, a subset J ⊆_ [ _s_ ] _satisfying condition 1 can be found in time polynomial in the input length._ 

_Proof._ Let _n_ := _|V |_ . Since condition 1 of Theorem 6 holds, there exist constants _α, β >_ 0 and _r ∈_ Z _≥_ 0, independent of _n_ , and a subset _J_<sup>_∗_</sup> _⊆_ [ _s_ ] such that, with _R_<sup>_∗_</sup> := _V_<sup>+</sup> _\ ∪j∈J ∗Cj_ and with _G_<sup>�</sup><sup>_∗_</sup> defined as in Theorem 6, we have tw( _G_<sup>�</sup><sup>_∗_</sup> ) _≤ α_ log _n_ , _|D ∩ NG_ ( _R_<sup>_∗_</sup> ) _| ≤ β_ log _n_ for every connected component _D_ of _G_<sup>�</sup><sup>_∗_</sup> , and rank( _QR∗,NG_ ( _R∗_ )) _≤ r_ . Set _k_ := _⌈α_ log _n⌉_ and _h_ := _⌈β_ log _n⌉_ . For every _j ∈_ [ _s_ ], define 



Moreover, for every _I ⊆_ [ _s_ ] with _|I| ≤ r_ , define 



where we define _L∅_ := _{_ 0 _}_ . We consider only subsets _I_ for which dim( _LI_ ) _≤ r_ . For each such _I_ , define 



and let 



37

<!-- page 38 -->

Let _G_<sup>�</sup> _I_ be the graph on _V_<sup>_−_</sup> obtained from _GV −_ by making _NG_ ( _Cj_ ) a clique for every _j ∈ JI_ . By the definition of _JI_ , if _Cj ⊆ RI_ , then _Lj ⊆ LI_ . Hence span _{Qv,V −_ : _v ∈ RI } ⊆ LI_ . Conversely, for every _i ∈ I_ we have _Li ⊆ LI_ , and therefore _i ∈/ JI_ . Thus _Ci ⊆ RI_ for every _i ∈ I_ , which implies _LI ⊆_ span _{Qv,V −_ : _v ∈ RI }_ . Therefore, 



Since _RI_ is a union of connected components of _GV_ +, there are no edges between _RI_ and _V_<sup>+</sup> _\ RI_ . Consequently, _NG_ ( _RI_ ) _⊆ V_<sup>_−_</sup> . Moreover, every column of _QRI ,V −_ indexed by _V_<sup>_−_</sup> _\ NG_ ( _RI_ ) is zero. Hence, using (44), we get: 



The algorithm considers every set _I ⊆_ [ _s_ ] with _|I| ≤ r_ and dim( _LI_ ) _≤ r_ . For each such _I_ , it computes the connected components of _G_<sup>�</sup> _I_ . The candidate is discarded if _|D ∩ NG_ ( _RI_ ) _| > h_ for some connected component _D_ of _G_<sup>�</sup> _I_ . For every remaining candidate, it applies the treewidth algorithm of [26] to _G_<sup>�</sup> _I_ with parameter _k_ . That algorithm runs in time 2<sup>_O_(</sup><sup>_k_)</sup> _n_ and either returns a tree decomposition of width at most 2 _k_ +1 or determines that tw( _G_<sup>�</sup> _I_ ) _> k_ . If a tree decomposition is returned, the algorithm outputs _JI_ . By construction every subset returned in this way satisfies the requirements of condition 1 of Theorem 6. 

It remains to show that, whenever condition 1 of Theorem 6 holds, the algorithm returns a subset _J ⊆_ [ _s_ ]. Recall the subset _J_<sup>_∗_</sup> whose existence follows from condition 1, and set 



Since the columns of _QR∗,V −_ outside _NG_ ( _R_<sup>_∗_</sup> ) are zero, the rank assumption on _J_<sup>_∗_</sup> gives dim( _L_<sup>_∗_</sup> ) = rank� _QR∗,NG_ ( _R∗_ )� _≤ r_ . Choose a basis of _L_<sup>_∗_</sup> consisting of rows of _QR∗,V −_ , and let _I_<sup>_∗_</sup> be the set of indices of the components containing these basis rows; take _I_<sup>_∗_</sup> = _∅_ if _L_<sup>_∗_</sup> = _{_ 0 _}_ . Then _|I_<sup>_∗_</sup> _| ≤ r_ . Since _R_<sup>_∗_</sup> is a union of components _Cj_ , every _Ci_ with _i ∈ I_<sup>_∗_</sup> is contained in _R_<sup>_∗_</sup> . Hence all rows associated with these components belong to _L_<sup>_∗_</sup> , whereas the chosen basis rows span _L_<sup>_∗_</sup> . Consequently, 



We next claim that 



Indeed, if _j ∈/ J_<sup>_∗_</sup> , then _Cj ⊆ R_<sup>_∗_</sup> , and therefore _Lj ⊆ L_<sup>_∗_</sup> = _LI ∗_ by (46). Hence _j ∈/ JI ∗_ , proving (47). By (44) and (46), 



Fix _u ∈ V_<sup>_−_</sup> . By the definition of the interaction graph, _u ∈ NG_ ( _RI ∗_ ) if and only if _Qvu̸_ = 0 for some _v ∈ RI ∗_ . By the equality of the two spans, this holds if and only if the _u_ -th coordinate is nonzero in some vector of span _{Qv,V −_ : _v ∈ R_<sup>_∗_</sup> _}_ , which is equivalent to _u ∈ NG_ ( _R_<sup>_∗_</sup> ). Therefore, 



By (47), every clique added to construct _G_<sup>�</sup> _I ∗_ is also added to construct _G_<sup>�</sup><sup>_∗_</sup> . Thus _G_<sup>�</sup> _I ∗_ is a subgraph of _G_<sup>�</sup><sup>_∗_</sup> , and hence 



Furthermore, every connected component _DI_ of _G_<sup>�</sup> _I ∗_ is contained in some connected component _D_<sup>_∗_</sup> of _G_<sup>�</sup><sup>_∗_</sup> . By (48), 



38

<!-- page 39 -->

Therefore the candidate _I_<sup>_∗_</sup> satisfies _|DI ∩ NG_ ( _RI ∗_ ) _| ≤ h_ for every connected component _DI_ of _G_<sup>�</sup> _I ∗_ . Moreover, tw( _G_<sup>�</sup> _I ∗_ ) _≤ k_ . Hence the treewidth algorithm returns a decomposition for _G_<sup>�</sup> _I ∗_ , and the algorithm outputs _JI ∗_ . Finally, the number of sets _I_ considered is at most 



Since _r_ is fixed, this is polynomial in _n_ . For each candidate, all required linear-algebra and graph operations take polynomial time in _L_ , while the treewidth algorithm takes 2<sup>_O_(</sup><sup>_k_)</sup> _n_ time. Since _k_ = _O_ (log _n_ ), the total running time is polynomial in the input length. 

Proposition 3 shows that the subset _J_ in Theorem 6 need not be given explicitly, since a suitable choice can be found in polynomial time whenever condition 1 holds. For certain graph classes, however, a suitable choice of _J_ can be identified directly from the graph structure. The following corollary gives such a class. Recall that a graph is a _cactus graph_ (resp. _block graph_ ) if each of its maximal biconnected components (blocks) is an edge or a cycle (resp. clique). Moreover, a graph is a _block-cactus graph_ if each of its maximal biconnected components is either a clique or a cycle. 

**Corollary 8.** _Let G_ = ( _V, E_ ) _be the interaction graph of Problem_ (QP) _. Define V_<sup>+</sup> := _{i ∈ V_ : _qii >_ 0 _}. Suppose that G is a block-cactus graph with the clique number ω_ ( _G_ ) _∈ O_ (log _|V |_ ) _. Moreover, suppose that GV_ + _is a forest. Let R be the union of the connected components of GV_ + _containing at least one cut vertex of G. Suppose that the following conditions hold:_ 

_1. For every connected component D of GV \R, we have |D ∩ NG_ ( _R_ ) _| ∈ O_ (log _|V |_ ) _._ 

_2._ rank( _QR,NG_ ( _R_ )) _∈ O_ (1) _._ 

_Then Problem_ (QP) _can be solved in time polynomial in the input length._ 

_Proof._ Let _C_ 1 _, . . . , Cs_ denote the connected components of _GV_ +, and define 



By the definition of _R_ , we have _R_ = _V_<sup>+</sup> _\_<sup>�</sup> _j∈J_<sup>_Cj_.WeapplyTheorem6withthischoiceof</sup><sup>_J_.</sup> Fix _j ∈ J_ . Since no vertex of _Cj_ is a cut vertex of _G_ , all vertices of _Cj_ belong to the same block _B_ of _G_ . Moreover, every neighbor of _Cj_ also belongs to _B_ . Indeed, a non-cut vertex of a graph belongs to a unique block, and the connectedness of _Cj_ therefore forces all vertices of _Cj_ and all edges incident to them to belong to the same block. Since _G_ is a block-cactus graph, _B_ is either a clique or a cycle. If _B_ is a clique, then _NG_ ( _Cj_ ) is already a clique. If _B_ is a cycle, then _Cj_ is a path, since _GV_ + is a forest, and therefore _|NG_ ( _Cj_ ) _| ≤_ 2. The latter follows since every non-cut vertex of a cycle block has degree two. Therefore, making _NG_ ( _Cj_ ) a clique either adds no edge or adds the edge joining the two ends of the path through _Cj_ . 

We first verify that assumption 1 of Theorem 6 holds. Let _G_<sup>�</sup> be the graph on _V_<sup>_−_</sup> obtained from _GV −_ by making _NG_ ( _Cj_ ) a clique for every _j ∈ J_ . In a clique block, this operation adds no edge. In a cycle block, the added edge, if any, can be obtained by contracting the path through _Cj_ . Consequently, _G_<sup>�</sup> is a minor of _GV \R_ and hence also a minor of _G_ . The treewidth of a block-cactus graph is the maximum of the treewidths of its blocks. A clique block has treewidth one less than its cardinality, while a cycle block has treewidth at most two. Therefore, tw( _G_ ) _≤_ max _{ω_ ( _G_ ) _−_ 1 _,_ 2 _} ∈ O_ (log _|V |_ ), and hence tw( _G_<sup>�</sup> ) _∈ O_ (log _|V |_ ). Since _R_ is a union of connected components of _GV_ +, _NG_ ( _R_ ) _⊆ V_<sup>_−_</sup> . For every connected component _D_ of _GV \R_ , replacing each _Cj_ , _j ∈ J_ , by a clique 

39

<!-- page 40 -->

on _NG_ ( _Cj_ ) preserves connectivity among the vertices of _D ∩ V_<sup>_−_</sup> . Consequently, the connected components of _G_<sup>�</sup> are precisely the nonempty sets _D ∩ V_<sup>_−_</sup> , where _D_ ranges over the connected components of _GV \R_ . Since _NG_ ( _R_ ) _⊆ V_<sup>_−_</sup> , we have ( _D ∩ V_<sup>_−_</sup> ) _∩ NG_ ( _R_ ) = _D ∩ NG_ ( _R_ ). It follows from assumption 1 that every connected component _D_<sup>�</sup> of _G_<sup>�</sup> satisfies _|D_<sup>�</sup> _∩NG_ ( _R_ ) _| ∈ O_ (log _|V |_ ). Thus assumption 1 of Theorem 6 is satisfied. Finally, since _GV_ + is a forest, every connected component _Cj_ of _GV_ + is a tree. Hence, by Theorem 1, for every _j ∈_ [ _s_ ] and every _d ∈_ Q<sup>_Cj_</sup> , the optimization problem (42) can be solved in polynomial time. Thus assumption 2 of Theorem 6 is satisfied. Finally, assumption 2 of the corollary is precisely condition 1(ii) of Theorem 6, and this completes the proof. 

_Remark_ 4 _._ Corollary 8 is not implied by either Theorem 4 or Theorem 5. To see this, consider the following family of instances. For each _m ≥_ 3, let _V_<sup>+</sup> := _{r, b_ 1 _, . . . , bm}_ and _V_<sup>_−_</sup> := _{w_ 1 _, . . . , wm} ∪ {z_ 1 _, . . . , zm}_ . Let _w_ 1 _, . . . , wm_ induce a cycle, let _bj_ be adjacent only to _wj_ for every _j ∈_ [ _m_ ], and let _r_ be adjacent to _w_ 1 and to every _zi_ , _i ∈_ [ _m_ ]. There are no other edges. It can be checked that the graph _G_ is a cactus, and _V_<sup>+</sup> is a stable set. The only cut vertex of _G_ belonging to _V_<sup>+</sup> is _r_ . Hence, with the notation of Corollary 8, we have _R_ = _{r}_ . The connected components of _GV \R_ consist of the component _{w_ 1 _, . . . , wm} ∪{b_ 1 _, . . . , bm}_ , and the isolated vertices _z_ 1 _, . . . , zm_ . Each of these components intersects _NG_ ( _r_ ) in exactly one vertex. Therefore, assumption 1 of Corollary 8 is satisfied. Moreover, rank( _QR,NG_ ( _R_ )) _≤_ 1, so Corollary 8 applies. However, Theorem 4 does not apply. Indeed, the cycle _D_ := _{w_ 1 _, . . . , wm}_ is a connected component of _GV −_ and, since _wj_ is adjacent to _bj ∈ V_<sup>+</sup> for every _j ∈_ [ _m_ ], we have _D ∩ NG_ ( _V_<sup>+</sup> ) = _D_ . Thus _|D ∩ NG_ ( _V_<sup>+</sup> ) _|_ = _m_ = Θ( _|V |_ ), violating assumption 1 of Theorem 4. Finally, Theorem 5 does not apply because _NG_ ( _r_ ) = _{w_ 1 _, z_ 1 _, . . . , zm}_ . In the graph obtained by making the neighborhood of every continuous component a clique, _NG_ ( _r_ ) therefore induces a clique of cardinality _m_ + 1. Hence the resulting graph has treewidth at least _m_ , and assumption 1 of Theorem 5 is violated. Thus, Corollary 8 contains families of instances that are covered by neither Theorem 4 nor Theorem 5. 

**Funding:** A. Del Pia is partially funded by AFOSR grant FA9550-23-1-0433 and ONR grant N00014-25-1-2490. A. Khajavirad is in part supported by AFOSR grant FA9550-23-1-0123 and by ONR grant N00014-25-1-2491. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the authors and do not necessarily reflect the views of the Air Force Office of Scientific Research or the Office of Naval Research. 

# **References** 

- [1] A. Bhathena, S. Fattahi, A. G´omez, and S. K¨u¸c¨ukyavuz. A parametric approach for solving convex quadratic optimization with indicators over trees. _Mathematical Programming_ , 218:291–336, 2026. 

- [2] A. Bhathena, S. Fattahi, A. G´omez, and S. K¨u¸c¨ukyavuz. Solving convex quadratic optimization with indicators over structured graphs. _arXiv preprint arXiv:2603.02103_ , 2026. 

- [3] D. Bienstock and G. Mu˜noz. LP formulations for polynomial optimization problems. _SIAM Journal on Optimization_ , 28(2):1121–1150, 2018. 

- [4] E. Boros and P.L. Hammer. Pseudo-Boolean optimization. _Discrete applied mathematics_ , 123(1):155–225, 2002. [5] V. Chandrasekaran, N. Srebro, and P. Harsha. Complexity of inference in graphical models. In _Proceedings of the Twenty-Fourth Conference on Uncertainty in Artificial Intelligence UAI’08_ , 2008. 

- [6] D. Cifuentes and P. A. Parrilo. Exploiting chordal structure in polynomial ideals: A gr¨obner bases approach. _SIAM Journal on Discrete Mathematics_ , 30(3):1534–1570, 2016. 

- [7] Y. Crama. Linearization techniques and concave extensions in nonlinear 0 _−_ 1 optimization. Technical report, Rutgers University, 1988. 

40

<!-- page 41 -->

- [8] Y. Crama, P. Hansen, and B. Jaumard. The basic algorithm for pseudo-Boolean programming revisited. _Discrete Applied Mathematics_ , 29(2–3):171–185, 1990. 

- [9] A. Del Pia. Factorized binary polynomial optimization. _Mathematical Programming, Series A_ , 219:799–828, 2026. 

- [10] A. Del Pia, S. S. Dey, and M. Molinaro. Mixed-integer quadratic programming is in NP. _Mathematical Programming, Series A_ , 162(1):225–240, 2017. 

- [11] A. Del Pia and A. Khajavirad. Beyond hypergraph acyclicity: limits of tractability for pseudo-boolean optimization. _arXiv preprint arxiv:2410.23045_ , 2024. 

- [12] S. S. Dey and A. Khajavirad. A second-order cone representable class of nonconvex quadratic programs. _Mathematical Programming_ , 2026. 

- [13] R. Diestel. _Graph Theory_ , volume 173 of _Graduate Texts in Mathematics_ . Springer, 5 edition, 2017. 

- [14] H. Edelsbrunner, J. O’Rourke, and R. Seidel. Constructing arrangements of lines and hyperplanes with applications. _SIAM Journal on Computing_ , 15(2):341–363, 1986. 

- [15] J. Edmonds. Systems of distinct representatives and linear algebra. _Journal of Research of the National Bureau of Standards, Section B: Mathematics and Mathematical Physics_ , 71B(4):241–245, 1967. 

- [16] F. Eisenbrand, C. Hunkenschr¨oder, K.-M. Klein, M. Kouteck`y, A. Levin, and S. Onn. An algorithmic theory of integer programming. _arXiv preprint arXiv:1904.01361_ , 2019. 

- [17] B. Gardiner and Y. Lucet. Convex hull algorithms for piecewise linear-quadratic functions in computational convex analysis. _Set-Valued and Variational Analysis_ , 18:467–482, 2010. 

- [18] M. R. Garey and D. S. Johnson. _Computers and Intractability: A Guide to the Theory of NP-Completeness_ . Freeman, San Francisco, 1979. 

- [19] M. Gr¨otschel, L. Lov´asz, and A. Schrijver. _Geometric Algorithms and Combinatorial Optimization_ . SpringerVerlag, Berlin, 1988. 

- [20] M. Hlad´ık, M. Cern`y,<sup>ˇ</sup> and M. Rada. A new polynomially solvable class of quadratic optimization problems with box constraints. _Optimization Letters_ , 15(6):2331–2341, 2021. 

- [21] R. Horst and H. Tuy. _Global Optimization, Deterministic Approaches_ . Springer, 1996. 

- [22] A. Khajavirad. A polynomial-time solvable class of sparse box-constrained polynomial optimization problems. _arXiv preprint arXiv:2604.25033_ , 2026. 

- [23] A. Khajavirad. Tight semidefinite programming relaxations for sparse box-constrained quadratic programs. _arXiv preprint arXiv:2601.18545_ , 2026. 

- [24] S. Kim and M. Kojima. Exact solutions of some nonconvex quadratic optimization problems via SDP and SOCP relaxations. _Computational optimization and applications_ , 26(2):143–154, 2003. 

- [25] V. Kolmogorov, T. Pock, and M. Rolinek. Total variation on a tree. _SIAM Journal on Imaging Sciences_ , 9(2):605–636, 2016. 

- [26] T. Korhonen. A single-exponential time 2-approximation algorithm for treewidth. In _Proceedings of the 62nd IEEE Annual Symposium on Foundations of Computer Science (FOCS 2021)_ , pages 184–192. IEEE, 2021. 

- [27] M. Kuric, J. Ahmetspahic, and T. Pock. Total generalized variation on a tree. _SIAM Journal on Imaging Sciences_ , 17(2):1040–1077, 2024. 

- [28] C. Michini. Tight cycle relaxations for the cut polytope. _SIAM Journal on Discrete Mathematics_ , 35(4):2908– 2921, 2021. 

- [29] C. T. Ng, MS Barketau, T.C.E. Cheng, and M. Y. Kovalyov. “product partition” and related problems of scheduling and systems reliability: Computational complexity and approximation. _European Journal of Operational Research_ , 207(2):601–604, 2010. 

- [30] M. Padberg. The Boolean quadric polytope: Some characteristics, facets and relatives. _Mathematical Programming_ , 45(1–3):139–172, 1989. 

- [31] J.-S. Pang and S. Han. Some strongly polynomially solvable convex quadratic programs with bounded variables. _SIAM Journal on Optimization_ , 33(2):899–920, 2023. 

- [32] A. P. Punnen. The bipartite QUBO. In _The Quadratic Unconstrained Binary Optimization Problem_ , chapter 10, pages 261–300. Springer, 2022. 

- [33] Y. Qiu and E. A. Yıldırım. On exact and inexact RLT and SDP-RLT relaxations of quadratic programs with box constraints. _Journal of Global Optimization_ , 90:293–322, 2024. 

41

<!-- page 42 -->

- [34] R.T. Rockafellar. _Convex Analysis_ . Princeton University Press, Princeton, 1970. 

- [35] A. Schrijver. _Theory of Linear and Integer Programming_ . Wiley, Chichester, 1986. 

- [36] A. Schrijver. A combinatorial algorithm minimizing submodular functions in strongly polynomial time. _Journal of Combinatorial Theory, Series B_ , 80(2):346–355, 2000. 

- [37] S. Sojoudi and J. Lavaei. Exactness of semidefinite relaxations for nonlinear optimization problems with underlying graph structure. _SIAM Journal on Optimization_ , 24(4):1746–1778, 2014. 

- [38] R. P. Stanley. An introduction to hyperplane arrangements. In Ezra Miller, Victor Reiner, and Bernd Sturmfels, editors, _Geometric Combinatorics_ , volume 13 of _IAS/Park City Mathematics Series_ , pages 389–496. American Mathematical Society, 2007. 

- [39] S. P. Tarasov and L. G. Khachiyan. Polynomial solvability of convex quadratic programming. In _Doklady akademii nauk_ , volume 248, pages 1049–1051. Russian Academy of Sciences, 1979. 

- [40] S. A. Vavasis. Quadratic programming is in NP. _Information Processing Letters_ , 36:73–77, 1990. 

42
