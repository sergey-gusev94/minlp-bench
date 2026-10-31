<!-- page 1 -->

SPN graphs: when copositive = SPN<sup>§</sup> 

Naomi Shaked-Monderer<sup>†</sup> 

July 29, 2021 

### Abstract 

A real symmetric matrix A is copositive if x<sup>T</sup> Ax ≥ 0 for every nonnegative vector x. A matrix is SPN if it is a sum of a real positive semidefinite matrix and a nonnegative one. Every SPN matrix is copositive, but the converse does not hold for matrices of order greater than 4. A graph G is an SPN graph if every copositive matrix whose graph is G is SPN. In this paper we present sufficient conditions for a graph to be SPN (in terms of its possible blocks) and necessary conditions for a graph to be SPN (in terms of forbidden subgraphs). We also discuss the remaining gap between these two sets of conditions, and make a conjecture regarding the complete characterization of SPN graphs. 

Keywords: copositive matrices, SPN matrices Mathematical Subject Classification 2010: 15B48, 15B35 

# 1 Introduction 

A real symmetric matrix A is copositive if x<sup>T</sup> Ax ≥ 0 for every nonnegative vector x. A matrix is SPN if it is a sum of a real positive semidefinite matrix and a nonnegative one. The set of copositive matrices of order n is denoted by COP n, and the set of SPN matrices of that order is denoted by SPN n. For every n, SPN n ⊆COP n, and it is known that for n ≤ 4 these sets are equal, but for n ≥ 5 the inclusion is strict. That is, being SPN is a sufficient condition for copositivity, but not a necessary one. 

We consider the following question: For which zero-nonzero patterns of symmetric matrices the sufficient condition for copositivity of being SPN is also a necessary condition? The zero-nonzero pattern of a symmetric n × n matrix is described, as usual, by its graph G(A). The vertices of G(A) are {1, . . . , n}, and ij is an edge if and only if aij̸ = 0. We say that a graph G is SPN if every copositive matrix with graph G is SPN, and consider the problem of characterizing all SPN graphs. 

Copositive matrices have been studied since the 1950’s. In recent years there is an increased interest in this class of matrices in the field of mathematical optimization, see surveys [10, 6]. It has been shown that many combinatorial and nonconvex quadratic optimization problems can be formulated as linear problems over the cone COP n. In this formulation, the difficulty of the problem lies entirely in the cone COP n, as all the other constraints are linear. And difficult it is. It has been proved in [16] that checking whether a given matrix is copositive is a co-NP-complete problem. Checking whether a given matrix is SPN, on the other hand, is considered tractable; it can be done by a semidefinite program. 

> §This work was supported by grant no. G-18-304.2/2011 by the German-Israeli Foundation for Scientific Research and Development (GIF). 

> †The Max Stern Yezreel Valley College, Yezreel Valley 19300, Israel. Email: nomi@tx.technion.ac.il 

1

<!-- page 2 -->

The problem of studying SPN graphs is motivated not only by the difficulty of checking copositivity, but also by the related characterization of completely positive graphs. A matrix A is completely positive if A = BB<sup>T</sup> , where B is a nonnegative, not necessarily square, matrix. A matrix A is doubly nonnegative if A is both positive semidefinite and entrywise nonnegative. The set of completely positive n × n matrices is denoted by CP n, and that of doubly nonnegative n × n matrices by DN n. Each of the four sets COP n, SPN n, CP n and DN n is a proper cone in the space Sn of real symmetric n × n matrices. The cones CP n and DN n are the dual cones of COP n and SPN n, respectively, with respect to the inner product ⟨A, B⟩ = trace(AB). For every n we have CP n ⊆DN n, and equality holds only for n ≤ 4. A graph G is said to be completely positive if every doubly nonnegative matrix with graph G is completely positive. Completely positive graphs were fully characterized in a series of papers, see the monograph [3] and the references therein. These are all the graphs that do not contain an odd cycle of length greater or equal 5. Equivalently, these are graphs in which each block either has at most 4 vertices, or is bipartite, or consists of several triangles sharing a common base. We are looking for a similar characterization of SPN graphs. Note that in a doubly nonnegative matrix every entry is either positive or zero, and thus the graph of the matrix captures the sign pattern of its off-diagonal entries completely. In contrast, a copositive matrix may have also negative off-diagonal elements. It therefore makes sense to consider a signed graph to describe the sign pattern of such a matrix. A signed graph is a graph with an additional assignment of plus or minus sign to each edge. With each symmetric matrix A we associate its signed graph G(A), which has the same vertices and edges as G(A), with additional assignment of signs to the edges. An edge in G(A) is positive if aij > 0 and negative if aij < 0. We say that a signed graph G is SPN if every copositive matrix whose signed graph is G is SPN. Characterizing SPN signed graphs seems to be a natural problem, but here we will touch it only insofar as it serves the characterization of SPN graphs. 

In this paper we find some sufficient conditions for a graph to be SPN in terms of its possible blocks, and some necessary conditions in terms of forbidden subgraphs. We also discuss the gap between the necessary and sufficient conditions, and make a couple of conjectures regarding the complete solution. In the process we prove several results that may be of interest in their own right. One outcome is a new proof from general principles for the equality COP n = SPN n, n ≤ 4. 

The paper is organized as follows. In Section 2 we discuss terminology, notations and known results. In Section 3 we prove results that will be needed in the characterization, some are adaptations or generalizations of known results, the other are new. In Section 4 we prove some basic results on SPN graphs. In Section 5 we use graphs and some general results, to present a new proof that COP 4 = SPN 4, and characterize copositive matrices with acyclic graph. In Section 6 we prove that any graph consisting of several triangles with a common base is an SPN graph. In Section 7 we fully characterize the SPN graphs on 5 vertices. In Section 8 we discuss the effect of certain graph transformations on signed graphs on the property of being SPN/non-SPN. In Section 9 we use all the results to give some sufficient conditions for a graph to be SPN, in terms of its possible blocks, and some necessary conditions for a graph to be SPN, in terms of forbidden subgraphs. We conclude with a discussion of the remaining gap between these two sets of conditions, and with some conjectures regarding the complete characterization of SPN graphs. 

2

<!-- page 3 -->

# 2 Preliminaries 

## 2.1 Additional notations and terminology 

We use ≥ to denote entry-wise inequality (between vectors or matrices), and > when in each entry the inequality is strict. Vectors in R<sup>n</sup> are column vectors, R<sup>n</sup> +<sup>istheconeof</sup> nonnegative vectors in R<sup>n</sup> , and R<sup>n</sup> ++<sup>isitsinterior,consistingofpositivevectors.The</sup> norm on R<sup>n</sup> is the Euclidean norm ∥x∥ = √x<sup>T</sup> x. A vector of all ones is denoted by 1, a zero vector by 0. The standard basis vectors in R<sup>n</sup> are denoted by e1, . . . , en. For x ∈ R<sup>n</sup> , supp x = {i ∈{1, . . . , n} | xi̸ = 0}. The maximum of two vectors max(x, y) is computed entrywise, and for x ∈ R<sup>n</sup> , x+ = max(x, 0) and x− = max(−x, 0) (so x = x+ − x−). For x ∈ R<sup>n</sup> and α ⊆{1, . . . , n}, x[α] denotes the vector of length |α| consisting of entries of x indexed by α. 

A matrix of all ones is denoted by J, and Eij ∈Sn is defined by 



The vector of diagonal entries of a square matrix A is denoted by diag A. For A ∈ Sn and α ⊆{1, . . . , n}, A[α] is the principal submatrix whose rows and columns are indexed by α and A(α) is the principal submatrix whose rows and columns are indexed by the complement α<sup>c</sup> = {1, . . . , n} \ α. We abbreviate and write A[1, . . . , m] instead of A[{1, . . . , m}] and A(1, . . . , m) instead of A({1, . . . , m}). A direct sum of matrices is denoted by ⊕. 

The set of nonnegative matrices in Sn is denoted by Nn, and the set of positive semidefinite matrices in Sn is denoted by PSDn. Like COP n, SPN n, CP n and DN n, each of the sets Nn and PSDn is a proper cone in Sn (that is, a closed convex cone, which is pointed and has an nonempty interior). Clearly, PSDn + Nn = SPN n. When discussing the space of symmetric matrices or one of these cones we often omit the order n from the notation. 

