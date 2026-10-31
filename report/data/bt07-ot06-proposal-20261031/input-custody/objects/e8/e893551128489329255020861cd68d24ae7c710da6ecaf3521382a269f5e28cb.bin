<!-- page 1 -->

Presented in part at the Allerton Conference on Communication, Computing and Control in October 2002. To appear in the IEEE Transactions on Information Theory, November 2005. 

1 

# MAP estimation via agreement on trees: Message-passing and linear programming 

M. J. Wainwright, T. S. Jaakkola and A. S. Willsky 

**_Abstract_ — We develop and analyze methods for computing provably optimal** **_maximum a posteriori_ (MAP) configurations for a subclass of Markov random fields defined on graphs with cycles. By decomposing the original distribution into a convex combination of tree-structured distributions, we obtain an upper bound on the optimal value of the original problem (i.e., the log probability of the MAP assignment) in terms of the combined optimal values of the tree problems. We prove that this upper bound is tight if and only if all the tree distributions share an optimal configuration in common. An important implication is that any such shared configuration must also be a MAP configuration for the original distribution. Next we develop two approaches to attempting to obtain tight upper bounds: (a) a** **_tree-relaxed linear program_ (LP), which is derived from the Lagrangian dual of the upper bounds; and (b) a** **_tree-reweighted max-product messagepassing algorithm_ that is related to but distinct from the max-product algorithm. In this way, we establish a connection between a certain LP relaxation of the modefinding problem, and a reweighted form of the max-product (min-sum) message-passing algorithm.** 

is well-known that the complexity of solving the MAP estimation problem on a Markov random field (MRF) depends critically on the structure of the underlying graph. For cycle-free graphs (also known as trees), the MAP problem can be solved by a form of non-serial dynamic programming known as the max-product or min-sum algorithm [e.g., 2], [14], [15]. This algorithm, which entails passing “messages” from node to node, represents a generalization of the Viterbi algorithm [40] from chains to arbitrary cycle-free graphs. In recent years, the max-product algorithm has also been studied in application to graphs with cycles as a method for computing approximate MAP assignments [e.g., 1], [21], [22], [23], [29], [43]. Although the method may perform well in practice, it is no longer guaranteed to output the correct MAP assignment, and it is straightforward to demonstrate problems on which it specifies an incorrect (i.e., non-optimal) assignment. 

## _A. Overview_ 

**Keywords: Approximate inference; integer programming; iterative decoding; linear programming relaxation; Markov random fields; max-product algorithm; message-passing algorithms; min-sum algorithm; MAP estimation; marginal polytope.** 

## I. INTRODUCTION 

Integer programming problems arise in various fields, including communication theory, error-correcting coding, image processing, statistical physics and machine learning [e.g., 35], [39], [8]. Many such problems can be formulated in terms of Markov random fields [e.g., 8], [14], in which the cost function corresponds to a graph-structured probability distribution, and the goal is to find the _maximum a posteriori_ (MAP) configuration. It 

M. J. Wainwright (wainwrig@eecs.berkeley.edu) is with the Department of Electrical Engineering and Computer Science and the Department of Statistics, UC Berkeley, CA. T. S. Jaakkola (tommi@csail.mit.edu) and A. S. Willsky (willsky@mit.edu) are with the Department of Electrical Engineering and Computer Science, MIT, Cambridge, MA. This work was presented in part at the Allerton Conference on Communication, Computing and Control in October 2002. Work was supported in part by ODDR&E MURI Grant DAAD19-00-1-0466 through the Army Research Office; by the Office of Naval Research through Grant N00014-00-1-0089; and by the Air Force Office of Scientific Research through Grant F49620-00-1-0362. 

In this paper, we present and analyze new methods for computing MAP configurations for MRFs defined on graphs with cycles. The basic idea is to use a convex combination of tree-structured distributions to derive upper bounds on the cost of a MAP configuration. We prove that any such bound is tight if and only if the trees share a common optimizing configuration; moreover, any such shared configuration must be MAP-optimal for the original problem. Consequently, when the bound is tight, obtaining a MAP configuration for a graphical model with cycles — in general, a _very_ difficult problem — is reduced to the easy task of examining the optima of a collection of tree-structured distributions. 

Accordingly, we focus our attention on the problem of obtaining tight upper bounds, and propose two methods directed to this end. Our first approach is based on the convexity of the upper bounds, and the associated theory of Lagrangian duality. We begin by re-formulating the exact MAP estimation problem on a graph with cycles as a linear program (LP) over the so-called marginal polytope. We then consider the Lagrangian dual of the problem of optimizing our upper bound. In particular, we prove that this dual is another LP, one which has a natural interpretation as a relaxation of the LP for exact

<!-- page 2 -->

2MAP estimation. The relaxation is obtained by replacing the marginal polytope for the graph with cycles, which is a very complicated set in general, by an outer bound with simpler structure. This outer bound is an exact characterization of the marginal polytope of any treestructured distribution, for which reason we refer to this approach as a _tree-based LP relaxation_ . 

The second method consists of a class of messagepassing algorithms designed to find a collection of treestructured distributions that share a common optimum. The resulting algorithm, though similar to the standard max-product (or min-sum) algorithm [e.g., 23], [43], differs from it in a number of important ways. In particular, under the so-called optimum specification criterion, fixed points of our _tree-reweighted max-product algorithm_ specify a MAP-optimal configuration with a guarantee of correctness. We also prove that under this condition, fixed points of the tree-reweighted max-product updates correspond to dual-optimal solutions of the tree-relaxed linear program. As a corollary, we establish that the ordinary max-product algorithm on trees is solving the dual of an exact LP formulation of the MAP estimation problem. 

Overall, this paper establishes connections between two approaches to solving the MAP estimation problem: LP relaxations of integer programming problems [e.g., 7], [38], and (approximate) dynamic programming methods using message-passing in the max-product algebra. More specifically, our work shows that a (suitably reweighted) form of the max-product or min-sum algorithm is very closely connected to a particular linear programming relaxation of the MAP integer program. This variational characterization has links to the recent work of Yedidia et al. [47], who showed that the sumproduct algorithm has a variational interpretation involving the so-called Bethe free energy. In addition, the work described here is linked in spirit to our previous work [41], [44], in which we showed how to upper bound the log partition function using a “convexified form” of the Bethe free energy. Whereas this convex variational problem led to a method for computing approximate marginal distributions, the current paper deals exclusively with the problem of computing MAP configurations. Importantly and in sharp contrast with our previous work, there is a non-trivial set of problems for which the upper bounds of this paper are tight, in which case the MAP-optimal configuration can be obtained by the techniques described here. 

## _B. Notes and related developments_ 

We briefly summarize some developments related to the ideas described in this paper. In a parallel collaboration with Feldman and Karger [19], [18], [20], we have studied the tree-relaxed linear program (LP) and 

related message-passing algorithms as decoding methods for turbo-like and low-density parity check (LDPC) codes, and provided finite-length performance guarantees for particular codes and channels. In independent work, Koetter and Vontobel [30] used the notion of a graph cover to establish connections between the ordinary max-product algorithm for LDPC codes, and a particular polytope equivalent to the one defining our LP relaxation. In other independent work, Wiegerinck and Heskes [46] have proposed a “fractional” form of the sum-product algorithm that is closely related to the tree-reweighted sum-product algorithm considered in our previous work [44]; see also Minka [36] for a reweighted version of the expectation propagation algorithm. In other work, Kolmogorov [31], [32] has studied the tree-reweighted max-product message-passing algorithms presented here, and proposed a sequential form of tree-updates for which certain convergence guarantees can be established. In follow-up work, Kolmogorov and Wainwright [33] provided stronger optimality properties of tree-reweighted message-passing when applied to problems with binary variables and pairwise interactions. 

## _C. Outline_ 

The remainder of this paper is organized as follows. Section II provides necessary background on graph theory and graphical models, as well as some preliminary details on marginal polytopes, and a formulation of the MAP estimation problem. In Section III, we introduce the basic form of the upper bounds on the log probability of the MAP assignment, and then develop necessary and sufficient conditions for these bounds to be tight. In Section IV, we first discuss how the MAP integer programming problem has an equivalent formulation as a linear program (LP) over the marginal polytope. We then prove that the Lagrangian dual of the problem of optimizing our upper bounds has a natural interpretation as a tree-relaxation of the original LP. Section V is devoted to the development of iterative message-passing algorithms and their relation to the dual of the LP relaxation. We conclude in Section VI with a discussion and extensions to the analysis presented here. 

## II. PRELIMINARIES 

This section provides the background and some preliminary developments necessary for subsequent sections. We begin with a brief overview of some graphtheoretic basics; we refer the reader to the books [9], [10] for additional background on graph theory. We then describe the formalism of Markov random fields; more details can be found in various sources [e.g., 12], [14], [34]. We conclude by formulating the MAP estimation problem for a Markov random field.

<!-- page 3 -->

## _A. Undirected graphs_ 

An undirected graph G = (V, E) consists of a set of nodes or vertices V = {1, . . . , n} that are joined by a set of edges E. In this paper, we consider only simple graphs, for which multiple edges between the same pair of vertices are forbidden. For each s ∈ V , we let Γ(s) = { t ∈ V | (s, t) ∈ E } denote the set of _neighbors_ of s. A _clique_ of the graph G is a fullyconnected subset C of the vertex set (i.e., (s, t) ∈ E for all s, t ∈ C). The clique C is _maximal_ if it is not properly contained within any other clique. A _cycle_ in a graph is a path from a node s back to itself; that is, a cycle consists of a sequence of distinct edges { (s0, s1), (s1, s2), . . . , (sk−1, sk) } such that s0 = sk. 

= = A subgraph of G (V, E) is a graph H (V (H), E(H)) where V (H) (respectively E(H)) are subsets of V (respectively E). Of particular importance to our analysis are those (sub)graphs without cycles. More precisely, a _tree_ is a cycle-free subgraph T = (V (T ), E(T )); it is _spanning_ if it reaches every vertex (i.e., V (T ) = V ). 

## _B. Markov random fields_ 

A Markov random field (MRF) is defined on the basis of an undirected graph G = (V, E) in the following way. For each s ∈ V , let Xs be a random variable taking values xs in some sample space Xs. This paper deals exclusively with the discrete case, for which Xs takes values in the finite alphabet Xs := {0, . . . , ms − 1}. By concatenating the variables at each node, we obtain a random vector X = { Xs | s ∈ V } with n = |V | elements. Observe that X itself takes values x in the Cartesian product space X<sup>n</sup> := X1 × X2 × · · · × Xn. For any subset A ⊆ V , we let XA denote the collection {Xs | s ∈ A} of random variables associated with nodes in A, with a similar definition for xA. 

By the Hammersley-Clifford theorem [e.g., 34], any Markov random fields that is strictly positive (i.e., p(x) > 0 for all x ∈X<sup>n</sup> ) can defined either in terms of certain Markov properties with respect to the graph, or in terms of a decomposition of the distribution over cliques of the graph. We use the latter characterization here. For the sake of development in the sequel, it is convenient to describe this decomposition in exponential form [e.g., 3]. We begin with some necessary notation. A _potential function_ associated with a given clique C is mapping φ : X<sup>n</sup> → R that depends only on the subcollection xC := {xs | s ∈ C}. There may be a family of potential functions {φα | α ∈I(C)} associated with any given clique, where α is an index ranging over some set I(C). Taking the union over all cliques defines the overall index set I = ∪C I(C). The full collection of potential functions {φα | α ∈I} defines a vector-valued mapping 

3 φ : X<sup>n</sup> → R<sup>d</sup> , where d = |I| is the total number of potential functions. Associated with φ is a real-valued vector θ = { θα | α ∈I }, known as the exponential parameter vector. For a fixed x ∈X<sup>n</sup> , we use ⟨θ, φ(x)⟩ to denote the ordinary Euclidean product in R<sup>d</sup> between θ and φ(x). 

With this set-up, the collection of strictly positive Markov random fields associated with the graph G and potential functions φ can be represented as the _exponential family_ {p(x; θ) | θ ∈ R<sup>d</sup> }, where 



Note that each vector θ ∈ R<sup>d</sup> indexes a particular Markov random field p(x; θ) in this exponential family. _Example 1:_ The _Ising model_ of statistical physics [e.g., 5] provides a simple illustration of a collection of MRFs in this form. This model involves a vector x ∈{−1, 1}<sup>n</sup> , with a distribution defined by potential functions only on cliques of size at most two (i.e., vertices and edges). As a result, the exponential family in this case takes the form: 



Here θst is the weight on edge (s, t), and θs is the parameter for node s. In this case, the index set I consists of the union V ∪E. Note that the set of potentials {xs, s ∈ V } ∪{xsxt, (s, t) ∈ E} is a basis for all multinomials on {−1, 1}<sup>n</sup> of maximum degree two that respect the structure of G. ♦ 

