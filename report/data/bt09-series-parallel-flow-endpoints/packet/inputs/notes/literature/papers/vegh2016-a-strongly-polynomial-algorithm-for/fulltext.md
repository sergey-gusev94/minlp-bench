<!-- page 1 -->

# A Strongly Polynomial Algorithm for a Class of Minimum-Cost Flow Problems with Separable Convex Objectives 

L´aszl´o A. V´egh<sup>∗</sup> 

May 24, 2018 

##### Abstract 

A well-studied nonlinear extension of the minimum-cost flow problem is to minimize the objective<sup>�</sup> ij∈E<sup>Cij(fij)overfeasibleflowsf,whereoneveryarcijofthenetwork,Cijisa</sup> convex function. We give a strongly polynomial algorithm for the case when all Cij ’s are convex quadratic functions, settling an open problem raised e.g. by Hochbaum [16]. We also give strongly polynomial algorithms for computing market equilibria in Fisher markets with linear utilities and with spending constraint utilities, that can be formulated in this framework (see Shmyrev [33], Devanur et al. [2]). For the latter class this resolves an open question raised by Vazirani [37]. The running time is O(m<sup>4</sup> log m) for quadratic costs, O(n<sup>4</sup> + n<sup>2</sup> (m+ n log n) log n) for Fisher’s markets with linear utilities and O(mn<sup>3</sup> + m<sup>2</sup> (m + n log n) log m) for spending constraint utilities. 

All these algorithms are presented in a common framework that addresses the general problem setting. Whereas it is impossible to give a strongly polynomial algorithm for the general problem even in an approximate sense (see Hochbaum [16]), we show that assuming the existence of certain black-box oracles, one can give an algorithm using a strongly polynomial number of arithmetic operations and oracle calls only. The particular algorithms can be derived by implementing these oracles in the respective settings. 

## 1 Introduction 

Let us consider an optimization problem where the input is given by N numbers. An algorithm for such a problem is called strongly polynomial (see [13]), if (i) it uses only elementary arithmetic operations (addition, subtraction, multiplication, division, and comparison); (ii) the number of these operations is bounded by a polynomial of N (iii) if all numbers in the input are rational, then all numbers occurring in the computations are rational numbers of size polynomially bounded in N and the maximum size of the input numbers. Here, the size of a rational number p/q is defined as ⌈log2(p + 1)⌉ + ⌈log2(q + 1)⌉. 

The flow polyhedron is defined on a directed network G = (V, E) by arc capacity and node demand constraints; throughout the paper, n = |V | and m = |E|. We study the minimum cost convex separable flow problem: for feasible flows f , the objective is to minimize<sup>�</sup> ij∈E<sup>Cij(fij),</sup> where on each arc ij ∈ E, Cij is a differentiable convex function. We give a strongly polynomial algorithm for the case of convex quadratic functions, i.e. if Cij(α) = cijα<sup>2</sup> + dijα with cij ≥ 0 for every arc ij ∈ E. We also give strongly polynomial algorithms for Fisher’s market with linear 

> ∗Department of Mathematics, London School of Economics. E-mail: L.Vegh@lse.ac.uk. This work was done at the College of Computing, Georgia Institute of Technology, supported by NSF Grant CCF-0914732. This is a revision of the work published in STOC’12, May 19 - 22 2012, New York, NY, USA Copyright 2012 ACM 978-1-4503-12455/12/05 

1

<!-- page 2 -->

utilities and with spending constraint utilities; these problems can be formulated as minimum cost convex separable flow problems, as shown respectively by Shmyrev [33] and by Devanur et al. [2]. The formulations involve linear cost functions and the function α(log α − 1) on certain arcs. 

These algorithms are obtained as special implementations of an algorithm that works for the general problem setting under certain assumptions. We assume that the functions are represented by oracles (the specific details are provided later), and two further black-box oracles are provided. We give a strongly polynomial algorithm in the sense that it uses only basic arithmetic operations and oracle calls; the total number of these operations is polynomial in n and m. We then verify our assumptions for convex quadratic objectives and the Fisher markets, and show that we can obtain strongly polynomial algorithms for these problems. 

Flows with separable convex objectives are natural convex extensions of minimum-cost flows with several applications such as matrix balancing or traffic networks, see [1, Chapter 14] for further references. Polynomial-time combinatorial algorithms were given by Minoux [26] in 1986, by Hochbaum and Shantikumar [18] in 1990, and by Karzanov and McCormick [22] in 1997. The latter two approaches are able to solve even more general problems of minimizing a separable (not necessarily differentiable) convex objective over a polytope given by a matrix with a bound on its largest subdeterminant. Both approaches give polynomial, yet not strongly polynomial algorithms. 

In contrast, for the same problems with linear objectives, Tardos [35, 36] gave strongly polynomial algorithms. One might wonder whether this could also be extended to the convex setting. This seems impossible for arbitrary convex objectives by the very nature of the problem: the optimal solution might be irrational, and thus the exact optimum cannot be achieved. 

Beyond irrationality, the result of Hochbaum [16] shows that it is impossible to find an ε- accurate solution<sup>1</sup> in strongly polynomial time even for a network consisting of parallel arcs between a source and a sink node and the Cij’s being polynomials of degree at least three. This is based on Renegar’s result [31] showing the impossibility of finding ε-approximate roots of polynomials in strongly polynomial time. This is an unconditional impossibility result in a computation model allowing basic arithmetic operations and comparisons; it does not rely on any complexity theory assumptions. 

The remaining class of polynomial objectives with hope of strongly polynomial algorithms is where every cost function is convex quadratic. If all coefficients are rational, then the existence of a rational optimal solution is guaranteed. Granot and Skorin-Kapov [12] extended Tardos’s method [36] to solving separable convex quadratic optimization problems with linear constraints, where the running time depends only on the entries of the constraint matrix and the coefficients of the quadratic terms in the objective. However, this algorithm is not strongly polynomial because of the dependence on the quadratic terms. 

The existence of a strongly polynomial algorithm for the quadratic flow problem thus remained an important open question (mentioned e.g. in [16, 4, 17, 12, 34]). The survey paper [17] gives an overview of special cases solvable in strongly polynomial time. These include a fixed number of suppliers (Cosares and Hochbaum, [4]), and series-parallel graphs (Tamir [34]). We resolve this question affirmatively, providing a strongly polynomial algorithm for the general problem in time O(m<sup>4</sup> log m). 

There is an analogous situation for convex closure sets: [16] shows that no strongly polynomial algorithm may exist in general, but for quadratic cost functions, Hochbaum and Queyranne [15] gave a strongly polynomial algorithm. 

An entirely different motivation of our study comes from the study of market equilibrium algorithms. Devanur et al. [5] developed a polynomial time combinatorial algorithm for a classical 

> 1A solution x is called ε-accurate if there exists an optimal solution x∗ with ||x − x∗||∞ ≤ ε. 

2

<!-- page 3 -->

problem in economics, Fisher’s market with linear utilities. This motivated a line of research to develop combinatorial algorithms for other market equilibrium problems. For a survey, see [28, Chapter 5] or [38]. All these problems are described by rational convex programs (see [38]). For the linear Fisher market problem, a strongly polynomial algorithm was given by Orlin [30]. 

To the extent of the author’s knowledge, these rational convex programs have been considered so far as a new domain in combinatorial optimization. An explicit connection to classical flow problems was pointed out in the recent paper [39]. It turns out that the linear Fisher market problem, along with several other problems, is captured by a concave extension of the classical generalized flow problem, solvable by a polynomial time combinatorial algorithm. 

The paper [39] uses the convex programming formulation of linear Fisher markets by Eisenberg and Gale [7]. An alternative convex program for the same problem was given by Shmyrev [33]. This formulation turns out to be a convex separable minimum-cost flow problem. Consequently, equilibrium for linear Fisher market can be computed by the general algorithms [18, 22] (with a final transformation of a close enough approximate solution to an exact optimal one). 

The class of convex flow problems solved in this paper also contains the formulation of Shmyrev, yielding an alternative strongly polynomial algorithm for linear Fisher market. Devanur et al. [2] gave an analogous formulation for Fisher’s market with spending constraint utilities, defined by Vazirani [37]. For this problem, we obtain the first strongly polynomial algorithm. Our running time bounds are O(n<sup>4</sup> + n<sup>2</sup> (m + n log n) log n) for linear and O(mn<sup>3</sup> + m<sup>2</sup> (m + n log n) log m) for spending constraint utilities, with m being the number of segments in the latter problem. For the linear case, Orlin [30] used the assumption m = O(n<sup>2</sup> ) and achieved running time O(n<sup>4</sup> log n), the same as ours under this assumption. So far, no extensions of [30] are known for other market settings. 

### 1.1 Prior work 

For linear minimum-cost flows, the first polynomial time algorithm was the scaling method by Edmonds and Karp [6]. The current most efficient strongly polynomial algorithm, given by Orlin [29], is also based on this framework. On the other hand, Minoux extended [6] to the convex minimum-cost flow problem, first to convex quadratic flows [25], later to general convex objectives [26]. Our algorithm is an enhanced version of the latter algorithm, in the spirit of Orlin’s technique [29]. However, there are important differences that make the nonlinear setting significantly harder. Let us remark that Orlin’s strongly polynomial algorithm for linear Fisher market [30] is also based on the ideas of [29]. In what follows, we give an informal overview of the key ideas of these algorithms that motivated our result. For more detailed references and proofs, we refer the reader to [1]. 

The algorithm of Edmonds and Karp consists of ∆-phases for a scaling parameter ∆. Initially, ∆is set to a large value, and decreases by at least a factor of two at the end of each phase. An optimal solution can be obtained for sufficently small ∆. The elementary step of the ∆-phase transports ∆units of flow from a node with excess at least ∆to another node with demand at least ∆. This is done on a shortest path in the ∆-residual network, the graph of residual arcs with capacity at least ∆. An invariant property maintained in the ∆-phase is that the ∆-residual network does not contain any negative cost cycles. When moving to the next phase, the flow on the arcs has to be slightly modified to restore the invariant property. 

Orlin’s algorithm ([29], see also [1, Chapter 10.6]) works on a problem instance with no upper capacities on the arcs (every minimum-cost flow problem can be easily transformed to this form). The basic idea is that if the algorithm runs for infinite number of phases, then the solution converges to an optimal solution; furthermore, the total change of the flow value in the ∆-phase and all 

3

<!-- page 4 -->

subsequent phases is at most 4n∆on every arc. Consequently, if an arc ij has flow > 4n∆in the ∆-phase, then the flow on ij must be positive in some optimal solution. Using primal-dual slackness, this means that ij must be tight for an arbitrary dual optimal solution (that is, the corresponding dual inequality must hold with equality). It is shown that within O(log n) scaling phases, an arc ij with flow larger than 4n∆appears. 

Based on this fact, [29] obtains the following simple algorithm. Let us start running the Edmonds-Karp algorithm on the input graph. Once there is an arc with flow larger than 4n∆, it is contracted and the Edmonds-Karp algorithm is restarted on the smaller graph. The method is iterated until the graph reduces to a single node. A dual optimal solution on the contracted graph can be easily extended to a dual optimal solution in the original graph by reversing the contraction operations. Provided a dual optimal solution, a primal optimal solution can be obtained by a single maximum flow computation. The paper [29] (see also [1, Chapter 10.7]) also contains a second, more efficient algorithm. When an arc with “large” flow is found, instead of contracting and restarting, the arc is added to a special forest F . The scaling algorithm exploits properties of this forest and can thereby ensure that a new arc enters F in O(log n) phases. The running time can be bounded by O(m log n(m + n log n)), so far the most efficient minimum-cost flow algorithm known. 

Let us now turn to the nonlinear setting. By the Karush-Kuhn-Tucker (KKT) conditions, a feasible solution is optimal if and only if the residual graph contains no negative cycles with respect to the cost function Cij<sup>′(fij).Minoux’salgorithmisanaturalextensionoftheEdmonds-</sup> Karp scaling technique (see [25, 26], [1, Chapter 14.5]). In the ∆-phase it maintains the invariant that the ∆-residual graph contains no negative cycle with respect to the relaxed cost function (Cij(fij + ∆) − Cij(fij))/∆. When transporting ∆-units of flow on a shortest path with respect to this cost function, this invariant is maintained. A key observation is that when moving to the ∆/2-phase, the invariant can be restored by changing the flow on each arc by at most ∆/2. The role of the scaling factor ∆is twofold: besides being the quantity of the transported flow, it also approximates optimality in the following sense. As ∆approaches 0, the cost of ij converges to the derivative Cij<sup>′(fij).Consequently,thesolutionconvergestoafeasibleoptimalsolution.Avariant</sup> of this algorithm is outlined in Section 3. 

### 1.2 Overview of the algorithm for convex quadratic flows 

To formulate the exact assumptions needed for the general algorithm, several notions have to be introduced. Therefore we postpone the formulation of our main result Theorem 4.5 to Section 4.2. Now we exhibit the main ideas on the example of convex quadratic functions. We only give an informal overview here without providing all technical details; the precise definitions and descriptions are given in the later parts of the paper. Then in Section 6.1, we show how the general framework can be adapted to convex quadratic functions. 

Let us assume that Cij(α) = cijα<sup>2</sup> + dijα with cij > 0 for every arc ij ∈ E, and therefore all cost functions are strictly convex. This guarantees that the optimal solution is unique. This assumption is made only for the sake of this overview, and not used in the formal presentation starting in Section 2. However, it is useful as the uniqueness of the optimum enables certain technical simplifications. We discuss these simplifications at the end of the section. Our problem 

4

<!-- page 5 -->

can be formulated as follows. 



In a more general formulation, one could have arbitrary upper and lower capacities on the arcs. However, this can be reduced to the above form, see Section 2. 

Let f<sup>∗</sup> be the optimal solution; it is unique by the strict convexity of the objective. Let F<sup>∗</sup> denote the support of f<sup>∗</sup> . An optimal solution can be characterized using the Karush-Kuhn-Tucker conditions: for Lagrange multipliers π : V → R, we have πj − πi ≤ 2cij fij<sup>∗+ dijwithequality</sup> whenever fij<sup>∗>0,thatis,ij∈F ∗.Consequently,ifF ∗isprovided,thenwecanobtainf ∗asthe</sup> unique solution to the following system of linear equations (see Section 6.1 for details). 



