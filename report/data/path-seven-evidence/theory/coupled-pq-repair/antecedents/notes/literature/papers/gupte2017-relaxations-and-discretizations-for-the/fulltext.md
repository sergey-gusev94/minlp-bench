<!-- page 1 -->

# Edinburgh Research Explorer 

## **Relaxations and discretizations for the pooling problem** 

#### **Citation for published version:** 

Gupte, A, Ahmed, S, Dey, S & Cheon, MS 2016, 'Relaxations and discretizations for the pooling problem', _Journal of Global Optimization_ , vol. 67, no. 3, pp. 631-669. https://doi.org/10.1007/s10898-016-0434-4 

#### **Digital Object Identifier (DOI):** 

10.1007/s10898-016-0434-4 

#### **Link:** 

Link to publication record in Edinburgh Research Explorer 

#### **Document Version:** 

Peer reviewed version 

#### **Published In:** 

Journal of Global Optimization 

#### **General rights** 

Copyright for the publications made accessible via the Edinburgh Research Explorer is retained by the author(s) and / or other copyright owners and it is a condition of accessing these publications that users recognise and abide by the legal requirements associated with these rights. 

#### **Take down policy** 

The University of Edinburgh has made every reasonable effort to ensure that Edinburgh Research Explorer content complies with UK legislation. If you believe that the public display of this file breaches copyright please contact openaccess@ed.ac.uk providing details, and we will remove access to the work immediately and investigate your claim. 



Download date: 04. Sep. 2026

<!-- page 2 -->

**Noname manuscript No.** (will be inserted by the editor) 

### **Relaxations and discretizations for the pooling problem** 

**Akshay Gupte** **_·_ Shabbir Ahmed** **_·_ Santanu S. Dey** **_·_ Myun Seok Cheon** 

Received: date / Accepted: date 

**Abstract** The pooling problem is a folklore NP-hard global optimization problem that finds applications in industries such as petrochemical refining, wastewater treatment and mining. This paper assimilates the vast literature on this problem that is dispersed over different areas and gives new insights on prevalent techniques. We also present new ideas for computing dual bounds on the global optimum by solving high-dimensional linear programs. Finally, we propose discretization methods for inner approximating the feasible region and obtaining good primal bounds. Valid inequalities are derived for the discretized models, which are formulated as mixed integer linear programs. The strength of our relaxations and usefulness of our discretizations is empirically validated on random test instances. We report best known primal bounds on some of the large-scale instances. 

**Keywords** Pooling problem _·_ Bilinear program _·_ Convexification _·_ Lagrange relaxation _·_ Discretization 

#### **1 Introduction** 

The classical minimum cost network flow problem seeks to find the optimal way of sending raw materials from a set of suppliers to a set of customers via certain transshipment nodes in a directed capacitated network. The blending problem, which typically arises in refinery processes in the petroleum industry, is a type of minimum cost network flow problem with only two sets of nodes: suppliers and customers. The raw material at each supplier possesses different specifications, examples being concentrations of chemical compounds such as sulphur, carbon, or physical properties such as density, octane number. End products for the customers are created by directly mixing raw materials available from different suppliers. The mixing process should occur in a way such that the end products contain a certain minimum and maximum level of each specification. The objective is to minimize the total cost of producing demand. 

The pooling problem, a generalization of the blending problem, combines features of both the classical network flow problem and the blending problem and can be stated in informal terms as follows: Given a list of available suppliers (inputs) with raw materials containing known specifications (specs), what is the minimum cost way of mixing these materials in intermediate tanks (pools) so as to meet the demand and spec requirements at multiple final blends (outputs)? Thus the raw materials are allowed to be first mixed in intermediate tanks referred to as pools and then sent forth from the pools to be mixed again at the output to form end products. It is also possible to send flow directly from inputs to the outputs. Figure 1 illustrates the pooling problem as a network flow problem over three sets of nodes: inputs, pools (or transshipment), and 

A. Gupte Department of Mathematical Sciences, Clemson University E-mail: agupte@clemson.edu 

S. Ahmed, S. S. Dey 

School of Industrial and Systems Engineering, Georgia Institute of Technology 

M. S. Cheon 

ExxonMobil Research and Engineering Company

<!-- page 3 -->

Gupte et al. 

2 

outputs. The inflows, outflows, and specification values at each pool are decision variables in the 



<!-- Start of picture text -->
Input 1<br>Pool 1 Out 1<br>Input 2<br>Pool 2 Out 2<br>Input 3<br><!-- End of picture text -->

**Fig. 1** A sample pooling problem 

optimization model. Constraints that track specification level at each pool and that determine the level of spec available at each output are formulated as bilinear constraints. As a result, the pooling problem is a bilinear program (BLP), which is a particular case of a nonconvex quadratic program with quadratic constraints (QCQP). In contrast, the classical blending problem, due to the absence of pools, can be formulated as a linear program (LP). 

The pooling problem is a very important class of problems in the petrochemical industry (Bodington and Baker, 1990). The core problem features of pooling and blending appear in many different and important petrochemical optimization problems such as front-end scheduling, multi-period blending optimization, feedstock delivery scheduling with blending, and refinery planning problem. The front-end scheduling, also referred to as the crude oil operation scheduling (Karuppiah et al., 2008), is to find the optimal crude tank operation strategy. Crude tanks have two different roles; one is a storage place where crudes are stored and the other is a charging place where different crudes are mixed to meet specification requirements for the refining operations. The mixed crudes are discharged to a refinery unit. This optimization problem can be formulated as a mixed integer nonlinear programming problem (MINLP) where the mixed integer variables are required to represent the tank operating restrictions such as on/off or semicontinuous flows. The nonlinear terms, mainly bilinear terms that are exactly the same form as in the pooling problem, are required to keep track of the specification changes (or crude composition) in each tank. A similar problem structure can be observed for the final products and feedstock tank operations. The refinery planning problem refers to the short- or mid-term planning problem that is designed to answer the optimal process control decisions in order to maximize the profit of the complete system under a given cost structure for crudes and final products. The process control decisions include operating conditions for each unit such as temperatures and feed specifications as well as stream dispositions. The resulting mathematical model at some units, especially the splitters and mixers, is exactly same as the pooling problem. Furthermore, the refinery planning problem is often represented as a linear system with bilinear terms (Biegler et al., 1997), again analogous to the pooling problem. Applications also exist in other fields of chemical engineering such as wastewater treatment (Karuppiah and Grossmann, 2006), emissions regulation (Furman and Androulakis, 2008) and many others (Kallrath, 2005; Visweswaran, 2009). 

Early efforts in solving the pooling problem were based on finding local optimal solutions using methods such as recursive LP (Haverly, 1978), successive LP (Baker and Lasdon, 1985), and an adaptation of the generalized Benders’ decomposition (Floudas and Aggarwal, 1990). Sensitivity of local optimal solutions with respect to problem parameters was analyzed in Frimannslund et al. (2008); Greenberg (1995). More recently, global optimization algorithms based on reformulation and spatial branch-and-bound (cf. Smith and Pantelides, 1999) have been proposed by Audet et al. (2004); Foulds et al. (1992); Quesada and Grossmann (1995). Studies in Lagrangian dualitybased approaches were carried out by Adhya et al. (1999); Almutairi and Elhedhli (2009); BenTal et al. (1994). The state-of-the-art technique seems to be to solve the pooling problem using branch-and-cut algorithms developed for nonconvex MINLPs (Belotti et al., 2013; Burer and Letchford, 2012) and which are well-implemented in global solvers such as `BARON` , `COUENNE` , `ANTIGONE` . A specialized branch-and-bound solver for pooling problems was implemented by Misener et al. (2011). 

Results on the pooling problem have been somewhat dispersed over different areas of optimization and chemical engineering. One of our initial contributions is to gather this vast literature

<!-- page 4 -->

Relaxations and discretizations for the pooling problem 

3 

spread over many years and multiple subject areas and put it into a single mathematical model upon which future studies can be built. Our first main contribution is to provide new insights on folklore techniques and present some new ideas for relaxing the problem. Our second contribution is to propose new discretization methods for obtaining good feasible solutions to the problem. Thirdly, we present numerical justification for the usefulness of our relaxation and discretization techniques by performing an extensive empirical evaluation on some hard test instances. We provide best known primal bounds on some of the large-scale instances. The paper can be divided into three main sections. In _§_ 2, we present various optimization models for the pooling problem, prove their equivalence to each other and compare their respective problem sizes. Complexity status of the problem is also discussed. The second part _§_ 3 deals with relaxations for the pooling problem. Our aim is to provide a comprehensive study of lower-bounding procedures and thereby extend the previous surveys found in Audet et al. (2004); Gupte (2012); Misener and Floudas (2009); Tawarmalani and Sahinidis (2002). The strengths of these relaxations are analytically investigated. The third part _§_ 4 is about obtaining good feasible solutions to the problem using discretization strategies for a general BLP. Additional binary variables are added to convert the discretized BLP into a mixed integer linear programming (MILP) problem. Different MILP models are obtained based on choice and representation of discretized variable. Through extensive computational experiments, we test the viability of obtaining good feasible solutions to the pooling problem by solving a MILP approximation. Our empirical evidence demonstrates the effectiveness of this approach. 

_Notation_ Henceforth, conv( _·_ ) denotes the convex hull of a set, **0** is a vector of zeros, **R** is the set of reals and **Z** the set of integers. Lowercase letters are used for problem parameters and decision variables whereas uppercase letters are reserved for finite indexing sets and sets of problem constraints. Mathematical formulations are denoted in blackboard font, such as A, and relaxations of feasible sets are in script font, such as _A_ . The orthogonal projection operator onto the subspace of _x_ variables is Proj _x_ ( _·_ ). Frequently when encountering variables of the form _xij_ , we use _xi·_ to denote the vector of variables obtained by fixing the first index. Similarly for _x·j_ . Cartesian product of a finite family of sets _X_ 1 _, . . . , Xm_ is denoted by<sup>�</sup><sup>_m_</sup> _i_ =1<sup>_Xi_.</sup> 

#### **2 Problem Formulations** 

As motivated earlier, the pooling problem is a nonlinear nonconvex multicommodity network flow problem. This section reviews modeling approaches and mathematical formulations. The notation in our text is same as that in Tawarmalani and Sahinidis (2002, chap. 9). 

Let _G_ = ( _N, A_ ) be a simple acyclic directed graph whose node set is partitioned as _N_ = _I ∪ L ∪ J_ ; here _I_ denotes the set of inputs, _L_ the set of pools, and _J_ the set of outputs. We assume that _A ⊆_ ( _N \ J_ ) _×_ ( _N \ I_ ), i.e. every directed edge (arc) originates at a nonoutput node and terminates at a non-input node. Note that we have allowed the presence of arcs between pools. Traditionally, problem instances with _A ∩_ ( _L × L_ ) = _∅_ are referred to as _standard pooling problems_ ; otherwise they are _generalized pooling problems_ . In this work, we mostly do not differentiate between these two cases since we wish to present a common treatment of all problem classes. If the need arises to treat these two cases separately, then we explicitly state so. Since _G_ is acyclic, there exists a subset _LI_ := _{l ∈ L_ : ( _l_<sup>_′_</sup> _, l_ ) _∈/ A ∀l_<sup>_′_</sup> _∈ L \ l}_ of pools with incoming arcs only from some input nodes. For every _l ∈ L_ , let _Il_ denote the subset of inputs from which there exists a directed path to _l_ in _G_ . The subset _Ij_ is defined similarly for every _j ∈ J_ . 

For each ( _i, j_ ) _∈ A_ , let _cij_ be the variable cost of sending a unit flow on this arc. For every _i ∈ N_ , let _ui_ be the capacity of this node. For a pool _l ∈ L_ , its capacity _ul_ could mean the processing capability of the pool tank, whereas for input _i ∈ I_ , _ui_ is the total available supply and for output _j ∈ J_ , _uj_ represents the maximum allowable flow. The upper bound on flow on arc ( _i, j_ ) is denoted by _uij_ . Typically, _uij_ = min _{ui, uj}_ ; however we allow the arcs in _G_ to carry arbitrary upper bounds. 

Let _K_ denote the set of specifications that are tracked across the problem. For _i ∈ I_ and _k ∈ K_ , _λik_ denotes the level of specification _k_ in raw material at input _i_ . Likewise, _µ_<sup>min</sup> _jk_ and _µ_<sup>max</sup> _jk_ are the lower and upper bound requirements on level of _k_ at output _j_ . Let _yij_ be the flow on arc ( _i, j_ ) _∈ A_ . Nonnegative flows originate at inputs and the assumed structure of _A_ implies that each pool receives flows from inputs or other pools and each output

<!-- page 5 -->

Gupte et al. 

4 

receives flows from inputs or pools. For notational simplicity, we will always write equations using the flow variables _yij_ with the understanding that _yij_ is defined only for ( _i, j_ ) _∈ A_ . At each pool _l ∈ L_ , the total amount of incoming flow must equal the total amount of outgoing flow: 



The capacity constraints at each _i ∈ N_ are stated as 



Finally, flows in _G_ are bounded by individual arc capacities. 



Let _F_ := _{y ∈_ **R**<sup>_|_</sup> +<sup>_A|_:(1)</sup><sup>_−_(3)</sup><sup>_}_bethepolyhedronthatdefinesbalancedcapacitatedflowson</sup><sup>_G_.</sup> 

#### 2.1 Concentration model: _p_ -formulation 

Every pool that receives a positive amount of total incoming flow mixes this flow and sends this mixture further to other pool tanks or to output nodes. Each output with a positive incoming flow mixes this flow to create an end product. Thus for every pool and output with a positive incoming flow, the mixture and end product, respectively, carry specifications whose concentration values, denoted by _ptk_ for _t ∈ L ∪ J_ , _k ∈ K_ , can be determined as _ptk_ = <u>�</u> _<u>i∈I</u>_<sup>_λikyit_+�</sup> _<u>l∈L</u>_<sup>_plkylt_</sup> if <u>�</u> _i∈I∪L_<sup>_yit_</sup> � _i∈I∪L_<sup>_yit>_0.Thisexpressionfor</sup><sup>_ptk_canbeequivalentlyrewritteninabilinearformas:</sup> 





The bilinear equalities in (4) will be referred to as _specification tracking constraints_ since they help determine the concentration values of specifications at each pool and output. Note that if � _i∈I∪L_<sup>_yit_=0,thennomixingoccursatnode</sup><sup>_t_andinthiscase,thevalueof</sup><sup>_ptk_isirrelevant</sup> to the problem and constraints (4) are trivial identities 0 = 0. 

_Remark 2.1_ We have assumed here that the mixing process follows linear blending, i.e. the total amount of spec at a node is simply the sum of product of spec concentration value and total flow on each input arc into this node. Nonlinear mixing processes where this assumption may not hold true are discussed in the survey of Misener and Floudas (2009). In this paper, we assume linear blending at pools and outputs. 

The problem can now be formally stated as follows. 

**Definition 2.1 (Pooling problem)** Given any acyclic directed graph _G_ and its attributes, find a minimum cost flow _y ∈ F_ such that there exist some concentration values _p ∈_ **R**<sup>(</sup><sup>_|L|_+</sup><sup>_|J|_)</sup><sup>_×|K|_</sup> that satisfy (4) and _µ_<sup>min</sup> _jk ≤ pjk ≤ µ_<sup>max</sup> _jk_ for all _j ∈ J_ , _k ∈ K_ . The optimization formulation is 



For every _j ∈ J, k ∈ K_ , the tracking constraints (4b) and specification level requirements _µ_<sup>min</sup> _jk ≤ pjk ≤ µ_<sup>max</sup> _jk_ can be combined and replaced with bilinear inequality constraints

<!-- page 6 -->

Relaxations and discretizations for the pooling problem 

5 

Henceforth we assume that the _pjk_ variables are deleted and _p ∈_ **R**<sup>_|L|×|K|_</sup> . Tracking constraints (4a), which correspond to the pools, are retained. Thus we have the following bilinear optimization model, introduced as the _p_ -formulation in Haverly (1978). 



We denote the _p_ -formulation by P. With a slight abuse of notation and for convenience, we will sometimes also refer to the feasible set of the _p_ -formulation by P. 

#### _2.1.1 Basic observations_ 

**Observation 2.1** _Define p_<sup>min</sup> _tk_ := min _i∈It λik and p_<sup>max</sup> _tk_ := max _i∈It λik, for all t ∈ L ∪ J, k ∈ K. Let_ ( _p, y_ ) _be an arbitrary feasible solution to the pooling problem. Then for every t ∈ L ∪ J with_ � _i∈I∪L_<sup>_yit>_0</sup><sup>_,wehavep_</sup> _tk_<sup>min</sup> _≤ ptk ≤ p_<sup>max</sup> _tk ∀k ∈ K._ This follows from scaling the equalities in (4) and using the fact that all flows originate at the inputs. These lower and upper bounds on _ptk_ are redundant to the problem formulation but they will be useful in _§_ 3 for relaxing the nonconvex constraints (4a) and (5). 

**Observation 2.2** _z_<sup>_∗_</sup> = min _y_ �( _i,j_ ) _∈A_<sup>_cijyijs.t.y∈_Proj</sup> _y_<sup>P</sup><sup>_._</sup> **Observation 2.3** _z_<sup>_∗_</sup> _≤_ 0 _._ 

This follows due to **0** _∈_ Proj _y_ P. 

_Remark 2.2_ It is not clear whether checking triviality of an instance of the pooling problem, i.e., checking _z_<sup>_∗_</sup> = 0 , can be performed in polynomial time. We leave this as an open question for future research. 



_does not admit a solution in γ, the equality_<sup>�</sup> _i∈I∪L_<sup>_yij_=0</sup><sup>_isvalidtothepoolingproblemand_</sup> _hence output node j can be deleted from the graph._ 

