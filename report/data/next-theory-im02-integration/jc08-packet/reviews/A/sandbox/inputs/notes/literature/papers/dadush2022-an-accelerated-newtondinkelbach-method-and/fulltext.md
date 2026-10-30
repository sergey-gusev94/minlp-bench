<!-- page 1 -->

# An Accelerated Newton–Dinkelbach Method and its Application to Two Variables Per Inequality Systems<sup>∗</sup> 

Daniel Dadush<sup>1</sup> , Zhuan Khye Koh<sup>2</sup> , Bento Natura<sup>2</sup> , and L´aszl´o A. V´egh<sup>2</sup> 

> 1Centrum Wiskunde & Informatica, Netherlands. 

> 2Department of Mathematics, London School of Economics, UK. 

dadush@cwi.nl,{z.koh3,b.natura,l.vegh}@lse.ac.uk 

##### Abstract 

We present an accelerated, or ‘look-ahead’ version of the Newton–Dinkelbach method, a well-known technique for solving fractional and parametric optimization problems. This acceleration halves the Bregman divergence between the current iterate and the optimal solution within every two iterations. Using the Bregman divergence as a potential in conjunction with combinatorial arguments, we obtain strongly polynomial algorithms in three applications domains: (i) For linear fractional combinatorial optimization, we show a convergence bound of O(m log m) iterations; the previous best bound was O(m<sup>2</sup> log m) by Wang et al. (2006). (ii) We obtain a strongly polynomial label-correcting algorithm for solving linear feasibility systems with two variables per inequality (2VPI). For a 2VPI system with n variables and m constraints, our algorithm runs in O(mn) iterations. Every iteration takes O(mn) time for general 2VPI systems, and O(m + n log n) time for the special case of deterministic Markov Decision Processes (DMDPs). This extends and strengthens a previous result by Madani (2002) that showed a weakly polynomial bound for a variant of the Newton–Dinkelbach method for solving DMDPs. (iii) We give a simplified variant of the parametric submodular function minimization result by Goemans et al. (2017). 

## 1 Introduction 

Linear fractional optimization problems are well-studied in combinatorial optimization. Given a closed domain D ⊆ R<sup>m</sup> and c, d ∈ R<sup>m</sup> such that d<sup>⊤</sup> x > 0 for all x ∈D, the problem is 



The domain D could be either a convex set or a discrete set D ⊆{0, 1}<sup>m</sup> . Classical examples include finding minimum cost-to-time ratio cycles and minimum ratio spanning trees. One can equivalently formulate (1) as a parametric search problem. Let 



be a concave and decreasing function. Assuming (1) has a finite optimum δ, it corresponds to the unique root f (δ) = 0. 

> ∗This project has received funding from the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation programme (grant agreement nos. 757481–ScaleOpt and 805241–QIP). 

1

<!-- page 2 -->

A natural question is to investigate how the computational complexity of solving the minimum ratio problem (1) may depend on the complexity of the corresponding linear optimization problem min c<sup>⊤</sup> x s.t. x ∈D. Using the reformulation (2), one can reduce the fractional problem to the linear problem via binary search; however, the number of iterations needed to find an exact solution may depend on the bit complexity of the input. A particularly interesting question is: assuming there exists a strongly polynomial algorithm for linear optimization over a domain D, can we find a strongly polynomial algorithm for linear fractional optimization over the same domain? 

A seminal paper by Megiddo [20] introduced the parametric search technique to solve linear fractional combinatorial optimization problems. He showed that if the linear optimization algorithm only uses p(m) additions and q(m) comparisons, then there exists an O(p(m)(p(m) + q(m)) algorithm for the linear fractional optimization problem. This in particular yielded the first strongly polynomial algorithm for the minimum cost-to-time ratio cycle problem. On a very high level, parametric search works by simulating the linear optimization algorithm for the parametric problem (2), with the parameter δ ∈ R being indeterminate. 

A natural alternative approach is to solve (2) using a standard root finding algorithm. Radzik [25] showed that for a discrete domain D ⊆{0, 1}<sup>m</sup> , the discrete Newton method—in this context, also known as Dinkelbach’s method [6]—terminates in a strongly polynomial number of iterations. In contrast to parametric search, there are no restrictions on the possible operations in the linear optimization algorithm. In certain settings, such as the maximum ratio cut problem, the discrete Newton method outperforms parametric search; we refer to the comprehensive survey by Radzik [26] for details and comparison of the two methods. 

### 1.1 Our contributions 

We introduce a new, accelerated variant of Newton’s method for univariate functions. Let f : R → R ∪{−∞} be a concave function. Under some mild assumptions on f , our goal is to either find the largest root, or show that no root exists. Let δ<sup>∗</sup> denote the largest root, or in case f < 0, let δ<sup>∗</sup> denote the largest maximizer of f . For simplicity, we now describe the method for differentiable functions. This will not hold in general: functions of the form (2) will be piecewise linear if D is finite or polyhedral. The algorithm description in Section 3 uses a form with supergradients (that can be choosen arbitrarily between the left and right derivatives). 

The standard Newton method, also used by Radzik, proceeds through iterates δ<sup>(1)</sup> > δ<sup>(2)</sup> > . . . > δ<sup>(t)</sup> such that f (δ<sup>(i)</sup> ) ≤ 0, and updates δ<sup>(i+1)</sup> = δ<sup>(i)</sup> − f (δ<sup>(i)</sup> )/f<sup>′</sup> (δ<sup>(i)</sup> ). 

Our new variant uses a more aggressive ‘look-ahead’ technique. At each iteration, we compute δ = δ<sup>(i)</sup> − f (δ<sup>(i)</sup> )/f<sup>′</sup> (δ<sup>(i)</sup> ), and jump ahead to δ<sup>′</sup> = 2δ − δ<sup>(i)</sup> . In case f (δ<sup>′</sup> ) ≤ 0 and f<sup>′</sup> (δ<sup>′</sup> ) < 0, we update δ<sup>(i+1)</sup> = δ<sup>′</sup> ; otherwise, we continue with the standard iterate δ. 

This modification leads to an improved and at the same time simplified analysis based on the Bregman divergence Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) = f (δ<sup>(i)</sup> ) − f (δ<sup>∗</sup> ) + f<sup>′</sup> (δ<sup>(i)</sup> )(δ<sup>∗</sup> − δ<sup>(i)</sup> ). We show that this decreases by a factor of two between any two iterations. 

A salient feature of the algorithm is that it handles both feasible and infeasible outcomes in a unified framework. In the context of linear fractional optimization, this means that the assumption d<sup>⊤</sup> x > 0 for all x ∈D in (1) can be waived. Instead, d<sup>⊤</sup> x > 0 is now added as a feasibility constraint to (1). This generalization is important when we use the algorithm to solve two variables per inequality systems. 

This general result leads to improvements and simplifications of a number of algorithms using the discrete Newton method. 

- For linear fractional combinatorial optimization, namely the setting (1) with D ⊆{0, 1}<sup>m</sup> , we 

2

<!-- page 3 -->

obtain an O(m log m) bound on the number of iterations, a factor m improvement over the previous best bound O(m<sup>2</sup> log m) by Wang et al. [33] from 2006. We remark that Radzik’s first analysis [25] yielded a bound of O(m<sup>4</sup> log<sup>2</sup> m) iterations, improved to O(m<sup>2</sup> log<sup>2</sup> m) in [26]. 

- Goemans et al. [10] used the discrete Newton method to obtain a strongly polynomial algorithm for parametric submodular function minimization. We give a simple new variant of this result with the same asymptotic running time, using the accelerated algorithm. 

- For two variable per inequality (2VPI) systems, we obtain a strongly polynomial label-correcting algorithm. This will be discussed in more detail next. 

### 1.2 Two variables per inequality systems 

A major open question in the theory of linear programming (LP) is whether there exists a strongly polynomial algorithm for LP. This problem is one of Smale’s eighteen mathematical challenges for the twenty-first century [29]. An LP algorithm is strongly polynomial if it only uses elementary arithmetic operations (+, −, ×, /) and comparisons, and the number of such operations is polynomially bounded in the number of variables and constraints. Furthermore, the algorithm needs to be in PSPACE, i.e. the numbers occurring in the computations must remain polynomially bounded in the input size. 

The notion of a strongly polynomial algorithm was formally introduced by Megiddo [21] in 1983 (using the term ‘genuinely polynomial’ ), where he gave the first such algorithm for two variables per inequality (2VPI) systems. These are feasibility LPs where every inequality contains at most two variables. More formally, let M2(n, m) be the set of n × m matrices with at most two nonzero entries per column. A 2VPI system is of the form A<sup>⊤</sup> y ≤ c for A ∈M2(n, m) and c ∈ R<sup>m</sup> . 

If we further require that every inequality has at most one positive and at most one negative coefficient, it is called a monotone two variables per inequality (M2VPI) system. A simple and efficient reduction is known from 2VPI systems with n variables and m inequalities to M2VPI systems with 2n variables and ≤ 2m inequalities [7, 13] (sketch in Appendix B.1). 

Connection between 2VPI and parametric optimization An M2VPI system has a natural 

graphical interpretation: after normalization, we can assume every constraint is of the form yu − γeyv ≤ ce. Such a constraint naturally maps to an arc e = (u, v) with gain factor γe and cost ce. Based on Shostak’s work [28] that characterized feasibility in terms of this graph, Aspvall and Shiloach [2] gave the first weakly polynomial algorithm for M2VPI systems. 

We say that a directed cycle C is flow absorbing if<sup>�</sup> e∈C<sup>γe< 1 and flow generatingif �</sup> e∈C<sup>γe></sup> 1. Every flow absorbing cycle C implies an upper bound for every variable yu incident to C; similarly, flow generating cycles imply lower bounds. The crux of Aspvall and Shiloach’s algorithm is to find the tightest upper and lower bounds for each variable yu. 

Finding these bounds corresponds to solving fractional optimization problems of the form (1), where D ⊆ R<sup>m</sup> describes ‘generalized flows’ around cycles. The paper [2] introduced the Grapevine algorithm—a natural modification the Bellman-Ford algorithm—to decide whether the optimum ratio is smaller or larger than a fixed value δ. The optimum value can found using binary search on the parameter. 

Megiddo’s strongly polynomial algorithm [21] replaced the binary search framework in Aspvall and Shiloach’s algorithm by extending the parametric search technique in [20]. Subsequently, Cohen and Megiddo [3] devised faster strongly polynomial algorithms for the problem. The current fastest 

3

<!-- page 4 -->

strongly polynomial algorithm is given by Hochbaum and Naor [14], an efficient Fourier–Motzkin elimination with running time of O(mn<sup>2</sup> log m). 

2VPI via Newton’s method Since Newton’s method proved to be an efficient and viable alternative to parametric search, a natural question is to see whether it can solve the parametric problems occuring in 2VPI systems. Radzik’s fractional combinatorial optimization results [25, 26] are not directly applicable, since the domain D in this setting is a polyhedron and not a discrete set.<sup>1</sup> Madani [19] used a variant of the Newton–Dinkelbach method as a tool to analyze the convergence of policy iteration on deterministic Markov Decision Processes (DMDPs), a special class of M2VPI systems (discussed later in more detail). He obtained a weakly polynomial convergence bound; it remained open whether such an algorithm could be strongly polynomial. 

Our 2VPI algorithm We introduce a new type of strongly polynomial 2VPI algorithm by combining the accelerated Newton–Dinkelbach method with a ‘variable fixing’ analysis. Variable fixing was first introduced in the seminal work of Tardos [30] on minimum-cost flows, and has been a central idea of strongly polynomial algorithms, see in particular [11, 27] for cycle cancelling minimum-cost flow algorithms, and [23, 32] for maximum generalized flows, a dual to the 2VPI problem. 

We show that for every iterate δ<sup>(i)</sup> , there is a constraint that has been ‘actively used’ at δ<sup>(i)</sup> but will not be used ever again after a strongly polynomial number of iterations. The analysis combines the decay in Bregman-divergence shown in the general accelerated Newton–Dinkelbach analysis with a combinatorial ‘subpath monotonicity’ property. 

Our overall algorithm can be seen as an extension of Madani’s DMDP algorithm. In particular, we adapt his ‘unfreezing’ idea: the variables yu are admitted to the system one-by-one, and the accelerated Newton–Dinkelbach method is used to find the best ‘cycle bound’ attainable at the newly admitted yu in the graph induced by the current variable set. This returns a feasible solution or reports infeasibility within O(m) iterations. As every iteration takes O(mn) time, our overall algorithm terminates in O(m<sup>2</sup> n<sup>2</sup> ) time. For the special setting of deterministic MDPs, the runtime per iteration improves to O(m + n log n), giving a total runtime of O(mn(m + n log n)). 

Even though our running time bound is worse than the state-of-the-art 2VPI algorithm [14], it is of a very different nature from all previous 2VPI algorithms. In fact, our algorithm is a label correcting algorithm, naturally fitting to the family of algorithms used in other combinatorial optimization problems with constraint matrices from M2(n, m) such as maximum flow, shortest paths, minimum-cost flow, and generalized flow problems. We next elaborate on this connection. 

Label-correcting algorithms An important special case of M2VPI systems corresponds to the shortest paths problem: given a directed graph G = (V, E) with target node t ∈ V and arc costs c ∈ R<sup>E</sup> , we associate constraints yu − yv ≤ ce for every arc e = (u, v) ∈ E and yt = 0. If the system is feasible and bounded, the pointwise maximal solution corresponds to the shortest path labels to t; an infeasible system contains a negative cost cycle. A generic label-correcting algorithm maintains distance labels y that are upper bounds on the shortest path distances to t. The labels are decreased according to violated constraints. Namely, if yu − yv > ce, then decreasing yu to ce + yv gives a smaller valid distance label at u. We terminate with the shortest path labels once all constraints are satisfied. The Bellman–Ford algorithm for the shortest paths problem is a particular 

> 1The problem could be alternatively formulated with D ⊆{0, 1}m but with nonlinear functions instead of c⊤x and d<sup>⊤</sup> x. 

4

<!-- page 5 -->

implementation of the generic label-correcting algorithm; we refer the reader to [1, Chapter 5] for more details. 

