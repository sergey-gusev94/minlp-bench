<!-- page 1 -->

J Glob Optim (2013) 56:897–916 DOI 10.1007/s10898-012-9875-6 

# **Strong formulations for the pooling problem** 

**Mohammed Alfaki · Dag Haugland** 

Received: 26 January 2012 / Accepted: 11 February 2012 / Published online: 24 February 2012 © Springer Science+Business Media, LLC. 2012 

**Abstract** The pooling problem is a well-studied global optimization problem with applications in oil refining and petrochemical industry. Despite the strong NP-hardness of the problem, which is proved formally in this paper, most instances from the literature have recently been solved efficiently by use of strong formulations. The main contribution from this paper is a new formulation that proves to be stronger than other formulations based on proportion variables. Moreover, we propose a promising branching strategy for the new formulation and provide computational experiments confirming the strength of the new formulation and the effectiveness of the branching strategy. 

**Keywords** Pooling problem · Bilinear programming · Global optimization · Linear relaxation · Computational complexity 

## **1 Introduction** 

The pooling problem can be considered as an extension of the minimum cost flow problem on networks with three layers of nodes. Raw materials of unequal quality are supplied at the sources, and are first mixed in intermediate nodes (pools). At the terminals, end products are formed by blending the output from the pools, possibly also with direct supply from the sources. The resulting qualities of the end products thus depend on what sources they originate from, and in what proportions. Restrictions, which may vary between the terminals, apply to these qualities. This problem is typically modeled as a bilinear, non-convex 

This research was sponsored by the Norwegian Research Council, Gassco, and Statoil under contract 175967/S30. 

M. Alfaki · D. Haugland (B) Department of Informatics, University of Bergen, P.O. Box 7803, 5020 Bergen, Norway e-mail: dag@ii.uib.no 

M. Alfaki e-mail: mohammeda@ii.uib.no 

123

<!-- page 2 -->

J Glob Optim (2013) 56:897–916 

898 

optimization problem. When the intermediate nodes or pools are not needed, this problem is called the blending problem, which can be formulated as a linear program (LP). A typical pooling problem network is depicted in Fig. 1. 

There are two main categories of formulations for the pooling problem: The P-formulation (Haverly 1978) consists of flow and quality variables, whereas the Q-formulation (Ben-Tal et al. 1994) uses flow proportions instead of quality variables. The Q-formulation has later been shown to perform better when fed into generic branch-and-cut algorithms. Adding new nonlinear constraints to the Q-formulation by means of the reformulation linearization technique (RLT), which was first derived by Quesada and Grossmann (1995) and later refined by Sherali et al. (1998) and Sherali and Adams (1999), gives a stronger formulation called the PQ-formulation (Sahinidis and Tawarmalani 2005). 

Many solution techniques for the pooling problem have been proposed in the literature. Generally, these techniques can be classified into local and global optimization techniques. Haverly (1978) studied the method of fixing all quality variables to anticipated values, and then optimize the flow by solving the resulting LP. Next, the flow is fixed to an optimal solution to this LP, and the procedure is repeated until a fix point is reached. It was demonstrated that, even for very small instances, the final solution depends on the initial guess. Audet et al. (2004) also used this method to compute good feasible solutions quickly. 

One of the most frequently used local optimization techniques for the pooling problem is successive linear programming (SLP), which can be regarded as an extension of the method above. It performs in the same manner, except that the bilinear terms are approximated using the Taylor’s first order expansion in both variables rather than a function in only one of the variables (Baker and Lasdon 1985; Griffith and Stewart 1961; Haverly 1979; Palacios-Gomez et al. 1982; Sarker and Gunn 1997; Zhang et al. 1985). A more advanced local method based on the generalized Benders decomposition was proposed by Floudas and Aggarwal (1990a). 

The first approach for the pooling problem that guarantees convergence to a global solution was the Global Optimization Algorithm (GOP) (Floudas and Visweswaran 1990b; Visweswaran and Floudas 1990), which was based on duality theory and Lagrangian 



**Fig. 1** A typical pooling problem network 

123

<!-- page 3 -->

J Glob Optim (2013) 56:897–916 

899 

relaxation. Other Lagrangian-based techniques have been developed by Ben-Tal et al. (1994), Audet et al. (2000), and Almutairi and Elhedhli (2009). Global techniques based on relaxations by convex and concave envelopes (McCormick 1976) providing lower bounds on the global solution, have been inspired by the work of Al-Khayyal and Falk (1983). Based on this idea, a pooling problem algorithm using a standard branching step of branch-and-bound global optimization was first given by Foulds et al. (1992). Sahinidis and Tawarmalani (2005) applied their branch-and-reduce algorithm, which is implemented in the generic global optimization code (BARON) (Sahinidis 1996), to the PQ-formulation. When applying their code to standard instances from the literature, they were able to reduce the running time and the size of the search tree significantly. 

In the last decade, most of the progress in the pooling problem has been achieved by integrating different relaxation techniques into global optimization algorithms such as branch-and-bound. These relaxation techniques include the reduced reformulation linearization technique (Liberti and Pantelides 2006) and the piecewise linear relaxation (Gounaris et al. 2009). To tighten the linear relaxation, the technique is incorporated in a special branchand-boundalgorithm,andmayautomaticallyreplacesomeofthebilinearconstraintsbylinear ones. 

The literature also shows some formulations of extensions of the pooling problem. A hybrid formulation with both quality and proportion variables for a generalization where arcs between pools exist was proposed by Audet et al. (2004). Mixed integer nonlinear formulations for another generalization involving decisions regarding the existence of pools and interconnectivity of the network were proposed by Meyer and Floudas (2006) and Karuppiah and Grossmann (2006). The models have applications in the design of waste-water treatment networks. It is demonstrated that through careful partitioning of the variable domain, the suggested branch-and-bound algorithms for the models converge to the global optimum. Recently, Misener et al. (2010) proposed a formulation for an extended version of the pooling problem that involves complex emission constraints. 

This article is organized as follows: Sect. 2 defines some notation used throughout the text and defines the pooling problem in rigorous terms. In Sect. 3, we prove formally that the pooling problem is strongly NP-hard, and thereby that no compact LP formulation exists unless P = NP. Section 4 presents the PQ-formulation, which is the most successful formulation known to date. In Sect. 5, we extend the idea of Ben-Tal et al. (1994) and Sahinidis and Tawarmalani (2005), and give two new formulations. The first new formulation contrasts the PQ-formulation in that it uses terminal proportions as opposed to source proportions, and is comparable to the PQ-formulation in terms of strength. The second combines source and terminal proportions, and proves to be stronger than both its competitors. In Sect. 6, we describe a branch-and-bound algorithm, including a branching strategy tailored for the strongest new formulation. Section 7 reports results from experiments with BARON and our own algorithm. 

## **2 Notation and preliminaries** 

To say that _x_ is a (non-negative) real vector defined over a set _S_ , we write _x_ ∈ R<sup>_S_</sup> ( _x_ ∈ R+<sup>_S_),</sup> and the component corresponding to _i_ ∈ _S_ is written _xi_ . An analogous notation with multiple subscripts, or a combination of subscripts and superscripts, is used for components of vectors defined over products of sets. 

Consider a directed acyclic graph _D_ = _(N , A)_ with node set _N_ and arc set _A_ , and with = three disjoint sets of nodes _S, I_ , and _T_ where _N_ = _S_ ∪ _I_ ∪ _T_ . For any node _i_ ∈ _N_ , let _Ni_<sup>+</sup> 

123

<!-- page 4 -->

J Glob Optim (2013) 56:897–916 

900 

{ _j_ ∈ _N_ : _(i, j)_ ∈ _A_ } and _Ni_<sup>−</sup> = { _j_ ∈ _N_ : _( j, i)_ ∈ _A_ } denote the sets of out- and in-neighbors of _i_ , respectively. We assume that _S_ and _T_ are non-empty, and refer to them as the sets of _sources_ and _terminals_ , respectively. We also assume that _A_ ⊆ _(S_ × _I )_ ∪ _(S_ × _T )_ ∪ _(I_ × _T )_ , implying _Ns_<sup>−</sup> = ∅∀ _s_ ∈ _S_ and _Nt_<sup>+</sup> = ∅∀ _t_ ∈ _T_ . We refer to all nodes in _I_ as _pools_ . Let _P_ ⊆ _S_ × _I_ × _T_ be the set of paths with two arcs in _D_ . 