When the collection of potential functions φ do not satisfy any linear constraints, then the representation (1) is said to be _minimal_ [3], [4]. For example, the Ising model (2) is minimal, because there is no linear combination of the potentials φ = {xs, s ∈ V }∪{xsxt, (s, t) ∈ E} that is equal to a constant for all x ∈{−1, 1}<sup>n</sup> . In contrast, it is often convenient to consider an _overcomplete representation_ , in which the potential functions φ do satisfy linear constraints, and hence are no longer a basis. More specifically, our development in the sequel makes extensive use of an overcomplete representation in which the basic building blocks are _indicator functions_ of the form δj(xs) — the function that is equal to one if xs = j, and zero otherwise. In particular, for a Markov random field with interactions between at most pairs of variables, we use the following collection of potential functions: 



which we refer to as the _canonical overcomplete representation_ . This representation involves a total of d :=

<!-- page 4 -->

> 4�s∈V<sup>ms+�</sup> (s,t)∈E<sup>msmt potential functions, indexed</sup> by the set 



The overcompleteness of the representation is manifest in various linear constraints among the potentials; for instance, the relation δj(xs)−<sup>�</sup> xt∈Xt<sup>δj(xs)δk(xt) = 0</sup> holds for all xs ∈Xs. As a consequence of this overcompleteness, there are many exponential parameters corresponding to a given distribution (i.e., p(x; θ) = p(x; θ<sup>�</sup> ) for θ̸ = θ<sup>�</sup> ). Although this many-to-one correspondence might seem undesirable, its usefulness is illustrated in Section V. 

The bulk of this paper focuses exclusively on MRFs with interactions between at most pairs (xs, xt) of random variables, which we refer to as _pairwise_ MRFs. In principle, there is no loss of generality in restricting to pairwise interactions, since any factor graph over discrete variables can be converted to this form by introducing auxiliary random variables [23]; see Appendix A for the details of this procedure. Moreover, the techniques described in this paper can all be generalized to apply directly to MRFs that involve higher-order interactions, by dealing with hypertrees as opposed to ordinary trees.<sup>1</sup> Moreover, with the exception of specific examples involving the Ising model, we exclusively use the canonical overcomplete representation (3) defined in terms of indicator functions. 

## _C. Marginal distributions on graphs_ 

Our analysis in the sequel focuses on the local marginal distributions that are defined by the indicator functions in the canonical overcomplete representation (3). In particular, taking expectations of these indicators with respect to some distribution p(·) yields marginal probabilities for each node s ∈ V 



and for each edge (s, t) ∈ E 





Note that equations (5) and (6) define a d-dimensional vector µ = {µα, α ∈I} of marginals, indexed by elements of I defined in equation (4). We let MARG(G) 

> 1For brevity, we do not discuss hypertrees at length in this paper. Roughly speaking, they amount to trees formed on clusters of nodes from the original graph; see Wainwright et al. [42] for further details on hypertrees. 

denote the set of all such marginals realizable in this way: 



The conditions defining membership in MARG(G) can be expressed more compactly in the equivalent vector form µ = Ep[φ(x)] =<sup>�</sup> x∈X<sup>n p(x)φ(x),whereφde-</sup> notes a vector consisting of the potential functions forming the canonical overcomplete representation (3). We refer to MARG(G) as the _marginal polytope_ associated with the graph G. 

By definition, any marginal polytope is the convex hull of a finite number of vectors — namely, the collection {φ(x) | x ∈X<sup>n</sup> }. Consequently, the Minkowski-Weyl theorem [37] ensures that MARG(G) can be represented as an intersection of half-spaces ∩j∈J Haj ,bj where J is a _finite_ index set and each half-space is of the form Haj ,bj := {µ ∈ R<sup>d</sup> | ⟨aj, µ⟩≤ bj} for some aj ∈ R<sup>d</sup> , and bj ∈ R. These half-space constraints include the non-negativity condition µα ≥ 0 for each α ∈I. Moreover, due to the overcompleteness of the canonical overcomplete representation, there are various equality<sup>2</sup> constraints that must hold; for instance, for all nodes s ∈ V , we have the constraint<sup>�</sup> j∈Xs<sup>µs;j= 1.</sup> 

The number of additional (non-trivial) linear constraints required to characterize MARG(G), though always finite, grows rapidly in n for a general graph with cycles; see Deza and Laurent [16] for discussion of the binary case. It is straightforward, however, to specify a _subset_ of constraints that any µ ∈ MARG(G) must satisfy. First, as mentioned previously, since the elements of µ are marginal probabilities, we must have µ ≥ 0 (meaning that µ is in the positive orthant). Second, as local marginals, the elements of µ must satisfy the _normalization constraints_ : 





Third, since the single node marginal over xs must be consistent with the joint marginal on (xs, xt), the following _marginalization constraint_ must also be satisfied: 



On the basis of these constraints,<sup>3</sup> we define the set LOCAL(G) as all µ ∈ R<sup>d</sup> +<sup>thatsatisfyconstraints(9a),</sup> 

> 2Any equality constraint ⟨a, µ⟩ = b is equivalent to enforcing the pair of inequality constraints ⟨a, µ⟩≤ b and ⟨−a, µ⟩≤−b. 

> 3Note that the normalization constraint on {µst;jk} is redundant given the marginalization constraint (10), and the normalization of {µs;j }.

<!-- page 5 -->

5 

III. UPPER BOUNDS VIA CONVEX COMBINATIONS 

(9b), and (10). Here it should be understood that there are two sets of marginalization constraints for each edge (s, t): one for each of the variables xs and xt. By construction, LOCAL(G) specifies an outer bound on MARG(G); moreover, in contrast to MARG(G), it involves only a number of inequalities that is polynomial in n. More specifically, LOCAL(G) is defined by O(mn + m<sup>2</sup> |E|) inequalities, where m := maxs |Xs|. Since the number of edges |E| is at most �n2�, this complexity is at most O(m<sup>2</sup> n<sup>2</sup> ). The constraint set LOCAL(G) plays an important role in the sequel. 

## _D. MAP estimation_ 

Of central interest in this paper is the computation of _maximum a posteriori_ (MAP) configurations<sup>4</sup> for a given distribution in an exponential form — i.e., configurations in the set arg maxx∈X n p(x; θ<sup>¯</sup> ), where θ<sup>¯</sup> ∈ R<sup>d</sup> is a given vector of weights. For reasons to be clarified, we refer to p(x; θ<sup>¯</sup> ) as the _target distribution_ . The problem of computing a MAP configuration arises in a wide variety of applications. For example, in image processing [e.g., 8], computing MAP estimates can be used as the basis for image segmentation techniques. In error-correcting coding [e.g., 35], a decoder based on computing the MAP codeword minimizes the word error rate. 

When using the canonical overcomplete representation φ(x) = {δj(xs), δj(xs)δk(xt)}, it is often convenient to represent the exponential parameters in the following functional form: 



With this notation, the MAP problem is equivalent to finding a configuration x�MAP ∈X<sup>n</sup> that maximizes the quantity 



Although the parameter θ<sup>¯</sup> is a known and fixed quantity, it is useful for analytical purposes to view it as a variable, and define a function Φ∞(θ<sup>¯</sup> ) as follows: 



Note that Φ∞(θ<sup>¯</sup> ) represents the value of the optimal (MAP) configuration as θ<sup>¯</sup> ranges over R<sup>d</sup> . As the maximum of a collection of linear functions, Φ∞ is convex in terms of θ<sup>¯</sup> . 

> 4The term a posteriori arises from applications, in which case one often wants to compute maximizing elements of the posterior distribution p(x |y; θ), where y is a fixed collection of noisy observations. 

This section introduces the basic form of the upper bounds on Φ∞(θ<sup>¯</sup> ) to be considered in this paper. The key property of Φ∞ is its convexity, which allows us to apply Jensen’s inequality [28]. More specifically, let {ρ<sup>i</sup> } be a finite collection of non-negative weights that sum to one, and consider a collection {θ<sup>i</sup> } of exponential parameters such that<sup>�</sup> i<sup>ρiθi=θ¯.Thenapplying</sup> Jensen’s inequality yields the upper bound 



Note that the bound (14) holds for any collection of exponential parameters {θ<sup>i</sup> } that satisfy<sup>�</sup> i<sup>ρiθi=θ¯;</sup> however, the bound will not necessarily be useful, unless the evaluation of Φ∞(θ<sup>i</sup> ) is easier than the original problem of computing Φ∞(θ<sup>¯</sup> ). Accordingly, in this paper, we focus on convex combinations of _tree-structured_ exponential parameters (i.e., the set of non-zero components of θ<sup>i</sup> is restricted to an acyclic subgraph of the full graph), for which exact computations are tractable. In this case, each index i in equation (14) corresponds to a spanning tree of the graph, and the corresponding exponential parameter is required to respect the structure of the tree. In the following, we introduce the necessary notation required to make this idea precise. 

## _A. Convex combinations of trees_ 

For a given graph, let T denote a particular spanning tree, and let T = T(G) denote the set of all spanning trees. For a given spanning tree T = (V, E(T )), we define a set 



corresponding to those indexes associated with all vertices but only edges in the tree. 

To each spanning tree T ∈ T, we associate an exponential parameter θ(T ) that must respect the structure of T . More precisely, the parameter θ(T ) must belong to the linear constraint set E(T ) given by 



By concatenating all of the tree vectors, we form a larger vector θ = {θ(T ), T ∈ T}, which is an element of R<sup>d×|T(G)|</sup> . The vector θ must belong to the constraint set

<!-- page 6 -->

6 



<!-- Start of picture text -->
f f<br>b b<br>e e<br>(a) (b)<br>f f<br>b b<br>e e<br>(c) (d)<br><!-- End of picture text -->

**Fig. 1.** Illustration of edge appearance probabilities. Original graph is shown in panel (a). Probability 1/3 is assigned to each of the three spanning trees { Ti | i = 1, 2, 3 } shown in panels (b)–(d). Edge b is a socalled bridge in G, meaning that it must appear in any spanning tree. Therefore, it has edge appearance probability ρb = 1. Edges e and f appear in two and one of the spanning trees, respectively, which gives rise to edge appearance probabilities ρe = 2/3 and ρf = 1/3. 

In order to define convex combinations of exponential parameters defined on spanning trees, we require a probability distribution ρ over the set of spanning trees 



For any distribution ρ, we define its _support_ to be the set of trees to which it assigns strictly positive probability; that is 



In the sequel, it will also be of interest to consider the probability ρe = Prρ{e ∈ T } that a given edge e ∈ E appears in a spanning tree T chosen randomly under ρ. We let ρe = {ρe | e ∈ E} represent a vector of these _edge appearance probabilities_ . Any such vector ρe must belong to the so-called _spanning tree polytope_ [7], [17], which we denote by T(G). See Figure 1 for an illustration of the edge appearance probabilities. Although we allow for the support supp(ρ) to be a strict subset of the set of all spanning trees, we require that ρe > 0 for all e ∈ E, so that each edge appears in at least one tree with non-zero probability. 

Given a collection of tree-structured parameters θ and a distribution ρ, we form a _convex combination_ of tree 

exponential parameters as follows 



Let θ<sup>¯</sup> ∈ R<sup>d</sup> be the target parameter vector for which we are interested in computing Φ∞, as well as a MAP configuration of p(x; θ<sup>¯</sup> ). For a given ρ, of interest are collections θ of tree-structured exponential parameters such that Eρ[θ(T )] = θ<sup>¯</sup> . Accordingly, we define the following constraint set: 



It can be seen that Aρ(θ<sup>¯</sup> ) is never empty as long as ρe > 0 for all edges e ∈ E. We say that any member θ of Aρ(θ<sup>¯</sup> ) specifies a ρ _-reparameterization_ of p(x; θ<sup>¯</sup> ). 

_Example 2 (Single cycle):_ To illustrate these definitions, consider a binary vector x ∈{0, 1}<sup>4</sup> on a 4-node cycle, with the distribution in the minimal Ising form 



In words, the target distribution is specified by the minimal parameter θ<sup>¯</sup> = [0 0 0 0 1 1 1 1], where the zeros represent the fact that θ<sup>¯</sup> s = 0 for all s ∈ V . Suppose that ρ is the uniform distribution ρ(Ti) = 1/4 for i = 1, . . . 4, so that ρe = 3/4 for each edge e ∈ E. We construct a member θ of Aρ(θ<sup>¯</sup> ), as follows: 



With this choice, it is easily verified that Eρ[θ(T )] = θ<sup>¯</sup> so that θ ∈Aρ(θ<sup>¯</sup> ). 

## _B. Tightness of upper bounds_ 

It follows from equations (14), (18) and (19) that for any θ ∈Aρ(θ<sup>¯</sup> ), there holds: 



Our first goal is to understand when the upper bound (20) is _tight_ — that is, met with equality. It turns out that that equality holds if and only if the collection of trees share a common optimum, which leads to the notion of _tree agreement_ . 

More formally, for any exponential parameter vector θ ∈ R<sup>d</sup> , define the collection OPT(θ) of its optimal configurations as follows: 

{x ∈X<sup>n</sup> | ⟨θ, φ(x<sup>′</sup> )⟩≤⟨θ, φ(x)⟩ for all x<sup>′</sup> ∈X<sup>n</sup> }. (21)

<!-- page 7 -->

. Note that by the definition (13) of Φ∞, there holds ⟨θ,<sup>¯</sup> φ(x)⟩ = Φ∞(θ<sup>¯</sup> ) for any x ∈ OPT(θ<sup>¯</sup> ). With this notation, we have: 

