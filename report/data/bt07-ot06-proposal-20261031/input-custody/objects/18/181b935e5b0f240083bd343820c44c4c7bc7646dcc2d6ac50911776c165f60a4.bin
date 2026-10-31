<!-- page 1 -->

# **Exploiting Tree Decomposition and Soft Local Consistency in Weighted CSP** 

## **Simon de Givry and Thomas Schiex** 

INRA, Toulouse, France _{_ degivry,tschiex _}_ @toulouse.inra.fr 

## **Gerard Verfaillie** 

ONERA - DCSD, Toulouse, France verfaillie@cert.fr 

#### **Abstract** 

Several recent approaches for processing graphical models (constraint and Bayesian networks) simultaneously exploit graph decomposition and local consistency enforcing. Graph decomposition exploits the problem structure and offers space and time complexity bounds while hard information propagation provides practical improvements of space and time behavior inside these theoretical bounds. 

Concurrently, the extension of local consistency to weighted constraint networks has led to important improvements in branch and bound based solvers. Indeed, soft local consistencies give incrementally computed strong lower bounds providing inexpensive yet powerful pruning and better informed heuristics. 

In this paper, we consider combinations of tree decomposition based approaches and soft local consistency enforcing for solving weighted constraint problems. The intricacy of weighted information processing leads to different approaches, with different theoretical properties. It appears that the most promising combination sacrifices a bit of theory for improved practical efficiency. 

## **Introduction** 

Graphical model processing is a central problem in AI. In the last years, in order to solve satisfaction, optimization or counting problems, several algorithms have been proposed that simultaneously exploit a decomposition of the graph of the problem and the propagation of hard information using local consistency enforcing. This includes algorithms such as Recursive Conditioning (RC) (Darwiche 2001), Backtrack bounded by Tree Decomposition (BTD) (Terrioux & Jegou 2003), AND-OR tree and graph search (Marinescu & Dechter 2005b; 2005a), all related to Pseudo-tree search (Freuder & Quinn 1985). 

Implicitly or not, all these algorithms exploit the properties of Tree Decompositions (Bodlaender 2005) which capture structural independence information, in order to obtain theoretical bounds on the time and space complexity of the algorithms. The combination with hard information propagation provides additional pruning leading to im- 

Copyright _⃝_ c 2006, American Association for Artificial Intelligence (www.aaai.org). All rights reserved. 

proved practical time and space complexity inside the original bounds. Note however that in the context of tree-search, these bounds are obtained at the cost of restricted freedom in variable assignment ordering (see (Bacchus, Dalmao, & Pitassi 2003) on this topic). 

In this paper, we are specifically interested in optimization problems in the framework of valued and weighted constraint networks (Schiex, Fargier, & Verfaillie 1995). Weighted constraint networks (WCN) provide a very general model with several applications in domains such as _resource allocation_ , _combinatorial auctions_ and _bioinformatics_ . 

In a first part, we show that, with a limited weakening of existing theoretical complexity bounds, an alternative combination of tree decomposition and branch and bound can be defined. In a second part, we exploit the extension of local consistency to WCN.This extension has lead to increasingly efficient branch and bound algorithms using increasingly strong local consistency properties (Cooper & Schiex 2004; Larrosa & Schiex 2004; 2003).They offer incrementally maintained strong bounds and also contribute to better informed variable and value ordering. Introduced in tree decomposition based approaches, they should enhance their practical time and space complexities and also provide better guidance. 

Taken together, these two parts show the increased intricacy of weighted information processing, leading to different possible combinations, each having different theoretical properties and practical efficiencies. 

## **Preliminaries** 

A weighted binary CSP (WCSP) is a triplet ( _X, D, W_ ). _X_ = _{_ 1 _, . . . , n}_ is a set of _n_ variables. Each variable _i ∈ X_ has a finite domain _Di ∈ D_ of values than can be assigned to it. The maximum domain size is _d_ . _W_ is a set of soft constraints (or cost functions). A binary soft constraint _Wij ∈ W_ is a function _Wij_ : _Di × Dj �→_ [0 _, k_ ] where _k_ is a given maximum integer cost corresponding to a completely forbidden assignment (expressing hard constraints). If they do not exist, we add to _W_ one unary cost function for every variable such that _Wi_ : _Di �→_ [0 _, k_ ] and a zero arity constraint _W_ ∅ (a constant cost payed by any assignment). All these additional cost functions have initial value 0, leaving the semantics of the problem unchanged. 

The problem is then to find a complete assignment

<!-- page 2 -->

