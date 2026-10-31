<!-- page 1 -->

## Konrad-Zuse-Zentrum f¨ur Informationstechnik Berlin 





<!-- Start of picture text -->
Takustraße 7<br>D-14195 Berlin-Dahlem<br>Germany<br><!-- End of picture text -->

AMBROS M. GLEIXNER AND STEFAN WELTGE 

# **Learning and Propagating Lagrangian Variable Bounds for Mixed-Integer Nonlinear Programming** 

This paper is to appear in the Proceedings of the 10th International Conference on Integration of Artificial Intelligence and Operations Research Techniques in Constraint Programming (CPAIOR 2013) held May 18–22, 2013, in Yorktown Heights, NY, USA. The final publication is available at `http://www.springerlink.com/` . 

ZIB-Report 13-04 (January 2013)

<!-- page 2 -->

Herausgegeben vom Konrad-Zuse-Zentrum f¨ur Informationstechnik Berlin Takustraße 7 D-14195 Berlin-Dahlem 

Telefon: 030-84185-0 Telefax: 030-84185-125 

e-mail: `bibliothek@zib.de` URL: `http://www.zib.de` 

ZIB-Report (Print) ISSN 1438-0064 ZIB-Report (Internet) ISSN 2192-7782

<!-- page 3 -->

### **Learning and Propagating Lagrangian Variable Bounds for Mixed-Integer Nonlinear Programming**<sup>_∗_</sup> 

Ambros M. Gleixner<sup>_†_</sup> and Stefan Weltge<sup>_‡_</sup> 

January 2013 

##### **Abstract** 

Optimization-based bound tightening (OBBT) is a domain reduction technique commonly used in nonconvex mixed-integer nonlinear programming that solves a sequence of auxiliary linear programs. Each variable is minimized and maximized to obtain the tightest bounds valid for a global linear relaxation. This paper shows how the dual solutions of the auxiliary linear programs can be used to learn what we call _Lagrangian variable bound constraints_ . These are linear inequalities that explain OBBT’s domain reductions in terms of the bounds on other variables and the objective value of the incumbent solution. Within a spatial branch-and-bound algorithm, they can be learnt a priori (during OBBT at the root node) and propagated within the search tree at very low computational cost. Experiments with an implementation inside the MINLP solver SCIP show that this reduces the number of branch-andbound nodes and speeds up solution times. 

#### **1 Introduction** 

Mixed-integer nonlinear programming studies the large class of mathematical programs specified by a nonlinear objective function, nonlinear constraints, and integrality requirements on some of the variables. It comprises the special cases of mixed-integer linear programming and nonlinear programming and provides a flexible modelling tool for a wide range of academic and industrial applications. For a detailed discussion, see, e.g., [20]. 

> _∗_ This article is to appear in the Proceedings of the 10th International Conference on Integration of Artificial Intelligence and Operations Research Techniques in Constraint Programming (CPAIOR 2013) held May 18–22, 2013, in Yorktown Heights, NY, USA. 

> _†_ Zuse Institute Berlin, Takustr. 7, 14195 Berlin, Germany, `gleixner@zib.de` . 

> _‡_ Otto-von-Guericke-Universit¨at Magdeburg, Universit¨atsplatz 2, 39106 Magdeburg, Germany, `weltge@ovgu.de` . 

1

<!-- page 4 -->

We consider _mixed-integer nonlinear programs_ (MINLPs) of the form 



where _X ⊆_ R<sup>_n_</sup> , _ℓ_ and _u_ are the vectors of lower bounds _ℓj ∈_ R _∪{−∞}_ and upper bounds _uj ∈_ R _∪{_ + _∞}_ , and _I ⊆{_ 1 _, . . . , n}_ is the index set of integer variables. Without loss of generality, we assume a linear objective, since for a nonlinear objective function _f_ ( _x_ ), we can append the constraint _f_ ( _x_ ) ⩽ _x_ 0 and minimize _x_ 0. The feasible region _X_ is specified by a list of linear and nonlinear constraints _gi_ ( _x_ ) ⩽ 0, where the _gi_ (and hence _X_ ) may be nonconvex. 

