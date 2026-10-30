<!-- page 1 -->

Santanu S. Dey<sup>_∗_</sup> Burak Kocuk<sup>_†_</sup> Asteroide Santana<sup>_‡_</sup> February 2, 2019 

#### **Abstract** 

We study sets defined as the intersection of a rank-1 constraint with different choices of linear side constraints. We identify different conditions on the linear side constraints, under which the convex hull of the rank-1 set is polyhedral or second-order cone representable. In all these cases, we also show that a linear objective can be optimized in polynomial time over these sets. Towards the application side, we show how these sets relate to commonly occurring substructures of a general quadratically constrained quadratic program. To further illustrate the benefit of studying quadratically constrained quadratic programs from a rank-1 perspective, we propose new rank-1 formulations for the generalized pooling problem and use our convexification results to obtain several new convex relaxations for the pooling problem. Finally, we run a comprehensive set of computational experiments and show that our convexification results together with discretization significantly help in improving dual bounds for the generalized pooling problem. 

# **1 Introduction** 

## **1.1 Motivation** 

A general quadratically constrained quadratic program (QCQP) is an optimization problem of the following form: 



where the matrices _Q_<sup>_i_</sup> for _i ∈{_ 0 _, . . . , m}_ are not assumed to be positive semi-definite. 

Building convex relaxations of the feasible region of a QCQP is a key direction of research. Many general-purpose convexification schemes have been proposed for QCQPs. It includes, for example, the Reformulation-Linearization Technique (RLT) [49], the Lasserre hierarchy [31], and linear programming (LP) and second-order cone programming (SOCP) based alternatives to sum of squares optimization [3]. An important area of study regarding convexification schemes for QCQPs is to convexify commonly occurring substructures, like in the case of integer programming. However, most of the work in this direction in the global optimization area has been focused on 

> _∗_ santanu.dey@isye.gatech.edu, H. Milton Stewart School of Industrial & Systems Engineering, Georgia Institute of Technology, Atlanta, GA 30332. 

> _†_ burakkocuk@sabanciuniv.edu, Industrial Engineering Program, Sabancı University, Istanbul, Turkey 34956. 

> _‡_ asteroide.santana@gatech.edu, H. Milton Stewart School of Industrial & Systems Engineering, Georgia Institute of Technology, Atlanta, GA 30332. 

1

<!-- page 2 -->

convexification of functions (i.e., finding convex and concave envelopes), see for example [4, 46, 33, 10, 36, 9, 8, 38, 21, 48, 45, 37, 52, 53, 16, 19, 1, 26]. There are relatively lesser number of results on convexification of sets [51, 41, 42, 50, 24, 30, 44, 20, 32, 17, 40, 23]. It is well-known that it is possible to obtain tighter convex relaxations when convexifing a set directly rather than using convex envelopes of functions describing the set. In this paper, we pursue the convexification of sets that appear as substructures of general QCQPs. 

A common approach to obtain convex relaxations of QCQPs is that of using semi-definite programming (SDP) relaxations. The first step in this approach is to write an equivalent form of the QCQP (1) as follows: 









where _⟨U, V ⟩_ :=<sup>�</sup><sup>_n_</sup> _i_ =1<sup>1</sup> � _nj_ =12<sup>_UijVij_.</sup> Observe that all the non-convexity of the problem is now captured by the rank-1 condition. This motivates our study of sets defined by a rank-1<sup>1</sup> constraint together with some linear side constraints: 



_x_<sup>_⊤_</sup> where we will recover (3)–(5) if we replace _W_ with and with appropriate choice of _A_<sup>_k_</sup> s. _x X_ � 1 � The starting point of our investigations is the classical result of [18] that says: if the linear inequalities in (6) are _Wij ≤_ 1 for all _i ∈{_ 1 _, . . . , n_ 1 _}_ and _j ∈{_ 1 _, . . . , n_ 2 _}_ , then conv( _U_ ) is exactly the boolean quadric polytope [43]. This is a well-studied polytope and inequalities describing this set, such as the McCormick inequalities [35] and triangle inequalities [43], are already used in practice. The paper [15] shows the use of more complicated inequalities valid for the boolean quadric polytope for solving box-constrained quadratic programs. 

However, to the best our knowledge, no other particular choice of structured linear side constraint has ever been studied (see [11] for intersection cuts for rank-1 sets with general linear constraints). Let us give a simple choice of linear side constraints as a motivating example (where we do not assume the matrix variable is a square matrix): bounds on rows or columns of the _W_ variable, i.e. the set 



where we assume 0 _≤ l ≤ u_ . This choice of side constraints is not arbitrary, but comes up naturally for the pooling problem [29, 25]. Also note that such a relaxation could always be constructed for any bounded QCQP. 

## **1.2 Contributions** 

In this paper, we explore general conditions under which the convex hull of the set _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup> is polyhedral or second-order cone representable (SOCr), and also show that in each of these cases 

> 1With some abuse of terminology, we will be referring to matrices whose rank is at most one by simply rank-1 matrices. 

2

<!-- page 3 -->

a linear objective function can be optimized over these sets in polynomial time. These results are presented in Section 2. It turns out that the set _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)introducedin(7)isaspecialcaseof</sup> the sets studied in Section 2 and its convex hull is polyhedral. 

In Section 3, we specialize the general results of Section 2 for sets like _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)thatare</sup> applicable for the pooling problem. We present results on the polyhedrality of convex hull, valid inequalities and extended formulations, and complexity of separating inequalities in the original space. Specifically in Section 3.3, we present several formulations (and related discretizations) of the generalized pooling problem (i.e. pooling problems that have pool-to-pool arcs). Then, we illustrate how the sets studied here appear as substructures in different ways in the different pooling formulations. Finally, in Section 4, we present results from computational experiments, which show that the new inequalities generated from substructures similar to _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_),helpinimprovingdual</sup> bounds significantly. 

# **2 General results** 

**Notation:** We use conv( _S_ ) to denote convex hull of a set _S_ , extr( _S_ ) to denote the set of extreme points of a set _S_ , proj _x_ ( _S_ ) to denote the projection of a set _S_ onto the _x_ variables, [ _n_ ] to denote the set _{_ 1 _, . . . , n}_ , and R<sup>_n_</sup> ++<sup>tobethesetof</sup><sup>_n_dimensionalpositivevectors.Letusalsodefinethe</sup> set of _m−_ partitions of a set _S_ as 



In this section, we present cases in which conv � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup> � is either polyhedral or second-order cone representable. 

## **2.1 Some cases with polyhedral representable convex hulls** 

We start with the trivial case of a single linear side constraint. 

**Proposition 1.** _Suppose the set U_ (<sup>1</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_A_1</sup><sup>_, b_1])</sup><sup>_definedasin_(6)</sup><sup>_isbounded_2</sup><sup>_.Then,wehave_</sup> conv � _U_ (<sup>1</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_A_1</sup><sup>_, b_1])</sup> � := � _W ∈_ R<sup>_n_</sup> +<sup>1</sup><sup>_×n_2</sup> _| ⟨A_<sup>1</sup> _, W ⟩≤ b_ 1� _._ 

The proof of Proposition 1 follows from the fact that the extreme points of the set 



are rank-1 matrices. Therefore, convexifying with just one constraint is not very interesting. Next, we allow multiple linear side constraints with certain rank-1 constraint matrices. 

**Theorem 1.** _Consider the set U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup><sup>_definedin_(6)</sup><sup>_wheretheconstraintmatricesare_</sup> _of the form A_<sup>_k_</sup> := _α_<sup>_k_</sup> _β_<sup>_⊤_</sup> _k ∈_ [ _m_ ] _, where α_<sup>_k_</sup> _∈_ R<sup>_n_1</sup> _for k ∈_ [ _m_ ] _and β ∈_ R<sup>_n_</sup> ++<sup>2</sup><sup>_.Moreover,lettheαk’sbesuchthat_</sup> _{u ∈_ R+<sup>_n_1</sup><sup>_|_(</sup><sup>_αk_)</sup><sup>_⊤u ≤_0</sup><sup>_, ∀k∈_[</sup><sup>_m_]</sup><sup>_}_=</sup><sup>_{_0</sup><sup>_}._</sup> (8) 

_Then, the following hold:_ 

> 2Boundedness is equivalent to _A_ 1 _ij_<sup>_>_0forall</sup><sup>_i ∈_[</sup><sup>_n_1]</sup><sup>_,j∈_[</sup><sup>_n_2].</sup> 

3

<!-- page 4 -->

_where eh is the n_ 2 _-dimensional vector with all components zero except the h_<sup>_th_</sup> _component which is_ 1 _and the γ’s are extreme points of the set:_ 



_(iii) A compact extended formulation of_ conv � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup> � _is given by:_ 







_Therefore, a linear function can be optimized in polynomial time on U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup><sup>_._</sup> 

_Proof._ To simplify notation, we will just write _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>insteadof</sup><sup>_U_</sup> (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)inthisproof.</sup> Observe first that condition (8) together with the fact that _βj >_ 0 for _j ∈_ [ _n_ 2] imply that _{W ∈_ R+<sup>_n_1</sup><sup>_×n_2</sup> _| ⟨α_<sup>_k_</sup> _β_<sup>_⊤_</sup> _, W ⟩≤_ 0 _, ∀k ∈_ [ _m_ ] _}_ is bounded, and therefore _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>isbounded.Therefore,</sup> to prove (i), it is sufficient to show that the set of extreme points is finite. We will begin by showing that in any extreme point of the set _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>, there is at most one non-zero column.By contradiction,</sup> let us assume that _W_<sup>ˆ</sup> is an extreme point with two non-zero columns. Since rank( _W_<sup>ˆ</sup> ) _≤_ 1 and _W_ ˆ _≥_ 0, there exists two vectors _x_ ˆ _∈_ R<sup>_n_</sup> +<sup>1and</sup><sup>_y_ˆ</sup><sup>_∈_R</sup> +<sup>_n_2such that</sup><sup>_W_ˆ=</sup><sup>_x_ˆ</sup><sup>_y_ˆ</sup><sup>_⊤_(note we may also assume</sup> _x_ ˆ _∈_ R<sup>_n_</sup> _−_<sup>1and</sup><sup>_y_ˆ</sup><sup>_∈_R</sup><sup>_n_</sup> _−_<sup>2;howeverwecannothave</sup><sup>_x_ˆand</sup><sup>_y_ˆwithdifferentcomponentwithdifferent</sup> signs, since then _W_<sup>ˆ</sup> is not non-negative). Without loss of generality, let us assume that the first two components of _y_ are positive. Let us define the set _K_ ( _W_ ) := _{k_ : _⟨A_<sup>_k_</sup> _, W ⟩_ = _bk}_ . Consider two new points _W_<sup>_±_</sup> = _x_ ˆ(ˆ _y ± ϵ_ 1 _e_ 1 _∓ ϵ_ 2 _e_ 2)<sup>_⊤_</sup> . Observe that we can select small but positive _ϵ_ 1 and _ϵ_ 2 such that both _W_<sup>+</sup> and _W_<sup>_−_</sup> belong to _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>sinceforeach</sup><sup>_k∈K_( ˆ</sup><sup>_W_)wehave</sup> 



where note that _β_ 1 _>_ 0 and _β_ 2 _>_ 0. Hence, we reach a contradiction to _W_<sup>ˆ</sup> being an extreme point. 

Finally, the fact that there is at most one non-zero column in an extreme point of _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>,the</sup> extreme points with _j_<sup>_th_</sup> column being non-zero is of the form: 



where _W_<sup>_u_</sup> is the _u_<sup>_th_</sup> column of _W_ . Thus, there are finitely many extreme points. Hence, the result follows. This also proves (ii). 

To prove (iii), let _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>bethecompactextendedformulationdefinedin(9)-(11).</sup> 

4

<!-- page 5 -->

conv � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)� _⊆_ proj _W_ � _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)�: Part (ii) lists all the extreme points of _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>.</sup> It is straightforward to check that these extreme points belong to proj _W_ � _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)�. proj _W_ � _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)� _⊆_ conv � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)�: We first claim that in any extreme point of _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>exactly</sup> one _t_ variable is positive. In particular, let ( _t,_<sup>ˆ</sup> _W_<sup>ˆ</sup> ) _∈ V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>andwithoutlossofgeneralitylet</sup> _t_ ˆ1 _̸_ = 0 _,_ ˆ _t_ 2 _̸_ = 0. Let _ϵ_ such that 0 _< ϵ ≤_ 2<sup><u>1</u></sup><sup>_·_min</sup><sup>_{t_ˆ1</sup><sup>_,_ˆ</sup><sup>_t_2</sup><sup>_}_.Thenweconstructtwosolutions(˜</sup><sup>_t,W_˜)and</sup> ( _t,_<sup>¯</sup> _W_<sup>¯</sup> ) as follows: 



Since an extreme point of _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>hasexactlyonepositivecomponentin</sup><sup>_t_,eachextremepoint</sup> of _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>areoftheform:</sup><sup>_tj′_= 1,and</sup><sup>_Wj′_isanextremepointof</sup> 



for some _j_<sup>_′_</sup> and _tj_ = 0, _Wij_ = 0 for all _j ∈_ [ _n_ 2] _\ j_<sup>_′_</sup> ( _tj_ = 0 implies _Wij_ = 0, due to condition (8)). Thus proj _W_ �extr � _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)�� = extr � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)�. Therefore, we obtain that proj _W_ � _V_ (<sup>_m_</sup> _n_ 1 _,n_ 2)� _⊆_ conv _U_<sup>_m_</sup> . � ( _n_ 1 _,n_ 2)� 

## **2.2 Some cases with second-order cone representable convex hulls** 

In this section, we study two cases in which the convex hull is SOCr but not necessary polyhedral. We first consider sets with two arbitrary linear side constraints. 

**Theorem 2.** _Suppose that the set U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)</sup><sup>_as defined in_(6)</sup><sup>_is bounded.Then,the con-_</sup> _vex hull of U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)</sup><sup>_is SOCr.Moreover, a linear function can be optimized in polynomial_</sup> _time over U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)</sup><sup>_._</sup> 