We will assume the existence of the subroutine Trial(F,<sup>ˆ</sup> b) (Oracle 2), where F ⊆ E is an arbitrary arc set and<sup>ˆ</sup> b : V → R such that the sum of the<sup>ˆ</sup> bi values is 0 in every undirected connected component of F . The subroutine solves the modification of (1) when F<sup>∗</sup> is substituted by F and b by<sup>ˆ</sup> b. The system is feasible under the above assumption on<sup>ˆ</sup> b, and a solution can be found in time O(n<sup>2.37</sup> ) (see Lemma 6.1). 

Our starting point is a variant of Minoux’s nonlinear scaling scheme as described above, with the only difference that the relaxed cost function is replaced by Cij<sup>′(fij+ ∆)(seeSection3).</sup> 

Following Orlin [29], we can identify an arc carrying a “large” amount of flow in O(log n) steps. The required amount, (2n + m + 1)∆at the end of the ∆-phase, is large enough that even if we run the algorithm forever and thereby converge to the optimal solution f<sup>∗</sup> , this arc must remain positive. Consequently, it must be contained in F<sup>∗</sup> . However, we cannot simply contract such an arc as in [29]. The reason is that the KKT-conditions give πj − πi = cijfij<sup>∗+ dij,acondition</sup> containing both primal and dual (more precisely, Lagrangian) variables simultaneously. 

In every phase of the algorithm, we shall maintain a set F ⊆ F<sup>∗</sup> of arcs, called revealed arcs. F will be extended by a new arc in every O(log n) phases; thus we find F<sup>∗</sup> in O(m log n) steps (see Theorem 5.5). Given a set F ⊆ F<sup>∗</sup> , we introduce some technical notions; the precise definitions and detailed discussions are given in Section 4.1. First, we waive the nonnegativity requirement on the arcs in F : a vector E → R is called an F -pseudoflow, if fij ≥ 0 if ij ∈ E \ F but the arcs in F are unconstrained. 

For an F -pseudoflow f and a scaling factor ∆ > 0, the (∆, F )-residual graph Ef<sup>F(∆)contains</sup> all residual arcs where f can be increased by ∆so that it remains an F -pseudoflow (that is, all arcs in E, and all arcs ji where ij ∈ F , or ij ∈ E \ F and fij ≥ ∆.) We require that the flow f in this phase satisfies the (∆, F )-feasibility property: the graph Ef<sup>F(∆)containsnonegativecycles</sup> with respect to the cost function Cij<sup>′(fij+ ∆).</sup> 

Let us now describe our algorithm. We start with F = ∅ and a sufficiently large ∆value so that the initial flow f ≡ 0 is (∆, ∅)-feasible. We run the Minoux-type scaling algorithm sending flow on shortest paths in the (∆, F )-residual graph from nodes with excess at least ∆to nodes with 

5

<!-- page 6 -->

deficiency at least ∆. If there exist no more such paths, we move to the ∆/2-phase, after a simple modification step that transforms the flow to a (∆/2, F )-feasible one, on the cost of increasing the total excess by at most m∆/2 (see subroutine Adjust in Section 4.1). We include in F every edge with fij > (2n + m + 1)∆at the end of the ∆-phase. 

At the end of each phase when F is extended, we perform a special subroutine instead of simply moving to the ∆/2-phase. First, we compute the discrepancy DF (b) defined as follows. Let DF (b) = maxK |<sup>�</sup> i∈K<sup>bi|,whereKrangesovertheundirectedconnectedcomponentsofF.(Note</sup> that the requirement on<sup>ˆ</sup> b in the subroutine Trial(F,<sup>ˆ</sup> b) above was DF (<sup>ˆ</sup> b) = 0.) If the discrepancy DF (b) is large, then it can be shown that F will be extended within O(log n) phases as in Orlin’s algorithm (see the first part of the proof of Theorem 5.5). 

If the discrepancy is small, the procedure Trial-and-Error is performed, consisting of two subroutines. First, we run the subroutine Trial(F,<sup>ˆ</sup> b), where<sup>ˆ</sup> b is a small modification of b satisfying DF (<sup>ˆ</sup> b) = 0. This returns an F -pseudoflow f<sup>ˆ</sup> , satisfying (1) with F in the place of F<sup>∗</sup> . (This step be seen as “pretending” that F = F<sup>∗</sup> and trying to compute an optimal solution under this hypothesis.) The resulting f<sup>ˆ</sup> is optimal if and only if F = F<sup>∗</sup> . Otherwise, we use a second subroutine Error( f, F<sup>ˆ</sup> ) (see Oracle 3), that returns the smallest value ∆<sup>ˆ</sup> > 0 such that f<sup>ˆ</sup> is (F, ∆)-feasible.<sup>ˆ</sup> This subroutine can be reduced to a minimum cost-to-time ratio cycle problem (also known as the tramp streamer problem), see [1, Chapter 5.7]; a strongly polynomial time algorithm was given by Megiddo [23]. 

If ∆<sup>ˆ</sup> < ∆/2, then we set ∆as<sup>ˆ</sup> our next scaling value and f = f<sup>ˆ</sup> as the next F -pseudoflow - we can proceed since f<sup>ˆ</sup> is (F, ∆)-feasible.<sup>ˆ</sup> Otherwise, the standard transition to phase ∆/2 is done with keeping the same flow f . The analysis shows that a new arc shall be revealed in every O(log n) phases. The key Lemma 5.4 relies on the proximity of f and f<sup>ˆ</sup> , which implies that Trial-andError cannot return the same f<sup>ˆ</sup> if performed again after O(log n) phases. Consequently, the set F cannot be the same, and has been therefore extended. Since |F | ≤ m, this shows that the total number of scaling phases is O(m log n). 

Besides the impossibility of contraction, an important difference as compared ot Orlin’s algorithm is that F cannot be assumed to be a forest (in the undirected sense). There are simple quadratic instances with the support of an optimal solution containing cycles. In Orlin’s algorithm, progress is always made by connecting two components of F . This will also be an important event in our algorithm, but sometimes F shall be extended with arcs inside a component. 

The main difference when applied to Fisher markets instead of quadratic costs is the implementation of the black boxes Trial and Error. These are implemented by a simple linear time algorithm and the Floyd-Warshall algorithm, respectively. The description above made the simplifying assumption that cij > 0 for all ij ∈ E, that is, all cost functions are strictly convex, and thus there is a unique optimal solution. This might not be true even for quadratic costs if cij = 0 is allowed on certain arcs. An important difference between the description and the general algorithm is that in the general algorithm, the set F<sup>∗</sup> has to be more carefully defined; in particular, it will contain the support of every optimal solution. We therefore have to introduce the additional notion of F -optimal solutions for F ⊆ F<sup>∗</sup> . The algorithm will find F -optimal solutions instead of optimal ones; however, an F -optimal solution can be converted to an optimal solution via an additional maximum flow subroutine. 

The rest of the paper is organized as follows. Section 2 contains the basic definitions and notations. Section 3 presents the simple adaptation of the Edmonds-Karp algorithm for convex cost functions, following Minoux [26]. Our algorithm in Section 4 is built on this algorithm with the addition of the subroutine Trial-and-Error, that guarantees strongly polynomial running time. Analysis is given in Section 5. Section 6 adapts the general algorithm for quadratic utilities, 

6

<!-- page 7 -->

and for Fisher’s market with linear and with spending constraint utilities. Section 7 contains a final discussion of the results and some open questions. An Appendix contains the description of the shortest path subroutines used. A table summarizing notation and concepts can be found at the end of the paper. 

## 2 Preliminaries 

Let G = (V, E) be a directed graph, and let n = |V |, m = |E|. For notational convenience, we assume that the graph contains no parallel arcs and no pairs of oppositely directed arcs. Consequently, we can denote the arc from node i to node j by ij. All results straightforwardly extend to general graphs. We are given node demands b : V → R with<sup>�</sup> i∈V<sup>bi=0.Theflowisre-</sup> stricted to be nonnegative on every arc, but there are no upper capacities. On each arc ij ∈ E, Cij : R → R ∪{∞} is a convex function. We allow two types of arcs ij: 

- Free arcs: Cij is differentiable everywhere on R. 

- Restricted arcs: Cij(α) = ∞ if α < 0, Cij is differentiable on (0, ∞) and has a left derivative in 0 that equals −∞; let Cij<sup>′(0) =−∞denotethisleftderivative.Letususetheconvention</sup> Cij<sup>′(α) = −∞forα < 0.</sup> 

By convexity, Cij<sup>′iscontinuousonRforfreeandon[ℓij, ∞)forrestrictedarcs.Restrictedarcs</sup> will play a role in the Fisher market applications, where the function Cij(α) = α(log α − 1) will be used on certain arcs (with Cij(0) = 0 and Cij(α) = ∞ if α < 0.) 

The minimum-cost flow problem with separable convex objective is defined as follows. 



The problem is often defined with more general lower and upper capacities: ℓij ≤ fij ≤ uij. One can reduce general capacities to the above form via the following standard reduction (see e.g. [1, Sec 2.4]). For each arc ij ∈ E, let us add a new node k = kij, and replace ij by two arcs ik and jk. Let us set bk = uij − ℓij, Cik(α) = Cij(α + ℓij), Cjk ≡ 0. Furthermore, let us increase bi by ℓij and decrease bj by uij. It is easy to see that this gives an equivalent optimization problem, and if the original graph had n<sup>′</sup> nodes and m<sup>′</sup> arcs, the transformed instance has n = n<sup>′</sup> + m<sup>′</sup> nodes and m = 2m<sup>′</sup> arcs. 

Further, we may assume without loss of generality that G = (V, E) is strongly connected and (P) is always feasible. Indeed, we can add a new node t with edges vt, tv for any v ∈ V , with extremely high (possibly linear) cost functions on the edges. This guarantees that an optimal solution shall not use such edges, whenever the problem is feasible. We will also assume n ≤ m. 

By a pseudoflow we mean a function f : E → R satisfying the capacity constraints. For the uncapacitated problem, it simply means f ≥ 0. Let 



7

<!-- page 8 -->

denote the flow balance at node i, and let 



denote the total positive excess. For an arc set F , let<sup>←−</sup> F := {ji : ij ∈ F } denote the set of reverse arcs, and let<sup>←→</sup> F = F ∪<sup>←−</sup> F . We shall use the vector norms ||x||∞ = max |xi| and ||x||1 =<sup>�</sup> |xi|. Following [18] and [22], we do not require the functions Cij to be given explicitly, but assume oracle access only. 

Oracle 1. We are given an oracle, that we will refer to as the differential oracle, satisfying either of the following properties. 

- (a) For every arc ij ∈ E, the oracle returns the value Cij<sup>′(α)inO(1)timeforeveryα ∈R.Ifαis</sup> rational then Cij<sup>′(α)isalsorational.</sup> 

- (b) For every arc ij ∈ E, the oracle returns the value e<sup>C</sup> ij<sup>′(α)</sup> in O(1) time for every α ∈ R. If α is rational then e<sup>C</sup> ij<sup>′(α)</sup> is also rational. 

These two options are tailored to main the applications. The more natural Oracle 1(a) holds for quadratic objectives, where Cij<sup>′(α) = 2cijα + dijforthecostfunctionCij(α) = cijα2 + dij.Option</sup> (b) is needed for Fisher markets, where Cij<sup>′(α)=log αforcostfunctionsoftheformCij(α)=</sup> α(log α − 1); and Cij<sup>′(α)= −log Uijfortheothertypeofcostfunction,Cij(α)= −α log Uij,fora</sup> rational Uij. Note that we do not assume an evaluation oracle returning Cij(α) or e<sup>Cij(α)</sup> - these values are not needed for the algorithm. 

The next assumption slightly restricts the class of functions Cij for technical reasons. 

Each cost function Cij(α) is either linear or strictly convex, that is, (⋆) Cij<sup>′(α)iseitherconstantorstrictlymonotoneincreasing.</sup> 

Arcs with Cij(α) linear are called linear arcs, the rest is called nonlinear arcs. Let mL and mN denote their numbers, respectively. We use the terms linear and nonlinear for the corresponding reverse arcs as well. If Cij does not satisfy this restriction, R can be decomposed into intervals such that Cij<sup>′iseitherconstantorstrictlymonotoneincreasingoneachinterval.Wecanreplaceij</sup> by a set of paths of length two (to avoid adding parallel arcs) with appropriately chosen capacities and cost functions all of which satisfy the assumption. Indeed, the piecewise linear utility functions in Fisher markets with spending constraint utilities will be handled in a similar way. If the cost functions are explicitly given, for example, the slope of every linear segment is part of the input, then the size of the resulting network still only depends on the input size (that includes all numbers in the input). Hence a strongly polynomial algorithm on this instance will be strongly polynomial with respect to the original instance as well. This does not hold however if the functions Cij is given in some different, implicit way. 

### 2.1 Optimality and ∆-feasibility 

Given a pseudoflow f , let us define the residual graph Ef as 



Arcs in E are called forward arcs, and those in the second set backward arcs. Recall our assumption that the graph contains no pairs of oppositely directed arcs, hence the backward arcs are not 

8

<!-- page 9 -->

contained in E. We will use the convention that on a backward arc ji, fji = −fij, and Cji(α) = Cij(−α), also convex and differentiable. The residual capacity is ∞ on forward arcs and fij on the backward arc ji. 

The Karush-Kuhn-Tucker conditions assert that the feasible solution f to (P) is optimal if and only if there exists a potential vector π : V → R such that 



This is equivalent to asserting that the residual graph contains no negative cost directed cycles with respect to the cost function Cij<sup>′(fij).</sup> 

For a value ∆ > 0, let 



denote the subset of arcs in Ef that have residual capacity at least ∆. We say that the pseudoflow f is ∆-feasible, if there exists a potential vector π : V → R such that 



Equivalently, f is ∆-feasible if and only if Ef (∆) contains no negative cycles with respect to the cost function Cij<sup>′(fij+ ∆).Ifjiisareversearc,then(4)givesC</sup> ij<sup>′(fij−∆) ≤πj−πi.</sup> We note that our notion is different (and weaker) than the analogous conditions in [26] and in [18], where (Cij(fij + ∆) − Cij(fij))/∆is used in the place of Cij<sup>′(fij+ ∆).</sup> 

Algorithm 1 

Subroutine Adjust(∆, f<sup>¯</sup> ) 

INPUT A 2∆-feasible pseudoflow f<sup>¯</sup> and a potential vector π satisfying (4) with f<sup>¯</sup> and 2∆. OUTPUT A ∆-feasible pseudoflow f such that π satisfies (4) with f and ∆. for all ij ∈ E do 