We define a finite set of _quality attributes K_ . For each attribute _k_ ∈ _K_ , we associate a real constant with each source and each terminal: Define _qs_<sup>_k_as the</sup><sup>_quality parameter_of attribute</sup> _k_ at source _s_ ∈ _S_ , and define _qt_<sup>_k_as the</sup><sup>_quality bound_of attribute</sup><sup>_k_at terminal</sup><sup>_t_∈</sup><sup>_T_. For each</sup> _i_ ∈ _N_ , we define the constant _flow capacity bi_ , and for each arc _(i, j)_ ∈ _A_ , we define the constant _unit cost ci j_ . Reflecting the cost of purchasing raw material at _s_ and the revenues of selling end products at _t_ , we typically have _csi_ ≥ 0 ≥ _cit_ for all _(s, i, t)_ ∈ _P_ , but the results of the current work do not rely on this assumption. 

Define the _flow polytope F(D, b)_ as the set of _f_ ∈ R+<sup>_A_satisfying</sup> 



For any _f_ ∈ _F(D, b)_ , we say that _w_ ∈ R<sup>_N_×</sup><sup>_K_</sup> is a _quality matrix_ associated with _f_ if the elements of _w_ for all _k_ ∈ _K_ are defined as _wi_<sup>_k_=</sup><sup>_q_</sup> _i_<sup>_k_if</sup><sup>_i_∈</sup><sup>_S_and</sup> 



Hence, for all attributes _k_ ∈ _K_ , the quality _wi_<sup>_k_associated with a node</sup><sup>_i_∈</sup><sup>_N_\</sup><sup>_S_is assumed</sup> to be a weighted average of the quality of entering flow, where the flow values constitute the weights. This interpretation assumes that the total entering flow is non-zero, and otherwise, _wi_<sup>_k_can take an arbitrary value. Any flow on an arc leaving node</sup><sup>_i_gets quality</sup><sup>_w_</sup> _i_<sup>_k_.</sup> The problem can now be defined formally: 

**Problem 1** ( _The pooling problem_ ) Find _f_ ∈ _F(D, b)_ with associated quality matrix _w_ ∈ R<sup>_N_×</sup><sup>_K_</sup> satisfying _wt_<sup>_k_≤</sup><sup>_q_</sup> _t_<sup>_k_</sup> ∀ _t_ ∈ _T, k_ ∈ _K_ , such that<sup>�</sup> _(i, j)_ ∈ _A_<sup>_ci jfi j_is minimized.</sup> 

Some authors give the pooling problem a definition that differs slightly from Problem 1. For instance, both lower and upper bounds on the terminal qualities are introduced by Adhya et al. (1999). This is not an extension of Problem 1, since it can be modeled by introducing a new attribute _k_<sup>′</sup> for each _k_ ∈ _K_ , and letting _qi_<sup>_k_′</sup> = − _qi_<sup>_k_for all</sup><sup>_i_∈</sup><sup>_S_. In the same paper,</sup> bounds on the pool qualities are defined, which leads to an extension of Problem 1. The same can be said about the arc flow bounds and the lower bounds on the node flows introduced by e.g. Audet et al. (2000). However, the extensions mentioned here are rather simple, and are unlikely to affect the conclusions of the present work. 

## **3 Computational complexity** 

Audet et al. (2004) state that the general bilinear programming problem is strongly NP-hard, but does not address the question whether this carries over to the pooling problem. A review 

123

<!-- page 5 -->

J Glob Optim (2013) 56:897–916 

901 

of the comprehensive literature on the pooling problem shows a consensus that the problem, in some sense, is hard to solve. In this section, we express this folklore result in more rigorous terms. 

The _maximum independent vertex set problem_ (MIVS), which is known to be NP-hard (Garey and Johnson 1979), amounts to finding a largest possible subset of the vertices in a simple graph, such that all pairs of vertices in the subset are non-neighbors. 

**Proposition 1** _The pooling problem is strongly NP-hard._ 

_Proof_ The proof is by a polynomial reduction from MIVS. Let _G_ = _(V, E)_ be a simple graph with vertex set _V_ and edge set _E_ . Define the corresponding pooling problem instance _PG_ to consist of _n_ = | _V_ | sources and terminals, one pool, and 2 _n_ quality attributes, and write _S_ = { _sv_ : _v_ ∈ _V_ } _, T_ = { _tv_ : _v_ ∈ _V_ } _, K_ = � _kv_<sup>+:</sup><sup>_v_∈</sup><sup>_V_</sup> � ∪ � _kv_<sup>−:</sup><sup>_v_∈</sup><sup>_V_</sup> �, and _I_ = { _p_ }. We let _A_ = _(S_ × _I )_ ∪ _(I_ × _T )_ . 

For notational simplicity, we introduce, for all _i_ ∈ _N , wi_<sup>_v_+</sup> and _wi_<sup>_v_−</sup> as short hand nota- _v v_ tions for _w_<sup>_k_+</sup> and _w_<sup>_k_−</sup> _i i_<sup>, respectively, and do analogously for components of</sup><sup>_q_. The quality</sup> parameters at source _sv_ are defined as 



The quality bounds at terminal _tv_ are defined as 

Finally, we let _b p_ = _n_ , and for all _s_ ∈ _S_ and _t_ ∈ _T_ , we let _bs_ = _bt_ = 1 _, csp_ = 0, and _c pt_ = −1. It follows that all non-zero input parameters are bounded by _n_ , and thereby also by the size of the input. 

Clearly, there exist non-zero flow vectors that are feasible in _PG_ . Let _f_ be one such vector, and let _w_ be the associated quality matrix. Assume _f ptu >_ 0 and _f ptv >_ 0 for some _u, v_ ∈ _V_ . Since each terminal has _p_ as its unique in-neighbor, we have by (1) that _wt_<sup>_k_</sup> _u_<sup>=</sup><sup>_w_</sup> _t_<sup>_k_</sup> _v_<sup>=</sup><sup>_wk_</sup> _p_ ∀ _k_ ∈ _K_ . Because _wt_<sup>_u_</sup> _u_<sup>−</sup> ≤ _qt_<sup>_u_</sup> _u_<sup>−</sup> _<_ 0, we hence get _w_<sup>_u_</sup> _p_<sup>−</sup> _<_ 0, implying _fsu p >_ 0 since 



Analogously, _f ptv >_ 0 implies _fsv p >_ 0, which in its turn yields 

Since 0 _< w_<sup>_v_</sup> _p_<sup>+</sup> = _wt_<sup>_v_</sup> _u_<sup>+</sup> ≤ _qt_<sup>_v_</sup> _u_<sup>+, we have by the definition of</sup><sup>_q_</sup> _t_<sup>_v_</sup> _u_<sup>+</sup> that { _u, v_ }̸ ∈ _E_ . Hence, � _v_ ∈ _V_ : _f ptv >_ 0� is an independent vertex set, and since _f pt_ ≤ 1 for all _t_ ∈ _T_ , we also have<sup>�</sup> _(i, j)_ ∈ _A_<sup>_ci jfi j_= −�</sup> _t_ ∈ _T_<sup>_f pt_≥−</sup> ��� _v_ ∈ _V_ : _f ptv >_ 0���. Conversely, assume _V_<sup>′</sup> ⊆ _V_ is an independent vertex set in _G_ . Letting 



yields, for all _v_ ∈ _V_<sup>′</sup> , that 



123

<!-- page 6 -->

J Glob Optim (2013) 56:897–916 

902 

Consequently, _wt_<sup>_k_</sup> _v_<sup>≤</sup><sup>_q_</sup> _t_<sup>_k_</sup> _v_<sup>for all</sup><sup>_k_∈</sup><sup>_K_, and</sup><sup>_f_is feasible in</sup><sup>_PG_with objective function value</sup> � _(i, j)_ ∈ _A_<sup>_ci jfi j_=−|</sup><sup>_V_′|. It follows that any optimal solution to</sup><sup>_PG_identifies a maximum</sup> independent vertex set in _G_ . Thus, there exists a polynomial reduction from MIVS to the pooling problem with all parameters bounded by (a polynomial in) the input size, which completes the proof. ⊓⊔ 

