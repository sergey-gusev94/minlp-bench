<!-- page 1 -->

_\bigcirc_ \mathrm{c} 2020 Society for Industrial and Applied Mathematics 

SIAM J. O\mathrm{P}\mathrm{T}\mathrm{I}\mathrm{M}. Vol. 30, No. 2, pp. 1582--1609 

# **STRONG CONVEX NONLINEAR RELAXATIONS OF THE POOLING PROBLEM**<sup>_\ast_</sup> 

JAMES LUEDTKE<sup>_\dagger_</sup> , CLAUDIA D'AMBROSIO<sup>_\ddagger_</sup> , JEFF LINDEROTH<sup>_\dagger_</sup> , \mathrm{A}\mathrm{N}\mathrm{D} JONAS SCHWEIGER<sup>_\S_</sup> 

**Abstract.** We investigate new convex relaxations for the pooling problem, a classic nonconvex production planning problem in which input materials are mixed in intermediate pools, with the outputs of these pools further mixed to make output products meeting given attribute percentage requirements. Our relaxations are derived by considering a set which arises from the formulation by considering a single product, a single attibute, and a single pool. The convex hull of the resulting nonconvex set is not polyhedral. We derive valid linear and convex nonlinear inequalities for the convex hull and demonstrate that different subsets of these inequalities define the convex hull of the nonconvex set in three cases determined by the parameters of the set. In a preliminary computational study we find that the inequalities can significantly strengthen the convex relaxation of the wellknown _pq_ -formulation of the pooling problem on one class of test instances, but have limited effect on another class. 

**Key words.** nonconvex optimization, bilinear optimization, pooling problem, valid inequalities 

**AMS subject classifications.** 90C26, 90C57 

**DOI.** 10.1137/18M1174374 

**1. Introduction.** The pooling problem is a classic nonconvex nonlinear problem introduced by Haverly in 1978 [24]. The problem consists in routing flow through a feed forward network from inputs through pools to output products. The material that is introduced at inputs has a known quality for certain attributes. The task is to find a flow distribution that respects quality restrictions on the output products. As is standard in the pooling problem, we assume linear blending, i.e., the attributes at a node are mixed in the same proportion as the incoming flows. As the quality of the attributes in the pools is dependent on the decisions determining amount of flow from inputs to the pools, the resulting constraints include bilinear terms. 

The aim of this work is to derive valid inequalities that may be used to strengthen a convex relaxation of the pooling problem starting with the so-called _pq_ -formulation proposed in [34, 37]. By focusing on a single output product, a single attribute, and a single pool, and aggregating variables, we derive a structured nonconvex five-variable set that is a relaxation of the original feasible set. The description of this set contains one bilinear term which captures some of the nonconvex essence of the problem. 

> _\ast_ Received by the editors March 8, 2018; accepted for publication (in revised form) March 9, 2020; published electronically June 11, 2020. https://doi.org/10.1137/18M1174374 

**Funding:** The work of the first and third authors was supported by the U.S. Department of Energy, Office Science, Office of Advanced Scientific Computing Research, Applied Mathematics program under contract DE-AC02-06CH11347. The fourth author thanks the DFG for their support within Projects B06 and Z01 in CRC TRR 154, and the Research Campus MODAL funded by the German Federal Ministry of Education and Research (BMBF) (fund 05M14ZAM). This research was supported by ``Mixed Integer Nonlinear Optimization"" (MINO) Initial Training Network (ITN) under the Marie Curie 7th European Framework Programme (FP7-PEOPLE-2012-ITN, grant 316647). 

- _\dagger_ Department of Industrial and Systems Engineering, University of Wisconsin-Madison, Madison, 

- WI 53706 (jim.luedtke@wisc.edu, linderoth@wisc.edu). 

- _\ddagger_ LIX CNRS (UMR7161), \'Ecole Polytechnique, 91128 Palaiseau Cedex, France (dambrosio@lix. 

- polytechnique.fr). 

   - _\S_ Zuse Institute Berlin (ZIB), Takustrasse 7, 14195 Berlin, Germany (schweiger@zib.de). 

1582 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 2 -->

1583 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

Valid convex inequalities for this set directly translate to valid inequalities for the original pooling problem. We derive valid linear and nonlinear convex inequalities for the set. For three cases determined by the parameters of the set, we demonstrate that a subset of these inequalities defines the convex hull of the set. Finally, we conduct an illustrative computational study that demonstrates that on one set of test instances these inequalities can improve the relaxation quality over the _pq_ -formulation, particularly on instances in which the underlying network is sparse, while on another set of instances the valid inequalities have a marginal impact. Although the results from our preliminary computational experiments are mixed, this paper demonstrates that the approach of deriving valid inequalities for a well-chosen low-dimensional nonconvex set has the potential to yield improved relaxations for the pooling problem. 

The remainder of the paper is organized as follows. We briefly review the relevant literature on the pooling problem in the remainder of this section. In section 2, we introduce the _pq_ -formulation and its classic relaxation based on the McCormick relaxation. Our set of interest, which represents a relaxation of the pooling problem, is introduced in section 3. In the same section, we present the valid inequalities for this set. We then prove in section 4 that certain subsets of the proposed inequalities define the convex hull of the set of interest, for three cases based on the parameters of the set. Computational results are presented in section 5, and concluding remarks are made in section 6. 

**1.1. Literature review.** There are many applications of the pooling problem, including petroleum refining, wastewater treatment, and general chemical engineering process design [5, 14, 26, 35]. This is confirmed by an interesting analysis performed by Ceccon, Kouyialis, and Misener [11], whose method allows one to recognize pooling problem structures in general mixed integer nonlinear programming problems. 

Although the pooling problem has been studied for decades, it was only proved to be strongly NP-hard in 2013 by Alfaki and Haugland [3]. Further complexity results on special cases of the pooling problem can be found in [7, 10, 23]. 

Haverly [24] introduced the pooling problem using what is now known as the _p_ -formulation. Almost 20 years later, Ben-Tal, Eiger, and Gershovitz [8] proposed an equivalent formulation called _q_ -formulation. Finally, the _pq_ -formulation was introduced in [34, 37] and is a strengthening of the _q_ -formulation. Formulations that provide a stronger relaxation than the _pq_ -formulation have been investigated in [3, 9, 22]. 

Many other approaches for solving the pooling problem have been proposed, including recursive and successive linear programming [6, 24], decomposition methods [17], and global optimization [18]. More recently, Dey and Gupte [16] used discretization strategies to design an approximation algorithm and an effective heuristic, and Dey, Kocuk, and Santana [15] have derived new relaxations of rank-1 constraints with linear side constraints and applied them to the pooling problem. Several variants of the standard pooling problem have been studied (see, for example, [2, 4, 29, 31, 36]). Some of the variants introduce binary variables to model design decisions, thus yielding a mixed-integer nonlinear programming problem (see, for example, [13, 28, 30, 38]). For more comprehensive reviews of the pooling problem the reader is referred to [21, 29, 32, 37] and to [22] for an overview on the relaxations and discretizations for the pooling problem. 

**Notation.** For a set _T_ , conv( _T_ ) denotes the convex hull of _T_ , and for a convex set _R_ , ext( _R_ ) denotes the set of extreme points of _R_ . 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 3 -->

1584 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

**2. Mathematical formulation and relaxation.** There are multiple formulations for the pooling problem, primarily differing in the modeling of the concentrations of attributes throughout the network. We base our work on the _pq-formulation_ . 

We are given a directed graph _G_ = ( _V, A_ ) where _V_ is the set of vertices that is partitioned into inputs _I_ , pools _L_ , and outputs _J_ , i.e., _V_ = _I \cup L \cup J_ . For a node _u \in V_ , the sets _Iu \subseteq I_ , _Lu \subseteq L_ , _Ju \subseteq J_ denote the inputs, pools, and outputs, respectively, that are directly connected to _u_ . Arcs ( _i, j_ ) _\in A_ link inputs to pools, pools to outputs, and inputs directly to outputs, i.e., _A \subseteq_ ( _I \times L_ ) _\cup_ ( _L \times J_ ) _\cup_ ( _I \times J_ ). In particular, pool-to-pool connections are not considered, although our results can be applied when such connections exist. 

- The _pq_ -formulation of the pooling problem uses the following decision variables: 

- _\bullet xij_ is the flow on ( _i, j_ ) _\in A_ ; 

_\bullet qi\ell_ is the proportion of flow to pool _\ell \in L_ that comes from input _i \in I\ell_ ; 

- _\bullet wi\ell j_ is the flow from _i \in I_ through pool _\ell \in Li_ to output _j \in J\ell_ . 

With these definitions, the _pq_ -formulation of the pooling problem is 



The objective (1a) is to minimize the production cost, where _cij_ is the cost per unit flow on arc ( _i, j_ ). Inequalities (1b)--(1d) represent capacity constraints on inputs, pools, and outputs, respectively, where here _Ci, i \in I_ , _C\ell , \ell \in L_ , and _Cj, j \in J_ are given capacity limits. Equations (1e) enforce that the proportions at each pool sum up to one. Equations (1f) and (1g) define the auxiliary variables _wi\ell j_ and link them to the flow variables. Equation (1h) formulates the quality constraints for each attribute _k_ in the set of attributes _K_ . The coefficients _\gamma ijk_ represent the excess of attribute quality _k_ of the material from input _i_ with respect to the upper quality 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 4 -->

1585 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

bound at output _j_ . The upper quality bound is met when there is no excess, i.e., the total excess is not positive. As in [2], we assume that lower quality bounds are reformulated as upper quality bounds in the form of (1h) by defining a new attribute _k_<sup>_\prime_</sup> with _\gamma ijk_<sup>_\prime_</sup> = _- \gamma ijk_ . Inequalities (1i) and (1j) are redundant in the formulation but are not when the nonconvex constraints (1f) are not enforced as is done in a relaxation-based solution algorithm. These two constraints constitute the difference between the _q_ - and the _pq_ -formulation and are responsible for the stronger linear relaxation of the latter. Finally, (1k) limits the flow on each arc ( _i, j_ ) to a given capacity _Cij_ . 

A linear programming relaxation of the _pq_ -formulation is obtained by replacing the constraints (1f) with the McCormick inequalities derived using the bounds (1k) and (1l): (2a) _wi\ell j \leq x\ell j, wi\ell j \leq C\ell jqi\ell_ for all _i \in I\ell , \ell \in Lj, j \in J_ (2b) _wi\ell j \geq_ 0 _, wi\ell j \geq C\ell jqi\ell_ + _x\ell j - C\ell j_ for all _i \in I\ell , \ell \in Lj, j \in J._ 

We refer to the relaxation obtained by replacing (1f) with (2) as the _McCormick relaxation_ . Our goal is to derive tighter relaxations of the pooling problem by considering more of the problem structure. 

**3. Strong convex nonlinear relaxations.** To derive a stronger relaxation of the pooling problem, we seek to identify a relaxed set that contains the feasible region of the pooling problem, but includes some of the key nonconvex structure. First, we consider only one single attribute _k \in K_ and relax all constraints (1h) concerning the other attributes. Next, we consider only one output _j \in J_ and remove all nodes and arcs which are not in a path to output _j_ . In particular, this involves all other outputs. Then, we focus on pool _\ell \in L_ with the intention to split flows into two categories: the flow through pool _\ell_ and aggregated flow on all paths not passing through pool _\ell_ , also called ``bypass"" flow. Finally, we aggregate all the flow from the inputs to pool _\ell_ . 

As a result, we are left with five decision variables: 

1. the total flow through the pool, i.e., the flow _x\ell j_ from pool _\ell_ to output _j_ , 

2. the total flow _z\ell j_ over the bypass, i.e., the flow to output _j_ that does not pass through pool _\ell ,_ 



3. the contribution _uk\ell j_ of the flow through pool _\ell_ to the excess of attribute _k_ at output _j_ , i.e., 



4. the contribution _yk\ell j_ of bypass flow to the excess of attribute _k_ at output _j_ , i.e., 



5. the excess attribute quality _tk\ell j_ for attribute _k_ of output _j_ in pool _\ell_ , i.e., 



With these decision variables, the quality constraint associated with attribute _k_ of output _j_ and the capacity constraint associated with output _j_ from (1) can be written 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 5 -->

1586 LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

as 





A key property of these new decision variables is the relationship between the flow and quality in the pool with the excess of the attribute contributed by the flow through the pool 



which is valid because using (1f) and the definitions of _uk\ell j_ and _tk\ell j_ 



In order to derive bounds on the new decision variables we define the parameters _<u>\</u>_ _~~k~~ \ell j_<sup>and</sup> _<u>\gamma k\ell j</u>_ representing the minimum and maximum, respectively, of the excess of attribute _k_ to output _j_ over inputs that are connected to pool _\ell_ , and _<u>\</u>_ _~~k~~ \ell j_<sup>and</sup> _\beta k\ell j_ representing the minimum and maximum, respectively, of the excess of attribute _k_ over inputs that are connected to output _j_ either directly via a bypass flow or via a pool other than pool _\ell_ : 



We thus have 