if Cij<sup>′( ¯fij+ ∆) < πj−πithenfij←f¯ij+ ∆.</sup> elseif f<sup>¯</sup> ji ≥ ∆and πj − πi < Cij<sup>′( ¯fij−∆)thenfij←f¯ij−∆.</sup> else fij ← f<sup>¯</sup> ij. return f . 

The subroutine Adjust(∆, f ) (see Algorithm 1) transforms a 2∆-feasible pseudoflow to a ∆- feasible pseudoflow by possibly changing the value of every arc by ±∆. 

Lemma 2.1. The subroutine Adjust(∆, f ) is well-defined and correct: it returns a ∆-feasible pseudoflow with (f, π) satisfying (4). Further, Ex(f ) ≤ Ex( f<sup>¯</sup> ) + mN ∆ (recall that mN is the number of nonlinear arcs). 

Proof. First we observe that the “if” and “elseif” conditions cannot hold simultaneously: Cij<sup>′( ¯fij +</sup> ∆) < πj − π < Cij<sup>′( ¯fij −∆)wouldcontradicttheconvexityofCij.Considerthepotentialvectorπ</sup> satisfying (4) with f<sup>¯</sup> and 2∆. We prove that π satisfies (4) with f and ∆as well. First, take a forward arc ij ∈ E with Cij<sup>′( ¯fij+∆)<πj−πi.</sup> By 2∆-feasibility we know πj − πi ≤ Cij<sup>′( ¯fij +2∆).These showthat settingfij=f¯ij +∆satisfies (4) forboth ijand ji,using</sup> 

Cij<sup>′(fij−∆) ≤C</sup> ij<sup>′(fij) = C</sup> ij<sup>′( ¯fij+ ∆) < πj−πi≤C</sup> ij<sup>′( ¯fij+ 2∆) = C</sup> ij<sup>′(fij+ ∆).</sup> Next, assume f<sup>¯</sup> ji ≥ ∆and πj − πi < Cij<sup>′( ¯fij−∆).Notethatfijsatisfies(4)byπj−πi<</sup> Cij<sup>′( ¯fij−∆) ≤C</sup> ij<sup>′( ¯fij) = C</sup> ij<sup>′(fij+ ∆).</sup> 

9

<!-- page 10 -->

If ji ∈ Ef ¯(2∆) (that is, f<sup>¯</sup> ij ≥ 2∆), then we have Cij<sup>′(fij−∆)=C</sup> ij<sup>′( ¯fij−2∆)≤πj−πi,and</sup> thus (4) also holds for ji. If ji ∈ Ef ¯(∆) − Ef ¯(2∆), then ji ∈/ Ef (∆). Finally, consider the case when fij = f<sup>¯</sup> ij. The condition (4) holds for ij as we assume πj − πi ≤ Cij<sup>′( ¯fij + ∆).Also,eitherfij=f¯ij< ∆andthusji∈/Ef(∆),orfij=f¯ij≥∆and(4)holdsforji</sup> by the assumption Cij<sup>′( ¯fij−∆) ≤πj−πi.</sup> 

To verify the last claim, observe that Cij<sup>′isconstantoneverylineararcandthereforef¯ij= fij</sup> will be set on every linear arc. The flow change is ±∆on every nonlinear arc; every such change may increase the excess of one of the endpoints of the arc by ∆. Consequently, Ex(f ) ≤ Ex( f<sup>¯</sup> ) + mN ∆ follows. 

## 3 The basic algorithm 

Algorithm 2 outlines a simple algorithm for minimum cost flows with separable convex objectives, to be referred as the “Basic algorithm”. This is a modified version of Minoux’s algorithm [26]. The algorithm returns a ε-accurate solution for a required precision ε > 0. That is, for output f , there is an optimal solution f<sup>∗</sup> such that ∥f − f<sup>∗</sup> ∥∞ < ε. 

Algorithm 2 Algorithm Basic f ← 0; ∆ ← ∆0; do //∆-phase do //main part S(∆) ←{i ∈ V : ρf (i) − bi ≥ ∆}; T (∆) ←{i ∈ V : ρf (i) − bi ≤−∆}; P ← shortest s − t path in Ef (∆) for the cost Cij<sup>′(fij+ ∆)withs ∈S(∆),t ∈T(∆);</sup> send ∆units of flow on P from s to t; while S(∆), T (∆)̸ = ∅; Adjust(∆/2, f ); ∆ ← ∆/2; while ∆ > ε/(2n + mN + 1); Return f . 

We start with the pseudoflow f ≡ 0 and an initial value ∆= ∆0. We assume that the value ∆0 is provided in the input so that 0 is a ∆0-feasible and Ex(0) ≤ (2n + m)∆0; in the enhanced algorithm we shall specify how such a ∆0 value can be determined. The algorithm consists of ∆-phases, with ∆decreasing by a factor of two between two phases; the algorithm terminates once ∆ < ε/(2n + mN + 1). 

In the main part of phase ∆, let S(∆) = {i ∈ V : ρf (i) − bi ≥ ∆} and T (∆) = {i ∈ V : ρf (i) − bi ≤−∆}, the set of nodes with excess and deficiency at least ∆. As long as S(∆)̸ = ∅, T (∆)̸ = ∅, send ∆units of flow from a node s ∈ S(∆) to a node t ∈ T (∆) on a shortest path in Ef (∆) with respect to the cost function Cij<sup>′(fij + ∆).(Notethattheremustbeapathconnecting</sup> nodes in S(∆) and T (∆), due to our assumption that the graph G = (V, E) is strongly connected, and E ⊆ Ef (∆).) 

The main part finishes once S(∆) = ∅ or T (∆) = ∅. The ∆-phase terminates by performing Adjust(∆/2, f ) and proceeding to the next phase with scaling factor ∆/2. 

In the main part, we need to compute shortest paths in the graph Ef (∆) for the cost function 

10

<!-- page 11 -->

Cij<sup>′(fij+ ∆).Thiscanbedoneonlyifthereisnonegativecostcycle.∆-feasibilityisexactly</sup> this property and is maintained throughout (see Lemma 3.2 below). Details of the shortest path computation will be given in Section 5.1(ii), for the enhanced algorithm. 

### 3.1 Analysis 