_Proof._ Note that the since _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)isassumedtobebounded,wehavethattheconvex</sup> hull of _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)istheconvexhullofitsextremepoints.</sup> We first claim that in any extreme point, there are at most two non-zero columns. By contradiction, let us assume that _W_<sup>ˆ</sup> is an extreme point with three non-zero columns. Since rank( _W_<sup>ˆ</sup> ) = 1 and _W_<sup>ˆ</sup> _≥_ 0, there exists two vectors _x_ ˆ _∈_ R<sup>_n_</sup> +<sup>1and</sup><sup>_y_ˆ</sup><sup>_∈_R</sup><sup>_n_</sup> +<sup>2suchthat</sup><sup>_W_ˆ=</sup><sup>_x_ˆ</sup><sup>_y_ˆ</sup><sup>_⊤_.Withoutlossof</sup> generality, let us assume that the first three components of _y_ are positive. Consider two new points _W_<sup>_±_</sup> = _x_ ˆ(ˆ _y ± ϵ_ 1 _e_ 1 _± ϵ_ 2 _e_ 2 _± ϵ_ 3 _e_ 3)<sup>_⊤_</sup> . Note that we can select a non-zero vector ( _ϵ_ 1 _, ϵ_ 2 _, ϵ_ 3) with small enough magnitude such that both _W_<sup>+</sup> and _W_<sup>_−_</sup> belong to _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)sincewehave</sup> 



Note that this homogeneous system is guaranteed to have a non-trivial solution in ( _ϵ_ 1 _, ϵ_ 2 _, ϵ_ 3). Hence, we reach to a contradiction. 

5

<!-- page 6 -->

Following a similar procedure, one can also show that there are at most two non-zero rows in any extreme point. Therefore, we deduce that the largest non-zero submatrix of the extreme point of the set _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)is2</sup><sup>_×_2.</sup> 

Now, let us fix a particular two-by-two submatrix of _W_ . We will show that the convex hull of all extreme points whose support is on this particular choice of two-by-two submatrix is SOCr. Since the convex hull of the union of SOCr compact sets is SOCr, we have that convex hull of the extreme points of _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>)isSOCr,whichwouldcompletetheproof.Withoutlossof</sup> generality, consider the extreme points with support on the first two rows and first two columns. Then we are looking for the convex hull of the following set (which is satisfied by all the extreme points): 



It was recently shown in [47] that the convex hull of a set described by a quadratic constraint and bounded polyhedral constraints is SOCr (note that since (13) represents a subset of _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>),itisbounded).Thiscompletestheproof.</sup> 

Finally, note that optimizing a linear function on _U_ (<sup>2</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>2</sup> =1<sup>) is equivalent to optimizing</sup> _·_ a linear function on the set of its extreme points. Since there are � _n_ 21� � _n_ 22� possible choices of supports and for each choice, we can optimize a linear function over (13) in polynomial time (the size of the SOC-representation is linear in the total number of faces of the polytope, which is fixed in (13) since there are only six linear inequalities in four variables). 

Note that the papers [17, 40] show that the convex hull of two quadratic constraints is SOCr. Although Theorem 2 is of similar flavor, it allows for the additional side constraints, namely, the non-negativities on the bilinear terms (i.e., the constraint _W ≥_ 0). Moreover, the proof technique here is completely different from those used in [17, 40]. 

Next, we allow multiple linear side constraints with certain rank-2 constraint matrices and show that a result similar to Theorem 2 is possible. 

**Theorem 3.** _Let n_ 1 = _n_ 2 _≥_ 3 _and suppose that the set U_ (<sup>_m_</sup> _n_ 1 _,n_ 1)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup><sup>_definedin_(6)</sup><sup>_is_</sup> _bounded. Assume that the constraint matrices are of the form_ 



_where α_<sup>_k_</sup> _, γ_<sup>_k_</sup> _∈_ R+ _for k ∈_ [ _m_ ] _and β, δ ∈_ R<sup>_n_</sup> ++<sup>1</sup><sup>_.Then,_conv</sup> � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 1)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup> � _is SOCr. Moreover, for a fixed m, a linear function can be optimized in polynomial time over U_ (<sup>_m_</sup> _n_ 1 _,n_ 2)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup><sup>_._</sup> _Proof._ First, note that the non-negativity of _α_<sup>_k_</sup> _, γ_<sup>_k_</sup> and positivity of _β, δ_ imply that the set is bounded. 

Observe that the following system has a non-trivial solution in _ϵ_ 



for every distinct indices _j_ 1 _, j_ 2 _, j_ 3. This guarantees that the following system has a non-trivial solution in _ϵ_ : 



6

<!-- page 7 -->

After establishing the above relation, we proceed similar to the proof of Proposition 2. We again claim that in any extreme point, there are at most two non-zero columns. By contradiction, let us assume that _W_<sup>ˆ</sup> = _x_ ˆ _y_ ˆ<sup>_⊤_</sup> is an extreme point with three non-zero columns. Without loss of generality, let these be the first three columns. However, in this case, the following system has a non-trivial solution in _ϵ_ , 



due to (14) (with the choice of _j_ 1 = 1 _, j_ 2 = 2 _, j_ 3 = 3). Therefore, two points defined as _W_<sup>_±_</sup> = _x_ ˆ(ˆ _y ± ϵ_ 1 _e_ 1 _± ϵ_ 2 _e_ 2 _± ϵ_ 3 _e_ 3)<sup>_⊤_</sup> belong to _U_ (<sup>_m_</sup> _n_ 1 _,n_ 1)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)forsomenon-zero</sup><sup>_ϵ_,contradictingtothe</sup> assumption that _W_<sup>ˆ</sup> is an extreme point. 

Using the same procedure, one can also prove that at an extreme point of conv � _U_ (<sup>_m_</sup> _n_ 1 _,n_ 1)<sup>([</sup><sup>_Ak, bk_]</sup> _k_<sup>_m_</sup> =1<sup>)</sup> �, there can be at most two non-zero rows. Therefore, we deduce that the largest non-zero submatrix of an extreme point is 2 _×_ 2. The rest of the proof is identical to the last part of the proof of Theorem 2. 

# **3 Application of results to the pooling problem** 

In this section, we show how the results presented in Section 2 apply to the pooling problem. 

## **3.1 Convex hull results and valid inequalities** 

Our first result of this section, Proposition 2 presented below, is regarding the convex hull of the set _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)introducedin(7).</sup> 

**Proposition 2.** _Consider the set U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_describedin(7)whereweassumeuiisfinitefor_</sup> _every i ∈_ [ _n_ 1] _. Then, the following hold:_ 











_Therefore, a linear function can be optimized in polynomial time on U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_._</sup> 

_(iii) Let I_ := _{i ∈_ [ _n_ 1] _| li >_ 0 _}. Without loss of generality, let us assume that the first |I| components of l are positive. Assuming ui >_ 0 _for all i ∈_ [ _n_ 1] _(otherwise, we may fix all the variable in the corresponding row to be zero),_ conv � _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)</sup> � _is given by:_ 





7

<!-- page 8 -->

_where (19) are not required (in fact not well-defined) in the convex hull description if I_ = _∅. The inequalities (18) and (19) can be separated in polynomial-time._ 

Note that parts (i) and (ii) of Proposition 2 are a corollary of Theorem 1, where we choose _β_ = _e_ and, for _i ∈_ [ _n_ 1] _, k ∈_ [2 _n_ 1], we define: _α_<sup>_k_</sup> = _ei, bk_ = _ui_ if _k_ = _i_ ; _α_<sup>_k_</sup> = _−ei, bk_ = _−li_ if _k_ = _n_ 1 + _i_ . For part (iii), we project the extended formulation presented in part (ii) to the space of the original variables _W_ via Fourier-Motzkin procedure. The details of our proof of (iii) is presented in Appendix A.1. 

We next highlight an interesting connection between the extended formulation presented in Proposition 2 and McCormick inequalities. In particular, note that since _W_ is a rank-1 matrix, _Wij_ we have that <u>�</u> _j_<sup>_′W_</sup> _ij_<sup>_′_isaconstantindependentoftherowindex</sup><sup>_i_(assuming�</sup> _j_<sup>_′ Wij′̸_= 0).More</sup> formally, we may write: 



where the fact that the ratio variable _t_ is independent of row index, is indicated with it being indexed only with column index _j_ . Note that it is straightforward to see that the _t_ variables satisfy: 



Finally, we may apply McCormick inequalities for (22), by observing that we have the bounds 0 _≤ tj ≤_ 1 and _li ≤_<sup>�</sup><sup>_n_</sup> _j_<sup>_′_2</sup> =1<sup>_Wij′≤ui_,toobtain:</sup> 





Now, observe that (23) together with the first two inequalities of the McCormick envelopes (24) above yields the extended formulation. Indeed, one can also check that (25) is implied by (24) and (23). This connection between McCormick inequalities and the extended formulation of the convex hull will be used later when we discretize various substructures of the pooling problem (see Section 3.2). 

Next, we record another simple application of Theorem 1 that will be useful for the pooling problem. Consider the set 



where we assume 0 _< ui ≤ U_ (otherwise we can replace _ui_ by _U_ ) and _U ≤_<sup>�</sup><sup>_n_</sup> _i_ =1<sup>1</sup><sup>_ui_(otherwisewe</sup> replace _U_ by<sup>�</sup><sup>_n_</sup> _i_ =1<sup>1</sup><sup>_ui_).</sup> 

8

<!-- page 9 -->

**Proposition 3.** _Consider the set U_ (<sup>row+</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u, L, U_)</sup><sup>_describedin_(26)</sup><sup>_whereweassumethatUis_</sup> _finite. Then, the following hold:_ 









_(ii) Let I_ := _{i ∈_ [ _n_ 1] _| li >_ 0 _}. Without loss of generality, let us assume that the first |I| components of l are positive. Assuming ui >_ 0 _for all i ∈_ [ _n_ 1] _,_ conv � _U_ (<sup>row+</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u, L, U_)</sup> � _is given by:_ 



_The inequalities (31) and (32) can be separated in polynomial-time._ 

Part (i) of Proposition 3 is a corollary of Theorem 1. It can also be viewed as an extension of Proposition 2(ii), where we further define _α_<sup>_k_</sup> = _e, b_<sup>_k_</sup> = _U_ if _k_ = 2 _n_ 1 + 1; and _α_<sup>_k_</sup> = _−e, b_<sup>_k_</sup> = _−L_ if _k_ = 2 _n_ 1 + 2. The proof of part (ii) is presented in Appendix A.2. 

Clearly, all the results above also apply to a set where instead of row bounds, we have column bounds, i.e. the set: 



and the set _U_ (<sup>col+</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l′, u′, L, U_)definedanalogouslyto</sup><sup>_U_</sup> (<sup>row+</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u, L, U_).Anaturalextensionto</sup> these results is the intersection of the two sets. The first observation is that convex hull is not polyhedral. 



A proof of Theorem 4 is presented in Appendix A.3. Unfortunately, we do not have a complete description of conv( _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_∩U_</sup> (<sup>col</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l′, u′_))forgeneral</sup><sup>_n_1</sup><sup>_, n_2</sup><sup>_∈_Z+</sup><sup>_._Weconjecturethat</sup> optimizing a linear function on _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_∩U_</sup> (<sup>col</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l′, u′_)isNP-hard.</sup> 

9

<!-- page 10 -->

## **3.2 Relaxations and restrictions by discretization** 

We now provide inner and outer-approximations of the set _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)viadiscretization.See</sup> [39, 25, 22] for more details and examples of application of this technique to the pooling problem. Let us start with the outer-approximation (or relaxation) and the discretization of the _tj_ variable as 



where _H ∈_ Z++ is the discretization level, _zjh_ are binary variables and _γj_ is a continuous nonnegative variable upper-bounded by 2<sup>_−H_</sup> . As discussed in the previous section, applying McCormick inequalities to (22) yields the convex hull of _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_).Thusitmakessensetodiscretize</sup><sup>_t_in</sup> this equation, i.e. we can now rewrite (22) as 



Let us define _αijh_ := �� _jn_<sup>_′_</sup> 2=1<sup>_Wij′_</sup> � _zjh_ and _βij_ := �� _jn_<sup>_′_</sup> 2=1<sup>_Wij′_</sup> � _γj_ , and write down the McCormick envelopes respectively as 





and 





Then, we obtain the following outer-approximation of _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_):</sup> 



as 



This time, equation (22) is rewritten as 



10

<!-- page 11 -->

Finally, we obtain the following inner-approximation of _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_):</sup> 



## **3.3 Application of convex hull results to the pooling problem** 

Pooling problems constitute an important class of non-convex optimization problems in chemical engineering and process design. In this section, we will first review the _multi-commodity flow formulation_ of the generalized pooling problem, and then explain how the convex hull results in Section 3.1 can be applied to obtain strong relaxations. 

Let us first introduce our notation of the generalized pooling problem, which primarily coincides with [5]. Let _G_ = ( _N, A_ ) be a graph with the node set _N_ and the arc set _A_ . We will denote the set of source (or input), intermediate (or pool) and terminal (or output) nodes as _S_ , _I_ and _T_ , respectively. We have that _N_ = _S ∪ I ∪ T_ and _A ⊆_ ( _S ×_ ( _I ∪ T_ )) _∪_ ( _I ×_ ( _I ∪ T_ )). 

We will denote the set of source nodes from which there is a path (not necessarily direct) to node _i_ as _Si_ , and the set of terminal nodes to which there is a path (not necessarily direct) from node _i_ as _Ti_ . We also define 



