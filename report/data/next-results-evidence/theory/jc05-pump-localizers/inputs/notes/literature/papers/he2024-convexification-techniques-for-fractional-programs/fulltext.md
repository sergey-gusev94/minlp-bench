<!-- page 1 -->

**Noname manuscript No.** (will be inserted by the editor) 

# **Convexification techniques for fractional programs** 

**Taotao He** **_·_ Siyue Liu** **_·_ Mohit Tawarmalani** 

Received: date / Accepted: date 

**Abstract** This paper develops a correspondence relating convex hulls of fractional functions with those of polynomial functions over the same domain. Using this result, we develop a number of new reformulations and relaxations for fractional programming problems. First, we relate 0 _−_ 1 problems involving a ratio of affine functions with the boolean quadric polytope, and use inequalities for the latter to develop tighter formulations for the former. Second, we derive a new formulation to optimize a ratio of quadratic functions over a polytope using copositive programming. Third, we show that univariate fractional functions can be convexified using moment hulls. Fourth, we develop a new hierarchy of relaxations that converges finitely to the simultaneous convex hull of a collection of ratios of affine functions of 0 _−_ 1 variables. Finally, we demonstrate theoretically and computationally that our techniques close a significant gap relative to state-of-the-art relaxations, require much less computational effort, and can solve larger problem instances. 

**Keywords** fractional programming; boolean quadric polytopes; quadratic optimization; copositive optimization; moment hull; assortment optimization; distillation 

## **1 Introduction** 

Fractional terms arise in many combinatorial and nonconvex optimization problems [37, 71, 17] to model choice behavior, financial and performance ratios, variational principles, engineering models, and geometric characteristics. For example, 

### Taotao He 

Antai College of Economics and Management, Shanghai Jiao Tong University hetaotao@sjtu.edu.cn, https://taotaoohe.github.io/ 

Siyue Liu Tepper School of Business, Carnegie Mellon University siyueliu@andrew.cmu.edu 

Mohit Tawarmalani 

Mitchell E. Daniels, Jr. School of Business, Purdue University mtawarma@purdue.edu, http://web.ics.purdue.edu/ _∼_ mtawarma/

<!-- page 2 -->

Taotao He et al. 

2 

Luce-type choice models [53] are used in feature selection [61], assortment optimization [59], and facility location problems [6]; financial and performance ratios are used to measure return on investment [49, 26], fairness [80], quality of regression models [39], efficiency of queuing systems [9], performance of restricted policies [3], quality of set-covers [2], consistent biclustering [22], and other graph properties such as density [50] or connectedness; engineering models capture physical processes such as Underwood equations in distillation configuration design [79] and exergy models in chemical processes [41]; geometrical measures are used to measure flatness of shapes and condition numbers of matrices [24]. 

We are interested in optimization problems of the following form: 



where _fi_ : R<sup>_n_</sup> _→_ R and _gi_ : R<sup>_n_</sup> _→_ R are polynomial functions, and _X_ is a set described using polynomial inequalities. We will particularly be interested in the following special cases: (i) _X_ = � _x ∈_ R<sup>_n_��</sup> _Cx ≤ d, xi ∈{_ 0 _,_ 1 _}_ for _i ≤ p_ �, where _C ∈_ R<sup>_r×n_</sup> and _d ∈_ R<sup>_r_</sup> , and (ii) functions _fi_ ( _·_ ) and _gi_ ( _·_ ) are affine and/or quadratic functions. 

The literature on fractional programming can be divided into two categories. The first category consists of problems that can be solved in polynomial time. Two prominent examples include problems treated in [23] and [56]. These two seminal works focused on fractional programming problems where the objective function is a ratio of affine functions and the feasible region _X_ is described, respectively, by linear inequalities or a combinatorial set over which linear functions can be optimized easily. The second category of problems do not admit polynomial time algorithms. A simple example is where the objective is to maximize a sum of two ratios of affine functions defined over a polytope [54]. The resulting problem is NP-hard. Many applied problems belong to the second category, and are solved using branch & bound algorithms that rely on convexification or reformulation strategies [34, 74, 8, 59, 17, 69, 68, 57]. However, an intriguing gap exists in the literature. Specifically, if problem instances of the first category are solved using techniques adopted for the second category, the resulting relaxations are not tight and the guarantee of polynomial time convergence is lost. This is arguably because the results that enable polynomial-time solution algorithms do not directly yield convexification results. In this paper, we discover a projective transformation that permits these results to be viewed from a convexification lens. Leveraging this insight, we improve the quality of relaxations for a variety of fractional programming problems that belong to the second category. 

Below, we highlight a few of our contributions: 

1. We reduce the task of convexifying fractional programming problems to that of convexifying semi-algebraic sets relying on a projective transformation that is of independent interest. The reduction unifies approaches to solve single-ratio fractional optimization problems with those to create convex relaxations for harder problems. 

2. We establish a precise connection between 0-1 linear fractional programming, where the objective is a ratio of affine functions, and the convexification of the boolean quadric polytope (BQP) and/or cut polytope. This allows us to

<!-- page 3 -->

Convexification techniques for fractional programs 

3 

leverage valid inequalities for BQP [5, 62] to improve relaxations for 0 _−_ 1 fractional programming problems. Our computational results demonstrate that the developed relaxations are significantly tighter on a collection of assortment optimization problems. 

3. We show that the problem of optimizing a ratio of quadratic functions over a polytope, possibly with binary constraints, can be reformulated into a copostive programming problem. This result extends prior results in copositive optimization literature [18]. 

4. We discover a one-to-one correspondence between moment hulls [48, 66] and the convex hull of inverses of univariate linear forms. These inverses occur in practical design problems involving chemical separations [79, 40, 41] and we show that the resulting relaxations are significantly tighter than those typically used in the literature. 

5. When the objective is a sum-of-ratios of binary variables, we establish a finite hierarchy of reformulations that converges to the convex hull of the problem. The result reveals an intriguing decomposition. We show that convexifying each ratio individually, in a specific way, leads to the simultaneous hull of multiple ratios. 

6. We provide explicit convex hulls for small-dimensional sets extending previous results [76, 19] that are used in solvers to develop relaxations of factorable functions. 

7. We demonstrate theoretically and computationally that our reformulations and relaxations dominate state-of-the-art schemes in the literature [64, 77, 57]. For example, on a collection of assortment planning problems [58] and sets arising in chemical process design, we show that the new relaxations close approximately 50% of the gap. Our reformulations solve faster and enable an exact solution of larger problem instances. 

The paper is organized as follows. In Section 2, we establish a precise correspondence between fractional optimization and polynomial optimization. This allows us to unify the techniques of [23] and [56] within a common framework. In Section 3, we exploit inequalities for BQP to tighten relaxations for 0 _−_ 1 fractional programs. In Section 4, we consider problems involving optimization of a ratios of quadratic functions and, when the domain is a polytope, provide a reformulation using copositive programming. In Section 5.1, we establish a correspondence between simultaneously convexifying inverses of univariate affine functions and the moment hull. In Section 5.2, we develop a hierarchy of relaxations that converges to the convex hull of a sum-of-ratios optimization problem over binary variables. In Section 6, we propose a relaxation for linear fractional programming and prove that our relaxation dominates existing relaxations in the literature. We also present computational experiments with 0 _−_ 1 fractional programs and a set that appears in the design of distillation trains. Concluding remarks are provided in Section 7. All missing proofs are included in Appendix A. 

**Notation** For a positive integer _n_ , let [ _n_ ] denote _{_ 1 _, . . . , n}_ . We use R to denote the set of real numbers, and R+ (resp. R++) to denote the set of nonnegative (resp. positive) real numbers. For a set _S ⊆_ R<sup>_n_</sup> , conv( _S_ ) denotes the convex hull of _S_ , rec( _S_ ) denotes the recession cone of _S_ , ri( _S_ ) denote the relative interior of _S_ , and cl _S_ denote the closure of _S_ . For _λ ≥_ 0, _λS_ := _{λx | x ∈ S}_ if _λ >_ 0 and _λS_ = rec( _S_ ) if _λ_ = 0. We will write _αx_<sup>⊺</sup> _x_<sup>,where</sup><sup>_x ∈_R</sup><sup>_n_,todenotethat</sup>

<!-- page 4 -->

Taotao He et al. 

4 

each element of _x_ is divided by _α_<sup>⊺</sup> _x_ . For any _d_ , we use S<sup>_d_</sup> to denote the set of symmetric _d × d_ matrices, S<sup>_d_</sup> +<sup>todenotethesetofsymmetricpositivesemidefinite</sup> matrices. We will use _X ⪰_ 0 to denote _X ∈_ S<sup>_d_</sup> +<sup>.Fortwo</sup><sup>_m × n_matrices</sup><sup>_X_and</sup> _Y_ , its inner product is given by _⟨X, Y ⟩_ = Tr( _XY_<sup>⊺</sup> ) =<sup>�</sup> _i∈_ [ _m_ ] � _j∈_ [ _n_ ]<sup>_XijYij_.</sup> 

## **2 Simultaneous convexification of fractional terms** 

Fractional programming has been studied extensively and has a diverse set of applications. A seminal result of [23] shows how to optimize a linear fractional function over a polytope as long as the denominator is positive over this region. Formally, the result solves a class of linear fractional programs in the following form: 



where _C ∈_ R<sup>_r×n_</sup> , _d_ is an _r_ dimensional vector, ( _a_ 0 _, a_ ) is a vector in R _×_ R<sup>_n_</sup> such that _a_ 0 + _a_<sup>⊺</sup> _x_ is positive over the feasible region, and ( _b_ 0 _, b_ ) is a vector in R _×_ R<sup>_n_</sup> . The key step reduces (1) to the following linear program which can be solved in polynomial time 



Another fundamental result in [56] states that if for any _c ∈_ Z<sup>_n_</sup> the problem 



can be solved in _O_ � _p_ ( _n_ )� comparisons and _O_ � _q_ ( _n_ )� additions then, for ( _a_ 0 _, a_ ) _∈_ Z _×_ Z<sup>_n_</sup> and ( _b_ 0 _, b_ ) _∈_ Z _×_ Z<sup>_n_</sup> such that _a_ 0 + _a_<sup>⊺</sup> _x_ is positive over _X_ , the problem 



can be solved in _O_ ( _p_ ( _n_ ) ( _p_ ( _n_ ) + _q_ ( _n_ ))) time. These results enable polynomial-time solution procedures for a variety of fractional programming problems. Regardless, if either (1) or (3) is provided to a global optimization solver, the resulting relaxation does not exploit these tractability results, raising a question is whether the above results provide any insights for relaxation construction. 

We remark that the polynomial-time algorithms do not imply that the convex hull of a fractional function over _X_ can be separated in polynomial time. To see this, for any _c ∈_ R<sup>_n_</sup> , min� _c_<sup>⊺</sup> _x_ �� _x ∈X_ = _{_ 0 _,_ 1 _}n_ � is easy to solve, as it attains optimum at _xi_ = 1 if _ci <_ 0 and _xi_ = 0 otherwise. Yet, it is hard to separate the convex hull of the graph a fractional function over _{_ 0 _,_ 1 _}_<sup>_n_</sup> , given as follows: 



This is because, if the separation problem could be solved in polynomial time, we could use the ellipsoid algorithm to solve the following optimization problem in polynomial time, see Corollary 2.9 in [75],

<!-- page 5 -->

Convexification techniques for fractional programs 

5 

However, the latter problem is NP-hard as shown in [44] (also, see the later discussion in Example 3). Therefore, unless P = NP, the separation problem for the graph of a linear fractional function over _{_ 0 _,_ 1 _}_<sup>_n_</sup> is not solvable in polynomial time. Moreover, as [54] showed, it is also NP-hard to solve the following optimization problem: 



which implies that it is NP-hard to find a hyperplane separating an arbitrary point from the convex hull of a set involving a single fractional term, that is 



It follows that Charnes-Cooper reformulation and Megiddo’s algorithm do not convexify the fractional function, but only allow us to optimize this function, over the corresponding domain. We will derive a convexification result, in a transformed space, that recovers polynomial-time solvability of (1) and (3) under conditions described above. More importantly, this result yields insights into relaxations of fractional functions for general mixed-integer nonlinear programming problems. 

Our relaxation scheme introduces following variables to represent the fractional terms 



Using these new variables, the problems (1) and (3) are rewritten as: 



where, (1) is modeled with _X_ = _{x | Cx ≤ d, x ≥_ 0 _}_ , whereas, for (3), _X_ is a subset of _{_ 0 _,_ 1 _}_<sup>_n_</sup> such that (2) is easily solvable. Even though 



cannot be easily separated over these domains, we will argue that convex hull of the following set can be separated in polynomial time: 

We highlight the main differences between these sets. Specifically, the _x_ variables are projected out in (4) and one fractional function is replaced with many fractional terms. 

The convex hull of (4) will follow from a more general fact that relates the convex hull of a set to that of its projective transform. Consider a transformation given as follows 



To fix ideas, the transformation _Φ_ maps the set (4) to �( _a_ 0 + _a_<sup>⊺</sup> _x, x_ ) _| x ∈X_ �. Theorem 1, which we show below, allows us to use the convex hull of the transformed set to derive the convex hull of (4). For a subset _S_ of R++ _×_ R<sup>_n_</sup> , the image

<!-- page 6 -->

Taotao He et al. 

6 

of _S_ under _Φ_ can be visualized as follows. First, we homogenize the set _S_ with a scaling variable _σ_ , and obtain a cone 



_S_ can be viewed as the intersection of this cone with _{σ_ = 1 _}_ (after projecting out the first coordinate). Then, we consider a different cross-section of this cone, 



Now, the image of _S_ under _Φ_ is obtained by projecting the new cross-section onto the space of the first and last coordinates. In Figure 1, we exemplify this transformation by showing that quadratic _x_<sup>2</sup> and the reciprocal _x_ <u>1</u><sup>asdifferent</sup> sections of the same cone. 







<!-- Start of picture text -->
(a) Slice: �( y, z ) �� z ≥ y 2 , y ≥ 0�<br>(b) Slice: ( x, z )<br>� ���� z ≥ x 1 �<br><!-- End of picture text -->

Fig. 1: Two views of the cone �( _x, y, z_ ) _∈_ R<sup>3</sup> + �� _y ≤_ _~~√~~_ _<u>xz</u>_ <u>�.</u> When _x_ -coordinate (resp. _y_ -coordinate) is fixed, we obtain the slice shown in Figure(1a) (resp. Figure(1b)). For _λ, γ, θ ≥_ 0, consider rays (25 _λ,_ 5 _λ, λ_ ) and (25 _γ,_ 20 _γ,_ 16 _γ_ ) in the cone and the ray (25 _θ,_ 8 _θ,_ 4 _θ_ ) that is in the convex cone generated by these rays. This observation leads to two convex representations of interest. Specifi= cally, when _y_ -coordinate (resp. _x_ -coordinate) is scaled to 1, we have � <u>258</u><sup>_,_1</sup><sup>_,_</sup> 2<sup><u>1</u></sup> � <u>12</u> �5 _,_ 1 _,_<sup><u>1</u></sup> 5 � +<sup><u>1</u></sup> 2 � 45<sup>_,_1</sup><sup>_,_</sup><sup><u>4</u></sup> 5 � (resp. �1 _,_ 25<sup><u>8</u></sup><sup>_,_</sup> 25<sup><u>4</u></sup> � = <u>45</u> �1 _,_ 5<sup><u>1</u></sup><sup>_,_</sup> 25<sup><u>1</u></sup> � +<sup><u>1</u></sup> 5 �1 _,_ 5<sup><u>4</u></sup><sup>_,_</sup><sup><u>16</u></sup> 25 �). The former is a combination of points on the curve _z_ = _x_<sup><u>1</u>,whilethelatterisaconvex</sup> combination of points on _z_ = _y_<sup>2</sup> . 

**Theorem 1** _For a subset S of_ R++ _×_ R<sup>_n_</sup> _, we have_ 

conv( _S_ ) = �( _ρ, x_ ) �� (1 _, x_ ) _∈ ρ_ conv� _Φ_ ( _S_ )� _, ρ >_ 0� conv� _Φ_ ( _S_ )� = �( _σ, y_ ) �� (1 _, y_ ) _∈ σ_ conv( _S_ ) _, σ >_ 0� _._