_Proposition 1 (Tree agreement):_ Let θ = {θ(T )} ∈ Aρ(θ<sup>¯</sup> ), and let ∩T ∈supp(ρ) OPT(θ(T )) be the set of configurations that are optimal for every tree-structured distribution. Then the following containment always holds: 



Moreover, the bound (20) is tight if and only if the intersection on the LHS is non-empty. 

_Proof:_ The containment relation is clear from the form of the upper bound (20). Let x<sup>∗</sup> belong to OPT(θ<sup>¯</sup> ). Then the difference of the RHS and the LHS of equation (20) can be written as follows: 



where the last equality uses the fact that �T<sup>ρ(T )θ(T )=</sup> θ¯. Now for each T ∈ supp(ρ), the term Φ∞(θ(T )) − ⟨θ(T ), φ(x<sup>∗</sup> )⟩ is nonnegative, and equal to zero only when x<sup>∗</sup> belongs to OPT(θ(T )). Therefore, the bound is tight if and only if x<sup>∗</sup> ∈∩T ∈supp(ρ) OPT(θ(T )) for some x<sup>∗</sup> ∈ OPT(θ<sup>¯</sup> ). 



The preceding result shows that the upper bound (20) is tight if and only if all the trees in the support of ρ agree on a common configuration. When this _tree agreement_ condition holds, a MAP configuration for the original problem p(x; θ<sup>¯</sup> ) can be obtained simply by examining the intersection ∩T ∈supp(ρ) OPT(θ(T )) of configurations that are optimal on every tree for which ρ(T ) > 0. Accordingly, we focus our attention on the problem of finding upper bounds (20) that are tight, so that a MAP configuration can be obtained. Since the target parameter θ<sup>¯</sup> is fixed and assuming that we fix the spanning tree distribution ρ, the problem on which we focus is that of optimizing the upper bound as a function of θ ∈Aρ(θ<sup>¯</sup> ). Proposition 1 suggests two different strategies for attempting to find a tight upper bound, which are the subjects of the next two sections: 

_Direct minimization and Lagrangian duality_ : The first approach is a direct one, based on minimizing equation (20). In particular, for a fixed distribution ρ over spanning trees, we consider the constrained optimization problem of minimizing the RHS of equation (20) subject 

7 to the constraint θ ∈Aρ(θ<sup>¯</sup> ). The problem structure ensures that strong duality holds, so that it can be tackled via its Lagrangian dual. In Section IV, we show that this dual problem is a linear programming (LP) relaxation of the original MAP estimation problem. 

_Message-passing approach_ : In Section V, we derive and analyze message-passing algorithms, the goal of which is to find, for a fixed distribution ρ, a collection of exponential parameters θ<sup>∗</sup> = {θ<sup>∗</sup> (T )} such that θ<sup>∗</sup> belongs to the constraint set Aρ(θ<sup>¯</sup> ) of equation (19), and the intersection ∩T OPT(θ<sup>∗</sup> (T )) of configurations optimal for all tree problems is non-empty. Under these conditions, Proposition 1 guarantees that for all configurations in the intersection, the bound is tight. In Section V, we develop a class of message-passing algorithms with these two goals in mind. We also prove that when the bound is tight, fixed points of these algorithms specify optimal solutions to the LP relaxation derived in Section IV. 

## IV. LAGRANGIAN DUALITY AND TREE RELAXATION 

In this section, we develop and analyze a Lagrangian reformulation of the problem of optimizing the upper bounds —- i.e., minimizing the RHS of equation (20) as a function of θ ∈Aρ(θ<sup>¯</sup> ). The cost function is a linear combination of convex functions, and so is also convex as a function of θ; moreover, the constraints are linear in θ. Therefore, the minimization problem can be solved via its Lagrangian dual. Before deriving this dual, it is convenient to develop an alternative representation of Φ∞ as a linear program. 

_A. Linear program over the marginal polytope for exact MAP estimation_ 

Recall from equation (13) that the function value Φ∞(θ<sup>¯</sup> ) corresponds to the optimal value of the integer program maxx⟨θ,<sup>¯</sup> φ(x)⟩. We now reformulate this integer program as a linear program (LP), which leads to an alternative representation of the function Φ∞, and hence of the exact MAP estimation problem. In order to convert from integer to linear program, our approach is the standard one [e.g., 7], [38] of taking convex combinations of all possible solutions. The resulting convex hull is precisely the marginal polytope MARG(G) defined in Section II-C. We summarize in the following: 

_Lemma 1:_ The function Φ∞(θ<sup>¯</sup> ) has an alternative representation as a linear program over the marginal polytope: 



where ⟨θ,<sup>¯</sup> µ⟩ is shorthand for the sum �s∈V �j<sup>µs;j ¯θs;j+ �</sup> (s,t)∈E �j,k<sup>µst;jk ¯θst;jk.</sup>

<!-- page 8 -->

8 _Proof:_ Although this type of LP reformulation is standard in combinatorial optimization, we provide a proof here for completeness. Consider the set P := { p(·) | p(x) ≥ 0, �x<sup>p(x)=1}ofallpossible</sup> probability distributions over x. We first claim that the maximization over x ∈X<sup>n</sup> can be rewritten as an equivalent maximization over P as follows: 



On one hand, the RHS is certainly greater than or equal to the LHS, because for any configuration x<sup>∗</sup> , the set P includes the delta distribution that places all its mass at x<sup>∗</sup> . On the other hand, for any p ∈P, the sum �x∈X<sup>n p(x)⟨θ,¯φ(x)⟩is a convex combination of terms</sup> of the form ⟨θ,<sup>¯</sup> φ(x)⟩ for x ∈X<sup>n</sup> , and so cannot be any larger than maxx⟨θ,<sup>¯</sup> φ(x)⟩. 

Making use of the functional notation in equation (11), we now expand the summation on the RHS of equation (24), and then use the linearity of expectation to write: 



Here µs;j := �x∈X<sup>n p(x)δj(xs)andµst;jk</sup> := �x∈X<sup>n p(x)δjk(xs, xt).AsprangesoverP,the</sup> marginals µ range over MARG(G). Therefore, we conclude that maxx∈X n⟨θ,<sup>¯</sup> φ(x)⟩ is equal to maxµ∈MARG(G)⟨θ,<sup>¯</sup> µ⟩, as claimed. 

_Remarks_ : Lemma 1 identifies Φ∞(θ<sup>¯</sup> ) as the _support function_ [28] of the set MARG(G). Consequently, Φ∞(θ<sup>¯</sup> ) can be interpreted as the negative intercept of the supporting hyperplane to MARG(G) with normal vector θ¯ ∈ R<sup>d</sup> . This property underlies the dual relation that is the focus of the following section. 

## _B. Lagrangian dual_ 

Let us now address the problem of finding the tightest upper bound of the form in equation (20). More formally, for a fixed distribution ρ over spanning trees, we wish to solve the constrained optimization problem: 



As defined in equation (16), the constraint set E consists of all vectors θ = {θ(T )} such that for each tree T , the subvector θ(T ) respects the structure of T , meaning that θα(T ) = 0 ∀ α ∈I\I(T ). 

Note that the cost function is a convex combination of convex functions; moreover, with ρ fixed, the constraints are all linear in θ. Under these conditions, strong duality holds [6], so that this constrained optimization problem can be tackled via its Lagrangian dual. The dual formulation turns out to have a surprisingly simple and intuitive form. In particular, recall the set LOCAL(G) defined the orthant constraint τ ∈ R<sup>d</sup> +<sup>, and the additional</sup> linear constraints (9a), (9b) and (10). The polytope LOCAL(G) turns out to be the constraint set in the dual reformulation of our problem: 

_Theorem 1:_ The Lagrangian dual to problem (25) is given by the LP relaxation based on LOCAL(G). Given that strong duality holds, the optimal primal value 



is equal to the optimal dual value 



(27) 





The following lemma is key to computing this infimum: 

_Lemma 2:_ The function 



has the explicit form 



where 



_Proof:_ See Appendix B.

<!-- page 9 -->

Using Lemma 2, the value of the infimum (28) will be equal to ⟨τ, θ<sup>¯</sup> ⟩ if τ ∈ LOCAL(G; T ) for all T ∈ supp(ρ), and −∞ otherwise. Since every edge in the graph belongs to at least one tree in supp(ρ), we have ∩T ∈supp(ρ) LOCAL(G; T ) ≡ LOCAL(G), so that the dual function takes the form: 



Thus, the dual optimal value is maxτ ∈LOCAL(G)⟨τ, θ<sup>¯</sup> ⟩; by strong duality [6], this optimum is equal to the optimal primal value (25). 

The equivalence guaranteed by the duality relation in Theorem 1 is useful, because the dual problem has much simpler structure than the primal problem. For a general distribution ρ, the primal problem (25) entails minimizing a sum of functions over all spanning trees of the graph, which can be a very large collection. In contrast, the dual program on the RHS of equation (27) is simply a linear program (LP) over LOCAL(G), which is a relatively simple polytope. (In particular, it can be characterized by O(mn + m<sup>2</sup> |E|) constraints, where m := maxs |Xs|.) 

This dual LP (27) also has a very natural interpretation. In particular, the set LOCAL(G) is an outer bound on the marginal polytope MARG(G), since any valid marginal vector must satisfy all of the constraints defining LOCAL(G). Thus, the dual LP (27) is simply a relaxation of the original LP (23), obtained by replacing the original constraint set MARG(G) by the set LOCAL(G) formed by local (node and edgewise) constraints. Note that for a graph with cycles, LOCAL(G) is a strict superset of MARG(G). (In particular, Example 3 to follow provides an explicit construction of an element τ ∈ LOCAL(G)\ MARG(G).) For this reason, we call any τ ∈ LOCAL(G) a _pseudomarginal_ vector. 

An additional interesting connection is that this polytope LOCAL(G) is equivalent to the constraint set involved in the Bethe variational principle which, as shown by Yedidia et al. [47], underlies the sum-product algorithm. In addition, it is possible to recover this LP relaxation as the “zero-temperature” limit of an optimization problem based on a convexified Bethe approximation, as discussed in our previous work [44]. For binary variables, the linear program (27) can be shown to be equivalent to a relaxation that has been studied in previous work [e.g., 27], [11]. The derivation given here illuminates the critical role of graphical structure in controlling the tightness of such a relaxation. In particular, an immediate consequence of our development is the following: 

9 _Corollary 1:_ The relaxation (27) is exact for any problem on a tree-structured graph. 

Since the LP relaxation (27) is always exact for MAP estimation with any tree-structured distribution, we refer to it as a _tree relaxation_ . For a graph with cycles — in sharp contrast to the tree-structured case —- LOCAL(G) is a strict outer bound on MARG(G), and the relaxation (27) will not always be tight. Figure 2 provides an idealized illustration of LOCAL(G), and its relation to the exact marginal polytope MARG(G). It can be seen that the vertices of MARG(G) are all of the form µJ , corresponding to the marginal vector realized by the delta distribution that puts all its mass on J ∈X<sup>n</sup> . In the canonical overcomplete representation (3), each element of any such µJ is either zero or one. These _integral_ vertices, denoted by µint, are drawn with black circles in Figure 2(a). It is straightforward to show that each such µJ is also a vertex of LOCAL(G). However, for graphs with cycles, LOCAL(G) includes additional _fractional_ vertices that lie strictly outside of MARG(G), and that are drawn in gray circles in Figure 2(a). 

Since LOCAL(G) is also a polytope, the optimum of the LP relaxation (27) will be attained at a vertex (possibly more than one) of LOCAL(G). Consequently, solving the LP relaxation using LOCAL(G) as an outer bound on MARG(G) can have one of two possible outcomes. The first possibility is that optimum is attained at some vertex of LOCAL(G) that is _also_ a vertex of MARG(G). The optimum may occur at a unique integral vertex, as illustrated in panel (b), or at multiple integral vertices (not illustrated here). In this case, both the dual LP relaxation (27), and hence also the primal version in equation (20), are tight, and we can recover an optimal MAP configuration for the original problem, which is consistent with Proposition 1. Alternatively, the optimum is attained only outside the original marginal polytope MARG(G) at a fractional vertex of LOCAL(G), as illustrated in panel (c). In this case, the relaxation must be loose, so that Proposition 1 asserts that it is impossible to find a configuration that is optimal for all treestructured problems. Consequently, whether or not the tree agreement condition of Proposition 1 can be satisfied corresponds precisely to the distinction between integral and fractional vertices in the LP relaxation (27). 

_Example 3 (Integral versus fractional vertices):_ In order to demonstrate explicitly the distinction between fractional and integral vertices, we now consider the simplest possible example — namely, a binary problem x ∈{0, 1}<sup>3</sup> defined on the 3-node cycle. Consider the parameter vector θ<sup>¯</sup> with components defined as follows:

<!-- page 10 -->

10 



<!-- Start of picture text -->
θ¯ 1<br>µint θ¯ 2<br>µfrac MARG(G)<br>MARG(G) MARG(G)<br>LOCAL(G)<br>(a) (b) (c)<br><!-- End of picture text -->