Let _K_ be the set of specifications tracked. Assume that the specification _k_ of source _s_ is given as _λ_<sup>_s_</sup> _k_<sup>andthedesiredspecification</sup><sup>_k_ofterminal</sup><sup>_t_shouldbeintheinterval</sup><sup><u>[</u></sup><sup>_<u>µ</u>_</sup> _tk_<sup>_,_</sup> _<u>µ</u>_<sup>_~~t~~_</sup> _k_<sup>].Thecapacities</sup> of a node _i ∈ N_ and an arc ( _i, j_ ) _∈ A_ are denoted as _Ui_ and _uij_ (we will also assume possibly trivial lower bounds for each node _i_ and arc ( _i, j_ ) as _Li_ and _lij_ ). Note that in the standard pooling problem there are no arcs from the set ( _I ×_ ( _I ∪ T_ )). While the standard pooling problem is NP-hard to solve [6, 27], there are also some positive results. For instance, a polynomial-time _n_ -approximation algorithm ( _n_ is the number of output nodes) is presented in [22], convex hull of special substructure (with one pool node) has been studied [34], and recently some very special cases of the pooling problem has been shown to be polynomially solvable [27, 28, 13, 7]. However, none of these positive results apply for the generalized pooling problem in which the corresponding graph has arcs from the set ( _I ×_ ( _I ∪ T_ )). It is well-understood that the generalized pooling problem is more challenging (and realistic) than the standard pooling problem. 

In the remainder of this section, we present different ways to formulate the feasible region of the generalized pooling problem _from the rank-1 perspective_ . We will assume that the objective function is linear in terms of decision variables and specify its exact expression when we discuss the computational experiments since the objective function changes from instance to instance. Then, in Section 3.4, we compare all the relaxations introduced here with the ones known from literature. 

11

<!-- page 12 -->

### **3.3.1 Source-based rank formulation** 

Let us define the following two sets of decision variables: Let _fij_ be the amount of flow from node _i_ to node _j_ and _x_<sup>_s_</sup> _ij_<sup>betheamountofflowonarc(</sup><sup>_i, j_)</sup><sup>_originated_atthesource</sup><sup>_s ∈Si_.</sup> 

We will now describe the constraints of the generalized pooling problem. First, we start with the flow-related constraints: 





Here, constraints (38) and (39) correspond to node capacity while constraint (40) corresponds to the capacity of arc ( _i, j_ ). We note that there may not exist an arc between each ( _s, i_ ) pair, in which case we will call the quantity _fsi_ a _ghost_ flow. Constraint (41) is a flow conservation constraint for a node _i_ and source _s_ while constraints (42) and (43) guarantees that the decomposed flow based on the origin sums up to the actual flow for each arc ( _i, j_ ). 

Next, we give the constraints that guarantee the specification requirements at the terminal nodes: 



Finally, we present different ways to formulate the non-convex constraints of the pooling problem. A standard approach in the literature, which leads to the well-known _pq−Formulation_ [52, 5], is to define the proportion variables _qi_<sup>_s_representingthefractionofflowatpool</sup><sup>_i_originatedat</sup> source _s_ , and include the following bilinear constraints: 



Our key observation is to rewrite the bilinear constraints in (46) as a set of rank restrictions on a matrix consisting of the decomposed flow variables _x_<sup>_s_</sup> _ij_<sup>asfollows:</sup> 



The consequences of this realization will be discussed in detail when we construct the polyhedral relaxations of the pooling problem. 

**Polyhedral relaxations** : We will now present two ways to convexify the source-based formulation of the pooling problem. The first relaxation is obtained by the convexification of the 

12

<!-- page 13 -->

rank constraints (47) via the column-wise extended formulation, and defined over the following polyhedral set: 





We also considered a similar relaxation to _F_ 1<sup>_S_,inwhichtherow-wise(insteadofthecolumn-</sup> wise) extended formulation is used. However, we empirically observed that such a relaxation is consistently weaker and hence omitted from further discussion. 

**Discretization relaxations** : We will now present three ways to relax the source-based formulation of the pooling problem to obtain dual bounds using discretization techniques. The first relaxation is obtained by the discretization of the rank constraints (47) via the column-wise extended formulation, and defined as follows: 





where we have introduced the artificial ratio variables _qij_ . Following the definition of _D_ row, we conclude that _M_<sup>_S_</sup> 3<sup>(</sup><sup>_H_)isobtainedfromdiscretizingthesenewlyintroducedratiovariables</sup><sup>_qij_over</sup> _F_ 2<sup>_S_.</sup> 

**Discretization restrictions** : We will now present two ways to restrict the source-based formulation of the pooling problem to obtain primal bounds. The first restriction is obtained via the discretization of the rank constraints (47), and defined as follows: 



where _H ∈_ Z+ defines the discretization level. We remark that this restriction is equivalent to discretizing the _q_ variables in each bilinear equation (46) of the _pq_ -Formulation. 

The second restriction is obtained in a similar way and given below: 



13

<!-- page 14 -->

### **3.3.2 Terminal-based rank formulation** 

Let us define a new set of decision variables _x_<sup>_t_</sup> _ij_<sup>todenotetheamountofflowonarc(</sup><sup>_i, j_)</sup><sup>_ended_at</sup> 

the terminal _t ∈ Tj_ . 

Firstly, we again describe the flow constraints: 



Secondly, we give the constraints corresponding to the specification requirements: 



To obtain a correct formulation of the pooling problem, the following bilinear equations can be added: 



This formulation, called the _tp−Formulation_ , was first proposed in [6] for the standard pooling problem, and then extended to the generalized pooling in [12]. 

We will again rewrite the bilinear constraints in (57) as a set of rank restrictions on a matrix consisting of the decomposed flow variables _x_<sup>_t_</sup> _ij_<sup>asfollows:</sup> 



**Polyhedral relaxations** : Similar to the relaxations of the source-based formulation in Section 3.3.1, we define the following two polyhedral relaxations based on the terminal formulation: 



We remark that relaxation _F_ 1<sup>_T_isequivalenttotheMcCormickrelaxationofthe</sup><sup>_tp_-Formulation</sup> in which bilinear equations (57) are convexified via the McCormick envelopes in addition to the implied constraints<sup>�</sup> _t∈Tj_<sup>_q_</sup> _j_<sup>_t_=1</sup><sup>_, ∀j∈I,Ljq_</sup> _j_<sup>_t≤_�</sup> _i∈Nj_<sup>_−x_</sup> _ij_<sup>_t≤Ujq_</sup> _j_<sup>_t, ∀j∈I, ∀t∈Tj_.Thesecond</sup> 

14

<!-- page 15 -->

relaxation _F_ 2<sup>_T_isastrengtheningofthefirstonebytheadditionofthecolumn-wiseextended</sup> formulation. 

Like in the case of the source-based formulation, we also considered a similar relaxation to _F_ 1<sup>_T_,</sup> in which the column-wise (instead of the row-wise) extended formulation is used. However, also in this case, we empirically concluded that such a relaxation is weaker. 

**Discretization relaxations** : Similarly to the relaxation of the source-based formulation in Section 3.3.1, we define the following three relaxations based on the terminal formulation: 



**Discretization restrictions** : Similarly to the restriction of the source-based formulation in Section 3.3.1, we define the following two restrictions based on the terminal formulation: 



### **3.3.3 Source and terminal-based rank formulation** 

Let us define another set of decision variables _x_<sup>_st_</sup> _ij_<sup>to denote the amount of flow on arc (</sup><sup>_i, j_)</sup><sup>_originated_</sup> at the source _s ∈ Si_ and _ended_ at the terminal _t ∈ Tj_ . In this formulation, first appeared in [12], we keep all the flow-related constraints of the source and terminal-based formulations and add the following extra flow constraints: 





The constraints corresponding to the specification requirements in this case are as following: 



Finally, to have a correct formulation we include the following bilinear equations to the model: 



15

<!-- page 16 -->

The next bilinear equations are implied, but their McCormick envelopes can strengthen the relaxation, 



We will again rewrite the bilinear constraints in (65) as a set of rank restrictions on a matrix consisting of the decomposed flow variables _x_<sup>_st_</sup> _ij_<sup>asfollows:</sup> 



**Polyhedral relaxations** : Similar to the relaxations of the source and terminal-based formulation in Section 3.3.1 and 3.3.2, we define the following two polyhedral relaxations based on the source-terminal formulation: 



where _Mc_ denotes the McCormick relaxation of (66), and we use “ _∩_ ” with slight abuse of notation since the sets do not live in the same variable space. 

In our preliminary computations, we found that relaxation _F_ 2<sup>_ST_</sup> is too big and numerically unstable. Thus, we omitted from further discussing this relaxation. 

## **3.4 Comparison with previous work** 

Some of the relaxations presented in the previous section coincide with the well known relaxations of the pooling problem from the literature. Table 1 provides a summary as to which of these relaxations are already known and which of them, to the best of our knowledge, are new. 

Table 1: New relaxations vs. known relaxations for standard and generalized pooling. 

|Formulation|Standard Pooling|Generalized Pooling|
|---|---|---|
|_F_<sup>_S_</sup><br>1<br>|Known [52]|Known [5]|
|_F_<sup>_T_</sup><br>1|Known [6]|Known [12]|
|_F_<sup>_ST_</sup><br>1<br>|Known [12]|Known [12]|
|_F_<sup>_S_</sup><br>2|Known* [6]|New|
|_F_<sup>_T_</sup><br>2|Known* [6]|New|



We recall that _F_ 1<sup>_S_and</sup><sup>_F_</sup> 1<sup>_T_respectivelycorrespondtotheclassical</sup><sup>_pq_-and</sup><sup>_tp_-relaxationsfor</sup> standard pooling. In the generalized pooling setting, _F_ 1<sup>_T_and</sup><sup>_F_</sup> 1<sup>_S_correspondtotheMcCormick</sup> relaxations of the _MCF-J-PQ_ and _MCF-I-PQ_ formulations in [12]. Moreover, _F_ 1<sup>_ST_</sup> coincides with the McCormick relaxation of the _MCF-(I×J)-PQ_ formulation, also introduced in [12]. To the best of our knowledge, the relaxations _F_ 2<sup>_S_and</sup><sup>_F_</sup> 2<sup>_T_arenew,atleastinthecaseof</sup> generalized pooling. In fact, since we have _F_ 1<sup>_S∩F_</sup> 1<sup>_T_=</sup><sup>_F_</sup> 2<sup>_S_=</sup><sup>_F_</sup> 2<sup>_T_forstandardpooling,thesetwo</sup> relaxations happen to be equivalent to the _stp_ -relaxation introduced in [6], which is the _intersection_ of _pq_ - and _tp_ -relaxations (the asterisk in Table 1 signalizes this fact). However, for generalized pooling instances, this equivalence no longer holds. Therefore, _F_ 2<sup>_S_and</sup><sup>_F_</sup> 2<sup>_T_arenewformulations</sup> in the generalized pooling setting. Moreover, our computational experiments have demonstrated that the intersection of _F_ 2<sup>_S_and</sup><sup>_F_</sup> 2<sup>_T_yieldsthebestboundsonaverageasshowninTable9,which</sup> demonstrates the value of formulating the generalized pooling problems with the rank-1 perspective. 

16

<!-- page 17 -->

# **4 Computational results** 

## **4.1 Software and hardware** 

All of our experiments were run on a Windows 10 machine with 64-bit operating system, x64 based processor with 2.19 GHz, and 32 GB RAM. We used Gurobi 7.5.1 to solve all the linear and mixed-integer linear programs. 

## **4.2 Instances** 

We experimented with three different sets of generalized pooling problem instances. The first set of instances is composed by real-world data from the mining industry [14], the second set is a collection of instances from [5], and the third one was generated by following the recipe proposed in [5]. 

**Mining** : We start with a short description of the business problem. Raw material (coal or iron ore, for example) with known quality are blended at points in time in the so-called supply points. Orders for blended product arrive at known points in time and must be satisfied _exactly_ by blending previously blended material from the supply points. Costumers specify the minimum quality level for the final blended product. If the raw material is coal, quality level can be determined by the amount of ash and sulfur, for instance. A penalty is incurred if the minimum quality level is violated. The goal is to determine how much material to use from each supply point to meet the demand of each demand while minimizing total penalty. See [14] for more details about the problem, including how it can be formulated as an instance of the generalized pooling problem. We experiment with 24 instances including quarterly, half-yearly and annual planning horizons. Details regarding the size of each instance are displayed in Table 10. 

**Literature** : In this class, we first considered 40 instances defined in [5]. However, the standard _pq_ - relaxation closes the duality gap for 28 of these instances. Therefore, we only focus on instances L1, L2, L3, L4, L5, L6, L12, L13, L14, L15, C2 and D1 that have non-trivial duality gap, and report the results of the experiments related to these 12 instances. See Table 11 for further information about them. Instances whose name start with “L”, were constructed by the authors of [5] by adding poolto-pool arcs to standard instances from the literature while instances C2 and D1 were randomly generated. The objective function for all 12 instances is to minimize the total cost associated with each arc. 

**Random** : We generated this set of instances in the same way the authors of [5] generated instances C2 and D1. The only difference is that we increased the number of nodes and changed the density of the network to obtain more challenging instances. In total, we constructed 24 instances as described in Table 12. The objective function is to minimize the total cost associated with each arc. These instances are available at `https://sites.google.com/view/asteroide-santana/ pooling-problem` . 

## **4.3 Primal bounds** 

Primal bounds were available from the literature for both Mining [14] and Literature [5] instances. We compute primal bounds for the Random instances using the MILP discretization restrictions _Gk_<sup>_S_(</sup><sup>_H_)and</sup><sup>_G_</sup> _k_<sup>_T_(</sup><sup>_H_),</sup><sup>_k_=1</sup><sup>_,_2.Inourexperiments,wechoosethediscretizationlevel</sup><sup>_H_=3for</sup> all the instances–meaning that each discretized variable may assume 2<sup>3</sup> different values uniformly distributed within its domain. We then use the best primal bound among these four bounds to compute duality gap. Since the solver can take long to close the MILP duality gap, we set time 

17

<!-- page 18 -->

limit of 1800 _s_ for each instance. If the MILP is not solved within this time limit, the MILP primal bound is taken as primal bound for the corresponding instance. 