_Proof_ Based on the network structure and tracking constraints (4b), we know that<sup>�</sup> _i∈I∪L_<sup>_yij>_</sup> 0 implies _pj· ∈_ conv _{λi· | i ∈ Ij}_ . Hence if conv _{λi· | i ∈ Ij} ∩{γ | µ_<sup>min</sup> _j· ≤ γ ≤ µ_<sup>max</sup> _j· }_ = _∅_ , it follows that<sup>�</sup> _i∈I∪L_<sup>_yij_mustbeequaltozero.Thisfeasibilitycheckisexactlytheproposed</sup> linear system. _⊓⊔_ 

Henceforth, we assume that for every output _j_ , the linear system in Observation 2.4 is feasible. 

**Observation 2.5** _For any j ∈ J, k ∈ K such that p_<sup>max</sup> _jk ≤ µ_<sup>max</sup> _jk (resp. p_<sup>min</sup> _jk ≥ µ_<sup>min</sup> _jk_<sup>_),inequality_</sup> (5a) _(resp._ (5b) _) is redundant to the pooling problem._ We say _µ_<sup>max</sup> _jk_ (resp. _µ_<sup>min</sup> _jk_<sup>)hasatrivialvalueif</sup><sup>_p_max</sup> _jk ≤ µ_<sup>max</sup> _jk_ (resp. _p_<sup>min</sup> _jk ≥ µ_<sup>min</sup> _jk_<sup>).</sup> **Observation 2.6** _In the absence of_ (5) _, or equivalently if the values of µ_<sup>min</sup> _jk and µ_<sup>max</sup> _jk are trivial for all j, k, the pooling problem is simply a capacitated network flow problem that can be solved as an LP._ 

Henceforth, we assume that for any _j ∈ J_ and _k ∈ K_ , at least one of _µ_<sup>min</sup> _jk_ and _µ_<sup>max</sup> _jk_ has a nontrivial value. 

Notice that the sole purpose of having the _plk_ variables in P is to enforce that all the outgoing arcs from pool _l_ carry the same concentration value for spec _k_ . Suppose that we substitute a new variable _wlkj_ for bilinear terms _plkylj_ in (4a) and (5). For a pool with only one outgoing arc, we do not need to enforce the specification consistency constraint _wlkj_ = _plkylj_ and can eliminate the _p_ variables. If this is true for all pools, then the P formulation can be completely linearized and solved as a single LP in the ( _y, w_ )-space. Similar arguments hold if a pool has exactly one incoming arc. 

**Observation 2.7 (Haugland (2015, Proposition 3))** _The pooling problem can be solved as a linear program in polynomial time if either of the following conditions hold:_ 

- _A ∩_ ( _L × L_ ) = _∅ and each pool has either the in-degree or the out-degree to be exactly one, or_ 

- _every pool has in-degree equal to one, or_ 

- _every pool has out-degree equal to one._

<!-- page 7 -->

Gupte et al. 

6 

#### _2.1.2 Computational complexity_ 

In general, the pooling problem is a bilinear program which is a nonconvex problem and a generalization of the strongly NP-hard linear maxmin problem (Audet et al., 1999). Recently, a formal proof was provided for its NP-hardness. 

**Proposition 2.1 (Alfaki and Haugland (2013c))** _The standard pooling problem with a single pool is NP-hard._ 

_Proof (Sketch of proof.)_ The proof is via a polynomial reduction from the maximum stable set problem, which is well-known to be NP-hard, to an instance of the standard pooling problem with _|L|_ = 1 _, |I|_ = _|J|_ = _n_ , where _n_ = _|V|_ is the number of nodes in the graph _G′_ = ( _V, E_ ) for the stable set problem. The set of arcs is _A_ = ( _I × L_ ) _∪_ ( _L × J_ ) with all arc capacities equal to 1. Arc costs are -1 for each arc from pool to output. The set of specifications is _K_ = _{_ 1 _, . . . ,_ 2 _n}_ and the key idea is to define a suitable set of specification values: for any _i ∈ I_ , _λii_ = 1 _, λi,n_ + _i_ = _−_ 1, 0 otherwise; _µ_<sup>min</sup> _jk_ = _−_ 1 _∀j, k_ ; and for any _j ∈ J_ , _µ_<sup>max</sup> _j,n_ + _j_<sup>=</sup><sup>_−_1</sup><sup>_/n_,</sup><sup>_µ_max</sup> _jk_ = 1 for _k_ = 1 _, . . . , n_ such that ( _j, k_ ) _∈E/_ , 0 otherwise. It is not difficult to show using the constructed values of _λ, µ_<sup>min</sup> _, µ_<sup>max</sup> that for any feasible solution ( _p_<sup>_′_</sup> _, y_<sup>_′_</sup> ) of the pooling problem, the subset _V_<sup>_′_</sup> := _{v_ = 1 _, . . . , n_ : _ylv_<sup>_′>_0</sup><sup>_}_</sup> is a stable set in _G′_ of cardinality at least � _nv_ =1<sup>_y_</sup> _lv_<sup>_′_.</sup> _⊓⊔_ 

_Remark 2.3_ The pooling instance constructed in Proposition 2.1 has redundant values for _µ_<sup>min</sup> _jk_ and negative values for some _λik_ and _µ_<sup>max</sup> _jk_<sup>.Asimilarreductionbutwith</sup><sup>_λik, µ_max</sup> _jk ≥_ 0 and nontrivial values of _µ_<sup>min</sup> _jk_ was presented in Dey and Gupte (2015). 

We summarize several results related to complexity. The standard pooling problem with 

1. a single pool and no direct arcs from inputs to outputs is equivalent to a 0 _/_ 1 MILP (Dey and Gupte, 2015, Appendix A) and is polynomially time solvable for fixed _|K|_ (Alfaki and Haugland, 2013c), 

2. a single pool is polynomially time solvable for fixed _|J|_ (Haugland, 2015), 

3. a single pool is as hard to approximate as a stable set problem (Dey and Gupte, 2015), 

4. in-degree of each node at most 2 is NP-hard (Haugland, 2015). Similarly for out-degree at most 2. 

#### 2.2 Alternate formulations 

#### _2.2.1 Proportion model: q-formulation_ 

The _q_ -formulation was proposed by Ben-Tal et al. (1994) for standard pooling problems wherein (5) is modeled using proportion variables _qil_ to denote the fraction of incoming flow to pool _l_ that is contributed by input _i_ . By definition, we have<sup>�</sup> _i∈I_<sup>_qil_= 1 for all</sup><sup>_l ∈L_and</sup><sup>_yil_=</sup><sup>_qil_</sup> � _i_<sup>_′_</sup> _∈I_<sup>_yi′l_=</sup> _qil_ � _j∈L∪J_<sup>_ylj_forall</sup><sup>_i∈I, l∈L_.Thenwecaneliminatethe</sup><sup>_p_variablesfrom(P)toobtain</sup> the so-called _q_ -formulation. In fact, (4) implies that _plk_ =<sup>�</sup> _i∈I_<sup>_λikqil_</sup> _∀l ∈ L, k ∈ K_ . For generalized pooling problems, a straightforward extension of this idea will be to define proportion variables _qil_ for _l ∈ L, i ∈ I ∪ L_ . However, not only does this involve using _O_ ( _|L|_<sup>2</sup> + _|I||L|_ ) proportion variables, but we also introduce bilinear terms of the form _qilqi′l_<sup>_′_</sup> thereby losing the disjoint bilinear structure (i.e. all nonlinearities being _qilylj_ ). Instead, Alfaki and Haugland (2013b) proposed a _q_ -formulation by defining _qil_ as the fraction of incoming flow to pool _l_ that originated from some input _i_ and not distinguishing between flows that started at _i_ and reached _l_ along different paths. This formulation has _O_ ( _|I||L|_ ) proportion variables. Also, all bilinear terms are of the form _qilylj_ as explained next. 

Let _q·l_ denote the vector ( _qil_ ) _i∈Il_ . We have 



Since we send flows from inputs to outputs via pools, we can create a super-sink node that connects to all outputs and consider each input _i ∈ I_ to be a unique commodity<sup>1</sup> . The flow of 

> 1 For the _p_ -formulation, specifications serve the role of commodities and (4a) is a commodity balance constraint.

<!-- page 8 -->

Relaxations and discretizations for the pooling problem 

7 

commodity _i_ on arc ( _l, j_ ) is given by _vilj_ = _qilylj_ for _l ∈ L_ , _j ∈ L ∪ J_ , _i ∈ Il_ . In order to ensure flow balance of commodity _i_ at pool _l_ , we must add the constraint 



For _l ∈ LI_ and _i ∈ Il_ , equation (7) reads: _yil_ = _qil_ � _j_<sup>_ylj_.</sup> 

**Observation 2.8** _Equations_ (6) _and_ (7) _imply the flow balance equation_ (1) _._ 

For convenience and uniform notation, we retain equality (1) in the _q_ -formulation. 

The spec level requirement constraints at the output are modeled as 





The _q_ -formulation for pooling problem can now be stated as follows. 



In the case of standard pooling problems, the above formulation reduces to the one proposed by (Ben-Tal et al., 1994). Based on the above ideas, two new formulations for the standard pooling problem were developed in (Alfaki and Haugland, 2013c): (TP) that uses proportions of flows traveling from a pool _l_ to an output _j_ and (STP) that combines the proportion variables from both (Q) and (TP) and consequently, has more variables and bilinear terms. 

#### _2.2.2 pq-formulation_ 

The _pq_ -formulation was introduced in (Tawarmalani and Sahinidis, 2002, chap. 9) for standard pooling problems and is obtained by appending some valid inequalities to (Q). These inequalities can be derived from the Reformulation Linearization Technique (RLT) (Sherali and Adams, 1998) by multiplying the equality<sup>�</sup> _i_<sup>_qil_= 1in(6)with</sup><sup>_ylj_andthepoolcapacityconstraintsin</sup> (2) with _qil_ . For both standard and generalized problem, the valid inequalities<sup>2</sup> can be stated as follows: 



Addition of (9) to (Q) yields formulation (PQ). 



In _§_ 3.2.1, we give an insight into the conventional wisdom behind (PQ) being a strong formulation for the pooling problem and hence a formulation of choice for solving (standard) problem instances. 

#### _2.2.3 Hybrid formulation_ 

Audet et al. (2004) suggested a model that combined the _p_ and _q_ variables along with the _y_ variables. The motivation was to avoid having bilinear terms of the form _qilqjl_<sup>_′_</sup> that would arise by a straightforward extension of the Ben-Tal et al. model to the case of generalized pooling problems. In this so-called hybrid model, proportion variables are used for pools in _LI_ and concentration variables are used for pools in _L\LI_ . We skip the details of this hybrid formulation (HYB) since it can be easily obtained by combining the previous sections. Similar formulations can also be found in Boland et al. (2015). 

> 2 For convenience, an equation that is satisfied by all feasible points in a set is also referred to as a valid inequality.

<!-- page 9 -->

Gupte et al. 

8 

#### _2.2.4 Equivalence of formulations_ 

We now formally prove the correctness of the forgoing formulations for the pooling problem. Recall that (P) is a correct formulation as per Definition 2.1. Although proving correctness of the other formulations is straightforward for standard problems, a little bit of work is required for generalized problems since these instances have arcs between two pools and there may exist multiple paths from an input to a pool. This tedious exercise was skipped in (Alfaki and Haugland, 2013b) and is formally presented here for completeness. We say that two formulations are equivalent if for every feasible point in one formulation, there exists a feasible point with same objective value in the other formulation and vice versa. 

#### **Proposition 2.2** _Formulations_ P _,_ Q _,_ PQ _, and_ HYB _are equivalent._ 

_Proof_ The equivalence of Q and PQ is obvious due to the fact that inequalities (9) are valid to Q. We will prove that P and Q are equivalent formulations. The steps of this proof can be followed for pools in _LI_ to show the correctness of HYB and we skip these details. 

Consider some feasible point ( _q, y_ ) in Q. We want to show that there exists some _p_ such that ( _p, y_ ) satisfies (4a) and (5). Observe that if we set _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil_forall</sup><sup>_l∈L_,</sup><sup>_k∈K_,</sup> then (8) implies (5). It remains to verify that with this choice of _p_ , (7) implies (4a). Fix some _l ∈ L, k ∈ K_ . For every _i ∈ Il_ , multiply both sides of (7) with _λik_ . Summing over _i ∈ Il_ gives us 



Since for any ( _l′, l_ ) _∈ A ∩ L × L_ , we have _Il′ ⊆ Il_ and hence _Il′ ∩ Il_ = _Il′_ , the above equality becomes 



where on the right hand side we have used the flow balance equality (1). It follows that (4a) is satisfied by choosing _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil_.</sup> 

Now we show the converse. In particular, for an arbitrary ( _p, y_ ) that is feasible to P, we construct a _q_ satisfying (6) for all _l ∈ L_ and the equality _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil_forall</sup><sup>_l∈L_,</sup> _k ∈ K_ , and such that ( _q, y_ ) satisfies (7) and (8). Consider any _l ∈ L_ . We consider two cases for constructing ( _qil_ ) _i∈Il_ and argue that in each case, equations (6), (7) and _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil∀k_</sup> are satisfied. 

- _j∈L∪J_<sup>_ylj_= 0:Duetoflowbalance(1),wealsohave�</sup> _i∈I∪L_<sup>_yil_=0here.Therefore(7)is</sup> trivially true for any _q_ . Since all flows originate at the input nodes and we have flow balance (1) and linear blending in (4a), it must be that ( _plk_ ) _k∈K ∈_ conv _{_ ( _λik_ ) _k∈K_ : _i ∈ Il}_ . Hence we can construct ( _qil_ ) _i∈Il_ satisfying (6) and _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil∀k_.</sup> 

- _j∈L∪J_<sup>_ylj>_0:For</sup><sup>_j∈L ∪J_,define</sup><sup>_ξlj_:=</sup><sup>_ylj/_�</sup> _t∈L∪J_<sup>_ylt_tobethefractionofoutgoingflow</sup> from _l_ directed towards _j_ . Let _Til_ be the set of directed paths between _i ∈ Il_ and _l_ . Since _G_ is acyclic, _Til_ is a finite set. Take a directed path _τ_ := _{i, τ_ 1 _, . . . , τr−_ 1 _, τr_ := _l} ∈ Til_ . Then the total flow from _i_ that reaches _l_ along path _τ_ is equal to _σ_<sup>_τ_</sup> := _yiτ_ 1 � _ro−_ =11<sup>_ξτ_</sup> _o_<sup>_τ_</sup> _o_ +1<sup>.Define</sup> 



The quantity<sup>�</sup> _i∈Il_ � _τ ∈Til_<sup>_στ_designatesthetotalflowfromallinputsto</sup><sup>_l_andmustequal</sup> the total flow into _l_ because of flow balance (1). Thus we get<sup>�</sup> _i∈Il_<sup>_qil_=1and</sup><sup>_q·l_satisfies</sup> (6). Applying a similar reasoning to the quantity of specification _k_ at pool _l_ , which is equal to<sup>�</sup> _i∈Il_<sup>_λik_</sup> � _τ ∈Til_<sup>_στ_,wegetthat</sup><sup>_plk_= �</sup> _i∈Il_<sup>_λikqil_.Nowthelefthandsideof(7)is</sup> 



where the second equality follows from the following observations: 1) _yil_ is defined if and only if ( _i, l_ ) _∈ A_ , 2) any non-direct path between _i_ and _l_ must pass through intermediate pools _l_<sup>_′_</sup> such that _i ∈ Il′_ , (3) by construction of _σ_<sup>_τ_</sup> , the quantity _σ_<sup>_τ_</sup> _ξl_<sup>_′_</sup> _l_ denotes the total flow from _i_ to _l_ along the path _τ_<sup>_′_</sup> = _τ ∪_ ( _l_<sup>_′_</sup> _, l_ ) _∈ Til_ . 

Finally, note that _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil_togetherwith(5)impliesthat(8)issatisfied.</sup>

<!-- page 10 -->

Relaxations and discretizations for the pooling problem 

9 

#### 2.3 Problem sizes 

The alternate formulations of _§_ 2.2 present different ways of modeling the _p_ -formulation of the pooling problem obtained from Definition 2.1. All these equivalent formulations use the same flow variables on the arc set _A_ and they only differ in the use of non-flow variables and additional constraints. Since bilinearities are responsible for making the problem hard to solve, Table 1 mentions the number of bilinear terms and bilinear constraints along with the number of nonflow variables. 

|Form-|Non-flow|Bilinear terms|Bilinear con|straints|
|---|---|---|---|---|
|ulation|variables||Equality|Inequality|
|P|_|K||L|_|_|K||L| O_(_|L|_+_|J|_)|_|K||L|_|2_|K||J|_|
|Q|�<br>_l∈L _<sup>_|Il|_</sup>|�<br>_l∈L _<sup>_|Il| O_(</sup><sup>_|L|_ +</sup><sup>_|J|_)</sup>|�<br>_l∈L _<sup>_|Il|_</sup>|2_|K||J|_|
|PQ|�<br>_l∈L _<sup>_|Il|_</sup>|�<br>_l∈L _<sup>_|Il| O_(</sup><sup>_|L|_ +</sup><sup>_|J|_)</sup>|�<br>_l∈L _<sup>_|Il|_ +</sup><br>_|L| O_(_|L|_+_|J|_)|2_|K||J|_<br>+ <sup>�</sup><br>_l∈L _<sup>_|Il|_</sup>|
|HYB|�<br>_l∈LI _<sup>_|Il|_</sup>|��<br>_l∈LI _<sup>_|Il|_ +</sup> <sup>_|K||L \ LI|_</sup><br>�|�<br>_l∈LI _<sup>_|Il|_ +</sup>|2_|K||J|_|
||+_|K||L \ LI|_|_× O_(_|L \ LI|_+_|J|_)|_|K||L \ LI|_+<br>_|LI| O_(_|L \ LI|_+_|J|_|+ <sup>�</sup><br>_l∈LI _<sup>_|Il|_</sup><br>)|