**Fig. 2.** (a) The constraint set LOCAL(G) is an outer bound on the exact marginal polytope. Its vertex set includes all the integral vertices of MARG(G), which are in one-to-one correspondence with optimal solutions of the integer program. It also includes additional fractional vertices, which are _not_ vertices of MARG(G). (b)– (c) Solving a LP with cost vector θ<sup>¯</sup> entails translating a hyperplane with normal θ<sup>¯</sup> until it is tangent to the constraint set LOCAL(G). In (b), the point of tangency occurs at a unique integral vertex. In (c), the tangency occurs at a fractional vertex of LOCAL(G) that lies outside of MARG(G). 



Suppose first that β is positive — say β = 1. By construction of θ<sup>¯</sup> , we have ⟨θ,<sup>¯</sup> τ ⟩≤ 0 for all τ ∈ LOCAL(G). This inequality is tight when τ is either the vertex µ0 corresponding to the configuration [0 0 0], or its counterpart µ1 corresponding to [1 1 1]. In fact, both of these configurations are MAP-optimal for the original problem, so that we conclude that the LP relaxation (27) is tight (i.e., we can achieve tree agreement). 

On the other hand, suppose that β < 0; for concreteness, say β = −1. This choice of θ<sup>¯</sup> encourages all pairs of configurations (xs, xt) to be distinct (i.e., xs̸ = xt). However, in going around the cycle, there must hold xs = xt for at least one pair. Therefore, the set of optimal configurations consists of [1 0 1], and the other five permutations thereof. (I.e., all configurations except [1 1 1] and [0 0 0] are optimal). The value of any such optimizing configuration — i.e., maxµ∈MARG(G)⟨θ,<sup>¯</sup> µ⟩ — will be −2β > 0, corresponding to the fact that two of the three pairs are distinct. 

However, with reference to the relaxed polytope LOCAL(G), a larger value of ⟨θ,<sup>¯</sup> τ ⟩ can be attained. We begin by observing that ⟨θ,<sup>¯</sup> τ ⟩≤−3β for all τ ∈ LOCAL(G). In fact, equality can be achieved in this inequality by the following pseudomarginal: 



Overall, we have shown that maxτ ∈LOCAL(G)⟨θ,<sup>¯</sup> τ ⟩ = −3β > −2β = maxµ∈MARG(G)⟨θ,<sup>¯</sup> µ⟩, which establishes that the relaxation (27) is loose for this particular problem. Moreover, the pseudomarginal vector τ defined in equation (32a) corresponds to a fractional vertex of LOCAL(G), so that we are in the geometric setting of Figure 2(c). ♦ 

## V. TREE-REWEIGHTED MESSAGE-PASSING ALGORITHMS 

The main result of the preceding section is that the problem of finding tight upper bounds, as formulated in equation (25), is equivalent to solving the relaxed linear program (27) over the constraint set LOCAL(G). A key property of this constraint set is that it is defined by a number of constraints that is at most quadratic in the number of nodes n. Solving an LP over LOCAL(G), then, is certainly feasible by various generic methods, including the simplex algorithm [e.g., 7]. It is also of interest to develop algorithms that exploit the graphical structure intrinsic to the problem. Accordingly, this section is devoted to the development of iterative algorithms with this property. An interesting property of the iterative methods developed here is that when applied to a treestructured graph, they all reduce to the ordinary maxproduct algorithm [23], [43]. For graphs with cycles, in contrast, they remain closely related to but nonetheless differ from the ordinary max-product algorithm in subtle but important ways. Ultimately, we establish a connection between particular fixed points of these iterative algorithms and optimal dual solutions of the LP relaxation (27). In this way, we show that (suitably reweighted) forms of the max-product algorithm have a variational interpretation in terms of the LP relaxation.

<!-- page 11 -->

As a corollary, our results show that the ordinary maxproduct algorithm for trees (i.e., the Viterbi algorithm) can be viewed as an iterative method for solving a particular linear program. 

We begin with some background on the notion of _max-marginals_ , and their utility in computing exact MAP estimates of tree-structured distributions [2], [14], [15], [43]. We then define an analogous notion of _pseudo-maxmarginals_ for graphs with cycles, which play a central role in the message-passing algorithms that we develop subsequently. 

## _A. Max-marginals for tree-distributions_ 

Although the notion of max-marginal can be defined for any distribution, of particular interest in the current context are the max-marginals associated with a distribution p(x; θ(T )) that is Markov with respect to some tree T = (V, E(T )). For each s ∈ V and j ∈Xs, the associated single node max-marginal is defined by a maximization over all other nodes in the graph 



Here κs > 0 is some normalization constant, included for convenience, that is independent of j but can vary from node to node. Consequently, the max-marginal νs;j is proportional to the probability of the most likely configuration under the constraint xs = j. Note that νs;j is obtained by maximizing over the random variables at all nodes t̸ = s, whence the terminology “maxmarginal”. For each edge (s, t), the joint pairwise maxmarginal is defined in an analogous manner: 



Once again, the quantity κst is a positive normalization constant that can vary from edge to edge but does not depend on (j, k). 

It is convenient to represent all the values {νs;j, j ∈ Xs} associated with a given node, and the values {νst;jk, (j, k) ∈Xs × Xt} associated with a given edge in the functional form: 



It is well-known [14] that any tree-structured distribution p(x; θ(T )) can be factorized in terms of its maxmarginals as follows: 



11 This factorization, which is entirely analogous to the more familiar one in terms of (sum)-marginals, is a special case of the more general junction tree decomposition [15], [14]. Moreover, it can be shown [15], [43] that the ordinary max-product (min-sum) algorithm computes this max-marginal factorization. The fact that this factorization can be computed in a straightforward manner for any tree is exploited in the algorithms that we develop in the sequel. 

The max-marginal factorization (36) yields a local criterion for assessing the validity of tree max-marginals. The following lemma provides a precise statement: 



holds<sup>5</sup> for every edge (s, t) ∈ E(T ). 

_Proof:_ Necessity of the edge consistency is clear. The sufficiency can be established by an inductive argument in which successive nodes are stripped from the tree by local maximization; see [15], [43] for further details. 

The max-marginal representation (36) allows the global problem of MAP estimation to be solved by performing a set of local maximization operations. In particular, suppose that the configuration x<sup>∗</sup> belongs to OPT(θ(T )), meaning that is MAP-optimal for p(x; θ(T )). For a tree, such configurations are completely characterized by _local optimality conditions_ with respect to the max-marginals, as summarized in the following: 

_Lemma 4 (Local optimality):_ Let {νs, νst} be a valid set of max-marginals for a tree-structured graph. Then a configuration x<sup>∗</sup> belongs to OPT(θ(T )) if and only if the following local optimality conditions hold: 



_Proof:_ The necessity of the conditions in equation (38) is clear. To establish sufficiency, we follow a dynamic-programming procedure. Any tree can be rooted at a particular node r ∈ V , and all edges can be directed from parent to child (s → t). To find a configuration x<sup>∗</sup> ∈ OPT(θ(T )), begin by choosing an element x<sup>∗</sup> r<sup>∈arg maxx</sup> r<sup>νr(xr).Thenproceedrecursivelydown</sup> the tree, from parent s to child t, at each step choosing the child configuration xt<sup>∗fromarg maxx</sup> t<sup>νst(x∗</sup> s<sup>, xt).</sup> 

> 5Here κ is a positive constant that depends on both the edge, and the variable over which the maximization takes place.

<!-- page 12 -->

> 12By construction, the configuration x∗ so defined is MAPoptimal; see [15], [43] for further details. 

A particularly simple condition under which the local optimality conditions (38) hold is when for each s ∈ V , the max-marginal νs has a _unique optimum_ x<sup>∗</sup> s<sup>.In</sup> this case, the MAP configuration x<sup>∗</sup> is unique with elements x<sup>∗</sup> s<sup>=arg maxx</sup> s<sup>νs(xs)thatarecomputed</sup> easily by maximizing each single node max-marginal. If this uniqueness condition does not hold, then more than one configuration is MAP-optimal for p(x; θ<sup>¯</sup> ). In this case, maximizing each single node max-marginal is no longer sufficient [43], and the dynamic-programming procedure described in the proof of Lemma 4 must be used. 

## _B. Iterative algorithms_ 

We now turn to the development of iterative algorithms for a graph G = (V, E) that contains cycles. We begin with a high-level overview of the concepts and objectives, before proceeding to a precise description. 

_1) High level view:_ The notion of max-marginal is not limited to distributions defined by tree-structured graphs, but can also be defined for graphs with cycles. Indeed, if we were able to compute the exact max-marginals of p(x; θ<sup>¯</sup> ) and each single node max-marginal had a unique optimum, then the MAP estimation problem could be solved by local optimizations.<sup>6</sup> However, computing exact max-marginals for a distribution on a general graph with cycles is an intractable task. Therefore, it is again necessary to relax our requirements. 

The basic idea, then, is to consider a vector of socalled _pseudo-max-marginals_ ν := {νs, νst}, the properties of which are to be defined shortly. The qualifier “pseudo” reflects the fact that these quantities no longer have an interpretation as exact max-marginals, but instead represent approximations to max-marginals on the graph with cycles. For a given distribution ρ over the spanning trees of the graph G and a tree T for which ρ(T ) > 0, consider the subset ν(T ), corresponding to those elements of ν associated with T — i.e., 

ν(T ) := {νs, s ∈ V } ∪{νst, (s, t) ∈ E(T )}(39). We think of ν(T ) as implicitly specifying a treestructured exponential parameter via the factorization (36), i.e.: 



which in turn implies that ν is associated with a collection of tree-structured parameters — viz.: 



> 6If a subset of the single node max-marginals had multiple optima, the situation would be more complicated. 

Now suppose that given ρ, we have a vector ν that satisfies the following properties: 

- (a) The vector ν specifies a vector θ ∈Aρ(θ<sup>¯</sup> ), meaning that θ is a ρ _-reparameterization_ of the original distribution. 

- (b) For all trees T ∈ supp(ρ), the vector ν(T ) consists of exact max-marginals for p(x; θ(T )); we refer to this condition as _tree consistency_ . 

Our goal is to iteratively adjust the elements of ν — and hence, implicitly, θ as well — such that the ρ- reparameterization condition _always_ holds, and the tree consistency condition is achieved upon convergence. In particular, we provide algorithms such that any fixed point ν<sup>∗</sup> satisfies both conditions (a) and (b). 

The ultimate goal is to use ν<sup>∗</sup> to obtain a MAP configuration for the target distribution p(x; θ<sup>¯</sup> ). The following condition turns out to be critical in determining whether or not ν<sup>∗</sup> is useful for this purpose: **Optimum specification:** The pseudo-max-marginals {νs<sup>∗, ν</sup> st<sup>∗}satisfytheoptimumspecification(OS)crite-</sup> rion if there exists at least one configuration x<sup>∗</sup> that satisfies the local optimality conditions (38) for every vertex s ∈ V and edge (s, t) ∈ E on the graph with cycles. 

Note that the OS criterion always holds for any set of _exact_ max-marginals on any graph. For the _pseudo_ -maxmarginals updated by the message-passing algorithms, in contrast, the OS criterion is no longer guaranteed to hold, as we illustrate in Example 4 to follow. 

In the sequel, we establish that when ν<sup>∗</sup> satisfies the OS criterion with respect to some configuration x<sup>∗</sup> , then any such x<sup>∗</sup> must be MAP-optimal for the target distribution. In contrast, when the OS criterion is not satisfied, the pseudo-max-marginals {νs<sup>∗, ν</sup> st<sup>∗} do not</sup> specify a MAP-optimal configuration, as can be seen by a continuation of Example 3. 

_Example 4 (Failure of the OS criterion):_ Consider the parameter vector θ<sup>¯</sup> defined in equation (31a). Let the spanning tree distribution ρ place mass 1/3 on each of the three spanning trees associated with a 3-node single cycle. With this choice, the edge appearances probabilities are ρst = 2/3 for each edge. We now define a 2-vector log νs<sup>∗oflogpseudo-max-marginals</sup> associated with node s, as well as a 2 × 2 matrix log νst<sup>∗</sup> of log pseudo-max-marginals associated with edge (s, t), in the following way: 



For each of the three trees in supp(ρ), the associated vector ν<sup>∗</sup> (T ) of pseudo-max-marginals defines a tree-structured exponential parameter θ<sup>∗</sup> (T ) as in equa-

<!-- page 13 -->

tion (40). More specifically, we have 



With this definition, it is straightforward to verify that �T 31<sup>θ∗(T ) =θ¯,meaning thattheρ-reparameterization</sup> condition holds. Moreover, for any β ∈ R, the = edgewise consistency condition maxx<sup>`′`</sup> t<sup>ν</sup> st<sup>∗(xs, xt)</sup> κ νs<sup>∗(xs)holds.Therefore,thepseudo-max-marginals</sup> are pairwise-consistent, so that by Lemma 3, they are tree-consistent for all three spanning trees. Now suppose that β > 0. In this case, the pseudomax-marginal vector ν<sup>∗</sup> does satisfy the OS criterion. Indeed, both configurations [0 0 0] and [1 1 1] achieve argmaxxs νs<sup>∗(xs)forallverticess∈V ,and</sup> argmaxxs,xt νst<sup>∗(xs, xt)foralledges(s, t)∈E.This</sup> finding is consistent with Example 3, where we demonstrated that both configurations are MAP-optimal for the original problem, and that the LP relaxation (27) is tight. Conversely, suppose that β < 0. In this case, the requirement that x<sup>∗</sup> belong to the set argmaxxs,xt νst<sup>∗(xs, xt)for</sup><sup>_all_threeedgesmeansthat</sup> x<sup>∗</sup> s̸<sup>=x</sup> t<sup>∗forallthreepairs.Sincethisconditioncannot</sup> be met, the pseudo-max-marginal fails the OS criterion for β < 0. Again, this is consistent with Example 3, where we found that for β < 0, the optimum of the LP relaxation (27) was attained only at a fractional vertex. ♦ 