Theorem 3.1. The Basic algorithm delivers an ε-accurate solution in O(log((2n + mN + 1)∆0/ε) phases, and every phase comprises at most O(2n + mN ) flow augmentations. 

An appropriate ∆0 can be chosen to be polynomial in the input size, hence this gives a weakly polynomial running time bound. We now state the two simple lemmas needed to prove this theorem. The first lemma verifies the correctness and efficiency of the algorithm, showing that ∆-feasibility is maintained throughout and the number of flow augmentations is linear in every ∆-phase. We omit the proof; its analogous counterpart for the enhanced algorithm will be proved in Lemma 5.1. 

Lemma 3.2. (i) In the main part of the ∆-phase, the pseudoflow is an integer multiple of ∆ on each arc, and consequently, Ef (∆) = Ef . 

(ii) ∆-feasibility is maintained when augmenting on a shortest path. 

(iii) At the beginning of the main part, Ex(f ) ≤ (2n + mN )∆, and at the end, Ex(f ) ≤ n∆. 

(iv) The main part consists of at most 2n + mN flow augmentation steps. 

Our second lemma asserts the proximity of a current flow to all later flows during the algorithm. If we let the algorithm run without ever terminating, it will converge to an optimal solution. Hence the lemma justifies that the algorithm obtains an ε-accurate solution as claimed in Theorem 3.1. Moreover, it also helps to identify edges which must be contained in the support of an optimal solution. The proof is also omitted; see Lemma 5.2 and the first part of the proof of Theorem 5.5. This is essentially the same argument that was used by Orlin (e.g. [1, Lemma 10.21]). 

Lemma 3.3. Let f be the pseudoflow at the end of the main part of the ∆-phase and f<sup>′</sup> in an arbitrary later phase. Then ||f − f<sup>′</sup> ||∞ ≤ (2n + m + 1)∆. If fij > (2n + m + 1)∆ at the end of the ∆-phase, then this property is maintained in all later phases, and there exists an optimal solution f<sup>∗</sup> with fij<sup>∗> 0.</sup> 

For all such arcs, we can conclude πj − πi = Cij<sup>′(f ∗</sup> ij<sup>) for an optimal solution f ∗.It will belong to</sup> the set of revealed arcs, defined in the next section. The overall aim of the algorithm is to identify a large enough set of revealed arcs containing the support of an optimal solution. The above lemma guarantees that the first such arc can be identified in a strongly polynomial number of steps in the Basic algorithm. We will however need to modify the algorithm in order to guarantee that the set of revealed arcs is always extended in a strongly polynomial number of steps. 

## 4 The enhanced algorithm 

### 4.1 Revealed arc sets 

Let F<sup>∗</sup> denote the set of arcs that are tight in every optimal solution (note that in general, we do not assume the uniqueness of the optimal solution). This arc set plays a key role in our algorithm. Formally, 



11

<!-- page 12 -->

The next lemma shows that F<sup>∗</sup> contains the support of every optimal solution. 

Lemma 4.1. Let f be an arbitrary optimal solution to (P), and fij > 0 for some ij ∈ E. Then ij ∈ F<sup>∗</sup> . 

The proof needs the following notion, also used later. Let x, y : E → R be two vectors. Let us define the difference graph Dx,y = (V, Ex,y) with ij ∈ Ex,y if ij ∈ E and xij > yij or if ji ∈ E and xji < yji. Using the convention xji = −xij, yji = −yij it follows that xij > yij for every ij ∈ Ex,y. We will need the following simple claim. 

Claim 4.2. Assume that for two vectors x, y : E → R, ρx = ρy holds (recall the definition of ρ in (2)). Then every arc in the difference graph Ex,y must be contained in a cycle in Ex,y. 

Proof. For ij ∈ Ex,y, let us set zij = xij − yij if xij > yij. The assumption ρx = ρy implies that zij is a circulation in Ex,y with positive value on every arc. As such, it can be written as a nonnegative combination of incidence vectors of cycles. Therefore every ij ∈ Ex,y must be contained in a cycle. 

Proof of Lemma 4.1. Let f<sup>∗</sup> be another arbitrary optimal solution, and consider potentials π and π<sup>∗</sup> with both (f, π) and (f<sup>∗</sup> , π<sup>∗</sup> ) satisfying (3). We shall prove that πj<sup>∗−π</sup> i<sup>∗= C</sup> ij<sup>′(f ∗</sup> ij<sup>).Since (f ∗, π∗)</sup> is chosen arbitrarily, this will imply ij ∈ F<sup>∗</sup> . If fij<sup>∗> 0,thenji ∈Ef∗andthusπ</sup> j<sup>∗−π</sup> i<sup>∗= C</sup> ij<sup>′(f ∗</sup> ij<sup>)</sup> must hold. Assume now fij<sup>∗=0.ConsiderthedifferencegraphDf,f∗.Sincefij>f ∗</sup> ij<sup>,itfollowsthat</sup> ij ∈ Ef,f ∗. Because of ρf ∗ ≡ ρf ≡ b, Claim 4.2 is applicable and provides a cycle C in Ef,f ∗ containing ij. For every arc ab ∈ C, fab > fab<sup>∗andthusab ∈Ef∗andba ∈Ef.By(3),</sup> 



The convexity of Cab and fab > fab<sup>∗giveC</sup> ab<sup>′(fab)≥C</sup> ab<sup>′(f ∗</sup> ab<sup>).Intheaboveinequalities,equality</sup> must hold everywhere, implying πj<sup>∗−π</sup> i<sup>∗= C</sup> ij<sup>′(f ∗</sup> ij<sup>)asdesired.</sup> 

We shall see that using Oracle 2 (to be described later), finding the set F<sup>∗</sup> enables us to compute an optimal solution in strongly polynomial time. In the Basic algorithm, F = {ij ∈ E : fij > (2n + m +1)∆} is always a subset of F<sup>∗</sup> according to Lemmas 3.3 and 4.1. Furthermore, once an edge enters F , it stays there in all later phases. The Enhanced algorithm provides a modification of the basic algorithm with the guarantee that within every O(log n) phases, a new arc enters F . 

In each step of the enhanced algorithm, there will be an arc set F , called the revealed arc set, which is guaranteed to be a subset of F<sup>∗</sup> . We remove the lower capacity 0 from arcs in F and allow also negative values here. 

Formally, for an edge set F ⊆ E, a vector f : E → R is an F -pseudoflow, if fij ≥ 0 for ij ∈ E \F (but it is allowed to be negative on F ). For such an f , let us define 



If ij ∈ F , then the residual capacity of ji is ∞. In every phase of the algorithm, we maintain an F -pseudoflow f for a revealed arc set F ⊆ F<sup>∗</sup> . 

Provided the revealed arc set F ⊆ F<sup>∗</sup> , we will aim for F -optimal solutions as defined below; we prove that finding an F -optimal solution is essentially equivalent to finding an optimal one. We 

12

<!-- page 13 -->

say that f : E → R is F -optimal, if it is an F -pseudoflow with ρf ≡ b and there exists a potential vector π : V → R with 



This is stronger than the optimality condition (3) in that it also requires the inequality on arcs in ←− F . On the other hand, it does not imply optimality as it allows fij < 0 for ij ∈ F . Nevertheless, it is easy to see that every optimal solution f<sup>∗</sup> is also F -optimal for every F ⊆ F<sup>∗</sup> . This is due to the definition of F<sup>∗</sup> as the set of arcs satisfying πj − πi = Cij<sup>′(fij)whenever(f, π)satisfies</sup> (3). Conversely, we shall prove that provided an F -optimal solution, we can easily find an optimal solution by a single feasible circulation algorithm, a problem equivalent to maximum flows (see [1, Chapters 6.2, 7]). 

Lemma 4.3. Assume that for a subset F ⊆ F<sup>∗</sup> , an F -optimal solution f is provided. Then an optimal solution to (P) can be found by a feasible circulation algorithm. Further, ij ∈ F<sup>∗</sup> whenever fij > 0. 

Proof. Assume f and f<sup>¯</sup> are both F -optimal solutions, that is, for some vectors π and π¯, the pairs (f, π) and ( f,<sup>¯</sup> ¯π) both satisfy (7). We prove that (i) fij = f<sup>¯</sup> ij whenever ij is a nonlinear arc; and (ii) if ij is a linear arc with fij̸ = f<sup>¯</sup> ij, then πj − πi = Cij<sup>′(fij) = C</sup> ij<sup>′( ¯fij) =π¯j−π¯i.</sup> 

Note that (i) and (ii) immediately imply the second half of the claim as it can be applied for f and an arbitrary optimal (and consequently, F -optimal) solution f<sup>¯</sup> . 

The proof uses the same argument as for Lemma 4.1. W.l.o.g. assume fij > f<sup>¯</sup> ij for an arc ij, and consider the difference graph Df, ¯f . Since ρf ≡ ρ ¯f ≡ b and fij > f<sup>¯</sup> ij, Claim 4.2 is applicable and shows that ij must be contained on a cycle C ⊆ Ef, ¯f . For every arc ab ∈ C, ab ∈ Ef<sup>F</sup> ¯ and ba ∈ Ef<sup>Ffollows(using←→</sup> F ⊆ Ef<sup>F</sup> ¯ ∩ Ef<sup>F).By(7),</sup> 



Now convexity yields Cab<sup>′(fab) = C</sup> ab<sup>′( ¯fab)forallab ∈C.Thecondition(⋆)impliesthatallarcsin</sup> C are linear, in particular, ij is linear. This immediately proves (i). To verify (ii), observe that all above inequalities must hold with equality. This suggests the following simple method to transform an F -optimal solution f to an optimal f<sup>∗</sup> of (P). For every nonlinear arc ij, we must have fij<sup>∗=fij.LetH⊆Ebethesetoflineararcs</sup> satisfying πj − πi = Cij<sup>′(fij).Considerthesolutionshofthefollowingfeasiblecirculationproblem:</sup> 



We claim that the feasible solutions to this circulation problem are precisely the optimal solutions to (P). Indeed, if f<sup>∗</sup> is an optimal solution, then (i) and (ii) imply that fij<sup>∗= fijforallij∈E \ H</sup> and ij ∈ H for every arc with fij̸ = fij<sup>∗.The degree conditions are satisfied because of ρf∗≡ρf≡b.</sup> Conversely, every feasible circulation h is an optimal solution to (P), since (h, π) satisfies (3). 

13

<!-- page 14 -->

In every step of our algorithm we will have a scaling parameter ∆ ≥ 0 and a revealed arc set F ⊆ F<sup>∗</sup> . The Basic algorithm used the notion of ∆-feasibility; it has to be modified according to F . Let Ef<sup>F(∆)denotethesetofarcsinE</sup> f<sup>Fwithresidualcapacityatleast∆.Thatis,</sup> 



We say that the F -pseudoflow f is (∆, F )-feasible, if there exists a potential vector π : V → R so that 



This is equivalent to the property that Ef<sup>F(∆)containsnonegativecyclewithrespecttothecost</sup> function Cij<sup>′(fij+ ∆).</sup> 

In accordance with (∆, F )-feasibility, we have to modify the subroutine Adjust. The modified subroutine, denoted by Adjust(∆, f, F ) is shown in Algorithm 3. The only difference from Algorithm 1 is that the condition (4) is replaced by (9), and that in the second condition, “ f<sup>¯</sup> ji ≥ ∆” is replaced by “ f<sup>¯</sup> ji ≥ ∆or ij ∈ F ”. The following lemma can be proved by the same argument as Lemma 2.1. 

#### Algorithm 3 

Subroutine Adjust(∆, f, F<sup>¯</sup> ) 

INPUT A (2∆, F )-feasible pseudoflow f<sup>¯</sup> and a potential vector π satisfying (9) with f<sup>¯</sup> and 2∆. OUTPUT A (∆, F )-feasible pseudoflow f such that π satisfies (9) with f and ∆. for all ij ∈ E do if Cij<sup>′( ¯fij+ ∆) < πj−πithenfij←f¯ij+ ∆.</sup> elseif ( f<sup>¯</sup> ji ≥ ∆or ij ∈ F ) and πj − πi < Cij<sup>′( ¯fij−∆)thenfij←f¯ij−∆.</sup> else fij ← f<sup>¯</sup> ij. 

return f . 

Lemma 4.4. The subroutine Adjust(∆, f, F ) is well-defined and correct: it returns a (∆, F )- feasible pseudoflow with (f, π) satisfying (9). Further, Ex(f ) ≤ Ex( f<sup>¯</sup> ) + mN ∆. 

Finally, we say that a set F ⊆ E is linear acyclic, if F does not contain any undirected cycles of linear arcs (that is, no cycle in F may consist of linear arcs and their reverse arcs). We shall maintain that the set of revealed arcs, F is linear acyclic. 

This notion is motivated by the following: assume there exists a cycle consisting of linear arcs and their reverses. Given an F -pseudoflow, we could modify it by sending an arbitrary amount of flow around this cycle. Hence we would not be able to derive our proximity result Lemma 5.6 and Lemma 5.4 that relies on it. On the other hand, we can pick an arbitrary arc on a cycle of linear arcs, remove it from F , an reroute its entire flow on the rest of the cycle. 

### 4.2 Subroutine assumptions 

Given the set F ⊆ F<sup>∗</sup> of revealed arcs, we will try to find out whether F already contains the support of an optimal solution. This motivates the following definition. We say that the (not necessarily nonnegative) vector x : E → R is F -tight, if xij = 0 whenever ij ∈/ F and there exists a potential vector π : V → R with 



14

<!-- page 15 -->

For example, any optimal solution is F<sup>∗</sup> -tight by Lemma 4.1. Notice that an F -tight vector f is not necessarily F -optimal as (7) might be violated for edges in Ef<sup>F\ ←→</sup> F and also since Exb(f ) > 0 is allowed (note that ρf ≡ b is equivalent to Exb(f ) = 0). Conversely, an F -optimal vector is not necessarily F -tight as it can be nonzero on E \ F . 

Given F and some node demands<sup>ˆ</sup> b : V → R, we would like to find an F -tight x with Exˆb(x) = 0. This is equivalent to finding a feasible solution (x, π) to the following system: 



Let us define the discrepancy Dˆb(F ) of F as the maximum of |<sup>�</sup> i∈K<sup>ˆbi|overundirectedconnected</sup> components K of F . A trivial necessary condition for solvability is Dˆb(F ) = 0: indeed, summing up the second set of equalities for a component K, we obtain 0 =<sup>�</sup> i∈K<sup>ˆbi.</sup> 

Oracle 2. Assume we have a subroutine Trial(F,<sup>ˆ</sup> b) so that for any linear acyclic F ⊆ E and any vector<sup>ˆ</sup> b : V → R satisfying Dˆb(F ) = 0, it delivers an F -tight solution x to (11) with ρx ≡<sup>ˆ</sup> b in strongly polynomial running time ρT (n, m). 

For quadratic cost functions and also for Fisher markets, this subroutine can be implemented by solving simple systems of equations (for quadratic, this was already outlined in Section 1.2). 

Consider now an F -tight vector f , and let 



Recall the definition (8) of the edge set Ef<sup>F(∆).As fis assumed to be F-tight and therefore fij> 0</sup> only if ij ∈ F , we get that Ef<sup>F(∆)=E ∪←−</sup> F . Consequently, Ef<sup>F(∆)isindependentofthevalueof</sup> ∆. Because of continuity, this infimum is actually a minimum whenever the set is nonempty. If f is not (∆, F )-feasible for any ∆, then let errF (f ) = ∞. f is F -optimal if and only if f is a feasible flow (that is, Exb(f ) = 0) and errF (f ) = 0. Oracle 3. Assume a subroutine Error(f, F ) is provided, that returns errF (f ) for any F -tight vector f in strongly polynomial running time ρE(n, m). Further, if err∅(0) = ∞, then (P) is unbounded. 

This subroutine seems significantly harder to implement for the applications: we need to solve a minimum cost-to-time ratio cycle problem for quadratic costs and all pairs shortest paths for the Fisher markets. 

Having formulated all necessary assumptions, we are finally in the position to formulate the main result of the paper. 

Theorem 4.5. Assume Oracles 1-3 are provided and (⋆) holds for the problem (P) in a network on n nodes and m arcs, mN among them having nonlinear cost functions. Let ρT (n, m) and ρE(n, m) denote the running time of Oracle 2 and Oracle 3, and let ρS(n, m) be the running time needed for a single shortest path computation for nonnegative arc lengths. Then an exact optimal solution can be found in O((n + mN )(ρT (n, m) + ρE(n, m)) + (n + mN )<sup>2</sup> ρS(n, m) log m) time. 

This gives an O(m<sup>4</sup> log m) algorithm for quadratic convex objectives. For Fisher markets, we obtain O(n<sup>4</sup> + n<sup>2</sup> (m + n log n) log n) running time for linear and O(mn<sup>3</sup> + m<sup>2</sup> (m + n log n) log m) for spending constraint utilities. 

15

<!-- page 16 -->

### 4.3 Description of the enhanced algorithm 

Algorithm 4 Algorithm Enhanced Convex Flow Error(0, ∅); f ← 0; ∆ ← max{err∅(0), Exb(0)/(2n + mN )}; F ←∅; repeat //∆-phase do //main part S(∆) ←{i ∈ V : ρf (i) − bi ≥ ∆}; T (∆) ←{i ∈ V : ρf (i) − bi ≤−∆}; P ← shortest s − t path in Ef<sup>F(∆)forthecostC</sup> ij<sup>′(fij+ ∆)withs ∈S(∆),t ∈T(∆);</sup> send ∆units of flow on P from s to t; while S(∆), T (∆)̸ = ∅; Extend(∆, f, F ); if (F was extended) and (Db(F ) ≤ ∆) then Trial-and-Error(F ) else Adjust(∆/2, f, F ); ∆ ← ∆/2; 

Subroutine Extend(∆, f, F ) 

for all ij ∈ E \ F , fij > (2n + m + 1)∆ do if F ∪{ij} is linear acyclic then F ← F ∪{ij} else P ← path of linear arcs in<sup>←→</sup> F between i and j; send fij units of flow on P from i to j; fij ← 0; 

Algorithm 4 starts with f = 0, ∆= max{err∅(0), Exb(0)/(2n + mN )} and F = ∅. The algorithm consists of ∆-phases. In the ∆-phase, we shall maintain a linear acyclic revealed arc set F ⊆ F<sup>∗</sup> , and a (∆, F )-feasible F -pseudoflow f . The algorithm will always terminate during the subroutine Trial-and-Error. 

The main part of the ∆-phase is the same as in the Basic algorithm. Let S(∆) = {i ∈ V : ρf (i) − bi ≥ ∆} and T (∆) = {i ∈ V : ρf (i) − bi ≤−∆}. As long as S(∆)̸ = ∅, T (∆)̸ = ∅, send ∆ units of flow from a node s ∈ S(∆) to a node t ∈ T (∆) on a shortest path in Ef<sup>F(∆)withrespect</sup> to the cost function Cij<sup>′(fij +∆).(The existenceofsuch apath Pis guaranteedby our assumption</sup> that the graph G = (V, E) is strongly connected.) 

After the main part (the sequence of path augmentations) is finished, the subroutine Extend(∆, f, F ) adds new arcs ij ∈ E \ F with fij > (2n + m + 1)∆to F maintaining the linear acyclic property. This is achieved as follows: we first add all nonlinear such arcs to F . We add a linear arc to F if it does not create any (undirected) cycles in F . If adding the linear arc ij would create a cycle, we do not include it in F , but reroute the entire flow from ij using the (undirected) path in F between i and j. 

If no new arc enters F , then we perform Adjust(∆/2, f, F ) and move to the next scaling phase with the same f and set the scaling factor to ∆/2. This is done also if F is extended, but it has a high discrepancy: Db(F ) > ∆. 

Otherwise, the subroutine Trial-and-Error(F ) determines the next f and ∆. Based on the arc set F , we find a new F -pseudoflow f and scaling factor at most ∆/2. The subroutine may also 

16

<!-- page 17 -->

terminate with an F -optimal solution, which enables us to find an optimal solution to (P) by a maximum flow computation due to Lemma 4.3. Theorem 5.5 will show that this is guaranteed to happen within a strongly polynomial number of steps. 

#### The Trial-and-Error subroutine 

The subroutine assumes that the discrepancy of F is small: Db(F ) ≤ ∆. 

Step 1. First, modify b to<sup>ˆ</sup> b: in each (undirected) component K of F , pick a node j ∈ K and change bj by −<sup>�</sup> i∈K<sup>bi;leaveallotherbivaluesunchanged.ThuswegetaˆbwithDˆ</sup> b<sup>(F)=0.</sup> Trial(F,<sup>ˆ</sup> b) returns an F -tight vector f<sup>ˆ</sup> . 

Step 2. Call the subroutine Error( f, F<sup>ˆ</sup> ). If b =<sup>ˆ</sup> b and errF ( f<sup>ˆ</sup> ) = 0, then f<sup>ˆ</sup> is F -optimal. An optimal solution to (P) can be found by a single maximum flow computation, as described in the proof of Lemma 4.3. In this case, the algorithm terminates. If errF ( f<sup>ˆ</sup> ) ≥ ∆/2, then keep the original f , perform Adjust(∆/2, f, F ) and go to the next scaling phase with scaling factor ∆/2. Otherwise, set f = f<sup>ˆ</sup> and define the next scaling factor as 



## 5 Analysis 

The details how the shortest path computations are performed will be discussed in Section 5.1; in the following analysis, we assume it can be efficiently implemented. At the initialization, err∅(0) must be finite or the problem is unbounded as assumed in Oracle 3. 

Trial-and-Error replaces f by f<sup>ˆ</sup> if errF ( f<sup>ˆ</sup> ) ≤ ∆/2 and keeps the same f otherwise. The first case will be called a successful trial, the latter is unsuccessful. The following is (an almost identical) counterpart of Lemma 3.2. 

Lemma 5.1. (i) In the main part of the ∆-phase, the F -pseudoflow f is an integer multiple of ∆ on each arc ij ∈ E \ F , and consequently, Ef<sup>F(∆) = E</sup> f<sup>F.</sup> 

- (ii) (∆, F )-feasibility is maintained in the main part and in subroutine Extend(∆, f, F ). 

- (iii) At the beginning of the main part, Ex(f ) ≤ (2n + mN )∆, and at the end, Ex(f ) ≤ n∆. 

- (iv) The main part consists of at most 2n + mN flow augmentation steps. 

- (v) The scaling factor ∆ decreases by at least a factor of 2 between two ∆-phases. 

Proof. For (i), f is zero on every arc in E \ F at the beginning of the algorithm and after every successful trial. In every other case, the previous phase had scaling factor 2∆, and thus by induction, the flow is an integer multiple of 2∆at the end of the main part of the 2∆-phase, a property also maintained by Extend(2∆, f, F ). The 2∆-phase finishes with Adjust(∆, f, F ), possibly modifying the flow on every arc by ±∆. In the main part of the ∆-phase, the shortest path augmentations also change the flow by ±∆. This implies Ef<sup>F(∆) = E</sup> f<sup>F.</sup> 

For (ii), P is a shortest path if there exists a potential π satisfying (9) with πj −πi = Cij<sup>′(fij+∆)</sup> on each arc ij ∈ P (see also Section 5.1). We show that when augmenting on the shortest path P , (9) is maintained with the same π. If ij, ji ∈/ P , then it is trivial as the flow is left unchanged on ij. Consider now an arc ij ∈ P ; the next argument applies both if ij is a forward or a reverse arc. The new flow value will be fij + ∆, hence we need πj − πi ≤ Cij<sup>′(fij+2∆),obviousas</sup> Cij<sup>′ismonotonelyincreasing.Wenextverify(9)forthebackwardarcji∈E</sup> f<sup>F(∆).Thisgives</sup> 

17

<!-- page 18 -->

πi − πj ≤ Cji<sup>′((fji−∆) + ∆),thatisequivalenttoC</sup> ij<sup>′(fij)≤πj−πi,againaconsequenceof</sup> monotonicity. 

F contains a directed In subroutine Extend, we reroute the flow fij from a linear arc ij if<sup>←→</sup> path P from i to j. This cannot affect feasibility since the Cij<sup>′’sareconstantonlineararcs.Also</sup> note that arcs in<sup>←→</sup> F have infinite residual capacities. 

For (iii), Ex(f ) ≤ n∆as the main part terminates with either S(∆) = ∅ or T (∆) = ∅. Lemma 4.4 shows that Adjust(∆/2, f, F ) increases the excess by at most mN ∆/2. Consequently, Ex(f ) ≤ (2n + mN )(∆/2) at the beginning of the ∆/2-phase. 

The other possible case is that a successful trial replaces ∆by ∆next. By definition, the new excess is at most (2n + mN )∆next. 

Further, (iii) implies (iv), as each flow augmentation decreases Ex(f ) by ∆. Finally (v) is straightforward if the next value of the scaling factor is set as ∆/2. This is always the case, except if Trial-and-Error is called and errF ( f<sup>ˆ</sup> ) ≤ ∆/2, when the next scaling factor is set as the maximum of errF ( f<sup>ˆ</sup> ) and Exb( f<sup>ˆ</sup> )/(2n + mN ). We show that this second term is also at most ∆/2. Indeed, f<sup>ˆ</sup> was obtained by Trial(F,<sup>ˆ</sup> b), and therefore ρf ˆ(i) − bi =<sup>ˆ</sup> bi − bi ≤ ∆due to the definition of<sup>ˆ</sup> b and Db(F ) ≤ ∆. It follows that Exb( f<sup>ˆ</sup> ) ≤ n∆, and thus Exb( f<sup>ˆ</sup> )/(2n + mN ) < ∆/2. 

Lemma 5.2. F ⊆ F<sup>∗</sup> holds in each step of the algorithm. 

Proof. The proof is by induction. A new arc ij may enter F if fij > (2n + m + 1)∆after the main part of the ∆-phase. We shall prove that fij<sup>∗>0forsomeF-optimalsolutionf ∗,andthus</sup> Lemma 4.3 gives ij ∈ F<sup>∗</sup> . 

After the phase when ij entered, let us continue with the following modified algorithm: do not extend F and do not perform Trial-and-Error anymore, but always choose the next scaling factor as ∆/2, and keep the algorithm running forever. (This is almost the same as the Basic algorithm, with the difference that we have a revealed arc set F .) 

Let ∆0 = ∆and ∆t = ∆/2<sup>t</sup> denote the scaling factor in the t’th phase of this algorithm (with phase 0 corresponding to the ∆-phase). Consider any ∆t-phase (t ≥ 1). The flow is modified by at most (2n + mN )∆t during the main part by Lemma 5.1(iv) and by ∆t/2 in Adjust(∆t/2, f, F ), amounting to a total modification ≤ (2n + mN +<sup>1</sup> 2<sup>)∆t.Consequently,thetotalmodificationinthe</sup> ∆t phase and all later phases is bounded by (2n + mN +<sup>1</sup> 2<sup>) �</sup> k<sup>∞</sup> =t<sup>∆k≤2(2n + m +</sup> 2<sup>1)∆t.</sup> We may conclude that when running forever, the flow f converges to an F -optimal solution f<sup>∗</sup> . Indeed, let f<sup>(t)</sup> denote the F -pseudoflow at the end of the t’th phase. By the above observation, ||f<sup>(t)</sup> − f<sup>(t′)</sup> ||∞ ≤ 2(2n + m +<sup>1</sup> 2<sup>)∆tforanyt′≥t≥0.Consequently,oneveryarcij∈E,the</sup> sequence fij<sup>(t)converges;letf ∗denotethelimit.Weclaimthef ∗isF-optimal.</sup> 

Firstly, f<sup>∗</sup> is clearly an F -pseudoflow. Property (7) is equivalent to the property that Ef<sup>Fdoes</sup> not contain any negative cycle w.r.t. Cij<sup>′(fij).ThisfollowsfromthefactthatE</sup> f<sup>F(∆t)doesnot</sup> contain any negative cycle w.r.t. Cij<sup>′(f (</sup> ij<sup>t))duetothe(∆t, F)-feasibilityoff (t).Finally,Exb(f ∗) =</sup> limt→∞ Exb(f<sup>(t)</sup> ) ≤ limt→∞ n∆<sup>t</sup> = 0, and therefore Exb(f<sup>∗</sup> ) = 0. 

To finish the proof, we observe that fij<sup>∗>0.Indeed,fij>(2n+m +1)∆afterthemain</sup> part of the ∆-phase, and hence fij > (2n + m +<sup>1</sup> 2<sup>)∆attheendofthe∆-phase(afterperforming</sup> Adjust(∆/2, f, F )). By the above argument, the total change in all later phases is ≤ 2(2n + m + 12<sup>)∆1= (2n + m +</sup> 2<sup>1)∆,yieldingthedesiredconclusion.</sup> 

Recall the characterization of arcs to free and restricted. Free arcs are differentiable on the entire R, whereas for a restricted arc ij, we have Cij<sup>′(α)=−∞forα<0.Thereforewehaveto</sup> avoid the flow value becoming negative even if ij ∈ F for a restricted arc. 

18

<!-- page 19 -->

Claim 5.3. fij ≥ 0 holds for every restricted arc ij during the entire algorithm, even if ij ∈ F . 

Proof. fij ≥ 0 holds at the initialization; consider the first ∆-phase when fij < 0 is attained. This can happen during a path augmentation or in the Adjust subroutine (Extend may not modify fij as ij is a nonlinear arc). In case of a path augmentation, ji is contained on the shortest path P , and therefore πj − πi = Cij<sup>′(fij−∆)mustholdforapotentialπ(seetheproofofLemma5.1).</sup> This is a contradiction as fij − ∆ < 0 and thus Cij<sup>′(fij −∆) = −∞.Asimilarargumentworksfor</sup> Adjust. 

Lemma 5.4. When Trial-and-Error(F ) is performed in the ∆-phase, errF ( f<sup>ˆ</sup> ) ≤ 6(m + 1)<sup>2</sup> ∆ holds. 

This lemma is of key importance. Before proving it, we show how it provides the strongly polynomial bound. The main idea is the following: in Trial-and-Error(F ), we replace f by f<sup>ˆ</sup> and ∆by a new value instead of ∆/2 in case errF ( f<sup>ˆ</sup> ) < ∆/2; otherwise, we ignore f<sup>ˆ</sup> and proceed to the next phase as usual. Whereas errF ( f<sup>ˆ</sup> ) ≥ ∆/2 is possible, the lemma gives an upper bound in terms of ∆. Note also that the output of the subroutine Trial-and-Error(F ) depends only on the revealed arc set F . Consequently, if we had errF ( f<sup>ˆ</sup> ) ≥ ∆/2, then by the time the scaling factor reduces to a smaller value ∆<sup>′</sup> such that 6(m + 1)<sup>2</sup> ∆<sup>′</sup> < ∆/2, the set F must have been extended. 

Theorem 5.5. The enhanced algorithm terminates in at most O((n + mN ) log m) scaling phases. 

Proof. The set of revealed arcs can be extended at most mN + n − 1 times, since there can be at most (n − 1) linear arcs because of the linear acyclic property. We shall show that after any ∆-phase, a new arc is revealed within 2⌈log2 T ⌉ phases, for T = 24(m + 1)<sup>2</sup> . 

As ∆decreases by at least a factor of two between two phases, after ⌈log2 T ⌉ steps we have ∆T ≤ ∆/T . Assume that in the ∆T phase, we still have the same revealed arc set F as in the ∆-phase. Case I. Db(F ) > ∆. At the end of the main part of the ∆T -phase, Db(F ) > 24(m + 1)<sup>2</sup> ∆T . Thus there is an undirected connected component K of F with |<sup>�</sup> i∈K<sup>bi|>24(m + 1)2∆T .Letρf(K)</sup> denote the total f value on arcs entering K minus the value on arcs leaving K, that is, 

We have 



The last part is derived from the simple inequality |β+α<sup>+</sup> +α<sup>−</sup> | ≥|β|−γ, whenever α<sup>+</sup> , α<sup>−</sup> , β, γ ∈ R with −γ ≤ α<sup>−</sup> ≤ 0 ≤ α<sup>+</sup> ≤ γ. In our setting, β =<sup>�</sup> i∈K<sup>bi,α+=�</sup> i∈K<sup>max{ρf(i)−bi, 0},</sup> α<sup>−</sup> =<sup>�</sup> i∈K<sup>min{ρf(i) −bi, 0},andγ= Exb(f).Theconditionsholdsince</sup> 



For the second equality, note that<sup>�</sup> 



19

<!-- page 20 -->

Consequently, there must be an arc ij entering or leaving K with fij > (2n + m + 1)∆T , a contradiction as at least one such arc must have been added to F in Extend(∆T , f, F ). Note that the first such arc examined during Extend(∆T , f, F ) does keep the linear acyclic property as it connects two separate connected components of F . 

Case II. Db(F ) ≤ ∆. We may assume that either we are at the very beginning of the algorithm with F = ∅, or in a phase when F just has been extended; otherwise, we could consider an earlier phase with this property. We can interpret the initial solution 0 and initial ∆as the output of Trial-and-Error(∅). 

Case IIa. Db(F ) > ∆T . The argument of Case I, applied for ∆T instead of ∆, shows that within ⌈log2 T ⌉ phases after the ∆T phase, F shall be extended, showing that a new arc was revealed within 2⌈log2 T ⌉ phases after the ∆-phase. 

Case IIb. Db(F ) ≤ ∆T . Recall the assumption that F has not changed between phases ∆ and ∆T , and thus Db(F ) has not changed its value either. Let us apply the analysis of the Trialand-Error subroutine for the ∆T -phase. (Even if the subroutine is not actually performed, its analysis is valid provided that Db(F ) ≤ ∆T .) 

Let f<sup>ˆ</sup> be the arc set found by Trial(F,<sup>ˆ</sup> b). Let us assume that b is modified to<sup>ˆ</sup> b always the same way for the same F ; with this assumption, the output of the subroutine is the same whether called in the ∆or in the ∆T -phase. In the event of an unsuccessful trial in the ∆-phase, ∆/2 ≤ errF ( f<sup>ˆ</sup> ). Using Lemma 5.4 for the ∆T -phase, 



a contradiction. On the other hand, if we had a successful trial in the ∆-phase, then ∆T ≤ 2∆next/T , as ∆T is the scaling factor T − 1 phases after the ∆next-phase. Lemma 5.4 and Exb( f<sup>ˆ</sup> ) ≤ nDb(F ) ≤ n∆T together yield 



a contradiction again. 

Some preparation is needed to prove Lemma 5.4. We note that the linear acyclic property is important due to the following lemma; if F may contains undirected cycles of linear arcs, the claim is not true. 

Lemma 5.6. For a linear acylic arc set F ⊆ E, let x and y be two F -tight vectors. Then ||x−y||∞ ≤ ||ρx − ρy||1 holds. 

Proof. First, we claim that the difference graph Dx,y = (V, Ex,y) is acyclic. Indeed, if there existed a cycle C ⊆ Ex,y, then we get 0 =<sup>�</sup> ab∈C<sup>C</sup> ab<sup>′(xab) = �</sup> ab∈C<sup>C</sup> ab<sup>′(yab)asintheproof ofLemma4.1.</sup> Since xab > yab for every ab ∈ C, this is only possible if all arcs of C are linear (⋆), contradicting the linear acyclic property of F . (Note that Ex,y ⊆<sup>←→</sup> F , since by definition, every F -tight vector is supported on F ). 

Define the function z by zij = xij − yij > 0 for ij ∈ Ex,y (again with the convention xji = −xij, yji = −yij if ij ∈ E). ρz ≡ ρx − ρy, therefore we have to prove zij ≤||ρz||1 for ij ∈ Ex,y. This property indeed holds for every positive z with acyclic support. 

Consider a reverse topological ordering v1, . . . , vn of V , where vavb ∈ Ex,y implies a > b. For the arc ij ∈ Ex,y, let i = vt′ and j = vt (t<sup>′</sup> > t). Let Vt = {v1, . . . , vt}. Vt is a directed cut in Ex,y, thus 



20

<!-- page 21 -->

As z is positive on all arcs, this implies zvavb ≤<sup>�</sup> p≤t<sup>ρz(vp) ≤||ρz||1for allsucharcs,in particular,</sup> for ij. 

Claim 5.7. If f and f<sup>ˆ</sup> are F -pseudoflows with f<sup>ˆ</sup> ij = 0 for ij ∈ E \ F , and f is (∆, F )-feasible, then f<sup>ˆ</sup> is (∆+ ||f − f<sup>ˆ</sup> ||∞, F )-feasible. 

Proof. There is a potential π so that f and π satisfy (9), that is, πj −πi ≤ Cij<sup>′(fij+∆) if ij∈E</sup> f<sup>F(∆).</sup> For α = ||f − f<sup>ˆ</sup> ||∞, we have fij + ∆ ≤ f<sup>ˆ</sup> ij + ∆+ α. Consequently, (9) is satisfied for ( f<sup>ˆ</sup> ij, π) and ∆+ α for every arc in Ef<sup>F(∆).</sup> By the assumption that f<sup>ˆ</sup> is zero outside F , we have Ef<sup>F</sup> ˆ<sup>(∆+ α) =E ∪←−</sup> F ⊆ Ef<sup>F(∆)andthus</sup> the claim follows. 

Proof of Lemma 5.4. When Trial-and-Error is applied, f is (∆, F )-feasible with some potential π and Exb(f ) ≤ n∆. We claim that there is an F -tight f<sup>¯</sup> so that |f<sup>¯</sup> ij − fij| ≤ ∆for every ij ∈ F , and Exb( f<sup>¯</sup> ) ≤ (2n + m + 2)m∆. 

Indeed, (∆, F )-feasibility gives 



If ij is a free arc (that is, differentiable on the entire R), then Cij<sup>′iscontinuous,sotheremustbe</sup> a value fij − ∆ ≤ β ≤ fij + ∆with Cij<sup>′(β) = πj−πi.Thisalsoholdsifijisarestrictedarc,since</sup> by Claim 5.3, fij ≥ 0 and Cij<sup>′iscontinuouson(max{0, fij−∆}, fij+ ∆),andC</sup> ij<sup>′(0)=−∞.Let</sup> us set f<sup>¯</sup> ij = β. This increases Exb(f ) by at most |F |∆. 

Let us set f<sup>¯</sup> ij = 0 for ij ∈ E \ F . Note that fij ≤ (2n + m + 1)∆if ij ∈/ F (every arc with fij > (2n + m + 1)∆is either added to F or is modified to fij = 0 in the subroutine Extend). Further, Exb(f ) ≤ n∆, and thus we obtain an F -tight f<sup>¯</sup> with 



On the other hand, Exb( f<sup>ˆ</sup> ) ≤ nDb(F ) ≤ n∆, since Exˆb( f<sup>ˆ</sup> ) = 0 and<sup>ˆ</sup> b is obtained from b by modifying certain values by ≤ Db(F ). Consequently, 

||ρf ¯ − ρf ˆ||1 ≤||ρ ¯f − b||1 + ||ρ ˆf − b||1 = 2Exb( f<sup>¯</sup> ) + 2Exb( f<sup>ˆ</sup> ) ≤ 2(2n + m + 3)m∆ ≤ 6m(m + 1)∆. 

Applying Lemma 5.6 for x = f<sup>¯</sup> and y = f<sup>ˆ</sup> gives ||f<sup>ˆ</sup> − f<sup>¯</sup> ||∞ ≤ 6m(m + 1)∆. We also have ||f − f<sup>¯</sup> ||∞ ≤ (2n + m + 1)∆ ≤ (3m + 1)∆by the construction, and therefore 



Applying Claim 5.7 for f and f<sup>ˆ</sup> we conclude that f<sup>ˆ</sup> is 6(m +1)<sup>2</sup> ∆-feasible; recall that f was (∆, F ) feasible when we applied Trial-and-Error. 

Theorem 5.8. Let ρS(n, m) be the running time needed for one shortest path computation for nonnegative lengths. Then the running time of the algorithm is bounded by 



Proof. By Theorem 5.5, there are at most (n + mN ) log m scaling phases, each dominated by O(n + mN ) shortest path computations. The subroutine Trial-and-Error is performed only when F is extended, that is, at most n + mN times, and comprises the subroutines Trial and Error. 

21

<!-- page 22 -->

### 5.1 Shortest path computations 

For the sake of efficiency, we shall maintain a potential vector π during the entire algorithm such that (f, π) satisfies the condition (9) on (∆, F )-feasibility. 

For the initial ∆value, ∆ ≥ err∅(0), and the latter value is computed by Error(0, ∅). This means that f = 0 is (∆, ∅)-feasible. Similarly, after every successful trial we have a new flow f<sup>ˆ</sup> computed by Error(f, F ) and new scaling factor value ∆next ≥ errF ( f<sup>ˆ</sup> ). In the applications, this subroutine will also return a potential vector π such that (f, π) satisfies (9). Alternatively, such a potential vector may be obtained by the standard label correcting algorithm (see [1, Chapter 5.5]), since it is a dual proof of the fact that the graph Ef<sup>F(∆)containsno</sup> negative cycles with respect to the cost function Cij<sup>′(fij+ ∆);wehaveaccesstothesevaluesvia</sup> the value oracle (Oracle 1). 

In the main part of the ∆-phase, we may apply a variant of Dijkstra’s algorithm (see [1, Chapter 4.5]) to compute shortest paths. This needs a nonnegative cost function, but instead of the original Cij<sup>′(fij+ ∆)thatmaytakenegativevalues,weshalluseC</sup> ij<sup>′(fij+ ∆) −πj+ πi,anonnegative</sup> function by (9); the set of shortest paths is identical for the two costs. This subroutine can be implemented by updating the potentials π, so that (∆, F )-feasibility is maintained, and we obtain Cij<sup>′(fij +∆) = πj −πion every arc of every shortest path.For the sake of completeness, we describe</sup> this subroutine in the Appendix. 

As shown in the proof of Lemma 5.1(ii), once we have a potential π such that Cij<sup>′(fij+ ∆)=</sup> πj − πi on every arc of a shortest path P , then sending ∆-units of flow on P maintains (9) for (f, π). It is also maintained in Extend(∆, f, F ) since flow values are modified only on arcs with Cij<sup>′constant.Finally,Adjust(∆/2, f, F)modifiestheflowsothat(9)ismaintainedforthesame</sup> π and ∆/2 by Lemma 4.4. 

Let us now explore the relation to Oracle 1. In both applications, we shall verify that the subroutine Trial-and-error returns a rational flow vector f and a rational value ∆. Since flow will always be modified in units of ∆in all other parts of the algorithm, we may conclude that a rational f will be maintained in all other parts. Under Oracle 1(a) (i.e., quadratic objectives), we shall maintain a rational potential vector π, while under Oracle 1(b) (i.e., Fisher markets), we shall maintain the rationality of the e<sup>πi</sup> values; during the computations, we shall use the representation of these values instead of the original π. For this aim, we will use a multiplicative variant of Dijkstra’s algorithm, also described in the Appendix. We shall also verify that in the corresponding applications, the subroutine Error(f, F ) returns a potential vector π so that (f, π) satisfies (9), with the πi or the e<sup>πi</sup> values being rational, respectively. 

Finally, it is easy to verify that whereas we are working on a transformed uncapacitated instance, we may use the complexity bound of the original instance, as summarized in the following remark. 

Remark 5.9. A shortest path computation can be performed in time ρS(n, m) = O(m + n log n) using Fibonacci heaps, see [9]. Recall that the original problem instance was on n<sup>′</sup> nodes and m<sup>′</sup> arcs, and it was transformed to an uncapacitated instance on n = n<sup>′</sup> + m<sup>′</sup> nodes and m = 2m<sup>′</sup> arcs. However, as in Orlin’s algorithm [29], we can use the bound O(m<sup>′</sup> + n<sup>′</sup> log n<sup>′</sup> ) instead of O(m<sup>′</sup> + m<sup>′</sup> log n<sup>′</sup> ) because shortest path computations can be essentially performed on the original network. 

22

<!-- page 23 -->

## 6 Applications 

### 6.1 Quadratic convex costs 

Assume that Cij(α) = cijα<sup>2</sup> + dijα for each ij ∈ E, with cij ≥ 0. This clearly satisfies the assumption in Oracle 1(i) since Cij<sup>′(α) = 2cijα + dij.Also,(⋆)issatisfied:ijislinearifcij= 0.</sup> The subroutine Trial(F, b) can be implemented by solving a system of linear equations. 



The conditions in Oracle 2 is verified by the next claim. 

Lemma 6.1. Let F be linear acyclic (that is, there is no undirected cycle of arcs with cij = 0) with Db(F ) = 0. Then (13) is feasible and a solution can be found in ρT (n, m) = O(n<sup>2.37</sup> + m) time. 

Proof. Clearly, we can solve the system separately on different undirected connected components of F . In the sequel, let us focus on a single connected component; for simplicity of notation, assume this component is the entire V . 

Consider first the case when all arcs are linear. Then we can solve the equalities corresponding to edges and nodes separately. As F is assumed to be linear acyclic, it forms a tree. If we fix one πj value arbitrarily, it determines all other πi values by moving along the edges in the tree. The xij’s can be found by solving a flow problem on the same tree with the demands bi. This is clearly feasible by the assumption Db(F ) = 0, that is,<sup>�</sup> i∈V<sup>bi= 0 (note that we do not have nonnegativity</sup> constraints on the arcs). Both tasks can be performed in linear time. 

Assume next both linear and nonlinear arcs are present, and let T be an undirected connected component of linear arcs. As above, all πj − πi values for i, j ∈ T are uniquely determined. If there is a nonlinear arc ij ∈ F with i, j ∈ T , then xij = (πj − πi − dij)/(2cij ) = α is also uniquely determined. We can remove this edge by replacing bi by bi + α and bj by bj − α. Hence we may assume that the components of linear arcs span no nonlinear arcs. 

Next, we can contract each such component T to a single node t by setting bt =<sup>�</sup> i∈T<sup>biand</sup> modifying the dij values on incident arcs as follows. Let t correspond to a fixed node in T , and consider an arc with i ∈ T , j ∈/ T . Let α denote the sum of dab values on the t − i path in T ; let us add α to dij. Similarly for an arc ij entering T we must subtract the sum of the costs on the t − j path from dij. A solution to the contracted problem can be easily extended to the original instance. 

For the rest, we can assume all arcs are nonlinear, that is, cij > 0 for all ij ∈ F . Let A be the node-arc incidence matrix of F : Ai,ij = −1, Ai,ji = 1 for all ij ∈ F , and all other entries are 0. Let C be the |F | × |F | diagonal matrix with Cij,ij = −2cij. (13) can be written in the form 



This can be transformed into 



23

<!-- page 24 -->

1 → where L is the weighted Laplacian matrix with Lii =<sup>�</sup> j:ij∈<sup>←</sup> F 2cij<sup>,Lij= Lji= −</sup> 2c<sup>1</sup> ij<sup>ifij∈Fand</sup> Lij = 0 otherwise, and b<sup>′</sup> is an appropriate vector with<sup>�</sup> i∈V<sup>b</sup> i<sup>′= 0.</sup> 

The main task is to solve the system Lπ = b<sup>′</sup> . It is well-know (recall that V is assumed to be a single connected component) that L has rank |V | − 1 and the system is always feasible whenever �i∈V<sup>b</sup> i<sup>′=0.AsolutioncanbefoundinO(n2.37)time[3].Allpreviouslydescribedoperations</sup> (eliminating nonlinear arcs spanned in components of linear arcs, contracting components of linear arcs) can be done in O(m) time, hence the bound ρT (n, m) = O(n<sup>2.37</sup> + m). 

To implement Error(f, F ), we have an F -tight vector f , and we need to find the minimum ∆-value such that there exists a π potential with 



We show that this can be reduced to the minimum-cost-to-time ratio cycle problem, defined as follows (see [1, Chapter 5.7]). In a directed graph, there is a cost function pij and a time τij ≥ 0 associated with each arc. The aim is to find a cycle C minimizing (<sup>�</sup> ij∈C<sup>pij)/(�</sup> ij∈C<sup>τij).A strongly</sup> polynomial algorithm was given by Megiddo [23, 24] that solves the problem in min{O(n<sup>3</sup> log<sup>2</sup> n), O(n log n(n<sup>2</sup> + m log log n))} time. The problem can be equivalently formulated as 



Our problem fits into this framework with pij = 2cijfij + dij and τij = 2cij. In (15), the optimal µ value is −∆. However, [23] defines the minimum ratio cycle problem with τij > 0 for every ij ∈ E. This property is not essential for Megiddo’s algorithm, which uses a parametric search method for µ to solve (15) under the only (implicit) restriction that the problem is feasible. 

In our setting τij > 0 holds for nonlinear arcs, but τij = 0 for linear arcs. Also, there can be cycles C with<sup>�</sup> ij∈C<sup>τij= 0.(This canhappenevenifFislinearacyclic,asCcanbeanycyclein</sup> E ∪<sup>←−</sup> F .) If we have such a cycle C with<sup>�</sup> ij∈C<sup>pij< 0,then(15)isinfeasible.Ineveryothercase,</sup> the problem is feasible and thus Megiddo’s algorithm can be applied. 

For this reason, we first check whether there is a negative cycle with respect to the pij’s in the set of linear arcs in E ∪<sup>←−</sup> F . This can be done via the label correcting algorithm in O(nm) time ([1, Chapter 5.5]). If there exists one, then (14) is infeasible, thus errF (f ) = ∆= ∞, and (P) is unbounded as we can send arbitrary flow around this cycle. Otherwise, we have<sup>�</sup> ij∈C<sup>τij> 0for</sup> every cycle with<sup>�</sup> ij∈C<sup>pij< 0,andconsequently,thereexistsafinite∆satisfying(14).</sup> 

Consequently, ρT (n, m) = min{O(n<sup>3</sup> log<sup>2</sup> n), O(n log n(n<sup>2</sup> + m log log n))}. Theorem 5.8 gives the following running time bound. 

Theorem 6.2. For convex quadratic objectives on an uncapacitated instance on n nodes and m arcs, the algorithm finds an optimal solution in O(m(n<sup>3</sup> log<sup>2</sup> n + m log m(m + n log n))) time. For a capacitated instance, the running time can be bounded by O(m<sup>4</sup> log m). 

The bottleneck is clearly the m minimum-cost-to-time computations. As in Remark 5.9, it is likely that one can get the same running time O(m(n<sup>3</sup> log<sup>2</sup> n+m log m(m+n log n))) for capacitated instances via a deeper analysis of Megiddo’s algorithm. 

Let us verify that the algorithm is strongly polynomial. It uses elementary arithmetic operations only, and the running time is polynomial in n and m, according to the above theorem. It is left to verify requirement (iii) on strongly polynomial algorithms (see the Introduction): if all numbers in 

24

<!-- page 25 -->

the input are rational, then every number occurring in the computations is rational and is of size polynomially bounded in the size of the input. 

At the initialization and in every successful trial, we compute a new flow f by solving (13) as described in Lemma 6.1, and compute the new ∆and π values by Megiddo’s algorithm. These are strongly polynomial subroutines and return rational values of size polynomially bounded in the input. Namely, solving (13) requires first contracting components of linear arcs and modifying costs and demands by additive terms. In the contracted instance, we need to solve a system of linear equations by exact arithmetics. This can be done by maintaining that the sizes of numbers in the output are polynomially bounded in the input size, see e.g. [32, Chapter 3]. The new ∆and π are obtained using Megiddo’s strongly polynomial parametric search algorithm. It is immediate that ∆will be of polynomial encoding size, since it equals the cost-to-time ratio of a certain cycle, with both costs and times of polynomial encoding size. 

Consider now the phases between any two successful trials (or between the initialization and the first successful trial); the bound on the number of such phases is O(log m). The value of ∆ decreases by a factor of 2 at the end of each phases, and the value of f is modified by ±∆in path augmentations and by ±∆/2 in the Adjust subroutine. Consequently, the flow remains an integer multiple of ∆on the arcs ij ∈ E \ F up to the Adjust subroutine(see also Lemma 5.1(i)). On arcs ij ∈ F , it will be the sum of the value returned by Trial-and-Error, plus an integer multiple of ∆. The bound O(n + mN ) on the number of path augmentations, and the bound O(log m) on the number of phases guarantees that the numerators also remain polynomially bounded. 

### 6.2 Fisher’s market with linear utilities 

In the linear Fisher market model, we are given a set B of buyers and a set G of goods. Buyer i has a budget mi, and there is one divisible unit of each good to be sold. For each buyer i ∈ B and good j ∈ G, Uij ≥ 0 is the utility accrued by buyer i for one unit of good j. Let n = |B| + |G|; let E be the set of pairs (i, j) with Uij > 0 and let m = |E|. We assume that there is at least one edge in E incident to every buyer and to every good. 

An equilibrium solution consist of prices pj of the goods and allocations xij, so that (i) all goods are sold, (ii) all money of the buyers is spent, and (iii) each buyer i buys a best bundle of goods, that is, goods j maximizing Uij/pj. 

The classical convex programming formulation of this problem was given by Eisenberg and Gale [7]. Recently, Shmyrev [33] gave the following alternative formulation. The variable fij represents the money paid by buyer i for product j. 



Let us construct a network on node set B ∪ G ∪{t} as follows. Add an arc ij for every ij ∈ E, and an arc jt for every j ∈ G. Set bi = −mi for i ∈ B, bj = 0 for j ∈ G and bt =<sup>�</sup> i∈B<sup>mi.Let all lower</sup> arc capacities be 0 and upper arc capacities ∞. With pj representing the flow on arc jt, and fij the flow on arc ij, the above formulation is a minimum-cost flow problem with separable convex objective. (The arc jt is restricted, with extending the functions pj(log pj − 1) to take value 0 in 0 

25

<!-- page 26 -->

and ∞ on (−∞, 0). All other arcs are free; indeed, they are linear.) In this section, the convention pj = fjt shall be used for some pseudoflow f in the above problem. 

Let us justify that an optimal solution gives a market equilibrium. Let f be an optimal solution that satisfies (3) with π : B ∪ G ∪{t} → R. We may assume πt = 0. Cjt<sup>′(α)=log αimplies</sup> πj = − log pj. On each ij ∈ E we have πj − πi ≤− log Uij with equality if fij > 0. With βi = e<sup>πi</sup> , this is equivalent to Uij/pj ≤ βi, verifying that every buyer receives a best bundle of goods. 

Oracle 1(b) is a valid assumption, since the derivatives on arcs ij between buyers and goods are − log Uij, while on an arc jt it is log fjt. The property (⋆) is straightforward. 

Let us turn to Oracle 2. When the subroutine Trial is called, we transform b to<sup>ˆ</sup> b by changing the value at one node of each component K of F . For simplicity, let us always modify bt if t ∈ K, and on an arbitrary node for the other components. We shall verify the assumptions in Oracle 2 only for such<sup>ˆ</sup> b’s; the argument can easily be extended to arbitrary<sup>ˆ</sup> b (although it is not necessary for the algorithm). Let us call the component K containing t the large component. 

In Trial(F ), we want to find a potential π : B ∪ G ∪{t} → R ∪{∞}, money allocations fij for ij ∈ F , i ∈ B, j ∈ G, and prices pj = fjt for jt ∈ F such that 



We may again assume πt = 0. Let Pj = e<sup>−πj</sup> for j ∈ G and βi = e<sup>πi</sup> for i ∈ B. With this notation, Uij/Pj = βi for ij ∈ F . If jt ∈ F , then Pj = pj. 

Finding f and π can be done independently on the different components of F . For any component different from the large one, all edges are linear. Therefore we only need to find a feasible flow on a tree, and independently, Pj and βi values satisfying Uij/Pj = βi on arcs ij in this component. Both of these can be performed in linear time in the number of edges in the tree. Note that multiplying each Pj by a constant α > 0 and dividing each βi by the same α yields another feasible solution. 

Let T1, . . . , Tk be the components of the large component after deleting t. If Tℓ contains a single good j, then we set pj = Pj = 0 (πj = ∞). If Tℓ is nonsingular, then F restricted to Tℓ forms a spanning tree. The equalities Uij/Pj = βi uniquely define the ratio Pj/Pj′ for any j, j<sup>′</sup> ∈ G ∩ Tℓ. We have that pj = Pj and<sup>�</sup> i∈B∩Tℓ<sup>mi=�</sup> j∈G∩Tℓ<sup>pjbytheconstraintsonthebuyersinB ∩Tℓ</sup> and goods in G∩ Tℓ; note that<sup>ˆ</sup> bi = −mi for all buyers in B ∩ Tℓ. Hence the prices in Tℓ are uniquely determined. Then the edges in F simply provide the allocations fij. All these computations can be performed in ρT (n, m) = O(m) time. For Oracle 3, we show that Error(f, F ) can be implemented based on the Floyd-Warshall algorithm (see [1, Chapter 5.6]). Let π be the potential witnessing that f is (∆, F )-feasible. Assuming πt = 0, and using again the notation Pj = e<sup>−πj</sup> for j ∈ G and βi = e<sup>πi</sup> for i ∈ B, we get 



Furthermore, we have pj − ∆ ≤ Pj ≤ pj + ∆if pj > 0 and Pj ≤ ∆if pj = 0. 

26

<!-- page 27 -->

Let us now define γ : G × G → R as 



If no such i exists, define γjj′ = 0; let γjj = 1 for every j ∈ G. 

Claim 6.3. Assume we are given some Pj values, j ∈ G. There exists βi values (i ∈ B) satisfying (16) if and only if Pj′ ≥ Pjγjj′ holds for every j, j<sup>′</sup> ∈ G. 

Proof. The condition is clearly necessary by the definition of γjj′. Conversely, if this condition holds, setting βi = maxj∈G Uij/Pj does satisfy (16). 

If there is a directed cycle C with Πab∈C γab > 1, then f cannot be (∆, F )-feasible for any ∆. Otherwise, we may compute γ˜jj′ as the maximum of Πab∈P γab over all directed paths P in Ef<sup>Ffrom</sup> j to j<sup>′</sup> (setting the value 0 again if no such path exists). This can be done by the multiplicative version of the Floyd-Warshall algorithm in O(n<sup>3</sup> ) time (note that this is equivalent to finding all-pair shortest paths for − log γab). 

For (∆, F )-feasibility, we clearly need to satisfy 



Let us define ∆as the smallest value satisfying all these inequalities, that is, 



We claim that f is (∆, F )-feasible with the above choice. For each j ∈ G, let Pj = maxh∈G ˜γhj(ph − ∆). It is easy to verify that these P values satisfy Pj′ ≥ Pjγjj′, and pj − ∆ ≤ Pj ≤ pj + ∆. The condition (16) follows by Claim 6.3. 

The complexity of Error(f, F ) is dominated by the Floyd-Warshall algorithm, O(n<sup>3</sup> ) [8]. The problem is defined on an uncapacitated network, with the number of nonlinear arcs mN = |G| < n. Thus Theorem 5.8 gives the following. 

Theorem 6.4. For Fisher’s market with linear utilities, the algorithm finds an optimal solution in O(n<sup>4</sup> + n<sup>2</sup> (m + n log n) log n). 

The algorithm of Orlin [30] runs in O(n<sup>4</sup> log n) time, assuming m = O(n<sup>2</sup> ). Under this assumption, we get the same running time bound. 

To prove that the algorithm is strongly polynomial, let us verify the nontrivial requirement (iii) (see the Introduction). As discussed in Section 5.1, if the input is rational, we shall maintain that f , ∆and the e<sup>πi</sup> values are rational; the latter are used in the computations instead of the πi’s. At the initialization and in every successful trial, the subroutines described above are strongly polynomial and therefore return rational f , ∆and e<sup>πi</sup> values, of size polynomially bounded in the input (note that the e<sup>πi</sup> values above are denoted by Pi for i ∈ G and βi for i ∈ B, and e<sup>πt</sup> = 1). Between two successful trials, we can use the same argument as in Section 6.1 for quadratic costs: there are O(log m) such iterations, ∆is divided by two at the end of every phase, the path augmentations change f by ±∆and Adjust by ±∆/2. The multiplicative Dijkstra algorithm described in the Appendix also maintains rational e<sup>πi</sup> values of polynomial encoding length. 

27

<!-- page 28 -->

### 6.3 Fisher’s market with spending constraint utilities 

The spending constraint utility extension of linear Fisher markets was defined by Vazirani [37]. In this model, the utility of a buyer decreases as the function of the money spent on the good. Formally, for each pair i and j there is a sequence Uij<sup>1>U</sup> ij<sup>2>. . .>U</sup> ij<sup>ℓij</sup> > 0 of utilities with numbers L<sup>1</sup> ij<sup>, . . . , Lℓ</sup> ij<sup>j> 0.BuyeriaccruesutilityU 1</sup> ij<sup>foreveryunitofjhepurchasedbyspending</sup> the first L<sup>1</sup> ij<sup>dollarsongoodj,U</sup> ij<sup>2forspendingthenextL2</sup> ij<sup>dollars,etc.</sup> These ℓij intervals corresponding to the pair ij are called segments. ℓij = 0 is allowed, but we assume<sup>�</sup> j∈G<sup>ℓij>0</sup> for all i ∈ B and<sup>�</sup> i∈B<sup>ℓij> 0forallj∈G.Letn =|B| + |G|denotethetotalnumberofbuyers</sup> and goods, and m denote the total number of segments. Note that m > n<sup>2</sup> is also possible. No extension of the Eisenberg-Gale convex program is known to capture this problem. The existence of a convex programming formulation is left as an open question in [37]. This was settled by Devanur et al. [2], giving a convex program based on Shmyrev’s formulation. Let fij<sup>krepresent</sup> the money paid by buyer i for the k’th segment of product j, 1 ≤ k ≤ ℓij. 



This gives a convex cost flow problem again on the node set B ∪ G ∪{t}, by adding ℓij parallel arcs from i ∈ B to j ∈ G, and arcs jt for each j ∈ G. The upper capacity on the k’th segment for the pair ij is L<sup>k</sup> ij<sup>.Toapplyourmethod,wefirstneedtotransformittoanequivalentproblem</sup> without upper capacities. This is done by replacing the arc representing the k’th segment of ij by a new node (ij, k) and two arcs i(ij, k) and j(ij, k). The node demand on the new node is set to L<sup>k</sup> ij<sup>,</sup> while on the good j, we replace the demand 0 by −<sup>�</sup> i,k<sup>L</sup> ij<sup>k,thenegativeofthesumofcapacities</sup> of all incident segments. The cost function on i(ij, k) is − log Uij<sup>kα,whilethecostofj(ij, k)is0.</sup> Let S denote the set of the new (ij, k) nodes. This modified graph has n<sup>′</sup> = n + m + 1 nodes and m<sup>′</sup> = 2m + |G| arcs. 

Assumption (⋆) is clearly valid. Oracle 1(b) is satisfied the same way as for linear Fisher markets, using an oracle for the e<sup>C</sup> ij<sup>′(α)</sup> values. 

In Trial(F ), we want to find an F -tight flow f<sup>′</sup> on the extended network, witnessed by the potential π : B ∪ S ∪ G ∪{t} → R. We may assume πt = 0. Let Pj = e<sup>−πj</sup> for j ∈ G and βi = e<sup>πi</sup> for i ∈ B and Sij<sup>k= e−π(ij,k).Forthek’thsegmentofij,U k</sup> ij<sup>/S</sup> ij<sup>k= βiifi(ij, k)∈FandS</sup> ij<sup>k= Pjif</sup> j(ij, k) ∈ F . 

As for linear Fisher markets, if a component of F does not contain t, we can simply compute all potentials and flows as F is a spanning tree of linear edges in this component. 

For the component K with t ∈ K, let Tℓ be a component of K − t. F is a spanning tree of linear edges in Tℓ as well, therefore the ratio Pj/Pj′ is uniquely defined for any j, j<sup>′</sup> ∈ G∩ Tℓ. On the other hand, we must have Pj = pj, and we know that<sup>�</sup> j∈G∩Tℓ<sup>pj=−�</sup> v∈Tℓ<sup>bvbyflowconservation.</sup> These determine the Pj = pj values, and thus all other βi and Sij<sup>kvaluesinthecomponentaswell.</sup> The support of the flow fij is a tree and hence it can also easily computed. The running time of Trial is again linear, ρT (n<sup>′</sup> , m<sup>′</sup> ) = O(m<sup>′</sup> ) = O(m). 

28

<!-- page 29 -->

Error(f, F ) can be implemented the same way as for the linear Fisher market. We shall define the values γ : G × G → R so that Pj′ ≥ Pjγjj′ must hold, and conversely, given Pj prices satisfying these conditions, we can define the βi and Sij<sup>kvaluesfeasibly.Let</sup> 



Given these γjj′ values, the γ˜jj′ values can be computed by the Floyd-Warshall algorithm and the optimal ∆obtained by (17) as for the linear case. 

Finding the γjj′ values can be done in O(m<sup>′</sup> ) time, and the Floyd-Warshall algorithm runs in O(|G|<sup>3</sup> ). This gives ρE(n<sup>′</sup> , m<sup>′</sup> ) = O(m<sup>′</sup> + |G|<sup>3</sup> ) = O(m + n<sup>3</sup> ). From Theorem 5.8, together with Remark 5.9, we obtain: 

Theorem 6.5. For an instance of Fisher’s market with spending constraint utilities with n = |B| + |G| and m segments, the running time can be bounded by O(mn<sup>3</sup> + m<sup>2</sup> (m + n log n) log m). 

It can be verified that the algorithm is strongly polynomial the same way as for the linear case. 

## 7 Discussion 

We have given strongly polynomial algorithms for a class of minimum-cost flow problems with separable convex objectives. This gives the first strongly polynomial algorithms for quadratic convex cost functions and for Fisher’s market with spending constraint utilities. For Fisher’s market with linear utilities, we get the same complexity as in [30]. 

The bottleneck in complexity of all applications is the subroutine Trial. However, the exact value of errF (f ) is not needed: a constant approximation would also yield the same complexity bounds. Unfortunately, no such algorithm is known for the minimum cost-to-time ratio cycle problem that would have significantly better, strongly polynomial running time. Finding such an algorithm would immediately improve the running time for quadratic costs. A natural future direction could be to develop strongly polynomial algorithms for quadratic objectives and constraint matrices with bounded subdeterminants. This would be a counterpart of Tardos’s result [36] for linear programs. Such an extension could be possible by extending our techniques to the setting of Hochbaum and Shantikumar [18]. 

The recent paper [39] shows that linear Fisher market, along with several extension, can be captured by a concave extension of the generalized flow model. A natural question is if there is any direct connection between the concave generalized flow model and the convex minimum cost flow model studied in this paper. Despite certain similarities, no reduction is known in any direction. Indeed, no such reduction is known even between the linear special cases, that is, generalized flows and minimum-cost flows. The perfect price discrimination model [11], and the Arrow-Debreu Nash-bargaining problem [38], are instances of the concave generalized flow model, but they are not known to be reducible to convex cost flows. On the other hand, the spending constraint utility model investigated in this paper is not known to be reducible to concave generalized flows. 

The algorithm in [39] is not strongly polynomial. Even for linear generalized flows, the first strongly polynomial algorithm was only given very recently [40]. One could try to extend this to a class of concave generalized flows in a similar manner as in the current paper, i.e. assuming certain oracles. This could lead to strongly polynomial algorithms for the market problems that fit into this model. 

29

<!-- page 30 -->

A related problem is finding a strongly polynomial algorithm for minimizing a separable convex objective over a submodular polyhedron. Fujishige [10] showed that for separable convex quadratic costs, this is essentially equivalent to submodular function minimization. Submodular utility allocation markets by Jain and Vazirani [21] also fall into this class, and are solvable in strongly polynomial time; see also Nagano [27]. Other strongly polynomially solvable special cases are given by Hochbaum and Hong [14]. 

A common generalization of this problem and ours is minimizing a separable convex objective over a submodular flow polyhedron. Weakly polynomial algorithms were given by Iwata [19] and by Iwata, McCormick and Shigeno [20]. One might try to develop strongly polynomial algorithms for some class of separable convex objectives; in particular, for separable convex quadratic functions. 

### Acknowledgment 

The author is grateful to an anonymous referee for several suggestions that helped to improve the presentation. 

## References 

- [1] R. K. Ahuja, T. L. Magnanti, and J. B. Orlin. Network Flows: Theory, Algorithms, and Applications. Prentice-Hall, Inc., Upper Saddle River, New Jersey, feb 1993. 

- [2] B. Birnbaum, N. R. Devanur, and L. Xiao. Distributed algorithms via gradient descent for Fisher markets. In Proceedings of ACM EC, pages 127–136, 2011. 

- [3] D. Coppersmith and S. Winograd. Matrix multiplication via arithmetic progressions. Journal of Symbolic Computation, 9(3):251–280, 1990. 

- [4] S. Cosares and D. S. Hochbaum. Strongly polynomial algorithms for the quadratic transportation problem with a fixed number of sources. Mathematics of Operations Research, 19(1):94– 111, 1994. 

- [5] N. R. Devanur, C. H. Papadimitriou, A. Saberi, and V. V. Vazirani. Market equilibrium via a primal–dual algorithm for a convex program. Journal of the ACM (JACM), 55(5):22, 2008. 

- [6] J. Edmonds and R. M. Karp. Theoretical improvements in algorithmic efficiency for network flow problems. Journal of the ACM (JACM), 19(2):248–264, 1972. 

- [7] E. Eisenberg and D. Gale. Consensus of subjective probabilities: The pari-mutuel method. The Annals of Mathematical Statistics, 30(1):165–168, 1959. 

- [8] R. Floyd. Algorithm 97: shortest path. Communications of the ACM, 5(6):345, 1962. 

- [9] M. L. Fredman and R. E. Tarjan. Fibonacci heaps and their uses in improved network optimization algorithms. Journal of the ACM (JACM), 34(3):596–615, 1987. 

- [10] S. Fujishige. Submodular systems and related topics. Mathematical Programming at Oberwolfach II, (22):113–131, 1984. 

- [11] G. Goel and V. V. Vazirani. A perfect price discrimination market model with production, and a (rational) convex program for it. Mathematics of Operations Research, 36:762–782, 2011. 

30

<!-- page 31 -->

- [12] F. Granot and J. Skorin-Kapov. Towards a strongly polynomial algorithm for strictly convex quadratic programs: An extension of Tardos’ algorithm. Mathematical Programming, 46(1):225–236, 1990. 

- [13] M. Gr¨otschel, L. Lov´asz, and A. Schrijver. Geometric Algorithms and Combinatorial Optimizations. Springer-Verlag, 1993. 

- [14] D. Hochbaum and S. Hong. About strongly polynomial time algorithms for quadratic optimization over submodular constraints. Mathematical Programming, 69(1):269–309, 1995. 

- [15] D. Hochbaum and M. Queyranne. Minimizing a convex cost closure set. SIAM Journal on Discrete Mathematics, 16:192, 2003. 

- [16] D. S. Hochbaum. Lower and upper bounds for the allocation problem and other nonlinear optimization problems. Mathematics of Operations Research, 19(2):390–409, 1994. 

- [17] D. S. Hochbaum. Complexity and algorithms for nonlinear optimization problems. Annals of Operations Research, 153(1):257–296, 2007. 

- [18] D. S. Hochbaum and J. G. Shanthikumar. Convex separable optimization is not much harder than linear optimization. Journal of the ACM (JACM), 37(4):843–862, 1990. 

- [19] S. Iwata. A capacity scaling algorithm for convex cost submodular flows. Mathematical Programming, 76(2):299–308, 1997. 

- [20] S. Iwata, S. McCormick, and M. Shigeno. Fast cycle canceling algorithms for minimum cost submodular flow. Combinatorica, 23(3):503–525, 2003. 

- [21] K. Jain and V. V. Vazirani. Eisenberg-Gale markets: Algorithms and game-theoretic properties. Games and Economic Behavior, 70(1):84–106, 2010. 

- [22] A. V. Karzanov and S. T. McCormick. Polynomial methods for separable convex optimization in unimodular linear spaces with applications. SIAM J. Comput., 26(4):1245–1275, 1997. 

- [23] N. Megiddo. Combinatorial optimization with rational objective functions. Mathematics of Operations Research, 4(4):414–424, 1979. 

- [24] N. Megiddo. Applying parallel computation algorithms in the design of serial algorithms. Journal of the ACM (JACM), 30(4):852–865, 1983. 

- [25] M. Minoux. A polynomial algorithm for minimum quadratic cost flow problems. European Journal of Operational Research, 18(3):377–387, 1984. 

- [26] M. Minoux. Solving integer minimum cost flows with separable convex cost objective polynomially. Mathematical Programming Study, 25:237, 1985. 

- [27] K. Nagano. On convex minimization over base polytopes. Integer Programming and Combinatorial Optimization, pages 252–266, 2007. 

- [28] N. Nisan, T. Roughgarden, E. Tardos, and V. Vazirani. Algorithmic Game Theory. Cambridge University Press New York, NY, USA, 2007. 

- [29] J. B. Orlin. A faster strongly polynomial minimum cost flow algorithm. Operations Research, 41(2):338–350, 1993. 

31

<!-- page 32 -->

- [30] J. B. Orlin. Improved algorithms for computing Fisher’s market clearing prices. In Proceedings of the 42nd ACM Symposium on Theory of Computing (STOC), pages 291–300. ACM, 2010. 

- [31] J. Renegar. On the worst-case arithmetic complexity of approximating zeros of polynomials. Journal of Complexity, 3(2):90–113, 1987. 

- [32] A. Schrijver. Theory of Linear and Integer Programming. John Wiley & Sons, 1998. 

- [33] V. I. Shmyrev. An algorithm for finding equilibrium in the linear exchange model with fixed budgets. Journal of Applied and Industrial Mathematics, 3(4):505–518, 2009. 

- [34] A. Tamir. A strongly polynomial algorithm for minimum convex separable quadratic cost flow problems on series-parallel networks. Mathematical Programming, 59:117–132, 1993. 

- [35] E.<sup>´</sup> Tardos. A strongly polynomial minimum cost circulation algorithm. Combinatorica, 5(3):247–255, 1985. 

- [36] E. Tardos.<sup>´</sup> A strongly polynomial algorithm to solve combinatorial linear programs. Operations Research, 34(2):250–256, 1986. 

- [37] V. V. Vazirani. Spending constraint utilities with applications to the adwords market. Mathematics of Operations Research, 35(2):458–478, 2010. 

- [38] V. V. Vazirani. The notion of a rational convex program, and an algorithm for the ArrowDebreu Nash bargaining game. Journal of ACM (JACM), 59(2), 2012. 

- [39] L. A. V´egh. Concave generalized flows with applications to market equilibria. Mathematics of Operations Research, 39(2):573–596, 2014. 

- [40] L. A. V´egh. Strongly polynomial algorithm for generalized flow maximization. In Proceedings of the 46th ACM Symposium on Theory of Computing (STOC), 2014. 

## Appendix 

In this Appendix we describe two variants of Dijkstra’s algorithm that are used for the shortest path computations in our algorithm. This is an equivalent description of the well-known algorithm, see e.g. [1, Chapter 4.5]. The first, standard version is shown in Algorithm 5. We start from a cost function c on a digraph D = (V, A) and a potential vector π with cij − πj + πi ≥ 0 for every arc, and two designated subsets S and T . The set R is initialized as R = S, and denotes in every iteration the set of nodes that can be reached from S on a tight path, that is, all arcs of the path satisfying cij − πj + πi = 0. Every iteration increases the potential on V \ R until some new tight arcs enter. We terminate once R contains a node in T ; a shortest path between S and T can be recovered using the pointers pred(i). 

In our algorithm, this subroutine will be applied if Oracle 1(a) holds. In the ∆-phase, we apply it for the digraph Ef<sup>F(∆)andthecostfunctioncij= C</sup> ij<sup>′(fij + ∆),andthepotentialπasin</sup> the algorithm. Note that if the initial π is rational, and all cij values are rational, the algorithm terminates with a π that is also rational. Oracle 1(a) guarantees that if fij and ∆are rational numbers, then so is cij. 

Algorithm 6 shows a multiplicative variant of the previous algorithm; they are identical after substituting cij = log γij and πi = log µi. This variant shall be applied under Oracle 1(b). We shall 

32

<!-- page 33 -->

assume that every e<sup>πi</sup> value is rational, and set µi = e<sup>πi</sup> , and γij = e<sup>C</sup> ij<sup>′(fij+∆)</sup> . The assumption guarantees that if fij and ∆are rational numbers, then so is γij. Consequently, the rationality of the e<sup>πi</sup> values is maintained during the computations. 

33

<!-- page 34 -->

#### Algorithm 5 

Subroutine Shortest Paths INPUT A digraph D = (V, A), disjoint subsets S, T ⊆ V , a cost function c : A → R and a potential vector π : V → R with cij − πj + πi ≥ 0 for every ij ∈ A. OUTPUT A shortest path P between a node in S and a node in T and a π<sup>′</sup> : V → R with cij − πj<sup>′+ π</sup> i<sup>′≥0foreveryij∈A,andequalityoneveryarcofP.</sup> R ← S; for i ∈ S do pred(i) ← NULL; while R ∩ T = ∅ do α ← min{cij − πj + πi : ij ∈ A, i ∈ R, j ∈ V \ R}; for j ∈ V \ R do πj ← πj + α; Z ←{j ∈ V \ R : ∃ij ∈ A, i ∈ R such that cij − πj + πi = 0}; for j ∈ Z do pred(j) ← i ∈ R such that ∃ij ∈ A : cij − πj + πi = 0; R ← R ∪ Z; π<sup>′</sup> ← π; 

#### Algorithm 6 

Subroutine Multiplicative Shortest Paths INPUT A digraph D = (V, A), disjoint subsets S, T ⊆ V , a cost function γ : A → R and a potential vector µ : V → R with γij µµji<sup>≥1foreveryij∈A.</sup> OUTPUT A shortest path P between a node in S and a node in T and a µ<sup>′</sup> : V → R with γij µµ<sup>′</sup> j<sup>′</sup> i<sup>≥1foreveryij∈A,andequalityoneveryarcofP.</sup> R ← S; for i ∈ S do pred(i) ← NULL; while R ∩ T = ∅ do α ← min{γij µµji<sup>: ij∈A, i ∈R, j∈V\ R};</sup> for j ∈ V \ R do µj ← αµj; Z ←{j ∈ V \ R : ∃ij ∈ A, i ∈ R such that γij µµji<sup>= 1};</sup> for j ∈ Z do pred(j) ← i ∈ R such that ∃ij ∈ A : γij µµji<sup>= 1;</sup> R ← R ∪ Z; µ<sup>′</sup> ← µ; 

34

<!-- page 35 -->

### Table of notation and concepts 

|Notation/concept|Section|Description|
|---|---|---|
|mL, mN<br>ρf(i), Ex(f)<br>Ef, Ef(∆)<br>E<sup>F</sup><br>f <sup>, EF</sup><br>f <sup>(∆)</sup><br>F <sup>∗</sup><br>errF(f)|Sec 2, after (⋆)<br>Sec 2, (2)<br>Sec 2.1, above (3)/(4)<br>Sec 4.1, (6)/(8)<br>Sec 4.1, (5)<br>Sec 4.2, (12)|number of linear/nonlinear arcs<br>net flow amount in node i/total excess<br>residual graph/ ∆-residual graph<br>F-residual graph/ (∆, F)-residual graph<br>set of arcs tight in every optimal solution<br>“error measure”|
|free/restricted arcs<br>linear/nonlinear arcs<br>linear acyclic arc set<br>pseudoflow<br>F-pseudoflow<br>∆-feasible|Sec 2<br>Sec 2, after (⋆)<br>end of Sec 4.1<br>Sec 2, above (2)<br>Sec 4.1, above (6)<br>Sec 2.1, (4)||
|(∆, F)-feasible<br>F-optimal|Sec 4.1, (9)<br>Sec 4.1, (7)||
|F-tight|Sec 4.2, (10)||



35