Many complete algorithms for solving nonconvex MINLPs to ( _ε_ -)global optimality rely on spatial branch-and-bound combined with a convex relaxation. Domain reduction procedures have become a crucial element of state-of-the-art MINLP solvers because they not only reduce the size of the search space (as in mixed-integer or constraint programming), but specifically because smaller domains allow for tighter convex relaxations of the nonconvex constraints. 

This paper is concerned with a specific domain reduction technique often referred to as _optimization-based bound tightening_ (OBBT). Given a linear relaxation _R ⊇X_ , OBBT computes the tightest bounds valid for all relaxation solutions by in turn minimizing and maximizing each variable over _R_ , 



Its first appearance in the literature we are aware of is an application to heat exchanger networks by Quesada and Grossmann [17] from 1993. Subsequently, it became a component of generic global optimization algorithms, see, e.g., [18, 14, 19]. 

An optimization algorithm may exclude suboptimal parts of the feasible region as long as at least one optimal solution remains. In OBBT, this can be exploited by adding an _objective cutoff_ constraint _c_<sup>T</sup> _x_ ⩽ _z_ to _R_ , where _z_ = _c_<sup>T</sup> _x_ ˆ is the objective value of the current incumbent solution _x_ ˆ. Zamora and Grossmann [24] have used this idea in a “branch-and-contract” algorithm, which employs OBBT aggressively at every node of the search tree. 

Examples of MINLP solvers implementing OBBT are _α_ BB [2, 3], Couenne [4, 10], GloMIQO [15, 12], LaGO [16, 11], and SCIP [1, 22, 25]. Since applying a full round of OBBT amounts to solving 2 _n_ linear programs—an expensive algorithm compared to the average amount of work performed at a branch-and-bound node—it is typically applied at the root node and within the search tree only with limited frequency or based on its success rate. For a recent theoretical study of an iterated version of OBBT see the paper by Caprara and Locatelli [7]. 

**Contribution.** Our paper presents a new idea for how to benefit from the potentially expensive solution of (2) beyond simply obtaining tighter bounds on variable _xk_ . To this end, we observe that the proof of optimality given by a dual solution of (2) can be used to learn globally valid inequalities whose propagation gives a local approximation of OBBT. These inequalities, which 

2

<!-- page 5 -->

we call _Lagrangian variable bound constraints_ , are redundant since they are obtained merely as an aggregation of the rows of the relaxation _R_ . Nevertheless, we demonstrate that propagating them during the tree search helps to speed up the solution process significantly. 

In the remainder of the paper, Sec. 2 explains the derivation and propagation of Lagrangian variable bounds in detail. Section 3 presents computational results analyzing their effect on instances from MINLPLib and summarizes our findings. 

#### **2 Lagrangian variable bounds** 

Besides valid bounds for variable _xk_ , solving (2) yields dual multipliers for the constraints of _R_ that prove that for no _x ∈R_ —and by that for no feasible solution of (1)—variable _xk_ can lie outside these bounds. The following lemma uses basic LP duality to motivate our approach. For clarity, we restrict the presentation to upper bounds. 

**Lemma 1.** _Let R_ = _{x ∈_ R<sup>_n_</sup> : _a_<sup>T</sup> _i_<sup>_x_⩽</sup><sup>_bi,i_=1</sup><sup>_, . . . , m}⊇Xbegiven,_</sup> _where ai ∈_ R<sup>_n_</sup> _and b ∈_ R<sup>_m_</sup> _. Let x_<sup>_∗_</sup> _be an optimal solution of_ 



_with z ∈_ R _∪{∞} an upper bound on the optimal objective value of_ (1) _. Further, let λ_ 1 _, . . . , λm, µ_ ⩾ 0 _be feasible dual multipliers with reduced costs_ 



_Then_ 



_is a valid upper bound for xk. If λ_ 1 _, . . . , λm, µ are optimal multipliers then U_ ( _ℓ, u, z_ ) = _x_<sup>_∗_</sup> _k_<sup>_,otherwiseU_(</sup><sup>_ℓ, u, z_)</sup><sup>_> x∗_</sup> _k_<sup>_._</sup> _Proof._ Multiplying the rows of (3) with their dual values and aggregating them gives the valid inequality (<sup>�</sup> _i_<sup>_λiai_+</sup><sup>_µc_)T</sup><sup>_x_⩽</sup><sup>_λ_T</sup><sup>_b_+</sup><sup>_µz_.Using (4), this becomes</sup> 