In our graph theoretic terminology and notations we mostly follow [9]. For completeness we recall here some terms concerning subgraphs and paths. We consider only simple graphs, i.e., undirected graphs without multiple edges or loops. The vertex set of a graph G is denoted by V (G) and its edge set by E(G). A graph H is a subgraph of G if V (H) ⊆ V (G) and E(H) ⊆ E(G). The subgraph is proper if one of the inclusions is strict. The subgraph H is induced if E(H) consists of all the edges of G which have both ends in V (H). A subgraph H of G is spanning if V (H) = V (G). If e is an edge of a graph G, G − e denotes the subgraph obtained by omitting the edge e. We denote an edge {x, y} by xy. The edges of a path P are emphasized by dashes: P = v0 − v1 −· · · − vk, where v0, . . . , vk are k + 1 distinct vertices. The vertices v0 and vk are the ends of the path P , and v1, . . . , vk−1 are its inner vertices. The length of P is the number of its edges. If v0 = x and vk = y we say that P is an x − y path (P links x and y). The distance in G between vertex x and vertex y is denoted by dG(x, y). It is the length of the shortest x − y path (dG(x, y) = −∞ if there is no x − y path). For a subgraph H of G, an H-path is a path linking two different vertices in H, whose inner vertices are not in H. Paths are independent if they do not have inner vertices in common. We will say that a single path P is independent if no inner vertex of P has a neighbor in V (G) \ V (P ). 

In drawings of signed graphs, dashed line are used to denote negative edges, while solid lines denote positive edges. 

3

<!-- page 4 -->

## 2.2 Background 

We first mention some elementary facts about the classes of matrices in question. Let C denote one of these classes of matrices: real positive semidefinite, symmetric nonnegative, copositive, SPN. If A is in the class C, then every principal submatrix of A is also in C. If A = A1 ⊕ A2 is a real symmetric matrix, then A is in C if and only if A1 and A2 are both in C. Therefore when convenient we may restrict our attention to irreducible symmetric matrices and to connected graphs. The convex cones of matrices in these classes of a given order, and in particular COP and SPN , are closed under permutation similarity (A �→ P<sup>T</sup> AP , where P is a permutation matrix) and under positive diagonal congruence (A �→ DAD, where D is a positive diagonal matrix). Thus we often permute rows and columns of a matrix simultaneously for convenience, or use diagonal scaling to replace a given matrix with a positive diagonal by a matrix with diagonal 1. Let K be one of the cones COP or SPN . If A ≥ B, where B is in K, then A is also in K. Another simple observation is that any SPN matrix A has a decomposition A = P + N , where P ∈PSD, N ∈N , diag P = diag A and diag N = 0. 

The Schur complement is an important tool in identifying positive semidefinite matrices. If 



and M is nonsingular, the Schur complement of M in A is defined by 



When the submatrix M is a singular positive semidefinite matrix, we use the generalized Schur complement defined by 



where M<sup>†</sup> is the Moore-Penrose generalized inverse of M . We refer to [18] for details on the Schur complement, and mention here only one basic result, see [18, Theorem 1.20]. 

Lemma 2.1. Let 



Then A ∈PSD if and only if M ∈PSD, the column space of E is contained in that of M , and A/M ∈PSD. 

Unfortunately, there is no parallel result for identifying copositive matrices (but see Lemmas 3.3 and 3.4 in the next section). 

There are a handful of results about characterizing copositivity. We mention here Kaplan’s copositivity criteria, which reflects the complexity of checking copositivity. 

Lemma 2.2. [13, Theorem 2] A matrix A ∈Sn is copositive if and only if no principal submatrix of A has a positive eigenvector corresponding to a negative eigenvalue. 

We state the next few results for matrices with diagonal equal to 1. For such matrices Hoffman and Pereira proved the following. 

Lemma 2.3. [11, Lemma 3.1] A matrix A ∈S with diag A = 1 is copositive if and only if each principal submatrix of A in which all the off-diagonal entries are less than 1 is copositive. 

4

<!-- page 5 -->

They also gave a full characterization of copositive matrices with entries in {0, 1, −1}. The characterization is stated in terms of the graph G−1(A) of A ∈Sn, defined as follows: its vertices are {1, . . . , n}, and ij is an edge if and only if aij = −1. 

Lemma 2.4. [11, Theorem 3.2] Let A ∈S have diag A = 1, and aij ∈{0, 1, −1} for every i, j. Then A is copositive if and only if the graph G−1(A) is triangle free, and aij = 1 for every i̸ = j such that dG−1(A)(i, j) = 2. 

SPN matrices with diagonal 1 and a connected G−1 graph were fully characterized in [17]. This result is stated next. 

Lemma 2.5. [17, Lemma 3.5] Let A ∈S have diag A = 1 and aij ≥−1 for every i, j, and let G−1(A) be connected. Then A ∈SPN if and only if the following two conditions are satisfied: G−1(A) is bipartite and aij ≥ 1 whenever dG−1(A)(i, j) is even. 

If in the last lemma A ∈COP, then the lower bound on the entries is automatically satisfied by the following basic fact (which follows from the copositivity of the 2 × 2 principal submatrices of A). 

Lemma 2.6. [7, Lemma 2] Let A ∈COP. Then aij ≥−<sup>√</sup> aiiajj for every i̸ = j. In particular, 

- (a) If aii = 0, then aij ≥ 0 for every j̸ = i. 

- (b) If diag A = 1, then aij ≥−1 for every i̸ = j. 

When A ∈S has all off-diagonal entries nonpositive (that is, A is a Z-matrix ), copositivity is easily characterized. The result below was proved by Li and Feng (and appeared previously without proof in [15, Exercise 3.53]). 

Lemma 2.7. [14, Theorem 4] Let A ∈S have all off-diagonal nonpositive. Then A is copositive if and only if A is positive semidefinite. 

Recall that a matrix A is called an M -matrix if A = sI − B for some B ≥ 0 and s ≥ ρ(B), where ρ(B) is the Perron-Frobenius eigenvalue of B. We refer to [2] for details about M -matrices, and recall in the next two lemmas just a few of the results for the symmetric case. (Note that Lemma 2.7 can also be deduced from Kaplan’s copositivity criteria above, and part (b) of the next lemma.) 

Lemma 2.8. Let A ∈S be a Z-matrix. Then 

- (a) A has a nonnegative eigenvector corresponding to its smallest eigenvalue. If A is irreducible, the smallest eigenvalue is simple and there exists a positive eigenvector corresponding to it. 

- (b) A is positive semidefinite if and only if A is an M -matrix. 

Lemma 2.9. If A ∈S is a nonsingular M -matrix, then 

- (a) A<sup>−1</sup> ≥ 0. If A is irreducible, then A<sup>−1</sup> > 0. 

- (b) If B ≥ A is a Z-matrix, then B is a nonsingular M -matrix and A<sup>−1</sup> ≥ B<sup>−1</sup> . 

5

<!-- page 6 -->

Following [8], we say that A ∈COP is irreducible with respect to Eij, or {i, j}irreducibleN� -irreducible, if forif Aeveryis {i, jδ}>-irreducible0 the matrixfor everyA − δEi̸ =ijj.∈COP/ (These. notionsWe sayshouldthat Anot∈COPbe con-is fused with irreducibility of the matrix!) Obviously, to prove that A ∈COP is SPN, it suffices to show that some {i, j}-irreducible B = A − δEij, or an N<sup>�</sup> -irreducible B ≤ A, is SPN. In [8] {i, j}-irreducibility of a copositive matrix was characterized in terms the zeros of the matrix. A vector u ∈ R<sup>n</sup> +<sup>iszeroofA ∈COPnifu̸ = 0anduT Au = 0.Thesetof</sup> all zeros of a copositive matrix A is denoted by 



Note that V<sup>A</sup> is closed under multiplication by a positive scalar. The following basic facts about zeros of a copositive matrix date back to [7, Lemma 7] (part(a)) and [1, page 200](parts (b) and (c)). 

Lemma 2.10. Let A ∈COP and let u ∈V<sup>A</sup> . Then 

- (a) A[supp u] is positive semidefinite. 

- (b) Au ≥ 0. 

- (c) (Au)i = 0 for i ∈ supp u. 

Recall that if P ∈PSD then u ∈V<sup>P</sup> if and only if P u = 0 (i.e., u is an eigenvector of P corresponding to the eigenvalue 0). 

We will use the following characterization of {i, j}-irreducibility by zeros from [8]. The case i = j was proved in [1], and the case i̸ = j in [8]. 

Lemma 2.11. [8, Theorem 2.6] Let A ∈COP n, n ≥ 2, and 1 ≤ i, j ≤ n. Then the following conditions are equivalent: 

- (a) A is {i, j}-irreducible. 

- (b) There exists u ∈V<sup>A</sup> such that ui + uj > 0 and (Au)i = (Au)j = 0. 

# 3 Some basic ideas 

In this section we prove some results that are useful for identifying SPN/copositive matrices and SPN graphs. 

The first lemma is essentially Lemma 4.12 in [8]. That lemma refers to N<sup>�</sup> -irreducibile matrices. Here we do not assume N<sup>�</sup> -irreducibility, and the outcome changes accordingly. We include the proof, since its details are important in later results. 