It is a natural question if label-correcting algorithms can be extended to general M2VPI systems, where constraints are of the form yu −γeyv ≤ ce for ‘gain/loss factors’ γe ∈ R>0 associated with each arc. A fundamental property of M2VPI systems is that, whenever bounded, a unique pointwise maximal solution exists, i.e. a feasible solution y<sup>∗</sup> such that y ≤ y<sup>∗</sup> for every feasible solution y. A label-correcting algorithm for such a setting can be naturally defined as follows. Let us assume that the problem is bounded. The algorithm should proceed via a decreasing sequence y<sup>(0)</sup> ≥ y<sup>(1)</sup> ≥ . . . ≥ y<sup>(k)</sup> of labels that are all valid upper bounds on any feasible solution y to the system. The algorithm either terminates with the unique pointwise maximal solution y<sup>(k)</sup> = y<sup>∗</sup> , or finds an infeasibility certificate. 

The basic label-correcting operation is the ‘arc update’, decreasing yu to min{yu, ce + γeyv} for some arc e = (u, v) ∈ E. Such updates suffice in the shortest path setting. However, in the general setting arc operations only may not lead to finite termination. Consider a system with only two variables, yu and yv, and two constraints, yu − yv ≤ 0, and yv − 2<sup>1yu≤−1.The alternating sequence</sup> of arc updates converges to (yu<sup>∗, y</sup> v<sup>∗)=(−2, −2),butdoesnotfinitelyterminate.Inthisexample,</sup> we can ‘detect’ the cycle formed by the two arcs, that implies the bound yu −<sup>1</sup> 2<sup>yu≤−1.</sup> 

Shostak’s [28] result demonstrates that arc updates, together with such ‘cycle updates’ should be sufficient for finite termination. Our M2VPI algorithm amounts to the first strongly polynomial label-correcting algorithm for general M2VPI systems, using arc updates and cycle updates. 

Deterministic Markov decision processes A well-studied special case of M2VPI systems in which γ ≤ 1 is known as deterministic Markov decision process (DMDP). A policy corresponds to selecting an outgoing arc from every node, and the objective is to find a policy that minimizes the total discounted cost over an infinite time horizon. The pointwise maximal solution of this system corresponds to the optimal values of a policy. The standard policy iteration, value iteration, and simplex algorithms can be all interpreted as variants of the label-correcting framework.<sup>2</sup> Value iteration can be seen as a generalization of the Bellman–Ford algorithm to the DMDP setting. As our previous example shows, value iteration may not be finite. One could still consider as the termination criterion the point where value iteration ‘reveals’ the optimal policy, i.e. updates are only performed using constraints that are tight in the optimal solution. If each discount factor γuv is at most γ<sup>′</sup> for some γ<sup>′</sup> > 0, then it is well-known that value iteration converges at the rate 1/(1 − γ<sup>′</sup> ). This is in fact true more generally, for nondeterministic MDPs. However, if the discount factors can be arbitrarily close to 1, then Feinberg and Huang [8] showed that value iteration cannot reveal the optimal policy in strongly polynomial time even for DMDPs. Post and Ye [24] proved that simplex with the highest gain pivoting rule is strongly polynomial for DMDPs; this was later improved by Hansen et al. [12]. These papers heavily relies on the assumption γ ≤ 1 , and does not seem to extend to general M2VPI systems. 

Madani’s previously mentioned work [19] used a variant of the Newton–Dinkelbach method as a tool to analyze the convergence of policy iteration on deterministic MDPs, and derived a weakly polynomial runtime bound. 

Paper organization We start by giving preliminaries and introducing notation in Section 2. In Section 3, we present an accelerated Newton’s method for univariate concave functions, and apply it to linear fractional combinatorial optimization and linear fractional programming. Section 

> 2The value sequence may violate monotonicity in certain cases of value iteration. 

5

<!-- page 6 -->

4 contains our main application of the method to the 2VPI problem. Our results on parametric submodular function minimization are in Section 5. Missing proofs can be found in the appendix. 

## 2 Preliminaries 

Let R+ and R++ be the nonnegative and positive reals respectively, and denote R<sup>¯</sup> := R ∪{±∞}. Given a proper concave function f : R → R<sup>¯</sup> , let dom(f ) := {x : −∞ < f (x) < ∞} be the effective domain of f . For a point x0 ∈ dom(f ), denote the set of supergradients of f at x0 as ∂f (x0) := {g : f (x) ≤ f (x0) + g(x − x0) ∀x ∈ R}. If x0 is in the interior of dom(f ), then ∂f (x0) = [f−<sup>′(x0), f ′</sup> +<sup>(x0)],where f ′</sup> −<sup>(x0) and f ′</sup> +<sup>(x0) are the left and right derivatives.Throughout,</sup> we use log(x) = log2(x) to indicate base 2 logarithm. For x, y ∈ R<sup>m</sup> , we let x ◦ y ∈ R<sup>m</sup> denote the element-wise product of the two vectors. 

## 3 An Accelerated Newton–Dinkelbach Method 

Let f : R → R<sup>¯</sup> be a proper concave function such that f (δ) ≤ 0 and ∂f (δ) ∩ R<0̸ = ∅ for some δ ∈ dom(f ). Given a suitable starting point, as well as value and supergradient oracles of f , the Newton–Dinkelbach method either computes the largest root of f or declares that it does not have a root. In this paper, we make the mild assumption that f has a root or attains its maximum. Consequently, the point 



is well-defined. It is the largest root of f if f has a root. Otherwise, it is the largest maximizer of f . Therefore, the Newton–Dinkelbach method returns δ<sup>∗</sup> if f has a root, and certifies that f (δ<sup>∗</sup> ) < 0 otherwise. 

The algorithm takes as input an initial point δ<sup>(1)</sup> ∈ dom(f ) and a supergradient g<sup>(1)</sup> ∈ ∂f (δ<sup>(1)</sup> ) such that f (δ<sup>(1)</sup> ) ≤ 0 and g<sup>(1)</sup> < 0. At the start of every iteration i ≥ 1, it maintains a point δ<sup>(i)</sup> ∈ dom(f ) and a supergradient g<sup>(i)</sup> ∈ ∂f (δ<sup>(i)</sup> ) where f (δ<sup>(i)</sup> ) ≤ 0. If f (δ<sup>(i)</sup> ) = 0, then it returns δ<sup>(i)</sup> as the largest root of f . Otherwise, a new point δ := δ<sup>(i)</sup> − f (δ<sup>(i)</sup> )/g<sup>(i)</sup> is generated. Now, there are two scenarios in which the algorithm terminates and reports that f does not have a root: (1) f (δ) = −∞; (2) f (δ) < 0 and g ≥ 0 where g ∈ ∂f (δ) is the supergradient given by the oracle. If both scenarios do not apply, the next point and supergradient is set to δ<sup>(i+1)</sup> := δ and g<sup>(i+1)</sup> := g respectively. Then, a new iteration begins. 

According to this update rule, observe that g<sup>(i)</sup> < 0 except possibly in the final iteration when f (δ<sup>(i)</sup> ) = 0. This proves the correctness of the algorithm. Indeed, δ<sup>(i)</sup> = δ<sup>∗</sup> if f (δ<sup>(i)</sup> ) = 0. On the other hand, if either of the aforementioned scenarios apply, then combining it with f (δ<sup>(i)</sup> ) < 0 and g<sup>(i)</sup> < 0 certifies that f (δ<sup>∗</sup> ) < 0. 

The following lemma shows that δ<sup>(i)</sup> is monotonically decreasing while f (δ<sup>(i)</sup> ) is monotonically increasing. Furthermore, g<sup>(i)</sup> is monotonically increasing except in the final iteration where it may remain unchanged. The lemma also illustrates the useful property that |f (δ<sup>(i)</sup> )| or |g<sup>(i)</sup> | decreases geometrically. These are well-known facts and similar statements can be found in e.g. Radzik [26, Lemmas 3.1 & 3.2]. 

Lemma 3.1. For every iteration i ≥ 2, we have δ<sup>∗</sup> ≤ δ<sup>(i)</sup> < δ<sup>(i−1)</sup> , f (δ<sup>∗</sup> ) ≥ f (δ<sup>(i)</sup> ) > f (δ<sup>(i−1)</sup> ) and g<sup>(i)</sup> ≥ g<sup>(i−1)</sup> , where the last inequality holds at equality if and only if g<sup>(i)</sup> = infg∈∂f (δ(i)) g, g<sup>(i−1)</sup> = supg∈∂f (δ(i−1)) g and f (δ<sup>(i)</sup> ) = 0. Moreover, 



6

<!-- page 7 -->

Our analysis of the Newton–Dinkelbach method utilizes the Bregman divergence associated with f as a potential. Even though the original definition requires f to be differentiable and strictly concave, it can be naturally extended to our setting in the following way. 

Definition 3.2. Given a proper concave function f : R → R<sup>¯</sup> , the Bregman divergence associated with f is defined as 



for all δ, δ<sup>′</sup> ∈ dom(f ) such that ∂f (δ)̸ = ∅. 

Since f is concave, the Bregman divergence is nonnegative. The next lemma shows that Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) is monotonically decreasing except in the final iteration where it may remain unchanged. Lemma 3.3. For every iteration i ≥ 2, we have Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) ≤ Df (δ<sup>∗</sup> , δ<sup>(i−1)</sup> ) which holds at equality if and only if g<sup>(i−1)</sup> = inf g∈∂f (δ(i−1)) g and f (δ<sup>(i)</sup> ) = 0. 

To accelerate this classical method, we perform an aggressive guess δ<sup>′</sup> = 2δ − δ<sup>(i)</sup> < δ on the next point at the end of every iteration i. We call this procedure look-ahead, which is implemented on Lines 7–10 of Algorithm 1. Let g<sup>′</sup> ∈ ∂f (δ<sup>′</sup> ) be the supergradient returned by the oracle. If −∞ < f (δ<sup>′</sup> ) < 0 and g<sup>′</sup> < 0, then the next point and supergradient are set to δ<sup>(i+1)</sup> := δ<sup>′</sup> and g<sup>(i+1)</sup> := g<sup>′</sup> respectively as δ<sup>′</sup> ≥ δ<sup>∗</sup> . In this case, we say that look-ahead is successful in iteration i. Otherwise, we proceed as usual by taking δ<sup>(i+1)</sup> := δ and g<sup>(i+1)</sup> := g. It is easy to verify that Lemmas 3.1 and 3.3 also hold for Algorithm 1. 

#### Algorithm 1: Look-aheadNewton 

input : Value and supergradient oracles for a proper concave function f , an initial point δ<sup>(1)</sup> ∈ dom(f ) and supergradient g<sup>(1)</sup> ∈ ∂f (δ<sup>(1)</sup> ) where f (δ<sup>(1)</sup> ) ≤ 0 and g<sup>(1)</sup> < 0. 

output : The largest root of f if it exists; report NO ROOT otherwise. 

1 i ← 1 2 while f (δ<sup>(i)</sup> ) < 0 do 3 δ ← δ<sup>(i)</sup> − f (δ<sup>(i)</sup> )/g<sup>(i)</sup> 4 g ∈ ∂f (δ) /* Empty if f (δ) = −∞ */ 5 if f (δ) = −∞ or (f (δ) < 0 and g ≥ 0) then 6 return NO ROOT 7 δ<sup>′</sup> ← 2δ − δ<sup>(i)</sup> /* Look-ahead guess */ 8 g<sup>′</sup> ∈ ∂f (δ<sup>′</sup> ) /* Empty if f (δ<sup>′</sup> ) = −∞ */ 9 if −∞ < f (δ<sup>′</sup> ) < 0 and g<sup>′</sup> < 0 then /* Is the guess successful? */ 10 δ ← δ<sup>′</sup> , g ← g<sup>′</sup> 11 δ<sup>(i+1)</sup> ← δ, g<sup>(i+1)</sup> ← g 12 i ← i + 1 

13 return δ<sup>(i)</sup> 

If look-ahead is successful, then we have made significant progress. Otherwise, by our choice of δ<sup>′</sup> , we learn that we are not too far away from δ<sup>∗</sup> . The next lemma demonstrates the advantage of using the look-ahead Newton–Dinkelbach method. It exploits the proximity to δ<sup>∗</sup> to produce a geometric decay in the Bregman divergence of δ<sup>(i)</sup> and δ<sup>∗</sup> . 

7

<!-- page 8 -->

Lemma 3.4. For every iteration i > 2 in Algorithm 1, we have Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) < 2<sup>1Df(δ∗, δ(i−2)).</sup> Proof. Fix an iteration i > 2 of Algorithm 1. Let g+<sup>(i)=min</sup> g∈∂f (δ<sup>(i)</sup> )<sup>gdenotetherightderivative</sup> of f at δ<sup>(i)</sup> . From Lemma 3.1, we know that δ<sup>∗</sup> ≤ δ<sup>(i)</sup> < δ<sup>(i−1)</sup> < δ<sup>(i−2)</sup> , 0 ≥ f (δ<sup>∗</sup> ) ≥ f (δ<sup>(i)</sup> ) > f (δ<sup>(i−1)</sup> ) > f (δ<sup>(i−2)</sup> ) and 0 > g+<sup>(i)≥g(i−1)>g(i−2).Sinceδ∗≤δ(i),weseethatDf(δ∗, δ(i))=</sup> f (δ<sup>(i)</sup> ) + g+<sup>(i)(δ∗−δ(i)) −f(δ∗).</sup> 

Assume first that the look-ahead step in iteration i − 1 was successful. We now claim that 0 < −2g+<sup>(i)≤−g(i−1).Toseethis,wehavethat</sup> 





The desired inequality nows follows from Df (δ<sup>∗</sup> , δ<sup>(i−2)</sup> ) > Df (δ<sup>∗</sup> , δ<sup>(i−1)</sup> ) by Lemma 3.3. 

Now assume that the look-ahead step at iteration i − 1 was unsuccessful. This implies that 2δ<sup>(i)</sup> − δ<sup>(i−1)</sup> ≤ δ<sup>∗</sup> ⇔ 2(δ<sup>(i)</sup> − δ<sup>∗</sup> ) ≤ δ<sup>(i−1)</sup> − δ<sup>∗</sup> , i.e. that the look-ahead step “went past or exactly to” δ<sup>∗</sup> . We compare Bregman-divergences as follows: 



This concludes the proof. 

In the remaining of this section, we apply the accelerated Newton–Dinkelbach method to linear fractional combinatorial optimization and linear fractional programming. The application to parametric submodular function minimization is in Section 5. 

8

<!-- page 9 -->

### 3.1 Linear Fractional Combinatorial Optimization 