which for _x ∈_ [ _ℓ, u_ ] is at most _U_ ( _ℓ, u, z_ ). Optimal multipliers are complementary slack with _x_<sup>_∗_</sup> , yielding the relation of _U_ ( _ℓ, u, z_ ) and the OBBT bound _x_<sup>_∗_</sup> _k_<sup>.</sup> 

We will refer to bounds of type (5) as well as their lower bound counterparts as _Lagrangian variable bounds_ (LVBs). Figure 1 provides an illustrative example, which shows that LVBs can be learnt even when OBBT fails to tighten the bound. 

3

<!-- page 6 -->

<!-- Start of picture text -->
y max  x y<br>2 2<br>R R<br>1 1<br>0 x 0 x<br>− 4 − 3 − 2 − 1 0 1 2 3 4 − 4 − 3 − 2 − 1 0 1 2 3 4<br>− 1 − 1<br>− 2 min  x − 2<br>y −x  ⩽0 y −x  ⩽0<br><!-- End of picture text -->

Figure 1: Example min _{y − x_ : _y_ = 0 _._ 1 _x_<sup>3</sup> _−_ 1 _._ 1 _x, x ∈_ [ _−_ 4 _,_ 4] _, y ∈_ [ _−_ 2 _,_ 2] _}_ . On the left, the shaded region over which OBBT is performed is defined by the relaxation _R_ and the dashed objective cutoff resulting from the zero solution. Minimizing _x_ gives a lower bound of _−_<sup><u>16</u></sup> 9<sup>and theLVB</sup><sup>_x_⩾</sup><sup>_−_</sup><sup><u>10</u></sup> 9<sup>_z −_</sup><sup><u>16</u></sup> 9<sup>.Maximizing</sup><sup>_x_does not tighten its</sup> upper bound, still the LVB _x_ ⩽<sup><u>10</u></sup> 37<sup>_y_+</sup><sup><u>128</u></sup> 37<sup>can be learnt.In this two variable example,</sup> this is only the rightmost facet of _R_ , but in higher dimensions it may be nontrivial. On the right is the resulting, tighter relaxation. 

_Remark_ 1 _._ If _µ_ is nonzero then _U_ ( _ℓ, u, z_ ) depends on the primal bound; if some _rj_ , _j̸_ = _k_ , is nonzero, it depends on _xj_ . Hence, whenever an improving solution is found or [ _ℓj, uj_ ] is reduced, the LVB may tighten the bounds of _xk_ further. 

Additionally, in stark contrast to OBBT, LVBs can be propagated very efficiently. This motivates the application of LVBs within a spatial branch-andbound algorithm for nonconvex MINLP in the following scheme. 

1. Learn LVB constraints while performing OBBT once during the root node. 

2. Propagate them locally at the nodes of the search tree whenever bounds appearing on the right-hand side are reduced by branching or propagation. 

3. Propagate them globally whenever an improving solution is found. 

Already in [21] it has been observed that any dual feasible solution encountered during the solution process may be used to construct a one-row relaxation of the LP at hand and that this inequality can be used to tighten the bounds of each variable involved. Applied unconditionally, however, this idea appears too expensive. In this paper, we suggest to specifically select the dual solutions from OBBT and propagate LVBs only towards the left-hand side variable. 

_Remark_ 2 _._ The main purpose of the LVB constraints (6) is to identify bounds already implied by the relaxation and, by making them explicit, allow for improving the relaxations of nonconvex nonlinear constraints. Note that, unlike MIP cutting planes, they are not designed to cut off the LP optimum. Since they are redundant inequalities, it is not beneficial to add them to the LP relaxation. 

4

<!-- page 7 -->

<!-- Start of picture text -->
0% 20% 40% 60% 80% 100%<br>27<br>23<br>20<br>18<br>14 14 11 14 11 11 13 12<br>3 5 5 6 4<br>0 0 0<br><!-- End of picture text -->

Figure 2: Rate of generated LVBs per OBBT LP as distributed over 211 instances from MINLPLib for which OBBT was applied at the root node. 

#### **3 Computational results** 