Table 2 displays the primal bound, the MILP duality gap, and run time, for each discretization restriction. The best performing method is highlighted in bold. Notice that _G_ 2<sup>_S_(</sup><sup>_H_),whichisnot</sup> based on the standard _pq_ -formulation, has the best average performance. This is true in terms of finding the best primal bound, closing the MILP duality gap as well as running time. 

Table 2: Primal bounds via discretization for Random instances. Here, “Bound”, “Gap” and “Time” are the MILP primal bound, the percentage optimality gap of the MILP model upon termination, and run time in seconds, respectively. 

|||_G_<sup>_S_</sup><br>1 <sup>(</sup><sup>_H_)</sup>|||_G_<sup>_S_</sup><br>2 <sup>(</sup><sup>_H_)</sup>|||_G_<sup>_T_</sup><br>1 <sup>(</sup><sup>_H_)</sup>|||_G_<sup>_T_</sup><br>2 <sup>(</sup><sup>_H_)</sup>||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Bound|Gap|Time|Bound|Gap|Time|Bound|Gap|Time|Bound|Gap|Time|
|F1|-1933.62|0.00|22.72|**-1968.17**|0.00|5.73|-1968.00|0.01|6.30|-1957.15|0.00|21.05|
|F2|-4223.78|5.63|1800.02|**-4340.93**|1.52|1800.03|-4265.44|3.69|1800.03|-4287.22|3.56|1800.03|
|F3|-1293.56|2.96|1800.08|-1344.41|0.00|620.59|**-1344.43**|3.34|1800.06|-1251.69|10.29|1800.08|
|F4|0.00|0.00|1.30|0.00|0.00|3.27|0.00|0.00|2.20|0.00|0.00|3.11|
|F5|-2735.68|12.86|1800.02|**-2892.68**|4.41|1800.05|-2721.91|13.40|1800.03|-2685.98|14.75|1800.03|
|F6|**-4818.56**|8.05|1800.09|-4770.56|8.40|1800.03|-4768.38|9.64|1800.05|-4785.93|8.67|1800.19|
|F7|-2214.34|35.81|1800.03|**-2431.58**|24.13|1800.03|-2322.47|29.88|1800.05|-2290.95|29.21|1800.06|
|F8|-2493.85|27.16|1800.17|**-2895.15**|10.06|1800.05|-2893.45|4.73|1800.03|-2733.37|14.15|1800.06|
|F9|-2290.91|17.91|1800.03|**-2552.66**|1.97|1800.05|-2536.85|4.54|1800.06|-2192.65|21.55|1800.06|
|F10|-2721.10|5.70|1800.03|**-3006.92**|0.00|1292.48|-2969.85|0.77|1800.05|-2897.09|0.70|1800.03|
|F11|-2104.35|0.00|26.83|**-2159.43**|0.00|6.55|-2159.43|0.00|7.03|-2143.44|0.00|8.50|
|F12|-4541.65|2.05|1800.02|**-4594.01**|0.01|1107.47|-4583.04|1.11|1800.06|-4546.62|2.03|1800.05|
|F13|-2786.81|6.54|1800.03|**-2872.81**|0.01|1320.28|-2867.10|2.22|1800.03|-2812.18|6.09|1800.05|
|F14|-492.11|0.00|11.27|**-497.23**|0.00|0.91|-497.23|0.00|0.95|-495.81|0.00|4.14|
|F15|-2365.46|8.43|1800.02|**-2414.56**|10.43|1800.03|-2396.89|11.97|1800.06|-2379.11|13.12|1800.02|
|F16|-5824.86|0.01|271.45|-5834.27|0.00|274.00|**-5838.04**|0.00|59.13|-5831.01|0.01|326.98|
|F17|-2100.98|0.00|17.16|-2098.36|0.00|4.41|-2098.36|0.00|8.25|**-2105.35**|0.00|9.37|
|F18|-744.71|0.01|194.59|**-760.57**|0.00|22.61|-760.55|0.00|14.98|-745.66|0.01|130.30|
|F19|-555.37|0.00|1.03|**-582.87**|0.00|0.53|**-582.87**|0.01|0.36|-555.37|0.00|0.66|
|F20|-3419.62|5.44|1800.02|**-3599.41**|0.00|115.48|-3548.90|0.00|318.98|-3537.36|0.01|842.69|
|F21|-8094.23|30.97|1800.08|**-8417.90**|25.51|1800.09|-7567.30|40.54|1800.14|-7312.21|44.58|1800.05|
|F22|-3629.75|14.18|1800.00|**-3893.33**|9.51|1800.03|-3854.77|10.53|1800.03|-3828.98|6.23|1800.03|
|F23|-6611.50|45.11|1800.06|**-6667.33**|43.43|1800.08|-6026.67|61.57|1800.09|-6458.53|49.26|1800.08|
|F24|-999.81|0.00|140.50|**-1025.35**|0.00|26.97|-1009.19|0.00|51.94|-1005.53|0.00|186.87|
|Ave.|-2874.86|9.53|1153.65|**-2984.19**|5.81|950.07|-2899.21|8.25|1069.62|-2868.30|9.34|1113.94|



## **4.4 Dual bounds via LP relaxations** 

We compute dual bounds using three types of LP relaxations which we will refer to as “Light”, “Medium” and “Heavy”. Light LP relaxations are given by _Fk_<sup>_S, F_</sup> _k_<sup>_T_,</sup><sup>_k_=1</sup><sup>_,_2whileMediumLP</sup> relaxations are defined as _Fk_<sup>_S∩F_</sup> _l_<sup>_T_,</sup><sup>_k, l_=1</sup><sup>_,_2.TheonlyHeavyLPrelaxationconsideredis</sup><sup>_F_</sup> 1<sup>_ST_</sup> from [12]. Duality gap and run time of each of these nine methods are reported for all the three sets of instances in Tables 3, 4 and 5. The best performing method is highlighted in bold for each instance. 

By construction, the method based on _F_ 2<sup>_S∩F_</sup> 2<sup>_T_givesthestrongestdualboundamongLight</sup> and Medium LP relaxations. It is interesting to observe that it also performs better than the Heavy LP relaxation _F_ 1<sup>_ST_</sup> in terms of both average duality gap and run time. In fact, there are only three instances in which _F_ 1<sup>_ST_</sup> is strictly better than all of the Light and Medium LP relaxations (these are instances 2009Q4, 2011H1 and 2011H2 from the Mining set). On the other hand, the Heavy LP relaxation _F_ 1<sup>_ST_</sup> takes significantly longer than lighter LP relaxations and runs into memory issues occasionally. For these instances, we report the best bound (and respective time) among all 

18

<!-- page 19 -->

the other methods (see numbers in parentheses in Tables 3 and 5), and use those figures in the averages. Finally, we point out the relative success of the Light LP relaxations, which typically take much shorter amount of time than their Medium LP counterparts with similar optimality gaps proven. This has motivated us to only focus on the MILP relaxations of the Light LP relaxations as discussed in the next section. We also note that a comparison of the best performing relaxations from the Light and Medium LP relaxations in terms of their average performances is provided later in Table 9. 

Table 3: Duality gaps for Mining instances via LP. Here, “Paper” is the relaxation used in [14], the paper that introduced these instances in the literature. 

||Pape|r [14]|_F_|<sup>_S_</sup><br>1|_F_<br>|<sup>_S_</sup><br>2|_F_|<sup>_T_</sup><br>1|_F_|<sup>_T_</sup><br>2|_F_<sup>_S_</sup><br>1|<sup>_∩FT_</sup><br>1|_F_<sup>_S_</sup><br>2|<sup>_∩FT_</sup><br>1|_F_<sup>_S_</sup><br>1|<sup>_∩FT_</sup><br>2|_F_<sup>_S_</sup><br>2|<sup>_∩FT_</sup><br>2|_F_|<sup>_ST_</sup><br>1|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|
|2009H2|37.00|0.05|7.13|0.53|4.06|1.12|4.58|1.23|4.58|9.28|4.27|5.13|**3.59**|5.89|4.27|7.16|**3.59**|6.64|4.02|1697.27|
|2009Q3|29.36|0.03|3.84|0.06|1.59|0.23|2.16|0.08|2.16|0.17|2.01|0.34|**1.45**|0.69|2.01|0.61|**1.45**|0.47|1.96|1.23|
|2009Q4|41.86|0.02|24.93|0.13|14.49|0.57|17.11|0.30|17.11|0.78|16.94|1.20|13.77|1.75|16.94|1.36|13.77|1.98|**10.84**|22.59|
|2010Y|26.01|0.25|10.37|5.16|8.58|10.99|8.91|33.62|8.91|61.63|8.87|101.08|**8.14**|86.91|8.87|141.66|**8.14**|92.30|(**8.14**)|86.91|
|2010H1|32.42|0.08|14.64|1.02|13.42|1.95|13.38|8.97|13.38|6.23|13.32|10.09|**12.77**|17.47|13.32|18.48|**12.77**|15.73|12.78|285.80|
|2010H2|14.83|0.09|3.94|0.81|1.84|2.09|2.45|3.27|2.45|5.34|2.45|10.60|**1.80**|16.55|2.45|15.61|**1.80**|14.89|2.26|480.52|
|2010Q1|19.74|0.03|4.35|0.20|3.90|0.75|4.31|0.55|4.31|0.66|4.14|2.03|**3.88**|1.81|4.14|2.50|**3.88**|2.36|3.94|13.33|
|2010Q2|35.38|0.03|21.41|0.11|18.59|0.61|18.58|0.27|18.58|0.61|18.55|1.28|**17.90**|1.39|18.55|1.38|**17.90**|0.98|18.26|5.66|
|2010Q3|20.33|0.02|3.84|0.09|1.54|4.05|2.56|0.13|2.56|0.39|2.56|0.61|**1.49**|0.94|2.56|1.11|**1.49**|0.98|2.23|4.20|
|2010Q4|28.62|0.05|11.43|0.12|9.95|0.36|9.43|0.58|9.43|0.94|9.14|1.00|**8.83**|1.37|9.14|1.48|**8.83**|1.56|8.75|47.97|
|2011Y|19.30|0.14|2.45|2.83|1.50|7.64|1.43|7.95|1.43|16.39|1.41|57.67|**1.25**|322.28|1.41|60.89|**1.25**|88.55|1.28|1161.44|
|2011H1|9.07|0.06|2.30|0.48|1.40|0.91|1.24|0.83|1.24|1.91|1.23|2.36|1.13|1.95|1.23|2.77|1.13|5.39|**1.10**|14.53|
|2011H2|22.21|0.06|2.17|0.77|1.43|1.56|1.37|1.53|1.37|2.38|1.34|7.75|1.26|10.12|1.34|12.62|1.26|21.31|**1.24**|172.06|
|2011Q1|10.51|0.02|1.78|0.04|1.03|0.15|0.83|0.11|0.83|0.34|0.82|0.52|**0.72**|0.53|0.82|0.47|**0.72**|0.77|**0.72**|1.16|
|2011Q2|4.04|0.02|3.19|0.05|2.29|0.16|2.53|0.12|2.53|0.40|2.53|0.34|**2.10**|0.45|2.53|0.63|**2.10**|0.98|2.24|3.75|
|2011Q3|10.04|0.00|0.39|0.02|0.07|0.03|0.15|0.03|0.15|0.06|0.15|0.14|**0.07**|0.08|0.15|0.11|**0.07**|0.14|0.15|0.25|
|2011Q4|16.09|0.02|1.01|0.06|0.57|0.10|0.99|0.09|0.99|0.30|0.90|0.53|**0.56**|0.73|0.90|0.63|**0.56**|0.97|0.83|3.08|
|2012Y|8.20|0.11|2.79|1.78|1.72|5.61|2.37|7.56|2.37|16.38|2.19|21.64|**1.57**|30.39|2.19|29.50|**1.57**|41.34|(**1.57**)|30.39|
|2012H1|4.99|0.08|3.35|1.27|2.20|2.50|3.00|2.34|3.00|5.17|2.77|10.77|**2.02**|16.66|2.77|13.19|**2.02**|28.83|(**2.02**)|16.66|
|2012H2|10.21|0.02|0.97|0.11|0.42|0.47|0.74|0.19|0.74|0.33|0.66|1.02|**0.42**|0.72|0.66|0.91|**0.42**|1.33|0.64|4.75|
|2012Q1|13.93|0.01|9.31|0.03|4.43|0.08|8.66|0.09|8.66|0.22|8.25|0.41|**4.16**|0.33|8.25|0.31|**4.16**|0.75|8.13|2.37|
|2012Q2|1.68|0.02|0.70|0.03|0.30|0.09|0.49|0.08|0.49|0.23|0.49|0.34|**0.21**|0.28|0.49|0.53|**0.21**|0.41|0.49|0.95|
|2012Q3|5.92|0.02|1.13|0.05|0.56|0.13|0.99|0.06|0.99|0.20|0.92|0.38|**0.56**|0.33|0.92|0.42|**0.56**|0.86|0.89|1.52|
|2012Q4|25.81|0.00|4.91|0.02|3.50|0.02|1.91|0.03|1.91|0.03|1.91|0.05|**1.91**|0.06|1.91|0.08|**1.91**|0.09|1.91|0.22|
|Ave.|18.65|0.05|5.93|0.66|4.14|1.76|4.59|2.92|4.59|5.43|4.49|9.89|**3.82**|21.65|4.49|13.10|**3.82**|13.73|4.02|169.11|



Table 4: Duality gaps for Literature instances via LP. 