The problem (1) with D ⊆{0, 1}<sup>m</sup> is known as linear fractional combinatorial optimization. Radzik [25] showed that the Newton–Dinkelbach method applied to the function f (δ) as in (2) terminates in a strongly polynomial number of iterations. Recall that f (δ) = minx∈D(c − δd)<sup>⊤</sup> x. By the assumption d<sup>⊤</sup> x > 0 for all x ∈D, this function is concave, strictly decreasing, finite and piecewiselinear. Hence, it has a unique root. Moreover, f (δ) < 0 and ∂f (δ) ∩ R<0̸ = ∅ for sufficiently large δ. To implement the value and supergradient oracles, we assume that a linear optimization oracle over D is available, i.e. it returns an element in arg minx∈D(c − δd)<sup>⊤</sup> x for any δ ∈ R. 

Our result for the accelerated variant improves the state-of-the-art bound O(m<sup>2</sup> log m) by Wang et al. [33] on the standard Newton–Dinkelbach method. We will need the following lemma, given by Radzik and credited to Goemans in [26]. It gives a strongly polynomial bound on the length of a geometrically decreasing sequence of sums. 

Lemma 3.5 ([26]). Let c ∈ R<sup>m</sup> +<sup>andx(1), x(2), . . . , x(k)∈{−1, 0, 1}m.If0 < c⊤x(i+1)≤1</sup> 2<sup>c⊤x(i)for</sup> all i < k, then k = O(m log m). 

Theorem 3.6. Algorithm 1 converges in O(m log m) iterations for linear fractional combinatorial optimization problems. 

Proof. Observe that Algorithm 1 terminates in a finite number of iterations because f is piecewise linear. Let δ<sup>(1)</sup> > δ<sup>(2)</sup> > · · · > δ<sup>(k)</sup> = δ<sup>∗</sup> denote the sequence of iterates at the start of Algorithm 1. Since f is concave, we have Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) ≥ 0 for all i ∈ [k]. For each i ∈ [k], pick x<sup>(i)</sup> ∈ arg minx∈D(c − δ<sup>(i)</sup> d)<sup>⊤</sup> x which maximizes d<sup>⊤</sup> x. This is well-defined because f is finite. Note that −d<sup>⊤</sup> x<sup>(i)</sup> = min ∂f (δ<sup>(i)</sup> ). As f (δ<sup>∗</sup> ) = 0, the Bregman divergence of δ<sup>(i)</sup> and δ<sup>∗</sup> can be written as 



According to Lemma 3.4, (c − δ<sup>∗</sup> d)<sup>⊤</sup> x<sup>(i)</sup> = Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) < 2<sup>1Df(δ∗, δ(i−2)) =1</sup> 2<sup>(c −δ∗d)⊤x(i−2)forall</sup> 3 ≤ i ≤ k. By Lemma 3.3, we also know that Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) > 0 for all 1 ≤ i ≤ k − 2. Thus, applying Lemma 3.5 yields k = O(m log m). 

### 3.2 Linear Fractional Programming 

We next consider linear fractional programming, an extension of (1) with the assumption that the domain D ⊆ R<sup>m</sup> is a polyhedron, but removing the condition d<sup>⊤</sup> x > 0 for x ∈D. For c, d ∈ R<sup>m</sup> , the problem is 



For the problem to be meaningful, we assume that D ∩ �x : d<sup>⊤</sup> x > 0� = ∅. The common form in the literature assumes d<sup>⊤</sup> x > 0 for all x ∈D as in (1); we consider the more general setup for the purpose of solving M2VPI systems in Section 4. It is easy to see that any linear fractional combinatorial optimization problem on a domain X ⊆{0, 1}<sup>m</sup> can be cast as a linear fractional program with the polytope D = conv(X ) because c<sup>⊤</sup> x/d¯<sup>⊤</sup> x¯ ≥ minx∈X c<sup>⊤</sup> x/d<sup>⊤</sup> x for all x¯ ∈D. The next theorem characterizes when (F) is unbounded. 

Theorem 3.7. If D ∩ �x : d<sup>⊤</sup> x > 0� = ∅, then the optimal value of (F) is −∞ if and only if at least one of the following two conditions hold: 

1. There exists x ∈D such that c<sup>⊤</sup> x < 0 and d<sup>⊤</sup> x = 0; 

9

<!-- page 10 -->

2. There exists r ∈ R<sup>m</sup> such that c<sup>⊤</sup> r < 0, d<sup>⊤</sup> r = 0 and x + λr ∈D for all x ∈D, λ ≥ 0. 

Proof. By the Minkowski-Weyl Theorem, the polyhedron D<sup>¯</sup> := D ∩{x : d<sup>⊤</sup> x ≥ 0} can be written as 



for some vectors g1, . . . , gk and h1, . . . , hℓ. Note that d<sup>⊤</sup> gi ≥ 0 for all i ∈ [k] and d<sup>⊤</sup> hj ≥ 0 for all j ∈ [ℓ]. Let x<sup>◦</sup> ∈D ∩{x : d<sup>⊤</sup> x > 0}. If there exists i ∈ [k] such that c<sup>⊤</sup> gi < 0 and d<sup>⊤</sup> gi = 0 or j ∈ [ℓ] such that c<sup>⊤</sup> hj < 0 and d<sup>⊤</sup> hj = 0, then, 



as in Condition 1 or Condition 2. 

Otherwise, the fractional value of any element in D ∩{x : d<sup>⊤</sup> x > 0} can be lower bounded by 



where the last expression is finite by the assumption that D ∩{x : d<sup>⊤</sup> x > 0} is non-empty. 

Example 3.8. Unlike in linear programming, the optimal value may not be attained even if it is finite. Consider the instance given by inf(−x1 + x2)/(x1 + x2) subject to x1 + x2 > 0 and −x1 + x2 = 1. The numerator is equal to 1 for any feasible solution, while the denominator can be made arbitrarily large. Hence, the optimal value of this program is 0, which is not attained in the feasible region. 

We use the Newton–Dinkelbach method for f as in (2), that is, f (δ) = inf x∈D(c − δd)<sup>⊤</sup> x. Since D̸ = ∅, f (δ) < ∞ for all δ ∈ R. By the Minkowski–Weyl theorem, there exist finitely many points P ⊆D such that f (δ) = minx∈P (c − δd)<sup>⊤</sup> x for all δ ∈ dom(f ). Hence, f is concave and piecewise linear. Observe that f (δ) > −∞ if and only if every ray r in the recession cone of D satisfies (c − δd)<sup>⊤</sup> r ≥ 0. For f to be proper, we need to assume that Condition 2 in Theorem 3.7 does not hold. Moreover, we require the existence of a point δ<sup>′</sup> ∈ dom(f ) such that f (δ<sup>′</sup> ) = (c − δ<sup>′</sup> d)<sup>⊤</sup> x<sup>′</sup> ≤ 0 for some x<sup>′</sup> ∈D with d<sup>⊤</sup> x<sup>′</sup> > 0. It follows that f has a root or attains its maximum because dom(f ) is closed. We are ready to characterize the optimal value of (F) using f . 

Lemma 3.9. Assume that there exists δ<sup>′</sup> ∈ dom(f ) such that f (δ<sup>′</sup> ) = (c − δ<sup>′</sup> d)<sup>⊤</sup> x<sup>′</sup> ≤ 0 for some x<sup>′</sup> ∈D with d<sup>⊤</sup> x<sup>′</sup> > 0. If f has a root, then the optimal value of (F) is equal to the largest root and is attained. Otherwise, the optimal value is −∞. 

Proof. Recall the definition of δ<sup>∗</sup> = max({δ : f (δ) = 0} ∪ arg max f (δ)). By our assumption on f , there exists x<sup>∗</sup> ∈D such that f (δ<sup>∗</sup> ) = (c − δ<sup>∗</sup> d)<sup>⊤</sup> x<sup>∗</sup> and d<sup>⊤</sup> x<sup>∗</sup> > 0. If f has a root, then f (δ<sup>∗</sup> ) = 0. This implies that c<sup>⊤</sup> x/d<sup>⊤</sup> x ≥ δ<sup>∗</sup> = c<sup>⊤</sup> x<sup>∗</sup> /d<sup>⊤</sup> x<sup>∗</sup> for all x ∈D with d<sup>⊤</sup> x > 0 as desired. Next, assume that f does not have a root. Then f (δ<sup>∗</sup> ) < 0 and 0 ∈ ∂f (δ<sup>∗</sup> ). By convexity, there exists x¯ ∈D such that (c − δ<sup>∗</sup> d)<sup>⊤</sup> x¯ = f (δ<sup>∗</sup> ) < 0 and d<sup>⊤</sup> x¯ = 0. Then c<sup>⊤</sup> x¯ < 0, so x¯ is a point as in Condition 1 of Theorem 3.7. 

10

<!-- page 11 -->

## 4 Monotone Two Variable per Inequality Systems 

Recall that an M2VPI system can be represented as a directed multigraph G = (V, E) with arc costs c ∈ R<sup>m</sup> and gain factors γ ∈ R<sup>m</sup> ++<sup>.Forau-vwalkPinGwithE(P)=(e1, e2, . . . , ek),its</sup> cost and gain factor are defined as c(P ) :=<sup>�k</sup> i=1 ��ji−=11<sup>γe</sup> j � cei and γ(P ) :=<sup>�k</sup> i=1<sup>γe</sup> i<sup>respectively.</sup> If P is a single vertex, then c(P ) := 0 and γ(P ) := 1. The walk P induces the valid inequality yu ≤ c(P ) + γ(P )yv, implied by the sequence of arcs/inequalities in E(P ). It is also worth considering the dual interpretation. Dual variables on arcs correspond to generalized flows: if 1 unit of flow enter the arc e = (u, v) at u, then γe units reach v, at a shipping cost of ce. Thus, if 1 unit of flow enter a path P , then γ(P ) units reach the end of the path, incurring a cost of c(P ). 

Given node labels y ∈ R<sup>¯n</sup> , the y-cost of a u-v walk P is defined as c(P )+ γ(P )yv. Note that the y-cost of a walk only depends on the label at the sink. A u-v path is called a shortest u-v path with respect to y if it has the smallest y-cost among all u-v walks. A shortest path from u with respect to y is a shortest u-v path with respect to y for some node v. Such a path does not always exist, as demonstrated in Appendix B.2. 

If P is a u-u walk such that its intermediate nodes are distinct, then it is called a cycle at u. Given a u-v walk P and a v-w walk Q, we denote PQ as the u-w walk obtained by concatenating P and Q. 

Definition 4.1. A cycle C is called flow-generating if γ(C) > 1, unit-gain if γ(C) = 1, and flow-absorbing if γ(C) < 1. We say that a unit-gain cycle C is negative if c(C) < 0. 

Note that c(C) depends on the starting point u of a cycle C. This ambiguity is resolved by using the term cycle at u. For a unit-gain cycle C, it is not hard to see that the starting point does not affect the sign of c(C). Hence, the definition of a negative unit-gain cycle is sound. Observe that a flow-absorbing cycle C induces an upper bound yu ≤ c(C)/(1 − γ(C)), while a flow-generating cycle C induces a lower bound yu ≥−c(C)(γ(C) − 1). Let Cu<sup>abs(G)andC</sup> u<sup>gen</sup> (G) denote the set of flow-absorbing cycles and flow-generating cycles at u in G respectively. 

Definition 4.2. Given a flow-generating cycle C at u, a flow-absorbing cycle D at v, and a u-v path P , the walk CPD is called a bicycle. We say that the bicycle is negative if 



Using these two structures, Shostak characterized the feasibility of M2VPI systems. 

Theorem 4.3 ([28]). An M2VPI system (G, c, γ) is infeasible if and only if G contains a negative unit-gain cycle or a negative bicycle. 

### 4.1 A linear fractional programming formulation 

Our goal is to compute the pointwise maximal solution y<sup>max</sup> ∈ R<sup>¯n</sup> to an M2VPI system if it is feasible, where yu<sup>max</sup> := ∞ if and only if the variable yu is unbounded from above. It is well known how to convert y<sup>max</sup> into a finite feasible solution — we refer to Appendix B.3 for details. In order to apply Algorithm 1, we first need to reformulate the problem as a linear fractional program. Now, every coordinate yu<sup>max</sup> can be expressed as the following primal-dual pair of linear programs, where ∇xv :=<sup>�</sup> e∈δ<sup>+</sup> (u)<sup>xe −�</sup> e∈δ<sup>−</sup> (u)<sup>γexedenotesthenetflowatanodev.</sup> 

11

<!-- page 12 -->

The primal LP (Pu) is a minimum-cost generalized flow problem with a supply of 1 at node u. It asks for the cheapest way to destroy one unit of flow at u. Observe that it is feasible if and only if u can reach a flow-absorbing cycle in G. If it is feasible, then it is unbounded if and only if there exists a negative unit-gain cycle or a negative bicycle in G. It can be reformulated as the following linear fractional program 



with the polyhedron 



Indeed, if x is a feasible solution to (Pu), then x/x(δ<sup>+</sup> (u)) is a feasible solution to (Fu) with the same objective value. This is because 1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γexe/x(δ+(u)) = 1/x(δ+(u)).Conversely,if x is</sup> a feasible solution to (Fu), then x/(1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γexe)isafeasiblesolutionto(Pu)withthesame</sup> objective value. Even though the denominator is an affine function of x, it can be made linear to conform with (F) by working with the polyhedron {(x, 1) : x ∈D}. 

Our goal is to solve (Fu) using Algorithm 1. Due to the specific structure of this linear fractional program, a suitable initial point for the Newton–Dinkelbach method can be obtained from any feasible solution to (Fu). This is a consequence of the unboundedness test given by the following lemma. 

Lemma 4.4. Let x be a feasible solution to (Fu) and δ<sup>¯</sup> := c<sup>⊤</sup> x/(1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γexe).Ifeither</sup> f (δ<sup>¯</sup> ) = −∞ or f (δ<sup>¯</sup> ) = c<sup>⊤</sup> x¯ − δ<sup>¯</sup> (1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γex¯e) < 0forsomex¯ ∈Dwith1 −�</sup> e∈δ<sup>−</sup> (u)<sup>γex¯e≤0,</sup> then the optimal value of (Fu) is −∞. 