The proof of Proposition 1 shows that the strong NP-hardness of the pooling problem persists in two interesting special cases. 

**Corollary 1** _The pooling problem for networks with only one pool is strongly NP-hard._ 

An LP-formulation of any problem is said to be _compact_ if its numbers of constraints and variables are bounded by some polynomial in the input size. Corollary 1 shows that, unless P = NP, there exists no compact LP-formulation of the pooling problem for networks with | _I_ | = 1. This contrasts the facts that in each of the cases | _S_ | = 1 and | _T_ | = 1, compact LP-formulations are easy to establish. 

Consider the _maximum flow pooling problem_ defined by replacing the minimization of � _(i, j)_ ∈ _A_<sup>_ci jfi j_by the maximization of �</sup> _t_ ∈ _T_ � _i_ ∈ _Nt_<sup>−</sup> _fit_ in Problem 1. 

**Corollary 2** _The maximum flow pooling problem is strongly NP-hard, even for the set of instances with only one pool._ 

The polynomial reduction defined in the proof of Proposition 1 results in problem instances where | _K_ | grows linearly with the network size. If we restrict the set of instances such that | _K_ | is not allowed to grow beyond some upper bound, the proof no longer applies. If the instance class also is restricted to networks with only one pool and no bypass arcs, the problem can be solved in polynomial time. 

**Proposition 2** _Let κ be any natural number. For the instance class where_ | _I_ | = 1 _, A_ = _(S_ × _I )_ ∪ _(I_ × _T ) and_ | _K_ | ≤ _κ, Problem_ 1 _can be solved in polynomial time._ 

_Proof_ Consider any flow vector _f_ ∈ _F(D, b)_ , and let _w_ ∈ R<sup>_K_</sup> be the corresponding quality vector of the pool. Define the associated vector _~~w~~_ ∈ R<sup>_K_</sup> such that 



is the strictest (if any) quality bound corresponding to attribute _k_ ∈ _K_ that _w_ satisfies. It follows that _~~w~~_<sup>_~~k~~_</sup> equals either −∞ or _qt_<sup>_k_for some</sup><sup>_t_∈</sup><sup>_T_. Let</sup><sup>_W_⊆R</sup><sup>_K_be the set of possible</sup> values _~~w~~_ thus can take, and observe that | _W_ | ≤ _(_ | _T_ | + 1 _)_<sup>_κ_</sup> . 

Denote _I_ = { _p_ }. We have that _( f, w)_ is a feasible solution if and only if _~~w~~_<sup>_~~k~~_</sup> ≤ _qt_<sup>_k_for all</sup> _k_ ∈ _K_ and all _t_ ∈ _T_ for which _f pt >_ 0. An optimal solution is hence found by enumerating all _~~w~~_ ∈ _W_ , and identifying the best optimal solution to all LPs 



123

<!-- page 7 -->

J Glob Optim (2013) 56:897–916 

903 

## **4 The PQ-formulation** 

In the P-formulation of the pooling problem, the elements of the quality matrices of the pools are introduced as decision variables. This is contrasted by the Q- and PQ-formulations, which do not make explicit use of quality variables. 

## 4.1 A model with flow and proportion variables 

Let _fi j_ = 0 if _i, j_ ∈ _N_ and _(i, j)_ ̸ ∈ _A_ . Define _yi_<sup>_s_as the proportion of the flow through pool</sup> _i_ ∈ _I_ originating from source _s_ ∈ _S_ (let _yi_<sup>_s_=0 if</sup><sup>_(s, i)_̸∈</sup><sup>_A_). That is, if the flow through</sup> _i_ is non-zero, we have _yi_<sup>_s_=</sup><sup>_fsi/_�</sup> _t_ ∈ _T_<sup>_fit_.Forallpaths</sup><sup>_(s, i, t)_∈</sup><sup>_P_,define</sup><sup>_xsit_asthe</sup> flow along the path, and let _xsit_ = 0 for all _(s, i, t)_ ∈ _(S_ × _I_ × _T )_ \ _P_ . Combining the path flow variables and the proportion variables with the flow variables introduced in the previous section, we arrive at the PQ-formulation (Sahinidis and Tawarmalani 2005) written as: 







We observe that, due to the introduction of the new variables, the formulation needs flow variables only for arcs pointing at a terminal. That is, the flow along arc _(s, i)_ , where _s_ ∈ _S_ and _i_ ∈ _I_ , is represented by<sup>�</sup> _t_ ∈ _T_<sup>_xsit_.Thisisexploitedinthesourceandpoolcapacity</sup> constraints (3)–(4). Constraints (5) and (6) express the capacity and the quality bound at the terminals. Correctness of (6) follows by observing that according to (1), we have in case terminal _t_ receives flow, that 



123

<!-- page 8 -->

J Glob Optim (2013) 56:897–916 

904 

Then _wt_<sup>_k_≤</sup><sup>_q_</sup> _t_<sup>_k_yields (6).</sup> 

Constraint (10) ensures that the flow along path _(s, i, t)_ equals the flow on arc _(i, t)_ times the proportion of the flow at pool _i_ coming from source _s_ , and by (7), the sum of these proportions is 1. 

Constraints (8)–(9) are redundant, but as shown by Sahinidis and Tawarmalani (2005), these cuts strengthen the formulation significantly. Their interpretation is respectively that the flow on arc _(i, t)_ equals the total flow on paths intersecting the arc, and that path _(s, i, t)_ can consume no more than the proportion _yi_<sup>_s_of the flow capacity of pool</sup><sup>_i_.</sup> 

Problem (2)–(12) may appear to be different from the PQ-formulation as suggested by Sahinidis and Tawarmalani (2005). Unlike theirs, our version of the PQ-formulation contains one variable ( _xsit_ ) for each occurring bilinear term ( _yi_<sup>_sfit_).Byvirtueofconstraint(10),it</sup> is justified to replace each occurrence by the new variable. Apart from this substitution, the two versions are identical. Further, as long as the traditional relaxation technique explained in Sect. 4.2 is applied, the relaxations of the two versions have identical strength. 

## 4.2 Linear relaxation 

A linear relaxation of (2)–(12) is constructed by bounding _xsit_ between the convex and concave envelopes of _yi_<sup>_sfit_for all</sup><sup>_(s, i, t)_∈</sup><sup>_P_. For all</sup><sup>_(i, t)_∈</sup><sup>_I_×</sup><sup>_T_, let</sup><sup>_<u>f</u>_</sup> _~~i~~ t_<sup>and</sup> _f it_ be some lower an upper bounds on the variable _fit_ . A corresponding notation is applied for all other variables. It is trivial to find finite bounds between which any feasible value of _fit_ lies. For example, it is valid to put _<u>f</u>_ _~~i~~ t_<sup>= 0 and</sup> _f it_ = min{ _bi , bt_ }. It can be shown (Al-Khayyal and Falk 1983; McCormick 1976) that the convex and concave envelopes of _y f_ (for notational convenience, we drop sub- and superscripts here) on the rectangle _C_ = _<u>y, y</u>_ × _<u>f ,</u> f_ , are � � <u>�</u> � 



respectively. For any rectangle _C_ = 

_H_ [ _C_ ] = � _(y, f, x)_ ∈ R<sup>3</sup> : Vex _C (y f )_ ≤ _x_ ≤ Cav _C (y f ), (y, f )_ ∈ _C_ � _._ 

Note that it is straightforward to find a rectangle _Cit_<sup>_s_enclosing all feasible</sup> � _yi_<sup>_s,fit_</sup> �. The linear relaxation of the PQ-formulation is thus obtained by replacing the bilinear constraint (10) by the linear inequalities that impose 



## **5 Strong formulations with terminal proportions** 

The formulation introduced in Sect. 4.1 has proportion variables corresponding to sources, and flow variables on arcs between pools and terminals. Symmetric to the PQ-formulation, we suggest in this section a formulation with proportion variables corresponding to terminals, and flow variables on arcs between sources and pools. 