with a minimum cost: min( _a_ 1 _,a_ 2 _,...,an_ ) _∈_<sup>�</sup> _i_<sup>_Di{W_∅+</sup> � _ni_ =1<sup>_Wi_(</sup><sup>_ai_)+�</sup> _Wij ∈W_<sup>_Wij_(</sup><sup>_ai, aj_)</sup><sup>_}_,anoptimization</sup> problem with an associated NP-complete decision problem. The constraint graph of a WCSP is a graph _G_ = ( _X, E_ ) with one vertex for each variable and one edge ( _i, j_ ) for every binary constraint _Wij ∈ W_ . A tree decomposition of this graph is defined by a tree ( _C, T_ ). The set of nodes of the tree is _C_ = _{C_ 1 _, . . . , Cm}_ where _Ce_ is a set of variables ( _Ce ⊂ X_ ) called a cluster. _T_ is a set of edges connecting clusters and forming a tree (a connected acyclic graph). The set of clusters _C_ must cover all the variables (<sup>�</sup> _Ce∈C_<sup>_Ce_=</sup><sup>_X_)andalltheconstraints</sup> ( _∀_ ( _i, j_ ) _∈ E, ∃Ce ∈ C s.t. i, j ∈ Ce_ ). Furthermore, if a variable _i_ appears in two clusters _Ce_ and _Cg_ , _i_ must also appear in all the clusters _Cf_ on the unique path from _Ce_ to _Cg_ in ( _C, T_ ). 

The rationale behind this definition is that acyclic problems can be solved with a good theoretical complexity. Thus, a tree decomposition decomposes a problem in subproblems (clusters) organized in an acyclic graph and in such a way that the variables that relate two adjacent clusters (variables whose removal disconnects the subproblems) are obtained by intersecting the two clusters. 

This is illustrated on Figure 1 where the graph of a frequency assignment problem is covered by clusters defining a tree decomposition. Because of the usual emphasis on purely random problems, one may think that such nice decompositions are exceptional but the emphasis on modularity in design problems and the (spatial or temporal) locality of many problems easily induce such structures. 

The tree-width of a tree decomposition ( _C, T_ ) is equal to max _Ce∈C{|Ce|} −_ 1, denoted _w_ in the sequel. The treewidth _w_<sup>_∗_</sup> of _G_ is the minimum tree-width over all tree decompositions of _G_ (also called the induced-width of _G_ ). If a root _Cr ∈ C_ is chosen, the maximum number of variables appearing in a path starting from _Cr_ is called the tree-height of the decomposition. Finding a minimum tree-width or a minimum tree-height decomposition is NP-hard. 

## **Exploiting tree decompositions** 

For a given WCSP, we consider a rooted tree decomposition ( _C, T_ ) with an arbitrary root _C_ 1. We denote by _Father_ ( _Ce_ ) (resp. _Sons_ ( _Ce_ )) the parent (resp. set of sons) of _Ce_ in _T_ . The separator of _Ce_ is the set _Se_ = _Ce ∩Father_ ( _Ce_ ). The set of proper variables of _Ce_ is _Ve_ = _Ce \ Se_ . Note that the _Ve_ family defines a partition of _X_ . For a given variable _i ∈ X_ , we denote by [ _i_ ] the index of the cluster such that _i ∈ V_ [ _i_ ]. 

The essential property of tree decomposition is that assigning _Se_ separates the initial problem in two subproblems which can then be solved independently. The first subproblem, denoted _Pe_ , is defined by the variables of _Ce_ and all its descendant clusters in _T_ and by all the cost functions involving at least one proper variable of these clusters. The remaining constraints, together with the variables they involve, define the remaining subproblem. 

This property has been exploited by many related algorithms. In a branch and bound framework, this property may be exploited by restricting the variable ordering. Imagine all 



Figure 1: The constraint graph of preprocessed RLFAP SCEN-06 problem covered by clusters and the associated tree decomposition using C1 as root. Problem _P_ 5 is outlined with separator _S_ 5 = _{_ 57 _,_ 72 _}_ . The constraint _W_ 57 _,_ 72 inside _S_ 5 is not part of _P_ 5. _P_ 6 has a separator _S_ 6 = _{_ 69 _}_ . 

the variables of a cluster _Ce_ are assigned before any of the remaining variables in its son clusters and consider a current assignment _A_ . Then, for any cluster _Cf ∈ Sons_ ( _Ce_ ), and for the current assignment _Af_ of the separator _Sf_ , the subproblem _Pf_ under assignment _Af_ (denoted _Pf /Af_ ) can be solved independently from the rest of the problem. If memory allows, the _optimal cost_ of _Pf /Af_ may be recorded which means it will never be solved again for the same assignment of _Sf_ . 