Lemma 3.1. Let A ∈COP n have a positive semidefinite submatrix of order n − 1. Then A ∈SPN n. 

Proof. Let 



where a ∈ R<sup>n−1</sup> and A0 = A[1, . . . , n−1] is positive semidefinite. Let c ≥ 0 be the minimal value for which the matrix 



6

<!-- page 7 -->

is copositive. Then B is {n, n}-irreducible, and thus there exists a zero u of B such that un = 1. That is u<sup>T</sup> = �x<sup>T</sup> 1�, x ∈ R+<sup>n−1</sup> . Then (Bu)n = 0 and Bu ≥ 0 imply that a<sup>T</sup> x + c = 0 and A0x + a ≥ 0. Thus 



Since u<sup>T</sup> Bu = 0 we have x<sup>T</sup> A0x + 2a<sup>T</sup> x + c = 0, which together with a<sup>T</sup> x = −c implies that x<sup>T</sup> A0x = c. Thus B, and therefore A, is SPN. Note that for every 1 ≤ i ≤ n − 1 such that xi > 0, (Bu)i = 0 by Lemma 2.10(c), so that (−A0x)i = ain. 

Similarly, the next lemma is an adaptation of Corollary 4.14 in [8]. 

Lemma 3.2. Let A ∈COP n, and let u ∈V<sup>A</sup> satisfy | supp u| ≥ n − 2 and |{i | (Au)i = 0}| ≥ n − 1. Then A is SPN. 

Proof. The proof is identical to the proof of that corollary, except that Lemma 3.1 above should be used instead of Lemma 4.12 of [8]. 

Our next lemma uses Schur complements to identify a SPN/copositive matrix. For copositive matrices this result is known [14] (with roots dating back to [4]). It was used in [5] to suggest an algorithm for testing copositivity of a tridiagonal matrix. This algorithm was extended to matrices whose graph is acyclic in [12]. See Lemma 3.4 for the proof. 

Lemma 3.3. Let 



- (a) If a ≥ 0, then A ∈SPN n (A ∈COP n) if and only if B = A(1) ∈SPN n−1 (B = A(1) ∈COP n−1). 

- (b) If a ≤ 0 and c > 0, then A ∈SPN n (A ∈COP n) if and only if and A/A[1] ∈ SPN n−1 (A/A[1] ∈COP n−1). 

Instead of proving Lemma 3.3 (for the SPN case), we prove the following (both for copositive matrices and SPN matrices). 

Lemma 3.4. Let A be in the form 



where M ∈Sr, B ∈Sn−r and E ∈ R<sup>r×(n−r)</sup> . 

- (a) If E ≥ 0 and M is SPN (copositive), then A ∈SPN n (A ∈COP n) if and only if B ∈SPN n−r (B ∈COP n−r). 

- (b) If E ≤ 0 and M is a nonsingular M -matrix, then A ∈SPN n (A ∈COP n) if and only if A/M ∈SPN n−r (A/M ∈COP n−r). 

Proof. (a): One implication is trivial from the fact that a principal submatrix of an SPN (a copositive) matrix is SPN (copositive). The converse follows from the inequality A ≥ M ⊕ B. 

(b): We have:

<!-- page 8 -->

That is, A is a sum of a positive semidefinite matrix and the matrix 0 ⊕ (A/M ). Thus if A/M is SPN (copositive) then A is SPN (copositive). 

It remains to prove that A ∈SPN n (A ∈COP n) implies A/M ∈SPN n−r (A/M ∈ COP n−r). 

In the copositive case: For every x ∈ R<sup>r</sup> +<sup>andy ∈R</sup> +<sup>n−r</sup> , 



In particular, for every y ∈ R+<sup>n−r</sup> , the inequality holds for x = −M<sup>−1</sup> Ey ≥ 0. For such x 

= x<sup>T</sup> M x + 2y<sup>T</sup> E<sup>T</sup> x + y<sup>T</sup> By y<sup>T</sup> E<sup>T</sup> M<sup>−1</sup> Ey − 2y<sup>T</sup> E<sup>T</sup> M<sup>−1</sup> Ey + y<sup>T</sup> By = y<sup>T</sup> (B − E<sup>T</sup> M<sup>−1</sup> E)y. 

Thus, y<sup>T</sup> (B − E<sup>T</sup> M<sup>−1</sup> E)y ≥ 0 for every y ∈ R+<sup>n−r</sup> , i.e., A/M ∈COP n−r. For the SPN case: If A is SPN, there exists a positive semidefinite 



such that A ≥ P and diag P = diag A. In particular, N ≤ M is also an M -matrix, and F ≤ E ≤ 0. Then, (permute the rows and columns so that) N = N1 ⊕ N2, where N1 is the direct sum of all singular irreducible blocks of N and N2 is nonsingular, and 



Let v be a positive eigenvector of N1 corresponding to zero. Then u = (v<sup>T</sup> 0)<sup>T</sup> ∈V<sup>P</sup> , and hence P u = 0, and in particular F1<sup>Tv=0.SinceF</sup> 1<sup>T≤0andv>0,wegetthatF1=0</sup> and 



As M ≥ N is an M -matrix, the corresponding block structure of A is 



Thus E<sup>T</sup> M<sup>−1</sup> E = 0 ⊕ E2<sup>TM</sup> 2<sup>−1E2.SinceN2≤M2arenonsingularM-matrices,wehave</sup> N2<sup>−1</sup> ≥ M2<sup>−1,andtherefore</sup> 



The matrix on the right hand side is a principal submatrix of P/N2, which is positive semidefinite, and therefore A/M is SPN. 

Remark 3.5. If A ∈COP is in the form (2), and M is a singular M -matrix, then an argument similar to the one at the end of the last proof shows that A is reducible: Let 

8

<!-- page 9 -->

M = M1 ⊕ M2, where M1 is a direct sum of all the singular blocks of M , and M2 is nonsingular (though may be empty). Accordingly, 



Let v be a positive eigenvector of M1 corresponding to to the eigenvalue 0. Then u = � v<sup>T</sup> 0 �T ∈V A, and thus Au ≥ 0. Thus E1T<sup>v=0,whichbythenonpositivityofE1</sup> and the positivity of v implies that E1 = 0. Thus in this case, 



Therefore, when A ∈COP n of the form (2) has a connected graph, the nonsingularity assumption required in part (b) of the previous lemma is automatically satisfied. 

The proof of the next lemma uses the fact that the matrix I − xx<sup>T</sup> is positive semidefinite if and only if ||x|| ≤ 1. 

Lemma 3.6. Let v ∈ R<sup>n</sup> . Then the following are equivalent: 

- (a) I − vv<sup>T</sup> ∈COP 





Proof. Let A = I − vv<sup>T</sup> . 

(c)⇒(b): If ||v−|| ≤ 1 and ||v+|| ≤ 1, then the submatrices A[σ−] and A[σ+], where σ− = supp v− and σ+ = supp v+, are both positive semidefinite. We have A ≥ P , where P is a matrix of the same order of A, which is a direct sum of A[σ−], A[σ+] and possibly also a zero matrix. Thus that A ∈SPN . 

(a)⇒(c): If ||v−|| > 1, then the principal submatrix A[σ−] has a negative eigenvalue 1 −||v−||<sup>2</sup> , with a corresponding positive eigenvector v−[σ−]. Similarly, if ||v+|| > 1 then A[σ+] has a negative eigenvalue 1 −||v+||<sup>2</sup> , with a corresponding positive eigenvector v+[σ+]. Thus by Kaplan’s copositivity criteria, in both these cases A is not copositive. 

With each A ∈Sn we associate, in addition to the graph G(A) and the signed graph G(A), two more graphs: the graph G−(A) with vertices {1, . . . , n}, where ij is an edge if and only if aij < 0, and the graph G+(A) with vertices {1, . . . , n}, where ij is an edge if and only if aij > 0. By definition, both G−(A) and G+(A) are spanning subgraphs of G(A), E(G(A)) = E(G−(A)) ∪ E(G+(A)), and the union is edge-disjoint. The next lemma presents the role of G−(A) in determining whether a matrix is SPN/copositive. It is a simple observation, which is quite useful. 

Lemma 3.7. A matrix A ∈S is SPN (copositive) if and only if for every set α, which is the vertex set of a connected component of G−(A), A[α] is SPN (copositive). 

Proof. The ‘only if’ is clear from the fact that every principal submatrix of an SPN (copositive) matrix is SPN (copositive). The reverse implication follows from the inequality A ≥ A[α1] ⊕· · ·⊕ A[αk], where α1, . . . , αk are the vertex sets of the connected components of G−(A). 

9

<!-- page 10 -->

The next two results follow from Lemma 3.7: 

Corollary 3.8. If A ∈COP and G−(A) is a disjoint union of induced subgraphs of G(A), then A ∈SPN . 