**Table 1** Comparing problem sizes for various formulations of the pooling problem. 

Table 1 suggests that for dense graphs with _|K| < |I|_ , formulation P has the smallest number of variables, bilinear terms and bilinear equalities. 

#### 2.4 Variants 

We have already mentioned two types of pooling problems - standard and generalized, depending on the absence or presence of arcs between pools, respectively. There are many variants of these two basic types. A broader class of network flow problems with bilinear terms is described by Lee and Grossmann (2003); Quesada and Grossmann (1995); Ruiz and Grossmann (2011). Nonlinear blending rules have also been proposed, see Misener and Floudas (2009) for a discussion and Realff et al. (2012) for one specific example of nonlinear blending where the bilinear terms in the pooling problem are replaced by cubic terms. A variant of the standard problem, where total flow into each output is fixed to some nonzero constant, was studied by (Ruiz et al., 2013). An extended pooling problem that imposes upper bounds on emissions from outputs was introduced in Misener et al. (2010). Other examples of MINLP models can be found in D’Ambrosio et al. (2011); Meyer and Floudas (2006); Misener and Floudas (2010); Nishi (2010); Visweswaran (2009). These MINLP variants arise mainly by including binary decision variables related to the use of each arc or node in the graph or forcing the flows to be semicontinuous. Pooling problems also find applications in the mining industry (Bley et al., 2012). Stochastic versions of the standard problem that model uncertainty in the input specification levels _λ_ ’s were proposed by Li et al. (2011, 2012). 

We describe one variant that arises after imposing finite time periods and inventory balance requirements at each node. A somewhat related model was considered in the blend scheduling problem of Kolodziej et al. (2013). 

#### _2.4.1 Time indexed pooling problems_ 

Consider a generalized pooling problem and let _T_ be a set of time periods. For each time period _t ∈ T_ , we have to make the following decisions: 1) semicontinuous flow _yijt_ with bounds [ _ℓij, uij_ ] on arc ( _i, j_ ) _∈ A_ , 2) _sit_ amounts of inventory to be held at a node _i ∈ N_ , 3) _x_<sup>_in_</sup> _lt_<sup>=1iffthere</sup> is inflow at pool _l_ , 4) _x_<sup>_out_</sup> _lt_ = 1 iff there is outflow at pool _l_ , 5) _zlt_ = 1 iff pool _l_ is used for mixing. Some additional parameters are required for this model. Let _ait_ and _djt_ be the supply at input _i ∈ I_ and demand at output _j ∈ J_ , respectively, at time _t ∈ T_ . Let _hl_ be the fixed cost

<!-- page 11 -->

Gupte et al. 

10 

of using a pool _l ∈ L_ . The set of pools is partitioned into two categories – _Lc_ and _L \ Lc_ . A pool _l ∈ Lc_ is allowed to be leased on a contract basis for a fixed period _τl_ and can only be used under contract. Typically, _τl ≤|T |_ and the contracts are renewable. For a pool _l ∈ Lc_ , the fixed cost _hl_ is associated with the entire contract. 

We first state the _p_ -formulation (P-Inv) of this problem. _plkt_ denotes the concentration value of spec _k_ at pool _l_ at time _t_ . 



where _Z_ represents the set of combinatorial constraints that make this optimization model a mixed integer bilinear program (MIBLP). 



The combinatorial constraints can be explained as follows. Equation (14) states variable definitions for semicontinuous flows and binary variables. Here, _zlt_ = 1 for _l ∈ Lc_ implies that a new contract for pool _l_ was started at time _t_ whereas _zlt_ = 1 for _l ∈ L \ Lc_ implies that pool _l_ was used at time _t_ . Equation (12) models either inflow or outflow at each pool and for _l ∈ Lc_ , ensures that there should be no flow if the contract has expired. Equation (11) imposes variable upper bound constraints on incoming and outgoing flows at each pool. Equation (13) clears inventory at a pool if its contract is not renewed. 

In order to obtain a ratio-based _q_ -formulation (the interpretation of ratios is slightly different since the flows are semi-continuous), observe that time indexing can be treated in the same manner as pool-pool arcs. Let _G′_ be a new graph whose nodes are partitioned into inputs _I ′_ , pools _L′_ , and outputs _J ′_ . _I ′_ consists of _|I||T |_ nodes, one for each input-time pair [ _i, t_ ] for _i ∈ I_ , _t_ Then _∈ T_ .theSimilarly,set of inputs _L′_ andin _J ′G_ have _′_ from _|L||_ which _T |_ andthere _|J||T_ exists _|_ nodes,a directedrespectively.pathConsiderto [ _l, t_ ] isagivennode by[ _l, tI_ ] _∈_ [ _′l,t_ ] _L_<sup>=</sup> _′_ . _{_ [ _i, t′_ ] _∈ I ′_ : _i ∈ Il, t′ ≤ t}_ , i.e. all the input nodes in _I_ that had a path to _l_ and time index before _t_ . Thus the proportion variable _qilt_<sup>_′_</sup> _t_ denotes the fraction of incoming flow at pool _l_ at time _t_ which is contributed by input _i ∈ I_ from time _t′ ≤ t_ . For any outflow arc ( _l, j_ ) _∈ A_ from pool _l_ , we have the bilinear terms _viljt_<sup>_′_</sup> _t_ = _qilt_<sup>_′_</sup> _tyljt_ and _vilt_<sup>_s′_</sup> _t_<sup>=</sup><sup>_qilt′tslt_.Wecannowformulatethetime</sup> indexed pooling problem using the _q_ - or _pq_ -formulations of _§_ 2.2. Note that even for medium-size graphs with _|T |_ not too large, the size of the _q_ -formulation may become prohibitively large.

<!-- page 12 -->

Relaxations and discretizations for the pooling problem 

11 

#### **3 Polyhedral relaxations** 

The pooling problem, as defined by its formulations in _§_ 2, involves bilinear terms in equations (4a) and (5) ((7) and (8) for PQ) thereby making its optimization computationally challenging. A popular methodology for solving nonconvex problems is the spatial branch-and-bound algorithm where tight relaxations of the original problem play a critical role in convergence behavior. Global optimization solvers use different bound tightening techniques that are updated at each node of the branch-and-bound tree. LP relaxations are a popular choice for lower bounding the optimum due to their scalability and ease of solvability. Semidefinite relaxations have been studied for nonconvex QCQPs (Bao et al., 2011) and applied to small-sized pooling problems (Frimannslund et al., 2010; Nishi, 2010) but they do not scale well even with modest increases in problem size. In _§_ 3.1 we review known approaches for relaxing general bilinear constraints using polyhedral sets and in _§_ 3.2.1 and _§_ 3.2.2, we present some new insights into properties of the commonly used relaxations for the pooling problem. The remaining sections discuss some new relaxation techniques that, to the best of our knowledge, have not been considered before. 

#### 3.1 General bilinear programs 

Given any continuous nonconvex function _f_ : _C �→_ **R** with a convex domain _C ⊆_ **R**<sup>_n_</sup> , a popular relaxation for _C_ := _{x ∈ C_ : _f_ ( _x_ ) = _b}_ is the superset _C_<sup>env</sup> := _{x ∈ C_ : (cvx _f_ )( _x_ ) _≤ b ≤_ (conc _f_ )( _x_ ) _}_ , where (cvx _f_ )( _·_ ) is the convex envelope (the tightest convex under-estimator) of _f_ over _C_ and (conc _f_ )( _·_ ) is the concave envelope (the tightest concave over-estimator) of _f_ over _C_ . For relaxing a _≥_ (resp. _≤_ ) inequality, we use only (cvx _f_ )( _·_ ) (resp. (conc _f_ )( _·_ )). Let _Wf_ := _{_ ( _x, γ_ ) _∈ C ×_ **R** : _f_ ( _x_ ) = _γ}_ denote the graph of _f_ . It is well-known that conv( _Wf_ ) is equal to _{_ ( _x, γ_ ) _∈ C ×_ **R** : (cvx _f_ )( _x_ ) _≤ γ ≤_ (conc _f_ )( _x_ ) _}_ and hence _C_<sup>env</sup> is the strongest possible relaxation for _C_ based on convexifying the graph of _f_ . Generating envelopes of arbitrary nonlinear functions is in general a hard problem and the literature is rife with results for general and specialized functions; see for example (Tawarmalani and Sahinidis, 2002) for details. For bilinear (and general multilinear) functions, several important results are known (cf. Luedtke et al., 2012). We restrict our attention to the bipartite case of the bilinear function, wherein all bilinear terms appear as a product between two types of variables - _x_ and _y_ , since the bilinear equality and inequality constraints in the pooling problem exhibit such structure. 

First of all, a classical result due to McCormick (1976) states that the envelopes of a single bilinear term _f_ ( _x, y_ ) = _axy_ with _a >_ 0 _, x ∈_ [ _l_<sup>_x_</sup> _, u_<sup>_x_</sup> ] _, y ∈_ [ _l_<sup>_y_</sup> _, u_<sup>_y_</sup> ] are: 





Later, an equivalent statement was independently proved by (Al-Khayyal and Falk, 1983): the convex hull of _{_ ( _x, y, w_ ): _x ∈_ [ _l_<sup>_x_</sup> _, u_<sup>_x_</sup> ] _, y ∈_ [ _l_<sup>_y_</sup> _, u_<sup>_y_</sup> ] _, w_ = _axy}_ is described by four inequalities 



Now let _f_ ( _x, y_ ) =<sup>�</sup> _i,j_<sup>_Aijxiyj_beabilinearfunctionwithdomain</sup><sup>_X × Y_forsomepolytopes</sup> _X_ and _Y_ . It is known (Rikun, 1997; Sherali, 1997) that (cvx _f_ )( _·_ ) and (conc _f_ )( _·_ ) are polyhedral functions and can be evaluated at each point by optimizing an exponential sized LP formulation that triangulates _f_ over the extreme points of _X × Y_ . Bao et al. (2009); Misener et al. (2015) have implemented and tested dynamic cut generating procedures for adding the violated facets of conv( _Wf_ ) by solving a separation problem over the high-dimensional LP. Thus the theoretical strength provided by _C_<sup>env</sup> can be computationally obtained by recursively solving large LPs. A common choice for building an a priori compact LP relaxation is to use the McCormick envelopes separately for each bilinear term _Aijxiyj_ . It was proved in (Crama, 1993; G¨unl¨uk et al., 2012) that if _Aij ≥_ 0 _∀i, j_ and _X_ = [0 _,_ 1]<sup>_m_</sup> _, Y_ = [0 _,_ 1]<sup>_n_</sup> , then such a single-term relaxation indeed yields the convex hull of _Wf_ . Later Luedtke et al. (2012) generalized this result to arbitrary hyper-rectangles and also proved that for _A_ matrices with negative or mixed sign entries or for general polytopes _X_ and _Y_ , the McCormick relaxation can be significantly weak.

<!-- page 13 -->

Gupte et al. 

12 

Related to finding the envelopes of _f_ , another set of interest is the convex hull of 



It is clear that conv( _Wf_ ) = Proj _x,y,γ{_ ( _x, y, w, γ_ ): _γ_ =<sup>�</sup> _i,j_<sup>_Aijwij,_(</sup><sup>_x, y, w_)</sup><sup>_∈_conv(</sup><sup>_W_)</sup><sup>_}_.Hence</sup> for any given pair of polytopes _X_ and _Y_ , convexifying _W_ is equivalent to finding the envelopes of _f_ over _X × Y_ whereas the knowledge of (cvx _f_ )( _·_ ) and (conc _f_ )( _·_ ) for _specific values_ of _A_ does not imply a complete description of conv( _W_ ). In general, an explicit closed-form representation remains elusive for the polyhedral envelopes of<sup>�</sup> _i,j_<sup>_Aijxiyj_andforconv(</sup><sup>_W_).</sup> 

The four facets in (16) are level-1 RLT inequalities (Sherali and Adams, 1998) produced by taking pairwise multiplications between the bound factors for _x_ ( _x−l_<sup>_x_</sup> _, u_<sup>_x_</sup> _−x_ ) and bound factors for _y_ ( _y − l_<sup>_y_</sup> _, u_<sup>_y_</sup> _− y_ ). Now let _x ∈_ **R**<sup>_m_</sup> _, y ∈_ **R**<sup>_n_</sup> for _m, n ≥_ 2. If _X_ and _Y_ are hyper-rectangles, the corresponding 4 _mn_ level-1 RLT inequalities (i.e. the single-term McCormick envelopes) yield a _strict relaxation_ of conv( _W_ ), as should be apparent from Luedtke et al.’s result. However when at least one of either _X_ or _Y_ , say _X_ , is an arbitrary simplex, then a recent proof exploits the algebraic properties of a simplex to argue that the only nontrivial facets of conv( _W_ ) are the RLT inequalities obtained by multiplying every facet of _X_ with every facet of _Y_ and substituting _wij_ = _xiyj ∀i, j_ . 

**Theorem 3.1 (Gupte (2016a))** _Let X ⊂_ **R**<sup>_m_</sup> _be a κ-simplex, for some_ 1 _≤ κ ≤ m, and Y ⊂_ **R**<sup>_n_</sup> _be a polyhedron. Then the closure convex hull of W is equal to its level-1 RLT relaxation_ RLT1( _W_ ) _obtained by multiplying every equation defining X with yj ∀j and every inequality defining X with every inequality defining Y and subsequently replacing wij_ = _xiyj for all i, j._ 

An immediate implication of this theorem is the following corollary, which is analogous to Rikun (1997, Theorem 1.4) for sum decomposition of convex envelopes. 

**Corollary 3.1 (Gupte (2016a))** _Let X ⊂_ **R**<sup>_m_</sup> _be a κ-simplex. Given a positive integer t_<sup>ˆ</sup> _, for every t_ = 1 _, . . . , t_<sup>ˆ</sup> _, let Yt ⊂_ **R**<sup>_nt_</sup> _be a polytope and define_ 

_W_<sup>_t_</sup> := _{_ ( _x, y_<sup>1</sup> _, y_<sup>2</sup> _, . . . , y_<sup>_t_ˆ</sup> _, w_<sup>1</sup> _, w_<sup>2</sup> _, . . . , w_<sup>_t_ˆ</sup> ): _x ∈ X, y_<sup>_t_</sup> _∈ Yt, wij_<sup>_t_=</sup><sup>_xiy_</sup> _j_<sup>_t∀i, j}._</sup> _Then_ conv( _∩_<sup>_t_</sup> _t_<sup>ˆ</sup> =1<sup>_Wt_) =</sup><sup>_∩t_</sup> _t_<sup>ˆ</sup> =1<sup>conv(</sup><sup>_Wt_) =</sup><sup>_∩t_</sup> _t_<sup>ˆ</sup> =1<sup>RLT1(</sup><sup>_Wt_)</sup><sup>_._</sup> 

Thus bilinear functions can be convexified over simplicial constraints using a polytope in a polynomial sized extended space. This implication is pertinent to the pooling problem due to the presence of the standard simplex in equation (6). 

We close our discussion on relaxations for bilinear programs with the following remark to emphasize that a standard decomposition trick for nonconvex quadratic functions is unlikely to yield strong relaxations for bilinear constraints such as those arising in the pooling problem. 

_Remark 3.1_ Let _C_ = _{_ ( _x, y_ ) _∈ X × Y_ : _f_ ( _x, y_ ) _≤ b}_ where _X_ and _Y_ are polytopes and _f_ ( _x, y_ ) = � _i,j_<sup>_Aijxiyj_. Since</sup><sup>_f_(</sup><sup>_x, y_) = (</sup><sup>_x, y_)</sup><sup>_⊤Q_</sup> � _xy_ �, where _Q_ =<sup><u>1</u></sup> 2 � _A_ 0<sup>_⊤_</sup> _A_ 0 �, the set _C_ can be relaxed by applying methods that are known in literature for general QCQPs. An exhaustive study of these techniques is beyond the scope of this paper; see Burer and Saxena (2012) for a review. A simple but common method (Kim and Kojima, 2001) is to write _Q_ = _Q_ 1 _− Q_ 2, where _Q_ 1 and _Q_ 2 are two positive semidefinite matrices. Such a decomposition is always possible, for example, using _x_ the eigenvalues of _Q_ . Denote _gi_ ( _x, y_ ) := ( _x, y_ )<sup>_⊤_</sup> _Qi_ , for _i_ = 1 _,_ 2, as two convex quadratics. � _y_ � 

We have _f_ ( _x, y_ ) = _g_ 1( _x, y_ ) _− g_ 2( _x, y_ ) and _C_ = _{_ ( _x, y_ ) _∈ X × Y_ : _g_ 1( _x, y_ ) _≤ g_ 2( _x, y_ ) _}_ . 

For example, in PQ, inequality (8b) can be reformulated in two ways. Denote _λ_<sup>˘</sup> _ijk_ := _λik − µ_<sup>max</sup> _jk_<sup>_, I_</sup> _ljk_<sup>+:=</sup><sup>_{i∈Il_:</sup><sup>_λ_˘</sup><sup>_ijk>_0</sup><sup>_}_and</sup><sup>_I_</sup> _ljk_<sup>_−_:=</sup><sup>_{i∈Il_:</sup><sup>_λ_˘</sup><sup>_ijk<_0</sup><sup>_}_.Then(8b)isequivalentto</sup> both the following:

<!-- page 14 -->

Relaxations and discretizations for the pooling problem 

13 



It can be verified that the second inequality corresponds to the eigenvalue decomposition of the _Q_ -matrix in (8b). 