**Experimental setup.** The aim of our experiments was two-fold: first, to quantify how many _nontrivial LVBs_ can be generated during OBBT, i.e., LVBs with _µ̸_ = 0 or _rj̸_ = 0 for some _j̸_ = _k_ ; second, to evaluate the effect of propagating them during the solution process. Within the MINLP solver SCIP 3.0 [1, 5, 22, 25] we have implemented an OBBT scheme that minimizes and maximizes each variable once subject to the LP relaxation after the first separation loop. We consider only nonbinary variables that appear in nonlinear constraints. By slightly relaxing the bounds on the variable that is currently minimized or maximized, we increase the chance to generate nontrivial LVBs when the bound is not tightened by OBBT. The generated LVB constraints are stored and propagated efficiently in a suitable topological order whenever their right-hand side improves. 

As a test set, we used MINLPLib [6]. We excluded 18 instances which cannot be parsed or handled by SCIP 3.0.<sup>1</sup> Further 41 instances were linear after presolving or solved at the root node before OBBT was applied.<sup>2</sup> After removing `gear4` and `nvs22` , for which SCIP 3.0 returned a wrong solution value, we were left with 211 instances. The experiments were conducted on a cluster of 64bit Intel Xeon X5672 CPUs with 3.2 GHz, 12 MB cache, and 48 GB main memory. SCIP used CPLEX 12.4 [13] as LP solver, CppAD 20120101.3 [8], and Ipopt 3.10.2 [23, 9]. 

**Results.** First, we measured the percentage of OBBT LPs solved that lead to a nontrivial LVB. The histogram in Fig. 2 shows the distribution of this success rate over the test set. For all instances, LVBs were generated from at least 15% of the OBBT LPs. For 132 out of 211 instances, the rate was above 50%. 

Second, we compared SCIP with OBBT only and SCIP with OBBT and LVB propagation in a performance run with a time limit of one hour. To reduce distorting side effects from heuristic components of the tree search we 

> 1 `blendgap` , `deb` _{_ `6,7,8,9,10` _}_ , `dosemin` _{_ `2,3` _}_ `d` , `prob10` , `var` ~~`c`~~ `on` _{_ `5,10` _}_ , `water` _{_ `3, ful2,s,sbp,sym1,sym2` _}_ , and `windfac` . 

> 2 `ex` _{_ `1221,1222,1223a,1225` _}_ , `feedtray2` , `gbd` , `hmittelman` , `lop97ic` , `lop97icx` , `mbtd` , `nvs` _{_ `03,07,10` _}_ , `pb*` , `prob` _{_ `02,03` _}_ , `qap` , `qapw` , `st` ~~`e`~~ _{_ `13,15,27` _}_ , `st` ~~`m`~~ `iqp` _{_ `1,2,3,4,5` _}_ , `st` ~~`t`~~ `est` _{_ `1,2,3,4,5,6,8` _}_ , and `tln2` . 

5

<!-- page 8 -->

deactivated primal heuristics in the tree, turned off conflict analysis, and used a simple first index branching rule with depth first node selection. 

In this setting, two more instances could be solved with LVB propagation, while one instance solved before then hit the time limit of one hour. On 94 instances both solvers timed out; 109 instances were solved by both. Disregarding ten easy instances that were solved at the root by both variants, on the remaining 99 instances LVB propagation reduced the shifted geometric mean<sup>3</sup> of the number of branch-and-bound nodes by 14% and the solving time by 7%. Detailed results are shown in Tab. 1. 

For validation, we performed a control experiment using SCIP’s default parameters as base setting. Here, for the instances solved by both solvers the number of nodes was reduced by 12% and the total solving time by 6%. Note that for a single propagation algorithm the achieved savings are substantial, in particular when considering its low computational overhead. Except for two easy instances, LVB propagation never took more than 2% of the total running time. 

The fact that the solving time was reduced by less than the tree size is mostly explained by the longer processing time of the root. This general phenomenon is intensified by our experimental setup, since we applied a full round of OBBT without controlling the effort spent, e.g., by limiting LP iterations. 

**Conclusion.** In this paper, we have introduced the notion of Lagrangian variable bound constraints, which are linear inequalities that can be learnt during OBBT and exploited during a spatial branch-and-bound algorithm. They can be propagated efficiently and give an approximation of reapplying OBBT where it may be overly expensive. Our experiments showed that on affected instances from MINLPLib this reduces the average number of branch-and-bound nodes by more than 10% and speeds up the solution process. 