Despite the many relaxations performed in deriving this set, the nonconvex relation (4), which relates the contribution of the excess from the pool to the attribute quality of the pool and the quantity passing through the pool, still preserves a key nonconvex structure of the problem. We note that this set can be derived in the same way for the generalized pooling problem, using the formulation of [2], and thus the valid inequalities we derive for the set can be used also for that problem. 

With these variables and constraints we now formulate the relaxation of the pooling problem that we study. To simplify notation, we drop the fixed indices _\ell , j,_ and _k_ . Gathering the constraints (3), (4), and (5), together with nonnegativity on the _z_ and _x_ variable, we define the set _T_ as those ( _x, u, y, z, t_ ) _\in_ \BbbR<sup>5</sup> that satisfy 













Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 6 -->

1587 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

We can assume, without loss of generality, that _C_ = 1 by scaling the variables _x_ , _u_ , _y_ , and _z_ by _C_<sup>_-_1</sup> . 

Due to the nonlinear equation _u_ = _xt_ , _T_ is a nonconvex set unless _x_ or _t_ is fixed. Using the bounds 0 _\leq x \leq_ 1 and _<u>\</u> \leq t \leq_ _<u>\gamma</u>_ , the constraint _u_ = _xt_ can be relaxed by the McCormick inequalities [27]: 



Equations (11)--(14) provide the best possible convex relaxation of the feasible points of _u_ = _xt_ given that _x_ and _t_ are in the bounds mentioned above. However, replacing the nonconvex constraint _u_ = _xt_ with these inequalities is not sufficient to define conv( _T_ ). 

Note that (11)--(14) imply the bounds 0 _\leq x \leq_ 1 and _<u>\</u> \leq t \leq_ _<u>\gamma</u>_ <u>.</u> Also the bound constraint _z \geq_ 0 is implied by (9) and (10). Thus, we define the standard relaxation of the set _T_ by 

_R_<sup>0</sup> := _\{_ ( _x, u, y, z, t_ ) : (7)--(14) _\} ._ 

Every closed convex set is described completely by its extreme points and rays. The set _T_ is bounded and so has no extreme rays. 

**3.1. Extreme points analysis.** We now provide a complete list of the extreme points of conv( _T_ ). Recall that a point _p \in T_ is extreme if it cannot be represented as the convex combination of two district points from the set, i.e., if there are not two other points _p_ 1 _, p_ 2 _\in T_ with _p_ 1 _\not_ = _p_ 2 and a _\lambda \in_ (0 _,_ 1) with _p_ = _\lambda p_ 1 +(1 _- \lambda_ ) _p_ 2. The set of extreme points of conv( _T_ ) is denoted by ext(conv( _T_ )). Note that ext(conv( _T_ )) _\subset T_ . 

The following lemma states that extreme points either transport no material at all ( _z_ + _x_ = 0) or that the capacity of the output is fully used ( _z_ + _x_ = 1). The simple proof is omitted for brevity. 

Lemma 1. _If p_ = ( _x, u, y, z, t_ ) _\in_ ext(conv( _T_ )) _, then z_ + _x \in \{_ 0 _,_ 1 _\} ._ 

When there is no flow through the network, the concentration in the pool can take arbitrary values in the bounds. The result are two extreme points for this case. 

Theorem 2. _The points p_ = ( _x, u, y, z, t_ ) _\in_ ext(conv( _T_ )) _with z_ + _x_ = 0 _are_ (0 _,_ 0 _,_ 0 _,_ 0 _, \_ <u>)</u> _and_ (0 _,_ 0 _,_ 0 _,_ 0 _,_ _<u>\gamma</u>_ <u>)</u> _._ 

By Lemma 1, all remaining extreme points fulfill _z_ + _x_ = 1 and Lemma 3 reveals the structure of them. 

Lemma 3. _If p_ = ( _x, u, y, z, t_ ) _\in_ ext(conv( _T_ )) _and z_ + _x_ = 1 _, then either \bullet x_ = 1 _, \bullet z_ = 1 _, or \bullet y_ + _u_ = 0 _._ 

_Proof._ Let _p_ = ( _x, u, y, z, t_ ) _\in_ ext(conv( _T_ )) with _z_ + _x_ = 1, _x <_ 1, _z <_ 1, and _y_ + _u <_ 0. Note that _z >_ 0 and _y/z \in_ <u>[</u> _<u>\,</u> \beta_ ]. Define 

_p_ + = ( _x_ (1 + _\epsilon_ ) _, tx_ (1 + _\epsilon_ ) _,_ ( _y/z_ )(1 _- x_ (1 + _\epsilon_ )) _,_ 1 _- x_ (1 + _\epsilon_ ) _, t_ ) _,_ 

_p -_ = ( _x_ (1 _- \epsilon_ ) _, tx_ (1 _- \epsilon_ ) _,_ ( _y/z_ )(1 _- x_ (1 _- \epsilon_ )) _,_ 1 _- x_ (1 _- \epsilon_ ) _, t_ ) _._ 

Since _p \in T_ , both _p_ + and _p -_ are in _T_ and _p_ = 0 _._ 5 _p_ + + 0 _._ 5 _p -_ . This contradicts that 

_p_ is extreme, and hence not all three inequalities can be strict simultaneously. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 7 -->

1588 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

The following two theorems characterize the extreme points with _z_ = 1 and with _x_ = 1. 

Theorem 4. _If_ _<u>\</u> >_ 0 _, then_ ext(conv( _T_ )) _has no extreme points with z_ = 1 _._ 

- _If_ _<u>\</u> \leq_ 0 _, then the points p_ = ( _x, u, y, z, t_ ) _\in_ ext(conv( _T_ )) _with z_ = 1 _are \bullet_ (0 _,_ 0 _, \,_ 1 _, \_ <u>)</u> _and_ (0 _,_ 0 _, \,_ 1 _,_ _<u>\gamma</u>_ <u>)</u> _and_ 

_\bullet_ (0 _,_ 0 _,_ min( _\beta ,_ 0) _,_ 1 _, \_ <u>)</u> _and_ (0 _,_ 0 _,_ min( _\beta ,_ 0) _,_ 1 _,_ _<u>\gamma</u>_ ) _._ 

_Proof._ Since _z_ = 1, we have _x_ = _u_ = 0, _y \in_ <u>[</u> _<u>\,</u> \beta_ ] _\cap_ [ _- \infty ,_ 0], and _t \in_ <u>[</u> _<u>\, \gamma</u>_ ]. This 

set becomes infeasible if [ _<u>\,</u> \beta_ ] _\cap_ [ _- \infty ,_ 0] = _\emptyset_ , i.e., if _<u>\</u> >_ 0. If _<u>\</u> \leq_ 0, the extreme points are the vertices of the hyperrectangle _\{_ 0 _\} \times \{_ 0 _\} \times_ <u>[</u> _<u>\,</u>_ min( _\beta ,_ 0)] _\times \{_ 1 _\} \times_ <u>[</u> _<u>\, \gamma</u>_ <u>].</u> 

Theorem 5. _If_ _<u>\</u> >_ 0 _, then_ ext(conv( _T_ )) _has no extreme points with x_ = 1 _._ 

- _If_ _<u>\</u> \leq_ 0 _, then the points p_ = ( _x, u, y, z, t_ ) _\in_ ext(conv( _T_ )) _with x_ = 1 _are \bullet_ (1 _, \,_ 0 _,_ 0 _, \_ <u>)</u> _and_ 

_\bullet_ (1 _,_ min( _<u>\gamma ,</u>_ 0) _,_ 0 _,_ 0 _,_ min( _<u>\gamma ,</u>_ 0)) _._ 

_Proof._ If _x_ = 1, then _z_ = _y_ = 0, _u_ = _t_ . Since _t_ = _u \leq_ 0 and _t \in_ <u>[</u> _<u>\, \gamma</u>_ ] the system is infeasible if _<u>\</u> >_ 0 and there are no extreme points with _x_ = 1. Otherwise, i.e., if _<u>\</u> \leq_ 0, the extreme points with _x_ = 1 are completely characterized by _t_ = _<u>\</u>_ and _t_ = min( _<u>\gamma ,</u>_ 0). 

The remaining extreme points fulfill _z_ + _x_ = 1 and _y_ + _u_ = 0. Thus, we define 





Note that extreme points of _T\alpha_ are not necessarily extreme points of conv( _T_<sup>\~</sup> ). However, all extreme points of _T_ with _z_ + _x_ = 1 and _y_ + _u_ = 0 are in _\cup \alpha \in_ [ _<u>\,\gamma</u>_ <u>]</u><sup>ext(</sup><sup>_T_</sup> _\alpha_<sup>).</sup> 

- Theorem 6. _The extreme points of T\alpha , \alpha_ **_\_** _<u>\\{ ,</u> \beta \} , are completely characterized_ 

_by_ 



_Proof._ The set _T\alpha_ has only one degree of freedom and every _p \in T\alpha_ is of the form 

_p_ = ( _x, x\alpha , - x\alpha ,_ 1 _- x, \alpha_ ) 

for some _x \in_ [0 _,_ 1]. 

Substituting _y_ = _- u_ = _- xt_ , _z_ = 1 _- x_ , and _t_ = _\alpha_ into (9) yields _- x\alpha \leq \beta_ (1 _- x_ ), which is satisfied when 



For _\beta - \alpha_ = 0, the system is infeasible if _\beta <_ 0 and feasible with _x \in_ [0 _,_ 1] if _\beta \geq_ 0. (In any case, _\alpha_ = _\beta_ does not yield new extreme points for conv( _T_ ), since the extreme points in this case are on the line between two previously known extreme points.) 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 8 -->

1589 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

Similarly, substituting _y_ = _- u_ = _- xt_ , _z_ = 1 _- x_ , and _t_ = _\alpha_ into (10) yields _- x\alpha \geq_ _<u>\</u>_ <u>(1</u> _- x_ ), which is satisfied when 



Here, for _<u>\</u> - \alpha_ = 0, the system is infeasible if _<u>\</u> >_ 0 and feasible with _x \in_ [0 _,_ 1] if _<u>\</u> \leq_ 0. (Also in this case we do not get new extreme points for conv( _T_ ).) With the condition _\alpha_ **_\_** _<u>\\{ ,</u> \beta \}_ , we get three cases, 



which completes the proof. 

Theorems 2, 4, and 5, provide a finite set of extreme points of conv( _T_ ), and Theorem 6 provides an infinite set of points that contains all extreme points of conv( _T_ ). We used this characterization in our analysis of conv( _T_ ) as follows. First, we selected a finite set of points _\scrA \subseteq_ <u>[</u> _<u>\, \gamma</u>_ <u>].</u> (We chose a uniform grid including the end points _<u>\</u>_ and _<u>\gamma</u>_ <u>.)</u> Then, by applying Theorem 6 at each of these points and combining the resulting points with those from Theorems 2, 4, and 5 we obtain a finite set of points whose convex hull provides an inner approximation of conv( _T_ ). For particular choices of the parameters of the set ( _<u>\, \gamma , \,</u> \beta_ ), we then used a polyhedral representation transformation algorithm (PORTA [12]) to obtain an inequality description of the polytope defined by these extreme points. Analyzing these inequalities for many example data choices we obtained conjectured forms of valid inequalities. These included two infinite families of valid inequalities, each parameterized by a single real-valued parameter over a bounded interval. For these, we derived an equivalent nonlinear inequality by finding the maximum value of the left-hand side of the inequality (when written in _\leq_ form), which is a nonlinear function of the decision variables, leading to a conjectured valid nonlinear inequality. Finally, we directly proved the validity of each of the conjectured valid inequalities. The approach of deriving an infinite family of valid linear inequalities, and then deriving an equivalent nonlinear inequality has been used before, e.g., in [33]. Different from [33], however, we do not prove the validity of the intermediate conjectured family of linear inequalities (and hence we do not even describe the conjectured family), since, once the conjectured valid nonlinear inequality was obtained, we found it simpler to directly prove the validity of the nonlinear inequality. Furthermore, given the convex nonlinear inequality, valid linear inequalities can be directly derived from supporting hyperplanes of the function, derived using the gradient at a point. 

**3.2. Valid inequalities.** We now present the new valid inequalities for conv( _T_ ), two of them linear and two of them convex nonlinear. Depending on the signs of _<u>\</u>_ and _<u>\gamma</u>_ <u>, some of these inequalities are redundant.</u> In the following, an inequality is said to be _valid_ for a set if every point in the set satisfies the inequality. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 9 -->

1590 LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

Theorem 7. _If_ _<u>\</u> <_ 0 _, then the following inequality is valid for T :_ 



_Proof._ Aggregating the inequalities (7) (with weight 1), (8) (with weight _- \_ <u>),</u> and (10) (with weight 1) yields the inequality _u -_ _<u>\x</u> \leq  - \_ <u>,</u> which is valid for _R_<sup>0</sup> . Multiplying this inequality by _x_ ( _t - \_ ) _\geq_ 0 on both sides yields the nonlinear inequality 



which is also valid for _R_<sup>0</sup> . Substituting _u_ = _xt_ into the left-hand side of this yields (15). 