The set _C_<sup>qcqp</sup> := _{_ ( _x, y_ ) _∈ X × Y_ : _g_ 1( _x, y_ ) _≤_ (conc _g_ 2)( _x, y_ ) _}_ gives a convex relaxation of _C_ . Note that (conc _g_ 2)( _·_ ) is a affine function obtained by convexifying _g_ 2( _·_ ) over the extreme points of _X × Y_ . Since _g_ 1( _·_ ) is convex, it follows that _C_<sup>qcqp</sup> = _{_ ( _x, y_ ) _∈ X × Y_ : (cvx _g_ 1)( _x, y_ ) _−_ (conc _g_ 2)( _x, y_ ) _≤_ 0 _}_ . Now the fact that convex envelopes do not sum-decompose in general (cf. Tardella, 2008) leads to (cvx _f_ )( _·_ ) _≥_ (cvx _g_ 1)( _·_ ) + (cvx _−g_ 2)( _·_ ) = (cvx _g_ 1)( _·_ ) _−_ (conc _g_ 2)( _·_ ), implying that _C_<sup>qcqp</sup> is a (possibly strict) superset of the envelope relaxation _C_<sup>env</sup> . Since _f_ is a bilinear function with a bounded polyhedral domain, the set _C_<sup>env</sup> is a polytope and its facets can be obtained computationally through a cutting plane procedure (Bao et al., 2009; Misener et al., 2015). Hence the decomposition method for nonconvex QCQPs does not present any additional advantages over convexifying the entire bilinear function over _X × Y_ . The bilinear functions appearing in pooling problems can be convexified individually (cf. Proposition 3.1 and Observation 3.2). 

#### 3.2 Relaxing feasible sets 

The special structure of the pooling problem implies that when convexifying the individual bilinear functions with respect to the variable bounds, then the single-term McCormick inequalities (16) yield the best possible relaxation. This can be observed as follows. First recall that Observation 2.1 gives us the following bounds: 



for all _l ∈ L, k ∈ K_ . For P, we have the bilinear functions<sup>�</sup> _l_<sup>_′_</sup> _∈L_<sup>_p_</sup> _l_<sup>_′_</sup> _k_<sup>_y_</sup> _l_<sup>_′_</sup> _l_<sup>_−plk_</sup> � _j∈L∪J_<sup>_ylj_and</sup> � _l∈L_<sup>_plkylj_in(4a)and(5),respectively,withvariableboundsgivenby(3)and(18).Since</sup> the bilinear terms in the second function are separable, it is obvious that cvx(<sup>�</sup> _l_<sup>_plkylj_)=</sup> � _l_<sup>cvx(</sup><sup>_plkylj_)(similarlyfortheconcaveenvelope).Thetwosummationsin�</sup> _l_<sup>_′_</sup> _∈L_<sup>_p_</sup> _l_<sup>_′_</sup> _k_<sup>_y_</sup> _l_<sup>_′_</sup> _l_<sup>_−_</sup> _plk_ � _j∈L∪J_<sup>_ylj_areseparable;thefirstsummand�</sup> _l_<sup>_′_</sup> _∈L_<sup>_p_</sup> _l_<sup>_′_</sup> _k_<sup>_y_</sup> _l_<sup>_′_</sup> _l_<sup>isfurthercompletelyseparable</sup> whereas the second summand _plk_ � _j∈L∪J_<sup>_ylj_obeyscvx(</sup><sup>_plk_</sup> � _j∈L∪J_<sup>_ylj_)=�</sup> _j∈L∪J_<sup>cvx(</sup><sup>_plkylj_)</sup> due to (Luedtke et al., 2012, Theorem 3.11). Analogous arguments hold for Q and PQ, where we have<sup>�</sup> _l_<sup>_′_</sup> _∈L_ : _i∈Il′_<sup>_q_</sup> _il_<sup>_′y_</sup> _l_<sup>_′_</sup> _l_<sup>in (7), �</sup> _l∈L,i∈Il_<sup>_λikqilylj_in (8) and �</sup> _i∈Il_<sup>_qilylj,_�</sup> _j∈L∪J_<sup>_qilylj_in (9).</sup> This leads to the following. 

**Proposition 3.1 (Sum decomposition rule)** _For the pooling problem, envelopes of bilinear functions taken over the variable bounds in_ (3) _and_ (18) _and qil ∈_ [0 _,_ 1] _∀l ∈ L, i ∈ Il can be obtained from single-term McCormick inequalities._ 

Besides variable bounds, the problem formulations in _§_ 2 contain additional linear constraints given by (1), (2) and (6). If we consider the question of convexifying the associated bilinear functions over some or all of these constraints along with variable bounds, then we need (many more) inequalities in addition to the McCormick inequalities (16). Hereafter, we turn our attention to finding good relaxations for constraints in the pooling problem by discussing various relaxations that are based on convexifying sets of the form (17). Different relaxations arise depending on which subset of constraints (1) - (3), (6) is used for defining the domains _X_ and _Y_ . The objective function, being linear in _y_ , is left unchanged for each of these relaxations. 

#### _3.2.1 p- and pq-relaxations_ 

First, we are interested in studying a relaxation of the feasible set that arises at each pool. For P and Q, relaxations of the feasible sets corresponding to pool _l_ are denoted by the sets _Pl_ and _Ql_ , respectively, and are defined as

<!-- page 15 -->

Gupte et al. 

14 

where _Yl_ is the set of feasible capacitated flows at pool _l_ and is equal to 



These single pool relaxations are constructed by dropping the (i) incoming arcs at pool _l_ along with their respective bounds, (ii) commodity balance constraints (4a) and (7) for P and Q, respectively. Observe that we have also included new variables _wlkj_ and _vilj_ , which can be interpreted as the flow of specification _k_ on arc ( _l, j_ ) and the flow on arc ( _l, j_ ) that originated at input _i_ , respectively, for the bilinear terms. Using these new variables, the bilinear constraints (4a) and (5) (resp. (7) and (8)) in P (resp. Q) can be linearized as 





The valid inequalities (9) added to PQ are similarly linearized as 



Equation (20a) was also motivated by Liberti and Pantelides (2006) using the Reduced RLT (RRLT) procedure. 

It is obvious that PQ is a stronger formulation than Q since the former contains additional valid inequalities (9). The feasible sets of P and PQ formulations are reformulated in the lifted space as follows: 



The _p_ -relaxation is obtained using the level-1 RLT relaxation of _Pl_ for all _l_ . 

_P_ := �( _p, y, w_ ): _y ∈ F,_ (20) _,_ ( _pl·, yl·, wl··_ ) _∈_ RLT1( _Pl_ ) _∀l ∈ L_ � _._ ( _p_ -relax) 

The _pq_ -relaxation is obtained using McCormick envelopes (15) of _vilj_ = _qilylj_ for each set _Ql_ . 



_Remark 3.2_ Traditionally, the set _P_ is obtained using (20) and the McCormick envelopes (15) for _wlkj_ = _plkylj_ appearing in each _Pl_ . However we prefer to work with our definition of _P_ since we also have<sup>�</sup> _j_<sup>_ylj≤ul_,whichmaynotberedundant,in</sup><sup>_Pl_and(15)isasubsetoflevel-1RLT</sup> inequalities. 

_Remark 3.3_ In the definition of _PQ_ , note that we have included only 2 out of the 4 envelopedefining inequalities from (15). The inequality _vilj ≤ ylj_ is redundant since it is the sum of � _i_<sup>_vilj_=</sup><sup>_ylj_and</sup><sup>_−vi′lj≤_0</sup><sup>_∀i′̸_=</sup><sup>_i_.Theinequality</sup><sup>_vilj≥uljqil_+</sup><sup>_ylj−ulj_isasumof</sup> � _i_<sup>_vilj_=</sup><sup>_ylj, −ulj_</sup> � _i_<sup>_qil_=</sup><sup>_−ulj_and</sup><sup>_−vi′lj_+</sup><sup>_uljqi′l≥_0</sup><sup>_∀i′̸_=</sup><sup>_i_.</sup> 

Note that summing (21a) over _i ∈ Il_ and using (21c) leads to equation (1). 

**Observation 3.1** _The flow balance constraint_ (1) _is redundant to the pq-relaxation._

<!-- page 16 -->

Relaxations and discretizations for the pooling problem 

15 

Both _P_ and _PQ_ are polyhedral relaxations of the respective formulations. Denote the respective LP relaxation values by _z_<sup>_p_</sup> and _z_<sup>_pq_</sup> , 



**Proposition 3.2** _z_<sup>_p_</sup> _≤ z_<sup>_pq_</sup> = min _{c_<sup>_⊤_</sup> _y_ : _y ∈ F,_ (21) _,_ ( _q·l, yl·, v·l·_ ) _∈_ conv( _Ql_ ) _∀l ∈ L}._ 

_Proof_ Since _∆|Il|_ is a standard simplex, a direct application of Theorem 3.1 with _X_ = _∆|Il|_ and _Y_ = _Yl_ gives us 



Note that the two additional inequalities, besides the McCormick envelopes _vilj ≤ uljqil_ and _vilj ≥_ 0, that define conv( _Ql_ ) are exactly the valid inequalities (21c), (21d) that were added to strengthen the PQ formulation. Hence we obtain, 



As seen in the proof of Proposition 2.2, there exist linear mappings, of the form _plk_ =<sup>�</sup> _i∈Il_<sup>_λikqil_</sup> and _wlkj_ =<sup>�</sup> _i∈Il_<sup>_λikvilj_,betweenpointsin</sup><sup>_Ql_and</sup><sup>_Pl_.Itfollowsthat</sup> 





The set _Pl_ has similar structure to that of the set _W_ in equation (17) with the vector _yl·_ playing the role of _y_ and _pl·_ playing the role of _x_ . The McCormick inequalities for _wlkj_ = _plkylj ∀k, j_ yield a relaxation of conv( _Pl_ ) and this inclusion is strict because the bounds _pl· ∈_ [ _p_<sup>min</sup> _l· , p_<sup>max</sup> _l·_ ] define a hyper-rectangle. Hence 



Thus Proj _y PQ ⊆_ Proj _y P_ , which is equivalent to _z_<sup>_p_</sup> _≤ z_<sup>_pq_</sup> . _⊓⊔_ 

_Remark 3.4_ Based on (25), it follows that _PQ_ is equivalent in strength to the relaxation obtained by convexifying the bilinear functions in PQ over the domain defined by simplex (6), pool capacities in (2) and flow upper bounds (3). 

The relation _z_<sup>_p_</sup> _≤ z_<sup>_pq_</sup> , with _z_<sup>_p_</sup> using the McCormick relaxation of _Pl_ instead of the complete level-1 RLT relaxation as in equation ( _p_ -relax), was shown for standard problems by Tawarmalani and Sahinidis (2002, chap. 9) and for generalized problems by Alfaki and Haugland (2013b). Since Proposition 3.2 argues that convexifying _Ql_ for all _l ∈ L_ is equivalent in strength to _PQ_ and each of them is tighter than doing the RLT relaxation of _Pl_ for all _l_ , our result is stronger than these previous results. 

The single pool argument adopted in the proof of Proposition 3.2 extends to the hybrid formulation of _§_ 2.2.3 where the relaxations corresponding to pools with proportion variables are stronger than the relaxations of these pools in the _p_ -formulation. Hence it follows that the strength of the HYB formulation is between that of P and PQ. There is no dominance between P and Q formulations.

<!-- page 17 -->

Gupte et al. 

16 

#### _3.2.2 Piecewise linear relaxations_ 

The strength of the McCormick envelopes (15) for a single bilinear term _xiyj_ depends on the bounds [ _li_<sup>_x, ux_</sup> _i_<sup>] and [</sup><sup>_l_</sup> _j_<sup>_y, uy_</sup> _j_<sup>] for</sup><sup>_xi_and</sup><sup>_yj_, respectively. Tighter bounds lead to stronger relaxations.</sup> Hence, partitioning the intervals of one or both the variables and then constructing McCormick envelopes in each interval gives a much stronger relaxation than simply including equations (15) based on the entire interval. Of course, the level of partitioning determines the strength of this new relaxation. To enforce validity of this relaxation, we need to add extra binary variables to turn on/off each partition with exactly one partition being turned on. This gives rise to a piecewise linear MILP relaxation of _{_ ( _xi, yj, wij_ ) _∈_ [ _li_<sup>_x, ux_</sup> _i_<sup>]</sup><sup>_×_[</sup><sup>_l_</sup> _j_<sup>_y, uy_</sup> _j_<sup>]</sup><sup>_×_</sup><sup>**R**:</sup><sup>_wij_=</sup><sup>_xiyj}_forevery</sup> _i, j_ . Note that _PQ_ , which is an LP, can be interpreted as a trivial piecewise linear relaxation wherein the domain of each variable has a single partition. Such piecewise linear McCormick relaxations were used by Meyer and Floudas (2006); Misener and Floudas (2010) to solve some generalized pooling problems and Gounaris et al. (2009) performed an extensive computational study on small scale standard pooling problems to investigate different partitioning levels and MILP models. Recently, Misener et al. (2011) implemented a branch-and-bound based solver for pooling problems that uses piecewise linear MILP relaxations to generate lower bounds in the enumeration tree. 

An interesting theoretical question is to determine the error introduced by partitioning the variable domains as a function of the number of partitions. There are two related questions here: the first one is to determine the distance between partitions so that we minimize the total error calculated as sum of squares (or absolute values) of errors between _wij_ = _xiyj_ and the McCormick envelopes (15) in each partition. It was shown in Hasan and Karimi (2010) that the best strategy is to locate the partitions of equal length and this result is applicable to any bilinear problem. A more pertinent question is to find out how the piecewise linear relaxation schemes affect the quality of the lower bound with respect to _z_<sup>_∗_</sup> , the optimal value of the pooling problem. This was recently answered by Dey and Gupte (2015, Theorem 1) who proved that for standard problems, the ratio of _z_<sup>_∗_</sup> to the optimal value of any piecewise linear McCormick relaxation is at most _|J|_ , where _|J|_ denotes the number of output nodes. Notice that this performance guarantee is _independent of the number of and the distance between partitions in each variable domain_ . They also proved that this approximation factor is tight, i.e. there are problem instances where this ratio gets arbitrarily close to _|J|_ for all piecewise linear relaxations. 

#### _3.2.3 An extended pq-relaxation_ 

Recall the PQ formulation. The _k_<sup>_th_</sup> spec requirement constraints at output _j_ are given by (21b) where _vilj_ = _qilylj_ and _qil_ denotes the ratio of incoming flow to pool _l_ that originated at input _i_ . Notice that each output _j_ may itself be treated as a pool node since linear blending takes place at _j_ as per equation (21b). Suppose that we introduce a new variable _qij_ to denote the ratio of incoming flow to output _j_ that originated at input _i_ . Then the _k_<sup>_th_</sup> spec level at _j_ is<sup>�</sup> _i∈Ij_<sup>_λikqij_.</sup> Equation (21b) can now be modeled as 



To guarantee correctness, we introduce new commodity balance constraints and bilinear terms 





We let PQ<sup>_′_</sup> := _{_ ( _q, y, v, ξ_ ): _y ∈ F,_ (21a) _,_ (21c) _,_ (21d) _,_ (26) _,_ ( _q·l, yl·, v·l·_ ) _∈ Ql ∀l ∈ L}_ denote this extended _pq_ -formulation. 

**Proposition 3.3** _For any_ ( _y, v_ ) _∈_ Proj _y,v PQ, there exist values for qij and ξitj for all j ∈ J,_ ( _t, j_ ) _∈ A, i ∈ Ij such that_ ( _q, y, v, ξ_ ) _satisfies_ (26) _._ 

_Proof_ Choose some _j ∈ J_ . If<sup>�</sup> _t_<sup>_ytj_=0,whichimplieslefthandsideof(26b)iszero,set</sup> _ξitj_ = 0 _∀i, t, j_ and we know from Observation 2.4 that there exists some _q·j ∈ ∆|Ij |_ that satisfies (26a). Let<sup>�</sup> _t_<sup>_ytj>_0.Construct</sup><sup>_qij_=(</sup><sup>_yij_+ �</sup> _l∈L_ : _i∈Il_<sup>_vilj_)</sup><sup>_/_�</sup> _t_<sup>_ytj_and</sup><sup>_ξitj_=</sup><sup>_qijytj_,</sup>

<!-- page 18 -->

Relaxations and discretizations for the pooling problem 

17 

thus satisfying (26b) and (26c). Equation (21b) of _PQ_ and construction of _qij_ imply that _µ_<sup>min</sup> _jk ≤_<sup>�</sup> _i∈Ij_<sup>_λikqij≤µ_</sup> _jk_<sup>max</sup> is satisfied. Finally, 



where the last equality is due to<sup>�</sup> _i∈Il_<sup>_vilj_=</sup><sup>_ylj_beingvalidto</sup><sup>_PQ_.</sup> 



This tells us that since _PQ_ convexifies the set _Ql_ for each _l ∈ L_ , we would not gain any additional strength by convexifying the set defined by the constraints in (26). That being said, since _PQ_ relaxes _vilj_ = _qilylj_ , we may be able to improve the lower bound by _PQ_ using valid inequalities for 



for a given _j ∈ J, k ∈ K_ . We leave this idea open for future research. From Remark 3.1 it follows that the convex hull of the above set will present a stronger relaxation than simple relaxation methods for nonconvex QCQPs. 

#### 3.3 Partial RLT relaxations 

Recall that _PQ_ is a partial level-1 RLT relaxation since the valid inequalities (21c), (21d) for conv( _Ql_ ) are generated via a RLT procedure. Here we discuss some new partial level-1 RLT relaxations to further strengthen _PQ_ , albeit at the expense of adding many more auxiliary variables. 

First observe that in the definition of _Ql_ , we dropped the variables _yil_ for _i ∈ I ∪ L_ . We could have retained these variables along with their bounds and applied Theorem 3.1 to obtain a tighter relaxation than the one presented in (24). However, this stronger relaxation comes at a cost of introducing McCormick inequalities for new bilinear terms of the form _vi_<sup>_′′_</sup> _il_<sup>=</sup><sup>_qilyi′l_for</sup> _i, i_<sup>_′_</sup> _∈ Il_ , which are not present elsewhere in the PQ formulation. This increases the size of the relaxation considerably. 