||_F_<br>|<sup>_S_</sup><br>1<br>|_F_<br><br>|<sup>_S_</sup><br>2<br>|_F_<br>1<br>|<sup>_T_</sup><br><br>|_F_<br><br>|<sup>_T_</sup><br>2<br>|_F_<sup>_S_</sup><br>1 <sup>_∩_</sup><br>|<sup>_FT_</sup><br>1<br>|_F_<sup>_S_</sup><br>2 <sup>_∩_</sup><br>|<sup>_FT_</sup><br>1<br>|_F_<sup>_S_</sup><br>1 <sup>_∩_</sup><br>|<sup>_FT_</sup><br>2<br>|_F_<sup>_S_</sup><br>2 <sup>_∩_</sup><br>|<sup>_FT_</sup><br>2<br>|_F_<br>1<br>|<sup>_ST_</sup><br><br>|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|
|L1|1.01|0.00|**0.86**|0.00|1.01|0.00|1.01|0.00|1.01|0.02|**0.86**|0.00|1.01|0.00|**0.86**|0.00|1.01|0.00|
|L2|55.24|0.00|55.24|0.02|55.74|0.00|**52.83**|0.00|55.24|0.00|55.24|0.02|**52.83**|0.02|**52.83**|0.00|55.24|0.02|
|L3|**4.55**|0.00|**4.55**|0.00|**4.55**|0.00|**4.55**|0.00|**4.55**|0.00|**4.55**|0.02|**4.55**|0.00|**4.55**|0.00|**4.55**|0.03|
|L4|**2.45**|0.02|**2.45**|0.06|**2.45**|0.00|**2.45**|0.00|**2.45**|0.02|**2.45**|0.05|**2.45**|0.03|**2.45**|0.09|**2.45**|0.16|
|L5|10.80|0.02|10.80|0.00|11.26|0.00|**9.60**|0.02|10.80|0.02|10.80|0.02|**9.60**|0.02|**9.60**|0.03|10.80|0.03|
|L6|22.22|0.00|22.06|0.00|**20.37**|0.00|**20.37**|0.00|**20.37**|0.00|**20.37**|0.00|**20.37**|0.00|**20.37**|0.00|**20.37**|0.00|
|L12|**25.00**|0.02|**25.00**|0.00|**25.00**|0.00|**25.00**|0.00|**25.00**|0.00|**25.00**|0.00|**25.00**|0.00|**25.00**|0.00|**25.00**|0.00|
|L13|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|**66.67**|0.00|
|L14|16.67|0.00|16.67|0.00|16.67|0.00|**6.67**|0.00|16.67|0.00|16.67|0.00|**6.67**|0.00|**6.67**|0.00|16.67|0.00|
|L15|37.41|0.00|**25.88**|0.00|**25.88**|0.00|**25.88**|0.00|**25.88**|0.02|**25.88**|0.00|**25.88**|0.00|**25.88**|0.02|**25.88**|0.00|
|C2|**1.23**|0.03|**1.23**|0.02|**1.23**|0.03|**1.23**|0.03|**1.23**|0.08|**1.23**|0.08|**1.23**|0.09|**1.23**|0.06|**1.23**|0.33|
|D1|**1.06**|0.09|**1.06**|0.25|**1.06**|0.12|**1.06**|0.22|**1.06**|0.55|**1.06**|0.94|**1.06**|0.94|**1.06**|1.17|**1.06**|3.92|
|Ave.|20.36|0.01|19.37|0.03|19.32|0.01|18.11|0.02|19.24|0.06|19.23|0.09|18.11|0.09|**18.10**|0.11|19.24|0.37|



## **4.5 Dual bounds via MILP relaxations** 

Besides using the LP relaxations, we also compute dual bounds for all the instances using the MILP discretization relaxations _M_<sup>_S_</sup> _k_<sup>(</sup><sup>_H_) and</sup><sup>_MT_</sup> _k_<sup>(</sup><sup>_H_),</sup><sup>_k_= 1</sup><sup>_,_2</sup><sup>_,_3.Recall that</sup><sup>_M_</sup> 1<sup>_S_(</sup><sup>_H_) and</sup><sup>_MS_</sup> 2<sup>(</sup><sup>_H_)</sup> are obtained from discretizing the ratio variables _qj_<sup>_s_in(46),whereas</sup><sup>_M_</sup> 3<sup>_S_(</sup><sup>_H_)isobtainedfrom</sup> discretizing the newly introduced ratio variables _qij_ in (48). Similar interpretation holds for the terminal-based formulations. 

19

<!-- page 20 -->

Table 5: Duality gaps for Random instances via LP. 

||_F_|<sup>_S_</sup><br>1|_F_<br>|<sup>_S_</sup><br>2|_F_<br>|<sup>_T_</sup><br>1|_F_|<sup>_T_</sup><br>2|_F_<sup>_S_</sup><br>1|<sup>_∩FT_</sup><br>1|_F_<sup>_S_</sup><br>2 <sup>_∩_</sup>|<sup>_FT_</sup><br>1|_F_<sup>_S_</sup><br>1|<sup>_∩FT_</sup><br>2|_F_<sup>_S_</sup><br>2|<sup>_∩FT_</sup><br>2|_F_<sup>_S_</sup><br>1|<sup>_T_</sup><br>|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|
|F1|**3.79**|0.02|**3.79**|0.02|5.02|0.03|4.09|0.06|**3.79**|0.05|**3.79**|0.12|**3.79**|0.09|**3.79**|0.09|**3.79**|0.22|
|F2|4.81|0.39|4.60|1.02|5.15|0.41|4.50|0.89|4.30|1.27|4.29|3.43|**4.28**|3.06|**4.28**|5.98|4.29|13.70|
|F3|13.52|0.27|**13.19**|1.27|14.57|0.70|14.57|1.41|**13.19**|1.55|**13.19**|2.82|**13.19**|2.00|**13.19**|6.44|13.19|22.39|
|F4|**0.00**|0.14|**0.00**|2.48|**0.00**|1.03|**0.00**|1.72|**0.00**|1.31|**0.00**|4.80|**0.00**|3.37|**0.00**|6.25|**0.00**|6.61|
|F5|14.58|0.42|11.02|1.81|13.06|0.34|11.96|1.06|11.71|1.19|**10.97**|3.59|11.66|3.03|**10.97**|6.19|11.65|22.69|
|F6|10.69|0.31|10.03|1.73|12.25|0.27|10.45|1.17|10.15|3.19|9.92|8.11|9.97|6.56|**9.91**|12.42|9.94|60.92|
|F7|33.72|1.05|33.09|3.25|34.91|1.20|34.04|5.08|33.09|5.31|33.09|12.50|**33.05**|12.45|**33.05**|22.45|33.09|86.13|
|F8|17.15|0.58|**16.90**|1.77|17.46|0.53|17.06|1.81|**16.90**|4.22|**16.90**|8.47|**16.90**|7.89|**16.90**|14.05|**16.90**|22.58|
|F9|18.13|0.50|17.17|1.03|20.75|0.38|17.78|1.15|17.24|3.48|**17.15**|8.91|17.16|5.77|**17.15**|16.30|17.16|19.64|
|F10|7.84|0.31|**7.81**|1.30|8.08|0.61|7.86|1.41|**7.81**|2.66|**7.81**|7.27|**7.81**|4.25|**7.81**|9.17|**7.81**|12.98|
|F11|5.43|0.02|5.32|0.05|5.71|0.03|5.20|0.08|5.28|0.06|5.28|0.16|**5.19**|0.16|**5.19**|0.23|5.28|0.39|
|F12|4.57|0.14|4.54|0.30|5.14|0.19|4.78|0.34|4.48|1.06|4.48|1.69|**4.47**|1.64|**4.47**|2.31|4.48|8.73|
|F13|7.20|0.67|7.15|2.11|8.12|0.69|7.92|1.81|7.17|1.86|7.14|4.45|7.16|3.84|**7.13**|7.48|7.16|32.11|
|F14|**0.00**|0.08|**0.00**|0.48|**0.00**|0.30|**0.00**|0.80|**0.00**|0.95|**0.00**|2.00|**0.00**|2.02|**0.00**|1.75|**0.00**|3.83|
|F15|17.95|0.23|17.88|0.78|18.82|0.39|18.33|1.61|16.36|1.84|**16.33**|2.77|16.36|3.03|**16.33**|6.06|16.36|14.53|
|F16|4.64|0.06|4.29|0.09|4.41|0.05|4.31|0.11|4.28|0.28|**4.26**|0.42|4.28|0.38|**4.26**|0.64|4.27|2.31|
|F17|10.24|0.02|10.24|0.05|9.63|0.06|**9.62**|0.11|**9.62**|0.12|**9.62**|0.16|**9.62**|0.17|**9.62**|0.27|**9.62**|0.64|
|F18|**16.63**|0.09|**16.63**|0.34|**16.63**|0.19|**16.63**|0.56|**16.63**|0.80|**16.63**|0.73|**16.63**|1.08|**16.63**|2.53|**16.63**|1.87|
|F19|**1.06**|0.02|**1.06**|0.02|2.73|0.03|**1.06**|0.03|**1.06**|0.03|**1.06**|0.03|**1.06**|0.05|**1.06**|0.09|**1.06**|0.08|
|F20|12.74|0.11|12.11|0.16|13.38|0.14|12.28|0.31|11.52|0.91|11.48|0.88|11.50|1.00|**11.46**|1.34|11.52|2.63|
|F21|26.02|12.38|25.57|55.88|26.49|8.72|25.71|50.89|25.42|70.72|25.40|165.03|25.37|133.67|**25.36**|310.98|(**25.36**)|310.98|
|F22|22.64|0.23|22.17|0.55|23.43|0.34|22.61|0.66|21.91|1.42|**21.91**|3.19|**21.91**|2.86|**21.91**|4.34|**21.91**|10.83|
|F23|43.92|10.64|43.58|49.09|47.04|12.15|45.05|49.55|43.39|53.61|43.35|493.14|43.16|224.12|**43.13**|207.30|(**43.13**)|207.30|
|F24|11.19|0.22|11.19|0.50|11.19|1.02|**11.18**|2.23|11.19|2.23|11.19|5.81|**11.18**|7.45|**11.18**|11.38|11.19|5.44|
|Ave.|12.85|1.20|12.47|5.25|13.50|1.24|12.79|5.20|12.35|6.67|12.30|30.85|12.32|17.91|**12.28**|27.34|12.32|36.23|



In our experiments, we choose the discretization level _H_ = 3 for all the instances–meaning that the domain of each discretized variable is partitioned into 2<sup>3</sup> intervals of equal length. Since the solver can take long to close the MILP duality gap, we set time limit of 1800 _s_ for each instance. If the MILP is not solved within this time limit, the MILP dual bound is taken as dual bound for the corresponding instance. The results for all instances are reported in Tables 6, 7 and 8. The best performing method is highlighted in bold. 

For the Mining instances, _M_<sup>_S_</sup> 3<sup>(</sup><sup>_H_)isthebestperformingmethodfor19outofthe24instances</sup> (see Table 6). The average run time of _M_<sup>_S_</sup> 3<sup>(</sup><sup>_H_) is also one of the best.For the Literature instances,</sup> the terminal-based formulation works better. As we can see in Table 7, on average, _M_<sup>_T_</sup> 3<sup>(</sup><sup>_H_)closes</sup> almost twice more gap than the second best performing method. For the Random instances, _M_<sup>_S_</sup> 3<sup>(</sup><sup>_H_)isagainthebestperformingmethod.Onaverage,</sup><sup>_MS_</sup> 3<sup>(</sup><sup>_H_)yieldsthebestgapandthe</sup> best run time (see Table 8). However, there are instances in which _M_<sup>_T_</sup> 3<sup>(</sup><sup>_H_)performssignificantly</sup> better, for example, instances F10 and F11. Thus, it is difficult to advise a single method in this case. 

In Table 9, we compare the performances of the average best LP and MILP methods on each instance set. As expected, the average run time of each MILP method was much higher than its LP counterpart. On the other hand, MILP methods can close significantly more gap than the LP ones. The performance discrepancy is more evident in the Literature instances due to their relatively small sizes. Another interesting observation is that the winning Light LP method seems to suggest which MILP method will perform better. For instance, the source-based MILP relaxations perform better for the Mining and Random instances, as correctly predicted by the better performance of the source-based light LP relaxations. This situation is reversed for the Literature instances as the terminal-based light LP and MILP relaxations seem to provide stronger relaxations consistently. 

# **5 Conclusion** 

We propose new convex relaxations for QCQPs derived from its rank-based formulation (2)–(5). Specifically, we study the convex hull of sets defined by a rank-1 constraint intersected with some 

20

<!-- page 21 -->

Table 6: Duality gaps via discretization for Mining instances. 