Define for all pools _i_ ∈ _I, yi_<sup>_t_as the proportion of the flow at</sup><sup>_i_destined for terminal</sup><sup>_t_∈</sup><sup>_T_.</sup> That is, we let _yi_<sup>_t_=</sup><sup>_fit/_�</sup> _s_ ∈ _S_<sup>_fsi_when the latter sum is positive. The path flow variables</sup> 

123

<!-- page 9 -->

J Glob Optim (2013) 56:897–916 

905 

and the flow variables on arcs going directly from a source to a terminal are kept in the new formulation. Henceforth, we refer to it as the TP-formulation, which is given as follows: 











The interpretation of the constraints is analogous to the PQ-formulation. Since the path flow variables are shared between the two formulations, the objective functions become identical. The same applies to the node capacity constraints (3)–(5) and the quality constraints (6). Constraints (14)–(19) can be considered as the TP-variant of constraints (7)–(12) from the PQ-formulations. 

Constraints (15) and (16) are redundant. Following the pattern of the PQ-formulation, they are included to strengthen the relaxation. 

A numerical comparison to the PQ-formulation shows that the formulations do not in general have equal strength, but none dominates the other (see Sect. 7.2 for a comparison on instances from the literature). 

The full benefit of the new proportion variables is achieved when they are combined with source proportions in the same model. It follows from the definition of _yi_<sup>_s_and</sup><sup>_y_</sup> _i_<sup>_t_that</sup><sup>_y_</sup> _i_<sup>_sfit_</sup> and _yi_<sup>_tfsi_both can be interpreted as the flow along the path</sup><sup>_(s, i, t)_. Given this observation,</sup> a formulation based on source and terminal proportions (denoted the STP-formulation) can be derived by combining the variables and the constraints from both models: 







We refer to the linear relaxations as defined in Sect. 4.2 of the PQ-, TP- and STP-formulations, respectively, as the PQ-, TP- and STP-relaxations. Assume that the same variable bounds are applied in all three relaxations. 

**Proposition 3** _The lower bound on the optimal objective function value provided by the STP-relaxation is at least as tight as those provided by the PQ- and TP-relaxations._ 

_Proof_ That the STP-bound is no weaker than the PQ-bound follows by observing that the STP-formulation inherits all linear constraints of the PQ-formulation, and that the relaxation inherits the constraints (13). Superiority over the TP-bound is proved analogously. ⊓⊔ 

123

<!-- page 10 -->

J Glob Optim (2013) 56:897–916 

906 

Even in small instances, the STP-relaxation may give tighter bounds than its two competitors. Some standard test instances from the literature where this occurs, can be found in Sect. 7.2 below. 

## **6 Branch-and-bound implementation** 

Besides having a stronger relaxation, the STP-formulation opens for a special branching technique (see Sect. 6.2) that does not apply to the other formulations studied in this work. We have implemented a simple branch-and-bound algorithm in C++ for the purpose of testing and comparing the branching technique to a traditional one. 

## 6.1 The search tree 

At each node in the branch-and-bound tree, the LP relaxation is solved using CPLEX 10.2. In the root node, before solving the initial LP relaxation, we tighten the variable bounds by applying the optimality based bounds tightening (OBBT) procedure (Shectman and Sahinidis 1998). That is, each variable is minimized and maximized over the constraints of the LP relaxation, and the extreme values hence found constitute the (new) variable bounds. Whenever the OBBT procedure generates solutions that are feasible in the original problem, that is when (10) or (17) is satisfied, we also have an upper bound on the global optimum. 

The search tree can be pruned either by local optimality (the relaxed bilinear constraints are satisfied), or by bound (the LP relaxation is infeasible or its minimum cost is larger than the best upper bound). When expanding an open node, we choose a variable pair by use of one of the strategies discussed in Sect. 6.2. The rectangle enclosing these variables is split into four new axis-parallel rectangles by two straight lines intersecting the relaxed optimum, and the corresponding four LP relaxations are solved next. The node to be expanded is chosen according to the best bound rule. Upper bounds on the minimum cost are found only when the solution to some relaxation is feasible in the original problem, and we make no attempt to find feasible solutions by application of a local optimizer. 

## 6.2 Branching strategies 

In this section, let _( f, y, x)_ refer to an optimal solution to an LP relaxation of either of the three pooling problem formulations studied in this work. Let _Cit_<sup>_s_be defined as in Sect. 4.2,</sup> and with reference to the TP- and STP-formulations, let _Csi_<sup>_t_denote an axis-parallel rectangle</sup> enclosing a subset of feasible values of � _fsi , yi_<sup>_t_</sup> �. Consider a node in the search tree, where the LP relaxation, defined by the set(s) of rectangles � _Cit_<sup>_s_:</sup><sup>_(s, i, t)_∈</sup><sup>_P_</sup> � and/or � _Csi_<sup>_t_:</sup><sup>_(s, i, t)_∈</sup><sup>_P_</sup> � that apply, has optimal solution _( f, y, x)_ . Define for all _(s, i, t)_ ∈ _P_ the infeasibility measures 



We consider two strategies for choosing the variables to branch on: 

The max-infeas strategy applies to all three formulations. In the PQ-formulation (the TP-formulation), we choose some _(s, i, t)_ ∈ _P_ maximizing _git_<sup>_s_(</sup><sup>_g_</sup> _si_<sup>_t_),andbranchonthe</sup> corresponding pair of variables. In the STP-formulation, both _git_<sup>_s_and</sup><sup>_g_</sup> _si_<sup>_t_aredefined,and</sup> 

123

<!-- page 11 -->

J Glob Optim (2013) 56:897–916 

907 

the selection criterion of the max-infeas strategy is to maximize max � _git_<sup>_s, g_</sup> _si_<sup>_t_</sup> �. We then branch on either � _fit , yi_<sup>_s_</sup> � or � _fsi , yi_<sup>_t_</sup> �, depending on which of _git_<sup>_s_and</sup><sup>_g_</sup> _si_<sup>_t_is the larger.</sup> The redundancy in the STP-formulation offers an alternative strategy. If either _g_<sup>_S_</sup> = max � _git_<sup>_s_:</sup><sup>_(s, i, t)_∈</sup><sup>_P_</sup> � = 0 or _g_<sup>_T_</sup> = max � _gsi_<sup>_t_:</sup><sup>_(s, i, t)_∈</sup><sup>_P_</sup> � = 0 then the relaxed solution is feasible in the original problem. That both _g_<sup>_S_</sup> and _g_<sup>_T_</sup> are zero is however not a necessary feasibility condition. This suggests the min-max-infeas strategy, defined exclusively for the STP-formulation, where the selection of branching variables is based on the smaller of _g_<sup>_S_</sup> and _g_<sup>_T_</sup> . If _g_<sup>_S_</sup> ≤ _g_<sup>_T_</sup> , the variables are chosen as suggested in the max-infeas strategy for the PQ-formulation. Otherwise, the same strategy for the TP-formulation is followed. 

## **7 Computational results** 

The purpose of the experiments reported in this section is to compare the strengths of the PQ-, TP- and STP-formulations, to evaluate the ability of a generic global optimizer and our own optimizer to locate (or bound from below) the global optimum, and to compare the two branching strategies of Sect. 6.2. 

All experiments reported in this work were conducted on a computer equipped with quadcore 3.00 GHz processors, where each group of four cores share 8 GB of memory. 

## 7.1 Test instances from the literature 

In the first part of the experiments, we study 14 problem instances from the open literature that are widely used to assess the performance of the algorithms and the strength of the formulations for the pooling problem. We refer to them by letting Adhya1–4 denote Examples 1–4 of Adhya et al. (1999), Bental4–5 denote Problems 4–5 of Ben-Tal et al. (1994), Foulds2–5 denote Examples 2–5 of Foulds et al. (1992), Haverly1–3 denote the instances of Haverly (1978), and finally by letting RT2 be the instance with the same notation as suggested by Audet et al. (2000). The latter instance is an extension of Problem 1 since positive lower bounds on the flow entering the terminals are introduced. We have included it in our tests since the extension is trivial, and RT2 is included in most published experimental studies of the pooling problem. In the work of Audet et al. (2000), the number of quality attributes in RT2 is reported to be 4, whereas we define it to be 8. This is because the model in the cited reference also admits lower quality bounds at the terminals, whereas our formulations handle this by introducing new attributes as explained in Sect. 2. 