<!-- page 7 -->

Convexification techniques for fractional programs 

7 

_Proof_ First, notice that 



Thus, it suffices to prove the first equation. Let _R_ denote the right-hand-side of the first equation. First, we show that _R ⊆_ conv( _S_ ). Let ( _ρ, x_ ) _∈ R_ . Then, ( _ρ_<sup><u>1</u></sup><sup>_,_</sup><sup>_<u>x</u>_</sup> _ρ_<sup>)</sup><sup>_∈_conv</sup> � _Φ_ ( _S_ )�, and thus there exist convex multipliers _λ_ and a set of points ( _ρ_<sup>_j_</sup> _, x_<sup>_j_</sup> ) of _S_ such that 



Thus, 



This shows that ( _ρ, x_ ) _∈_ conv( _S_ ) since ( _ρ_<sup>_j_</sup> _, x_<sup>_j_</sup> ) _∈S_ ,<sup>�</sup> _j_ _<u>ρρλ</u>_<sup>_j_</sup> _<u>j</u>_ = 1 and _<u>ρρλ</u>_<sup>_j_</sup> _<u>j</u> ≥_ 0. Therefore, _R ⊆_ conv( _S_ ). To show the reverse containment conv( _S_ ) _⊆ R_ , we consider a point ( _ρ, x_ ) _∈S_ . It follows readily that 



This shows that (1 _, x_ ) _∈ ρΦ_ ( _S_ ). Therefore, ( _ρ, x_ ) _∈ R_ , and thus _S ⊆ R_ . In addition, the relaxation _R_ is a convex set since it is the projection onto the space of ( _ρ, x_ ) variables of the following intersection 



where the former set is the smallest convex cone that includes conv� _ϕ_ ( _S_ )�, see Corollary 2.6.3 in [65]. Hence, conv( _S_ ) _⊆ R_ as _R_ is convex. _⊓⊔ Remark 1_ In this remark, we show a polynomial-time equivalence of separating conv( _S_ ) and conv� _Φ_ ( _S_ )� from arbitrary points. This, together with the polynomialtime equivalence of separation and optimization [42], implies a polynomial time equivalence of optimization over the two convex hulls. Let (¯ _ρ,_ ¯ _x_ ) _∈_ R++ _×_ R<sup>_n_</sup> . We will use the separation oracle of conv� _Φ_ ( _S_ )� to separate (¯ _ρ,_ ¯ _x_ ) from conv( _S_ ). If <u>1</u> (¯ _σ,_ ¯ _y_ ) := � _ρ_ ¯<sup>_,_</sup><sup>_<u>x</u>_</sup> _ρ_<sup>¯</sup> ¯� _∈_ conv� _Φ_ ( _S_ )�, then, by Theorem 1, we conclude (¯ _ρ,_ ¯ _x_ ) _∈_ conv( _S_ ). Otherwise, the separation oracle returns a linear inequality � _α,_ ( _σ, y_ )� + _β ≤_ 0 to separate (¯ _σ,_ ¯ _y_ ) from conv( _Φ_ ( _S_ )). Then, by Theorem 1, the inequality � _α,_ (1 _, x_ )� + _β · ρ ≤_ 0 separates (¯ _ρ,_ ¯ _x_ ) from conv( _S_ ). Conversely, using Theorem 1 and a separation oracle of conv( _S_ ), we can devise a separation algorithm for conv� _Φ_ ( _S_ )�. _⊓⊔_ Next, we present an application of Theorem 1 that, under certain conditions, relates the convex hull of fractional functions sharing a denominator to that of a set involving just the numerators. We show that convexifying these two sets, denoted _G_ and _F_ respectively, is polynomially equivalent, so that a formulation or separation procedure for one yields that for the other. Consider a vector of base functions _f_ : _X ⊆_ R<sup>_n_</sup> _→_ R<sup>_m_</sup> denoted as _f_ ( _x_ ) = � _f_ 1( _x_ ) _, . . . , fm_ ( _x_ )� and another

<!-- page 8 -->

Taotao He et al. 

8 

vector of functions obtained from the base functions by dividing each of them with a linear form of _f_ , _i.e._ , for _α ∈_ R<sup>_m_</sup> , we consider 



In Theorem 2, we will show that, under certain conditions, the convex hull of one set can be described using that of the other as follows: 



One of the conditions for (7a) to hold is the boundedness of _F_ . The next example shows that such condition is required. 

_Example 1_ Consider a discrete set defined as 



Let _F_ = �(1 _, x_ ) �� _x ≥_ 0 _, x ∈_ Z� and notice that the convex hull of _F_ is its continuous relaxation. For this setting, Theorem 2 is not applicable since _F_ is not bounded. In fact, the equality in (7a) does not hold since the right hand side of (7a) reduces to � _g_ �� _∃ρ ≥_ 0 s _._ t _._ 1 = _g_ 1 + _g_ 2 _, g_ 1 = _ρ, g_ 2 _≥_ 0�, and consists of (0 _,_ 1), which does not belong to conv( _G_ ) because 1+1 _x_<sup>_>_0forall</sup><sup>_x ∈G_.</sup> _⊓⊔_ Example 1 shows that the right hand side of (7a) can include points not in conv( _G_ ). Assume that _F_ is a polyhedron. These extra points arise because, when _F_ is homogenized, with the homogenizing variable set to 0, we obtain the recession cone of the polyhedron instead of a set containing just the origin. However, we can show that these additional points are typically included in cl conv( _G_ ). 

**Theorem 2** _Let F and G be nonempty sets defined as in_ (6) _, and assume that there exists an ϵ >_ 0 _such that_<sup>�</sup> _i∈_ [ _m_ ]<sup>_αifi_(</sup><sup>_x_)</sup><sup>_>ϵforallx∈X⊆_R</sup><sup>_n.IfFis_</sup> _bounded,_ (7a) _holds and if, in addition, f_ 1( _x_ ) = 1 _then_ (7b) _holds. Moreover,_ 



_Proof_ Here, we focus on proving the correctness of (7). The correctness of (8) is shown in Appendix A.1. Consider a lift of _F_ and _G_ , defined as follows, respectively, 



We will invoke Theorem 1 to obtain a convex hull expression of _S_ (resp. _T_ ), which, after projection, yields the equality in (7a) (resp. (7b)). 

First, we establish the equality in (7a). Since _G_ is the projection of _T_ onto the space of _g_ variable and convexification commutes with projection, it suffices to derive the convex hull of _T_ , which is obtained as follows:

<!-- page 9 -->

Convexification techniques for fractional programs 

9 

where the first equality holds due to Theorem 1 and _S_ = _Φ_ ( _T_ ). The second equality is derived using conv( _S_ ) = �( _α_<sup>⊺</sup> _f, f_ ) �� _f ∈_ conv( _F_ )�, where the equality hods since _S_ is obtained as a linear transformation of _F_ . The last equality holds since if the rhs contains a point ( _ρ, g_ ) with _ρ_ = 0, i.e. _g ∈_ 0 conv( _F_ ) then the boundedness of _F_ implies _g_ = 0, contradicting to the equality constraint _α_<sup>⊺</sup> _g_ = 1. Then, we establish the equality in (7b). Similarly, since _F_ is the projection of _S_ , it suffices to derive the convex hull of _S_ , 



where the first equality holds due to Theorem 1 and _T_ = _Φ_ ( _S_ ). The second equality holds since, under the assumption that _f_ 1( _x_ ) = 1, conv( _T_ ) = �( _ρ, g_ ) �� _ρ_ = _g_ 1 _, g ∈_ conv( _G_ )�. To see the last equality, we observe that conv( _G_ ) is bounded since<sup>�</sup> _i_<sup>_αifi_(</sup><sup>_x_)</sup><sup>_> ϵ_andtheboundednessof</sup><sup>_F_impliesthat</sup><sup>_G_isbounded.</sup> _⊓⊔_ 

It is useful to interpret (7a) as arising from a two-step procedure where we first homgenize conv( _F_ ) and then intersect the resulting cone with _α_<sup>⊺</sup> _g_ = 1. To illustrate the relevance of Theorem 2 in convexifying fractional programs, we revisit the result of [56]. 

_Example 2_ We describe a polynomial time algorithm to solve (3) using a polynomialtime algorithm to optimize linear functions over _X_ . Using the equivalence of separation and optimization, (3) can be solved in polynomial time if conv( _G_ ) can be separated in polynomial time, where 



As we showed in Theorem 2, the convex hull of _G_ can be derived from that of _X_ . We use ( _ρ, y_ ) to denote _g_ . The use of _ρ_ is reasonable because the first coordinate is 1 in conv( _F_ ) which, by _g ∈ ρ_ conv( _F_ ), implies that _g_ 1 = _ρ_ . Specifically, the separation problem of conv( _G_ ) is solved as follows. If a point (¯ _ρ,_ ¯ _y_ ) _̸ ∈_ conv( _G_ ) then _ρ >_ ¯ 0 and, therefore,<sup>_<u>y</u>_</sup> _ρ_<sup>¯</sup> ¯ _̸_<sup>_∈_conv(</sup><sup>_X_).Assume</sup><sup>_α_⊺</sup><sup>_x ≤b_isavalidinequalityfor</sup> conv( _X_ ) that<sup>_<u>y</u>_</sup> _ρ_<sup>¯</sup> ¯<sup>doesnotsatisfy.Then,</sup><sup>_α_⊺</sup><sup>_y_¯</sup><sup>_−bρ >_¯0while</sup><sup>_α_⊺</sup><sup>_y −bρ ≤_0foreach</sup> ( _ρ, y_ ) _∈_ conv( _G_ ). _⊓⊔_ 

As shown in [44], minimizing the sum of a linear fractional function and a linear function over _{_ 0 _,_ 1 _}_<sup>_n_</sup> is NP-hard. We relate this hardness result to Theorem 2 in the next example. 

_Example 3_ Consider a linear fractional problem defined as 



where ( _a_ 0 _, a_ ) _∈_ Z _×_ Z<sup>_n_</sup> , ( _b_ 0 _, b_ ) _∈_ Z _×_ Z<sup>_n_</sup> , and _c ∈_ Z<sup>_n_</sup> . We show that (10) is NPhard under Turing reductions. By the equivalence of separation and optimization, (10) is polynomial time solvable for all ( _b_ 0 _, b_ ) if and only if the separation of the convex hull of _G_ is polynomial time solvable, where

<!-- page 10 -->

Taotao He et al. 

10 

By Remark 1 and Theorem 2, if conv( _G_ ) has a polynomial time separation algorithm, so does conv( _F_ ), where 



By the ellipsoid algorithm, the following problem that minimizes a linear function with integer coefficients over _F_ is polynomial time solvable: 



where _α ∈_ Z, and _β_ and _γ_ are vectors in Z<sup>_n_</sup> . However, (11) is NP-hard since the subset-sum problem can be polynomially reduced to it as follows. Consider _w ∈_ Z<sup>_n_</sup> + and _K ∈_ Z+. The subset sum is to decide if there exists an _x ∈{_ 0 _,_ 1 _}_<sup>_n_</sup> such that _w_<sup>⊺</sup> _x_ = _K_ . Let _a_ = _w_ , _α_ = 0, _β_ = ( _−_ 2 _K −_ 1) _· w_ and _γ_ = _w_ . Now, observe that 



## **3 Connections between zero-one fractional and quadratic programming** 

Let _G_ = ( _V, E_ ) be a graph, with _V_ and _E_ as the set of nodes and edges respectively, that has no self-loops. The boolean quadric polytope (BQP) associated with the graph _G_ , denoted as QP _G_ , is defined as the convex hull of 



In particular, we denote by QP _G_ as QP if _G_ is a complete graph. This polytope was introduced in [62], and its polyhedral structure and related algorithmic problems have been studied extensively [15, 16, 33, 14, 47]. BQP is related to the cut polytope [5] via a bijective linear transformation [27]. We show that valid inequalities and convex hull characterizations in special cases of BQP and/or cut-polytope lead to improved relaxations for 0-1 fractional programs. 

We present several BQP inequalities in a homogenized form using an additional variable _ρ_ to make them easier to use later [62]. The McCormick inequalities [55] for _i, j ∈_ [ _n_ ] with _i̸_ = _j_ are as follows: 



the triangle inequalities for _i, j, k ∈_ [ _n_ ] are: 



and the odd-cycle inequalities are described next. Consider a cycle _C ⊆ E_ and a subset _D ⊆ C_ that has an odd number of elements. Let _S_ 0 = _{u ∈ V | ∃e, f ∈ D, e̸_ = _f,_ s.t. _e ∩ f_ = _u}_ and _S_ 1 = _{u ∈ V | ∃e, f ∈ C \ D, e̸_ = _f,_ s.t. _e ∩ f_ = _u}_ ,

<!-- page 11 -->

Convexification techniques for fractional programs 

11 

_i.e._ , _S_ 0 (resp. _S_ 1) is the set of nodes with both (resp. none) of the adjacent edges in _D_ . Then, the odd-cycle inequality is 



Odd-cycle inequalities can be separated in polynomial-time [27, 5]. 

Besides the explicit inequalities in the space of BQP variables, we will also exploit the reformulation-linearization technique (RLT) to relax BQP [70] by introducing new variables that represent monomials of higher degrees. Specifically, given a positive integer 2 _≤ k ≤|V |_ , for each subset _e_ of _V_ of cardinality from 2 to _k_ , we represent the monomial<sup>�</sup> _i∈e_<sup>_xi_withavariable</sup><sup>_ze_.Then,the</sup><sup>_k_thRLT</sup> relaxation of BQP, denoted as RLT _k_ , is the system of linear inequalities obtained from the following system of polynomial inequalities by using relation _xi_ = _xi_<sup>2and</sup> replacing each monomial with its linearization<sup>1</sup> : 



**Lemma 1 ([70])** _For a given d ∈_ Z+ _with d ≥_ 2 _, the convex hull of_ �( _x, z_ ) _| x ∈ {_ 0 _,_ 1 _}_<sup>_d_</sup> _, ze_ =<sup>�</sup> _i∈e_<sup>_xi∀e ⊆_[</sup><sup>_d_]</sup><sup>_s.t.|e| ≥_2</sup> � _is given by_ RLT _d−_ 1 _._ 

## 3.1 Zero-one linear fractional programs and BQP 

In this subsection, we focus on the problem of minimizing the sum of a linear fractional function and a linear function with binary variables 



where ( _a_ 0 _, a_ ) and ( _b_ 0 _, b_ ) are vectors in R _×_ R<sup>_n_</sup> , _c_ is a vector in R<sup>_n_</sup> , and the _a_ 0 + _a_<sup>⊺</sup> _x_ is assumed to be positive on _{_ 0 _,_ 1 _}_<sup>_n_</sup> . For a subset _I_ of [ _n_ ], consider the linear fractional zero-one set defined as: 



where _a_ 0 + _a_<sup>⊺</sup> _x_ is assumed to be positive on _{_ 0 _,_ 1 _}_<sup>_n_</sup> . We will use valid inequalities of BQP to study the convex hull of _G_ [ _n_ ], and will refer to this convex hull as the _linear fractional polytope_ (LFP). Clearly, the fractional program (12) is equivalent to maximizing a linear function over LFP. The linear fractional set _GI_ has also appears in reformulations of linear fractional zero-one programs [74, 17, 57], where the objective is to optimize the sum of ratios of affine functions subject to a set of linear constraints. This class of problems has many applications including assortment planning, facility location, and mean dispersion, see [17]. 

A tractable (polynomial-size) description of LFP is not possible, unless P=NP, since such a description would yield a polynomial time algorithm to solve (12), 

> 1 Observe that unlike the standard notation, our usage of RLT _k_ linearizes degree _k_ + 1 monomials.

<!-- page 12 -->

Taotao He et al. 

12 

which is shown to be NP-hard in Example 3. Instead, we propose a hierarchy of polyhedral relaxations of LFP. For _k ∈_ [ _n_ ], the _k-term relaxation_ of LFP is defined as follows: 



where conv( _GI_ ) is extended to the space of _G_ [ _n_ ] by appending the remaining variables so that the intersection is well-defined. In particular, we will use valid inequalities of BQP to describe the _k_ -term relaxation of LFP. To make this connection apparent, we begin with a remark on a slightly general setting. 