Proof. In that case, for every set α, which is the vertex set of a connected component of G−(A), A[α] is a copositive Z-matrix and is therefore positive semidefinite. 

Corollary 3.9. If every proper subgraph of a graph G is SPN, and A ∈COP with G(A) = G is not SPN, then G−(A) is connected. 

We conclude this section with a result on copositive matrices whose graph has a cut vertex. 

Lemma 3.10. Let A ∈COP have graph G, where G = G1 ∪ G2 and G1 ∩ G2 is a single vertex. Then there exist copositive matrices A1 and A2 such that G(A1) = G1, G(A2) = G2 and A = (A1 ⊕ 0) + (0 ⊕ A2). 

Proof. We may assume that V (G1) = {1, . . . , k} and V (G2) = {k, . . . , n}. It suffices to show that if A is {k, k}-irreducible then such A1 and A2 exist. Let 



be {k, k}-irreducible. There exists u ∈ R<sup>n</sup> +<sup>suchthatuT Au=0anduk=1,i.e.,uT=</sup> (v<sup>T</sup> 1 w<sup>T</sup> ) for some v ∈ R+<sup>k−1</sup> and w ∈ R+<sup>n−k</sup> . Let 



where p is such that (v<sup>T</sup> 1)A1 = 0. By the copositivity of A[1, . . . , k] such p exists, 1 � v � and p ≤ a. Let q = a − p and 



Since A = (A1 ⊕ 0) + (0 ⊕ A2), 



and thus also (1 w<sup>T</sup> )A2 

= 0. w � 1 � 

We now show that the matrix A1 is copositive. If x ∈ R<sup>k</sup> +<sup>hastheformxT=(yT0),</sup> then x<sup>T</sup> A1x = y<sup>T</sup> B1y ≥ 0. Otherwise x<sup>T</sup> = (y<sup>T</sup> γ), γ > 0, and we may assume γ = 1. Then for z = (y<sup>T</sup> 1 w<sup>T</sup> )<sup>T</sup> we have 



By the copositivity of A1, p ≥ 0, and thus also 0 ≤ q ≤ a, and by a similar argument A2 is also copositive. 

10

<!-- page 11 -->

# 4 Initial results on SPN graphs 

In this section we present some basic results on SPN graphs. 

Lemma 4.1. A graph G is SPN if and only if every connected component of G is SPN. 

Proof. This follows immediately from the fact that A1 ⊕ A2 is copositive if and only if A1 and A2 are both copositive, and A1 ⊕ A2 is SPN if and only if A1 and A2 are both SPN. 

Lemma 4.2. If G is an SPN graph, then every subgraph of G is an SPN graph. 

Proof. Let H be any subgraph of G. Let A be a copositive matrix with G(A) = H. Without loss of generality we may assume that V (H) = {1, . . . , k} for some k ≤ n, and that the positive diagonal entries of A are equal to 1. If V (G) \ V (H)̸ = ∅, extend A to an n × n matrix A<sup>�</sup> = (�aij) ∈COP n by setting A<sup>�</sup> = A ⊕ I. For every ε > 0 let Aε be defined by 



Then Aε ≥ A<sup>�</sup> is copositive, and G(Aε) = G. Since G is SPN, the matrix Aε is SPN for every ε > 0. That is, for every ε > 0 there exists a positive semidefinite Pε such that Aε ≥ Pε and diag Pε = diag Aε. (Note that whenever a diagonal entry of Aε is zero, the corresponding entry in Pε, and any entry in the row and column which intersect at it, is zero.) The sequence P1/k, k ≥ 1, is bounded (−J ≤ P1/k ≤ J for every k), and thus has a converging subsequence P1/kℓ , which converges to a positive semidefinite P . Since A1/kℓ ≥ P1/kℓ for every ℓ, and limℓ→∞ A1/kℓ = A<sup>�</sup> , we get that A<sup>�</sup> ≥ P . That is, A<sup>�</sup> is SPN, and thus its principal submatrix A is SPN. 

Lemma 4.3. Let G = G1 ∪ G2, where G1 and G2 are SPN graphs and G1 ∩ G2 is a single vertex. Then G is an SPN graph if and only if G1 and G2 are SPN graphs. 

Proof. The ‘only if’ is clear from Lemma 4.2. The reverse follows from Lemma 3.10. 

By induction, we get the following corollary (recall that a block of G is a subgraph that has no cut vertex, and is maximal with respect to this property). 

Corollary 4.4. A graph G is SPN if and only if every block of G is SPN. 

# 5 The case n ≤ 4 and implications 

The proof by Diananda [7] that COP n = SPN n for n ≤ 4 is one of the earliest results in the theory of copositive matrices. Diananda’s original proof was in terms of quadratic forms, and in the case of n = 4 it required discussion of quite a few subcases. In [14] another proof was presented for the case n = 4, this time in terms of matrices, and it required a discussion of eight different subcases according to the signs of the off-diagonal elements. We demonstrate here how using graphs (together with characterization of {i, j}-irreducibility in Lemma 2.11) generates a proof from general principles of Diananda’s result, which is relatively short. 

Theorem 5.1. If A ∈COP n, n ≤ 4, then A ∈SPN n. 

11

<!-- page 12 -->

Proof. For n = 1 the claim is trivial, and it is easy to see from Lemma 2.6 that COP 2 = N2 ∪PSD2 = SPN 2. For n = 3, let A ∈COP 3. By Corollary 3.9, it suffices to consider such A with G−(A) connected. Then G−(A) has a vertex of degree 2, i.e., A has a nonpositive row. The claim then follows from the case n = 2 by Lemma 3.3(b). 

For n = 4: Let A ∈COP 4. It suffices to consider A that is N<sup>�</sup> -irreducible and such that G−(A) is connected. If A has a row in which all the off-diagonal entries are nonpositive (G+(A) has an isolated vertex), then it is SPN by Lemma 3.3(a) and the case n = 3. If G−(A) contains a triangle, then A has a 3 × 3 positive semidefinite submatrix (Lemma 2.7), and is thus itself SPN (Lemma 3.1). 

Now suppose the connected G−(A) is triangle free and G+(A) has no isolated vertex. Then G−(A) is either a path of length 3, or a 4-cycle. In any case, G−(A) contains a path of length 3, say 1 − 2 − 3 − 4, such that a13 > 0 and a34 > 0. That is, we may assume that the sign pattern of A is 



where ∗ denotes an entry which may be either 0, or positive, or negative. As A is {1, 3}irreducible, there exists u ∈V<sup>A</sup> such that u1 + u3 > 0 and (Au)1 = (Au)3 = 0. From u1 + u3 > 0 and (Au)3 = 0 we deduce that u2 + u4 > 0. In particular, (Au)i = 0 for either i = 2 or i = 4. Thus | supp u| ≥ 2 and |{i | (Au)i = 0}| ≥ 3, implying that A is SPN by Lemma 3.2. 

Theorem 5.2. Every graph on at most 4 vertices is an SPN graph. 

Combining Theorem 5.2 with Corollary 4.4 we get the following. 

Corollary 5.3. A graph G in which every block has at most 4 vertices is SPN. 

In particular, any acyclic graph (a forest) is an SPN graph, but more can be said in this case (and used to identify SPN/copositive matrices whose graphs are acyclic). In the next theorem we use the following definition: For A ∈S, N (A) is the symmetric matrix of the same order defined by: 



Note that G(N (A)) = G−(A). 

Theorem 5.4. If G is acyclic, then for a matrix A ∈S with G(A) = G the following are equivalent: 

(a) A ∈COP 

(b) A ∈SPN 

(c) N (A) ∈PSD. 

Proof. Obviously, (b) implies (a) and, since A ≥ N (A), (c) implies (b). Finally, (a)⇒(c) follows from Corollary 3.8, since in the case that G(A) = G is acyclic, G−(A) is a disjoint union of induced subgraphs of G(A). 



12

<!-- page 13 -->

Proof. By Theorem 5.4, the matrix A is SPN if and only if N (A) is positive semidefinite. I −v− But N (A) = is positive semidefinite if and only if I − v−v−<sup>Tispositive</sup> � −v−<sup>T</sup> 1 � semidefinite, i.e., if and only if ||v−|| ≤ 1. 

# 6 Every Tn is SPN 

Let Tn denote the graph on n vertices consisting of n − 2 triangles with a common base. In this section we prove that every Tn is an SPN graph. 



Figure 1 : T5 

In the next three results we consider matrices whose graph is Tn of specific sign patterns. In Lemma 6.1 G−(A) is the star K1,n−1. 

Lemma 6.1. Let 



where u, b ∈ R++<sup>n−2,andr∈R++.ThenA∈SPN n.Moreover,let0≤s≤1besuch</sup> that the matrix As, obtained from A by replacing the n, n entry by s, is {n, n}-irreducible. Then there exists d ≤ b such that 