Second, recall that in Proposition 3.2, _PQ_ was shown to be equivalent in strength to � _l∈L_<sup>conv(</sup><sup>_Ql_)where</sup><sup>_Ql_isarelaxationofthefeasiblesetcorrespondingtopool</sup><sup>_l_.Asecond</sup> strengthening over _PQ_ can be obtained by performing a level-1 RLT over multiple pools that are all connected to the same output. For every _j ∈ J_ , let _Yj_ := _{y·j_ :<sup>�</sup> _i∈I∪L_<sup>_yij≤uj, yij∈_</sup> [0 _, uij_ ] _∀i ∈ I ∪ J}_ denote the flow set corresponding to input flows at _j_ . We use level-1 RLT inequalities for the convex hull of 



for every _j ∈ J_ . Note that _§_ 3.1 tells us the following. 

**Observation 3.2** _Convexifying Sj produces the same relaxation strength as that by the convex and concave envelopes of the bilinear functions in_ PQ _with domain_<sup>�</sup> _l_<sup>_∆|I_</sup> _l_<sup>_|×Yj._</sup> 

Since a Cartesian product of simplices is not a simplex itself, we cannot apply Theorem 3.1 to obtain conv( _Sj_ ) and we only have conv( _Sj_ ) _⊆_ RLT1( _Sj_ ). Our second RLT relaxation, whose LP

<!-- page 19 -->

Gupte et al. 

18 

value is denoted by _z_<sup>_R_2</sup> , is 



The description of RLT1( _Sj_ ) can be explained as follows: the variable _vili_<sup>_′′_</sup> _j_<sup>denotesthebilinear</sup> term _qilyi′j_ for ( _l, j_ ) _,_ ( _i_<sup>_′_</sup> _, j_ ) _∈ A, i ∈ Il_ and hence is equal to _vilj_ if _i_<sup>_′_</sup> = _l_ ; the equations and inequalities are either McCormick envelopes for _vili_<sup>_′′_</sup> _j_<sup>orvalidinequalitiesobtainedthroughthe</sup> RLT procedure that are analogous to (21c) and (21d). 

The third polyhedral relaxation, denoted as _R_ 3 with LP value _z_<sup>_R_3</sup> , is 



and is obtained using the RLT relaxation of 



The set _S_<sup>˜</sup> does not have the simplicial structure of Theorem 3.1 and in general, we do not know an inequality description of conv( _S_<sup>˜</sup> ) (simple examples suggest that this set has exponentially many facets). To avoid tedious notation, we omit the presentation of RLT1( _S_<sup>˜</sup> ). 

**Proposition 3.4** _Define_ 





_We have the following:_ 

_1. z_<sup>_pq_</sup> _≤_ min _{z_<sup>_R_1</sup> _, z_<sup>_R_2</sup> _} ≤_ max _{z_<sup>_R_1</sup> _, z_<sup>_R_2</sup> _} ≤ z_<sup>_R_3</sup> _≤ zS_<sup>˜</sup> _≤ z∗, 2. z_<sup>_pq_</sup> _≤ z_<sup>_R_2</sup> _≤ z_<sup>_SJ_</sup> _≤ zS_<sup>˜</sup> _≤ z∗, 3. if uij ≥ uj ∀j ∈ J,_ ( _i, j_ ) _∈ A, then z_<sup>_R_2</sup> = _z_<sup>_SJ_</sup> _._ 

_Proof_ By construction, _R_ 1 and _R_ 2 are incomparable and _z_<sup>_pq_</sup> _≤_ min _{z_<sup>_R_1</sup> _, z_<sup>_R_2</sup> _}_ is obvious. The inequality _z_<sup>_R_3</sup> _≤ zS_<sup>˜</sup> is trivial from conv( ˜ _S_ ) _⊆_ RLT1( ˜ _S_ ). Since for each _j ∈ J_ , the set _Yj_ only includes the flow-bounding inequalities corresponding to input flows at _j_ , we have that _S_ ˜ _⊆_<sup>�</sup> _j∈J_<sup>_Sj_.HenceRLT1( ˜</sup><sup>_S_)</sup><sup>_⊆_RLT1(�</sup> _j∈J_<sup>_Sj_)</sup><sup>_⊆_�</sup> _j∈J_<sup>RLT1(</sup><sup>_Sj_),whichleadsto</sup><sup>_zR_3</sup><sup>_≥zR_2.</sup> The arguments for _z_<sup>_R_3</sup> _≥ z_<sup>_R_1</sup> are similar. The inequality _z_<sup>_R_2</sup> _≤ z_<sup>_SJ_</sup> is trivial from conv( _Sj_ ) _⊆_ RLT1( _Sj_ ). For each _j ∈ J_ , if _uij ≥ uj_ for all ( _i, j_ ) _∈ A_ , then _Yj_ is a simplex and therefore Theorem 3.1 implies that conv( _Sj_ ) = RLT1( _Sj_ ). This leads to _z_<sup>_R_2</sup> = _z_<sup>_SJ_</sup> . Finally, _S_<sup>˜</sup> _⊆_<sup>�</sup> _j∈J_<sup>_Sj_</sup> implies conv( _S_<sup>˜</sup> ) _⊆_<sup>�</sup> _j∈J_<sup>conv(</sup><sup>_Sj_)and</sup><sup>_zSJ≤z_</sup> _S_<sup>˜</sup> follows. _⊓⊔_ 

Observe that _R_ 3 has many more auxiliary variables than each of _R_ 1 and _R_ 2. 

#### 3.4 Value function and Lagrangian relaxations 

For the standard pooling problem, various Lagrangian relaxations have been proposed over the years. A Lagrangian dual of Q was used by (Ben-Tal et al., 1994) to generate a converging sequence of lower bounds in a branch-and-bound algorithm. For P, all constraints except the bounds (18) and (3) on _p_ ’s and _y_ ’s, respectively, were dualized by (Adhya et al., 1999) whereas (Almutairi and Elhedhli, 2009) went one step further by dualizing only the bilinear constraints in P and PQ and solving a big-M MILP formulation as a subproblem. We first present the value function of (Ben-Tal et al., 1994) as applied to a generalized pooling problem and use it to show that the _pq_ -relaxation is equivalent to a specific Lagrangian dual of the pooling problem. This

<!-- page 20 -->

Relaxations and discretizations for the pooling problem 

19 

establishes a direct connection between the two and also extends (Tawarmalani and Sahinidis, 2002, Proposition 9.9) to generalized pooling problems. We also present additional Lagrangian relaxations and discuss their strength. 

Consider the bilinear formulation PQ and suppose that we treat _q_ as a parameter to obtain an LP for every _q ∈_<sup>�</sup> _l∈L_<sup>_∆|I_</sup> _l_<sup>_|_.ThisLPisnotdecomposableover</sup><sup>_L_.Let</sup><sup>_φ_:�</sup> _l∈L_<sup>_∆|I_</sup> _l_<sup>_|�→_</sup><sup>**R**</sup><sup>_−_</sup> denote the optimal value of this LP. This function is not only nonsmooth but also discontinuous on its domain since _q_ appears on left hand side of the constraints. The pooling problem can then be equivalently stated as the global optimization problem 



Now suppose that we substitute every bilinear term _qilylj_ in PQ with a new variable _vilj_ and add the McCormick envelopes 0 _≤ vilj ≤ uljqil_ and inequalities (21c), (21d). This gives us an LP and we denote its value function by _φM_ :<sup>�</sup> _l∈L_<sup>_∆|I_</sup> _l_<sup>_|�→_</sup><sup>**R**</sup><sup>_−_.Sincethe</sup><sup>_q_and</sup><sup>_y_variablesare</sup> separable in this feasible and bounded LP, It follows that _φM_ ( _·_ ) is a polyhedral function. Also it is evident that _φM_ ( _·_ ) _≤ φ_ ( _·_ ) and _z_<sup>_pq_</sup> = min _q{φM_ ( _q_ ): _q·l ∈ ∆|Il| ∀l ∈ L}_ . 

_Example 3.1_ We illustrate the two functions _φM_ ( _·_ ) and _φ_ ( _·_ ) on the Haverly (1978) standard pooling problem with 3 inputs, 1 pool, 2 outputs, and 1 specification. The solitary pool accepts flows from the first two inputs, whereas the third input is connected directly to the two outputs. Hence we have _q_ 1 + _q_ 2 = 1. Figure 2 plots _φ_ ( _q_ 1) and _φM_ ( _q_ 1). 



<!-- Start of picture text -->
100 !!(q)M(q) 1000 !!(q)M(q) 1000 !!(q)M(q)<br>0 −10 0 −10 0<br>−20 0 −20 0<br>−10 0 −30 0 −30 0<br>−20 0 −40 0 −40 0<br>−50 0 −50 0<br>−30 0 −60 0 −60 0<br>−40 0 −70 0 −70 0<br>−80 0 −80 0<br>−50 0 −90 0 −90 0<br>−100 0<br>0 0.1 0.2 0.25 0.3q: Fraction of flow from input1 to pool10.4 0.5 0.6 0.7 0.8 0.9 1 0 0.1 0.2 0.25 0.3q: Fraction of flow from input1 to pool10.4 0.5 0.6 0.7 0.8 0.9 1 0 0.1 0.2 0.25 0.3q: Fraction of flow from input1 to pool10.4 0.5 0.6 0.7 0.8 0.9 1<br>(a) Haverly1 (b) Haverly2 (c) Haverly3<br>(q)! (q)! (q)!<br><!-- End of picture text -->

**Fig. 2** Value functions _φ_ ( _q_ 1) (solid line) and _φM_ ( _q_ 1) (dotted line) for Haverly instances. For all three instances, _φ_ ( _q_ 1) is lower semicontinuous at _q_ 1 = 0 _._ 25 and _z_<sup>_pq_</sup> _< z_<sup>_∗_</sup> . Observe that Haverly3 has discontinuity of _φ_ ( _q_ 1) at its optimal solution. 

Since _φ_ ( _·_ ) is defined by an LP as _φ_ ( _q_ ) = min _y,v{c_<sup>_⊤_</sup> _y_ : _y ∈ F,_ (21) _, vilj_ = _qilylj ∀i, l, j}_ , strong duality dictates that _φ_ ( _q_ ) is equal to the value of the Lagrangian bound obtained by dualizing constraints (21),<sup>�</sup> _j_<sup>_yij≤ui_forall</sup><sup>_i∈I_and�</sup> _i_<sup>_yij≤uj_forall</sup><sup>_j∈J_.Observethatthe</sup> constraints that haven’t been dualized, namely<sup>�</sup> _j_<sup>_ylj≤ul_forall</sup><sup>_l ∈L_and0</sup><sup>_≤yij≤uij_forall</sup> ( _i, j_ ) _∈ A_ , are separable across pools. Hence this Lagrangian dual can be written as 



where _ϕ_ ( _ρ, τ, ·_ ) and _ψl_ ( _ρ, τ, ·, ·, ·_ ) are affine functions for fixed multipliers _ρ, τ_ . Substituting the representation of _φ_ ( _q_ ) from (30) into the global optimization in (29) and invoking saddle point duality to interchange outermost min and max produces a lower bound _z_<sup>LAG1</sup> on _z_<sup>_∗_</sup> : 



Clearly _z_<sup>LAG1</sup> is a Lagrangian lower bound obtained by dualizing all constraints, except the ones in _Ω_ , in the PQ formulation. For every fixed _ρ, τ_ , the two functions _ϕ_ and _ψ_ do not share any

<!-- page 21 -->

Gupte et al. 

20 

common variables and are hence separable. This along with separability of _ψl_ ’s across _l ∈ L_ implies that the inner minimization problem for _z_<sup>LAG1</sup> is sum-decomposable. Thus we obtain 



Since _ψl_ is a affine function for every fixed _ρ_ and _τ_ , the second minimization is equivalent to optimizing _ψl_ over conv( _Ql_ ) and this convex hull was obtained in equation (24). Hence, 

_z_<sup>LAG1</sup> = max _ϕ_ ( _ρ, τ, {yi·}i∈I_ ) +<sup>�</sup> _l∈L_<sup>min</sup><sup>_q,y,v_</sup> _ψl_ ( _ρ, τ, q·l, yl·, v·l·_ ) _. ρ≥_ **0** _,τ_ � mins.t. _y_ 0 _≤ yij ≤ uij ∀_ ( _i, j_ ) _∈ A, i ∈ I_ s.t. Inequalities from (24) � 

Finally, observe that the above problem is a Lagrangian dual of the LP associated with the _pq_ -relaxation and hence by strong duality, its value must be equal to _z_<sup>_pq_</sup> . Thus we have argued the following. 

**Proposition 3.5** _Let z_<sup>LAG1</sup> _be the Lagrangian lower bound on z_<sup>_∗_</sup> _obtained by dualizing the following constraints in the_ PQ _formulation: (i)_<sup>�</sup> _j_<sup>_yij≤uiforalli∈I,(ii)_�</sup> _i_<sup>_yij≤ujfor_</sup> _all j ∈ J, and (iii) Equations_ (21) _. Then z_<sup>LAG1</sup> = _z_<sup>_pq_</sup> _._ 

The above result is possible due to two key steps: the decomposition of the problem across pools after dualizing the appropriate constraints and the strength of the valid inequalities (21c), (21d) as proved in equation (24). 

Now suppose that we dualize only constraints (21) (recall that _vilj_ replaces the bilinear term _qilylj_ in (7) and (8)), as was proposed in Almutairi and Elhedhli (2009). Then the value of this Lagrangian lower bound, denoted by _z_<sup>LAG2</sup> , is equal to 



where _S_<sup>˜</sup> was defined in (27). This explicit LP representation of _z_<sup>LAG2</sup> is possible due to the polyhedrality of the convex hull of _S_<sup>˜</sup> and well-established results for Lagrangian duality (cf. Nemhauser and Wolsey, 1988, _§_ II.3.6). It is not clear how to solve the LP for _z_<sup>LAG2</sup> since a complete inequality description of conv( _S_<sup>˜</sup> ) is unknown. Instead, one may have to resort to a subgradient algorithm that formulates the Lagrangian subproblem as a 0 _\_ 1 MILP (Almutairi and Elhedhli, 2009). However it is worth noting we can possibly tighten the lower bound _z_<sup>_pq_</sup> using any valid inequality for conv( _S_<sup>˜</sup> ) that is not valid to<sup>�</sup> _l_<sup>conv(</sup><sup>_Ql_).</sup> 

A third Lagrangian relaxation of PQ can be obtained by dualizing only the consistency constraints _vilj_ = _qilylj ∀i, l, j_ and (21d) in PQ so that for the remaining constraints, neither are there any product terms between _q_ ’s and _y_ ’s nor are _q_ ’s and _v_ ’s present in the same constraint. This allows us to follow standard duality arguments and use polyhedrality of the convex hull of 

_S_ ˘ = _{_ ( _q, y, v, ξ_ ): _q·l ∈ ∆|Il| ∀l ∈ L, y ∈ F,_ (21a) _−_ (21c) _, vilj ≥_ 0 and _ξilj_ = _qilylj ∀i, l, j}._ (32) 

to express the lower bound corresponding to this Lagrangian dual as 

_z_<sup>LAG3</sup> = min _{c_ ˜<sup>_⊤_</sup> _y_ : ( _q, y, v, ξ_ ) _∈_ conv( _S_<sup>˘</sup> ) _,_ (21d) _, ξilj_ = _vilj ∀l ∈ L, i ∈ Il, j ∈ L ∪ J}._ (33) **Proposition 3.6** _1. z_<sup>_pq_</sup> = _z_<sup>LAG1</sup> _≤ z_<sup>_R_3</sup> _≤ z_<sup>LAG2</sup> = _zS_<sup>˜</sup> _≤ z∗, 2. z_<sup>LAG3</sup> _≤ z_<sup>_∗_</sup> _, 3. z_<sup>LAG2</sup> = _z_<sup>_pq_</sup> _if ui ≥_<sup>�</sup> _l∈L∪J_<sup>_uilforalli ∈Ianduj≥_�</sup> _i∈I∪L_<sup>_uijforallj∈J._</sup> 

_Proof_ The definition of _zS_<sup>˜</sup> in (28b) gives us _z_ LAG2 = _zS_<sup>˜</sup> . Propositions 3.4 and 3.5 give us the first chain of inequalities. _z_<sup>LAG3</sup> is a valid lower bound on _z_<sup>_∗_</sup> since it is a Lagrangian relaxation of PQ. Now suppose that _ui ≥_<sup>�</sup> _l∈L∪J_<sup>_uil∀i ∈I_and</sup><sup>_uj≥_�</sup> _i∈I∪L_<sup>_uij∀j∈J_.Thisassumptionin</sup> conjunction with Observation 3.1 implies that _F_ = _{y_ : _yij ∈_ [0 _, uij_ ] _∀_ ( _i, j_ ) _∈ A, yl· ∈ Yl ∀l ∈ L}_ . Therefore _S_<sup>˜</sup> can be written as a Cartesian product of sets, each of which is either trivially convex or is equal to the set _Ql_ for some _l ∈ L_ and hence can be convexified by applying Theorem 3.1. Consequently, equation (25) gives us the desired equality _z_<sup>LAG2</sup> = _z_<sup>_pq_</sup> . _⊓⊔_ 

There is no dominance relation between _z_<sup>LAG3</sup> and _z_<sup>LAG2</sup> or _z_<sup>LAG1</sup> since the third Lagrangian dualizes _vilj_ = _qilylj_ whereas the first two do not. In our computational experiments, we used disjunctive formulations for the second and third Lagrangian relaxations to test the quality of the lower bounds produced by _z_<sup>LAG2</sup> and _z_<sup>LAG3</sup> .