If _d_ is the maximum domain size, _h_ the decomposition tree-height and _w_ the tree-width, this idea applied recursively with no recording guarantees that a cluster _Ce_ will never be visited more than _d_ to the power of the number of variables in the path from the root to _Ce_ (proper variables excluded). This gives a guaranteed bound on the number of visited nodes which is dominated by _O_ ( _d_<sup>_h_</sup> ). This covers Pseudo-Tree or AND-OR tree search, also applied to WCSP in (Larrosa, Meseguer, & Sanchez 2002; Marinescu & Dechter 2005b). 

With recording, a cluster _Ce_ will never be visited more than the number of assignments of _Se_ . Given the number of variables in _Ve_ , this means that the number of nodes is dominated by _O_ ( _d_<sup>_w_+1</sup> ), _w_ + 1 being the size of the largest cluster. This gives algorithms such as RC with full recording, BTD and AND-OR graph search, which can be considered as structural learning algorithms. The side effect is that the memory required may be exponential in the separator size.

<!-- page 3 -->

### **Exploiting better upper bounds** 

Traditional depth-first branch and bound algorithms are treesearch algorithms exploiting two bounds. In the WCSP case, where a minimum cost solution is sought, the best known solution so far provides an upper bound on the optimum. During search, at a given node, an extra dedicated lower bounding mechanism provides a lower bound on the cost of any complete assignment below the current node. If the lower bound exceeds the upper bound, one can backtrack. Typically, when search starts, the upper bound is either set to maximum cost _k_ or to the cost of a solution found e.g. by local search. 

With the basic combination of tree decomposition with branch and bound, as in BTD applied to optimization problems (Jegou & Terrioux 2004), once a separator _Se_ is assigned, the corresponding problem _Pe/Ae_ is solved as an independent problem. This means that its initial upper bound is set to _k_ . 

So, existing algorithms such as BTD or AND-OR search do not impose any initial upper bound when solving a subproblem. Although this effectively guarantees that the optimum of _Pe/Ae_ will be computed, it provides limited pruning. Furthermore, this optimal cost, once combined with the cost of already totally assigned clusters and with existing lower bounds on the remaining unexplored clusters may well exceed the cost of the best solution found so far: useless optimization has been performed. 

It may therefore be better to start solving _Pe/Ae_ with a non trivial upper bound obtained by taking the difference between the upper bound associated with the parent problem _PFather_ ( _Ce_ ) and a lower bound on _PFather_ ( _Ce_ ) but _Pe_ . However, this has a bad side-effect: after solving a subproblem, if a solution with a cost strictly lower than the initial upper bound is found, this solution is optimal and can be recorded as such. But if no solution is found, we just have a new lower bound on the optimum of _Pe/Ae_ . The lower bound and the fact it is optimal can be recorded in _LBPe/Ae_ and _OptPe/Ae_ respectively, initially set to 0 and _false_ . 

If the search comes back later to the problem _Pe/Ae_ , and even if this lower bound has been recorded, the subproblem may need to be solved again. However, since the lower bound recorded will necessarily be improved at each search, the number of successive resolutions is bounded by _k_ (and more tightly by the optimum of _Pe/Ae_ ). 

The resulting algorithm has the same space complexity as BTD and the number of visited nodes is bounded by _O_ ( _k.d_<sup>_w_+1</sup> ) where _w_ is the tree-width of the decomposition used. Note that because it still exploits problem decomposition, the number of nodes is also dominated by _O_ ( _d_<sup>_h_</sup> ) where _h_ is the decomposition tree-height (thus still better than branch and bound in _O_ ( _d_<sup>_n_</sup> )). 

## **Local consistency and tree decomposition** 

Independently of tree decomposition approaches, the algorithmics of WCSP has been widely improved in the last years by exploiting the extension of local consistency to cost functions.Several increasingly stronger local consistencies have been defined since then (soft node and arc con- 

sistency (Larrosa & Schiex 2004), full directional arc consistency (DAC/FDAC) (Larrosa & Schiex 2003; Cooper & Schiex 2004)), leading to increasingly efficient branch and bound algorithms. 

As in the classical case, enforcing local consistency on the initial problem provides in polynomial time an _equivalent_ problem – defining the same cost distribution on complete assignments – with possible smaller domains. It may also increase the value of _W_ ∅ and the costs _Wi_ ( _a_ ) associated with domain values. _W_ ∅ defines a strong lower bound which can be exploited by branch and bound algorithms while the updated _Wi_ ( _a_ ) can inform variable and value orderings. 