is positive semidefinite, and 

Proof. By Corollary 5.5 A(n) is positive semidefinite, and thus A ∈SPN by Lemma 3.1. By the proof of the latter, 



I −u where M = and w = ∈V<sup>As</sup> . Since wn = 1 and (Asw)n = 0, −u<sup>T</sup> 1 1 � � � x � the zero pattern of the last row in As implies that wn−1 > 0. Thus (Asw)n−1 = 0, which implies that (−M x)n−1 = −r (see final comment in the proof of Lemma 3.1). Let −M x = . By the same proof, we have x<sup>T</sup> M x = s, thus (3) holds. −r � d � 

13

<!-- page 14 -->

The next lemma considers a matrix A whose graph is Tn for which G−(A) is a double star (two stars whose centers are joined by an edge). 

Lemma 6.2. Let 



where n = k + m + 2, u, b ∈ R<sup>k</sup> ++<sup>,v, c∈R</sup> ++<sup>m,andr>0.IfA[1, . . . , k + 2]∈COPk+2,</sup> A[k + 1, . . . , n] ∈COP m+2 and either ∥u∥ = 1 or ∥v∥ = 1. Then A ∈SPN n. 

Proof. Without loss of generality suppose ∥u∥ = 1. For convenience we denote 



As A is copositive, M and N are positive semidefinite, and M is singular since ∥u∥ = 1. Apply Lemma 6.1 to A1 = A[1, . . . , k + 2] to obtain 



0 u<sup>T</sup> d − r with d ≤ b and s = � d<sup>T</sup> −r � M<sup>†</sup> . Then P1/I = is −r d<sup>T</sup> u − r s − r<sup>2</sup> � d � � � positive semidefinite, implying that u<sup>T</sup> d = r. Thus 



is also positive semidefinite (since P1<sup>′/I=0).Bytheminimalityofs,thisimpliess =r2</sup> and P1<sup>′= P1.</sup> 

Let 0 ≤ t ≤ 1 be minimal such that 



is copositive. Applying Lemma 6.1 to A2 = A[k + 1, . . . , n] we get that 



where e ≤ c. By the proofs of Lemmas 3.1 and 6.1, 



for some x ∈ R<sup>k</sup> +<sup>+1</sup> and y ∈ R<sup>m</sup> +<sup>+1</sup> . In particular, r<sup>2</sup> = s = (−M x)<sup>T</sup> M<sup>†</sup> (−M x) = x<sup>T</sup> M x. 

14

<!-- page 15 -->

We complete the proof by showing that P is positive semidefinite. Since M is positive semidefinite and the column space of F , spanned by M x, is contained in the column space of M , it suffices to prove that P/M = N − F<sup>T</sup> M<sup>†</sup> F is positive semidefinite. 

We have 



since x<sup>T</sup> M x = s = r<sup>2</sup> . But 



and thus the matrix I − (√N y)(√N y)<sup>T</sup> is positive semidefinite, implying that P/M is positive semidefinite. 

In the next corollary we show that the assumption in the previous lemma that ∥u∥ = 1 or ∥v∥ = 1 can be dropped. 

Corollary 6.3. Let 



where u, b ∈ R<sup>k</sup> ++<sup>,v, c∈Rm</sup> ++<sup>,n=k + m + 2,andr>0.IfA[1, . . . , k + 2]∈COPk+2,</sup> A[k + 1, . . . , n] ∈COP m+2, then A ∈SPN n. 

Proof. If ∥u∥ = 1 or ∥v∥ = 1, this is known from Lemma 6.2. So suppose ∥u∥ < 1. Let u0 = �1 −∥u∥<sup>2</sup> , and extend A to A<sup>�</sup> ∈Sn+1 (labeling its rows by 0, 1, . . . , n) as follows. 



Every principal submatrix of A<sup>�</sup> [0, . . . , k + 2] with off-diagonal elements smaller than 1 is either a submatrix of A<sup>�</sup> [0, . . . , k + 1], which is positive semidefinite, or a submatrix of A�[1, . . . , k +2] = A[1, . . . , k +2], which is copositive by the assumptions. Thus A�[0, . . . , k + 2] ∈COP k+3 and A<sup>�</sup> [k + 1, . . . , n] = A[k + 1, . . . , n] ∈COP m+2. The vector has u � u0 � norm 1, and thus by Lemma 6.2 the matrix A<sup>�</sup> is SPN. Hence its principal submatrix A is SPN. 

15

<!-- page 16 -->

Theorem 6.4. For every n ≥ 3 the graph Tn is SPN. 

Proof. Obviously T3 (the triangle) and T4 (the diamond) are SPN. We proceed by induction on n. Suppose n ≥ 5 and A ∈COP n has G(A) = Tn. We may assume that diag A = 1. 

For every vertex i such that the degree of i in G(A) is 2 we have that G(A(i)) = Tn−1 and G(A/A[i]) is a subgraph of Tn−1. Thus if in the signed graph G(A) such i is incident with two positive edges, or with two negative edges, then A is SPN by the induction hypothesis. We therefore consider the case that in the signed graph each vertex of degree 2 is incident with one positive edge and one negative edge. If the base edge is positive, then G−(A) is not connected, and A is SPN by Corollaries 3.8 and 5.5. If the base edge is negative in G(A), then A satisfies the conditions in Corllary 6.3, and is therefore SPN. 

# 7 The case n = 5 

In this section we fully characterize the SPN graphs on 5 vertices. There exist graphs on 5 vertices, which are not SPN graphs. Our first example of a non-SPN graph is the fan graph F5, which consists of a path of length 3 and an additional vertex connected to all four vertices of the path. 

Lemma 7.1. The fan graph F5 is not an SPN graph. 



<!-- Start of picture text -->
3<br>1 5<br>2 4<br>Figure 2 : F5<br><!-- End of picture text -->

Proof. The matrix 



is a {0, ±1}-matrix, G−1(A) is triangle free and aij = 1 whenever dG−1(i, j) = 2. Therefore A is copositive by Lemma 2.4. By Lemma 2.5 it is not SPN, as dG−1(A)(1, 5) = 4 is even, but a15̸ = 1. The graph G(A) is the fan graph F5 shown in Fig. 2. 

The next lemma gives an example of a 2-connected SPN graph on 5 vertices. Let DR5 denote the graph obtained from K4 by replacing one edge by an independent path of length 2. 

16

<!-- page 17 -->

Figure 3: DR5 

Lemma 7.2. The graph DR5 is an SPN graph. 

Proof. Let A ∈COP 5 have G(A) = DR5. By Corollary 3.9 it suffices to consider the case that G−(A) is connected, since every proper subgraph of DR5 is SPN. As every 4 × 4 copositive matrix is SPN, we may assume that A has no row with all off-diagonal entries nonpositive, i.e., G+(A) has no isolated vertices. Combining these assumptions and the fact that there are 7 edges in DR5, we find that there are exactly 4 negative edges and 3 positive edges in G(A). Up to isomorphism, G(A) has to be one of the two signed graphs shown in Fig. 4. In both cases, we label the vertices so that G−(A) consists of the path 1 − 2 − 3 − 4 − 5. 



<!-- Start of picture text -->
3 3<br>5 4<br>2 4 2 5<br>1 1<br>Case 1 Case 2<br><!-- End of picture text -->

Figure 4: signed DR5 

We consider each of these cases: Case 1: In this case, the sign pattern of A is 



Let B = A − δE14 be a {1, 4}-irreducible copositive matrix. If b14 ≤ 0, then the first row of B has all off-diagonal entries nonpositive and B is SPN. Thus we consider the case that b14 > 0, i.e., G(B) = G(A). Then there exists u ∈V<sup>B</sup> such that u1 + u4 > 0 and (Bu)1 = (Bu)4 = 0. From (Bu)1 = 0 and u1 + u4 > 0 we deduce that u2 > 0, and from (Bu)4 = 0 and u1 + u4 > 0 we deduce that u3 > 0. Thus | supp u| ≥ 3 and |{i | (Bu)i = 0}| ≥ 4. By Lemma 3.2, B is SPN and therefore so is A. Case 2: In this case, the sign pattern of A is 



17

<!-- page 18 -->

This time let B = A−δE15 be a {1, 5}-irreducible copositive matrix. It suffices to consider the case that G(B) = G(A). Then there exists u ∈V<sup>B</sup> such that u1 + u5 > 0 and (Bu)1 = (Bu)5 = 0. As above, this implies that u2 > 0 and u4 > 0. Thus (Bu)2 = (Bu)4 = 0, so | supp u| ≥ 3 and |{i | (Bu)i = 0}| ≥ 4. By Lemma 3.2 B is SPN, and therefore so is A. 