<!-- page 22 -->

Relaxations and discretizations for the pooling problem 

21 

#### **4 Variable Discretizations** 

The discretization strategies for the pooling problem can be broadly classified into two categories: (i) restrict some of the variables appearing in the problem to take one amongst a finite set of prespecified values within their respective domains, or (ii) discretize the consistency requirements at each pool in the network. The two strategies result in MILP approximations of the pooling problem; the first strategy is applicable to any bilinear program whereas the second strategy, which was proposed by Dey and Gupte (2015), specifically exploits the structure of the pooling problem to obtain a network flow MILP restriction. Other heuristics (Alfaki and Haugland, 2013a; Audet et al., 2004; Baker and Lasdon, 1985) for finding feasible solutions to the pooling problem have been proposed in literature. In _§_ 5, we empirically compare the performance of our variable discretizations against the feasible solutions obtained from other methods. 

In this section, we focus on obtaining feasible solutions to the pooling problem by discretizing some of its variables. We illustrate our approach in the context of a (possibly mixed integer) bilinear program. Then we extend our ideas to the pooling problem by highlighting different choices for selecting a variable to discretize. Our motivation for studying discretization methods is based on the fact that MILP solvers are more mature in terms of branching strategies, cutting planes, heuristics etc. than global optimization solvers and hence it is more likely that we can solve a MILP faster than a BLP or MIBLP. 

#### 4.1 Overview 

The general idea behind variable discretizations is as follows. Consider a bilinear program where each bilinear term _xy_ can be represented by the set: _W_ = _{_ ( _x, y, w_ ): _w_ = _xy, x ∈_ [0 _, u_<sup>_x_</sup> ] _, y ∈_ [0 _, u_<sup>_y_</sup> ] _}_ . For the sake of simplicity, we assume the lower bounds on _x_ and _y_ to be zero and _u_<sup>_x_</sup> to be a positive integer. Although we assumed that both _x_ and _y_ are continuous variables, the presented ideas can be easily extended to the case when the original problem is a mixed integer bilinear program and one or both _x_ and _y_ are integer variables. Now suppose that we discretize _y_ , i.e. restrict _y_ to take only integer values within its bounds [0 _, u_<sup>_y_</sup> ]. This produces an approximation of _W_ denoted by _W_<sup>_y_</sup> := _{_ ( _x, y, w_ ) _∈W_ : _y ∈_ **Z** _}_ . Substituting _W_<sup>_y_</sup> for every occurrence of _W_ produces a MIBLP approximation of the BLP. Note that _W_<sup>_y_</sup> _⊆M_ ( _W_<sup>_y_</sup> ) = conv( _W_<sup>_y_</sup> ) for all integer _u_<sup>_y_</sup> , where _M_ ( _W_<sup>_y_</sup> ) represents the McCormick relaxation of _W_<sup>_y_</sup> obtained using (15), and for _u_<sup>_y_</sup> _≥_ 2 we have _W_<sup>_y_</sup> ⊊ _M_ ( _W_<sup>_y_</sup> ) (cf. Gupte et al., 2013, Proposition 2.1). There are various approaches for modeling the requirement _y ∈{_ 0 _,_ 1 _, . . . , u_<sup>_y_</sup> _}_ using additional 0 _\_ 1 variables - two common methods are the unary and the binary formulation. The former, denoted by _U_ ( _W_<sup>_y_</sup> ), adds _u_<sup>_y_</sup> +1 0 _\_ 1 variables whereas the latter, denoted by _B_ ( _W_<sup>_y_</sup> ), adds only _ℓ_ ( _u_<sup>_y_</sup> ) := _⌊_ log2 _u_<sup>_y_</sup> _⌋_ +1 many 0 _\_ 1 variables. 



In the above, _M_ ( _{νr_ = _xζr}_ ) denotes the McCormick relaxation (16) for _νr_ = _xζr_ . Note that _ζr ∈ {_ 0 _,_ 1 _}, ∀r_ and<sup>�</sup> _r_<sup>_ζr_= 1implyaSOS-1constraintin</sup><sup>_U_(</sup><sup>_Wy_),whichcanbereformulatedusinga</sup> logarithmic number of 0 _\_ 1 variables and constraints as shown by (Vielma and Nemhauser, 2011). This _log unary formulation L_ ( _W_<sup>_y_</sup> ) may sometimes exhibit faster computational performance in a branch-and-bound algorithm. The reformulation sizes of _U_ ( _·_ ) _, L_ ( _·_ ) _, B_ ( _·_ ) can be compared as follows: the number of 0 _\_ 1 variables is _u_<sup>_y_</sup> +1 _, ℓ_ ( _u_<sup>_y_</sup> ) _, ℓ_ ( _u_<sup>_y_</sup> ), respectively; _B_ ( _·_ ) has the least number of continuous variables and constraints whereas _L_ ( _·_ ) has the most of each. The LP relaxations of _U_ ( _·_ ) and _B_ ( _·_ ) were compared in (Gupte et al., 2013) and it was proven that in general, neither dominates the other. Substituting any one of _U_ ( _W_<sup>_y_</sup> ) or _B_ ( _W_<sup>_y_</sup> ) for every occurrence of _W_<sup>_y_</sup> produces a MILP approximation of BLP. In a recent study (Gupte et al., 2013), facet-defining

<!-- page 23 -->

Gupte et al. 

22 

inequalities were proposed for _B_ ( _W_<sup>_y_</sup> ) and it was empirically shown that the binary reformulation MILP is sometimes solved faster than the MIBLP corresponding to _W_<sup>_y_</sup> . 

#### 4.2 Application to the pooling problem 

The variable discretization approach for obtaining feasible solutions to the pooling problem was first studied in (Pham et al., 2009) wherein the authors presented the unary MILP model for discretizing the _p_ variables in P. Here we apply the discussion of the previous section and present a comprehensive list of discretized versions of the P and PQ formulations ( _L_ ( _·_ ) is not considered since it did not present any significant benefits over _B_ ( _·_ ) in our computational experiments.). In PQ, each bilinear term is of the form _vilj_ = _qilylj_ and the corresponding set for this bilinear term is 

_Wilj_<sup>PQ:=</sup><sup>_{_(</sup><sup>_qil, ylj, vilj_):</sup><sup>_vilj_=</sup><sup>_qilylj, qil∈_[0</sup><sup>_,_1]</sup><sup>_, ylj∈_[0</sup><sup>_, ulj_]</sup><sup>_}_</sup> _l ∈ L, i ∈ Il, j ∈ L ∪ J._ 

We have two choices here: either discretize _y_ = _qil_ or _y_ = _ylj_ . Similarly, the set representing a single bilinear term in P is 

_Wlkj_<sup>P:=</sup><sup>_{_(</sup><sup>_plk, ylj, wlkj_):</sup><sup>_wlkj_=</sup><sup>_plkylj, plk∈_[</sup><sup>_p_</sup> _lk_<sup>min</sup><sup>_, p_max</sup> _lk_ ] _, ylj ∈_ [0 _, ulj_ ] _} l ∈ L, k ∈ K, j ∈ L ∪ J,_ 

and we may discretize either _plk_ or _ylj_ . We explain the discretized models for PQ and remark that suitable counterparts are defined for P. 

The flow discretized feasible set, which is obtained by replacing _Wilj_<sup>PQwith</sup><sup>_W_</sup> _ilj_<sup>PQ</sup><sup>_∩_(</sup><sup>**R**+</sup><sup>_×_</sup><sup>**Z**</sup><sup>_×_</sup> **R** +) for every _l ∈ L, i ∈ Il, j ∈ L ∪ J_ , is denoted by FPQ and its binary MILP reformulation is _B_ (FPQ). Thus we only discretize _the outgoing flows from each pool_ . Since the range [0 _, ulj_ ] of _ylj_ is typically of high order, we only consider the binary expansion of _ylj_ in order to avoid adding too many extra 0 _\_ 1 variables. We assume that _ul_ and _ulj_ are integers, for all _l ∈ L, j ∈ L ∪ J_ , otherwise they can be replaced with _⌊ul⌋_ and _⌊ulj⌋_ , respectively. In case of the ratio variables, although the _qil_ ’s can be discretized into different intervals, for the ease of exposition, we assume that they all are uniformly discretized into _n ≥_ 1 intervals of equal length within [0 _,_ 1]. Unlike the flow discretization where restricting the _ylj_ ’s to integer values within their respective bounds seemed like a reasonable method, in this case there is no clear intuition behind a suitable choice of _n_ . In our computations, we will experiment with different values of _n_ . Given a positive integer _n_ , for every _l ∈ L, i ∈ Il, j ∈ L ∪ J_ , we have (note the dependence on _n_ ) 



as the ratio discretization of _Wilj_<sup>PQ.Substituting</sup><sup>_W_</sup> _ilj_<sup>PQwiththeabovesetforeach</sup><sup>_i, l, j_givesus</sup> RPQ _n_ and its MILP reformulations _U_ (RPQ _n_ ) and _B_ (RPQ _n_ ). 

#### _4.2.1 Flow discretization_ 

We derive some valid inequalities for _B_ (FPQ) by exploiting the fact that FPQ does not discretize the ratio variables and hence the domain of _q·l_ is still a simplex _∆|Il|_ . Recall the sets _Ql_ and _Yl_ from _§_ 3.2.1 and denote 



as the flow discretized counterpart of _Ql_ . From Theorem 3.1 and integrality of the polytope _Yl_ , it follows that conv( _FQl_ ) = conv( _Ql_ ). The convex hull of _B_ ( _FQl_ ) though is nontrivial. An explicit description of _all the facets_ of conv( _B_ ( _Yl_ )), where 



and Theorem 3.1 would imply the convex hull of _B_ ( _FQl_ ). However, the convex hull of _B_ ( _Yl_ ) in the _ζ_ -space is unknown in general. We use suitable relaxations of this set to derive valid inequalities for _B_ ( _FQl_ ).

<!-- page 24 -->

Relaxations and discretizations for the pooling problem 

23 

**Proposition 4.1** _For every l ∈ L, j ∈ L ∪ J, let Nlj be a subset of {_ 1 _,_ 2 _, . . . , ℓ_ ( _ulj_ ) _} such that ulj_ =<sup>�</sup> _r∈Nlj_<sup>2</sup><sup>_r−_1</sup><sup>_.Thenforeveryl ∈L,wehave_conv(</sup><sup>_B_(</sup><sup>_FQl_))</sup><sup>_⊆Tlwhere_</sup> 



_Furthermore if ul ≥_<sup>�</sup> _j_<sup>_ulj,then_conv(</sup><sup>_B_(</sup><sup>_FQl_)) =</sup><sup>_Tl._</sup> 

_Proof_ Dropping the capacity constraint<sup>�</sup> _j_<sup>_ylj≤ul_from</sup><sup>_Yl_givesus</sup><sup>_Yl⊆_�</sup> _j_<sup>[0</sup><sup>_, ulj_]andhence</sup> _B_ ( _Yl_ ) _⊆_<sup>�</sup> _j_<sup>_B_([0</sup><sup>_, ulj_])where</sup><sup>_B_([0</sup><sup>_, ulj_]):=</sup><sup>_{ζ·lj_:�</sup> _r_<sup>_ℓ_(</sup> =1<sup>_ulj_)</sup> 2<sup>_r−_1</sup> _ζrlj ≤ ulj, ζrlj ∈{_ 0 _,_ 1 _} ∀r}_ . The nontrivial facets of _B_ ([0 _, ulj_ ]) are given in Gupte et al. (2013) (and generalized for related sets in Gupte (2016b)). They are the minimal cover inequalities 



Define _T_<sup>�</sup> _lj_ := _{_ ( _q·l, ylj, v·lj_ ): _q·l ∈ ∆|Il|, ylj ∈_ [0 _, ulj_ ] _∩_ **Z** _, vilj_ = _qilylj ∀i ∈ Il}_ for all _l ∈ L, j ∈ L ∪ J_ . Clearly, _FQl ⊆∩jT_<sup>�</sup> _lj_ and hence conv( _B_ ( _FQl_ )) _⊆_ conv( _∩j B_ ( _T_<sup>�</sup> _lj_ )). Applying Corollary 3.1 to _∩j B_ ( _T_<sup>�</sup> _lj_ ) leads to conv( _∩j B_ ( _T_<sup>�</sup> _lj_ )) = _∩j_ RLT1( _B_ ( _T_<sup>�</sup> _lj_ )), and the latter is exactly the proposed relaxation _Tl_ . 

Finally, if the value of _ul_ is trivial, then _Yl_ =<sup>�</sup> _j_<sup>[0</sup><sup>_, ulj_]anditfollowsfromourderivationof</sup> _Tl_ that conv( _B_ ( _FQl_ )) is equal to _Tl_ . _⊓⊔_ 

The relaxation in Proposition 4.1 can be strengthened using the following family of valid inequalities that take into account the pool capacity constraint. 

**Proposition 4.2** _Denote βl_ := max _j ℓ_ ( _ulj_ ) _. The inequality_ 



_is valid to_ conv( _B_ ( _FQl_ )) _for all i ∈ Il and t_ = 1 _,_ 2 _, . . . , βl._ 

_Proof_ The capacity constraint<sup>�</sup> _j_ � _ℓr_ (=1 _ulj_ ) 2<sup>_r−_1</sup> _ζrlj ≤ ul_ can be rearranged to 



Inequality (36) represents a divisible knapsack<sup>�</sup><sup>_β_</sup> _r_ =1<sup>_l_2</sup><sup>_r−_1</sup><sup>_ζ_</sup> _r_<sup>_′≤ul_uponthevariablesubstitution</sup> _ζr_<sup>_′_=�</sup> _j_<sup>_ζrlj_.Marcotte(1985)presentstheconvexhullofsuchdivisibleknapsacksusing</sup><sup>_βl_</sup> rounding inequalities: 



Back substituting for _ζr_<sup>_′_givesusvalidinequalitiesfor(36)(butnottheconvexhullsincewe</sup> relaxed the bound _ζr_<sup>_′≤|{j_:</sup><sup>_r≤ℓ_(</sup><sup>_ulj_)</sup><sup>_}|_).AsubsequentapplicationofTheorem3.1with</sup><sup>_X_</sup> equal to the simplex _∆|Il|_ yields the proposed inequalities. _⊓⊔_

<!-- page 25 -->

Gupte et al. 

24 

#### **5 Computational Experiments** 

In this section we report computational results on several test instances of the pooling problem. The general approach is to solve the original pooling problem using a state-of-the-art global solver and compare the lower and upper bounds after a specified time limit with the lower bounds from _§_ 3 and upper bounds from _§_ 4. In our experiments, we do not implement our discretization strategies as part of a heuristic in solving the pooling problem. We simply want to determine which discretization strategy empirically seems to work best on the pooling problem. Once we have a good enough understanding of a suitable set of variables to discretize, then we can possibly use dynamic discretization, by iteratively refining the level of discretization, as a heuristic in a branch-and-bound algorithm. We leave this work for future research; see Kolodziej et al. (2013) for one computational study of dynamically updating base-10 discretizations of mixed integer variants of the pooling problem. 

For flow discretization, we discretized _ylj_ within its bounds [0 _, ulj_ ] for all _l ∈ L, j ∈ L ∪ J_ and considered only the binary reformulation MILP _B_ ( _·_ ). Ratio and spec discretizations were tested for _n ∈{_ 1 _,_ 2 _,_ 4 _,_ 7 _,_ 15 _,_ 31 _}_ . Clearly as _n_ increases, there is a tradeoff between finding good feasible solutions versus being unable to solve the model to optimality due to its large size. In our preliminary computations, we did not observe any significant benefit with the _L_ ( _·_ ) model. Based on the relative performance of the MILPs, we report _U_ ( _·_ ) for _n ∈{_ 1 _,_ 2 _,_ 4 _}_ , whereas for _n ∈{_ 7 _,_ 15 _,_ 31 _}_ , we report _B_ ( _·_ ). 

We used `CPLEX 12.6` as the LP and MILP solver and `BARON 13.1` as the BLP and MIBLP solver. We used `SNOPT 7.2` as the NLP solver with `BARON` . `BARON` was run with a time limit of 6 hours on the NEOS server whereas `CPLEX` was run with a time limit of 1 hour on a Linux machine having a 64-bit x86 processor and 32GB of RAM. Since `BARON` is a branch-and-cut based global solver whose algorithm finds feasible solutions among many other things, such as tight bounds via node relaxations, variable bounding tightening, branching decisions etc., it is impossible to know exactly how much time was spent by `BARON` in finding feasible solutions. Hence, for the sake of fair comparison, we gave `BARON` a much longer time limit. To ensure numerical consistency between `BARON` and `CPLEX` , we used the following algorithmic parameters: `feasibility tolerance` = 10<sup>_−_6</sup> , `integrality tolerance` = 10<sup>_−_5</sup> , `relative optimality gap` = 0 _._ 01%, and `absolute optimality gap` = 10<sup>_−_3</sup> . For `CPLEX` , we also set `Threads` = 1 and `MIPEmphasis` = 1 (feasibility). The `MIPEmphasis` parameter is used to aid `CPLEX` in finding good feasible solutions at the expense of proof of optimality. We do not know of a similar parameter for `BARON` . Valid inequalities of _§_ 4.2.1 were added as user cuts to `CPLEX` . 