||_M_|<sup>_S_</sup><br>1 <sup>(</sup><sup>_H_)</sup>|_M_|<sup>_S_</sup><br>2 <sup>(</sup><sup>_H_)</sup>|_M_|<sup>_S_</sup><br>3 <sup>(</sup><sup>_H_)</sup>|_M_|<sup>_T_</sup><br>1 <sup>(</sup><sup>_H_)</sup>|_M_|<sup>_T_</sup><br>2 <sup>(</sup><sup>_H_)</sup>|_M_|<sup>_T_</sup><br>3 <sup>(</sup><sup>_H_)</sup>|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|
|2009H2|3.64|1800.17|2.69|1800.18|**1.61**|1800.09|2.08|1800.37|2.08|1800.27|2.65|1800.14|
|2009Q3|0.80|23.67|0.54|16.45|**0.20**|10.64|0.21|12.56|0.22|18.12|0.53|8.56|
|2009Q4|8.82|1800.05|8.41|1800.05|**3.45**|1558.98|4.93|1800.06|4.74|1800.06|4.69|1800.02|
|2010Y|9.13|1800.27|8.27|1801.63|**8.09**|1800.63|8.06|1800.33|8.24|1800.25|8.44|1800.14|
|2010H1|13.31|1800.07|11.71|1800.15|**6.92**|1800.23|9.05|1800.09|8.55|1800.23|8.41|1800.09|
|2010H2|1.22|1800.11|**0.84**|1800.11|1.03|1800.33|1.00|1800.19|0.93|1800.11|2.19|1800.05|
|2010Q1|2.89|232.87|2.75|379.08|**1.64**|134.11|2.25|665.41|2.25|1279.26|2.32|199.84|
|2010Q2|12.37|1028.67|11.64|1594.03|**2.95**|232.52|4.89|1800.03|4.85|1800.05|4.23|422.70|
|2010Q3|0.94|39.75|0.70|40.09|**0.38**|14.31|0.70|33.23|0.70|37.08|0.80|48.44|
|2010Q4|6.38|132.55|5.28|160.81|**1.97**|772.50|3.84|231.61|3.84|239.50|4.95|701.95|
|2011Y|1.56|1800.09|1.28|1800.19|1.20|1800.11|1.17|1800.16|**1.13**|1800.20|1.28|1800.84|
|2011H1|0.64|1800.09|0.54|1800.08|**0.18**|871.16|0.41|1800.05|0.58|1800.14|0.31|287.62|
|2011H2|1.37|1800.06|1.26|1800.09|**0.37**|1800.09|1.07|1800.09|1.05|1800.12|0.66|1800.05|
|2011Q1|0.31|18.62|0.26|36.94|**0.12**|57.71|0.22|20.05|0.22|24.11|0.22|29.84|
|2011Q2|1.08|90.28|1.01|38.64|**0.49**|36.70|0.89|62.84|0.89|111.09|0.69|58.31|
|2011Q3|0.05|0.66|0.03|0.77|**0.01**|1.13|0.04|1.33|0.04|1.81|0.06|0.83|
|2011Q4|0.18|26.39|0.15|31.48|**0.10**|8.00|0.24|45.20|0.24|39.56|0.17|49.69|
|2012Y|1.85|1800.06|1.43|1800.09|**1.20**|1802.70|1.37|1800.08|1.37|1800.06|1.95|1800.13|
|2012H1|2.22|1800.03|1.72|1800.08|1.34|1800.04|**1.14**|1800.06|1.39|1800.08|2.48|1800.11|
|2012H2|0.19|39.77|0.15|52.55|**0.07**|52.66|0.18|55.59|0.18|60.58|0.19|72.69|
|2012Q1|3.35|22.00|2.15|10.64|**0.91**|11.08|1.32|9.00|1.32|23.47|1.78|23.52|
|2012Q2|0.16|12.02|0.12|10.39|0.12|3.97|0.16|18.55|0.16|19.77|**0.11**|22.23|
|2012Q3|0.29|19.80|0.23|28.28|**0.07**|28.56|0.18|20.72|0.18|48.72|0.21|33.38|
|2012Q4|1.77|4.73|1.65|4.16|0.70|1.03|0.44|2.31|0.44|2.22|**0.33**|8.56|
|Ave.|3.10|820.53|2.70|850.29|**1.46**|758.30|1.91|874.16|1.90|904.45|2.07|757.07|



21

<!-- page 22 -->

Table 7: Duality gaps via discretization for Literature instances. 

||_M_<br>|<sup>_S_</sup><br>1 <sup>(</sup><sup>_H_)</sup><br>|_M_<br>|<sup>_S_</sup><br>2 <sup>(</sup><sup>_H_)</sup><br>|_M_<br><br>|<sup>_S_</sup><br>3 <sup>(</sup><sup>_H_)</sup><br>|_M_<br><br>|<sup>_T_</sup><br>1 <sup>(</sup><sup>_H_)</sup><br>|_M_<br><br>|<sup>_T_</sup><br>2 <sup>(</sup><sup>_H_)</sup><br>|_M_<br>|<sup>_T_</sup><br>3 <sup>(</sup><sup>_H_)</sup><br>|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|
|L1|0.33|0.03|0.33|0.05|**0.26**|0.05|0.36|0.05|0.36|0.05|0.59|0.03|
|L2|2.96|1.12|2.96|1.70|15.66|1.38|2.70|0.20|2.70|0.09|**1.55**|0.28|
|L3|2.96|0.50|2.96|0.86|3.58|0.37|1.97|0.08|1.97|0.09|**1.55**|0.17|
|L4|1.96|16.64|1.96|19.78|2.45|1.36|0.47|0.49|0.47|0.28|**0.26**|2.14|
|L5|2.88|1.17|2.88|1.58|4.19|12.78|0.96|0.81|0.96|0.68|**0.05**|0.14|
|L6|**0.00**|0.14|**0.00**|0.17|**0.00**|0.11|**0.00**|0.04|**0.00**|0.02|**0.00**|0.06|
|L12|**0.00**|0.09|**0.00**|0.11|**0.00**|0.12|**0.00**|0.02|**0.00**|0.02|**0.00**|0.03|
|L13|**0.00**|0.08|**0.00**|0.13|**0.00**|0.20|**0.00**|0.02|**0.00**|0.03|**0.00**|0.03|
|L14|**0.00**|0.10|**0.00**|0.11|4.76|0.17|1.91|0.02|1.91|0.04|**0.00**|0.03|
|L15|0.77|0.14|**0.68**|0.12|1.20|0.08|1.20|0.03|1.20|0.06|**0.68**|0.09|
|C2|0.14|0.64|0.14|0.72|**0.10**|0.59|**0.10**|0.55|**0.10**|0.69|0.14|0.47|
|D1|1.06|1800.03|1.06|1800.00|1.04|1800.02|**1.02**|1800.02|1.03|1800.03|1.04|1800.02|
|Ave.|1.09|151.72|1.08|152.11|2.77|151.44|0.89|150.19|0.89|150.17|**0.49**|150.29|



Table 8: Duality gaps via discretization for Random instances. 

||_M_|<sup>_S_</sup><br>1 <sup>(</sup><sup>_H_)</sup>|_M_<br>|<sup>_S_</sup><br>2 <sup>(</sup><sup>_H_)</sup>|_M_<br>3|<sup>_S_</sup><br> <sup>(</sup><sup>_H_)</sup>|_M_|<sup>_T_</sup><br>1 <sup>(</sup><sup>_H_)</sup>|_M_<br>|<sup>_T_</sup><br>2 <sup>(</sup><sup>_H_)</sup>|_M_<br>|<sup>_T_</sup><br>3 <sup>(</sup><sup>_H_)</sup>|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Inst|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|Gap|Time|
|F1|**2.04**|7.06|**2.04**|9.52|2.30|4.14|2.30|6.31|2.30|4.13|2.26|10.23|
|F2|3.01|1800.03|2.99|1800.02|**2.39**|1800.08|2.63|1800.08|2.59|1800.08|2.63|1800.03|
|F3|3.42|1800.05|4.36|1800.05|**2.01**|526.69|7.50|1800.05|8.88|1800.03|5.42|1800.09|
|F4|**0.00**|2.44|**0.00**|3.19|**0.00**|3.91|**0.00**|3.20|**0.00**|3.78|**0.00**|4.02|
|F5|7.26|1800.06|7.90|1800.03|6.52|1800.03|6.78|1800.06|7.55|1800.05|**6.27**|1800.06|
|F6|8.25|1800.02|8.38|1800.03|**8.12**|1800.05|9.11|1800.05|8.29|1800.05|8.19|1800.06|
|F7|24.44|1800.05|25.67|1800.06|25.96|1800.05|24.79|1800.06|26.83|1800.04|**22.87**|1800.08|
|F8|10.40|1800.06|10.81|1800.05|9.53|1800.05|**7.66**|1800.08|8.91|1800.06|10.55|1800.03|
|F9|8.09|1800.06|8.29|1800.06|6.78|1800.05|8.25|1800.06|7.88|1800.06|**6.37**|1800.12|
|F10|3.08|1800.14|3.65|1800.14|4.23|726.17|4.69|764.77|4.69|653.10|**2.47**|1110.62|
|F11|1.25|23.02|1.25|26.14|1.30|63.05|1.47|57.05|1.47|71.55|**0.84**|9.50|
|F12|1.75|1800.05|1.62|1800.07|**1.11**|431.17|1.57|1800.14|1.61|1800.12|1.49|1800.16|
|F13|4.54|1800.05|4.22|1800.05|**1.67**|1751.19|3.81|1800.10|3.79|1800.06|4.40|1800.05|
|F14|**0.00**|1.09|**0.00**|0.69|**0.00**|0.88|**0.00**|1.33|**0.00**|2.36|**0.00**|3.08|
|F15|13.15|1800.03|12.73|1800.03|**12.22**|1800.03|12.97|1800.03|13.52|1800.05|12.43|1800.05|
|F16|1.37|240.83|1.35|347.73|1.16|161.31|1.15|573.34|**1.09**|1460.55|1.48|39.92|
|F17|1.94|10.59|1.94|19.34|**1.82**|6.59|1.83|6.95|1.83|10.22|2.50|10.50|
|F18|1.79|61.87|1.79|42.75|**1.16**|36.03|1.17|21.73|1.17|27.42|2.64|16.83|
|F19|**0.00**|0.75|**0.00**|0.56|**0.00**|0.38|**0.00**|0.39|**0.00**|0.39|**0.00**|0.44|
|F20|3.47|1800.11|3.50|1800.05|2.49|535.50|2.29|631.09|2.29|1337.64|**2.23**|308.12|
|F21|26.01|1800.05|**25.46**|1800.08|25.55|1800.06|26.20|1800.05|25.69|1800.09|25.46|1800.11|
|F22|10.40|1800.03|11.68|1800.03|11.11|1800.05|12.60|1800.04|12.95|1800.08|7.26|1800.13|
|F23|43.65|1800.06|**43.58**|1800.11|**43.58**|1800.09|46.52|1800.05|45.03|1800.09|44.69|1800.09|
|F24|5.96|46.45|5.96|39.28|**5.88**|12.58|5.99|12.37|5.99|28.78|5.92|20.03|
|Ave.|7.72|1141.46|7.88|1145.42|**7.37**|927.50|7.97|1061.64|8.10|1125.03|7.43|1038.93|



linear side constraints (6). For several choices of linear side constraints, we show that this convex hull is polyhedral or SOCr, and provide compact formulations for the polyhedral cases. We also show that in all these cases, a linear objective can be optimized over these sets in polynomial time. 

On the application side, we propose rank-1 based formulations for the pooling problem. The new formulations combined with our convexification results allow us to derive new convex relaxations for the pooling problem, which we show to generalize, for example, the well-known _pq_ -relaxation. 

22

<!-- page 23 -->

Table 9: Best average duality gap for each set of instances. Here, “Method” is the method that yields the best average duality gap. 

|||Light L|P||LP|||MILP||
|---|---|---|---|---|---|---|---|---|---|
|Instance Set|Gap|Time|Method|Gap|Time|Method|Gap|Time|Method|
|Mining<br>Literature|4.14<br>18.11|1.76<br>0.02|_F_<sup>_S_</sup><br>2<br>_F_<sup>_T_</sup><br>2<br>|3.82<br>18.10|13.73<br>0.11|_F_<sup>_S_</sup><br>2 <sup>_∩FT_</sup><br>2<br>_F_<sup>_S_</sup><br>2 <sup>_∩FT_</sup><br>2<br>|1.46<br>0.49|758.30<br>150.29|_M_<sup>_S_</sup><br>3 <sup>(</sup><sup>_H_)</sup><br>_M_<sup>_T_</sup><br>3 <sup>(</sup><sup>_H_)</sup><br>|
|Random|12.47|5.25|_F_<sup>_S_</sup><br>2|12.28|27.34|_F_<sup>_S_</sup><br>2 <sup>_∩FT_</sup><br>2|7.37|927.50|_M_<sup>_S_</sup><br>3 <sup>(</sup><sup>_H_)</sup>|



Studying the pooling problem via rank-based formulations not only allows us to recover previous relaxations from the literature, but also leads us to improve/strengthen them in a systematic way. In addition, inspired by our newly proposed formulation and our convexification results, we propose several MILP restriction and relaxation discretizations to the pooling problem. 

Finally, we report extensive computational experiments on three sets of generalized pooling problem instances, two from the literature and one introduced in this paper. The new set of pooling problem instances being introduced here was randomly generated and are relatively harder to solve than all the previously available instances in the literature, therefore, it may serve as a new benchmark for new methodologies. Our computational results show that our technique consistently outperforms, on average, the previous methods from the literature in deriving dual bounds for pooling problem instances. 

# **A Omitted proofs** 

## **A.1 Proof of Part (iii) of Proposition 2** 

**Proposition 6.** conv � _U_ (<sup>row</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u_)</sup> � _is described by the inequalities (18), (19), (20), and (21)._ 

_Proof._ We will use Fourier-Motzkin elimination to obtain the convex hull in the original space. Now, we will project the _t_ variables in the order _tn_ 2, _tn_ 2 _−_ 1, _tn_ 2 _−_ 2, . . . , _t_ 1. 

We claim that after projecting out variables _tn_ 2 _, . . . , tn_ 2 _−j_ , the resulting system of the inequalities is: 



**Base case:** After projecting out _tn_ 2, we obtain the system: 





23

<!-- page 24 -->

Note that (69) and (70) imply (68). Therefore the above can be written as: 

proving the base case. 

**Induction step:** After projecting _tn_ 2, _. . ._ , _tn_ 2 _−j_ , by the induction hypothesis we have the following system: 



Note that a constraint of the form: 



24

<!-- page 25 -->

where ( _T_ 1 _, T_ 2 _. . . Tn_ 1) _∈Pn_ 1( _{n_ 2 _− j, . . . , n_ 2 _}_ ) and ( _T_ 1<sup>_′, T_</sup> 2<sup>_′, . . . T_</sup> _|I|_<sup>_′_)</sup><sup>_∈P|I|_(</sup><sup>_{n_2</sup><sup>_−j, . . . , n_2</sup><sup>_}_) is implied</sup> by constraints of the form _ui_ 2 _Wi_ 1 _k ≥ li_ 1 _Wi_ 2 _k∀i_ 2 _∈_ [ _n_ 1] _, i_ 1 _∈I, k ∈{n_ 2 _− j, . . . , n_ 2 _}._ Thus, after projecting _tn_ 2 _−_ ( _j_ +1), we obtain: 



It is straightforward now to see that after all _t_ variables are projected, we obtain the result. **Proposition 7.** _The inequalities in (18) can be separated in polynomial-time._ 

_Proof._ For a given matrix _W_<sup>ˆ</sup> , let us define an index _j_ row for each index _j ∈_ [ _n_ 2] as 