_Remark 2_ Let _f_ ( _·_ ) be a vector of functions mapping from _{_ 0 _,_ 1 _}_<sup>_n_</sup> to R<sup>_m_</sup> , and consider two sets 



Assume that _a_ 0+ _a_<sup>⊺</sup> _x_ is positive on _{_ 0 _,_ 1 _}_<sup>_n_</sup> . By setting _α_ = ( _a_ 0 _, a_<sup>⊺</sup> _,_ 0) _∈_ R _×_ R<sup>_n_</sup> _×_ R<sup>_m_</sup> and invoking Theorem 2, the convex hull of _G_ is given as follows: 

conv( _G_ ) = �( _ρ, y, g_ ) �� ( _ρ, y, g_ ) _∈ ρ_ conv( _F_ ) _, a_ 0 _ρ_ + _a_ ⊺ _y_ = 1 _, ρ ≥_ 0� _.⊓⊔_ Now, we use Remark 2 to relate the convex hull of _GI_ and BQP. For _I ⊆_ [ _n_ ], let _G_ ( _I_ ) be the graph with _V_ = [ _n_ ] and _E_ = �( _i, j_ ) �� _i ∈ I, j̸_ = _i_ �. Letting _f_ ( _x_ ) = ( _xi_ ) _i∈I_ , Remark 2 yields 



where _ℓi_ ( _y, w_ ) := ( _a_ 0 + _ai_ ) _yi_ +<sup>�</sup> _j̸_ = _i_<sup>_ajwij_.Observethatwerelax</sup><sup>_xi×_(</sup><sup>_a_0+</sup> _a_<sup>⊺</sup> _x_ ) instead of _xi × a_ 0+1 _a_<sup>⊺</sup> _x_<sup>over</sup><sup>_{_0</sup><sup>_,_1</sup><sup>_}n_usingtechniquesin[64,76].Sincewe</sup> can distribute the product over the summation and allows us to leverage BQP literature to derive inequalities, our approach performs significantly better (see Section 6). 

Next, we use valid inequalities of BQP and (13) to derive, for various settings, explicit descriptions of the _k_ -term relaxations. For _I ⊆ V_ with _|I|_ = 1, the graph _G_ ( _I_ ) is acyclic. Proposition 8 in [62] shows that, in this case, QP _G_ ( _I_ ) is described by McCormick inequalities. This, together with (13), yields that the following explicit description of the 1-term relaxation of LFP: 



We next characterize the _k_ -term relaxation for _k ≥_ 2 using a classical decomposition result (see [67] and Theorem 1 in [30]).

<!-- page 13 -->

Convexification techniques for fractional programs 

13 

**Lemma 2** _For i ∈_ [ _m_ ] _, let Di be a subset in the space of variable_ ( _xi, y_ ) _, and let D_ := �( _x, y_ ) �� ( _xi, y_ ) _∈ Di for i ∈_ [ _m_ ]� _. If_ proj _y_ ( _D_ 1) = _· · ·_ = proj _y_ ( _Dm_ ) = _V and V is a set of finite affinely independent points,_ conv( _D_ ) = �( _x, y_ ) �� ( _xi, y_ ) _∈_ conv( _Di_ ) _for i ∈_ [ _m_ ]� _._ 

**Corollary 1** _The_ 2 _-term relaxation is given by_ (1-Term) _and_ (Triangle) _._ 

The _k_ -term relaxation requires a characterization of QP _G_ ( _I_ ), for _I ⊆ V_ with _|I|_ = _k_ . Unlike the case for _k_ = 2, when _k ≥_ 3, Lemma 2 does not decompose QP _G_ ( _I_ ) into lower dimensional sets. However, _k_<sup>th</sup> -level RLT can be used to describe the _k_ -term relaxation. This result relies on the observation that _k_<sup>th</sup> -level RLT introduces variables so that the decomposition lemma can be invoked. 

**Proposition 1** _For_ 2 _≤ k ≤ n −_ 1 _, the k-term relaxation is given as follows_ 



_where, for each S ⊆_ [ _n_ ] _with_ 2 _≤|S| ≤ k_ + 1 _, the variable wS represents_ <u>�</u> _a_ 0 _<u>j</u>_ + _<u>∈Sa</u>_<sup>⊺</sup><sup>_x_</sup> _x_<sup>_j._</sup> 

3.2 Bilinear fractional programs with box constraints and BQP 

In this subsection, we consider the bilinear fractional programming problem with box constraints 



where _A_ and _B_ are two _n × n_ upper triangular matrices with _zero-diagonal_ , and _c, d ∈_ R<sup>_n_</sup> . We assume that the denominator _x_<sup>⊺</sup> _Ax_ + _c_<sup>⊺</sup> _x_ + _c_ 0 is positive over the box. The main result of this subsection, Proposition 2, implies that the continuous optimization problem (14) is equivalent to its discrete counterpart, that is, there exists an optimal solution _x_<sup>_∗_</sup> such that _x_<sup>_∗_</sup> _∈{_ 0 _,_ 1 _}_<sup>_n_</sup> . This class of optimization problems appears in many application areas, _e.g._ , bond portfolio optimization [49], maximum mean dispersion problem [63], and feature selection [58]. 

We will show that (14) is closely related to BQP. Towards this end, we linearize the objective function by introducing variables. Let _G_ = ( _V, E_ ) be a graph with _V_ = [ _n_ ] and 



which consists of the indices of the non-zero entries in _A_ and _B_ . With the graph _G_ , we denote the denominator as 



Now, we introduce a variable _ρ ∈_ R, a variable _yi_ for each node _i ∈ V_ , and _wij_ for each edge ( _i, j_ ) _∈ E_ , and require that ( _ρ, y, w_ ) _∈GG_ , where

<!-- page 14 -->

Taotao He et al. 

14 

It follows readily that the bilinear fractional program (14) is equivalent to 



The set _GG_ above can be replaced with conv( _GG_ ) without affecting the optimal value since the objective function is linear. In other words, it suffices to study conv( _GG_ ). 

Now, we show that the convexification of _GG_ and of the boolean quadric polytope QP _G_ are equivalent, and, thus polyhedrality of QP _G_ implies that of conv( _GG_ ). 

**Proposition 2** _Assume that qG_ ( _·_ ) _is positive on_ [0 _,_ 1]<sup>_|V |_</sup> _. Then,_ 



Next, we discuss some consequences of this equivalence result. It is shown in [36] that, for a complete graph _G_ , there does not exist a polynomial-sized extended formulation for conv( _GG_ ). Neither does a polynomial-time separation algorithm exist unless P = NP. Nevertheless, we exploit BQP to construct relaxations of _GG_ . Let the _odd-cycle_ relaxation of _GG_ be as follows: 



Using standard results obtained for QP _G_ , this relaxation describes the convex hull of _GG_ if _G_ is a series-parallel graph. A graph is _series-parallel_ if it arises from a forest by repeatedly replacing edges by parallel edges or by edges in series. 

**Corollary 2** _If G is series-parallel graph then_ (14) _is polynomial-time solvable using the odd-cycle relaxation of GG._ 

_Remark 3_ Proposition 2 generalizes to multilinear fractional programming with box constraints. This problem is equivalent to minimizing a linear function over the _multilinear polytope_ , a polytope that has been studied extensively, see [28, 29, 30, 31, 32] and references therein. We elaborate on how this research can be leveraged for multilinear fractional programming. Let _G_ = ( _V, E_ ) be a hypergraph, where _V_ is the set of nodes of _G_ , and _E_ is a set of subsets of _V_ of cardinality at least two, named the hyperedges of _G_ . With a hypergraph _G_ , the multilinear polytope MP _G_ is defined as the convex hull of

<!-- page 15 -->

Convexification techniques for fractional programs 

15 

On the other hand, minimizing the ratio of two multilinear functions over the box constraints is equivalent to minimizing a linear function over a set _MG_ , which is defined as follows. With a hypergraph _G_ , we associate a multilinear function _qG_ ( _x_ ) =<sup>�</sup> _e∈E_<sup>_ae_</sup> � _i∈e_<sup>_xi_+</sup><sup>_c_⊺</sup><sup>_x_+</sup><sup>_c_0andaset</sup> 



Then, by Theorem 2, it follows that 



Here, although the original problem is stated over [0 _,_ 1]<sup>_n_</sup> , the restriction to _{_ 0 _,_ 1 _}_<sup>_|V |_</sup> in MP _G_ does not change the optimal value because simultaneous convex hull of multilinear functions over [0 _,_ 1]<sup>_n_</sup> is the same as that over _{_ 0 _,_ 1 _}_<sup>_n_</sup> , see Corollary 2.7 in [73]. _⊓⊔_ 

## **4 Ratio of quadratics via copositive optimization** 

In this section, we consider a class of quadratic fractional optimization problems defined as follows 



where _X_ is a subset of R<sup>_n_</sup> , and _L_ is an affine set of R<sup>_n_</sup> . Assume that _X ∩L_ is non-empty and bounded, and the denominator _q_ ( _x_ ) := _x_<sup>⊺</sup> _Ax_ + _a_<sup>⊺</sup> _x_ + _a_ 0 is positive over _X ∩L_ . Let 



Then, the quadratic fractional program (16) is equivalent to minimizing the linear function _b_ 0 _ρ_ + _⟨b, y⟩_ + _⟨B, Y ⟩_ over _G_ . Thus, optimzing the linear function over the convex hull of _G_ would yield a relaxation with no gap. In the following, we will establish an equivalence between the convexification of _G_ and _F_ , where 



The set _F_ has been studied extensively in various settings; see [72, 18, 1, 21, 45, 81, 46] for various recent results and [19] for a survey of earlier results. 

To describe the convex hull characterizations of _F_ , we introduce the following notation that we will use throughout the rest of the section. A matrix _M ∈_ S<sup>_d_</sup> is called completely positive if there exists _k_ nonnegative vectors _h_ 1 _, h_ 2 _, . . . , hk_ in R<sup>_d_</sup> +<sup>suchthat</sup><sup>_M_=�</sup> _i∈_ [ _k_ ]<sup>_hihi_⊺.Wewilluse</sup><sup>_CPd_todenotethesetof</sup><sup>_d × d_</sup> completely positive matrices. Given ( _ρ, x, X_ ) _∈_ R _×_ R<sup>_d_</sup> _×_ S<sup>_d_</sup> , let

<!-- page 16 -->

Taotao He et al. 

16 

Now, we prove the equivalence of convexification between _G_ and _F_ . Besides the presence of fractions in _G_ , the sets _G_ and _F_ also differ since the domain in _G_ is intersected with an affine set. Thus, the equivalence result requires a facial decomposition besides Theorem 2. The techniques are inspired by the proof of Theorem 2.6 in [18]. 

**Proposition 3** _Assume that q_ ( _x_ ) _>_ 0 _over a non-empty bounded set X ∩L. Suppose that L_ = _{x | Cx_ = _d}, where C ∈_ R<sup>_m×n_</sup> _and d is a vector in_ R<sup>_m_</sup> _. Then,_ 



_If the affine set L is_ R<sup>_n_</sup> _then_ conv( _F_ ) = �( _x, X_ ) �� (1 _, x, X_ ) _∈ σ_ conv( _G_ ) _, σ ≥_ 0� _._ 

Next, we specialize the results in Proposition 3 to three cases. First, we consider the case when _X_ is the non-negative orthant. It follows readily that the convex hull of _F_ can be described by the cone of completely positive matrices, that is 



Thus, by Proposition 3, we obtain a copositive programming reformulation for minimizing a quadratic fractional function over a polytope. This result extends the copositive programming formulation for minimizing a quadratic function over a polytope shown in [18, 19]. 

**Corollary 3** _If X is the non-negative orthant then_ (16) _can be formulated as_ 



_Remark 4_ Binary variables can be handled in this setup easily. We will rewrite 0 _≤ xi ≤_ 1 as _xi_ + _si_ = 1 with _xi, si ≥_ 0 . Assume that in the matrix _X_ the row (column) index of variable _xi_ is _p_ and that of _si_ is _q_ . All entries in a completely positive matrix and, therefore, _Xpq_ is non-negative. In other words, if we require _Xpq_ = 0, we are restricted to a face of the set of completely positive matrices. Since each extreme ray of the completely positive matrices is of the form _hh_<sup>⊺</sup> for some _h ≥_ 0, it follows that extreme rays of the cone that belong to this face satisfy that either _hp_ or _hq_ is zero. Moreover, since all extreme rays satisfy _hp_ + _hq_ = 1, because _xi_ + _si_ = 1 is imposed as _L_ is enforced in Proposition 3, it follows that each extreme ray, _h_ , satisfies the binary conditions. _⊓⊔_ 

Second, we consider the case when _X_ is a ball of radius 1 centered at origin, that is _{x | ∥x∥_ 2 _≤_ 1 _}_ where _∥· ∥_ 2 is the Euclidean norm. In this case, it follows from [72, 19] that the convex hull of _F_ can be described using the Shor’s semidefinite programming (SDP) relaxation and reformulation-linearization constraints,

<!-- page 17 -->

Convexification techniques for fractional programs 

17 

where _L_ := Diag(1 _, −_ 1 _, . . . , −_ 1). This, together with Proposition 3, yields a polynomial time solvable SDP formulation for (16). When we specialize this formulation to the case where the affine space _L_ is R<sup>_n_</sup> , we obtain a polynomial time solvable SDP formulation for optimizing the ratio of two quadratics over an ellipsoid, thus recovering the result of [7]. On the other hand, this result can be generalized by using results that convexify _F_ when _X_ is jointly defined by a ball and additional non-intersecting constraints [21, 45, 81, 46]. 

Last, we use Proposition 3 to derive tractable envelopes of bivariate quadratic fractional functions. More specifically, we consider the graph of the ratio of bivariate quadratic and linear functions over a convex quadrilateral 



where _X_ is a convex quadrilateral in R<sup>2</sup> , and _a_<sup>⊺</sup> _x_ + _a_ 0 is assumed to be positive over the domain _X_ . For the special case where the domain is a box in the positive orthant, the numerator is a non-negative linear function, and the denominator is a positive linear function, [76] relies on the linearity of the numerator to limit the domain of the function, and then derives the convex and concave envelope of the fraction. Special cases of these relaxations are used in mixed-integer nonlinear programming solvers [78, 60, 10] to relax factorable functions. We will now present an SDP formulation for the convex hull of _S_ . This generalizes the class of fractional functions to allow for a nonlinear numerator, a setting in which the convex extension argument does not apply. 

**Corollary 4** _Assume that X_ = _{x | Cx ≤ d} is a convex quadrilateral in the plane, and a_<sup>⊺</sup> _x_ + _a_ 0 _is positive on X . Then, an SDP formulation for_ conv( _S_ ) _is given as follows_ 



## **5 Multiple denominators** 

In this section, we treat the case where there are multiple denominator expressions. In Section 5.1, we consider the univariate case in two settings. First, we treat the case where the variable is raised to various powers in the denominator, and second, we consider the case where expressions in the denominator involve shifts of this variable by different constants. In each case, we derive convex hull formulation using the moment-hull characterization. In Section 5.2 we consider the multivariate case for 0 _−_ 1 variables, where multiple linear expressions form denominators. In this case, we develop a hierarchy of relaxations converging to the convex hull.

<!-- page 18 -->

Taotao He et al. 

18 

## 5.1 Univariate case: convex hull formulation 

In this section, we are interested in developing convex hulls for: 



and 



where _p, q ∈_ Z+, _r ∈_ R<sup>_n_</sup> is a vector such that _r_ 1 _< ... < rn_ , _X_ is a closed set such that none of the denominators attain zero. The first result generalizes the moment hull to allow fractional terms. This is useful to simultaneously relax fractions and powers instead of the current practice of relaxing them separately. The set _Gr_ occurs in chemical process design problems where Underwood equations are modeled using functions in _Gr_ and _ri_ are relative volatilities of components in a chemical mixture [79]. 

We will relate the convex hulls of _Gr_ and _Gp,q_ to the convex hull of the moment curve which is described as follows. Let _d ∈_ Z+ and _X_ be a subset of R. Then, the moment curve in R<sup>_d_+1</sup> with support _X_ is defined as follows 