For our purpose, we point out that enforcing such local consistencies is done by the repeated application of atomic operations called _arc equivalence preserving transformations_ (Cooper & Schiex 2004). If we consider two cost functions _Wij_ and _Wi_ , a value _a ∈ Di_ and a cost _α_ , we can add _α_ to _Wi_ ( _a_ ) and subtract _α_ from every _Wij_ ( _a, b_ ) for all _b ∈ Dj_ . Simple arithmetics shows that the global cost distribution is unchanged while costs may have moved from the binary to the unary level (if _α >_ 0, this is called a Projection) or from the unary to the binary level (if _α <_ 0, this is called an Extension). In these operations, any cost above _k_ , the maximum allowed cost, can be considered as infinite and is thus unaffected by subtraction. If no negative cost appears and if all costs above _k_ are set to _k_ , the remaining problem is always a valid and equivalent WCSP. 

The same mechanism, at the unary level, can be used to move costs from the _Wi_ to _W_ ∅. Finally, any value _a_ such that _Wi_ ( _a_ ) + _W_ ∅ is equal to _k_ can be deleted. 

From this description, one may already see that, even if it preserves the cost of complete assignments, local consistency may move costs between clusters, thereby invalidating previously recorded information. 

**Binary projection and extension** Moving costs between cost functions _Wij_ and _Wi_ ( _a_ ) may modify the cost distributions (and therefore the recorded optima) of subproblems. This happens only when _Wi_ and _Wij_ are associated to different subproblems, such as _W_ 72 _∈ C_ 1 and _W_ 72 _,_ 69 _∈ C_ 5 in Fig. 1, and thus when the first cluster from the root containing _i_ , _C_ [ _i_ ], is an ascendant of _C_ [ _j_ ]. In this case, the cost distribution of _P_ [ _j_ ] and of all ascendant subproblems up to (but not including) _P_ [ _i_ ] is decreased or increased (according to _α_ ’s sign). 

We store these cost modifications in a specific _backtrackable_ data structure ∆ _Wi_<sup>_e_(</sup><sup>_a_).Thereisonecountforevery</sup> value of every variable in every separator, resulting in a reasonable _O_ ( _mnd_ ) space complexity. 

Initially, ∆ _W_ is set to zero. When an arc equivalence preserving operation is performed as above, all the ∆ _Wi_<sup>_e_(</sup><sup>_a_)</sup> counters for all separators _Se_ , from _S_ [ _j_ ] up to _S_ [ _i_ ] (excluded) are updated: ∆ _Wi_<sup>_e_(</sup><sup>_a_) := ∆</sup><sup>_W e_</sup> _i_<sup>(</sup><sup>_a_) +</sup><sup>_α_.</sup> 

During the search, when a separator _Se_ is assigned by assignment _Ae_ , we can obtain the total cost that has been moved out of the subproblem by summing up all the ∆ _Wi_<sup>_e_(</sup><sup>_a_)forallvalues(</sup><sup>_i, a_)intheseparatorassignment</sup> _Ae_ and correct any recorded information. This summa-

<!-- page 4 -->

tion is denoted ∆ _W Pe/Ae_ in the following. For instance, in Fig. 1, ∆ _W P_ 5 _/A_ 5 = ∆ _W_ 57<sup>5(</sup><sup>_a_) + ∆</sup><sup>_W_5</sup> 72<sup>(</sup><sup>_b_)with</sup><sup>_A_5=</sup> _{_ (57 _, a_ ) _,_ (72 _, b_ ) _}_ . 

**Unary projection** Local consistency enforcing uses a similar mechanism to move costs from unary cost functions _Wi_ to the problem lower bound _W_ ∅. In order to avoid corresponding subproblem cost modification, we split _W_ ∅ into local _W_ ∅<sup>_e_cost functions, each associated to one cluster.</sup> When cost from a unary constraint _Wi_ is moved to the zero arity level, it is moved to _W_ ∅<sup>[</sup><sup>_i_].For a given subproblem</sup><sup>_Pe_,</sup> its associated lower bound is obtained by summing up all local _W_ ∅<sup>_f_for all the clusters</sup><sup>_Cf_in</sup><sup>_Pe_defining a local lower</sup> bound denoted _W_ _~~e~~_ ∅<sup>.Forthecompleteproblem,thislocal</sup> lower bound is equal to the global lower bound _W_ ∅. 