Proof. First, assume that f (δ<sup>¯</sup> ) > −∞. Let λ := (1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γexe)/ �</sup> e∈δ<sup>−</sup> (u)<sup>γe(¯xe−xe).Note</sup> that λ ∈ (0, 1]. Consider the convex combination xˆ := λx¯ + (1 − λ)x ∈D. Then, c<sup>⊤</sup> xˆ < 0 and 1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γexˆe= 0.Hence,theoptimalvalueof(Fu)isunboundedbyCondition1ofTheorem</sup> 3.7. Next, assume that f (δ<sup>¯</sup> ) = −∞. There exists a ray r in the recession cone of D such that c<sup>⊤</sup> r − δ<sup>¯�</sup> e∈δ<sup>−</sup> (u)<sup>γere<0.</sup> Note that r ≥ 0. If r(δ<sup>−</sup> (u)) = 0, then r satisfies Condition 2 of Theorem 3.7. So, the optimal value is unbounded. Otherwise, for a sufficiently large α > 0, we have c<sup>⊤</sup> (x + αr) + δ<sup>¯</sup> (1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γe(xe+ αre))<0and1 −�</sup> e∈δ<sup>−</sup> (u)<sup>γe(xe+ αre)<0.Then,</sup> taking an appropriate convex combination of x + αr and x like before produces a point in D which satisfies Condition 1 of Theorem 3.7. 

For a fixed δ ∈ R, the value of the parametric function f (δ) can be written as the following pair of primal and dual LPs respectively 



12

<!-- page 13 -->

We refer to them as the primal (resp. dual) LP for f (δ), and their corresponding feasible solution as a feasible primal (resp. dual) solution to f (δ). In order to characterize the finiteness of f (δ), we introduce the following notion of a negative flow-generating cycle. 

Definition 4.5. For a fixed δ ∈ R and u ∈ V , a flow-generating cycle C is said to be (δ, u)-negative if there exists a path P from a node v ∈ V (C) to node u such that 

c(C) + (γ(C) − 1)(c(P ) + γ(P )δ) < 0 

where C is treated as a v-v walk in c(C). 

Lemma 4.6. For any δ ∈ R, f (δ) = −∞ if and only if D̸ = ∅ and there exists a negative unit-gain cycle, a negative bicycle, or a (δ, u)-negative flow-generating cycle in G \ δ<sup>+</sup> (u). 

Proof. The primal LP for f (δ) is unbounded if and only if D̸ = ∅ and there exists an extreme ray r in the recession cone of D such that c<sup>⊤</sup> r + yu �e∈δ<sup>−</sup> (u)<sup>γere<0.Notethattherecession</sup> cone of D is �x ∈ R<sup>m</sup> +<sup>: x(δ+(u)) = 0, ∇xv= 0) ∀v̸= u</sup> �. By the generalized flow decomposition theorem, r belongs to one of the following three fundamental flows in G \ δ<sup>+</sup> (u): (1) a unit-gain cycle, (2) a bicycle, (3) a flow-generating cycle C and a path P from C to u. In the first two cases, re = 0 for all e ∈ δ<sup>−</sup> (u). Thus, the unit-gain cycle or bicycle is negative. In the last case, we have c(C) + (γ(C) − 1)(c(P ) + γ(P )δ) = c<sup>⊤</sup> r + δ<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γere.</sup> 

It turns out that if we have an optimal dual solution y to f (δ) for some δ ∈ R, then we can compute an optimal dual solution to f (δ<sup>′</sup> ) for any δ<sup>′</sup> < δ. A suitable subroutine for this task is the so called Grapevine algorithm (Algorithm 2), developed by Aspvall and Shiloach [2]. 

Algorithm 2: Grapevine 

input : A directed multigraph G = (V, E) with arc costs c ∈ R<sup>m</sup> and gain factors γ ∈ R<sup>m</sup> ++<sup>,nodelabelsy∈R¯n,andanodeu ∈V .</sup> output : Node labels y ∈ R<sup>¯n</sup> and a walk P of length at most n starting from u. 

1 for i = 1 to n do 

2 foreach v ∈ V do 3 yv<sup>′←min(yv, min</sup> vw∈δ<sup>+</sup> (v)<sup>cvw+ γvwyw)</sup> 4 if yv<sup>′< yvthen</sup> 5 pred(v, i) ← arg minvw∈δ+(v) cvw + γvwyw /* Break ties */ 6 else 7 pred(v, i) ←∅ 8 y ← y<sup>′</sup> 

9 Let P be the walk obtained by tracing from pred(u, n) 10 return (y, P ) 

Given initial node labels y ∈ R<sup>¯n</sup> and a specified node u, Grapevine runs for n iterations. We say that an arc e = (v, w) is violated with respect to y if yv > ce + γeyw. In an iteration i ∈ [n], the algorithm records the most violated arc with respect to y in δ<sup>+</sup> (v) as pred(v, i), for each node v ∈ V (ties are broken arbitrarily). Note that pred(v, i) = ∅ if there are no violated arcs in δ<sup>+</sup> (v). Then, each yv is decreased by the amount of violation in the corresponding recorded arc. After n iterations, the algorithm traces a walk P from u by following the recorded arcs in reverse chronological order. During the trace, if pred(v, i) = ∅ for some v ∈ V and i > 1, then pred(v, i − 1) is read. Finally, the updated node labels y and the walk P are returned. Clearly, the running time of Grapevine is O(mn). 

13

<!-- page 14 -->

Given an optimal dual solution y ∈ R<sup>n</sup> to f (δ) and δ<sup>′</sup> < δ, the dual LP for f (δ<sup>′</sup> ) can be solved using Grapevine as follows. Define the directed graph Gu := (V ∪{u<sup>′</sup> } , Eu) where Eu := (E \ δ<sup>−</sup> (u)) ∪{vu<sup>′</sup> : vu ∈ δ<sup>−</sup> (u)}. The graph Gu is obtained from G by splitting u into two nodes u, u<sup>′</sup> and reassigning the incoming arcs of u to u<sup>′</sup> . These arcs inherit the same costs and gain factors from their counterparts in G. Let y¯ ∈ R<sup>n+1</sup> be node labels in Gu defined by y¯u′ := δ<sup>′</sup> and y¯v := yv for all v̸ = u<sup>′</sup> . Then, we run Grapevine on Gu with input node labels y¯ and node u. Note that y¯u′ remains unchanged throughout the algorithm. The next lemma verifies the correctness of this method. 

Lemma 4.7. Given an optimal dual solution y ∈ R<sup>n</sup> to f (δ) and δ<sup>′</sup> < δ, define y¯ ∈ R<sup>n+1</sup> as y¯u′ := δ<sup>′</sup> and y¯v := yv for all v ∈ V . Let (¯z, P ) be the node labels and walk returned by Grapevine(Gu, ¯y, u). If z¯V is not feasible to the dual LP for f (δ<sup>′</sup> ), then f (δ<sup>′</sup> ) = −∞. Otherwise, z¯V is a dual optimal solution to f (δ<sup>′</sup> ) and P is a shortest path from u with respect to y¯ in Gu. 

Proof. Since f (δ) = yu − δ is finite, we have D̸ = ∅. First, assume that z¯V is not feasible to the dual LP for f (δ<sup>′</sup> ). Then, there exists a violated arc in Gu with respect to z¯. Let w be the head of this arc and let R be the walk obtained by tracing pred(w, n) in reverse chronological order. Then, R ends at u<sup>′</sup> because y is dual feasible to f (δ). Since R has n edges, decompose it into R = QCP<sup>′</sup> where Q is a w-v walk, C is a nontrivial cycle at v, and P is a v-u<sup>′</sup> path for some node v. Then, we have c(CP<sup>′</sup> ) + γ(CP<sup>′</sup> )δ<sup>′</sup> < c(P<sup>′</sup> ) + γ(P<sup>′</sup> )δ<sup>′</sup> ≤ y¯v. Due to Lemma 4.6, it suffices to show that γ(C) > 1, as this would imply that C is a (δ<sup>′</sup> , u)-negative flow-generating cycle in G. Suppose otherwise for a contradiction. Since y is dual feasible to f (δ) and u<sup>′</sup> ∈/ V (C), we have y¯v ≤ c(C) + γ(C)¯yv. If γ(C) = 1, then we obtain 0 ≤ c(C) < 0 from the previous two inequalities. Otherwise, we get the following contradiction 



Next, assume that z¯V is a dual feasible solution to f (δ<sup>′</sup> ). Then, P is a u-t path for some node t. This is because if P is not simple, repeating the argument from the previous paragraph proves that the dual LP for f (δ<sup>′</sup> ) is infeasible. Note that y¯t = z¯t. Moreover, z¯v ≤ cvw + γvwz¯w for all vw ∈ Eu, with equality on E(P ). Let c<sup>z¯</sup> ∈ R<sup>m</sup> +<sup>bethereducedcostdefinedbyc</sup> vw<sup>z¯:= cvw+ γvwz¯w−z¯vforall</sup> vw ∈ Eu. Since for every u-t walk P<sup>′</sup> we have 



it follows that P is a shortest u-t path with respect to y¯. 

It is left to show that z¯V is a dual optimal solution to f (δ<sup>′</sup> ). Let z<sup>∗</sup> be an optimal dual solution to f (δ<sup>′</sup> ). Note that zu<sup>∗≤yubecauseδ′< δ.Forthepurpose ofcontradiction,suppose thatz¯u< z</sup> u<sup>∗.</sup> Since z¯u < y¯u, the path P ends at u<sup>′</sup> because y is dual feasible to f (δ). Thus, z¯u = c(P ) + γ(P )δ<sup>′</sup> . However, P also implies the valid inequality zu<sup>∗≤c(P) + γ(P)δ′,whichisacontradiction.</sup> 

If z¯V is an optimal dual solution to f (δ<sup>′</sup> ), a supergradient in ∂f (δ<sup>′</sup> ) can be inferred from the returned path P . We say that an arc e = (v, w) is tight with respect to z¯ if z¯v = ce + γez¯w. By complementary slackness, every optimal primal solution to f (δ<sup>′</sup> ) is supported on the subgraph of Gu induced by tight arcs with respect to z¯. In particular, any u-u<sup>′</sup> path or any path from u to a flow-absorbing cycle in this subgraph constitutes a basic optimal primal solution to f (δ<sup>′</sup> ). As P is also a path in this subgraph, we have γ(P ) − 1 ∈ ∂f (δ<sup>′</sup> ) if P ends at u<sup>′</sup> . Otherwise, u can reach a flow-absorbing cycle in this subgraph because δ<sup>′</sup> < δ. In this case, −1 ∈ ∂f (δ<sup>′</sup> ). 

14

<!-- page 15 -->

### 4.2 A Strongly Polynomial Label-Correcting Algorithm 

Using Algorithm 1, we develop a strongly polynomial label-correcting algorithm for solving an M2VPI system (G, c, γ). The main idea is to start with a subsystem for which (Du) is trivial, and progressively solve (Du) for larger and larger subsystems. Throughout the algorithm, we maintain node labels y ∈ R<sup>¯n</sup> which form valid upper bounds on each variable. They are initialized to ∞ at every node. We also maintain a subgraph of G, which initially is G<sup>(0)</sup> := (V, ∅). 

#### Algorithm 3: Label-correcting algorithm for M2VPI systems 

input : An M2VPI system (G, c, γ). 

output : The pointwise maximal solution y<sup>max</sup> or the string INFEASIBLE. 

- 1 Initialize graph G<sup>(0)</sup> ← (V, ∅) and counter k ← 0 

- 2 Initialize node labels y ∈ R<sup>¯n</sup> as yv ←∞∀v ∈ V 

- 3 foreach u ∈ V do 

- 4 k ← k + 1 

- 5 G<sup>(k)</sup> ← G<sup>(k−1)</sup> ∪ δ<sup>+</sup> (u) 

- 6 yu ← minuv∈δ+(u) cuv + γuvyv 7 if yu = ∞ and Cu<sup>abs(G(k))̸ = ∅then</sup> 8 yu ← c(C)/(1 − γ(C)) for any C ∈Cu<sup>abs(G(k))</sup> 

- 9 if yu < ∞ then 

- 10 Define node labels y¯ ∈ R<sup>¯n+1</sup> as y¯u′ ← yu and y¯v ← yv ∀v ∈ V 

- 11 (¯y, P ) ← Grapevine(G<sup>(</sup> u<sup>k),y¯,u)</sup> 

- 12 if ∃ a violated arc w.r.t. y¯ in Gu<sup>(k)</sup> or (|E(P )| > 0 and γ(P ) ≥ 1) then 

- 13 return INFEASIBLE 

- 14 y¯u′ ←Look-aheadNewton(Grapevine(G<sup>(</sup> u<sup>k), ·, u), ¯y</sup> u<sup>′, γ(P) −1)</sup> 

- 15 if y¯u′ = NO ROOT then 

- 16 return INFEASIBLE 

- 17 y ← y¯V 

18 return y 

The algorithm (Algorithm 3) is divided into n phases. At the start of phase k ∈ [n], a new node u ∈ V is selected and all of its outgoing arcs in G are added to G<sup>(k−1)</sup> , resulting in a larger subgraph G<sup>(k)</sup> . Since yu = ∞ at this point, we update it to the smallest upper bound implied by its outgoing arcs and the labels of its outneighbours. If yu is still infinity, then we know that δ<sup>+</sup> (u) = ∅ or yv = ∞ for all v ∈ N<sup>+</sup> (u). In this case, we find a flow-absorbing cycle at u in G<sup>(k)</sup> using the multiplicative Bellman–Ford algorithm, by treating the gain factors as arc costs. If there is none, then we proceed to the next phase immediately as yu is unbounded from above in the subsystem (G<sup>(k)</sup> , c, γ). This is because u cannot reach a flow-absorbing cycle in G<sup>(k)</sup> by induction. We would like to point out that this does not necessarily imply that the full system (G, c, γ) is feasible (see Appendix B.3 for details). On the other hand, if Bellman–Ford returns a flow-absorbing cycle, then yu is set to the upper bound implied by the cycle. Then, we apply Algorithm 1 to solve (Du) for the subsystem (G<sup>(k)</sup> , c, γ). 

The value and supergradient oracle for the parametric function f (δ) is Grapevine. Let Gu<sup>(k)</sup> be the modified graph and y¯ ∈ R<sup>¯n+1</sup> be the node labels as defined in the previous subsection. In order to provide Algorithm 1 with a suitable initial point and supergradient, we run Grapevine 

15

<!-- page 16 -->

on Gu<sup>(k)</sup> with input node labels y¯. It updates y¯ and returns a walk P from u. If y¯V is not feasible to the dual LP for f (¯yu′) or P is a non-trivial walk with γ(P ) ≥ 1, then we declare infeasibility. Otherwise, we run Algorithm 1 with the initial point y¯u′ and supergradient γ(P ) − 1. We remark that Grapevine continues to update y¯ throughout the execution of Algorithm 1. 

Theorem 4.8. If Algorithm 3 returns y ∈ R<sup>¯n</sup> , then y = y<sup>max</sup> if the M2VPI system is feasible. Otherwise, the system is infeasible. 