When _X_ is a discrete set (resp. an interval) the convex hull of _Md_ is referred to as a _cyclic polytope_ (resp. _moment hull_ ). The Gale evenness condition in [38] provides a characterization of facets of a cyclic polytope, [13] provides an extended formulation for a cyclic polytope, and [35] provides a polynomial-sized SDP formulation for a certain class of cyclic polytopes. The moment hull is SDP representable as follows, see Section 3.5.4 in [12]. Suppose that _X_ = [ _a, b_ ], and let _H_ : R<sup>2</sup><sup>_d_+1</sup> _→_ S<sup>_d_+1</sup> be a linear transformation that maps _µ_ = ( _µ_ 0 _, µ_ 1 _, . . . , µ_ 2 _d_ ) to a Hankel matrix _H_ ( _µ_ ), that is 



If _d_ is odd, ( _µ_ 0 _, µ_ 1 _, . . . , µd_ ) _∈_ conv( _Md_ ) if and only if 



If _d_ is even, ( _µ_ 0 _, µ_ 1 _, . . . , µd_ ) _∈_ conv( _Md_ ) if and only if

<!-- page 19 -->

Convexification techniques for fractional programs 

19 

In our study, we will use the homogenization of conv( _Md_ ), that is, the conic hull of _Md_ , denoted as cone( _Md_ ). An explicit description of cone( _Md_ ) is obtained by dropping the constraint _µ_ 0 = 1 in a polyhedral/SDP representation of conv( _Md_ ). 

We start by establishing that convexifying the moment curve and the curve _Gp,q_ are equivalent. The proof of this result follows directly from Theorem 2. 

**Corollary 5** _Let p, q ∈_ Z+ _, and assume that x_<sup>_p_</sup> _>_ 0 _for every x ∈X . Then,_ 



Next, we consider _Gr_ defined in the beginning of this section, which we refer to as _G_ by dropping the subscript for the remainder of this section. In the following, we show that the convex hull of _G_ is isomorphic to the convex hull of _Mn_ +1. Our proof consists of two steps. Using partial fraction decomposition and Theorem 1, we will establish an isomorphism between the convex hull of _G_ and that of the following curve given by polynomials, 



where _f_ 0( _x_ ) =<sup>�</sup><sup>_n_</sup> _j_ =1<sup>(</sup><sup>_x −rj_),for</sup><sup>_i∈_[</sup><sup>_n_],</sup><sup>_fi_(</sup><sup>_x_)=�</sup> _j̸_ = _i,_ 0<sup>(</sup><sup>_x −rj_),and</sup><sup>_fn_+1(</sup><sup>_x_)=</sup> � _nj_ =0<sup>(</sup><sup>_x−rj_).Touse thisresult, we firstestablishan isomorphismbetween</sup><sup>_F_and</sup> the moment curve _Mn_ +1 in the following lemma. 

**Lemma 3** _Let rn_ +1 _be a real number not in {r_ 0 _, . . . , rn}, and consider an_ ( _n_ + 2) _×_ ( _n_ + 2) _matrix T with entries_ ( _βij_ )<sup>_n_</sup> _i,j_<sup>+1</sup> =0<sup>_,whereforeachrowi ∈{_0</sup><sup>_} ∪_[</sup><sup>_n_+ 1]</sup> 



_Then, Mn_ +1 = _T F, and F_ = _T_<sup>_−_1</sup> _Mn_ +1 _._ 

We first assume that<sup>�</sup><sup>_n_</sup> _i_ =1<sup>(</sup><sup>_x−ri_)</sup><sup>_>_0 for all</sup><sup>_x ∈X_. The case with �</sup><sup>_n_</sup> _i_ =1<sup>(</sup><sup>_x−ri_)</sup><sup>_<_0</sup> can be handled similarly by considering _−fi_ ( _x_ ) for some _i_ instead. The applications described above satisfy that<sup>�</sup><sup>_n_</sup> _i_ =1<sup>(</sup><sup>_x −ri_)issign-invariantover</sup><sup>_X_.</sup> 

**Proposition 4** _Assume r_ 0 _, r_ 1 _, . . . , rn are distinct reals such that_<sup>�</sup><sup>_n_</sup> _i_ =1<sup>(</sup><sup>_x−ri_)</sup><sup>_>_0</sup><sup>_._</sup> _Then,_ 



The assumption that<sup>�</sup><sup>_n_</sup> _i_ =1<sup>(</sup><sup>_x −ri_)doesnotchangesigncanberelaxedasfollows.</sup> We can split _X_ into two subsets, one where the number of _ri_ values larger than _x_ is even and another where this number is odd. Then, since<sup>�</sup><sup>_n_</sup> _i_ =1<sup>(</sup><sup>_x −ri_)issign-</sup> invariant over these subsets, the convex hull of their union can be obtained using disjunctive programming [4].

<!-- page 20 -->

Taotao He et al. 

20 

5.2 Multivariate case: a hierarchy of relaxations 

Consider the following problem: 



where _m, n ∈_ Z+, _ai, bi ∈_ R<sup>_n_</sup> , _ai_ 0 _, bi_ 0 _∈_ R, and _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x>_0forevery</sup><sup>_x∈X_.</sup> Assume _X_ can be described using a system of linear inequalities, that is, _X_ = _{x | Cx ≥ d} ∩{_ 0 _,_ 1 _}_<sup>_n_</sup> , where _C_ is an _r × n_ matrix and _d_ is an _r_ -dimensional vector. Clearly, this maximization problem is equivalent to maximizing<sup>�</sup> _i∈_ [ _m_ ]<sup>_bi_0</sup><sup>_ρi_+</sup><sup>_b_</sup> _i_<sup>⊺</sup><sup>_yi_</sup> over the following set 



where _ρ_ = ( _ρ_<sup>1</sup> _, . . . , ρ_<sup>_m_</sup> ) and _y_ = ( _y_<sup>1</sup> _, . . . , y_<sup>_m_</sup> ). In this section, we present a hierarchy of convex outer-approximations for _G_ . For _k ∈_ [ _n_ ], the _k_<sup>th</sup> level relaxation of _G_ is related to the _k_<sup>th</sup> level RLT of the feasible region _X_ , denoted as RLT _k_ ( _X_ ). The relaxation RLT _k_ ( _X_ ) is defined as the system of linear inequalities obtained by linearizing the following system of polynomial inequalities using the relation _xi_ = _x_<sup>2</sup> _i_<sup>andrepresentingthemonomial�</sup> _i∈e_<sup>_xi_withanintroducedvariable</sup><sup>_ze_</sup> after distributing products: 



We begin with a base relaxation using ideas in Section 3.1. Consider the following lifting _G_<sup>1</sup> of _G_ in the space of ( _ρ, y, x_ ) variables, that is 



More generally, _G_<sup>_k_</sup> will denote the set used to construct the _k_<sup>th</sup> level relaxation in our proposed hierarchy. Then, we project _G_<sup>1</sup> into _m_ subspaces, where for _i ∈_ [ _m_ ], _Gi_<sup>1denotestheprojectionof</sup><sup>_G_1ontothespaceof(</sup><sup>_ρi, yi, x_)variables.Torelax</sup> each projection, we introduce variable _wjr_<sup>_i_tolinearize</sup> _aix_ 0+ _<u>j</u> xar_<sup><u>⊺</u></sup> _i_<sup>_x_,andconstructthe</sup> following relaxation:

<!-- page 21 -->

Convexification techniques for fractional programs 

21 

where the four linear constraints are obtained by linearizing the following constraints, respectively, 





We motivate our relaxation hierarchy by first considering a simple way to tighten _R_<sup>1</sup> , which does not yield the convex hull of _G_ . This relaxation replaces RLT1( _X_ ) in the definition of _R_<sup>1</sup> _i_<sup>withthe</sup><sup>_n_th-levelRLTrelaxationof</sup><sup>_X_.</sup> 

_Example 4_ Consider the case where _m_ = 2 and _n_ = 2. Let _a_ 10 = 1 and _a_ 1 = (2 _,_ 4), and _a_ 20 = 1 and _a_ 2 = (3 _,_ 5). In this case, the set _G_ of our interest consists of the following four points listed in the space of variables ( _ρ_<sup>1</sup> _, y_ 1<sup>1</sup><sup>_, y_</sup> 2<sup>1</sup><sup>_, ρ_2</sup><sup>_, y_</sup> 1<sup>2</sup><sup>_, y_</sup> 2<sup>2):</sup> 

1 _,_ 0 _,_ 0 _,_ 1 _,_ 0 _,_ 0 and _._ � � � 13<sup>_,_1</sup> 3<sup>_,_0</sup><sup>_,_1</sup> 4<sup>_,_1</sup> 4<sup>_,_0</sup> � � 15<sup>_,_0</sup><sup>_,_</sup> 5<sup>1</sup><sup>_,_</sup> 6<sup>1</sup><sup>_,_0</sup><sup>_,_1</sup> 6 � � 71<sup>_,_1</sup> 7<sup>_,_1</sup> 7<sup>_,_1</sup> 9<sup>_,_1</sup> 9<sup>_,_1</sup> 9 � It can be verified that the linear inequality 25 _ρ_<sup>1</sup> _−_ 4 _y_ 1<sup>1</sup><sup>_−_24</sup><sup>_ρ_2</sup><sup>_≤_1isvalidfor</sup><sup>_G_.</sup> However, this inequality is not valid for the relaxation obtained by individually convexifying each linear fractional function. To see this, let _Gi_<sup>1=</sup> �( _ρ_<sup>_i_</sup> _, y_<sup>_i_</sup> _, x_ ) �� ( _ρ_<sup>_i_</sup> _, y_<sup>_i_</sup> ) = 1+(1 _a,x_<sup><u>⊺</u></sup> _i_ <u>)</u><sup>_x,x ∈{_0</sup><sup>_,_1</sup><sup>_}_2�</sup> . Now, maximizing 25 _ρ_<sup>1</sup> _−_ 4 _y_ 1<sup>1</sup><sup>_−_24</sup><sup>_ρ_2over</sup><sup>_{_(</sup><sup>_ρ, y, x_)</sup><sup>_|_</sup> ( _ρ_<sup>_i_</sup> _, y_<sup>_i_</sup> _, x_ ) _∈_ conv( _Gi_<sup>1)for</sup><sup>_i_=1</sup><sup>_,_2</sup><sup>_}_yields9,showingthatintersectingconv(</sup><sup>_G_</sup> _i_<sup>1)</sup> does not yield conv( _G_ ). _⊓⊔_ 

This discrepancy occurs because we have not exploited that ( _y_<sup>_i_</sup> _, w_<sup>_i_</sup> ) _∈ ρ_<sup>_i_</sup> RLT _n_ ( _X_ ) and ( _y_<sup>_j_</sup> _, w_<sup>_j_</sup> ) _∈ ρ_<sup>_j_</sup> RLT _n_ ( _X_ ) are scalar multiples of one another. To exploit this, first observe that the convex hull of _U_ is a simplex, where 



Therefore, for any point in the convex hull, there is a unique set of barycentric coordinates (convex multipliers associated with the extreme points of conv( _U_ ).) Since ( _y_<sup>_i_</sup> _, w_<sup>_i_</sup> ) scales to ( _y_<sup>_j_</sup> _, w_<sup>_j_</sup> ), for all _i̸_ = _j_ , we write: 

<u>�</u> _ai_ 0 +<sup><u>�</u></sup> _<u>j∈S</u>_<sup>_aij_</sup> <u>��</u> _t∈S_<sup>_xt_+</sup><sup><u>�</u></sup> _r̸∈S_<sup>_air_</sup> <u>�</u> _t∈S∪{r}_<sup>_xt_</sup> _uS_ = _ai_ 0 + _a_<sup><u>⊺</u></sup> _i_<sup>_x_</sup> _,_ and introduce variable _wS_<sup>_i_torepresent</sup> _a_ <u>�</u> _i_ 0 _<u>j</u>_ + _<u>∈Sa</u>_<sup><u>⊺</u></sup> _i_<sup>_xxj_.Foreach</sup><sup>_i∈_[</sup><sup>_m_]and</sup><sup>_S⊆_[</sup><sup>_n_],</sup> the above equality describes a linear relation between _uS_ and _wS_<sup>_i_.Moreover,ev-</sup> ¯ ery function of 0 _−_ 1 variables, and, therefore, _wS_<sup>_i_,canbeexpressedasalinear</sup> combination of ( _uS_ ) _S⊆_ [ _n_ ].

<!-- page 22 -->

Taotao He et al. 

22 

Formally, for each 2 _≤ k ≤ n_ , we consider a lift of _G_ given as follows, 



For each _i ∈_ [ _m_ ], let _Gi_<sup>_k_denotetheprojectionof</sup><sup>_Gk_ontothespaceof(</sup><sup>_ρi, yi, u_)</sup> variables. A relaxation of _Gi_<sup>_k_isgivenasfollows</sup> 



where _wT_<sup>_i_=</sup><sup>_y_</sup> _T_<sup>_i_if</sup><sup>_T_=</sup><sup>_{j}_forsome</sup><sup>_j∈_[</sup><sup>_n_].Let(</sup><sup>_Rk_)</sup> _k_<sup>_n_</sup> =1<sup>beahierarchyof</sup> relaxations for _G_ , where 



## **6 Theoretical comparisons and computational experiments** 

In this section, we consider the constrained mixed-binary fractional programs, propose a relaxation for them using quadratic programming, and show that the resulting relaxation is tighter than relaxations used in the fractional programming literature. Then, we perform a computational study of relaxations for binary fractional programs occurring in assortment optimization using our reformulation based on (1-Term). Then, we consider a set arising from chemical process design and demonstrate that our relaxation based on the construction in Section 5.1 closes significant gap relative to standard relaxation techniques. Our computational experiments are performed on a MacBook Pro with Apple M1 Pro with 10-cores CPU and 16 GB of memory. The code is written in Julia v1.6 [11], and our formulations are modeled using JuMP v1.4.0 [52] and solved using Gurobi v10.0.2 [43] as an MIP solver and SCIP v8.0 [10] as an MINLP solver. 

## 6.1 A polynomial-sized relaxation for fractional programs and theoretical comparisons 

In this section, we leverage Theorem 2 and simple outer-approximations for quadratic programs to propose a polynomial-sized relaxation (see (20) and (22)/(23) below) for constrained fractional programs, and theoretically compare its tightness relative to existing relaxations. Our results show that this approach yields relaxations

<!-- page 23 -->

Convexification techniques for fractional programs 

23 

that are tighter than those in the literature. Specifically, we will focus our attention on: 



where we assume that _X_ = � _x ∈{_ 0 _,_ 1 _}_<sup>_p_</sup> _×_ R<sup>_n−p_��</sup> _Cx ≤ d_ � for _C ∈_ R<sup>_r×n_</sup> , _d ∈_ R<sup>_r_</sup> , _X_ is bounded, and _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x>_0forall</sup><sup>_x_thatsatisfy</sup><sup>_Cx≤d_and</sup><sup>_xj∈_[0</sup><sup>_,_1]</sup> for _j ∈_ [ _p_ ]. The special case with _p_ = _n_ will be referred to as _binary fractional programming_ (BFP). An approach used to reformulate (FP) is to introduce _ρ_<sup>_i_</sup> = _ai_ 0+1 _a_<sup><u>⊺</u></sup> _i_<sup>_x_and</sup><sup>_y_</sup> _j_<sup>_i_=</sup> _xj ai_ 0+ _a_<sup><u>⊺</u></sup> _i_<sup>_x_forall</sup><sup>_i ∈_[</sup><sup>_m_]and</sup><sup>_j∈_[</sup><sup>_n_].Then,(FP)isreformulatedas</sup> 





where _Cx ≤ d_<sup>¯</sup> consists of the inequalities _Cx ≤ d_ , and _xj ∈_ [0 _,_ 1] for _j ∈_ [ _p_ ]. This reformulation leads to one of the most popular polyhedral relaxations for (FP) [51, 57]. The relaxation replaces (18b) with McCormick inequalities. In particular, letting _ρ_<sup>_i_</sup> ( _L_ ) and _ρ_<sup>_i_</sup> ( _U_ ) (resp. _xj_ ( _L_ ) and _xj_ ( _U_ )) be lower and upper bounds on variable _ρ_<sup>_i_</sup> (resp. _xj_ ), a polyhedral relaxation for the feasible region of (18) is given as follows: 