Here, we are breaking ties arbitrarily using the smallest index, when necessary. Then, we define a partition _T_ 1<sup>_∗, . . . , T_</sup> _n_<sup>_∗_</sup> 1<sup>oftheset[</sup><sup>_n_2]as</sup> 



Let 



If _θ >_ 1, then a violated inequality is discovered. Otherwise, we conclude that _W_<sup>ˆ</sup> satisfies all the inequalities in (18) (by construction, the partition _T_ 1<sup>_∗, . . . , T_</sup> _n_<sup>_∗_</sup> 1<sup>correspondstotheinequality</sup> with the largest deviation, if one exists). Finally, we note that the complexity of this separation routine is _O_ ( _n_ 1 _n_ 2) since we need to find the maximum of _n_ 1 numbers _n_ 2 times to construct this partition. 

**Proposition 8.** _The inequalities in (19) can be separated in polynomial-time._ 

_Proof._ The proof is similar to the proof of Proposition 7. 

**A.2 Proof of Part (ii) Proposition 3** 

**Proposition 9.** conv � _U_ (<sup>row+</sup> _n_ 1 _,n_ 2)<sup>(</sup><sup>_l, u, L, U_)</sup> � _is described by the inequalities (31), (32), (20), and (21)._ 

25

<!-- page 26 -->

_Proof._ We will use Fourier-Motzkin elimination to obtain the convex hull in the original space. Now, we will project the _t_ variables in the order _tn_ 2, _tn_ 2 _−_ 1, _tn_ 2 _−_ 2, . . . , _t_ 1. 

We claim that after projecting out variables _tn_ 2 _, . . . , tn_ 2 _−j_ , the resulting system of the inequalities is: 



**Base case:** After projecting out _tn_ 2, we obtain the system: 



Note that (73) and (74) imply (72). Therefore the above can be written as: 



26

<!-- page 27 -->

proving the base case. 

**Induction step:** After projecting _tn_ 2, _. . ._ , _tn_ 2 _−j_ , by the induction hypothesis we have the following system: 



Note that a constraint of the form: 



where ( _T_ 0 _, T_ 1 _. . . Tn_ 1) _∈Pn_ 1( _{n_ 2 _− j, . . . , n_ 2 _}_ ) and ( _T_ 0<sup>_′, T_</sup> 1<sup>_′, . . . T_</sup> _|I|_<sup>_′_)</sup><sup>_∈P|I|_(</sup><sup>_{n_2</sup><sup>_−j, . . . , n_2</sup><sup>_}_) is implied</sup> by constraints of the form _ui_ 2 _Wi_ 1 _k ≥ li_ 1 _Wi_ 2 _k∀i_ 2 _∈_ [ _n_ 1] _, i_ 1 _∈I, k ∈{n_ 2 _− j, . . . , n_ 2 _}_ , and the fact that _L ≤ U_ . Thus, after projecting _tn_ 2 _−_ ( _j_ +1), we obtain: 



27

<!-- page 28 -->

It is straightforward now to see that after all _t_ variables are projected, we obtain the result. 

**Proposition 10.** _The inequalities in (31) can be separated in polynomial-time._ 

_Proof._ For a given matrix _W_<sup>ˆ</sup> , let us define an index _j_ row+ for each index _j ∈{_ 1 _, . . . , n_ 2 _}_ as 



where _j_ row is defined according to (71). 



Let 



If _θ >_ 1, then a violated inequality is discovered. Otherwise, we conclude that _W_<sup>ˆ</sup> satisfies all the inequalities in (31) (by construction, the partition _T_ 0<sup>_∗, T_</sup> 1<sup>_∗, . . . , T_</sup> _m_<sup>_∗_corresponds to the inequality</sup> with the largest deviation, if one exists). Finally, we note that the complexity of this separation routine is again _O_ ( _n_ 1 _n_ 2). 

**Proposition 11.** _The inequalities in (32) can be separated in polynomial-time._ 

_Proof._ The proof is similar to the proof of Proposition 10. 

## **A.3 Proof of Theorem 4** 

The proof of SOC-representability follows due to [47] as the convex hull of a set described by the quadratic constraint _W_ 11 _W_ 22 = _W_ 21 _W_ 12 and bound constraints is SOCr. 