_2) Direct updating of pseudo-max-marginals:_ Our first algorithm is based on updating a collection of pseudo-max-marginals {νs, νst} for a graph with cycles such that ρ-reparameterization (condition (a)) holds at every iteration, and tree consistency (condition (b)) is satisfied upon convergence. At each iteration n = 0, 1, 2, . . . , associated with each node s ∈ V is a single node pseudo-max-marginal νs<sup>n,andwitheach</sup> edge (s, t) ∈ E is a joint pairwise pseudo-max-marginal νst<sup>n.SupposethatforeachtreeTinthesupportofρ,</sup> we use these pseudo-max-marginals {νs<sup>n, ν</sup> st<sup>n}todefine</sup> a tree-structured exponential parameter θ<sup>n</sup> (T ) via equation (36). More precisely, again using the functional notation as in equation (11), the tree-structured parameter θ<sup>n</sup> (T ) is defined in terms of (element-wise) logarithms of ν<sup>n</sup> as follows: 



The general idea is to update the pseudo-maxmarginals iteratively, in such a way that the ρ- reparameterization condition is maintained, and the tree consistency condition is satisfied upon convergence. 

13 There are a number of ways in which such updates can be structured; here we distinguish two broad classes of strategies: tree-based updates, and parallel edge-based updates. _Tree-based updates_ entail performing multiple iterations of updating on a fixed tree T ∈ supp(ρ), updating only the subcollection ν(T ) of pseudo-maxmarginals associated with vertices and edges in T until it is fully tree-consistent _for this_ tree (i.e., so that the components of ν(T ) are indeed max-marginals for the distribution p(x; θ(T ))). However, by focusing on this one tree, we may be changing some of the νs and νst so that we do _not_ have tree-consistency on one or more of the other trees T<sup>′</sup> ∈ supp(ρ). Thus, the next step entails updating the pseudo-max-marginals ν(T<sup>′</sup> ) on one of the other trees and so on, until ultimately the full collection ν is consistent on every tree. In contrast, the _edge-based strategy_ involves updating the pseudo-max-marginal νst on each edge, as well as the associated single node maxmarginals νs and νt, in parallel. This edgewise strategy is motivated by Lemma 3, which guarantees that ν is consistent on every tree of the graph if and only if the edge consistency condition 



holds for every edge (s, t) of the graph with cycles. 

It should be noted that tree-based updates are computationally feasible only when the support of the spanning tree distribution ρ consists of a manageable number of trees. When applicable, however, there can be important practical benefits to tree-based updates, including more rapid convergence as well as the possibility of determining a MAP-optimal configuration _prior_ to convergence. More details on tree-based updates and their properties in more detail in Appendix C. We provide some experimental results demonstrating the advantages of treebased updates in Section V-D.2. 

Here we focus on edge-based updates, due their simplicity and close link to the ordinary max-product algorithm that will be explored in the following section. The edge-based reparameterization algorithm takes the form shown in Figure 3; a few properties are worthy of comment. First, each scalar ρst appearing in equations (46b) and (47a) is the edge appearance probability of edge (s, t) induced by the spanning tree distribution ρ, as defined in Section III-A. Second, this edge-based reparameterization algorithm is very closely related to the ordinary max-product algorithm [43]. In fact, if ρst = 1 for all edges (s, t) ∈ E, then the updates (47) are exactly equivalent to a (reparameterization form) of the usual max-product updates. We will see this equivalence explicitly in our subsequent presentation of tree-reweighted message-passing updates.

<!-- page 14 -->

14 **Algorithm 1: Edge-based reparameterization updates:** 

1. Initialize the pseudo-max-marginals {νs<sup>0, ν</sup> st<sup>0}intermsoftheoriginalexponentialparametervectoras</sup> follows: 



2. For iterations n = 0, 1, 2, . . . , update the pseudo-max-marginals as follows: 



**Fig. 3:** Edge-based reparameterization updates of the pseudo-max-marginals. 

The following lemmas summarize the key properties of the Algorithm 3. We begin by claiming that all iterates of this algorithm specify a ρ-reparameterization: 

_Lemma 5 (_ ρ _-reparameterization):_ At each iteration n = 0, 1, 2, . . . , the collection of tree-structured parameter vectors θ<sup>n</sup> = {θ<sup>n</sup> (T )}, as specified by the pseudomax-marginals {νs<sup>n, ν</sup> st<sup>n}viaequation(44),satisfiesthe</sup> ρ-reparameterization condition. 

_Proof:_ Using the initialization (46) and equation (44), for each tree T ∈ supp(ρ), we have the relation θst<sup>0(T )=θ¯st/ρstforalledges(s, t)∈E(T ),</sup> and θs<sup>0(T )</sup> = θ¯s for all vertices s ∈ V . Thus we have<sup>�</sup> T<sup>ρ(T )θ</sup> s<sup>0(T )=θ¯sforalls∈V</sup> and �T<sup>ρ(T )θ</sup> st<sup>0(T )=�</sup> T ∋(s,t)<sup>ρ(T )</sup> ρθ¯stst = θ¯st for all (s, t) ∈ E, so that ρ-reparameterization holds for n = 0. We now proceed inductively: supposing that it holds for iteration n, we prove that it also holds for iteration n+1. Using the update equation (47) and equation (44), we find that for all x ∈X , the quantity θ<sup>n+1</sup> (T )(x) is equal to 



Some algebraic re-arrangement leads to an equivalent expression (up to additive constants independent of x) for the weighted sum<sup>�</sup> T<sup>ρ(T )θn+1(T )(x):</sup> 



which, using equation (44), is seen to be equal to �T<sup>ρ(T )θn(T )(x).Thus,thestatementfollowsbythe</sup> induction hypothesis. 

Next we characterize the fixed points of the updates in step 2: 

_Lemma 6:_ Any fixed point ν<sup>∗</sup> of the updates (47) satisfies the tree consistency condition (b). 

_Proof:_ At a fixed point, we can substitute ν<sup>∗</sup> = ν<sup>n</sup> = ν<sup>n+1</sup> at all places in the updates. Doing so in equation (47b) and cancelling out common terms leads to the relation 



for all (xs, xt), from which the edgewise consistency condition (45) follows for each edge (s, t) ∈ E. The tree consistency condition then follows from Lemma 3. 



_3) Message-passing updates:_ The reparameterization updates of Algorithm 3 can also be described in terms of explicit message-passing operations. In this formulation, the pseudo-max-marginals depend on the original exponential parameter vector θ<sup>¯</sup> , as well as a set of auxiliary quantities Mst(·) associated with the edges of G. For each edge (s, t) ∈ E, Mst : Xt → R+ is a function from the state space Xt to the positive reals. The function Mst(·) represents information that is relayed from node s to node t, so that we refer to it as a “message”. The resulting algorithm is an alternative but equivalent implementation of the reparameterization updates of Algorithm 3. 

More explicitly, let us define pseudo-max-marginals {νs, νst} in terms of θ<sup>¯</sup> and a given set of messages M =

<!-- page 15 -->

where φst(xs, xt) := exp � ρ1st<sup>θ¯st(xs, xt)+θ¯s(xs)+</sup> θ¯t(xt)�. As before, these pseudo-max-marginals can be used to define a collection of tree-structured exponential parameters θ = {θ(T )} via equation (44). First, we claim that for any choice of messages, the set of tree-structured parameters so defined specifies a ρ- reparameterization: 

_Lemma 7:_ For any choice of messages, the collection {θ(T )} is a ρ-reparameterization of θ<sup>¯</sup> . 

_Proof:_ We use the definition (44) of θ(T ) in terms of {νs, νst} to write<sup>�</sup> T<sup>ρ(T )θ(T )(x)as</sup> 



Expanding out the expectation yields 



Using the definition (48) of νs and νst, we have 



As a consequence, each weighted log message ρst log Mts(xs) appears twice in equation (49): once in the term log νs(xs) with a plus sign, and once in the term log νst(xs, xt)/νs(xs)νt(xt) with a negative sign. Therefore, the messages all cancel in the summation. This establishes that for all x ∈ X<sup>n</sup> , we have<sup>�</sup> T<sup>ρ(T )θ(T )(x)=�</sup> s∈V<sup>θ¯s(xs)+</sup> �(s,t)∈E<sup>θ¯st(xs, xt).</sup> 

The message-passing updates shown in Figure 4 are designed to find a collection of pseudo-max-marginals {νs, νst} that satisfy the tree consistency condition (b). 

First, it is worthwhile noting that the message update equation (50) is closely related to the standard [23], [43] max-product updates, which correspond to taking ρst = 1 for every edge. On one hand, if the graph 

15 

G is actually a tree, any vector in the spanning tree polytope must necessarily satisfy ρst = 1 for every edge (s, t) ∈ E, so that Algorithm 2 reduces to the ordinary max-product update. However, if G has cycles, then it is impossible to have ρst = 1 for every edge (s, t) ∈ E, so that the updates in equation (50) differ from the ordinary max-product updates in three critical ways. To begin, the exponential parameters θ<sup>¯</sup> st(xs, xt) are scaled by the (inverse of the) edge appearance probability 1/ρst ≥ 1. Second, for each neighbor v ∈ Γ(t)\s, the incoming message Mvt is exponentiated by the corresponding edge appearance probability ρvt ≤ 1. Last of all , the update of message Mts — that is, from t to s along edge (s, t) — depends on the _reverse direction_ message Mst from s to t along the same edge. Despite these features, the messages can still be updated in an asynchronous manner, as in ordinary max-product [23], [43]. 

Moreover, we note that these the tree-reweighted updates are related but distinct from the attenuated maxproduct updates proposed by Frey and Koetter [24]. A feature common to both algorithms is the re-weighting of messages; however, unlike the tree-reweighted update (50), the attenuated max-product update in [24] of the message from t to s does not involve the message in the reverse direction (i.e., from s to t). 

By construction, any fixed point of Algorithm 2 specifies a set of tree-consistent pseudo-max-marginals, as summarized in the following: 

_Lemma 8:_ For any fixed point M<sup>∗</sup> of the updates (50), the associated pseudo-max-marginals ν<sup>∗</sup> defined as in equation (48a) and (48b) satisfy the tree-consistency condition. 

_Proof:_ By Lemma 3, it suffices to verify that the edge consistency condition (45) holds for all edges (s, t) ∈ E. Using the definition (48) of νs<sup>∗andν</sup> st<sup>∗,the</sup> edge consistency condition (45) is equivalent to equating exp �θ¯s(xs)��v∈Γ(s) �Mvs(xs)�ρvs with 



Pulling out all terms involving Mts(xs), and canceling out all remaining common terms yields the message update equation (50). 

_C. Existence and properties of fixed points_ 

We now consider various questions associated with Algorithms 1 and 2, including existence of fixed points,

<!-- page 16 -->

16 **Algorithm 2: Parallel tree-reweighted max-product** 



**Fig. 4.** Parallel edge-based form of tree-reweighted message-passing updates. The algorithm reduces to the ordinary max-product updates when all the edge weights ρst are set equal to one. 

convergence of the updates, and the relation of fixed points to the LP relaxation (27). As noted previously, the two algorithms (reparameterization and messagepassing) represent alternative implementations of the same updates, and hence are equivalent in terms of their fixed point and convergence properties. For the purposes of the analysis given here, we focus on the messagepassing updates given in Algorithm 2. 

With reference to the first question, in related work [43], we proved the existence of fixed points for the ordinary max-product algorithm when applied to any distribution with strictly positive compatibilities defined on an arbitrary graph. The same proof can be adapted to show that the message-update equation (50) has at least one fixed point M<sup>∗</sup> under these same conditions. Unfortunately, we do not yet have sufficient conditions to guarantee convergence on graphs with cycles; however, in practice, we find that the edge-based message-passing updates (50) converge if suitably damped. In particular, we apply damping in the logarithmic domain, so that messages are updated according to λ log Mts<sup>new</sup> + (1 − λ) log Mts<sup>old,whereM new</sup> ts is calculated in equation (50). Moreover, we note that in follow-up work, Kolmogorov [31] has developed a modified form of treebased updates for which certain convergence properties are guaranteed. 

Finally, the following theorem addresses the nature of the fixed points, and in particular provides sufficient conditions for Algorithm 2 to yield exact MAP estimates for the target distribution p(x; θ<sup>¯</sup> ), and thereby establishes a link to the dual of the LP relaxation of Theorem 1: 

_Theorem 2:_ Let M<sup>∗</sup> be a fixed point of Algorithm 2, and suppose that the associated pseudo-max-marginals ν<sup>∗</sup> satisfy the optimum specification (OS) criterion. Then the following statements hold: 