where _ρ_ := ( _ρ_<sup>_i_</sup> )<sup>_m_</sup> _i_ =1<sup>and</sup><sup>_y_:= (</sup><sup>_yi_)</sup> _i_<sup>_m_</sup> =1<sup>. The strength of McCormick inequalities relies</sup> heavily on the bounds of the associated variables. For unconstrained BFP, we have that _xj_ ( _L_ ) = 0, _xj_ ( _U_ ) = 1, _ρ_<sup>_i_</sup> ( _L_ ) = <u>�</u> _<u>nj</u>_ =01<sup>_aij_,and</sup><sup>_ρi_(</sup><sup>_U_)=</sup> _a_ <u>1</u> _i_ 0<sup>.Forthegeneral</sup> case, we assume that these bounds are obtained by minimizing/maximizing their defining functions over the linear constraints using linear programming. 

We now consider an alternate relaxation, based on the techniques developed in this paper. To solve (FP), it suffices to convexify _G_ := _∩i_<sup>_m_</sup> =1<sup>_Gi_,where</sup> 



Although, tighter relaxations can be derived using copositive programming as in Section 4 or the hierarchy of Section 5.2, we focus, here, on the polynomial-sized

<!-- page 24 -->

Taotao He et al. 

24 

relaxations from Section 3 and RLT constraints obtained at the first level. Applying Theorem 2, we get 



where _F_ = �( _x, xx_<sup>⊺</sup> ) �� _Cx ≤ d,_<sup>¯</sup> _x ∈{_ 0 _,_ 1 _}_<sup>_p_</sup> _×_ R<sup>_n−p_�</sup> . As mentioned before, since it is NP-hard to optimize linear functions over _F_ , we will replace conv( _F_ ) with its 1st-level RLT relaxation, _F_<sup>�</sup> . In particular, _F_<sup>�</sup> will be defined as: 



This construction yields a polyhedral relaxation for conv( _G_ ), 



It can be shown that this relaxation is tighter than the relaxation _R_ LEF. 

**Proposition 5** _R_ QP _⊆RLEF._ 

The containment in Proposition 5 is often strict as our computations and the example in Appendix A.12 demonstrate. In mixed-integer nonlinear programming (MINLP) literature, another form of McCormick relaxation is used to solve (FP), see [64] for example. This relaxation writes _zi_ = _a_<sup>_bi_</sup> _i_<sup>0</sup> 0<sup>+</sup> +<sup>_b_</sup> _ai_<sup>⊺⊺</sup> _i_<sup>_xx_as</sup><sup>_zi_</sup> � _ai_ 0+ _a_<sup>⊺</sup> _i_<sup>_x_</sup> � = _bi_ 0+ _b_<sup>⊺</sup> _i_<sup>_x_</sup> and relaxes the left hand side using McCormick inequalities. Since McCormick inequalities require bounds, we minimize/maximize _a_<sup>_bi_</sup> _i_<sup>0</sup> 0<sup>+</sup> +<sup>_b_</sup> _ai_<sup>⊺⊺</sup> _i_<sup>_xx_(resp.</sup><sup>_ai_0 +</sup><sup>_a_</sup> _i_<sup>⊺</sup><sup>_x_)over</sup> _Cx ≤ d_<sup>¯</sup> to derive bounds for _zi_ (resp. _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x_).WeshowthattheMcCormick</sup> inequalities, so derived, are also implied by _R_ QP. 

**Proposition 6** _Assume zi_ = _abii_ 00++ _ba_<sup>⊺</sup> _<u>i</u>_<sup><u>⊺</u></sup> _i_<sup>_xx_(</sup><sup>_resp.di_=</sup><sup>_ai_0 +</sup><sup>_a_</sup> _i_<sup>⊺</sup><sup>_x_)</sup><sup>_isboundedbetween_</sup> _zi_<sup>_Landz_</sup> _i_<sup>_U_(</sup><sup>_resp.d_</sup> _i_<sup>_L>_0</sup><sup>_anddU_</sup> _i_<sup>)</sup><sup>_forallxthatsatisfy_</sup> _Cx ≤ d_<sup>¯</sup> _. Then, R_ QP _implies the inequalities obtained by relaxing the left-hand-side of zidi_ = _bi_ 0 + _b_<sup>⊺</sup> _i_<sup>_xusing_</sup> _McCormick inequalities._ 

The relaxation described in Proposition 6 can be tightened when the bounds on _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x_areimpliedbyboundson</sup><sup>_x_[77].Theideaistodisaggregatetheproduct</sup> _zi_ ( _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x_)bydistributingtheproductoversummationandrelaxing</sup><sup>_zixj_using</sup> McCormick envelopes. We show in Appendix A.14 that the inequalities so obtained are also implied in _R_ QP.

<!-- page 25 -->

Convexification techniques for fractional programs 

25 

The following conic inequalities were proposed in [68] to tighten _R_ LEF: 



Inequality (21b) is commonly used in MINLP literature as _ρ_<sup>_i_</sup> _≥ ai_ 0+1 _a_<sup><u>⊺</u></sup> _i_<sup>_x_,exploit-</sup> ing that the defining function of _ρ_<sup>_i_</sup> is convex. It is also used to derive nonlinear underestimators for _xi ×_ <u>1</u> _ai_ 0+ _a_<sup><u>⊺</u></sup> _i_<sup>_x_by viewing it as a product of two convex functions</sup> [55, 64, 76]. A conic relaxation for the feasible region of (18) that utilizes (21) is then given as follows: 



In [57], formulations based on _R_ CEF are found to be the best performing formulations. Here, we show that (21) arises naturally from standard relaxations used in quadratic programming literature. In particular, it is standard to relax _x_ 1 _x_<sup>⊺�</sup> _⪰_ 0 into _x X ⪰_ 0. Following Theorem 2, we homogenize this ma�1�� �1 _x_ ⊺� trix inequality as follows: 



and augment _R_ QP with this inequality. We show this relaxation implies (21). First, we rewrite (22) in an equivalent form: 



**Proposition 7** _Adding_ (23) _to R_ QP _is equivalent to adding_ (22) _to R_ QP _._ 

Since the matrix in (23) is positive-semidefinite, the determinants of its 2 _×_ 2 principal minors are non-negative. Therefore, Proposition 7 shows that, adding (23) or, equivalently, (22) to _R_ QP implies the inequalities in (21). In particular, (21a) (resp. (21b)) follows by selecting rows and columns indexed 1 and _j_ +2 (resp. 1 and 2). Moreover, (23) implies the following conic inequalities: 



using other 2 _×_ 2 principal minors of the associated matrix. Clearly, (24a) is redundant since 0 _≤ yj_<sup>_i≤ρi_.However,(24b)tightensthelinearrelaxation</sup><sup>_R_</sup> QP above.

<!-- page 26 -->

Taotao He et al. 

26 

## 6.2 Computational comparison on binary fractional programming 

In this subsection, we present numerical experiments on synthetically generated instances of binary fractional programming (BFP). First, we present our formulation 1Term-Conic for BFP. Recall that (18) reformulates (FP). Here, we use a relaxation of _R_ QP along with the conic constraint (21b) to relax the feasible region of (18) and obtain a mixed-integer conic formulation for BFP, referred to as 1Term-Conic: 



Constraints (25a) - (25e) are derived by specializing _R_ QP to unconstrained BFP. Namely, for unconstrained BFP, _R_ QP is equivalent to constructing the McCormick envelopes of _xjxk_ for _j, k ∈_ [ _n_ ] before homogenizing these inequalities using _ρ_<sup>_i_</sup> . This was referred to as the (1-Term) relaxation in Section 3. Although (19) is redundant in this formulation, we include these constraints because we will relax (25a) and (25c) partially to allow the formulation to scale to larger problem sizes. The last constraint (25f) is the conic constraint (21b). We remark that the formulation 1Term-Conic is related to the formulation CH proposed in [25] for assortment planning in the context of quick-commerce. There are two types of constraints in formulation CH of [25], with one being the constraint (21b) and another that relaxes certain telescoping sums. 

We will compare our formulation 1Term-Conic with two formulations, LEF and CEF, studied in [57]. The formulation LEF and CEF are built on the relaxation _R_ LEF and _R_ CEF, respectively. More specifically, the formulation LEF (resp. CEF) maximize the objective function of 1Term-Conic over _R_ LEF (resp. _R_ CEF) and the binary constraint _x ∈{_ 0 _,_ 1 _}_<sup>_n_</sup> . 

In our first experiment, we compare the three formulations, LEF, CEF and 1Term-Conic, in terms of their continuous relaxations on instances of unconstrained BFP, generated using the procedure described in [57]. Specifically, for each ( _n, m_ ) _∈ {_ (30 _,_ 3) _,_ (50 _,_ 5) _,_ (70 _,_ 7) _}_ , we randomly generated 30 instances of unconstrained BFP as follows. The coefficient _aij_ is sampled from a _U_ [0 _,_ 20] distribution expect for _ai_ 0 which is sampled from _U_ [1 _,_ 20], the coefficient _bij_ is sampled from _U_ [ _−_ 20 _,_ 0], and the coefficient _ci_ = 0 for all _i ∈_ [ _n_ ]. We solve the continuous relaxation of each of the three formulations for each instance, and then compute the closed LEF gap as

<!-- page 27 -->

Convexification techniques for fractional programs 

27 

where _v_ ˆ is the objective value of the best integer solution obtained from LEF after 600 seconds of computation, and _v_ model is the optimal value of the continuous relaxation of the formulation model. Table 1 shows the continuous relaxation of 1Term-Conic closes up to 60% of the relaxation gap while that of CEF closes up to 30%. 

|(_n m_)|model|c|losed LE|F gap (%|)|
|---|---|---|---|---|---|
|_,_||avg.|min.|max.|std.|
|303|1Term-Conic|64.2|44.7|100|14.7|
|(_,_)|CEF|33.1|19.7|60.1|8.9|
||1Term-Conic|41.8|33.5|50.7|4.2|
|(50_,_5)|CEF|20.3|15.6|26.9|2.9|
||1Term-Conic|33.5|26.4|40.7|3.6|
|(70_,_7)|CEF|15.4|11.5|18.7|1.8|



Table 1: Comparison of continuous relaxations of LEF, CEF and 1Term-Conic 

Our second numerical experiment compares the three formulations by solving assortment optimization problems to global optimality. For 1Term-Conic, we do not introduce _Wjk_<sup>_i_variables.Instead,webeginwith1Term-ConicwithoutCon-</sup> straints (25a) and (25c). Then, for the root relaxation solution, we use the active bound from Constraints (25a) to replace _Wjk_<sup>_i_in(25c)andintroducetheresult-</sup> ing constraint. The formulation so obtained will be referred to as 1Term-ConicR. All three formulations are solved using Gurobi with a time limit of 1 hour. The problems are generated using the procedure described in [57]. Specifically, for ( _n, m_ ) _∈{_ (50 _,_ 5) _,_ (100 _,_ 10) _,_ (200 _,_ 20) _,_ (400 _,_ 40) _,_ (800 _,_ 80) _}_ , we randomly generate 10 instances as follows: _aij ∼ U_ [0 _,_ 1] and _bij_ = _aijri_ with _ri ∼ U_ [1 _,_ 3] for all _i ∈_ [ _m_ ] and _j ∈_ [ _n_ ], _ai_ 0 = 0 _._ 1 _n_ and _bi_ 0 = 0 for all _i ∈_ [ _m_ ], _cj_ = 0 for all _j ∈_ [ _n_ ], and _X_ = � _x ∈{_ 0 _,_ 1 _}_<sup>_n_���</sup> _i∈_ [ _n_ ]<sup>_xi≤κ_</sup> � with _κ_ = 20% _· n_ . Table 2 shows that 1TermConic-R outperforms the other formulations. More specifically, for most problems, 1Term-Conic-R a few branch-and-bound nodes to discover the optimal solution while LEF and CEF require larger branch-and-bound trees. In particular, LEF is unable to solve problems with ( _n, m_ ) _∈{_ (200 _,_ 20) _,_ (400 _,_ 40) _,_ (800 _,_ 80) _}_ and even a few problems of smaller size. The formulation CEF performs significantly better than LEF, but cannot solve instances with ( _n, m_ ) _∈{_ (400 _,_ 40) _,_ (800 _,_ 80) _}_ . For smaller problems, the time taken by LEF and CEF is often an order of magnitude or more higher than that by 1Term-Conic-R. 

6.3 Univariate fractional terms in chemical process design 

Consider 



where _a ∈_ R<sup>_m_</sup> , _b ∈_ R, _c ∈_ R<sup>_m_</sup> , _r ∈_ R<sup>_m_</sup> , and _x_<sup>_L_</sup> , _x_<sup>_U_</sup> , _yi_<sup>_L_and</sup><sup>_y_</sup> _i_<sup>_U_areconstants.The</sup> motivation for this problem comes from chemical process design. In particular, to

<!-- page 28 -->

|28|||||||Taotao|He et al.|
|---|---|---|---|---|---|---|---|---|
|(_n, m_)|formulation|avg.|time (s<br>min.|econds)<br>max.|std.|nodes|solved|rgap|
||1Term-Conic-R|0.10|0.07|0.15|0.03|1|10|0.0%|
|(50_,_5)|LEF|0.56|0.30|1.58|0.40|2173.4|10|0.0%|
||CEF|0.80|0.20|2.33|0.60|1|10|0.0%|
||1Term-Conic-R|2.4|0.4|14.0|4.2|2|10|0.0%|
|(100_,_10)|LEF|1125.2|26.5|3600|1432.6|5189583|8|1.5%|
||CEF|9.6|2.0|17.0|4.4|14.6|10|0.0%|
||1Term-Conic-R|5.8|2.9|13.0|3.1|5.4|10|0.0%|
|(200_,_20)|LEF|3600|3600|3600|0|1749502|0|4.0%|
||CEF|50.0|26.1|137.4|36.1|263.4|10|0%|
||1Term-Conic-R|65.2|38.3|118.0|23.1|1|10|0.0%|
|(400_,_40)|LEF|3600|3600|3600|0|969919|0|5.7%|
||CEF|3600|3600|3600|0|3|0|_†_|
||1Term-Conic-R|626.4|433.9|805.3|115.9|1|10|0.0%|
|(800_,_80)|LEF|3600|3600|3600|0|325.1|0|5.9%|
||CEF|3600|3600|3600|0|1|0|_†_|



Table 2: Comparison of LEF, CEF and 1Term-Conic-R on instances of assortment planning. Here, ( _n, m_ ) specify problem dimensions. Each row consists of data accumulated over 10 instances. The “nodes” column reports the number of branch & bound nodes required to solve the problem, “solved” is the number of instances solved to optimality, and “rgap” is the average of relative gaps, _z_<sup>_z_</sup> LEF<sup>best</sup><sup>_−_</sup> _−_<sup>_z_</sup> _z_<sup>o</sup> opt<sup><u>pt</u>,remain-</sup> ing at the end of the solution process. The “ _†_ ” symbol denotes that Gurobi was unable to fully process the root node of the branch-and-bound tree within the time limit of 1 hour. 

perform distillation, a column requires vapor flow, and generating this vapor flow requires energy. As such, research has focused on identifying the configuration for a given separation task with the minimum vapor flow. Under standard technical assumptions, the minimum vapor flow can be computed using Underwood’s method, see [40] for details. Similarly, [41] shows that the liquid phase mole fraction in the condenser/reboiler that is in equilibrium with the vapor can be modeled using a univeriate fraction such as _zi_ in (PD). 

A typical approach to relax the feasible region of (PD) is to reformulate _zi_ = _x−yiri_<sup>as</sup><sup>_zi_(</sup><sup>_x −ri_) =</sup><sup>_yi_,andthenrelaxtheproductusingMcCormickinequalities.</sup> To derive a lower (resp. an upper ) bound on _zi_ , we minimize (resp. maximize) _x−yiri_<sup>over</sup><sup>_x∈_[</sup><sup>_xL, xU_]and</sup><sup>_yi∈_[</sup><sup>_y_</sup> _i_<sup>_L, y_</sup> _i_<sup>_U_].WerefertothisrelaxationasUni-MC.</sup> Instead, we relax (PD) using the techniques developed in Section 5.1. Let 