Future research should investigate whether LVB success correlates, for instance, with the tightness of the generating OBBT LP and how LVB propagation behaves in combination with a more sophisticated OBBT implementation. 

**Acknowledgments.** The authors want to thank Timo Berthold, Pietro Belotti, and Domenico Salvagnin for the fruitful discussions and valuable comments on this paper. 

> 3The shifted geometric mean of values _x_ 1 _, . . . , xn_ ⩾ 0 with shift _s >_ 0 is defined as �� _i_<sup>(</sup><sup>_xi_+</sup><sup>_s_)</sup> �1 _/n − s_ . We use a shift of five seconds and 100 nodes, respectively. This reduces the bias from outliers with large values as well as from very easy instances. 

6

<!-- page 9 -->

Table 1: SCIP with OBBT only vs. SCIP with OBBT and LVB propagation. Columns “diff” state the relative difference in percent. The time for LVB propagation in column “LVB time” is included in the solving time. 

|||nodes|||solvin|g time||
|---|---|---|---|---|---|---|---|
|instance|LVB off|LVB on|diff [%]|LVB off|LVB on|LVB time|diff [%]|
|alan|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|csched1|98380|19565|_−_80_._1|24_._40|4.84|0.05|_−_80_._2|
|du-opt|1349|1349|0_._0|1_._86|1.69|0.00|_−_9_._1|
|du-opt5|141|141|0_._0|0_._49|0.49|0.01|0_._0|
|elf|843|843|0_._0|0_._62|0.63|0.01|+1_._6|
|eniplac|839|761|_−_9_._3|1_._25|1.18|0.01|_−_5_._6|
|enpro48|133|133|0_._0|0_._79|0.99|0.00|+25_._3|
|enpro48pb|127|115|_−_9_._4|0_._86|0.79|0.00|_−_8_._1|
|enpro56|383|4831|+1161_._4|1_._29|2.45|0.00|+89_._9|
|enpro56pb|360|360|0_._0|1_._21|1.22|0.00|+0_._8|
|ex1223|5|5|0_._0|0_._10|0.10|0.00|0_._0|
|ex1223b|5|5|0_._0|0_._10|0.10|0.00|0_._0|
|ex1224|15|15|0_._0|0_._10|0.10|0.00|0_._0|
|ex1226|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|ex1243|252|238|_−_5_._6|0_._83|0.93|0.01|+12_._0|
|ex1244|50141|442|_−_99_._1|37_._31|1.20|0.00|_−_96_._8|
|ex1252a|286870|1742660|+507_._5|532_._45|2027.65|4.65|+280_._8|
|ex1263|5464|3677|_−_32_._7|1_._53|1.22|0.01|_−_20_._3|
|ex1263a|223|149|_−_33_._2|0_._10|0.10|0.00|0_._0|
|ex1264|24736|24550|_−_0_._8|4_._63|4.63|0.07|0_._0|
|ex1264a|596|252|_−_57_._7|0_._18|0.10|0.00|_−_44_._4|
|ex1265|1121|3357|+199_._5|0_._56|1.07|0.01|+91_._1|
|ex1265a|238|69|_−_71_._0|0_._10|0.10|0.00|0_._0|
|ex1266|149|66|_−_55_._7|0_._26|0.25|0.00|_−_3_._8|
|ex1266a|11|11|0_._0|0_._10|0.10|0.00|0_._0|
|ex3|3|3|0_._0|0_._16|0.15|0.00|_−_6_._2|
|ex3pb|3|3|0_._0|0_._14|0.15|0.00|+7_._1|
|ex4|31|31|0_._0|0_._54|0.59|0.00|+9_._3|
|fac1|5|5|0_._0|0_._10|0.10|0.00|0_._0|
|fac3|19|19|0_._0|0_._32|0.32|0.00|0_._0|
|fo7|2339728|2334886|_−_0_._2|1102_._54|1098.52|9.51|_−_0_._4|
|fo7<br>2|717141|717303|0_._0|313_._64|314.38|2.10|+0_._2|
|fo7<br>ar2<br>~~1~~|488871|489807|+0_._2|179_._97|181.46|1.52|+0_._8|
|fo7<br>ar3<br>~~1~~|1074346|1072910|_−_0_._1|496_._14|500.05|3.57|+0_._8|
|fo7<br>ar4<br>~~1~~|2063037|1494929|_−_27_._5|866_._25|738.24|7.31|_−_14_._8|
|fo7<br>ar5<br>~~1~~|518897|518065|_−_0_._2|238_._83|238.33|1.18|_−_0_._2|
|fuel|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|gastrans|9|9|0_._0|0_._21|0.12|0.00|_−_42_._9|
|gear|1772|2125|+19_._9|0_._55|0.65|0.00|+18_._2|
|gear2|1717|1089|_−_36_._6|0_._68|0.47|0.00|_−_30_._9|
|gear3|1772|2125|+19_._9|0_._51|0.46|0.00|_−_9_._8|
|gkocis|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|m3|43|43|0_._0|0_._10|0.12|0.00|+20_._0|
|m6|119341|119331|_−_0_._0|40_._26|40.25|0.36|_−_0_._0|
|m7|1337679|1337511|_−_0_._0|486_._80|490.68|2.84|+0_._8|
|m7<br>~~a~~r25<br>~~1~~|8387|8141|_−_2_._9|3_._20|3.09|0.00|_−_3_._4|
|m7<br>~~a~~r2<br>1|21003|20541|_−_2_._2|6_._22|5.68|0.12|_−_8_._7|
|m7<br>~~a~~r3<br>1|98854|98031|_−_0_._8|40_._62|40.11|0.26|_−_1_._3|
|m7<br>~~a~~r4<br>1|163529|163459|_−_0_._0|58_._03|58.40|0.39|+0_._6|
|m7<br>~~a~~r5<br>1|387403|387425|0_._0|159_._25|161.40|0.77|+1_._4|
|meanvarx|7|7|0_._0|0_._13|0.13|0.00|0_._0|