_Test instances._ The pooling instances commonly used in literature mostly comprise the smallscale problems proposed many years ago (Adhya et al., 1999; Ben-Tal et al., 1994; Haverly, 1978). Since these problems are solved in a matter of seconds by `BARON` , they are not of particular interest to us and are only used for demonstrating the strength of the Lagrangian relaxations in _§_ 5.1. Also, we test more extensively on the standard problem than the generalized problem since the former already seems to be a computationally hard problem to solve. We test on 70 randomly generated medium- to large-scale instances of the standard pooling problem - 20 of these were created in Alfaki and Haugland (2013c) and are labeled `std*` and the remaining 50 were created in Dey and Gupte (2015) and are labeled `randstd*` . The network sizes of these standard instances range from 45 to 120 nodes; the exact sizes are provided in Dey and Gupte (2015, Table 1). There are 10 generalized pooling instances<sup>3</sup> in our test set – 3 of these were used in Meyer and Floudas (2006) and are labeled `meyer*` and the remaining 7 were randomly generated instances of the time indexed pooling problem described in _§_ 2.4.1 and are labeled `Inst*` . All 10 are formulated as MIBLPs. In the `meyer*` instances, the spec tracking constraints (4a) are formulated as _ηlk_ �� _i∈I_<sup>_λikyil_+ �</sup> _l_<sup>_′_</sup> _∈L_<sup>_p_</sup> _l_<sup>_′_</sup> _k_<sup>_y_</sup> _l_<sup>_′_</sup> _l_ � = _plk_ � _j∈L∪J_<sup>_ylj_where</sup><sup>_ηlk_isanabsorption</sup> coefficient of spec _k_ at pool _l_ . Hence, to write the PQ formulation of this problem, we need to define ratio variables _qil_<sup>_τ_alongeachpath</sup><sup>_τ_suchthat</sup><sup>_q_</sup> _il_<sup>_τ_denotestheratioofincomingflowto</sup><sup>_l_</sup> along path _τ_ starting from input _i_ . This makes the formulation extremely large in size due to its path dependency. Similar reasoning prevails for the time-indexed pooling problems. Indeed while experimenting on the generalized instances, the PQ formulation and its corresponding relaxations 

> 3 Some generalized instances can also be found in Alfaki and Haugland (2013b) but in our experience the _pq_ -formulations of these instances were solved by `BARON` in less than 15 minutes and hence seem to be relatively ease.

<!-- page 26 -->

Relaxations and discretizations for the pooling problem 

25 

and discretizations exhibited a poor performance owing to their extremely large size. Hence we consider the P formulation for the 10 generalized instances. 

#### 5.1 Results for relaxations 

As expected from Proposition 3.2, the lower bound from _PQ_ is far superior than that due to _P_ . First, we tested the two new Lagrangian relaxations proposed in _§_ 3.4. Since our goal is to simply test the quality of these lower bounds, we formulated an exponential-sized LP for each of these Lagrangians instead of obtaining the lower bounds using an iterative method such as the subgradient algorithm. These LP formulations arise from disjunctive programming after observing that conv( _S_<sup>˜</sup> ) and conv( _S_<sup>ˇ</sup> ) can each be written as the convex hull of the union of finitely many polytopes, where each polytope is obtained by fixing _q_ to an extreme point of<sup>�</sup> _l∈L_<sup>_∆|I_</sup> _l_<sup>_|_.</sup> Hence each LP has _O_ ( _|I|_<sup>_|L|_</sup> ) many variables, which means that we can computationally test these disjunctive representations for only small-scale instances. Table 2 reports the performance of _z_<sup>LAG3</sup> ; we observed that _z_<sup>LAG2</sup> was always equal to _z_<sup>_pq_</sup> . Here the % gap closed by _z_<sup>LAG3</sup> is _<u>z</u>_<sup>LAG3</sup> _−z_<sup>_pq_</sup> equal to 100 _×_ � _z_<sup>_∗_</sup> _−z_<sup>_pq_</sup> �. We note that our third Lagrangian relaxation provides a significant improvement over _PQ_ on most of the instances. Hence we expect that it will perform quite well in practice, if some strong valid inequalities for conv( _S_<sup>ˇ</sup> ) can be separated in polynomial time. For `RT2` , we have _z_<sup>LAG3</sup> _< z_<sup>_pq_</sup> which can happen as mentioned towards the end of _§_ 3.4. 

|#|_z_<sup>_pq_</sup>|_z_<sup>LAG3</sup>|% gap closed<br>to _z_<sup>_∗_</sup>|
|---|---|---|---|
|`Haverly1`|-500|-400|100|
|`Haverly2`|-1000|-600|100|
|`Haverly3`|-800|-793.75|12.50|
|`BenTal4`|-550|-450|100|
|`Bental5`|-3500|-3500|-|
|`Adhya1`|-840.27|-688.56|52.23|
|`Adhya2`|-574.78|-565.85|35.74|
|`Adhya3`|-574.78|-568.55|45.38|
|`Adhya4`|-961.93|-900.62|72.75|
|`RT2`|-6030.34|-6691.88|-|



**Table 2** Lower bounds from Lagrangian relaxation. 

For the medium- and large-scaled standard instances, we tested the three RLT relaxations – _R_ 1 _, R_ 2 _, R_ 3, that were proposed in _§_ 3.3. _R_ 1 did not improve upon the lower bound of _PQ_ (quite possibly due to the fact that on these instances, the variable bounds _uil_ ’s are mostly dominated by the capacity constraints) whereas _R_ 3 was too large in size and did not work well in practice. _R_ 2 did increase the lower bound on some of the instances as noted below, but also took considerably longer to solve owing to its large size. Table 3 reports these lower bounds, the % gap closed by them and the amount of CPU time in comparison to the _pq_ -relaxation. To compute % gap closed, we use the best-known upper bound on _z_<sup>_∗_</sup> (including results of next section) in case _z_<sup>_∗_</sup> itself is unknown. 

#### 5.2 Results for discretizations 

We first compare the quality of the best feasible solution from discretization against those obtained from global solve with `BARON` (for 6hr), local solve with `SNOPT` (for 1hr) and the flow augmentation heuristic of Alfaki and Haugland (2013a). This gives us an estimate of how well discretization methods might perform if implemented as a heuristic in a branch-and-cut algorithm. For each instance _I_ and method _M_ , we report the percentage gap calculated as _ωM_ ( _I_ ) = 100 _× |_ 1 _−_<sup>_νM_</sup> _ℓ_ ( _I_<sup><u>(</u></sup><sup>_I_</sup> )<sup><u>)</u></sup><sup>_|_,where</sup><sup>_ℓ_(</sup><sup>_I_)isthelowerboundobtainedfrom</sup><sup>`BARON`(after6hr)</sup> and _νM_ ( _I_ ) is the upper bound returned upon termination of _M_ . We observed that on standard instances, the performance of PQ formulation, for both discretized and non-discretized models,

<!-- page 27 -->

Gupte et al. 

26 

|#|_P_|_Q_|_R_|2|% gap closed|
|---|---|---|---|---|---|
||_z_<sup>_pq_</sup>|Time (sec.)|_z_<sup>_R_2</sup>|Time (sec.)|to _z_<sup>_∗_</sup>|
|`stdA0`|-37772.75|0.19|-37760.08|0.20|0.65|
|`stdA1`|-31516.93|0.11|-31503.61|0.14|0.59|
|`stdA2`|-23898.81|0.25|-23884.36|0.38|1.69|
|`stdA3`|-42066.64|0.22|-42027.12|1|1.50|
|`randstd12`|-58120.52|2|-57970.40|57|24.73|
|`randstd16`|-65639.73|4|-65517.76|16|19.01|
|`randstd25`|-75952.80|17|-75918.04|31|2.91|
|`randstd27`|-57084.07|7|-56994.45|38|5.62|
|`randstd31`|-104796.77|15|-104773.07|39|1.68|
|`randstd32`|-98374.73|15|-98249.31|110|7.77|
|`randstd37`|-94255.66|35|-93903.92|54|16.40|
|`randstd41`|-89315.91|10|-89276.38|860|0.63|
|`randstd42`|-99160.20|11|-98997.69|1089|2.03|
|`randstd43`|-108040.19|15|-107567.58|329|10.57|
|`randstd47`|-108611.61|16|-108512.79|912|1.63|
|`randstd50`|-143113.27|2|-142725.99|924|5.28|
|`randstd54`|-88157.35|15|-87767.20|510|36.82|
|`randstd59`|-159035.34|3|-159000.87|401|1.63|



**Table 3** Lower bounds from RLT relaxation _R_ 2. 

was far superior than that of P<sup>4</sup> . However for the generalized instances, this dominance did not hold. Accordingly, the results are summarized in Tables 4 and 5. In Table 5, a<sup>_†_</sup> indicates that only a finite upper bound was returned by the solver without necessarily certifying it to correspond to a feasible solution – this does happen sometimes if the solver is unable to find a feasible solution and so it resorts to maximizing the objective over the feasible set or a relaxation of the feasible set and thus obtain a (poor) upper bound. A _−_ means that neither any feasible solution nor any finite upper bound was found within the time limit. If a method produces a feasible solution that is provably optimal, i.e. has 0.01% gap, then the total solution time in seconds for this method is noted in parenthesis. 

In Table 4, discretization of PQ provided better solutions than solving PQ itself mostly for the large-scale instances. There does not seem to be an obvious candidate for a good discretization model. Note that _U_ (RPQ1) imposes the restriction that there is no mixing at pools. Hence if these MILPs yielded good solutions, then it may well be an artifact of the specific instance and may not work well in general. For the generalized instances (Table 5), the spec and ratio discretizations were mostly either provably infeasible or unable to find a solution within 1 hour. The P formulation and its discretizations performed better than its PQ counterparts for our randomly generated `Inst*` instances. This is perhaps to be expected because the _pq_ -formulation of these time indexed problems is much larger in size than the _p_ -formulation, as explained in _§_ 2.4.1. _B_ (FP) was able to find good quality feasible solutions in a shorter time on 5 out of 7 of these instances. `BARON` was unable to find feasible solutions while solving P or PQ in 5 instances (markd with a<sup>_†_</sup> ). However we note that on `Inst6` and `Inst7` , none of our discretization models yielded a feasible solution nor did `CPLEX` return any finite upper bound. On the `meyer*` instances, solving P with `BARON` outperformed all discretization approaches. 

Tables 4 and 5 do not provide any _a priori_ information on which discretization to choose given a new instance, especially if the new instance is of the standard type where there does not seem to be a overwhelmingly best model. To compare the overall quality of the solutions returned by the different discretizations of standard instances, we plot performance profiles for the different MILPs in Figure 3. We see that _B_ (RPQ7) provides the most dominant profile followed by _B_ (FPQ). Although `BARON` produces best solutions on most number of instances (recall that global solve was given 6 hours), its performance quickly deteriorates because it gives poor solutions on the large-scale standard instances. 

Next, we analyze the relative effort with which `CPLEX` is able to find feasible solutions of the different MILPs. We focus on the standard instances since on generalized instances, ratio and spec discretizations did not perform very well. Since we provided a starting solution _y_ = **0** , `CPLEX` was able to obtain a improved feasible solution after spending a small time solving its root node 

> 4 Amongst the various choices for discretizing P, flow discretization was by far the best choice but the solutions from solving _B_ (FP) were still very poor in comparison to discretizing PQ.

<!-- page 28 -->

Relaxations and discretizations for the pooling problem 

27 

|#|Best of `BARON`,<br>`SNOPT`, Heuristic|Best di<br>o|scretization<br>f PQ|#|Best of `BARON`,<br>`SNOPT`, Heuristic|Best di<br>o|scretization<br>f PQ|
|---|---|---|---|---|---|---|---|
||% gap|% gap|MILP||% gap|% gap|MILP|
|`stdA0`|0.60|0.69|_B_(FPQ)|`randstd26`|0.00|0.08|_B_(RPQ15)|
|`stdA1`|2.72|2.74|_B_(FPQ)<br>|`randstd27`|4.69|1.62|_B_(FPQ)<br>|
|`stdA2`|0.00|0.03|_B_(FPQ)|`randstd28`|0.08|0.51|_B_(RPQ7)|
|`stdA3`|0.96|0.64|_B_(FPQ)<br>|`randstd29`|1.30|1.59|_B_(FPQ)<br>|
|`stdA4`|3.44|4.22|_B_(FPQ)|`randstd30`|5.73|0.79|_B_(RPQ31)|
|`stdA5`|1.26|2.39|_B_(RPQ15)|`randstd31`|2.26|1.62|_B_(FPQ)|
|`stdA6`|0.67|1.01|_B_(FPQ)|`randstd32`|13.00|2.75|_B_(RPQ7)|
|`stdA7`|0.73|1.08|_B_(RPQ15)<br>|`randstd33`|2.85|2.99|_B_(FPQ)<br>|
|`stdA8`|0.32|0.20|_B_(FPQ)|`randstd34`|2.33|1.59|_B_(FPQ)|
|`stdA9`|0.00|0.13|_B_(FPQ)<br>|`randstd35`|1.53|1.67|_B_(FPQ)<br>|
|`stdB0`|6.08|6.29|_B_(RPQ15)|`randstd36`|0.26|0.34|_B_(RPQ15)|
|`stdB1`|3.19|4.00|_B_(RPQ7)|`randstd37`|2.10|2.30|_B_(RPQ7)|
|`stdB2`|3.94|4.75|_B_(RPQ2)|`randstd38`|8.71|3.86|_B_(FPQ)|
|`stdB3`|5.18|0.72|_B_(RPQ1)|`randstd39`|15.00|2.45|_B_(RPQ7)|
|`stdB4`|0.10|0.11|_B_(RPQ2)<br>|`randstd40`|13.00|10.00|_B_(RPQ15)<br>|
|`stdB5`|0.62|1.19|_B_(RPQ1)|`randstd41`|15.00|13.00|_B_(FPQ)|
|`stdC0`|29.00|20.00|_B_(RPQ7)<br>|`randstd42`|22.00|16.00|_B_(RPQ1)<br>|
|`stdC1`|40.00|22.00|_B_(RPQ1)|`randstd43`|22.00|24.00|_B_(RPQ7)|
|`stdC2`|31.00|13.00|_B_(RPQ1)<br>|`randstd44`|6.25|6.00|_B_(RPQ15)<br>|
|`stdC3`|18.00|6.25|_B_(RPQ1)|`randstd45`|9.40|2.83|_B_(RPQ1)|
|`randstd11`|13.00|13.00|_B_(FPQ)<br>|`randstd46`|22.00|33.00|_B_(RPQ7)<br>|
|`randstd12`|0.58|2.26|_B_(FPQ)|`randstd47`|34.00|25.00|_B_(RPQ7)|
|`randstd13`|1.56|2.51|_B_(FPQ)|`randstd48`|15.00|15.00|_B_(RPQ1)|
|`randstd14`|0.23|0.36|_B_(RPQ15)|`randstd49`|40.00|28.00|_B_(RPQ1)|
|`randstd15`|0.57|2.41|_B_(RPQ15)|`randstd50`|18.00|36.00|_B_(RPQ15)|
|`randstd16`|0.12|0.14|_B_(FPQ)<br>|`randstd51`|13.00|6.21|_B_(RPQ1)<br>|
|`randstd17`|1.19|1.30|_B_(RPQ7)|`randstd52`|5.45|13.00|_B_(RPQ7)|
|`randstd18`|0.78|1.23|_B_(FPQ)|`randstd53`|7.04|5.73|_B_(RPQ7)|
|`randstd19`|0.56|10.00|_B_(FPQ)|`randstd54`|1.96|1.28|_B_(RPQ7)|
|`randstd20`|0.12|0.19|_B_(FPQ)|`randstd55`|6.49|18.00|_B_(RPQ1)|
|`randstd21`|3.94|4.00|_B_(FPQ)|`randstd56`|5.57|2.17|_B_(FPQ)|
|`randstd22`|0.01|0.04|_B_(RPQ31)|`randstd57`|24.00|9.51|_B_(FPQ)|
|`randstd23`|1.64|2.96|_B_(RPQ7)|`randstd58`|4.89|3.82|_B_(FPQ)|
|`randstd24`|0.12|0.76|_B_(FPQ)|`randstd59`|12.00|3.07|_B_(FPQ)|
|`randstd25`|0.88|2.35|_B_(RPQ7)|`randstd60`|11.00|4.47|_B_(FPQ)|



**Table 4** Discretizations for standard pooling problems. % gap of best feasible solution and corresponding MILP model for PQ formulation of each instance. Heuristic solutions obtained by implementing the heuristic of Alfaki and Haugland (2013a). 

|#|P|Best discret|ization of P|PQ|Best discret|ization of PQ|
|---|---|---|---|---|---|---|
||% gap|% gap|MILP|% gap|% gap|MILP|
|`meyer4`|0.01 (6562)|2.38|_B_(FP)|Not|applicable||
|`meyer10`|26.02|68.76|_B_(FP)|Not|applicable||
|`meyer15`|36.52|51.68|_B_(FP)|Not|applicable||
|`Inst1`|969.20<sup>_†_</sup>|9.68|_B_(FP)|969.20<sup>_†_</sup>|9.68|_B_(FPQ)|
|`Inst2`|1242.26<sup>_†_</sup>|0.17|_B_(FP)|1242.26<sup>_†_</sup>|3.14|_B_(RPQ7)|
|`Inst3`|0.01 (7585)|0.01 (35)|_B_(FP)|9.33|0.01 (110)|_B_(FPQ)|
|`Inst4`|0.01 (21594)|0.01 (149)|_B_(FP)|0.76|0.01 (817)|_B_(FPQ)|
|`Inst5`|462.58<sup>_†_</sup>|13.98|_B_(FP)|462.58<sup>_†_</sup>|_−_|_−_|
|`Inst6`|391.14<sup>_†_</sup><br>|_−_|_−_|391.14<sup>_†_</sup><br>|_−_|_−_|
|`Inst7`|382.82<sup>_†_</sup>|_−_|_−_|382.82<sup>_†_</sup>|_−_|_−_|



**Table 5** Discretizations for generalized pooling problems. % gap of best feasible solution and corresponding MILP model for each instance.

<!-- page 29 -->

Gupte et al. 

28 