Proof. It suffices to prove the theorem for the subsystem (G<sup>(k)</sup> , c, γ) encountered in each phase k. We proceed by induction on k. For the base case k = 0, the system (G<sup>(0)</sup> , c, γ) is trivially feasible as it does not have any constraints. Hence, y<sup>max</sup> = (∞, ∞, . . . , ∞) = y, where the second equality is due to our initialization. For the inductive step, assume that the theorem is true for some 0 ≤ k < n and consider the system (G<sup>(k+1)</sup> , c, γ). If Algorithm 3 terminated in phase k, then (G<sup>(k+1)</sup> , c, γ) is infeasible by the inductive hypothesis. So, let y ∈ R<sup>¯n</sup> be the node labels maintained by the algorithm during Line 9 of phase k + 1. We have yu = ∞ if and only if Cu<sup>abs(G(k+1))=∅</sup> and yv = ∞ for all v ∈ N<sup>+</sup> (u). For each v̸ = u, we also have yv = ∞ if and only if v cannot reach a flow-absorbing cycle in G<sup>(k)</sup> . So, if yu = ∞, then u cannot reach a flow-absorbing cycle in G<sup>(k+1)</sup> . By the inductive hypothesis, y = y<sup>max</sup> if the system (G<sup>(k+1)</sup> , c, γ) is feasible. 

Next, assume that yu < ∞. Without loss of generality, we may assume that every node v with yv = ∞ can reach u in G<sup>(k+1)</sup> . Let W := {v ∈ V : yv = ∞}. Note that the cut W does not have any outgoing edges in G<sup>(k+1)</sup> . If there exists a negative unit-gain cycle in G<sup>(k+1)</sup> [W ], then it contains a violated arc with respect to any finite labels. In this case, the algorithm correctly detects infeasibility. Otherwise, by Lemma 4.6, f (δ<sup>′</sup> ) > −∞ for a sufficiently high δ<sup>′</sup> ∈ R because there are no flow-absorbing cycles in G<sup>(k+1)</sup> [W ]. Pick δ<sup>′</sup> > yu big enough such that an optimal dual solution y<sup>′</sup> ∈ R<sup>n</sup> to f (δ<sup>′</sup> ) satisfies yv<sup>′= yvforallv∈V\W.Amongallsuchoptimaldual solutions,</sup> choose y<sup>′</sup> as the pointwise maximal one. Then, every vertex v ∈ W has a tight path to u in G<sup>(k+1)</sup> . Now, let y¯<sup>′</sup> ∈ R<sup>n+1</sup> be node labels defined by y¯u<sup>′′:= yuandy¯</sup> v<sup>′:= y</sup> v<sup>′forallv∈V .Itiseasytosee</sup> that running Grapevine on Gu<sup>(k+1)</sup> with input node labels y¯ and y¯<sup>′</sup> yield the same behaviour. Let (¯z, P ) be the node labels and walk returned by Grapevine. 

Let x ∈ R<sup>E</sup> +<sup>(G(k+1))</sup> be a feasible solution to (Fu) such that yu = c<sup>⊤</sup> x/(1−<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γexe).Clearly,</sup> such an x exists if yu = c(C)/1 − γ(C) for some flow-absorbing cycle C ∈Cu<sup>abs(G(k+1)).Otherwise,</sup> if yu = cuv + γuvyv for some uv ∈ δ<sup>+</sup> (u), then yv = c(Q) + γ(Q)(c(C)/1 − γ(C)) where Q is a path leading to a flow-absorbing cycle C in G<sup>(k)</sup> [V \ W ]. This is because yV \W is the pointwise maximal solution to the feasible subsystem (G<sup>(k)</sup> [V \ W ], c, γ) by the inductive hypothesis. Hence, x can be chosen as the fundamental flow from u to the cycle C via the path Q + uv. Now, according to Lemma 4.7, if z¯V is not feasible to the dual LP for f (yu), then f (yu) = −∞. By Lemma 4.4, the optimal value of (Fu) is −∞. On the other hand, if z¯V is a feasible solution to the dual LP for f (yu), then it is also optimal. Moreover, P is a shortest path from u with respect to y¯<sup>′</sup> in Gu<sup>(k+1)</sup> . If E(P ) > 0 and γ(P ) ≥ 1, then the path ends at u<sup>′</sup> because y¯<sup>′</sup> is dual feasible to f (δ<sup>′</sup> ). Let x¯ be the fundamental u-u<sup>′</sup> flow on P . By complementary slackness, x¯ is an optimal primal solution to f (yu) < 0 and 1 −<sup>�</sup> e∈δ<sup>−</sup> (u)<sup>γex¯e=1 −γ(P)≤0.ApplyingLemma4.4again</sup> yields unboundedness of (Fu). In both cases, as (Pu) is feasible, (G<sup>(k+1)</sup> , c, γ) is infeasible. 

If the above cases do not apply, then z¯u and γ(P ) − 1 constitute a suitable initial point and supergradient for Algorithm 1 respectively. Note that the node labels y¯ are updated to z¯ ∈ R<sup>n+1</sup> . Throughout the execution of Algorithm 1, it is easy to see that y¯V remain an upper bound on every feasible solution to the system (G<sup>(k+1)</sup> , c, γ). If phase k + 1 terminates with node labels y := y¯V , then yu is the largest root of f . By Lemma 3.9, yu is the optimal value of (Fu). Since y is an optimal solution to (Du), we obtain y = y<sup>max</sup> as desired. On the other hand, if phase k + 1 terminates with 

16

<!-- page 17 -->

INFEASIBLE, then f does not have a root. By Lemma 3.9, the optimal value of (Fu) is −∞. As (Pu) is feasible, this implies that (G<sup>(k+1)</sup> , c, γ) is infeasible. 

To bound the running time of Algorithm 3, it suffices to bound the running time of Algorithm 1 in every phase. Our strategy is to analyze the sequence of paths whose gain factors determine the right derivative of f at each iterate of Algorithm 1. The next property is crucial our arc elimination argument. 

Definition 4.9. Let P = (P<sup>(1)</sup> , P<sup>(2)</sup> , . . . , P<sup>(ℓ)</sup> ) be a sequence of paths from u. We say that P satisfies subpath monotonicity at u if for every pair P<sup>(i)</sup> , P<sup>(j)</sup> where i < j and for every shared node v̸ = u, we have γ(Puv<sup>(i)) ≤γ(P</sup> uv<sup>(j)).</sup> 

Lemma 4.10. Let δ<sup>(1)</sup> > δ<sup>(2)</sup> > · · · > δ<sup>(ℓ)</sup> be a decreasing sequence of iterates. For each δ<sup>(i)</sup> ∈ R, let P<sup>(i)</sup> be a u-u<sup>′</sup> path in Gu on which a unit flow is an optimal primal solution to f (δ<sup>(i)</sup> ). Then, the sequence (P<sup>(1)</sup> , P<sup>(2)</sup> , . . . , P<sup>(ℓ)</sup> ) satisfies subpath monotonicity at u. 

Proof. For each i ∈ [ℓ], let y<sup>(i)</sup> ∈ R<sup>n</sup> be an optimal dual solution to f (δ<sup>(i)</sup> ). Let y¯<sup>(i)</sup> ∈ R<sup>n+1</sup> be the node labels in Gu defined by y¯u<sup>(i′):=δ(i)andy¯v:=yvforallv̸=u′.Bycomplementaryslackness,</sup> every edge in P<sup>(i)</sup> is tight with respect to y¯<sup>(i)</sup> . Hence, P<sup>(i)</sup> is a shortest u-u<sup>′</sup> path in Gu with respect to y¯<sup>(i)</sup> . Now, pick a pair of paths P<sup>(i)</sup> and P<sup>(j)</sup> such that i < j and they share a node v̸ = u. Then, the subpaths Puv<sup>(i)andP</sup> uv<sup>(j)arealsoshortestu-vpathsinG</sup> u<sup>withrespecttoy¯(i)and</sup> y¯<sup>(j)</sup> respectively. Observe that y¯v<sup>(i)</sup> > y¯v<sup>(j)</sup> because y¯u<sup>(i′)=δ(i)>δ(j)=y¯</sup> u<sup>(j′).Definethefunction</sup> ψ : [¯yv<sup>(j), ¯y</sup> v<sup>(i)] →R¯as</sup> 

ψ(α) := inf {c(P ) + γ(P )α : P is a u-v walk in Gu} . 

Clearly, it is increasing and concave. It is also finite because ψ(¯yv<sup>(i))=c(P</sup> uv<sup>(i)) + γ(P</sup> uv<sup>(i))¯y</sup> v<sup>(i)</sup> and ψ(¯yv<sup>(j)) = c(P</sup> uv<sup>(j)) + γ(P</sup> uv<sup>(j))¯y</sup> v<sup>(j).Subpathmonotonicitythenfollowsfromconcavityofψ.</sup> 

Theorem 4.11. In each phase k of Algorithm 3, Algorithm 1 terminates in O(|E(G<sup>(k)</sup> )|) iterations. 

Proof. Fix a phase k ∈ [n] and denote mk := |E(G<sup>(k)</sup> )|. Let Y<sup>¯</sup> = (¯y<sup>(1)</sup> , ¯y<sup>(2)</sup> , . . . , ¯y<sup>(ℓ)</sup> ) be the sequence of node labels at the start of every iteration of Algorithm 1 in phase k. Note that y¯<sup>(i)</sup> ≥ y¯<sup>(i+1)</sup> and y¯u<sup>(i′)>y¯</sup> u<sup>(i′+1)</sup> for all i < ℓ. Let f : R → R<sup>¯</sup> be the parametric function associated with the linear fractional program (Fu) for the subsystem (G<sup>(k)</sup> , c, γ). We may assume that ℓ ≥ 1, which in turn implies that f (yu<sup>(1)′)isfinitebyLemma4.4.ByLemma4.6,therearenonegativeunit-gaincycles</sup> or bicycles in G<sup>(k)</sup> \ δ<sup>+</sup> (u). It follows that all negative unit-gain cycles and negative bicycles in G<sup>(k)</sup> contain u. Hence, there exists a smallest ε ≥ 0 such that the subsystem (G<sup>(k)</sup> , ˆc, γ) is feasible, where cˆ ∈ R<sup>mk</sup> are modified arc costs defined by cˆe := ce + ε if e ∈ δ<sup>+</sup> (u) and cˆe := ce otherwise. For each i > 1, every basic optimal primal solution to f (¯yu<sup>(i′) )is apathflowfrom u tou′inG</sup> u<sup>(k).</sup> This is because u cannot reach a flow-absorbing cycle in the subgraph of Gu<sup>(k)</sup> induced by tight arcs with respect to y¯u<sup>(i).Indeed,suchacyclewouldimposeanupperboundofy¯</sup> u<sup>(i)</sup> on the variable yu. As y¯u<sup>(i−1)</sup> > y¯u<sup>(i),thiscontradictsthefeasibilityofy¯</sup> V<sup>(i−1)</sup> to the dual LP for f (¯yu<sup>(i′−1)</sup> ). For each i > 1, let P<sup>(i)</sup> be a u-u<sup>′</sup> path with the smallest gain factor in the subgraph of Gu<sup>(k)</sup> induced by tight arcs with respect to y¯<sup>(i)</sup> . Note that P<sup>(i)</sup> is well-defined due to the same reason above. Then, γ(P<sup>(i)</sup> ) − 1 = min ∂f (¯yu<sup>(i′) ).Denotethissequenceofu-u′pathsasP:= (P (2), P (3), . . . , P (ℓ)).</sup> 

Without loss of generality, we may assume that y¯<sup>(i)</sup> is finite for all i ≥ 1. Since every vertex can reach a flow-absorbing cycle in G<sup>(k)</sup> , there exists a pointwise maximal solution y<sup>∗</sup> ∈ R<sup>n</sup> to the 

17

<!-- page 18 -->

modified system (G<sup>(k)</sup> , ˆc, γ). Define the reduced cost c<sup>∗</sup> ∈ R<sup>m</sup> +<sup>k</sup> as c<sup>∗</sup> vw<sup>:=cˆvw+ γvwy</sup> w<sup>∗−y</sup> v<sup>∗forall</sup> vw ∈ E(G<sup>(k)</sup> ). Since f (yu<sup>∗) = −ε,weobtain</sup> 



for all i > 3, where the inequality is due to Lemma 3.4. 

Consider the vector x ∈ R<sup>m</sup> +<sup>k</sup> defined by 



By Lemma 4.10, the sequence P satisfies subpath monotonicity at u. Hence, xvw is equal to the gain factor of the u-v subpath of the last path in P that contains vw. Let 0 ≤ c<sup>∗</sup> 1<sup>x1≤c∗</sup> 2<sup>x2≤· · · ≤</sup> c<sup>∗</sup> mk<sup>xm</sup> k<sup>be theelementsofc∗◦x innondecreasingorder.Lete1, e2, . . . , em</sup> k<sup>denotethearcsinG(k)</sup> according to this order, and define di :=<sup>�i</sup> j=1<sup>c</sup> j<sup>∗xjforeveryi∈[mk].Then,c∗(P (i))∈[d1, dm</sup> k<sup>]</sup> for all i ∈ [ℓ] because c<sup>∗</sup> (P<sup>(ℓ)</sup> ) ≥ d1 and c<sup>∗</sup> (P<sup>(1)</sup> ) ≤ dmk . To prove that ℓ = O(mk), it suffices to show that every interval (di, di+1] contains the cost of at most two paths from P. 

Pick j < mk. Among all the paths in P whose costs lie in (dj, dj+1], let P<sup>(i)</sup> be the most expensive one. If dj ≥ dj+1/2, then 



On the other hand, if dj < dj+1/2, then 



By subpath monotonicity, the paths from P<sup>(i+2)</sup> onwards do not contain an arc from the set {ej+1, ej+2, . . . , emk }. Therefore, their costs are at most dj each. 

The runtime of every iteration of Algorithm 1 is dominated by Grapevine. Thus, following the discussion in Appendix B.3, we obtain the following result. 

Corollary 4.12. Algorithm 3 solves the feasibility of M2VPI linear systems in O(m<sup>2</sup> n<sup>2</sup> ) time. 

One might wonder if Algorithm 3 is still strongly polynomial if we replace the look-ahead Newton–Dinkelbach method on Line 14 with the standard version. In Appendix C, we show that this is indeed the case, though with a slower convergence. 

### 4.3 Deterministic Markov Decision Processes 