For any strict subproblem _Pe, e ∈{_ 2 _, . . . , m}_ and any assignment _Ae_ , we may therefore have two lower bounds, one provided by the lower bound recording mechanism ( _LBPe/Ae −_ ∆ _W Pe/Ae_ ) and the other one provided by local consistency ( _W_ _~~e~~_ ∅<sup>).Inthefollowing,weusethemaxi-</sup> mum of these two bounds, denoted as _lb_ ( _Pe/Ae_ ). We generalize the previous definition for any subproblem _Pe, e ∈ {_ 1 _, . . . , m}_ and any partial assignment _A_ : _lb_ ( _Pe/A_ ) = _W_ ∅<sup>_e_+ �</sup> _Cf ∈Sons_ ( _Ce_ )<sup>_lb_(</sup><sup>_Pf/Af_), taking into account local</sup> consistency and recorded lower bounds as soon as their separator is completely assigned by _A_ . For instance, in Fig. 1, let _A_ = _{_ (57 _, a_ ) _,_ (72 _, b_ ) _,_ (69 _, c_ ) _}_ , then _lb_ ( _P_ 5 _/A_ ) = _W_ ∅<sup>5+</sup><sup>_lb_(</sup><sup>_P_6</sup><sup>_/A_6)</sup> = _W_ ∅<sup>5+</sup> ~~6~~ max _{W_ ∅<sup>_, LB_</sup> _P_ 6 _/A_ 6<sup>_−_</sup> ∆ _W P_ 6 _/A_ 6 _}_ = _W_ ∅<sup>5+ max</sup><sup>_{W_6</sup> ∅<sup>+</sup> _W_ ∅<sup>7</sup><sup>_, LB_</sup> _P_ 6 _/A_ 6<sup>_−_∆</sup><sup>_W_6</sup> 69<sup>(</sup><sup>_c_)</sup><sup>_}_with</sup><sup>_A_6=</sup><sup>_{_(69</sup><sup>_, c_)</sup><sup>_}_.</sup> 

if _lb_ ( _P_ 5 _/A_ ) + _Wi_ ( _u_ ) _≥ cub_ and any value _v ∈ Dj_ with ~~5~~ variable _j ∈ V_ 6 _∪ V_ 7 is removed if _W_ ∅<sup>+</sup><sup>_Wj_(</sup><sup>_v_)</sup><sup>_≥cub_.</sup> 

**Value removal based on local and global cuts** Inside a subproblem, a value can be removed for local reasons if _W_ _~~e~~_ ∅<sup>+</sup><sup>_Wi_(</sup><sup>_a_)</sup><sup>_≥cub_butalso,asintraditionalbranchand</sup> bound, for global reasons, if _W_ ∅ + _Wi_ ( _a_ ) _≥ gub_ . Because neither of these conditions includes the other, they can both be useful. However, the global condition may prune the exploration of cluster _Ce_ to the point that we first lose the guarantee that if a solution is found, it is optimal, but also the guarantee that an improved lower bound can be deduced from the absence of solution. Even if a lower bound can still be inferred by collecting leaf costs, the number of successive resolutions is not bounded anymore by _k_ and the only bound on the total number of nodes is always in _O_ ( _d_<sup>_h_</sup> ). When recording is used, this approach is therefore dominated in theory (either in time or space) by previous approaches. Since experimental results (not reported) did not exhibit interesting performances, this double-cut approach is only considered without recording (Pseudo-tree search). 

Below, we present the pseudo-code of the Lc-BTD<sup>+</sup> algorithm combining tree decomposition and a given level of local consistency (Lc). This algorithm uses our initial enhanced upper bound (line 1), value removal based on local cuts and optional recording (lines 2 and 3). The initial call is Lc-BTD<sup>+</sup> ( _∅_ , _C_ 1, _V_ 1, _k_ ) . It assumes an already Lc-consistent problem and returns its optimum. Function pop( _S_ ) returns an element of _S_ and remove it from _S_ . Lc-BTD<sup>+</sup> has 

##### **Function** Lc-BTD<sup>+</sup> ( _A_ , _Ce_ , _V_ , _cub_ ) : integer 

**if** ( _V_ = _∅_ ) **then** 

_S_ := _Sons_ ( _Ce_ ) ; 

**Value removal based on local cuts** The last mechanism used in local consistency enforcing is value removal. Here, any value _a ∈ Di_ such that _W_ ∅ + _Wi_ ( _a_ ) is larger than the global upper bound _gub_ (the best known solution cost) can be removed. For a subproblem _Pe_ , we replace this <u>global</u> condition by a local one _W_ _~~e~~_ ∅<sup>+</sup><sup>_Wi_(</sup><sup>_a_)</sup><sup>_≥cub_where</sup> _W_ _~~e~~_ ∅<sup>and</sup> _cub_ are the lower and upper bounds of the currently solved problem _Pe_ . A better pruning rule can be deduced by taking into account local consistency and recorded information as in _lb_ ( _Pe/A_ ) but without using _LBPf /Af_ if _Pf_ includes value _a_ (not counting twice the same cost _Wi_ ( _a_ )). We apply this pruning rule only to variables in the current subproblem _Pe_ . 