The first 5 columns of Table 1 give the instance identifier and size in terms of | _S_ | _,_ | _I_ | _,_ | _T_ | and | _K_ |. Succeeding columns show the number of variables (vars), the number of distinct bilinear terms (nlts) and the number of linear constraints (lcs) for each formulation applied to each problem instance. It is easily verified that the PQ- and TP-formulations are equal in this respect, whereas, as the table confirms, the number of bilinear terms is doubled when moving to the STP-formulation. Also the numbers of variables and constraints grow, and it is therefore likely that the STP-relaxation takes more computation time than the other two relaxations. We have not reported the number of nonlinear constraints since in all formulations presented in this paper, the number of nonlinear constraints equals the number of distinct bilinear terms. 

## 7.2 Strength of the LP relaxations 

In Table 2, we have reported the optimal objective function value of the initial PQ-, TP- and STP-relaxations in the problem instances collected from the literature. Unless all relaxations 

123

<!-- page 12 -->

J Glob Optim (2013) 56:897–916 

908 

**Table 1** Size of standard test instances in each formulation 

|Instance||_S_|||_I_|||_T_|||_K_||PQ-/TP|-formulatio|n|STP-fo|rmulation||
|---|---|---|---|---|---|---|---|---|---|---|
||||||vars|nlts|lcs|vars|nlts|lcs|
|Adhya1|5|2|4|4|33|20|42|46|40|57|
|Adhya2|5|2|4|6|33|20|50|46|40|65|
|Adhya3|8|3|4|6|52|32|62|72|64|85|
|Adhya4|8|2|5|4|58|40|55|76|80|75|
|Bental4|4|1|2|1|13|6|15|18|12|21|
|Bental5|5|3|5|2|92|60|53|119|120|83|
|Foulds2|6|2|4|1|36|16|30|48|32|44|
|Foulds3|11|8|16|1|672|512|219|832|1024|387|
|Foulds4|11|8|16|1|672|512|219|832|1024|387|
|Foulds5|11|4|16|1|608|512|147|704|1024|247|
|Haverly1|3|1|2|1|10|4|13|14|8|18|
|Haverly2|3|1|2|1|10|4|13|14|8|18|
|Haverly3|3|1|2|1|10|4|13|14|8|18|
|RT2|3|2|3|8|34|18|46|46|36|60|



**Table 2** Comparing the strengths of the relaxations in instances collected from the literature 

|Instance|Objective function|values of the relaxation|s|Global solution|
|---|---|---|---|---|
||PQ-relaxation|TP-relaxation|STP-relaxation||
|Adhya1|−**840**_._**27**|−856_._25|−**840**_._**27**|−549_._80|
|Adhya2|−574_._78|−574_._78|−574_._78|−549_._80|
|Adhya3|−574_._78|−574_._78|−574_._78|−561_._05|
|Adhya4|−**961**_._**93**|−967_._44|−**961**_._**93**|−877_._65|
|Bental4|−550_._00|−**541**_._**67**|−**541**_._**67**|−450_._00|
|Bental5|−3500_._00|−3500_._00|−3500_._00|−3500_._27|
|Foulds2|−1100_._00|−1100_._00|−1100_._00|−1100_._00|
|Foulds3|−8_._00|−8_._00|−8_._00|−8_._00|
|Foulds4|−8_._00|−8_._00|−8_._00|−8_._00|
|Foulds5|−8_._00|−8_._00|−8_._00|−8_._00|
|Haverly1|−500_._00|−500_._00|−500_._00|−400_._00|
|Haverly2|−1000_._00|−1000_._00|−1000_._00|−600_._00|
|Haverly3|−**800**_._**00**|−875_._00|−**800**_._**00**|−750_._00|
|RT2|−6034_._87|−**5528**_._**25**|−**5528**_._**25**|−4391_._83|



give the same value, the best values are given in bold. In the last column, the minimum objective function value of the original problem is given. 

The table shows that the STP-relaxation improves the lower bound of the PQ-relaxation in two instances, namely Bental4 and RT2. Likewise, it performs better than the TP-relaxation in instances Adhya1, Adhya4, and Haverly3. In all instances reported in Table 2, the best bound produced by either the PQ- or the TP-relaxation is however even with the STP-bound. 

123

<!-- page 13 -->

J Glob Optim (2013) 56:897–916 

909 

**Table 3** Computational results from BARON applied to the PQ-, TP- and STP-formulations in instances collected from the literature 

|Instance|PQ-formul|ation|TP-formula|tion|STP-formu|lation|
|---|---|---|---|---|---|---|
||#nodes|Time (s)|#nodes|Time (s)|#nodes|Time (s)|
|Adhya1|18|0.17|9|0.20|17|0.44|
|Adhya2|13|0.15|13|0.18|1|0.36|
|Adhya3|29|0.23|39|0.25|21|0.80|
|Adhya4|1|0.09|1|0.12|1|0.10|
|Bental4|1|0.00|1|0.01|1|0.01|
|Bental5|1|0.32|0|0.21|0|0.02|
|Foulds2|1|0.02|0|0.02|1|0.05|
|Foulds3|0|0.31|0|2.90|0|0.80|
|Foulds4|0|3.77|0|1.82|0|0.48|
|Foulds5|0|0.46|0|2.55|0|4.88|
|Haverly1|1|0.00|1|0.00|1|0.01|
|Haverly2|5|0.01|1|0.01|1|0.01|
|Haverly3|1|0.00|1|0.01|1|0.01|
|RT2|13|0.14|1|0.08|1|0.10|



## 7.3 Computing the global optimum in standard test instances 

To investigate whether improved strength leads to more efficient computation of the global optimum, we applied BARON 1.8.5 (Sahinidis 1996) as global solver to each formulation instantiated by each instance in Table 1. The absolute and relative optimality tolerances of BARON are set to 10<sup>−6</sup> and 10<sup>−9</sup> , respectively, while all other options are set to the default values. The linear relaxations are solved by CPLEX 11.1.1. 

In all experiments with the PQ-formulation, we applied the variant (2)–(12), where each bilinear term occurs exactly once in a dedicated constraint (10). We checked that the performance of BARON is comparable to what is obtained by the original version of the PQformulation (Sahinidis and Tawarmalani 2005), and found that standard instances from the literature gave only small performance variation. Version (2)–(12) gave generally smaller subtrees, while the original formulation gave slightly shorter running time. 

The RELAXATION_ONLY_EQUATIONS construct of BARON was used to introduce the RLT constraints (8) and (9). This is an option to force the optimizer to ignore the constraints in the local search (Sahinidis and Tawarmalani 2005). In the experiments with the TP-formulation, the constraints (15) and (16) were introduced by use of the same option. In the STP-formulation, we applied the option to all constraints involving the variables _yi_<sup>_t_and</sup><sup>_fsi_,</sup> that is (14)–(18). 