_continued on next page_ 

7

<!-- page 10 -->

###### _continued from previous page_ 

|||nodes|||solvin|g time||
|---|---|---|---|---|---|---|---|
|instance|LVB off|LVB on|diff [%]|LVB off|LVB on|LVB time|diff [%]|
|meanvarxsc|7|7|0_._0|0_._14|0.14|0.00|0_._0|
|netmod<br>~~d~~ol1<br><br>|115879<br>|115733<br>|_−_0_._1<br>|2906_._79<br>|2912.69<br>|0.56<br>|+0_._2<br>|
|netmod<br>~~d~~ol2|583|583|0_._0|28_._46|28.40|0.01|_−_0_._2|
|netmod<br>~~k~~ar1|483|487|+0_._8|1_._77|1.82|0.00|+2_._8|
|netmod<br>~~k~~ar2|483|487|+0_._8|1_._65|1.65|0.00|0_._0|
|no7<br>~~a~~r25<br>~~1~~|1071694|1071018|_−_0_._1|564_._64|570.99|5.60|+1_._1|
|no7<br>~~a~~r3<br>~~1~~|2568064|2565390|_−_0_._1|1305_._33|1299.00|10.14|_−_0_._5|
|nvs01|38|40|+5_._3|0_._10|0.10|0.00|0_._0|
|nvs04|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|nvs06|21|21|0_._0|0_._10|0.11|0.00|+10_._0|
|nvs11|5|5|0_._0|0_._10|0.10|0.00|0_._0|
|nvs12|9|9|0_._0|0_._10|0.10|0.00|0_._0|
|nvs13|29|29|0_._0|0_._10|0.10|0.00|0_._0|
|nvs15|7|7|0_._0|0_._10|0.10|0.00|0_._0|
|nvs16|5|5|0_._0|0_._10|0.10|0.00|0_._0|
|nvs17|57|57|0_._0|0_._10|0.10|0.00|0_._0|
|nvs18|39|37|_−_5_._1|0_._10|0.10|0.00|0_._0|
|nvs19|105|107|+1_._9|0_._15|0.14|0.00|_−_6_._7|
|nvs20|514107|255511|_−_50_._3|165_._62|89.98|1.43|_−_45_._7|
|nvs21|37|37|0_._0|0_._10|0.10|0.00|0_._0|
|nvs23|185|183|_−_1_._1|0_._26|0.27|0.00|+3_._8|
|nvs24|367|367|0_._0|0_._46|0.47|0.00|+2_._2|
|ortez|172258|81|_−_100_._0|23_._67|0.52|0.00|_−_97_._8|
|pump|2079411|2117797|+1_._8|2461_._28|2397.94|6.04|_−_2_._6|
|ravem|141|141|0_._0|1_._02|1.09|0.00|+6_._9|
|ravempb|19|19|0_._0|0_._75|0.73|0.00|_−_2_._7|
|risk2b|15624|3672|_−_76_._5|3_._32|1.43|0.00|_−_56_._9|
|sep1|56485|45691|_−_19_._1|8_._55|7.53|0.14|_−_11_._9|
|spectra2|39|39|0_._0|0_._90|0.69|0.00|_−_23_._3|
|st<br>~~e~~14|5|5|0_._0|0_._10|0.10|0.00|0_._0|
|st<br>~~e~~29|15|15|0_._0|0_._10|0.10|0.00|0_._0|
|st<br>~~e~~31|863|863|0_._0|0_._84|0.90|0.01|+7_._1|
|st<br>~~e~~36|139|139|0_._0|0_._27|0.19|0.01|_−_29_._6|
|st<br>~~e~~38|3|3|0_._0|0_._12|0.12|0.00|0_._0|
|st<br>~~e~~40<br>|37<br>|35<br>|_−_5_._4<br>|0_._10<br>|0.10<br>|0.00<br>|0_._0<br>|
|st<br>~~t~~estgr1|31|29|_−_6_._5|0_._10|0.10|0.00|0_._0|
|st<br>~~t~~estgr3|19|5|_−_73_._7|0_._10|0.10|0.00|0_._0|
|synthes1|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|synthes2|3|3|0_._0|0_._10|0.10|0.00|0_._0|
|synthes3<br>|7|7|0_._0|0_._10|0.10|0.00|0_._0|
|tln4|636|628|_−_1_._3|0_._46|0.46|0.00|0_._0|
|tln5|10656|9333|_−_12_._4|5_._21|4.60|0.04|_−_11_._7|
|tln6|35889|35612|_−_0_._8|35_._25|35.28|0.11|+0_._1|
|tloss|11|11|0_._0|0_._10|0.10|0.00|0_._0|
|tls2|27|27|0_._0|0_._10|0.10|0.00|0_._0|
|tls4|2673344|2441601|_−_8_._7|1578_._22|1498.11|10.14|_−_5_._1|
|tltr|16|16|0_._0|0_._10|0.10|0.00|0_._0|
|util|507|265|_−_47_._7|0_._26|0.13|0.00|_−_50_._0|
|**shift. geo. mea**|**n**<br>1423|1222|_−_14_._1|8_._27|7.69|0.47|_−_7_._0|