We derive the convex hull of _G_ using Proposition 4, and relax _zi_ = _yiνi_ using McCormick inequalities. Then, we obtain the following relaxation, referred to as Uni-MH,

<!-- page 29 -->

Convexification techniques for fractional programs 

29 

We numerically test our relaxation Uni-MH on synthetically generated problem instances. For each _m ∈{_ 5 _,_ 9 _,_ 13 _}_ , we fix _x_<sup>_L_</sup> = 0, _x_<sup>_U_</sup> = 1, _yi_<sup>_L_=1and</sup><sup>_y_</sup> _i_<sup>_U_</sup> = 2, and randomly generate 100 instances of (PD) as follows: _ci ∼ U_ [ _−_ 1 _,_ 1], _ri ∼ U_ [ _−_ 1 _, −_ 0 _._ 1] for _i ∈_ [<sup>_<u>m</u>_</sup> 2<sup><u>+1</u></sup> ] and _ri ∼ U_ [1 _._ 1 _,_ 2] otherwise, and ( _a, b_ ) is the gradient of � _i∈_ [ _m_ ]<sup>_ci_</sup> _x−yiri_<sup>atapointuniformlysampledfrom[0</sup><sup>_,_1]</sup><sup>_×_[1</sup><sup>_,_2]</sup><sup>_m_.WesolveUni-MC</sup> and Uni-MH for each instance, and then compute the remaining gap as 



where _v_ SCIP is the optimal objective value of (PD) returned by SCIP [10], and _v_ Uni-MH (resp. _v_ Uni-MC) is the optimal objective value of Uni-MH (resp. Uni-MC). In Figure 2, we show the empirical distribution function of the relative remaining gap for the 100 instances. Observe that for 50% of the instances, the relative remaining gap is below 5%, and for 80% of the instances, the relative remaining gap is below 25%. 



<!-- Start of picture text -->
1<br>0 . 8<br>0 . 6<br>m  = 5<br>m  = 9<br>m  = 13<br>0 . 4<br>0 0 . 2 0 . 4 0 . 6 0 . 8 1<br>Relative remaining gap<br>ofFractioninstances<br><!-- End of picture text -->

Fig. 2: Cumulative distribution plot of the relative remaining gap for instances of (PD). 

## **7 Conclusions** 

In this paper, we show that the study of fractional programming problems can leverage results in polynomial optimization literature. This result hinges upon a projective transformation that involves homogenization and renormalization of the convex hull of polynomial functions. We exemplify the usage of this result by connecting with existing studies on a number of convexification techniques. Numerical results indicate that the reformulations and relaxations developed in this paper outperform existing literature in solving assortment optimization problems and close significant gap on a set appearing in chemical process design literature. 

It is necessary to investigate the practical applications of our convexification techniques. This includes using our formulations on non-synthetic instances, such as assortment planning and distillation configuration design, and incorporating recent developments towards making copositive and semidefinite programming based relaxations tractable from a computational standpoint. It is also interesting to

<!-- page 30 -->

Taotao He et al. 

30 

study whether the projective transformation, introduced in Theorem 1, can be applied in designing approximation algorithms for fractional programming problems. 

## **A Missing Proofs and Discussions** 

## A.1 Proof of Theorem 2 

Let CG denote the right hand side set of (8). Since 0 cl conv( _F_ ) represents the recession cone of cl conv( _F_ ), by Theorem 9.6 in [65], it follows that CG is closed. By using Theorem 1 and lifts of _F_ and _G_ defined as in (9), we obtain that conv( _G_ ) _⊆_ CG. Therefore, it follows that cl conv( _G_ ) _⊆_ CG. Now, we show the reverse inclusion. Let _g ∈_ CG. First, assume _ρ >_ 0. Let _f_ =<sup>_<u>g</u>_</sup> _ρ_<sup>andconsiderasequence(</sup><sup>_fk_)</sup><sup>_k⊆_conv(</sup><sup>_F_)suchthat</sup><sup>_fk→f_.Since</sup><sup>_α_⊺</sup><sup>_g_=1,itfollows</sup> that _α_<sup>⊺</sup> _f_ = _ρ_<sup><u>1</u></sup><sup>_>_0.Then,thereexistsa</sup><sup>_K_suchthatforall</sup><sup>_k≥K_,</sup><sup>_α_⊺</sup><sup>_fk>_</sup> 21 _ρ_<sup>.Welimitthe</sup> sequence to ( _f_<sup>_k_</sup> ) _k≥K_ . Observe that 



where the convergence holds since _∥f_<sup>_k_</sup> _− f ∥→_ 0, _α_<sup>⊺</sup> _f_<sup>_k_</sup> _>_ 21 _ρ_<sup>,and</sup><sup>_α_⊺</sup><sup>_f_=</sup> _ρ_ <u>1</u><sup>_>_0.Thus,</sup> _g_<sup>_k_</sup> := _αf_<sup>⊺</sup><sup>_k_</sup> _f_<sup>_k_convergesto</sup><sup>_g_:=</sup> _αf_<sup><u>⊺</u></sup> _f_<sup>.Moreover,</sup><sup>_gk∈_conv(</sup><sup>_G_),implyingthat</sup><sup>_g∈_cl conv(</sup><sup>_G_).</sup> To see that _g_<sup>_k_</sup> _∈_ conv( _G_ ), we invoke Theorem 1 and lifts defined as in (9) as follows. As _f_<sup>_k_</sup> _∈_ conv( _F_ ), its lift � _α_<sup>⊺</sup> _f_<sup>_k_</sup> _, f_<sup>_k_</sup><sup><u>�</u></sup> belongs to conv( _S_ ), where _S_ is defined as in (9). It follows from Theorem 1 that � _α_<sup>⊺</sup> <u>1</u> _f_<sup>_k,_</sup> _αf_<sup>⊺</sup><sup>_k_</sup> _f_<sup>_k_</sup> � _∈_ conv� _Φ_ ( _S_ )�, and we have _g_<sup>_k_</sup> = _αf_<sup>⊺</sup><sup>_k_</sup> _f_<sup>_k∈_conv(</sup><sup>_G_)by</sup> projecting out the first coordinate. To complete the proof, we treat the case where _ρ_ = 0. In this case, _g_ belongs to the recession cone of cl conv( _F_ ) and _α_<sup>⊺</sup> _g_ = 1. Since _F̸_ = _∅_ , we may choose _f ∈_ ri�conv( _F_ )�. Consequently, _f_ + _βg ∈_ conv( _F_ ) for all _β >_ 0 (see Corollary 8.3.1 in [65]). As above,<sup><u>(</u></sup> _α_<sup>_<u>f</u>_</sup><sup><u>⊺+</u></sup> _f_<sup>_<u>βg</u>_</sup> + _β_<sup><u>)</u></sup><sup>_∈_conv(</sup><sup>_G_),wherewehaveusedthat</sup><sup>_α_⊺</sup><sup>_g_= 1.Taking</sup><sup>_β→∞_,wehave</sup> that _g ∈_ cl conv( _G_ ). _⊓⊔_ 

## A.2 Proof of Corollary 1 

Let _I_ = _{i, j}_ where _i, j ∈_ [ _n_ ] with _i̸_ = _j_ . Due to (13), it suffices to describe QP _G_ ( _I_ ). For _k ∈ V \ {i, j}_ , let _Ck_ denote the triangle subgraph of _G_ ( _I_ ) whose vertex set is _V_ and edge set is �( _i, j_ ) _,_ ( _j, k_ ) _,_ ( _i, k_ )�, and define _FCk_ = �( _xi, xj , xk, zij , zjk, zik_ ) _∈{_ 0 _,_ 1 _}_<sup>6��</sup> _zij_ = _xixj , zjk_ = _xj xk, zik_ = _xixk_ �. Then, it follows that QP _G_ ( _I_ ) is the convex hull of �( _x, z_ ) �� ( _xi, xj , xk, zij , zjk, zik_ ) _∈FCk ∀k ∈ V \{i, j}_ �. It follows from [62] that conv( _FCk_ ) can be described using McCormick and triangle inequalities. Moreover, for each _k̸_ = _i, j_ , the projection of _FCk_ onto the space of ( _xi, xj , zij_ ) variables is _{_ ( _xi, xj , xixj_ ) _| xi ∈{_ 0 _,_ 1 _}, xj ∈{_ 0 _,_ 1 _}}_ , a set of affinely independent points. Thus, the proof is complete by invoking Lemma 2 to obtain QP _G_ ( _I_ ) as the intersection of conv( _FCk_ ). _⊓⊔_ 

## A.3 Proof of Proposition 1 

Let _I ⊆ V_ with _|I|_ = _k_ . Due to (13), it suffices to show that RLT _k_ yields a description of QP _G_ ( _I_ ). Consider a set defined by all multilinear monomials in variable ( _xi_ ) _i∈I_ , that is, _M_ 0 = �( _x, z_<sup>0</sup> ) �� _x ∈{_ 0 _,_ 1 _}n, ze_ 0<sup>=�</sup> _t∈e_<sup>_xt∀e⊆I_s.t.</sup><sup>_|e|≥_2</sup> �. For each _j ∈/ I_ , consider a set defined by all multilinear monomials in variable ( _xi_ ) _i∈I∪{j}_ ,

<!-- page 31 -->

Convexification techniques for fractional programs 

31 

Let _M_ := �( _x, z_<sup>0</sup> _,_ ( _z_<sup>_j_</sup> ) _j /∈I_ ) �� ( _x, z_ 0 _, zj_ ) _∈Mj ∀j ∈/ I_ �. Clearly, the convex hull of _M_ is an extended formulation of QP _G_ ( _I_ ). The proof is complete if we argue that RLT _k_ describes the convex hull of _M_ . It follows readily from Lemma 1 that RLT _k_ describes the convex hull of _Mj_ for every _j ∈/ I_ . Now, observe that for each _j ∈/ I_ , proj( _x,z_ 0)( _Mj_ ) = _M_ 0, and _M_ 0 is a set of affinely independent points. Thus, we can invoke the Lemma 2 to obtain conv( _M_ ) = �( _x, z_<sup>0</sup> _,_ ( _z_<sup>_j_</sup> ) _j /∈I_ ) �� ( _x, z_ 0 _, zj_ ) _∈_ conv( _Mj_ ) _∀j ∈/ I_ �. _⊓⊔_ 

## A.4 Proof of Proposition 2 

Let _fG_ ( _x_ ) = (1 _, x, z_ ), where _zij_ = _xixj_ for ( _i, j_ ) _∈ E_ , and consider _FG_ = _{fG_ ( _x_ ) _| x ∈_ [0 _,_ 1]<sup>_V_</sup> _}_ . Then, conv( _FG_ ) = conv� _fG_ ( _x_ ) �� _x ∈{_ 0 _,_ 1 _}V_ � = �(1 _, x, z_ ) �� ( _x, z_ ) _∈_ QP _G_ �, where the first equality follows from Theorem 1 in [20] and the second equality is by the definition of QP _G_ . Moreover, by (15) and boundedness of _GG_ , Theorem 2 yields the expression of conv( _GG_ ) and QP _G_ . _⊓⊔_ 

## A.5 Proof of Corollary 2 

If _G_ is series-parallel graph, by Theorem 10 of [62], the _ρ_ BQP _G_ is described using the oddcycle inequalities, and thus, by Proposition 2, the convex hull of _GG_ is given by the odd-cycle relaxation. Moreover, by [5], the separation problem of BQP _G_ is polynomial time solvable and, thus, by Remark 1, so is the separation problem of the odd cycle relaxation. Therefore, due to the polynomial equivalence between separation and optimization [42], minimizing a linear function over the odd-cycle relaxation is polynomial-time solvable. Hence, (14) is polynomialtime solvable. _⊓⊔_ 

## A.6 Proof of Proposition 3 

**Lemma 4 (Lemma 5.1 in [4])** _Consider a subset S of_ R<sup>_n_</sup> _, and a hyperplane H_ := _{x | ℓ_ ( _x_ ) = _β} so that ℓ_ ( _x_ ) _≤ β is a valid linear inequality of S. Then,_ conv( _S ∩ H_ ) = conv( _S_ ) _∩ H._ 

If _L_ = R<sup>_n_</sup> , that is _C_ = 0 and _d_ = 0, the result follows from Theorem 2 by letting _f_ ( _x_ ) = (1 _, x, xx_<sup>⊺</sup> ) and _α_ = (1 _, a, A_ ). Now, assume that _L_ is not R<sup>_n_</sup> . By Theorem 2, to obtain the convex hull of _G_ , it suffices to derive the convex hull of _F_<sup>_′_</sup> , where _F_<sup>_′_</sup> := _{_ ( _x, X_ ) _| x ∈X ∩L, X_ = _xx_<sup>⊺</sup> _}_ . We argue that _F_<sup>_′_</sup> can be obtained as the intersection of _F_ and a supporting hyperplane. Let _c_<sup>_i_</sup> be the _i_<sup>th</sup> row of _C_ , and _di_ be the _i_<sup>th</sup> entry of _d_ . Then, _x_ satisfies _c_<sup>_i_</sup> _x_ = _di_ for _i ∈_ [ _m_ ] if and only if Tr( _Cxx_<sup>⊺</sup> _C_<sup>⊺</sup> _− Cxd_<sup>⊺</sup> _− dx_<sup>⊺</sup> _C_<sup>⊺</sup> + _dd_<sup>⊺</sup> ) =<sup>�</sup> _i∈_ [ _m_ ]<sup>(</sup><sup>_cix −di_)2=0.Thus,</sup><sup>_F′_=</sup> �( _x, X_ ) _∈ F_ �� Tr( _CXC_ ⊺ _− Cxd_ ⊺ _− dx_ ⊺ _C_ ⊺ + _dd_ ⊺) = 0�. Since Tr( _CXC_<sup>⊺</sup> _− Cxd_<sup>⊺</sup> _− dx_<sup>⊺</sup> _C_<sup>⊺</sup> + _dd_<sup>⊺</sup> ) _≥_ 0 is a valid linear inequality for _F_ , it follows from Lemma 4 that 



This, together with Theorem 2, gives the description of conv( _G_ ). 



## A.7 Proof of Corollary 4 

Lift _S_ to _{_ ( _t, x_ ) _| t_ = _b_ 0 _ρ_ + _b_<sup>⊺</sup> _y_ + _⟨B, Y ⟩, xi_ = _a_ 1 _Yi_ 1 + _a_ 2 _Yi_ 2 + _yi i_ = 1 _,_ 2 _,_ ( _ρ, y, Y_ ) _∈G}_ , where 



Since _S_ is obtained as a linear transformation of _G_ , it suffices to convexify _G_ . Let _F_ = �( _x, X_ ) �� _Cx ≤ d, X_ = _xx_<sup>⊺�</sup> . By Theorem 2 in [19], we obtain conv( _F_ ) = �( _x, X_ ) �� _Z_ (1 _, x, X_ ) _⪰_ 0 _, CXC_<sup>⊺</sup> _− Cxd_<sup>⊺</sup> _− dx_<sup>⊺</sup> _C_<sup>⊺</sup> + _dd_<sup>⊺</sup> _≥_ 0�. Thus, using Proposition 3, we obtain a convex hull description of _G_ . _⊓⊔_

<!-- page 32 -->

Taotao He et al. 

32 

## A.8 Proof of Lemma 3 