The results are reported in Table 3, which shows the size of the search tree in terms of number of nodes (#nodes) and the running time in CPU-seconds for each instance. When the number of nodes is reported to be zero, optimality was found and proved during the preprocessing procedure of BARON. 

As seen from Table 3, the STP-formulation requires fewer nodes than both the PQ- and the TP-formulation, and it solves 12 out of 14 instances in the root node. The corresponding number for the other formulations is 9 and 11, respectively. The largest search tree had only 

123

<!-- page 14 -->

J Glob Optim (2013) 56:897–916 

910 

**Table 4** Comparison of the branching techniques designed for the STP-formulation 

|Instance|max-infeas||min-max-in|feas|
|---|---|---|---|---|
||#nodes|Time (s)|#nodes|Time (s)|
|Adhya1|2157|3.83|441|0.72|
|Adhya2|1604|2.53|480|0.73|
|Adhya3|441|0.87|410|0.80|
|Adhya4|1026|3.01|34|0.10|
|Bental4|5|0.00|5|0.01|
|Bental5|8|0.08|2|0.06|
|Foulds2|4|0.01|2|0.01|
|Foulds3|0|0.32|0|0.33|
|Foulds4|0|2.13|0|2.13|
|Foulds5|0|1.76|0|1.77|
|Haverly1|5|0.00|5|0.00|
|Haverly2|5|0.00|5|0.00|
|Haverly3|5|0.00|5|0.00|
|RT2|63|0.11|73|0.12|



21 nodes (in instance Adhya3), whereas the PQ- and TP-formulations implied trees with respectively 29 and 39 nodes in the worst case (instance Adhya3 for both). Due to the larger LP-relaxations, however, the smaller search tree does not in all instances lead to savings in running time. 

BARON is very fast for all formulations in nearly all instances. By applying the STPformulation, all instances were solved in less than one CPU-second, except for instance Foulds5 where it took 5s. The PQ- and TP-formulations needed more than one second in one and three instances, respectively, but needed less than respectively 4 and 3 CPU-seconds in all instances. 

## 7.4 Comparing branching techniques 

To compare the two branching strategies for the STP-formulation, implemented in the algorithm of Sect. 6, we have conducted computational experiments with the instances listed in Table 1. We have set the absolute and the relative optimality gaps to 10<sup>−6</sup> and 10<sup>−9</sup> , respectively, and regarded the solution of the LP relaxation as feasible in the original problem if min � _g_<sup>_S_</sup> _, g_<sup>_T_�</sup> _<_ 10<sup>−6</sup> . The results of the computational experiments for each branching strategy are reported in Table 4. For each of the strategies max-infeas and min-max-infeas, we report the same types of results as reported in Table 3. 

Table 4 shows that in instances Adhya1–2 and Adhya4, strategy min-max-infeas is considerably more efficient than its competitor. This is reflected by both the size of the search tree and the CPU-time. For the other instances, no significant differences in the running time can be observed. 

We observe that for both strategies, the search trees become larger than those produced by BARON (Table 3), regardless of the formulation. This can be explained by the fact that we have not implemented any upper-bounding technique. With good upper bounds available early in the process, like those provided by the heuristics implemented in BARON, nodes 

123

<!-- page 15 -->

J Glob Optim (2013) 56:897–916 

911 

**Table 5** Large-scale instance characteristics 

|Group|#instances|Size o|f instance|s in group||Range of expected density|
|---|---|---|---|---|---|---|
||||_S_|||_I_|||_T_|||_K_|||
|A|10|20|10|15|24|0.30–0.80|
|B|6|35|17|21|34|0.30–0.80|
|C|4|60|15|50|40|0.20–0.35|



with weak lower bounds can be discarded. Without such upper bounds, pruning is postponed until the solution to some linear relaxation turns out to be feasible, and the corresponding upper bound is sufficiently sharp. Consequently, our code will in general require larger search trees. 

## 7.5 Randomly generated large instances 

Experiments reported so far confirm that standard pooling problem instances from the literature can be solved very fast. To make more interesting evaluations of the formulations suggested in this paper, experiments with larger instances are needed. We have generated randomly a set of 20 instances divided into 3 groups (denoted A, B and C), where all instances in the same group have equal numbers of sources, pools, terminals and quality attributes. The number of arcs is not constant within a group. We introduce arc _(i, j)_ , where _(i, j)_ ∈ _(S_ × _I )_ ∪ _(S_ × _T )_ ∪ _(I_ × _T )_ , with a probability, referred to as the _expected network density_ , given as input to the instance generation procedure. Details on network sizes and range of expected densities for each group are reported in Table 5. All instances are generated such that for each _k_ ∈ _K_ , there is some _k_<sup>′</sup> ∈ _K , k_<sup>′̸</sup> = _k_ , satisfying _qs_<sup>_k_′</sup> = − _qs_<sup>_k_forall</sup><sup>_s_∈</sup><sup>_S_</sup> (see Sect. 2). In other words, there are both an upper and a lower quality bound associated with each attribute at the terminals. For each instance in the large-scale set, we report in Table 6 the number of variables (vars), bilinear terms (nlts), and linear constraints (lcs) for each formulation. The first character in the instance identifier reported in this table refers to the group to which the instance belongs. 

All instances and formulations considered in this work can be downloaded in GAMSformat from http://www.ii.uib.no/~mohammeda/spooling. 

## 7.6 Computational experiments with large-scale instances 

To assess the performance of the PQ-, TP-, and STP-formulations, we submitted each instance in Table 6 to BARON. In order to study the effect of the two branching strategies applicable to theSTP-formulation(seeSect. 6.2),wealsosubmittedtheinstancestoourowncode.Unfortunately, we found no way to dictate BARON to apply branching strategy min-max-infeas. For all runs of both optimizers, we set the time limit to one CPU-hour, and set the relative optimality tolerance to 10<sup>−2</sup> . 

By default, BARON uses the _probing_ technique (Ryoo and Sahinidis 1995) to reduce the variable bounds. In preliminary experiments with the randomly generated instances, BARON spent in average 92% of its time succeeding the preprocessing phase on probing. By deactivating the probing technique, BARON consistently performed better in all instances in Table 6, regardless of the formulation. In all these instances, we therefore report uniquely the results obtained without application of the said bound reduction technique. Note however that results 

123

<!-- page 16 -->

J Glob Optim (2013) 56:897–916 

912 

**Table 6** The size of the large-scale instances 

|Instance|PQ-/TP-for|mulation||STP-formu|lation||
|---|---|---|---|---|---|---|
||vars|nlts|lcs|vars|nlts|lcs|
|A0|500|329|531|616|658|657|
|A1|540|361|541|666|722|677|
|A2|677|485|555|817|970|705|
|A3|756|538|562|903|1076|719|
|A4|979|731|592|1156|1462|779|
|A5|1245|968|611|1441|1936|817|
|A6|1364|1083|624|1573|2166|843|
|A7|1825|1500|661|2071|3000|917|
|A8|1895|1530|667|2147|3060|929|
|A9|2399|1992|701|2685|3984|997|
|B0|1537|1153|1093|1826|2306|1399|
|B1|2354|1839|1180|2730|3678|1573|
|B2|3739|3093|1273|4208|6186|1759|
|B3|5327|4537|1385|5908|9074|1983|
|B4|7534|6591|1494|8224|13182|2201|
|B5|8991|7947|1566|9753|15894|2345|
|C0|3637|2826|2356|4233|5652|2982|
|C1|5840|4770|2533|6613|9540|3336|
|C2|7998|6720|2674|8913|13440|3619|
|C3|10567|9116|2828|11635|18232|3926|



for the instances of smaller scale (Table 3) are obtained with the probing activated, which turned out to perform better in these instances. 

The results of the computational experiments are reported in Table 7. The first column gives the instance identifier, columns 2–4 give the optimal objective function value of all three relaxations, and columns 5–7 give, for each formulation, the lower bound on global minimum cost provided by BARON after one CPU-hour of computations. If the optimizer managed to solve the problem within this time limit, the CPU-time spent is given in parentheses. Columns 8–9 provide the lower bound on the global minimum cost from the runs with our own code applied to the STP-formulation, where both max-infeas (column 8, labeled STP1) and min-max-infeas (column 9, labeled STP2) are used as branching strategies. Within each column group, the best results are given in bold unless all are equal. 

We observe that only two instances, A2 and A9, could be solved to optimality. In instance A2, this was accomplished by application of BARON to any of the formulations, and by our code combined with the STP-formulation using branching strategy min-max-infeas. Instance A9 could exclusively be solved by BARON in combination with the STP-formulation. 

Comparing the optimal objective function values of the initial relaxations, we observe that the STP-formulation strictly dominates _both_ the other relaxations in 10 instances. This extends the observation made from the runs on standard instances (Table 2), where the STPrelaxation in all instances gave a bound identical to the best of those given by the PQ- and 

123

<!-- page 17 -->

J Glob Optim (2013) 56:897–916 

913 

**Table 7** Comparison between the PQ-, TP- and STP-formulations using BARON and the algorithm given in Sect. 6 

|Inst.|Relaxation|obj. value||BARON lb (t|ime)||Our code lb|(time)|
|---|---|---|---|---|---|---|---|---|
||PQ|TP|STP|PQ|TP|STP|STP1|STP2|
|A0|−37772_._75|−37443_._95|−**37412**_._**23**|−37129_._03|−36472_._50|−**36411**_._**10**|−36850_._86|−**36628**_._**30**|
|A1|−31516_._93|−31579_._06|−**31438**_._**51**|−30096_._46|−**29880**_._**90**|−29896_._91|−30080_._32|−**29775**_._**79**|
|A2|−23898_._81|−**23743**_._**36**|−**23743**_._**36**|_(_400_._52_)_|_(_199_._24_)_|_(_**83**_._**67**_)_|−23056_._99|_(_**552**_._**56**_)_|
|A3|−42066_._64|−42252_._01|−**42032**_._**79**|−40524_._48|−40482_._61|−**40324**_._**91**|−40392_._23|−**40155**_._**50**|
|A4|−43460_._83|−43435_._15|−**43396**_._**84**|−42788_._51|−42694_._84|−**42659**_._**52**|−42558_._13|−**42374**_._**92**|
|A5|−28257_._75|−28257_._75|−28257_._75|−28257_._75|−28257_._75|−28257_._75|−28254_._53|−**28251**_._**33**|
|A6|−42463_._05|−42463_._05|−42463_._05|−42463_._05|−42463_._05|−42463_._05|−42462_._12|−**42460**_._**51**|
|A7|−44682_._25|−44682_._25|−44682_._25|−44682_._25|−44682_._25|−44682_._25|−44682_._25|−44682_._25|
|A8|−30666_._87|−30666_._87|−30666_._87|−30666_._87|−30666_._87|−30666_._87|−30666_._87|−30666_._87|
|A9|−21933_._99|−21933_._99|−21933_._99|−21933_._99|−21933_._99|_(_**484**_._**22**_)_|−21933_._99|−21933_._99|
|B0|−45466_._54|−45466_._54|−**45465**_._**92**|−45327_._98|−45230_._10|−**45179**_._**93**|−45317_._07|−**45260**_._**35**|
|B1|−65528_._17|−65527_._57|−**65523**_._**34**|−65242_._22|−65104_._57|−**65048**_._**03**|−65151_._39|−**65110**_._**17**|
|B2|−56530_._06|−56490_._77|−**56438**_._**06**|−56125_._88|−56232_._02|−**56083**_._**32**|−**56145**_._**64**|−56152_._94|
|B3|−74050_._47|−74050_._47|−74050_._47|−74050_._47|−74050_._47|−74050_._47|−74050_._47|−74050_._47|
|B4|−59469_._66|−59469_._66|−59469_._66|−59469_._66|−59469_._66|−59469_._66|−59469_._66|−59469_._66|
|B5|−60696_._36|−60696_._36|−60696_._36|−60696_._36|−60696_._36|−60696_._36|−60696_._36|−60696_._36|
|C0|−99129_._09|−99155_._38|−**98218**_._**60**|−97459_._09|−97543_._25|−**96256**_._**99**|−97273_._39|−**96745**_._**43**|
|C1|−119997_._45|−119031_._69|−**118673**_._**48**|−118252_._95|−118495_._83|−**117856**_._**16**|−117438_._62|−**117185**_._**23**|
|C2|−136102_._85|−136043_._63|−**135740**_._**45**|−135831_._02|−135913_._45|−**135546**_._**50**|−135238_._89|−**135228**_._**17**|
|C3|−130315_._02|−130315_._02|−130315_._02|−130315_._02|−130315_._02|−130315_._02|−130315_._02|−130315_._02|



the TP-relaxations. Hence, integrating source and terminal proportions in the same model provides a strength that cannot be achieved by however clever selection of only one of the sets of proportion variables. 

The strength of the STP-formulation is reflected by better lower bounds after one CPUhour of computation with BARON. We observe that the STP-formulation gives a better lower bound than both its competitors in 10 instances (A0–A1, A3–A4, B0–B2, and C0–C2), while the TP-formulation is the unique winner in instance A1. In the remaining instances that were not solved to optimality, the three formulations yield identical lower bounds, and the PQ-formulation never performs better than more than one of the other formulations. The relative differences in the lower bounds are however small, with a 1.2% improvement from the PQ- to the STP-formulation in instance C0 as the largest. We also observe that the STPformulation can be applied to solve instance A2 in 21 and 42%, respectively, of the time required by the PQ- and TP-formulations. 

In 8 instances (A5–A8, B3–B5 and C3), BARON was, regardless of the formulation used, unable to improve the lower bound given by the initial LP relaxation. Our code could however increase the lower bound slightly in instances A5–A6. 

Bycomparingthelastcolumn(resultsfromourcodewiththeSTP-formulationandbranching strategy min-max-infeas) to the result from BARON applied to the formulation giving the best bound, we see that our code produces better bounds in 7 unsolved instances (A1, A3–A6, C1–C2), BARON wins in 5 unsolved instances (A0, B0–B2, C0), while equal 

123

<!-- page 18 -->

J Glob Optim (2013) 56:897–916 

914 

**Table 8** Relative optimality gap after one CPU-hour for each of the formulations 

|Instance|PQ||TP||STP||
|---|---|---|---|---|---|---|
||ub|gap|ub|gap|ub|gap|
|A0|−24340_._44|0.344|−34715_._67|0.048|−**35812**_._**33**|**0**.**016**|
|A1|−29207_._42|0.030|−29239_._98|**0**.**021**|−**29276**_._**56**|**0**.**021**|
|A2|−**23044**_._**16**|0.010|−23042_._04|**0**.**008**|−23042_._04|0.010|
|A3|−30576_._87|0.245|−39365_._81|0.028|−**39446**_._**54**|**0**.**022**|
|A4|−36517_._07|0.147|−**38377**_._**23**|**0**.**101**|−33687_._13|0.210|
|A5|−5168_._78|0.817|−18165_._06|0.357|−**24015**_._**54**|**0**.**150**|
|A6|−4446_._61|0.895|−31344_._65|0.262|−**37074**_._**67**|**0**.**127**|
|A7|−12498_._86|0.720|−**40554**_._**40**|**0**.**092**|−38074_._67|0.148|
|A8|−6506_._23|0.788|−**29104**_._**03**|**0**.**051**|−28795_._26|0.061|
|A9|−21553_._97|0.017|−17157_._62|0.218|−**21912**_._**35**|**0**.**001**|
|B0|−15516_._33|0.658|−18646_._01|0.588|−**20802**_._**12**|**0**.**540**|
|B1|−26518_._82|0.594|−36904_._00|0.433|−**50055**_._**21**|**0**.**230**|
|B2|−4299_._77|0.923|−12399_._21|0.779|−**18567**_._**64**|**0**.**669**|
|B3|−11842_._86|0.840|−15708_._79|0.788|−**18327**_._**40**|**0**.**753**|
|B4|−8955_._51|0.849|−**13786**_._**45**|**0**.**768**|−3711_._84|0.938|
|B5|−**14672**_._**44**|**0**.**758**|−3858_._44|0.936|−10653_._72|0.824|
|C0|−9106_._04|0.907|−15158_._92|0.845|−**15197**_._**45**|**0**.**842**|
|C1|−17492_._55|0.852|−16252_._68|0.863|−**25196**_._**93**|**0**.**786**|
|C2|−7411_._96|0.945|−**12476**_._**00**|**0**.**908**|−7497_._52|0.945|
|C3|−16351_._75|0.875|−**20675**_._**44**|**0**.**841**|−7163_._54|0.945|



bounds are obtained in the remaining 6 unsolved instances (A7–A8, B3–B5, C3). The differences are however small, and replacement of one optimizer by its alternative yields a relative improvement below 1% in all instances. A comparison between the two last columns, shows that the min-max-infeas strategy performs better than the max-infeas strategy in 12 instances (A0–A6, B0–B1, C0–C2), and shows weaker performance only in instance B2. Although the margins between the two strategies are small, the min-max-infeas seems to add to the efficiency of the algorithm. 

The upper bounds, and thereby the optimality gap, produced by the default upperbounding techniques in BARON also depend on what formulation we apply. Columns 2, 4 and 6 in Table 8 contain the upper bounds _ub_ on the optimal cost upon completion or interruption of BARON. In the columns labeled gap in the same table, we show for each formulation the remaining relative optimality gaps, that is �� _<u>ublb</u>_ − _<u>lb</u>_ ��, where _lb_ refers to the lower bounds computed by BARON and reported in Table 7. Since our code does not include any heuristic for computing feasible solutions, the optimality gaps and upper bounds are consistently weaker than those provided by BARON, and are not included in the table. We observe that in many instances, the qualities of the best feasible solutions found can be quite different for different formulations. The largest differences between the best and second best formulations in this respect are observed in instances C2 (the TP-bound improves the STP-bound by 66%) and B2 (the TP-bound improves the STP-bound by almost 50%). The optimality gaps vary correspondingly, and in 11 unsolved instances, the gap is minimized by 

123

<!-- page 19 -->

J Glob Optim (2013) 56:897–916 

915 

applying the STP-formulation. In 7 unsolved instances, the TP-formulation gives the smallest gap, whereas the PQ-formulation wins only in instance B5. 

In the hardest instances, the optimality gap remains wide even after one CPU-hour, regardless of what formulation is applied (in instance C1, it is above 90% for all formulations). We ran BARON for 10 CPU-hours on a selection of instances, but observed only marginal improvement of the lower bounds. 

## **8 Concluding remarks** 

In this paper, we have proved formally that the pooling problem is strongly NP-hard by constructing a polynomial reduction from the maximum independent vertex set problem. We have also showed that the problem remains strongly NP-hard when there is only one pool and no direct arcs from sources to terminals. Moreover, we have derived new formulations for the problem based on terminal proportion variables. In the strongest model, denoted the STPformulation, we have combined source and terminal proportion variables. This formulation is proved to be stronger than the popular PQ-formulation based uniquely on source proportions. We have also suggested a new branching strategy that performs well in combination with the STP-formulation. 

Computational experiments with 14 instances from the open literature and 20 large-scale randomly generated instances have confirmed the strength of the STP-formulation. To evaluate the effectiveness of the branching strategy for the STP-formulation, we have implemented a branch-and-bound algorithm in C++. Computational experiments with large-scale instances, most of which are too large to be solved to optimality, indicate that the new branching strategy helps to improve the lower bound on the optimal objective function value. 

## **References** 

- Adhya, N., Tawarmalani, M., Sahinidis, N.V.: A Lagrangian approach to the pooling problem. Ind. Eng. Chem. Res. **38** (5), 1956–1972 (1999) 

- Al-Khayyal, F.A., Falk, J.E.: Jointly constrained biconvex programming. Math. Oper. Res. **8** (2), 273– 286 (1983) 

- Almutairi, H., Elhedhli, S.: A new Lagrangian approach to the pooling problem. J. Glob. Optim. **45** (2), 237– 257 (2009) 

- Audet, C., Brimberg, J., Hansen, P., Le Digabel, S., Mladenovi´c, N.: Pooling problem: alternate formulations and solution methods. Manag. Sci. **50** (6), 761–776 (2004) 

- Audet, C., Hansen, P., Jaumard, B., Savard, G.: A branch and cut algorithm for nonconvex quadratically constrained quadratic programming. Math. Program. **87** (1), 131–152 (2000) 

Baker, T.E., Lasdon, L.S.: Successive linear programming at Exxon. Manag. Sci. **31** (3), 264–274 (1985) 

- Ben-Tal, A., Eiger, G., Gershovitz, V.: Global minimization by reducing the duality gap. Math. Program. **63** (1–3), 193–212 (1994) 

- Floudas, C.A., Aggarwal, A.: A decomposition strategy for global optimum search in the pooling problem. Oper. Res. J. Comput. **2** (3), 225–235 (1990) 

- Floudas, C.A., Visweswaran, V.: A global optimization algorithm (GOP) for certain classes of nonconvex NLPs–I. Theory. Comput. Chem. Eng. **14** (12), 1397–1417 (1990) 

- Foulds, L.R., Haugland, D., Jörnsten, K.: A bilinear approach to the pooling problem. Optimization **24** (1), 165– 180 (1992) 

- Garey, M.R., Johnson, D.S.: Computers and Intractability: A Guide to the Theory of NP-Completeness. W. H. Freeman and Company, New York (1979) 

- Gounaris, C.E., Misener, R., Floudas, C.A.: Computational comparison of piecewise-linear relaxations for pooling problems. Ind. Eng. Chem. Res. **48** (12), 5742–5766 (2009) 

- Griffith, R.E., Stewart, R.A.: A nonlinear programming technique for the optimization of continuous processing systems. Manag. Sci. **7** , 379–392 (1961) 

123

<!-- page 20 -->

J Glob Optim (2013) 56:897–916 

916 

Haverly, C.A.: Studies of the behavior of recursion for the pooling problem. ACM SIGMAP Bull. **25** , 19– 28 (1978) 

Haverly, C.A.: Behavior of recursion model-more studies. ACM SIGMAP Bull. **26** , 22–28 (1979) 

- Karuppiah, R., Grossmann, I.E.: Global optimization for the synthesis of integrated water systems in chemical processes. Comput. Chem. Eng. **30** (4), 150–173 (2006) 

- Liberti, L., Pantelides, C.C.: An exact reformulation algorithm for large nonconvex NLPs involving bilinear terms. J. Glob. Optim. **36** (2), 161–189 (2006) 

- McCormick, G.P.: Computability of global solutions to factorable nonconvex programs: part I—convex underestimating problems. Math. Program. **10** (1), 147–175 (1976) 

- Meyer, C.A., Floudas, C.A.: Global optimization of a combinatorially complex generalized pooling problem. AIChE J. **52** (3), 1027–1037 (2006) 

- Misener, R., Gounaris, C.E., Floudas, C.A.: Mathematical modeling and global optimization of largescale extended pooling problems with the (EPA) complex emissions constraints. Comput. Chem. Eng. **34** , 1432–1456 (2010) 

- Palacios-Gomez F. Lasdon, L., Lasdon, F., Engquist, M.: Nonlinear optimization by successive linear programming. Manag. Sci. **28** (10), 1106–1120 (1982) 

- Quesada, I., Grossmann, I.E.: Global optimization of bilinear process networks with multicomponent flows. Comput. Chem. Eng. **19** (12), 1219–1242 (1995) 

- Ryoo, H.S., Sahinidis, N.V.: Global optimization of nonconvex NLPs and MINLPs with applications in process design. Comput. Chem. Eng. **19** (5), 551–566 (1995) 

- Sahinidis, N.V.: BARON: a general purpose global optimization software package. J. Glob. Optim. **8** (2), 201– 205 (1996) 

- Sahinidis, N.V., Tawarmalani, M.: Accelerating branch-and-bound through a modeling language construct for relaxation-specific constraints. J. Glob. Optim. **32** (2), 259–280 (2005) 

- Sarker, R.A., Gunn, E.A.: A simple SLP algorithm for solving a class of nonlinear programs. Eur. J. Oper. Res. **101** (1), 140–154 (1997) 

- Shectman, J.P., Sahinidis, N.V.: A finite algorithm for global minimization of separable concave programs. J. Glob. Optim. **12** (1), 1–35 (1998) 

- Sherali, H.D., Adams, W.P.: A Reformulation-Linearization Technique for Solving Discrete and Continuous Nonconvex Problems. Kluwer, Dordrecht (1999) 

- Sherali, H.D., Adams, W.P., Driscoll, P.J.: Exploiting special structures in constructing a hierarchy of relaxations for 0-1 mixed integer problems. Oper. Res. **46** (3), 396–405 (1998) 

- Visweswaran, V., Floudas, C.A.: A global optimization algorithm (GOP) for certain classes of nonconvex NLPs–II. Application of theory and test problems. Comput. Chem. Eng. **14** (12), 1419–1434 (1990) 

- Zhang, J.H., Kim, N.H., Lasdon, L.: An improved successive linear-programming algorithm. Manag. Sci. **31** (10), 1312–1331 (1985) 

123