- (a) Any configuration x<sup>∗</sup> satisfying the local optimality conditions in the OS criterion is a MAP configuration for p(x; θ<sup>¯</sup> ). 

- (b) Let ω<sup>∗</sup> = log M<sup>∗</sup> be the logarithm of the fixed point M<sup>∗</sup> taken element-wise. Then a linear combination of ω<sup>∗</sup> specifies an optimal solution to the 

dual of the LP relaxation (27) of Theorem 1. 

_Proof:_ (a) By Lemma 7, the pseudo-max-marginals ν<sup>∗</sup> specify a ρ-reparameterization of p(x; θ<sup>¯</sup> ). Since the message vector M<sup>∗</sup> defining ν<sup>∗</sup> is a fixed point of the update equation (50), Lemma 8 guarantees that the tree consistency condition holds. By the optimum specification (OS) criterion, we can find a configuration x<sup>∗</sup> that is node and edgewise optimal for ν<sup>∗</sup> . By Lemma 4, the configuration x<sup>∗</sup> is optimal for every tree-structured distribution p(x; θ<sup>∗</sup> (T )). Thus, by Proposition 1, the configuration x<sup>∗</sup> is MAP-optimal for p(x; θ<sup>¯</sup> ). (b) Let M<sup>∗</sup> be a fixed point of the update equation (50), such that the pseudo-max-marginals ν<sup>∗</sup> satisfy the OS criterion. The proof involves showing that a linear combination of the vector ω<sup>∗</sup> := log M<sup>∗</sup> , defined by the element-wise logarithm of the message fixed point, is an optimal solution to a particular Lagrangian dual reformulation of the LP relaxation (27). For this proof, it is convenient to represent any pseudomarginal τ more compactly in the functional form 



For each edge (s, t) and element xs ∈Xs, define the linear function Cts(xs) := τs(xs) −<sup>�</sup> x<sup>`′`</sup> t<sup>∈Xtτst(xs, x</sup> t<sup>′),</sup> and let λts(xs) be a Lagrange multiplier associated with the constraint Cts(xs) = 0. We then consider the Lagrangian 



Note that we have rescaled the Lagrange multipliers by the edge appearance probabilities ρst > 0 so as to make the connection to the messages in Algorithm 2 as explicit as possible. For any vector of Lagrange multipliers

<!-- page 17 -->

17 λ, the dual function is defined by the maximization for every node, and arg maxxs,xt νst<sup>∗(xs, xt)forevery</sup> Qθ¯;ρ(λ) := maxτ ∈S Lθ,¯ ρ(τ, λ), over the constraint set edge. Consider the pseudomarginal vector given by 





Now our goal is to specify how to choose a particular Lagrange multiplier vector λ<sup>∗</sup> in terms of the log messages ω<sup>∗</sup> , or equivalently the pseudo-max-marginals νs<sup>∗andν</sup> st<sup>∗definedbythemessagesM ∗:=exp(ω∗).</sup> To define the link between λ<sup>∗</sup> and ν<sup>∗</sup> , we let r be an arbitrary node of the graph, and suppose that every tree T ∈ supp(ρ) is rooted at r, and the remaining edges are directed from parent-to-child. More formally, for each node s̸ = r, let π<sup>T</sup> (s) denote its unique parent. We now define 



With this definition, the Lagrangian evaluated at λ<sup>∗</sup> takes a particular form: 

_Lemma 9:_ With λ<sup>∗</sup> defined in equation (54), the Lagrangian Lθ,¯ ρ(τ, λ<sup>∗</sup> ) can be written as 



where κs and κst are constants, and F (τ, ν<sup>∗</sup> ; T ) is given by 



_Proof:_ See Appendix D. 



We now determine the form of the dual function Qθ¯;ρ(λ<sup>∗</sup> ). Note that �xs<sup>τs(xs)</sup> = 1 and �xs,xt<sup>τst(xs, xt)=1ontheconstraintsetSdefined</sup> in equation (53), so that the terms involving κs and κst play no role in the optimization. Using the definition of Q and Lemma 9, we write 



where κ :=<sup>�</sup> s<sup>κs + �</sup> (s,t)<sup>κst.</sup> Now since ν<sup>∗</sup> satisfies the OS criterion by assumption, we can find a vector x<sup>∗</sup> that achieves arg maxxs ν<sup>∗</sup> (xs) 





The following lemma is proved in Appendix E: _Lemma 10:_ For each tree T , we have maxτ ∈S F (τ, ν<sup>∗</sup> ; T ) = F (τ<sup>∗</sup> , ν<sup>∗</sup> ; T ). This lemma shows that each of the maxima on the RHS of equation (56) are achieved at the same τ<sup>∗</sup> , so that the inequality labeled (a) in equation (56) in fact holds with equality. Consequently, we have 





Since τ<sup>∗</sup> by construction satisfies all of the marginalization constraints (i.e.,<sup>�</sup> xs<sup>τ</sup> st<sup>∗(xs, xt)=τ</sup> s<sup>∗(xs)),the</sup> Lagrangian reduces to the cost function, so that we have shown that the dual value Qθ¯;ρ(λ<sup>∗</sup> ) is equal to 



or equivalently by<sup>�</sup> s∈V<sup>θ¯s(x</sup> s<sup>∗)+�</sup> (s,t)∈E<sup>θ¯st(x</sup> s<sup>∗, x∗</sup> t<sup>),</sup> which is the optimal primal value. By strong duality, the pair (τ<sup>∗</sup> , λ<sup>∗</sup> ) are primal-dual optimal. 



For a general graph with cycles, the above proof does not establish that any fixed point of Algorithm 2 (i.e., one for which ν<sup>∗</sup> does not satisfy the OS criterion) necessarily specifies a dual-optimal solution of the LP relaxation. Indeed, in follow-up work, Kolmogorov [32] has constructed a particular fixed point, for which the OS criterion is _not_ satisfied, that does not specify an optimal dual solution. However, for problems that involve only binary variables and pairwise interactions, Kolmogorov and Wainwright [33] have strengthened Theorem 2 to show that a message-passing fixed point always specifies an optimal dual solution. 

However, on a tree-structured graph, the treereweighted max-product updates reduce to the ordinary max-product (min-sum) updates, and any fixed point ν<sup>∗</sup> must satisfy the OS criterion. In this case, we can use Theorem 2 to obtain the following corollary: 

_Corollary 2 (Ordinary max-product):_ For a treestructured graph T , the ordinary max-product algorithm is an iterative method for solving the dual of the exact LP representation of the MAP problem: 

xmax∈X<sup>n⟨θ,¯φ(x)⟩</sup> = τ ∈LOCAL(max T )<sup>⟨θ,¯τ⟩.</sup> (59) _Proof:_ By Lemma 1, the MAP problem maxx∈X n⟨θ,<sup>¯</sup> φ(x)⟩ has the alternative LP representation

<!-- page 18 -->

> 18as maxτ ∈MARG(T )⟨θ,¯ τ ⟩. By Corollary 1, the relaxation based on LOCAL(T ) is exact for a tree, so that maxτ ∈MARG(T )⟨θ,<sup>¯</sup> τ ⟩ = maxτ ∈LOCAL(T )⟨θ,<sup>¯</sup> τ ⟩, from which equation (59) follows. For the case of a tree, the only valid choice of ρe is the vector of all ones, so the tree-reweighted updates must be equivalent to the ordinary max-product algorithm. The result then follows from Theorem 2. 

Here the minimization is over all binary vectors x ∈ 



<!-- Start of picture text -->
1<br>2 3<br>4<br><!-- End of picture text -->

**Fig. 5:** Simple diamond graph Gdia. 

## _D. Additional properties_ 

As proved in Corollaries 1 and 2, the techniques given here are always exact for tree-structured graphs. For graphs with cycles, the general mode-finding problem considered here includes many NP-hard problems, so that our methods cannot be expected to work for all problems. In general, their performance—more specifically, whether or not a MAP configuration can be obtained—-depends on both the graph structure, and the form of the parameter vector θ<sup>¯</sup> . In parallel and followup work to this paper, we have obtained more precise performance guarantees for our techniques when applied to particular classes of problems (e.g., binary linear coding problems [20]; binary quadratic programs [33]). We discuss these results in more detail in the sequel. 

{0, 1}<sup>4</sup> , and α, β and γ are parameters to be specified. By design, the cost function (60) is such that if we make γ sufficiently positive, then any optimal solution will either be 0<sup>4</sup> := �0 0 0 0<sup>�</sup> or 1<sup>4</sup> := �1 1 1 1<sup>�</sup> . More concretely, suppose that we set α = 0.31, β = −0.30, and γ = 2.00. With these parameter settings, it is straightforward to verify that the optimal solution is 1<sup>4</sup> . However, if we run the _ordinary_ max-product algorithm on this problem, it converges to a set of singleton and edge-based pseudo-max-marginals ν<sup>∗</sup> of the form: 



In this section, we begin with a comparison of reweighted max-product to the standard max-product. In particular, we explicitly construct a simple problem for which the ordinary max-product algorithm outputs an incorrect answer, but for which the reweighted updates provably find the global optimum. We then demonstrate the properties of edge-based versus tree-based updates, and discuss their relative merits. 

Note that these pseudo-max-marginals and the configuration 0<sup>4</sup> satisfy the OS criterion (since the optimum is uniquely attained at xs = 0 for every node, and at the pair (xs, xt) = (0, 0) for every edge); however, the global configuration 0<sup>4</sup> is _not_ the MAP configuration for the original problem. This problem shows that the ordinary max-product algorithm does not satisfy an exactness guarantee of the form given in Theorem 2. 

_1) Comparison with ordinary max-product:_ Recall that for any graph with cycles, the tree-reweighted maxproduct algorithm (Algorithm 2) differs from the ordinary max-product algorithm in terms of the reweighting of messages and potential functions, and the involvement of the reverse direction messages. Here we illustrate with a simple example that these modifications are in general necessary for a message-passing algorithm to satisfy the exactness condition of Theorem 2(a). More precisely, we construct a fixed point of the ordinary max-product algorithm that satisfies the optimum-specification (OS) criterion, yet the associated configuration x x<sup>∗</sup> is not MAPoptimal. 

In fact, for the particular class of problems exemplified necessary for a message-passing algorithm to satisfy the by equation (60), we can make a stronger assertion about exactness condition of Theorem 2(a). More precisely, we construct a fixed point of the ordinary max-product the tree-reweighted max-product algorithm: namely, it algorithm that satisfies the optimum-specification (OS) will never fail on a problem of this general form, where the couplings γ are non-negative. More specifically, in criterion, yet the associated configuration x x<sup>∗</sup> is not MAPfollow-up work to the current paper, Kolmogorov and optimal. Wainwright [33] have established theoretical guarantees In particular, consider the simple graph Gdia shown in on the performance of tree-reweighted message-passing Figure 5, and suppose that we wish to maximize a cost for problems with binary variables and pairwise coufunction of the form plings. First, it can be shown that TRW message-passing α(x1 + x4) + β(x2 + x3) + γ � �xs(xt − 1) + xt(xs −always1)� succeeds for any submodular binary problem, (s,t)∈E of which the example given in Figure 5 is a special (60) case. Although it is known [26] that such problems

<!-- page 19 -->

can be solved in polynomial time via reduction to a max-flow problem, it is nonetheless interesting that treereweighted message-passing is also successful for this class of problems. An additional result [33] is that for any pairwise binary problem (regardless of nature of the pairwise couplings), any variable s that is uniquely specified by a TRW fixed point (i.e., for which the set arg maxxs νs<sup>∗(xs)isasingleton)isguaranteedtobe</sup> correct in some globally optimal configuration. Thus, TRW fixed points can provide useful information about parts of the MAP optimal solution even when the OS criterion is not satisfied. 

_2) Comparison of edge-based and tree-based updates:_ In this section, we illustrate the empirical performance of the edge-based and tree-based updates on some sample problems. So as to allow comparison to the optimal answer even for large problems, we focus on binary problems. In this case, the theoretical guarantees [33] described above allow us to conclude that the treereweighted method yields correct information about (at least part of the) optimum, without any need to compute the exact MAP optimum by brute force. Thus, we can run simply the TRW algorithm—either the edge-based or tree-based updates—on any submodular binary problem, and be guaranteed that given a fixed point, it will either specify a globally optimal configuration (for attractive couplings), or that any uniquely specified variables (i.e., for which arg maxxs νs<sup>∗(xs)isasingleton)willbe</sup> correct (for arbitrary binary problems). 

Our comparison is between the parallel edge-based form of reweighted message-passing (Algorithm 2), and the tree-based Algorithm 3 described in Appendix C. We focus on the amount of computation, as measured by the number of messages passed along each edge, required to _either_ compute the fixed point (up to ǫ = 1× 10<sup>−8</sup> accuracy), _or_ —in the case of tree-based updates— to find a configuration x<sup>∗</sup> on which all trees agree. In this latter case, Proposition 1 guarantees that the shared configuration x<sup>∗</sup> must be globally MAP-optimal for the original problem, so that there is no need to perform any further message-passing. 