Let _P_<sup>_n_+1</sup> be the vector space of univariate polynomials with degree at most _n_ + 1. The set of monomials _{x_<sup>0</sup> _, x_<sup>1</sup> _, . . . x_<sup>_n_+1</sup> _}_ is a basis of _P_<sup>_n_+1</sup> . Now, we show that _{f_ 0( _·_ ) _, f_ 1( _·_ ) _, . . . , fn_ +1( _·_ ) _}_ is also a basis of _P_<sup>_n_+1</sup> , and _T_ is an invertible map between two bases. For each _i ∈{_ 0 _} ∪_ [ _n_ + 1], the linear combination of _f_ 0( _·_ ) _, . . . , fn_ +1( _·_ ) with weights _βi_ 0 _, . . . , βi_ ( _n_ +1) interpolates the monomial _x_<sup>_i_</sup> over the given set of reals _{r_ 0 _, . . . , rn_ +1 _}_ , that is, _x_<sup>_i_</sup> = _βi_ 0 _f_ 0( _x_ ) + _· · ·_ + _βi_ ( _n_ +1) _fn_ +1( _x_ ) for _x ∈{r_ 0 _, . . . , rn_ +1 _}_ . This can be easily verified because _fi_ ( _x_ ) is 0 when _x_ = _rj_ for _j̸_ = _i_ . Since _r_ 0 _, . . . , rn_ +1 are _n_ + 2 distinct reals, the interpolating function is unique. In other words, ( _x_<sup>0</sup> _, x, . . . , x_<sup>_n_+1</sup> ) = _T_ ( _f_ 0( _x_ ) _, . . . , fn_ +1( _x_ )) for all _x_ . Thus, by a counting argument, we conclude that _{fi_ ( _·_ ) _}_<sup>_n_</sup> _i_ =0<sup>+1isalsoabasisand</sup><sup>_T_isinvertible.Inparticular,</sup><sup>_Mn_+1=</sup><sup>_TF_and</sup> _F_ = _T_<sup>_−_1</sup> _Mn_ +1, completing the proof. _⊓⊔_ 

## A.9 Proof of Proposition 4 

First, we obtain the convex hull characterization of _G_ . Observe that 

conv( _G_ ) = � _ν_ �� _ν ∈ ρ_ conv( _F_ ) _, ν_ 0 = 1 _, ρ ≥_ 0� = � _ν_ �� _ν ∈ ρ_ conv( _T −_ 1 _Mn_ +1) _, ν_ 0 = 1 _, ρ ≥_ 0� = � _ν_ �� _Tν ∈ ρ_ conv( _Mn_ +1) _, ν_ 0 = 1 _, ρ ≥_ 0� = � _ν_ �� _Tν ∈_ cone( _Mn_ +1) _, ν_ 0 = 1� _._ 

where the first equality follows from Theorem 2, the second equality holds due to _F_ = _T_<sup>_−_1</sup> _Mn_ +1 in Lemma 3, the third equality holds since convexification commutes with linear transformation, and the last equality holds by the definition of cone( _Mn_ +1). 

Next, we derive the convex hull of _Mn_ +1 in terms of conv( _G_ ). By partial fraction decomposition, there exists real numbers _α_ 1 _, . . . , αn_ such that 



This implies that 1 =<sup>�</sup> _i∈_ [ _n_ ]<sup>_αifi_(</sup><sup>_x_).AsdefinedinthestatementofLemma3andshownin</sup> its proof, ( _β_ 0 _i_ )<sup>_n_</sup> _i_ =0<sup>+1istheuniqueweightvectorsuchthat1=�</sup> _i_<sup>_n_</sup> =0<sup>+1</sup><sup>_β_0</sup><sup>_ifi_(</sup><sup>_x_).Thus,</sup><sup>_αi_=</sup><sup>_β_0</sup><sup>_i_</sup> for _i ∈_ [ _n_ ] and _β_ 00 = _β_ 0( _n_ +1) = 0. We will use Theorem 1 to obtain the convex hull of _F_ . To do so, we derive the convex hull of _Φ_ ( _F_ ) (see (5)), which is as follows 



where the first equality holds by the definition of _Φ_ , the second equality follows from the partial fraction decomposition, and the last equality follows because convexification commutes with linear transformation. Using Theorem 1, we obtain 



where the first equality holds from Theorem 1, and the second equality follows from the convex hull description of _Φ_ ( _F_ ). Let _β_ 0 be the 0<sup>th</sup> row of _T_ , that is _β_ 0 := ( _β_ 00 _, . . . , . . . , β_ 0( _n_ +1)). Now, 



where the first equality follows from Lemma 3, the third equality is obtained by using the fact that _β_ 0 _i_ = _αi_ for _i ∈_ [ _n_ ] and _β_ 00 = _β_ 0( _n_ +1) = 0. _⊓⊔_

<!-- page 33 -->

Convexification techniques for fractional programs 

33 

## A.10 Proof of Theorem 3 

We will show that conv( _G_<sup>_n_</sup> ) = _R_<sup>_n_</sup> . This implies that 

proj( _ρ,y_ )( _R_<sup>_n_</sup> ) = proj( _ρ,y_ )�conv( _G_<sup>_n_</sup> )� = conv�proj( _ρ,y_ )( _G_<sup>_n_</sup> )� = conv( _G_ ) _,_ where the second equality holds since convexification commutes with projection, and the last equality holds since proj( _ρ,y_ )( _G_<sup>_n_</sup> ) = _G_ . For each _i ∈_ [ _m_ ], we obtain that proj _u_ ( _Gi_<sup>_n_) =</sup><sup>_U_.Since</sup> _U_ is a set of affinely independent points, it follows from Lemma 2 that the convex hull of _G_<sup>_n_</sup> is �( _ρ, y, u_ ) �� ( _ρi, yi, u_ ) _∈_ conv( _Gin_<sup>)</sup><sup>_∀i∈_[</sup><sup>_m_]</sup> �. The proof is complete if we show that the convex hull of _Gi_<sup>_n_is</sup><sup>_Rn_</sup> _i_<sup>.WeprovethisbyinvokingTheorem2.Let</sup><sup>_fi_(</sup><sup>_x_)=(1</sup><sup>_, x, vi_),where</sup> _vS_<sup>_i_=�</sup> _j∈S_<sup>_xj_(</sup><sup>_ai_0+</sup><sup>_a_</sup> _i_<sup>⊺</sup><sup>_x_)fornonempty</sup><sup>_S⊆_[</sup><sup>_n_],andlet</sup><sup>_Fi_=</sup> � _f_<sup>_i_</sup> ( _x_ ) _| x ∈{_ 0 _,_ 1 _}_<sup>_n_�</sup> . By Theorem 3 in [70], the _n_<sup>th</sup> level RLT of _X_ describes the convex hull of _U_ . Thus, we obtain 



Let _αi_ = ( _ai_ 0 _, ai,_ 0). Then, _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x_=</sup><sup>_α_⊺</sup> _i_<sup>_fi_(</sup><sup>_x_).Defining</sup><sup>_yi_=</sup><sup>_ρixi_,</sup><sup>_u_=</sup><sup>_ρivi_and</sup><sup>_wi_=</sup><sup>_ρizi_,</sup> Theorem 2 shows that conv( _Gi_<sup>_n_)is</sup><sup>_Rn_</sup> _i_<sup>.</sup> _⊓⊔_ 

## A.11 Proof of Proposition 5 

Since every point in _R_ QP satisfies (18c) and (18d), it suffices to show that the McCormick constraints used to relax (18b) are implied in _R_ QP. Towards this end, we will show a more general result. Assume _α_<sup>⊺</sup> _x ≤ α_ ¯ and _β_<sup>⊺</sup> _x ≤ β_<sup>¯</sup> are implied by _Cx ≤ d_<sup>¯</sup> . We show that _R_ QP implies the inequality _β_<sup>⊺</sup> _W_<sup>_i_</sup> _α − αβ_ ¯<sup>⊺</sup> _y_<sup>_i_</sup> _− β_<sup>¯</sup> ( _y_<sup>_i_</sup> )<sup>⊺</sup> _α_ + _ρ_<sup>_i_</sup> _α_ ¯ _β_<sup>¯</sup> _≥_ 0, which is obtained by linearizing � _α_<sup>⊺</sup> _x − α_ ¯�� _β_<sup>⊺</sup> _x − β_<sup>¯</sup> � _≥_ 0 and then homogenizing the resulting inequality using _ρ_<sup>_i_</sup> . Since the two inequalities in the <u>product</u> are implied by the linear inequalities, there exists an _ω ≥_ 0 and a _ν ≥_ 0 such that _C_<sup>~~⊺~~</sup> _ω_ = _α_ , _d_<sup>¯⊺</sup> _ω ≤ α_ ¯, _ν_<sup>⊺</sup> _C_ = _β_<sup>⊺</sup> , and _ν_<sup>⊺</sup> _d_<sup>¯</sup> _≤ β_<sup>¯</sup> . Therefore, it follows that every point in _R_ QP satisfies: 



where the first implication is because � _ν_<sup>⊺</sup> _d_<sup>¯</sup> _−β_<sup>¯</sup> ��( _y_<sup>_i_</sup> )<sup>⊺</sup> _C_<sup>~~⊺~~</sup> _−ρ_<sup>_i_¯</sup> _d_<sup>⊺�</sup> _ω ≥_ 0, and the third implication is because � _β_<sup>⊺</sup> _y_<sup>_i_</sup> _− ρ_<sup>_i_¯</sup> _β_ �� _d_ ¯⊺ _ω − α_ ¯� _≥_ 0. Now, this shows that the homogenization of the linearization of � _xj_ ( _L_ ) _− xj_ �<sup>�</sup> _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x −_</sup> _ρ_<sup>_i_</sup> (1 _L_ ) � _≥_ 0 is implied in _R_ QP, which in turn implies that _R_ QP satisfies 



which is one of the McCormick inequalities. The first implication above is because _ρ_<sup>_i_</sup> _ai_ 0 + ( _y_<sup>_i_</sup> )<sup>⊺</sup> _ai_ = 1, and the second implication is because _xj_ = _ai_ 0 _yj_<sup>_i_+</sup><sup>_e_⊺</sup> _j_<sup>_W iai_.Theremaining</sup> McCormick inequalities follow using a similar argument with other bounds on _xj_ and _ρ_<sup>_i_</sup> . 

_⊓⊔_

<!-- page 34 -->

Taotao He et al. 

34 

## A.12 Example illustrating _R_ QP ⊊ _R_ LEF 

We give an example to illustrate that the containment may be strict. Let _m_ = 1, _n_ = 2, _a_ 0 = _a_ 1 = _a_ 2 = 1 and consider the unconstrained BFP, in which case _R_ QP = conv( _G_<sup>1</sup> ) because when _n_ = 2 the 1st-level RLT relaxation _F_<sup>�</sup> coincides with the convex hull of _F_ . We verify that _p_ = ( _ρ, y_ 1 _, y_ 2 _, x_ 1 _, x_ 2) = (<sup><u>1</u></sup> 2<sup>_,_</sup> 4<sup><u>1</u></sup><sup>_,_</sup><sup><u>1</u></sup> 4<sup>_,_</sup><sup><u>1</u></sup> 4<sup>_,_</sup> 4<sup><u>1</u>)</sup><sup>_∈R_LEF</sup><sup>_\_conv(</sup><sup>_G_1)whentaking</sup><sup>_xj_(</sup><sup>_L_)=0,</sup> _xj_ ( _U_ ) = 1, for _j_ = 1 _,_ 2 and _ρ_ ( _L_ ) = 3<sup><u>1</u>,</sup><sup>_ρ_(</sup><sup>_U_)=1.Toverifythat</sup><sup>_p̸∈_conv(</sup><sup>_G_1),observethat</sup> _x_ 1 =<sup>_x_</sup><sup><u>1</u></sup> 1+<sup><u>(1+</u></sup> _x_<sup>_x_</sup> 1+<sup><u>1+</u></sup> _x_<sup>_x_</sup> 2<sup><u>2)</u></sup> _≥_ 1+ _x_ 2 _x_ 1+1 _x_ 2<sup>=2</sup><sup>_y_1.Toseethat</sup><sup>_p∈R_LEF,itfollowseasilythat</sup><sup>_p_satisfies</sup> (18c). Moreover, 



which implies that _yj_ satisfies the McCormick inequalities in (19) which relax _yj_ = _xj ρ_ . 

## A.13 Proof of Proposition 6 

All such inequalities are obtained as linearizations of products of certain inequalities. Therefore, we will first show a more general result. Assume that the inequality _γ_ 0 _ρ_<sup>_i_</sup> <u>+</u> _γ_<sup>⊺</sup> _y_<sup>_i_</sup> _− γ_ ¯ _≤_ 0 is implied by _Cy_ ¯ _≤ ρ_<sup>_i_¯</sup> _d_ and _ai_ 0 _ρ_<sup>_i_</sup> + _a_<sup>⊺</sup> _i_<sup>_yi_=1,and</sup><sup>_β_⊺</sup><sup>_x −β_¯</sup><sup>_≤_0isimpliedby</sup> _Cx ≤ d_<sup>¯</sup> . Then, we will show that the homogenization of 



is implied by the constraints in _R_ QP. Since the two inequalities whose product is homogenized are implied by linear inequalities in _X_ , there exists an _ω ≥_ 0, _θ ∈_ R, and a _ν ≥_ 0 such that _C_<sup>~~⊺~~</sup> _ω_ + _θai_ = _γ_ , _−d_<sup>¯⊺</sup> _ω_ + _θai_ 0 = _γ_ 0, _θ ≤ γ_ ¯, _ν_<sup>⊺</sup> _C_ = _β_ , and _ν_<sup>⊺</sup> _d_<sup>¯</sup> _≤ β_<sup>¯</sup> . It follows that 0 _≥ x_<sup>⊺</sup> _C_<sup>~~⊺~~</sup> _ω − d_<sup>¯⊺</sup> _ω_ = _x_<sup>⊺</sup> ( _γ − θai_ ) + ( _γ_ 0 _− θai_ 0). Now, points in _R_ QP satisfy: 





The first inequality follows since _R_ QP satisfies _ai_ 0 _y_<sup>_i_</sup> + _a_<sup>⊺</sup> _i_<sup>_W i_=</sup><sup>_x_⊺,</sup><sup>_ai_0</sup><sup>_ρi_+</sup><sup>_a_⊺</sup> _i_<sup>_yi_=1,and</sup> (26), where _α_ = _γ − θai_ and _α_ ¯ = _θai_ 0 _− γ_ 0. The modified form of (26) holds because _x_<sup>⊺</sup> ( _γ − θai_ ) + ( _γ_ 0 _− θai_ 0) _≤_ 0 and _β_<sup>⊺</sup> _x − β_<sup>¯</sup> _≤_ 0 are a consequence of _Cx ≤ d_<sup>¯</sup> . The second implication follows since � _θ − γ_ ¯�� _x_<sup>⊺</sup> _β − β_<sup>¯</sup> � _≥_ 0. Replacing _zi_ with _bi_ 0 _ρ_<sup>_i_</sup> + _b_<sup>⊺</sup> _y_<sup>_i_</sup> and _di_ with _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x_,we</sup> reduce � _zi − zi_<sup>_L_</sup> �� _di − d_<sup>_L_</sup> _i_ � _≥_ 0 into an inequality of the form (27). Then, our earlier argument shows that its linearization, which yields one of the McCormick inequalities, is implied by the inequality corresponding to (28), after _bi_ 0 _ρ_<sup>_i_</sup> + _b_<sup>⊺</sup> _y_<sup>_i_</sup> (resp. _bi_ 0 _y_<sup>⊺</sup> + _b_<sup>⊺</sup> _W_<sup>_i_</sup> ) is replaced by _zi_ (resp. variables representing _zix_<sup>⊺</sup> ). A similar argument shows that the remaining McCormick inequalities are also implied in _R_ QP. _⊓⊔_ 

## A.14 Disaggregation of products 

**Proposition 8** _Consider the equality zi_ ( _ai_ 0 + _a_<sup>⊺</sup> _i_<sup>_x_) =</sup><sup>_bi_0 +</sup><sup>_b_⊺</sup> _i_<sup>_x,wherezirepresents_</sup> _abii_ 00++ _ba_<sup>⊺</sup> _<u>i</u>_<sup>~~⊺~~</sup> _i_<sup>_xx._</sup> _Assume hij represents zixj . Then, R_ QP _implies the following inequalities:_ 

_1. McCormick inequalities that relax hij_ = _zixj based on bounds of zi and xj obtained over Cx ≤ d_<sup>¯</sup> _._ 

_2. The equality ai_ 0 _zi_ + _a_<sup>⊺</sup> _i_<sup>_hi_=</sup><sup>_bi_0 +</sup><sup>_b_⊺</sup> _i_<sup>_x._</sup>

<!-- page 35 -->

Convexification techniques for fractional programs 

35 

_Proof_ Proof. We have that: 