In this subsection, we replace Grapevine with a variant of Dijkstra’s algorithm (Algorithm 4) in order to speed up Algorithm 3 for solving a special class of 2VPI linear programs, known as deterministic Markov decision processes (DMDPs). This idea was briefly mentioned by Madani in [19]; we will supply the details. Recall that an instance of DMDP is described by a directed multigraph G = (V, E) with arc costs c ∈ R<sup>m</sup> and discount factors γ ∈ (0, 1]<sup>m</sup> . The goal is to select 

18

<!-- page 19 -->

an outgoing arc from every node so as to minimize the total discounted cost over an infinite time horizon. It can be formulated as the following pair of primal and dual LPs. 



Since the discount factor of every cycle is at most 1, there are no bicycles in G. Consequently, by Theorem 4.3, the linear program (D) is infeasible if and only if there is a negative unit-gain cycle in G. This condition can be easily checked by running a negative cycle detection algorithm on the subgraph induced by arcs with discount factor 1. 

Algorithm 4 is slightly modified from the standard Dijkstra’s algorithm [5] to handle our notion of shortest paths that depends on node labels. As part of the input, it requires a target node t with out-degree zero, node labels y ∈ R<sup>n</sup> which induce nonnegative reduced costs, and a parameter α < yt. As output, it returns a shortest path tree T to t when yt is decreased to α. It also returns node labels z ∈ R<sup>n</sup> which certify the optimality of T , i.e. z induces nonnegative reduced costs with zero reduced costs on T , and zt = α. 

Algorithm 4: Recompute shortest paths to t input : A directed multigraph G = (V, E) with arc costs c ∈ R<sup>E</sup> and discount factors γ ∈ (0, 1]<sup>E</sup> , a target node t ∈ V where δ<sup>+</sup> (t) = ∅, node labels y ∈ R<sup>V</sup> such that cvw + γvwyw − yv ≥ 0 for every vw ∈ E, and a parameter α < yt output : An in-tree T rooted at t and node labels z ∈ R<sup>V</sup> such that z ≤ y, zu = α and cvw + γvwzw − zv ≥ 0 for every vw ∈ E, with equality on every arc of T . 1 yu ← α 2 Define reduced cost c¯ ∈ R<sup>E</sup> by c¯vw ← cvw + γvwyw − yv for all vw ∈ E 3 Initialize node labels z ∈ R<sup>V</sup> by zv ← 0 for all v ∈ V 4 Initialize sets R ←{t} and S ←∅ 5 while R̸ = ∅ do 6 w ← arg minv∈R {zv} 7 R ← R \ {w} 8 S ← S ∪{w} 9 foreach vw ∈ E where v ∈/ S do 10 if zv > c¯vw + γvwzw then 11 zv ← c¯vw + γvwzw 12 pred(v) ← vw 13 R ← R ∪{v} 

14 Let T be the in-tree defined by pred() 15 z ← y + z 16 return (z, T ) 

An iteration of Algorithm 4 refers to a repetition of the while loop. In the pseudocode, observe that c¯e ≥ 0 for all e ∈ E \ δ<sup>−</sup> (u). 

Lemma 4.13. Algorithm 4 is correct. 

19

<!-- page 20 -->

Proof. We proceed by induction on the number of elapsed iterations k. Let z be the node labels at the end of iteration k. For each i ≤ k, let vi be the node added to S in iteration i. Note that zS remains unchanged in future iterations. We first show that zv2 ≤ zv3 ≤· · · ≤ zvk < zv1 = 0. The base case k = 1 is true due to our initialization, while the base case k = 2 is true because v2 ∈ R. For the inductive step, suppose that the claim is true for some k ≥ 2. Let vk+1 = arg minv∈R {zv} and vj = pred(vk+1) for some j ≤ k. We know that zvk+1 < 0 because vk+1 ∈ R. If j < k, then zvk+1 ≥ zvk , as otherwise vk would not have been chosen to enter S in iteration k. If j = k, using the fact that γvk+1vk ≤ 1 and c¯vk+1vk ≥ 0, we obtain 



It is left to show that c¯vw + γvwzw − zv ≥ 0 for all vw ∈ E(G[S]). The base case k = 1 is trivially true. For the inductive step, suppose that the statement is true for some k ≥ 1. We know that zvk+1 ≤ c¯vk+1v + γvk+1vzv for every outgoing arc vk+1v ∈ E(G[S]). For every incoming arc vvk+1 ∈ E(G[S]), using the fact that γvvk+1 ≤ 1 and c¯vvk+1 ≥ 0, we get 



where the second inequality follows from zv ≤ zvk+1. 

In every phase k of Algorithm 3, Algorithm 4 now replaces Grapevine as the new value and supergradient oracle of f . Given an optimal dual solution y to f (α) for some α ∈ R, Algorithm 4 is used to compute an optimal dual solution to f (α<sup>′</sup> ) for any α<sup>′</sup> < α. In particular, we run it on the modified graph Gu<sup>(k)</sup> with input node labels y¯ defined by y¯u′ := α and y¯v := yv for all v̸ = u<sup>′</sup> , target node t = u<sup>′</sup> , and parameter α<sup>′</sup> < α. Note that u<sup>′</sup> has out-degree zero in Gu<sup>(k)</sup> by construction. Let (¯z, T ) be the node labels and tree returned by Algorithm 4, where z¯V is an optimal dual solution to f (α<sup>′</sup> ). A supergradient at f (α<sup>′</sup> ) can be inferred from the output via complementary slackness. Specifically, if u ∈ V (T ), then γ(P ) − 1 ∈ ∂f (α<sup>′</sup> ) where P is the unique u-u<sup>′</sup> path in T . Otherwise, u can reach a flow-absorbing cycle in the tight subgraph with respect to z¯, so −1 ∈ ∂f (α<sup>′</sup> ). 

An efficient implementation of Dijkstra’s algorithm using Fibonacci heaps was given by Fredman and Tarjan [9]. It can also be applied to our setting, with the same running time of O(m + n log n). Consequently, we obtain a faster running time of Algorithm 3 for DMDPs. 

Corollary 4.14. Algorithm 3 solves deterministic MDPs in O(mn(m + n log n)) time. 

## 5 Parametric Submodular Function Minimization 

Let V be a set with n-elements and define 2<sup>V</sup> := {S : S ⊆ V } to be the set of all subsets of V . A function h : 2<sup>V</sup> → R is submodular if 



Given non-negative submodular function h : 2<sup>V</sup> → R+ and a vector a ∈ R<sup>V</sup> satisfying maxi∈V ai > 0, we examine the problem of computing 



where a(S) :=<sup>�</sup> i∈S<sup>ai.Astheinputmodel,weassumeaccesstoanevaluationoracleforh,which</sup> allows us to query h(S) for any set S ⊆ V . The above problem models the line-search problem inside a submodular polyhedron and has been studied in [10, 22, 31]. 

20

<!-- page 21 -->

To connect to the root finding problem studied in previous sections, for δ ∈ R, we define 



Since f is the minimum of 2<sup>n</sup> affine functions, f is a piecewise linear concave function. Noting that f is continuous, problem (3) can be equivalently restated as that of computing the largest root of f , i.e., the largest δ<sup>∗</sup> ∈ R such that f (δ<sup>∗</sup> ) = 0. The assumption that h is non-negative ensures that f (0) ≥ 0, and the assumption that maxi∈V ai > 0 ensures that δ<sup>∗</sup> exists and δ<sup>∗</sup> ≥ 0 (see the initialization section below). Given the root finding representation, we may apply the Newton–Dinkelbach method on f to compute δ<sup>∗</sup> . This approach was taken by Goemans, Gupta and Jaillet [10], who were motivated to give a more efficient alternative to the parametric search based algorithm of Nagano [22]. Their main result is as follows: 

Theorem 5.1. The Newton-Dinkelbach method requires at most n<sup>2</sup> + O(n log<sup>2</sup> n) iterations to solve (3). 

The goal of this section is to give a simplified potential function based proof of the above theorem using the accelerated Newton–Dinkelbach method (Algorithm 1), where we will give a slightly weaker 2n<sup>2</sup> +2n+4 bound on the iteration count. Our analysis uses the same combinatorial ring family analysis as in [10], but the Bregman divergence enables considerable simplifications. 

### 5.1 Implementing the Accelerated Newton–Dinkelbach 

We explain how to implement and initialize the accelerated Newton–Dinkelbach method in the present context. To begin, Algorithm 1 requires access to the supergradients of f . For δ ∈ R, it is easy to verify that 

S ∈ argmin{hδ(T ) : T ⊆ V } ⇒−a(S) ∈ ∂f (δ). 

Therefore, computing supergradients of f can be reduced to computing minimizers of the submodular functions hδ(S) := h(S) − δa(S), δ ∈ R. Submodular function minimization (SFM) is a classic problem in combinatorial optimization and has been extensively studied from the viewpoint of strongly polynomial algorithms [4, 15, 16, 18, 17]. The fastest strongly polynomial running time is due to Jiang [17] who gave an algorithm for SFM using O(n<sup>3</sup> ) calls to the evaluation oracle. 

In what follows, we assume access to an SFM oracle, that we will call on the submodular functions hδ, for δ ∈ R. Each iteration of Algorithm 1 requires two calls to a supergradient oracle, one for the standard step and one for the look-ahead step, and hence can be implemented using two calls to the SFM oracle. Gupta, Goemans and Jaillet [10] were directly concerned with the number of calls to an SFM oracle, which is exactly equal to the number of iterations of standard Newton– Dinkelbach (it requires only one SFM call per iteration instead of two). As mentioned above, we will prove a 2n<sup>2</sup> + 2n + 4 bound on the iteration count for accelerated Newton–Dinkelbach, which will recover the bound on the number of SFM calls of [10] up to a factor 4. Since accelerated Newton– Dinkelbach is always as fast as the standard method (it goes at least as far in each iteration), the iteration bound in Theorem 5.1 in fact applies to the accelerated method as well. 

We now explain how to initialize the method. For this purpose, Algorithm 1 requires δ<sup>(1)</sup> ∈ R and g<sup>(1)</sup> ∈ ∂f (δ<sup>(1)</sup> ) such that f (δ<sup>(1)</sup> ) ≤ 0 and g<sup>(1)</sup> < 0. We proceed as in [10] and let δ<sup>(1)</sup> := arg min{h({i})/ai : i ∈ V, ai > 0} ≥ 0, which is well-defined by assumption on a. We compute f (δ<sup>(1)</sup> ) by the SFM oracle. Note that 



21

<!-- page 22 -->

If f (δ<sup>(1)</sup> ) = 0, we return δ<sup>(1)</sup> , as we are already done. Otherwise if f (δ<sup>(1)</sup> ) < 0, set g<sup>(1)</sup> = −a(S<sup>(1)</sup> ), where S<sup>(1)</sup> ∈ argminS⊆V hδ(1)(S) as returned by the oracle. From here, note that 



where the last inequality follows by non-negativity of h. Since δ<sup>(1)</sup> ≥ 0, the above implies that δ<sup>(1)</sup> > 0 and g<sup>(1)</sup> < 0. We may therefore initialize Algorithm 1 with δ<sup>(1)</sup> and g<sup>(1)</sup> . 

Assuming f (δ<sup>(1)</sup> ) < 0, the largest root δ<sup>∗</sup> of f is guaranteed to exists in the interval [0, δ<sup>(1)</sup> ). This follows since f is continuous, f (0) = minS⊆V h(S) ≥ 0 (by non-negativity of h) and f (δ<sup>(1)</sup> ) < 0. In particular, Algorithm 1 on input f, δ<sup>(1)</sup> , g<sup>(1)</sup> is guaranteed to output the desired largest root δ<sup>∗</sup> in a finite number of iterations (recalling that f is piecewise affine with 2<sup>n</sup> pieces). In the next subsection, we prove a 2n<sup>2</sup> + 2n + 4 bound on the number of iterations. 

### 5.2 Proof of the 2n<sup>2</sup> + 2n + 4 Iteration Bound 

Let δ<sup>(1)</sup> > · · · > δ<sup>(ℓ)</sup> = δ<sup>∗</sup> denote iterates of Algorithm 1 on input f and δ<sup>(1)</sup> , g<sup>(1)</sup> < 0 as above. For each i ∈ [ℓ], let S<sup>(i)</sup> be an any set satisfying 



It is not hard to verify that S<sup>(i)</sup> , i ∈ [ℓ], is a minimizer of hδ(i) inducing the right derivative of f at δ<sup>(i)</sup> . Precisely, −a(S<sup>(i)</sup> ) = infg∈∂f (δ(i)) g, ∀i ∈ [ℓ]. We note that the sets S<sup>(i)</sup> , i ∈ [ℓ], need not be the sets outputted by the SFM oracle, and are only required for the analysis of the algorithm. 

Our goal is to prove that ℓ ≤ 2n<sup>2</sup> + 2n + 4. For this purpose, we rely on the key idea of [10], which is to extract an increasing sequence of ring-families from the sets S<sup>(i)</sup> , i ∈ [ℓ]. 

A ring family R ⊆ 2<sup>V</sup> is a subsystem of sets that is closed under unions and intersections, precisely A, B ∈R ⇒ A ∩ B, A ∪ B ∈R. Given T ⊆ 2<sup>V</sup> , we let R(T ) denote the smallest ring-family containing T . We will use the following lemma of [10] which bounds the length of an increasing sequence of ring-families: 

Lemma 5.2 ([10, Theorem 2]). Let ∅̸ = R1 ⊊ R2 ⊊ · · · ⊊ Rk ⊆ 2<sup>V</sup> , where |V | = n. Then k ≤ �n+12 � + 1. 

The proof of the above lemma is based on the Birkhoff representation of a ring family. Precisely, for any ring-family R ⊆ 2<sup>V</sup> , with ∅, V ∈R, there exists a directed graph G on V , such that the sets S ∈R are exactly the subsets of vertices of G having no out-neighbors. The main idea for the bound is that the digraph representation of Ri, i ∈ [k], must lose edges as i increases. The next statement is a slightly adapted version of [10, Theorem 5] that it sufficient for our purposes. It shows that a sequence of sets with geometrically increasing h values forms an increasing sequence of ring families. We include a proof for completeness. 

Lemma 5.3. Let h : 2<sup>V</sup> → R+ be a non-negative submodular function. Consider a sequence of distinct sets T1, T2, . . . , Tq ⊆ V such that h(Ti+1) > 4h(Ti) for i ∈ [q − 1]. Then Ti+1 ∈/ R({T1, . . . , Ti}) for all i ∈ [q − 1]. 

