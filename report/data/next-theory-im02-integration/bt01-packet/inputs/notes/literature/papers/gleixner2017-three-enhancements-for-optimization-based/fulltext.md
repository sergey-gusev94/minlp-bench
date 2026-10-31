<!-- page 1 -->

## Zuse Institute Berlin 





<!-- Start of picture text -->
Takustrasse 7<br>D-14195 Berlin-Dahlem<br>Germany<br><!-- End of picture text -->

AMBROS M. GLEIXNER TIMO BERTHOLD BENJAMIN M ¨ULLER STEFAN WELTGE 

# **Three Enhancements for Optimization-Based Bound Tightening** 

This report has been published in the Journal of Global Optimization. Please cite as: 

A. Gleixner, T. Berthold, B. M¨uller, S. Weltge. Three Enhancements for Optimization-Based Bound Tightening. Journal of Global Optimization, 67(4):731–757, DOI:10.1007/s10898-016-0450-4 

ZIB Report 15-16 (March 2016)

<!-- page 2 -->

Herausgegeben vom Konrad-Zuse-Zentrum f¨ur Informationstechnik Berlin Takustraße 7 D-14195 Berlin-Dahlem 

Telefon: 030-84185-0 Telefax: 030-84185-125 

e-mail: `bibliothek@zib.de` URL: `http://www.zib.de` 

ZIB-Report (Print) ISSN 1438-0064 ZIB-Report (Internet) ISSN 2192-7782

<!-- page 3 -->

## Three Enhancements for Optimization-Based Bound Tightening<sup>_∗_</sup> 

Ambros M. Gleixner<sup>†</sup> Timo Berthold<sup>‡</sup> Benjamin M¨uller<sup>§</sup> Stefan Weltge<sup>¶</sup> 

March 7, 2016 

###### **Abstract** 

Optimization-based bound tightening (OBBT) is one of the most effective procedures to reduce variable domains of nonconvex mixed-integer nonlinear programs (MINLPs). At the same time it is one of the most expensive bound tightening procedures, since it solves auxiliary linear programs (LPs)—up to twice the number of variables many. The main goal of this paper is to discuss algorithmic techniques for an efficient implementation of OBBT. 

Most state-of-the-art MINLP solvers apply some restricted version of OBBT and it seems to be common belief that OBBT is beneficial if only one is able to keep its computational cost under control. To this end, we introduce three techniques to increase the efficiency of OBBT: filtering strategies to reduce the number of solved LPs, ordering heuristics to exploit simplex warm starts, and the generation of Lagrangian variable bounds (LVBs). The propagation of LVBs during tree search is a fast approximation to OBBT without the need to solve auxiliary LPs. 

We conduct extensive computational experiments on MINLPLib2. Our results indicate that OBBT is most beneficial on hard instances, for which we observe a speedup of 17% to 19% on average. Most importantly, more instances can be solved when using OBBT. 

**Keywords.** MINLP, optimization-based bound tightening, optimality-based bound tightening, OBBT, propagation, bound tightening 

### **1 Introduction** 

The state-of-the-art algorithm for solving general factorable nonconvex mixed-integer nonlinear programs to _ε_ -global optimality is spatial branch-and-bound, see, e.g., [29, 47, 48]. Its performance mainly depends on the tightness of the convex relaxation, which in turn depends on the bounds of the variables involved in nonconvex nonlinear terms. For this reason, bound tightening algorithms have become a crucial component of global MINLP solvers. This paper is concerned with _optimization-based bound tightening_ , in short _OBBT_ , which in its most basic form is a straightforward technique that minimizes and maximizes each variable over the relaxation at hand. We develop methods to more efficiently deduce information from OBBT and to exploit dual information to learn valid inequalities. This reduces the overall computational cost of OBBT and the whole solving process. 

We consider _mixed-integer nonlinear programs (MINLPs)_ of the form 



where _c ∈_ R<sup>_n_</sup> is the objective function vector, _ℓ_ and _u_ are the vectors of lower bounds _ℓ ∈_ (R _∪{−_ ∞ _}_ )<sup>_n_</sup> and upper bounds ( _ui ∈_ R _∪{_ +∞ _}_ )<sup>_n_</sup> , _I ⊆{_ 1 _,..., n}_ is the index set of variables required to take integral values, and the constraint functions _gk_ : [ _ℓ, u_ ] _→_ R (and hence the feasible region) may be nonconvex. We do not make any assumptions on the smoothness of the nonlinearities, since there are interesting applications with nonsmooth components, e.g., piecewiselinear functions, and algorithms that are based on polyhedral relaxations often allow nondifferentiabilities, see, e.g., [56]. 

> _∗_ This work was supported by the Research Campus Modal “Mathematical Optimization and Data Analysis Laboratories” funded by the German Ministry of Education and Research. 

> †Zuse Institute Berlin, Takustr. 7, 14195 Berlin, Germany, `gleixner@zib.de` 

> ‡Fair Isaac Europe Ltd, c/o Zuse Institute Berlin, Takustr. 7, 14195 Berlin, Germany, `timoberthold@fico.com` 

> §Zuse Institute Berlin, Takustr. 7, 14195 Berlin, Germany, `benjamin.mueller@zib.de` 

> ¶Otto-von-Guericke-Universit¨at Magdeburg, Universit¨atsplatz 2, 39106 Magdeburg, Germany, `weltge@ovgu.de` 

1

<!-- page 4 -->

<!-- Start of picture text -->
y<br>2<br>1<br>0 x<br>− 4 − 3 − 2 − 1 0 1 2 3 4<br>− 1<br>− 2<br><!-- End of picture text -->

Figure 1: Convex envelope of _x �→_ 0 _._ 1 _x_<sup>3</sup> _−_ 1 _._ 1 _x_ over domains [ _−_ 4 _,_ 4], [ _−_ 3 _,_ 4], and [ _−_ 2 _,_ 4] 

Note that many MINLP solvers require the constraint functions to be _factorable_ [36]. Furthermore, we may restrict ourselves to a linear objective function since we can rewrite any nonlinear objective function _f_ as constraint _f_ ( _x_ ) _− x_ 0 ⩽ 0 and minimize the additional auxiliary variable _x_ 0. 

There are many real-world applications that are inherently nonlinear and need to be tackled by MINLP, for an overview see, e.g., [27]. This induces a growing need for MINLP algorithms that are at the same time innovative from a theoretical perspective and efficient in practice, properly integrated into common, stable software implementations that target solving instances of relevant size from a broad field of applications. 

In the following, we will discuss the particular importance of tight bounds for solving nonconvex MINLPs with spatial branch-and-bound and give an overview of existing bound tightening techniques from the literature. 

#### **1.1 Domain-Dependent Relaxations** 

The function of bound tightening algorithms for MINLPs is twofold: first to strengthen the associated convex relaxation and second to reduce the size of the domains of the variables over which enumerative search is performed. Though these objectives are different, they are closely related. 

An important characteristic of branching on continuous variables is that the optimum _x_<sup>_∗_</sup> of the relaxation on which branching is performed typically stays inside the domains of both created subproblems. This stands in marked contrast to branching on integer variables with a fractional relaxation value, where _x_<sup>_∗_</sup> is immediately excluded from the domains of the subproblems by rounding. Besides generating locally valid outer approximation cuts, bound tightening is one of the most important features for an efficient implementation of a branch-and-bound algorithm for nonconvex MINLPs, see, e.g., [24]. 

Figure 1 illustrates how the convex envelope of the nonconvex function _x �→_ 0 _._ 1 _x_<sup>3</sup> _−_ 1 _._ 1 _x_ depends on the size of the domain over which it is computed: As the lower bound on variable _x_ increases, the convex envelope approaches the graph of the function. For _x_ ⩾ 0, we can see that the function even becomes convex; in this case, i.e., if convexity is known, the feasibility of the constraint _x �→_ 0 _._ 1 _x_<sup>3</sup> _−_ 1 _._ 1 _x_ ⩽ _y_ could be enforced by separation instead of spatial branching, which is much more efficient. 

This example demonstrates that _tighter bounds imply tighter relaxations_ beyond the trivial fact that they reduce the size of the domains. In the following we will see that, vice versa, _tighter relaxations imply tighter bounds_ . 

#### **1.2 Literature Review: Bound Tightening for MINLP** 

Presolving algorithms in mathematical programming aim at improving the performance and numerical robustness of solution algorithms by transforming the problem so that each optimal solution of the resulting problem can be transformed back to an optimal solution of the original formulation. Bound tightening algorithms may be considered to be a restricted form of presolving in which extensive reformulations of the problem are limited in a way that they can be applied easily during the branch-and-bound search. For mixed-integer linear programming, their study can be traced back to the seminal work of Dantzig et al. [20], who apply what is today known as _reduced cost fixing_ to an instance of the traveling salesman problem with 49 cities. We refer to [50], [22], [1], and the recent study of [23] for an overview of presolving and propagation techniques for general MIPs. The following focuses on the nonlinear case. 

Under _feasibility-based bound tightening_ (FBBT), we subsume bound tightening algorithms that use purely primal feasibility arguments and remove parts of the domains in which no feasible solutions are contained. The most fundamental of these techniques is based on interval arithmetic, see, e.g., [9]. It amounts to computing the activity of nonlinear expressions over the domains of the variables (forward propagation) and conversely propagating the bounds on the constraint 

2

<!-- page 5 -->

activities back to the bounds of the variables (backward propagation). Implementations usually rely on the representation of the nonlinear terms as nodes of an expression graph, see [10] or [57] for details. 

As Belotti et al. [8, 9] point out, this is an iterative process that may produce a series of smaller and smaller domains that converge only in the limit, even if all constraints are linear. As a consequence, MIP solvers typically restrict the maximum rounds of consecutive FBBT propagations. Belotti et al. show that the resulting vector of intervals can be interpreted as a fixed point of an operator on a suitable lattice and—for linear constraints—can be computed in finite time by solving a large linear program. Feasibility-based reductions can be strengthened by exploiting integer information as in MIP solvers. Examples are globally available information such as implications between variables and mutually exclusive binary assignments derived from constraints with knapsack-like structure, see, e.g., [1, Chap. 7, 10]. A more expensive form of FBBT is presented by Belotti [7], who proposes to apply FBBT to convex combinations of two linear inequalities of the LP relaxation. 

_Optimality-based reductions_ (not to be confused with OBBT) may additionally discard feasible and even optimal solutions as long as they guarantee that at least one optimal solution remains feasible for the reduced problem. They often exploit the knowledge of an _objective cut-off_ , i.e., given that we are minimizing, an upper bound on the optimal objective function value of the MINLP, which can be obtained from the best known solution. A classical example is the technique of _marginals-based bound tightening_ by [49], which extends reduced cost bound tightening for MIPs by using Lagrange multipliers from convex relaxations. Suppose _g_ ( _x_ ) ⩽ _g_ 0 denotes a constraint that is active in an optimal solution to a convex NLP relaxation with associated dual multiplier _λ >_ 0, and let _U_ be the objective cut-off and _L_ a lower bound on the optimal objective function value (typically from the relaxation), then 



is valid for all solutions with better (lower) objective function value than _U_ . 

If the constraint _g_ ( _x_ ) ⩽ _g_ 0 is not active, then _λ_ is zero and (2) cannot be applied. However, if we fix _g_ ( _x_ ) = _g_ 0, solve the relaxation again, and obtain a tighter bound _L_<sup>˜</sup> _> U_ , then this proves that _g_ ( _x_ ) _< g_ 0 must hold for all optimal solutions. If the associated dual multiplier _λ_<sup>˜</sup> in this restricted relaxation is positive, then 



is valid. This is typically applied for the special case of bound constraints, i.e., when _g_ ( _x_ ) = _xi_ for some variable _xi_ . In this case, the presented inequalities immediately yield tighter domains. 

Note that there are optimality-based arguments that do not rely on the explicit availability of dual multipliers. Simple examples are the FBBT-like propagation of the objective function versus the objective cut-off value [1, Sec. 7.6] or the removal of dominated columns in linear programming [60]. 

The term _shaving_ or _aggressive FBBT_ (see, e.g., [43]) refers to what is called _probing_ in mixed-integer linear programming [50]: tentatively tightening the lower or upper bound of a single variable and applying propagation in the hope of proving infeasibility and excluding this subdomain from further consideration. This is typically performed without solving relaxations, but it can include both feasibility- and optimality-based reductions. While in MIP solvers this is typically applied to binary variables only, see, e.g., [1], for MINLPs this has been found beneficial also for continuous variables [10, 41]. Iterating over all variables, it is considerably more expensive than applying FBBT to the global domains. At the same time it is potentially stronger because it exploits the appearance of variables across several constraints. Inequality (3) can be considered as an expensive form of shaving that solves the (restricted) relaxation. 

In the related context of branching, [55] consider the situation when a node is pruned because the dual bound of the relaxation exceeds the primal objective limit. They discuss the possibility of extending the dual argument to a larger box and hence remove parts of the unpruned sibling node under specific assumptions. 

In general, techniques based on dual relaxation solutions as reviewed above may only be considered cheap because the vector of dual multipliers is readily available after solving the relaxation. A technique that requires the solution of _additional_ relaxations is optimization-based bound tightening, which is the central topic of this paper and will be explained in detail in the next section. 

#### **1.3 Optimization-Based Bound Tightening** 

Given an MINLP as in (1) with a convex relaxation _R_ of its feasible region, classical OBBT computes the tightest bounds valid for all relaxation solutions by in turn minimizing and maximizing each variable, 



3

<!-- page 6 -->

Often a polyhedral relaxation is used. In this case, applying a full round of OBBT amounts to solving 2 _n_ linear programs. Even though this is possible efficiently, it is an expensive algorithm when compared to the average amount of work performed at a node of a spatial branch-and-bound tree. 

This straightforward idea must have been folklore knowledge in the mathematical programming community for a long time. It was first mentioned in the global optimization literature by Quesada and Grossmann [46] in the context of optimizing heat exchanger networks. Soon after, it became a regular component of generic global optimization algorithms, see [47], [34], or [52] for examples. In these references it is described as a bound tightening procedure applied at the root node of a tree search, i.e., to tighten the global bounds of the MINLP. 

If an upper bound on the optimal objective function value is available, OBBT can be strengthened by adding an objective cut-off to the relaxation, 



which renders it an optimality-based procedure. Zamora and Grossmann [62] have first used this idea in a “branch-andcontract” algorithm, which employs OBBT aggressively at every node of a spatial branch-and-bound tree, solving convex NLP relaxations. In order to control the effort that is spent on solving NLPs, they develop strategies to apply OBBT selectively to those variables which appear in nonconvex terms of the nonlinear functions and to those bounds which have large distance from the value of the variable in the current solution of the relaxation. 

Examples of MINLP solvers implementing OBBT are _α_ BB [3, 4], ANTIGONE [38, 40], Couenne [10, 17], LaGO [32, 44], and SCIP [1, 51, 57]. It is mostly applied at the root node and within the search tree only with limited frequency or based on its success rate. ANTIGONE, for instance, measures the success of OBBT by the reduction of the box volume and disables it for all children nodes once the rate of reduction drops below a given threshold. Even then it restarts OBBT within the search tree with a probability of 2<sup>_λ−_tree depth</sup> , _λ_ = 1 by default. Couenne implements a similar strategy. 

Because OBBT uses the convex relaxation directly, it is a particularly good example for the mutual interaction between a tight relaxation and tight bounds as discussed in Section 1.1. If the relaxation is refined after applying OBBT, another application of OBBT may result in further bound strengthenings. In this spirit, [14] present a theoretical study of an iterated version of OBBT. 

The increased computational effort of OBBT is often justified because it can provide tighter bounds than the ones computed by many cheaper methods. Its strength lies in the consideration of (the relaxations of) all constraints at once and in combination with the objective cut-off. As such, it dominates any bound tightening technique that relies solely on the relaxation. This includes, e.g., FBBT on the linear relaxation and optimality-based reduced cost propagation. 

**Remark 1** (Optimization-Based and Optimality-Based Bound Tightening) **.** _Note that, while OBBT is sometimes labeled_ optimality _-based bound tightening, this is slightly misleading: It is only one among many bound tightening procedures that exploit optimality and is applicable also when no objective cut-off limit is available. The defining feature of OBBT is the solution of_ optimization _problems, hence we use it as an abbreviation for_ optimization-based bound tightening _. In this paper we consider the solution of linear programs, but the optimization problems may be of more general form such as convex NLPs [62] or even partially solved MINLPs [30, 33]._ 

The rest of the paper is organized as follows. In Section 2, we show how dual solutions encountered during OBBT can be used to derive valid inequalities that approximate the effect of OBBT when propagated during the branch-and-bound search. In Section 3, we discuss strategies to reduce the computational cost of OBBT by saving unnecessary LP solves and exploiting the warm-starting capability of the simplex algorithm through a greedy ordering heuristic. We use an implementation based on the MINLP solver SCIP [51] to analyze the performance impact of these methods on a set of publicly available benchmark instances in Section 4. Section 5 gives concluding remarks. 

### **2 One-Row Relaxations by OBBT** 

This section presents our main contribution: a new technique exploiting the potentially expensive solution of the OBBT LPs (5) beyond simply obtaining tighter bounds on variable _xk_ . To this end, we observe that the proof of optimality given by a dual solution of (5) can be used to generate globally valid inequalities that approximate OBBT locally. 

#### **2.1 Lagrangian Variable Bounds** 

Besides valid bounds for variable _xk_ , solving (5) yields dual multipliers that prove that no _x ∈ R_ with _c_<sup>T</sup> _x_ ⩽ _U_ —and by that no MINLP solution with improved objective function value—can lie outside these bounds. The following theorem uses basic LP duality to derive this proof in form of a valid inequality. 

4

<!-- page 7 -->

**Theorem 1** (Lagrangian Variable Bounds) **.** _Suppose we have a linear relaxation of an MINLP of form_ (1) _, the feasibility set of this relaxation be_ 



_with A ∈_ R<sup>_p×n_</sup> _and b ∈_ R<sup>_p_</sup> _, and a valid upper bound U on the optimal objective value of_ (1) _. Furthermore, suppose we have an optimal primal–dual solution_ ( _x_ ˜ _, λ_<sup>˜</sup> _,_ ˜ _µ_ ) _to_ 



_where λ_<sup>˜</sup> _∈_ R _≥_<sup>_p_</sup> 0<sup>_is the vector of dual multipliers for Ax_⩾</sup><sup>_b andµ_˜⩽0</sup><sup>_is the dual multiplier associated with the objective_</sup> _cut-off constraint._ 

_Let r_ ˜ = _ek − A_<sup>T</sup> _λ_<sup>˜</sup> _− c_ ˜ _µ be the vector of reduced costs, where ek is the k-th unit vector. Then_ 



_is a valid inequality for all x ∈ R ∩{x ∈_ R<sup>_n_</sup> _| c_<sup>T</sup> _x_ ⩽ _U}, which is tight at x._ ˜ _If_ ( _x_ ˜ _, λ_<sup>˜</sup> _,_ ˜ _µ_ ) _with λ_<sup>˜</sup> ⩽ 0 _and µ_ ˜ ⩾ 0 _is optimal for_ 



_then the same holds for_ 



_Proof._ Aggregating the rows of _Ax_ ⩾ _b_ with _λ_<sup>˜</sup> and adding _µ_ ˜ times the cut-off constraint gives the valid inequality ( _λ_<sup>˜T</sup> _A_ + _µ_ ˜ _c_<sup>T</sup> ) _x_ ⩾ _λ_<sup>˜T</sup> _b_ + _µ_ ˜ _U_ in case of minimization and ( _λ_<sup>˜T</sup> _A_ + _µ_ ˜ _c_<sup>T</sup> ) _x_ ⩽ _λ_<sup>˜T</sup> _b_ + _µ_ ˜ _U_ for maximization. By definition of _r_ ˜, this is equivalent to (8) and (10), respectively. The tightness of (8) and (10) follows from complementary slackness. 

We will refer to valid inequalities of type (8) and (10) as _Lagrangian variable bounds_ (LVBs). As can be seen, they are a consequence of basic duality theory. We want to note that their validity also follows from a special instantiation of the (PU-PR) range reduction framework presented in [55]. 

LVBs can be viewed as a one-row relaxation of the given MINLP. In mixed-integer linear programming one-row relaxations are a fundamental ingredient in the generation of general-purpose cutting planes such as Gomory mixedinteger cuts [25, 26], mixed-integer rounding cuts [42, 35], or Chv´atal-Gomory cuts [15, 13]. We will use this concept for fast propagation. 

**Remark 2** (Nonexisting and Trivial LVBs) **.** _It is not guaranteed that useful LVBs exist:_ 

_1. If OBBT fails due to_ (7) _or_ (9) _being unbounded, then no dual feasible solution exists from which an LVB can be derived._ 

_2. If the OBBT bound is implied only by problem constraints, i.e., r_ ˜ _and µ_ ˜ _are zero in the dual solution, then the right-hand side of the LVB is the constant λ_<sup>˜T</sup> _b and the LVB reads xk_ ⩾ _x_ ˜ _k or xk_ ⩽ _x_ ˜ _k._ 

_3. If OBBT fails to tighten bounds, i.e.,_ (7) _equals ℓk or_ (9) _equals uk, then λ_<sup>˜</sup> = 0 _, µ_ ˜ = 0 _are optimal dual multipliers. For these,_ (8) _and_ (10) _read xk_ ⩾ _xk and xk_ ⩽ _xk, respectively._ 

_In the last two cases we call the LVBs_ trivial _since they do not contain any useful information. We call them_ nontrivial _if a variable other than xk appears with a nonzero multiplier on the right-hand side of_ (8) _or_ (10) _._ 

_Note that in the presence of dual degeneracy, the optimal dual multipliers λ_<sup>˜</sup> _and µ_ ˜ _may be nonzero even when OBBT fails to tighten the bound as in case three. We have encountered this in our experiments. In general, LVBs are frequently nontrivial as observed empirically in Section 4. This is illustrated by the following example._ 

**Example 1** (Nontrivial LVBs) **.** _Consider the nonconvex, polynomial NLP_ 



5

<!-- page 8 -->

_Figure 2a shows its feasible region—a one-dimensional curve—between the initial bounds −_ 4 _and_ 4 _. The shaded region over which OBBT is performed is defined by the linear relaxation_ 



_and the dashed objective cut-off resulting from the zero solution. Minimizing x over this region gives the dual solution_ ( _λ_<sup>˜</sup> _,_ ˜ _µ_ ) = (10 _/_ 9 _,_ 0 _,_ 0 _,_ 0 _, −_ 10 _/_ 9) _, the lower bound −_ 16 _/_ 9 _, and the LVB_ 



_As soon as a feasible solution with negative (better) objective function value is found,_ (13) _gives an even tighter lower bound. Maximizing x does not immediately tighten its upper bound, still the nontrivial LVB_ 



_can be generated from the dual solution_ ( _λ_<sup>˜</sup> _,_ ˜ _µ_ ) = (0 _,_ 0 _,_ 0 _,_ 10 _/_ 37 _,_ 0) _. In this two-variable example, this is only the rightmost facet of R. In general, this gives a valid, but redundant, inequality that might not be part of the relaxation. While the inequality is redundant for the relaxation, propagating it by using integrality information on the variables might lead to bound tightenings that could not be deduced from single rows of the relaxation. Figure 2b shows the new bounds and tightened relaxation._ 



<!-- Start of picture text -->
y max x y<br>2 2<br>R R<br>1 1<br>0 x 0 x<br>− 4 − 3 − 2 − 1 0 1 2 3 4 − 4 − 3 − 2 − 1 0 1 2 3 4<br>− 1 − 1<br>− 2 min x − 2<br>(a) Initial relaxation (b) Tightened bounds and relaxation<br>y−x  ⩽0 y−x  ⩽0<br><!-- End of picture text -->

Figure 2: Two-variable example for OBBT with objective cut-off constraint 

Example 13 above also demonstrates that applying another round of OBBT would tighten the lower bound of _x_ even further—from _−_ 16 _/_ 9 to almost zero. As can be seen, continuing to iterate between OBBT and the refinement of the relaxation would result in an infinite series of lower bounds on _x_ that converge towards zero. The difficulty in iterating OBBT is its high computational cost. The propagation of LVBs as explained in the next section, however, is cheap and may still be effective. 

#### **2.2 OBBT via FBBT** 

Lagrangian variable bounds can be seen as a local approximation of the effect of OBBT. Instead of minimizing a variable _xk_ over the complete linear relaxation and the objective cut-off constraint as in (7), we could have obtained the same bound tightening by minimizing _xk_ over the one-row relaxation given by the optimal dual solution ( _λ_<sup>˜</sup> _,_ ˜ _µ_ ), which is equivalent to the LVB (8): 



6

<!-- page 9 -->

The last minimization is now easily performed by replacing the right-hand side variables of the LVB with one of their bounds, giving the valid lower bound 



For maximization, we obtain the analogous upper bound 



This is essentially the same as applying FBBT to the LVB inequalities. 

When initially created, this gives the same bound as OBBT because ( _λ_<sup>˜</sup> _,_ ˜ _µ_ ) are optimal and hence (16) holds with equality. Later during the search, whenever the domain of some variable _x j_ appearing with _r_ ˜ _j̸_ = 0 on the right-hand side is reduced, the LVB implies a tighter bound.<sup>1</sup> This holds both for tighter globally valid bounds as well as for bounds tightened through branching. Furthermore, if an improved primal solution is found, then the value of _U_ may also be updated in the LVB inequalities. This is because Theorem 1 holds for _any_ valid upper bound _U_ . If _µ_ ˜ _<_ 0, then this also leads to a tighter value in (18) and (19). 

In these cases, the LVB bound may be weaker than the bound that would be obtained from reapplying OBBT for two reasons. First, the dual solution from which the LVB was constructed is still dual feasible, but may not be optimal anymore; second, the LP relaxation may have been tightened by additional rows that were not present when performing OBBT initially. However, in stark contrast to OBBT, LVBs can be propagated very efficiently. This motivates the application of LVBs within a spatial branch-and-bound algorithm in the following scheme: 

1. Generate LVBs while performing OBBT during the root node. 

2. Propagate them locally at the nodes of the search tree whenever bounds appearing on the right-hand side are reduced by branching and/or propagation. 

3. Propagate them globally whenever an improved primal solution is found. 

The high-level observation that dual feasible solutions encountered during the solution process may be used to construct a one-row relaxation of the LP at hand and that this inequality can be used to tighten the bounds of each variable involved has been made earlier by [55]. Applied unconditionally, however, this idea seems overly expensive and it is rather unclear how to put it to good use. Here, we suggest selecting the dual solutions from OBBT and propagating the resulting LVBs only towards the left-hand side variable. 

**Remark 3** (Redundancy of LVBs) **.** _The main purpose of the LVBs is to identify bounds that are already implied by the relaxation and—by making them explicit—allow improvement of the convex relaxations of nonconvex nonlinear constraints. Unlike MIP cutting planes, LVBs are not designed to cut off the LP optimum. Since they are redundant inequalities, it is not beneficial to add them to the LP relaxation._ 

#### **2.3 The LVB Graph** 

While propagating a single Lagrangian variable bound is a trivial task, a successful tightening may strengthen the effect of other LVBs. This raises the question in which order LVBs should be propagated and how often to repeat a round of propagation. 

We address this issue by considering a directed graph _D_ defined as follows: For each variable _x j_ , _D_ contains a node _v j_ and a node _w j_ representing its lower bound and upper bound, respectively. Let 



be the latest stored LVB implying a lower bound on _xk_ . For each variable _x j_ with _j̸_ = _k_ , we draw a directed arc 

- from _v j_ to _vk_ if _r_ ˜ _j >_ 0, or 

- from _w j_ to _vk_ if _r_ ˜ _j <_ 0. 

> 1Precisely, if _ℓ j_ increases for _r_ ˜ _j >_ 0 in (18) or _r_ ˜ _j <_ 0 in (19), and if _u j_ decreases for _r_ ˜ _j <_ 0 in (18) or _r_ ˜ _j >_ 0 in (19). 

7

<!-- page 10 -->

If otherwise 

_xk_ ⩽ ∑ _r_ ˜ _jx j_ + _µ_ ˜ _U_ + _λ_<sup>˜T</sup> _b, j_ =1 _,...,n_ 

is the latest stored LVB implying an upper bound on _xk_ , for each variable _x j_ with _j̸_ = _k_ , we draw a directed arc 

- from _w j_ to _wk_ if _r_ ˜ _j >_ 0, or 

- from _v j_ to _wk_ if _r_ ˜ _j <_ 0. 

In other words, we draw an arc ( _a, b_ ) if an improvement of bound _a_ strengthens the bound propagated by the latest stored LVB affecting bound _b_ . 

##### **2.3.1 Sorting the LVB Graph** 

Suppose that _D_ does not contain any directed cycle and fix some topological order of its nodes. Clearly, given some (locally) valid lower and upper variable bounds, once we have performed LVB propagation for each single LVB with respect to the order of nodes of _D_ , no additional propagation of a single LVB can further tighten some bound. 

Unfortunately, in general the graph _D_ contains directed cycles and hence does not admit a topological order of its nodes. In this case, it is easy to construct scenarios in which every order of generated LVBs allows further improvements after one round of LVB propagation (by again propagating single LVBs). Even worse, it can be seen that the propagation of LVBs may exhibit the same non-finite convergence behavior as described in [8, 9] for standard FBBT-like propagation of linear constraints. 

In order to at least reduce this effect, we propose to compute a partial (topological) order over _D_ . First, for each connected component of _D_ , compute its strongly connected components, shrink each of them to a single node and topologically sort the resulting acyclic digraph. Finally, sort the LVBs according to that order by replacing each shrunk strongly connected component by some arbitrary order of its members. Note that such an order can be computed in time linear in the size of _D_ , see, e.g., [54]. 

##### **2.3.2 Efficient LVB Propagation** 

We are ready to propose a simple way to efficiently propagate generated LVBs. After every round of OBBT, store the latest computed LVB for each bound, update the LVB graph _D_ and compute the partial order on _D_ as described above. Whenever LVB propagation is called, for each (locally or globally) improved bound label its out-neighbors as _candidates_ . If the global objective cut-off has been improved, add all bounds having an LVB with a nonzero coefficient _µ_ ˜ on its righthand side to the list of candidates. According to the partial order on _D_ , for each candidate we propagate its associated LVB and, if successful, label all its out-neighbors as candidates and proceed with the next candidate with respect to the partial order. 

In every LVB propagation call, this procedure is only performed once. As mentioned above, additional calls might result in further tightenings. However, this is a standard issue for all general propagation routines. For that reason, stateof-the-art solvers dynamically limit the effort spent on propagation and so we also propose to leave this decision to the solver framework itself. 

### **3 Accelerating OBBT** 

Whereas Lagrangian variable bounds aim at leveraging the effect of OBBT, in this section we will discuss three ways to reduce the computational cost for applying OBBT in the first place. These are _selecting_ promising types of variables for OBBT, _filtering_ bounds a priori in which no tightening can occur, and _ordering_ the LPs to be solved. 

#### **3.1 Selecting Variables** 

Because of its cost, it is a natural idea to apply OBBT not for all variables, but more selectively. Since the goal is the tightening of bounds that leads to tighter convex relaxations, it has been suggested by [3] and [62] to restrict OBBT to variables appearing in nonconvex terms, i.e., to candidates for spatial branching. We will refer to variables that appear in nonlinear and nonconvex nonlinear terms as “nonlinear” and “nonconvex” variables, respectively. 

8

<!-- page 11 -->

Binary variables should be excluded from OBBT because the effect of OBBT can be achieved more efficiently as follows: Tentatively fix the variable to zero and one and each time solve the resulting relaxation. The relaxation is infeasible on one side if and only if OBBT would fix the variable to the other side. 

It has been observed, for instance, by [4], that this is computationally more efficient than minimizing and maximizing the binary variable. This is for two reasons: first, because it does not require the modification of the objective function and addition of the objective cut-off constraint; second, when using the simplex method to solve the LPs, then after fixing a variable the LP can be warm started by the dual simplex, while OBBT LPs are warm started by the primal simplex. Computationally, the primal simplex is often less efficient, see, e.g., [12]. Note that this tentative fixing to zero and one is equivalent to applying strong branching [5, 6], which has been found to be a crucial ingredient to state-of-the-art branching rules for mixed-integer linear programming. Strong branching is also used by most state-of-the-art MINLP solvers for branching on integer variables with non-integral value in the relaxation solution, see, e.g., [10, 39, 57]. 

Finally, for numerical reasons, convex nonlinearities can not always be enforced by separating outer approximation constraints; hence also variables that appear only in convex constraints can potentially be selected as branching candidates. Tighter bounds on branching candidates reduce the extent to which enumerative search must be performed. Hence, in the implementation presented in Section 4, we apply OBBT to all nonbinary nonlinear variables, also to those that appear only in convex nonlinear constraints. 

#### **3.2 Filtering Bounds** 

As shown above, LVBs are a dual certificate of the validity of tightened OBBT bounds. The primal counterpart is given by the simple observation that any feasible relaxation solution _x_<sup>_∗_</sup> _∈ R ∩{x | c_<sup>T</sup> _x_ ⩽ _U}_ , certifies that the bounds that are tight at this solution cannot be improved by OBBT. More generally, if _|xi_<sup>_∗−ℓi|_or</sup><sup>_|x_</sup> _i_<sup>_∗−ui|_⩽</sup><sup>_ε_for some</sup><sup>_ε_⩾0, then OBBT</sup> can strengthen the corresponding bound by at most _ε_ . 

This idea is exploited in the branch-and-contract algorithm [62], which inspects the optimal solution _x_<sup>_∗_</sup> of the convex relaxation at the current node of the branch-and-bound tree. OBBT is executed only for those lower and upper bounds for which _|xi_<sup>_∗−ℓi|_and</sup><sup>_|x_</sup> _i_<sup>_∗−ui|_, respectively, exceeds a specified fraction of the domain size of variable</sup><sup>_xi_.This reduces the</sup> number of expensive solutions of OBBT problems for which no or only a small improvement of the bound is possible. 

We observe that it is not necessary to restrict this filtering of bounds to an optimal solution of the relaxation, but that any feasible solution of the relaxation can be used as long as it satisfies the objective cut-off. This includes, in particular, all primal solutions encountered during OBBT. These have the advantage that they are readily available at no additional cost. Beyond that, we can ask the question of how to generate solutions or a sequence of solutions that filter a large amount of bounds at a lower cost than applying OBBT to each of these bounds. To rephrase the task: compute points in _R ∩{x ∈_ R<sup>_n_</sup> _| c_<sup>T</sup> _x_ ⩽ _U}_ that are tight at or close to a large number of yet unfiltered bounds. 

A natural method to achieve this is given by Algorithm 1, which we call _aggressive bound filtering_ . It takes a general direction _v ∈_ R<sup>_n_</sup> with positive objective coefficient for the variables that we want to become tight at their upper bound and negative ones for variables that we want to push towards their lower bound. The algorithm maximizes _v_<sup>T</sup> _x_ over the feasible region over which OBBT operates and filters all bounds at which the resulting solution is tight. Subsequently, positive objective coefficients are set to zero if the corresponding upper bound was filtered and negative objective coefficients are set to zero if the lower bound was filtered. Reoptimizing the filtering problem with reduced _v_ may now give a point at which further bounds become tight and can be filtered. This procedure is iterated until all bounds are filtered, _v_ is reduced to a unit direction—in which case the filtering problem would be identical to applying OBBT in this direction—, or until the success rate, i.e., the number of bounds filtered in the last iteration, drops below a specified threshold _δ_ . 

In order to ensure that the filtering problem is bounded, we force objective coefficients to be nonpositive for variables without upper bound and nonnegative for variables without lower bound. We assume that the relaxation is not empty because this procedure is applied after solving this relaxation for computing the dual bound. The resulting optimal solution can be used to compute the initial sets of unfiltered bounds that are required as input. The repeated solution of the filtering problem is particularly efficient if the relaxation is polyhedral and can be solved using the dual simplex algorithm with warm starts. 

**Remark 4** (Filtering Directions) **.** _Natural candidates for initial directions v are vi_ = 1 _for all i ∈ U_ 0 _, zero otherwise, in order to filter upper bounds; and vi_ = _−_ 1 _for all i ∈ L_ 0 _, zero otherwise, in order to filter lower bounds. Note that even if vi >_ 0 _, the resulting filtering solution x_<sup>_k_</sup> _may be tight at—and hence filter—the lower bound ℓi. One frequently encounters MINLP models that feature nonnegative variables only and allow the zero solution as feasible, at least for the relaxation. In this case, if the objective cut-off bound U is positive, Algorithm 1 started with the “−_ 1 _” direction requires only one iteration to detect that no lower bounds can be strengthened._ 

9

<!-- page 12 -->

|Algo|rithm 1: Aggressive Bound Filtering|
|---|---|
|**in**<br>**ou**<br>**1 be**|: variable bounds[_ℓ,u_], convex relaxation_R ⊆_[_ℓ,u_], objective function vector_c_, objective limit_U_, unfiltered<br>bound indices_L_0_,U_0_⊆{_1_,...,n}_, initial direction_v ∈_R<sup>_n_</sup>, termination threshold_δ ∈_N<br>**t** : reduced index sets<br>˜<br>_L ⊆L_0,<br>˜<br>_U ⊆U_0<br>**gin**|
|**2**<br>**3**|_L_1_←{i ∈L_0_| ℓi̸_=_−_∞_}_<br>`/* 0. exclude unbounded directions */`<br>_U_1_←{i ∈U_0_| ui̸_=∞_}_|
|**4**|**for**_k←_1_,_2_,..._**do**<br>`/* filtering loop */`<br>`/* 1. reduce v to unfilt. directions */`|
|**5**|**foreach**_i ∈Lk−_1_\Lk, vi <_0**do** _vi ←_0<br>|
|**6**|**foreach**_i ∈Uk−_1_\Uk, vi >_0**do** _vi ←_0|
|**7**|**if**_Lk ∪Uk_= /0 or_v_=0**then**<br>`/* 2. check termination */`|
|**8**|break|
|**9**|**else if**_k_⩾2 and_|Lk−_1_\Lk|_+_|Uk−_1_\Uk|_⩽_δ_ **then**|
|**10**|break|
|**11**|_x_<sup>_k_ </sup>=argmax_{v_<sup>T</sup>_x | x ∈R,c_<sup>T</sup>_x_⩽_U}_<br>`/* 3. minimize v */`|
|**12**|_Lk ←{i ∈Lk−_1_| x_<sup>_k_</sup><br>_i̸_ <sup>=</sup><sup>_ℓi}_</sup><br>`/* 4a. filter lower bounds */`<br>|
|**13**<br>**14**|_̸_<br>_Uk ←{i ∈Uk−_1_| x_<sup>_k_</sup><br>_i̸_ <sup>=</sup><sup>_ui}_</sup><br>`/* 4a. filter upper bounds */`<br>**return**<br>˜<br>_L ←Lk,_<br>˜<br>_U ←Uk_|



To summarize, we have identified three different types of solutions that can be used to filter bounds for which applying OBBT is fruitless. In order of increasing computational cost, these are 

- optimal solutions of the convex relaxation computed for bounding, 

- the solutions encountered during OBBT, and 

- the solutions produced by aggressive bound filtering. 

We will refer to the first two as _trivial_ filtering. If tightness is tested exactly as in lines 12 and 13 of Algorithm 1, then the filtering is exact in the sense that only bounds are excluded for which OBBT is guaranteed to find no tightening. This is easily replaced by a test using an absolute or relative threshold. A practical implementation based on floating-point arithmetic needs to use a small nonzero tolerance, even when testing for exact equality. 

**Remark 5** (Filtering vs. LVB Generation) **.** _As noted in Section 2.1, nontrivial LVBs can be learned also from dual OBBT solutions that do not tighten the current bound. In this sense, the filtering of such bounds might reduce the number of generated LVBs. In order to counteract this effect, our implementation uses the following technique that is specific to the simplex method._ 

_Suppose x_<sup>_∗_</sup> _is a solution that we want to use for filtering tight bounds, which might be the initial relaxation solution, a solution of an OBBT LP, or the solution computed during aggressive filter in line 11 of Algorithm 1. Suppose further that xi_<sup>_∗_=</sup><sup>_ℓi, but due to primal degeneracy variable xi is basic in the simplex solution.Then we know that its lower bound_</sup> _is not part of the proof of optimality in the current simplex basis. In this case, there is the chance of generating a nontrivial LVB by using the primal simplex to minimize xi starting from the current basis. We perform this step because it should take only few simplex iterations; afterwards we can mark the bound as processed. Note that the LP solution may change in the course of these calls to the simplex solver if pivots occur due to floating-point numerics._ 

_By contrast, if xi_<sup>_∗isnonbasicinthesimplexsolutionthenweknowthatthesimplexsolverwill(inalllikelihood)_</sup> _return the trivial dual solution that only involves this bound, leading to no useful LVB. Hence we filter nonbasic variables immediately without solving the above LP._ 

#### **3.3 Ordering LP Solves** 

By construction, the optimal solutions computed during OBBT are often widely scattered across the feasible region. When using a polyhedral relaxation, this fact challenges the warm-starting capabilities of the simplex algorithm, which is the algorithm of choice for solving relaxations in most spatial branch-and-bound implementations. In the following, we 

10

<!-- page 13 -->

devise schemes for the order in which OBBT explores the bounds such as to heuristically minimize the time and iterations spent by a simplex-based LP solver. 

Since a practical implementation will employ working limits on the number of LP iterations spent by OBBT, ideally, a good ordering strategy does not only minimize the total number of LP iterations, but also keeps low the number of LP iterations that are spent between any two successive candidates. An intuitive strategy is the following greedy heuristic: select the next bound candidate by considering the distance between the value of a variable in the current LP solution and the bound of the variable that we want to tighten. This is formalized in Algorithm 2, which executes a complete round of OBBT in this greedy order, interleaved with filtering steps. Note that if OBBT tightens the bound of an integer variable to a non-integral value, the bound may be tightened further by rounding it, see Lines 13 and 18 of Algorithm 2. As argued in Remark 5, LVBs are not only generated in Line 19, but also in Lines 4 and 20. 

|Algo|rithm 2: OBBT with Filteringand GreedyOrdering||
|---|---|---|
|**in**<br>**ou**|: variable bounds[_ℓ,u_], convex relaxation_R ⊆_[_ℓ,u_], objective functio<br>indices_L ,U ⊆{_1_,...,n}_, index set of integer variables_I_, initial r<br>**t** : tightened variable bounds[_ℓ_<sup>_′_</sup>_,u_<sup>_′_</sup>]_⊆_[_ℓ,u_]|n vector_c_, objective limit_U_, bound<br>elaxation solution_x_<sup>_∗_</sup>|
|**1 be**|**gin**<br>||
|**2**<br>**3**|[_ℓ_<sup>_′_</sup>_,u_<sup>_′_</sup>]_←_[_ℓ,u_]<br>reduce(_L ,U_)by trivial filtering on_x_<sup>_∗_</sup>||
|**4**|reduce(_L ,U_)by aggressive bound filtering (optional)||
|**5**|˜_x ←_last LP solution||
|**6**|**while**_L ∪U̸_ = /0**do**|`/* 1. select bound */`|
|**7**|_valL ←_min_{_˜_xk −ℓk | k ∈L }_|`/*` ∞`if` _L_ = /0 `*/`|
|**8**|_valU ←_min_{uk −_˜_xk | k ∈U }_|`/*` ∞`if` _U_ = /0 `*/`|
|**9**|**if**_valL ≤valU_ **then**||
|**10**|_i←_argmin_{_˜_xk −ℓk | k ∈L }_||
|**11**|_L ←L \{i}_||
|**12**|˜_x←_argmin_{_˜_xi |_ ˜_x ∈R,c_<sup>T</sup>_x ≤U}_|`/* 2a. minimize */`|
|**13**|**if**_i ∈I_ **then**_ℓ_<sup>_′_</sup><br>_i _<sup>_←⌈_˜</sup><sup>_xi⌉_</sup><sup>**else**</sup><sup>_ℓ′_</sup><br>_i _<sup>_←_˜</sup><sup>_xi_</sup>||
|**14**|**else**||
|**15**|_i←_argmin_{uk −_˜_xk | k ∈U }_||
|**16**|_U ←U \{i}_||
|**17**|˜_x←_argmax_{_˜_xi |_ ˜_x ∈R,c_<sup>T</sup>_x ≤U}_|`/* 2b. maximize */`|
|**18**|**if**_i ∈I_ **then**_u_<sup>_′_</sup><br>_i _<sup>_←⌊_˜</sup><sup>_xi⌋_</sup><sup>**else**</sup><sup>_u′_</sup><br>_i _<sup>_←_˜</sup><sup>_xi_</sup>||
|**19**|generate LVB, store if nontrivial||
|**20**|reduce(_L ,U_)by trivial filtering on ˜_x_|`/* 3. filter */`|
|**21**|**return**[_ℓ_<sup>_′_</sup>_,u_<sup>_′_</sup>]||



When OBBT is applied with working limits, e.g., on the number of simplex iterations, the order in which OBBT LPs are processed becomes important. There are two criteria for an efficient ordering: finding as many reductions as possible within the given limits and finding “important” reductions, which are often those with a large ratio between the original and the reduced domain. These criteria might be mutually exclusive. 

In Lines 7 and 8, we use a greedy strategy for ordering the OBBT LPs. This is motivated by the expectation that we need few simplex iterations when a variable’s relaxation value is close to the bound that should be tightened. One disadvantage may be, though, that it explores those variables first which are closest to their bound and therefore show the smallest potential for a tightening. Therefore just the opposite strategy could be equally beneficial: a _reverse greedy_ ordering that always chooses variables with largest distance between their value in the current LP solution and the bound of interest. This might lead to more bound tightenings among the early LPs solved; at the same time, these LPs may be more expensive to solve. A different heuristic, which we called _min–max_ , first solves all minimization LPs, then all maximization LPs. This is motivated by the conjecture that the solutions to the minimization LPs are close to each other and that processing them sequentially may (indirectly) exploit the simplex algorithm’s warm starting capabilities; likewise for the solutions to the maximization LPs. Finally, as a control setting, the experiments in Section 4 also used a trivial _random_ choice strategy as a baseline that any more sophisticated strategy should outperform. 

11

<!-- page 14 -->

**Remark 6** (Minimum Spanning Tree Orders) **.** _During our experiments we obtained the following “negative” result. If the simplex basis at an optimal OBBT solution can be stored and restored, this allows for the design of more sophisticated ordering algorithms since one is not bound to warm start the LP solves from the last solution. We have experimented with a heuristic similar to Prim’s algorithm [45] for computing a minimum spanning tree in a graph. To this end, consider the bounds of the variables as the nodes of a complete graph. The number of LP iterations spent between the LP solves associated with two bounds gives weights on the edges; these weights are, in general, not well-defined and a priori unknown, but the distances used in the above greedy ordering can serve as a simple proxy. If we assume symmetric weights then, at least in theory, a minimum-weight spanning tree of the undirected graph provides an order of LP solves that minimizes the total number of LP iterations. In more detail, if during the algorithm of Prim we add an edge {v, w} to the current tree T, where v ∈ T and w̸ ∈ T, we load the LP basis stored at v and solve the corresponding OBBT LP for w. In our experiments, however, this was not efficient due to the large overhead for storing and restoring the basis information, which additionally invalidates the underlying factorization of the simplex solver._ 

### **4 Computational Experiments** 

In this section, we investigate the computational impact of OBBT with the enhancements described in Section 3 and the effectiveness of the LVB propagation introduced in Section 2. We implemented these techniques as part of the MINLP solver SCIP [51]. For an overview of SCIP’s general solving algorithm and MINLP features we refer to [1, 57]. 

#### **4.1 Implementation** 

We extended SCIP by two separate propagator plug-ins for OBBT and LVB propagation. Since the validity of OBBT is based on dual feasibility, we chose a dual feasibility tolerance of 10<sup>_−_9</sup> for the OBBT LP solves (the SCIP default is 10<sup>_−_7</sup> ). 

Because of its potentially high computational cost, we gave OBBT the lowest priority and executed it only when no other propagators found problem reductions. By default, it is only called at the root node and the number of LP iterations spent by OBBT during one call is limited to ten times the LP iterations spent so far at the root node. Note that SCIP may call OBBT repeatedly at one node. In this case we continue with the variable directions not yet processed at this node; each variable direction is tested at most once per node. The LP optimum is used for the initial filtering, followed by aggressive bound filtering, and the filtering via OBBT solutions. 

From each successfully solved OBBT LP at the root node, globally valid Lagrangian variable bounds are transferred to the LVB propagator and propagated at each node as described in Section 2.3. In order to avoid frequent resorting triggered by the addition of new LVBs, we sort only after the root node processing. Before that, we propagate without making use of the graph structure. 

#### **4.2 Experimental Setup** 

We conducted two main experiments. For the first experiment, we processed only the root node of SCIP. For the second one, we analyzed the overall performance impact on the complete tree search. 

The goal of the root node experiment was to answer the following questions: 

How many nontrivial LVBs can be generated during OBBT? As explained in Remark 2, LVBs may be trivial and not contain information useful for bound tightening. Furthermore, what is the effect of filtering? And what is the effect of different ordering strategies on the performance of OBBT? 

In our root node experiment, we chose a “pure” OBBT setting: perform OBBT once at the root node, solving one OBBT LP for the bounds of each unfixed, nonbinary, nonlinear variable as explained in Section 3.1. In order to ensure comparability, we did not apply any working limits on the number of LPs or LP iterations spent in the root node experiments. We compared the ordering strategies described in Section 3.3 (greedy, reverse greedy, min–max, and random) without aggressive bound filtering. We analyzed the impact of filtering on the number of bound tightenings and LVBs found by OBBT using the following settings: 

- no filtering, 

- trivial filtering after each solved OBBT LP, and 

- trivial plus aggressive filtering. 

12

<!-- page 15 -->

The goal of the tree experiment was to analyze the impact of OBBT alone and of OBBT enhanced by LVB propagation on the overall performance of SCIP. To this end, we measured the running time and the number of branch-and-bound nodes taken by SCIP when solving to _ε_ -global optimality<sup>2</sup> for the gap limit _ε_ = 10<sup>_−_4</sup> . In this second experiment, we compared 

- SCIP without OBBT, 

- SCIP with OBBT at the root node, with working limits as described in Section 4.1, using greedy ordering and aggressive filtering, and 

- SCIP with OBBT as above and LVB propagation during the tree search. 

We imposed a time limit of one hour per instance for both the root node and the tree experiment. 

We also conducted preliminary experiments applying OBBT within the tree, as opposed to calling it only once at the root and exploiting its deductions during tree search. While this can be beneficial on some instances, a simple execution of OBBT at each node of the tree easily incurs a large overhead in running time on average. The main research question that we address in this paper is not how to tune OBBT for application at local nodes of the tree, but how to efficiently use it for the deduction of global bounds and how to generate and harness LVBs as an approximation of iterated OBBT during the entire solving process. It turns out that this already requires a careful balancing of the effort that OBBT spends a priori versus the savings gained later through smaller search trees. Achieving similar results for local OBBT constitutes a far more difficult challenge. This being said, the ordering and filtering strategies found superior in our root node experiments may be a good starting point for investigating how to perform OBBT locally in the tree. 

**Test Sets.** We used the publicly available instances of the MINLPLib2 [37], which at time of the experiments contained 1,357 instances. This includes amongst others instances from the first MINLPLib, the nonlinear programming library GLOBALLib, and the recent CMU-IBM initiative minlp.org [16]. We selected the instances that were available in OSiL format and consisted of nonlinear expressions that could be handled by SCIP: 1,275 instances. Of these, 36 instances were solved by SCIP’s presolving or were linear after presolving; we removed them because they are not relevant for our experiments. For 287 instances OBBT was never called because SCIP solved them to proven optimality or hit the time limit before; we excluded those instances because they are not relevant to our experiments. For a more detailed analysis, we subdivided the remaining 952 instances into the 605 MINLPs which contained integer variables after presolving (test set INT) and the 347 instances that were NLPs after presolving (test set GO, for _g_ lobal _o_ ptimization). 

Note that OBBT terminates if the LP solver fails to solve an OBBT LP, e.g., due to numerical difficulties. Such an early termination for one of the settings would affect the observed success of this setting and compromise the comparability of the results. Hence, only for the root node experiments, we removed instances for which an LP error occurred for at least one of the settings. This was the case for 28 of the INT instances and for 5 of the GO instances. For the tree experiments we did not exclude instances because of LP errors in order to measure the performance of the actual OBBT implementation used by the solver SCIP as accurately as possible. 

**Hardware and Software.** The experiments were conducted on a cluster of 64bit Intel Xeon X5672 CPUs at 3.2 GHz with 12 MB cache and 48 GB main memory. In order to safeguard against a potential mutual slowdown of parallel processes, we ran only one job per node at a time. We used SCIP developer version 3.1.0.1 with SoPlex 2.0.1 as LP solver [61, 53], CppAD 20140000.1 [18], and Ipopt 3.12.4 as NLP solver [58, 19]. 

**Averages and Statistical Tests.** In order to evaluate algorithmic performance over a large set of benchmark instances, we compare geometric means, which provide a measure for relative differences. This avoids results being dominated by outliers with large absolute values as is the case for the arithmetic mean. In order to also avoid an over-representation of differences among very small values, we use the shifted geometric mean. The _shifted geometric mean_ of values _v_ 1 _,..., vN_ ⩾ 0 with shift _s_ ⩾ 0 is defined as 



> 2Let _U_ and _L_ be the global upper and lower bounds, respectively. Then SCIP terminates if either _U − L_ ⩽ _ε_ (absolute gap limit reached) or _U_ and _L_ have same sign, _|U|, |L| >_ 10<sup>_−_9</sup> , and _|U − L|/_ min _{|U|, |L|}_ ⩽ _ε_ (relative gap limit reached). 

13

<!-- page 16 -->

See also the discussion in [1, 2, 28]. As shift values we used 10 for averaging over the number of LP solves, 100 for averaging over the number LP iterations, 10 seconds for averaging over the running time, and 100 nodes for averaging over the size of search trees. 

However, comparing performance of different algorithms only based on the mean of certain performance measures may be misleading: it does not allow us to draw conclusions on how a change in the mean value is distributed over the test set. This can be quantified by using statistical hypothesis testing. We use the nonparametric _Wilcoxon signed rank test_ [59] in the fashion of [28, Sec. 3.2] and [11, Sec. 11.1] in order to test whether changes we observe in the shifted geometric mean are significant in this sense. We use a one-sided test with a _p_ -value of 5%. 

#### **4.3 Computational Results** 

##### **4.3.1 Root Node Experiments** 

For each of the root node experiments, detailed instance-wise results can be found in Tables 3, 4, 5, and 6 in the appendix. In the following we discuss these results in an aggregated fashion. First, we analyze how frequently LVBs are generated and how LVB generation interacts with different filtering strategies. Second, we compare various ordering heuristics w.r.t. the number of bound reductions and LVBs they find when given working limits on the overall number of LP iterations. 

**Generated LVBs.** We counted the number of nontrivial LVBs that were generated per number of OBBT LPs solved. This gives a _success rate_ for the generation of nonlinear LVBs; the success rate lies between 0% and 100% for each instance. Figure 3 plots a histogram of these success rates on test set INT when using greedy ordering and the three different filtering strategies; Figure 4 plots the same for the NLP test set GO. In Figure 3a, for example, we can see that for 11 instances it was possible to generate an LVB from 95–100% of the LPs solved. 

Our first observation is that both trivial and aggressive filtering each increase the success rates significantly: visually, the “mass” of the histogram moves towards higher success rates as we go from Figure 3a through 3b to 3c; likewise for Figure 4. This shows that we filter primarily those OBBT LPs from which no LVB could have been generated, so filtering seems to affect the generation of LVBs only slightly. This is a positive result: the increase in efficiency of OBBT does not compromise the effective generation of LVBs. To highlight specific numbers, with aggressive filtering, for more than 75% of the instances the LVB success rate was 50% or higher, i.e., on these instances, more than half of the OBBT LPs led to a nontrivial LVB. 

For the GO instances, there is a much larger group on which almost no LVBs could be generated. Even with aggressive filtering, 59 out of 342 instances are in the 0–5% bin; for 48 of these, no LVB could be generated at all. Except for this difference, the distribution of success rates and the effect of filtering is very similar. 



<!-- Start of picture text -->
0% 25% 50% 75% 100% 0% 25% 50% 75% 100% 0% 25% 50% 75% 100%<br>(a) no filtering (b) trivial filtering (c) trivial + aggressive filtering<br>75 75<br>59 55 52 57<br>43 37 39 43 44 39 42 38 39 36 40 48 46 42 44 45 42<br>25 26 25 30 30 31 29 29 25 25 31 31 29<br>18 16 9 20 13 19 18 6 11 13 12 17 8 17 8 9 5 7 12 7 12 16 11<br>1<br><!-- End of picture text -->

Figure 3: Histograms of LVB success rates for test set INT 

**Overall Performance of Ordering and Filtering Strategies.** Table 1 shows average performance measures on six different OBBT strategies. The base setting is the greedy ordering with trivial filtering. In the first three strategies, we changed the ordering heuristic to one of greedy reverse, min–max, and random. Additionally, we tested one setting with no filtering and one setting with aggressive bound filtering activated. We compare the number of LPs solved, the number of LP iterations spent, the number of bounds tightened, and the number of LVBs generated. 

As a first observation, the average number of bounds that could be tightened (column “ _bobbt_ ”) is almost identical for all strategies. This is expected since we processed the same variables for all strategies. However, the limited precision of floating-point operations can potentially lead to different outcomes, as can be seen, e.g., at the average value 13.2 for “greedy (base)” versus the value 13.1 for the other strategies on the INT test set. The number of LVBs generated is similar 

14

<!-- page 17 -->

<!-- Start of picture text -->
0% 25% 50% 75% 100% 0% 25% 50% 75% 100% 0% 25% 50% 75% 100%<br>(a) no filtering (b) trivial filtering (c) trivial + aggressive filtering<br>72<br>68 66<br>59<br>38<br>28 31 30<br>14 11 16 15 23 20 19 21 15 15 12 18 4 18 3 1 1 10 13 9 7 11 14 7 19 16 17 17 5 14 15 18 12 15 8 8 5 5 2 7 5 7 5 7 12 9 7 22 19 20 18 23<br><!-- End of picture text -->

Figure 4: Histograms of LVB success rates for test set GO 

over different orders. However, in column “lvb” it can be noted that turning filtering off causes 3.1% (39.4 vs. 38.2) and 4.0% (18.1 vs. 17.4) more LVBs to be generated on the INT and GO test set, respectively. This can be explained by the fact that we filter bounds for which, at the current simplex basis, no nontrivial LVB can be generated because the corresponding variable is nonbasic, see also Remark 5. Without filtering, these bounds may become basic at a later stage and admit a nontrivial LVB. 

In general, the number of bound tightenings found is rather low: only about 15.6% on the INT (13.2 from 84.5) and 13.0% on the GO test set (7.6 from 58.4) of the OBBT LPs solved by the base setting led to a tighter bound. However, we can see that many more LVBs could be generated: 2.9 times as many LVBs as tightened bounds on the INT test set, and 2.3 times as many on the GO test set. This shows that in many cases valuable information in the form of nontrivial LVBs can be learned even if OBBT does not yield tighter bounds. 

To evaluate the efficiency of the different strategies, we first look at the number of LP iterations. Although the greedy strategy had to solve more OBBT LPs than the other ordering heuristics, it did so in significantly fewer iterations: between 14.7% and 26.6% fewer than for reverse greedy, random, and min–max. Not surprisingly, reverse greedy even took more iterations than the random order. The min–max order was better than the random order, but could not outperform the greedy order. Also w.r.t. time, the greedy strategy is superior to the other ordering strategies. 

Aggressive filtering increases the number of LP iterations in total, but decreases the number of LPs solved. Because each LP solve incurs a fixed setup time, OBBT with aggressive filtering is overall faster than OBBT with trivial filtering only: in combination with the greedy strategy it leads to a 16% speedup of OBBT on the GO test set; for the INT test it is performance-neutral. For single instances we observe tremendous improvements. For `elec200` of the GO test set, aggressive filtering reduces the time for OBBT from 714.3s to 62.6s and the LP iterations from 143,948 to 38,811. For `space960` from the INT test set, it reduces the time spent for OBBT from 502.1s to 89.7s and the LP iterations from 804,391 to 120,398. Therefore, we applied aggressive filtering in the tree experiments of Section 4.3.2. 

Moreover, we compared the relative domain reductions found or implied by the OBBT or LVB propagator in the root node between the different ordering strategies. The relative reduction for all different strategies are almost the same. For the INT test set all ordering strategies reduced the volume of the domain by 19% compared to 15% reduction without using OBBT. Also, for the GO test set there are almost no differences in the volume reduction between the different ordering strategies. All strategies reduce the volume by 25% compared to 13% if we are not using OBBT. 

We conclude that the greedy strategy is most promising when OBBT shall be performed for all variables. The next paragraph considers the case that we conduct only a partial execution of OBBT. 

**Bound Tightening Profiles.** The following analysis is relevant to the tree experiments presented later. An efficient implementation as part of an MINLP solver will impose working limits, e.g., on the number of LP iterations, in order to control the effort spent on OBBT. Thus, the above comparison based on a full execution of OBBT does not show the full picture: we do not so much want to find the strategy that is fastest at processing all bounds, but rather the strategy that succeeds most often with limited computational effort. This of course depends on the chosen limits; ideally, a solver uses dynamic limits. Therefore, we performed a slightly involved graphical analysis that is inspired by performance profiles as used for benchmarking optimization software [21]. The result, comparing the ordering strategies from Table 1, can be seen in Figure 5. 

These profiles were generated as follows: For one run of OBBT on one instance, we recorded the number of bound tightenings found within the first _n_ iterations vs. _n_ , resulting in an increasing step function. This gives one profile per instance per strategy. For each instance, we normalized its profiles on both axes, dividing the number of iterations by the maximum number of iterations over all strategies compared, and likewise dividing the number of bound tightenings by the maximum number of bound tightenings over all strategies compared. The scaled profiles are between zero and 

15

<!-- page 18 -->

Table 1: Aggregated results comparing six OBBT strategies at the root node 

lp — number of LPs solved during OBBT (shifted geo. mean) lpfilt — number of LPs solved during filtering (not incl. in lp, shifted geo. mean) iter — number of LP iterations during OBBT (shifted geo. mean) iterfilt — number of LP iterations during filtering (not incl. in iter, shifted geo. mean) _bobbt_ — number of bounds tightened by OBBT (shifted geo. mean) _tobbt_ — time used by OBBT (shifted geo. mean) lvb — number of LVBs found by OBBT (shifted geo. mean) 

|Test set|strategy|lp|lpfilt|iter|iterfilt|_bobbt_|_tobbt_|lvb|
|---|---|---|---|---|---|---|---|---|
|INT|random|77.3|15.6|1830.0|45.1|13.1|0.93|37.9|
||min–max|77.7|15.5|1765.2|44.6|13.1|0.89|37.8|
||reverse greedy|76.0|16.8|1847.5|47.6|13.1|0.92|37.8|
||greedy (base)|84.5|10.6|1478.1|32.5|13.2|0.79|38.2|
||greedy+filt. off|109.9|0.0|1505.1|0.0|13.1|0.79|39.4|
||greedy+filt. aggr.|63.1|27.5|982.9|701.8|13.1|0.79|38.7|
|GO|random|55.1|9.5|429.6|22.5|7.6|0.42|17.7|
||min–max|55.5|9.7|401.6|24.2|7.6|0.39|17.7|
||reverse greedy|54.3|10.2|443.7|22.6|7.6|0.42|17.7|
||greedy (base)|58.4|6.8|351.7|17.8|7.6|0.37|17.4|
||greedy+filt. off|74.8|0.0|358.7|0.0|7.6|0.40|18.1|
||greedy+filt. aggr.|40.2|18.2|212.4|204.6|7.6|0.31|18.3|



one on both axes and can be averaged pointwise over all instances. This gives one profile per strategy as displayed in Figure 5. Loosely speaking, a point ( _x, y_ ) in this profile means that after _x_ % of the total LP iterations, _y_ % of the total bound tightenings have been found (on average). Profiles that are higher and further left indicate better performance: more bound tightenings and more LVBs are found earlier. If the profile of strategy A is consistently above the profile of strategy B, we know that A outperforms B _independently_ of how we choose working limits on the number of LP iterations: at whichever iteration we stop OBBT, we know that strategy A will (on average) have found more bound tightenings and LVBs than strategy B. 

Only for plotting these profiles, we excluded instances where all strategies took less than 1,000 LP iterations or achieved less than ten bound tightenings. The former criterion handles instances for which OBBT is trivial and different orders have hardly any effect. The latter criterion excludes instances for which OBBT, and hence different strategies for OBBT, have limited impact on the overall performance. We generated profiles both for the number of bounds tightened and the number of LVBs generated; for the latter, the same procedure can be applied. We did not distinguish between the two test sets INT and GO, because their profiles look almost identical. 

As can be seen in Figure 5, all ordering heuristics reach the same level of success eventually. The greedy order, however, significantly outperforms the others. The min–max strategy performs slightly better than the random order. 



<!-- Start of picture text -->
random min–max reverse greedy greedy<br>1.0 1.0<br>0.8 0.8<br>0.6 0.6<br>0.4 0.4<br>0.2 0.2<br>0 0<br>0 0.2 0.4 0.6 0.8 1.0 0 0.2 0.4 0.6 0.8 1.0<br>(a) Tightened bounds vs. LP iterations (b) Generated LVBs vs. LP iterations<br><!-- End of picture text -->

Figure 5: Performance curves for different ordering strategies 

16

<!-- page 19 -->

To summarize the results from the root node experiments, we saw that the greedy ordering heuristic outperformed the other orderings in our experiments. Furthermore, the overhead of aggressive bound filtering in terms of LP iterations was compensated by the fewer numbers of LPs being solved, leading to faster overall running times of OBBT. Finally, a greedy ordering strategy is expected to have a higher success rate when operated with limits on LP iterations. Thus, we made greedy ordering and aggressive filtering the default strategies for our tree experiment. We close this section with a remark on the relationship between greedy ordering and trivial filtering. 

**Remark 7** (Greedy Filtering) **.** _If some of the variables in the current LP solution are tight at a yet unprocessed bound (and filtering is turned off), then the greedy strategy would select one of these tight bounds for the next OBBT LP. Hence, it “filters” this bound automatically by explicitly solving the LP, usually without a single pivot when warm starting the primal simplex method. As explained in Remark 5, we already partially solve these LPs even when filtering is turned on in order to generate LVBs. In this sense, a plain greedy ordering makes trivial filtering almost superfluous, with the exception of variables with nonbasic status that should be skipped._ 

##### **4.3.2 Tree Experiments** 

Having arrived at efficient default settings for OBBT, we now turn to the results for comparing the overall performance of SCIP without OBBT, SCIP with OBBT only, and SCIP with OBBT and LVB propagation. Tables 7 and 8 in the appendix give detailed results for each instance of the INT and GO test set, respectively. We do not compare instances that could not be solved by any of the settings within the time limit (226 on INT and 160 on GO). Furthermore, we exclude 38 INT instances and 21 GO instances where one of the settings aborted due to insufficient memory, returned a solution that violated feasibility by more than 10<sup>_−_6</sup> , or returned primal or dual bounds that were inconsistent with the values stated on the MINLPLib2 webpage. None of the settings ran into these cases significantly more often than the others. 

This leaves 341 instances of the INT test set and 166 instances of the GO test set. For each of these test sets, Table 2 gives aggregated results over several subgroups. The group “all solved” contains the instances that could be solved by all settings within the time limit. Additionally, we analyze the instances which could be solved by all, but for which at least one setting took at least 1, 10, and 1000 seconds, respectively (“⩾ 1 _,_ 10 _,_ 100 _s_ ”). These groups are contained in “all solved” and form a hierarchy of harder and harder instances which are defined in an unbiased way by excluding instances that are easy to _all_ settings; see, e.g., [2] for this benchmarking methodology. To be able to condense the presentation into one table, we state running time and number of branch-and-bound nodes on top of each other in one column. The key observations are: 

- On all subgroups, SCIP+OBBT and SCIP+OBBT+LVB reduce the average number of branch-and bound nodes: by at least 6.2% (SCIP+OBBT on test set GO, group “all solved”), up to 41.9% (SCIP+OBBT+LVB on test set INT, group “⩾ 100 _s_ ”). 

- For the two easier INT subgroups “⩾ 1 _s_ ” and “⩾ 10 _s_ ” SCIP+OBBT alone gives a small slowdown, but the combination SCIP+OBBT+LVB is slightly faster than plain SCIP. 

- On the harder INT subgroup “⩾ 100 _s_ ”, SCIP+OBBT and SCIP+OBBT+LVB reduce the average running time by 5.7% and 17.1%, respectively. 

- On the GO test set, SCIP+OBBT did not change the average running time significantly (at most 1.4% slower or faster than plain SCIP). 

- For the GO subgroups ⩾ 1 _,_ 10 _s_ and ⩾ 100 _s_ , SCIP+OBBT+LVB results in a speedup of 9.8%, 14.1%, and 18.8%: the harder the instances are, the larger are the reductions in running time achieved. 

- Since LVBs are applied during the entire solving process, LVBs perform significantly more (one to three orders of magnitude more) bound tightenings than OBBT at the root node. 

- On all subgroups LVBs lead to an additional reduction of running time and tree size as compared to SCIP+OBBT. 

Note that the above groups do not contain instances that could be solved with one of the settings, but not with all. There were 11 such “timeout” instances in the INT test set and 9 in the GO test set. Out of the 11 “timeout” INT instances, plain SCIP solved only 1, while SCIP+OBBT solved 6, and SCIP+OBBT+LVB solved even 10 instances. Out of the 9 “timeout” GO instances, plain SCIP solved only 3, while SCIP+OBBT and SCIP+OBBT+LVB each solved 7 instances. Comparing plain SCIP with SCIP+OBBT+LVB on both test sets, SCIP+OBBT+LVB solved all but 3 instances which were solved by plain SCIP, and most importantly solved 16 additional instances for which plain SCIP timed out. 

17

<!-- page 20 -->

Table 2: Aggregated results comparing SCIP without OBBT, SCIP with OBBT only, and SCIP with OBBT and LVB propagation 

_N_ — number of instances 

_t n_ — running time of SCIP in seconds (first line) and number of branch-and-bound nodes (second line, both shifted geo. mean) % — relative time/nodes w.r.t. SCIP plain (in %) 

_bobbt_ — number of bounds tightened by OBBT (shifted geo. mean) 

_b_ lvb — number of bounds tightened by LVB propagation (shifted geo. mean) 

||||SCIP plain|SC|IP+OBBT||SCIP|+OBBT+|LVB|
|---|---|---|---|---|---|---|---|---|---|
|Test set|subgroup|_N_|_t_<br>_n_|_t_<br>_n_|%|_bobbt_|_t_<br>_n_|%|_b_lvb|
|INT|all solved|330|20.7<br>2084.4|21.1<br>1894.3|101.6<br>90.9|12.0|20.3<br>1742.3|97.7<br>83.6|130.4|
||⩾1_s_|228|40.1|40.9|101.9|14.3|39.0|97.2|292.4|
||||7196.2|6226.8|86.5||5605.0|77.9||
||⩾10_s_|142|102.1|104.8|102.6|17.1|98.4|96.4|659.4|
||||24245.4|20140.6|83.1||18363.7|75.7||
||⩾100_s_|69|353.5|333.5|94.3|11.9|293.0|82.9|811.0|
||||119914.6|86908.9|72.5||69714.2|58.1||
|GO|all solved|157|4.6|4.6|99.1|5.2|4.3|93.5|54.6|
||||451.4|423.5|93.8||412.0|91.3||
||⩾1_s_|43|27.7|27.3|98.5|7.2|25.0|90.2|2087.5|
||||16819.0|14147.3|84.1||13560.1|80.6||
||⩾10_s_|20|124.8<br>140227.9|123.0<br>123725.6|98.6<br>88.2|8.2|107.2<br>116555.9|85.9<br>83.1|9012.2|
||⩾100_s_|11|362.7|367.7|101.4|7.8|294.6|81.2|11004.5|
||||357429.9|306267.6|85.7||294799.8|82.5||



18

<!-- page 21 -->

On the INT subgroups “all solved”, “⩾ 1 _s_ ”, and “⩾ 10 _s_ ” the reduction in the number of branch-and-bound nodes is consumed by the overhead in time spent on the solution of the auxiliary LPs. On the harder instances in the subgroup “⩾ 100 _s_ ”, OBBT reduces running time by 5.7%. We believe that the slowdown on easier instances is an acceptable price to pay given the drastic improvements on harder instances and, even more importantly, the additional instances that can be solved with OBBT, but not with plain SCIP. 

The number of LVB propagations grows with tree size on the subgroups of increasingly harder instances. This shows that LVB propagation is not only effective early, but throughout the solving process. However, it does not increase as drastically as tree size; this indicates that for most instances LVBs are most effective at upper and medium levels of the tree. LVBs are an approximation of OBBT generated from the LP relaxation at the root node; hence, it is intuitive that their effectiveness would decrease as the LP relaxation at local nodes of the search tree differs more and more from the root node relaxation. 

Finally, the Wilcoxon signed rank test allows us to analyze how consistently the improvements seen in the shifted geometric means are distributed across the test set. First, we analyze the changes due to OBBT alone, i.e., the change in average running time between plain SCIP and SCIP+OBBT. The small slowdowns on the INT test set are all judged significant, while the 5.7% speedup on the INT subgroup “⩾ 100 _s_ ” is not. Though this may be surprising at first, it shows the importance of significance testing: the statistical test here reveals the fact that this average speedup mainly comes from 5 instances with high speedup factors of 90, 163, 310, 334, and 357.<sup>3</sup> None of the small changes on the GO test set are significant. Second, the improvements due to LVBs, i.e., the reductions in average running time between SCIP+OBBT and SCIP+OBBT+LVB, are all confirmed as significant except for the two GO subgroups “⩾ 10 _s_ ” and “⩾ 100 _s_ ”. The failing of the Wilcoxon test on these two subgroups is most likely due to their small sample size of 20 and 11 instances, respectively. 

Finally, we discuss some distinguished results for individual instances. To ensure that the observed effects are indeed due to OBBT and LVBs and not just random noise, we exploit the idea of performance variability (see, e.g., [31]). To this end, we have solved each of the instances ten times with different permutations of their constraints. In the following, we will present average running times, taken over the ten permuted runs. 

First, consider instance `fin2bb` . OBBT causes a slowdown from 224.3 to 291.7 seconds in shifted geometric mean. However, by using LVBs we could reduce the run time to 132.9 seconds. This is an example where the immediate bound changes of OBBT at the root do not weigh out its computational overhead, but the implied bound changes by LVBs during tree search lead to a significant improvement. For the instance `rsyn0805h` , OBBT leads to a mean running time of only 0.8 seconds, while for all permutations SCIP times out with an average gap of 36.3% when not using OBBT. Applying LVB in addition does not have an impact on the running time. This is one of the instances for which OBBT makes the difference between extremely hard (for SCIP) and almost trivial to solve. Finally, instance `smallinvDAXr3b150-165` is one of the biggest success stories for both, plain OBBT and LVBs. By applying OBBT we could solve it in 106.4s instead of 1367.3s. This is a speedup factor of 12.8. By using LVBs we can increase the speedup factor to 213.6 and solve the instance in 6.4s in shifted geomatric mean. 

Our computational results show that the impact of OBBT on the INT and GO instances lies not in delivering a consistent speedup over all instances, but in being a “game changer”: using OBBT, significantly more instances can be solved and some hard instances are solved much faster. 

### **5 Conclusion** 

In this paper, we have presented three enhancements to optimization-based bound tightening for MINLP and an extensive computational study of their performance impact over a large and heterogeneous test set. In reverse order of presentation these are: ordering strategies to reduce the number of LP iterations for a simplex-based implementation, filtering techniques to reduce the number of LPs solved, and an approximation of OBBT in form of a one-row relaxation, which can be propagated repeatedly and efficiently via FBBT, which we termed LVB propagation. 

Our experiments on benchmark instances from MINLPLib2, using an implementation that is part of the MINLP solver SCIP, show that both OBBT and LVB propagation each improve the computational performance. We analyzed the results separately for instances with and without integer variables after SCIP’s presolving. On those instances that could be solved with and without our OBBT algorithms within a time limit of one hour, our implementation reduced the average running time by 6.5% on the continuous test set and by 2.3% on the integer test set. On the subset of harder instances that took at least 100 seconds with one of the settings, the speedup was more pronounced: 17.1% and 18.8% on the continuous 

> 3 `smallinvDAXr2b100-110` , `smallinvDAXr4b150-165` , `smallinvDAXr1b100-110` , `rsyn0805h` , `nvs09` 

19

<!-- page 22 -->

and integer test set, respectively. We noticed that OBBT alone does not give a significant speedup on average, because the average reduction in the number of branch-and-bound nodes is mostly compensated by the overhead in time for solving LPs at the root node. LVB propagation, however, leverages the effect of OBBT and leads to a statistically significant reduction in average running time. 

Most importantly, OBBT and LVB propagation lead to significantly more instances being solved on each test set. With OBBT and LVB propagation SCIP could solve 16 additional instances, while it exceeded the time limit only on three instances which plain SCIP could solve without OBBT. 

### **Acknowledgements** 

We want to thank Pietro Belotti and Domenico Salvagnin for fruitful discussions and their valuable comments on earlier versions of this paper, as well as all SCIP developers, especially Tobias Achterberg for creating SCIP and Stefan Vigerske for providing the MINLP core of SCIP. Furthermore, we would like to acknowledge the support of Gregor Hendel in the evaluation of the computational experiments, for which we used his Ipet tool [28]. This work was supported by the Research Campus Modal “Mathematical Optimization and Data Analysis Laboratories” funded by the German Ministry of Education and Research. 

### **References** 

- [1] Achterberg, T.: Constraint integer programming. Ph.D. thesis, Technische Universit¨at Berlin (2007). `URN:nbn:de: kobv:83-opus-16117` 

- [2] Achterberg, T., Wunderling, R.: Mixed integer programming: Analyzing 12 years of progress. In: M. J¨unger, G. Reinelt (eds.) Facets of Combinatorial Optimization, pp. 449–481. Springer Berlin Heidelberg (2013). `DOI: 10.1007/978-3-642-38189-8_18` 

- [3] Adjiman, C.S., Androulakis, I.P., Floudas, C.A.: A global optimization method, _α_ BB, for general twicedifferentiable constrained NLPs—II. Implementation and computational results. Computers & Chemical Engineering **22** (9), 1159–1179 (1998). `DOI:10.1016/S0098-1354(98)00218-X` 

- [4] Adjiman, C.S., Androulakis, I.P., Floudas, C.A.: Global optimization of mixed-integer nonlinear problems. AIChE Journal **46** (9), 1769–1797 (2000). `DOI:10.1002/aic.690460908` 

- [5] Applegate, D.L., Bixby, R.E., Chv´atal, V., Cook, W.J.: Finding cuts in the TSP (A preliminary report). Tech. Rep. 95-05, Center for Discrete Mathematics & Theoretical Computer Science (DIMACS) (1995) 

- [6] Applegate, D.L., Bixby, R.E., Chv´atal, V., Cook, W.J.: The Traveling Salesman Problem: A Computational Study. Princeton Series in Applied Mathematics. Princeton University Press, Princeton, NJ, USA (2007) 

- [7] Belotti, P.: Bound reduction using pairs of linear inequalities. Journal of Global Optimization **56** (3), 787–819 (2013). `DOI:10.1007/s10898-012-9848-9` 

- [8] Belotti, P., Cafieri, S., Lee, J., Liberti, L.: Feasibility-based bounds tightening via fixed points. In: W. Wu, O. Daescu (eds.) Combinatorial Optimization and Applications, _Lecture Notes in Computer Science_ , vol. 6508, pp. 65–76. Springer Berlin Heidelberg (2010). `DOI:10.1007/978-3-642-17458-2_7` 

- [9] Belotti, P., Cafieri, S., Lee, J., Liberti, L.: On feasibility based bounds tightening. Tech. Rep. 3325, Optimization Online (2012). `http://www.optimization-online.org/DB_HTML/2012/01/3325.html` 

- [10] Belotti, P., Lee, J., Liberti, L., Margot, F., W¨achter, A.: Branching and bounds tightening techniques for non-convex MINLP. Optimization Methods & Software **24** , 597–634 (2009). `DOI:10.1080/10556780903087124` 

- [11] Berthold, T.: Heuristic algorithms in global MINLP solvers. Ph.D. thesis, Technische Universit¨at Berlin (2014) 

- [12] Bixby, R.E.: Solving real-world linear programs: A decade and more of progress. Operations Research **50** (1), 3–15 (2002). `DOI:10.1287/opre.50.1.3.17780` 

20

<!-- page 23 -->

- [13] Caprara, A., Fischetti, M.: _{_ 0 _,_<sup><u>1</u></sup> 2<sup>_}_-Chv´atal-Gomory cuts.Mathematical Programming</sup><sup>**74**(3), 221–235 (1996).</sup><sup>`DOI:`</sup> `10.1007/BF02592196` 

- [14] Caprara, A., Locatelli, M.: Global optimization problems and domain reduction strategies. Mathematical Programming **125** , 123–137 (2010). `DOI:10.1007/s10107-008-0263-4` 

- [15] Chv´atal, V.: Edmonds polytopes and a hierarchy of combinatorial problems. Discrete Mathematics **4** (4), 305–337 (1973). `DOI:10.1016/0012-365X(73)90167-2` 

- [16] CMU-IBM Cyber-Infrastructure for MINLP. `http://www.minlp.org/` 

- [17] COIN-OR: Couenne, an exact solver for nonconvex MINLPs. `http://www.coin-or.org/Couenne` 

- [18] COIN-OR: CppAD, a package for differentiation of C `++` algorithms. `http://www.coin-or.org/CppAD` 

- [19] COIN-OR: Ipopt, Interior point optimizer. `http://www.coin-or.org/Ipopt` 

- [20] Dantzig, G.B., Fulkerson, D.R., Johnson, S.M.: Solution of a large-scale traveling-salesman problem. Operations Research **2** , 393–410 (1954). `DOI:10.1287/opre.2.4.393` 

- [21] Dolan, E.D., Mor´e, J.J.: Benchmarking optimization software with performance profiles. Mathematical Programming **91** (2), 201–213 (2002). `DOI:10.1007/s101070100263` 

- [22] F¨ugenschuh, A., Martin, A.: Computational integer programming and cutting planes. In: K. Aardal, G.L. Nemhauser, R. Weismantel (eds.) Discrete Optimization, _Handbooks in Operations Research and Management Science_ , vol. 12, pp. 69–121. Elsevier (2005). `DOI:10.1016/S0927-0507(05)12002-7` 

- [23] Gamrath, G., Koch, T., Martin, A., Miltenberger, M., Weninger, D.: Progress in presolving for mixed integer programming. Mathematical Programming Computation **7** (4), 367–398 (2015). `DOI:10.1007/s12532-015-0083-5` 

- [24] Gleixner, A., Vigerske, S.: Analyzing the computational impact of individual MINLP solver components. Talk at MINLP 2014, Carnegie Mellon University, Pittsburgh, PA, USA (2014). `http://minlp.cheme.cmu.edu/2014/ papers/gleixner.pdf` 

- [25] Gomory, R.E.: Outline of an algorithm for integer solutions to linear programs. Bulletin of the American Society **64** , 275–278 (1958) 

- [26] Gomory, R.E.: An algorithm for the mixed integer problem. Tech. Rep. P-1885, The RAND Corporation (1960) 

- [27] Grossmann, I.E., Sahinidis, N.V.: Special issue on mixed integer programming and its application to engineering, part I. Optimization and Engineering **3** (4) (2002) 

- [28] Hendel, G.: Empirical analysis of solving phases in mixed integer programming. Master’s thesis, Technische Universit¨at Berlin (2014). `URN:nbn:de:0297-zib-54270` 

- [29] Horst, R., Tuy, H.: Global optimization: Deterministic approaches. Springer (1996) 

- [30] Huang, W.: Operative planning of water supply networks by mixed integer nonlinear programming. Master’s thesis, Freie Universit¨at Berlin (2011) 

- [31] Koch, T., Achterberg, T., Andersen, E., Bastert, O., Berthold, T., Bixby, R.E., Danna, E., Gamrath, G., Gleixner, A.M., Heinz, S., Lodi, A., Mittelmann, H., Ralphs, T., Salvagnin, D., Steffy, D.E., Wolter, K.: MIPLIB 2010. Mathematical Programming Computation **3** (2), 103–163 (2011). `DOI:10.1007/s12532-011-0025-9` 

- [32] LaGO – Lagrangian Global Optimizer. `https://projects.coin-or.org/LaGO` 

- [33] Lodi, A., Nogales-G´omez, A., Belotti, P., Fischetti, M., Monaci, M., Salvagnin, D., Bonami, P.: Indicator constraints in mixed-integer programming. Talk at SCIP Workshop 2014, Zuse Institute Berlin, Germany (2014). `http: //scip.zib.de/workshop/scip_lodi.pdf` 

- [34] Maranas, C.D., Floudas, C.A.: Global optimization in generalized geometric programming. Computers & Chemical Engineering **21** (4), 351–369 (1997). `DOI:10.1016/S0098-1354(96)00282-7` 

21

<!-- page 24 -->

- [35] Marchand, H., Wolsey, L.A.: Aggregation and mixed integer rounding to solve MIPs. Operations Research **49** (3), 363–371 (2001). `DOI:10.1287/opre.49.3.363.11211` 

- [36] McCormick, G.P.: Computability of global solutions to factorable nonconvex programs: Part I — Convex underestimating problems. Mathematical Programming B **10** (1), 147–175 (1976). `DOI:10.1007/BF01580665` 

- [37] MINLP library 2. `http://gamsworld.org/minlp/minlplib2` 

- [38] Misener, R., Floudas, C.A.: Global optimization of mixed-integer quadratically-constrained quadratic programs (MIQCQP) through piecewise-linear and edge-concave relaxations. Mathematical Programming **136** (1), 155–182 (2012). `DOI:10.1007/s10107-012-0555-6` 

- [39] Misener, R., Floudas, C.A.: GloMIQO: Global mixed-integer quadratic optimizer. Journal of Global Optimization **57** , 3–50 (2013). `DOI:10.1007/s10898-012-9874-7` 

- [40] Misener, R., Floudas, C.A.: ANTIGONE: Algorithms for coNTinuous / Integer Global Optimization of Nonlinear Equations. Journal of Global Optimization **59** (2-3), 503–526 (2014). `DOI:10.1007/s10898-014-0166-2` 

- [41] Nannicini, G., Belotti, P., Lee, J., Linderoth, J., Margot, F., W¨achter, A.: A probing algorithm for MINLP with failure prediction by SVM. In: T. Achterberg, J.C. Beck (eds.) Integration of AI and OR Techniques in Constraint Programming for Combinatorial Optimization Problems, _Lecture Notes in Computer Science_ , vol. 6697, pp. 154– 169. Springer Berlin Heidelberg (2011). `DOI:10.1007/978-3-642-21311-3_15` 

- [42] Nemhauser, G.L., Wolsey, L.A.: A recursive procedure to generate all cuts for 0–1 mixed integer programs. Mathematical Programming **46** (1-3), 379–390 (1990). `DOI:10.1007/BF01585752` 

- [43] Neumaier, A.: Complete search in continuous global optimization and constraint satisfaction. Acta Numerica **13** , 271–369 (2004). `DOI:10.1017/S0962492904000194` 

- [44] Nowak, I., Vigerske, S.: LaGO: a (heuristic) branch and cut algorithm for nonconvex MINLPs. Central European Journal of Operations Research **16** (2), 127–138 (2008). `DOI:10.1007/s10100-007-0051-x` 

- [45] Prim, R.C.: Shortest connection networks and some generalizations. Bell System Technical Journal **36** (6), 1389– 1401 (1957). `DOI:10.1002/j.1538-7305.1957.tb01515.x` 

- [46] Quesada, I., Grossmann, I.E.: Global optimization algorithm for heat exchanger networks. Industrial & engineering chemistry research **32** (3), 487–499 (1993). `DOI:10.1021/ie00015a012` 

- [47] Quesada, I., Grossmann, I.E.: A global optimization algorithm for linear fractional and bilinear programs. Journal of Global Optimization **6** , 39–76 (1995). `DOI:10.1007/BF01106605` 

- [48] Ryoo, H., Sahinidis, N.: Global optimization of nonconvex NLPs and MINLPs with applications in process design. Computers & Chemical Engineering **19** (5), 551–566 (1995). `DOI:10.1016/0098-1354(94)00097-2` 

- [49] Ryoo, H.S., Sahinidis, N.V.: A branch-and-reduce approach to global optimization. Journal of Global Optimization **8** (2), 107–138 (1996). `DOI:10.1007/BF00138689` 

- [50] Savelsbergh, M.W.: Preprocessing and probing techniques for mixed integer programming problems. ORSA Journal on Computing **6** (4), 445–454 (1994). `DOI:10.1287/ijoc.6.4.445` 

- [51] SCIP – Solving Constraint Integer Programs. `http://scip.zib.de` 

- [52] Smith, E.M., Pantelides, C.C.: A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs. Computers & Chemical Engineering **23** , 457–478 (1999). `DOI:10.1016/ S0098-1354(98)00286-5` 

- [53] SoPlex—the Sequential object-oriented simPlex. `http://soplex.zib.de/` 

- [54] Tarjan, R.: Depth-first search and linear graph algorithms. SIAM Journal on Computing **1** (2), 146–160 (1972). `DOI:10.1137/0201010` 

22

<!-- page 25 -->

- [55] Tawarmalani, M., Sahinidis, N.V.: Global optimization of mixed-integer nonlinear programs: A theoretical and computational study. Mathematical Programming **99** , 563–591 (2004). `DOI:10.1007/s10107-003-0467-6` 

- [56] Tawarmalani, M., Sahinidis, N.V.: A polyhedral branch-and-cut approach to global optimization. Mathematical Programming **103** (2), 225–249 (2005). `DOI:10.1007/s10107-005-0581-8` 

- [57] Vigerske, S.: Decomposition in multistage stochastic programming and a constraint integer programming approach to mixed-integer nonlinear programming. Ph.D. thesis, Humboldt-Universit¨at zu Berlin, MathematischNaturwissenschaftliche Fakult¨at II (2013). `URN:nbn:de:kobv:11-100208240` 

- [58] W¨achter, A., Biegler, L.T.: On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming. Mathematical Programming **106** (1), 25–57 (2006). `DOI:10.1007/s10107-004-0559-y` 

- [59] Wilcoxon, F.: Individual comparisons by ranking methods. Biometrics Bulletin **1** (6), 80–83 (1945) 

- [60] Williams, H.P.: A reduction procedure for linear and integer programming models. In: Redundancy in Mathematical Programming, _Lecture Notes in Economics and Mathematical Systems_ , vol. 206, pp. 87–107. Springer Berlin Heidelberg (1983). `DOI:10.1007/978-3-642-45535-3_9` 

- [61] Wunderling, R.: Paralleler und objektorientierter Simplex-Algorithmus. Ph.D. thesis, Technische Universit¨at Berlin (1996). `URN:nbn:de:0297-zib-5386` 

- [62] Zamora, J.M., Grossmann, I.E.: A branch and contract algorithm for problems with concave univariate, bilinear and linear fractional terms. Journal of Global Optimization **14** , 217–249 (1999). `DOI:10.1023/A:1008312714792` 

23

<!-- page 26 -->

### **A Experimental Data and Results** 

#### **A.1 Root Node Experiments** 

24

<!-- page 27 -->

Table 3: Detailed results comparing filtering strategies at the root node on test set INT. See Table 1 for aggregated results. 

lp — number of LPs solved during OBBT lpfilt — number of LPs solved during OBBT’s filtering iter — number of LP iterations during OBBT iterfilt — number of LP iterations of OBBT’s filtering LPs _bobbt_ — number of bounds tightened by OBBT lvb — number of LVBs found by OBBT 

||||greedy (b|ase)|||||greedy+fi|ilt. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|4stufen|54|9|649|3|8|31|84|0|771|0|8|31|43|21|1087|338|8|30|
|alan|6|0|33|0|5|5|6|0|33|0|5|5|5|2|43|14|5|5|
|batch0812<br>~~n~~c|76|9|1723|1|40|54|104|0|1716|0|40|60|65|25|2045|352|40|55|
|batch0812|51|2|672|0|34|44|68|0|679|0|34|52|46|17|720|177|34|45|
|batchdes|15|0|104|0|9|11|18|0|104|0|9|12|16|8|150|46|9|14|
|batch<br>~~n~~c|56|10|1947|3|20|36|66|0|1395|0|20|40|43|18|2051|528|20|40|
|batch|36|0|638|0|16|27|44|0|638|0|16|30|26|10|680|236|16|24|
|batchs101006m|86|1|1710|1|19|32|98|0|1662|0|19|33|45|28|1816|582|19|25|
|batchs121208m|105|0|7776|0|23|39|118|0|8006|0|23|40|88|31|10115|2558|23|48|
|batchs151208m|108|0|3504|0|23|48|124|0|3335|0|23|49|54|43|3514|1795|23|45|
|batchs201210m|119|2|4635|0|23|47|134|0|4774|0|23|53|64|44|6004|3075|23|52|
|bchoco05|84|6|1848|12|37|80|118|0|1884|0|37|82|85|27|1972|332|37|78|
|bchoco06|142|42|6622|90|6|115|192|0|6374|0|6|121|137|50|6798|569|6|112|
|bchoco08|747|172|117650|2584|60|590|1228|0|72343|0|12|341|755|161|63019|4448|13|254|
|blend029|36|5|469|4|2|22|52|0|437|0|2|22|24|13|436|289|2|18|
|blend146|108|13|3729|53|0|54|152|0|4199|0|0|48|69|38|2512|1427|0|43|
|blend480|142|26|5335|78|0|88|216|0|4954|0|0|88|111|53|4025|1578|0|86|
|blend531|118|15|2311|48|0|57|186|0|2848|0|0|65|80|42|2270|1115|0|65|
|blend718|90|6|2087|20|1|43|148|0|2091|0|1|48|66|39|2309|974|1|55|
|blend721|104|17|2903|95|0|58|152|0|2734|0|0|60|75|47|3178|1698|0|61|
|blend852|145|14|3981|55|0|72|216|0|4259|0|0|76|94|42|3042|1432|0|70|
|carton7|39|1|1644|2|4|16|46|0|1881|0|4|16|31|31|2616|2015|4|11|
|carton9|60|7|1945|19|11|21|62|0|2343|0|11|19|55|28|3739|2005|11|21|
|casctanks|452|53|22032|22|185|352|692|0|23294|0|185|360|413|118|26492|4349|185|359|
|cecil<br>13|108|2|3864|2|43|79|112|0|3864|0|43|79|78|29|6698|3381|43|78|
|chp<br>~~p~~artload|1561|297|146966|137|399|995|1926|0|148278|0|399|1001|1475|378|137553|12581|399|1003|
|clay0203h|264|140|3895|100|0|235|288|0|4530|0|0|227|247|137|6162|3528|0|233|
|clay0203m|12|0|135|0|0|0|12|0|135|0|0|0|3|6|160|125|0|0|
|clay0204h|357|176|5427|121|0|321|384|0|5303|0|0|317|345|172|7806|3355|0|328|
|clay0204m|15|0|158|0|0|1|16|0|158|0|0|1|1|6|196|175|0|1|
|clay0205h|489|267|16457|162|0|430|624|0|7621|0|0|441|456|384|12136|7768|0|381|
|clay0205m|19|0|394|0|0|3|20|0|394|0|0|3|7|7|391|249|0|1|
|clay0303h|454|249|4629|16|0|332|656|0|4498|0|0|326|322|331|4191|4161|0|315|
|clay0303m|12|0|174|0|0|1|12|0|174|0|0|1|1|8|133|133|0|1|
|clay0304h|589|323|9242|82|0|425|880|0|6392|0|0|433|444|448|16901|16052|0|414|
|clay0304m|16|0|236|0|0|1|16|0|236|0|0|1|5|11|195|195|0|4|
|clay0305h|757|413|15207|269|0|558|1096|0|8800|0|0|562|550|529|26717|22846|0|532|
|clay0305m|20|1|288|1|0|0|20|0|288|0|0|0|2|9|280|280|0|1|
|crudeoil<br>lee1<br>05|91|34|3787|70|32|50|128|0|3830|0|33|52|86|49|4794|1581|34|52|
|crudeoil<br>lee1<br>06|117|48|8147|150|21|59|160|0|7376|0|22|60|104|61|8782|2291|21|64|
|crudeoil<br>lee1<br>07|135|50|10008|116|25|72|192|0|9692|0|25|74|116|66|11580|3242|25|78|
|crudeoil<br>lee1<br>08|176|69|12957|140|28|95|224|0|12791|0|30|94|150|83|15563|3383|32|96|
|crudeoil<br>lee1<br>09|192|83|18964|201|36|104|256|0|16841|0|36|107|173|97|18111|4484|35|100|
|crudeoil<br>lee1<br>10|195|64|18502|161|42|115|280|0|20539|0|44|119|187|105|26933|7243|43|117|
|crudeoil<br>lee2<br>05|158|48|20051|86|39|86|222|0|20192|0|39|92|139|74|26227|5963|39|87|
|crudeoil<br>lee2<br>06|212|64|30629|130|55|120|294|0|33766|0|55|115|189|89|44592|10164|55|119|
|crudeoil<br>lee2<br>07|246|81|46873|261|64|139|356|0|53951|0|64|150|208|85|59249|10089|64|142|

<!-- page 28 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+filt|i. of|i f|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|ite|rfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|crudeoil<br>lee2<br>08|304|122|62279|373|74|172|418|0|63449||0|74|178|256|113|74801|17040|74|174|
|crudeoil<br>lee2<br>09|342|117|99020<br>|303|88|210|480<br>|0|94021||0|88|202|298|132<br>|115932|19841|88|202|
|crudeoil<br>lee2<br>10<br><br><br>|378<br>|123<br>|110685<br>|434<br>|97<br>|209<br>|542<br>|0<br>|102334<br>||0<br>|97<br><br>|236<br>|341<br>|151<br>|108023<br>|16769<br>|97<br>|229<br>|
|crudeoil<br>lee3<br>05|289|91|18775|172|120|181|436|0|20743||0|120|200|268|121|23691|5248|120|192|
|crudeoil<br>lee3<br>06|385|125|61367|385|173|256|582|0|59409||0|173|278|386|172|67223|11979|173|257|
|crudeoil<br>lee3<br>07<br><br><br>|473<br>|146<br>|65455<br>|388<br>|226<br>|340<br>|728<br>|0<br>|65310<br>||0<br>|226<br><br>|327<br>|464<br>|180<br>|67697<br>|9114<br>|226<br>|335<br>|
|crudeoil<br>lee3<br>08|556|157|154527|420|287|400|874|0|147336||0|287|403|548|192|155060|15434|287|406|
|crudeoil<br>lee3<br>09|653|177|199420|465|341|472|1020|0|192312||0|341|497|645|215|198085|12122|341|465|
|crudeoil<br>lee3<br>10<br><br><br>|743<br>|212<br>|264413<br>|897<br>|397<br>|550<br>|1166<br>|0<br>|271953<br>||0<br>|397<br><br>|577<br>|721<br>|233<br>|258742<br>|15557<br>|397<br>|537<br>|
|crudeoil<br>lee4<br>05|194|49|22919|137|75|126|294|0|21797||0|75|138|176|73|32441|8285|75|134|
|crudeoil<br>lee4<br>06|247|55|54350|102|100|170|370|0|55073||0|100|176|233|83|57108|7687|100|165|
|crudeoil<br>lee4<br>07|311|85|74047|180|117|204|446|0|70032||0|117|199|275|102|92844|15771|117|201|
|crudeoil<br>lee4<br>08|351|82|95270|146|126|228|522|0|95480||0|126|239|299|92|100573|8046|126|231|
|crudeoil<br>lee4<br>09|417|102|132726|268|150|264|598|0|122505||0|150|267|360|121|142073|13099|150|272|
|crudeoil<br>lee4<br>10|430|107|157458|330|157|295|674|0|146931||0|157|298|382|122|146034|10315|157|289|
|crudeoil<br>li01|95|6|2553|8|36|32|120|0|2454||0|36|35|91|22|3669|1056|36|41|
|crudeoil<br>li02|32|6|1550|2|13|28|34|0|1550||0|13|29|30|19|2036|730|13|25|
|crudeoil<br>li03|254|31|12160|13|21|33|288|0|13074||0|21|27|175|81|19071|9094|21|27|
|crudeoil<br>li05|236|22|7467|229|13|22|288|0|7215||0|13|22|107|61|11176|6545|13|21|
|crudeoil<br>li06|255|25|11183|16|14|25|288|0|11466||0|14|25|176|67|14803|5176|14|24|
|crudeoil<br>li11|257|26|14927|16|19|21|288|0|14820||0|19|21|174|69|20897|7808|19|20|
|crudeoil<br>li21|261|31|31300|362|17|11|288|0|32063||0|17|14|188|63|29243|10207|17|13|
|csched1a|16|1|104|0|3|7|22|0|104||0|3|7|8|9|162|90|3|8|
|csched1|15|1|130|1|1|4|22|0|130||0|1|4|7|11|163|95|1|5|
|csched2a|125|28|6817|12|10|70|172|0|6128||0|10|71|109|101|7454|5651|10|66|
|csched2|152|64|1306|55|1|63|172|0|1481||0|1|66|105|109|1622|1390|1|64|
|densitymod|316|0|184553|0|315|315|420|0|190555||0|315|315|315|7|188504|3427|315|315|
|du-opt5|17|0|240|0|4|5|36|0|248||0|4|5|5|9|311|157|4|5|
|du-opt|17|0|184|0|4|5|40|0|203||0|4|6|5|9|282|176|4|5|
|edgecross10-060|52|0|2082|0|0|0|56|0|1996||0|0|0|37|43|1368|1368|0|0|
|edgecross14-039|161|4|7492|10|0|0|168|0|7492||0|0|0|95|100|5040|5040|0|0|
|elf|11|2|286|5|0|5|12|0|286||0|0|5|7|10|314|281|0|6|
|eniplac|65|2|369|5|0|23|94|0|383||0|0|23|27|30|418|394|0|21|
|enpro48pb|42|0|1204|0|10|14|58|0|1341||0|10|14|26|16|1860|773|10|14|
|enpro56pb|39|0|1667|0|8|17|48|0|1667||0|8|17|32|5|1823|350|8|14|
|ethanolh|159|30|2729|28|5|73|228|0|2248||0|5|85|143|63|2184|828|5|74|
|ethanolm|81|10|700|9|7|37|124|0|711||0|7|43|58|34|805|443|7|40|
|ex1224|8|0|67|0|4|6|8|0|67||0|4|6|8|6|130|70|4|6|
|ex1233|75|1|191|0|16|26|136|0|289||0|16|33|64|33|624|520|16|36|
|ex1243|42|4|85|4|0|5|56|0|86||0|0|4|33|23|41|41|0|15|
|ex1244|59|3|200|0|2|12|80|0|256||0|2|10|48|25|286|200|2|10|
|ex1252a|32|14|209|7|1|17|58|0|217||0|1|20|24|26|271|262|1|15|
|ex1252|32|17|500|20|3|16|58|0|287||0|3|25|28|29|413|361|3|21|
|ex1263a<br>|22<br>|1<br>|112<br>|1<br>|12<br>|16<br>|40<br>|0<br>|108<br>||0<br>|12<br><br>|15<br>|20<br>|5<br>|102<br>|34<br>|12<br>|15<br>|
|ex1263|26|2|362|1|11|15|40|0|405||0|11|17|23|7|345|145|11|14|
|ex1264a|23|0|90|0|9|9|40|0|108||0|9|12|17|5|106|44|9|12|
|ex1264|24|1|198|0|8|13|40|0|199||0|8|14|17|9|250|140|8|14|
|ex1265a|40|0|231|0|12|16|60|0|292||0|12|20|27|5|303|83|12|14|
|ex1265|36|3|251|2|6|15|60|0|410||0|6|16|23|22|216|182|6|17|
|1266|52|0|223|0|21|25|84|0|234||0|21|23|41|9|213|78|21|23|
|exa<br>ex1266|55|1|770|1|19|26|84|0|913||0|19|26|43|25|1382|1016|19|34|
|ex4|8|0|238|0|4|5|10|0|238||0|4|5|5|6|273|119|4|5|
|fac1|23|11|70|14|0|8|32|0|93||0|0|9|11|15|115|90|0|9|
|fac2|48|21|156|25|0|37|108|0|191||0|0|33|46|23|164|58|0|35|
|fac3|69|17|338|16|0|36|108|0|473||0|0|29|55|14|360|35|0|36|

<!-- page 29 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|feedtray|372|57|8258|71|241|115|412|0|7902|0|241|104|396|136|10509|3443|241|174|
|fin2bb<br>l|84<br>|0<br>|2975<br>|0<br>|61<br>|61<br>|84<br>|0<br>|2975<br>|0<br>|61<br>|61<br>|84<br>|4<br>|3943<br>|1131<br>|61<br>|61<br>|
|flay02h|3|0|74|0|2|2|4|0|74|0|2|2|2|11|195|181|2|2|
|l<br>flay02m|4|0|61|0|2|2|4|0|61|0|2|2|2|3|67|60|2|2|
|flay03h|6|0|213|0|3|4|6|0|213|0|3|4|4|14|718|509|3|4|
|flay03m<br>l|6<br>|0<br>|72<br>|0<br>|3<br>|3<br>|6<br>|0<br>|72<br>|0<br>|3<br>|3<br>|3<br>|3<br>|87<br>|68<br>|3<br>|3<br>|
|flay04h|8|0|234|0|4|1|8|0|234|0|4|1|9|24|314|252|4|0|
|l<br>flay04m|8|0|80|0|0|4|8|0|80|0|0|4|4|8|106|106|0|4|
|flay05h|10|0|1071|0|0|6|10|0|1071|0|0|6|6|4|1051|626|0|6|
|flay05m|9|0|103|0|0|5|10|0|103|0|0|5|5|3|151|113|0|5|
|flay06h|12|0|1776|0|0|5|12|0|1776|0|0|5|6|4|1206|1095|0|4|
|fla06m|12|0|253|0|0|2|12|0|253|0|0|2|6|10|207|207|0|6|
|ly<br>fo7<br>2|27|4|101|4|0|1|28|0|103|0|0|1|17|7|183|80|0|1|
|fo7<br>ar2<br>~~1~~|20|0|98|0|0|14|28|0|118|0|0|14|14|17|159|86|0|14|
|fo7<br>ar25<br>~~1~~|19|0|149|0|0|4|28|0|129|0|0|4|9|17|203|108|0|4|
|fo7<br>ar3<br>~~1~~|19|0|103|0|0|1|28|0|89|0|0|1|7|15|156|86|0|1|
|fo7<br>ar4<br>~~1~~|17|0|94|0|0|5|28|0|96|0|0|7|10|21|128|83|0|5|
|fo7<br>ar5<br>~~1~~|23|1|107|0|0|6|28|0|138|0|0|6|17|19|185|107|0|6|
|fo7|20|1|183|2|0|1|28|0|224|0|0|1|12|3|336|182|0|1|
|fo8<br>ar2<br>~~1~~|22|0|99|0|0|16|32|0|91|0|0|16|16|19|146|78|0|16|
|fo8<br>ar25<br>~~1~~|25|0|123|0|0|7|32|0|138|0|0|7|12|17|223|109|0|7|
|fo8<br>ar3<br>~~1~~|18|0|106|0|0|4|32|0|129|0|0|4|10|18|159|88|0|4|
|fo8<br>ar4<br>~~1~~|18|0|114|0|0|7|32|0|120|0|0|8|15|23|221|130|0|11|
|fo8<br>ar5<br>~~1~~|25|2|122|0|0|6|32|0|130|0|0|6|16|24|172|86|0|6|
|fo8|26|0|240|0|0|1|32|0|297|0|0|1|15|6|338|150|0|1|
|fo9<br>ar2<br>~~1~~|25|0|58|0|0|18|36|0|63|0|0|18|18|19|178|75|0|18|
|fo9<br>ar25<br>~~1~~|24|0|104|0|0|7|36|0|116|0|0|7|11|18|223|115|0|7|
|fo9<br>ar3<br>~~1~~|25|0|160|0|0|4|36|0|134|0|0|4|10|27|306|159|0|4|
|fo9<br>ar4<br>~~1~~|24|1|178|0|0|7|36|0|178|0|0|8|17|21|311|147|0|7|
|fo9<br>ar5<br>~~1~~|30|2|153|0|0|8|36|0|146|0|0|8|20|27|214|97|0|8|
|fo9|31|0|266|0|0|0|36|0|318|0|0|0|12|6|368|232|0|0|
|fuel|11|1|192|1|4|8|12|0|227|0|4|8|9|4|225|76|4|9|
|fuzzy|123|19|5363|5|80|83|158|0|6291|0|80|83|118|31|10540|5868|80|84|
|gams01|236|8|120856|13|118|141|282|0|121454|0|118|144|240|16|143900|13548|118|139|
|gasprod<br>~~s~~arawak01|37|11|511|4|6|32|42|0|577|0|6|33|36|21|729|228|6|32|
|gasprod<br>~~s~~arawak16|572|149|30238|70|113|494|672|0|30937|0|113|543|528|271|29203|3985|113|483|
|gasprod<br>~~s~~arawak81|2899|813|265274|608|337|2443|3402|0|253840|0|337|2712|2715|1425|258950|24616|337|2456|
|gastrans|59|2|589|0|35|32|64|0|589|0|35|34|47|12|753|359|35|34|
|gear2|7|4|44|3|0|4|10|0|65|0|0|5|7|9|71|32|0|4|
|gear3|6|2|17|0|1|5|10|0|34|0|1|6|8|11|45|26|1|5|
|gear4|6|2|30|1|2|2|8|0|40|0|2|2|8|10|51|31|2|4|
|gear|6|2|17|0|1|5|10|0|34|0|1|6|8|11|45|26|1|5|
|genpooling<br>lee1|26|6|130|7|0|3|40|0|87|0|0|3|18|15|161|119|0|5|
|genpooling<br>lee2|29|3|88|4|0|9|48|0|130|0|0|11|14|12|140|114|0|9|
|genpooling<br>meyer04|34|1|1231|11|0|7|56|0|1481|0|0|4|16|7|921|559|0|10|
|enoolin<br>meer10|135|5|6396|19|0|49|260|0|3783|0|0|52|94|14|2498|927|0|55|
|gpg<br>y<br>genpooling<br>meyer15|270|26|4818|92|0|106|540|0|5344|0|0|107|134|141|4078|3765|0|98|
|ghg<br>1veh|52|14|457|7|3|19|78|0|455|0|3|19|33|23|706|387|3|20|
|ghg<br>2veh|113|44|1918|21|27|59|150|0|2036|0|27|63|107|60|2741|1184|27|64|
|ghg<br>3veh|191|65|4903|45|46|107|256|0|4921|0|46|112|179|80|5614|1556|46|115|
|gkocis|4|0|19|0|2|3|4|0|19|0|2|3|3|2|26|15|2|3|
|heatexch<br>~~g~~en1|115|32|610|42|0|58|168|0|731|0|0|67|100|88|826|619|0|64|
|heatexch<br>~~g~~en3|747|112|1868|114|0|170|1050|0|2025|0|0|221|340|229|1984|1806|0|202|
|heatexch<br>~~s~~pec1|94|31|373|40|1|21|120|0|438|0|1|31|46|51|506|506|1|33|
|heatexch<br>~~s~~pec2|84|16|458|26|10|39|180|0|480|0|10|66|62|49|904|666|10|43|

<!-- page 30 -->

**Table 3** continued 

||||greedy (|base)|||||greedy+fil|it. of|i f|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iter|filt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|heatexch<br>~~s~~pec3|442|86|1643|210|0|89|692|0|2844||0|0|116|201|162|2532|2189|0|90|
|heatexch<br>~~t~~rigen<br>|112<br>|31|944|24|16|59<br>|224<br>|0|1001||0|16|92<br>|70|49|805|363<br>|16|55<br>|
|hybriddynamic<br>~~v~~ar|52|1|381|1|22|25|58|0|379||0|22|25|33|10|440|151|22|25|
|hydroenergy1|154|13|1271|14|13|78|184|0|1231||0|13|93|118|59|1845|1109|13|76|
|hydroenergy2|284|33|2135|23|13|108|368|0|2217||0|13|164|169|93|3541|2402|13|98|
|hydroenergy3|480|89|5007|57|13|274|644|0|5005||0|13|365|360|197|9246|5012|13|259|
|jit1|8|0|67|0|6|6|8|0|67||0|6|6|8|9|133|74|6|6|
|johnall|7378|0|258635|0|7297|7318|7606|0|255913||0|7297|7319|7378|2|275737|4479|7297|7318|
|kport20|172|27|718|42|8|32|222|0|690||0|8|34|52|50|945|769|8|35|
|kport40|310|46|3692|34|0|94|470|0|3603||0|0|103|239|175|3959|1988|0|103|
|lip|8|0|103|0|8|7|8|0|103||0|8|7|8|2|103|0|8|7|
|m3|9|0|27|0|0|2|12|0|27||0|0|2|6|5|54|31|0|2|
|m6|18|1|103|1|0|3|24|0|103||0|0|3|15|8|238|110|0|3|
|m7<br>~~a~~r2<br>~~1~~|14|1|84|0|0|4|28|0|102||0|0|4|11|14|134|82|0|4|
|m7<br>~~a~~r25<br>~~1~~|18|1|99|0|0|3|28|0|105||0|0|3|11|14|141|81|0|3|
|m7<br>~~a~~r3<br>~~1~~|22|2|124|0|0|6|28|0|124||0|0|6|18|24|209|100|0|6|
|m7<br>~~a~~r4<br>~~1~~|19|1|153|1|0|7|28|0|153||0|0|7|17|26|255|156|0|7|
|m7<br>~~a~~r5<br>~~1~~|23|3|124|0|0|6|28|0|124||0|0|6|21|26|282|123|0|5|
|m7|16|0|139|0|0|1|28|0|132||0|0|1|12|3|176|91|0|1|
|meanvarxsc|10|0|46|0|0|8|14|0|46||0|0|10|7|12|42|38|0|7|
|milinfract|494|0|3759|0|0|1|1002|0|3800||0|0|1|2|61|7543|7543|0|2|
|minlphix|23|4|36|5|6|8|28|0|44||0|6|8|22|10|96|72|6|8|
|multiplants<br>~~m~~tg1a<br><br>|56<br>|6<br>|8610<br>|2<br>|25<br>|41<br>|64<br>|0<br>|8610<br>||0<br>|25<br>|41<br>|55<br>|24<br>|7940<br>|2311<br>|25<br>|47<br>|
|multiplants<br>~~m~~tg1c|48|8|13566|3|19|27|64|0|10497||0|19|27|42|22|20697|10534|19|23|
|multiplants<br>~~m~~tg5|70|5|1654|6|33|44|80|0|1936||0|33|50|64|30|2504|1050|33|52|
|multiplants<br>~~s~~tg1a|145|23|8303|34|0|48|234|0|9286||0|0|47|118|78|7042|5157|0|52|
|multiplants<br>~~s~~tg1b|215|70|32291|109|8|37|266|0|38048||0|8|28|150|61|45667|14351|8|89|
|multiplants<br>~~s~~tg1c|126|19|10159|29|33|41|202|0|15472||0|0|56|93|57|15392|10551|0|54|
|multiplants<br>~~s~~tg1|212|75|31854|9483|8|91|330|0|23178||0|8|90|190|79|36124|19710|8|106|
|multiplants<br>~~s~~tg6|217|42|48181|113|9|87|306|0|49075||0|9|82|172|74|101441|34886|9|88|
|ndcc12|836|5|19748|4|97|319|1172|0|19314||0|97|327|621|21|20442|1720|97|326|
|ndcc12persp|134|0|2002|0|4|76|184|0|1801||0|4|68|131|6|1807|929|4|80|
|ndcc13|837|1|20898|0|210|405|1176|0|20675||0|210|441|634|22|22759|3354|210|409|
|ndcc13persp|129|0|2067|0|72|86|168|0|1854||0|72|88|123|14|2200|1407|72|93|
|ndcc14|1138|4|37164|4|82|462|1620|0|39805||0|82|433|856|25|40173|6632|82|478|
|ndcc14persp|160|1|3123|1|2|88|216|0|2970||0|2|87|160|8|3728|1623|2|97|
|ndcc15|880|1|46475|0|87|361|1220|0|45696||0|87|363|664|31|50879|3580|87|382|
|ndcc16|1430|1|51437|1|60|535|2040|0|56198||0|60|512|1058|16|59065|6539|60|518|
|ndcc16persp|177|0|4552|0|0|58|240|0|3954||0|0|65|176|4|4424|1236|0|66|
|netmod<br>dol1|10|2|18|0|0|4|12|0|17||0|0|3|6|5|20|7|0|4|
|netmod<br>dol2|10|4|3547|5|0|2|12|0|3754||0|0|3|6|8|7705|6098|0|4|
|netmod<br>kar1|8|2|14|2|0|1|8|0|14||0|0|1|8|4|14|2|0|1|
|netmod<br>kar2|8|2|14|2|0|1|8|0|14||0|0|1|8|4|14|2|0|1|
|no7<br>ar2<br>~~1~~|20|0|113|0|0|14|28|0|117||0|0|14|14|17|167|99|0|14|
|no7<br>ar25<br>~~1~~|19|0|114|0|0|4|28|0|93||0|0|4|8|17|222|118|0|4|
|no7<br>ar3<br>~~1~~|27|0|137|0|0|1|28|0|137||0|0|1|15|18|250|121|0|1|
|no7<br>ar4<br>~~1~~|23|0|144|0|0|6|28|0|142||0|0|7|15|21|241|129|0|7|
|no7<br>ar5<br>~~1~~|22|2|188|0|0|7|28|0|188||0|0|7|19|20|285|142|0|6|
|nous1|54|10|285|13|6|34|76|0|300||0|6|39|45|37|351|189|6|34|
|nous2|61|19|381|20|7|37|76|0|368||0|7|41|55|43|344|167|7|44|
|nuclear104|2234|39|1764|16|0|29|4362|0|2005||0|0|29|2307|130|1683|461|0|29|
|nuclear14a|618|162|202427|89805|10|373|784|0|198348||0|10|379|591|209|227582|190963|10|376|
|nuclear14b|613|95|66415|4155|203|368|784|0|57354||0|203|383|605|122|83825|28942|203|380|
|nuclear14|417|0|325|0|0|0|820|0|654||0|0|0|410|6|958|61|0|0|
|nuclear25a|597|148|237521|137860|7|372|816|0|243772||0|7|376|594|216|243450|232252|7|372|

<!-- page 31 -->

**Table 3** continued 

||||greedy (|base)|||||greedy+fil|it. of|i f|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|ite|rfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|nuclear25b|763|155|104529|2182|215|409|816|0|88376||0|215|428|767|179|123659|27889|215|411|
|nuclear25|435|1|386|1|0|0|856|0|947||0|0|0|429|5|810|49|0|0|
|nuclear49a|1390|361|94723|36372|8|809|1782|0|56127||0|8|775|1306|396|227466|173248|8|798|
|nuclear49b|1665|311|295948|9365|458|916|1782|0|326493||0|458|940|1865|581|530195|255470|458|1076|
|nuclear49|951|10|673|5|0|7|1866|0|2600||0|0|7|942|13|2327|98|0|7|
|nuclearva<br>|189<br>|2<br>|132<br>|2<br>|0<br>|0<br>|366<br>|0<br>|201<br>||0<br>|0<br><br>|0<br>|185<br>|6<br>|290<br>|20<br>|0<br>|0<br>|
|nuclearvb|188|1|121|1|0|0|366|0|130||0|0|0|184|5|284|21|0|0|
|nuclearvc|188|1|121|1|0|0|366|0|150||0|0|0|184|5|274|21|0|0|
|nuclearvd<br>|188<br>|1<br>|135<br>|1<br>|0<br>|0<br>|366<br>|0<br>|255<br>||0<br>|0<br><br>|0<br>|184<br>|5<br>|203<br>|21<br>|0<br>|0<br>|
|nuclearve|188|1|135|1|0|0|366|0|255||0|0|0|184|5|203|21|0|0|
|nuclearvf|188|1|135|1|0|0|366|0|255||0|0|0|184|5|203|21|0|0|
|nvs01|11|1|110|1|3|5|14|0|110||0|3|5|11|10|213|107|3|5|
|nvs02|5|0|21|0|0|0|10|0|20||0|0|0|1|4|39|25|0|0|
|nvs05|25|1|111|0|2|7|42|0|120||0|2|7|20|6|205|74|2|6|
|nvs06|9|0|27|0|5|7|18|0|42||0|5|9|8|10|41|30|5|8|
|nvs08|5|0|36|0|1|1|6|0|36||0|1|1|2|7|48|33|1|1|
|nvs10|4|0|5|0|4|4|4|0|5||0|4|4|4|2|11|4|4|4|
|nvs11|6|0|36|0|6|6|6|0|36||0|6|6|6|2|41|17|6|6|
|nvs12|8|0|51|0|8|8|8|0|51||0|8|8|8|4|63|25|8|8|
|nvs13|10|0|53|0|8|8|10|0|53||0|8|8|10|2|85|20|8|8|
|nvs15|4|0|20|0|2|2|4|0|20||0|2|2|3|2|31|22|2|2|
|nvs16|13|4|42|0|0|0|14|0|51||0|0|0|11|16|65|59|0|0|
|nvs17|14|0|112|0|11|11|14|0|112||0|11|11|13|2|134|29|11|11|
|nvs18|12|0|90|0|10|10|12|0|90||0|10|10|11|2|108|23|10|10|
|nvs19|16|0|176|0|12|12|16|0|176||0|12|12|13|5|207|63|12|12|
|nvs20|43|0|1660|0|33|33|64|0|1751||0|33|35|34|11|1967|532|33|33|
|nvs21|5|0|5|0|0|2|16|0|11||0|0|5|3|7|5|5|0|2|
|nvs23|17|0|249|0|13|13|18|0|249||0|13|13|14|3|272|36|13|13|
|nvs24|20|0|349|0|12|12|20|0|349||0|12|12|16|3|358|59|12|12|
|o7<br>2|23|0|118|0|0|0|28|0|123||0|0|0|13|6|200|118|0|0|
|o7<br>ar2<br>1|20|0|173|0|0|14|28|0|172||0|0|14|14|15|290|147|0|14|
|o7<br>ar25<br>~~1~~|26|0|143|0|0|4|28|0|143||0|0|4|15|14|254|110|0|4|
|o7<br>ar3<br>1|27|0|145|0|0|1|28|0|151||0|0|1|14|14|286|135|0|1|
|o7<br>ar4<br>1|23|0|182|0|0|6|28|0|162||0|0|7|14|20|271|120|0|6|
|o7<br>ar5<br>1|25|2|117|0|0|6|28|0|117||0|0|6|19|20|239|117|0|6|
|o7|21|0|83|0|0|0|28|0|102||0|0|0|8|4|137|87|0|0|
|o8<br>ar4<br>1|22|1|232|0|0|8|32|0|216||0|0|8|14|24|285|162|0|8|
|o9<br>ar4<br>1|27|0|211|0|0|6|36|0|194||0|0|8|17|29|318|143|0|7|
|oil2|1081|0|10787|0|839|1073|1098|0|10799||0|839|1078|1169|100|12697|2017|839|1163|
|oil|1370|104|11555|52|863|616|1430|0|12384||0|863|618|1335|190|12863|3843|863|627|
|ortez|51|12|922|21|8|32|66|0|1022||0|8|39|37|17|1245|386|8|36|
|pooling<br>~~e~~pa1|128|57|5547|34|28|67|170|0|6009||0|28|78|112|73|6177|1475|28|67|
|pooling<br>~~e~~pa2|201|74|8024|86<br>|32|95|296|0|10156||0|32|109|168|102<br>|7774|1926|32|92|
|pooling<br>~~e~~pa3|620|194|91900|235|96|283|984|0|101028||0|96|299|430|252|98390|14640|96|290|
|portfol<br>~~c~~ard|17|0|25|0|10|17|18|0|24||0|10|18|19|22|120|74|10|19|
|ortfol<br>~~c~~lassical050<br>1|77|0|536|0|59|61|100|0|536||0|59|61|77|2|600|72|59|61|
|p<br><br><br>portfol<br>~~c~~lassical200<br>2|355|0|3041|0|263|271|400|0|3041||0|263|271|356|2|3248|120|263|271|
|portfol<br>~~r~~obust050<br>~~3~~4|178|0|1453|0|168|172|200|0|1453||0|168|172|185|16|1767|297|168|180|
|fl<br>b100<br>~~0~~|358|0|343|0|334|33|402|0|343|||334|33|35|3|3484|12|334|33|
|porto<br>~~r~~oust<br>9<br>ortfol<br>~~r~~obust200<br>~~0~~3|752|0|9<br>6259|0|703|7<br>708|802|0|9<br>6259||0|703|7<br>708|7<br>751|2|6544|7<br>166|703|7<br>708|
|p<br><br><br>portfol<br>~~s~~hortfall050<br>68|200|11|605|0|188|200|200|0|605||0|188|200|200|13|641|50|188|200|
|portfol<br>~~s~~hortfall100<br>04|404|0|2237|0|404|404|404|0|2237||0|404|404|404|6|2255|199|404|404|
|portfol<br>~~s~~hortfall200<br>05|804|0|5178|0|804|804|804|0|5178||0|804|804|804|2|5182|89|804|804|
|primary|117|9|1664|2|47|68|192|0|1664||0|47|73|117|26|2137|660|47|66|
|procsel|2|0|6|0|2|2|4|0|15||0|2|3|2|2|6|6|2|2|

<!-- page 32 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|product2|255|2|2123|1|157|211|318|0|2065|0|157|213|231|23|3318|1671|157|213|
|product|215|31|2819|20|0|32|326|0|2877|0|0|47|37|47|5047|4997|0|27|
|qapw<br>|450<br>|0<br>|22954<br>|0<br>|450<br>|450<br>|450<br>|0<br>|22954<br>|0<br>|450<br>|450<br>|450<br>|2<br>|23189<br>|212<br>|450<br>|450<br>|
|ravempb|41|0|976|0|3|12|56|0|976|0|3|12|22|12|1958|1121|3|11|
|risk2bpb|6|0|285|0|3|3|6|0|285|0|3|3|3|3|241|223|3|3|
|routingdelay<br>bigm|3941|37|426<br>|8|46|174<br>|4110|0|427<br>|0|46|267|3606|142|450|441|46|176|
|routingdelay<br>proj|4080|20|351|1|0|135|4246|0|355|0|0|239|3743|142|338|338|0|133|
|rsyn0805h|18|0|31|0|3|5|24|0|31|0|3|5|8|7|50|46|3|5|
|rsyn0805m02h|27|4|351|2|4|17|36|0|352|0|4|23|23|13|626|389|4|20|
|rsyn0805m02m|11|0|116|0|0|4|12|0|116|0|0|4|7|9|99|91|0|5|
|rsyn0805m03m|18|1|269|1|0|11|18|0|269|0|0|11|14|14|446|312|0|10|
|rsn0805m04m|23|1|499|1|0|13|24|0|499|0|0|13|16|12|792|394|0|15|
|y<br>rsyn0805m|5|0|43|0|0|2|6|0|35|0|0|1|2|6|40|40|0|2|
|rsyn0810m02m|22|0|159|0|0|9|24|0|207|0|0|8|11|9|268|219|0|10|
|rsyn0810m03m|33|2|470|3|0|16|36|0|437|0|0|13|16|21|433|396|0|10|
|rsyn0810m04m|45|4|872|5|0|19|48|0|869|0|0|17|26|15|1100|601|0|17|
|rsyn0810m|9|0|62|0|0|3|12|0|63|0|0|2|6|10|100|94|0|5|
|rsyn0815m02m|39|3|589|3|0|15|48|0|592|0|0|16|22|19|1045|783|0|13|
|rsyn0815m03m|61|1|2026|0|2|21|72|0|1917|0|2|20|39|16|2737|1359|2|20|
|rsyn0815m04m|83|0|2744|0|3|27|96|0|2322|0|3|22|45|21|4672|3035|3|31|
|rsyn0815m|19|2|139|3|0|4|24|0|157|0|0|2|11|9|340|162|0|8|
|rsyn0820m02m|50|2|862|1|0|21|60|0|821|0|0|21|31|15|1152|612|0|18|
|rsyn0820m03m|68|4|1476|10|2|24|90|0|1467|0|2|21|46|15|2368|1175|2|28|
|rsyn0820m04m|102|1|1917|1|3|29|120|0|1846|0|3|33|58|34|3956|2616|3|33|
|rsyn0820m|26|1|190|1|0|7|30|0|193|0|0|7|13|5|288|110|0|7|
|rsyn0830m02m|62|4|830|3|3|25|84|0|794|0|3|23|42|15|1367|774|3|29|
|rsyn0830m03m|98|8|1428|9|0|34|126|0|1398|0|0|37|59|27|2662|1476|0|41|
|rsyn0830m04m|136|7|3120|7|4|53|168|0|2719|0|4|48|84|19|3204|1303|4|50|
|rsyn0830m|29|0|288|0|0|13|42|0|303|0|0|14|21|10|411|237|0|11|
|rsyn0840m02m|91|3|1115|8|0|36|116|0|1093|0|0|38|61|22|1697|1074|0|34|
|rsyn0840m03m|145|7|2006|15|1|51|174|0|2281|0|1|53|95|33|3386|1823|1|56|
|rsyn0840m04m|190|6|3313|6|3|53|232|0|3596|0|3|57|112|22|3766|1479|3|68|
|rsn0840m|42|0|366|0|1|15|58|0|369|0|1|16|29|14|607|369|1|17|
|y<br>sep1|10|0|61|0|6|8|10|0|61|0|6|8|10|3|63|24|6|8|
|sepasequ<br>~~c~~omplex|653|101|12396|102|53|210|984|0|13587|0|53|267|331|145|18849|4202|53|223|
|sfacloc1<br>2<br>~~8~~0|162|15|1415|13|8|42|198|0|1385|0|8|39|109|60|1893|1031|8|40|
|sfacloc1<br>2<br>~~9~~0|152|24|1441|28|8|23|184|0|1563|0|8|28|102|64|1428|819|8|29|
|sfacloc1<br>2<br>~~9~~5|153|31|1828|61|2|16|178|0|1471|0|2|16|86|94|2080|1560|2|18|
|sfacloc1<br>3<br>~~8~~0|232|34|2585|38|0|53|306|0|2833|0|0|55|158|90|3226|1755|0|57|
|sfacloc1<br>3<br>~~9~~0<br><br><br>|229<br>|46<br>|3472<br>|87<br>|0<br>|35<br>|300<br>|0<br>|4144<br>|0<br>|0<br>|44<br>|145<br>|96<br>|4583<br>|2089<br>|0<br>|43<br>|
|sfacloc1<br>3<br>~~9~~5|225|56|2068|90|1|40|312|0|2430|0|1|44|164|174|3136|2398|1|50|
|sfacloc1<br>4<br>~~8~~0|313|36|4018|33|0|102|426|0|3493|0|0|104|195|157|4233|2966|0|75|
|sfacloc1<br>4<br>~~9~~0<br><br><br>|293<br>|33<br>|4758<br>|37<br>|0<br>|58<br>|436<br>|0<br>|4832<br>|0<br>|0<br>|60<br>|173<br>|125<br>|5487<br>|2377<br>|0<br>|47<br>|
|sfacloc1<br>4<br>~~9~~5|313|73|3261|114|0|49|426|0|3193|0|0|42|239|209|3452|2292|0|57|
|sfacloc2<br>2<br>~~8~~0|125|11|1903|10|0|40|150|0|1941|0|0|36|69|74|1506|1090|0|40|
|sfacloc2<br>2<br>~~9~~0|121|6|1613|8|0|35|150|0|1211|0|0|33|70|75|1332|1118|0|41|
|sfacloc2<br>2<br>~~9~~5|63|6|1059|4|0|18|80|0|1001|0|0|14|35|40|696|630|0|19|
|sfacloc2<br>3<br>~~8~~0|60|0|1463|0|0|51|120|0|1610|0|0|50|54|3|1666|395|0|54|
|sfacloc2<br>3<br>~~9~~0|60|0|1087|0|0|48|120|0|1312|0|0|49|54|6|1324|684|0|54|
|sfacloc2<br>3<br>~~9~~5|32|0|996|0|0|23|64|0|777|0|0|25|29|3|898|188|0|24|
|sfacloc2<br>4<br>~~8~~0|75|0|2130|0|0|64|150|0|2448|0|0|67|69|6|3315|480|0|67|
|sfacloc2<br>4<br>~~9~~0|75|0|1531|0|0|69|150|0|1815|0|0|67|69|3|1522|452|0|69|
|sfacloc2<br>4<br>~~9~~5|40|0|1107|0|0|33|80|0|1255|0|0|33|37|3|1415|317|0|33|
|slay04h|14|1|636|5|4|9|16|0|636|0|4|9|11|12|814|751|4|9|
|slay04m|16|1|231|1|3|4|16|0|231|0|3|4|7|10|299|225|3|4|

<!-- page 33 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|i||||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iteri|filt|_bobbt_|lvb|lp|lpfi|ilt|iter|iterfilt|_bobbt_|lvb|
|slay05h|18|0|973|0|5|11|20|0|973||0|5|11|19|1|9|1594|1486|5|19|
|slay05m|19|0|390|0|0|0|20|0|390||0|0|0|5||6|322|299|0|0|
|slay06h|24|0|1912|0|6|18|24|0|1912||0|6|18|27|3|0|4077|3857|6|24|
|slay06m|22|1|508|1|0|0|24|0|508||0|0|0|0||6|345|345|0|0|
|slay07h|28|0|3397|0|3|20|28|0|3397||0|3|20|25|2|3|7459|6995|3|22|
|slay07m<br>|27<br>|0<br>|653<br>|0<br>|0<br>|0<br>|28<br>|0<br>|653<br>||0<br>|0<br>|0<br>|1<br>||7<br>|560<br>|560<br>|0<br>|1<br>|
|slay08h|32|1|2707|0|4|27|32|0|2707||0|4|27|34|3|3|5506|5323|4|34|
|slay08m|32|1|1191|1|0|1|32|0|1191||0|0|1|0||6|620|620|0|0|
|slay09h|36|1|5282|0|5|28|36|0|5282||0|5|28|36|3|8|12896|12731|5|33|
|slay09m|30|0|1419|0|0|0|36|0|1419||0|0|0|1||7|879|879|0|1|
|slay10h|40|2|5700|0|5|35|40|0|5700||0|5|35|42|4|5|30797|30142|5|39|
|slay10m|38|1|1797|1|0|0|40|0|1797||0|0|0|0||6|1412|1412|0|0|
|smallinvDAXr1b010-011|13|0|87|0|8|8|16|0|87||0|8|8|12||2|83|19|8|8|
|smallinvDAXr1b020-022|15|0|76|0|8|8|16|0|76||0|8|8|12||3|85|23|8|8|
|smallinvDAXr1b050-055|14|0|88|0|12|12|16|0|88||0|12|12|13||2|90|11|12|12|
|smallinvDAXr1b100-110|15|0|106|0|13|13|16|0|106||0|13|13|14||2|116|22|13|13|
|smallinvDAXr1b150-165|34|0|131|0|26|28|60|0|131||0|26|28|30||7|138|20|26|28|
|smallinvDAXr1b200-220|34|0|131|0|26|28|60|0|131||0|26|28|30||7|140|21|26|28|
|smallinvDAXr2b010-011|14|0|88|0|7|7|16|0|90||0|7|7|10||4|89|28|7|7|
|smallinvDAXr2b020-022|15|0|92|0|9|9|16|0|92||0|9|9|12||3|97|20|9|9|
|smallinvDAXr2b050-055|34|0|160|0|27|27|60|0|158||0|27|27|30||5|178|24|27|27|
|smallinvDAXr2b100-110|14|0|93|0|12|12|16|0|93||0|12|12|13||2|107|14|12|12|
|smallinvDAXr2b150-165<br>|15<br>|0<br>|85<br>|0<br>|13<br>|13<br>|18<br>|0<br>|85<br>||0<br>|13<br>|13<br>|14<br>||2<br>|103<br>|21<br>|13<br>|13<br>|
|smallinvDAXr2b200-220|14|0|92|0|13|13|16|0|92||0|13|13|13||2|100|13|13|13|
|smallinvDAXr3b010-011|15|0|81|0|7|7|16|0|81||0|7|7|12||3|96|25|7|7|
|smallinvDAXr3b020-022|14|0|100|0|10|10|16|0|100||0|10|10|13||2|128|26|10|10|
|smallinvDAXr3b050-055|15|0|95|0|13|13|16|0|95||0|13|13|13||3|107|18|13|13|
|smallinvDAXr3b100-110|15|0|110|0|13|13|16|0|110||0|13|13|13||2|131|21|13|13|
|smallinvDAXr3b150-165|14|0|101|0|13|13|16|0|101||0|13|13|13||2|111|17|13|13|
|smallinvDAXr3b200-220|16|0|99|0|13|13|18|0|99||0|13|13|14||2|112|19|13|13|
|smallinvDAXr4b010-011|14|0|105|0|7|7|16|0|105||0|7|7|12||2|99|26|7|7|
|smallinvDAXr4b020-022|15|0|113|0|11|11|16|0|113||0|11|11|13||2|134|22|11|11|
|smallinvDAXr4b050-055|15|0|136|0|13|13|16|0|136||0|13|13|13||3|154|30|13|13|
|smallinvDAXr4b100-110|14|0|109|0|13|13|16|0|109||0|13|13|13||2|122|15|13|13|
|smallinvDAXr4b150-165|13|0|97|0|13|13|14|0|97||0|13|13|13||2|100|11|13|13|
|smallinvDAXr4b200-220|15|0|102|0|13|13|18|0|102||0|13|13|14||2|115|16|13|13|
|smallinvDAXr5b010-011<br>|13<br>|0<br>|101<br>|0<br>|8<br>|8<br>|16<br>|0<br>|101<br>||0<br>|8<br>|8<br>|11<br>||3<br>|148<br>|48<br>|8<br>|8<br>|
|smallinvDAXr5b020-022|15|0|128|0|11|11|16|0|126||0|11|11|13||3|131|23|11|11|
|smallinvDAXr5b050-055|14|0|99|0|13|13|16|0|99||0|13|13|13||2|116|16|13|13|
|smallinvDAXr5b100-110|16|0|99|0|9|9|18|0|99||0|9|9|14||2|111|14|9|9|
|smallinvDAXr5b150-165|15|0|98|0|13|13|16|0|98||0|13|13|13||3|105|16|13|13|
|smallinvDAXr5b200-220|15|0|98|0|13|13|18|0|98||0|13|13|14||2|117|20|13|13|
|smallinvSNPr1b010-011|114|0|963|0|68|72|198|0|925||0|68|72|98|1|9|1242|350|68|72|
|smallinvSNPr1b020-022|112|0|1045|0|67|79|200|0|1025||0|67|79|99|1|4|1231|210|67|79|
|smallinvSNPr1b050-055|107|0|1101|0|39|81|200|0|1106||0|39|81|99||8|1180|130|39|81|
|smallinvSNPr1b100-110|111|0|1232|0|26|79|200|0|1239||0|26|79|99|1|2|1386|215|26|79|
|smallinvSNPr1b150-165|112|0|1176|0|31|84|200|0|1173||0|31|84|99||9|1212|118|31|84|
|smallinvSNPr1b200-220|111|0|1175|0|33|84|200|0|1150||0|33|84|99|1|5|1370|239|33|84|
|smallinvSNPr2b010-011|113|0|781|0|75|76|198|0|754||0|75|76|98|1|6|975|254|75|76|
|smallinvSNPr2b020-022|111|0|1000|0|47|63|200|0|1074||0|47|63|100|1|1|1147|166|47|63|
|smallinvSNPr2b050-055|110|0|1237|0|36|82|200|0|1240||0|36|82|99|1|1|1390|201|36|82|
|smallinvSNPr2b100-110|110|0|1106|0|30|81|200|0|1137||0|30|81|99|1|5|1375|273|30|81|
|smallinvSNPr2b150-165|109|0|1371|0|22|85|200|0|1350||0|22|85|99|1|0|1535|188|22|85|
|smallinvSNPr2b200-220|112|0|1338|0|28|84|200|0|1343||0|28|84|99|1|7|1570|295|28|84|
|smallinvSNPr3b010-011|112|0|755|0|68|69|198|0|760||0|68|69|98|1|4|917|204|68|69|

<!-- page 34 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|||||greedy+i|filt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|smallinvSNPr3b020-022|109|0|839|0|61|72|200|0|871|0|61|72|99|12|959|178|61|72|
|smallinvSNPr3b050-055|109|0|997|0|26|73|200|0|979|0|26|73|99|13|1141|205|26|73|
|smallinvSNPr3b100-110|110|0|1268|0|32|87|200|0|1239|0|32|87|98|11|1378|172|32|87|
|smallinvSNPr3b150-165|110|0|1151|0|21|85|200|0|1160|0|21|85|99|14|1347|205|21|85|
|smallinvSNPr3b200-220|114|0|1143|0|13|78|200|0|1126|0|13|78|99|14|1332|233|13|78|
|smallinvSNPr4b010-011<br>|110<br>|0<br>|719<br>|0<br>|56<br>|57<br>|198<br>|0<br>|732<br>|0<br>|56<br><br>|57<br>|98<br>|15<br>|941<br>|225<br>|56<br>|57<br>|
|smallinvSNPr4b020-022|106|0|876|0|43|61|200|0|890|0|43|61|99|15|1063|227|43|61|
|smallinvSNPr4b050-055|110|0|1062|0|35|80|200|0|1070|0|35|80|99|13|1148|182|35|80|
|smallinvSNPr4b100-110|110|0|1197|0|18|82|200|0|1219|0|18|82|99|11|1345|179|18|82|
|smallinvSNPr4b150-165|109|0|1024|0|18|88|200|0|1062|0|18|88|99|15|1148|192|18|88|
|smallinvSNPr4b200-220|110|0|1308|0|20|89|200|0|1313|0|20|89|99|11|1478|204|20|89|
|smallinvSNPr5b010-011|110|0|620|0|66|67|196|0|618|0|66|67|97|14|769|169|66|67|
|smallinvSNPr5b020-022|110|0|798|0|44|60|198|0|847|0|44|60|98|14|1005|193|44|60|
|smallinvSNPr5b050-055|108|0|747|0|12|65|200|0|712|0|12|65|99|12|838|174|12|65|
|smallinvSNPr5b100-110|109|0|709|0|35|89|200|0|710|0|35|89|99|13|877|204|35|89|
|smallinvSNPr5b150-165|110|0|883|0|15|90|200|0|881|0|15|90|99|11|1038|206|15|90|
|smallinvSNPr5b200-220|111|0|1044|0|34|92|200|0|1055|0|34|92|98|14|1157|185|34|92|
|space25a|64|19|81|0|0|28|86|0|106|0|0|35|57|34|64|64|0|29|
|space25|44|0|80|0|0|2|52|0|80|0|0|2|30|4|87|62|0|0|
|space960|2494|112|804391|128|12|0|3394|0|769976|0|12|0|417|389|120398|101315|12|0|
|spectra2|36|0|817|0|26|26|60|0|819|0|26|27|26|5|940|201|26|26|
|sporttournament14|118|8|496|14|0|2|140|0|425|0|0|2|6|14|390|390|0|1|
|spring|23|2|117|0|7|12|24|0|117|0|7|12|24|7|178|61|7|13|
|squfl010-025|449|3|14415|3|0|160|500|0|13166|0|0|157|250|12|13753|841|0|163|
|l<br>squfl010-025persp|705|57|89169|65|267|424|1000|0|89133|0|267|422|580|91|89984|4551|267|421|
|l<br>squfl010-040|726|5|38553|2|0|273|800|0|36779|0|0|257|408|65|31586|2590|0|260|
|squfl010-040persp|1214|78|325905|105|508|712|1600|0|326615|0|508|706|1130|88|332883|6274|508|710|
|l<br>squfl010-080|1391|32|36181|15|0|493|1600|0|37146|0|0|489|505|525|9573|9573|0|451|
|l<br>squfl010-080persp|2809|136|610351|144|800|1327|3200|0|621749|0|800|1310|1646|230|627460|27848|800|1336|
|l<br>squfl015-060|1718|26|86294|5|0|577|1800|0|96280|0|0|566|930|96|85533|6147|0|556|
|l<br>squfl015-060persp|2909|713|1081371|1657|900|1391|3600|0|1080039|0|900|1423|1878|212|1049697|18371|900|1419|
|l<br>squfl015-080|2236|53|93262|32|0|752|2400|0|92729|0|0|751|1185|133|80626|6777|0|724|
|l<br>squfl015-080persp|3860|322|1377896|380|1200|2008|4800|0|1473240|0|1200|1982|2479|222|1451764|33174|1200|1989|
|l<br>squfl020-040|1551|18|74615|6|0|492|1600|0|68652|0|0|502|824|77|66903|2902|0|510|
|l<br>squfl020-040persp|2265|252|881474|438|1109|1459|3200|0|895950|0|1109|1460|2017|267|921810|20486|1109|1465|
|l<br>squfl020-050|1906|54|138898|8|0|639|2000|0|156945|0|0|627|1012|93|143945|4975|0|632|
|l<br>squfl020-050persp|2877|192|1529480|250|1277|1896|4000|0|1501841|0|1277|1894|2578|263|1526331|52421|1277|1898|
|l<br>squfl020-150persp|9480|1279|4623861|2121|3000|5102|12000|0|4832813|0|3000|5121|6206|402|4896913|109949|3000|5285|
|l<br>squfl025-025|1188|2|59358|3|0|361|1250|0|61586|0|0|374|619|20|53480|1219|0|394|
|l<br>squfl025-025persp|1628|132|616521|276|919|1165|2500|0|603827|0|919|1142|1522|209|608157|8951|919|1162|
|squfl025-030|1482|13|76202|11|0|441|1500|0|78134|0|0|448|778|40|76950|1847|0|438|
|l<br>squfl025-030persp|1953|240|734069|418|788|1278|3000|0|747281|0|788|1298|1691|219|741719|13266|788|1282|
|l<br>squfl025-040|1939|24|199743|9|0|644|2000|0|184886|0|0|631|1009|85|168250|3927|0|605|
|squfl025-040persp|2791|302|1024115|419|1353|1845|4000|0|1028077|0|1353|1860|2201|239|1013467|20961|1353|1840|
|l<br>squfl030-100persp|8672|2314|3607947|4100|3000|5138|12000|0|3709486|0|3000|4975|6059|892|3773481|129782|3000|5066|
|l<br>squfl030-150persp|14300|3119|6118433|4888|4500|7839|18000|0|6219033|0|4500|7674|9827|1690|6200935|66619|4500|7780|
|l<br>squfl040-080|5885|159|568778|94|0|1989|6400|0|545366|0|0|1955|3164|152|552823|9776|0|1992|
|l<br>squfl040-080persp|9821|3614|2989762|6934|3200|5337|12800|0|2999354|0|3200|5349|6385|1217|3009751|71812|3200|5490|
|l<br>sssd08-04|14|3|147|0|4|10|16|0|161|0|4|12|10|15|231|129|4|10|
|sssd08-04persp|27|9|341|19|4|15|32|0|279|0|4|12|24|27|408|260|4|16|
|sssd12-05|18|4|294|0|0|13|20|0|360|0|0|14|14|16|331|142|0|13|
|sssd12-05persp|36|11|512|23|5|20|40|0|482|0|5|12|27|28|629|364|5|16|
|sssd15-04|16|5|293|1|0|12|16|0|293|0|0|12|13|17|375|171|0|12|
|sssd15-04ers|31|10|424|23|4|15|32|0|468|0|4|10|25|27|625|374|4|17|
|pp<br>sssd15-06|20|4|503|0|0|14|24|0|526|0|0|16|17|18|611|223|0|14|

<!-- page 35 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|sssd15-06persp|39|9|705|19|6|22|48|0|747|0|6|20|32|34|874|498|6|22|
|sssd15-08|26|6|652|1|8|18|32|0|746|0|8|21|21|20|773|247|8|18|
|sssd15-08persp|49|12|925|17|8|24|64|0|987|0|8|23|43|45|1370|823|8|30|
|sssd16-07|24|6|484|1|7|17|28|0|499|0|7|19|19|19|574|208|7|17|
|sssd16-07persp|48|14|774|22|7|25|56|0|739|0|7|22|35|37|995|560|7|24|
|sssd18-06|20|6|561|2|6|14|24|0|595|0|6|17|16|17|668|233|6|14|
|sssd18-06persp|40|13|737|19|6|19|48|0|843|0|6|22|34|39|1160|709|6|24|
|sssd18-08|28|6|840|0|8|20|32|0|783|0|8|22|24|24|991|360|8|20|
|sssd18-08persp|54|17|1136|31|8|33|64|0|1134|0|8|30|48|48|1376|801|8|34|
|sssd20-04|14|5|283|4|0|10|16|0|311|0|0|11|11|14|394|184|0|10|
|sssd20-04persp|27|7|449|17|4|12|32|0|454|0|4|16|22|25|628|428|4|14|
|sssd20-08|26|7|675|2|8|18|32|0|634|0|8|21|21|20|774|242|8|18|
|sssd20-08persp|52|12|915|28|8|29|64|0|923|0|8|23|35|36|1259|733|8|22|
|sssd22-08|28|7|789|1|8|20|32|0|822|0|8|22|22|19|920|207|8|20|
|sssd22-08persp|55|17|1029|35|8|26|64|0|949|0|8|30|42|44|1460|843|8|27|
|sssd25-04|14|4|399|1|4|10|16|0|424|0|4|11|11|14|418|172|4|10|
|sssd25-04persp|28|8|501|17|4|17|32|0|518|0|4|14|22|23|669|371|4|14|
|sssd25-08|26|6|814|2|8|18|32|0|831|0|8|22|21|20|897|291|8|18|
|sssd25-08persp|51|13|1097|25|8|28|64|0|1023|0|8|26|42|43|1388|774|8|29|
|st<br>~~e~~29|8|0|67|0|4|6|8|0|67|0|4|6|8|6|130|70|4|6|
|st<br>~~e~~31|7|0|28|0|2|2|10|0|36|0|2|2|5|4|32|14|2|2|
|st<br>~~e~~32|63|2|373|2|17|23|94|0|381|0|17|23|39|10|573|244|17|23|
|st<br>~~e~~36|13|3|111|1|4|3|16|0|110|0|4|5|12|7|213|94|4|3|
|st<br>~~e~~38|10|1|47|0|8|7|14|0|47|0|8|7|11|6|67|19|8|7|
|st<br>~~e~~40|23|4|166|2|5|4|24|0|166|0|5|4|20|13|178|87|5|3|
|stockcycle|72|0|2522|0|0|0|96|0|2325|0|0|0|48|3|2638|150|0|0|
|st<br>~~t~~est8|17|2|12|2|13|15|22|0|11|0|13|18|17|7|17|14|13|15|
|st<br>~~t~~estgr1|10|0|51|0|10|10|10|0|51|0|10|10|10|2|57|10|10|10|
|st<br>~~t~~estgr3|12|0|47|0|12|12|14|0|50|0|12|12|12|2|60|12|12|12|
|super1|1129|215|115163|181|341|609|1442|0|110139|0|341|631|1069|306|111473|15828|340|638|
|super2|1125|199|104966|127|356|609|1444|0|107089|0|355|628|1041|276|104621|11532|356|628|
|super3|1146|186|130325|131|354|602|1454|0|126445|0|353|637|1070|277|114880|19081|353|606|
|super3t|853|159|95314|131|256|512|1026|0|85543|0|256|498|804|244|106848|13693|256|532|
|supplychain|12|1|82|0|4|6|12|0|82|0|4|6|8|4|81|23|4|6|
|supplychainp1<br>~~0~~22020|60|0|13257|0|24|38|80|0|15852|0|24|37|40|3|15417|1173|24|36|
|supplychainp1<br>~~0~~30510|25|0|989|0|10|10|30|0|988|0|10|10|17|7|1329|447|10|12|
|supplychainp1<br>~~0~~53050|130|0|82449|0|50|59|160|0|68027|0|50|76|114|41|123255|55473|50|95|
|supplychainr1<br>~~0~~53050|95|1|189541|0|3|33|160|0|230721|0|3|41|43|29|291416|65292|3|33|
|syn05h|16|0|69|0|6|11|24|0|72|0|6|10|18|14|60|38|6|14|
|syn05m02m|10|0|121|0|4|4|12|0|121|0|4|4|6|8|174|92|4|5|
|syn05m03m|13|0|138|0|5|9|18|0|145|0|5|9|9|11|250|150|5|7|
|syn05m04m|20|1|179|1|6|9|24|0|139|0|6|7|8|8|355|191|6|8|
|sn10h|29|7|162|8|1|19|36|0|156|0|1|18|20|18|234|149|1|19|
|y<br>syn10m02m|21|1|254|2|0|7|24|0|253|0|0|8|10|13|398|265|0|9|
|syn10m03m|31|0|630|0|0|15|36|0|724|0|0|15|18|18|831|488|0|16|
|sn10m04m|44|1|860|3|0|13|48|0|838|0|0|12|22|23|1415|769|0|18|
|y<br>syn10m|7|0|48|0|6|6|12|0|78|0|6|8|6|2|70|23|6|6|
|syn15m02m|39|2|738|1|8|12|48|0|722|0|8|16|22|14|1238|532|8|15|
|syn15m03m|57|4|2157|3|17|23|72|0|2151|0|17|22|32|16|3332|1264|17|22|
|sn15m04m|78|5|2400|4|2|29|96|0|1991|0|2|26|42|9|2969|803|2|27|
|y<br>syn15m|19|0|138|0|4|7|22|0|138|0|4|7|10|7|247|137|4|7|
|syn20m02m|49|3|682|2|0|14|56|0|675|0|0|18|31|17|1026|441|0|23|
|syn20m03m|71|5|836|6|0|23|84|0|938|0|0|21|35|26|2098|1657|0|17|
|syn20m04m|95|5|1792|6|0|30|112|0|1947|0|0|25|57|28|4517|2687|0|28|
|syn20m|24|1|295|2|1|5|28|0|295|0|1|5|14|9|374|203|1|7|

<!-- page 36 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|syn30m02m|58|4|709|6|6|22|80|0|632|0|6|22|38|12|1047|449|6|29|
|syn30m03m|91|3|1141|4|5|37|120|0|1196|0|5|36|58|27|2463|1747|5|37|
|syn30m04m|131|11|1356|17|10|40|160|0|1316|0|10|47|76|28|1973|1072|10|54|
|syn30m|29|2|296|2|3|12|42|0|283|0|3|12|21|9|352|172|3|15|
|syn40m02m|81|7|850|8|0|36|112|0|827|0|0|34|56|20|1820|1180|0|36|
|syn40m03m<br>|141<br>|6<br>|1458<br>|6<br>|0<br>|47<br>|168<br>|0<br>|1423<br>|0<br>|0<br>|52<br>|82<br>|41<br>|3637<br>|2716<br>|0<br>|55<br>|
|syn40m04m|192|13|2158|18|0|51|224|0|2210|0|0|53|111|35|6552|5087|0|69|
|syn40m|39|2|453|3|0|17|56|0|471|0|0|18|31|9|728|312|0|18|
|synheat|78|22|275|18|1|24|120|0|358|0|1|28|33|38|302|302|1|24|
|synthes1|3|0|9|0|0|1|4|0|9|0|0|1|1|5|11|11|0|1|
|synthes2|6|2|33|1|2|4|8|0|33|0|2|3|3|6|44|44|2|3|
|synthes3|10|2|59|1|0|1|12|0|47|0|0|2|6|10|59|51|0|1|
|tanksize|26|1|104|2|7|16|34|0|104|0|7|16|19|6|170|73|7|15|
|tln12|207|2|7240|2|38|64|288|0|7882|0|38|71|108|11|2463|2037|38|60|
|tln4|30|0|149|0|9|13|40|0|179|0|9|10|15|8|152|81|9|10|
|tln5|33|1|310|1|15|18|60|0|345|0|15|17|24|8|262|74|15|16|
|tln6|55|2|384|5|19|22|84|0|386|0|19|21|41|5|323|102|19|21|
|tln7|89|0|836|0|5|21|112|0|830|0|5|22|41|18|479|337|5|23|
|tloss|51|0|227|0|21|23|84|0|229|0|21|22|39|7|211|76|21|23|
|tls12|230|12|1893|1|24|109|436|0|1616|0|24|160|207|22|1774|685|24|88|
|tls2|9|2|56|2|0|2|12|0|72|0|0|2|7|6|111|57|0|0|
|tls4|58|13|438|15|15|29|74|0|505|0|15|30|42|31|685|524|15|35|
|tls5<br>|65<br>|14<br>|1037<br>|54<br>|20<br>|36<br>|86<br>|0<br>|992<br>|0<br>|20<br>|40<br>|62<br>|44<br>|1717<br>|1346<br>|20<br>|45<br>|
|tls6|88|21|1264|84|20|32|120|0|1306|0|20|40|74|47|1870|1509|20|40|
|tls7|120|19|2222|23|70|78|182|0|3446|0|70|84|122|43|2344|1054|70|78|
|tltr|42|3|444|0|6|27|54|0|406|0|6|17|36|25|633|341|6|29|
|transswitch0009r|80|4|459|5|0|4|94|0|484|0|0|4|18|11|373|299|0|2|
|transswitch0014r|181|20|1739|23|1|37|206|0|1749|0|1|41|71|69|1688|1508|1|40|
|transswitch0030r|366|55|4041|18|0|111|396|0|3876|0|0|102|150|116|2649|2233|0|118|
|transswitch0039r|432|20|5755|30|0|8|500|0|5887|0|0|6|117|37|5388|3292|0|7|
|transswitch0057r|649|56|7112|57|0|134|736|0|6913|0|0|145|309|238|6837|5665|0|147|
|transswitch0118r|1551|132|19203|100|0|349|1830|0|19339|0|0|333|732|547|22161|18175|0|337|
|transswitch0300r|3491|306|39201|235|0|539|4230|0|40442|0|0|572|1358|923|45501|36712|0|565|
|transswitch2383wpr|25117|1227|179768|623|0|1533|28728|0|181489|0|0|1435|5583|2424|133530|111048|0|1419|
|transswitch2736spr|32113|1602|236137|699|0|2020|38460|0|241232|0|0|1894|8214|2965|201263|141018|0|1907|
|tspn05|34|1|707|2|17|15|54|0|870|0|17|15|19|8|925|434|17|15|
|tspn08|74|2|2001|2|27|34|108|0|1851|0|27|34|34|12|2453|1390|27|34|
|tspn10|146|1|11546|1|128|133|188|0|12298|0|128|133|147|13|10649|1229|128|133|
|tspn12|206|4|21790|4|172|182|256|0|23316|0|172|181|195|15|21119|2163|172|181|
|tspn15|283|11|19453|14|129|142|346|0|20179|0|129|142|150|23|16233|6490|129|144|
|unitcommit1|300|18|14905|19|1|30|480|0|14792|0|1|42|198|86|18784|8960|1|20|
|unitcommit2|500|129|855155|131|0|101|812|0|779384|0|0|91|296|235|287186|77177|0|82|
|util|11|0|62|0|9|9|12|0|62|0|9|9|10|7|73|26|9|9|
|waste|246|28|2444|26|2|85|450|0|2291|0|2|112|176|104|4444|3722|2|65|
|water3|88|8|1444|9|23|43|120|0|1506|0|23|43|60|30|1412|568|23|45|
|watercontamination0202|521|16|57183|81|50|67|1180|0|55465|0|50|96|257|121|40882|10293|50|66|
|watercontamination0202r|129|45|823|15|0|15|188|0|851|0|0|51|85|64|1330|1108|0|0|
|watercontamination0303|940|88|32783|415|90|179|2446|0|30429|0|90|285|267|163|21338|9296|90|166|
|watercontamination0303r|201|44|2978|16|0|19|370|0|2909|0|0|35|65|92|1681|1681|0|0|
|td1|34|3|364|2|0|15|54|0|495|0|0|12|20|13|660|351|0|13|
|waern<br>waternd2|112|12|5086|10|0|63|184|0|4403|0|0|61|75|45|3807|1400|0|62|
|waterno2<br>01|44|14|561|18|21|33|58|0|583|0|21|37|44|32|913|548|21|34|
|waterno2<br>02|100|38|1740|28|13|54|116|0|1891|0|13|58|83|72|3469|2576|13|45|
|waterno2<br>03|143|61|3787|88|15|76|174|0|3596|0|15|87|146|130|5788|3976|15|72|
|waterno2<br>04|174|64|4771|40|20|83|232|0|4777|0|20|113|165|129|7018|4010|20|83|

<!-- page 37 -->

**Table 3** continued 

||||greedy (b|ase)|||||greedy+fil|it. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|waterno2<br>06|271|119|8017|86|17|139|348|0|7748|0|17|170|255|206|12669|8452|17|139|
|waterno2<br>09|406|151|13282|128|28|218|522|0|11547|0|28|259|388|308|21903|13450|28|197|
|waterno2<br>12|525|205|17886|194|43|290|696|0|18277|0|43|341|513|403|34596|22624|43|288|
|waterno2<br>18|814|324|26333|222|60|412|1044|0|26533|0|60|505|762|610|69999|53301|60|401|
|waterno2<br>24|1116|416|38669|310|72|583|1392|0|39617|0|72|677|1097|852|88973|64398|72|596|
|watertreatnd<br>conc|59|9|426|1|5|25|110|0|513|0|5|17|29|21|404|252|5|17|
|watertreatnd<br>flow|65|16|1794|12|7|48|110|0|1850|0|7|61|61|31|2910|1067|7|46|
|waterx|101|24|2267|2|2|17|148|0|2267|0|2|17|93|68|1920|822|2|14|

<!-- page 38 -->

Table 4: Detailed results comparing filtering strategies at the root node on test set GO. See Table 1 for aggregated results. 

lp — number of LPs solved during OBBT lpfilt — number of LPs solved during OBBT’s filtering iter — number of LP iterations during OBBT iterfilt — number of LP iterations of OBBT’s filtering LPs _bobbt_ — number of bounds tightened by OBBT lvb — number of LVBs found by OBBT 

||||greedy|(base)||||greedy+i|filt. off|||||greedy+i|filt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt<br>iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|alkylation|15|3|87|3|9|10|16|0<br>87|0|9|10|14|7|116|34|9|10|
|alkyl|20|0|93|0|13|15|26|0<br>93|0|13|15|19|6|128|39|13|15|
|arki0003|4357|1237|16100|566|350|1228|8968|0<br>20052|0|350|1505|2491|1753|354189|40125|350|2199|
|arki0004|4983|130|24091|223|0|2235|6474|0<br>25368|0|0|2323|3905|1736|67760|54431|0|1598|
|arki0015|2917|626|515010|365|394|1895|3968|0<br>509218|0|394|1894|2459|794|491857|18746|394|1935|
|arki0018|19668|2682|191737|2682|329|15021|39216|0<br>202065|0|329|16808|17053|6997|146956|32702|329|15313|
|arki0019|1547|0|4858|0|0|708|2038|0<br>4817|0|0|716|1020|9|5748|2087|0|718|
|arki0020|3771|1|11474|1|0|1734|5046|0<br>11817|0|0|1731|2523|7|13565|4379|0|1732|
|bayes2<br>10|89|44|638|35|7|62|128|0<br>609|0|7|66|71|40|690|198|7|67|
|bayes2<br>20|79|32|933|18|7|73|128|0<br>1015|0|7|81|75|33|1164|271|7|75|
|bayes2<br>30|94|44|1072|17|7|88|128|0<br>1178|0|7|90|88|46|1219|161|7|87|
|bayes2<br>50|87|24|1627|11|7|75|128|0<br>1644|0|7|76|83|26|1874|180|7|70|
|bearing|23|7|233|2|4|16|34|0<br>240|0|4|19|19|8|328|40|4|16|
|btest14|95|7|2082|6|16|56|166|0<br>2269|0|16|58|99|32|2410|506|16|69|
|camshape100|160|0|483|0|61|98|200|0<br>483|0|61|99|119|34|584|385|61|108|
|camshape200|316|0|973|0|113|171|400|0<br>973|0|113|172|214|68|1337|852|113|184|
|camshape400|626|0|2030|0|218|335|800|0<br>2030|0|218|336|470|186|2738|1762|218|432|
|camshape800|1244|0|4046|0|414|695|1600|0<br>4046|0|414|696|935|381|5269|3440|414|852|
|catmix100|501|0|0|0|0|0|600|0<br>0|0|0|0|400|6|0|0|0|0|
|catmix200|1001|0|0|0|0|0|1200|0<br>0|0|0|0|800|6|0|0|0|0|
|catmix400|2001|0|0|0|0|0|2400|0<br>0|0|0|0|1600|6|0|0|0|0|
|catmix800|4001|0|0|0|0|0|4800|0<br>0|0|0|0|3200|6|0|0|0|0|
|chain100|507|32|15186|0|68|302|800|0<br>18932|0|68|302|382|132|21156|11127|68|302|
|chain200|1010|92|25427|0|155|603|1600|0<br>30929|0|155|603|682|261|42156|22309|155|603|
|chain50|263|22|8439|7|51|154|400|0<br>9836|0|51|154|215|48|20961|9319|51|154|
|chance|9|0|15|0|8|8|10|0<br>15|0|8|8|9|4|29|14|8|8|
|chem|53|6|237|5|13|39|62|0<br>230|0|13|39|46|15|307|111|13|40|
|elec200|20995|262|143948|12073|0|0|41000|0<br>167275|0|0|0|77|82|38811|38811|0|0|
|elec25|438|34|5647|408|0|0|750|0<br>4838|0|0|0|23|29|804|804|0|0|
|elec50|1487|95|20714|3756|0|0|2750|0<br>20525|0|0|0|58|64|2589|2589|0|0|
|etamac|56|3|186|9|8|17|88|0<br>247|0|8|17|41|11|250|134|8|16|
|ex14<br>1<br>1|4|0|30|0|4|4|4|0<br>30|0|4|4|4|4|49|31|4|4|
|ex14<br>1<br>2|10|0|85|0|4|7|10|0<br>85|0|4|7|9|6|150|47|4|7|
|ex14<br>1<br>3|4|0|25|0|2|4|4|0<br>25|0|2|4|4|4|29|8|2|4|
|ex14<br>1<br>5|21|2|42|0|16|1|22|0<br>42|0|16|1|19|8|45|27|16|1|
|ex14<br>1<br>6|14|0|32|0|4|10|14|0<br>32|0|4|10|9|6|48|34|4|9|
|ex14<br>1<br>7|76|23|743|29|2|17|84|0<br>591|0|2|14|64|56|746|421|2|16|
|ex14<br>1<br>8|12|0|41|0|4|9|12|0<br>41|0|4|9|12|8|56|24|4|9|
|ex14<br>1<br>9|2|0|5|0|0|1|6|0<br>6|0|0|2|1|4|5|5|0|1|
|ex14<br>2<br>4|82|0|45|0|6|7|86|0<br>45|0|6|7|81|6|112|62|6|7|
|ex14<br>2<br>7|89|0|47|0|0|4|90|0<br>56|0|0|4|85|3|48|8|0|4|
|ex14<br>2<br>9|23|0|74|0|13|18|28|0<br>74|0|13|18|19|5|102|42|13|18|
|ex2<br>1<br>10|22|0|37|0|21|22|40|0<br>37|0|21|22|22|4|50|12|21|22|
|ex2<br>1<br>1|6|0|5|0|0|1|10|0<br>5|0|0|1|2|3|6|4|0|1|
|ex2<br>1<br>7|26|0|249|0|20|20|40|0<br>244|0|20|20|20|5|253|28|20|20|
|ex2<br>1<br>9|19|0|67|0|10|10|20|0<br>67|0|10|10|20|2|60|0|10|10|
|ex3<br>1<br>1|13|0|35|0|7|3|16|0<br>35|0|7|3|11|3|38|16|7|3|

<!-- page 39 -->

**Table 4** continued 

||||greedy (|base)|||||greedy+i|filt. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|ex3<br>1<br>2|7|0|15|0|7|7|10||0<br>15|0|7|7|7|2|21|4|7|7|
|ex3<br>1<br>4<br>|3<br>|0<br>|5<br>|0<br>|0<br>|1<br>|6<br>||0<br>5<br><br>|0<br>|0<br>|1<br>|1<br>|3<br>|6<br>|4<br>|0<br>|1<br>|
|ex3pb|8|0|52|0|0|2|10||0<br>57|0|0|4|7|5|81|45|0|1|
|ex4<br>1<br>1|2|0|16|0|1|2|2||0<br>16|0|1|2|2|3|20|20|1|2|
|ex4<br>1<br>2|1|0|0|0|0|0|2||0<br>0|0|0|0|0|2|0|0|0|0|
|ex4<br>1<br>3<br><br><br>|2<br>|0<br>|8<br>|0<br>|1<br>|1<br>|2<br>||0<br>8<br><br>|0<br>|1<br>|1<br>|1<br>|2<br>|19<br>|19<br>|1<br>|1<br>|
|ex4<br>1<br>4|2|0|16|0|0|2|2||16|0|0|2|2|4|17|17|0|2|
|ex4<br>1<br>5|3|0|9|0|0|0|4||0<br>9|0|0|0|2|3|9|1|0|0|
|ex4<br>1<br>6<br><br><br>|2<br>|0<br>|11<br>|0<br>|1<br>|1<br>|2<br>||0<br>11<br><br>|0<br>|1<br>|1<br>|1<br>|2<br>|7<br>|7<br>|1<br>|1<br>|
|ex4<br>1<br>7|2|0|20|0|2|2|2||0<br>20|0|2|2|2|2|28|16|2|2|
|ex4<br>1<br>9|2|0|5|0|0|2|2||0<br>5|0|0|2|2|3|4|4|0|2|
|ex5<br>2<br>2<br>~~c~~ase1|5|0|14|0|3|3|6||0<br>14|0|3|3|5|5|26|14|3|4|
|ex5<br>2<br>2<br>~~c~~ase2|5|0|12|0|1|4|6||0<br>12|0|1|4|4|4|23|12|1|4|
|ex5<br>2<br>2<br>~~c~~ase3|5|0|14|0|3|3|6||0<br>14|0|3|3|5|5|26|14|3|5|
|ex5<br>2<br>4|9|0|32|0|0|1|10||0<br>32|0|0|1|5|8|42|28|0|3|
|ex5<br>2<br>5|27|7|159|4|0|7|54||0<br>146|0|0|15|13|19|76|66|0|10|
|ex5<br>3<br>2|13|3|37|2|2|6|16||0<br>35|0|2|6|10|12|37|33|2|6|
|ex5<br>3<br>3|57|10|324|9|1|29|98||0<br>392|0|1|44|51|45|411|335|1|27|
|ex5<br>4<br>2|12|0|46|0|6|7|16||46|0|6|7|10|3|56|16|6|8|
|ex5<br>4<br>3|14|1|60|1|8|6|20||0<br>64|0|8|6|11|7|80|52|8|5|
|ex5<br>4<br>4|24|3|148|5|6|4|36||0<br>131|0|6|6|23|18|222|153|6|9|
|ex6<br>1<br>1|19|4|40|0|4|19|28||0<br>40|0|4|20|20|15|44|25|4|18|
|ex6<br>1<br>2|9|0|11|0|2|7|10||11|0|2|7|8|5|25|11|2|7|
|ex6<br>1<br>4|13|0|65|0|3|10|18||0<br>65|0|3|10|16|2|102|38|3|9|
|ex6<br>2<br>10|90|28|1173|7|9|37|106||0<br>1173|0|9|43|77|58|148963|148213|9|45|
|ex6<br>2<br>11|37|1|179|0|6|19|56||0<br>179|0|6|23|23|18|232|101|6|21|
|ex6<br>2<br>12|42|15|154|0|0|31|60||0<br>154|0|0|31|35|36|163|105|0|27|
|ex6<br>2<br>13|62|13|231|15|0|28|82||0<br>246|0|0|29|31|30|168|133|0|27|
|ex6<br>2<br>5|64|38|491|54|0|45|90||0<br>525|0|0|48|61|55|739|421|0|46|
|ex6<br>2<br>6|27|0|195|0|19|22|36||0<br>118|0|19|23|27|13|176|84|19|27|
|ex6<br>2<br>7|73|11|1054|21|0|31|96||0<br>1042|0|0|30|50|23|852|381|0|27|
|ex6<br>2<br>8|28|0|197|0|20|25|32||0<br>197|0|20|25|30|13|189|66|20|26|
|ex6<br>2<br>9|68|24|660|28|6|33|76||0<br>476|0|6|40|53|42|495|257|6|38|
|ex7<br>2<br>2|10|0|49|0|3|7|12||0<br>49|0|3|7|9|3|73|26|3|7|
|ex7<br>2<br>3|27|5|233|1|4|16|36||0<br>293|0|4|17|22|25|249|161|4|12|
|ex7<br>2<br>4|19|1|169|0|5|11|24||0<br>169|0|5|11|13|9|265|110|5|11|
|ex7<br>3<br>1|19|0|31|0|10|10|22||0<br>32|0|10|10|19|2|32|12|10|10|
|ex7<br>3<br>2|10|0|8|0|7|7|10||0<br>8|0|7|7|11|6|13|7|7|8|
|ex7<br>3<br>3|5|0|4|0|4|4|6||0<br>5|0|4|4|6|7|6|3|4|6|
|ex7<br>3<br>4|37|2|24|1|15|15|40||0<br>24|0|15|15|42|15|39|25|15|20|
|ex7<br>3<br>5|36|3|49|2|4|4|46||0<br>58|0|4|4|36|14|75|31|4|6|
|ex7<br>3<br>6|3|0|3|0|3|3|4||0<br>3|0|3|3|3|4|11|8|3|3|
|ex8<br>1<br>3|15|0|29|0|0|0|16||0<br>29|0|0|0|12|5|29|2|0|0|
|ex8<br>1<br>4|4|0|1|0|0|0|4||0<br>1|0|0|0|4|2|1|0|0|0|
|ex8<br>1<br>5|4|0|0|0|0|0|4||0<br>0|0|0|0|4|2|0|0|0|0|
|ex8<br>1<br>6|10|0|40|0|0|0|10||0<br>40|0|0|0|9|2|19|2|0|0|
|ex8<br>1<br>7|10|0|48|0|2|2|12||57|0|2|2|3|6|89|54|2|2|
|ex8<br>2<br>1b|74|0|246|0|21|26|114||0<br>240|0|21|26|33|8|271|110|21|26|
|ex8<br>2<br>2b|6074|93|30636|93|40|40|15044||0<br>30889|0|40|40|44|15|32262|9112|40|40|
|8<br>2<br>3b|13482|0|37854|0|77|85|31282||37353|0|77|85|86|51|31186|9403|77|85|
|ex<br><br><br>ex8<br>2<br>4b|82|0|193|0|35|38|122||0<br>191|0|35|38|41|9|202|84|35|38|
|ex8<br>2<br>5b|2080|3|17797|3|52|54|5068||0<br>17752|0|52|54|59|15|19166|4765|52|54|
|ex8<br>3<br>11|129|8|261|9|7|40|280||0<br>328|0|7|42|47|44|224|188|7|41|
|ex8<br>3<br>12|98|6|231|6|7|38|210||237|0|7|42|35|38|168|154|7|33|
|ex8<br>3<br>13|149|26|314|20|7|65|290||0<br>372|0|7|80|94|61|391|160|7|70|

<!-- page 40 -->

**Table 4** continued 

||||greedy (|base)||||greedy+i|filt. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp<br>lp|filt<br>iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|ex8<br>3<br>14|183|26|583|25|7|52|330|0<br>536|0|7|64|103|69|389|367|7|47|
|ex8<br>3<br>1<br><br><br>|127<br>|10<br>|237<br>|9<br>|7<br>|38<br>|280<br>|0<br>311<br><br>|0<br>|7<br>|47<br>|65<br>|34<br>|233<br>|130<br>|7<br>|46<br>|
|ex8<br>3<br>5|88|4|233|5|7|33|180|0<br>204|0|7|36|37|37|180|170|7|32|
|ex8<br>3<br>7|123|23|259|30|7|48|214|0<br>253|0|7|48|63|67|241|221|7|44|
|ex8<br>3<br>8|100|4|339|9|7|37|210|0<br>329|0|7|47|44|26|303|176|7|32|
|ex8<br>3<br>9<br><br><br>|70<br>|3<br>|166<br>|1<br>|7<br>|38<br>|136<br>|0<br>162<br><br>|0<br>|7<br>|36<br>|39<br>|40<br>|109<br>|92<br>|7<br>|35<br>|
|ex8<br>4<br>1|22|0|205|0|6|7|42|0<br>240|0|6|7|12|12|364|207|6|8|
|ex8<br>4<br>2|54|25|472|28|1|31|86|0<br>468|0|1|31|45|47|545|519|1|31|
|ex8<br>4<br>4|43|2|327|2|17|22|48|0<br>377|0|17|22|33|9|384|88|17|23|
|ex8<br>4<br>5|25|1|183|0|3|3|30|0<br>183|0|3|3|6|12|382|280|3|4|
|ex8<br>4<br>6|57|3|113|2|1|3|92|0<br>209|0|1|4|24|17|136|134|1|3|
|ex8<br>4<br>7|110|10|5196|4|48|93|184|0<br>6344|0|48|94|110|31|7430|1324|48|100|
|ex8<br>4<br>8<br>~~b~~nd|202|31|5245|8|71|159|274|0<br>4929|0|71|177|202|64|5143|1187|71|167|
|ex8<br>5<br>1|22|4|38|0|3|8|24|0<br>38|0|3|8|20|11|51|28|3|8|
|ex8<br>5<br>2|25|1|72|0|8|8|26|0<br>72|0|8|8|22|5|104|29|8|6|
|ex8<br>5<br>4|15|1|67|1|2|6|18|0<br>67|0|2|6|13|12|69|44|2|6|
|ex8<br>5<br>5|18|2|63|2|3|4|20|0<br>63|0|3|4|15|11|72|32|3|5|
|ex8<br>5<br>6|28|3|17|1|11|13|32|0<br>16|0|11|13|26|9|42|19|11|13|
|ex8<br>6<br>1|160|3|57|7|8|8|228|0<br>59|0|8|8|95|6|238|224|8|8|
|ex9<br>2<br>2|3|0|5|0|2|3|4|0<br>5|0|2|3|3|4|10|5|2|3|
|ex9<br>2<br>4|4|0|16|0|0|0|4|0<br>16|0|0|0|0|4|18|18|0|0|
|ex9<br>2<br>5|4|0|18|0|1|3|4|0<br>18|0|1|3|4|6|21|17|1|3|
|ex9<br>2<br>6|6|0|20|0|0|2|8|0<br>20|0|0|2|2|6|20|20|0|2|
|ex9<br>2<br>7|3|0|11|0|2|3|4|0<br>11|0|2|3|3|3|10|5|2|3|
|glider100|3394|598|3318|199|1|701|4198|0<br>3884|0|1|701|3094|901|4542|2989|1|601|
|glider200<br>|6794<br>|1198<br>|6777<br>|399<br>|1<br>|1401<br>|8398<br>|0<br>7693<br><br>|0<br>|1<br>|1401<br>|6194<br>|1801<br>|9066<br>|5986<br>|1<br>|1201<br>|
|glider400|13594|2398|12991|799|1|2801|16798|0<br>15201|0|1|2801|12394|3601|18776|11980|1|2401|
|glider50|1694|298|1713|99|1|351|2098|0<br>1906|0|1|351|1544|451|2301|1489|1|301|
|gsg<br>0001|100|23|854|52|50|90|120|0<br>1119|0|50|90|92|28|1105|313|50|90|
|hhfair|28|3|35|2|6|10|42|0<br>42|0|6|10|24|12|35|20|6|10|
|himmel11|7|0|11|0|7|7|10|0<br>11|0|7|7|7|2|19|4|7|7|
|himmel16|18|0|91|0|0|0|18|0<br>91|0|0|0|6|8|76|62|0|0|
|house<br>|8<br>|0<br>|9<br>|0<br>|6<br>|8<br>|10<br>|0<br>9<br><br>|0<br>|6<br>|8<br>|8<br>|8<br>|14<br>|5<br>|6<br>|8<br>|
|hs62|9|0|22|0|8|9|12|0<br>31|0|8|9|9|4|40|18|8|9|
|hybriddynamic<br>fixedcc|46|0|70|0|26|27|64|0<br>74|0|26|29|43|7|83|18|26|27|
|i<br>hybriddynamic<br>varcc|107|3|1353|2|37|40|146|0<br>1368|0|37|40|84|21|1795|550|37|40|
|infeas1|2847|31|191666|18|2631|2710|2948|0<br>192980|0|2631|2710|2869|56|108394|12208|2631|2708|
|jbearing100|5001|0|2500|0|0|0|10000|0<br>2500|0|0|0|5000|5|2501|1|0|0|
|jbearing25|1251|0|625|0|0|0|2500|0<br>625|0|0|0|1250|5|626|1|0|0|
|jbearing50|2501|0|1250|0|0|0|5000|0<br>1250|0|0|0|2500|5|1251|1|0|0|
|jbearing75|3751|0|1875|0|0|0|7500|0<br>1875|0|0|0|3750|5|1876|1|0|0|
|kall<br>~~c~~ircles<br>~~c~~6a|25|3|94|2|7|9|32|0<br>110|0|7|13|16|15|68|68|7|14|
|kall<br>~~c~~ircles<br>~~c~~6b|25|3|107|2|7|10|32|0<br>99|0|7|9|18|18|61|61|7|16|
|kall<br>~~c~~ircles<br>~~c~~6c|27|1|98|0|8|11|36|0<br>95|0|8|11|19|15|58|58|8|17|
|kall<br>~~c~~ircles<br>~~c~~7a|25|1|109|1|3|10|36|0<br>126|0|3|10|17|7|188|72|3|12|
|kall<br>~~c~~ircles<br>~~c~~8a|29|3|151|7|9|11|40|0<br>162|0|9|10|22|9|161|75|9|14|
|kall<br>~~c~~irclespolygons<br>~~c~~1p12|28|4|164|4|2|2|30|0<br>173|0|2|2|24|24|168|118|2|2|
|kall<br>~~c~~irclespolygons<br>~~c~~1p13|27|3|163|2|2|2|30|0<br>173|0|2|2|20|21|183|134|2|2|
|kall<br>~~c~~irclespolygons<br>~~c~~1p5a|100|39|700|59|1|1|124|0<br>741|0|1|2|76|71|893|607|1|1|
|kall<br>~~c~~irclesolons<br>~~c~~15b|587|197|5343|244|0|1|694|0<br>6254|0|0|1|449|418|5121|3353|0|1|
|pyg<br>p<br>kall<br>~~c~~irclespolygons<br>~~c~~1p6a|876|307|8928|428|0|1|988|0<br>9905|0|0|1|677|645|7785|5393|0|1|
|kall<br>~~c~~irclesrectangles<br>c1r12|33|4|129|4|2|2|34|0<br>120|0|2|3|23|22|147|111|2|2|
|kall<br>~~c~~irclesrectangles<br>c1r13|31|4|133|3|0|2|34|0<br>157|0|0|3|21|24|186|133|0|0|
|kall<br>~~c~~irclesrectangles<br>c6r1|154|42|1016|51|0|4|168|0<br>1151|0|0|3|119|110|942|707|0|3|
|kall<br>~~c~~irclesrectangles<br>c6r29|313|77|2181|78|0|5|344|0<br>2625|0|0|4|257|228|2316|1712|0|3|

<!-- page 41 -->

**Table 4** continued 

||||greedy (|base)|||||greedy+fi|ilt. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|kall<br>~~c~~irclesrectangles<br>c6r39|512|142|3781|152|0|6|556|0|4353|0|0|2|438|404|4062|2924|0|5|
|kall<br>~~c~~ongruentcircles<br>~~c~~31|11|2|26|2|7|8|16|0|27|0|7|8|8|4|15|12|7|7|
|kall<br>~~c~~ongruentcircles<br>~~c~~32|11|1|39|1|1|2|16|0|40|0|1|5|6|5|44|19|1|4|
|kall<br>~~c~~ongruentcircles<br>~~c~~41|7|0|9|0|3|1|8|0|9|0|3|1|6|6|12|7|3|3|
|kall<br>~~c~~ongruentcircles<br>~~c~~42|14|4|42|2|2|8|20|0|42|0|2|6|11|10|60|33|2|8|
|kall<br>~~c~~ongruentcircles<br>~~c~~51<br><br><br>|19<br>|5<br>|47<br>|5<br>|5<br>|8<br>|24<br>|0<br>|61<br><br>|0<br>|5<br>|7<br>|20<br>|21<br>|88<br>|59<br>|5<br>|14<br>|
|kall<br>~~c~~ongruentcircles<br>~~c~~52|15|4|53|4|3|3|24||58|0|3|4|13|14|68|41|3|8|
|kall<br>~~c~~ongruentcircles<br>~~c~~61|22|5|64|5|6|10|28|0|60|0|6|9|16|14|50|40|6|15|
|kall<br>~~c~~onruentcircles<br>~~c~~62|15|4|73|6|4|2|28||73|0|4|6|15|15|105|62|4|9|
|g<br><br>kall<br>~~c~~ongruentcircles<br>~~c~~63|20|2|86|1|9|9|28|0|80|0|9|9|18|10|88|32|9|13|
|kall<br>~~c~~ongruentcircles<br>~~c~~71|26|5|109|5|0|7|32|0|132|0|0|9|17|12|149|51|0|14|
|kall<br>~~c~~ongruentcircles<br>~~c~~72|21|4|105|8|5|4|32|0|100|0|5|4|17|16|96|54|5|11|
|kall<br>~~d~~iffcircles<br>~~1~~0|29|2|78|3|1|4|38|0|85|0|1|5|9|6|93|55|1|3|
|kall<br>~~d~~iffcircles<br>~~5~~a|17|2|46|2|5|12|24|0|48|0|5|10|13|10|65|42|5|11|
|kall<br>~~d~~iffcircles<br>~~5~~b|18|0|49|0|6|9|24|0|43|0|6|9|10|8|44|36|6|9|
|kall<br>~~d~~iffcircles<br>~~6~~|18|2|35|3|2|4|28|0|45|0|2|6|5|9|41|36|2|4|
|kall<br>~~d~~iffcircles<br>~~7~~|20|3|54|3|2|6|32|0|61|0|2|8|7|11|54|50|2|7|
|kall<br>~~d~~iffcircles<br>~~8~~|21|0|73|0|8|8|30|0|75|0|8|8|11|4|58|45|8|8|
|kall<br>~~d~~iffcircles<br>~~9~~<br>|24<br>|2|67<br>|2|1|3|34|0|66<br>|0|1|4|11|8|82<br>|46<br>|1|6|
|knp3-12|64|30|426|174|0|0|72|0|416|0|0|0|1|7|250|250|0|0|
|knp4-24|187|1|2548|1|0|0|192|0|2548|0|0|0|7|13|827|827|0|0|
|knp5-40|395|1|7223|1|0|0|400|0|7223|0|0|0|116|121|4065|4065|0|0|
|knp5-41|401|6|7873|148|0|0|410|0|8456|0|0|0|38|45|3228|3228|0|0|
|knp5-42|412|1|9755|3|0|0|420|0|9755|0|0|0|25|31|3466|3466|0|0|
|knp5-43|424|0|9888|0|0|0|430|0|9552|0|0|0|21|28|3162|3162|0|0|
|knp5-44<br>|434<br>|0<br>|12542<br>|0<br>|0<br>|0<br>|440<br>|0<br>|12542<br><br>|0<br>|0<br>|0<br>|49<br>|56<br>|4503<br>|4503<br>|0<br>|0<br>|
|launch|85|1|170|2|49|62|140|0|161|0|49|74|69|15|157|81|49|59|
|least|21|3|58|0|0|6|28|0|60|0|0|6|10|12|55|46|0|6|
|like|697|32|661|31|0|1|790|0|1051|0|0|91|667|37|716|92|0|1|
|linear|30|0|75|0|10|16|40|0|75|0|10|16|27|4|71|24|10|16|
|mathopt5<br>~~7~~|2|0|8|0|0|1|2|0|8|0|0|1|1|2|15|15|0|1|
|mathopt5<br>~~8~~|2|0|7|0|0|1|2|0|7|0|0|1|1|2|18|18|0|1|
|maxmin|148|39|709|95|66|10|204|0|653|0|66|8|180|102|1370|957|66|11|
|methanol100|7590|0|199|0|0|0|7594|0|199|0|0|0|7589|5|199|0|0|0|
|methanol50|3966|0|224|0|0|0|3970|0|224|0|0|0|3965|5|190|0|0|0|
|minlphi|18|5|44|1|7|5|20|0|53|0|7|5|18|9|73|33|7|5|
|oaer|4|0|13|0|2|4|4|0|13|0|2|4|3|2|16|10|2|3|
|pindyck|174|26|2862|0|112|124|190|0|2862|0|112|124|174|34|3178|416|112|124|
|pinene50|1226|0|1233|0|0|0|1230|0|1233|0|0|0|1225|3|1233|0|0|0|
|pointpack04|14|0|27|0|2|4|16||36|0|2|4|8|5|29|18|2|3|
|pointpack06|21|3|38|1|1|8|24|0|65|0|1|10|7|10|67|55|1|4|
|pointpack08|25|6|61|3|0|9|32|0|62|0|0|9|8|14|52|52|0|7|
|ointack10|31|13|62|9|0|12|40||61|0|0|13|11|17|85|85|0|9|
|pp<br>pointpack12|40|19|97|16|0|13|48|0|79|0|0|17|15|21|81|81|0|13|
|pointpack14|45|22|107|23|0|19|56|0|116|0|0|17|17|23|93|93|0|16|
|portfol<br>~~b~~uyin|13|1|73|2|7|10|18|0|59|0|7|11|12|10|140|67|7|12|
|powerflow0009r|86|3|315|3|0|2|94||310|0|0|2|38|14|472|329|0|2|
|l<br>powerflow0014r|148|14|1198|6|1|19|206|0|1505|0|1|23|55|42|1658|1278|1|18|
|l<br>fl0030|21|2|1334|3|0||36||136|0|0|6|0|1|158|1154|0||
|powerlowr<br>owerflow0039r|9<br>441|2|1720|1|0|7<br>4|9<br>480||7<br><br>1740|0|0|4|9<br>151|7<br>28|7<br>2191|1760|0|7<br>4|
|pl<br>powerflow0057r|522|36|4962|11|0|40|736|0|5748|0|0|46|142|116|7759|6756|0|37|
|l<br>powerflow0118r|1277|54|17492|21|0|105|1826|0|17656|0|0|114|352|228|27827|23735|0|92|
|powerflow0300r|3101|166|39841|47|0|257|4146|0|41902|0|0|278|1085|463|57435|41895|0|229|
|powerflow2383wpr|23076|280|74025|168|0|538|26676|0|77489|0|0|539|4481|625|79578|65937|0|493|
|l<br>powerflow2736spr|27638|553|70238|283|0|911|31780|0|71843|0|0|920|8540|927|89057|72114|0|855|

<!-- page 42 -->

**Table 4** continued 

||||greedy (|base)|||||greedy+i|filt. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|prob06|3|0|6|0|2|2|4|0|6|0|2|2|2|2|7|6|2|2|
|process|16<br>|1<br>|101<br>|0<br>|8<br>|10<br>|16<br>|0<br>|101<br><br>|0<br>|8<br>|10<br>|15<br>|5<br>|131<br>|45<br>|8<br>|10<br>|
|procsyn<br>|32<br>|0<br>|88<br>|0<br>|1<br>|0<br>|40<br>||92<br><br>|0<br>|1<br>|0<br>|12<br>|7<br>|68<br>|48<br>|1<br>|0<br>|
|prolog|9|0|50|0|4|4|12||52|0|4|4|6|5|86|45|4|4|
|qp3|145|1|258|0|114|131|200|0|254|0|114|129|147|8|251|13|114|133|
|rocket100<br>|1114<br>|108<br>|2782<br>|192<br>|1<br>|104<br>|1800<br>|0<br>|2637<br><br>|0<br>|1<br>|107<br>|1133<br>|640<br>|3272<br>|2507<br>|1<br>|395<br>|
|rocket200|2443|439|4550|205|1|432|3600||4826|0|1|323|2249|1256|6527|5036|1|790|
|rocket400|4748|745|10075|948|1|714|7200|0|9231|0|1|658|4516|2523|12995|10186|1|1586|
|rocket50|560|54|1359|55|1|50|900|0|1381|0|1|50|550|307|1617|1242|1|195|
|shiporig|21|0|19|0|0|0|30|0|17|0|0|0|20|5|17|0|0|0|
|st<br>~~b~~paf1a|14|0|19|0|13|13|20|0|22|0|13|13|14|2|24|4|13|13|
|st<br>~~b~~sj2|5|0|9|0|4|4|6|0|9|0|4|4|5|2|13|4|4|4|
|st<br>~~b~~sj4|7|0|6|0|6|6|12|0|6|0|6|6|6|4|9|5|6|6|
|st<br>~~e~~03|16|2|126|1|8|10|16|0|126|0|8|10|15|5|170|58|8|10|
|st<br>~~e~~04|7|1|83|1|2|5|10|0|83|0|2|5|6|9|120|70|2|5|
|st<br>~~e~~05|8|2|10|0|5|5|8||10|0|5|5|8|6|16|7|5|5|
|st<br>~~e~~07|5|0|17|0|1|3|6|0|17|0|1|3|4|4|25|11|1|2|
|st<br>~~e~~08|4|0|7|0|4|4|4|0|7|0|4|4|4|2|9|1|4|4|
|st<br>~~e~~09|4|0|2|0|4|4|4||2|0|4|4|4|4|4|2|4|4|
|st<br>~~e~~11|4|1|2|0|0|0|4|0|2|0|0|0|4|3|3|1|0|0|
|st<br>~~e~~16|16|0|72|0|9|6|20|0|59|0|9|6|14|6|95|36|9|6|
|st<br>~~e~~19|4|0|17|0|0|0|4|0|17|0|0|0|0|4|17|17|0|0|
|st<br>~~e~~22|4|0|3|0|3|3|4||3|0|3|3|4|2|5|2|3|3|
|st<br>~~e~~24|3|0|2|0|3|3|4|0|4|0|3|3|3|4|5|4|3|3|
|st<br>~~e~~25|8|0|18|0|6|2|8|0|18|0|6|2|7|4|18|8|6|2|
|st<br>~~e~~26|4|1|2|0|2|4|4||2|0|2|4|4|5|2|2|2|4|
|st<br>~~e~~28|7|0|11|0|7|7|10|0|11|0|7|7|7|2|19|4|7|7|
|st<br>~~e~~30|7|0|29|0|2|2|10|0|32|0|2|2|5|4|38|21|2|2|
|st<br>~~e~~33|5|0|14|0|1|3|6|0|14|0|1|3|4|4|27|11|1|3|
|st<br>~~e~~41|17|1|52|0|11|15|24||52|0|11|18|16|10|69|38|11|15|
|st<br>~~f~~p7a|28|0|235|0|20|20|40|0|236|0|20|20|20|5|253|24|20|20|
|st<br>~~f~~p7b|24|0|224|0|20|20|40|0|227|0|20|20|20|5|245|24|20|20|
|st<br>~~f~~p7c<br><br>|28<br>|0<br>|235<br>|0<br>|20<br>|20<br>|40<br>|0<br>|236<br><br>|0<br>|20<br>|20<br>|20<br>|5<br>|242<br>|26<br>|20<br>|20<br>|
|st<br>~~f~~p7d|28|0|235|0|20|20|40||236|0|20|20|20|5|249|24|20|20|
|st<br>~~f~~p7e|26|0|249|0|20|20|40|0|244|0|20|20|20|5|253|28|20|20|
|st<br>~~g~~lmp<br>fp1|4|0|5|0|4|2|4|0|5|0|4|2|4|2|10|4|4|2|
|st<br>~~g~~lmp<br>fp2|3|0|12|0|3|2|4|0|14|0|3|2|3|4|16|6|3|2|
|st<br>~~g~~lmp<br>fp3|4|0|13|0|3|0|4|0|13|0|3|0|4|4|23|13|3|0|
|st<br>~~g~~lmp<br>kk90|3|0|5|0|3|3|4|0|5|0|3|3|3|4|8|4|3|3|
|st<br>~~g~~lmp<br>kk92|4|0|18|0|2|3|4||18|0|2|3|4|2|22|6|2|3|
|st<br>~~g~~lmp<br>kky|3|0|6|0|3|3|4|0|8|0|3|3|3|2|8|4|3|3|
|st<br>~~g~~lmp<br>ss1|3|0|7|0|2|2|4|0|11|0|2|2|2|2|7|5|2|2|
|st<br>lm<br>ss2|3|0|5|0|3|3|4||5|0|3|3|3|2|6|3|3|3|
|~~g~~p<br><br>st<br>~~i~~qpbk1|15|0|99|0|2|6|16|0|99|0|2|6|7|7|71|36|2|7|
|st<br>~~i~~qpbk2|16|0|66|0|2|7|16|0|66|0|2|7|7|5|75|41|2|7|
|st<br>~~j~~cbaf2|16|1|57|1|12|12|20||53|0|12|12|16|6|79|30|12|12|
|p<br>st<br>~~p~~an1|5|0|6|0|1|4|6||6|0|1|4|4|4|12|5|1|4|
|st<br>~~p~~h14|4|0|4|0|4|4|6|0|4|0|4|4|4|2|6|2|4|4|
|st<br>~~p~~h15|7|0|13|0|4|4|8|0|13|0|4|4|6|2|19|5|4|4|
|st<br>h1|7|0|10|0|4|6|12||10|0|4|7|6|4|13|7|4|6|
|~~p~~<br>st<br>~~p~~h20|3|0|7|0|3|2|4|0|7|0|3|2|3|4|19|11|3|2|
|st<br>~~p~~h2|7|0|10|0|4|6|12|0|10|0|4|7|6|3|16|7|4|6|
|st<br>~~p~~h3|5|0|7|0|5|5|8|0|7|0|5|6|5|2|10|3|5|5|
|st<br>~~p~~hex|4|0|4|0|4|2|4||4|0|4|2|4|2|10|6|4|2|
|st<br>~~q~~pc-m0|3|0|3|0|2|0|4|0|3|0|2|0|3|7|3|0|2|1|

<!-- page 43 -->

**Table 4** continued 

||||greedy (|base)|||||greedy+i|filt. off|||||greedy+fi|ilt. aggr.|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobbt_|lvb|
|st<br>~~q~~pc-m1|9|0|33|0|6|6|10||0<br>33|0|6|6|8|2|32|7|6|6|
|st<br>~~q~~pc-m3a|13|0|98|0|1|6|20||0<br>101|0|1|6|10|4|84|26|1|10|
|st<br>~~q~~pc-m3b|17|6|148|36|7|9|20||0<br>128|0|7|9|10|3|160|88|7|9|
|st<br>~~q~~pk1|3|0|4|0|2|0|4||0<br>4|0|2|0|4|8|5|1|2|0|
|st<br>~~q~~pk2|10|1|27|0|0|6|12||0<br>19|0|0|6|6|3|44|13|0|6|
|st<br>~~q~~pk3|21|1|80|0|0|11|22||0<br>88|0|0|11|11|3|115|23|0|11|
|st<br>~~r~~v1|12|0|25|0|10|12|20||0<br>23|0|10|12|12|5|35|12|10|12|
|st<br>~~r~~v2|24|0|130|0|21|21|40||0<br>127|0|21|21|23|4|152|19|21|21|
|st<br>~~r~~v3|28|1|174|0|20|23|40||0<br>174|0|20|23|26|5|226|40|20|23|
|st<br>~~r~~v7|37|0|294|0|29|32|60||0<br>291|0|29|32|35|5|310|24|29|32|
|st<br>~~r~~v8|47|0|637|0|39|43|80||0<br>631|0|39|43|44|6|719|63|39|43|
|st<br>~~r~~v9|58|0|632|0|42|50|100||0<br>641|0|42|50|51|4|663|48|42|49|
|st<br>~~z~~|6|0|10|0|5|4|6||0<br>10|0|5|4|5|2|11|0|5|4|
|supplychainp1<br>020306|15|0|262|0|7|8|18||0<br>262|0|7|8|13|12|358|243|7|12|
|syn05m|4|0|27|0|3|4|6||0<br>27|0|3|4|4|2|44|17|3|4|
|tricp|71|0|108|0|20|20|108||0<br>115|0|20|20|20|7|125|59|20|20|
|wall|16|0|1|0|0|0|16||0<br>1|0|0|0|16|2|1|0|0|0|
|wastewater02m1|13|0|67|0|9|11|20||0<br>74|0|9|12|13|5|54|17|9|12|
|wastewater02m2|15|3|95|0|1|15|20||0<br>91|0|1|16|15|15|148|107|1|15|
|wastewater04m1|18|4|109|0|6|15|24||0<br>94|0|6|16|20|12|116|46|6|18|
|wastewater04m2|23|5|97|2|10|18|24||0<br>95|0|10|18|30|19|195|82|10|20|
|wastewater05m1|26|2|199|0|3|13|48||0<br>169|0|3|15|24|16|239|106|3|16|
|wastewater05m2|43|9|1089|27|6|30|48||0<br>1152|0|6|33|45|42|1507|960|6|37|
|wastewater11m1|75|3|1750|5|58|65|140||0<br>1873|0|58|69|69|12|1483|181|58|67|
|wastewater11m2|89|16|3081|6|6|66|140||0<br>3138|0|6|77|90|90|2125|1264|6|81|
|wastewater12m1|133|3|6463|4|112|117|260||0<br>6684|0|112|126|124|10|6945|577|112|120|
|wastewater12m2|154|21|6559|14|10|131|260||0<br>5345|0|10|129|149|139|5015|2544|10|134|
|wastewater13m1|276|4|12608|2|246|258|540||0<br>14539|0|246|266|265|16|8607|1171|246|262|
|wastewater13m2|282|10|20279|12|13|228|540||0<br>26621|0|13|244|301|253|15320|8019|13|285|
|wastewater14m1|51|3|971|0|30|42|90||0<br>917|0|30|44|44|13|1091|267|30|44|
|wastewater14m2|51|6|3228|7|13|40|90||0<br>2181|0|13|69|52|34|2784|810|13|49|
|wastewater15m1|28|3|381|1|12|22|48||0<br>443|0|12|26|22|12|372|131|12|22|
|wastewater15m2|37|6|1232|7|13|33|48||0<br>1261|0|13|43|38|23|1574|550|13|36|
|waterund01|41|10|495|21|14|18|54||0<br>503|0|14|19|29|21|666|393|14|23|
|waterund08|98|21|2877|37|34|50|124||0<br>2794|0|34|49|59|26|3009|830|34|53|
|waterund11|54|9|904|8|20|27|78||0<br>803|0|20|30|36|21|817|430|20|28|
|waterund14|140|19|3434|25|42|67|160||0<br>3844|0|41|64|83|45|3986|1257|41|68|
|waterund17|78|10|1601|22|25|42|96||0<br>1504|0|25|41|57|34|1812|619|25|47|
|waterund18|62|12|876|12|21|31|78||0<br>884|0|21|32|42|22|976|390|21|34|
|waterund22|128|32|2698|64|32|49|160||0<br>2737|0|32|52|71|33|2091|742|32|51|
|waterund25|103|15|4021|23|34|47|140||0<br>4016|0|34|48|70|26|4886|1163|34|50|
|waterund27|321|91|61193|198|105|148|400||0<br>57524|0|105|144|205|64|49595|5702|105|148|
|waterund28|950|57|923371|48|254|488|1320||0<br>906130|0|255|524|658|194|768548|32680|254|489|
|waterund32|741|94|150635|159|180|360|1160||0<br>151030|0|180|381|567|107|91337|15635|182|377|
|waterund36|334|84|54394|252|101|133|432||0<br>52570|0|101|133|193|53|54552|8883|101|143|
|weapons|182|37|2143|38|0|69|310||0<br>2177|0|0|78|157|57|3017|1032|0|78|

<!-- page 44 -->

Table 5: Detailed results comparing ordering strategies at the root node on test set INT. See Table 1 for aggregated results. 

lp — number of LPs solved during OBBT lpfilt — number of LPs solved during OBBT’s filtering iter — number of LP iterations during OBBT iterfilt — number of LP iterations of OBBT’s filtering LPs _bobbt_ — number of bounds tightened by OBBT lvb — number of LVBs found by OBBT 

||||random|||||||||||min–ma|x|||||greedy (b|ase)|||||||reverse g|reedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfil|it|_bob_|_bt_|lv|b|l|p<br>l|pfi|ilt|iter|iterfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt|_bobb_|_t_|lv|b|lp|lpfilt|iter|iterfi|ilt|_bobbt_<br>lvb|
|4stufen|54|9|1130|1|2||8|2|8|4|9|1|1|1018|7|8|30|54|9|649|3||8|3|1|52|14|1244||9|8<br>30|
|alan|5|0|39||0||5||5||5||0|23|0|5|5|6|0|33|0||5||5|6|0|33||0|5<br>5|
|batch0812<br>~~n~~c|77|14|1310||5|4|0|5|5|7|8|1|3|1535|6|40|55|76|9|1723|1|4|0|5|4|79|20|1430|1|1|40<br>55|
|batch0812|49|4|964||3|3|4|4|3|5|1||3|1050|4|34|43|51|2|672|0|3|4|4|4|49|5|1020||4|34<br>42|
|batchdes|15|3|161||1||9|1|2|1|5||2|146|0|9|12|15|0|104|0||9|1|1|15|3|224||1|9<br>12|
|batch<br>~~n~~c|54|14|2145||4|2|0|3|9|5|7|1|1|2417|3|20|39|56|10|1947|3|2|0|3|6|53|14|2031||3|20<br>38|
|batch|34|1|791||0|1|6|2|4|3|3||2|787|0|16|23|36|0|638|0|1|6|2|7|33|1|1155||0|16<br>23|
|batchs101006m|68|4|2116||2|1|9|2|4|7|4||2|1962|0|19|27|86|1|1710|1|1|9|3|2|71|7|2306||0|19<br>30|
|batchs121208m|96|11|9279||0|2|3|3|9|9|8||9|9415|1|23|41|105|0|7776|0|2|3|3|9|96|14|10556||1|23<br>35|
|batchs151208m|89|12|3306||1|2|3|4|2|9|0|1|0|3030|0|23|46|108|0|3504|0|2|3|4|8|94|19|3724||0|23<br>45|
|batchs201210m|96|14|4703||0|2|3|4|8|9|3|1|3|3934|2|23|51|119|2|4635|0|2|3|4|7|87|14|5128||6|23<br>45|
|bchoco05|80|17|2586|5|0|3|7|7|5|8|0|1|4|2712|39|37|74|84|6|1848|12|3|7|8|0|83|19|3136|5|3|37<br>77|
|bchoco06|143|59|8138|24|5||6|12|0|14|4|6|3|7499|401|6|118|142|42|6622|90||6|11|5|138|59|6667|13|0|6<br>104|
|blend029|33|6|377|1|6||2|1|6|3|8||8|509|17|2|19|36|5|469|4||2|2|2|35|7|520|2|0|2<br>15|
|blend146|93|26|2119|15|0||0|4|5|9|1|2|3|2851|127|0|53|108|13|3729|53||0|5|4|98|27|3508|18|3|0<br>45|
|blend480|130|36|4294|5|6||0|8|3|12|8|3|1|3553|37|0|87|142|26|5335|78||0|8|8|135|34|4444|3|3|0<br>68|
|blend531|104|23|2217|5|6||0|6|5|10|5|2|3|2365|33|0|59|118|15|2311|48||0|5|7|110|29|2843|4|3|0<br>57|
|blend718|86|15|2101|6|1||1|4|9|8|0|1|2|2012|50|1|46|90|6|2087|20||1|4|3|91|21|2355|6|1|1<br>39|
|blend721|95|19|2709|2|0||0|5|7|9|4|2|5|2347|27|0|56|104|17|2903|95||0|5|8|104|31|2794|5|2|0<br>47|
|blend852|129|33|3203|4|2||0|7|1|12|5|3|3|2711|47|0|62|145|14|3981|55||0|7|2|130|29|3204|5|2|0<br>70|
|carton7|40|11|1414|6|4||4|1|2|3|8||9|1740|50|4|15|39|1|1644|2||4|1|6|40|13|1888|6|9|4<br>13|
|carton9|57|18|2317|2|4|1|1|1|8|6|0|2|1|1927|23|11|19|60|7|1945|19|1|1|2|1|62|24|2870|7|1|11<br>18|
|casctanks|431|101|49363|7|5|18|5|34|7|43|9<br>|11|4|42794|74|185|357|452|53|22032|22|18|5|35|2|489|102|53955|6|7|185<br>354|
|cecil<br>~~1~~3|101|11|21454||0|4|3|7|8|10|9|1|5|9790|3|43|79|108|2|3864|2|4|3|7|9|93|15|18557||1|43<br>77|
|chp<br>partload|1487|384|357337|16|9|39|9|98|2|148|8<br>|38|0|338716|208|399|984|1561|297|146966|137|39|9|99|5|1501|408|423902|21|8|399<br>998|
|clay0203h|258|148|9376|13|3||0|22|9|26|2<br>|14|0|12132|88|0|227|264|140|3895|100||0|23|5|268|145|18737|11|2|0<br>223|
|clay0203m|9|0|85||0||0||1||9||0|105|0|0|0|12|0|135|0||0||0|9|1|91||1|0<br>0|
|clay0204h|357|177|23796|11|0||0|31|9|35|3<br>|17|6|19114|186|0|315|357|176|5427|121||0|32|1|353|174|26741|11|7|0<br>312|
|clay0204m|12|0|180||0||0||1|1|4||0|148|0|0|1|15|0|158|0||0||1|9|0|171||0|0<br>1|
|clay0205h|478|317|26540|20|5||0|35|9|49|0<br>|31|7|20862|219|0|397|489|267|16457|162||0|43|0|516|312|41173|14|9|0<br>403|
|clay0205m|18|0|448||0||0||1|1|8||0|381|0|0|1|19|0|394|0||0||3|19|0|600||0|0<br>3|
|clay0303h|426|277|10015|24|6||0|31|3|43|9<br>|28|8|9339|227|0|316|454|249|4629|16||0|33|2|424|264|10831|11|5|0<br>324|
|clay0303m|9|0|134||0||0||0|1|0||0|159|0|0|1|12|0|174|0||0||1|10|0|217||0|0<br>0|
|clay0304h|567|366|12543|12|8||0|42|2|54|8<br>|33|6|12907|176|0|361|589|323|9242|82||0|42|5|566|341|16607|32|0|0<br>443|
|clay0304m|14|0|225||0||0||2|1|4||1|235|0|0|1|16|0|236|0||0||1|12|0|223||0|0<br>1|
|clay0305h|716|460|19102|19|7||0|54|8|71|2<br>|46|4|17464|364|0|536|757|413|15207|269||0|55|8|722|463|18244|33|9|0<br>565|
|clay0305m|18|0|485||0||0||1|1|8||0|406|0|0|0|20|1|288|1||0||0|17|0|522||0|0<br>1|
|crudeoil<br>~~l~~ee1<br>05|90|39|5967|15|9|3|4|4|8|8|6|3|7|5518|82|33|50|91|34|3787|70|3|2|5|0|92|42|6786|10|8|33<br>52|
|crudeoil<br>~~l~~ee1<br>06|113|65|9892|17|5|2|2|5|9|11|5|6|7|9291|204|21|55|117|48|8147|150|2|1|5|9|107|57|11720|14|5|22<br>52|
|crudeoil<br>~~l~~ee1<br>07|121|63|14835|14|1|2|5|7|3|13|2|7|6|12646|206|25|80|135|50|10008|116|2|5|7|2|131|74|15285|18|3|24<br>80|
|crudeoil<br>~~l~~ee1<br>08|163|97|20275|29|7|2|8|8|7|15|4|8|7|20567|235|30|87|176|69|12957|140|2|8|9|5|162|93|21835|26|8|31<br>90|
|crudeoil<br>~~l~~ee1<br>09|181|101|27229|31|8|3|6|9|7|18|1|9|8|26518|291|34|109|192|83|18964|201|3|6|10|4|180|102|30227|20|4|35<br>105|
|crudeoil<br>~~l~~ee1<br>10|194|105|33570|47|2|4|4|10|9|19|3<br>|11|3|31059|456|41|117|195|64|18502|161|4|2|11|5|192|104|32176|33|1|44<br>117|
|crudeoil<br>~~l~~ee2<br>05|148|66|29494|10|1|3|9|8|6|14|8|6|8|27636|159|39|83|158|48|20051|86|3|9|8|6|143|65|30231|11|2|39<br>87|
|crudeoil<br>~~l~~ee2<br>06|200|92|49423<br>|19<br>|5<br>|5|5|11|9|21|1<br>|10|2|51343|191<br>|55|118|212|64|30629|130|5|5|12|0|201|96|52271|24<br>|5<br>|55<br>116|
|crudeoil<br>~~l~~ee2<br>07|239|111|75143|57|7|6|4|13|7|24|1<br>|10|9|81824|458|64|137|246|81|46873|261|6|4|13|9|236|112|81417|45|9|64<br>142|
|crudeoil<br>~~l~~ee2<br>08|284|138|103947|47|3|7|4|17|6|28|0<br>|12|9|102900|336|74|166|304|122|62279|373|7|4|17|2|292|149|106808|54|3|74<br>167|

<!-- page 45 -->

**Table 5** continued 

||||random|||||||||min–ma|x||||||greedy (b|ase)||||||reverse g|reedy||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfil|it|_bob_|_bt_|lvb|l|p|lpfilt|iter<br>|ite|rfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lv|b|lp|lpfilt|iter|iterfilt|_bobbt_<br>lvb|
|crudeoil<br>~~l~~ee2<br>09|318|147|156297|45|2|8|8|199|31|4|142|163736|5|17|88|198|342|11|7<br>99020|303|88|21|0|325|159|163760|703|88<br>190|
|crudeoil<br>~~l~~ee2<br>10|370|185|192113|77|5|9|7|212|36|5|181|184391|10|38|97|221|378|12|3<br>110685|434|97|20|9|366|177|190908|909|97<br>218|
|crudeoil<br>~~l~~ee3<br>05|287|126|24112|29|8|12|0|186|28|3|118|27882|2|79|120|195|289|9|1<br>18775|172|120|18|1|289|118|28354|252|120<br>195|
|crudeoil<br>~~l~~ee3<br>06|384|161|90551|40|1|17|3|253|39|2|169|86420|4|01|173|261|385|12|5<br>61367|385|173|25|6|375|154|92173|340|173<br>258|
|crudeoil<br>~~l~~ee3<br>07|470|180|103216|43|6|22|6|338|46|4|179|103795|4|63|226|325|473|14|6<br>65455|388|226|34|0|472|193|93411|646|226<br>333|
|crudeoil<br>~~l~~ee3<br>08<br><br><br>|549<br>|185<br>|239891<br>|60<br>|2<br>|28<br>|7<br>|384<br>|53<br>|5<br>|187<br>|225806<br>|5<br>|22<br>|287<br>|383<br><br>|556<br>|15<br>|7<br>154527<br><br>|420<br>|287<br>|40<br>|0<br>|543<br>|201<br>|226734<br>|599<br>|287<br>363<br><br>|
|crudeoil<br>~~l~~ee3<br>09|633|229|309283|76|3|34|1|466|63|9|236|300295|5|75|341|463|653|17|199420|465|341|47|2|650|248|307962|1039|341<br>458|
|crudeoil<br>~~l~~ee3<br>10|729|265|418387|93|9|39|7|512|71|5|250|423729|9|49|397|520|743|21|2<br>264413|897|397|55|0|731|272|413710|1175|397<br>524|
|crudeoil<br>~~l~~ee4<br>05|188|62|42158|7|2|7|5|127|18|6|60|40577||89|75|126|194|4|22919|137|75|12|6|185|62|38900|125|75<br>136|
|crudeoil<br>~~l~~ee4<br>06|240|79|83813|20|8|10|0|168|24|4|81|92723|1|99|100|171|247|5|5<br>54350|102|100|17|0|245|83|87453|231|100<br>173|
|crudeoil<br>~~l~~ee4<br>07|296|106|108887|28|4|11|7|203|28|8|99|124704|2|49|117|192|311|8|5<br>74047|180|117|20|4|286|98|116459|279|117<br>199|
|crudeoil<br>~~l~~ee4<br>08|332|123|150556|55||12|6|219|32|8|114|153321|3|30|126|222|351|8|95270|146|126|22|8|330|122|155091|347|126<br>208|
|crudeoil<br>~~l~~ee4<br>09|401|159|209233|51|8|15|0|269|39|8|155|213011|5|63|150|272|417|10|2<br>132726|268|150|26|4|404|162|224760|622|150<br>271|
|crudeoil<br>~~l~~ee4<br>10|408|140|252133|39|4|15|7|286|40|6|150|227715|4|28|157|287|430|10|7<br>157458|330|157|29|5|409|149|235760|501|157<br>281|
|crudeoil<br>~~l~~i01|103|15|3404|2|0|3|6|36|10|0|8|3257||6|36|37|95||6<br>2553|8|36|3|2|98|16|4062|21|36<br>35|
|crudeoil<br>~~l~~i02|31|7|2871||1|1|3|26|3|0|8|2636||2|13|25|32||1550|2|13|2|8|31|9|3064|3|13<br>26|
|crudeoil<br>~~l~~i03|238|69|14974|13|0|2|1|30|24|2|56|14280||76|21|31|254|3|1<br>12160|13|21|3|3|226|85|14994|169|21<br>28|
|crudeoil<br>~~l~~i05|202|35|8888|51|4|1|3|20|21|2|34|8826|2|06|13|20|236|2|2<br>7467|229|13|2|2|189|47|10114|234|13<br>21|
|crudeoil<br>~~l~~i06<br><br>|246<br>|64<br>|13636<br>|7<br>|2<br>|1<br>|4<br>|23<br>|25<br>|0<br>|64<br>|11239<br>||94<br>|14<br>|23<br><br>|255<br>|2<br>|5<br>11183<br><br>|16<br>|14<br>|2<br>|5<br>|233<br>|75<br>|13159<br>|114<br>|14<br>30<br><br>|
|crudeoil<br>~~l~~i11|240|59|16730|7|5|1|9|19|23|7|60|15701||57|19|25|257|2|6<br>14927|16|19|2|1|240|78|16610|176|19<br>21|
|crudeoil<br>~~l~~i21|235|69|35065|333|8|1|7|13|24|9|77|30150||91|17|16|261|3|1<br>31300|362|17|1|1|234|85|32682|1116|17<br>18|
|csched1a|14|1|86||0||3|7|1|5|1|123||0|3|7|16||1<br>104|0|3||7|11|1|109|1|3<br>7|
|csched1|15|2|155||1||1|6|1|4|1|149||1|1|5|15||1<br>130|1|1||4|10|0|181|0|1<br>5|
|csched2a|112|62|4445|3|1|1|0|61|10|7|59|6793||31|10|58|125|2|8<br>6817|12|10|7|0|111|66|6769|45|10<br>62|
|csched2|152|84|1563|7|1||1|64|15|1|79|1577||65|1|59|152|6|4<br>1306|55|1|6|3|162|93|1333|83|1<br>64|
|densitymod|315|0|191478||0|31|5|315|31|5|0|188197||0|315|315|316||184553|0|315|31|5|315|0|186328|0|315<br>315|
|du-opt5|12|0|229||0||4|5|1|4|1|231||1|4|5|17||0<br>240|0|4||5|9|1|232|1|4<br>5|
|du-opt|18|0|224||0||4|4|1|2|0|212||0|4|4|17||0<br>184|0|4||5|11|0|241|0|4<br>5|
|edgecross10-060|44|0|3113||0||0|0|4|2|0|3291||0|0|0|52||0<br>2082|0|0||0|54|0|7045|0|0<br>0|
|edgecross14-039|143|2|16262||2||0|0|12|6|14|11717||23|0|0|161||4<br>7492|10|0||0|151|3|23834|127|0<br>0|
|elf|12|3|209||7||0|6|1|2|1|120||3|0|4|11||2<br>286|5|0||5|11|3|259|8|0<br>5|
|eniplac|69|15|432|2|1||0|18|6|7|11|431||19|0|21|65||2<br>369|5|0|2|3|70|21|405|23|0<br>20|
|enpro48pb|36|0|1174||0|1|0|14|3|7|0|1282||0|10|14|42||1204|0|10|1|4|32|0|1441|0|10<br>14|
|enpro56pb|35|1|2052||1||8|16|3|5|1|2044||1|8|15|39||0<br>1667|0|8|1|7|30|1|2470|0|8<br>18|
|ethanolh|149|46|5997|4|6||5|74|15|7|56|3953||56|5|73|159|3|0<br>2729|28|5|7|3|145|54|6916|49|5<br>61|
|ethanolm|64|16|1130|1|||7|34|7||16|906||10||36|81|1|700|9|7|3|7|66|21|1171|16|7<br>39|
|ex1224|8|0|90||0||4|7||8|0|128||0|4|6|8||0<br>67|0|4||6|8|1|71|0|4<br>6|
|ex1233|71|20|262|4|3|1|6|27|7|0|16|319||32|16|26|75||1<br>191|0|16|2|6|67|22|226|44|16<br>27|
|ex1243|43|5|81||6||0|5|4|2|3|58||5|0|4|42||4<br>85|4|0||5|42|3|70|7|0<br>4|
|ex1244|59|5|260||0||2|14|5|9|3|294||0|2|9|59||200|0|2|1|2|59|5|200|7|2<br>11|
|ex1252a|24|10|250||3||1|12|2|6|6|272||5|1|9|32|1|4<br>209|7|1|1|7|36|22|325|25|1<br>13|
|ex1252|36|22|274|1|8||3|18|3|0|16|326||11|3|16|32|1|7<br>500|20|3|1|6|41|30|471|32|3<br>21|
|ex1263a<br>|21<br>|1<br>|135<br>||1<br>|1<br>|2<br>|14<br>|2<br>|2<br>|2<br>|97<br>||1<br>|12<br>|17<br><br>|22<br>||1<br>112<br><br>|1<br>|12<br>|1<br>|6<br>|22<br>|2<br>|103<br>|1<br>|12<br>16<br><br>|
|ex1263|27|5|353|1|6|1|1|16|2|7|5|323||11|11|14|26||362|1|11|1|5|24|3|291|3|11<br>14|
|ex1264a|21|0|106||0||9|10|2|2|1|86||1|9|9|23||0<br>90|0|9||9|21|1|105|1|9<br>11|
|ex1264|21|0|220||0||8|13|2|2|0|232||0|8|13|24||1<br>198|0|8|1|3|22|1|228|0|8<br>15|
|ex1265a|33|2|282||2|1|2|17|3|2|1|249||1|12|15|40||231|0|12|1|6|33|3|171|3|12<br>16|
|ex1265|32|5|189||4||6|17|3|2|4|182||2|6|16|36||3<br>251|2|6|1|5|30|3|211|4|6<br>14|
|ex1266a|44|3|202||2|2|1|21|4|4|3|175||2|21|21|52||0<br>223|0|21|2|5|42|3|195|2|21<br>22|
|ex1266|44|4|617|1|7|1|9|26|4|2|1|721||7|19|29|55||770|1|19|2|6|41|3|621|8|19<br>26|
|ex4|8|1|205||0||4|5||9|1|155||0|4|5|8||0<br>238|0|4||5|7|1|256|0|4<br>5|
|fac1|22|9|101|1|0||0|10|1|9|10|87||13|0|8|23|1|1<br>70|14|0||8|18|13|75|13|0<br>7|
|fac2|41|14|168|2|4||0|23|4|5|16|172||20|0|31|48|2|1<br>156|25|0|3|7|45|16|172|20|0<br>31|
|fac3|59|17|413|1|4||0|29|6|0|24|388||29|0|36|69|1|7<br>338|16|0|3|6|61|25|371|24|0<br>37|
|feedtray|354|75|14256|3|2|24|1|112|35|9|64|12653||69|241|131|372|5|7<br>8258|71|241|11|5|336|75|22129|35|241<br>109|

<!-- page 46 -->

**Table 5** continued 

|||||random||||||||min–ma|x|||||greedy (b|ase)|||||||reverse gr|eedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lp|filt|iter|iterfi|ilt|_bobbt_|lv|b|lp<br>l|pfilt|iter<br>|iterfilt|_bobbt_<br>|lvb|lp|lpfi|ilt<br>iter|iterfilt|_bobbt_|lv|b|lp|lpfi|ilt|iter|iterfi|ilt|_bobbt_<br>lvb|
|fin2bb|84||i<br>0|7436|i<br>|i<br>0|61|6|1|84|i<br>0|4756|i<br>0|61|61|84|i<br>|i<br>0<br>2975|i<br>0|61|6|1|84|i|i<br>0|3636|i|i<br>0|61<br>61|
|flay02h<br>l|3<br>||0<br>|68<br>||0<br>|2<br>||2<br>|3<br>|0<br>|74<br>|0<br>|2<br>|2<br>|3<br>||0<br>74<br><br>|0<br>|2<br>||2<br>|4<br>||0<br>|82<br>||0<br>|2<br>2<br><br>|
|flay02m|4||0|107||0|2||2|4|0|75|0|2|2|4||0<br>61|0|2||2|4||0|124||0|2<br>2|
|l<br>flay03h|6||0|316||0|3||4|6|0|300|0|3|4|6||0<br>213|0|3||4|6||0|357||0|3<br>4|
|flay03m|6||0|106||0|3||3|6|0|122|0|3|3|6||0<br>72|0|3||3|6||0|168||0|3<br>3|
|flay04h|8||0|277||0|4||1|8|0|254|0|4|1|8||0<br>234|0|4||1|8||0|317||0|4<br>1|
|l<br>flay04m<br>l|8<br>||1<br>|158<br>||0<br>|0<br>||4<br>|8<br>|0<br>|111<br>|0<br>|0<br>|4<br>|8<br>||0<br>80<br><br>|0<br>|0<br>||4<br>|7<br>||0<br>|144<br>||0<br>|0<br>4<br><br>|
|flay05h|10||0|1334|||0||5|10|0|1366|0|0|6|10||1071|0|0||6|10||0|1653||0|0<br>6|
|flay05m<br>l|9<br>||0<br>|184<br>||0<br>|0<br>||5<br>|9<br>|0<br>|193<br>|0<br>|0<br>|5<br>|9<br>||0<br>103<br><br>|0<br>|0<br>||5<br>|9<br>||0<br>|212<br>||0<br>|0<br>5<br><br>|
|flay06h<br>l|12<br>||0<br>|2070<br>||0<br>|0<br>||5<br>|12<br>|0<br>|2064<br>|0<br>|0<br>|5<br>|12<br>||0<br>1776<br><br>|0<br>|0<br>||5<br>|12<br>||0<br>|2609<br>||0<br>|0<br>5<br><br>|
|flay06m|12||1|310||1|0||4|12|0|251|0|0|5|12||253|0|0||2|11||0|394||0|0<br>5|
|fo7<br>~~2~~|21||1|142||1|0||1|24|1|121|1|0|1|27||4<br>101|4|0||1|19||2|118||3|0<br>1|
|fo7<br>~~a~~r2<br>~~1~~|18||1|145||1|0|1|4|19|1|129|1|0|14|20||0<br>98|0|0|1|4|16||1|151||1|0<br>14|
|fo7<br>~~a~~r25<br>~~1~~|16||0|177||0|0||4|18|0|109|0|0|4|19||0<br>149|0|0||4|14||0|149||0|0<br>4|
|fo7<br>~~a~~r3<br>~~1~~|15||0|92||0|0||1|17|0|100|0|0|1|19||0<br>103|0|0||1|15||2|107||1|0<br>1|
|fo7<br>~~a~~r4<br>~~1~~|14||0|108||0|0||5|19|1|100|0|0|5|17||0<br>94|0|0||5|15||2|128||0|0<br>5|
|fo7<br>~~a~~r5<br>~~1~~|19||1|159||0|0||6|23|0|171|0|0|6|23||1<br>107|0|0||6|18||2|176||0|0<br>7|
|fo7|17||1|317||2|0||1|18|0|263|0|0|1|20||1<br>183|2|0||1|16||1|220||4|0<br>1|
|fo8<br>~~a~~r2<br>~~1~~|19||0|108||0|0|1|6|22|0|126|0|0|16|22||0<br>99|0|0|1|6|17||0|177||0|0<br>16|
|fo8<br>~~a~~r25<br>~~1~~|22||0|119||0|0||7|24|0|164|0|0|7|25||0<br>123|0|0||7|22||0|215||0|0<br>7|
|fo8<br>~~a~~r3<br>~~1~~|17||0|136||0|0||4|19|0|164|0|0|4|18||0<br>106|0|0||4|16||0|198||0|0<br>4|
|fo8<br>~~a~~r4<br>~~1~~|20||5|100||0|0||8|22|5|128|0|0|8|18||0<br>114|0|0||7|21||3|211||0|0<br>8|
|fo8<br>~~a~~r5<br>~~1~~|21||2|180||0|0||6|24|1|163|0|0|6|25||2<br>122|0|0||6|19||0|186||0|0<br>6|
|fo8|22||0|346||0|0||1|23|0|325|0|0|1|26||0<br>240|0|0||1|21||0|331||0|0<br>1|
|fo9<br>~~a~~r2<br>~~1~~|22||0|115||0|0|1|8|24|0|119|0|0|18|25||0<br>58|0|0|1|8|19||0|151||0|0<br>18|
|fo9<br>~~a~~r25<br>~~1~~<br><br><br>|23<br>||0<br>|115<br>||0<br>|0<br>||7<br>|23<br>|0<br>|127<br>|0<br>|0<br>|7<br>|24<br>||0<br>104<br><br>|0<br>|0<br>||7<br>|21<br>||0<br>|208<br>||0<br>|0<br>7<br><br>|
|fo9<br>~~a~~r3<br>~~1~~|18||0|251||0|0||4|23|0|186|0|0|4|25||0<br>160|0|0||4|19||0|225||0|0<br>4|
|fo9<br>~~a~~r4<br>~~1~~|24||1|243||0|0||7|24|0|200|0|0|7|24||1<br>178|0|0||7|21||3|260||1|0<br>7|
|fo9<br>~~a~~r5<br>~~1~~|23||1|222||0|0||8|28|1|205|1|0|8|30||2<br>153|0|0||8|24||5|279||3|0<br>8|
|fo9|19||0|256||0|0||0|24|5|311|4|0|0|31||0<br>266|0|0||0|18||1|365||1|0<br>0|
|fuel|10||2|231||0|4||9|10|1|263|0|4|9|11||1<br>192|1|4||8|11||3|276||3|4<br>9|
|f|120||15|10377|||80||4|119|22|8657|8|80|84|123|1|5363|5|80||3|116|1|5|8858||6|80<br>84|
|uzzy<br>gams01|216||25|271251|2|3|118|14|3|212|27|233527|24|118<br>|38|236||8<br>120856|13|118|14|1|216|2|7|296185|2|2|118<br>142|
|gasprod<br>sarawak01|37||9|547||2|6|3|2|39|11|635|2|6|34|37|1|1<br>511|4|6|3|2|37|1|3|657||8|6<br>34|
|gasprod<br>sarawak16|566|1|93|52080|9|1|113|47|9|565<br>|166|40639|58|113<br>|486|572|14|9<br>30238|70|113|49|4|564|21|3|48142|8|8|113<br>494|
|gasprod<br>sarawak81|2846|11|23|607509|62|0|337|243|2|2882<br>1|026|428958|523|337<br>2|420|2899|81|3<br>265274|608|337|244|3|2819|122|7|453014|54|3|337<br>2393|
|gastrans|57||5|616||3|35|3|4|56|5|774|3|35|34|59||2<br>589|0|35|3|2|55||6|760||4|35<br>32|
|gear2|7||4|46||3|0||4|7|2|57|1|0|4|7||4<br>44|3|0||4|7||1|73||0|0<br>4|
|gear3|6||1|22||0|1||5|7|2|20|0|1|5|6||2<br>17|0|1||5|8||1|37||0|1<br>5|
|gear4|6||2|48||1|2||2|6|1|46|1|2|2|6||2<br>30|1|2||2|6||1|48||0|2<br>2|
|gear|6||1|22||0|1||5|7|2|20|0|1|5|6||2<br>17|0|1||5|8||1|37||0|1<br>5|
|genpooling<br>~~l~~ee1|27||6|115|1|0|0||6|26|6|164|8|0|5|26||6<br>130|7|0||3|26||6|149|2|2|0<br>4|
|enoolin<br>~~l~~ee2|32||9|109|2|1|0||8|31|4|126|5|0|8|29||3<br>88|4|0||9|30||9|140|2|5|0<br>10|
|gpg<br><br>genpooling<br>~~m~~eyer04|31||5|1824|4|3|0||5|31|5|1224|28|0|10|34||1<br>1231|11|0||7|33||7|1402|4|5|0<br>7|
|genpooling<br>~~m~~eyer10|128||19|3150|4|9|0|3|9|131|16|3481|41|0|36|135||5<br>6396|19|0|4|9|128|1|5|3970|2|9|0<br>53|
|genpooling<br>~~m~~eyer15|252||43|4446|11|3|0|9|9|268|45|4378|118|0|96|270|2|6<br>4818|92|0|10|6|260|4|8|4301|11|0|0<br>113|
|ghg<br>1veh|55||16|656|1|2|3|2|1|56|14|568|9|3|19|52|1|4<br>457|7|3|1|9|54|2|0|795|1|5|3<br>20|
|ghg<br>2veh|117||43|3685|3|2|27|5|8|118|44|3380|29|27|58|113|4|4<br>1918|21|27|5|9|123|4|0|4627|2|7|27<br>60|
|h<br>3h|196||4|10064|4||46|1|4|192|73|7425|80|46<br>|08|191|6|4903|45|46|1|7|199|7|2|11585||1|46<br>111|
|gg<br>ve<br>gkocis|4||0|19||0|2||3|4|0|12|0|2|3|4||0<br>19|0|2||3|4||0|26||0|2<br>3|
|heatexch<br>gen1|115||55|636|6|4|0|6|0|115|49|713|83|0|56|115|3|2<br>610|42|0|5|8|110|4|7|892|9|4|0<br>59|
|heatexch<br>spec1|95||47|450|5|9|1|3|0|97|45|379|61|1|27|94|3|1<br>373|40|1|2|1|93|5|0|372|5|3|1<br>26|
|heatexch<br>spec2|87||35|745|4|8|10|4|0|84|30|847|52|10|44|84|1|6<br>458|26|10|3|9|69|2|5|608|4|2|10<br>45|
|heatexch<br>spec3<br><br>|424<br>|1<br>|39<br>|2560<br>|22<br>|1<br>|0<br>|8<br>|6<br>|373<br><br>|134<br>|2156<br>|202<br>|0<br><br>|101<br>|442<br>|8<br>|6<br>1643<br><br>|210<br>|0<br>|8<br>|9<br>|408<br>|17<br>|7<br>|2268<br>|29<br>|4<br>|0<br>93<br><br>|
|heatexch<br>trigen|103||39|1232|3|3|16||7|96|36|1249|36|16|56|112|3|1<br>944|24|16|5|9|92|3|9|1163|3|2|16<br>59|

<!-- page 47 -->

**Table 5** continued 

||||random|||||||||||min–max|||||||greedy (b|ase)||||||reverse g|reedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfil|it|_bob_|_bt_|lv|b|l|p<br>l|pfi|ilt|iter<br>i|te|rfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lv|b|lp|lpfi|ilt<br>iter|iterfi|ilt|_bobbt_<br>lvb|
|hybriddynamic<br>~~v~~ar|37|i<br>1|849|i<br>|i<br>1|2|2|2|5|4|0|i|i<br>1|428||i<br>0|22|25|52|i<br>|i<br>1<br>381|i<br>1|22|2|5|35|i<br>|i<br>5<br>948|i|i<br>7|22<br>25|
|hydroenergy1<br>|133<br>|58<br>|1756<br>|5<br>|5<br>|1<br>|3<br>|7<br>|8<br>|13<br>|2<br>|5<br>|7<br>|1579<br>||47<br>|13<br>|80<br><br>|154<br>|1<br>|3<br>1271<br><br>|14<br>|13<br>|7<br>|8<br>|135<br>|5<br>|0<br>1873<br><br>|5<br>|2<br>|13<br>73<br><br>|
|hydroenergy2|229|82|3240|4|1|1|3|11|4|22|3|8|4|2931||49|13|115|284|3|3<br>2135|23|13|10|8|237|8|1<br>3490|5|3|13<br>111|
|hydroenergy3|436|198|8333|13|2|1|3|27|0|42|9<br>|19|5|8446||85|13|285|480|8|9<br>5007|57|13|27|4|472|19|5<br>8871|13|4|13<br>279|
|jit1|8|0|84||0||6||6||8||0|56||0|6|6|8||0<br>67|0|6||6|8||0<br>43||0|6<br>6|
|kport20<br>|152<br>|44<br>|679<br>|3<br>|1<br>||8<br>|3<br>|1<br>|14<br>|8<br>|4<br>|5<br>|669<br>||41<br>|8<br>|33<br><br>|172<br>|2<br>|7<br>718<br><br>|42<br>|8<br>|3<br>|2<br>|142<br>|4<br>|5<br>733<br><br>|3<br>|5<br>|8<br>33<br><br>|
|kport40|284|102|5042|11|||0|9|3|28|7|9|6|4274|1|01|0|94|310|4|3692|34|0|9|4|282|9|4<br>4271|8|1|0<br>99|
|lip|8|0|81||0||8||7||8||0|71||0|8|7|8||0<br>103|0|8||7|8||0<br>92||0|8<br>7|
|m3|10|1|37||||0||2||||0|21||0|0|2|9||27|0|0||2|9||0<br>56||0|0<br>2|
|m6|14|0|177||0||0||3|1|7||0|169||0|0|3|18||1<br>103|1|0||3|17||3<br>184||2|0<br>3|
|m7<br>~~a~~r2<br>1|18|1|113||1||0||4|1|8||1|83||0|0|4|14||1<br>84|0|0||4|15||0<br>93||0|0<br>4|
|m7<br>~~a~~r25<br>1|16|3|110||1||0||3|1|8||1|121||0|0|3|18||1<br>99|0|0||3|18||2<br>138||0|0<br>3|
|m7<br>~~a~~r3<br>1|22|4|150||0||0||6|2|3||2|127||1|0|6|22||2<br>124|0|0||6|21||6<br>211||0|0<br>6|
|m7<br>~~a~~r4<br>1|20|4|216||0||0||7|1|9||3|206||0|0|7|19||1<br>153|1|0||7|20||7<br>224||2|0<br>7|
|m7<br>~~a~~r5<br>1|25|4|193||0||0||5|2|3||4|215||2|0|5|23||3<br>124|0|0||6|25||7<br>292||2|0<br>5|
|m7|18<br>|0<br>|131<br>||0<br>||0<br>||1<br>|1<br>|7<br>||0<br>|129<br>||0<br>|0<br>|1<br><br>|16<br>||0<br>139<br><br>|0<br>|0<br>||1<br>|16<br>||0<br>142<br><br>||0<br>|0<br>1<br><br>|
|meanvarxsc|9|2|44||0||0||7||8||0|61||0|0|7|10||46|0|0||8|9||0<br>66||0|0<br>8|
|milinfract|416|0|4394||0||0||1|43|1||0|4401||0|0|1|494||0<br>3759|0|0||1|393||0<br>4504||0|0<br>1|
|minlphix|24|3|68||4||6||9|2|3||3|62||4|6|9|23||4<br>36|5|6||8|24||3<br>88||1|6<br>10|
|multiplants<br>mtg1c|49|15|16991|1|4|1|9|2|4|5|3|1|6|13501||6|19|21|48||8<br>13566|3|19|2|7|51|1|5<br>17934|1|1|19<br>20|
|multiplants<br>mtg5|65|10|2671||5|3|3|4|9|6|5||8|2216||2|33|48|70||5<br>1654|6|33|4|4|68|1|3<br>3281|1|4|33<br>51|
|multiplants<br>stg1b|151|73|33250|17|1||8|3|6|13|0|4|9|35611|1|62|8|30|215|7|0<br>32291|109|8|3|7|155|7|1<br>35078|9|0|8<br>19|
|multiplants<br>stg1c<br><br>|91<br>|29<br>|29701<br>|4<br>|1<br>||0<br>|1<br>|5<br>|8<br>|8<br>|2<br>|9<br>|39740<br>||85<br>|0<br>|16<br><br>|126<br>|1<br>|9<br>10159<br><br>|29<br>|33<br>|4<br>|1<br>|128<br>|6<br>|4<br>21437<br><br>|10<br>|1<br>|0<br>14<br><br>|
|multiplants<br>stg6|147|87|80288|19|5||9|2|9|14|3|4|4|50059|2|33|8|40|217|4|48181|113|9|8|7|188|9|1<br>75262|25|1|9<br>35|
|ndcc12|613|33|28770|1|9|9|7|31|7|60|1|2|7|22051||6|97|331|836||5<br>19748|4|97|31|9|612|3|6<br>15637|2|5|97<br>325|
|ndcc12persp|130|1|2818||0||4|7|3|12|9||2|1962||0|4|77|134||0<br>2002|0|4|7|6|129||0<br>2701||0|4<br>68|
|ndcc13|624|21|32094||8|21|0|40|8|60|7|1|3|23716||3|210|403|837||1<br>20898|0|210|40|5|604|1|1<br>14640||5|210<br>403|
|ndcc13persp|127|0|1901||0|7|2|9|0|12|7||0|1667||0|72|84|129||0<br>2067|0|72|8|6|126||1<br>1732||1|72<br>86|
|ndcc14|844|38|62684|1|7|8|2|44|6|84|1|4|1|44662||18|82|457|1138||4<br>37164|4|82|46|2|826|2|3<br>26092||3|82<br>427|
|ndcc14persp<br>|159<br>|4<br>|4083<br>||1<br>||2<br>|9<br>|6<br>|15<br>|7<br>||4<br>|3092<br>||1<br>|2<br>|88<br><br>|160<br>||1<br>3123<br><br>|1<br>|2<br>|8<br>|8<br>|160<br>||2<br>4411<br><br>||1<br>|2<br>85<br><br>|
|ndcc15|643|16|64087||6|8|7|35|4|64|8|1|5|46671||9|87|381|880||46475|0|87|36|1|639||6<br>27119||4|87<br>328|
|ndcc16|1047|39|83759|1|3|6|0|53|2|105|0|4|9|51773||16|60|543|1430||1<br>51437|1|60|53|5|1039|2|2<br>34194||8|60<br>460|
|ndcc16persp|177|3|4952||0||0|7|0|17|5||4|4168||0|0|64|177||0<br>4552|0|0|5|8|176||0<br>5348||0|0<br>58|
|netmod<br>~~d~~ol1<br><br>|8<br>|1<br>|22<br>||1<br>||0<br>||2<br>||7<br>||0<br>|19<br>||0<br>|0<br>|2<br><br>|10<br>||2<br>18<br><br>|0<br>|0<br>||4<br>|6<br>||0<br>22<br><br>||0<br>|0<br>4<br><br>|
|netmod<br>~~d~~ol2|10|4|5288||||0||1||9||3|3856||4|0|1|10||3547|5|0||2|8||0<br>9094||0|0<br>3|
|netmod<br>~~k~~ar1|6|1|13||1||0||2||6||1|12||1|0|2|8||2<br>14|2|0||1|5||1<br>13||1|0<br>2|
|netmod<br>~~k~~ar2<br><br><br>|6<br>|1<br>|13<br>||1<br>||0<br>||2<br>||6<br>||1<br>|12<br>||1<br>|0<br>|2<br><br>|8<br>||2<br>14<br><br>|2<br>|0<br>||1<br>|5<br>||1<br>13<br><br>||1<br>|0<br>2<br><br>|
|no7<br>ar2<br>~~1~~|19|0|130||0||0|1|4|2|4||0|139||0|0|14|20||0<br>113|0|0|1|4|16||0<br>170||0|0<br>14|
|no7<br>ar25<br>1|16|0|178||0||0||4|1|9||0|143||0|0|4|19||0<br>114|0|0||4|18||0<br>205||0|0<br>4|
|no7<br>ar3<br>~~1~~|19|1|158||0||0||1|2|1||0|176||0|0|1|27||0<br>137|0|0||1|18||2<br>200||3|0<br>1|
|no7<br>ar4<br>~~1~~|18|2|196||0||0||6|2|0||2|162||0|0|6|23||0<br>144|0|0||6|18||3<br>171||0|0<br>6|
|no7<br>ar5<br>~~1~~|24|3|211||2||0||6|2|7||0|250||0|0|6|22||2<br>188|0|0||7|22||3<br>281||0|0<br>6|
|nous1|50|22|300|2|1||6|3|2|5|0|1|7|352||12|6|33|54|1|0<br>285|13|6|3|4|51|2|4<br>304|2|3|6<br>33|
|nous2<br>|60<br>|29<br>|387<br>|2<br>|6<br>||7<br>|3<br>|7<br>|5<br>|5<br>|2<br>|6<br>|344<br>||19<br>|7<br>|41<br><br>|61<br>|1<br>|9<br>381<br><br>|20<br>|7<br>|3<br>|7<br>|55<br>|2<br>|5<br>391<br><br>|2<br>|0<br>|7<br>34<br><br>|
|nuclear104|2228|40|2142|1|7||0|2|9|223|2|4|0|2303||17|0|29|2234|3|1764|16|0|2|9|2227|4|0<br>2680|1|7|0<br>29|
|nuclear14a|593|195|370944<br>|8546|6|1|0|37|6|59|2<br>|18|7|239133<br>7|94|91|10|383|618|16|2<br>202427|89805|10|37|3|565|17|5<br>201612|5360|6|10<br>376|
|nuclear14b|610|113|140665|305||20|3|37|5|61||11|2|78886|20|44|20|365|613|9|66415|4155|203|36|8|605|11|3<br>107550|324|8|203<br>377|
|nuclear14|417|0|657||0||0||0|41|7||0|611||0|0|0|417||0<br>325|0|0||0|416||1<br>861||1|0<br>0|
|nuclear25a|574|185|85266<br>|1105|4||7|37|4|57|8<br>|18|1|65180<br>1|26|29|7|377|597|14|8<br>237521<br>|137860|7|37|2|569|18|7<br>219967|13874|7|7<br>371|
|l25b|759|174|166037|793||21|5|4|7|76||17|5|113147|62|49|21|411|763|15|104529|2182|215|40|9|769|19|0<br>167498|964|4|215<br>421|
|nucear<br>nuclear25|433|1|651||1||0||0|43|3||1|682||1|0|0|435||386|1|0||0|432||1<br>790||1|0<br>0|
|nuclear49a|1256|401|324252<br>|6021|4||8|79|4|124|2<br>|38|8|225194<br>6|27|99|8|787|1390|36|1<br>94723|36372|8|80|9|1217|39|5<br>266001|4185|6|8<br>783|
|nuclear49b|1664|390|971746<br>|2754|7|45|8|93|9|166|2<br>|39|2|618448<br>4|56|59|458|919|1665|31|1<br>295948|9365|458|91|6|1658|39|0<br>767076|5010|6|458<br>913|
|nuclear49|949|11|2241||6||0||8|94|7|1|0|1489||5|0|7|951|1|0<br>673|5|0||7|948|1|1<br>2576||6|0<br>7|
|nuclearva|189|2|220||2||0||0|18|8||2|259||2|0|0|189||2<br>132|2|0||0|188||2<br>260||2|0<br>0|

<!-- page 48 -->

**Table 5** continued 

||||random|||||||||min–max||||||greedy (b|ase)|||||||reverse gr|eedy||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfi|ilt|_bobb_|_t_|lv|b|lp<br>|lpfi|ilt<br>iter<br>i|terfilt<br>_bo_|_bbt_|lvb|lp|lpfi|ilt<br>iter|iterfil|it|_bobbt_|lv|b|lp|lpfi|ilt<br>iter|iterfi|ilt|_bob_|_bt_<br>lvb|
|nuclearvb|188|i<br>1|168|i<br>|i<br>1||0||0|187|i|i<br><br>1<br>199|i<br>1|0|0|188|i<br>|i<br>1<br>121|i<br>|i<br>1|0||0|187|i|i<br>1<br>248|i|i<br>1||0<br>0|
|nuclearvc<br>|188<br>|1<br>|168<br>||1<br>||0<br>||0<br>|187<br>||1<br>197<br><br>|1<br>|0<br>|0<br><br>|188<br>||1<br>121<br><br>||1<br>|0<br>||0<br>|187<br>||1<br>248<br><br>||1<br>||0<br>0<br><br>|
|nuclearvd|188|2|148||3||0||0|187||1<br>264|1|0|0|188||1<br>135|||0||0|188||2<br>262||2||0<br>0|
|nuclearve|188|2|148||3||0||0|187||1<br>264|1|0|0|188||1<br>135||1|0||0|188||2<br>262||2||0<br>0|
|nuclearvf|188|2|148||3||0||0|187||1<br>264|1|0|0|188||1<br>135||1|0||0|188||2<br>262||2||0<br>0|
|nvs01|14|1|138||0||3||5|12||0<br>161|0|3|5|11||1<br>110|||3||5|13||4<br>207||4||3<br>6|
|nvs02|5|0|21||0||0||0|5||0<br>28|0|0|0|5||0<br>21||0|0||0|7||1<br>54||3||0<br>0|
|nvs05|23|2|136||1||2||6|24||3<br>149|2|2|7|25||1<br>111||0|2||7|27||6<br>125||5||2<br>7|
|nvs06<br>|8<br>|1<br>|29<br>||1<br>||5<br>||7<br>|9<br>||1<br>30<br><br>|0<br>|5<br>|7<br><br>|9<br>||0<br>27<br><br>||0<br>|5<br>||7<br>|8<br>||1<br>27<br><br>||0<br>||5<br>7<br><br>|
|nvs08<br>|4<br>|0<br>|48<br>||0<br>||1<br>||1<br>|5<br>||0<br>19<br><br>|0<br>|1<br>|1<br><br>|5<br>||0<br>36<br><br>|||1<br>||1<br>|4<br>||0<br>31<br><br>||0<br>||1<br>1<br><br>|
|nvs10<br>nvs11|4<br>6|0<br>0|10<br>41||0<br>0||4<br>6||4<br>6|4<br>6||0<br>7<br>0<br>49|0<br>0||4<br><br>6|4<br>6||5<br>0<br>36|||4<br>6||4<br>6|4<br>6||0<br>7<br>0<br>41||0<br>0||4<br>4<br>6<br>6|
|nvs12|8|0|51||0||8||8|8||0<br>49|0|8|8|8||0<br>51||0|8||8|8||0<br>63||0||8<br>8|
|nvs13|9|0|72||0||8||8|9||0<br>65|0|8|8|10||0<br>53||0|8||8|8||0<br>69||0||8<br>8|
|nvs15|4|0|20||0||2||2|4||0<br>18|0|2|2|4||0<br>20||0|2||2|4||0<br>22||0||2<br>2|
|nvs16|10|2|53||2||1||1|12||2<br>49|2|0|0|13||4<br>42|||0||0|12||4<br>45||5||0<br>0|
|nvs17|11|0|102||0|1|1|1|1|11||0<br>117|0|11|11|14||0<br>112||0|11|1|1|11||0<br>132||0|1|1<br>11|
|nvs18|10|0|96||0|1|0|1|0|10||0<br>82|0|10|10|12||0<br>90||0|10|1|0|10||0<br>108||0|1|0<br>10|
|nvs19|13|0|189||0|1|2|1|2|13||0<br>193|0|12|12|16||0<br>176||0|12|1|2|12||0<br>200||0|1|2<br>12|
|nvs20|40|2|1977||2|3|3|3|3|37||2<br>2076|2|33|33|43||0<br>1660||0|33|3|3|37||3<br>1780||3|3|3<br>33|
|nvs21|5|1|5||0||0||2|5||1<br>5|0|0|2|5||0<br>5||0|0||2|6||2<br>5||0||0<br>2|
|nvs23|15|0|238||0|1|3|1|3|15||0<br>227|0|13|13|17||0<br>249||0|13|1|3|14||0<br>260||0|1|3<br>13|
|nvs24|17|0|301||0|1|2|1|2|17||0<br>330|0|12|12|20||0<br>349|||12|1|2|16||0<br>322||0||2<br>12|
|o7<br>2|21|1|108||1||0||0|22||0<br>129|0|0|0|23||0<br>118||0|0||0|18||2<br>143||1||0<br>0|
|o7<br>ar2<br>~~1~~|17|0|208||0||0|1|4|22||0<br>319|0|0|14|20||0<br>173||0|0|1|4|15||0<br>289||0||0<br>14|
|o7<br>ar25<br>~~1~~|19|1|133||0||0||4|20||0<br>198|0|0|4|26||0<br>143|||0||4|25||0<br>261||0||0<br>4|
|o7<br>ar3<br>~~1~~<br><br><br>|21<br>|1<br>|205<br>||1<br>||0<br>||1<br>|19<br>||0<br>198<br><br>|0<br>|0<br>|1<br><br>|27<br>||0<br>145<br><br>||0<br>|0<br>||1<br>|18<br>||0<br>174<br><br>||0<br>||0<br>1<br><br>|
|o7<br>ar4<br>~~1~~|18|2|190||0||0||6|22||4<br>186|1||4|23||0<br>182|||0||6|18||3<br>168||0||0<br>6|
|o7<br>ar5<br>~~1~~|23|4|225||0||0||6|25||1<br>210|2||6|25||2<br>117|||0||6|21||3<br>215||2||0<br>6|
|o7|16|0|105||0||0||0|16||0<br>111|0|0|0|21||0<br>83||0|0||0|16||0<br>137||0||0<br>0|
|o8<br>ar4<br>~~1~~|21|3|251||0||0||8|24||3<br>266|0|0|8|22||1<br>232||0|0||8|21||6<br>247||0||0<br>8|
|o9<br>ar4<br>~~1~~|25|2|222||0||0||7|28||4<br>318|0|0|7|27||0<br>211||0|0||6|27||4<br>275||0||0<br>7|
|oil2|1078|1|67858||1|83|9|107|3|1082||1<br>47390|1<br>8|39|1073|1081||0<br>10787|||839|107|3|1083||1<br>16682||1|8|9<br>1073|
|oil|1360|126|63281|6|3|86|3|63|9|1367|13|4<br>34025|46<br>8|63|610|1370|10|4<br>11555|5|2|863|61|6|1366|13|8<br>22809|5|5|86|3<br>748|
|ortez|51|16|1535|3|9||8|3|4|49|1|2<br>1223|35|8|34|51|1|2<br>922|2|1|8|3|2|51|1|8<br>1519|4|9||8<br>33|
|oolin<br>~~e~~a1|125|52|6299|3|2|2|8|6|6|123|5|2<br>6882|45|2|63|128|5|7<br>5547|3||28|6|7|126|4|9<br>7939|4|6||8<br>55|
|pg<br>p<br>pooling<br>~~e~~pa2|183|72|8491|7|6|3|2|9|0|190|8|9<br>9670|123|32|91|201|7|4<br>8024|8|6|32|9|5|199|9|0<br>11410|10|5|3|2<br>91|
|pooling<br>~~e~~pa3|581|200|115046|26|0|9|6|26|1|593|22|0<br>128257|284|96|262|620|19|4<br>91900|23|5|96|28|3|581|22|8<br>127675|39|5|9|6<br>251|
|portfol<br>card|17|4|53||1|1|0|1|7|17||5<br>38|0|10|17|17||0<br>25||0|10|1|7|17||5<br>69||2|1|0<br>17|
|portfol<br>classical050<br>1|87|0|785||0|5|9|6|1|98||0<br>893|0|59|61|77||0<br>536|||59|6|1|88||0<br>841||0||9<br>61|
|portfol<br>classical200<br>2|354|0|4217||0|26|3|27|1|400||0<br>4506|0<br>2|63|271|355||0<br>3041||0|263|27|1|323||0<br>4398||0|26|3<br>271|
|portfol<br>robust050<br>~~3~~4|177|0|2053||0|16|8|17|2|184||0<br>2102|0<br>1|68|172|178||0<br>1453||0|168|17|2|174||0<br>2371||0|16|8<br>172|
|ortfol<br>robust100<br>~~0~~9|354|0|3940||0|33|4|33|7|365||0<br>3803|0<br>3|3|337|358||0<br>3493|||334|33|7|337||0<br>4810||0|3|4<br>337|
|p<br><br><br>portfol<br>robust200<br>~~0~~3|727|0|7991||0|70|3|70|8|758||0<br>8534|0<br>7|03|708|752||0<br>6259||0|703|70|8|708||0<br>9329||0|70|3<br>708|
|portfol<br>shortfall050<br>~~6~~8|200|11|829||2|18|8|20|0|200|1|2<br>967|3<br>1|88|200|200|1|1<br>605||0|188|20|0|200|1|2<br>1012||4|18|8<br>200|
|portfol<br>shortfall100<br>~~0~~4|404|0|2563||0|40|4|40|4|404||0<br>2599|0<br>4|04|404|404||0<br>2237||0|404|40|4|404||0<br>2832||0|40|4<br>404|
|portfol<br>shortfall200<br>~~0~~5|804|0|6276||0|80|4|80|4|804||0<br>6746|0<br>8|04|804|804||0<br>5178|||804|80|4|804||0<br>7062||0|8|4<br>804|
|primary|117|18|3140|1|1|4|7|6|9|118|2|1<br>2668|17|47|64|117||9<br>1664||2|47|6|8|117|1|9<br>2480|1|2|4|7<br>64|
|procsel|2|0|6||0||2||2|2||0<br>6|0|2|2|2||0<br>6||0|2||2|2||0<br>6||0||2<br>2|
|product2|243|7|6129||3|15|7|21|1|238||8<br>6524|0<br>1|57|212|255||2<br>2123|||157|21|1|238||6<br>5950||2|1|7<br>213|
|product|183|51|3333|2|8||0|5|1|191|4|5<br>2997|58|0|40|215|3|1<br>2819|2|0|0|3|2|178|5|7<br>2663|3|9||0<br>56|
|qapw|450|0|25320||0|45|0|45|0|450||0<br>25427|0<br>4|50|450|450||0<br>22954||0|450|45|0|450||0<br>31382||0|45|0<br>450|
|ravempb|32|1|1472||0||3|1|0|39||1<br>1591|0|3|10|41||0<br>976||0|3|1|2|40||7<br>1930||4||3<br>10|
|risk2bpb<br><br>|6<br>|0<br>|383<br>||0<br>||3<br>||3<br>|6<br>||0<br>328<br><br>|0<br>|3<br>|3<br><br>|6<br>||0<br>285<br><br>||0<br>|3<br>||3<br>|6<br>||0<br>273<br><br>||0<br>||3<br>3<br><br>|
|routingdelay<br>~~b~~igm|3940|73|440||4|4|6|17|1|3941|6|5<br>443|2|46|155|3941|3|7<br>426|||46|17|4|3932|11|8<br>440||5||6<br>177|

<!-- page 49 -->

**Table 5** continued 

||||random||||||||min–ma|x||||||greedy (b|ase)||||||reverse g|reedy||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfi|ilt|_bob_|_bt_|lvb|lp<br>l|pfilt|iter<br>|ite|rfilt|_bobbt_<br>|lvb|lp|lpfi|ilt<br>iter|iterfilt|_bobbt_|lv|b|lp|lpfi|ilt<br>iter|iterfilt|_bobbt_<br>lvb|
|routingdelay<br>~~p~~roj|4075|68|367||0||0|127|4081|53|377||0|0|97|4080|2|0<br>351|1|0|13|5|4073|12|2<br>345|2|0<br>139|
|rsyn0805h|17|0|29||0||3|5|16|0|29||0|3|5|18||0<br>31|0|3||5|15||0<br>25|0|3<br>5|
|rsyn0805m02h|26|4|563||2||4|18|26|5|394||2|4|18|27||4<br>351|2|4|1|7|26||6<br>664|2|4<br>17|
|rsyn0805m02m|8|1|124||2||0|5|10|4|145||3|0|6|11||0<br>116|0|0||4|7||1<br>133|1|0<br>6|
|rsyn0805m03m|16|5|282||7||0|9|18|6|185||7|0|7|18||1<br>269|1|0|1|1|15||4<br>284|4|0<br>9|
|rsyn0805m04m|21|4|459||3||0|12|21|5|606||5|0|14|23||1<br>499|1|0|1|3|22||7<br>683|10|0<br>14|
|rsyn0805m<br>|5<br>|0<br>|61<br>||0<br>||0<br>|2<br>|5<br>|0<br>|41<br>||0<br>|0<br>|2<br>|5<br>||0<br>43<br><br>|0<br>|0<br>||2<br>|4<br>||0<br>32<br><br>|0<br>|0<br>2<br><br>|
|rsyn0810m02m|18|4|311||||0|8|16|1|256||1|0|9|22||159|0|0||9|17||3<br>303|5|0<br>9|
|rsyn0810m03m<br>|26<br>|5<br>|554<br>||7<br>||0<br>|12<br>|28<br>|7<br>|636<br>||11<br>|0<br>|9<br>|33<br>||2<br>470<br><br>|3<br>|0<br>|1<br>|6<br>|30<br>||9<br>673<br><br>|14<br>|0<br>12<br><br>|
|rsyn0810m04m|37|7|863||9||0|18|38|10|1042||10|0|15|45||4<br>872|5|0|1|9|38|1|4<br>953|13|0<br>18|
|rsyn0810m|10|0|83||0||0|3|8|0|71||0|0|5|9||0<br>62|0|0||3|8||0<br>63|0|0<br>3|
|rsn0815m02m|33|7|731||5||0|17|32|7|790||8|0|17|39||3<br>589|3|0|1|5|32|1|0<br>503|13|0<br>12|
|y<br>rsyn0815m03m|48|11|2441|1|4||2|18|49|17|2161||25|2|18|61||1<br>2026|0|2|2|1|52|1|9<br>2210|25|2<br>17|
|rsyn0815m04m|66|15|2961|2|0||3|27|70|18|3221||30|3|26|83||0<br>2744|0|3|2|7|65|2|3<br>3409|35|3<br>27|
|rsyn0815m|19|4|216||5||0|9|16|6|216||7|0|5|19||2<br>139|3|0||4|15||3<br>219|8|0<br>5|
|rsyn0820m02m|42|12|1099|1|2||0|18|40|11|1069||17|0|18|50||2<br>862|1|0|2|1|43|1|4<br>1106|32|0<br>19|
|rsyn0820m03m|57|12|2074|1|1||2|25|56|12|1944||26|2|22|68||4<br>1476|10|2|2|4|57|1|5<br>1809|29|2<br>24|
|rsyn0820m04m|84|20|2433|3|6||3|28|83|20|2288||25|3|28|102||1<br>1917|1|3|2|9|88|3|4<br>2614|57|3<br>29|
|rsyn0820m|21|3|196||3||0|9|25|7|258||9|0|5|26||1<br>190|1|0||7|21||5<br>291|5|0<br>7|
|rsyn0830m02m|54|13|1146|1|2||3|25|55|11|1126||10|3|31|62||4<br>830|3|3|2|5|54||9<br>1414|11|3<br>27|
|rsyn0830m03m|92|26|1653|5|3||0|34|89|28|1880||55|0|35|98||8<br>1428|9|0|3|4|82|2|4<br>1634|50|0<br>31|
|rsyn0830m04m|117|31|3951|3|8||4|52|111|26|4412||41|4|50|136||7<br>3120|7|4|5|3|118|3|7<br>2787|42|4<br>53|
|rsyn0830m|25|2|398||1||0|10|24|2|329||2|0|14|29||0<br>288|0|0|1|3|27||8<br>332|8|0<br>14|
|rsyn0840m02m|75|16|1320|2|2||0|32|78|21|1356||33|0|33|91||3<br>1115|8|0|3|6|74|2|4<br>1214|26|0<br>37|
|rsyn0840m03m|120|26|3420|4|4||1|55|122|29|2951||30|1|63|145||7<br>2006|15|1|5|1|112|2|7<br>2535|28|1<br>62|
|rsyn0840m04m<br>|150<br>|30<br>|5005<br>|3<br>|5<br>||3<br>|65<br>|152<br>|32<br>|5461<br>||27<br>|3<br>|64<br>|190<br>||6<br>3313<br><br>|6<br>|3<br>|5<br>|3<br>|145<br>|3|9<br>4392<br><br>|42<br>|3<br>59<br><br>|
|rsyn0840m|37|4|543||5||1|14|37|5|551||5|1|11|42||0<br>366|0|1|1|5|36||9<br>512|15|1<br>16|
|sep1|10|0|69||0||6|9|10|0|67||0|6|8|10||0<br>61|0|6||8|10||1<br>75|1|6<br>7|
|sepasequ<br>complex|570|147|22152|11|8|5|3|222|602<br>|164|23069|2|34|53<br>2|19|653|10|1<br>12396|102|53|21|0|535|17|3<br>16099|181|53<br>222|
|sepasequ<br>convent|667|220|110455<br>|1342|1|25|8|387|678<br>|212|115685<br>1|48|90|258<br>|98|743|20|8<br>116229|12022|258|38|6|667|21|8<br>99377|13783|258<br>404|
|sfacloc1<br>2<br>80|147|67|1515|18|2||8|28|154|55|1497|1|39|8|36|162|1|5<br>1415|13|8|4|2|140|7|2<br>1479|122|8<br>35|
|sfacloc1<br>2<br>90|146|52|1552|8|5||8|27|146|39|1660||51|8|30|152|2|4<br>1441|28|8|2|3|130|6|6<br>1527|71|8<br>23|
|sfacloc1<br>2<br>95|148|55|2089|8|3||2|16|147|54|2051||77|2|17|153|3|1<br>1828|61|2|1|6|140|8|0<br>1762|126|2<br>20|
|sfacloc1<br>3<br>80|220|99|2980|16|9||0|48|222|98|2584|1|72|0|57|232|3|4<br>2585|38|0|5|3|223|12|5<br>2293|199|0<br>60|
|sfacloc1<br>3<br>90|204|78|4031|11|6||0|45|208|90|3944|1|44|0|44|229|4|6<br>3472|87|0|3|5|215|11|3<br>3556|159|0<br>38|
|sfacloc1<br>3<br>95|203|90|2687|14|1||1|37|216|99|2557|1|75|1|44|225|5|6<br>2068|90|1|4|0|225|13|1<br>2189|179|1<br>44|
|sfacloc1<br>4<br>80|297|130|3700|14|4||0|85|293<br>|113|3400|1|42|0|86|313|3|6<br>4018|33|0|10|2|283|14|5<br>3245|179|0<br>100|
|sfacloc1<br>4<br>90|272|98|4888|12|1||0|51|265<br>|112|4795|1|21|0|53|293|3|3<br>4758|37|0|5|8|265|12|5<br>4420|135|0<br>48|
|sfacloc1<br>4<br>95|303|156|3767|22|6||0|58|299<br>|147|3900|1|91|0|49|313|7|3<br>3261|114|0|4|9|285|15|8<br>3543|232|0<br>51|
|sfacloc2<br>2<br>80|115|28|2366|3|0||0|38|106|31|1890||31|0|33|125|1|1<br>1903|10|0|4|0|105|3|8<br>1914|36|0<br>31|
|sfacloc2<br>2<br>90|104|30|1650|2|4||0|31|107|20|1711||14|0|36|121||6<br>1613|8|0|3|5|96|2|5<br>1792|33|0<br>31|
|sfacloc2<br>2<br>95|55|7|1358||4||0|21|57|12|1160||17|0|20|63||6<br>1059|4|0|1|8|55|1|5<br>1262|16|0<br>19|
|sfacloc2<br>3<br>80|60|0|1516||0||0|51|60|0|1583||0|0|50|60||0<br>1463|0|0|5|1|60||0<br>1401|0|0<br>51|
|sfacloc2<br>3<br>90|60|0|1020||0||0|48|60|0|1194||0|0|49|60||0<br>1087|0|0|4|8|60||0<br>1079|0|0<br>50|
|sfacloc2<br>3<br>95|32|0|829||0||0|26|32|0|779||0|0|24|32||0<br>996|0|0|2|3|32||0<br>666|0|0<br>26|
|sfacloc2<br>4<br>80|75|0|3264||0||0|66|75|0|3154||0|0|67|75||0<br>2130|0|0|6|4|75||0<br>3033|0|0<br>68|
|sfacloc2<br>4<br>90|75|0|1737||0||0|62|75|0|1785||0|0|67|75||0<br>1531|0|0|6|9|75||0<br>1564|0|0<br>66|
|sfacloc2<br>4<br>95|40|0|1331||0||0|35|40|0|1327||0|0|33|40||0<br>1107|0|0|3|3|40||0<br>1709|0|0<br>35|
|l04h|13|2|53||||4||15|2|65||4|4|8|14||636|5|4|||14||2<br>56|1|4<br>8|
|say<br>slay04m|12|0|9<br>325||0||3|9<br>4|12|2|7<br>331||5|3|4|16||1<br>231|1|3||9<br>4|12||7<br>1<br>297|1|3<br>4|
|slay05h|18|1|1050||4||5|11|19|1|989||0|5|11|18||0<br>973|0|5|1|1|19||5<br>1248|1|5<br>10|
|slay05m|14|0|346||0||0|0|15|1|404||1|0|0|19||0<br>390|0|0||0|17||2<br>475|3|0<br>0|
|slay06h|23|1|2221||0||6|18|23|6|2068||9|6|17|24||0<br>1912|0|6|1|8|24||3<br>2637|1|6<br>19|
|slay06m<br>|19<br>|2<br>|477<br>||2<br>||0<br>|0<br>|15<br>|2<br>|457<br>||3<br>|0<br>|0<br>|22<br>||1<br>508<br><br>|1<br>|0<br>||0<br>|14<br>||0<br>634<br><br>|0<br>|0<br>0<br><br>|
|slay07h|27|4|3032||2||3|18|26|2|3687||0|3|19|28||0<br>3397|0|3|2|0|25||6<br>3235|1|3<br>19|

<!-- page 50 -->

**Table 5** continued 

||||random||||||||min–max||||||greedy (ba|se)|||||||reverse gre|edy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter<br>i|terfi|ilt<br>_b_|_obb_|_t_|lvb|lp<br>l|pfilt|iter<br>i|terfilt|_bobbt_|lvb|lp|lpfi|ilt<br>iter|iterfilt|_bobbt_|lv|b|lp|lpfi|ilt|iter|iterfi|ilt|_bobbt_<br>lvb|
|slay07m|21|i<br>3|843|i|i<br>5||0|0|23|i<br>4|768|i<br>5|0|0|27|i<br>|i<br>0<br>653|i<br>0|0||0|20|i|i<br>2|1131|i|i<br>2|0<br>1|
|slay08h<br>|31<br>|5<br>|3323<br><br>||1<br>||4<br>|25<br>|28<br>|7<br>|3150<br>|7<br>|4<br>|23<br><br>|32<br>||1<br>2707<br><br>|0<br>|4<br>|2|7<br>|30<br>||9<br>|4201<br>||8<br>|4<br>25<br><br>|
|slay08m<br>|26<br>|1<br>|1094<br><br>||2<br>||0<br>|0<br>|25<br>|4<br>|1318<br>|5<br>|0<br>|0<br><br>|32<br>||1<br>1191<br><br>|1<br>|0<br>||1<br>|28<br>||2<br>|1713<br>||6<br>|0<br>0<br><br>|
|slay09h|34|5|5370||0||5|28|34|8|6526|4||29|36||1<br>5282|0|5|2|8|33|1|0|5984||7|5<br>26|
|slay09m|28|1|1702||1||0|0|26|2|2141|2|0|0|30||0<br>1419|0|0||0|29||4|2521||5|0<br>0|
|slay10h<br>|38<br>|6<br>|8052<br><br>||1<br>||5<br>|32<br>|37<br>|4<br>|7136<br>|2<br>|5<br>|34<br><br>|40<br>||2<br>5700<br><br>|0<br>|5<br>|3|5<br>|38<br>||7<br>|8806<br>||0<br>|5<br>34<br><br>|
|slay10m<br>|32<br>|4<br>|1979<br><br>||6<br>||0<br>|0<br>|29<br>|1<br>|2168<br>|1<br>|0<br>|0<br><br>|38<br>||1<br>1797<br><br>|1<br>|0<br>||0<br>|31<br>||1<br>|2947<br>||1<br>|0<br>0<br><br>|
|smallinvDAXr1b010-011|11|0|77||0||8|8|12|0|72|0||8|13||87|0|8||8|10||0|80||0|8<br>8|
|smallinvDAXr1b020-022<br>|13<br>|0<br>|71<br><br>||0<br>||8<br>|8<br>|13<br>|0<br>|79<br>|0<br>|8<br>|8<br><br>|15<br>||0<br>76<br><br>|0<br>|8<br>||8<br>|11<br>||0<br>|86<br>||0<br>|8<br>8<br><br>|
|smallinvDAXr1b050-055|14|0|108||0|1|2|12|14|0|96|0|12|12|14||0<br>88|0|12|1|2|14||0|113||0|12<br>12|
|smallinvDAXr1b100-110|14|0|106||0|1|3|13|14|0|105|0|13|13|15||0<br>106|0|13|1|3|14||0|117||0|13<br>13|
|smallinvDAXr1b150-165|31|0|132||0|2|6|28|32|0|130|0|26|28|34||0<br>131|0|26|2|8|30||0|127||0|26<br>28|
|smallinvDAXr1b200-220|31|0|137||0|2|6|28|32|0|133|0|26|28|34||0<br>131|0|26|2|8|30||0|129||0|26<br>28|
|smallinvDAXr2b010-011|10|0|90||0||7|7|10|0|81|0|7|7|14||0<br>88|0|7||7|8||0|79||0|7<br>7|
|smallinvDAXr2b020-022|12|0|82||0||9|9|14|0|89|0|9|9|15||0<br>92|0|9||9|12||0|96||0|9<br>9|
|smallinvDAXr2b050-055<br>|31<br>|0<br>|159<br><br>||0<br>|2<br>|7<br>|27<br>|32<br>|0<br>|152<br>|0<br>|27<br>|27<br><br>|34<br>||0<br>160<br><br>|0<br>|27<br>|2<br>|7<br>|30<br>||0<br>|165<br>||0<br>|27<br>27<br><br>|
|smallinvDAXr2b100-110|13|0|86||0|1|2|12|13|0|87|0|12|12|14||0<br>93|0|12|1|2|13||0|123||0|12<br>12|
|smallinvDAXr2b150-165|15|0|115||0|1|3|13|15|0|113|0|13|13|15||0<br>85|0|13|1|3|15||0|122||0|13<br>13|
|smallinvDAXr2b200-220|14|0|105||0|1|3|13|14|0|100|0|13|13|14||0<br>92|0|13|1|3|14||0|113||0|13<br>13|
|smallinvDAXr3b010-011|11|0|92||0||7|7|11|0|81|0|7|7|15||0<br>81|0|7||7|11||0|86||0|7<br>7|
|smallinvDAXr3b020-022|14|0|119||0|1|0|10|14|0|103|0|10|10|14||0<br>100|0|10|1|0|14||0|117||0|10<br>10|
|smallinvDAXr3b050-055|14|0|136||0|1|3|13|14|0|116|0|13|13|15||0<br>95|0|13|1|3|14||0|133||0|13<br>13|
|smallinvDAXr3b100-110|14|0|128||0|1|3|13|14|0|110|0|13|13|15||0<br>110|0|13|1|3|14||0|135||0|13<br>13|
|smallinvDAXr3b150-165|14|0|111||0|1|3|13|14|0|115|0|13|13|14||0<br>101|0|13|1|3|14||0|122||0|13<br>13|
|smallinvDAXr3b200-220|15|0|118||0|1|3|13|15|0|108|0|13|13|16||0<br>99|0|13|1|3|15||0|118||0|13<br>13|
|smallinvDAXr4b010-011|12|0|86||0||7|7|12|0|85|0|7|7|14||0<br>105|0|7||7|12||0|96||0|7<br>7|
|smallinvDAXr4b020-022|13|0|113||0|1|1|11|14|0|127|0|11|11|15||0<br>113|0|11|1|1|13||0|121||0|11<br>11|
|smallinvDAXr4b050-055|14|0|128||0|1|3|13|14|0|134|0|13|13|15||0<br>136|0|13|1|3|14||0|147||0|13<br>13|
|smallinvDAXr4b100-110|14|0|123||0|1|3|13|14|0|121|0|13|13|14||0<br>109|0|13|1|3|14||0|127||0|13<br>13|
|smallinvDAXr4b150-165|13|0|108||0|1|3|13|13|0|110|0|13|13|13||0<br>97|0|13|1|3|13||0|113||0|13<br>13|
|smallinvDAXr4b200-220|15|0|113||0|1|3|13|15|0|111|0|13|13|15||0<br>102|0|13|1|3|15||0|137||0|13<br>13|
|smallinvDAXr5b010-011|12|0|93||0||8|8|12|0|93|0|8|8|13||0<br>101|0|8||8|11||0|91||0|8<br>8|
|smallinvDAXr5b020-022|13|0|107||0|1|1|11|12|0|88|0|1|11|15||0<br>128|0|11|1|1|12||0|118||0|11<br>11|
|smallinvDAXr5b050-055|14|0|97||0|1|3|13|14|0|99|0|13|13|14||0<br>99|0|13|1|3|14||0|114||0|13<br>13|
|smallinvDAXr5b100-110|14|0|132||0||9|9|14|0|122|0|9|9|16||0<br>99|0|9||9|12||0|133||0|9<br>9|
|lliDAX5b150165|14|0|102||0|1|3|13|14|0|105|0|1|13|15||98|0|13||3|14||0|120||0|13<br>13|
|smanvr-<br>smallinvDAXr5b200-220<br>|15<br>|0<br>|110<br><br>||0<br>|1<br>|3<br>|13<br>|15<br>|0<br>|115<br>|0<br>|13<br>|13<br><br>|15<br>||0<br>98<br><br>|0<br>|13<br>|1<br>|3<br>|15<br>||0<br>|114<br>||0<br>|13<br>13<br><br>|
|smallinvSNPr1b010-011|100|0|1037||0|6|8|72|100|0|1068|0|68|72|114||0<br>963|0|68|7|2|99||0|885||0|68<br>72|
|smallinvSNPr1b020-022|101|0|1275||0|6|7|79|101|0|1195|0|67|79|112||0<br>1045|0|67|7|9|99||0|1041||0|67<br>79|
|smallinvSNPr1b050-055|101|0|1407||0|3|9|81|101|0|1242|0|39|81|107||0<br>1101|0|39|8|1|99||0|1195||0|39<br>81|
|smallinvSNPr1b100-110|101|0|1655||0|2|6|79|101|0|1509|0|26|79|111||0<br>1232|0|26|7|9|99||0|1282||0|26<br>79|
|smallinvSNPr1b150-165|101|0|1352||0|3|1|84|101|0|1231|0|31|84|112||0<br>1176|0|31|8|4|99||0|1104||0|31<br>84|
|smallinvSNPr1b200-220|101|0|1430||0|3|3|84|101|0|1367|0|33|84|111||0<br>1175|0|33|8|4|99||0|1150||0|33<br>84|
|smallinvSNPr2b010-011<br>|100<br>|0<br>|818<br><br>||0<br>|7<br>|5<br>|76<br>|101<br>|0<br>|826<br>|0<br>|75<br>|76<br><br>|113<br>||0<br>781<br><br>|0<br>|75<br>|7<br>|6<br>|100<br>||0<br>|806<br>||0<br>|75<br>76<br><br>|
|smallinvSNPr2b020-022|101|0|1255||0|4|7|63|102|0|1204|0|47|63|111||0<br>1000|0|47|6|3|101||0|1053||0|47<br>63|
|smallinvSNPr2b050-055<br>smallinvSNPr2b100-110|101<br>101|0<br>0|1595<br><br>1470||0<br>0|3<br>3|6<br>0|82<br>81|101<br>101|0<br>0|1389<br>1374|0<br>0|36<br>3|82<br><br>81|110<br>110||0<br>1237<br>0<br>1106|0<br>0|36<br>30|8<br>8|2<br>1|100<br>100||0<br>0|1265<br>1198||0<br>0|36<br>82<br>30<br>81|
|smallinvSNPr2b150-165|101|0|1763||0|2|2|85|101|0|1541|0|22|85|109||0<br>1371|0|22|8|5|100||0|1356||0|22<br>85|
|smallinvSNPr2b200-220|101|0|1579||0|2|8|84|101|0|1565|0|28|84|112||0<br>1338|0|28|8|4|100||0|1359||0|28<br>84|
|smallinvSNPr3b010-011|100|0|928||0|6|8|69|101|0|954|0|68|69|112||0<br>755|0|68|6|9|100||0|781||0|68<br>69|
|smallinvSNPr3b020-022|101|0|906||0|6|1|72|100|0|950|0|61|72|109||0<br>839|0|61|7|2|99||0|828||0|61<br>72|
|smallinvSNPr3b050-055|101|0|1181||0|2|6|73|100|0|1161|0|26|73|109||0<br>997|0|26|7|3|100||0|969||0|26<br>73|
|smallinvSNPr3b100-110|101|0|1461||0|3|2|87|100|0|1472|0|32|87|110||0<br>1268|0|32|8|7|100||0|1217||0|32<br>87|
|smallinvSNPr3b150-165|102|0|1404||0|2|1|85|100|0|1393|0|2|85|110||0<br>1151|0|21|8|5|100||0|1260||0|21<br>85|
|smallinvSNPr3b200-220|101|0|1388||0|1|3|78|101|0|1399|0|13|78|114||0<br>1143|0|13|7|8|100||0|1138||0|13<br>78|

<!-- page 51 -->

**Table 5** continued 

|||||random|||||||min–ma|x||||||greedy (b|ase)|||||||reverse g|reedy|||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lp|filt|iter|iterfilt|_bob_|_bt_|lvb|lp|lpfilt|iter|ite|rfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lv|b||lp|lpfilt|iter|iterfi|ilt|_bob_|_bt_|lvb|
|smallinvSNPr4b010-011|101||0|891|0|5|6|57|101|0|855||0|56|57|110|0|719|0|56|5|7||99|0|787||0|5|6|57|
|smallinvSNPr4b020-022<br>|101<br>||0<br>|1192<br>|0<br>|4<br>|3<br>|61<br>|101<br>|0<br>|1070<br>||0<br>|43<br>|61<br><br>|106<br>|0<br>|876<br><br>|0<br>|43<br>|6<br>|1<br>||98<br>|0<br>|815<br>||0<br>|4<br>|3<br>|61<br>|
|smallinvSNPr4b050-055|101||0|1270|0|3|5|80|101|0|1226||0|35|80|110||1062|0|35|8|0||99|0|1083||0|3|5|80|
|smallinvSNPr4b100-110|101||0|1593|0|1|8|82|102|1|1400||1|18|82|110|0|1197|0|18|8|2||99|0|1174||0|1|8|82|
|smallinvSNPr4b150-165|101||0|1366|0|1|8|88|101|0|1380||0|18|88|109|0|1024|0|18|8|8||99|0|1098||0|1|8|88|
|smallinvSNPr4b200-220<br>|101<br>||0<br>|1706<br>|0<br>|2<br>|0<br>|89<br>|100<br>|0<br>|1629<br>||0<br>|20<br>|89<br><br>|110<br>|0<br>|1308<br><br>|0<br>|20<br>|8<br>|9<br>||99<br>|0<br>|1279<br>||0<br>|2<br>|0<br>|89<br>|
|smallinvSNPr5b010-011|99||0|748|0|6|6|67|100|0|730||0|66|67|110||620|0|66|6|7||98|0|662||0|6|6|67|
|smallinvSNPr5b020-022|100||0|1074|0|4|4|60|100|0|1111||0|44|60|110|0|798|0|44|6|0||98|0|857||0|4|4|60|
|smallinvSNPr5b050-055<br>|100<br>||0<br>|887<br>|0<br>|1<br>|2<br>|65<br>|101<br>|0<br>|1028<br>||0<br>|12<br>|65<br><br>|108<br>|0<br>|747<br><br>|0<br>|12<br>|6<br>|5<br>||98<br>|0<br>|694<br>||0<br>|1<br>|2<br>|65<br>|
|smallinvSNPr5b100-110|101||0|987|0|3|5|89|101|0|938||0|35|89|109||709|0|35|8|9||98|0|720||0|3|5|89|
|smallinvSNPr5b150-165|101||0|1062|0|1|5|90|100|0|1038||0|15|90|110|0|883|0|15|9|0||98|0|792||0|1|5|90|
|smallinvSNPr5b200-220|100||0|1229|0|3|4|92|101|0|1302||0|34|92|111|0|1044|0|34|9|2||98|0|995||0|3|4|92|
|space25a|64||23|79|0||0|31|62|22|68||0|0|30|64|19|81|0|0|2|8||67|26|71||0||0|30|
|space25|43||1|89|2||0|1|43|1|77||1|0|1|44|0|80|0|0||2||42|1|125||1||0|2|
|space960|2089|3|30|547345|263|1|2|1|2092|318|639268|2|51|12|0|2494|112|804391|128|12||0|21|49|336|734197|28|7|1|2|0|
|spectra2|31||0|857|0|2|6|26|31|0|773||0|26|26|36|0|817|0|26|2|6||30|0|794||0|2|6|27|
|sporttournament14|75||10|501|14||0|2|66|11|427||14|0|2|118|8|496|14|0||2||56|16|533|2|7||0|2|
|spring|23||2|197|0||7|12|23|2|249||0|7|12|23|2|117|0|7|1|2||23|2|309||0||7|12|
|squfl010-025|290||72|18950|93||0|166|249|28|20060||30|0|171|449|3|14415|3|0|16|0|2|48|40|16503|4|9||0|185|
|squfl010-025persp|564||66|123215|70|26|7|444|612|94|118245|1|23|267|430|705|57|89169|65|267|42|4|5|27|59|133231|6|2|26|7|437|
|l<br>squfl010-040|410||45|53820|25||0|265|401|40|52032||16|0|273|726|5|38553|2|0|27|3|3|92|28|56904||8||0|278|
|l<br>squfl010-040persp|913||84|516367|132|50|8|724|949|82|478019|1|57|508|712|1214|78|325905|105|508|71|2|8|54|81|526724|10|5|50|8|726|
|squfl010-080|694|1|86|39984|39||0|477|716|201|40205||82|0|471|1391|32|36181|15|0|49|3|7|53|241|42969|11|5||0|479|
|l<br>squfl010-080persp|1917|4|51|942637|452|80|0|1347|1933|460|941096|5|10|800|1331|2809|136|610351|144|800|132|7|17|46|438|923404|48|1|80|0|1326|
|l<br>squfl015-060|855|1|36|148368|20||0|640|878|134|141633||52|0|637|1718|26|86294|5|0|57|7|8|52|110|145907|1|3||0|623|
|l<br>squfl015-060persp|2313|8|35|2031133|2210|90|0|1561|2506|969|2078376|23|65|900|1563|2909|713|1081371|1657|900|139|1|20|72|753|2101965|227|1|90|0|1518|
|l<br>squfl015-080|1069|3|81|136465|162||0|815|1098|391|128955|2|15|0|802|2236|53|93262|32|0|75|2|10|66|316|134552|9|1||0|829|
|l<br>squfl015-080persp|3085|5|43|2272852|634|120|0|2058|3179|572|2193950|7|10|1200|2035|3860|322|1377896|380|1200|200|8|29|49|548|2247949|67|1|120|0|2096|
|l<br>squfl020-040|809||81|110149|30||0|572|844|108|103812||69|0|560|1551|18|74615|6|0|49|2|8|41|127|113882|6|9||0|545|
|squfl020-040persp|1964|2|79|2079652|366|110|9|1498|2008|308|1865504|4|60|1109|1479|2265|252|881474|438|1109|145|9|18|73|267|2137165|33|7|110|9|1504|
|l<br>squfl020-050|1061|2|66|243097|119||0|727|1023|186|232174||67|0|687|1906|54|138898|8|0|63|9|10|62|245|248620|10|7||0|725|
|l<br>squfl020-050persp|2349|2|73|3777672|422|127|7|1909|2373|261|3272307|3|61|1277|1891|2877|192|1529480|250|1277|189|6|21|75|211|3974302|21|3|127|7|1924|
|squfl020-150persp|7873|10|72|6440077|1503|300|0|5230|8309|1086|6405817|16|14|3000|5176|9480|127|4623861|2121|3000|510|2|6|47|767|5515301|99|8|30|0|5227|
|l<br>squfl025-025|647||29|91617|22||0|405|724|114|94988|1|03|0|409|1188|2|59358|3|0|36|1|6|69|69|82316|5|1||0|432|
|l<br>squfl025-025persp|1426|1|64|1125663|330|91|9|1204|1465|170|988580|3|55|919|1186|1628|132|616521|276|919|116|5|13|60|140|1119077|26|7|91|9|1201|
|l<br>squfl025-030|826||87|120114|77||0|477|792|58|121324||51|0|508|1482|13|76202|11|0|44|1|8|20|83|116761|7|8||0|525|
|squfl025-030persp|1716|2|80|1624054|653|78|8|1379|1786|314|1368587|5|27|788|1367|1953|240|734069|418|788|127|8|16|31|229|1604636|35|9|78|8|1391|
|l<br>squfl025-040|1069|1|99|351241|103||0|674|1070|167|300238||91|0|698|1939|24|199743|9|0|64|4|10|26|146|342754|5|8||0|676|
|l<br>squfl025-040persp|2457|4|75|2379379|665|135|3|1839|2489|473|1987106|6|24|1353|1851|2791|302|1024115|419|1353|184|5|24|35|526|2520972|63|1|135|3|1860|
|squfl030-100persp|8868|32|24|4451696|5660|300|0|5037|8903|3213|4799764|59|46|3000|4906|8672|231|3607947|4100|3000|513|8|7|13|2435|4198360|481|3|300|0|4866|
|l<br>squfl030-150persp|13733|41|67|7279649|6351|450|0|7468|13606|3934|7091007|57|17|4500|7536|14300|3119|6118433|4888|4500|783|9|116|61|2844|6301574|425|3|450|0|7526|
|l<br>squfl040-080|3644|14|02|1146707|961||0|2129|3333|945|1069174|5|78|0|2074|5885|159|568778|94|0|198|9|34|89|1142|1045691|74|5||0|2112|
|squfl040-080persp|9083|38|14|3095437|6997|320|0|5128|8982|3714|3116829|73|14|3200|5117|9821|3614|2989762|6934|3200|533|7|87|98|3826|2975984|598|5|320|0|5249|
|sssd08-04|14||4|181|1||4|10|13|6|160||2|4|10|14|3|147|0|4|1|0||13|7|167||3||4|10|
|sssd08-04persp|28||11|298|20||4|12|27|12|280||14|4|14|27|9|341|19|4|1|5||25|12|248|1|7||4|15|
|sssd12-05|18||6|308|1||0|13|18|9|281||4|0|13|18|4|294|0|0|1|3||18|11|259||6||0|13|
|sssd12-05persp|32||10|513|20||5|17|34|14|474||33|5|14|36|1|512|23|5|2|0||33|16|401|2|6||5|21|
|sssd15-04|16||6|319|1||0|12|16|6|364||5|0|12|16|5|293|1|0|1|2||16|10|317||4||0|12|
|d1504|28||4|439|29||4|12|25|11|390||15||16|31|1|424|23|4||5||28|15|391||1||4|16|
|sss-persp<br>sssd15-06|19||5|467|1||0|14|20|4|450||0|0|14|20||503|0|0|1|4||20|11|460||6||0|14|
|sssd15-06persp|36||8|742|9||6|22|36|11|608||14|6|21|39|9|705|19|6|2|2||35|14|599|1|6||6|25|
|sssd15-08|26||7|769|3||8|18|26|10|771||5|8|18|26|6|652|1|8|1|8||26|13|693||8||8|18|
|sssd15-08persp|45||6|1258|8||8|23|48|14|1061||22|8|30|49|12|925|17|8|2|4||45|16|855||8||8|33|
|sssd16-07|24||9|515|3||7|17|24|6|518||1|7|16|24||484|1|7|1|7||24|14|438||7||7|17|
|sssd16-07persp|45||14|837|19||7|23|46|20|647||25|7|27|48|14|774|22|7|2|5||46|22|622|2|5||7|26|

<!-- page 52 -->

**Table 5** continued 

||||random||||||||min–ma|x|||||greedy (ba|se)||||||reverse gr|eedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfi|ilt|_bob_|_bt_|lvb|lp<br>l|pfilt|iter<br>|iterfilt|_bobbt_|lvb|lp|lpfil|it<br>iter|iterfilt|_bobbt_|lv|b|lp|lpfi|ilt<br>iter|iterfi|ilt|_bobbt_<br>lvb|
|sssd18-06|20|i<br>6|514|i<br>|i<br>2||6|14|20|i<br>9|540|i<br>6|6|13|20|i<br>|i<br>6<br>561|i<br>2|6|1|4|20|i<br>1|i<br>1<br>462|i|i<br>6|6<br>14|
|sssd18-06persp<br>|37<br>|16<br>|647<br>|2<br>|1<br>||6<br>|21<br>|37<br>|12<br>|708<br>|20<br>|6<br>|19<br><br>|40<br>|1<br>|3<br>737<br><br>|19<br>|6<br>|1<br>|9<br>|37<br>|1<br>|6<br>669<br><br>|2|0<br>|6<br>20<br><br>|
|sssd18-08|28|10|937||4||8|20|28|11|804|4|8|20|28||6<br>840|0|8|2|0|28|1|5<br>820||8|8<br>20|
|sssd18-08persp|50|13|1330|1|9||8|31|51|19|977|29|8|33|54|1|7<br>1136|31|8|3|3|52|2|3<br>1125|2|3|8<br>31|
|sssd20-04|14|8|237||4||0|10|14|5|250|1|0|10|14||5<br>283|4|0|1|0|14||8<br>275||4|0<br>10|
|sssd20-04persp<br>|27<br>|11<br>|400<br>|1<br>|2<br>||4<br>|16<br>|24<br>|10<br>|363<br>|12<br>|4<br>|14<br><br>|27<br>||7<br>449<br><br>|17<br>|4<br>|1<br>|2<br>|27<br>|1<br>|3<br>420<br><br>|2|3<br>|4<br>16<br><br>|
|sssd20-08|26|10|706||4||8|18|26|9|567|3|8|18|26||7<br>675|2|8|1|8|26|1|5<br>590||8|8<br>18|
|sssd20-08persp|47|17|947|2|8||8|26|47|13|968|15|8|22|52|1|2<br>915|28|8|2|9|50|2|3<br>718|2|5|8<br>30|
|sssd22-08<br>|28|12<br>|813<br>|1|1||8|20<br>|28<br>|10|843|9|8|20|28<br>||7<br>789|1<br>|8|2<br>|0<br>|28<br>|1|6<br>770<br>||8|8<br>20|
|sssd22-08persp|47|16|1086|3|4||8|26|46|13|1122|22|8|29|55|1|7<br>1029|35|8|2|6|51|2|4<br>975|3|2|8<br>29|
|sssd25-04|14|5|370||2||4|10|14|5|397|5|4|10|14||4<br>399|1|4|1|0|14||8<br>362||6|4<br>10|
|sssd25-04ers|26|10|510|1|5||4|13|28|13|520|20||15|28||501|17|4|1|7|20||9<br>430|1|9|4<br>14|
|pp<br>sssd25-08|26|8|754||3||8|18|26|11|680|8|8|18|26||6<br>814|2|8|1|8|26|1|4<br>735|1|1|8<br>18|
|sssd25-08persp|48|11|1107|1|5||8|29|48|14|1125|19|8|25|51|1|3<br>1097|25|8|2|8|50|2|3<br>968|2|5|8<br>30|
|st<br>e29|8|0|90||0||4|7|8|0|128|0|4|6|8||0<br>67|0|4||6|8||1<br>71||0|4<br>6|
|st<br>e31|7|0|26||0||2|2|7|0|41|0|2|2|7||0<br>28|0|2||2|6||0<br>26||0|2<br>2|
|st<br>e32|56|4|514||4|1|7|23|54|7|551|5|17|23|63||2<br>373|2|17|2|3|56||5<br>587||3|17<br>23|
|st<br>e36|13|2|101||1||4|3|13|3|142|1|4|3|13||3<br>111|1|4||3|13||4<br>99||1|4<br>3|
|st<br>e38<br>|10<br>|0<br>|43<br>||0<br>||8<br>|7<br>|10<br>|0<br>|53<br>|0<br>|8<br>|7<br><br>|10<br>||1<br>47<br><br>|0<br>|8<br>||7<br>|10<br>||1<br>60<br><br>||0<br>|8<br>7<br><br>|
|st<br>e40|23|6|225||3||5|4|24|10|169|3|5|3|23||4<br>166|2|5||4|23|1|0<br>184||2|5<br>1|
|stockcycle|49|0|1947||0||0|0|50|0|2205|0|0|0|72||0<br>2522|0|0||0|48||0<br>2782||0|0<br>0|
|st<br>test8|17|2|24||1|1|3|15|17|2|18|1|13|15|17||2<br>12|2|13|1|5|17||3<br>31||3|13<br>15|
|st<br>testgr1|10|0|47||0|1|0|10|10|0|55|0|10|10|10||0<br>51|0|10|1|0|10||0<br>55||0|10<br>10|
|st<br>testgr3|12|0|57||0|1|2|12|12|0|56|0|12|12|12||0<br>47|0|12|1|2|12||0<br>65||0|12<br>12|
|super1|1081|256|232483|17|0|34|1|611|1057<br>|269|220784|168|340|595|1129|21|5<br>115163|181|341|60|9|1094|30|1<br>221829|23|4|340<br>593|
|super2<br>|1081<br>|257<br>|245036<br>|20<br>|8<br>|35<br>|5<br>|603<br>|1089<br><br><br>|266<br>|209761<br>|177<br>|356<br>|607<br><br>|1125<br>|19<br>|9<br>104966<br><br>|127<br>|356<br>|60<br>|9<br>|1084<br>|28<br>|1<br>220676<br><br>|18<br>|4<br>|355<br>604<br><br>|
|super3|1105|284|250326|17|6|35|3|603|1102<br>|279|213212|207|354|602|1146|18|6<br>130325|131|354|60|2|1095|30|0<br>257448|18|5|353<br>588|
|super3t|793|204|192428|13|4|25|6|504|796<br>|210|157683|154|256|499|853|15|9<br>95314|131|256|51|2|805|21|3<br>197118|13|4|256<br>500|
|supplychain|12|2|83||1||4|6|12|2|97|0|4|6|12||1<br>82|0|4||6|12||2<br>93||2|4<br>6|
|supplychainp1<br>~~0~~22020|60|0|14327||0|2|4|37|60|0|19196|0|24|35|60||0<br>13257|0|24|3|8|60||0<br>13231||0|24<br>37|
|supplychainp1<br>~~0~~30510|25|0|879||0|1|0|10|25|0|867|0|10|10|25||0<br>989|0|10|1|0|24||1<br>847||1|10<br>10|
|supplychainp1<br>~~0~~53050|122|3|88505||4|5|0|63|130|0|78188|0|50|63|130||0<br>82449|0|50|5|9|80||0<br>59891||0|50<br>63|
|supplychainr1<br>053050|48|6|218824||8||3|26|45|5|205098|13|3|23|95||1<br>189541|0|3|3|3|34||4<br>222844||6|3<br>20|
|syn05h|16|4|70||1||6|9|16|3|55|1|6|10|16||0<br>69|0|6|1|1|16||5<br>68||0|6<br>10|
|syn05m02m|7|0|120||0||4|5|8|0|123|0|4|5|10||0<br>121|0|4||4|7||0<br>128||0|4<br>5|
|syn05m03m|13|1|174||1||5|9|12|1|218|1|5|9|13||0<br>138|0|5||9|10||0<br>138||0|5<br>8|
|syn05m04m|17|1|401||1||6|8|16|1|268|1|6|12|20||1<br>179|1|6||9|15||0<br>419||0|6<br>10|
|syn10h|29|7|209||7||1|15|29|8|187|11|1|14|29||7<br>162|8|1|1|9|28||6<br>226||2|1<br>15|
|syn10m02m|18|3|323||4||0|10|18|5|241|5|0|12|21||1<br>254|2|0||7|19||5<br>227||8|0<br>8|
|syn10m03m<br>|29<br>|5<br>|931<br>||3<br>||0<br>|18<br>|27<br>|4<br>|848<br>|5<br>|0<br>|14<br><br>|31<br>||0<br>630<br><br>|0<br>|0<br>|1<br>|5<br>|27<br>||5<br>623<br><br>||6<br>|0<br>12<br><br>|
|syn10m04m|34|3|1245||4||0|19|34|4|1300|2|0|18|44||1<br>860|3|0|1|3|33||9<br>919||9|0<br>16|
|syn10m|7|0|46||0||6|6|7|0|44|0|6|6|7||0<br>48|0|6||6|7||0<br>47||0|6<br>7|
|syn15m02m|34|8|831||7||8|15|33|6|878|5|8|15|39||2<br>738|1|8|1|2|30||4<br>796||4|8<br>15|
|syn15m03m|48|8|2509|1|3|1|7|21|48|7|2862|9|17|21|57||4<br>2157|3|17|2|3|47||7<br>2229||7|17<br>26|
|syn15m04m|69|14|2978|1|3||2|29|63|11|2812|9|2|29|78||5<br>2400|4|2|2|9|66|1|7<br>2247|2|1|2<br>32|
|syn15m|17|3|187||3||4|7|14|1|175|1|4|6|19||0<br>138|0|4||7|16||5<br>160||7|4<br>8|
|syn20m02m|39|10|737|1|1||0|14|41|13|846|14|0|14|49||3<br>682|2|0|1|4|41|1|5<br>715|1|5|0<br>14|
|syn20m03m|64|21|1232|3|3||0|19|63|19|1191|27|0|23|71||5<br>836|6|0|2|3|57|1|9<br>1062|2|6|0<br>22|
|2004|83|22|2457|2|||0|35|78|22|2648|25||23|95||1792|6|0||0|76|2|8<br>2437||1|0<br>34|
|synmm<br>syn20m|22|5|286||6||1|5|19|2|311|3|1|8|24||1<br>295|2|1||5|18||2<br>312||3|1<br>7|
|syn30m02m|49|14|925|1|6||6|29|50|10|780|12|6|22|58||4<br>709|6|6|2|2|48|1|0<br>896|1|6|6<br>22|
|syn30m03m|77|16|1819|3|5||5|35|76|22|1875|47|5|35|91||3<br>1141|4|5|3|7|78|2|5<br>1372|3|5|5<br>31|
|syn30m04m|113|26|2269|4|2|1|0|52|111|37|2041|51|10|48|131|1|1<br>1356|17|10|4|0|109|3|3<br>1722|6|5|10<br>46|
|syn30m<br>|24<br>|4<br>|342<br>||6<br>||3<br>|12<br>|26<br>|5<br>|416<br>|6<br>|3<br>|14<br><br>|29<br>||2<br>296<br><br>|2<br>|3<br>|1<br>|2<br>|28<br>||6<br>325<br><br>||8<br>|3<br>12<br><br>|
|syn40m02m|69|13|1383|1|0||0|38|66|13|1384|16||36|81||7<br>850|8|0|3|6|70|1|9<br>1050|2|3|0<br>33|

<!-- page 53 -->

**Table 5** continued 

|||||random||||||||min–ma|x||||||greedy (b|ase)||||||||reverse g|reedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lp|filt|iter|iterfil|it|_bob_|_bt_|lvb|lp<br>l|pfilt|iter<br>|ite|rfilt|_bobbt_<br>|lvb|lp|lpfilt|iter|iterfilt|_bobb_|_t_|lv|b||lp|lpfilt|iter|iterfi|ilt|_bobbt_<br>lvb|
|syn40m03m|113||i<br>24|1984|i<br>2|i<br>9||0|57|112|i<br>28|1790||i<br>30|0|52|141|i<br>6|1458|i<br>6||0|4|7|1|12|i<br>31|1685|i<br>3|i<br>0|0<br>59|
|syn40m04m<br>|159<br>||36<br>|3556<br>|6<br>|2<br>||0<br>|68<br>|150<br>|43<br>|3443<br>||57<br>|0<br>|71<br>|192<br>|13<br>|2158<br>|18<br>||0<br>|5<br>|1<br>|1|48<br>|41<br>|2728<br>|5<br>|9<br>|0<br>63<br><br>|
|syn40m|34||5|621||7||0|19|33|7|552||11|0|15|39|2|453|3||0|1|7||35|10|489|1|4|0<br>10|
|synheat|79||31|387|3|0||1|28|87|41|317||40|1|25|78|22|275|18||1|2|4||77|41|311|4|6|1<br>26|
|synthes1|3||0|13||0||0|1|3|1|10||1|0|1|3|0|9|0||0||1||3|1|10||1|0<br>1|
|synthes2|6||1|18||1||2|3|5|1|17||1|2|3|6|2|33|1||2||4||4|1|37||1|2<br>2|
|synthes3|10||1|76||0||0|1|7|1|43||0|0|2|10|2|59|1||0||1||7|2|53||1|0<br>2|
|tanksize|27||4|177||8||7|15|25|2|120||4|7|16|26|1|104|2||7|1|6||23|2|166||1|7<br>16|
|tln12<br>|148<br>||3<br>|4243<br>||6<br>|3|8<br>|59<br>|150<br>|4<br>|4350<br>||4<br>|38<br>|63<br>|207<br>|2<br>|7240<br>|2<br>|3<br>|8<br>|6<br>|4<br>|1|64<br>|26<br>|1514<br>|8|3<br>|38<br>62<br><br>|
|tln4<br>|26<br>||3<br>|163<br>||3<br>||9<br>|10<br>|24<br>|2<br>|150<br>||2<br>|9<br>|12<br>|30<br>|0<br>|149<br>|0<br>||9<br>|1<br>|3<br>||23<br>|3<br>|174<br>||3<br>|9<br>10<br><br>|
|tln5|28||1|245|||1|5|16|27|1|295||1|15|18|33|1|310|1|1|5|1|8||28|3|302||2|15<br>16|
|tln6|47||5|304|1|1|1|9|25|44|5|365||10|19|22|55|2|384|5|1|9|2|2||44|6|333|1|1|19<br>22|
|tln7|61||1|525||1||5|22|58|1|593||1|5|20|89|0|836|0||5|2|1||60|4|542||5|5<br>16|
|tloss|44||4|230||4|2|1|24|44|4|187||4|21|21|51|0|227|0|2|1|2|3||42|4|191||4|21<br>22|
|tls12|229||12|1142||3|2|4|103|229|14|1295||7|24<br>1|06|230|12|1893|1|2|4|10|9|2|29|14|2092||6|24<br>97|
|tls2|9||2|88||2||0|2|9|1|57||1|0|1|9|2|56|2||0||2||7|0|81||0|0<br>1|
|tls4|56||16|385|2|1|1|5|28|50|11|467||18|15|27|58|13|438|15|1|5|2|9||49|12|552|2|2|15<br>31|
|tls5|66||17|1076|3|6|2|0|37|64|15|959||58|20|34|65|14|1037|54|2|0|3|6||61|15|1084|9|1|20<br>37|
|tls6|83||15|1407|9|1|2|0|33|80|12|1067||89|20|32|88|21|1264|84|2|0|3|2||86|19|1184|10|1|20<br>38|
|tls7|121||26|1844|2|6|7|0|78|123|24|2553||36|70|79|120|19|2222|23|7|0|7|8|1|21|25|1589|2|1|70<br>83|
|tltr|36||7|550||5||6|16|33|5|525||4|6|17|42|3|444|0||6|2|7||33|5|585||3|6<br>23|
|transswitch0009r|64||6|574|1|4||0|3|66|8|585||10|0|4|80|4|459|5||0||4||60|10|431|1|2|0<br>3|
|transswitch0014r|149||27|2107|3|7||1|40|158|37|1802||43|1|42|181|20|1739|23||1|3|7||48|37|2611|6|0|1<br>36|
|transswitch0030r|322||59|4913|1|5||0|122|325|57|4559||16|0<br>1|25|366|55|4041|18||0|11|1|3|19|69|5978|2|6|0<br>105|
|transswitch0039r|358||27|6066|3|3||0|6|360|27|6085||33|0|7|432|20|5755|30||0||8|3|46|27|7814|3|8|0<br>8|
|transswitch0057r|588|1|16|8566|15|||0|129|560<br>|114|6705|1|50|0<br>|30|649|56|7112|57||0|13|4||56|128|10067|17|3|0<br>131|
|transswitch0118r|1344|2|62|22221|27|7||0|329|1327<br>|238|21731|2|38|0<br>3|08|1551|132|19203|100||0|34|9|12|79|282|27930|29|3|0<br>326|
|transswitch0300r|3030|4|83|47650|41|5||0|544|2976<br>|484|45604|4|29|0<br>5|28|3491|306|39201|235||0|53|9|28|03|526|55430|47|0|0<br>538|
|transswitch2383wpr|20478|17|92|212206|121|5||0|1498|20621<br>1|697|214110|11|26|0<br>15|23|25117|1227|179768|623||0|153|3|189|94|2060|260358|138|4|0<br>1502|
|transswitch2736spr|26853|22|26|280462|116|3||0|2059|26944<br>2|201|290641|12|04|0<br>20|24|32113|1602|236137|699||0|202|0|24|63|2672|335567|166|8|0<br>1969|
|tspn05|35||2|781||2|1|7|15|36|4|775||4|17|15|34|1|707|2|1|7|1|5||35|4|1264||4|17<br>15|
|tspn08|71||4|1678||4|2|7|34|71|6|1896||5|27|34|74|2|2001|2|2|7|3|4||68|4|3662||2|27<br>34|
|tspn10|148||2|14757||2|12|8|133|150|7|12121||9|128<br>|33|146|1|11546|1|12|8|13|3||44|2|18926||0|128<br>133|
|tspn12|211||11|27560|1|2|17|2|181|210|10|23758||18|172<br>1|81|206|4|21790|4|17|2|18|2|2|16|20|34942|1|7|172<br>181|
|tspn15|257||32|27389|5|0|12|9|142|281|33|25056||41|129<br>1|42|283|11|19453|14|12|9|14|2|2|40|35|34519|2|9|129<br>142|
|unitcommit1|246||44|20230|5|0||1|25|263|54|15191||55|1|23|300|18|14905|19||1|3|0|2|14|51|15400|4|2|1<br>30|
|unitcommit2|422|1|69<br>|1117364|21|8||0|80|459<br>|153|1403553|1|83|0|86|500|129|855155|131||0|10|1|4|42|203|1319684|24|3|0<br>89|
|util|10||0|65||0||9|9|10|0|55||0|9|9|11|0|62|0||9||9||10|1|74||0|9<br>9|
|waste|248||38|3329|5|5||2|94|240|36|2908||36|2|99|246|28|2444|26||2|8|5|2|45|39|3131|3|1|2<br>88|
|watercontamination0202|439|1|32|130903|103|6|5|0|64|452<br>|149|123455|9|10|50|66|521|16|57183|81|5|0|6|7||31|132|82242|111|8|50<br>62|
|watercontamination0202r|128||46|1145|1|7||0|21|130|47|1001||20|0|4|129|45|823|15||0|1|5|1|32|50|929|1|2|0<br>0|
|watercontamination0303|837|2|20|52651|168|5|9|0|178|864<br>|216|53317|17|74|90<br>1|77|940|88|32783|415|9|0|17|9|8|11|279|35224|179|2|90<br>180|
|watercontamination0303r|189||39|5652||||0|25|194|30|4108||2|0|19|201|44|2978|16||0|1|9||66|11|4220||0|0<br>0|
|waternd1|28||5|463||4||0|13|27|9|468||9|0|13|34|3|364|2||0|1|5||31|8|629|1|4|0<br>11|
|waternd2|103||32|4455|2|8||0|59|107|34|5241||53|0|60|112|12|5086|10||0|6|3|1|00|34|5718|3|7|0<br>62|
|waterno2<br>01|46||17|1339|2|7|2|1|34|44|14|1092||27|21|33|44|14|561|18|2|1|3|3||44|16|1319|3|6|21<br>30|
|waterno2<br>02|98||56|3246|4|7|1|3|48|98|55|2871||38|13|52|100|38|1740|28|1|3|5|4||99|63|3773|7|6|13<br>52|
|waterno2<br>03|144||86|5643|13|0|1|5|72|142|85|4691|1|64|15|73|143|61|3787|88|1|5|7|6|1|38|85|5921|20|8|15<br>73|
|2<br>04|10||5|388|8|||0|82|13||855||53|20|85|14|64|41|40|2|||3||68|100|8331|1|0|20<br>85|
|waterno<br>|7|||7||||||7|99|7|||||7||77|||||||||||||
|waterno2<br>06|259|1|52|14046|12|3|1|7|130|267<br>|163|13398|2|05|17<br>|26|271|119|8017|86|1|7|13|9||58|165|13099|11|9|17<br>140|
|waterno2<br>09|402|2|21|24408|18|1|2|8|216|399<br>|223|22416|1|43|28<br>2|21|406|151|13282|128|2|8|21|8|3|97|241|20470|16|0|28<br>215|
|waterno2<br>12|532|3|04|31068|22|5|4|3|273|527<br>|301|31638|1|77|43<br>2|84|525|205|17886|194|4|3|29|0|5|26|328|29869|24|4|43<br>274|
|waterno2<br>18|801|4|56|52333|34|4|6|0|426|802<br>|460|49503|2|80|60<br>4|32|814|324|26333|222|6|0|41|2|7|87|489|47066|41|7|60<br>435|
|waterno2<br>24<br>|1105<br>|6<br>|20<br>|70969<br>|44<br>|4<br>|7<br>|2<br>|576<br>|1090<br><br>|621<br>|64758<br>|4|89<br>|72<br>5<br>|86<br>|1116<br>|416<br>|38669<br>|310<br>|7<br>|2<br>|58<br>|3<br>|10<br>|95<br>|680<br>|68732<br>|55|8<br>|72<br>601<br><br>|
|watersym1|110||18|6045||3|8|6|92|114|24|5601||3|86|89|116|12|5259|1|8|6|9|0||13|23|5332||9|86<br>87|

<!-- page 54 -->

**Table 5** continued 

||||random||||||||min–max||||||greedy (b|ase)||||||reverse g|reedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt<br>_b_|_obbt_|lvb|l|p|lpfi|ilt|iter<br>i|terfilt|_bobbt_|lvb|lp|lpfilt|iter|iterfilt<br>_b_|_obb_|_t_|lvb|lp<br>l|pfilt|iter|iterfi|ilt<br>_b_|_obbt_<br>lvb|
|watertreatnd<br>~~c~~onc|59|12|384|10|5|23|5|4|1|1|398|8|5|24|59|9|426|1||5|25|50|14|284||8|5<br>22|
|watertreatnd<br>~~f~~low|64|21|2003|35|7|47|6|4|2|2|1692|45|7|46|65|16|1794|12||7|48|64|22|2048|4|2|7<br>48|
|l<br>waterx|91|29|3788|16|2|15|8|9|3|5|3602|10|2|20|101|24|2267|2||2|17|89|44|4537|3|3|2<br>16|
|waterz|76|27|839|44|2|29|7|7|2|9|722|32|2|21|84|15|825|19||2|28|78|37|881|5|0|2<br>26|

<!-- page 55 -->

Table 6: Detailed results comparing ordering strategies at the root node on test set GO. See Table 1 for aggregated results. 

lp — number of LPs solved during OBBT lpfilt — number of LPs solved during OBBT’s filtering iter — number of LP iterations during OBBT iterfilt — number of LP iterations of OBBT’s filtering LPs _bobbt_ — number of bounds tightened by OBBT lvb — number of LVBs found by OBBT 

||||rando|m|||||||min–ma|x|||||||greedy (|base)|||||||||reverse|greedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|ite|rfilt|_bobbt_|lvb|lp|lpfi|ilt|iter|ite|rfilt|_bobbt_|l|vb|lp|lpfi|ilt<br>iter|iterfi|ilt|_bob_|_bt_||lvb||lp|lpfilt|iter|iterfilt|_bobb_|_t_<br>lvb|
|alkylation|15|2|104||0|9|11|15||1|106||0|9||11|15||3<br>87||3||9||10||15|3|98|4||9<br>11|
|alkyl|20|2|108||1|13|15|21||2|105||1|13||15|20||0<br>93||0|1|3||15||20|3|109|2|1|3<br>15|
|arki0015|2883|979|1539968|4|98|394|1940|2947|99|0|1042378|9|59|394|19|48|2917|62|6<br>515010|36|5|39|4|18|95|30|83|1132|1517341|2752|39|4<br>1862|
|arki0018|20130<br>|4894|1390320|13|05|329|14039<br>|17949|474|6|1326615|11|99|329|140|39<br>|19668|268|2<br>191737|268|2|32|9|150|21|239|42|3543|1466425|6|32|9<br>14173|
|arki0019|1274|169|3709|3|64|0|727|1233|21|2|3609|5|08|0|7|41|1547||0<br>4858||0||0|7|08|10|60|71|1768|138||0<br>554|
|arki0020|3464|410|8552|8|56|0|1792|3327|49|7|7655|10|10|0|17|88|3771||1<br>11474||1||0|17|34|23|46|627|7004|1618||0<br>1755|
|bayes2<br>10|82|38|944||14|7|63|81|4|0|818||26|7||60|89|4|4<br>638|3|5||7||62||82|49|845|21||7<br>61|
|bayes2<br>20|83|39|1486||11|7|74|84|4|4|1379||11|7||74|79|3|2<br>933|1|8||7||73||82|45|1509|19||7<br>75|
|bayes2<br>30|96|46|1956||15|7|87|98|5|2|1885||22|7||88|94|4|4<br>1072|1|7||7||88||98|56|1741|17||7<br>88|
|bayes2<br>50|84|27|3237||17|7|77|84|2|7|3233||6|7||78|87|2|4<br>1627|1|1||7||75||86|31|3379|35||7<br>72|
|bearing|23|8|310||9|4|16|21||8|380||8|4||15|23||7<br>233||2||4||16||22|6|418|2||4<br>13|
|btest14|91|11|5888||2|16|55|87||2|6287||0|16||56|95||7<br>2082||6|1|6||56||86|14|7850|28|1|6<br>54|
|camshape100|129|43|2893||1|61|117|131|4|6|783||0|61|1|20|160||0<br>483||0|6|1||98|1|28|44|4028|0|6|1<br>120|
|camshape200|246|96|7634||6|113|223|249|9|5|2193||1|113|2|27|316||0<br>973||0|11|3|1|71|2|40|94|12777|2|11|3<br>227|
|camshape400|468|201|24414||2|218|447|479|19|9|7484||6|218|4|44|626||0<br>2030||0|21|8|3|35|4|73|200|42185|1|21|8<br>447|
|camshape800|930|407|87721||10|414|874|936|40|1|22068||18|414|8|64|1244||0<br>4046||0|41|4|6|95|9|46|411|164359|11|41|4<br>875|
|catmix100|501|0|0||0|0|0|501||0|0||0|0||0|501||0<br>0||0||0||0|5|01|0|0|0||0<br>0|
|catmix200|1001|0|0||0|0|0|1001||0|0||0|0||0|1001||0<br>0||0||0||0|10|01|0|0|0||0<br>0|
|catmix400|2001|0|0||0|0|0|2001||0|0||0|0||0|2001||0<br>0||0||0||0|20|01|0|0|0||0<br>0|
|catmix800|4001|0|0||0|0|0|4001||0|0||0|0||0|4001||0<br>0||0||0||0|40|01|0|0|0||0<br>0|
|chain100|447|109|59201||0|68|302|486|10|0|40307||0|68|3|02|507|3|2<br>15186||0|6|8|3|02|3|88|115|45107|0|6|8<br>302|
|chain200|904|219|151272||2|155|603|971|20|6|104730||1|155|6|03|1010|9|2<br>25427||0|15|5|6|03|8|38|220|138530|0|15|5<br>603|
|chain50|240|55|25460||14|51|154|236|4|6|17228||8|51|1|54|263|2|2<br>8439||7|5|1|1|54|2|28|62|32074|13|5|1<br>154|
|chance|9|0|22||0|8|8|9||0|23||0|8||8|9||0<br>15||0||8||8||8|0|21|0||8<br>8|
|chem|50|4|451||2|13|39|50||4|321||1|13||40|53||6<br>237||5|1|3||39||49|5|476|1|1|3<br>40|
|elec200|20893|412|99162|129|09|0|0<br>|20782|49|2|47218<br>1|47|81|0||0<br>|20995|26|2<br>143948<br>|1207|3||0||0|206|77|625|20739|7597||0<br>0|
|elec25|423|48|5097|6|50|0|0|424|7|2|3889|9|28|0||0|438|3|4<br>5647|40|8||0||0|3|95|71|1306|485||0<br>0|
|elec50|1481|104|17299|32|56|0|0|1454|12|3|12398|35|66|0||0|1487|9|5<br>20714|375|6||0||0|14|23|106|3998|1009||0<br>0|
|etamac|53|4|181||12|8|17|57||4|200||12|8||17|56||3<br>186||9||8||17||53|4|211|12||8<br>17|
|ex14<br>1<br>1|4|0|38||0|4|4|4||0|35||0|4||4|4||0<br>30||0||4||4||4|0|46|0||4<br>4|
|ex14<br>1<br>2|10|0|108||0|4|7|10||1|118||0|4||7|10||0<br>85||0||4||7||10|1|119|0||4<br>7|
|ex14<br>1<br>3|4|0|27||0|2|4|4||0|25||0|2||4|4||0<br>25||0||2||4||4|1|13|0||2<br>4|
|ex14<br>1<br>5|20|2|68||0|16|1|21||2|44||0|16||1|21||2<br>42||0|1|6||1||22|3|56|1|1|6<br>1|
|ex14<br>1<br>6|13|1|56||2|4|7|12||1|49||2|4||7|14||0<br>32||0||4||10||13|0|94|0||4<br>9|
|ex14<br>1<br>7|72|35|1171||52|2|15|72|3|6|831||46|2||14|76|2|3<br>743|2|9||2||17||74|37|1127|39||2<br>13|
|ex14<br>1<br>8|12|0|40||0|4|9|11||0|46||0|4||9|12||0<br>41||0||4||9||11|0|73|0||4<br>9|
|ex14<br>1<br>9<br><br><br>|2<br>|0<br>|4<br>||0<br>|0<br>|0|2<br>||0<br>|4<br>||0<br>|0<br>||0|2<br>||0<br>5<br><br>||0<br>||0<br>||1||2<br>|0<br>|4<br>|0<br>||0<br>0<br>|
|ex14<br>2<br>4|83|0|56||0|6|7|83||0|82||0|6||7|82||0<br>45||0||6||7||82|0|92|0||6<br>7|
|ex14<br>2<br>7|86|0|33||0|0|4|87||0|32||0|0||4|89||0<br>47||0||0||4||85|0|40|0||0<br>4|
|ex14<br>2<br>9|24|0|256||0|13|18|26||1|258||1|13||18|23||0<br>74||0|1|3||18||23|0|258|0|1|3<br>18|
|ex2<br>1<br>10|23|0|47||0|21|22|23||0|51||0|21||2|22||0<br>37||0|2|1||22||22|0|44|0|2|1<br>22|
|ex2<br>1<br>1|6|0|5||0|0|1|6||0|6||0|0||1|6||0<br>5||0||0||1||5|0|4|0||0<br>1|
|ex2<br>1<br>7|22|0|244||0|20|20|22||0|228||0|20||20|26||0<br>249||0|2|0||20||20|0|227|0|2|0<br>20|
|ex2<br>1<br>9|11|0|44||0|10|10|12||1|48||1|10||10|19||0<br>67||0|1|0||10||10|0|48|0|1|0<br>10|
|ex3<br>1<br>1<br><br><br>|12<br>|1<br>|39<br>||1<br>|7<br>|3<br>|13<br>||0<br>|38<br>||0<br>|7<br>||2<br>|13<br>||0<br>35<br><br>||0<br>||7<br>||3<br>||12<br>|0<br>|40<br>|0<br>||7<br>3<br><br>|
|ex3<br>1<br>2|7|0|13||0|7|7|7||0|13||0|7||7|7||0<br>15||0||7||7||7|0|15|0||7<br>7|
|ex3<br>1<br>4|2|0|5||0|0|1|3||0|4||0|0||1|3||0<br>5||0||0||1||3|0|4|0||0<br>1|

<!-- page 56 -->

**Table 6** continued 

||||random||||||||min–ma|x||||||greedy (b|ase)||||||||revers|e gr|eedy||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter<br>|iterfilt|_bobbt_|lvb|l|p|lpi|filt|iter<br>|iterfilt|_bobbt_|lvb|l|p|lpi|filt<br>iter|iterfi|ilt|_bob_|_bt_|lvb||lp|lpfilt|it|er<br>|iterfil|it<br>_bobbt_<br>lvb|
|ex3pb|8|0|82|0|0|2||8||0|57|0|0|2||8||0<br>52||0||0|2||8|1|9|8|0|0<br>2|
|ex4<br>1<br>1<br><br><br>|2<br>|0<br>|20<br>|0<br>|1<br>|2<br>||2<br>||0<br>|20<br>|0<br>|1<br>|2<br><br>||2<br>||0<br>16<br><br>||0<br>||1<br>|2<br>||2<br>|0<br>|2|0<br>|0<br>|1<br>2<br><br><br>|
|ex4<br>1<br>2|1|0|0|0|0|0||1||0|0|0|0|0||1||0<br>0||0||0|0||1|0||0|0|0<br>0|
|ex4<br>1<br>3|2|0|19|0|1|1||2||0|19|0|1|1||2||0<br>8||0||1|1||2|0|1|9|0|1<br>1|
|ex4<br>1<br>4|2|0|17|0|0|2||2||0|17|0|0|2||2||0<br>16||0||0|2||2|0|1|7|0|0<br>2|
|ex4<br>1<br>5|3|0|9|0|0|0||3||0|9|0|0|0||3||0<br>9||0||0|0||4|0|1|3|0|0<br>0|
|ex4<br>1<br>6<br><br><br>|2<br>|0<br>|7<br>|0<br>|1<br>|1<br>||2<br>||0<br>|7<br>|0<br>|1<br>|1<br><br>||2<br>||0<br>11<br><br>||0<br>||1<br>|1<br>||2<br>|0<br>||7<br>|0<br>|1<br>1<br><br><br>|
|ex4<br>1<br>7|2|0|16|0|2|2||2||0|16|0||2||||0<br>20||0||2|2||2|0||6||2<br>2|
|ex4<br>1<br>9<br><br><br><br>|2<br>|0<br>|4<br>|0<br>|0<br>|2<br>||2<br>||0<br>|4<br>|0<br>|0<br>|2<br><br>||2<br>||0<br>5<br><br>||0<br>||0<br>|2<br>||2<br>|0<br>||4<br>|0<br>|0<br>2<br><br><br>|
|ex5<br>2<br>2<br>case1|5|0|20|0|3|4||5||0|19|0|3|5||5||0<br>14||0||3|3||4|0|1|7|0|3<br>4|
|ex5<br>2<br>2<br>case2|5|1|16|0|1|4||5||1|15|0|1|3||5||0<br>12||0||1|4||5|2|1|3|1|1<br>3|
|ex5<br>2<br>2<br>case3|5|0|21|0|3|4||5||0|20|0|3|5||5||0<br>14||0||3|3||4|0|1|8|0|3<br>4|
|ex5<br>2<br>4|9|2|27|2|0|1||7||1|23|2|0|2||9||0<br>32||0||0|1||6|0|3|1|0|0<br>3|
|ex5<br>2<br>5|24|4|133|3|0|12|2|7||8|129|9|0|6|2|7||7<br>159||4||0|7||27|6|12|4|5|0<br>9|
|ex5<br>3<br>2|12|6|40|9|2|6|1|3||5|33|4|2|7|1|3||3<br>37||2||2|6||14|5|4|6|8|2<br>5|
|ex5<br>3<br>3<br><br><br>|58<br>|29<br>|346<br>|79<br>|1<br>|31<br>|5<br>|9<br>||28<br>|351<br>|55<br>|1<br>|25<br><br>|5<br>|7<br>|1|0<br>324<br><br>||9<br>||1<br>|29<br>||57<br>|29<br>|44<br>|7<br>|80<br>|1<br>30<br><br><br>|
|ex5<br>4<br>2|13|2|49|2|6|8|1|3||0|42|0|6|8|1|2||0<br>46||0||6|7||11|0|4|3|0|6<br>7|
|ex5<br>4<br>3|13|1|58|1|8|6|1|4||2|53|2|8|7|1|4||1<br>60||1||8|6||15|4|6|4|5|8<br>4|
|ex5<br>4<br>4|22|4|146|3|6|7|2|4||6|136|9|6|8|2|4||3<br>148||5||6|4||23|8|15|1|12|6<br>6|
|ex6<br>1<br>2|10|1|25|0|2|7|1|0||0|26|0|2|7||9||0<br>11||0||2|7||9|2|1|5|1|2<br>7|
|ex6<br>1<br>4|14|1|88|0|3|10|1|5||1|97|0|3|8|1|3||0<br>65||0||3|10||14|2|9|4|0|3<br>9|
|ex6<br>2<br>10|83|38|1663|6|9|45|8|8||34|1530|17|9|36|9|0|2|8<br>1173||7||9|37||71|33|157|9|11|9<br>50|
|ex6<br>2<br>11<br><br><br>|36<br>|4<br>|272<br>|1<br>|6<br>|19<br>|3<br>|5<br>||5<br>|349<br>|2<br>|6<br>|18<br><br>|3<br>|7<br>||1<br>179<br><br>||0<br>||6<br>|19<br>||34<br>|3<br>|24<br>|9<br>|2<br>|6<br>16<br><br><br>|
|ex6<br>2<br>12|45|13|206|2|0|25|4|7||8|149|2|0|25|4|2|1|5<br>154||0||0|31||44|16|15|8|5|0<br>27|
|ex6<br>2<br>13|64|21|181|23|0|28|6|0||26|196|25|0|27|6|2|1|3<br>231|1|5||0|28||59|22|31|7|19|0<br>29|
|6<br>2<br>5|68|46|460|35|0|44|6|6||3|970|43||46|6|4||8<br>491|5|4||0|45||9|40|5|9|3|0<br>43|
|ex<br><br><br>ex6<br>2<br>6|26|0|304|0|19|22|2|8||0|157|0|19|22|2|7||0<br>195||0|1|9|22||27|0|37|0|0|19<br>22|
|ex6<br>2<br>7|71|21|1874|61|0|28|6|8||20|1752|60|0|27|7|3|1|1<br>1054|2|1||0|31||74|19|255|9|27|0<br>29|
|ex6<br>2<br>8|25|0|350|0|20|24|2|6||0|310|0|20|24|2|8||0<br>197||0|2|0|25||27|1|41|0|0|20<br>24|
|ex6<br>2<br>9|61|27|687|34|6|37|6|0||24|873|339|6|38|6|8|2|4<br>660|2|8||6|33||57|29|48|2|39|6<br>35|
|ex7<br>2<br>2|9|0|68|0|3|7||9||0|65|0|3|7|1|0||0<br>49||0||3|7||9|0|8|8|0|3<br>7|
|ex7<br>2<br>3|26|9|173|11|4|12|2|6||10|153|1|4|13|2|7||5<br>233||1||4|16||26|10|22|5|4|4<br>11|
|ex7<br>2<br>4|17|1|184|0|5|11|1|6||2|186|0|5|10|1|9||1<br>169||0||5|11||18|2|21|1|0|5<br>10|
|ex7<br>3<br>1|19|0|76|0|10|10|1|9||0|49|0|10|10|1|9||0<br>31||0|1|0|10||19|0|5|0|0|10<br>10|
|ex7<br>3<br>2|10|0|9|0|7|7|1|0||0|7|0|7|7|1|0||0<br>8||0||7|7||10|0||7|0|7<br>7|
|ex7<br>3<br>3|5|0|4|0|4|4||5||0|3|0|4|4||5||0<br>4||0||4|4||5|0||3|0|4<br>4|
|ex7<br>3<br>4<br><br><br>|37<br>|2<br>|23<br>|0<br>|15<br>|15<br>|3<br>|7<br>||2<br>|29<br>|1<br>|15<br>|15<br><br>|3<br>|7<br>||2<br>24<br><br>||1<br>|1|5<br>|15<br>||37<br>|2<br>|2<br>|8<br>|1<br>|15<br>15<br><br><br>|
|ex7<br>3<br>5|35|3|53|1|4|4|3|5||3|47|1|4|4|3|6||3<br>49||2||4|4||35|3|5|3|2|4<br>4|
|ex7<br>3<br>6|3|0|3|0|3|3||3||0|6|0|3|3||3||0<br>3||0||3|3||3|0|1|4|0|3<br>3|
|ex8<br>1<br>3|15|0|36|0|0|0|1|5||0|28|0||0|1|5||0<br>29||0||0|0||15|0|5|1||0<br>0|
|ex8<br>1<br>4|4|0|1|0|0|0||4||0|1|0|0|0||4||0<br>1||0||0|0||4|0||1|0|0<br>0|
|ex8<br>1<br>5<br>8<br>1<br>6|4<br>9|0<br>0|0<br>47|0<br>0|0<br>0|0<br>0|1|4<br>0||0<br>0|0<br>37|0<br>0|0<br>|0<br><br>0|1|4<br>0||0<br>0<br>0<br>40||0<br>0||0<br>0|0<br>0||4<br>0|0<br>0||0<br>1|0<br>|0<br>0<br><br>0<br>0|
|ex<br><br><br>ex8<br>1<br>7<br><br><br>|8<br>|0<br>|53<br>|0<br>|2<br>|2<br>||8<br>||0<br>|49<br>|0<br>|2<br>|2<br><br>|1<br>|0<br>||0<br>48<br><br>||0<br>||2<br>|2<br>||6<br>|0<br>|7<br>|0<br>|0<br>|2<br>2<br><br><br>|
|ex8<br>2<br>1b<br><br><br>|71<br>|0<br>|342<br>|0<br>|21<br>|26<br>|7<br>|3<br>||0<br>|298<br>|0<br>|21<br>|26<br><br>|7<br>|4<br>||0<br>246<br><br>||0<br>|2<br>|1<br>|26<br>||70<br>|0<br>|37<br>|2<br>||21<br>26<br><br><br>|
|ex8<br>2<br>2b|6332|88|40680|88|40|40|665|2|1|4|29662|104|4|40|607|4||3<br>30636|9|3||0|40|73|7|62|335|7|6|40<br>40|
|ex8<br>2<br>3b|13259|0|83246|0|77|85<br>|1552|8||0|54682|0|7|85<br>|1348|2||0<br>37854||0|7|7|85|134|21|3|648|1||77<br>85|
|ex8<br>2<br>4b|82|0|296|0|35|38|8|1||0|245|0|35|38|8|2||0<br>193||0|3|5|38||78|0|33|8|0|35<br>38|
|ex8<br>2<br>5b|2113|3|27002|3|52|54|240|1||1|22645|1|52|54|208|0||3<br>17797||3|5|2|54|25|97|1|2691|0|1|52<br>54|
|8<br>3<br>11|126|18|246|15|7|34|12|5||5|239|14||35|12|9||8<br>261||9||7|40|1|8|21|2|5|1|7<br>32|
|ex<br><br><br>ex8<br>3<br>12|98|13|158|17|7|30|9|7||0|195|15|7|34|9|8||6<br>231||6||7|38||95|7|18|2|8|7<br>26|
|ex8<br>3<br>13|142|26|341|20|7|68|14|1||38|345|37|7|66|14|9|2|6<br>314|2|0||7|65|1|33|46|33|1|44|7<br>64|
|ex8<br>3<br>1|122|13|223|16|7|37|12|6||14|264|16|7|33|12|7|1|0<br>237||9||7|38|1|27|15|26|2|14|7<br>30|
|ex8<br>3<br>5|85|11|228|12|7|34|9|2||2|228|26||39|8|8||4<br>233||5||7|33||90|14|2|1|1|7<br>34|
|ex8<br>3<br>7|117|24|203|32|7|48|12|1||28|174|36|7|45|12|3|2|3<br>259|3|0||7|48|1|25|39|21|2|48|7<br>48|

<!-- page 57 -->

**Table 6** continued 

||||rando|m|||||||min–ma|x||||||greedy (b|ase)||||||||reverse gr|eedy||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter|iterfilt|_bobb_|_t_<br>lvb|l|p|lpi|filt|iter|iterfilt|_bobb_|_t_<br>lvb|l|p|lpfi|ilt<br>iter|iterfi|ilt|_bob_|_bt_|lvb||lp|lpfilt|iter<br>|iterfil|it<br>_bobbt_<br>lvb|
|ex8<br>3<br>8|101|i<br>19|282|i<br>29||7<br>35|9|9|i<br>|i<br>17|333|i<br>27||7<br>35|10|0|i|i<br>4<br>339|i<br>|i<br>9||7|37|1|07|i<br>22|343|i<br>32|i<br><br>7<br>30|
|ex8<br>3<br>9<br><br><br>|72<br>|12<br>|127<br>|9<br>||7<br>36<br><br>|6<br>|7<br>||12<br>|145<br>|11<br>||7<br>37<br><br>|7<br>|0<br>||3<br>166<br><br>||1<br>||7<br>|38<br>||67<br>|15<br>|166<br>|13<br>|7<br>39<br><br><br>|
|ex8<br>4<br>1|21|0|249|0||6<br>7|1|7||0|242|0||7|2|2||0<br>205||0||6|7||22|0|284|0|6<br>7|
|ex8<br>4<br>2|54|30|542|20||1<br>30|5|3||34|534|22||1<br>33|5|4|2|5<br>472|2|8||1|31||66|41|883|34|1<br>27|
|ex8<br>4<br>4|39|4|425|3|1|7<br>22|3|6||4|464|2|1|7<br>22|4|3||2<br>327||2|1|7|22||37|6|573|4|17<br>22|
|ex8<br>4<br>5|19|3|260|1||3<br>3|1|7||2|203|0||3|2|5||1<br>183||0||3|3||17|3|214|0|3<br>3|
|ex8<br>4<br>6|51|5|154|4||1<br>2|5|4||9|197|13||1<br>2|5|7||3<br>113||2||1|3||50|8|179|12|1<br>2|
|ex8<br>4<br>7|105|12|7119|4|4|8<br>93|11|3||18|5500|6|4|8<br>94|11|0|1|0<br>5196||4|4|8|93|1|11|22|12595|2|48<br>94|
|ex8<br>4<br>8<br>bnd<br><br><br>|184<br>|45<br>|14545<br>|13<br>|7<br>|1<br>158<br><br>|18<br>|7<br>||46<br>|13982<br>|15<br>|7<br>|1<br>160<br><br>|20<br>|2<br>|3|1<br>5245<br><br>||8<br>|7|1<br>|159<br>|1<br>|90<br>|50<br>|19312<br>|19<br>|71<br>158<br><br><br>|
|ex8<br>5<br>1<br><br><br>|20<br>|2<br>|44<br>|0<br>||3<br>7<br><br>|2<br>|1<br>||3<br>|51<br>|0<br>||9<br><br>|2<br>|2<br>||4<br>38<br><br>||0<br>||3<br>|8<br>||19<br>|3<br>|27<br>|1<br>|3<br>8<br><br><br>|
|ex8<br>5<br>2|21|1|96|0||7|2|1||2|92|2||6|2|5||1<br>72||0||8|8||1|3|76||8<br>6|
|ex8<br>5<br>4<br>|13|1|54|1||2<br>6|1|4||2|60<br>|1||2<br>4|1|5||1<br>67||1||2|6||14|4|51|2|2<br>6|
|ex8<br>5<br>6|27|2|23|1|1|1<br>12|2|7||2|25|0|1|1<br>13|2|8||3<br>17||1|1|1|13||26|2|39|0|11<br>13|
|ex8<br>6<br>1|159|2|58|6||8<br>8|16|0||4|54|9||8<br>8|16|0||3<br>57||7||8|8|1|52|4|54|9|8<br>8|
|ex9<br>2<br>2|4|1|5|0||2<br>3||3||0|5|0||2<br>3||3||0<br>5||0||2|3||4|1|6|0|2<br>3|
|ex9<br>2<br>4|3|0|11|0||0<br>0||4||0|13|0||0||4||0<br>16||0||0|0||3|0|10|0|0<br>0|
|ex9<br>2<br>5|4|1|16|1||1<br>3||4||1|18|1||1<br>3||4||0<br>18||0||1|3||4|0|30|0|1<br>3|
|ex9<br>2<br>6|4|0|20|0||0<br>2||4||0|13|0||0<br>2||6||0<br>20||0||0|2||3|0|11|0|0<br>2|
|ex9<br>2<br>7|3|0|11|0||2<br>3||3||0|11|0||2<br>3||3||0<br>11||0||2|3||3|0|17|0|2<br>3|
|glider100|3363|674|6553|319||1<br>603|339|1|6|03|4771|162||1<br>701|339|4|59|8<br>3318|19|9||1|701|31|81|625|5072|145|1<br>606|
|glider200|6712|1348|11449|1005||1<br>1208|678|5|12|16|9216|324||1<br>1401|679|4|119|8<br>6777|39|9||1|1401|63|72|1246|10043|364|1<br>1203|
|glider400|13460|2699|21717|1517||1<br>2403<br>|1356|1|24|12|20306|643||1<br>2801<br>|1359|4|239|8<br>12991|79|9||1|2801|127|42|2506|20239|919|1<br>2403|
|glider50<br>|1673<br>|324<br>|2753<br>|135<br>||1<br>303<br><br>|168<br>|5<br>|2<br>|98<br>|2396<br>|79<br>||1<br>351<br><br>|169<br>|4<br>|29<br>|8<br>1713<br><br>|9<br>|9<br>||1<br>|351<br>|15<br>|92<br>|308<br>|2493<br>|95<br>|1<br>304<br><br><br>|
|gsg<br>0001|104|30|2071|73|5|0<br>90|10|3||27|2517|68|5|90|10|0|2|3<br>854|5|2|5|0|90|1|08|32|3209|79|50<br>90|
|hhfair|25|5|28|1||6<br>11|2|5||5|27|1||6<br>10|2|8||3<br>35||2||6|10||26|5|22|0|6<br>13|
|himmel11<br>|7<br>|0<br>|11<br>|0<br>||7<br>7<br><br>||7<br>||0<br>|11<br>|0<br>||7<br>7<br><br>||7<br>||0<br>11<br><br>||0<br>||7<br>|7<br>||7<br>|0<br>|14<br>|0<br>|7<br>7<br><br><br>|
|himmel16|15|3|85|5||0<br>0|1|6||3|88|6||0|1|8||0<br>91||0||0|0||13|0|104|0|0<br>0|
|house|9|0|14|0||6<br>8||8||0|8|0||6<br>8||8||0<br>9||0||6|8||8|1|6|0|6<br>8|
|hs62|9|0|28|0||9||9||0|20|0||9||9||0<br>22||0||8|9||9|1|28||8<br>9|
|hybriddynamic<br>~~f~~ixedcc|46|1|110|0|2|6<br>27|4|5||1|76|0|2|27|4|6||0<br>70||0|2|6|27||44|1|118|0|26<br>27|
|i<br>hybriddynamic<br>~~v~~arcc|102|9|2770|10|3|7<br>40|9|4||2|2452|1|3|7<br>40|10|7||3<br>1353||2|3|7|40||98|7|2834|24|37<br>40|
|infeas1|2830|55|3307309|19|263|1<br>2707|283|9||53|805051|12|263|1<br>2709|284|7|3|1<br>191666|1|8|263|1|2710|28|46|55|7056532|13|2631<br>2709|
|jbearing100<br>|5001<br>|0<br>|2500<br>|0<br>||0<br>0<br><br>|500<br>|1<br>||0<br>|2500<br>|0<br>||0<br>0<br><br>|500<br>|1<br>||0<br>2500<br><br>||0<br>||0<br>|0<br>|50<br>|01<br>|0<br>|2501<br>|0<br>|0<br>0<br><br><br>|
|jbearing25|1251|0|625|0||0<br>0|125|1||0|625|0||0|125|1||0<br>625||0||0|0|12|51|0|626|0|0<br>0|
|jbearing50|2501|0|1250|0||0<br>0|250|1||0|1250|0||0<br>0|250|1||0<br>1250||0||0|0|25|01|0|1251|0|0<br>0|
|jbearing75|3751|0|1875|0||0<br>0|375|1||0|1875|0||0<br>0|375|1||0<br>1875||0||0|0|37|51|0|1876|0|0<br>0|
|kall<br>circles<br>~~c~~6a|22|2|62|1||7<br>12|2|3||3|78|3||7<br>13|2|5||3<br>94||2||7|9||21|3|55|3|7<br>9|
|kall<br>circles<br>~~c~~6b|21|2|43|1||7<br>11|2|3||3|81|3||7<br>11|2|5||3<br>107||2||7|10||22|2|46|1|7<br>12|
|kall<br>circles<br>~~c~~6c|26|4|76|2||8<br>16|2|5||4|87|4||8<br>11|2|7||1<br>98||0||8|11||24|1|67|0|8<br>14|
|kall<br>circles<br>~~c~~7a|24|3|163|1||3<br>13|2|5||3|204|2||12|2|5||1<br>109||1||3|10||25|4|184|1|3<br>11|
|kall<br>circles<br>~~c~~8a|28|3|225|10||9<br>12|3|1||2|222|9||9<br>11|2|9||3<br>151||7||9|11||27|5|183|11|9<br>12|
|kall<br>circlespolygons<br>~~c~~1p12|27|7|142|2||2<br>2|2|9||4|181|2||2<br>2|2|8||4<br>164||4||2|2||28|5|190|0|2<br>2|
|kall<br>circlespolygons<br>~~c~~1p13<br><br><br>|27<br>|5<br>|179<br>|2<br>||2<br>2<br><br>|2<br>|7<br>||5<br>|191<br>|6<br>||2<br>2<br><br>|2<br>|7<br>||3<br>163<br><br>||2<br>||2<br>|2<br>||27<br>|2<br>|258<br>|0<br>|2<br>2<br><br><br>|
|kall<br>circlespolygons<br>~~c~~1p5a|93|22|882|20||1<br>1|9|9||31|840|70||1|10|0|3|9<br>700|5|9||1|1||96|13|1199|5|1<br>1|
|kall<br>circlespolygons<br>~~c~~1p5b|576|112|7315|97||0<br>1|59|2||89|6661|140||0<br>1|58|7|19|7<br>5343|24|4||0|1|5|79|92|10195|76|0<br>0|
|kall<br>circlespolygons<br>~~c~~1p6a|835|210|11086|184||0<br>1|88|1|1|33|9950|144||0<br>0|87|6|30|7<br>8928|42|8||0|1|8|57|126|15048|98|0<br>0|
|kall<br>circlesrectangles<br>c1r12|32|4|145|5||2<br>2|3|0||6|115|7||2|3|3||4<br>129||4||2|2||31|6|195|2|2<br>2|
|kall<br>circlesrectangles<br>c1r13|32|8|184|7||0<br>1|3|2||6|186|6||0<br>1|3|1||4<br>133||3||0|2||32|3|201|4|0<br>1|
|kll<br>ill<br>61|140|25|1134|25||2|14|2||9|1183|20||6|15|||2<br>1016|5|1||0|4|1|9|19|1460||0<br>2|
|a<br>crcesrectanges<br>cr<br>kall<br>circlesrectangles<br>c6r29|297|62|2650|61||0<br>4|30|9||7|2435|67||4|31|3|7|7<br>2181|7|8||0|5|3|04|37|3492|2|0<br>3|
|kall<br>circlesrectangles<br>c6r39|485|84|4927|64||0<br>4|50|6||95|4504|133||0<br>7|51|2|14|2<br>3781|15|2||0|6|4|93|68|6169|36|0<br>6|
|kall<br>congruentcircles<br>~~c~~31|11|2|27|2||7<br>8|1|1||2|30|2||7<br>8|1|1||2<br>26||2||7|8||11|3|21|3|7<br>8|
|kall<br>congruentcircles<br>~~c~~32|11|0|35|0||1<br>3|1|0||0|26|0||1<br>3|1|1||1<br>39||1||1|2||10|3|42|1|1<br>4|
|kall<br>congruentcircles<br>~~c~~41<br><br><br>|7<br>|0<br>|11<br>|0<br>||3<br>1<br><br>||7<br>||1<br>|11<br>|1<br>||3<br>1<br><br>||7<br>||0<br>9<br><br>||0<br>||3<br>|1<br>||7<br>|1<br>|13<br>|0<br>|3<br>3<br><br><br>|
|kall<br>congruentcircles<br>~~c~~42|14|3|65|4||6|1|4||3|50|4||4|1|4||4<br>42||2||2|8||13|3|57||2<br>5|

<!-- page 58 -->

**Table 6** continued 

||||random|||||||min–ma|x||||||greedy (b|ase)|||||||||reverse gr|eedy||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpfilt|iter<br>|iterfilt|_bobb_|_t_<br>lvb|l|p|lpfilt|iter<br>|iterfilt|_bobbt_|lvb|l|p<br>|lpfi|ilt<br>iter|iterfi|ilt|_bob_|_bt_|lv|b||lp|lpfilt|i<br>iter<br>|iterfil|it<br>_bobbt_<br>lvb|
|kall<br>congruentcircles<br>~~c~~51|19|i<br>5|53|i<br>6||5<br>7|1|9|i<br>5|57|i<br>7|5|8|1|9|i|i<br>5<br>47|i|i<br>5||5||8||19|i<br>6|i<br><br><br>45|i<br>6|i<br><br>5<br>8|
|kall<br>congruentcircles<br>~~c~~52<br><br><br>|15<br>|3<br>|83<br>|4<br>||3<br>5<br><br>|1<br>|6<br>|5<br>|70<br>|6<br>|3<br>|7<br>|1<br>|5<br>||4<br>53<br><br>||4<br>||3<br>||3<br>||15<br>|6<br>|79<br><br>|8<br>|3<br>5<br><br><br>|
|kall<br>congruentcircles<br>~~c~~61<br><br><br>|21<br>|4<br>|65<br>|3<br>||6<br>12<br><br>|2<br>|2<br>|7<br>|61<br>|8<br>|6<br>|12<br>|2<br>|2<br>||5<br>64<br><br>||5<br>||6<br>|1<br>|||21<br>|6<br>|49<br><br>|4<br>|6<br>10<br><br><br>|
|kall<br>congruentcircles<br>~~c~~62|19|5|87|6||5|2||8|91|21|4|1|1|||4<br>73||6||4||||8|7|112||4<br>5|
|kall<br>congruentcircles<br>~~c~~63|20|2|123|1||9<br>10|2|1|2|63|1|9|13|2|0||2<br>86||1||9||9||20|3|120|3|9<br>10|
|kall<br>congruentcircles<br>~~c~~71<br><br><br>|24<br>|4<br>|182<br>|4<br>||0<br>13<br><br>|2<br>|4<br>|6<br>|142<br>|4<br>|0<br>|13<br>|2<br>|6<br>||5<br>109<br><br>||5<br>||0<br>||7<br>||24<br>|6<br>|156<br><br>|5<br>|0<br>12<br><br><br>|
|kall<br>congruentcircles<br>~~c~~72<br>kall<br>diffcircles<br>~~1~~0|22<br>25|7<br>2|147<br>99|6<br>2||8<br>1<br>2|2<br>2|2<br>3|6<br>1|115<br>85|7<br>0|5<br>1|3<br>5|2<br>2|1<br>9||4<br>105<br>2<br>78||8<br>3||5<br>1||4||21<br>25|8<br>1|129<br><br>121|9<br>1|5<br>2<br><br>1<br>6|
|kall<br>diffcircles<br>~~5~~a|15|2|45|2||10|1|5|2|44|2|5|12|1|7||2<br>46||2||5|1|||15|2|59|2|5<br>10|
|kall<br>diffcircles<br>~~5~~b|16|0|49|0||6<br>10|1|7|0|48|0|6|9|1|8||0<br>49||0||6||9||15|2|38|1|6<br>8|
|kall<br>diffcircles<br>~~6~~|15|1|28|1||2<br>3|1|4|0|48|0|2|7|1|8||2<br>35||3||2||4||16|1|51|0|2<br>5|
|kall<br>diffcircles<br>~~7~~|17|1|38|0||2<br>8|2|1|2|51|2|2|3|2|0||3<br>54||3||2||6||18|1|72|1|2<br>5|
|kall<br>diffcircles<br>~~8~~|18|0|40|0||8<br>8|1|5|0|34|0|8|8|2|1||0<br>73||0||8||8||17|1|50|1|8<br>8|
|kall<br>diffcircles<br>~~9~~|21|0|95|0||1<br>5|2|0|0|75|0|1|4|2|4||2<br>67||2||1||3||21|1|87|1|1<br>4|
|knp3-12|58|18|587|68||0<br>0|5|8|35|526|220|0|0|6|4|3|0<br>426|17|4||0||0||51|17|575|91|0<br>0|
|knp4-24|128|5|3499|48||0|13|0|4|3626|10|0|0|18|7||1<br>2548||1||0|||1|40|6|5594|20|0<br>0|
|knp5-40|258|3|12162|4||0<br>0|27|3|9|13009|218|0|0|39|5||1<br>7223||1||0||0|2|49|20|14436|312|0<br>0|
|knp5-41|269|11|12676|73||0<br>0|26|6|16|13655|394|0|0|40|1||6<br>7873|14|8||0||0|2|45|31|14948|746|0<br>0|
|knp5-42<br>|285<br>|3<br>|16648<br>|14<br>||0<br>0<br><br>|29<br>|1<br>|5<br>|17439<br>|204<br>|0<br>|0<br>|41<br>|2<br>||1<br>9755<br><br>||3<br>||0<br>||0<br>|3<br>|09<br>|20<br>|24269<br><br>|674<br>|0<br>0<br><br><br>|
|knp5-43|281|2|16310|86||0<br>0|19|2|9|11075|51|0|0|42|4||0<br>9888||0||0||0|2|06|12|14736|254|0<br>0|
|knp5-44|222|7|16463|55||0<br>0|30|1|3|21749|4|0|0|43|4||0<br>12542||0||0||0|2|22|7|23891|162|0<br>0|
|launch|80|10|416|12|4|9<br>59|8|3|8|257|16|49|57|8|5||1<br>170||2|4|9|6|2||76|11|193|5|49<br>59|
|least<br>|18<br>|3<br>|50<br>|0<br>||0<br>6<br><br>|1<br>|6<br>|2<br>|53<br>|1<br>|0<br>|4<br>|2<br>|1<br>||3<br>58<br><br>||0<br>||0<br>||6<br>||15<br>|2<br>|49<br><br>|1<br>|0<br>5<br><br><br>|
|like|697|32|769|31||1|69|7|31|645|30|0|2|69|7|3|2<br>661|3|1||0|||7|57|91|991|0|0<br>92|
|linear|26|0|127|0|1|0<br>16|2|3|0|86|0|10|16|3|0||0<br>75||0|1|0|1|6||25|0|160|0|10<br>16|
|mathot5<br>~~7~~|2|0|15|0||1||2|0|15|0|0|1||2||0<br>8||0||0||||2|0|15|0|0<br>1|
|p<br><br>mathopt5<br>~~8~~|2|0|18|0||0<br>1||2|0|18|0|0|1||2||0<br>7||0||0||1||2|0|18|0|0<br>1|
|maxmin|150|48|886|195|6|6<br>6|15|4|54|909|146|66|8|14|8|3|9<br>709|9|5|6|6|1|0|1|74|22|815|46|66<br>11|
|methanol100|7590|0|1336|0||0<br>0|759|0|0|1526|0|0|0|759|0||0<br>199||0||0||0|75|90|0|2170|0|0<br>0|
|methanol50|3966|0|794|0||0<br>0|396|6|0|976|0|0|0|396|6||0<br>224||0||0|||39|66|0|961|0|0<br>0|
|minlphi|19|3|63|1||7<br>5|1|8|4|61|0|7|4|1|8||5<br>44||1||7||5||19|3|88|1|7<br>5|
|oaer|4|0|12|0||2<br>4||4|0|7|0|2|4||4||0<br>13||0||2||4||4|0|6|0|2<br>4|
|pindyck|174|26|10199|0|11|2<br>124|17|4|26|7222|0|112|124|17|4|2|6<br>2862||0|11|2|12|4|1|74|26|8538|0|112<br>124|
|pinene50|1226|0|1233|0||0<br>0|122|6|0|1233|0|0|0|122|6||0<br>1233||0||0||0|12|26|0|1233|0|0<br>0|
|pointpack04|12|5|25|5||2<br>5|1|3|3|31|4|2|4|1|4||0<br>27||0||2||4||12|4|32|4|2<br>4|
|pointpack06|18|7|39|6||1<br>5|2|0|5|53|6|1|6|2|1||3<br>38||1||1||8||16|5|67|4|1<br>5|
|pointpack08|22|3|75|1||0<br>6|2|2|11|59|5|0|8|2|5||6<br>61||3||0||||23|9|90|3|0<br>10|
|pointpack10|29|10|86|9||0<br>8|2|6|12|70|6|0|8|3|1|1|3<br>62||9||0|1|2||33|18|126|29|0<br>6|
|pointpack12|34|17|95|16||0<br>14|3|6|20|94|10|0|15|4|0|1|9<br>97|1|6||0|1|3||36|17|109|19|0<br>12|
|pointpack14|40|17|105|10||18|4|1|21|105|16|0|16|4|5|2|2<br>107|2|3||0|1|||39|22|94|24|0<br>9|
|portfol<br>~~b~~uyin|12|1|69|0||7<br>12|1|3|2|84|2|7|10|1|3||1<br>73||2||7|1|0||11|1|98|0|7<br>11|
|powerflow0009r<br>owerflow0014r|64<br>124|1<br>16|350<br>1600|1<br>22||0<br>2<br><br>17|6<br>12|3<br>9|3<br>11|374<br>1616|3<br>2|0<br>1|2<br>16|8<br>14|6<br>8|1|3<br>315<br>4<br>1198||3<br>6||0<br>1|1|2<br>|1|56<br>08|4<br>17|509<br><br>1523|4<br>|0<br>2<br><br>1<br>16|
|pl<br>powerflow0030r|218|4|1488|3||0<br>6|21|6|2|1525|1|0|8|29|1||2<br>1334||3||0||7|2|03|5|1937|2|0<br>8|
|l<br>powerflow0039r|339|0|2218|0||0<br>3|33|2|3|1969|3|0|4|44|1||2<br>1720||1||0||4|2|73|4|2526|4|0<br>3|
|l<br>powerflow0057r|457|47|6459|40||0<br>42|43|7|44|6288|22|0|41|52|2|3|6<br>4962|1|1||0|4|0|4|13|60|7746|39|0<br>36|
|powerflow0118r|1041|91|19254|34||0<br>96|103|8|77|19913|30|0|87|127|7|5|4<br>17492|2|1||0|10||9|76|95|25292|39|0<br>95|
|l<br>powerflow0300r|2498|229|45803|95||0<br>238|248|7|218|44621|87|0|243|310|1|16|6<br>39841|4|7||0|25|7|23|45|249|55851|129|0<br>238|
|l<br>powerflow2383wpr|17314|305|85369|201||0<br>502<br>|1714|0|273|92481|156|0|526<br>|2307|6|28|0<br>74025|16|8||0|53|8|137|06|385|119174|268|0<br>494|
|owerflow2736sr|20515|556|84288|356||872<br>|2049|8|460|92504|263|0|888<br>|2763|8|55|3<br>70238|28|3||0|91||165|56|744|105515|575|0<br>850|
|plp<br>prob06|2|0|6|0||2<br>2||2|0|6|0|2|2||3||0<br>6||0||2||2||2|0|2|0|2<br>2|
|process|16|2|119|0||8<br>10|1|6|2|164|0|8|10|1|6||1<br>101||0||8|1|0||16|2|195|0|8<br>10|
|procsyn|23|0|51|0||1<br>0|2|8|1|56|1|1|0|3|2||0<br>88||0||1||0||29|0|87|0|1<br>0|
|prolog<br>|8<br>|0<br>|60<br>|0<br>||4<br>4<br><br>||8<br>|0<br>|61<br>|0<br>|4<br>|4<br>||9<br>||0<br>50<br><br>||0<br>||4<br>||4<br>||7<br>|0<br>|42<br><br>|0<br>|4<br>4<br><br><br>|
|qp3|147|1|350|1|11|129|14|9|1|351|1|114|133|14|5||1<br>258||0|11|4|13||1|46|1|366|0|114<br>129|

<!-- page 59 -->

**Table 6** continued 

|||||random||||||||min–ma|x|||||||greedy (b|ase)||||||||revers|e gr|eedy||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpi|filt|iter<br>i|terfilt|_bobbt_|lvb|l|p<br>|lpi|filt|iter<br>|iterfilt|_bobbt_|l|vb|l|p|lpfi|ilt<br>iter|iterfi|ilt|_bob_|_bt_|lvb||lp|lpfilt|it|er<br>|iterfil|it<br>_bobbt_<br>lvb|
|rocket100|1143|i<br>5|i<br>30|4368|i<br>428|1|283|132|7|i<br>40|i<br>9|2030|i<br>257|1|3|20|111|4|i<br>10|i<br>8<br>2782|i<br>19|i<br>2||1|104|10|47|i<br>466|264|2|i<br>140|i<br><br>1<br>369|
|rocket200<br>|2338<br>|10<br>|18<br>|8855<br>|601<br>|1<br>|703<br>|233<br>|8<br><br>|71<br>|0<br>|5161<br>|824<br>|1<br>|4<br><br>|31<br>|244<br>|3<br>|43<br>|9<br>4550<br><br>|20<br>|5<br>||1<br>|432<br>|20<br>|25<br>|945<br>|548<br>|6<br>|297<br>|1<br>744<br><br><br>|
|rocket400<br>|4450<br>|22<br>|66<br>|12444<br>|1194<br>|1<br>|1313<br>|562<br>|3<br>1<br>|93<br>|4<br>|7578<br>|1102<br>|1<br>|12<br><br>|92<br>|474<br>|8<br>|74<br>|5<br>10075<br><br>|94<br>|8<br>||1<br>|714<br>|41<br>|96<br>|2054<br>|1089<br>|3<br>|697<br>|1<br>1495<br><br><br>|
|rocket50|611|2|7|2375|155|1|150|65|6|1|7|1028|127||1|4|56|0||4<br>1359|5|5||1|50|5|08|215|12|6|6|1<br>181|
|hiri|21||0|16|0|0|0|2|1||0|15|0|||0|2|1||0<br>19||0||0|0||24|2||9||0<br>0|
|spog<br>st<br>~~b~~paf1a|13||0|19|0|13|13|1|4||0|24|0|13||13|1|4||0<br>19||0|1|3|13||13|0|2|2|0|13<br>13|
|st<br>~~b~~sj2|5||0|12|0|4|4||5||0|8|0|4||4||5||0<br>9||0||4|4||5|0|1|1|0|4<br>3|
|~~b~~4|7||0|9|0|6|6||7||0|8|0|||6||7||0<br>6||0||6|6||6|0||7||6<br>6|
|st<br>sj|||||||||||||||||||||||||||||||||
|st<br>~~e~~03<br>|16<br>||3<br>|167<br>|1<br>|8<br>|10<br>|1|6<br>||2<br>|146<br>|1<br>|8<br>||10<br>|1|6<br>||2<br>126<br><br>||1<br>||8<br>|10<br>||15<br>|2<br>|21<br>|2<br>|0<br>|8<br>10<br><br><br>|
|st<br>~~e~~04<br><br>|7<br>||1<br>|64<br>|1<br>|2<br>|5<br>||7<br>||2<br>|69<br>|2<br>|2<br>||5<br>||7<br>||1<br>83<br><br>||1<br>||2<br>|5<br>||9<br>|3<br>|5<br>|3<br>|2<br>|2<br>5<br><br><br>|
|st<br>~~e~~05|8||1|11|0|5|5||8||1|11|0|||5||8||2<br>10||0||5|5||8|1||5||5<br>5|
|st<br>~~e~~07|5||0|16|0|1|3||5||0|12|0|1||3||5||0<br>17||0||1|3||6|1|2|1|1|1<br>4|
|st<br>~~e~~08|4||0|8|0|4|4||4||0|7|0|4||4||4||0<br>7||0||4|4||4|0|1|0|0|4<br>4|
|st<br>~~e~~09|4||0|3|0|4|4||4||0|2|0|4||4||4||0<br>2||0||4|4||4|0||4|0|4<br>4|
|st<br>~~e~~11|4||1|4|0|0|0||4||1|3|0|0||0||4||1<br>2||0||0|0||4|1||3|0|0<br>0|
|st<br>~~e~~16|15||1|53|0|9|7|1|4||1|57|0|9||7|1|6||0<br>72||0||9|6||15|1|8|5|0|9<br>6|
|st<br>~~e~~19|4||1|15|1|0|0||4||1|17|1|0||0||4||0<br>17||0||0|0||4|1|1|5|1|0<br>0|
|st<br>~~e~~22<br>st<br>~~e~~24|4<br>3||0<br>0|5<br>3|0<br>0|3<br>3|3<br>3||4<br>3||0<br>0|4<br>3|0<br>0|3<br>3||3<br>3||4<br>3||0<br>3<br>0<br>2||0<br>0||3<br>3|3<br>3||4<br>3|0<br>0||6<br>3|0<br>0|3<br>3<br><br>3<br>3|
|st<br>~~e~~25|7||0|13|0|6|2||7||0|16|0|6||2||8||0<br>18||0||6|2||7|0|2|2|0|6<br>2|
|st<br>~~e~~26|4||1|3|0|2|4||4||1|2|0|2||4||4||1<br>2||0||2|4||4|1||3|0|2<br>4|
|st<br>~~e~~28|7||0|11|0|7|7||7||0|11|0|7||7||7||0<br>11||0||7|7||7|0|1|4|0|7<br>7|
|st<br>~~e~~30|7||0|25|0|2|2||7||0|36|0|2||2||7||0<br>29||0||2|2||6|0|2|8|0|2<br>2|
|st<br>~~e~~33|5||0|14|0|1|3||5||0|10|0|1||4||5||0<br>14||0||1|3||5|0|1|9|0|1<br>3|
|st<br>~~e~~41|17||3|59|3|11|15|1|6||4|67|5|11||15|1|7||1<br>52||0|1|1|15||16|3|10|5|3|11<br>15|
|st<br>~~f~~7a|21||0|225|0|20|20|2|2||0|239|0|2||0|2|8||0<br>235||0|2|0|20||20|0|22|0||20<br>20|
|p<br>st<br>~~f~~p7b<br><br>|21<br>||0<br>|235<br>|0<br>|20<br>|20<br>|2<br>|2<br>||0<br>|235<br>|0<br>|20<br>||20<br>|2<br>|4<br>||0<br>224<br><br>||0<br>|2<br>|0<br>|20<br>||20<br>|0<br>|22<br>|8<br>|0<br>|20<br>20<br><br><br>|
|st<br>~~f~~p7c|21||0|225|0|20|20|2|2||0|239|0|2||0|2|8||0<br>235||0||0|20||20|0|2|0||20<br>20|
|st<br>~~f~~p7d|21||0|225|0|20|20|2|2||0|239|0|20||20|2|8||0<br>235||0|2|0|20||20|0|22|0|0|20<br>20|
|st<br>~~f~~p7e|22||0|244|0|20|20|2|2||0|228|0|20||20|2|6||0<br>249||0|2|0|20||20|0|22|7|0|20<br>20|
|st<br>~~g~~lmp<br>fp1|4||0|13|0|4|2||4||0|12|0|4||2||4||0<br>5||0||4|2||4|0|1|3|0|4<br>2|
|st<br>~~g~~lmp<br>fp2|3||0|10|0|3|2||3||0|10|0|3||2||3||0<br>12||0||3|2||3|0|1|0|0|3<br>2|
|st<br>~~g~~lmp<br>fp3|4||0|35|0|3|0||4||0|27|0|3||0||4||0<br>13||0||3|0||4|0|3|5|0|3<br>0|
|st<br>~~g~~lmp<br>kk90|3||0|3|0|3|3||3||0|3|0|3||3||3||0<br>5||0||3|3||3|0||3|0|3<br>3|
|st<br>~~g~~lmp<br>kk92|4||0|26|0|2|3||4||0|19|0|2||3||4||0<br>18||0||2|3||4|0|2|6|0|2<br>3|
|st<br>~~g~~lmp<br>kky|3||0|4|0|3|3||3||0|4|0|3||3||3||0<br>6||0||3|3||3|0||4|0|3<br>3|
|st<br>~~g~~lmp<br>ss1|3||0|7|0|2|2||3||0|7|0|2||2||3||0<br>7||0||2|2||3|0||4|0|2<br>2|
|st<br>~~g~~lmp<br>ss2|3||0|3|0|3|3||3||0|3|0|3||3||3||0<br>5||0||3|3||3|0||8|0|3<br>3|
|st<br>~~i~~qpbk1|16||0|175|0|2|7|1|5||1|122|0|2||7|1|5||0<br>99||0||2|6||15|0|22|8|0|2<br>7|
|st<br>~~i~~qpbk2<br>|16<br>||0<br>|151<br>|0<br>|2<br>|7<br>|1<br>|6<br>||0<br>|119<br>|0<br>|2<br>||7<br>|1<br>|6<br>||0<br>66<br><br>||0<br>||2<br>|7<br>||14<br>|0<br>|18<br>|5<br>|0<br>|2<br>7<br><br><br>|
|st<br>~~j~~cbpaf2|13||0|52|0|12|12|1|3||0|77|0|12||12|1|6||1<br>57||1|1|2|12||12|0|7|5|0|12<br>12|
|st<br>~~p~~an1|5||0|13|0|1|4||5||0|10|0|1||4||5||0<br>6||0||1|4||5|0|1|3|0|1<br>4|
|st<br>h14|4||0|4|0|4|4||4||0|4|0|||4||4||0<br>4||0||4|4||4|0||4||4<br>4|
|~~p~~<br>st<br>~~p~~h15|7||0|23|0|4|4||7||0|19|0|4||4||7||0<br>13||0||4|4||6|0|1|4|0|4<br>4|
|st<br>~~p~~h1|7||0|13|0|4|6||7||0|14|0|4||6||7||0<br>10||0||4|6||8|0|1|6|0|4<br>6|
|t<br>h20|3||0|9|0|3|2||3||0|7|0|||2||3||0<br>7||0||3|2||3|0||7||3<br>2|
|s<br>~~p~~<br>st<br>~~p~~h2|7||0|13|0|4|5||7||0|14|0|4||6||7||0<br>10||0||4|6||8|0|1|5|0|4<br>6|
|st<br>~~p~~h3|5||0|7|0|5|5||5||0|8|0|5||5||5||0<br>7||0||5|5||5|0|1|0|0|5<br>5|
|h|4|||||4|2||4|||||||2||4||4||||4|2||4|||||4<br>2|
|st<br>~~p~~ex|||0|7|0||||||0|6|0|||||||0<br>||0||||||0||8|||
|st<br>c-m0|3||0|3|0|2|0||3||0|3|0|2||0||3||0<br>3||0||2|0||4|0||5||2<br>0|
|~~q~~p<br>st<br>~~q~~pc-m1|8||0|33|0|6|6||8||0|41|0|6||6||9||0<br>33||0||6|6||7|0|3|5|0|6<br>6|
|st<br>~~q~~pc-m3a|11||0|158|0|1|8|1|3||1|118|2|1||7|1|3||0<br>98||0||1|6||14|3|12|0|9|1<br>5|
|st<br>~~q~~pc-m3b|17||6|160|48|7|10|1|7||6|164|48|7||10|1|7||6<br>148|3|6||7|9||11|0|10|7|0|7<br>9|
|st<br>~~q~~pk1<br><br>|3<br>||0<br>|4<br>|0<br>|2<br>|0<br>||3<br>||0<br>|4<br>|0<br>|2<br>||0<br>||3<br>||0<br>4<br><br>||0<br>||2<br>|0<br>||4<br>|0<br>||7<br>|0<br>|2<br>0<br><br><br>|
|st<br>~~q~~pk2|7||0|27|0|0|6||7||0|15|0|||6|1|0||1<br>27||0||0|6||6|0|2|5||0<br>6|

<!-- page 60 -->

**Table 6** continued 

|||||random|||||||||min–ma|x||||||greedy (b|ase)|||||||reverse gr|eedy|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|lp|lpi|filt|iter<br>|ite|rfilt|_bobbt_|lvb|l|p|lpfi|ilt|iter<br>|ite|rfilt|_bobbt_|lvb|lp<br>l|pfilt|iter|iterfi|ilt|_bob_|_bt_|lvb|lp|lpfilt|iter<br>|iterfilt|i<br>_bobb_|_t_<br>lvb|
|st<br>~~q~~pk3|12||0|64||0|0|11|1|2||0|90||0|0|11|21|1|80||0||0|11|12|1|88|0||0<br>11|
|st<br>~~r~~v1|12||0|35||0|10|12|1|2||0|33||0|10|12|12|0|25||0|1|0|12|12|0|31|0|1|0<br>12|
|st<br>~~r~~v2|23||0|148||0|21|21|2|2||0|157||0|21|21|24|0|130||0|2|1|21|21|0|139|0|2|1<br>21|
|st<br>~~r~~v3|25||1|223||0|20|23|2|4||1|226||0|20|23|28|1|174||0|2|0|23|24|1|220|0|2|0<br>23|
|st<br>~~r~~v7|35||0|329||0|29|32|3|3||0|333||0|29|32|37|0|294||0|2|9|32|33|0|344|0|2|9<br>32|
|st<br>~~r~~v8|44||0|697||0|39|43|4|3||0|668||0|39|43|47|0|637||0|3|9|43|43|0|763|0|3|9<br>43|
|st<br>~~r~~v9|52||0|690||0|42|50|5|3||0|776||0|42|50|58|0|632||0|4|2|50|51|0|718|0|4|2<br>50|
|st<br>~~z~~|5||0|12||0|5|4||5||0|8||0|5|4|6|0|10||0||5|4|5|0|8|0||5<br>4|
|supplychainp1<br>020306|15||0|255||0|7|7|1|5||0|264||0|7|7|15|0|262||0||7|8|15|0|225|0||7<br>7|
|syn05m|4||0|29||0|3|4||4||0|31||0|3|4|4|0|27||0||3|4|4|0|21|0||3<br>4|
|tricp|65||1|255||1|20|20|6|2||1|203||1|20|20|71|0|108||0|2|0|20|54|0|457|0|2|0<br>20|
|wall|16||0|1||0|0|0|1|6||0|1||0|0|0|16|0|1||0||0|0|16|0|1|0||0<br>0|
|wastewater02m1|12||1|36||0|9|12|1|2||0|45||0|9|12|13|0|67||0||9|11|12|1|46|0||9<br>12|
|wastewater02m2|15||6|110||0|1|13|1|5||6|78||0|1|14|15|3|95||0||1|15|15|8|66|0||1<br>15|
|wastewater04m1|18||5|61||1|6|13|1|8||6|88||6|6|16|18|4|109||0||6|15|18|6|72|4||6<br>14|
|wastewater04m2|23||7|108||3|10|16|2|3||6|110||1|10|19|23|5|97||2|1|0|18|23|6|139|0|1|0<br>17|
|wastewater05m1|25||5|124||4|3|12|2|6||4|123||2|3|14|26|2|199||0||3|13|25|4|98|2||3<br>12|
|wastewater05m2|43||18|1329||22|6|32|4|2|2|0|1185||12|6|33|43|9|1089|2|7||6|30|44|24|1170|36||6<br>33|
|wastewater11m1|74||4|1517||12|58|65|7|4||5|1703||21|58|64|75|3|1750||5|5|8|65|74|4|1579|22|5|8<br>65|
|wastewater11m2|88||25|3232||7|6|68|8|9|2|5|2253||9|6|70|89|16|3081||6||6|66|89|39|2267|48||6<br>74|
|wastewater12m1|135||4|3669||6|112|118|13|5||3|3162||3|112|120|133|3|6463||4|11|2|117|135|5|3028|6|11|2<br>121|
|wastewater12m2|153||38|4630||48|10|130|15|5|3|6|7079||18|10|120|154|21|6559|1|4|1|0|131|154|56|5080|89|1|0<br>133|
|wastewater13m1|277||7|10020||28|246|255|27|7||7|9872||12|246|253|276|4|12608||2|24|6|258|275|5|9531|14|24|6<br>257|
|wastewater13m2|284||38|16925||26|13|226|28|3|3|2|15941||48|13|222|282|10|20279|1|2|1|3|228|280|63|10043|136|1|3<br>261|
|wastewater14m1|50||6|978||24|30|42|5|2||7|932||13|30|42|51|3|971||0|3|0|42|50|5|902|9|3|0<br>44|
|wastewater14m2|51||11|2766||13|13|47|5|1|1|0|2406||8|13|43|51|6|3228||7|1|3|40|51|13|2553|8|1|3<br>48|
|wastewater15m1|28||3|276||0|12|21|2|8||3|309||0|12|22|28|3|381||1|1|2|22|29|7|378|23|1|2<br>21|
|wastewater15m2|37||11|1168||4|13|35|3|8|1|2|1061||7|13|34|37|6|1232||7|1|3|33|37|13|1373|16|1|3<br>32|
|waterund01|37||11|440||16|14|18|4|0|1|6|499||31|14|20|41|10|495|2|1|1|4|18|39|17|663|30|1|4<br>15|
|waterund08|88||23|4013||40|34|52|8|7|2|7|4045||36|34|54|98|21|2877|3|7|3|4|50|88|31|3751|55|3|4<br>45|
|waterund11|52||13|918||17|20|27|5|4|1|6|836||14|20|30|54|9|904||8|2|0|27|50|14|1128|14|2|0<br>24|
|waterund14|124||45|4303||84|41|62|13|4|5|4|4162|1|52|42|60|140|19|3434|2|5|4|2|67|112|45|4406|80|4|2<br>60|
|waterund17|68||26|1647||24|25|41|7|2|2|4|1648||35|25|40|78|10|1601|2|2|2|5|42|72|35|1580|52|2|5<br>41|
|waterund18|52||14|814||14|21|28|5|3|1|5|1000||20|21|27|62|12|876|1|2|2|1|31|51|20|1086|22|2|1<br>26|
|waterund22|120||46|2412||58|32|53|12|4|5|0|2361|1|00|32|54|128|32|2698|6|4|3|2|49|116|50|2717|78|3|51|
|waterund25|89||28|3789||47|34|44|10|1|3|4|4154||57|34|46|103|15|4021|2|3|3|4|47|96|36|5075|68|3|4<br>47|
|waterund27|289|1|07|57259|2|86|105|144|30|5|12|1|61276|2|93|105|141|321|91|61193|19|8|10|5|148|302|126|59765|496|10|5<br>140|
|waterund28|751|1|75|1103181|1|17|254|484|74|8|18|6|1121567|2|79|254|481|950|57|923371|4|8|25|4|488|759|193|1065053|147|25|4<br>494|
|waterund32|668|1|40|179095|1|84|180|374|66|3|15|0|147944|2|06|180|367|741|94|150635|15|9|18|0|360|675|128|180056|184|18|0<br>336|
|waterund36|289|1|03|57248|2|74|101|129|28|4|9|7|46912|2|79|101|135|334|84|54394|25|2|10|1|133|291|101|53513|210|10|1<br>133|
|weapons|183||41|2933||58|0|80|16|9|3|2|2777||20|0|78|182|37|2143|3|8||0|69|166|37|2503|28||0<br>67|

<!-- page 61 -->

#### **A.2 Tree Experiments** 

59

<!-- page 62 -->

Table 7: Detailed results comparing SCIP without OBBT, SCIP with OBBT only, and SCIP with OBBT and LVB propagation over MINLPLib2 instances with integral variables after presolving. See Table 2 for aggregated results. 

|_n_— number of branch-and-b<br>_t_ — total running time<br>_tobbt_ — time used by OBBT<br>lp — LPs solved by OBBT<br>_bobbt_ — bounds tightened by<br>lvb — LVBs found by OBB<br>_t_lvb — time used by LVB pro<br>_b_lvb — bounds tightened by|ound nodes<br>OBBT<br>T<br>pagation<br>LVB propagation||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||SCIP pl|ain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|alan|3|0.1|4|0.1|0.00|34|8|4|0.0|0.00|0.00|8|0|9|
|batch|8|0.2|16|0.3|0.01|259|16|16|0.2|0.02|0.01|16|72|24|
|batch0812|4|0.3|4|0.4|0.03|449|82|3|0.5|0.02|0.00|74|30|85|
|batch0812<br>~~n~~c|911|2.2|792|1.9|0.13|717|77|592|2.0|0.15|0.00|69|906|111|
|batchdes|1|0.1|1|0.0|0.00|55|9|1|0.1|0.01|0.00|9|7|14|
|batchs101006m|1631|9.8|2008|10.3|0.14|608|19|1584|9.2|0.14|0.04|19|963|25|
|batchs121208m|3852|17.6|3378|14.8|0.59|2629|23|3094|13.0|0.59|0.01|23|1897|48|
|batchs151208m|3932|28.2|2797|19.2|0.47|4439|35|5151|31.1|0.54|0.02|35|2036|75|
|batchs201210m|11277|60.8|6267|33.4|0.73|6477|33|7189|39.4|0.73|0.02|33|3593|78|
|blend029|29046|12.0|21241|9.6|0.02|305|2|33150|13.1|0.02|0.06|2|3974|18|
|blend721|1073801|717.4|1536191|1013.7|0.22|1739|0|580639|375.0|0.21|0.95|0|25950|61|
|carton7|595797|459.1|499975|367.8|0.14|2031|4|318913|229.8|0.13|0.53|4|2761|11|
|clay0203h|102|2.3|626|3.5|0.44|3469|0|2991|5.7|0.60|0.01|0|4472|233|
|clay0203m|20|0.2|20|0.2|0.01|128|0|20|0.2|0.01|0.01|0|0|0|
|clay0204h|1172|13.4|1172|13.6|0.75|3342|0|1021|11.9|0.75|0.00|0|4326|328|
|clay0204m|1086|1.2|1143|1.1|0.01|176|0|1145|1.2|0.01|0.00|0|1|1|
|clay0205h|12475|103.2|14493|112.0|1.31|6806|0|13605|131.5|1.51|0.10|0|49273|381|
|clay0205m|8107|3.9|8635|4.2|0.01|255|0|8717|4.0|0.01|0.01|0|0|1|
|clay0303h|395|6.8|395|7.1|0.46|4162|0|395|7.4|0.45|0.01|0|890|315|
|clay0303m|23|0.3|23|0.3|0.00|133|0|23|0.3|0.01|0.00|0|2|1|
|clay0304h|30328|412.8|26806|411.2|1.90|16058|0|18802|275.4|2.00|0.07|0|54488|414|
|clay0304m|535|1.0|610|1.1|0.01|195|0|652|0.9|0.01|0.00|0|3|4|
|clay0305h|9917|201.0|9415|216.8|3.73|22875|0|12022|276.9|3.67|0.06|0|5733|532|
|clay0305m|9493|5.3|9527|5.2|0.02|280|0|9537|5.3|0.01|0.00|0|0|1|
|crudeoil<br>~~l~~ee1<br>~~0~~5|8|1.1|12|1.2|0.24|1613|34|3|1.3|0.39|0.00|34|3|52|
|crudeoil<br>~~l~~ee1<br>~~0~~6<br><br><br>|43<br>|2.0<br>|42<br>|2.8<br>|0.52<br>|2310<br>|21<br>|45<br>|2.9<br>|0.63<br>|0.00<br>|21<br>|53<br>|64<br>|
|crudeoil<br>~~l~~ee1<br>~~0~~7|56|4.0|40|5.5|0.75|3235|25|46|5.5|0.67|0.00|25|59|78|
|crudeoil<br>~~l~~ee1<br>~~0~~8|176|7.8|153|8.8|1.06|3416|32|161|9.0|1.06|0.00|32|175|96|
|crudeoil<br>~~l~~ee1<br>~~0~~9|52|7.3|33|8.3|1.39|4531|35|35|9.0|1.42|0.01|35|87|100|
|crudeoil<br>~~l~~ee1<br>~~1~~0|66|8.7|165|17.2|2.30|6101|43|165|18.6|2.46|0.02|43|257|117|
|crudeoil<br>~~l~~ee2<br>~~0~~5|12|2.0|12|4.9|2.53|11746|92|18|4.6|2.50|0.00|103|25|248|
|crudeoil<br>~~l~~ee2<br>~~0~~6|157|10.0|250|14.1|3.27|10239|55|257|14.1|3.55|0.00|55|337|119|
|crudeoil<br>~~l~~ee2<br>~~0~~7|192|11.0|330|17.8|4.95|10292|63|301|19.3|4.99|0.00|63|242|141|
|crudeoil<br>~~l~~ee2<br>~~0~~8|543|22.9|345|26.9|7.45|13794|74|455|27.9|7.69|0.02|74|229|174|
|crudeoil<br>~~l~~ee2<br>~~0~~9|517|28.6|730|39.6|13.14|17313|86|666|39.5|13.07|0.02|86|827|199|
|crudeoil<br>~~l~~ee2<br>~~1~~0|685|35.4|596|40.5|13.87|16925|97|775|52.4|13.83|0.01|97|483|229|
|crudeoil<br>~~l~~ee3<br>~~0~~5|409961|506.2|335361|430.6|1.48|5369|120|535451|692.0|1.50|7.57|120|1453824|192|
|crudeoil<br>~~l~~ee4<br>~~0~~5|43|4.0|66|6.4|2.23|8398|75|99|6.9|2.35|0.00|75|47|134|
|crudeoil<br>~~l~~ee4<br>~~0~~6|83|10.2|5|16.5|5.33|7834|100|5|15.7|5.13|0.00|100|3|165|
|crudeoil<br>~~l~~ee4<br>~~0~~7|88|9.8|195|26.8|9.24|13056|116|412|28.4|9.26|0.01|116|729|201|
|crudeoil<br>~~l~~ee4<br>~~0~~8|91|19.8|218|36.2|10.85|8190|109|303|33.6|10.15|0.01|109|190|213|
|crudeoil<br>~~l~~ee4<br>~~0~~9|128|24.9|83|42.5|16.56|13255|113|101|44.8|16.52|0.00|113|98|235|
|crudeoil<br>~~l~~ee4<br>~~1~~0|451|43.5|243|58.2|22.67|20971|156|383|59.1|23.02|0.00|156|491|294|
|crudeoil<br>~~l~~i06|92305|966.2|51531|526.2|1.67|5289|14|44145|512.5|1.67|0.02|14|5949|24|

<!-- page 63 -->

**Table 7** continued 

||SCIP p|lain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|du-opt|1808|2.8|1364|2.1|0.01|181|4|1323|2.6|0.00|0.02|4|295|5|
|du-opt5|64|0.5|66|0.5|0.00|163|4|57|0.5|0.00|0.01|4|35|5|
|edgecross10-060<br>|42081<br>|79.0<br>|42081<br>|79.1<br>|0.09<br>|1368<br>|0<br>|42081<br>|79.6<br>|0.09<br>|0.02<br>|0<br>|0<br>|0<br>|
|edgecross14-039|28597|505.2|28579|508.6|0.42|5040|0|28579|505.2|0.42|0.04|0|0|0|
|elf|477|0.8|477|1.0|0.01|283|0|350|0.8|0.00|0.00|0|283|6|
|eniplac|232|1.2|232|1.1|0.01|397|0|232|1.2|0.01|0.00|0|54|21|
|enpro48pb|20|1.0|34|1.1|0.10|1127|32|32|1.2|0.14|0.01|33|25|44|
|enpro56pb|1318|3.0|546|2.1|0.08|547|8|563|2.3|0.09|0.01|8|93|14|
|ex1224|4|0.1|1|0.2|0.00|76|4|1|0.1|0.00|0.00|4|5|6|
|ex1243|131|1.1|131|1.1|0.00|57|0|135|1.1|0.00|0.00|0|81|15|
|ex1244|4154|4.4|3473|5.6|0.01|228|2|3306|5.8|0.01|0.01|2|855|10|
|ex1263|276|07|467|08|002|401|12|371|06|003|000|12|335|30|
|ex1263a|67|.<br>0.1|728|.<br>0.9|.<br>0.00|53|12|188|.<br>0.3|.<br>0.00|.<br>0.00|12|178|15|
|ex1264|253|0.6|153|0.4|0.00|154|8|103|0.2|0.00|0.00|8|112|14|
|ex1264a|66|0.1|137|0.1|0.00|61|9|145|0.2|0.01|0.01|9|118|12|
|ex1265|98|0.3|224|0.7|0.01|190|6|294|0.9|0.01|0.00|6|167|17|
|ex1265a|40|0.1|78|0.2|0.01|109|12|74|0.1|0.00|0.00|12|57|14|
|ex1266|339|1.0|289|1.2|0.08|1340|23|99|1.0|0.08|0.03|23|145|49|
|ex1266a|5|0.1|121|0.2|0.00|115|21|153|0.5|0.00|0.00|21|138|23|
|ex4|14|0.7|14|0.7|0.03|287|8|11|0.7|0.02|0.00|7|11|19|
|fac1|2|0.1|2|0.1|0.00|149|0|2|0.1|0.00|0.00|0|0|20|
|fac3|9|0.3|9|0.3|0.01|75|0|9|0.3|0.01|0.00|0|0|36|
|fin2bb|5000|230.5|18473|637.1|0.21|1215|61|5570|238.1|0.18|0.00|61|403|61|
|flay02h|7|0.1|7|0.1|0.00|156|2|7|0.1|0.02|0.00|2|3|2|
|l<br>flay02m|7|0.1|7|0.1|0.00|62|2|7|0.1|0.00|0.00|2|1|2|
|flay03h|111|0.9|103|0.7|0.04|512|3|103|0.8|0.03|0.00|3|2|4|
|l<br>flay03m|103|0.2|107|0.2|0.00|71|3|107|0.2|0.00|0.00|3|68|3|
|flay04h|2196|4.1|2335|4.1|0.02|256|4|2335|4.3|0.03|0.00|4|0|0|
|l<br>flay04m|2363|1.8|2385|2.0|0.00|106|0|2385|2.0|0.01|0.00|0|0|4|
|l<br>flay05h|106721|191.2|106443|191.0|0.06|631|0|99444|182.7|0.06|0.39|0|933|6|
|l<br>flay05m|95853|54.6|98881|55.3|0.01|118|0|98107|55.8|0.00|0.38|0|10317|5|
|l<br>flay06m|3609871|1793.5|3596393|1777.4|0.01|207|0|3814781|1878.0|0.01|9.60|0|2272908|6|
|l<br>fo7|168006|85.0|207840|98.1|0.01|194|0|207840|98.9|0.02|0.35|0|0|1|
|fo7<br>2|55500|24.5|53727|24.4|0.00|93|0|53727|24.5|0.00|0.03|0|0|1|
|fo7<br>ar25<br>~~1~~|36189|18.1|42734|19.1|0.00|116|0|42734|19.3|0.01|0.10|0|0|4|
|fo7<br>ar2<br>1|113648<br>|51.2|142494<br>|61.6|0.01|100|0|142494<br>|62.1|0.00|0.22|0|0|14|
|fo7<br>ar3<br>1|52706|23.9|51514|22.4|0.01|92|0|51514|22.4|0.01|0.10|0|0|1|
|fo7<br>ar4<br>1|62643|31.3|62404|30.6|0.01|88|0|62404|30.6|0.01|0.12|0|0|5|
|fo7<br>ar5<br>1|35545|20.2|36539|23.4|0.01|120|0|36539|23.5|0.00|0.06|0|0|6|
|fo8<br><br><br>|211923<br>|120.9<br>|220300<br>|136.2<br>|0.02<br>|162<br>|0<br>|210539<br>|124.4<br>|0.01<br>|0.26<br>|0<br>|1010<br>|1<br>|
|fo8<br>ar25<br>~~1~~|614176|249.1|605817|250.2|0.01|121|0|605817|242.8|0.00|0.85|0|0|7|
|fo8<br>ar2<br>1|443504|184.0|275619|113.0|0.01|94|0|275619|113.9|0.01|0.33|0|0|16|
|fo8<br>ar3<br>1|198579|1064|162891|838|001|98|0|162891|831|001|019|0|0|4|
|fo8<br>ar4<br>1|180458|.<br>87.9|134526|.<br>70.6|.<br>0.00|139|0|134526|.<br>71.4|.<br>0.01|.<br>0.20|0|0|11|
|fo8<br>ar5<br>1|75792|41.9|110941|59.5|0.01|98|0|110941|59.5|0.01|0.18|0|0|6|
|fo9|2358400|12436|2078934|11277|002|242|0|2078934|11314|003|179|0|0|0|
|fo9<br>ar2<br>1|3667495|.<br>1263.0|3653351|.<br>1256.3|.<br>0.01|93|0|3653351|.<br>1261.5|.<br>0.01|.<br>4.12|0|0|18|
|fo9<br>ar3<br>1|330999|171.7|524507|242.0|0.01|168|0|524507|244.5|0.01|0.57|0|0|4|
|fo9<br>ar4<br>1|1909806|1097.2|1102537|581.4|0.02|161|0|1102537|574.0|0.02|1.36|0|0|7|
|fo9<br>ar5<br>1|1013002|6405|775573|4429|001|113|0|775573|4442|002|118|0|0|8|
|fuel|1|.<br>0.1|1|.<br>0.0|.<br>0.00|83|4|1|.<br>0.0|.<br>0.00|.<br>0.00|4|3|9|
|gasprod<br>sarawak01|652|1.5|28|1.6|0.05|529|10|16|1.3|0.06|0.00|10|27|64|
|gastrans|112|0.7|6|0.3|0.05|931|46|6|0.2|0.07|0.00|46|1|59|
|gear|1|0.0|1|0.0|0.00|26|1|1|0.0|0.00|0.00|1|0|5|
|gear2|1|0.0|1|0.1|0.00|32|0|1|0.1|0.00|0.00|0|0|4|

<!-- page 64 -->

**Table 7** continued 

||SCIP p|lain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|gear3|1|0.0|1|0.0|0.00|26|1|1|0.0|0.00|0.00|1|0|5|
|genpooling<br>lee1<br><br>|4928<br>|6.3<br>|4928<br>|6.4<br>|0.00<br>|126<br>|0<br>|5199<br>|6.9<br>|0.01<br>|0.01<br>|0<br>|749<br>|5<br>|
|genpooling<br>lee2|155441|123.7|155441|128.2|0.00|120|0|86231|94.7|0.01|0.25|0|16751|9|
|ghg<br>~~1~~veh|7481|38.5|9901|45.3|0.01|315|3|10451|52.4|0.02|0.04|3|4804|20|
|gkocis|4|0.1|3|0.1|0.00|20|2|3|0.1|0.00|0.00|2|0|4|
|hybriddynamic<br>var|9011|8.2|3391|3.2|0.01|179|22|3131|3.1|0.02|0.00|22|1946|25|
|jit1|10|0.0|11|0.0|0.00|68|6|9|0.0|0.00|0.00|6|12|6|
|johnall|771|179.6|7|435.7|188.62|9799|5158|7|450.3|196.16|0.01|5158|1355|5259|
|kport20|187383|159.3|310503|274.6|0.02|816|8|268805|270.5|0.03|1.45|8|482559|35|
|lip|5|0.2|1|0.2|0.00|8|8|1|0.2|0.00|0.00|8|0|7|
|m3|19|0.2|19|0.2|0.01|35|0|19|0.2|0.00|0.00|0|0|2|
|m6|3817|2.4|3817|2.4|0.01|120|0|3817|2.4|0.01|0.00|0|0|3|
|m7|4499|4.3|4499|4.5|0.01|103|0|4499|4.7|0.01|0.01|0|0|1|
|m7<br>ar25<br>~~1~~|1689|2.0|1674|1.8|0.00|89|0|1674|1.9|0.01|0.01|0|0|3|
|m7<br>ar2<br>~~1~~|11338|6.6|10546|6.0|0.01|90|0|10546|6.1|0.01|0.04|0|0|4|
|m7<br>ar3<br>~~1~~<br><br>|7729<br>|4.8<br>|7729<br>|4.8<br>|0.01<br>|110<br>|0<br>|8349<br>|5.8<br>|0.02<br>|0.01<br>|0<br>|33<br>|6|
|m7<br>ar4<br>~~1~~|2679|3.7|2643|3.8|0.01|167|0|2643|3.7|0.02|0.02|0|0|7|
|m7<br>ar5<br>~~1~~|4616|5.0|10723|9.2|0.01|135|0|10723|9.5|0.01|0.01|0|0|5|
|meanvarxsc|6|0.2|5|0.2|0.00|70|14|5|0.2|0.00|0.00|14|1|26|
|netmod<br>dol1|52477|1813.5|56979|1900.8|0.01|12|0|57905|1914.9|0.01|0.06|0|419|4|
|netmod<br>dol2|209|71.0|209|71.8|0.70|5698|0|259|74.6|0.82|0.01|0|217|4|
|netmod<br>kar1|336|3.5|336|3.3|0.00|6|0|336|3.9|0.00|0.00|0|1|1|
|netmod<br>kar2|336|3.6|336|3.3|0.00|6|0|336|3.5|0.00|0.00|0|1|1|
|no7<br>~~a~~r25<br>1|246825|120.2|250005|116.7|0.01|125|0|250005|116.8|0.01|0.34|0|0|4|
|no7<br>~~a~~r2<br>1|68666|36.9|68395|34.4|0.01|113|0|68395|36.2|0.01|0.09|0|0|14|
|no7<br>~~a~~r3<br>1|613840|259.6|514058|221.1|0.00|135|0|514058|222.3|0.01|0.53|0|0|1|
|no7<br>~~a~~r4<br>1|279454|138.4|305424|152.5|0.01|140|0|305424|154.4|0.01|0.32|0|0|7|
|no7<br>~~a~~r5<br>1|115855|68.7|114540|62.1|0.01|156|0|114540|62.9|0.02|0.21|0|0|6|
|nous2|8651|6.7|6161|5.4|0.01|187|7|13231|10.7|0.01|0.03|7|4956|44|
|nvs01|9|01|8|01|000|114|3|9|01|001|000|3|4|5|
|nvs02|4|.<br>0.0|4|.<br>0.0|.<br>0.00|26|0|4|.<br>0.0|.<br>0.01|.<br>0.00|0|0|0|
|nvs06|17|0.1|11|0.1|0.00|35|5|11|0.1|0.00|0.00|5|4|8|
|nvs08|3|0.1|5|0.1|0.00|34|1|5|0.1|0.00|0.00|1|2|1|
|nvs09|17365951|3600.0|1|0.1|0.01|244|1|1|0.1|0.02|0.00|1|0|7|
|nvs10|1|0.0|1|0.0|0.00|8|4|1|0.0|0.00|0.00|4|0|4|
|nvs11|5|0.0|1|0.0|0.00|23|6|1|0.0|0.00|0.00|6|0|6|
|nvs12|5|0.1|5|0.1|0.00|33|8|5|0.0|0.00|0.00|8|0|8|
|nvs13|21|0.1|11|0.1|0.01|30|8|11|0.1|0.00|0.00|8|4|8|
|nvs15|6|0.0|6|0.0|0.00|25|2|6|0.0|0.00|0.00|2|0|2|
|nvs16|6|0.1|6|0.1|0.00|62|0|6|0.1|0.00|0.00|0|0|0|
|nvs17|45|0.2|47|0.2|0.00|42|11|43|0.2|0.00|0.00|11|55|11|
|nvs18|33|0.1|31|0.2|0.00|34|10|33|0.1|0.00|0.00|10|22|10|
|nvs19|105|0.4|99|0.3|0.00|59|12|81|0.4|0.01|0.00|12|97|12|
|nvs21|255|05|255|06|000|5|0|255|05|000|000|0|91|2|
|nvs23|117|.<br>0.6|109|.<br>0.6|.<br>0.00|50|13|101|.<br>0.5|.<br>0.00|.<br>0.00|13|67|13|
|nvs24|139|0.7|144|0.5|0.01|75|12|138|0.6|0.01|0.00|12|97|12|
|o7|4697648|19711|4752796|20209|000|95|0|4752796|20229|000|408|0|0|0|
|o7<br>~~2~~|1556312|.<br>625.6|1399982|.<br>560.8|.<br>0.01|129|0|1399982|.<br>560.8|.<br>0.01|.<br>1.05|0|0|0|
|o7<br>~~a~~r25<br>1|735468|333.7|811159|364.8|0.02|124|0|811159|366.3|0.01|1.30|0|0|4|
|o7<br>~~a~~r2<br>1|448027|206.7|398089|185.1|0.01|161|0|398089|185.8|0.02|0.65|0|0|14|
|o7<br>~~a~~r3<br>1|1549801|6903|1425964|6343|001|148|0|1425964|6212|001|167|0|0|1|
|o7<br>~~a~~r4<br>1|2494812|.<br>1214.3|2284976|.<br>1072.1|.<br>0.01|131|0|2284976|.<br>1077.5|.<br>0.02|.<br>3.48|0|0|6|
|o7<br>~~a~~r5<br>1|736393|335.6|688302|340.6|0.01|131|0|688302|337.1|0.01|0.84|0|0|6|
|oil2|1140|11.3|2|5.0|2.19|3096|839|2|5.0|2.17|0.01|839|8|1163|
|ortez|9|0.5|4|0.4|0.05|477|27|4|0.4|0.03|0.00|8|13|36|

<!-- page 65 -->

**Table 7** continued 

||SCIP p|lain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|portfol<br>~~c~~ard|8|0.3|6|0.3|0.00|130|18|5|0.3|0.00|0.00|18|15|32|
|portfol<br>~~c~~lassical050<br>~~1~~|21882|73.9|20437|67.7|0.01|192|59|19195|66.5|0.03|0.22|59|33442|61|
|portfol<br>~~r~~obust050<br>34|272|8.7|310|6.4|0.13|658|314|324|6.4|0.09|0.00|314|322|348|
|portfol<br>~~r~~obust100<br>09|3913|69.5|4237|73.0|0.31|570|334|4655|77.6|0.25|0.33|334|31939|338|
|portfol<br>~~s~~hortfall050<br>~~6~~8|1609|12.8|1085|10.9|0.05|277|188|1062|10.8|0.02|0.03|188|11355|200|
|procsel|1|0.0|1|0.0|0.00|8|2|1|0.0|0.00|0.00|2|0|2|
|product|2681|16.6|2681|17.3|0.22|5002|0|2331|16.2|0.22|0.00|0|148|27|
|product2|362|9.6|2|3.4|0.14|1665|157|2|3.4|0.15|0.00|157|4|214|
|ravempb|31|1.2|19|0.8|0.08|1064|3|19|0.8|0.08|0.00|3|6|11|
|risk2bpb|7|0.3|6|0.3|0.01|226|3|6|0.3|0.01|0.00|3|0|3|
|routingdelay<br>~~b~~igm|1041210|3600.1|4699|75.0|0.86|4288|138|145491|528.3|0.94|0.27|138|107747|360|
|rsyn0805h|7926888|3600.0|14|0.8|0.00|53|3|20|1.1|0.01|0.00|3|0|5|
|rsyn0805m|645|1.0|645|1.2|0.00|40|0|645|1.1|0.01|0.00|0|16|2|
|rsyn0805m02h|1375|3.3|1392|3.4|0.07|517|4|1277|3.5|0.07|0.00|4|108|20|
|rsyn0805m02m|7680|9.0|7680|9.0|0.01|93|0|7680|9.2|0.00|0.03|0|1520|5|
|rsyn0805m03m|7421|18.9|6839|16.9|0.04|601|0|6839|17.2|0.04|0.03|0|289|22|
|rsyn0805m04m|4483|17.3|4043|16.6|0.04|402|0|4043|16.4|0.04|0.01|0|230|15|
|rsyn0810h|108|0.8|90|0.7|0.02|265|5|90|0.7|0.02|0.00|5|19|14|
|rsyn0810m|921|1.6|921|1.6|0.01|96|0|921|1.4|0.01|0.00|0|32|5|
|rsyn0810m02m|34147|39.8|34147|40.0|0.02|225|0|33663|37.5|0.01|0.15|0|17398|10|
|rsyn0810m03m|30636|56.2|30636|56.5|0.02|398|0|30796|57.8|0.02|0.04|0|1000|10|
|rsyn0810m04m|44515|104.0|60082|135.2|0.12|993|0|59924|129.2|0.11|0.05|0|206|34|
|rsyn0815m|383|0.9|383|1.0|0.01|170|0|383|1.0|0.01|0.00|0|6|8|
|rsyn0815m02m|54903|61.6|45159|54.5|0.05|794|0|45900|55.6|0.04|0.09|0|10889|13|
|rsyn0815m03m|52362|75.8|55757|76.9|0.36|2905|2|53327|77.7|0.35|0.16|2|8092|42|
|rsyn0815m04m|1893032|3329.5|2060091|3479.4|0.32|3067|3|1959755|3252.5|0.32|3.18|3|410497|31|
|rsyn0820m|3125|3.8|3125|3.7|0.02|122|0|3125|3.8|0.01|0.00|0|356|7|
|rsyn0820m02m|56626|82.3|56626|81.8|0.05|634|0|49906|76.1|0.05|0.08|0|9073|18|
|rsyn0830m|2310|3.8|2310|4.0|0.03|254|0|2310|4.2|0.02|0.00|0|140|11|
|rsyn0830m02m|141891|216.4|148153|227.4|0.07|806|3|146332|235.0|0.07|0.27|3|6072|29|
|rsyn0840m|2269|4.4|2097|4.2|0.03|391|1|2097|4.0|0.03|0.02|1|91|17|
|rsyn0840m02m|185484|314.6|211288|392.9|0.08|1124|0|202303|373.3|0.08|0.35|0|49444|34|
|sep1|37|0.6|21|0.5|0.01|33|6|19|0.5|0.00|0.00|6|1|8|
|sepasequ<br>convent|504|5.0|2000|24.9|7.57|26534|239|3197|24.1|7.56|0.12|239|433|378|
|sfacloc2<br>~~2~~<br>80|748|5.8|872|5.8|0.11|1103|0|872|5.6|0.11|0.00|0|487|40|
|sfacloc2<br>~~2~~<br>90|409|1.6|409|1.5|0.06|1131|0|409|1.5|0.09|0.00|0|496|41|
|sfacloc2<br>~~2~~<br>95|195|0.6|195|0.7|0.04|635|0|195|0.7|0.04|0.00|0|146|19|
|sfacloc2<br>~~3~~<br>90|230215|130.7|229749|131.9|0.08|737|0|256360|144.9|0.10|0.42|0|45632|54|
|sfacloc2<br>~~3~~<br>95|15839|10.4|15839|10.5|0.06|217|0|15573|10.4|0.05|0.04|0|3940|24|
|sfacloc2<br>~~4~~<br>90|1613184|1163.6|1698010|1219.0|0.11|521|0|1655381|1193.6|0.11|3.04|0|518857|69|
|sfacloc2<br>~~4~~<br>95|103694|61.7|108256|66.7|0.10|354|0|104671|63.4|0.10|0.13|0|20550|33|
|slay04h|52|0.8|55|1.0|0.05|758|4|55|0.9|0.04|0.00|4|0|9|
|l04|38|09|40|07|001|227|3|42|07|000|000|3|23|4|
|saym<br>sla05h|342|.<br>27|289|.<br>34|.<br>011|1495|5|279|.<br>29|.<br>010|.<br>000|5|2|19|
|y<br>slay05m|33|.<br>1.0|33|.<br>0.9|.<br>0.01|344|0|33|.<br>0.8|.<br>0.01|.<br>0.00|0|0|0|
|slay06h|1533|8.8|1337|7.8|0.22|3868|6|679|7.0|0.20|0.01|6|15|24|
|slay06m|75|17|73|17|001|345|0|73|17|000|000|0|0|0|
|slay07h|8863|.<br>46.6|2841|.<br>27.3|.<br>0.45|7008|3|4884|.<br>33.6|.<br>0.43|.<br>0.01|3|165|22|
|slay07m|358|2.4|236|2.0|0.02|560|0|236|2.0|0.02|0.00|0|2|1|
|slay08h|4740|42.9|5087|43.6|0.52|7008|4|4270|35.1|0.39|0.00|4|353|34|
|slay08m|667|6.6|667|6.8|0.04|620|0|667|6.6|0.03|0.00|0|0|0|
|slay09h|8091|77.2|280805|1179.7|1.03|12596|5|10346|127.0|1.04|0.07|5|414|33|
|slay09m|5063|24.6|3972|22.2|0.06|879|0|3972|21.4|0.05|0.02|0|0|1|
|sla10m|30497|1343|55465|2251|004|1412|0|55465|2211|005|003|0|0|0|
|y<br>smallinvDAXr1b010-011|5119|.<br>0.9|4343|.<br>0.9|.<br>0.00|51|8|1096|.<br>0.5|.<br>0.00|.<br>0.02|8|417|8|

<!-- page 66 -->

**Table 7** continued 

||SCIP p|lain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|smallinvDAXr1b020-022|96|0.2|110|0.2|0.00|53|8|99|0.2|0.00|0.00|8|97|8|
|smallinvDAXr1b050-055|280|0.4|236|0.4|0.00|46|13|181|0.3|0.00|0.00|13|101|13|
|smallinvDAXr1b100-110|9302382|3332.0|678|0.8|0.00|49|14|582|0.8|0.00|0.02|14|285|14|
|smallinvDAXr1b150-165|1020|0.9|1326|1.2|0.00|50|26|1326|1.1|0.00|0.00|26|49|28|
|smallinvDAXr1b200-220|780|1.0|311|0.8|0.01|50|26|311|0.9|0.00|0.02|26|44|28|
|smallinvDAXr2b010-011|5095|1.1|9838|1.7|0.00|54|7|2434|0.8|0.00|0.02|7|613|7|
|smallinvDAXr2b020-022|110|0.2|107|0.3|0.01|51|9|101|0.3|0.00|0.00|9|28|9|
|smallinvDAXr2b050-055|212|0.6|193|0.5|0.00|53|25|293|0.7|0.00|0.00|25|56|25|
|smallinvDAXr2b100-110|2843962|958.9|512|0.7|0.00|45|13|462|0.5|0.01|0.01|13|119|13|
|smallinvDAXr2b150-165|2907046|3600.0|3550365|3600.0|0.01|54|13|2401412|864.8|0.00|7.33|13|176575|13|
|smallinvDAXr2b200-220|111|0.3|281|0.6|0.00|39|13|317|0.5|0.01|0.00|13|25|13|
|smallinvDAXr3b010-011|4881|1.0|9575|1.3|0.02|51|7|5194|0.9|0.00|0.01|7|1241|7|
|smallinvDAXr3b020-022|32273|4.7|41816|6.0|0.00|52|10|4326|1.1|0.00|0.00|10|405|10|
|smallinvDAXr3b050-055|227|0.3|262|0.4|0.00|52|13|202|0.2|0.00|0.00|13|52|13|
|smallinvDAXr3b100-110|329|0.7|492|0.6|0.01|57|13|472|0.6|0.01|0.00|13|61|13|
|smallinvDAXr3b150-165|9352132|1299.6|993502|100.8|0.00|46|13|65682|11.8|0.00|0.15|13|8205|13|
|smallinvDAXr4b010-011|5346|1.2|9210|1.5|0.00|51|7|3308|0.8|0.00|0.00|7|624|7|
|smallinvDAXr4b020-022|31409|4.7|28331|4.3|0.00|56|11|1149|0.6|0.00|0.04|11|218|11|
|smallinvDAXr4b050-055|218|0.3|289|0.6|0.00|63|13|232|0.4|0.00|0.00|13|70|13|
|smallinvDAXr4b100-110|3913031|702.9|475322|124.1|0.00|39|13|12150|3.0|0.00|0.05|13|3151|13|
|smallinvDAXr4b150-165|5952282|2040.1|10212|2.5|0.01|28|13|872|0.7|0.00|0.00|13|68|13|
|smallinvDAXr5b010-011|5874|1.1|4706|1.1|0.00|72|8|132|0.2|0.00|0.00|8|36|8|
|smallinvDAXr5b020-022|75|02|101|02|000|48|11|90|02|000|000|11|71|11|
|smallinvDAXr5b050-055|257|.<br>0.4|228|.<br>0.3|.<br>0.00|45|13|224|.<br>0.3|.<br>0.00|.<br>0.00|13|83|13|
|smallinvDAXr5b100-110|7000991|3600.0|12248804|3600.1|0.01|46|9|438|0.6|0.00|0.00|9|71|9|
|smallinvDAXr5b150-165|14209156|3600.0|16272742|1776.2|0.00|42|13|1955490|333.3|0.00|3.39|13|124188|13|
|smallinvDAXr5b200-220|4347891|3600.0|8592721|3600.0|0.00|48|13|4114605|905.6|0.00|6.64|13|220065|13|
|smallinvSNPr1b010-011|794|6.5|806|7.1|0.01|362|68|735|5.9|0.01|0.04|68|139|72|
|smallinvSNPr1b020-022|28178|117.9|16605|72.3|0.01|335|67|26358|112.4|0.02|0.43|67|388|79|
|smallinvSNPr1b050-055|710662|3600.0|681172|3600.0|0.01|236|39|610118|3016.5|0.01|9.91|39|1309|81|
|smallinvSNPr2b010-011|511|5.3|564|5.7|0.01|346|75|695|5.8|0.01|0.04|75|516|76|
|smallinvSNPr2b020-022|4382|22.1|5993|29.3|0.01|240|47|2995|17.5|0.02|0.08|47|405|63|
|smallinvSNPr2b050-055<br>|48883<br>|232.3<br>|194470<br>|878.8<br>|0.02<br>|342<br>|36<br>|175781<br>|809.0<br>|0.02<br>|3.25<br>|36<br>|758<br>|82<br>|
|smallinvSNPr3b010-011|297|3.7|402|3.5|0.01|290|68|317|3.7|0.01|0.00|68|451|69|
|smallinvSNPr3b020-022|930|7.8|824|8.5|0.02|281|61|1929|12.6|0.01|0.04|61|925|72|
|smallinvSNPr3b050-055|17318|83.4|10035|51.3|0.01|304|26|10144|50.7|0.01|0.10|26|537|73|
|smallinvSNPr3b100-110|208403|1012.1|559743|2855.6|0.02|274|32|114885|531.0|0.01|2.03|32|3920|87|
|smallinvSNPr4b010-011|294|2.7|263|3.0|0.01|404|56|427|3.1|0.02|0.01|56|106|57|
|smallinvSNPr4b020-022|436|5.5|441|5.2|0.01|329|43|659|6.2|0.02|0.03|43|214|61|
|smallinvSNPr4b050-055|1575|14.1|2127|14.2|0.02|328|35|1800|13.9|0.01|0.06|35|569|80|
|smallinvSNPr4b100-110|58741|271.8|18046|83.4|0.02|273|18|7022|35.5|0.01|0.19|18|1398|82|
|smallinvSNPr4b150-165|49636|242.9|48629|228.1|0.01|293|18|106884|461.7|0.03|1.54|18|13691|88|
|smallinvSNPr4b200-220|50809|232.6|80304|384.0|0.01|437|20|160943|682.5|0.02|2.33|20|24679|89|
|smallinvSNPr5b010-011|212|2.4|155|1.9|0.00|271|66|217|2.3|0.00|0.01|66|119|67|
|smallinvSNPr5b020-022|314|3.8|230|3.6|0.02|290|44|243|3.2|0.01|0.05|44|241|60|
|smallinvSNPr5b050-055|998|10.3|964|8.7|0.01|287|12|831|9.7|0.01|0.06|12|501|65|
|smallinvSNPr5b100-110|4308|28.6|4856|32.2|0.02|314|35|3065|20.6|0.01|0.07|35|1199|89|
|smallinvSNPr5b150-165|8152|41.4|4326|26.1|0.01|334|15|12756|72.8|0.01|0.27|15|3458|90|
|smallinvSNPr5b200-220|24188|117.0|29683|156.6|0.01|254|34|264735|1240.0|0.01|4.70|34|48933|92|
|sectra2|23|10|33|13|003|227|26|33|13|003|000|26|0|26|
|p<br>spring|36|.<br>0.3|23|.<br>0.2|.<br>0.00|137|17|22|.<br>0.4|.<br>0.01|.<br>0.00|17|28|24|
|squfl010-025|706|2294.3|710|2424.7|1.25|1082|0|710|2400.8|1.25|0.01|0|2427|163|
|squfl010-025persp|10|2.1|8|12.1|9.88|7480|578|6|11.2|9.18|0.02|394|480|479|
|squfl010-040persp|6|2.4|8|19.6|17.13|12668|450|6|18.0|15.53|0.01|476|124|807|
|l<br>squfl010-080persp|133|24.4|133|61.3|36.31|28039|422|133|59.1|35.10|0.01|424|307|535|

<!-- page 67 -->

**Table 7** continued 

||SCIP p|lain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|squfl015-060persp|215|368|211|829|4323|18428|243|211|825|4288|001|243|243|243|
|l<br>squfl015-080persp|541|.<br>77.5|537|.<br>129.5|.<br>45.02|33311|265|537|.<br>129.6|.<br>45.15|.<br>0.01|265|0|265|
|squfl020-040persp|39|10.9|28|125.3|115.42|37136|986|28|127.8|117.38|0.16|986|1237|1405|
|l<br>squfl020-050persp|90|21.7|83|265.1|247.38|64516|1285|83|262.8|245.42|0.17|1285|2728|1875|
|l<br>squfl020-150persp|6355|2083.7|6261|2597.6|516.17|112533|1458|5989|2559.0|523.54|0.23|1458|3551|1467|
|squfl025-025persp|18|7.3|18|82.2|74.35|34997|1274|25|70.0|61.96|0.20|1022|307|1115|
|l<br>squfl025-030persp|35|12.8|45|58.9|45.58|18678|746|39|58.6|45.94|0.06|746|333|760|
|squfl025-040persp|271|31.0|291|127.7|101.39|22712|997|299|129.1|101.28|0.17|997|1700|1334|
|l<br>sssd08-04|34140|9.7|31928|9.7|0.01|78|4|34932|10.7|0.00|0.23|4|48271|10|
|sssd08-04persp|56521|13.8|55164|13.3|0.01|264|4|49989|12.5|0.01|0.20|4|10294|16|
|st<br>~~e~~29|4|0.1|1|0.1|0.00|76|4|1|0.2|0.00|0.00|4|5|6|
|st<br>~~e~~31|451|1.6|381|1.5|0.00|18|2|381|1.6|0.00|0.00|2|6|2|
|st<br>~~e~~32|2713|5.1|1467|3.5|0.01|280|17|1596|3.4|0.01|0.01|17|3232|23|
|st<br>~~e~~35|18551|22.9|13571|15.8|0.06|521|18|6021|8.5|0.04|0.03|18|4165|44|
|st<br>~~e~~36|1135|1.1|833|1.2|0.00|105|4|833|1.1|0.00|0.00|4|0|3|
|st<br>~~e~~38|11|0.2|11|0.2|0.00|28|8|11|0.2|0.00|0.00|8|3|7|
|st<br>~~e~~40|22|0.1|15|0.1|0.00|98|5|15|0.1|0.00|0.00|5|5|3|
|st<br>~~t~~est8|1|0.0|1|0.0|0.00|27|13|1|0.0|0.00|0.00|13|0|15|
|st<br>~~t~~estgr1|38|0.1|27|0.0|0.00|40|10|22|0.0|0.00|0.00|10|18|10|
|st<br>~~t~~estgr3|12|0.1|4|0.0|0.00|38|15|4|0.0|0.00|0.00|15|2|16|
|stockcycle|29590|150.7|29590|150.1|0.04|198|0|29590|149.9|0.04|0.04|0|0|0|
|supplychain|141|0.5|121|0.5|0.00|30|4|143|0.5|0.00|0.00|4|21|6|
|supplychainp1<br>~~0~~22020|2531189|3600.1|1165327|2225.4|1.90|1213|24|157251|537.7|1.90|2.87|24|8399|36|
|supplychainp1<br>~~0~~30510|2211|4.6|347|2.0|0.11|462|10|347|2.0|0.07|0.01|10|2|12|
|supplychainr1<br>~~0~~22020|116764|124.9|1804365|3600.0|1.51|9978|32|2379500|3600.0|1.50|17.82|32|95834|64|
|syn05h<br>|35592722<br>|3600.0<br>|4<br>|0.1<br>|0.00<br>|46<br>|6<br>|4<br>|0.1<br>|0.00<br>|0.00<br>|6<br>|0<br>|14<br>|
|syn05m02m|3|0.2|3|0.3|0.00|139|18|3|0.2|0.00|0.00|18|4|19|
|syn05m03m|4|0.4|4|0.3|0.02|225|23|2|0.2|0.02|0.00|17|6|22|
|syn05m04m|3|0.4|4|0.2|0.01|242|34|4|0.5|0.01|0.00|34|7|36|
|syn10h|1|0.2|1|0.2|0.01|156|1|1|0.2|0.01|0.00|1|0|19|
|syn10m|1|0.1|1|0.1|0.00|29|6|1|0.1|0.00|0.00|6|0|6|
|syn10m02h|13|0.5|5|0.6|0.06|829|4|5|0.5|0.05|0.00|4|0|50|
|syn10m02m|13|04|13|04|003|568|14|13|04|004|000|14|3|34|
|syn10m03h|34|.<br>0.9|34|.<br>0.9|.<br>0.04|717|3|35|.<br>0.8|.<br>0.03|.<br>0.00|3|5|41|
|syn10m03m|54|0.7|40|0.7|0.06|805|13|54|0.7|0.05|0.00|13|1|39|
|syn10m04m|18|0.8|18|0.9|0.11|1149|18|18|0.8|0.11|0.00|16|3|39|
|syn15h|10|0.4|2|0.3|0.03|351|7|2|0.3|0.02|0.00|7|0|25|
|syn15m|11|0.3|11|0.2|0.02|277|13|11|0.3|0.01|0.00|13|5|17|
|syn15m02h|63|0.8|63|0.9|0.06|559|22|63|0.8|0.06|0.00|22|23|58|
|syn15m02m|66|0.6|60|0.6|0.07|869|28|35|0.6|0.10|0.00|28|24|38|
|syn15m03m|186|1.0|169|1.0|0.21|2214|49|170|0.9|0.14|0.01|46|161|60|
|syn15m04m|615|2.0|577|2.1|0.10|844|2|577|2.2|0.10|0.00|2|168|27|
|sn20m|70|05|58|07|003|375|13|58|07|002|000|13|10|21|
|y<br>syn20m02h|447|.<br>2.6|85|.<br>1.2|.<br>0.12|1870|17|75|.<br>1.3|.<br>0.16|.<br>0.00|17|41|164|
|syn20m02m|345|1.5|345|1.6|0.06|462|0|345|1.6|0.06|0.00|0|63|23|
|syn20m03m|1585|3.5|1547|3.7|0.16|2814|10|1581|3.9|0.23|0.01|10|202|47|
|syn20m04h|18316|87.7|16520|80.5|0.33|2194|20|18816|91.0|0.32|0.22|20|21502|160|
|syn20m04m|10791|12.9|11147|14.7|0.41|4399|7|10905|13.8|0.36|0.06|7|2606|66|
|30|15|04|14|04|001|190|3|14|03|001|000|3|0|15|
|synm<br>syn30m02m|397|.<br>2.4|423|.<br>1.8|.<br>0.02|482|6|423|.<br>2.1|.<br>0.06|.<br>0.00|6|80|29|
|syn30m03m|1318|4.3|1334|4.9|0.10|1791|5|1328|5.0|0.09|0.00|5|477|37|
|syn30m04m|75167|191.0|72732|189.3|0.07|1126|10|72261|180.6|0.09|0.12|10|27054|54|
|syn40m|110|0.7|110|0.6|0.05|339|0|110|0.8|0.03|0.00|0|8|18|
|syn40m02m|5100|9.3|5388|9.1|0.07|1227|0|5235|8.9|0.07|0.01|0|2115|36|
|syn40m03m|492145|798.0|464931|655.7|0.16|2773|0|484423|689.7|0.19|1.01|0|253290|55|

<!-- page 68 -->

**Table 7** continued 

||SCIP p|lain||SC|IP+OBBT|||||SCIP|+OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|syn40m04m|1639582|3335.2|1711034|3309.7|0.43|5180|0|1623399|3319.2|0.41|3.83|0|726420|69|
|synthes1|5|0.1|5|0.1|0.00|11|0|5|0.1|0.00|0.00|0|0|1|
|synthes2|4|0.1|4|0.1|0.00|61|8|4|0.1|0.00|0.00|8|0|9|
|synthes3|3|0.1|3|0.1|0.00|53|0|3|0.1|0.00|0.00|0|0|1|
|tanksize|2211|1.9|2805|2.5|0.00|92|7|4381|2.9|0.00|0.03|7|2101|15|
|tln4|3487|1.7|4385|1.6|0.00|93|9|2370|1.4|0.00|0.00|9|1151|10|
|tln5|623529|304.4|4107464|1953.6|0.01|94|15|875200|447.0|0.00|2.79|15|555519|16|
|tloss|65|0.2|49|0.1|0.00|113|21|68|0.1|0.00|0.01|21|89|23|
|tls2|10|0.1|10|0.1|0.00|63|0|10|0.2|0.00|0.00|0|0|0|
|tls4|23124|23.1|21975|24.4|0.02|363|15|20011|24.3|0.01|0.06|15|18952|35|
|tltr|5|0.4|8|0.4|0.02|608|6|8|0.5|0.02|0.00|6|12|38|
|tspn05|19941|53.9|14401|32.6|0.01|453|17|15451|37.2|0.02|0.05|17|4883|15|
|unitcommit1|2|1.6|4|3.3|1.66|11757|309|4|3.7|1.76|0.01|305|2|419|
|util|6|0.4|17|0.3|0.00|51|9|119|0.4|0.00|0.00|9|366|9|
|watercontamination0202|35|429.0|35|1299.8|1.81|10432|50|35|1291.4|1.69|0.00|50|17|66|
|watercontamination0202r|6|651.3|6|1224.4|0.07|1142|0|6|1225.9|0.08|0.00|0|0|0|
|waternd1|84391|68.1|84391|69.3|0.02|367|0|54171|48.2|0.01|0.04|0|15217|13|
|waterno2<br>~~0~~1|21|0.8|11|0.3|0.03|569|21|11|0.4|0.04|0.00|21|1|34|
|waterno2<br>~~0~~2|261|5.8|181|7.0|0.25|2336|13|191|7.2|0.26|0.00|13|70|45|
|waterno2<br>~~0~~3|66813|195.3|58551|164.5|0.42|3707|15|65964|182.6|0.45|0.32|15|21243|72|
|watertreatnd<br>~~c~~onc|11301|11.6|16361|16.5|0.01|268|5|7221|9.9|0.01|0.02|5|2260|17|
|watertreatnd<br>~~f~~low|51391|61.1|154361|181.7|0.09|947|2|203903|223.4|0.07|0.29|2|6432|42|

<!-- page 69 -->

Table 8: Detailed results comparing SCIP without OBBT, SCIP with OBBT only, and SCIP with OBBT and LVB propagation over MINLPLib2 instances with only continuous variables after presolving. See Table 2 for aggregated results. 

|_n_— number of branch-and-b<br>|ound nodes||||||||||||||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|_t_ — total running time<br>_tobbt_ — time used by OBBT<br>lp — LPs solved by OBBT<br>_bobbt_ — bounds tightened by<br>lvb — LVBs found by OBB<br>_t_lvb — time used by LVB pro<br>_b_lvb — bounds tightened by|OBBT<br>T<br>pagation<br>LVB propagation||||||||||||||
||SCIP p|lain||SCI|P+OBBT|||||SCIP+|OBBT+LV|B|||
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|alkyl|101|0.3|48|0.3|0.01|57|13|48|0.3|0.00|0.00|13|1|15|
|bearing|7361|10.3|7051|11.2|0.01|52|4|8404|15.7|0.00|0.11|4|2831|16|
|chance|11|0.1|7|0.1|0.00|23|8|7|0.1|0.00|0.00|8|2|8|
|chem|1370091|3429.6|1897422|3600.0|0.01|150|13|1313341|2543.8|0.01|11.19|13|2439604|40|
|ex14<br>~~1~~<br>~~1~~|61|0.4|82|0.4|0.00|35|4|82|0.4|0.00|0.00|4|0|4|
|ex14<br>~~1~~<br>~~2~~|94|0.6|94|0.6|0.00|55|4|94|0.6|0.00|0.00|4|0|7|
|ex14<br>~~1~~<br>~~3~~|1|0.1|1|0.1|0.00|11|2|1|0.1|0.00|0.00|2|0|4|
|ex14<br>~~1~~<br>~~5~~|387|0.5|260|0.4|0.00|43|16|260|0.4|0.00|0.00|16|0|1|
|ex14<br>~~1~~<br>~~6~~|55|0.3|38|0.3|0.00|41|4|38|0.3|0.00|0.00|4|0|9|
|ex14<br>~~1~~<br>~~7~~|111551|125.8|36724|111.0|0.03|505|2|339431|338.0|0.03|0.33|2|1520|15|
|ex14<br>~~1~~<br>~~8~~|11|0.1|1|0.1|0.00|34|4|1|0.1|0.00|0.00|4|0|9|
|ex2<br>~~1~~<br>~~1~~|17|0.2|17|0.1|0.00|6|0|17|0.1|0.00|0.00|0|8|1|
|ex2<br>~~1~~<br>~~1~~0|9|0.1|5|0.1|0.00|34|21|5|0.1|0.00|0.00|21|0|22|
|ex2<br>~~1~~<br>~~7~~|5415|1.5|7877|1.8|0.00|24|6|7710|1.7|0.00|0.00|6|6550|6|
|ex2<br>~~1~~<br>~~9~~|3697|3.8|3601|3.4|0.00|20|10|3681|3.6|0.00|0.00|10|283|10|
|ex3<br>~~1~~<br>~~1~~|2631|0.8|2901|1.0|0.00|27|7|2901|1.0|0.00|0.00|7|0|3|
|ex3<br>~~1~~<br>~~2~~|3|0.1|1|0.1|0.00|11|7|1|0.1|0.00|0.00|7|0|7|
|ex3<br>~~1~~<br>~~4~~|29|0.2|29|0.3|0.00|5|0|29|0.3|0.00|0.00|0|1|1|
|ex3pb|4|0.3|3|0.2|0.00|64|5|3|0.2|0.00|0.00|5|1|6|
|ex4<br>~~1~~<br>~~1~~|31|0.3|31|0.3|0.00|21|1|31|0.3|0.00|0.00|1|0|2|
|ex4<br>~~1~~<br>~~2~~<br><br><br>|42<br>|0.3<br>|42<br>|0.3<br>|0.00<br>|0<br>|0<br>|42<br>|0.3<br>|0.00<br>|0.00<br>|0<br>|0<br>|0<br>|
|ex4<br>~~1~~<br>~~3~~|29|0.2|35|0.2|0.00|20|1|35|0.2|0.00|0.00|1|0|1|
|ex4<br>~~1~~<br>~~4~~|45|0.3|45|0.3|0.00|17|0|45|0.3|0.00|0.00|0|0|2|
|ex4<br>~~1~~<br>~~6~~|69|0.3|69|0.3|0.00|8|1|69|0.3|0.00|0.00|1|0|1|
|ex4<br>~~1~~<br>~~7~~|27|0.2|29|0.3|0.00|18|2|29|0.2|0.00|0.00|2|0|2|
|ex4<br>~~1~~<br>~~9~~|35|0.2|35|0.2|0.00|5|0|35|0.2|0.00|0.00|0|0|2|
|ex5<br>~~2~~<br>~~2~~<br>case1|65|0.3|181|0.3|0.00|18|3|181|0.3|0.00|0.00|3|24|4|
|ex5<br>~~2~~<br>~~2~~<br>case2|47|0.2|129|0.2|0.00|16|1|419|0.4|0.00|0.00|1|66|4|
|ex5<br>~~2~~<br>~~2~~<br>case3|41|0.1|77|0.3|0.00|18|3|85|0.3|0.00|0.00|3|14|5|
|ex5<br>~~2~~<br>~~4~~|591|0.6|571|0.7|0.00|31|0|571|0.6|0.00|0.00|0|11|3|
|ex5<br>~~3~~<br>~~2~~|901|0.5|869|0.7|0.00|35|2|876|0.7|0.00|0.01|2|181|6|
|ex5<br>~~4~~<br>~~2~~|771|0.5|511|0.4|0.00|26|6|511|0.4|0.00|0.00|6|30|8|
|ex5<br>~~4~~<br>~~3~~|39|0.3|16|0.2|0.00|62|8|16|0.2|0.00|0.00|8|0|5|
|ex5<br>~~4~~<br>~~4~~|2757336|3600.0|1021821|1084.7|0.01|166|6|869231|1046.1|0.00|2.61|6|27736|9|
|ex6<br>~~1~~<br>~~1~~|45101|268|36381|222|000|35|4|39081|241|000|012|4|2501|18|
|ex6<br>~~1~~<br>~~2~~|100|.<br>0.4|96|.<br>0.4|.<br>0.00|19|2|81|.<br>0.4|.<br>0.00|.<br>0.00|2|10|7|
|ex6<br>~~1~~<br>~~3~~|332351|317.1|1251081|1216.3|0.00|56|3|575561|464.5|0.00|1.18|3|3876|19|
|ex6<br>~~1~~<br>~~4~~|802|1.0|1240|1.1|0.00|54|3|1511|1.0|0.00|0.00|3|168|9|
|ex6<br>~~2~~<br>~~1~~4<br><br><br>|954461<br>|1464.2<br>|758871<br>|1520.0<br>|0.02<br>|255<br>|6<br>|715921<br>|3600.0<br>|0.03<br>|1.17<br>|6<br>|4916<br>|32<br>|
|ex6<br>~~2~~<br>~~6~~|31911|29.1|34501|28.3|0.00|106|19|17981|16.9|0.00|0.20|19|128652|27|
|ex7<br>~~2~~<br>~~2~~|101|0.4|71|0.3|0.00|35|3|71|0.3|0.00|0.00|3|14|7|
|ex7<br>~~2~~<br>~~4~~|7351|6.5|7361|6.2|0.00|120|5|7921|6.6|0.00|0.01|5|815|11|
|ex7<br>~~3~~<br>~~1~~|5|0.1|1|0.1|0.00|31|10|1|0.1|0.00|0.00|10|0|10|
|ex7<br>~~3~~<br>~~2~~|9|0.1|3|0.1|0.00|17|7|3|0.1|0.00|0.00|7|0|8|

<!-- page 70 -->

**Table 8** continued 

||SCIP p|lain||SCI|P+OBBT|||||SCIP+|OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|ex7<br>~~3~~<br>~~3~~|27|0.2|23|0.1|0.00|7|4|23|0.2|0.00|0.00|4|4|6|
|ex7<br>~~3~~<br>~~6~~|7|0.1|7|0.1|0.00|11|3|7|0.1|0.01|0.00|3|0|3|
|ex8<br>~~1~~<br>~~6~~|1|0.1|1|0.1|0.00|11|0|1|0.1|0.00|0.00|0|0|0|
|ex8<br>~~1~~<br>~~7~~|106|0.8|111|0.7|0.00|57|2|57|0.7|0.00|0.00|2|18|2|
|ex8<br>~~2~~<br>~~3~~b|208623|3600.2|1|42.7|22.80|9489|77|1|40.6|22.22|0.01|77|0|85|
|ex8<br>~~2~~<br>~~4~~b|12713279|3600.0|39691|11.7|0.01|125|35|39691|12.0|0.00|0.06|35|1|38|
|ex8<br>~~4~~<br>~~1~~|17511|268.3|15761|266.7|0.00|218|6|16701|269.3|0.01|0.16|6|2431|8|
|ex8<br>~~4~~<br>~~4~~|35101|65.0|29441|56.0|0.01|118|17|26991|56.2|0.02|0.09|17|31560|23|
|ex8<br>~~4~~<br>~~5~~|131|2.0|175|2.3|0.00|283|3|211|2.2|0.01|0.00|3|8|4|
|ex8<br>~~4~~<br>~~6~~|460501|2783.9|518431|3133.3|0.00|150|1|482731|2921.2|0.00|1.66|1|5250|3|
|ex9<br>~~2~~<br>~~2~~|3|0.1|3|0.1|0.00|7|2|3|0.0|0.00|0.00|2|17|3|
|ex9<br>~~2~~<br>~~4~~|3|0.1|3|0.1|0.00|18|0|3|0.1|0.00|0.00|0|0|0|
|ex9<br>~~2~~<br>~~5~~|5|0.1|5|0.1|0.00|18|1|5|0.1|0.00|0.00|1|0|3|
|ex9<br>~~2~~<br>~~6~~|7|0.1|7|0.1|0.00|20|0|7|0.1|0.00|0.00|0|3|2|
|ex9<br>~~2~~<br>~~7~~|7|0.1|5|0.1|0.00|7|2|5|0.1|0.00|0.00|2|0|3|
|gsg<br>~~0~~001|733501|901.5|151361|338.2|0.04|216|50|66601|61.9|0.04|0.23|50|10391|90|
|himmel11|3|0.0|1|0.0|0.00|11|7|1|0.0|0.00|0.00|7|0|7|
|himmel16|2755|2.4|2709|2.4|0.00|66|0|2709|2.4|0.00|0.00|0|0|0|
|house|40001599|3600.0|71|0.3|0.01|11|6|71|0.3|0.00|0.01|6|5|8|
|hs62|861|1.3|701|1.2|0.00|27|8|691|1.0|0.00|0.01|8|491|9|
|hybriddynamic<br>~~f~~ixedcc|1|0.1|1|0.1|0.00|59|26|1|0.0|0.00|0.00|26|0|27|
|hybriddynamic<br>~~v~~arcc|9781|9.1|18035|15.6|0.03|625|37|16221|14.2|0.03|0.04|37|32|40|
|kall<br>circles<br>~~c~~6a|346931|121.7|413896|143.4|0.00|75|7|356091|122.8|0.00|0.59|7|88640|14|
|kall<br>circles<br>~~c~~6b|183845|66.0|152473|50.8|0.00|68|7|150795|55.0|0.00|0.32|7|53639|16|
|kall<br>circles<br>~~c~~7a|265491|84.6|280786|91.2|0.00|128|2|206724|74.0|0.01|0.42|2|83590|12|
|kall<br>circles<br>~~c~~8a|1321535|527.7|4637793|1790.6|0.00|92|9|874238|373.4|0.01|1.56|9|373611|14|
|kall<br>congruentcircles<br>~~c~~31|149|0.4|109|0.4|0.00|19|7|109|0.4|0.00|0.00|7|3|7|
|kall<br>congruentcircles<br>~~c~~32|215|0.3|199|0.4|0.00|23|1|197|0.3|0.00|0.00|1|25|4|
|kall<br>congruentcircles<br>~~c~~41|11|0.3|11|0.3|0.00|10|3|11|0.3|0.00|0.00|3|0|3|
|kall<br>congruentcircles<br>~~c~~42|194|0.4|141|0.4|0.00|39|2|158|0.4|0.00|0.00|2|417|8|
|kall<br>congruentcircles<br>~~c~~51|7191|2.9|9406|3.3|0.00|61|5|9662|3.5|0.00|0.08|5|4523|14|
|kall<br>congruentcircles<br>~~c~~52|1247|0.8|959|1.0|0.00|45|3|995|0.9|0.00|0.00|3|627|8|
|kall<br>congruentcircles<br>~~c~~61|53881|17.1|54788|17.8|0.00|47|6|64917|21.4|0.00|0.10|6|28855|15|
|kall<br>congruentcircles<br>~~c~~62|4000|1.8|3461|1.8|0.00|67|4|3055|1.7|0.00|0.00|4|3201|9|
|kall<br>congruentcircles<br>~~c~~63|3011|1.5|2155|1.4|0.00|44|9|1993|1.3|0.01|0.01|9|4598|13|
|kall<br>congruentcircles<br>~~c~~71|326242|113.3|326242|112.8|0.00|60|0|648184|223.7|0.00|1.31|0|212731|14|
|kall<br>congruentcircles<br>~~c~~72|18849|6.9|17809|6.7|0.00|60|5|17631|6.6|0.01|0.05|5|9435|11|
|kall<br>diffcircles<br>10|11986760|3600.0|3021901|862.9|0.01|62|1|2170571|622.5|0.00|2.84|1|13361|3|
|kall<br>diffcircles<br>5a|2251|1.0|2031|1.0|0.00|50|5|2461|1.0|0.00|0.01|5|1156|11|
|kall<br>diffcircles<br>5b|14051|36|20551|46|000|43|6|15941|39|000|002|6|5460|9|
|kall<br>diffcircles<br>6|24151|.<br>6.7|25431|.<br>5.9|.<br>0.00|38|2|14161|.<br>3.9|.<br>0.00|.<br>0.03|2|86|4|
|kall<br>diffcircles<br>7|72461|14.9|28187|7.9|0.01|52|2|27374|7.5|0.00|0.01|2|270|7|
|kall<br>diffcircles<br>8|5773801|1344.1|5621451|1287.7|0.01|56|8|5621451|1286.7|0.00|6.38|8|1|8|
|kall<br>diffcircles<br>9|1053901|259.2|12988887|3600.0|0.01|53|1|13756590|3600.0|0.00|15.29|1|13901|6|
|linear|1|2.8|1|2.7|0.00|51|10|1|2.8|0.00|0.00|10|0|16|
|mathot5<br>7|33|02|33|02|000|16|0|33|02|000|000|0|0|1|
|p<br><br>mathopt5<br>8|33|.<br>0.3|33|.<br>0.2|.<br>0.00|19|0|33|.<br>0.2|.<br>0.00|.<br>0.00|0|0|1|
|oaer|2|0.1|1|0.0|0.00|13|2|1|0.0|0.00|0.00|2|0|3|
|pointpack04|13|0.2|5|0.1|0.01|25|2|5|0.1|0.00|0.00|2|1|3|
|ointack06|10161|36|6263|23|000|56|1|6515|23|000|003|1|833|4|
|pp<br>pointpack08|456455|.<br>175.3|456455|.<br>174.8|.<br>0.01|52|0|405110|.<br>156.9|.<br>0.00|.<br>0.83|0|195310|7|
|portfol<br>~~b~~uyin|4|0.1|4|0.2|0.01|93|13|4|0.2|0.00|0.00|13|0|20|
|prob06|1|0.0|1|0.0|0.00|8|2|1|0.0|0.00|0.00|2|0|2|
|prob07|139911|269.3|24081|51.1|0.01|151|48|30061|73.6|0.01|0.29|48|24072|52|
|process|100|0.4|131|0.5|0.00|59|8|131|0.5|0.00|0.00|8|0|10|

<!-- page 71 -->

**Table 8** continued 

||SCIP pl|ain||SCI|P+OBBT|||||SCIP+|OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|procsyn|1|3.1|1|3.2|0.00|60|1|1|3.2|0.00|0.00|1|0|0|
|st<br>bpaf1a<br><br>|11<br>|0.1<br>|3<br>|0.0<br>|0.00<br>|21<br>|13<br>|1<br>|0.0<br>|0.00<br>|0.00<br>|13<br>|100<br>|13<br>|
|st<br>bsj2<br><br>|11<br>|0.1<br>|7<br>|0.1<br>|0.00<br>|9<br>|4<br>|7<br>|0.1<br>|0.00<br>|0.00<br>|4<br>|2<br>|4<br>|
|st<br>bsj4|3|0.0|3|0.0|0.00|11|6|3|0.0|0.00|0.00|6|0|6|
|st<br>e04|17|0.2|21|0.2|0.00|73|2|21|0.2|0.00|0.00|2|4|5|
|st<br>e05|64|0.3|66|0.2|0.00|12|5|66|0.2|0.00|0.00|5|0|5|
|st<br>e07|89|0.3|85|0.3|0.00|15|1|85|0.3|0.00|0.00|1|0|2|
|st<br>e08|1|0.0|1|0.0|0.00|5|4|1|0.0|0.00|0.00|4|0|4|
|st<br>e09|11|0.1|11|0.1|0.00|6|4|11|0.1|0.00|0.00|4|0|4|
|st<br>e11|6|0.2|6|0.2|0.00|4|0|6|0.2|0.00|0.00|0|0|0|
|st<br>e16|35|0.3|23|0.3|0.00|49|9|21|0.2|0.01|0.00|9|7|6|
|st<br>e19|145|0.3|145|0.3|0.00|17|0|145|0.3|0.00|0.00|0|0|0|
|st<br>e22|1|0.0|1|0.0|0.00|6|3|1|0.0|0.00|0.00|3|0|3|
|st<br>e24|3|0.0|3|0.0|0.00|7|3|3|0.0|0.00|0.00|3|0|3|
|st<br>e25|15|0.1|11|0.1|0.00|15|6|11|0.1|0.00|0.00|6|0|2|
|st<br>e26|1|0.0|1|0.0|0.00|4|2|1|0.0|0.01|0.00|2|0|4|
|st<br>e28|3|0.0|1|0.0|0.00|11|7|1|0.0|0.00|0.00|7|0|7|
|st<br>e30|97|0.4|97|0.4|0.00|25|2|97|0.4|0.00|0.00|2|2|2|
|st<br>e33<br>|89<br>|0.3<br>|85<br>|0.3<br>|0.00<br>|15<br>|1<br>|87<br>|0.3<br>|0.00<br>|0.00<br>|1<br>|12<br>|3<br>|
|st<br>e41|13|0.2|11|0.2|0.00|50|11|11|0.2|0.00|0.00|11|12|15|
|st<br>fp7a|3815|1.2|213|0.3|0.00|47|19|227|0.4|0.02|0.00|19|381|19|
|st<br>fp7b|1885|0.9|1667|0.8|0.00|21|7|1320|0.7|0.00|0.00|7|1141|7|
|st<br>fp7c|3347|1.1|857|0.6|0.00|26|10|901|0.6|0.00|0.00|10|1655|10|
|st<br>fp7d|3777|1.1|507|0.4|0.01|51|19|413|0.5|0.01|0.00|19|804|19|
|st<br>fp7e|5415|1.4|7877|1.9|0.00|24|6|7710|1.8|0.00|0.04|6|6550|6|
|st<br>glmp<br>~~f~~p1|5|0.1|1|0.0|0.00|8|4|1|0.0|0.01|0.00|4|0|2|
|st<br>glmp<br>~~f~~p2|9|0.1|5|0.1|0.00|9|3|5|0.1|0.00|0.00|3|0|2|
|st<br>glmp<br>~~f~~p3|3|0.0|3|0.0|0.00|17|3|3|0.0|0.00|0.00|3|0|0|
|st<br>glmp<br>~~k~~k90|9|0.0|7|0.0|0.00|7|3|7|0.1|0.00|0.00|3|0|3|
|st<br>glmp<br>~~k~~k92|3|00|1|00|000|10|2|1|00|000|000|2|0|3|
|st<br>glmp<br>~~k~~ky|1|.<br>0.0|1|.<br>0.0|.<br>0.00|7|3|1|.<br>0.0|.<br>0.00|.<br>0.00|3|0|3|
|st<br>glmp<br>~~s~~s1|21|0.1|21|0.1|0.00|7|2|21|0.1|0.00|0.00|2|2|2|
|st<br>glmp<br>~~s~~s2|1|0.0|1|0.0|0.00|6|3|1|0.0|0.00|0.00|3|0|3|
|st<br>iqpbk1|37|0.3|31|0.3|0.00|42|2|31|0.3|0.00|0.00|2|0|7|
|st<br>iqpbk2|39|0.3|29|0.3|0.00|48|2|29|0.3|0.00|0.00|2|0|7|
|st<br>jcbpaf2|105|0.2|7|0.1|0.00|45|12|7|0.1|0.00|0.00|12|1|12|
|st<br>pan1|7|01|7|01|000|9|1|7|01|000|000|1|2|4|
|st<br>ph1|3|.<br>0.0|1|.<br>0.0|.<br>0.00|12|4|1|.<br>0.0|.<br>0.00|.<br>0.00|4|0|6|
|st<br>ph14|3|0.0|1|0.0|0.00|6|4|1|0.0|0.00|0.00|4|0|4|
|st<br>ph15|11|0.1|5|0.1|0.00|11|4|5|0.1|0.00|0.00|4|40|4|
|st<br>ph2|1|0.1|1|0.1|0.00|13|4|1|0.1|0.00|0.00|4|0|6|
|st<br>ph20|5|0.0|3|0.0|0.00|14|3|3|0.0|0.00|0.00|3|0|2|
|h3|3|00|1|00|000|8|5|1|00|000|000|5|0|5|
|st<br>p||.||.|.||||.|.|.||||
|st<br>phex|1|0.0|1|0.0|0.00|10|4|1|0.0|0.00|0.00|4|0|2|
|st<br>qpc-m0|15|0.1|15|0.1|0.00|0|0|15|0.1|0.00|0.00|0|0|0|
|st<br>qpc-m1|23|0.1|9|0.1|0.00|15|6|7|0.1|0.00|0.00|6|1|6|
|st<br>qpc-m3a|171|04|181|04|000|35|1|181|04|000|000|1|33|10|
|st<br>qpc-m3b|9|.<br>0.1|7|.<br>0.1|.<br>0.00|98|7|7|.<br>0.1|.<br>0.00|.<br>0.00|7|1|9|
|st<br>qpk1|13|0.1|13|0.1|0.00|0|0|13|0.1|0.00|0.00|0|0|0|
|st<br>qpk2|35|0.3|35|0.3|0.00|19|0|35|0.3|0.00|0.00|0|39|6|
|st<br>qpk3|234|0.2|234|0.3|0.00|34|0|234|0.3|0.00|0.00|0|472|11|
|st<br>rv1|19|0.1|17|0.1|0.00|24|10|17|0.1|0.00|0.00|10|8|12|
|st<br>rv2|63|0.4|70|0.3|0.00|42|21|69|0.4|0.00|0.00|21|49|21|
|st<br>rv3|341|04|301|04|000|66|20|297|04|000|000|20|86|23|
|st<br>rv7|297|.<br>0.4|255|.<br>0.4|.<br>0.00|70|28|255|.<br>0.4|.<br>0.00|.<br>0.01|28|111|31|

<!-- page 72 -->

**Table 8** continued 

||SCIP p|lain||SCIP|+OBBT|||||SCIP+|OBBT+LV|B|||
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Instance|_n_|_t_|_n_|_t_|_tobbt_|lp|_bobbt_|_n_|_t_|_tobbt_|_t_lvb|_bobbt_|_b_lvb|lvb|
|st<br>rv8|573|0.6|463|0.5|0.01|82|27|321|0.5|0.01|0.00|27|120|31|
|st<br>rv9|1361|1.1|1931|1.0|0.00|88|31|1691|0.9|0.01|0.02|31|2886|37|
|st<br>z|11|0.1|7|0.1|0.00|5|5|7|0.1|0.00|0.00|5|0|4|
|supplychainp1<br>~~0~~20306|21|0.7|25|0.9|0.02|276|16|31|0.8|0.02|0.00|16|131|34|
|supplychainr1<br>~~0~~20306|14|0.3|14|0.6|0.01|8|4|14|0.5|0.00|0.00|4|104|11|
|supplychainr1<br>~~0~~30510|4|0.1|4|0.2|0.04|463|22|4|0.2|0.04|0.00|22|0|28|
|syn05m|3|0.2|2|0.1|0.01|21|3|2|0.1|0.00|0.00|3|0|4|
|syn05m03h|3|0.4|4|0.5|0.01|241|33|4|0.5|0.01|0.00|33|37|44|
|wastewater02m1|95|0.3|151|0.3|0.00|29|9|121|0.3|0.00|0.00|9|59|12|
|wastewater02m2|127|0.6|137|0.7|0.01|113|1|139|0.6|0.01|0.00|1|75|15|
|wastewater04m1|111|0.4|1141|0.6|0.00|61|6|151|0.4|0.00|0.00|6|52|18|
|wastewater04m2|108|0.7|69|0.7|0.01|99|10|69|0.7|0.01|0.00|10|53|20|
|wastewater05m1|478|3600.0|7591|5.0|0.00|122|3|6191|4.7|0.01|0.04|3|9730|16|