8

<!-- page 11 -->

#### **References** 

- [1] Tobias Achterberg. _Constraint Integer Programming_ . PhD thesis, TU Berlin, 2007. `http://vs24.kobv.de/opus4-zib/frontdoor/index/ index/docId/1018` . 

- [2] Claire S. Adjiman, Ioannis P. Androulakis, and Christodoulos A. Floudas. A global optimization method, _α_ BB, for general twice-differentiable constrained NLPs—II. Implementation and computational results. _Computers & Chemical Engineering_ , 22(9):1159–1179, 1998. `doi:10.1016/ S0098-1354(98)00218-X` . 

- [3] Claire S. Adjiman, Ioannis P. Androulakis, and Christodoulos A. Floudas. Global optimization of mixed-integer nonlinear problems. _AIChE Journal_ , 46(9):1769–1797, 2000. `doi:10.1002/aic.690460908` . 

- [4] Pietro Belotti, Jon Lee, Leo Liberti, Francois Margot, and Andreas W¨achter. Branching and bounds tightening techniques for non-convex MINLP. _Optimization Methods & Software_ , 24:597–634, 2009. `doi: 10.1080/10556780903087124` . 

- [5] Timo Berthold, Stefan Heinz, and Stefan Vigerske. Extending a CIP framework to solve MIQCPs. In Jon Lee and Sven Leyffer, editors, _Mixed-integer nonlinear optimization_ , volume 154 of _The IMA volumes in Mathematics and its Applications_ , pages 427–444. Springer, 2012. `doi:10.1007/978-1-4614-1927-3_15` . 