Proof. Let Ri := R({T1, . . . , Ti}), ∀i ∈ [q]. We claim that maxS∈Ri h(S) ≤ 2h(Ti), ∀i ∈ [q]. This proves h(Ti+1) ∈R/ i, for i ∈ [q − 1], since h(Ti+1) > 4h(Ti) ≥ 2h(Ti) ≥ maxS∈Ri h(S), noting that the second inequality uses that h is non-negative. 

We now prove the claim by induction on i ∈ [q]. The base case i = 1 is trivial since R1 = {T1}. We now assume that maxS∈Ri h(S) ≤ 2h(Ti), for 1 ≤ i ≤ q − 1, and prove the corresponding bound 

22

<!-- page 23 -->

for Ri+1. Recalling that Ri+1 is the ring-family generated by Ri and Ti+1, it is easy to verify that the set system 



is a ring-family and hence is equal to Ri+1. It therefore suffices to upper bound h(X) for a set X of the above type. For X ∈Ri or X = Ti+1, the bound is by assumption. For X = S1 ∪ (S2 ∩ Ti+1), S1, S2 ∈ Ri+1, we prove the bound as follows: 



For X = S ∪ Ti+1 or X = S ∩ Ti+1, S ∈Ri, similarly to the above, one has 



We now use the Bregman-divergence analysis to show that for the function hδ<sup>∗</sup> , the sequence of sets Ti = S<sup>(ℓ−4(j−1))</sup> , 1 ≤ i ≤⌊<sup>ℓ+3</sup> 4<sup>⌋satisifes the conditions of this lemma.Combined with Lemma 5.2,</sup> we get that the number of iterations satisfies 



Lemma 5.4. Let us define 



Then, the function hδ∗ and the sequence of sets T1, T2, . . . , Tq satisfy the conditions in Lemma 5.3. 

Proof. The function hδ∗ is clearly submodular, and its minimum is 0 since 0 = f (δ<sup>∗</sup> ) = minS⊆V hδ∗ (S) = hδ∗ (S<sup>(ℓ)</sup> ) = hδ∗ (T1). In particular, hδ∗ is non-negative. It is left to show hδ∗ (Ti+1) > 4hδ∗ (Ti) for i ∈ [q − 1]. For each δ<sup>(i)</sup> , i ∈ [ℓ], we see that 



By Lemma 3.4 and the above, we get for 3 ≤ i ≤ l that 



Then, hδ∗ (Ti+1) > 4hδ∗ (Ti) for i ∈ [q − 1] follows by the definition of the Ti sets. 

23

<!-- page 24 -->

## References 

- [1] R. K. Ahuja, T. L. Magnanti, and J. B. Orlin. Network Flows - Theory, Algorithms and Applications. Prentice Hall, 1993. 5 

- [2] B. Aspvall and Y. Shiloach. A polynomial time algorithm for solving systems of linear inequalities with two variables per inequality. SIAM J. Comput., 9(4):827–845, 1980. 3, 13, 29 

- [3] E. Cohen and N. Megiddo. Improved algorithms for linear inequalities with two variables per inequality. SIAM J. Comput., 23(6):1313–1347, 1994. 3 

- [4] D. Dadush, L. A. V´egh, and G. Zambelli. Geometric rescaling algorithms for submodular function minimization. In Proceedings of the Twenty-Ninth Annual ACM-SIAM Symposium on Discrete Algorithms, SODA ’18, page 832–848, USA, 2018. Society for Industrial and Applied Mathematics. 21 

- [5] E. W. Dijkstra. A note on two problems in connexion with graphs. Numerische Mathematik, 1:269–271, 1959. 19 

- [6] W. Dinkelbach. On nonlinear fractional programming. Management Science, 13(7):492–498, 1967. 2 

- [7] H. Edelsbrunner, G. Rote, and E. Welzl. Testing the necklace condition for shortest tours and optimal factors in the plane. Theor. Comput. Sci., 66(2):157–180, 1989. 3, 28 

- [8] E. A. Feinberg and J. Huang. The value iteration algorithm is not strongly polynomial for discounted dynamic programming. Oper. Res. Lett., 42(2):130–131, 2014. 5 

- [9] M. L. Fredman and R. E. Tarjan. Fibonacci heaps and their uses in improved network optimization algorithms. J. ACM, 34(3):596–615, 1987. 20 

- [10] M. X. Goemans, S. Gupta, and P. Jaillet. Discrete Newton’s algorithm for parametric submodular function minimization. In Proceedings of the 19th International Conference on Integer Programming and Combinatorial Optimization, pages 212–227, 2017. 3, 20, 21, 22 

- [11] A. V. Goldberg and R. E. Tarjan. Finding minimum-cost circulations by canceling negative cycles. J. ACM, 36(4):873–886, 1989. 4 

- [12] T. D. Hansen, H. Kaplan, and U. Zwick. Dantzig’s pivoting rule for shortest paths, deterministic MDPs, and minimum cost to time ratio cycles. In Proceedings of the 25th Annual ACM-SIAM Symposium on Discrete Algorithms, pages 847–860, 2014. 5 

- [13] D. S. Hochbaum, N. Megiddo, J. Naor, and A. Tamir. Tight bounds and 2-approximation algorithms for integer programs with two variables per inequality. Math. Program., 62:69–83, 1993. 3, 28 

- [14] D. S. Hochbaum and J. Naor. Simple and fast algorithms for linear and integer programs with two variables per inequality. SIAM J. Comput., 23(6):1179–1192, 1994. 4 

- [15] S. Iwata. Submodular function minimization. Mathematical Programming, 112(1):45–64, 2008. 21 

24

<!-- page 25 -->

- [16] S. Iwata and J. B. Orlin. A simple combinatorial algorithm for submodular function minimization. In Proceedings of the twentieth annual ACM-SIAM symposium on Discrete algorithms, pages 1230–1237. SIAM, 2009. 21 

- [17] H. Jiang. Minimizing convex functions with integral minimizers. In Proceedings of the 2021 ACM-SIAM Symposium on Discrete Algorithms (SODA), pages 976–985. SIAM, 2021. 21 

- [18] Y. T. Lee, A. Sidford, and S. C.-w. Wong. A faster cutting plane method and its implications for combinatorial and convex optimization. In 2015 IEEE 56th Annual Symposium on Foundations of Computer Science, pages 1049–1065. IEEE, 2015. 21 

- [19] O. Madani. On policy iteration as a Newton’s method and polynomial policy iteration algorithms. In Proceedings of the 18th National Conference on Artificial Intelligence, pages 273–278, 2002. 4, 5, 18 

- [20] N. Megiddo. Combinatorial optimization with rational objective functions. Math. Oper. Res., 4(4):414–424, 1979. 2, 3 

- [21] N. Megiddo. Towards a genuinely polynomial algorithm for linear programming. SIAM J. Comput., 12(2):347–353, 1983. 3 

- [22] K. Nagano. A strongly polynomial algorithm for line search in submodular polyhedra. Discrete Optimization, 4(3-4):349–359, 2007. 20, 21 

- [23] N. Olver and L. A. V´egh. A simpler and faster strongly polynomial algorithm for generalized flow maximization. Journal of the ACM, 67(2), 2020. 4 

- [24] I. Post and Y. Ye. The simplex method is strongly polynomial for deterministic markov decision processes. Math. Oper. Res., 40(4):859–868, 2015. 5 

- [25] T. Radzik. Newton’s method for fractional combinatorial optimization. In Proceedings of the 33rd Annual Symposium on Foundations of Computer Science, pages 659–669, 1992. 2, 3, 4, 9 

- [26] T. Radzik. Fractional combinatorial optimization. In D.-Z. Du and P. M. Pardalos, editors, Handbook of Combinatorial Optimization: Volume 1–3, pages 429–478. Springer US, 1998. 2, 3, 4, 6, 9 

- [27] T. Radzik and A. V. Goldberg. Tight bounds on the number of minimum-mean cycle cancellations and related results. Algorithmica, 11(3):226–242, 1994. 4 

- [28] R. E. Shostak. Deciding linear inequalities by computing loop residues. J. ACM, 28(4):769–779, 1981. 3, 5, 11 

- [29] S. Smale. Mathematical problems for the next century. The Mathematical Intelligencer, 20:7– 15, 1998. 3 

- [30] E.<sup>´</sup> Tardos. A strongly polynomial minimum cost circulation algorithm. Combinatorica, 5(3):247–256, 1985. 4 

- [31] D. M. Topkis. Minimizing a submodular function on a lattice. Operations research, 26(2):305– 321, 1978. 20 

- [32] L. A. V´egh. A strongly polynomial algorithm for generalized flow maximization. Math. Oper. Res., 42(1):179–211, 2017. 4 

25

<!-- page 26 -->

- [33] Q. Wang, X. Yang, and J. Zhang. A class of inverse dominant problems under weighted ℓ∞ norm and an improved complexity bound for Radzik’s algorithm. J. Global Optimization, 34(4):551–567, 2006. 3, 9 

26

<!-- page 27 -->

## A Proofs for Section 3 (An Accelerated Newton–Dinkelbach Method) 

Lemma 3.1. For every iteration i ≥ 2, we have δ<sup>∗</sup> ≤ δ<sup>(i)</sup> < δ<sup>(i−1)</sup> , f (δ<sup>∗</sup> ) ≥ f (δ<sup>(i)</sup> ) > f (δ<sup>(i−1)</sup> ) and g<sup>(i)</sup> ≥ g<sup>(i−1)</sup> , where the last inequality holds at equality if and only if g<sup>(i)</sup> = infg∈∂f (δ(i)) g, g<sup>(i−1)</sup> = supg∈∂f (δ(i−1)) g and f (δ<sup>(i)</sup> ) = 0. Moreover, 



Proof. Since f (δ<sup>(i)</sup> ) ≤ 0 and g<sup>(i)</sup> < 0, by concavity of f we have that f (δ) ≤ f (δ<sup>(i)</sup> )+ g<sup>(i)</sup> (δ − δ<sup>(i)</sup> ) < f (δ<sup>(i)</sup> ) ≤ 0, for all δ > δ<sup>(i)</sup> . Given this, we must have δ<sup>∗</sup> ≤ δ<sup>(i)</sup> since either f (δ<sup>∗</sup> ) = 0 ≥ f (δ<sup>(i)</sup> ) or 0 > f (δ<sup>∗</sup> ) = maxz∈R f (z) ≥ f (δ<sup>(i)</sup> ). As δ<sup>(i)</sup> = δ<sup>(i−1)</sup> −<sup>f(δ(i−1))</sup> < δ<sup>(i−1)</sup> , since f (δ<sup>(i−1)</sup> ), g<sup>(i−1)</sup> < 0, g<sup>(i−1)</sup> we have f (δ<sup>(i−1)</sup> ) < f (δ<sup>(i)</sup> ). Furthermore, g<sup>(i)</sup> ≥ g<sup>(i−1)</sup> is immediate from the concavity of f . 

To understand when g<sup>(i)</sup> = g<sup>(i−1)</sup> , we see by concavity that 



To have equality throughout, we must therefore have that g<sup>(i)</sup> and g<sup>(i−1)</sup> are equal to the respective infimum and supremum. We must also have f (δ<sup>(i)</sup> ) = 0 since 



To have equality throughout, we must therefore have that g<sup>(i)</sup> and g<sup>(i−1)</sup> are equal to the respective infimum and supremum and that f (δ<sup>(i)</sup> ) = 0. 

Lastly, since f is concave 



The moreover now follows by dividing both sides by f (δ<sup>(i−1)</sup> ) < 0. 

Lemma 3.3. For every iteration i ≥ 2, we have Df (δ<sup>∗</sup> , δ<sup>(i)</sup> ) ≤ Df (δ<sup>∗</sup> , δ<sup>(i−1)</sup> ) which holds at equality if and only if g<sup>(i−1)</sup> = inf g∈∂f (δ(i−1)) g and f (δ<sup>(i)</sup> ) = 0. 

Proof. By Lemma 3.1, we know that δ<sup>∗</sup> ≤ δ<sup>(i)</sup> < δ<sup>(i−1)</sup> and 0 ≥ f (δ<sup>(i)</sup> ) > f (δ<sup>(i−1)</sup> ). Hence, 



For the equality condition, note that the first two inequalities hold at equality precisely when g<sup>(i−1)</sup> = inf g∈∂f (δ(i−1)) g and f (δ<sup>(i)</sup> ) = 0. If f (δ<sup>(i)</sup> ) = 0, then δ<sup>(i)</sup> = δ<sup>∗</sup> , and hence the third inequality holds at equality as well. 

27

<!-- page 28 -->

## B Further Explanations 

### B.1 Reducing 2VPI to M2VPI 

Following [7, 13], the idea is to replace each variable yu with (yu<sup>+−y</sup> u<sup>−)/2,wherey</sup> u<sup>+andy</sup> u<sup>−are</sup> newly introduced variables. Then, an inequality ayu + byv ≤ c becomes 



which contains four variable, but will be adjusted based on the signs of a and b: If a or b is zero, then the resulting inequality is already monotone and contains two variables. Next, if sgn(a) = sgn(b), then we replace the inequality with ayu<sup>+−by</sup> v<sup>−≤cand−ay</sup> u<sup>−+ by</sup> v<sup>+≤c.Otherwise,wereplace</sup> it with ayu<sup>++ by</sup> v<sup>+≤cand−ay</sup> u<sup>−−by</sup> v<sup>−≤c.Observethateveryinequalityinthenewsystemis</sup> monotone and supported on exactly two variables. If yˆ is a feasible solution to the original system, then setting y<sup>+</sup> = yˆ and y<sup>−</sup> = −yˆ yields a feasible solution to the new system. Conversely, if (ˆy<sup>+</sup> , ˆy<sup>−</sup> ) is a feasible solution to the new system, then setting y = (ˆy<sup>+</sup> − yˆ<sup>−</sup> )/2 yields a feasible solution to the original system. It follows that the two systems are equivalent. 

### B.2 Non-existence of shortest paths 



<!-- Start of picture text -->
γwv, cwv<br>u v w<br>(γuv, cuv) = (1, 0)<br>γvw, cvw<br><!-- End of picture text -->

Figure 1: A shortest path from u with respect to node labels y may not exist. 

Consider Figure 1. We will sketch three different scenarios in which a shortest path from u with respect to node labels y ∈ R<sup>3</sup> does not exist. Throughout, let C be the unique directed cycle and C<sup>k</sup> be the v-v walk that traverses C exactly k ∈ N times. 