The first inequality follows since (28) is implied in _R_ QP with _β_ as the _j_<sup>th</sup> standard vector, _β_<sup>¯</sup> = _xj_ ( _L_ ), _γ_ = _bi_ , _γ_ 0 = _bi_ 0, and _γ_ ¯ = _zi_<sup>_L_.Thisisbecause</sup><sup>_xj −xj_(</sup><sup>_L_)</sup><sup>_≥_0and</sup><sup>_bi_0</sup><sup>_ρi_+</sup><sup>_b_⊺</sup> _i_<sup>_yi −z_</sup> _i_<sup>_L≥_0</sup> are implied by _Cx ≤ d_<sup>¯</sup> . The implication follows since we will represent _b_<sup>⊺</sup> _i_<sup>_W i_</sup> _·j_<sup>+</sup><sup>_bi_0</sup><sup>_y_</sup> _j_<sup>_i_as</sup><sup>_hij_</sup> and _bi_ 0 _ρ_<sup>_i_</sup> + _b_<sup>⊺</sup> _i_<sup>_yi_as</sup><sup>_zi_.ThisshowsthatoneoftheMcCormickinequalitiesisimpliedin</sup><sup>_R_QP.</sup> The proof for the remaining McCormick inequalities is similar. It also follows that: 



where the first equality is by the definitions of _zi_ and _hi_ given above and the second equality is because _W_<sup>_i_</sup> _ai_ + _ai_ 0 _y_<sup>_i_</sup> = _x_ and _ai_ 0 _ρ_<sup>_i_</sup> + ( _y_<sup>_i_</sup> )<sup>⊺</sup> _ai_ = 1. _⊓⊔_ 

## A.15 Proof of Proposition 7 

Clearly, (23) implies (22) since the matrix in the latter constraint is a principal submatrix of the matrix in (23). The following shows the reverse implication: 



The last implication follows because _ai_ 0 _ρ_<sup>_i_</sup> + _a_<sup>⊺</sup> _i_<sup>_yi_= 1and</sup><sup>_ai_0(</sup><sup>_yi_)⊺+</sup><sup>_a_⊺</sup> _i_<sup>_W i_=</sup><sup>_x_⊺.</sup> _⊓⊔_ 

## **References** 

1. Anstreicher, K.M., Burer, S.: Computable representations for convex hulls of lowdimensional quadratic forms. Mathematical Programming **124** (1-2), 33–43 (2010) 

2. Arora, S., MC, P., Swarup, K.: The set covering problem with linear fractional functional. Indian Journal of Pure and Applied Mathematics **8** , 578–588 (1977) 

3. Azar, Y., Cohen, E., Fiat, A., Kaplan, H., Racke, H.: Optimal oblivious routing in polynomial time. In: Proceedings of the thirty-fifth annual ACM symposium on Theory of computing, pp. 383–388 (2003) 

4. Balas, E.: Disjunctive programming: Properties of the convex hull of feasible points. Discrete Applied Mathematics **89** (1-3), 3–44 (1998) 

5. Barahona, F., Mahjoub, A.R.: On the cut polytope. Mathematical Programming **36** , 157–173 (1986) 

6. Barros, A.I.: Discrete and fractional programming techniques for location models, vol. 3. Springer Science & Business Media (1998) 

7. Beck, A., Teboulle, M.: A convex optimization approach for minimizing the ratio of indefinite quadratic functions over an ellipsoid. Mathematical Programming **118** (1), 13–35 (2009) 

8. Benson, H.P.: Using concave envelopes to globally solve the nonlinear sum of ratios problem. Journal of Global Optimization **22** (1-4), 343–364 (2002) 

9. Berman, O., Larson, R.C., Chiu, S.S.: Optimal server location on a network operating as an M/G/1 queue. Operations Research **33** (4), 746–771 (1985) 

10. Bestuzheva, K., Chmiela, A., M¨uller, B., Serrano, F., Vigerske, S., Wegscheider, F.: Global optimization of mixed-integer nonlinear programs with SCIP 8. arXiv preprint arXiv:2301.00587 (2023)

<!-- page 36 -->

Taotao He et al. 

36 

11. Bezanson, J., Edelman, A., Karpinski, S., Shah, V.B.: Julia: A fresh approach to numerical computing. SIAM Review **59** (1), 65–98 (2017) 

12. Blekherman, G., Parrilo, P.A., Thomas, R.R.: Semidefinite optimization and convex algebraic geometry. SIAM (2012) 

13. Bogomolov, Y., Fiorini, S., Maksimenko, A., Pashkovich, K.: Small extended formulations for cyclic polytopes. Discrete & Computational Geometry **53** , 809–816 (2015) 

14. Bonami, P., G¨unl¨uk, O., Linderoth, J.: Globally solving nonconvex quadratic programming problems with box constraints via integer programming methods. Mathematical Programming Computation **10** (3), 333–382 (2018) 

15. Boros, E., Crama, Y., Hammer, P.L.: Chv´atal cuts and odd cycle inequalities in quadratic 0–1 optimization. SIAM Journal on Discrete Mathematics **5** (2), 163–177 (1992) 

16. Boros, E., Hammer, P.L.: Cut-polytopes, boolean quadric polytopes and nonnegative quadratic pseudo-boolean functions. Mathematics of Operations Research **18** (1), 245– 253 (1993) 

17. Borrero, J.S., Gillen, C., Prokopyev, O.A.: Fractional 0–1 programming: applications and algorithms. Journal of Global Optimization **69** , 255–282 (2017) 

18. Burer, S.: On the copositive representation of binary and continuous nonconvex quadratic programs. Mathematical Programming **120** (2), 479–495 (2009) 

19. Burer, S.: A gentle, geometric introduction to copositive optimization. Mathematical Programming **151** (1), 89–116 (2015) 

20. Burer, S., Letchford, A.N.: On nonconvex quadratic programming with box constraints. SIAM Journal on Optimization **20** (2), 1073–1089 (2009) 

21. Burer, S., Yang, B.: The trust region subproblem with non-intersecting linear constraints. Mathematical Programming **149** (1-2), 253–264 (2015) 

22. Busygin, S., Prokopyev, O.A., Pardalos, P.M.: Feature selection for consistent biclustering via fractional 0–1 programming. Journal of Combinatorial Optimization **10** , 7–21 (2005) 

23. Charnes, A., Cooper, W.W.: Programming with linear fractional functionals. Naval Research Logistics Quarterly **9** (3-4), 181–186 (1962) 

24. Chen, X., Womersley, R.S., Ye, J.J.: Minimizing the condition number of a Gram matrix. SIAM Journal on Optimization **21** (1), 127–148 (2011) 

25. Chen, Y., He, T., Rong, Y., Wang, Y.: An integer programming approach for quickcommerce assortment planning. arXiv preprint arXiv:2405.02553 (2024) 

26. Cheridito, P., Kromer, E.: Reward-risk ratios. Journal of Investment Strategies **3** (1) (2013) 27. De Simone, C.: The cut polytope and the boolean quadric polytope. Discrete Mathematics **79** (1), 71–75 (1990) 

28. Del Pia, A., Khajavirad, A.: A polyhedral study of binary polynomial programs. Mathematics of Operations Research **42** (2), 389–410 (2017) 

29. Del Pia, A., Khajavirad, A.: The multilinear polytope for acyclic hypergraphs. SIAM Journal on Optimization **28** (2), 1049–1076 (2018) 

30. Del Pia, A., Khajavirad, A.: On decomposability of multilinear sets. Mathematical Programming **170** (2), 387–415 (2018) 

31. Del Pia, A., Khajavirad, A.: The running intersection relaxation of the multilinear polytope. Mathematics of Operations Research **46** (3), 1008–1037 (2021) 

32. Del Pia, A., Khajavirad, A.: The multilinear polytope of beta-acyclic hypergraphs has polynomial extension complexity. arXiv preprint arXiv:2212.11239 (2022) 

33. Deza, M.M., Laurent, M., Weismantel, R.: Geometry of cuts and metrics, vol. 2. Springer (1997) 

34. Falk, J.E., Palocsay, S.W.: Image space analysis of generalized fractional programs. Journal of Global Optimization **4** , 63–88 (1994) 

35. Fawzi, H., Saunderson, J., Parrilo, P.A.: Sparse sums of squares on finite abelian groups and improved semidefinite lifts. Mathematical Programming **160** , 149–191 (2016) 

36. Fiorini, S., Massar, S., Pokutta, S., Tiwary, H.R., De Wolf, R.: Linear vs. semidefinite extended formulations: exponential separation and strong lower bounds. In: Proceedings of the forty-fourth annual ACM symposium on Theory of computing, pp. 95–106 (2012) 

37. Frenk, J.B., Schaible, S.: Fractional programming. Springer (2005) 38. Gale, D.: Neighborly and cyclic polytopes. In: Symposia in Pure Mathematics, vol. 7, pp. 225–232 (1963) 

39. G´omez, A., Prokopyev, O.A.: A mixed-integer fractional optimization approach to best subset selection. INFORMS Journal on Computing **33** (2), 551–565 (2021) 

40. Gooty, R.T., Agrawal, R., Tawarmalani, M.: Advances in MINLP to identify energyefficient distillation configurations. Operations Research (2022)

<!-- page 37 -->

Convexification techniques for fractional programs 37 

41. Gooty, R.T., Mathew, T.J., Tawarmalani, M., Agrawal, R.: An MINLP formulation to identify thermodynamically-efficient distillation configurations. Computers & Chemical Engineering **178** , 108369 (2023) 

42. Gr¨otschel, M., Lov´asz, L., Schrijver, A.: Geometric algorithms and combinatorial optimization, vol. 2. Springer Science & Business Media (2012) 

43. Gurobi Optimization, LLC: Gurobi Optimizer Reference Manual (2022). URL `https: //www.gurobi.com` 

44. Hansen, P., Poggi de Arag˜ao, M.V., Ribeiro, C.C.: Boolean query optimization and the 0-1 hyperbolic sum problem. Annals of Mathematics and Artificial Intelligence **1** , 97–109 (1990) 

45. Ho-Nguyen, N., Kilinc-Karzan, F.: A second-order cone based approach for solving the trust-region subproblem and its variants. SIAM Journal on Optimization **27** (3), 1485– 1512 (2017) 

46. Joyce, A., Yang, B.: Convex hull results on quadratic programs with non-intersecting constraints. Mathematical Programming pp. 1–20 (2023) 

47. J¨unger, M., Mallach, S.: Exact facetial odd-cycle separation for maximum cut and binary quadratic optimization. INFORMS Journal on Computing **33** (4), 1419–1430 (2021) 

48. Karlin, S., Shapley, L.S., CA, R.C.S.M.: Geometry of moment spaces. Rand Corporation (1951) 

49. Konno, H., Inori, M.: Bond portfolio optimization by bilinear fractional programming. Journal of the Operations Research Society of Japan **32** (2), 143–158 (1989) 

50. Lanciano, T., Miyauchi, A., Fazzone, A., Bonchi, F.: A survey on the densest subgraph problem and its variants. ACM Computing Surveys (2023) 

51. Li, H.L.: A global approach for general 0–1 fractional programming. European Journal of Operational Research **73** (3), 590–596 (1994) 

52. Lubin, M., Dowson, O., Garcia, J.D., Huchette, J., Legat, B., Vielma, J.P.: JuMP 1.0: recent improvements to a modeling language for mathematical optimization. Mathematical Programming Computation pp. 1–9 (2023) 

53. Luce, R.D.: Individual choice behavior: A theoretical analysis. Courier Corporation (2012) 54. Matsui, T.: NP-hardness of linear multiplicative programming and related problems. Journal of Global Optimization **9** , 113–119 (1996) 

55. McCormick, G.P.: Computability of global solutions to factorable nonconvex programs: Part i - Convex underestimating problems. Mathematical Programming **10** (1), 147–175 (1976) 

56. Megiddo, N.: Combinatorial optimization with rational objective functions. Mathematics of Operations Research **4** (4), 414–424 (1979) 

57. Mehmanchi, E., G´omez, A., Prokopyev, O.A.: Fractional 0–1 programs: links between mixed-integer linear and conic quadratic formulations. Journal of Global Optimization **75** , 273–339 (2019) 

58. Mehmanchi, E., G´omez, A., Prokopyev, O.A.: Solving a class of feature selection problems via fractional 0–1 programming. Annals of Operations Research **303** (1-2), 265–295 (2021) 

59. M´endez-D´ıaz, I., Miranda-Bront, J.J., Vulcano, G., Zabala, P.: A branch-and-cut algorithm for the latent-class logit assortment problem. Discrete Applied Mathematics **164** , 246–263 (2014) 

60. Misener, R., Floudas, C.A.: ANTIGONE: algorithms for continuous/integer global optimization of nonlinear equations. Journal of Global Optimization **59** (2-3), 503–526 (2014) 

61. Nguyen, H., Franke, K., Petrovic, S.: Optimizing a class of feature selection measures. In: NIPS 2009 Workshop on Discrete Optimization in Machine Learning: Submodularity, Sparsity & Polyhedra (DISCML), Vancouver, Canada (2009) 

62. Padberg, M.: The boolean quadric polytope: some characteristics, facets and relatives. Mathematical programming **45** (1), 139–172 (1989) 

63. Prokopyev, O.A., Kong, N., Martinez-Torres, D.L.: The equitable dispersion problem. European Journal of Operational Research **197** (1), 59–67 (2009) 

64. Quesada, I., Grossmann, I.E.: A global optimization algorithm for linear fractional and bilinear programs. Journal of Global Optimization **6** , 39–76 (1995) 

65. Rockafellar, R.T.: Convex analysis. Princeton university press (2015) 

66. Schm¨udgen, K.: The moment problem, vol. 277. Springer (2017) 

67. Schrijver, A.: Short proofs on the matching polyhedron. Journal of Combinatorial Theory, Series B **34** (1), 104–108 (1983) 

68. Sen, A., Atamt¨urk, A., Kaminsky, P.: A conic integer optimization approach to the constrained assortment problem under the mixed multinomial logit model. Operations Research **66** (4), 994–1003 (2018)

<!-- page 38 -->

Taotao He et al. 

38 

69. Shen, K., Yu, W.: Fractional programming for communication systems—part i: Power control and beamforming. IEEE Transactions on Signal Processing **66** (10), 2616–2630 (2018) 

70. Sherali, H.D., Adams, W.P.: A hierarchy of relaxations between the continuous and convex hull representations for zero-one programming problems. SIAM Journal on Discrete Mathematics **3** (3), 411–430 (1990) 

71. Stancu-Minisian, I.M.: Fractional programming: theory, methods and applications, vol. 409. Springer Science & Business Media (2012) 

72. Sturm, J.F., Zhang, S.: On cones of nonnegative quadratic functions. Mathematics of Operations research **28** (2), 246–267 (2003) 

73. Tawarmalani, M.: Inclusion certificates and simultaneous convexification of functions (2010). Working paper 

74. Tawarmalani, M., Ahmed, S., Sahinidis, N.V.: Global optimization of 0-1 hyperbolic programs. Journal of Global Optimization **24** (4), 385–416 (2002) 

75. Tawarmalani, M., Richard, J.P.P., Xiong, C.: Explicit convex and concave envelopes through polyhedral subdivisions. Mathematical Programming **138** (1-2), 531–577 (2013) 

76. Tawarmalani, M., Sahinidis, N.V.: Semidefinite relaxations of fractional programs via novel convexification techniques. Journal of Global Optimization **20** (2), 133–154 (2001) 

77. Tawarmalani, M., Sahinidis, N.V.: Global optimization of mixed-integer nonlinear programs: A theoretical and computational study. Mathematical programming **99** (3), 563– 591 (2004) 

78. Tawarmalani, M., Sahinidis, N.V.: A polyhedral branch-and-cut approach to global optimization. Mathematical Programming **103** (2), 225–249 (2005) 

79. Underwood, A.: Fractional distillation of multicomponent mixtures. Industrial & Engineering Chemistry **41** (12), 2844–2847 (1949) 

80. Xinying Chen, V., Hooker, J.N.: A guide to formulating fairness in an optimization model. Annals of Operations Research **326** (1), 581–619 (2023) 

81. Yang, B., Anstreicher, K., Burer, S.: Quadratic programs with hollows. Mathematical Programming **170** , 541–553 (2018)