We can now characterize the SPN graphs on 5 vertices. In the proof use the following standard notations: Pn denotes a path on n vertices, Kn is the complete graph on n vertices, Km,k denotes the complete bipartite graph with independent sets of vertices of sizes m and k, and mKn are m disjoint copies of Kn. 

Theorem 7.3. A graph on 5 vertices is an SPN graph if and only if it does not contain the fan F5. 

Proof. By Lemma 7.1, F5 is not an SPN graph. This, together with Lemma 4.2, proves the ‘only if’ part. For the ‘if’ part, let G be a graph on 5 vertices that does not have an F5 as a subgraph. The complement of G has at least 3 edges, since otherwise the complement of G would be a subgraph of P4 ∪ K1, which is the complement of F5, and G would contain F5. Thus G has at most 7 edges. Let A ∈COP 5 have G(A) = G. If G−(A) is not connected, A is SPN by Lemma 3.7 and the case n ≤ 4. We therefore consider the case that G−(A) is connected. In particular, G−(A) has at least 4 edges. If G+(A) has at most 2 edges, then at most 4 rows have positive off-diagonal elements. In this case, there is a row i with all off-diagonal entries nonpositive, the matrix A/A[i] ∈COP 4 is SPN by the case n = 4, and thus A is SPN. We assume therefore that G+(A) has at least three edges. Combining all the assumptions on the number of edges in G, G−(A) and G+(A), the proof is reduced to the case that G̸ = F5 has exactly 7 edges. Since the complement of G has 3 edges, and it is not P4 ∪ K1, it has to be either K3 ∪ 2K1, or P2 ∪ P3. In the first case G = T5 and in the second G = DR5, thus in both cases A is SPN. 

# 8 Graph transformations 

In this section we check whether being SPN or being non-SPN is a graph property that is preserved by certain graph transformations. First, consider subdivision. Recall that a graph G<sup>�</sup> is a subdivision of G if it is obtained from G by replacing edges of G by independent paths. Any edge replaced by a path of length at least two is said to be subdivided. We will say the edge is subdivided k times if it is replaced by a path of length k + 1. Any graph G is considered to be its own subdivision (where no edge is actually subdivided). 

It turns out that it is more useful to consider the effect of subdivision on a signed graph. We say that a path is negative (positive) if all its edges are negative (positive). 

Lemma 8.1. Let G be a signed graph, and let G<sup>�</sup> be the signed graph obtained from G by replacing a negative edge by a negative path of length 2. Then G is SPN if and only if G<sup>�</sup> is. 