By doing so, we ensure that any value removed in a given subproblem _Pe_ is also forbidden in every subproblem _Pf_ included in _Pe_ . Thus the set of removed values for one subproblem _Pe_ , is still valid in all the subproblems _Pf_ such that _Cf ∈ Sons_ ( _Ce_ ), and all the propagations made during the exploration of _Ce_ are still valid when exploring _Cf ∈ Sons_ ( _Ce_ ). The proof follows from the fact that the difference between the current upper and lower bounds is monotonically decreasing along a path from the root to a leaf of the cluster tree. 

For instance, in Fig. 1, let _P_ 5 be the current subproblem and _A_ = _{_ (57 _, a_ ) _,_ (72 _, b_ ) _,_ (69 _, c_ ) _}_ be the current partial assignment, any value _u ∈ Di_ with variable _i ∈ V_ 5 is removed 

- _/* Solve all cluster sons whose optima are unknown */_ ; **while** ( _S̸_ = _∅_ and _lb_ ( _Pe/A_ ) _< cub_ ) **do** 

- _Cf_ := pop( _S_ ) _/* Choose a cluster son */_ ; 

- **if** ( _not_ ( _OptPf /Af_ )) **then** 

**1** _cub_<sup>_′_</sup> := _cub − lb_ ( _Pe/A_ ) + _lb_ ( _Pf /Af_ ) ; 

_clb_<sup>_′_</sup> := Lc-BTD<sup>+</sup> ( _A_ , _Cf_ , _Vf_ , _cub_<sup>_′_</sup> ) ; 

- **2** _LBPf /Af_ := _clb_<sup>_′_</sup> + ∆ _W Pf /Af_ ; 

- **3** _OptPf /Af_ := ( _clb_<sup>_′_</sup> _< cub_<sup>_′_</sup> ) ; 

##### **return** _lb_ ( _Pe/A_ ) ; 

##### **else** 

_i_ := pop( _V_ ) _/* Choose an unassigned variable in Ce */_ ; _d_ := _Di_ ; 

_/* Enumerate every value in the domain of i */_ ; **while** ( _d̸_ = _∅_ and _lb_ ( _Pe/A_ ) _< cub_ ) **do** 

_a_ := pop( _d_ ) _/* Choose a value */_ ; 

- Assign _a_ to _i_ and enforce Lc on subproblem _Pe/Ae_ ; 

- **if** ( _lb_ ( _Pe/A ∪{_ ( _i, a_ ) _}_ ) _< cub_ ) **then** 

_cub_ := min( _cub,_ Lc-BTD<sup>+</sup> ( _A ∪{_ ( _i, a_ ) _}_ , _Ce_ , _V_ , _cub_ ) ); 

- **return** _cub_ ; 

the usual worst case space complexity of tree decomposition based algorithms, exponential in the size of the largest separator _Se_ . Because it uses the enhanced local upper bound presented before, the number of nodes explored is bounded

<!-- page 5 -->

by _O_ ( _k.d_<sup>_w_+1</sup> ). Because of branch and bound pruning, it is possible that only a small fraction of the theoretical space will be used. Our implementation uses therefore sparse data structures (hash tables) for recording information. 

## **Experimental results** 

In this section, we perform an empirical comparison of the algorithm Lc-BTD<sup>+</sup> with classical BTD exploiting Forward Checking (FC-BTD) (Jegou & Terrioux 2004), traditional depth-first branch and bound (MFDAC) (Larrosa & Schiex 2003), and Variable Elimination (VE) (Dechter 1999), a dynamic programming algorithm with time and space complexity in _O_ ( _d_<sup>_w_+1</sup> ), on random and real-world binary instances. 

Several versions of our algorithm can be considered: without recording (lines 2 and 3 removed), we get a variant of pseudo-tree search enhanced with local consistency enforcing denoted FDAC-PTS. This algorithm is similar to the AOMFDAC algorithm of (Marinescu & Dechter 2005b). In this case, local and global cuts are used for value removal. For local consistency Lc, we tested Node Consistency (NCBTD+) and the more powerful FDAC (FDAC-BTD+). 

All implementations are in C code (open source solver TOOLBAR `http://carlit.toulouse.inra.fr/ cgi-bin/awki.cgi/SoftCSP` ). Experiments were performed on a 2 _._ 4 GHz Xeon with 4 GB. 