We next present an example where the convex hull of _U_ (2<sup>row</sup> _,_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_∩U_</sup> (2<sup>col</sup> _,_ 2)<sup>(</sup><sup>_l, u_)isnotpolyhedral.</sup> 

**Proposition 12.** _A point of the form:_ 



_for a ∈_ [0 _,_ 1) _is an extreme point of the set U_ (2<sup>row</sup> _,_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_∩U_</sup> (2<sup>col</sup> _,_ 2)<sup>(</sup><sup>_l, u_)</sup><sup>_wherel_= (0</sup><sup>_,_1)</sup><sup>_andu_= (1</sup><sup>_,_1)</sup><sup>_._</sup> 

28

<!-- page 29 -->

_Proof._ Clearly the point is feasible. Also if it is not extreme, then it should be possible to write _a_<sup>2</sup> _<u>i</u>_ ( _a,_ 1<sup>_<u>a</u>_</sup> _−_<sup>2</sup> _a_<sup>)</sup><sup>_∈_R2asaconvexcombinationofpointsoftheform(</sup><sup>_ai,_</sup> 1 _−ai_<sup>)</sup><sup>_∈_R2)with</sup><sup>_ai∈_[0</sup><sup>_,_1)</sup><sup>_\ {a}_.</sup> However, since _f_ ( _u_ ) = 1 _<u>u−</u>_<sup>2</sup> _u_<sup>isastrictlyconvexfunction,thisisnotpossible(thisisbecause,for</sup> example, _f_ ( _u_ ) _>_ 1 _<u>a−</u>_<sup>2</sup> _a_<sup>+</sup> � (1 _−_ <u>1</u> _a_ )<sup>2</sup><sup>_−_1</sup> � ( _u − a_ ) for all _u̸_ = _a_ , while _f_ ( _u_ ) = 1 _<u>a−</u>_<sup>2</sup> _a_<sup>+</sup> � (1 _−_ <u>1</u> _a_ )<sup>2</sup><sup>_−_1</sup> � ( _u − a_ ) for _u_ = _a_ ). 

# **B Instance description** 

In Tables 10, 11 and 12, _AIL_ denotes the subset of arcs _A ∩_ ( _I × L_ ). The sets _ALL, ALJ_ and _AIJ_ are defined analogously. The column _Avg. Size x_<sup>_s_</sup> (resp. _Avg. Size x_<sup>_t_</sup> ) displays the average size, over all pools _i ∈ L_ , of the variable matrices [ _x_<sup>_s_</sup> _ij_<sup>](</sup><sup>_s,j_)(resp.[</sup><sup>_xt_</sup> _ij_<sup>](</sup><sup>_i,t_))foreachinstance.</sup> 

Table 10: Mining instances description. 

|Inst||_|I_|_|_|_|L|_||_|J|_|_|A|_|_|AIL|_|_|ALL|_|_|ALJ|_|_|AIJ|_|_|K|_|_|x_<sup>_s_</sup>_|_|Avg. S|ize _x_<sup>_s_</sup>|_|q_<sup>_s_</sup>_|_|_|x_<sup>_t_</sup>_|_|Avg. Size _x_<sup>_t_</sup>|_|q_<sup>_t_</sup>_|_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|2009H2||7|3|73||50|244|73|71|100|0|4|3205|(18.75,|2.34)|1369|3718|(1.97, 26.15)|1909|
|2009Q3||3|1|31||22|104|31|29|44|0|4|594|(8.26,|2.35)|256|694|(1.94, 11.90)|369|
|2009Q4||3|8|38||27|128|38|36|54|0|4|905|(10.00,|2.37)|380|1072|(1.95, 14.82)|563|
|2010Y|1|7|0|170||123|584|170|168|246|0|4|18038|(43.05,|2.44)|7319|21532|(1.99, 64.05)|10889|
|2010H1||8|6|86||64|298|86|84|128|0|4|4785|(22.05,|2.47)|1896|5822|(1.98, 34.59)|2975|
|2010H2||8|4|84||59|284|84|82|118|0|4|4540|(21.51,|2.38)|1807|5516|(1.98, 33.54)|2817|
|2010Q1||3|9|39||29|134|39|37|58|0|4|1068|(10.26,|2.44)|400|1356|(1.95, 18.13)|707|
|2010Q2||4|3|43||31|146|43|41|62|0|4|1196|(11.30,|2.40)|486|1444|(1.95, 17.51)|753|
|2010Q3||3|9|39||25|126|39|37|50|0|4|914|(10.26,|2.23)|400|1056|(1.95, 14.18)|553|
|2010Q4||4|3|43||32|148|43|41|64|0|4|1264|(11.26,|2.44)|484|1582|(1.95, 19.14)|823|
|2011Y|1|2|1|121||95|430|121|119|190|0|4|9706|(30.75,|2.55)|3721|12022|(1.98, 50.46)|6106|
|2011H1||6|7|67||50|232|67|65|100|0|4|2811|(17.25,|2.46)|1156|3344|(1.97, 25.70)|1722|
|2011H2||5|3|53||43|190|53|51|86|0|4|1993|(13.75,|2.58)|729|2548|(1.96, 24.85)|1317|
|2011Q1||3|5|35||27|122|35|33|54|0|4|784|(9.26,|2.49)|324|936|(1.94, 14.14)|495|
|2011Q2||3|0|30||22|102|30|28|44|0|4|585|(8.03,|2.40)|241|704|(1.93, 12.47)|374|
|2011Q3||1|9|19||15|66|19|17|30|0|4|260|(5.26,|2.47)|100|328|(1.89, 9.42)|179|
|2011Q4||2|8|28||23|100|28|26|46|0|4|566|(7.50,|2.57)|210|722|(1.93, 13.71)|384|
|2012Y|1|0|7|107||79|370|107|105|158|0|4|7394|(27.31,|2.46)|2922|9000|(1.98, 42.79)|4579|
|2012H1||6|5|65||46|220|65|63|92|0|4|2719|(16.85,|2.38)|1095|3286|(1.97, 25.98)|1689|
|2012H2||4|1|41||32|144|41|39|64|0|4|1092|(10.76,|2.51)|441|1320|(1.95, 16.88)|692|
|2012Q1||2|6|26||17|84|26|24|34|0|4|412|(7.00,|2.23)|182|478|(1.92, 9.85)|256|
|2012Q2||3|3|33||23|110|33|31|46|0|4|684|(8.76,|2.33)|289|810|(1.94, 12.97)|428|
|2012Q3||2|7|27||23|98|27|25|46|0|4|532|(7.26,|2.63)|196|680|(1.93, 13.44)|363|
|2012Q4||1|6|16||10|50|16<br>Ta|14<br>ble 11:|20<br> Liter|0<br>ature|4<br>insta|160<br>nces|(4.50, <br>descrip|2.13)<br>tion.|72|188|(1.88, 6.50)|104|
|Inst<br>_|_|_I|_||_|L_|_|_|_|J_|_|_<br>_|_|_A|_<br>_|_|_AIL|_|_|ALL|_|_|ALJ|_|_|AIJ_|_|_<br>_|K|_|_|x_<sup>_s_</sup>_|_|Avg.|Size _x_|<sup>_s_</sup><br>_|q_<sup>_s_</sup>_|_|_|x_<sup>_t_</sup>_|_|Avg. Size _x_<sup>_t_</sup>|_|q_<sup>_t_</sup>_|_|
|L1|3||2||3||9|3|1|3|2|1|10|(2.50|, 2.00)|5|10|(2.00, 2.50)|5|
|L2|5||2||4||15|5|2|8|0|4|50|(5.00|, 5.00)|10|28|(3.50, 4.00)|8|
|L3|5||2||4||15|5|2|8|0|6|50|(5.00|, 5.00)|10|28|(3.50, 4.00)|8|
|L4|8||3||4||26|8|6|12|0|6|144|(8.00|, 6.00)|24|56|(4.67, 4.00)|12|
|L5|8||2||5||20|8|2|10|0|4|96|(8.00|, 6.00)|16|50|(5.00, 5.00)|10|
|L6|4||2||2||10|4|2|4|0|1|24|(4.00|, 3.00)|8|12|(3.00, 2.00)|4|
|L12|3||2||2||9|3|2|4|0|1|18|(3.00|, 3.00)|6|10|(2.50, 2.00)|4|
|L13|3||2||2||9|3|2|4|0|1|18|(3.00|, 3.00)|6|10|(2.50, 2.00)|4|
|L14|3||2||2||9|3|2|4|0|1|18|(3.00|, 3.00)|6|10|(2.50, 2.00)|4|
|L15|3||2||3||18|6|2|6|4|8|24|(3.00|, 4.00)|6|24|(4.00, 3.00)|6|
|C2|8||6||6||71|29|9|20|13|4|194|(6.83|, 4.83)|41|203|(6.33, 5.50)|33|
|D1<br>|12||1|0|8|1|14|46|21|32|15|5|467|(9.10|, 5.30)|91|459|(6.70, 7.00)|70|



29

<!-- page 30 -->

Table 12: Random instances description. 

|Inst|_|I|_|_|L|_|_|J|_|_|A|_|_|AIL|_|_|ALL|_|_|ALJ|_|_|AIJ|_|_|K|_|_|x_<sup>_s_</sup>_|_|Avg. S|ize _x_<sup>_s_</sup><br>_|q_<sup>_s_</sup>_|_|_|x_<sup>_t_</sup>_|_|Avg. size _x_<sup>_t_</sup>|_|q_<sup>_t_</sup>_|_|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|F1|10|10|10|84|40|12|32|0|5|241|(5.60,|4.40)<br>56|293|(5.20, 6.20)|62|
|F2|15|15|15|191|75|35|81|0|3|1030|(10.33,|7.73)<br>155|996|(7.33, 9.87)|148|
|F3|15|15|15|177|72|34|71|0|5|1150|(11.40,|7.00)<br>171|1268|(7.07, 12.27)|184|
|F4|15|15|15|187|83|31|73|0|10|1319|(13.07,|6.93)<br>196|1170|(7.60, 10.67)|160|
|F5|20|15|15|183|91|28|64|0|5|1104|(13.27,|6.13)<br>199|999|(7.93, 8.73)|131|
|F6|25|15|20|181|71|29|81|0|3|1613|(13.73,|7.33)<br>206|1540|(6.67, 16.73)|251|
|F7|20|15|25|219|82|34|103|0|8|1926|(14.53,|9.13)<br>218|1934|(7.73, 18.20)|273|
|F8|25|15|25|206|90|31|85|0|8|1617|(14.73,|7.73)<br>221|1543|(8.07, 13.33)|200|
|F9|30|10|25|179|94|12|73|0|10|1292|(16.30,|8.50)<br>163|1181|(10.60, 12.20)|122|
|F10|25|15|30|360|72|19|111|158|8|1155|(10.40,|8.67)<br>156|1013|(6.07, 12.73)|191|
|F11|10|10|10|103|32|15|26|30|5|230|(6.20,|4.10)<br>62|220|(4.70, 5.20)|52|
|F12|15|15|15|194|60|26|55|53|3|697|(8.80,|5.40)<br>132|839|(5.73, 10.60)|159|
|F13|15|15|15|247|71|32|75|69|5|1196|(11.80,|7.13)<br>177|1048|(6.87, 10.40)|156|
|F14|15|15|15|220|61|29|69|61|10|841|(9.47,|6.53)<br>142|835|(6.00, 10.33)|155|
|F15|20|15|15|244|80|33|59|72|5|1147|(13.47,|6.13)<br>202|1066|(7.53, 10.13)|152|
|F16|25|15|20|188|59|9|45|75|3|445|(7.60,|3.60)<br>114|402|(4.53, 5.33)|80|
|F17|20|15|25|167|40|15|39|73|8|313|(6.20,|3.60)<br>93|343|(3.67, 6.27)|94|
|F18|25|15|25|201|47|17|61|76|8|609|(8.27,|5.20)<br>124|557|(4.27, 9.27)|139|
|F19|30|10|25|186|41|3|33|109|10|223|(6.10,|3.60)<br>61|212|(4.40, 4.50)|45|
|F20|30|20|25|220|58|24|59|79|5|509|(7.65,|4.15)<br>153|490|(4.10, 6.85)|137|
|F21|30|35|25|566|241|117|208|0|5|7618|(24.31,|9.29)<br>851|6787|(10.23, 19.77)|692|
|F22|35|15|40|347|66|12|85|184|8|786|(8.33,|6.47)<br>125|781|(5.20, 9.53)|143|
|F23|35|40|35|536|215|119|202|0|5|6634|(21.93,|8.03)<br>877|6274|(8.35, 20.93)|837|
|F24|25|15|30|355|78|26|78|173|8|1338|(13.87,|6.93)<br>208|1330|(6.93, 13.93)|209|



# **Acknowledgments** 

This work was supported by NSF CMMI [grant number 1562578]; and the CNPq-Brazil [grant number 248941/2013-5]. 

# **References** 

- [1] Warren Adams, Akshay Gupte, and Yibo Xu. Error bounds for monomial convexification in polynomial optimization. _Mathematical Programming_ , Mar 2018. 

- [2] Nilanjan Adhya, Mohit Tawarmalani, and Nikolaos V. Sahinidis. A Lagrangian approach to the pooling problem. _Industrial & Engineering Chemistry Research_ , 38(5):1956–1972, 1999. 

- [3] Amir Ali Ahmadi and Anirudha Majumdar. DSOS and SDSOS optimization: LP and SOCPbased alternatives to sum of squares optimization. In _Information Sciences and Systems (CISS), 2014 48th Annual Conference on_ , pages 1–5. IEEE, 2014. 

- [4] Faiz A. Al-Khayyal and James E. Falk. Jointly constrained biconvex programming. _Mathematics of Operations Research_ , 8(2):273–286, 1983. 

- [5] Mohammed Alfaki and Dag Haugland. A multi-commodity flow formulation for the generalized pooling problem. _Journal of Global Optimization_ , 56(3):917–937, 2013. 

- [6] Mohammed Alfaki and Dag Haugland. Strong formulations for the pooling problem. _Journal of Global Optimization_ , 56(3):897–916, 2013. 

30

<!-- page 31 -->

- [7] Radu Baltean-Lugojan and Ruth Misener. Piecewise parametric structure in the pooling problem: from sparse strongly-polynomial solutions to NP-hardness. _Journal of Global Optimization_ , 71(4):655–690, 2018. 

- [8] Xiaowei Bao, Aida Khajavirad, Nikolaos V. Sahinidis, and Mohit Tawarmalani. Global optimization of nonconvex problems with multilinear intermediates. _Mathematical Programming Computation_ , 7(1):1–37, 2015. 

- [9] Pietro Belotti, Andrew J. Miller, and Mahdi Namazifar. Valid inequalities and convex hulls for multilinear functions. _Electronic Notes in Discrete Mathematics_ , 36:805–812, 2010. 

- [10] Harold P. Benson. Concave envelopes of monomial functions over rectangles. _Naval Research Logistics (NRL)_ , 51(4):467–476, 2004. 

- [11] Daniel Bienstock, Chen Chen, and Gonzalo Munoz. Outer-product-free sets for polynomial optimization and oracle-based cuts. _arXiv preprint arXiv:1610.04604_ , 2016. 

- [12] Natashia Boland, Thomas Kalinowski, and Fabian Rigterink. New multi-commodity flow formulations for the pooling problem. _Journal of Global Optimization_ , 66(4):669–710, 2016. 

- [13] Natashia Boland, Thomas Kalinowski, and Fabian Rigterink. A polynomially solvable case of the pooling problem. _Journal of Global Optimization_ , 67(3):621–630, 2017. 

- [14] Natashia Boland, Thomas Kalinowski, Fabian Rigterink, and Martin Savelsbergh. A special case of the generalized pooling problem arising in the mining industry. _Preprint at_ _`http: // www. optimization-online. org/ DB_ HTML/ 2015/ 07/ 5025. html`_ , 2015. 

- [15] Pierre Bonami, Oktay G¨unl¨uk, and Jeff Linderoth. Globally solving nonconvex quadratic programming problems with box constraints via integer programming methods. _Mathematical Programming Computation_ , 10(3):333–382, Sep 2018. 

- [16] Christoph Buchheim and Claudia D’Ambrosio. Monomial-wise optimal separable underestimators for mixed-integer polynomial optimization. _Journal of Global Optimization_ , 67(4):759–786, 2017. 

- [17] Samuel Burer and Fatma Kılın¸c-Karzan. How to convexify the intersection of a second order cone and a nonconvex quadratic. _Mathematical Programming_ , 162(1):393–429, Mar 2017. 

- [18] Samuel Burer and Adam N. Letchford. On nonconvex quadratic programming with box constraints. _SIAM Journal on Optimization_ , 20(2):1073–1089, 2009. 

- [19] Yves Crama and Elisabeth Rodr´ıguez-Heck. A class of valid inequalities for multilinear 0–1 optimization problems. _Discrete Optimization_ , 25:28–47, 2017. 

- [20] Danial Davarnia, Jean-Philippe P. Richard, and Mohit Tawarmalani. Simultaneous convexification of bilinear functions over polytopes with application to network interdiction. _SIAM Journal on Optimization_ , 27(3):1801–1833, 2017. 

- [21] Alberto Del Pia and Aida Khajavirad. A polyhedral study of binary polynomial programs. _Mathematics of Operations Research_ , 42(2):389–410, 2016. 

- [22] Santanu S. Dey and Akshay Gupte. Analysis of MILP techniques for the pooling problem. _Operations Research_ , 63(2):412–427, 2015. 

31

<!-- page 32 -->

- [23] Santanu S. Dey, Asteroide Santana, and Yang Wang. New SOCP relaxation and branching rule for bipartite bilinear programs. _Optimization and Engineering_ , Sep 2018. 

- [24] Akshay Gupte. _Mixed integer bilinear programming with applications to the pooling problem_ . PhD thesis, Georgia Institute of Technology, 2011. 

- [25] Akshay Gupte, Shabbir Ahmed, Santanu S. Dey, and Myun Seok Cheon. Relaxations and discretizations for the pooling problem. _Journal of Global Optimization_ , 67(3):631–669, Mar 2017. 

- [26] Akshay Gupte, Thomas Kalinowski, Fabian Rigterink, and Hamish Waterer. Extended formulations for convex hulls of graphs of bilinear functions. _arXiv preprint arXiv:1702.04813_ , 2017. 

- [27] Dag Haugland. The computational complexity of the pooling problem. _Journal of Global Optimization_ , 64(2):199–215, 2016. 

- [28] Dag Haugland and Eligius MT Hendrix. Pooling problems with polynomial-time algorithms. _Journal of Optimization Theory and Applications_ , 170(2):591–615, 2016. 

- [29] Co A Haverly. Studies of the behavior of recursion for the pooling problem. _Acm sigmap bulletin_ , (25):19–28, 1978. 

- [30] Burak Kocuk, Santanu S. Dey, and X. Andy Sun. Matrix minor reformulation and SOCPbased spatial branch-and-cut method for the AC optimal power flow problem. _Mathematical Programming Computation_ , 10(4):557–596, 2018. 

- [31] Jean B. Lasserre. Global optimization with polynomials and the problem of moments. _SIAM Journal on Optimization_ , 11(3):796–817, 2001. 

- [32] Qifeng Li and Vijay Vittal. Convex hull of the quadratic branch AC power flow equations and its application in radial distribution networks. _IEEE Transactions on Power Systems_ , 33(1):839–850, Jan 2018. 

- [33] Leo Liberti and Constantinos C. Pantelides. Convex envelopes of monomials of odd degree. _Journal of Global Optimization_ , 25(2):157–168, 2003. 

- [34] James Luedtke, Claudia D’Ambrosio, Jeff Linderoth, and Jonas Schweiger. Strong convex nonlinear relaxations of the pooling problem. _arXiv preprint arXiv:1803.02955_ , 2018. 

- [35] Garth P. McCormick. Computability of global solutions to factorable nonconvex programs: Part i—convex underestimating problems. _Mathematical programming_ , 10(1):147–175, 1976. 

- [36] Clifford A. Meyer and Christodoulos A. Floudas. Trilinear monomials with mixed sign domains: Facets of the convex and concave envelopes. _Journal of Global Optimization_ , 29(2):125–155, 2004. 

- [37] Clifford A. Meyer and Christodoulos A. Floudas. Convex envelopes for edge-concave functions. _Mathematical programming_ , 103(2):207–224, 2005. 

- [38] Ruth Misener, James B. Smadbeck, and Christodoulos A. Floudas. Dynamically generated cutting planes for mixed-integer quadratically constrained quadratic programs and their incorporation into glomiqo 2. _Optimization Methods and Software_ , 30(1):215–249, 2015. 

32

<!-- page 33 -->

- [39] Ruth Misener, Jeffrey P. Thompson, and Christodoulos A. Floudas. Apogee: Global optimization of standard, generalized, and extended pooling problems via linear and logarithmic partitioning schemes. _Computers and Chemical Engineering_ , 35(5):876 – 892, 2011. Selected Papers from ESCAPE-20 (European Symposium of Computer Aided Process Engineering - 20), 6-9 June 2010, Ischia, Italy. 

- [40] Sina Modaresi and Juan Pablo Vielma. Convex hull of two quadratic or a conic quadratic and a quadratic inequality. _Mathematical Programming_ , 164(1-2):383–409, 2017. 

- [41] Trang T. Nguyen, Jean-Philippe P. Richard, and Mohit Tawarmalani. Deriving the convex hull of a polynomial partitioning set through lifting and projection. Technical report, working paper, 2013. 

- [42] Trang T. Nguyen, Mohit Tawarmalani, and Jean-Philippe P. Richard. Convexification techniques for linear complementarity constraints. In _IPCO_ , volume 6655, pages 336–348. Springer, 2011. 

- [43] Manfred Padberg. The boolean quadric polytope: some characteristics, facets and relatives. _Mathematical programming_ , 45(1-3):139–172, 1989. 

- [44] Hamidur Rahman and Ashutosh Mahajan. Facets of a mixed-integer bilinear covering set with bounds on variables. _arXiv preprint arXiv:1707.06712_ , 2017. 

- [45] Anatoliy D. Rikun. A convex envelope formula for multilinear functions. _Journal of Global Optimization_ , 10(4):425–437, Jun 1997. 

- [46] Hong Seo Ryoo and Nikolaos V. Sahinidis. Analysis of bounds for multilinear functions. _Journal of Global Optimization_ , 19(4):403–424, 2001. 

- [47] Asteroide Santana and Santanu S. Dey. The convex hull of a quadratic constraint over a polytope. _arXiv preprint arXiv:1812.10160_ , 2018. 

- [48] Hanif D. Sherali. Convex envelopes of multilinear functions over a unit hypercube and over special discrete sets. _Acta mathematica vietnamica_ , 22(1):245–270, 1997. 

- [49] Hanif D. Sherali and Warren P. Adams. _A reformulation-linearization technique for solving discrete and continuous nonconvex problems_ , volume 31. Springer Science & Business Media, 2013. 

- [50] Mohit Tawarmalani, Jean-Philippe P. Richard, and Kwanghun Chung. Strong valid inequalities for orthogonal disjunctions and bilinear covering sets. _Mathematical Programming_ , 124(1):481– 512, 2010. 

- [51] Mohit Tawarmalani, Jean-Philippe P. Richard, and Chuanhui Xiong. Explicit convex and concave envelopes through polyhedral subdivisions. _Mathematical Programming_ , pages 1–47, 2013. 

- [52] Mohit Tawarmalani and Nikolaos V. Sahinidis. _Convexification and global optimization in continuous and mixed-integer nonlinear programming: theory, algorithms, software, and applications_ , volume 65. Springer Science & Business Media, 2002. 

- [53] Hoang Tuy. _Convex analysis and global optimization_ , volume 110. Springer, 2016. 

33