We performed trials on problems in the Ising form (2), defined on grids with n = 400 nodes. For the edge-based updates, we used the uniform setting of edge appearance probabilities ρst =<sup>n</sup> |E<sup>−</sup> |<sup>1;forthetree-basedupdates,we</sup> used two spanning trees, one with the horizontal rows plus an connecting column and the rotated version of this tree, placing weight ρ(T<sup>i</sup> ) = 2<sup>1oneachtreei=</sup> 1, 2. In each trial, the single node potentials were chosen randomly as θs ∼U[−1, 1], whereas the edge couplings were chosen in one of the following two ways. In the attractive case, we chose the couplings as θst ∼U[0, γ], where γ ≥ 0 is the edge strength. In the mixed case, we chose θst ∼U[−<sup>γ</sup> 2<sup>,γ</sup> 2<sup>].Inbothcases,weuseddamped</sup> 



<!-- Start of picture text -->
Attractive couplings 19<br>300 Edge−based<br>Tree−based<br>250<br>200<br>150<br>100<br>50<br>0<br>0.2 0.4 0.6 0.8 1 1.2 1.4 1.6<br>Coupling strength<br>(a)<br>Mixed couplings<br>160<br>Edge−based<br>Tree−based<br>140<br>120<br>100<br>80<br>60<br>40<br>2 0<br>0<br>0.2 0.4 0.6 0.8 1 1.2 1.4 1.6 1.8<br>Coupling strength<br>(b)<br>Messages per edge<br>Messages per edge<br><!-- End of picture text -->

**Fig. 6.** Comparison of parallel edge-based messagepassing (Algorithm 2) and tree-based updates (Algorithm 3 described in Appendix C) on a nearestneighbor grid with n = 400 variables. (a) Attractive couplings. (b) Mixed couplings. 

forms of the updates (linearly combining messages or pseudo-max-marginals in the logarithmic domain) with damping parameter λ = 0.50. 

We investigated the algorithmic performance for a range of coupling strengths γ for both attractive and mixed cases. For the attractive case, the TRW algorithm is theoretically guaranteed [33] to always find an optimal MAP configuration. For the mixed case, the average fraction of variables in the MAP optimal solution that the reweighted message-passing recovered was above 80% for all the examples that we considered; for mixed problems with weaker observation terms θs, this fraction can be lower [see 33]. Figure 6 shows results comparing the behavior of the edge-based and tree-based updates. In each panel, plotted on the y-axis is the number of messages passed per edge (before achieving the stopping criterion) versus the coupling strength γ. Note that for more weakly coupled problems, the tree-based updates consistently find the MAP optimum with lower computation than the edge-based updates. As the coupling strength is increased, however, the performance of the tree-based updates slows down and ultimately becomes

<!-- page 20 -->

> 20worse than the edge-based updates. In fact, for strong enough couplings, we observed on occasion that the treebased updates could fail to converge, but instead oscillate (even with small damping parameters). These empirical observations are consistent with subsequent observations and results by Kolmogorov [31], who developed a modified form of tree-based updates for which certain convergence properties are guaranteed. (In particular, in contrast to the tree-based schedule given in Appendix C, they are guaranteed to generate a monotonically nonincreasing sequence of upper bounds.) 

_3) Related work:_ In related work involving the methods described here, we have found several applications in which the tree relaxation and iterative algorithms described here are useful. For instance, we have applied the tree-reweighted max-product algorithm to a distributed data association problem involving multiple targets and sensors [13]. For the class of problem considered, the tree-reweighted max-product algorithm converges, typically quite rapidly, to a provably MAP-optimal data association. In other colloborative work, we have also applied these methods to decoding turbo-like and low density parity check (LDPC) codes [19], [18], [20], and provided finite-length performance guarantees for particular codes and channels. In the context of decoding, the fractional vertices of the polytope LOCAL(G) have a very concrete interpretation as pseudocodewords [e.g., 22], [25], [29], [45]. More broadly, it remains to further explore and analyze the range of problems for which the iterative algorithms and LP relaxations described here are suitable. 

## VI. DISCUSSION 

In this paper, we demonstrated the utility of convex combinations of tree-structured distributions in upper bounding the value of the maximum a posteriori (MAP) configuration on a Markov random field (MRF) on a graph with cycles. A key property is that this upper bound is tight if and only if the collection of tree-structured distributions shares a common optimum. Moreover, when the upper bound is tight, then a MAP configuration can be obtained for the original MRF on the graph with cycles simply by examining the optima of the tree-structured distributions. This observation motivated two approaches for attempting to obtain tight upper bounds, and hence MAP configurations. First of all, we proved that the Lagrangian dual of the problem is equivalent to a linear programming (LP) relaxation, wherein the marginal polytope associated with the original MRF is replaced with a looser constraint set formed by tree-based consistency conditions. Interestingly, this constraint set is equivalent to the constraint set in the Bethe variational formulation of the sum-product algorithm [47]; in fact, the LP relaxation itself can be 

obtained by taking a suitable limit of the “convexified” Bethe variational problem analyzed in our previous work [41], [44]. Second, we developed a family of _treereweighted max product_ algorithms that reparameterize a collection of tree-structured distributions in terms of a common set of pseudo-max-marginals on the nodes and edges of the graph with cycles. When it is possible to find a configuration that is locally optimal with respect to every single node and edge pseudo-max-marginal, then the upper bound is tight, and the MAP configuration can be obtained. Under this condition, we proved that fixed points of these message-passing algorithms specify dualoptimal solutions to the LP relaxation. A corollary of this analysis is that the ordinary max-product algorithm, when applied to trees, is solving the Lagrangian dual of an exact LP formulation of the MAP estimation problem. 

Finally, in cases in which the methods described here do not yield MAP configurations, it is natural to consider strengthening the relaxation by forming clusters of random variables, as in the Kikuchi approximations described by Yedidia et al. [47]. In the context of this paper, this avenue amounts to taking convex combinations of hypertrees, which (roughly speaking) correspond to trees defined on clusters of nodes. Such convex combinations of hypertrees lead, in the dual reformulation, to a hierarchy of progressively tighter LP relaxations, ordered in terms of the size of clusters used to form the hypertrees. On the message-passing side, it is also possible to develop hypertree-reweighted forms of generalizations of the max-product algorithm. 

_Acknowledgments_ : We thank Jon Feldman and David Karger for helpful discussions. 

## APPENDIX 

_A. Conversion from factor graph to pairwise interactions_ 

In this appendix, we briefly describe how any factor graph description of a distribution over a discrete (multinomial) random vector can be equivalently described in terms of a pairwise Markov random field [23], to which the pairwise LP relaxation based on LOCAL(G) specified by equations (9a), (9b) and (10) can be applied. To illustrate the general principle, it suffices to show how to convert a factor f123 defined on the triplet {X1, X2, X3} of random variables into a pairwise form. Say that each Xi takes values in some finite discrete space Xi. 

Given the factor graph description, we associate a new random variable Z with the factor node f , which takes values in the Cartesian product space Z := X1×X2×X3. In this way, each possible value z of Z can be put in one-to-one correspondence with a triplet (z1, z2, z3), where zi ∈Xi. For each s ∈{1, 2, 3}, we define a

<!-- page 21 -->

pairwise compatibility function ψfs, corresponding to the interaction between Z and Xs, by 



where I [zs = xs] is a {0, 1}-valued indicator function for the event {zs = xs}. We set the singleton compatility functions as 



With these definitions, it is straightforward to verify that the augmented distribution given by 



marginalizes down to f (x1, x2, x3). Thus, our augmented model with purely pairwise interactions faithfully captures the interaction among the triplet {x1, x2, x3}. 

Finally, it is straightforward to verify that if we apply the pairwise LP relaxation based on LOCAL(G) to the augmented model (61), it generates an LP relaxation in terms of the xi variables that involves singleton pseudomarginal distributions τs, and a pseudomarginal τN (f ) over the variable neighborhood of each factor f . These pseudomarginals are required to be non-negative, normalized to one, and to satisfy the pairwise consistency conditions 



for all s ∈ N (f ), and for all factor nodes f . When the factor graph defines an LDPC code, this procedure generates the LP relaxation studied in Feldman et al. [20]. More generally, this LP relaxation can be applied to factor graph distributions other than those associated with LDPC codes. 

## _B. Proof of Lemma 2_ 

By definition, we have Φ∞(θ(T )) := maxx∈X n⟨θ(T ), φ(x)⟩. We re-write this function in the following way: 



where equality (a) follows from Lemma 1, and equality (b) follows because θ(T )α = 0 for all α ∈I/ (T ). In this way, we recognize Φ∞(θ(T )) as the _support function_ of the set LOCAL(G; T ), from which it follows [28] that the conjugate dual is the indicator function of LOCAL(G; T ), as specified in equation (29). 

21 For the sake of self-containment, we provide an explicit proof of this duality relation here. If τ belongs to LOCAL(G; T ), then ⟨θ(T ), τ ⟩− Φ∞(θ(T )) ≤ 0 holds for all θ(T ) ∈E(T ), with equality for θ(T ) = 0. From this relation, we conclude that 



whenever τ ∈ LOCAL(G; T ). 

On the other hand, if τ ∈/ LOCAL(G; T ), then by the (strong) separating hyperplane theorem [28], there must exist some vector γ and constant β such that (i) ⟨γ, µ⟩≤ β for all µ ∈ LOCAL(G; T ); and (ii) ⟨γ, τ ⟩ > β. Since conditions (i) and (ii) do not depend on elements γα with α ∈I/ (T ), we can take γ ≡ γ(T ) ∈E(T ) without loss of generality. We then have 



Note that conditions (i) and (ii) are preserved under scaling of both γ(T ) and β by a positive number, so that can send the quantity (63) to positive infinity. We thus conclude that 



whenever τ ∈/ LOCAL(G; T ). This completes the proof of the lemma. 

## _C. Tree-based updates_ 

This appendix provides a detailed description of treebased updates. In this scheme, each iteration involves multiple rounds of message-passing on each tree T in the support of ρ. More specifically, the computational engine used within each iteration is the ordinary max-product algorithm, applied as an _exact_ technique to compute max-marginals for each tree-structured distribution. 

At any iteration n, we let θ<sup>n</sup> (T ) denote a set of exponential parameters for the tree T . To be clear, the notation θ<sup>n</sup> (T ) used in this appendix differs slightly from its use in the main text. In particular, unlike in the main text, we can have θα<sup>n(T )̸=θ</sup> α<sup>n(T ′)for</sup> distinct trees T = T<sup>′</sup> at immediate iterations, although upon convergence this equality will hold. Each step of the algorithm will involve computing, for every tree T ∈ supp(ρ), the max-marginals ν<sup>n</sup> (T ), associated with the tree-structured distribution p(x; θ(T )). (Once again, unlike the main text, we need not have να<sup>n(T ) = ν</sup> α<sup>n(T ′)</sup> for distinct trees T = T<sup>′</sup> .) Overall, the tree-based updates take the form given in Figure 7. 

_Termination_ : Observe that there are two possible ways in which Algorithm 3 can terminate. On one hand, the

<!-- page 22 -->

22 **Algorithm 3: Tree-based updates** 





2) For iterations n = 0, 1, 2, . . . , do the following: 

- (a) For each tree T ∈ supp(ρ), apply the ordinary max-product algorithm to compute the maxmarginals ν<sup>n</sup> (T ) corresponding to the tree-structured distribution p(x; θ<sup>n</sup> (T )). 

- (b) Check if the tree distributions share a common optimizing configuration (i.e., if ∩T OPT(θ<sup>n</sup> (T )) is non-empty). 

(i) If yes, output any shared configuration and terminate. 

(ii) If not, check to see whether or not the following agreement condition holds: 



If this agreement of all max-marginals holds, then terminate. Otherwise, form a new exponential parameter θ<sup>�</sup> as follows: 



Define θ<sup>n+1</sup> (T ) on each tree T ∈ supp(ρ) as in Step 1 with θ<sup>¯</sup> ≡ θ<sup>�</sup> , and proceed to Step 2(a). 

**Fig. 7:** Tree-based updates for finding a tree-consistent set of pseudo-max-marginals. 

algorithm stops if in Step 2(b)(i), a collection of treestructured distributions is found that all share a common optimizing configuration. Herein lies the possibility of _finite termination_ , since there is no need to wait until the values of the tree max-marginals ν<sup>n</sup> (T ) all agree for every tree. Otherwise, the algorithm terminates in Step 2(b)(ii) if the max-marginals for each tree all agree with one another, as stipulated by equation (64). 

A key property of the updates in Algorithm 3 is that they satisfy the ρ-reparameterization condition: _Lemma 11:_ For any iteration n, the tree-structured parameters {θ<sup>n</sup> (T )} of Algorithm 3 satisfy �T<sup>ρ(T )θn(T ) =θ¯.</sup> 

_Proof:_ The claim for n = 0 follows from directly the initialization in Step 1. In particular, we clearly have �T<sup>ρ(T )θ</sup> s<sup>0(T ) =θ¯sforanynodes ∈V .Foranyedge</sup> (s, t) ∈ E, we compute: 



To establish the claim for n+1, we proceed by induction. By the claim just proved, it suffices to show that θ<sup>�</sup> , as defined in equation (65), defines the same distribution as θ¯. 



Using the definition (65), we can re-express it as follows 