We observe that if _<u>\gamma <</u>_ 0, then (15) is redundant. Indeed, _<u>\gamma <</u>_ 0 implies _t <_ 0 and therefore _u <_ 0, which in turn implies _u -_ _<u>\x <</u> - \x_ . On the other hand, _x \leq_ 1 and _t -_ _<u>\</u> >_ 0 imply that _t -_ _<u>\</u> \geq xt -_ _<u>\x</u>_ = _u -_ _<u>\x</u>_ . Furthermore, 0 = _u - xt \leq u -_ _<u>\x</u>_ and _- \x \geq_ 0. Thus, we conclude that (15) is always strict if _<u>\gamma <</u>_ 0: 



We next show that (15) is second-order cone representable and thus convex. We can rewrite (15) as 



This inequality has the form of a rotated second-order cone, 2 _x_ 1 _x_ 2 _\geq x_<sup>2</sup> 3<sup>,where</sup> _x_ 1 = _x/_ 2, _x_ 2 = ( _- \_ )( _t -_ _<u>\</u>_ <u>) + (</u> _<u>\</u> -_ _<u>\</u>_ <u>)(</u> _u -_ _<u>\x</u>_ ), and _x_ 3 = _u -_ _<u>\x</u>_ . Clearly, _x_ 1 _\geq_ 0. In addition, (15) implies _x_ 2 _\geq_ 0 for ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> . Indeed, when _x >_ 0, (16) implies _x_ 2 _\geq_ 0. On the other hand, if _x_ = 0, then (11)--(12) imply _u_ = 0, and so _x_ 2 _\geq_ 0 because _<u>\</u> <_ 0 and _t -_ _<u>\</u> \geq_ 0. Thus, the constraint (16) together with _x_ 2 _\geq_ 0 provides a second-order cone formulation of (15). 

The second inequality we derive begins with an inequality that is valid for points in _T_ with _y >_ 0. 

Theorem 8. _If \beta >_ 0 _and_ _<u>\</u> <_ 0 _, then the following inequality is valid for T when y >_ 0 _._ 



_Proof._ First, adding (8) scaled by weight _\beta >_ 0 to (9) yields the inequality 





Next, using the substitution _u_ = _xt_ the left-hand side of (17) becomes 



Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 10 -->

1591 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 



The conditional constraint (17) cannot be directly used in an algebraic formulation. 

We thus derive a convex reformulation for (17) that is valid also for _y \leq_ 0. 

To this end, define the function _g_ : \BbbR _\geq_ 0 _\times_ \BbbR _\geq_ 0 _\rightarrow_ \BbbR as 



The following lemma summarizes some useful properties of _g_ , which follow from simple calculus. 

Lemma 9. _Let v \in_ \BbbR _\geq_ 0 _be fixed. If_ _<u>\gamma</u> \geq_ 0 _, then g_ ( _y, v_ ) _is monotone increasing over y \geq_ 0 _, and hence the minimizer of g_ ( _y, v_ ) _over y \geq_ 0 _is_ _<u>yv</u>_<sup>_\ast_:=0</sup><sup>_.If_</sup> _<u>\gamma <</u>_ 0 _, then over y \geq_ 0 _, g_ ( _y, v_ ) _has a unique minimizer at yv_<sup>_\ast_:=</sup><sup>_v_(</sup> _\surd  - \/_ <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _-_ 1) _, and g_ ( _y, v_ ) _is monotone increasing over y \geq yv_<sup>_\ast .Ineithercase,g_(</sup><sup>_y_</sup> _v_<sup>_\ast , v_)</sup><sup>_\leq_0</sup><sup>_._</sup> 

Next, define the function _h_ : \BbbR _\times_ \BbbR _\geq_ 0 _\rightarrow_ \BbbR as 



We next show that the epigraph of _h_ is second-order cone representable over _v \geq_ 0, which establishes that _h_ is convex over \BbbR _\times_ \BbbR _\geq_ 0. This result is due to Friberg and Anderson [19], who brought it to our attention after seeing a preprint version of this manuscript. 

Lemma 10. _The set \{_ ( _w, y, v_ ) _\in_ \BbbR _\times_ \BbbR _\times_ \BbbR _\geq_ 0 : _w \geq h_ ( _y, v_ ) _\} is equal to the set of_ ( _w, y, v_ ) _\in_ \BbbR _\times_ \BbbR _\times_ \BbbR _\geq_ 0 _for which there exists y_ \^ _\geq_ 0 _and s satisfying_ 



_Proof._ First observe that when _y_ \^ + _v >_ 0 



Let ( _w, y, v_ ) _\in_ \BbbR _\times_ \BbbR _\times_ \BbbR _\geq_ 0 satisfy _w \geq h_ ( _y, v_ ). If _y > yv_<sup>_\ast_,set</sup><sup>_y_\^=</sup><sup>_y_and</sup> _s_ = _vy/_ ( _v_ + _y_ ) and (21)--(23) are satisfied. On the other hand, if _y \leq yv_<sup>_\ast_,set</sup><sup>_y_\^=</sup><sup>_y_</sup> _v_<sup>_\ast_</sup> and set _s_ = _vyv_<sup>_\ast /_(</sup><sup>_v_+</sup><sup>_y_</sup> _v_<sup>_\ast_)(set</sup><sup>_s_= 0if</sup><sup>_v_= 0),andagain(21)--(23)aresatisfied.</sup> Next, suppose ( _w, y, v,_ \^ _y, s_ ) _\in_ \BbbR _\times_ \BbbR _\times_ \BbbR _\geq_ 0 _\times_ \BbbR _\geq_ 0 _\times_ \BbbR satisfy (21)--(23). If _y_ \^+ _v_ = 0, then _s \leq_ 0, and because _<u>\</u> <_ 0 it follows that _w \geq_ 0 = _h_ ( _y,_ 0) since _y_ 0<sup>_\ast_=0.Next,if</sup> _y_ \^ + _v >_ 0, then by (22) and _<u>\</u> <_ 0, it follows that 



Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 11 -->

1592 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

The result then follows because if _y_ \^ _> yv_<sup>_\ast_,then</sup><sup>_g_(\^</sup><sup>_y, v_)=</sup><sup>_h_(\^</sup><sup>_y, v_)</sup><sup>_\geqh_(</sup><sup>_y, v_)since</sup> _h_ ( _\cdot , v_ ) is monotone increasing, and if _y_ \^ _\leq yv_<sup>_\ast_,then</sup><sup>_g_(\^</sup><sup>_y, v_)</sup><sup>_\geqg_(</sup><sup>_y_</sup> _v_<sup>_\ast , v_)=</sup><sup>_h_(</sup><sup>_y, v_)since</sup> _y \leq y_ \^ _\leq yv_<sup>_\ast_.</sup> 

Finally, we show that _h_ can be used to define a constraint equivalent to (17) for certain values of _y_ . 

Lemma 11. _If \beta >_ 0 _and_ _<u>\</u> <_ 0 _, then the inequality_ 

(24) _\beta_ <u>(</u> _<u>\gamma x</u> - u_ ) + _h_ ( _y, u -_ _<u>\x</u>_ ) _\leq \beta_ <u>(</u> _<u>\gamma</u> - t_ ) _is valid for T , any point_ ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> _with y > yv_<sup>_\ast(withv_=</sup><sup>_u-_</sup><sup>_<u>\</u>_</sup> _x) satisfies_ (24) _if and only if it satisfies_ (17) _, and any point_ ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> _with y \leq yv_<sup>_\astsatisfies_</sup> (24) _._ 

_Proof._ The statement that any point ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> with _y > yv_<sup>_\ast_satisfies(24)</sup> if and only if it satisfies (17) is immediate from the definition of _h_ . The validity of inequality (24) for _T_ for the case _y > yv_<sup>_\ast\geq_0thenfollowsfromTheorem8.</sup> If ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> satisfies _y \leq yv_<sup>_\ast_,then</sup> _\beta_ <u>(</u> _<u>\gamma x</u> - u_ ) + _h_ ( _y, u -_ _<u>\x</u>_ ) = _\beta_ <u>(</u> _<u>\gamma x</u> - u_ ) + _g_ ( _yv_<sup>_\ast , u-_</sup><sup>_<u>\</u>_</sup> _x_ ) _\leq \beta_ <u>(</u> _<u>\gamma x</u> - u_ ) _\leq \beta_ <u>(</u> _<u>\gamma</u> - t_ ) _,_ 

where the first inequality follows from Lemma 9 and the second inequality follows from (14). Since _T \subseteq R_<sup>0</sup> , this shows (24) is valid for _T_ if _y \leq yv_<sup>_\ast_.</sup> 

The remaining two new valid inequalities we present are linear. 

Theorem 12. _If \beta >_ 0 _, then the following inequality is valid for T :_ 

(25) <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _y_ + _<u>\</u>_ <u>(</u> _<u>\gamma x</u> - u_ ) + _\beta_ ( _u -_ _<u>\x</u>_ ) _\leq \beta_ ( _t -_ _<u>\</u>_ ) _._ 



Next, 

<u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ ) _y_ = ( _t -_ _<u>\</u>_ <u>)</u> _y_ + ( _<u>\gamma</u> - t_ ) _y \leq_ ( _t -_ _<u>\</u>_ <u>)</u> _\beta z_ + ( _<u>\gamma</u> - t_ ) _y_ because _y \leq \beta z_ and _t -_ _<u>\</u> \geq_ 0 _\leq_ ( _t -_ _<u>\</u>_ <u>)</u> _\beta z_ + ( _<u>\gamma</u> - t_ )( _- x\_ <u>)</u> by (26) and _<u>\gamma</u> - t \geq_ 0 and thus 

(27) <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ ) _y -_ ( _t -_ _<u>\</u>_ <u>)</u> _\beta z_ + ( _<u>\gamma</u> - t_ )( _x\_ <u>)</u> _\leq_ 0 _._ Then, multiply the inequality _z_ + _x \leq_ 1 on both sides by _\beta_ ( _t -_ _<u>\</u>_ ) _\geq_ 0 to yield (28) ( _t -_ _<u>\</u>_ ) _\beta z_ + ( _t -_ _<u>\</u>_ ) _\beta x \leq_ ( _t -_ _<u>\</u>_ <u>)</u> _\beta ._ Adding (27) and (28) yields 

(29) <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ ) _y_ + ( _<u>\gamma</u> - t_ ) _x\_ + ( _t -_ _<u>\</u>_ ) _\beta x \leq_ ( _t -_ _<u>\</u>_ <u>)</u> _\beta ._ Finally, substituting _u_ = _xt_ from (6) yields (25). 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 12 -->

1593 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