**Randomly generated instances** Tree decomposition approaches are useless for pure unstructured random problems. We designed a structured Max-CSP (violation has unit cost) random problem generator using a binary clique tree. The model parameters are ( _w, s, h_<sup>_′_</sup> _, d, t_ ) where _w_ +1 is the clique size, _s_ the separator size, _h_<sup>_′_</sup> the height of the clique tree, _d_ the domain size, and _t_ the constraint tightness (percentage of forbidden tuples). The total number of variables is equal to _n_ = _s_ + ( _w_ + 1 _− s_ )(2<sup>_h′_</sup> _−_ 1). Our tree decomposition method produces a tree-width equal to _w_ and a tree-height equal to _h_ = _h_<sup>_′_</sup> ( _w_ + 1 _− s_ ) + _s_ . We have generated and solved ( _w_ = 9 _, h_<sup>_′_</sup> = 3 _, d_ = 5) clique trees with varying separator sizes _s ∈{_ 2 _,_ 5 _,_ 7 _}_ and varying constraint tightness _t ∈_ [30 _,_ 90]% (over-constrained instances only). Average over 50 instances are reported. All algorithms (except VE) use the _dom/deg_ dynamic variable ordering heuristic (locally inside clusters for tree decomposition based methods). For value selection we consider values in increasing order of unary cost _Wi_ . The DAC variable ordering is lexicographic. The tree decomposition and the variable elimination order are computed using the maximum cardinality search (MCS) heuristic (Tarjan & Yannakakis 1984) with linear time complexity in _O_ ( _n_ + _|E|_ ). A root minimizing the tree-height is used. The cpu-time reported excludes the time to compute a tree-decomposition (always less than 10 ms) and is limited to 5 minutes per instance (unsolved instances are assigned a 5 minute solving time). Fig. 2 reports times in seconds and memory usage in number of recorded lower bounds. 

For weak local consistencies such as FC and NC (which provide the same lower bound), our enhanced initial upper bound saves space at the cost of time on these prob- 

lems. With a stronger local consistency, FDAC-BTD+ is always among the best algorithms and may outperform FCBTD by two orders of magnitude for large separator size and high constraint tightness. For small/medium separators, recording seems to be a crucial ingredient for efficiency and FDAC-PTS is even dominated by NC/FC recording approaches in this case. MFDAC was unable to solve the instances with small separator size and large number of variables. Finally, variable elimination took constant time and space (bounded by _d_<sup>_w_+1</sup> = 5<sup>10</sup> = 9 _._ 8 10<sup>6</sup> ). Over all instances, the number of successive resolutions of any subproblem _Pe/Ae_ never exceeded 11 for FDAC-BTD+ and 17 for NC-BTD+, far from the theoretical bound defined by the largest optimal cost, here equal to 202. 