Recall that for each tree T , the quantities ν<sup>n</sup> (T ) are the max-marginals associated with the distribution p(x; θ(T )). Using the fact (36) that the max-marginals specify a reparameterization of p(x; θ<sup>n</sup> (T )), each term within curly braces is simply equal (up to an additive constant independent of x) to ⟨θ<sup>n</sup> (T ), φ(x)⟩. Therefore, by the induction hypothesis, the RHS of equation (66) is equal to ⟨θ,<sup>¯</sup> φ(x)⟩, so that the claim of the lemma follows. 

On the basis of Lemma 11, it is straightforward to prove the analog of Theorem 2(a) for Algorithm 3. More

<!-- page 23 -->

Recalling the definition of Fθ¯;ρ(τ, ν; T ) from equa-23 tion (55), we can write<sup>�</sup> T<sup>ρ(T )G(τ; ω∗; T )as</sup> 

specifically, whenever it outputs a configuration, it must be an exact MAP configuration for the original problem p(x; θ<sup>¯</sup> ). 



## _D. Proof of Lemma 9_ 

We first prove an intermediate result: 

_Lemma 12:_ Let νs<sup>∗andν</sup> st<sup>∗representpseudo-max-</sup> marginals, as defined as in equation (48), with the message M<sup>∗</sup> := exp(ω<sup>∗</sup> ), where the exponential is taken element-wise. Then the Lagrangian Lθ,¯ ρ(τ, ω<sup>∗</sup> ) can be written as 

or equivalently as 





where κs and κst are constants, and G(τ, ω<sup>∗</sup> ; T ) is given by 

where Cts(xs) = τs(xs) −<sup>�</sup> xt<sup>τst(xs, xt)isthecon-</sup> straint. Note that for each fixed (s, t) and xs the term �{T |t=π<sup>T</sup> (s)}<sup>ρ(T ) log ν</sup> s<sup>∗(xs)canbeinterpretedasa</sup> contribution to the Lagrange multiplier associated with the constraint Cts(xs). 



Finally, since the Lagrangian is linear in the Lagrange multipliers, we can use Lemma 12 to express the Lagrangian Lθ,¯ ρ(τ, λ<sup>∗</sup> ; T ) as 

_Proof:_ Straightforward algebraic manipulation allows us to re-express the Lagrangian Lθ,¯ ρ(τ, λ) as 



Using the definition of ν<sup>∗</sup> in terms of M<sup>∗</sup> = exp(ω<sup>∗</sup> ), we can then write Lθ,¯ ρ(τ, ω<sup>∗</sup> ) in terms of G(τ, ω<sup>∗</sup> ; T ) as 





## _E. Proof of Lemma 10_ 

Since by assumption the pseudo-max-marginals ν<sup>∗</sup> defined by M<sup>∗</sup> = exp(λ<sup>∗</sup> ) (with the exponential defined element-wise) satisfy the optimum specification criterion, we can find a configuration x<sup>∗</sup> that satisfies the local optimality conditions (38) for every node and edge on the full graph G. 

where the constants κs and κst arise from the normalization of νs<sup>∗andν</sup> st<sup>∗.</sup> 

Recall that we root all trees T a fixed vertex r ∈ V , so that each vertex s̸ = r has a unique parent denoted π<sup>T</sup> (s). Using the parent-to-child representation of the tree T , we can re-express G(τ, ω<sup>∗</sup> ; T ) as 

Since the pseudo-max-marginals ν<sup>∗</sup> are defined by a fixed point M<sup>∗</sup> = exp(λ<sup>∗</sup> ) (with the exponential defined element-wise) of the update equation (50), the pseudomax-marginals must be pairwise-consistent. More explicitly, for any edge (s, t) and xs ∈Xs, the pairwise consistency condition maxxt νst<sup>∗(xs, xt)=κstν∗(xs)</sup> holds, where κst is a positive constant independent of xs. Using this fact, we can write

<!-- page 24 -->

> 24Moreover, since by assumption the pseudo-maxmarginals ν<sup>∗</sup> satisfy the optimum specification criterion, we can find a configuration x<sup>∗</sup> that satisfies the local optimality conditions (38) for every node and edge on the full graph G. For this configuration, we have the equality 



and 



for all (s, t) ∈ E, where the final equality follows from equation (67). 

Recall the definition of τ<sup>∗</sup> from equation (57a). Using equations (68) and (69), we have 



for all s ∈ V , and 



for all (s, t) ∈ E. Both equations (70) and (71) hold for all τ ∈ S (i.e., for all non-negative τ such that<sup>�</sup> xs<sup>τs(xs)=1and�</sup> xs,xt<sup>τst(xs, xt)=</sup> 1). Finally, inequalities (70) and (71) imply that maxτ ∈S F (τ, ν<sup>∗</sup> ; T ) = F (τ<sup>∗</sup> , ν<sup>∗</sup> ; T ) as claimed. 

## REFERENCES 

- [1] S. M. Aji, G. Horn, R. J. McEliece, and M. Xu. Iterative minsum decoding of tail-biting codes. In _Proc. IEEE Information Theory Workshop, Killarney Ireland_ , pages 68–69, June 1998. 

- [2] S.M. Aji and R.J. McEliece. The generalized distributive law. _IEEE Trans. Info. Theory_ , 46:325–343, March 2000. 

- [3] S. Amari. Information geometry on a hierarchy of probability distributions. _IEEE Trans. on Information Theory_ , 47(5):1701– 1711, 2001. 

- [4] O. E. Barndorff-Nielson. _Information and exponential families_ . Wiley, Chichester, 1978. 

- [5] R. J. Baxter. _Exactly solved models in statistical mechanics_ . Academic Press, New York, 1982. 

- [6] D.P. Bertsekas. _Nonlinear programming_ . Athena Scientific, Belmont, MA, 1995. 

- [7] D. Bertsimas and J. Tsitsikilis. _Introduction to linear optimization_ . Athena Scientific, Belmont, MA, 1997. 

- [8] J. Besag. On the statistical analysis of dirty pictures. _Journal of the Royal Statistical Society, Series B_ , 48(3):259–279, 1986. 

- [9] N. Biggs. _Algebraic graph theory_ . Cambridge University Press, Cambridge, 1993. 

- [10] B. Bollob´as. _Modern graph theory_ . Springer-Verlag, New York, 1998. 

- [11] E. Boros, Y. Crama, and P. L. Hammer. Upper bounds for quadratic 0-1 maximization. _Operations Research Letters_ , 9:73– 79, 1990. 

- [12] P. Br´emaud. _Markov chains, Gibbs fields, Monte Carlo simulation, and queues_ . Springer, 1991. 

- [13] L. Chen, M. J. Wainwright, M. Cetin, and A. Willsky. Multitarget-multisensor data association using the treereweighted max-product algorithm. In _SPIE Aerosense Conference_ , April 2003. 

- [14] R. G. Cowell, A. P. Dawid, S. L. Lauritzen, and D. J. Spiegelhalter. _Probabilistic Networks and Expert Systems_ . Statistics for Engineering and Information Science. Springer-Verlag, 1999. 

- [15] A. P. Dawid. Applications of a general propagation algorithm for probabilistic expert systems. _Statistics and Computing_ , 2:25–36, 1992. 

- [16] M. Deza and M. Laurent. _Geometry of Cuts and Metric Embeddings_ . Springer-Verlag, New York, 1997. 

- [17] J. Edmonds. Matroids and the greedy algorithm. _Mathematical Programming_ , 1:127–136, 1971. 

- [18] J. Feldman, D. R. Karger, and M. J. Wainwright. Using linear programming to decode LDPC codes. In _Conference on Information Science and Systems_ , March 2003. 

- [19] J. Feldman, M. J. Wainwright, and D. R. Karger. Linear programming-based decoding of turbo-like codes and its relation to iterative approaches. In _Proc. Allerton Conf. Comm., Control and Computing_ , October 2002. 

- [20] J. Feldman, M. J. Wainwright, and D. R. Karger. Using linear programming to decode binary linear codes. _IEEE Transactions on Information Theory_ , 51:954–972, March 2005. 

- [21] G. D. Forney, Jr., F. R. Kschischang, B. Marcus, and S. Tuncel. Iterative decoding of tail-biting trellises and connections with symbolic dynamics. In _Codes, systems and graphical models_ , pages 239–264. Springer, 2001. 

- [22] G.D. Forney, Jr., R. Koetter, F. R. Kschischang, and A. Reznick. On the effective weights of pseudocodewords for codes defined on graphs with cycles. In _Codes, systems and graphical models_ , pages 101–112. Springer, 2001. 

- [23] W. T. Freeman and Y. Weiss. On the optimality of solutions of the max-product belief propagation algorithm in arbitrary graphs. _IEEE Trans. Info. Theory_ , 47:736–744, 2001. 

- [24] B. J. Frey and R. Koetter. Exact inference using the attenuated max-product algorithm. In _Advanced mean field methods: Theory and Practice_ . MIT Press, 2000. 

- [25] B. J. Frey, R. Koetter, and A. Vardy. Signal-space characterization of iterative decoding. _IEEE Trans. Info. Theory_ , 47:766–781, 2001. 

- [26] D. M. Greig, B. T. Porteous, and A. H. Seheuly. Exact maximum a posteriori estimation for binary images. _Journal of the Royal Statistical Society B_ , 51:271–279, 1989. 

- [27] P.L. Hammer, P. Hansen, and B. Simeone. Roof duality, complementation, and persistency in quadratic 0-1 optimization. _Mathematical Programming_ , 28:121–155, 1984. 

- [28] J. Hiriart-Urruty and C. Lemar´echal. _Convex analysis and minimization algorithms_ , volume 1. Springer-Verlag, New York, 1993. 

- [29] G. Horn. _Iterative decoding and pseudocodewords_ . PhD thesis, California Institute of Technology, 1999. 

- [30] R. Koetter and P. O. Vontobel. Graph-covers and iterative decoding of finite length codes. In _Proc. 3rd International Symp. on Turbo Codes_ , September 2003. 

- [31] V. Kolmogorov. Convergent tree-reweighted message-passing for energy minimization. In _International Workshop on Artificial Intelligence and Statistics_ , January 2005. 

- [32] V. Kolmogorov. Convergent tree-reweighted message-passing for energy minimization. Technical report, Microsoft Research, January 2005. Submitted to IEEE PAMI. 

- [33] V. Kolmogorov and M. J. Wainwright. On optimality properties of tree-reweighted message-passing. In _Uncertainty in Artificial Intelligence_ , July 2005. 

- [34] S. L. Lauritzen. _Graphical Models_ . Oxford University Press, Oxford, 1996.

<!-- page 25 -->

25 

- [35] R.J. McEliece, D.J.C. McKay, and J.F. Cheng. Turbo decoding as an instance of Pearl’s belief propagation algorithm. _IEEE Jour. Sel. Comm._ , 16(2):140–152, February 1998. 

- [36] T. Minka. Power ep. Technical report, Carnegie Mellon University, Department of Statistics, 2004. 

- [37] G. Rockafellar. _Convex Analysis_ . Princeton University Press, Princeton, 1970. 

- [38] A. Schrijver. _Combinatorial Optimization: Polyhedra and Efficiency_ . Springer-Verlag, New York, NY, 2003. 

- [39] S. Verd´u. _Multiuser detection_ . Cambridge University Press, Cambridge, 1998. 

- [40] A. Viterbi. Error bounds for convolutional codes and an asymptotically optimal decoding algorithm. _IEEE Trans. Info. Theory_ , IT-13:260–269, April 1967. 

- [41] M. J. Wainwright, T. S. Jaakkola, and A. S. Willsky. A new class of upper bounds on the log partition function. In _Uncertainty in Artificial Intelligence_ , volume 18, pages 536–543, August 2002. 

- [42] M. J. Wainwright, T. S. Jaakkola, and A. S. Willsky. Tree-based reparameterization framework for analysis of sum-product and related algorithms. _IEEE Trans. Info. Theory_ , 49(5):1120–1146, May 2003. 

- [43] M. J. Wainwright, T. S. Jaakkola, and A. S. Willsky. Tree consistency and bounds on the max-product algorithm and its generalizations. _Statistics and Computing_ , 14:143–166, April 2004. 

- [44] M. J. Wainwright, T. S. Jaakkola, and A. S. Willsky. A new class of upper bounds on the log partition function. _IEEE Trans. Information Theory_ , page To appear, July 2005. 

- [45] N. Wiberg. _Codes and decoding on general graphs_ . PhD thesis, University of Linkoping, Sweden, 1996. 

- [46] W. Wiegerinck and T. Heskes. Fractional belief propagation. In _NIPS_ , volume 12, pages 438–445, 2002. 

- [47] J. S. Yedidia, W. T. Freeman, and Y. Weiss. Understanding belief propagation and its generalizations. Technical Report TR200122, Mitsubishi Electric Research Labs, January 2002.

<!-- page 26 -->

<!-- Start of picture text -->
Mixed couplings<br>110<br>Edge−based<br>100 Tree−based<br>90<br>80<br>70<br>60<br>50<br>40<br>30<br>2 0<br>1 0<br>0<br>0.2 0.4 0.6 0.8 1 1.2 1.4 1.6<br>Coupling strength<br>Messages per edge<br><!-- End of picture text -->