<!-- Start of picture text -->
1<br>0.8<br>0.6<br>0.4<br>Flow n = 1 n = 2<br>n = 4 n = 7 n = 15<br>0.2<br>n = 31 BARON SNOPT<br>Alfaki-Haugland<br>0<br>0 0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1<br><!-- End of picture text -->

**Fig. 3** Performance profiles of the best feasible solutions for the standard instances. Only most significant discretization models shown; values of _n_ denote discretization level for RPQ _n_ . 

heuristic. Hence the first nontrivial solution was found by `CPLEX` normally within a few seconds. For each discretization, Table 6 presents the geometric average of the % gap _ωM_ ( _I_ ) for the best solution versus the geometric average of the CPU time at which `CPLEX` found this best solution. A good discretization model will be one that produces solutions with smallest % gap in shortest amount of time. First observe that the solutions from the discretization of P formulations are 

|Discretization|Time (sec.)|Gap (%)|Discretization|Time|(sec.)|Gap (%)|
|---|---|---|---|---|---|---|
|_B_(FPQ)|511|3.29|_B_(FP)||7.27|57.23|
|_U_(RPQ1)|161|4.37|_U_(SP1)||0.51|69.54|
|_U_(RPQ2)|902|4.30|_U_(SP2)||0.83|69.54|
|_U_(RPQ4)|965|5.57|_U_(SP4)||1.19|69.54|
|_B_(RPQ7)|1462|3.42|_B_(SP7)||1.02|69.54|
|_B_(RPQ15)|1202|4.83|_B_(SP15)||2.53|68.00|
|_B_(RPQ31)|1411|4.26|_B_(SP31)||1.25|69.54|



**Table 6** Geometric averages for optimality gap of best solution and time at which the solution was found. 

found very quickly but `CPLEX` is unable to improve upon them and hence the MILP solutions for P are extremely poor in quality, as was mentioned before. For PQ, _U_ (RPQ1) provides good solutions very quickly. Since _U_ (RPQ1) discretizes each _qil ∈{_ 0 _,_ 1 _}_ , the short time required for finding these solutions is perhaps to be expected. However, it is surprising that such a naive discretization gives fairly good solutions on random instances. The next best MILP in terms of finding solutions quickly is _B_ (FPQ) and this model also produces the best quality solutions on average (albeit _B_ (RPQ7) is a close second). 

Finally, we remark that an alternate discretization strategy, which does not depend on explicitly discretizing the variables in the pooling problem, was analytically studied by Dey and Gupte (2015) recently and these MILP approximations produced very good feasible solutions on the 70 standard test instances. Our discretization approaches improve the previous best known upper bounds (Dey and Gupte, 2015, Appendix D) on 6 out of these 70 instances, as noted in Table 7.

<!-- page 30 -->

Relaxations and discretizations for the pooling problem 

29 

|#|Lower Bound||Upper Bound||
|---|---|---|---|---|
||`BARON`|Previous Best|New|Discretization|
|`stdA3`|-39681.80|-39301.98|-39429.60|_B_(FPQ)|
|`stdA8`|-30666.87|-30569.03|-30604.28|_B_(FPQ)<br>|
|`randstd27`|-56406.56|-55213.20|-55490.76|_B_(FPQ)<br>|
|`randstd30`|-81110.45|-78505.72|-80472.19|_B_(RPQ31)<br>|
|`randstd34`|-90621.44|-88506.19|-89178.30|_B_(FPQ)|
|`randstd51`|-137423.00|-126741.65|-128894.46|_U_(RPQ1)|



**Table 7** Improved upper bounds. Previous best values can be found in (Dey and Gupte, 2015). 

#### **6 Conclusions** 

In this work, we first described the pooling problem, presented alternate formulations for it along with their properties, proposed new polyhedral relaxations and analyzed the strengths of these relaxations. We discussed different integer programming-based discretization methods to obtain inner approximations and presented some valid inequalities for the MILPs. These ideas were computationally tested on random instances. On the lower bounding side, the Lagrangian relaxations seem to be more promising than the RLT relaxations; however there still remains the significant hurdle of obtaining tractable polyhedral formulations or separation algorithms for the former. Many of our discretization models were able to find good quality feasible solutions in a relatively short amount of time. One can possibly further improve the performance of these discretizations by fine tuning the heuristics in a MILP solver or by using dynamic discretization strategies. Our experiments suggest that discretization seems to be a promising approach especially for large-scale standard or generalized pooling problems. 

**Acknowledgements** We thank one referee whose elaborate comments helped us significantly improve the readibility of this paper. Megan Ryan, a graduate student at Clemson University, assisted the first author with the computational experiments in _§_ 5.1. 

#### **References** 

- Adhya, N., Tawarmalani, M., Sahinidis, N.: A Lagrangian approach to the pooling problem. Industrial and Engineering Chemistry Research **38** (5), 1956–1972 (1999) 

- Al-Khayyal, F., Falk, J.: Jointly constrained biconvex programming. Mathematics of Operations Research **8** (2), 273–286 (1983) 

- Alfaki, M., Haugland, D.: A cost minimization heuristic for the pooling problem. Annals of Operations Research **222** (1), 73–87 (2013a) 

- Alfaki, M., Haugland, D.: A multi-commodity flow formulation for the generalized pooling problem. Journal of Global Optimization **56** (3), 917–937 (2013b) 

- Alfaki, M., Haugland, D.: Strong formulations for the pooling problem. Journal of Global Optimization **56** (3), 897–916 (2013c) 

- Almutairi, H., Elhedhli, S.: A new Lagrangean approach to the pooling problem. Journal of Global Optimization **45** (2), 237–257 (2009) 

- Audet, C., Brimberg, J., Hansen, P., Le Digabel, S., Mladenovi´c, N.: Pooling problem: Alternate formulations and solution methods. Management Science **50** (6), 761–776 (2004) 

- Audet, C., Hansen, P., Jaumard, B., Savard, G.: A symmetrical linear maxmin approach to disjoint bilinear programming. Mathematical Programming **85** (3), 573–592 (1999) 

- Baker, T., Lasdon, L.: Successive linear programming at Exxon. Management Science **31** (3), 264–274 (1985) 

- Bao, X., Sahinidis, N., Tawarmalani, M.: Multiterm polyhedral relaxations for nonconvex, quadratically constrained quadratic programs. Optimization Methods and Software, 24 **4** (5), 485–504 (2009) 

- Bao, X., Sahinidis, N., Tawarmalani, M.: Semidefinite relaxations for quadratically constrained quadratic programming: A review and comparisons. Mathematical Programming **129** (1), 129– 157 (2011)

<!-- page 31 -->

Gupte et al. 

30 

- Belotti, P., Kirches, C., Leyffer, S., Linderoth, J., Luedtke, J., Mahajan, A.: Mixed-integer nonlinear optimization. Acta Numerica **22** , 1–131 (2013). DOI 10.1017/S0962492913000032 

- Ben-Tal, A., Eiger, G., Gershovitz, V.: Global minimization by reducing the duality gap. Mathematical Programming **63** (1), 193–212 (1994) 

- Biegler, L., Grossmann, I., Westerberg, A.: Systematic methods for chemical process design. International Series in the Physical and Chemical Engineering Sciences. Prentice Hall (1997) 

- Bley, A., Boland, N., Froyland, G., Zuckerberg, M.: Solving mixed integer nonlinear programming problems for mine production planning with stockpiling (2012). Preprint at `http://www. optimization-online.org/DB_HTML/2012/11/3674.html` 

- Bodington, C., Baker, T.: A history of mathematical programming in the petroleum industry. Interfaces **20** (4), 117–127 (1990) 

- Boland, N., Kalinowski, T., Rigterink, F.: New multi-commodity flow formulations for the pooling problem (2015). Preprint at `http://www.optimization-online.org/DB_HTML/2015/06/ 4959.html` 

- Burer, S., Letchford, A.N.: Non-convex mixed-integer nonlinear programming: a survey. Surveys in Operations Research and Management Science **17** (2), 97–106 (2012) 

- Burer, S., Saxena, A.: The MILP road to MIQCP. In: Lee, J., Leyffer, S. (eds.) Mixed Integer Nonlinear Programming, _IMA Volumes in Mathematics and its Applications_ , vol. 154, pp. 373–405. Springer (2012) 

- Crama, Y.: Concave extensions for nonlinear 0–1 maximization problems. Mathematical Programming **61** (1-3), 53–60 (1993) 

- D’Ambrosio, C., Linderoth, J., Luedtke, J.: Valid inequalities for the pooling problem with binary variables. In: G¨unl¨uk, O., Woeginger, G. (eds.) Integer Programming and Combinatorial Optimization, _Lecture Notes in Computer Science_ , vol. 6655, pp. 117–129. Springer (2011) 

- Dey, S., Gupte, A.: Analysis of MILP techniques for the pooling problem. Operations Research **63** (2), 412–427 (2015) 

- Floudas, C., Aggarwal, A.: A decomposition strategy for global optimum search in the pooling problem. ORSA Journal on Computing **2** (3), 225–235 (1990) 

- Foulds, L., Haugland, D., J¨ornsten, K.: A bilinear approach to the pooling problem. Optimization **24** (1), 165–180 (1992) 

- Frimannslund, L., El Ghami, M., Alfaki, M., Haugland, D.: Solving the pooling problem with LMI relaxations. In: TOGO10 – GLOBAL OPTIMIZATION WORKSHOP, pp. 51–54 (2010) 

- Frimannslund, L., Gundersen, G., Haugland, D.: Sensitivity analysis applied to the pooling problem. Tech. Rep. 380, University of Bergen (2008) 

- Furman, K., Androulakis, I.: A novel MINLP-based representation of the original complex model for predicting gasoline emissions. Computers & Chemical Engineering **32** (12), 2857–2876 (2008) 

- Gounaris, C., Misener, R., Floudas, C.: Computational comparison of piecewise-linear relaxations for pooling problems. Industrial & Engineering Chemistry Research **48** (12), 5742–5766 (2009) 

- Greenberg, H.: Analyzing the pooling problem. ORSA Journal on Computing **7** (2), 205–217 (1995) 

- G¨unl¨uk, O., Lee, J., Leung, J.: A polytope for a product of real linear functions in 0/1 variables. In: Lee, J., Leyffer, S. (eds.) Mixed Integer Nonlinear Programming, _IMA Volumes in Mathematics and its Applications_ , vol. 154, pp. 513–529. Springer (2012) 

- Gupte, A.: Mixed integer bilinear programming with applications to the pooling problem. Ph.D. thesis, Georgia Institute of Technology, Atlanta, GA (2012). URL `https://smartech.gatech. edu/handle/1853/45761` 

- Gupte, A.: Bilinear programming with simplicial constraints (2016a). URL `http://people. clemson.edu/~agupte/BilinSimpl.pdf` . Working paper 

- Gupte, A.: Convex hulls of superincreasing knapsacks and lexicographic orderings. Discrete Applied Mathematics **201** , 150–163 (2016b) 

- Gupte, A., Ahmed, S., Cheon, M., Dey, S.: Solving mixed integer bilinear problems using MILP formulations. SIAM Journal on Optimization **23** (2), 721–744 (2013) 

- Hasan, M., Karimi, I.: Piecewise linear relaxation of bilinear programs using bivariate partitioning. AIChE Journal **56** (7), 1880–1893 (2010) 

- Haugland, D.: The computational complexity of the pooling problem. Journal of Global Optimization pp. 1–17 (2015). DOI 10.1007/s10898-015-0335-y

<!-- page 32 -->

Relaxations and discretizations for the pooling problem 

31 

Haverly, C.: Studies of the behavior of recursion for the pooling problem. ACM SIGMAP Bulletin **25** , 19–28 (1978) 

- Kallrath, J.: Solving planning and design problems in the process industry using mixed integer and global optimization. Annals of Operations Research **140** (1), 339–373 (2005) 

- Karuppiah, R., Furman, K., Grossmann, I.: Global optimization for scheduling refinery crude oil operations. Computers & Chemical Engineering **32** (11), 2745–2766 (2008) 

- Karuppiah, R., Grossmann, I.: Global optimization for the synthesis of integrated water systems in chemical processes. Computers and Chemical Engineering **30** (4), 650–673 (2006) 

- Kim, S., Kojima, M.: Second order cone programming relaxation of nonconvex quadratic optimization problems. Optimization Methods and Software **15** (3-4), 201–224 (2001) 

- Kolodziej, S.P., Grossmann, I.E., Furman, K.C., Sawaya, N.W.: A discretization-based approach for the optimization of the multiperiod blend scheduling problem. Computers & Chemical Engineering **53** , 122–142 (2013) 

- Lee, S., Grossmann, I.: Global optimization of nonlinear generalized disjunctive programming with bilinear equality constraints: applications to process networks. Computers & chemical engineering **27** (11), 1557–1575 (2003) 

- Li, X., Armagan, E., Tomasgard, A., Barton, P.I.: Stochastic pooling problem for natural gas production network design and operation under uncertainty. AIChE Journal **57** (8), 2120–2135 (2011) 

- Li, X., Tomasgard, A., Barton, P.I.: Decomposition strategy for the stochastic pooling problem. Journal of Global Optimization **54** (4), 765–790 (2012) 

- Liberti, L., Pantelides, C.: An exact reformulation algorithm for large nonconvex NLPs involving bilinear terms. Journal of Global Optimization **36** (2), 161–189 (2006) 

- Luedtke, J., Namazifar, M., Linderoth, J.: Some results on the strength of relaxations of multilinear functions. Mathematical Programming **136** (2), 325–351 (2012) 

- Marcotte, O.: The cutting stock problem and integer rounding. Mathematical Programming **33** (1), 82–92 (1985) 

- McCormick, G.: Computability of global solutions to factorable nonconvex programs: Part I. convex underestimating problems. Mathematical Programming **10** (1), 147–175 (1976) 

- Meyer, C., Floudas, C.: Global optimization of a combinatorially complex generalized pooling problem. AIChE journal **52** (3), 1027–1037 (2006) 

- Misener, R., Floudas, C.: Advances for the pooling problem: Modeling, global optimization, and computational studies. Appl. Comput. Math **8** (1), 3–22 (2009) 

- Misener, R., Floudas, C.: Global optimization of large-scale generalized pooling problems: Quadratically constrained MINLP models. Industrial & Engineering Chemistry Research **49** (11), 5424–5438 (2010) 

- Misener, R., Gounaris, C., Floudas, C.: Mathematical modeling and global optimization of largescale extended pooling problems with the (EPA) complex emissions constraints. Computers & Chemical Engineering **34** (9), 1432–1456 (2010) 

- Misener, R., Smadbeck, J.B., Floudas, C.A.: Dynamically generated cutting planes for mixedinteger quadratically constrained quadratic programs and their incorporation into GloMIQO 2. Optimization Methods and Software **30** (1), 215–249 (2015) 

- Misener, R., Thompson, J., Floudas, C.: APOGEE: Global optimization of standard, generalized, and extended pooling problems via linear and logarithmic partitioning schemes. Computers & Chemical Engineering **35** , 876–892 (2011) 

- Nemhauser, G., Wolsey, L.: Integer and combinatorial optimization, _Discrete Mathematics and Optimization_ , vol. 18. Wiley-Interscience (1988) 

- Nishi, T.: A semidefinite programming relaxation approach for the pooling problem. Master’s thesis, Department of Applied Mathematics and Physics, Kyoto University (2010). URL `http: //www-optima.amp.i.kyoto-u.ac.jp/result/masterdoc/21nishi.pdf` 

- Pham, V., Laird, C., El-Halwagi, M.: Convex hull discretization approach to the global optimization of pooling problems. Industrial and Engineering Chemistry Research **48** (4), 1973–1979 (2009) 

- Quesada, I., Grossmann, I.: Global optimization of bilinear process networks with multicomponent flows. Computers and Chemical Engineering **19** (12), 1219–1242 (1995) 

- Realff, M., Ahmed, S., Inacio, H., Norwood, K.: Heuristics and upper bounds for a pooling problem with cubic constraints. In: Foundations of Computer-Aided Process Operations. Savannah, GA (2012). URL `http://focapo.cheme.cmu.edu/2012/proceedings/data/papers/`

<!-- page 33 -->

Gupte et al. 

32 

```
056.pdf
```

- Rikun, A.: A convex envelope formula for multilinear functions. Journal of Global Optimization **10** (4), 425–437 (1997) 

- Ruiz, J., Grossmann, I.: Exploiting vector space properties to strengthen the relaxation of bilinear programs arising in the global optimization of process networks. Optimization Letters **5** (1), 1–11 (2011) 

- Ruiz, M., Briant, O., Clochard, J., Penz, B.: Large-scale standard pooling problems with constrained pools and fixed demands. Journal of Global Optimization **56** (3), 939–956 (2013) 

- Sherali, H., Adams, W.: A reformulation-linearization technique for solving discrete and continuous nonconvex problems, _Nonconvex Optimization and its Applications_ , vol. 31. Kluwer Academic Publishers (1998) 

- Sherali, H.D.: Convex envelopes of multilinear functions over a unit hypercube and over special discrete sets. Acta mathematica vietnamica **22** (1), 245–270 (1997) 

- Smith, E.M., Pantelides, C.C.: A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex minlps. Computers & Chemical Engineering **23** (4), 457–478 (1999) 

- Tardella, F.: Existence and sum decomposition of vertex polyhedral convex envelopes. Optimization Letters **2** (3), 363–375 (2008) 

- Tawarmalani, M., Sahinidis, N.: Convexification and global optimization in continuous and mixed-integer nonlinear programming: theory, algorithms, software, and applications. Kluwer Academic Publishers (2002) 

- Vielma, J., Nemhauser, G.: Modeling disjunctive constraints with a logarithmic number of binary variables and constraints. Mathematical Programming **128** , 49–72 (2011) 

- Visweswaran, V.: MINLP: Applications in blending and pooling problems. In: Floudas, C., Pardalos, P. (eds.) Encyclopedia of Optimization, pp. 2114–2121. Springer (2009)