We next show that if _<u>\gamma ></u>_ 0, then (25) is redundant. Assuming _<u>\gamma ></u>_ 0, then scaling the inequality _- u_ + _<u>\x</u> \leq_ 0 by _<u>\gamma ></u>_ 0 and combining that with the valid inequality <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ ) _y_ + ( _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _u \leq_ 0 and yields 

(30) ( _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _y -_ _<u>\u</u>_ + _<u>\\gamma x \leq</u>_ 0 _._ 

But, also since _u -_ _<u>\x \leq</u> t -_ _<u>\</u>_ , it follows that _\beta_ ( _u -_ _<u>\x</u>_ ) _\leq \beta_ ( _t -_ _<u>\</u>_ ) . Combining this with (30) implies (25). 

The next theorem presents the last valid inequality for _T_ in this section. 

Theorem 13. _If_ _<u>\</u> <_ 0 _, then the following inequality is valid for T :_ 



_Proof._ Aggregate inequality (8) with weight _- \ >_ 0 yields 



Furthermore, using _y \geq_ _<u>\z</u>_ , _<u>\</u> <_ 0, and (26) yields _<u>\z</u>_ + _x\ \leq_ 0, which combined with (32) yields 



Multiplying both sides of this inequality by _<u>\gamma</u> - t \geq_ 0 yields 



Substituting _xt_ = _u_ yields (31). 

If _<u>\</u> <_ 0, then ( _<u>\</u> -_ _<u>\</u>_ <u>)(</u> _<u>\gamma x</u> - u_ ) _\leq  - \_ <u>(</u> _<u>\gamma x</u> -_ 0) _\leq  - \_ <u>(</u> _<u>\gamma</u> - t_ ) and so (31) is redundant. 

**4. Convex hull analysis.** We next demonstrate that the set _R_<sup>0</sup> combined with certain subsets of the new valid inequalities, depending on the sign of _<u>\</u>_ and _<u>\gamma</u>_ <u>,</u> are sufficient to define the convex hull of _T_ . Let us first restate the relevant inequalities for convenience: 







where _h_ is defined in (19) and (20). Next, we define the sets which include the 

nonredundant valid inequalities for different signs of _<u>\</u>_ and _<u>\gamma</u>_ : 



The following theorems show that _R_<sup>1</sup> _, R_<sup>2</sup> , and _R_<sup>3</sup> describe the convex hull of _T_ in different cases. Since all inequalities that define the sets are valid for _T_ and convex, _R_<sup>_i_</sup> are convex relaxations for _T_ and we know conv( _T_ ) _\subseteq R_<sup>_i_</sup> for _i_ = 1 _,_ 2 _,_ 3. To show that a relaxation defines conv( _T_ ) in a particular case, we show that every extreme 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 13 -->

1594 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

Table 1 

|_Overview of lemmas used in _|_the proofs of Theorems_ 14 _to_ 16_._|
|---|---|
|Result|Used in proof of|
|Lemma 18|Theorems 14 to 16|
|Lemma 20|Theorem 14|
|Lemma 21|Theorem 14|
|Lemma 22|Theorem 15|
|Lemma 23|Theorem 15|
|Lemma 25|Theorem 16|
|Lemma 26|Theorem 16|



point of the relaxation satisfies the nonconvex constraint _u_ = _xt_ even though this equation is not enforced in the relaxation. The three main theorems are stated next and are proved using lemmas that are stated and proved thereafter. Table 1 gives an overview of which of the lemmas is used in the proof of each theorem. 

Theorem 14. _Assume_ _<u>\</u> <_ 0 _<_ _<u>\gamma</u> and_ _<u>\</u> <_ 0 _< \beta . Then_ conv( _T_ ) = _R_<sup>1</sup> _._ 

_Proof._ Being a bounded convex set, _R_<sup>1</sup> is completely characterized by its extreme points. We prove that every extreme point of _R_<sup>1</sup> is in _T_ , i.e., fulfills the equation _u_ = _xt_ . Every point in _R_<sup>1</sup> can thus be represented as a convex combination of points in _T_ and _R_<sup>1</sup> = conv( _T_ ) is proved. 

It remains to show that _u_ = _xt_ for all _p_ = ( _x, u, y, z, t_ ) _\in_ ext( _R_<sup>1</sup> ). Lemma 18 shows that this is the case if either _x_ or _t_ takes value at its lower or upper bound, i.e., if _x \in \{_ 0 _,_ 1 _\}_ or _t \in_ _<u>\\{</u> ,_ _<u>\gamma \}</u>_ . Under the condition 0 _< x <_ 1 and _<u>\</u> < t <_ _<u>\gamma</u>_ , Lemmas 20 and 21 show that points with _u < xt_ and _u > xt_ , respectively, cannot be extreme. 

Theorem 15. _Assume_ _<u>\</u> <_ _<u>\gamma <</u>_ 0 _and_ _<u>\</u> <_ 0 _< \beta . Then_ conv( _T_ ) = _R_<sup>2</sup> _._ 

_Proof._ Based on the same argument as in the proof of Theorem 14, we show that _u_ = _xt_ for all _p_ = ( _x, u, y, z, t_ ) _\in_ ext( _R_<sup>2</sup> ). Lemma 18 shows that this holds if _x \in \{_ 0 _,_ 1 _\}_ or _t \in_ _<u>\\{ , \gamma \}</u>_ . For 0 _< x <_ 1 and _<u>\</u> < t <_ _<u>\gamma</u>_ and under the assumptions of this theorem Lemmas 22 and 23 show that points with _u < xt_ and _u > xt_ , respectively, cannot be extreme. 

Theorem 16. _Assume_ 0 _< \ <_ _<u>\gamma</u> and_ _<u>\</u> <_ 0 _< \beta . Then_ conv( _T_ ) = _R_<sup>3</sup> _._ 

_Proof._ The proof is analogous to the proofs of Theorems 14 and 15, but in this case Lemmas 25 and 26 show that points with _u < xt_ and _u > xt_ , respectively, cannot be extreme. 

**4.1. Preliminary results.** In the following, for different assumptions on the sign of _<u>\</u>_ and _<u>\gamma</u>_ <u>,</u> we demonstrate that if _p_ = ( _x, u, y, z, t_ ) has either _u > xt_ or _u < xt_ , then _p_ is not an extreme point of conv( _T_ ). This is accomplished by considering different cases and in each case, we provide two distinct points which depend on a parameter _\epsilon >_ 0, denoted _p_<sup>_\epsilon_</sup> _i_<sup>,</sup><sup>_i_= 1</sup><sup>_,_2,satisfying</sup><sup>_p_= (1</sup><sup>_/_2)</sup><sup>_p_</sup> 1<sup>_\epsilon_+ (1</sup><sup>_/_2)</sup><sup>_p_</sup> 2<sup>_\epsilon_.Furthermore,</sup> the points _p_<sup>_\epsilon_</sup> _i_<sup>aredefinedsuchthat</sup><sup>_p\epsilon_</sup> _i_<sup>_\rightarrowp_as</sup><sup>_\epsilon\rightarrow_0.Thepointsarethenshownto</sup> be in the given relaxation for _\epsilon >_ 0 small enough, providing a proof that _p_ is not an extreme point of the relaxation. To show the points are in a given relaxation for _\epsilon >_ 0 small enough, for each inequality defining the relaxation we either directly show the points satisfy the inequality, or else we show that the point _p_ satisfies the inequality with strict inequality. In the latter case, the following lemma ensures that both points _p_<sup>_\epsilon_</sup> 1<sup>and</sup><sup>_p\epsilon_</sup> 2<sup>satisfytheconstraintif</sup><sup>_\epsilon_issmallenough.</sup> 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 14 -->

1595 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

Lemma 17. _Let p_<sup>_\epsilon_</sup> : \BbbR + _\rightarrow_ \BbbR<sup>_n_</sup> _with_ lim _\epsilon \rightarrow_ 0 _p_<sup>_\epsilon_</sup> = _p for some p \in_ \BbbR<sup>_n_</sup> _. Suppose ap < b for a \in_ \BbbR<sup>_n_</sup> _, b \in_ \BbbR _. Then there exists an \epsilon >_ \^ 0 _such that_ 

_ap_<sup>_\epsilon_</sup> _< b for all \epsilon <_ \^ _\epsilon ._ 

Throughout this section, for _\epsilon >_ 0, we use the notation 

_\alpha_ 1<sup>_\epsilon_= 1</sup><sup>_-\epsilon ,\alpha_</sup> 2<sup>_\epsilon_= 1 +</sup><sup>_\epsilon_</sup> and _\delta_ 1<sup>_\epsilon_=</sup><sup>_\epsilon ,\delta_</sup> 2<sup>_\epsilon_=</sup><sup>_- \epsilon ._</sup> Obviously, lim _\epsilon \rightarrow_ 0 _\alpha i_<sup>_\epsilon_= 1andlim</sup><sup>_\epsilon \rightarrow_0</sup><sup>_\delta_</sup> _i_<sup>_\epsilon_= 0for</sup><sup>_i \in \{_1</sup><sup>_,_2</sup><sup>_\}_.</sup> 

The series of lemmas that prove Theorems 14 to 16 is started by Lemma 18, which applies to all cases and tells us that points on the boundaries of the domains of _x_ and _t_ fulfill _u_ = _xt_ . 

Lemma 18. _Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> _. If x_ = 0 _, x_ = 1 _, t_ = _<u>\,</u> or t_ = _<u>\gamma ,</u> then u_ = _xt._ 

As Lemma 18 applies to all the cases we assume from now on that 0 _< x <_ 1 and _<u>\</u> < t <_ _<u>\gamma</u>_ <u>.</u> We use the following proposition in several places in this section. 

Proposition 19. _Suppose_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>0</sup> _with_ 0 _< x <_ 1 _and_ _<u>\</u> < t <_ _<u>\gamma .</u>_ 

1. _If u < xt, then p satisfies_ (12) _,_ (13) _, and_ (15) _with strict inequality._ 

2. _If u > xt, then p satisfies_ (11) _,_ (14) _, and_ (24) _with strict inequality._ 

_Proof._ 1. Suppose _u < xt_ . Then, _<u>\gamma x</u> - u >_ _<u>\gamma x</u> - xt_ = _x_ <u>(</u> _<u>\gamma</u> - t_ ) _>_ 0, and so _p_ satisfies (12) with strict inequality. Next, 

(33) _u -_ _<u>\x < xt</u> -_ _<u>\x</u>_ = _x_ ( _t -_ _<u>\</u>_ ) _< t -_ _<u>\</u>_ as _x <_ 1 and _t > \_ , and so (13) is satisfied by _p_ with strict inequality. To show that (15) is satisfied strictly, we aggregate (7) with weight 1, (8) with weight _- \_ <u>,</u> and (10) with weight 1 and get 

(34) _u -_ _<u>\x \leq  - \.</u>_ As _u -_ _<u>\x \geq</u>_ 0, 

( _u -_ _<u>\x</u>_ )( _u -_ _<u>\x</u>_ ) _\leq  - \_ <u>(</u> _u -_ _<u>\x</u>_ ) _< - \x_ ( _t -_ _<u>\</u>_ <u>)</u> _,_ where the last inequality follows from (33) and _<u>\</u> <_ 0, and thus (15) is satisfied by _p_ with strict inequality. 

2. Now suppose _u > xt_ . Then, _u - x\ > xt - x\_ = _x_ ( _t -_ _<u>\</u>_ ) _>_ 0 and so _p_ satisfies (11) with strict inequality. Next, 

(35) _<u>\gamma x</u> - u <_ _<u>\gamma x</u> - xt_ = _x_ <u>(</u> _<u>\gamma</u> - t_ ) _<_ _<u>\gamma</u> - t_ as _x <_ 1 and _t <_ _<u>\gamma</u>_ , and so (14) is satisfied with strict inequality. Finally, to show (24) is satisfied with strict inequality, let _v_ = _u -_ _<u>\x</u>_ and first suppose _y > yv_<sup>_\ast\geq_0.As</sup><sup>_<u>\</u>_</sup> _<u>y</u> <_ 0, we have 

_<u>\y</u>_ ( _u -_ _<u>\x</u>_ ) _< \y_ ( _xt -_ _<u>\x</u>_ ) = _<u>\yx</u>_ ( _t -_ _<u>\</u>_ <u>)</u> _._ Thus, as _y_ + _u -_ _<u>\x ></u>_ 0, _<u>\y</u>_ ( _u -_ _<u>\x</u>_ ) _yx_ ( _t -_ _<u>\</u>_ <u>)</u> _<u>yx</u>_ ( _t -_ _<u>\</u>_ <u>)</u> = _- y_ ( _t -_ _<u>\</u>_ <u>)</u> _, y_ + _u -_ _<u>\x</u>_<sup>_<_</sup> _y_<sup>_<u>\</u>_</sup> + _u -_ _<u>\x</u>_<sup>_\leq_</sup><sup>_<u>\</u>_</sup> _- \x_ 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 15 -->

1596 LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

where the last inequality follows from _y_ + _u \leq_ 0 and _<u>\yx</u>_ ( _t -_ _<u>\</u>_ ) _<_ 0. Thus, 

- _y_ ( _u -_ _<u>\x</u>_ ) 

- _\beta_ <u>(</u> _<u>\x</u> - u_ ) + _h_ ( _y, u -_ _<u>\x</u>_ ) = _\beta_ <u>(</u> _<u>\x</u> - u_ ) + ( _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _y_ +<sup>_<u>\</u>_</sup> _y_ + _u -_ _<u>\x</u>_ 

   - _<_ <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ ) _y_ + _\beta_ <u>(</u> _<u>\x</u> - u_ ) _- y_ ( _t -_ _<u>\</u>_ ) 

   - _< y_ <u>(</u> _<u>\gamma</u> - t_ ) + _\beta x_ <u>(</u> _<u>\gamma</u> - t_ ) 

= ( _y_ + _\beta x_ )( _<u>\gamma</u> - t_ ) _\leq \beta_ <u>(</u> _<u>\gamma</u> - t_ ) _,_ 

where the last inequality follows from _<u>\gamma</u> - t >_ 0 and the fact that aggregating (8) with weight _\beta_ and (9) yields _y_ + _\beta x \leq \beta_ . 

Next, suppose _y \leq yv_<sup>_\ast_.Then</sup><sup>_h_(</sup><sup>_y, v_) =</sup><sup>_g_(</sup><sup>_y_</sup> _v_<sup>_\ast , v_)</sup><sup>_\leq_0byLemma9,andhence</sup> 

- _\beta_ <u>(</u> _<u>\x</u> - u_ ) + _h_ ( _y, u -_ _<u>\x</u>_ ) _\leq \beta_ <u>(</u> _<u>\x</u> - u_ ) _< \beta_ <u>(</u> _<u>\x</u> - xt_ ) _< \beta_ <u>(</u> _<u>\</u> - t_ ) _._ 

**4.2. Proof of Theorem 14.** We now state and prove the two main lemmas that support the proof of Theorem 14. 

Lemma 20. _Suppose_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>1</sup> _with_ 0 _< x <_ 1 _and_ 

- _<u>\</u> < t <_ _<u>\gamma .</u> If u < xt, then p is not an extreme point of R_<sup>1</sup> _._ 

_Proof._ We consider four cases: (a) _y_ + _u <_ 0, (b) _z_ + _x <_ 1, (c) _<u>\z</u> - y <_ 0 and _y - \beta z <_ 0, and (d) _z_ + _x_ = 1, _y_ + _u_ = 0, and either _<u>\z</u> - y_ = 0 or _y - \beta z_ = 0. In each of them we define a series of points _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_<u>\, t\epsilon</u>_</sup> _i_<sup>)for</sup><sup>_i \in \{_1</sup><sup>_,_2</sup><sup>_\}_thatdepends</sup> on _\epsilon >_ 0 with _p_ = 0 _._ 5( _p_ 1<sup>_\epsilon_+</sup><sup>_p\epsilon_</sup> 2<sup>)andwhichsatisfylim</sup><sup>_\epsilon \rightarrow_0</sup><sup>_p_</sup> _i_<sup>_\epsilon_=</sup><sup>_p_.Wethenshowthat</sup> both _p_<sup>_\epsilon_</sup> _i_<sup>arein</sup><sup>_R_1andthus</sup><sup>_p_isnotanextremepointof</sup><sup>_R_1.Toshow</sup><sup>_p\epsilon_</sup> _i_<sup>_\inR_1,we</sup> need to ensure that it satisfies all inequalities defining _R_<sup>1</sup> . For those inequalities that are satisfied strictly at _p_ , Lemma 17 ensures that this is the case. For the remaining inequalities, we show it directly. 

By Proposition 19, _u < xt_ implies that _p_ satisfies (12), (13), and (15) with strict inequality. It remains to show that the points _p_<sup>_\epsilon_</sup> _i_<sup>satisfy(7)--(11),(14),and(24)for</sup> _\epsilon >_ 0 small enough. Note that _z \geq_ 0 is implied by (9) and (10) and does not have to be proved explicitly. 



Since _\alpha i_<sup>_\epsilon_convergesto1,itisclearthat</sup><sup>_p\epsilon_</sup> _i_<sup>convergesto</sup><sup>_p_andLemma17canbe</sup> applied. In the following we check that _p_<sup>_\epsilon_</sup> _i_<sup>satisfiestheremaininginequalities.</sup> (7): Satisfied strictly by _p_ by the assumption of this case. (8)--(10): Easily checked directly. (11): Follows from 



(14): Follows from 



Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 16 -->

1597 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

- (24): Let _v_ = _u -_ _<u>\x</u>_ and _vi_<sup>_\epsilon_=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon v_for</sup><sup>_i_=1</sup><sup>_,_2.Notefromthedefinitionof</sup><sup>_y_</sup> _v_<sup>_\ast_that</sup> _yv_<sup>_\ast_</sup> _i_<sup>_\epsilon_=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon y_</sup> _v_<sup>_\ast_.Thus,</sup><sup>_y> y_</sup> _v_<sup>_\ast_ifandonlyif</sup><sup>_y_</sup> _i_<sup>_\epsilon> y_</sup> _v_<sup>_\ast_</sup> _i_<sup>_\epsilon_.</sup> Suppose first _y > yv_<sup>_\ast_ane hence</sup><sup>_y_</sup> _i_<sup>_\epsilon> y_</sup> _v_<sup>_\ast_</sup> _i_<sup>_\epsilon_.Then, using</sup><sup>_u_</sup> _i_<sup>_\epsilon-_</sup><sup>_<u>\</u>_</sup> _x_<sup>_\epsilon_</sup> _i_<sup>=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon_(</sup><sup>_u-_</sup><sup>_<u>\</u>_</sup> _x_ ) and _<u>\gamma x</u>_<sup>_\epsilon_</sup> _i_<sup>_-u\epsilon_</sup> _i_<sup>= (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_)(</sup> _<u>\gamma</u> -_ _<u>\</u>_ <u>) +</u> _\alpha i_<sup>_\epsilon_</sup><sup><u>(</u></sup> _<u>\gamma x</u> - u_ ), the left-hand side of (24) evaluated at _p_<sup>_\epsilon_</sup> _i_<sup>equals</sup> 



- (7): Easily checked directly. 

- (8): Satisfied strictly by _p_ by the assumption of this case. 

- (9)--(11): Easily checked directly. 

(14): Follows from 

- _<u>\gamma x</u>_<sup>_\epsilon_</sup> _i_<sup>_-u_</sup> _i_<sup>_\epsilon_=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon_</sup><sup><u>(</u></sup> _<u>\gamma x</u> - u_ ) _\leq \alpha i_<sup>_\epsilon_</sup><sup><u>(</u></sup> _<u>\gamma</u> - t_ ) = _\alpha i_<sup>_\epsilon_</sup> _<u>\gamma</u> - \alpha i_<sup>_\epsilon t_=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon_</sup> _<u>\gamma</u> -_ (1 _- \alpha i_<sup>_\epsilon_</sup><sup><u>)</u></sup> _<u>\gamma</u> - t_<sup>_\epsilon_</sup> _i_<sup>=</sup> _<u>\gamma</u> - t_<sup>_\epsilon_</sup> _i_<sup>_._</sup> 

- (24): Define _v_ and _vi_<sup>_\epsilon_asincase(a),andobserveagainthat</sup><sup>_y>y_</sup> _v_<sup>_\ast_ifandonlyif</sup> _yi_<sup>_\epsilon>y_</sup> _v_<sup>_\ast_</sup> _i_<sup>_\epsilon_.Thus,supposefirst</sup><sup>_y>y_</sup> _v_<sup>_\ast_,sothatalso</sup><sup>_y_</sup> _i_<sup>_\epsilon>y_</sup> _v_<sup>_\ast_</sup> _i_<sup>_\epsilon_,andtheleft-hand</sup> side of (24) evaluated at _p_<sup>_\epsilon_</sup> _i_<sup>equals</sup> 



and hence (24) is satisfied by _p_<sup>_\epsilon_</sup> _i_<sup>for</sup><sup>_i_= 1</sup><sup>_,_2andany</sup><sup>_\epsilon\in_(0</sup><sup>_,_1)when</sup><sup>_y> y_</sup> _v_<sup>_\ast_.On</sup> the other hand, if _y \leq yv_<sup>_\ast_,then,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup><sup>_y_</sup> _i_<sup>_\epsilon\leqy_</sup> _v_<sup>_\ast_</sup> _i_<sup>_\epsilon_andso</sup><sup>_p_</sup> _i_<sup>_\epsilon_satisfies(24)by</sup> Lemma 11 since we have already established _p_<sup>_\epsilon_</sup> _i_<sup>_\inR_0.</sup> _Case_ (c): _<u>\z</u> - y <_ 0 _and y - \beta z <_ 0. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>=(</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),</sup> where 



- for _i_ = 1 _,_ 2. (7): Easily checked directly. 

(8): Follows from 



(9) _,_ (10): Satisfied strictly by _p_ by the assumption of this case. 

- (11): Easily checked directly. 

(14) _,_ (24): As the definitions of _t_<sup>_\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , x\epsilon_</sup> _i_<sup>, and</sup><sup>_u\epsilon_</sup> _i_<sup>are the same as in Case (b), it follows</sup> from the arguments in that case that _p_<sup>_\epsilon_</sup> _i_<sup>satisfies(14)and(24)for</sup><sup>_i_=1</sup><sup>_,_2and</sup> any _\epsilon \in_ (0 _,_ 1). 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 17 -->

1598 LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

_Case_ (d): _z_ + _x_ = 1 _, y_ + _u_ = 0 _, and either_ _<u>\z</u> - y_ = 0 _or y - \beta z_ = 0. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> _x_<sup>_\epsilon_</sup> _i_<sup>:=</sup><sup>_x-\delta_</sup> _i_<sup>_\epsilon ,u\epsilon_</sup> _i_<sup>:=</sup><sup>_u-_</sup><sup>_<u>\</u>_</sup> _\delta i_<sup>_\epsilon ,y_</sup> _i_<sup>_\epsilon_:=</sup><sup>_y_+</sup><sup>_<u>\</u>_</sup> _\delta i_<sup>_\epsilon ,z_</sup> _i_<sup>_\epsilon_:=</sup><sup>_z_+</sup><sup>_\delta_</sup> _i_<sup>_\epsilon ,t\epsilon_</sup> _i_<sup>:=</sup><sup>_t_+</sup><sup>_\delta_</sup> _i_<sup>_\epsilon_</sup><sup><u>(</u></sup> _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _._ (7) _,_ (8): Easily checked directly. (9): We show that when _z_ + _x_ = 1 and _y_ + _u_ = 0, then _y - \beta z <_ 0. Indeed, if _y - \beta z_ = 0, then as _z_ + _x_ = 1, it follows that (36) _y_ + _\beta x_ = _\beta ._ Then, _y_ = _\beta z >_ 0. Let _v_ = _u -_ _<u>\x</u>_ and _y_ \= = max _\{ y, yv_<sup>_\ast \}>_0,andobservethat</sup> _h_ ( _y, u -_ _<u>\x</u>_ ) = _g_ (\= _y, u -_ _<u>\x</u>_ ). Thus, evaluating _p_ in the left-hand side of (24) yields 

_y_ \=( _u -_ _<u>\x</u>_ ) <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ )\= _y_ + _\beta_ <u>(</u> _<u>\gamma x</u> - u_ ) +<sup>_<u>\</u>_</sup> _y_ \= + _u -_ _<u>\x y</u>_ \=( _u -_ _<u>\x</u>_ ) _\geq_ <u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _y_ \= + _\beta_ <u>(</u> _<u>\gamma x</u> - u_ ) +<sup>_<u>\</u>_</sup> since _y_ \= + _u \geq y_ + _u_ = 0 _- \x_ = _<u>\gamma</u>_ (\= _y_ + _\beta x_ ) _- u_ ( _\beta_ + \= _y/x_ ) _>_ _<u>\gamma</u>_ (\= _y_ + _\beta x_ ) _- xt_ ( _\beta_ + \= _y/x_ ) since _u < xt_ and _\beta_ + \= _y/x >_ 0 = ( _<u>\gamma</u> - t_ )(\= _y_ + _\beta x_ ) _\geq_ <u>(</u> _<u>\gamma</u> - t_ )( _y_ + _\beta x_ ) = ( _<u>\gamma</u> - t_ ) _\beta_ by (36) _._ 

Thus, _p_ violates (24), a contradiction, and hence _p_ fulfills (9) with strict inequality. Furthermore, due to the assumptions of this case, we can assume _<u>\z</u> - y_ = 0. 

(10): Easily checked directly. 

(11): As _<u>\z</u> - y_ = 0, _z >_ 0, and _x >_ 0, _p_ satisfies (11) with strict inequality: 

_u -_ _<u>\x</u>_ = _- y -_ _<u>\x</u>_ = _- \z -_ _<u>\x ></u>_ 0 _._ 

(14): Follows from 

_<u>\gamma x</u>_<sup>_\epsilon_</sup> _i_<sup>_-u_</sup> _i_<sup>_\epsilon_=</sup> _<u>\gamma x</u> -_ _<u>\gamma \delta i</u>_<sup>_\epsilon-u_+</sup><sup>_<u>\</u>_</sup> _\delta i_<sup>_\epsilon\leq_</sup> _<u>\gamma</u> - t_ + _\delta i_<sup>_\epsilon_</sup><sup><u>(</u></sup><sup>_<u>\</u>_</sup> _-_ _<u>\gamma</u>_ <u>) =</u> _<u>\gamma</u> - t_<sup>_\epsilon_</sup> _i_<sup>_._</sup> (24): Because _z >_ 0 and _y_ = _<u>\z</u> <_ 0, it follows that _yi_<sup>_\epsilon<_0andso</sup><sup>_p\epsilon_</sup> _i_<sup>satisfies(24)by</sup> Lemma 11 since we have already established _p_<sup>_\epsilon_</sup> _i_<sup>_\inR_0.</sup> 

Lemma 21. _Suppose_ _<u>\gamma ></u>_ 0 _and_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>1</sup> _with_ 

0 _< x <_ 1 _and_ _<u>\</u> < t <_ _<u>\gamma .</u> If u > xt, then p is not an extreme point of R_<sup>1</sup> _._ 

_Proof._ This proof has the same structure as the proof of Lemma 20. By Proposition 19, _u > xt_ implies that _p_ satisfies (11), (14), and (24) with strict inequality. It remains to show that the points _p_<sup>_\epsilon_</sup> _i_<sup>satisfy(7)--(10),(12),(13),and(15)for</sup><sup>_\epsilon_small</sup> enough. We consider four cases. 

_Case_ (a): _y_ + _u <_ 0 _and z_ + _x_ = 1. Note that _z_ + _x_ = 1 and _x <_ 1 implies that _z >_ 0. Thus, either (9) or (10) is satisfied strictly by _p_ . If _y - \beta z <_ 0, define _yi_<sup>_\epsilon_:=(1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_</sup><sup><u>)</u></sup><sup>_<u>\</u>_</sup> + _\alpha i_<sup>_\epsilon y_,andotherwise,if</sup><sup>_<u>\</u>_</sup> _z - y <_ 0, define _yi_<sup>_\epsilon_:=(1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_)</sup> _\beta_ + _\alpha iy_ for _\epsilon >_ 0. Then, for _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> _x_<sup>_\epsilon_</sup> _i_<sup>=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon x,u\epsilon_</sup> _i_<sup>=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon u,z_</sup> _i_<sup>_\epsilon_= (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_) +</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon z,t\epsilon_</sup> _i_<sup>= (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_</sup><sup><u>)</u></sup><sup>_<u>\</u>_</sup> + _\alpha i_<sup>_\epsilon t._</sup> 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 18 -->

1599 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

- (7): Satisfied strictly by _p_ by the assumption of this case. 

(8): Easily checked directly. 

(9) _,_ (10): Recall that either (9) or (10) is satisfied strictly by _p_ . In the case _y - \beta z <_ 0, 

- i.e., (9) is satisfied strictly, we only need to check that _p_<sup>_\epsilon_</sup> _i_<sup>satisfies(10):</sup> 



- On the other hand, if _<u>\z</u> - y <_ 0, i.e., (10) is satisfied strictly, then 



(12): Easily checked directly. 

(13): Shown directly by 



(7) _,_ (8): Easily checked directly. 

(9): Satisfied strictly by _p_ by the assumption of this case. 

(10): We show that (10) is satisfied strictly by _p_ . Indeed, if _<u>\z</u> - y_ = 0, then the other equations for this case imply that _u -_ _<u>\x</u>_ = _- \_ . Then, evaluating _p_ in the left-hand side of (15) yields 

( _u -_ _<u>\x</u>_ )( _u -_ _<u>\x</u>_ ) = _- \_ <u>(</u> _u -_ _<u>\x</u>_ ) _> - \_ <u>(</u> _xt -_ _<u>\x</u>_ ) = _- \x_ ( _t -_ _<u>\</u>_ <u>)</u> and so _p_ violates (15). 

(12): Easily checked directly. 

(13) _,_ (15): As the definitions of _x_<sup>_\epsilon_</sup> _i_<sup>,</sup><sup>_u\epsilon_</sup> _i_<sup>,and</sup><sup>_t\epsilon_</sup> _i_<sup>arethesameasinCase(a),theargu-</sup> ments in that case imply _p_<sup>_\epsilon_</sup> _i_<sup>satisfies(13)and(15)for</sup><sup>_\epsilon\in_(0</sup><sup>_,_1).</sup> _Case_ (d): _y_ + _u_ = 0 _, z_ + _x_ = 1 _, and y - \beta z_ = 0. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>=</sup> ( _x_<sup>_\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> _x_<sup>_\epsilon_</sup> _i_<sup>:=</sup><sup>_x-\delta i,u\epsilon_</sup> _i_<sup>:=</sup><sup>_u-\delta i_</sup> _\beta , yi_<sup>_\epsilon_:=</sup><sup>_y_+</sup><sup>_\delta i_</sup> _\beta , zi_<sup>_\epsilon_:=</sup><sup>_z_+</sup><sup>_\delta i,t\epsilon_</sup> _i_<sup>:=</sup><sup>_t-\delta i_(</sup> _\beta -_ _<u>\</u>_ <u>)</u> _._ 

(7) _,_ (8) _,_ (9): Easily checked directly. 

(10): (10) is satisfied strictly by _p_ by the same argument as in the previous case. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 19 -->

1600 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

- (12): We show that _<u>\gamma x</u> - u >_ 0, i.e., (12) is satisfied strictly by _p_ . Indeed, the three equations in this case imply that _\beta x - u_ = _\beta_ . Thus, 

_<u>\gamma x</u> - u_ = _<u>\gamma x</u> - \beta x_ + _\beta_ = _<u>\gamma x</u>_ + (1 _- x_ ) _\beta >_ 0 _._ 

- (13): Shown directly by 



- (15): As _y_ = _\beta z_ and _z >_ 0, this implies _y >_ 0 and in turn _u <_ 0. Thus, _u -_ _<u>\x <</u> - \x_ and so, for _\epsilon >_ 0 small enough, also _u_<sup>_\epsilon_</sup> _i_<sup>_-_</sup><sup>_<u>\</u>_</sup> _x_<sup>_\epsilon_</sup> _i_<sup>_<- \_</sup> _x_<sup>_\epsilon_</sup> _i_<sup>.Combining this with (37)</sup> yields 



**4.3. Proof of Theorem 15.** We now state and prove the two main lemmas that support the proof of Theorem 15. 

   - Lemma 22. _Suppose_ _<u>\</u> <_ _<u>\gamma <</u>_ 0 _and_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>2</sup> _with_ 

- 0 _< x <_ 1 _and_ _<u>\</u> < t <_ _<u>\gamma .</u> If u < xt, then p is not an extreme point of R_<sup>2</sup> _._ 

_Proof._ First, we show that _p_ satisfies (25) with strict inequality. Observe that the inequality (29) is valid for any point in _R_<sup>2</sup> . Thus, 





When _u < xt_ , the inequality (25) is satisfied with strict inequality, just as (15) is satisfied by strict inequality when _u < xt_ and _<u>\gamma ></u>_ 0. As the substitution of (25) for (15) is the only difference between the sets _R_<sup>2</sup> and _R_<sup>1</sup> , the arguments of Lemma 20 apply directly to this case, and we can conclude that if _u < xt_ , 0 _< x <_ 1, and _<u>\</u> < t <_ _<u>\gamma</u>_ <u>,</u> then _p_ is not an extreme point of _R_<sup>2</sup> . 

   - Lemma 23. _Suppose_ _<u>\</u> <_ _<u>\gamma <</u>_ 0 _and_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>2</sup> _with_ 

- 0 _< x <_ 1 _and_ _<u>\</u> < t <_ _<u>\gamma .</u> If u > xt, then p is not an extreme point of R_<sup>2</sup> _._ 

_Proof._ This proof has the same structure as the proof of Lemma 20. First, by Proposition 19, _u > xt_ implies that _p_ satisfies (11), (14), and (24) with strict inequality. Also, as _<u>\gamma <</u>_ 0, it follows from _u \leq_ _<u>\gamma x</u>_ and _x >_ 0 that _u <_ 0. It remains to show that the points _p_<sup>_\epsilon_</sup> _i_<sup>arefeasiblefortheinequalities(7)--(10),(12),(13),and(25).We</sup> consider four cases. 

_Case_ (a): _y_ + _u <_ 0. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> _x_<sup>_\epsilon_</sup> _i_<sup>:= (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_) +</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon x,u\epsilon_</sup> _i_<sup>:=</sup> _<u>\gamma</u>_ (1 _- \alpha i_<sup>_\epsilon_) +</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon u,y_</sup> _i_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon y,_</sup> _zi_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon z,_</sup> _t_<sup>_\epsilon_</sup> _i_<sup>:= (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_</sup><sup><u>)</u></sup> _<u>\gamma</u>_ + _\alpha i_<sup>_\epsilon t._</sup> 

(7): Satisfied strictly by _p_ by the assumption of this case. (8)--(10): Easily checked directly. (12): Shown directly by 



Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 20 -->

1601 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

(13): Shown directly by 



(25): Using (38) and (39), we get 

where the last equation follows from (40). _Case_ (b): _z_ + _x <_ 1. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> _x_<sup>_\epsilon_</sup> _i_<sup>:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon x,u_</sup> _i_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon u,y_</sup> _i_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon y,z_</sup> _i_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon z,t_</sup> _i_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon t_+ (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_</sup><sup><u>)</u></sup><sup>_<u>\</u>_</sup> _._ 

(7): Easily checked directly. 

(8): Satisfied strictly by _p_ by the assumption of this case. (9) _,_ (10) _,_ (12): Easily checked directly. (13): Shown directly by 



(25): Shown directly by 

<u>(</u> _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _yi_<sup>_\epsilon_+</sup><sup>_<u>\</u>_</sup> <u>(</u> _<u>\gamma x</u>_<sup>_\epsilon_</sup> _i_<sup>_-u_</sup> _i_<sup>_\epsilon_) +</sup> _\beta_ ( _u_<sup>_\epsilon_</sup> _i_<sup>_-_</sup><sup>_<u>\</u>_</sup> _x_<sup>_\epsilon_</sup> _i_<sup>)</sup> = _\alpha i_<sup>_\epsilon_</sup> \bigl( ( _<u>\gamma</u> -_ _<u>\</u>_ <u>)</u> _y_ + _<u>\</u>_ <u>(</u> _<u>\gamma x</u> - u_ ) + _\beta_ ( _u -_ _<u>\x</u>_ )\bigr) _\leq \alpha i_<sup>_\epsilon_</sup> _\beta_ ( _t -_ _<u>\</u>_ <u>) =</u> _\beta_ ( _t_<sup>_\epsilon_</sup> _i_<sup>_-_</sup><sup>_<u>\</u>_</sup> ) _,_ where the last equation follows as in (41). _Case_ (c): _y - \beta z <_ 0 and _<u>\z</u> - y <_ 0. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>=(</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),</sup> where, for _i_ = 1 _,_ 2, _x_<sup>_\epsilon_</sup> _i_<sup>:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon x,u\epsilon_</sup> _i_<sup>:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon u,y_</sup> _i_<sup>_\epsilon_:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon y,z_</sup> _i_<sup>_\epsilon_:= (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_) +</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon z,t\epsilon_</sup> _i_<sup>:=</sup><sup>_\alpha_</sup> _i_<sup>_\epsilon t_+ (1</sup><sup>_-\alpha_</sup> _i_<sup>_\epsilon_</sup><sup><u>)</u></sup><sup>_<u>\</u>_</sup> _._ Then, it is easily seen by construction that _p_<sup>_\epsilon_</sup> _i_<sup>satisfies(8)forany</sup><sup>_\epsilon\in_(0</sup><sup>_,_1),</sup><sup>_i_= 1</sup><sup>_,_2.</sup> As the definitions of _x_<sup>_\epsilon_</sup> _i_<sup>,</sup><sup>_u\epsilon_</sup> _i_<sup>,</sup><sup>_y_</sup> _i_<sup>_\epsilon_,and</sup><sup>_t\epsilon_</sup> _i_<sup>arethesameasinCase(b),theargumentsof</sup> Case (b) apply for all inequalities that do not contain the variable _z_ . This just leaves (9) and (10), which by assumption are satisfied strictly by _p_ , and so the proof for this case is complete. _Case_ (d): _y_ + _u_ = 0 _, z_ + _x_ = 1 _, and either y - \beta z_ = 0 _or_ _<u>\z</u> - y_ = 0. For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> 



(7)--(10): Easily checked directly. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 21 -->

1602 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

- (12): We show that _p_ satisfies (12) strictly. Suppose for the purpose of contradiction that _<u>\gamma x</u> - u_ = 0. Then, 



where we have used _y_ + _\beta x_ = _\beta z_ + _\beta x_ = _\beta_ . Thus, when _<u>\gamma x</u> - u_ = 0 then (25) is violated, and hence we conclude that (12) is satisfied strictly by _p_ . 

(13): We show that _p_ satisfies (13) strictly. Indeed, as _y_ = _- u_ , we find that 



since _<u>\gamma <</u>_ 0 and _<u>\x</u> - u <_ 0. Thus, rearranging inequality (25) yields 



which shows (13) is satisfied strictly by _p_ . (25): Shown directly by 



**4.4. Proof of Theorem 16.** We now state and prove the two main lemmas that support the proof of Theorem 16. We prepare the proofs with the following simple proposition. 

Proposition 24. _Let_ _<u>\</u> <_ 0 _. If p \in R_<sup>3</sup> _, then p satisfies the following inequality:_ 



_In addition, if p satisfies_ (7) _,_ (8) _,_ (10) _, and_ (11) _at equality, then it satisfies_ (42) _at equality._ 

Lemma 25. _Suppose_ 0 _<_ _<u>\</u> <_ _<u>\gamma</u> and_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>3</sup> _with_ 0 _< x <_ 1 _and_ _<u>\</u> < t <_ _<u>\gamma .</u> If u < xt, then p is not an extreme point of R_<sup>3</sup> _._ 

_Proof._ This proof has the same structure as the proof of Lemma 20. By Proposition 19, _p_ satisfies (12), (13), and (15) with strict inequality. Also, as _u \geq_ _<u>\x ></u>_ 0, (7) implies that _y <_ 0 _\leq \beta z_ , and hence _p_ satisfies (9) with strict inequality. In addition, by (31), 



as _<u>\gamma</u> - t >_ 0 and _<u>\</u> -_ _<u>\</u> > - \_ because _<u>\</u> >_ 0, and so _p_ satisfies (14) with strict inequality. It remains to show that the points _p_<sup>_\epsilon_</sup> _i_<sup>satisfy(7),(8),(10),(11),and(31)</sup> for _\epsilon_ small enough. We consider four cases. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 22 -->

1603 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 



(7): Satisfied strictly by _p_ by the assumption of this case. 

(8) _,_ (10) _,_ (11): Easily checked directly. (31): Shown directly by 



Then, _p_<sup>_\epsilon_</sup> _i_<sup>iseasilyseentosatisfy(7),(10),and(11)forany</sup><sup>_\epsilon\in_(0</sup><sup>_,_1).(8)issatisfied</sup> strictly by the assumption of this case. In addition, as the definitions of _u_<sup>_\epsilon_</sup> _i_<sup>,</sup><sup>_x\epsilon_</sup> _i_<sup>,and</sup> _t_<sup>_\epsilon_</sup> _i_<sup>arethesameasinCase(a),(31)issatisfiedby</sup><sup>_p\epsilon_</sup> _i_<sup>for</sup><sup>_i_= 1</sup><sup>_,_2andany</sup><sup>_\epsilon\in_(0</sup><sup>_,_1).</sup> _Case_ (c): _y > \z_ . For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),where,for</sup><sup>_i_= 1</sup><sup>_,_2,</sup> 



Then, _p_<sup>_\epsilon_</sup> _i_<sup>iseasilyseentosatisfy(7),(8),and(11)forany</sup><sup>_\epsilon\in_(0</sup><sup>_,_1).(10)issatisfied</sup> strictly by the assumption of this case. In addition, as the definitions of _u_<sup>_\epsilon_</sup> _i_<sup>,</sup><sup>_x\epsilon_</sup> _i_<sup>,and</sup> _t_<sup>_\epsilon_</sup> _i_<sup>arethesameasinCase(a),(31)issatisfiedby</sup><sup>_p\epsilon_</sup> _i_<sup>for</sup><sup>_i_= 1</sup><sup>_,_2andany</sup><sup>_\epsilon\in_(0</sup><sup>_,_1).</sup> _Case_ (d): _y_ + _u_ = 0, _z_ + _x_ = 1, and _y_ = _<u>\z</u>_ . For _\epsilon >_ 0, define _p_<sup>_\epsilon_</sup> _i_<sup>= (</sup><sup>_x\epsilon_</sup> _i_<sup>_, u\epsilon_</sup> _i_<sup>_, y_</sup> _i_<sup>_\epsilon , z_</sup> _i_<sup>_\epsilon , t\epsilon_</sup> _i_<sup>),</sup> where, for _i_ = 1 _,_ 2, 





(11): We show that (11) is satisfied strictly by _p_ . Indeed, suppose to the contrary that _<u>\x</u> - u_ = 0. Then, by Proposition 24, <u>(</u> _<u>\</u> -_ _<u>\</u>_ <u>)</u> _x_ = _- \_ . Thus, using _u < xt_ , _<u>\</u> >_ 0, and _- \ >_ 0, 



and hence (31) is violated. Thus, (11) is satisfied strictly by _p_ . 

(31): Since _u > xt_ and Proposition 24 we show the validity of (31) by 



Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 23 -->

1604 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

Lemma 26. _Suppose_ 0 _<_ _<u>\</u> <_ _<u>\gamma</u> and_ _<u>\</u> <_ 0 _< \beta . Let p_ = ( _x, u, y, z, t_ ) _\in R_<sup>3</sup> _with_ 0 _< x <_ 1 _and_ _<u>\</u> < t <_ _<u>\gamma .</u> If u > xt, then p is not an extreme point of R_<sup>3</sup> _._ 

_Proof._ Using _<u>\</u> -_ _<u>\</u> >_ 0, we have 



by (42) in Proposition 24. 

When _u > xt_ , the inequality (31) is satisfied with strict inequality, just as (24) is satisfied by strict inequality when _u > xt_ and _<u>\</u> <_ 0 as in Case 1. As the substitution of (31) for (24) is the only difference between the sets _R_<sup>3</sup> and _R_<sup>1</sup> , Lemma 21 applies directly to this case, and we can conclude that if _u > xt_ , 0 _< x <_ 1, and _<u>\</u> < t <_ _<u>\gamma</u>_ , then _p_ is not an extreme point of _R_<sup>3</sup> . 

**5. Computational results.** In this section, we present results from preliminary computational experiments conducted on three classes of test instances. We show that the proposed inequalities indeed strengthen the relaxation of the _pq_ -formulation on many instances, and, for one class of instances, are able to speed up the global solution process, especially on sparse instances. 

**5.1. Computational setup.** The experiments were conducted on a cluster with 64bit Intel Xeon X5672 CPUs at 3 _._ 2 GHz with 12 MB cache and 48 MB main memory. To limit the impact of variability in machine performance, e.g., by cache misses, we run only one job on each node at a time. 

The model is implemented in the GAMS language and processed with GAMS version 24.7.1. The _pq_ -formulation is solved to global optimality with \sansS \sansC \sansI \sansP version 3.2, which uses CPLEX 12.6.3 as the LP solver and Ipopt 3.12 as the local NLP solver. The relaxations, which are LPs or SOCPs, are solved with CPLEX 12.6.3. We use the predefined time limit of 1000 seconds and use an absolute gap of 0 _._ 0 and a relative gap of 10<sup>_-_6</sup> as termination criteria (GAMS options `\ttO \ttP \ttT \ttC \ttA` = 0 _._ 0 and `\ttO \ttP \ttT \ttC \ttR` = 10<sup>_-_6</sup> ). 

**5.2. Adding the inequalities.** Recall that the initial step to construct the 5-variable relaxation was to focus on a (attribute, pool, output) tuple and extend the model by the aggregated variables _u, x, z, y, t_ for each such tuple. We follow this approach in the implementation. We extend the model by the aggregated variables and rely on the solver to replace or disaggregate the variables in the constraints if it is considered advantageous. We add the linear inequalities whenever they are valid. (Specifically, (25) is added whenever _\beta >_ 0 and (31) is added whenever _<u>\</u> <_ 0.) Inequalities (15) and (24) are second-order cone representable and could in principle be added directly as second-order cone constraints. We found, however, that solving the relaxation as a second-order cone problem was time-consuming. Thus, in our implementation we add linear gradient inequalities to approximate these constraints. Specifically, we begin with the McCormick relaxation of the _pq_ -formulation, then add linear gradient inequalities for any of the violated nonlinear inequalities, re-solve the LP relaxation, and repeat until no additional violated inequalities are found. The major advantage of this implementation is that all relaxations are then LPs and thus solved very efficiently. We separate the inequalities only at the root node of the spatial branch-andbound algorithm. More precisely, we set up the separation loop for both inequalities and separate until the absolute violation of inequalities (15) and (24) are below 10<sup>_-_4</sup> and 10<sup>_-_5</sup> , respectively. Then we pass the _pq_ -formulation and all inequalities that have been separated to \sansS \sansC \sansI \sansP and solve the problem globally. The separation therefore 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 24 -->

1605 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

Table 2 

_Results on GAMSLIB instances where the pq-formulation does not provide the optimum._ 

|Instance|Gra|ph|_pq_|||_pq_<sup>+</sup>||Opt|
|---|---|---|---|---|---|---|---|---|
||Nodes|Arcs|Absolute|Gap|Absolute|Gap|Closed||
|adhya1|11|13|-766.3|39.4 \%|-697.0|26.8 \%|32.0 \%|-549.8|
|adhya2|11|13|-570.8|3.8 \%|-568.3|3.4 \%|11.8 \%|-549.8|
|adhya3|15|20|-571.3|1.8 \%|-570.7|1.7 \%|6.3 \%|-561.0|
|adhya4|15|18|-961.2|9.5 \%|-955.4|8.9 \%|7.0 \%|-877.6|
|bental4|7|4|-550.0|22.2 \%|-450.0|0.0 \%|100.0 \%|-450.0|
|haverly1|6|6|-500.0|25.0 \%|-400.0|0.0 \%|100.0 \%|-400.0|
|haverly2|6|6|-1000.0|66.7 \%|-600.0|0.0 \%|100.0 \%|-600.0|
|haverly3|6|6|-800.0|6.7 \%|-791.7|5.6 \%|16.7 \%|-750.0|



does not make use of any model changes or strengthening that \sansS \sansC \sansI \sansP performs during preprocessing or from propagations during its own cutting plane loop. 

In the following we use _pq_ -relaxation to refer to the McCormick relaxation of the _pq_ -formulation. The relaxation that arises by strengthening the _pq_ -relaxation with our valid inequalities is called _pq_<sup>+</sup> -relaxation. 

**5.3. Instances.** We perform experiments on three sets of instances: the pooling instances from the GAMSLIB [20], new instances that we randomly generated based on structures from the GAMSLIB instances, and the ``randstdlib"" instances created in [16]. The GAMSLIB instances are encoded in the `\ttp \tto \tto \ttl` model as different cases yielding 14 instances. All of them were first presented in scientific publications about the pooling problem. It comprises three instances on the original network from Haverly [24, 25]. Furthermore, it contains instances from the publications [18, 8, 1, 4]. 

The second class of instances are generated in the following way. The basis are copies of the Haverly instances. The resulting disconnected graphs are then supplemented by randomly adding a specific number of admissible edges in a pooling network. As the resulting network might still be disconnected, the first edges are chosen to connect two disconnected components until the graph is connected. As the GAMSLIB includes three instances of the Haverly network with different parameters, the distribution among the three Haverly instances is sampled randomly. Next, for each copy a factor _\phi \in_ [0 _._ 5 _,_ 2] is sampled uniformly and all concentration parameters, i.e., _\lambda ik_ and _<u>\jkmu</u>_ , of that copy are scaled by _\phi_ . Lower bounds on the concentration are not used in these instances but could be sampled and handled in the separation in a similar way. 

We generated instances with 10, 15, and 20 copies of the Haverly network. The number of edges to be added are multiples of the number of copies of the Haverly network. For each such pair of the number of copies and number of additional edges, we sample 10 instances. In total 180 instances are generated. 

The new instances and the scripts to create them are available online.<sup>1</sup> 

**5.4. Results.** First, we consider the 14 GAMSLIB instances. For six instances the _pq_ -relaxation provides the optimal bound and hence these instances are not considered anymore. Table 2 shows results on the remaining eight GAMSLIB instances. Along with the size of the graph in terms of the number of nodes and arcs, Table 2 presents the value of the different relaxations and their gaps. The column ``Opt"" 

> 1https://github.com/poolinginstances/poolinginstances, commit `\tte \ttfive \ttzero \tta \tttwo \ttc \ttthree \ttone \ttc \tte \tte \ttd` . 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 25 -->

1606 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

Table 3 _Results on randomly generated instances._ 

|Cop.||Graph||Gap|[\%]||Globa|l _pq_||Glo|bal _pq_<sup>+</sup>||
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||_|V |_|_|A| _|_|A_<sup>+</sup>_|_|_pq_|_pq_<sup>+</sup>|TL|Time|Nodes|TL|Time|Nodes|Cuts|
|10|60|70|10|13.0|3.2|0|5.0|7098.1|0|1.8|213.9|31.1|
||60|80|20|8.3|3.8|0|3.4|3011.6|0|3.4|727.0|26.5|
||60|90|30|4.7|2.9|0|3.1|1397.2|0|3.2|371.4|16.5|
||60|100|40|3.0|1.9|0|2.3|993.2|0|4.1|530.4|14.7|
||60|110|50|2.6|2.1|0|3.3|1034.4|0|6.0|665.9|9.1|
||60|120|60|3.3|2.4|0|6.3|2320.4|0|9.3|1511.6|11.1|
|15|90|105|15|10.6|3.2|0|63.0|106880.6|0|7.0|2023.2|44.5|
||90|120|30|7.2|3.3|1|53.2|40031.5|1|20.0|3480.5|32.4|
||90|135|45|4.9|3.4|1|36.6|24087.1|0|31.0|8202.0|26.2|
||90|150|60|4.1|3.0|1|33.4|19234.3|0|24.0|5043.2|22.1|
||90|165|75|3.3|2.5|0|21.2|13919.3|0|37.1|10576.1|19.2|
||90|180|90|3.8|3.0|1|47.4|21998.2|1|51.8|8300.6|17.5|
|20|120|140|20|13.4|4.3|9|993.9|1655439.0|1|44.3|7327.0|57.9|
||120|160|40|6.0|2.9|4|296.9|175642.9|3|116.8|18319.4|46.6|
||120|180|60|4.5|2.8|5|287.6|84123.7|4|213.3|29497.7|36.4|
||120|200|80|4.1|2.8|2|84.3|40476.0|2|68.5|12186.5|30.2|
||120|220|100|3.1|2.3|3|159.1|44945.7|3|142.3|20325.7|27.2|
||120|240|120|2.5|2.0|2|187.5|69610.8|3|224.1|36090.3|18.9|
|Total|--|--|--|5.7|2.9|29|37.1|12685.7|18|25.0|3108.0|24.5|



shows the global optimum computed by solving the nonconvex _pq_ -formulation. The instances are small, but the results are encouraging. Our relaxation gives a stronger dual bound on all instances compared to the _pq_ -relaxation and on three instances the gap is closed completely. 

Table 3 presents a summary of the results on the new larger randomly generated networks. Results for every individual instance are available online.<sup>2</sup> The instances are grouped by the number of copies of the Haverly network (first column) and by the number of edges that have been added to the network (column _| A_<sup>+</sup> _|_ ). Each row thus provides aggregated results over 10 instances. The last row represents the total over all instances. The group of columns labeled with ``Graph"" shows statistics about the graphs. Besides the number of random arcs added _| A_<sup>+</sup> _|_ , the number of nodes _| V |_ and arcs _| A|_ is shown. The numbers are identical within each group of instances. The following columns present the average gap for the _pq_ -relaxation and the _pq_<sup>+</sup> -relaxation. For both approaches the gap is computed with respect to the best known primal bound for the problem and thus reflects only differences in the dual bound. Finally, the last two groups of columns show statistics about the global solution process using the _pq_ -formulation and _pq_<sup>+</sup> -relaxation at the root. We report the number of instances that were terminated due to the time limit (column ``TL""), time, and number of nodes. For time and nodes, the shifted geometric mean with shift 2 and 100, respectively, is used to aggregate the results. Furthermore, only instances where both approaches finished within the time limit are considered in the computation of the number of nodes. For _pq_<sup>+</sup> , the separation time for the nonlinear inequalities is taken into account by adding it to the time \sansS \sansC \sansI \sansP needed to solve the problem. The number of cuts added to the _pq_<sup>+</sup> -relaxation is reported in the last column. The number of rounds of cuts varied between three and 10. 

The _pq_<sup>+</sup> -relaxation is effective in reducing the root gap, leaving an average gap of 2 _._ 9 \% compared to the 5 _._ 7 \% of the _pq_ -relaxation. The _pq_<sup>+</sup> -relaxation performs es- 

2https://github.com/poolinginstances/poolinginstances. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 26 -->

1607 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

Table 4 _Lower bounds results for ``randstd"" instances._ 

|**Instance**|_zpq_|_zpq_+|_z_<sup>_\scrR_2</sup> **[22]**|
|---|---|---|---|
|randstd12|-58120.52|-58087.45|-57970.40|
|randstd16|-65639.73|-65625.47|-65517.76|
|randstd22|-67432.81|-67375.59|-67432.81|
|randstd33|-79802.52|-79792.54|-79802.52|
|randstd49|-102149.28|-102128.16|-102149.28|
|randstd50|-143113.27|-143053.32|-142725.99|
|randstd58|-107353.46|-107206.87|-107353.46|



pecially well on instances with sparse networks. This is expected, since the relaxation provides the optimal dual bound on two of the three Haverly instances (see Table 2) that we used to construct the random instances. All but one instance of the test set experienced an improvement of the dual bounds due to the additional inequalities. The most notable effect of the stronger root bound is on the number of branch and bound nodes needed to solve an instance to global optimality. The shifted geometric mean of the nodes is reduced from 12685 to 3108, a reduction of 75 \% over the full set of instances. While reductions are stronger on sparse instances, significant reductions are observed among all classes of instances. In terms of time to optimality, the stronger relaxation pays off only for sparse instances. As the instances become denser, the _pq_ -formulation achieves better running times in the shifted geometric mean. Over all instances, however, the shifted geometric mean is reduced from 37.1 to 25.0 seconds. A significant portion of this improvement comes from instances with 20 Haverly networks and only 20 additional edges. From the 10 instances of this class, only one instance is solved within the time limit (in 940 seconds) by the _pq_ -formulation while all but one are solved using the _pq_<sup>+</sup> -relaxation. The dual bound is exactly the problem for the _pq_ -formulation on these instances. The approach with the _pq_ -formulation found an optimal solution always within the first 184 seconds of the optimization and then used a massive amount of branching nodes to close the gap. Overall, _pq_<sup>+</sup> solves 11 instances more within the time limit than the _pq_ -formulation. 

For the ``randstdlib"" instances, we found that the relaxation bound was not significantly impacted by the new inequalities in 43 of the 50 instances. Table 4 presents the relaxation bounds using _pq_ -formulation and _pq_<sup>+</sup> -relaxation on the instances for which the bound improvement was greater than 0.01\%. For comparison, the formulation RLT1 proposed in [22] yielded no improvement in the lower bound on any of these instances, and column _z_<sup>_\scrR_2</sup> in Table 4 reports the bounds obtained by formulation RLT2 in [22] on these instances. We have not reported the bounds on 11 instances in which our valid inequalities showed no improvement but _z_<sup>_\scrR_2</sup> is reported to improve modestly on _zpq_ in [22]. Thus, formulation RLT2 usually yields the same or better lower bounds than our valid inequalities, although Table 4 indicates that it does not strictly dominate the bound from our valid inequalities, indicating that further improved bounds might be obtained by combining the two relaxations. Since the bound improvements from our valid inequalities are relatively small on these instances, we do not report results using these inequalities within branch-and-bound, as we do not expect any improvements in computation time. 

**6. Conclusions.** We have derived new valid inequalities for the pooling problem by studying a set defined by a single product, a single pool, and a single attribute and performing a variable aggregation. Since we have also shown that these inequalities 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 27 -->

1608 

LUEDTKE, D'AMBROSIO, LINDEROTH, AND SCHWEIGER 

define the convex hull in many cases, further improvements to the relaxation of the pooling problem will need to consider more aspects of the problem. For example, still with a fixed attribute _k_ , output _j_ , and pool _\ell_ , one may consider studying valid inequalities for a set in which the variables _xij_ , _wi\ell j_ , and _qi\ell_ for _i \in I_ are included, rather than being summarized in the variables _zi\ell_ , _tk\ell_ and _uk\ell j_ . Alternatively, one may still use these summary variables, but study a set that includes multiple pools. The latter approach may yield further improved relaxations, since it avoids the need to treat all flows to the fixed product that pass through pools other than the fixed pool as bypass flows. 

**Acknowledgment.** The authors thank Stefan Vigerske for his help and suggestions on the implementation of the separation procedure in the GAMS environment. 

## REFERENCES 

- [1] N. Adhya, M. :Lawarmalani, and N. V. Sahinidis, _A Lagrangian approach to the pooling problem_ , Ind. Eng. Chem. Res., 38 (1999), pp. 1956--1972. 

- [2] M. Alfaki and D. Haugland, _A multi-commodity flow formulation for the generalized pooling problem_ , J. Global Optim., 56 (2013), pp. 917--937. 

- [3] M. Alfaki and D. Haugland, _Strong formulation for the pooling problem_ , J. Global Optim., 56 (2013), pp. 897--916. 

- [4] C. Audet, J. Brimberg, P. Hansen, S. L. Digabel, and N. Mladenovic, _Pooling problem: Alternate formulations and solution methods_ , Manag. Sci., 50 (2004), pp. 761--776. 

- [5] M. Bagajewicz, _A review of recent design procedures for water networks in refineries and process plants_ , Comput. Chem. Eng., 24 (2000), pp. 2093--2113. 

- [6] T. E. Baker and L. S. Lasdon, _Successive linear programming at Exxon_ , Manag. Sci., 31 (1985), pp. 264--274. 

- [7] R. Baltean-Lugojan and R. Misener, _Piecewise parametric structure in the pooling problem: From sparse strongly-polynomial solutions to NP-hardness_ , J. Global Optim., 71 (2018), pp. 655--690, https://doi.org/10.1007/s10898-017-0577-y. 

- [8] A. Ben-Tal, G. Eiger, and V. Gershovitz, _Global minimization by reducing the duality gap_ , Math. Program., 63 (1994), pp. 193--212. 

- [9] N. Boland, T. Kalinowski, and F. Rigterink, _New multicommodity flow formulations for the pooling problem_ , J. Global Optim., 66 (2016), pp. 669--710. 

- [10] N. Boland, T. Kalinowski, and F. Rigterink, _A polynomially solvable case of the pooling problem_ , J. Global Optim., 67 (2017), pp. 621--630. 

- [11] F. Ceccon, G. Kouyialis, and R. Misener, _Using functional programming to recognize named structure in an optimization problem: Application to pooling_ , AIChE J., 62 (2016), pp. 3085--3095. 

- [12] T. Christof and A. L\"obel, _PORTA---POlyhedral Reprentation Transformation Algorithm_ , 2009, http://porta.zib.de. 

- [13] C. D'Ambrosio, J. T. Linderoth, and J. Luedtke, _Valid inequalities for the pooling problem with binary variables_ , in Proceedings of the 15th International IPCO Conference, Springer, New York, 2011, pp. 117--129. 

- [14] C. W. DeWitt, L. S. Lasdon, A. D. Waren, D. A. Brenner, and S. A. Melhem, _OMEGA: An Improved Gasoline Blending System for Texaco_ , Interfaces, 19 (1989), pp. 85--101. 

- [15] S. Dey, B. Kocuk, and A. Santana, _Convexifications of rank-one-based substructures in QCQPs and applications to the pooling problem_ , J. Global Optim., 77 (2020), pp. 227--272, https://link.springer.com/article/10.1007/s10898-019-00844-4?shared-article-renderer. 

- [16] S. S. Dey and A. Gupte, _Analysis of MILP techniques for the pooling problem_ , Oper. Res., 63 (2015), pp. 412--427. 

- [17] C. A. Floudas and A. Aggarwal, _A decomposition strategy for global optimum search in the pooling problem_ , ORSA J. Comput., 2 (1990), pp. 225--235. 

- [18] L. Foulds, D. Haugland, and K. Jornsten, _A bilinear approach to the pooling problem_ , Optimization, 24 (1992), pp. 165--180. 

- [19] H. Friber and E. Anderson, _Progress on the Pooling Problem and New Reformulation Techniques_ , 2018, https://themosekblog.blogspot.com/2018/03/progress-on-pooling-problemand-new.html. 

- [20] GAMS Model Library, http://www.gams.com/modlib/modlib.htm. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.

<!-- page 28 -->

1609 

NONLINEAR RELAXATIONS OF THE POOLING PROBLEM 

- [21] A. Gupte, _Mixed Integer Bilinear Programming with Applications to the Pooling Problem_ , PhD thesis, Georgia Institute of Technology, 2012. 

- [22] A. Gupte, S. Ahmed, S. S. Dey, and M. S. Cheon, _Relaxations and discretizations for the pooling problem_ , J. Global Optim., 67 (2017), pp. 631--669. 

- [23] D. Haugland, _The computational complexity of the pooling problem_ , J. Global Optim., 64 (2015), pp. 199--215. 

- [24] C. A. Haverly, _Studies of the behavior of the recursion for the pooling problem_ , SIGMAP Bull., 25 (1978), pp. 19--28. 

- [25] C. A. Haverly, _Behaviour of the recursion model---More studies_ , SIGMAP Bull., 26 (1979), pp. 12--28. 

- [26] J. Kallarath, _Mixed integer optimization in the chemical process industry: Experience, potential and future perspectives_ , Chem. Eng. Res. Des., 78 (2000), pp. 809--822. 

- [27] G. P. McCormick, _Computability of global solutions to factorable nonconvex programs: Part_ I _---Convex underestimating problems_ , Math. Program., 10 (1976), pp. 147--175. 

- [28] C. A. Meyer and C. A. Floudas, _Global optimization of a combinatorially complex generalized pooling problem_ , AIChE J., 52 (2006), pp. 1027--1037. 

- [29] R. Misener and C. Floudas, _Advances for the pooling problem: Modeling, global optimization, and computational studies_ , Appl. Comput. Math., 8 (2009), pp. 3--22. 

- [30] R. Misener and C. A. Floudas, _Global optimization of large-scale generalized pooling problems: Quadratically constrained minlp models_ , Ind. Eng. Chem. Res., 49 (2010), pp. 5424-5438. 

- [31] R. Misener, C. E. Gounaris, and C. A. Floudas, _Mathematical modeling and global optimization of large-scale extended pooling problems with the (EPA) complex emissions constraints_ , Comput. Chem. Eng., 34 (2010), pp. 1432--1456. 

- [32] R. Misener, J. P. Thompson, and C. A. Floudas, _APOGEE: Global optimization of standard, generalized, and extended pooling problems via linear and logarithmic partitioning schemes_ , Comput. Chem. Eng., 35 (2011), pp. 876--892. 

- [33] T. Nguyen, J. Richard, and M. Tawarmalani, _Deriving convex hulls through lifting and projection_ , Math. Program., 169 (2018), pp. 377--415. 

- [34] I. Quesada and I. Grossmann, _Global optimization of bilinear process networks with multicomponent flows_ , Comput. Chem. Eng., 19 (1995), pp. 1219--1242. 

- [35] B. Rigby, L. Lasdon, and A. Waren, _The evolution of Texaco's blending systems: From OMEGA to StarBlend_ , Interfaces, 25 (1995), pp. 64--83. 

- [36] M. Ruiz, O. Briant, J.-M. Clochard, and B. Penz, _Large-scale standard pooling problems with constrained pools and fixed demands_ , J. Global Optim., 56 (2012), pp. 939--956. 

- [37] M. Tawarmalani and N. V. Sahinidis, _Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming: Theory, Algorithms, Software, and Applications_ , Kluwer Academic, Boston, MA, 2002. 

- [38] V. Visweswaran, _MINLP: Applications in blending and pooling problems_ , in Encyclopedia of Optimization, C. A. Floudas and P. M. Pardalos, eds., Springer, New York, 2001, pp. 1399-1405. 

Copyright © by SIAM. Unauthorized reproduction of this article is prohibited.