**Real-world instances** The Radio Link Frequency Assignment Problem (RLFAP) (Cabon _et al._ 1999) consists in assigning frequencies to a set of radio links in such a way that all the links may operate together without noticeable interference. Some RLFAP instances can be naturally cast as weighted binary CSPs. We focused on instance SCEN-06 and its sub-instances SUB1 and SUB4. Compared to the previous settings, we used the best known solution cost (optimal) as the initial global upper bound, preprocessed the MCS tree decomposition by merging clusters with a separator size strictly greater than 3 (MCS time always less than 10 ms) and used the _2-sided Jeroslow-like_ heuristic for variable selection. The root cluster chosen maximizes the product of domain sizes. By doing so, the root clusters of SCEN-06 and SUB4 are the same (20 variables). Time limit is 10 hours. The same statistics on time and number of recorded lower bounds (#LB) are reported. 

|RLFAP<br>optimum|SU<br>26|B1<br>69|SU<br>32|B4<br>30|SCEN<br>338|-06<br>9|
|---|---|---|---|---|---|---|
|_n, d, w, h_|14_,_44_,_|13_,_14|22_,_44|_,_19_,_21|100_,_44_,_|19_,_67|
|Method|time|#LB|time|#LB|time|#LB|
|FC-BTD|1197|0|-|0|-|-|
|NC-BTD+|490|0|-|0|-|-|
|FDAC-BTD+|14|0<br>|929|0<br>|10,309|326<br>|
|FDAC-PTS|14|_n/a_<br>|851|_n/a_<br>|-|_n/a_<br>|
|MFDAC|14|_n/a_|984|_n/a_|-|_n/a_|



Again, FDAC-BTD+ shows its robustness. Slightly dominated by FDAC-PTS on the SUB4 problem, it is the only algorithm that is able to prove optimality of the full SCEN06 instance. The recording, even if quite limited (326 over a possible maximum of roughly one million(M), used 5.5M times during the exploration of 16M search nodes), is the only difference (except the value removal policy) with FDAC-PTS algorithm that didn’t solve the problem in the 10 hours limit (“-” symbol) but finished in 2 days. Variable elimination didn’t solve any instance due to the 4 GB limit. 

Compared with related work, in (Jegou & Terrioux 2004), FC-BTD without initial global upper bound solved SUB4 in 122,933 seconds. AOMFDAC using a static variable ordering solved the same sub-instance in 47,115 seconds (Marinescu & Dechter 2005b). Both experiments were performed on a 2 _._ 4 GHz Pentium IV computer but used different tree decomposition from us. First solved by a partitioning ap-

<!-- page 6 -->

Figure 2: Time in seconds (y-axis in log-scale) and number of recorded lower bounds (y-axis in linear-scale, its maximum corresponds to the theoretical maximum) to find the optimum and prove optimality of random binary clique trees with various separator sizes _s_ equal to 2, 5, and 7 (from left to right). Algorithms are sorted from the worst (top) to the best (bottom) at _t_ = 90%. _n_ , _d_ , _c_ , _w_ and _h_ are the variable number, domain size, graph connectivity, tree-width, and tree-height respectively. 

proach (SUB4 being the largest component), the full SCEN06 instance was also solved by a specific dynamic programming algorithm in 27,102 seconds on a DEC 2100 A500MP workstation (Koster 1999). However, our approach is more generic, we do not use any specific preprocessing dedicated to frequency assignment problems, and uses less memory (326 compared to roughly one million (Koster 1999)). 

## **Conclusion** 

In this paper, we have proposed a branch and bound algorithm exploiting tree decomposition and local consistency. Among the possible tree decomposition based approaches, we found that the most promising and robust approach combines initial enhanced upper bounds, strong local consistency, _corrected_ recorded lower bounds, and value removal based on local cuts. The resulting algorithm sacrifices a bit of theory for improved practical (time and space) overall efficiency as shown on random and real-world instances. 

We have presented our algorithm in the framework of weighted binary CSP. Our approach is also applicable to non-binary soft constraints, opening the door to other domains such as Max-SAT and MPE in Bayesian Networks. 

## **References** 

Bacchus, F.; Dalmao, S.; and Pitassi, T. 2003. Value elimination: Bayesian inference via backtracking search. In _UAI-03_ , 20–28. Bodlaender, H. 2005. Discovering treewidth. In _Theory and Practive of Computer Science - SOFSEM’2005_ , 1–16. Cabon, B.; de Givry, S.; Lobjois, L.; Schiex, T.; and Warners, J. 1999. Radio link frequency assignment. _Constraints_ 4:79–89. Cooper, M., and Schiex, T. 2004. Arc consistency for soft constraints. _Artificial Intelligence_ 154:199–227. 

Darwiche, A. 2001. Recursive Conditioning. _Artificial Intelligence_ 126(1-2):5–41. 

Dechter, R. 1999. Bucket elimination: A unifying framework for reasoning. _Artificial Intelligence_ 113(1–2):41–85. 

Freuder, E. C., and Quinn, M. J. 1985. Taking advantage of stable sets of variables in constraint satisfaction problems. In _Proc. of IJCAI-85_ , 1076–1078. 

Jegou, P., and Terrioux, C. 2004. Decomposition and good recording. In _Proc. of ECAI-04_ , 196–200. 

Koster, A. 1999. _Frequency assignment: Models and Algorithms_ . Ph.D. Dissertation, Maastricht, The Netherlands. 

Larrosa, J., and Schiex, T. 2003. In the quest of the best form of local consistency for weighted CSP. In _Proc. of IJCAI-03_ , 239– 244. 

Larrosa, J., and Schiex, T. 2004. Solving Weighted CSP by Maintaining Arc-consistency. _Artificial Intelligence_ 159(1-2):1–26. Larrosa, J.; Meseguer, P.; and Sanchez, M. 2002. Pseudo-tree search with soft constraints. In _Proc. of ECAI-02_ , 131–135. 

Marinescu, R., and Dechter, R. 2005a. Advances in and/or branch-and-bound search for constraint optimization. In _CP-2005 workshop on Preferences and Soft Constraints_ . 

Marinescu, R., and Dechter, R. 2005b. And/or branch-and-bound for graphical models. In _Proc. of IJCAI-05_ , 224–229. 

Schiex, T.; Fargier, H.; and Verfaillie, G. 1995. Valued constraint satisfaction problems: hard and easy problems. In _Proc. of IJCAI95_ , 631–637. 

Tarjan, R., and Yannakakis, M. 1984. Simple linear-time algorithms to test chordality of graphs, test acyclicity of hypergraphs and selectively reduce acyclic hypergraphs. _SIAM J. Comput._ 13(3):566–579. 

Terrioux, C., and Jegou, P. 2003. Hybrid backtracking bounded by tree-decomposition of constraint networks. _Artificial Intelligence_ 146(1):43–75.