- [6] M.R. Bussieck, A.S. Drud, and A. Meeraus. MINLPLib – a collection of test models for mixed-integer nonlinear programming. _INFORMS J. on Comput._ , 15(1):114–119, 2003. 

- [7] Alberto Caprara and Marco Locatelli. Global optimization problems and domain reduction strategies. _Mathematical Programming_ , 125:123–137, 2010. `doi:10.1007/s10107-008-0263-4` . 

- [8] COIN-OR. CppAD. A Package for Differentiation of C++ Algorithms. `http://www.coin-or.org/CppAD` . 

- [9] COIN-OR. Ipopt. Interior point optimizer. `http://www.coin-or.org/ Ipopt` . 

- [10] COIN-OR. Couenne. Convex Over and Under ENvelopes for Nonlinear Estimation. `http://www.coin-or.org/Couenne` . 

- [11] COIN-OR. LaGO. Lagrangian Global Optimizer. `http://www.coin-or. org/LaGO` . 

- [12] Computer-Aided Systems Laboratory, Princeton University. GloMIQO. Global Mixed-Integer Quadratic Optimizer. `http://helios.princeton. edu/GloMIQO` . 

9

<!-- page 12 -->

- [13] IBM. ILOG CPLEX Optimizer. `http://www-01.ibm.com/software/ integration/optimization/cplex-optimizer/` . 

- [14] Costas D. Maranas and Christodoulos A. Floudas. Global optimization in generalized geometric programming. _Computers & Chemical Engineering_ , 21(4):351–369, 1997. `doi:10.1016/S0098-1354(96)00282-7` . 

- [15] Ruth Misener and Christodoulos A. Floudas. GloMIQO: Global mixedinteger quadratic optimizer. _Journal of Global Optimization_ , pages 1–48, 2012. `doi:10.1007/s10898-012-9874-7` . 

- [16] Ivo Nowak and Stefan Vigerske. LaGO: a (heuristic) branch and cut algorithm for nonconvex MINLPs. _Central European Journal of Operations Research_ , 16(2):127–138, 2008. `doi:10.1007/s10100-007-0051-x` . 

- [17] Ignacio Quesada and Ignacio E. Grossmann. Global optimization algorithm for heat exchanger networks. _Industrial & Engineering Chemistry Research_ , 32(3):487–499, 1993. `doi:10.1021/ie00015a012` . 

- [18] Ignacio Quesada and Ignacio E. Grossmann. A global optimization algorithm for linear fractional and bilinear programs. _Journal of Global Optimization_ , 6:39–76, 1995. `doi:10.1007/BF01106605` . 

- [19] Edward M.B. Smith and Constantinos C. Pantelides. A symbolic reformulation/spatial branch-and-bound algorithm for the global optimisation of nonconvex MINLPs. _Computers & Chemical Engineering_ , 23:457–478, 1999. `doi:10.1016/S0098-1354(98)00286-5` . 

- [20] Mohit Tawarmalani and Nikolaos V. Sahinidis. _Convexification and Global Optimization in Continuous and Mixed-Integer Nonlinear Programming: Theory, Algorithms, Software, and Applications_ . Kluwer Academic Publishers, Dordrecht Boston London, 2002. 

- [21] Mohit Tawarmalani and Nikolaos V. Sahinidis. Global optimization of mixed-integer nonlinear programs: A theoretical and computational study. _Mathematical Programming_ , 99:563–591, 2004. `doi:10.1007/ s10107-003-0467-6` . 

- [22] Stefan Vigerske. _Decomposition in Multistage Stochastic Programming and a Constraint Integer Programming Approach to MINLP_ . PhD thesis, HU Berlin, 2012. 

- [23] Andreas W¨achter and Lorenz T. Biegler. On the implementation of a primal-dual interior point filter line search algorithm for large-scale nonlinear programming. _Math. Prog._ , 106(1):25–57, 2006. 

- [24] Juan M. Zamora and Ignacio E. Grossmann. A branch and contract algorithm for problems with concave univariate, bilinear and linear fractional terms. _Journal of Global Optimization_ , 14:217–249, 1999. `doi:10.1023/A: 1008312714792` . 

10

<!-- page 13 -->

- [25] Zuse Institute Berlin, Department of Optimization. SCIP. Solving Constraint Integer Programs. `http://scip.zib.de` . 

11