Proof. Suppose G is not SPN. Let A ∈COP n \ SPN n have signed graph G, and let ij be the negative edge that is being subdivided. For convenience we may assume that i = n − 1 and j = n and that an−1,n = −1. Let A<sup>�</sup> = (A ⊕ 0) + (0 ⊕ E) ∈Sn+1, where E =  11 11 −−11  A) = G<sup>�</sup> , A<sup>�</sup> is copositive as a sum of a copositive matrix −1 −1 1  . Then G( � 

18

<!-- page 19 -->

and a positive semidefinite one. The matrix A<sup>�</sup> has only nonpositive off-diagonal entries in its last row and column, and it is not SPN since A/A[n + 1] = A is not SPN. 

Now suppose G is SPN. Let A ∈COP n have G(A) = G<sup>�</sup> , and let i − k − j be a negative path of length 2 obtained by subdividing the edge ij in G. Then G(A/A[k]) = G, thus A/A[k] is SPN, and by Lemma 3.3 so is A. 

By repeated use of the lemma we get the following corollary. 

Corollary 8.2. Let G be a signed graph. Then any signed graph obtained from G by replacing a negative edge by an negative independent path is SPN if and only if G is SPN. 

In the non-signed case, subdivision of an SPN graph can yield a non-SPN graph, unless the subdivided edge lies on an independent path P of length at least 3. 

Lemma 8.3. Let a graph G contain an independent path P of length ℓ ≥ 3. Then the graph G<sup>�</sup> obtained from G by subdividing one of the edges of P is an SPN graph if and only if G is an SPN graph. 

Proof. Let P<sup>�</sup> be the path in G<sup>�</sup> obtained from subdividing an edge of P . Note that for any edge e of the path P<sup>�</sup> , G<sup>�</sup> − e is SPN if and only if G is, by Corollary 4.4 (and the fact that any single-edge block is SPN). 

Suppose first that G is an SPN graph, and let A ∈COP have graph G<sup>�</sup> . For any internal vertex i of P<sup>�</sup> , G(A(i)) is SPN, and G(A/A[i]) = G is also SPN. Thus if both edges incident with such i in G(A) are positive or both are negative, then A ∈SPN . Otherwise, the edges of P<sup>�</sup> have alternating signs in G<sup>�</sup> (A), and since there are at least three inner vertices, there exists a negative edge e on the signed path between two positive edges. In that case, G−(A) is not connected. The subgraphs of G<sup>�</sup> induced by the vertex sets of the connected components of G−(A) are all either single edges or subgraphs G<sup>�</sup> − e, so they are all SPN. By Lemma 3.7, A is SPN. 

If G is not SPN, there is a sign assignment to its edges that yields a non-SPN signed graph G. If one of the edges of P is negative in G, it can be subdivided to obtain a non-SPN graph whose underlying graph is G<sup>�</sup> . If P is a positive path in G, then the signed graph G<sup>′</sup> obtained from G by omitting the edges of P is not SPN by Lemma 3.4. By the same lemma, the signed graph G obtained by adding to G<sup>′</sup> the path P<sup>�</sup> with all positive edges is also not SPN, and therefore its underlying graph G<sup>�</sup> is not SPN. 

Next we consider another transformation on signed graphs. A paw graph has two blocks, a triangle and an edge. We call the following transformation on signed graph a Λ-paw transformation on x − y − z: If x − y − z is a negative path in G, where the end vertices x and z may or may not be adjacent (by an edge of any sign), erase the negative path x − y − z, add a new vertex w to G, connected to each of x, y and z by a negative edge, and add (or replace the existing edge by) a positive edge xz. Fig. 5 describes this transformation (with a dashed line denoting a negative edge, a solid line a positive edge, and a double dotted line denoting a possible, but not mandatory, edge of either sign). 



<!-- Start of picture text -->
y y<br>w<br>x z x z<br><!-- End of picture text -->

Figure 5: Λ-paw transformation 

19

<!-- page 20 -->

Lemma 8.4. Let G be a non-SPN signed graph, and let x − y − z be a negative path in G. Then the graph G<sup>�</sup> obtained by a Λ-paw operation on x − y − z is a non-SPN signed graph. 

Proof. Let A ∈COP n\SPN n be a matrix with signed graph G, and suppose that x = n−2, y = n − 1 and z = n. Let an−2,n−1 = −a and an−1,n = −b, where a, b > 0. Choose c > 0 such that an−2,n + c > 0. Let 



The matrix E is a rank 1 positive semidefinite matrix. Then A<sup>�</sup> = (A ⊕ 0)+(0 ⊕ E) ∈Sn+1 is copositive, has signed graph G<sup>�</sup> , and all the off-diagonal entries in its (n + 1)-th row and column are nonpositive. Since A/<sup>�</sup> A<sup>�</sup> [n + 1] = A is not SPN, A<sup>�</sup> is also non-SPN. 

# 9 Characterizing SPN graphs 

In this section we combine the results to present some sufficient conditions and some necessary conditions for a graph to be SPN. By Corollary 4.4, it suffices to consider the possible blocks of an SPN graph. Thus we consider below some 2-connected graphs (graphs with at least 3 vertices, and no cut vertex). 

Theorem 9.1. For every n ≥ 3 the cycle Cn on n vertices is an SPN graph. 

Proof. A cycle on 3 or 4 vertices is SPN by Theorem 5.1. The graph C4 contains an independent path of length 3, and Cn is obtained from C4 by subdividing one of these path’s edges (n − 4 times), and is therefore SPN by Lemma 8.3. 

Theorem 9.2. Any graph which is a subdivision of the diamond graph T4 (by replacing none, any, some, or all the diamond edges by independent paths) is SPN. 

Proof. Let G be a graph on n vertices, which is a subdivision of the diamond. It consists of three independent paths, has two vertices of degree 3, n − 2 vertices of degree 2 and n + 1 edges. Such G is 2-connected, and each of its proper subgraphs is SPN by Corollary 4.4, Theorem 9.1 and Theorem 5.1. Thus, it suffices to show that any A ∈COP n with G(A) = G and a connected G−(A) is SPN. If G−(A) is connected, it has at least n − 1 edges, and thus G+(A) has at most 2 edges, which means that A has positive off-diagonal elements in at most four rows. Thus if α is the set of indices of rows of A with all offdiagonal elements nonpositive, then |α| ≥ n − 4. The matrix A[α] is an M -matrix, and by Lemma 3.4 (and Remark 3.5 following it) A is SPN, since A/A[α] is SPN, as a copositive matrix of order at most 4. 

For n ≥ 5 we do not know whether a subdivision of Tn is SPN, except for the following case. 

Theorem 9.3. For every n, the complete bipartite graph K2,n is SPN. 

Proof. By induction on n. For n ≤ 2 this holds by Theorem 5.1. Suppose K2,n−1 is SPN, n ≥ 3. Then every proper subgraph of K2,n is SPN by the induction hypothesis, Lemma 4.2 and Corollary 4.4. Thus we only need to consider the case that A ∈COP has a 

20

<!-- page 21 -->

connected G−(A). In this case, there exists a vertex i of degree 2 in G(A), which is incident with two negative edges. By Lemma 3.3 A/A[i] is copositive and since G(A/A[i]) = Tn+1 it is SPN. Thus A is SPN. 

We will see later that not every bipartite graph is SPN. Next we present some non-SPN 2-connected graphs. 

Theorem 9.4. Any subdivision of F5, obtained by replacing none, any, some, or all of the edges in F5 by independent paths is not SPN. 

Proof. By the proof of Lemma 7.1, the signed F5 shown on the left in Fig. 6 is not SPN, and therefore the subgraph obtained from it by Λ-paw transformation on 1 − 2 − 3 (shown in Fig. 6 on the right) is also non-SPN. 



<!-- Start of picture text -->
3 3<br>Λ-paw transformation<br>on 1 − 2 − 3<br>1 5 1 5<br>2 4 6 4<br>2<br><!-- End of picture text -->

Figure 6: a Λ-paw transformation on a signed F5 

Let a graph G be a subdivision of F5. Then there is a sign assignment to G’s edges that yields a signed graph, which is obtained from of one of the two graphs shown in Fig. 6 by subdividing a negative edge. Since both signed graphs on Fig. 6 are non-SPN, the graph G is non-SPN. 

Next we present another family of non-SPN graphs. Let CD6 be the graph shown in Fig. 7. 



<!-- Start of picture text -->
2 5<br>1 6<br>3 4<br>Figure 7: CD6<br><!-- End of picture text -->

Theorem 9.5. Any subdivision of CD6, obtained by replacing none, any, some, or all of the edges in CD6 by independent paths, is not SPN. 

Proof. We first show that CD6 itself is not SPN. Let t = 





21

<!-- page 22 -->

The matrix A(5) is copositive, since it is the positive semidefinite matrix A[1, 2, 3, 4] bordered by nonnegative column and row. Similarly, A(2) is copositive. Every principal submatrix of A whose entries are less than 1 is a principal submatrix of one of these 5 × 5 matrices, and is therefore copositive. By Lemma 2.3, A is copositive. 

We now show that A is not SPN. Each of the submatrices A[i, i +1, i +2], i = 1, . . . , 4, is an N<sup>�</sup> -irreducible positive semidefinite matrix. Thus if A ≥ P , where P is positive semidefinite and diag A = diag P , then 



Since (1, 1, 0, 0, 0)<sup>T</sup> ∈V<sup>P</sup> and P is positive semidefinite, we have that p1j = −p2j (and pj1 = −pj2) for every j = 2, . . . , 6. Similarly, since (0, 0, 0, 1, 1)<sup>T</sup> ∈V<sup>P</sup> and P is positive semidefinite, pi6 = −pi5 (and p6i = −p5i) for every i = 2, . . . , 6. We also have (0, t, 1, t, 0, 0)<sup>T</sup> ∈V<sup>P</sup> , which implies that p52 ·t+0·1+(−t)·t = 0, that is, p25 = p52 = t > 0. By the equalities above, p15 = p26 = −t and then p16 = t. This contradicts the assumption that A ≥ P . Hence A is not SPN. 

In Fig. 8 the non-SPN signed graph of the above matrix is shown on the left. On the right is the graph obtained from this graph by Λ-paw transformation on 4 − 5 − 6, which is also non-SPN by Lemma 8.4. 



<!-- Start of picture text -->
3 3<br>4 Λ-paw transformation 4<br>on 4 − 5 − 6<br>1 6 1 6<br>2 5 2 5 7<br><!-- End of picture text -->

Figure 8: a Λ-paw transformation on a signed CD6 

If G is a subdivision of CD6, signs can be assigned to its edges so that the resulting signed graph G is obtained from one of the signed graphs shown in Fig. 8 by replacing negative edges by negative paths. Hence such G is not SPN. 

Next we consider subdivisions of the complete graph on 4 vertices, K4. We have already shown that subdividing once an edge of the SPN graph K4 yields the SPN graph DR5. In the next lemmas we consider further subdivisions of DR5. Denote by DRn the graph on n ≥ 4 vertices obtained from K4 by replacing one edge of K4 by an independent path of length n − 3. 

Theorem 9.6. For every n ≥ 5, the graph DRn is an SPN graph. 

Proof. For n = 5 this is Lemma 7.2. We prove the result for n = 6, and the general case then follows by Lemma 8.3. 

Let A ∈COP 6 have G(A) = DR6 (shown on the left in Fig. 9). Every proper subgraph of DR6 is SPN, since either it is a subdivision of the diamond T4, or each of its blocks is a subgraph of the diamond. Thus it suffices to consider the case that G−(A) is connected. If in the i-th row of A all the off-diagonal entries are nonpositive, then A/A[i] is SPN, 

22

<!-- page 23 -->

as in this case G(A/A[i]) is either a subgraph of DR5 or a subgraph of a subdivision of the diamond. Thus A/A[i] is SPN in this case, and A itself is SPN. So suppose in each row of A there is a positive off-diagonal element (G+(A) has no isolated vertices). Up to isomorphism, we may assume that G(A) is as shown on the right in Fig. 9. 



DR6 



<!-- Start of picture text -->
3<br>4<br>2 5<br>1 6<br><!-- End of picture text -->

a signed DR6 

Figure 9: DR6 and a signed DR6 

Then A has the following sign pattern: 



If the matrix B obtained from A by replacing entry 1, 6 by 0 is copositive, then B is SPN (since very proper subgraph of DR6 is SPN) and thus A is also SPN. Otherwise, we may assume that A is {1, 6}-irreducible. Then there exists u ∈V<sup>A</sup> such that u1 + u6 > 0 and (Au)1 = (Au)6 = 0. From (Au)1 = 0 and u1 +u6 > 0 we deduce that u2 > 0, and therefore (Au)2 = 0. Also, if v = � u1 u2 �T , then (A[1, 2]v)1 ≤ 0. Since A[1, 2] is positive definite (as a principal submatrix of the irreducible M -matrix A[1, 2, 3]), v<sup>T</sup> A[1, 2]v > 0, and thus (A[1, 2]v)2 > 0. Combined with (Au)2 = 0 this implies that u3 > 0. By the same argument we get from u1 + u6 > 0 and (Au)6 = 0 that u5 > 0 and u4 > 0. That is, | supp u| ≥ 5 (and Au = 0). Thus A ∈SPN 6 by Lemma 3.1. 

On the other hand, subdividing two different edges of K4, whether adjacent of not, yields a non-SPN graph. 

Lemma 9.7. Let G be a subdivision of K4, obtained by subdividing two edges, once each. Then G is not SPN. 

Proof. There are two possible cases: either the two subdivided edges are not adjacent (Case 1), or they are adjacent (Case 2). 





Case 1 

Case 2 

Figure 10: Two subdivisions of K4 

23

<!-- page 24 -->

√2 Case 1: Let t = 2<sup>,and</sup> 



The matrix A is copositive, since every principal submatrix in which the off-diagonal entries are less than 1 is copositive (actually, positive semidefinite). For every i = 1, . . . , 4 the submatrix A[i, i + 1, i + 2] is an N<sup>�</sup> -irreducible (positive semidefinite) matrix. Thus if A ≥ P , P positive semidefinite and diag P = diag A, then 



Then u = (t, 1, t, 0, 0)<sup>T</sup> ∈V<sup>P</sup> implies P u = 0. Thus p41 = p14 = t. Similarly, from v = (0, t, 1, t, 0)<sup>T</sup> ∈V<sup>P</sup> and w = (0, 0, t, 1, t)<sup>T</sup> ∈V<sup>P</sup> we deduce that p52 = p25 = t and p63 = p36 = t. But then P u = 0 and P v = 0 imply that p51 = p15 = −1, and p62 = p26 = −1. Finally, P w = 0 implies now that p61 = p16 = t<sup>2</sup> > 0, contradicting the assumption that A ≥ P . Thus A is not SPN. 

Case 2: A signed subdivision of K4 in which two adjacent vertices were subdivided (once each) can be obtained from a signed F5 by a Λ-paw transformation. This is shown in Fig. 11. 



<!-- Start of picture text -->
3 3<br>Λ-paw transformation<br>on 2 − 3 − 4<br>1 5 1 5<br>6<br>2 4 2 4<br><!-- End of picture text -->

Figure 11: Another Λ-paw transformation on F5 

This signed F5 is non-SPN by the proof of Lemma 7.1. Thus the graph obtained by subdividing two adjacent edges of K4, once each, is not SPN. 

Theorem 9.8. Any graph obtained by subdividing at least two edges and at most five edges of K4, each of them at least once, is not SPN. 

Proof. For each such graph, signs can be assigned to the edges, to obtain a signed graph which is a subdivision of one of the two K4 subdivisions considered in Lemma 9.7. Thus every such graph is non-SPN. (In fact, the signed graph is either the graph shown on the left in Fig. 12, or it is a subdivision of the graph shown on the in that figure.) 

24

<!-- page 25 -->

Figure 12: Non-SPN subdivisions of a signed K4 

Note that the graph shown on the left in Fig. 12 is an example of a non-SPN bipartite graph: it is K3,3 − e (where e is any edge of K3,3). Every proper subgraph of K3,3 − e is SPN and every bipartite graph with one independent set of size 2 is SPN, so in that sense K3,3 − e is the smallest non-SPN bipartite graph. 

From the above results, we get sufficient conditions for a graph to be SPN, in terms of its possible blocks. 

Theorem 9.9. Let G be a graph, in which each block is one of the following: 

- (a) an edge, 

- (b) a cycle, 

- (c) a Tn, 

- (d) a K2,n, 

- (e) a subdivision of the diamond T4, 

- (f) a subdivision of K4, where at most one edge was subdivided. 

Then G is SPN. 

Note that the graphs in (c), (d), (e) are all Tn subdivisions for some n ≥ 4, and a cycle can be viewed as a subdivision of T3. Also, the graphs described in (f) are either a DRn or a K4 (which can be viewed as DR4). 

We also get some necessary conditions for a graph to be SPN, in terms of forbidden subgraphs. 

Theorem 9.10. Let G be an SPN graph. Then G does not contain the following subgraphs: 

- (1) a subdivision of the fan F5, 

- (2) a subdivision of CD6, 

- (3) a subdivision of K4, where at least two edges and at most five edges were subdivided, each at least once. 

Remark 9.11. Theorems 9.9 and 9.10 do not give a full characterization of SPN graphs. So what is the next step? 

If G is 2-connected and H0 is a 2-connected subgraph of G, then G can be generated from H0 by successively adding an H-paths to graphs H already constructed (proof similar to that of [9, Proposition 3.1.2]). Suppose G is a 2-connected graph, which does not contain 

25

<!-- page 26 -->

a subdivision of F5 or a subdivision of CD6. Let k be maximal such that G contains a subdivision of Tk. (Recall that T3 is the triangle, and T4 is the diamond.) 

If k = 3, G contains a cycle H0, and since it does not contain a subdivision of T4, it contains no H0-path, so G = H0 is a cycle. 

If k ≥ 5, G contains a subdivision H0 of Tk. There is no H0-path in G whose ends are the base vertices of H0, by the maximality of k, and there is no H0-path in G both of whose ends lie on the same independent path in H0, since G does not contain a subdivision of F5 or of CD6. There is no H0-path in G one of whose ends lie on one independent path in H0, and the other on another, since G does not contain a subdivision of F5. So also in this case G = H0 is a subdivision of Tk, k ≥ 5. 

If k = 4, G contains a subdivision H0 of the diamond T4. That is, H0 consists of 3 independent paths sharing the same end vertices x and y. If G̸ = H0, then it contains an H0-path. The ends of this path cannot both be x and y, by the maximality of k. The ends of the path cannot both lie on one of the three xy-paths in H0, since G does not contain a subdivision of F5 or of a CD6. Thus one end of the path is an inner vertex of one xy-path, and the other is an inner vertex of another such path. That is, G contains a subdivision H of K4. If G̸ = H, then there is an additional H-path. Similar to the previous argument, the end vertices of this H-path should be inner vertices in two independent paths in H that do not share end vertices. 

Therefore, if a graph G contains no subdivision of F5, no subdivision of CD6, and no subdivision of K4 where at least two edges have been subdivided, then G is either an edge, or a subdivision of Tk, k ≥ 3, or a DRk, k ≥ 4. To complete the characterization of SPN graphs, one first has to check whether (or which) subdivisions of Tn, n ≥ 5, are SPN, and whether (or which) subdivisions of K4, in which all six edges where subdivided, are SPN. If some of the latter turn out to be SPN, more graphs need to be checked. 

In view of the last remark, we make the following conjecture. 

Conjecture 9.12. Every subdivision of Tn is SPN. 

As for the remaining subdivisions of K4: Let G be the subdivision of K4 where each of the six edges is subdivided once. We do not know if G is SPN. By subdividing negative edges in the corresponding non-SPN signed graph it can be seen that if this G is not SPN, then any further subdivision of edges of G yields a non-SPN graph. However, if this G is SPN, then its subdivisions may or may not be SPN. Our next conjecture is the following. 

Conjecture 9.13. Every subdivision of K4 in which all six edges were subdivided, each at least once, is SPN. 

If Conjecture 9.13 is true, there are more graphs that may be SPN. Taking a step further, our final conjecture is the following. 

Conjecture 9.14. The list of graphs in Theorem 9.10 is a complete list of forbidden subgraphs for the property of being SPN. 

# References 

- [1] L. D. Baumert. Extreme copositive quadratic forms. Pacific Journal of Mathematics, 19:197–204, 1966. 

- [2] A. Berman and R. J. Plemmons. Nonnegative matrices in the mathematical sciences, volume 9 of Classics in Applied Mathematics. Society for Industrial and Applied Mathematics (SIAM), Philadelphia, PA, 1994. Revised reprint of the 1979 original. 

26

<!-- page 27 -->

- [3] A. Berman and N. Shaked-Monderer. Completely positive matrices. World Scientific Publishing Co., Inc., River Edge, NJ, 2003. 

- [4] I. M. Bomze. Remarks on the recursive structure of copositivity. Journal of Information & Optimization Sciences, 8(3):243–260, 1987. 

- [5] I. M. Bomze. Linear-time copositivity detection for tridiagonal matrices and extension to block-tridiagonality. SIAM Journal on Matrix Analysis and Applications, 21(3):840–848, 2000. 

- [6] I. M. Bomze. Copositive optimization—recent developments and applications. European Journal of Operational Research, 216(3):509–520, 2012. 

- [7] P. H. Diananda. On non-negative forms in real variables some or all of which are non-negative. Proceedings of the Cambridge Philosophical Society, 58:17–25, 1962. 

- [8] P. J. C. Dickinson, M. D¨ur, L. Gijben, and R. Hildebrand. Irreducible elements of the copositive cone. Linear Algebra and its Applications, 439(6):1605–1626, 2013. 

- [9] R. Diestel. Graph theory, volume 173 of Graduate Texts in Mathematics. SpringerVerlag, Heidelberg, fourth edition, 2010. 

- [10] M. D¨ur. Copositive programming – a survey. In M. Diehl, F. Glineur, E. Jarlebring, and W. Michiels, editors, Recent Advances in Optimization and its Applications in Engineering, pages 3–20. Springer-Verlag, Berlin Heidelberg, 2010. 

- [11] A. J. Hoffman and F. Pereira. On copositive matrices with −1,0,1 entries. Journal of Combinatorial Theory. Series A, 14:302–309, 1973. 

- [12] K. D. Ikramov. A linear-time algorithm for verifying the copositivity of an acyclic matrix. Computational Mathematics and Mathematical Physics, 42(12):1701–1703, 2002. 

- [13] W. Kaplan. A test for copositive matrices. Linear Algebra and its Applications, 313(1-3):203–206, 2000. 

- [14] P. Li and Y.-Y. Feng. Criteria for copositive matrices of order four. Linear Algebra and its Applications, 194:109 – 124, 1993. 

- [15] K. G. Murty. Linear complementarity, linear and nonlinear programming, volume 3 of Sigma Series in Applied Mathematics. Heldermann Verlag, Berlin, 1988. 

- [16] K. G. Murty and S. N. Kabadi. Some NP-complete problems in quadratic and nonlinear programming. Mathematical Programming, 39(2):117–129, 1987. 

- [17] N. Shaked-Monderer, A. Berman, M. D¨ur, and M. R. Kannan. SPN completable graphs. Linear Algebra and its Applications, 498:58–73, 2016. 

- [18] F. Zhang, editor. The Schur complement and its applications. Springer-Verlag, New York, 2005. 

27