Negative unit gain cycle Let γwv = γvw = 1 and cwv = cvw = −1. Then the cycle C fulfils γ(C) = 1 and c(C) = −2 < 0. The concatenation of (u, v) and C<sup>k</sup> leads to arbitrarily short walks from u. In particular, there exists no shortest path from u. This observation is independent of the node labels y. Recall as well, that the existence of such a cycle renders the M2VPI instance infeasible (Theorem 4.3). 

Flow-absorbing cycle for large node labels Let γvw = 1 and γwv = 1/2. Then γ(C) = γvwγwv = 1/2, so C is flow-absorbing. Let further cwv = cvw = 0 and yw = yv = 1. Labelcorrecting for the cycle C then updates yv and yw in two strictly decreasing sequences, which both converge towards 0. Again, the concatenation of (u, v) and C<sup>k</sup> leads to a sequence of u-v walks that have no smallest element. 

Flow-generating cycle for small node labels Let γvw = 1 and γwv = 2. Then γ(C) = γvwγwv = 2, so C is flow-generating. Let further cwv = −1, cvw = 0 and yw = yv = 0. Labelcorrecting for the cycle C then updates yv and yw in two strictly decreasing and unbounded sequences. Again, the concatenation of (u, v) and C<sup>k</sup> leads to a sequence of u-v walks that have no smallest element. 

28

<!-- page 29 -->

### B.3 From y<sup>max</sup> to a finite feasible solution 

In this section, we show how to convert the node labels y ∈ R<sup>¯n</sup> obtained from Algorithm 3 into a finite feasible solution or an infeasibility certificate of the M2VPI system (G, c, γ) in question. We summarize the classical arguments already used by Aspvall and Shiloach [2]. If y is finite, then we are done because there are no violated arcs in G with respect to y. In fact, y is the pointwise maximal solution by Theorem 4.8. So, we may assume that yu = ∞ for some u ∈ V . 

Define y<sup>min</sup> ∈ R<sup>¯n</sup> as the pointwise minimal solution to (G, c, γ) if the system is feasible, where yv<sup>min</sup> := −∞ if and only if the variable yv is unbounded from below. Consider the reversed graph ← ← ← G = (V, E), where E := {vu : uv ∈ E} denotes the set of reversed arcs. The cost and gain factor of ← each arc e ∈ E are given by ←ce := −c←e/γ←e and ←γe := 1/γ←e respectively. The M2VPI system defined ← by (G, ←c, ←γ) is equivalent to the original system (G, c, γ), which can be verified by performing the ← change of variables z = −y. Let us run Algorithm 3 on (G, ←c, ←γ). By Theorem 4.8, if it returns node labels z ∈ R<sup>¯n</sup> , then z = −y<sup>min</sup> if the system is feasible. Otherwise, ←the system is infeasible. If z is finite, then we are again done because there are no violated arcs in G with respect to z. So, we may assume that zv = ∞ for some v ∈ V . If yw←= zw = ∞ for some w ∈ V , then we know that w cannot← reach a flow-absorbing cycle in G and G. The inability to reach a flow-absorbing cycle in G is equivalent to the inability to be reached by a flow-generating cycle in G. Denote W := {w ∈ V : yw = zw = ∞}. Observe that every node w ∈ W is not strongly connected to any v ∈/ W in G. Thus, checking the feasibility of the system amounts to checking whether there exists a negative unit-gain cycle in G[W ]. This can be done by running Grapevine on G[W ]. Let C1, C2, . . . , Ck be the sink components in the strongly connected component decomposition of G[W ], and pick any vi ∈ V (Ci) for all i ∈ [k]. Then, the input node labels y<sup>′</sup> ∈ R<sup>¯W</sup> to Grapevine are set as yv<sup>′</sup> i<sup>∈Rforalli∈[k]andy</sup> v<sup>′:=∞forall</sup> other nodes. Let z<sup>′</sup> ∈ R<sup>W</sup> be the returned node labels. It is easy to see that there exists a negative unit-gain cycle in G[W ] if and only if there exists a violated arc in G[W ] with respect to z<sup>′</sup> . If the check above reveals that the system is feasible, then we have y = y<sup>max</sup> and −z = y<sup>min</sup> by Theorem 4.8. Then, we can apply a result of Aspvall and Shiloach which states that the interval [yu<sup>min</sup> , yu<sup>max</sup> ] is the projection of the feasible region onto the coordinate yu for every u ∈ V . To obtain a feasible solution, we simply fix a coordinate yu ∈ [yu<sup>min</sup> , yu<sup>max</sup> ], update y<sup>min</sup> and y<sup>max</sup> using a generic label-correcting algorithm like Grapevine, and repeat. 

## C 2VPI Analysis without Acceleration 

In this section, we analyze the convergence of Algorithm 3 when the look-ahead Newton–Dinkelbach method is replaced with the standard version. Interestingly, we also obtain a strongly polynomial runtime in this case, albeit slower than the accelerated version by a factor of O(log n). To achieve the desired runtime, we slightly strengthen Lemma 3.5, whose proof remains largely the same. 

Lemma C.1. Let c ∈ R<sup>m</sup> +<sup>andx(1), x(2), . . . , x(k)∈Zmsuchthat</sup> ��x(i)��1<sup>≤nforalli ∈[k].If</sup> 0 < c<sup>⊤</sup> x<sup>(i+1)</sup> ≤<sup>1</sup> 2<sup>c⊤x(i)</sup> 

for all i < k, then k = O(m log n). 

29

<!-- page 30 -->

Proof of Lemma C.1. Consider the polyhedron P ⊆ R<sup>m</sup> defined by the following constraints: 



Let A ∈ R<sup>(k+m)×m</sup> and b ∈ R<sup>k+m</sup> denote the coefficient matrix and right-hand side vector of this system. The polyhedron P is nonempty because it contains the vector c/(x<sup>(k)</sup> )<sup>⊤</sup> c. Moreover, since P does not contain a line, it has an extreme point. So there exists a vector c<sup>′</sup> ∈ P such that A<sup>′</sup> c<sup>′</sup> = b<sup>′</sup> for some nonsingular submatrix A<sup>′</sup> ∈ R<sup>m×m</sup> of the matrix A and a subvector b<sup>′</sup> ∈ R<sup>m</sup> of the vector b. Cramer’s rule says that for each i ∈ [m], 



where the matrix A<sup>′</sup> i<sup>isobtainedfrommatrixA′byreplacingthei-thcolumnwithvectorb′.The</sup> 1-norm of the rows of A<sup>′</sup> i<sup>isboundedby3nandsobyHadamard’sinequality| det(A</sup> i<sup>′)| ≤(3n)m.</sup> As the matrix A<sup>′</sup> is nonsingular, we also have |det A<sup>′</sup> | ≥ 1, which implies that c<sup>′</sup> i<sup>≤(3n)mfor</sup> all i ∈ [m]. Finally, using the constraints which define the polyhedron P , we obtain 



So, k ≤ log(3<sup>m</sup> n<sup>m+1</sup> ) + 1 = O(m log n) as desired. 

Fix a phase k ∈ [n] and denote mk = |E(G<sup>(k)</sup> )|. It is helpful to classify the iterations of the Newton–Dinkelbach method based on the magnitude by which the supergradient changes. Recall that the supergradient at the start of iteration i > 1 is given by γ(P<sup>(i)</sup> ) − 1, where P<sup>(i)</sup> is the u-u<sup>′</sup> path returned by Grapevine in the previous iteration. 

Definition C.2. For every i > 1, we say that iteration i is good if 1 − γ(P<sup>(i)</sup> ) ≤ 2<sup>1(1 −γ(P (i−1))).</sup> Otherwise, we say that it is bad. 

The next lemma gives a strongly polynomial bound on the number of good iterations. 

Lemma C.3. In each phase k ∈ [n], the number of good iterations is O(mk log k). 

Proof. Let P be a sequence of u-u<sup>′</sup> paths in Gu<sup>(k)</sup> at the start of every iteration of the Newton– Dinkelbach method. Let P<sup>∗</sup> = (P<sup>(1)</sup> , P<sup>(2)</sup> , . . . , P<sup>(t)</sup> ) be the subsequence of P restricted to good iterations. We claim that γ(P<sup>(i+1)</sup> ) ≥ �γ(P<sup>(i)</sup> ) for all i < t. We use the simple inequality that (1 − x)/2 ≤ 1 −<sup>√</sup> x for all x ∈ R+; one can derive this by rearranging (<sup>√</sup> x − 1)<sup>2</sup> /2 ≥ 0. This gives 



which proves the claim. Next, enumerate the arcs of each path by P<sup>(i)</sup> = (e1<sup>(i)</sup> taking logarithms, the claim can be equivalently stated as 



30

<!-- page 31 -->

Note that both sides of the expression above are negative because γ(P<sup>(i)</sup> ) < 1 for all i ∈ [t]. Let c ∈ R<sup>m</sup> +<sup>k</sup> be the vector defined by ce = |log γe| for all e ∈ E(G<sup>(k)</sup> ). In addition, for every i ∈ [t], define the vector x<sup>(i)</sup> ∈ Z<sup>m</sup> as 



Then, we obtain 



for all i < t. Since ∥x<sup>(i)</sup> ∥1 ≤ k for all i ∈ [t], we conclude that t = O(mk log k) by Lemma C.1. 

It is left to bound the number of bad iterations. We approach this by arguing that in a strongly polynomial number of bad iterations, an arc will no longer appear in future paths produced by the Newton–Dinkelbach method. 

Lemma C.4. In each phase k ∈ [n], the number of bad iterations is O(mk log k). 

Proof. Let Y<sup>¯</sup> = (¯y<sup>(1)</sup> , ¯y<sup>(2)</sup> , . . . , ¯y<sup>(ℓ)</sup> ) and P = (P<sup>(1)</sup> , P<sup>(2)</sup> , . . . , P<sup>(ℓ)</sup> ) be a sequence of node labels and u-u<sup>′</sup> paths in Gu<sup>(k)</sup> respectively at the start of every iteration of the Newton–Dinkelbach method. Without loss of generality, we may assume that y¯<sup>(i)</sup> is finite for all i ∈ [ℓ]. For each i ∈ [ℓ], define y<sup>(i)</sup> ∈ R<sup>n</sup> as yu<sup>(i)</sup> := y¯u<sup>(i′)andy</sup> v<sup>(i)</sup> := y¯v<sup>(i)</sup> for all v ∈{/ u, u<sup>′</sup> }. Now, pick an iteration j ∈ [ℓ] such that more than log(2n) bad iterations have elapsed. Consider the reduced cost c<sup>′</sup> ∈ R<sup>mk</sup> given by c<sup>′</sup> vw<sup>:= cvw+ γvwy</sup> w<sup>(j)−y</sup> v<sup>(j)</sup> for all vw ∈ E(G<sup>(k)</sup> ). Note that c<sup>′</sup> vw<sup>≥0forallv̸= u.</sup> According to Lemma 4.7, each P<sup>(i)</sup> is a shortest u-u<sup>′</sup> path with respect to y¯<sup>(i)</sup> . By complementary slackness, the unit flow on P<sup>(i)</sup> is an optimal primal solution to f (¯yu<sup>(i′) ).Sincey¯</sup> u<sup>(i′)>y¯</sup> u<sup>(i′+1)</sup> for all i < ℓ, the sequence P satisfies subpath monotonicity at u by Lemma 4.10. Define the vector x ∈ R<sup>m</sup> +<sup>as</sup> 



Observe that xvw is the gain factor of the u-v subpath of the last path in P which contains vw, due to subpath monotonicity. 

Claim C.5. We have −f (¯yu<sup>(j′)) < ∥c′ ◦x∥</sup> ∞<sup>.</sup> 

Proof. For every i ∈ [ℓ], we have 



By applying the definition of y¯u<sup>(i′) ,wecanupperbounditsnegationby</sup> 



Lemma 3.1 tells us that −f (¯yu<sup>(i′) )isnonnegativeandmonotonicallydecreasing.Moreover,itde-</sup> creases geometrically by a factor of 1/2 during bad iterations. Hence, by our choice of j, we obtain 



31

<!-- page 32 -->

Let d ∈ R<sup>mk</sup> be the arc costs defined by 



Since f (¯yu<sup>(j′)) =y¯</sup> u<sup>(j)</sup> − y¯u<sup>(j′),observethatd ≥0becausey¯</sup> V<sup>(j)</sup> is feasible to the dual LP for f (¯yu<sup>(j′)).</sup> Claim C.6. We have ∥d ◦ x∥∞ ≥∥c<sup>′</sup> ◦ x∥∞. 

Proof. Let e<sup>∗</sup> = arg maxe∈E(G(k)) |ce<sup>′xe|.The claimistrivialunlesse∗∈∪ℓ</sup> i=1<sup>E(P (i))andthetailof</sup> e<sup>∗</sup> is u. Since f (¯yu<sup>(j′)) ≤0andde∗= c</sup> e<sup>′∗−f(¯y</sup> u<sup>(j′)),itsufficestoshowthatc</sup> e<sup>′∗≥0.Forthepurpose</sup> of contradiction, suppose that c<sup>′</sup> e<sup>∗< 0.Since de∗≥0,this implies that |c′</sup> e<sup>∗| ≤−f(¯y</sup> u<sup>(j′)) < ∥c′ ◦x∥</sup> ∞ using Claim C.5. By the definition of x, xe<sup>∗</sup> = 1 because e<sup>∗</sup> is the first arc of any path in P which uses it. However, this implies that 



which is a contradiction. 

Consider the arc e<sup>∗</sup> := arg maxe∈E |dexe|. We claim that e<sup>∗</sup> does not appear in subsequent paths in P after iteration j. For the purpose of contradiction, suppose that there exists an iteration i > j such that e<sup>∗</sup> ∈ E(P<sup>(i)</sup> ). Pick the iteration i such that P<sup>(i)</sup> is the last path in P which contains e<sup>∗</sup> . Since the iterates y¯u<sup>(·′)aremonotonicallydecreasing,wehave</sup> 



This implies that d(P<sup>(i)</sup> ) < f (¯yu<sup>(j′)) < ∥c′ ◦x∥</sup> ∞<sup>.However,itcontradicts</sup> 



where the first inequality is due to our choice of i and the nonnegativity of d, while the second inequality is due to Claim C.6. Repeating the argument above for m times yields the desired bound on the number of bad iterations. 

The runtime of every iteration of the Newton–Dinkelbach method is dominated by Grapevine. Thus, following the discussion in Appendix B.3, we obtain the following result. 

Corollary C.7. If we replace Algorithm 1 with the Newton–Dinkelbach method in Algorithm 3, then it solves the feasibility of M2VPI linear systems in O(m<sup>2</sup> n<sup>2</sup> log n) time. 

32
