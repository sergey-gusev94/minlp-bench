<!-- page 1 -->

## Algorithms and Combinatorics 2 

**_Editorial Board_ R.L. Graham, Murray Hill B. Korte, Bonn L. Lovasz, Budapest**

<!-- page 2 -->



<!-- page 3 -->

Martin Grötschel Laszlo Lovasz Alexander Schrijver 

# Geometric Algorithms and Combinatorial Optimization 

Springer-Verlag Berlin Heidelberg NewYork London Paris Tokyo

<!-- page 4 -->

**Martin Grötschel Institute of Mathematics University of Augsburg Memminger StraBe 6 D-8900 Augsburg Fed. Rep. of Germany** 

**Laszlo Lovasz Department of Computer Science Eötvös Lorand University Budapest Muzeum krt. 6-8 Hungary H-1088** 

**Alexander Schrijver Department of Econometrics Tilburg University P.O. Box 90153 NL-5000 LE Tilburg The Netherlands** 

**1980 Mathematics Subject Classification (1985 Revision): primary 05-02, 11Hxx, 52-02, 90Cxx; secondary 05Cxx, 11H06, 11H55, 11J13, 52A43, 68Q25, 90C05, 90C10, 90C25, 90C27** 

**ISBN 3-540-13624-X Springer-Verlag Berlin Heidelberg New York ISBN 0-387-13624-X Springer-Verlag New York Berlin Heidelberg** 

**With 23 Figures** 

**Library of Congress Cataloging-in-Publication Data Grötschel, Martin. Geometric algorithms and combinatorial optimization. (Algorithms and combinatorics; 2) Bibliography: p. Includes indexes.** 

**1. Combinatorial geometry. 2. Geometry of numbers. 3. Mathematical optimization. 4. Programming (Mathematics) I. Lovasz, Laszlo, 1948-. II. Schrijver, A. HI. Title. IV. Series. QA167.G76 1988 511´.6 87-36923 ISBN 0-387-13624-X (U.S.)** 

**This work is subject to copyright. All rights are reserved, whether the whole or part of the material is concerned, specifically the rights of translation, reprinting, reuse of illustrations, recitation, broadcasting, reproduction on microfilms or in other ways, and storage in data banks. Duplication of this publication or parts thereof is only permitted under the provisions of the German Copyright Law of September 9, 1965, in its version of June 24, 1985, and a copyright fee must always be paid. Violations fall under the prosecution act of the German Copyright Law.** 

**© Springer-Verlag Berlin Heidelberg 1988 Printed in Germany** 

**Media conversion, printing and binding: Universitdtsdruckerei H. Sturtz AG, Würzburg 2141/3140-543210**

<!-- page 5 -->

### **Preface** 

Historically, there is a close connection between geometry and optimization. This is illustrated by methods like the gradient method and the simplex method, which are associated with clear geometric pictures. In combinatorial optimization, however, many of the strongest and most frequently used algorithms are based on the discrete structure of the problems: the greedy algorithm, shortest path and alternating path methods, branch-and-bound, etc. In the last several years geometric methods, in particular polyhedral combinatorics, have played a more and more profound role in combinatorial optimization as well. 

Our book discusses two recent geometric algorithms that have turned out to have particularly interesting consequences in combinatorial optimization, at least from a theoretical point of view. These algorithms are able to utilize the rich body of results in polyhedral combinatorics. 

The first of these algorithms is the **ellipsoid method,** developed for nonlinear programming by N. Z. Shor, D. B. Yudin, and A. S. Nemirovskii. It was a great surprise when L. G. Khachiyan showed that this method can be adapted to solve linear programs in polynomial time, thus solving an important open theoretical problem. While the ellipsoid method has not proved to be competitive with the simplex method in practice, it does have some features which make it particularly suited for the purposes of combinatorial optimization. 

The second algorithm we discuss finds its roots in the classical "geometry of numbers", developed by Minkowski. This method has had traditionally deep applications in number theory, in particular in diophantine approximation. Methods from the geometry of numbers were introduced in integer programming by H. W. Lenstra. An important element of his technique, called **basis reduction,** goes in fact back to Hermite. An efficient version of basis reduction yields a polynomial time algorithm useful not only in combinatorial optimization, but also in fields like number theory, algebra, and cryptography. 

A combination of these two methods results in a powerful tool for combi­ natorial optimization. It yields a theoretical framework in which the polynomial time solvability of a large number of combinatorial optimization problems can be shown quite easily. It establishes the algorithmic equivalence of problems which are "dual" in various senses. 

Being this general, this method cannot be expected to give running times comparable with special-purpose algorithms. Our policy in this book is, therefore, not to attempt to obtain the best possible running times; rather, it is to derive just the polynomial time solvability of the problems as quickly and painlessly as

<!-- page 6 -->

**possible. Thus, our results are best conceived as "almost pure" existence results for polynomial time algorithms for certain problems and classes of problems.** 

**Nevertheless, we could not get around quite a number of tedious technical details. We did try to outline the essential ideas in certain sections, which should give an outline of the underlying geometric and combinatorial ideas. Those sections which contain the technical details are marked by an asterisk in the list of contents. We therefore recommend, for a first reading, to skip these sections.** 

**The central result proved and applied in this book is, roughly, the following. If** **_K_ is a convex set, and if we can decide in polynomial time whether a given vector belongs to** **_K,_ then we can optimize any linear objective function over** **_K_ in polynomial time. This assertion is, however, not valid without a number of conditions and restrictions, and even to state these we have to go through many technical details. The most important of these is that the optimization can be carried out in an approximate sense only (as small compensation, we only need to test for membership in** **_K_ in an approximate sense).** 

**Due to the rather wide spread of topics and methods treated in this book, it seems worth while to outline its structure here.** 

**Chapters 0 and 1 contain mathematical preliminaries. Of these, Chapter 1 discusses some non-standard material on the complexity of problems, efficiency of algorithms and the notion of oracles.** 

**The main result, and its many versions and ramifications, are obtained by the ellipsoid method. Chapter 2 develops the framework necessary for the formulation of algorithmic problems on convex sets and the design of algorithms to solve these. A list of the main problems introduced in Chapter 2 can be found on the inner side of the back cover. Chapter 3 contains the description of (two versions of) the ellipsoid method. The statement of what exactly is achieved by this method is rather complicated, and the applications and specializations collected in Chapter 4 are, perhaps, more interesting. These range from the main result mentioned above to results about computing the diameter, width, volume, and other geometric parameters of convex sets. All these algorithms provide, however, only approximations.** 

**Polyhedra encountered in combinatorial optimization have, typically, vertices with small integral entries and facets with small integral coefficients. For such polyhedra, the optimization problem (and many other algorithmic problems) can be solved in the exact sense, by rounding an approximate solution appropriately. While for many applications a standard rounding to some number of digits is sufficient, to obtain results in full generality we will have to use the sophisticated rounding technique of diophantine approximation. The basis reduction algorithm for lattices, which is the main ingredient of this technique, is treated in Chapter 5, along with several applications. Chapter 6 contains the main applications of diophantine approximation techniques. Besides strong versions of the main result, somewhat different combinations of the ellipsoid method with basis reduction give the strongly polynomial time solvability of several combinatorial optimization problems, and the polynomial time solvability of integer linear programming in fixed dimension, remarkable results of E. Tardos and H. W. Lenstra, respectively.**

<!-- page 7 -->

Chapters 7 to 10 contain the applications of the results obtained in the previous chapters to combinatorial optimization. Chapter 7 is an easy-to-read introduction to these applications. In Chapter 8 we give an in-depth survey of combinatorial optimization problems solvable in polynomial time with the meth­ ods of Chapter 6. Chapters 9 and 10 treat two specific areas where the ellipsoid method has resolved important algorithmic questions that so far have resisted direct combinatorial approaches: perfect graphs and submodular functions. 

We are grateful to several colleagues for many discussions on the topic and text of this book, in particular to Bob Bixby, Andras Frank, Michael Jünger, Gerhard Reinelt, Eva Tardos, Klaus Truemper, Yoshiko Wakabayashi, and Zaw Win. We mention at this point that the technique of applying the ellipsoid method to combinatorial optimization problems was also discovered by R. M. Karp, C. H. Papadimitriou, M. W. Padberg, and M. R. Rao. 

We have worked on this book over a long period at various institutions. We acknowledge, in particular, the support of the joint research project of the German Research Association (DFG) and the Hungarian Academy of Sciences (MTA), the Universities of Amsterdam, Augsburg, Bonn, Szeged, and Tilburg, Cornell University (Ithaca), Eötvös Lorand University (Budapest), and the Mathematical Centre (Amsterdam). 

Our special thanks are due to Frau Theodora Konnerth for the efficient and careful typing and patient retyping of the text in TEX. 

**March 1987** 

**_Martin Grötschel Laszlo Lovasz Alexander Schrijver_**

<!-- page 8 -->



<!-- page 9 -->

### **Table of Contents** 

|**Chapte**|**r 0.**<br>**Mathematical Preliminaries**|1|
|---|---|---|
|0.1|Linear Algebra and Linear Programming|1|
||Basic Notation|1|
||Hulls,Independence, Dimension|3|
||Eigenvalues, Positive Definite Matrices|4|
||Vector Norms, Balls|5|
||Matrix Norms|7|
||Some Inequalities|8|
||Polyhedra, Inequality Systems|9|
||Linear (Diophantine) Equations and Inequalities|11|
||Linear Programming and Duality|14|
|0.2|Graph Theory|16|
||Graphs|17|
||Digraphs|18|
||Walks, Paths, Circuits, Trees|19|
|**Chapte**|**r 1. Complexity, Oracles, and Numerical Computation**. . . .|21|
|1.1|Complexity Theory:_&_and_Jf&_|21|
||Problems|21|
||Algorithms and Turing Machines|22|
||Encoding|23|
||Time and Space Complexity|23|
||Decision Problems: The Classes^ and_JT»_|24|
|1.2|Oracles|26|
||The Running Time of Oracle Algorithms|26|
||Transformation and Reduction|27|
||^^-Completeness and Related Notions|28|
|1.3|Approximation and Computation of Numbers|29|
||Encoding Length of Numbers|29|
||Polynomial and Strongly Polynomial Computations|32|
||Polynomial Time Approximation of Real Numbers|33|

<!-- page 10 -->

|1.4|Pivoting and Related Procedures|36|
|---|---|---|
||Gaussian Elimination|36|
||Gram-Schmidt Orthogonalization|40|
||<br>The Simplex Method|41|
||Computation of the Hermite Normal Form|43|
|**Chapte**|**r 2.**<br>**Algorithmic Aspects of Convex Sets:**||
|**Formu**|**lation of the Problems**|46|
|2.1|Basic Algorithmic Problems for Convex Sets|47|
|* 2.2|Nondeterministic Decision Problems for Convex Sets|56|
|**Chapte**|**r 3. The Ellipsoid Method**|64|
|3.1|Geometric Background and an Informal Description|66|
||Properties of Ellipsoids|66|
||Description of the Basic Ellipsoid Method|73|
||Proofs of Some Lemmas|76|
||Implementation Problems and Polynomiality|80|
||Some Examples|83|
|* 3.2|The Central-Cut Ellipsoid Method|86|
|* 3.3|The Shallow-Cut Ellipsoid Method|94|
|**Chapte**|**r 4.**<br>**Algorithms for Convex Bodies**|102|
|4.1|Summary of Results|102|
|* 4.2|Optimization from Separation|105|
|* 4.3|Optimization from Membership|107|
|* 4.4|Equivalence of the Basic Problems|114|
|* 4.5|Some Negative Results|118|
|* 4.6|Further Algorithmic Problems for Convex Bodies|122|
|* 4.7|Operations on Convex Bodies|128|
||The Sum|128|
||The Convex Hull of the Union|129|
||The Intersection|129|
||Polars, Blockers, Antiblockers|131|
|**Chapte**|**r 5.**<br>**Diophantine Approximation and Basis Reduction**|133|
|5.1|Continued Fractions|134|
|5.2|Simultaneous Diophantine Approximation: Formulation of the<br>Problems|138|
|5.3|Basis Reduction in Lattices|139|
|* 5.4|More on Lattice Algorithms|150|

<!-- page 11 -->

|**Chapte**|**r 6.**<br>**Rational Polyhedra**<br>157|
|---|---|
|6.1|Optimization over Polyhedra: A Preview<br>157|
|* 6.2|Complexity of Rational Polyhedra<br>162|
|* 6.3|Weak and Strong Problems<br>170|
|* 6.4|Equivalence of Strong Optimization and Separation<br>174|
|* 6.5|Further Problems for Polyhedra<br>181|
|* 6.6|Strongly Polynomial Algorithms<br>188|
|* 6.7|Integer Programming in Bounded Dimension<br>192|
|**Chapte**|**r 7.**<br>**Combinatorial Optimization: Some Basic Examples**.<br>.<br>.<br>197|
|7.1|Flows and Cuts<br>197|
|7.2|Arborescences<br>201|
|7.3|Matching<br>203|
|7.4|Edge Coloring<br>208|
|7.5|Matroids<br>210|
|7.6|Subset Sums<br>218|
|7.7|Concluding Remarks<br>221|
|***Chapte**|**r 8.**<br>**Combinatorial Optimization: A Tour d'Horizon**<br>225|
|* 8.1|Blocking Hypergraphs and Polyhedra<br>225|
|* 8.2|Problems on Bipartite Graphs<br>229|
|* 8.3|Flows, Paths, Chains, and Cuts<br>233|
|* 8.4|Trees, Branchings, and Rooted and Directed Cuts<br>242|
||Arborescences and Rooted Cuts<br>242|
||Trees and Cuts in Undirected Graphs<br>247|
||Dicuts and Dijoins<br>251|
|* 8.5|Matchings, Odd Cuts, and Generalizations<br>254|
||Matching<br>255|
||_b_-Matching<br>257|
||_T_-Joinsand_T_-Cuts<br>259|
||Chinese Postmen and Traveling Salesmen<br>262|
|* 8.6|Multicommodity Flows<br>266|
|***Chapte**|**r 9.**<br>**Stable Sets in Graphs**<br>272|
|* 9.1|Odd Circuit Constraints and_t_-Perfect Graphs<br>273|
|* 9.2|Clique Constraints and Perfect Graphs<br>276|
||Antiblockers of Hypergraphs<br>284|
|* 9.3|Orthonormal Representations<br>285|
|* 9.4|Coloring Perfect Graphs<br>296|
|* 9.5|More Algorithmic Results on Stable Sets<br>299|

<!-- page 12 -->

|*** Chapter 10. Submodular Functions**<br>304|
|---|
|* 10.1 Submodular Functions and Polymatroids<br>304|
|* 10.2 Algorithms for Polymatroids and Submodular Functions .<br>.<br>.<br>308|
|Packing Bases of a Matroid<br>311|
|* 10.3 Submodular Functions on Lattice, Intersecting, and<br>Crossing Families<br>313|
|* 10.4 Odd Submodular Function Minimization and Extensions<br>. . . 325|
|**References**<br>331|
|**Notation Index**<br>**347**|
|**Author Index**<br>351|
|**Subject Index**<br>355|



**Five Basic Problems** (see inner side of the back cover)

<!-- page 13 -->

###### **Chapter 0** 

### **Mathematical Preliminaries** 

This chapter summarizes mathematical background material from linear algebra, linear programming, and graph theory used in this book. We expect the reader to be familiar with the concepts treated here. We do not recommend to go thoroughly through all the definitions and results listed in the sequel - they are mainly meant for reference. 

###### **0.1 Linear Algebra and Linear Programming** 

In this section we survey notions and well-known facts from linear algebra, linear programming, polyhedral theory, and related fields that will be employed frequently in subsequent chapters. We have also included a number of useful inequalities and estimates. The material covered here is standard and can be found in several textbooks. As references for linear algebra we mention FADDEEV and FADDEEVA (1963), GANTMACHER (1959), LANCASTER and TISMENETSKY (1985), MARCUS and MINC (1964), STRANG (1980). For information on linear program­ ming and polyhedral theory see for instance CHVATAL (1983), DANTZIG (1963), GASS (1984), GRUNBAUM (1967), ROCKAFELLAR (1970), SCHRIJVER (1986), STOER and WITZGALL (1970). 

###### **Basic Notation** 

By **R (Q, Z** , **N** , **C** ) we denote the set of real (rational, integral, natural, complex) numbers. The set N of natural numbers does not contain zero. **R** + ( **Q** +, **Z** +) denotes the nonnegative real (rational, integral) numbers. For _n_ **N** , the symbol **R**<sup>_n_</sup> ( **Q**<sup>_n_</sup> , **_Z_**<sup>_n_</sup> _,_ **N**<sup>_n_</sup> , **C**<sup>_n_</sup> ) denotes the set of vectors with _n_ components (or n-tuples or n-vectors) with entries in **R** ( **Q** , **Z** , **N** , **C** ). If _E_ and _R_ are sets, then _R_<sup>_E_</sup> is the set of mappings of _E_ to _R._ If _E_ is finite, it is very convenient to consider the elements of _R_<sup>_E_</sup> as | _E_ |-vectors where each component of a indexed by an element of defined by is called the **incidence vector** of _F._ 

Addition of vectors and multiplication of vectors with scalars are as usual. With these operations, **R**<sup>_n_</sup> and **Q**<sup>_n_</sup> are vector spaces over the fields **R** and **Q** , respectively, while **Z**<sup>_n_</sup> is a module over the ring **Z** . A vector is always considered as a **column vector,** unless otherwise stated. The superscript _"T"_

<!-- page 14 -->

denotes **transposition.** So, for x **R**<sup>**n**</sup> **,** _x_<sup>_T_</sup> is a row vector, unless otherwise stated. **R**<sup>n</sup> is endowed with a **(Euclidean) inner product** defined as follows: 

For a real number a, the symbol _[<x\_ denotes the largest integer not larger than a (the **floor** or **lower integer part** of a), [a] denotes the smallest integer not smaller than a (the **ceiling** or **upper integer part** of a) and [aj := [a— ^] denotes the integer nearest to a. If _a —_ (ai, ..., _an)_<sup>_T_</sup> and _b_ = _(b\,_ ..., _bn)_<sup>_T_</sup> are vectors, we write _a < b_ if _ax < bi_ for _i =_ 1, ..., _n._ 

For two sets _M_ and _N9_ the expression _M ^ N_ means that M is a subset of _N,_ while M **c** _N_ denotes strict containment, i. e., M c _N_ and _M ^ N._ We write _M \N_ for the set-theoretical difference {x e M | x _4 N},_ MAiV for the **symmetric difference** (M \ _N)_ U (N \ M), and 2<sup>M</sup> for the set of all subsets of M, the so-called **power set** of M. For _M,N_ ^ **R"** and a e R, we use the following standard terminology for set operations: _M_ + _N := {x_ + j; | x _e M,y e N}, aM_ := {ax | X G M } , - M := {-X | x e M } , M-JV := M + (-N). 

For any set #, jR<sup>mxn</sup> denotes the set of mxn-matrices with entries in _R._ For a matrix _A_ e K<sup>mx</sup> ", we usually assume that the row index set of _A_ is {1, ..., m} and that the column index set is {1, ..., n}. Unless specified otherwise, the elements or entries of _A e R_<sup>_mxn_</sup> are denoted by _atj,_ 1 < _i <_ m, 1 _< j < n;_ we write _A_ = (ay). Vectors with _n_ components are also considered as nxl-matrices. 

If / is a subset of the row index set M of a matrix _A_ and _J_ a subset of the column index set _N_ of _A,_ then _Au_ denotes the submatrix of _A_ induced by those rows and columns of _A_ whose indices belong to / and J, respectively. Instead of _AM J (AIN_ resp.) we frequently write _A.j (Aj._ resp.). A submatrix _A_ of the form _An_ is called a **principal submatrix** of _A._ If _K_ = {1, ..., _k]_ then _AKK_ is called the /c-th **leading principal submatrix** of _A. A-x._ is the i-th row of _A_ (so it is a row vector), and _A.j_ is thej-th column of _A._ 

Whenever we do not explicitly state whether a number, vector, or matrix is integral, rational, or complex it is implicitly assumed to be real. Moreover, we often do not specify the dimensions of vectors and matrices explicitly. When operating with them, we always assume that their dimensions are compatible. 

The **identity matrix** is denoted by J or, if we want to stress its dimension, by /„. The symbol 0 stands for any appropriately sized matrix which has all entries equal to zero, and similarly for any zero vector. The symbol 1 denotes a vector which has all components equal to one. Thej-th **unit vector** in **IR",** whose 7-th component is one while all other components are zero, is denoted by _ej._ If x = (xi, ..., _xn)_<sup>_T_</sup> is a vector then the nx/i-matrix with the entries xi, ..., xn on the main diagonal and zeros outside the main diagonal is denoted by diag(x). If _A_ e _R_<sup>_mxp_</sup> and _B_ **e** _R_<sup>_mxq_</sup> then _(A, B)_ (or just _(A B)_ if this does not lead to confusion) denotes the matrix in _R_<sup>_mx_</sup> _^P_<sup>_+_</sup> _^_ whose first _p_ columns are the columns of _A_ and whose other _q_ columns are those of _B._ 

The **determinant** of an nxn-matrix _A_ is denoted by det(/4). The **trace** of an nxn-matrix _A,_ denoted by tr(A), is the sum of the elements of the main diagonal of the matrix _A._

<!-- page 15 -->

When using functions like det, tr, or diag we often omit the brackets if there is no danger of confusion, i. e., we frequently write det _A_ instead of det( _A_ ) etc. 

The inverse matrix of an nxn-matrix _A_ is denoted by _A_<sup>_-1_</sup> _._ If a matrix has an inverse matrix then it is called **nonsingular,** and otherwise **singular.** An nxn-matrix _A_ is nonsigular if and only if det _A_ 0. 

###### **Hulls, Independence, Dimension** 

A vector _x_ R<sup>n</sup> is called a **linear combination** of the vectors if, for some 

**conic affine combination convex** 

of the vectors _x1,x2, ...,xk._ These combinations are called **proper** if neither _=_ 0 nor _= e}_ for some _j_ {1,2, ..., _k}._ For a nonempty subset _S_ **R**<sup>n</sup> , we denote by 

|lin(S)||**linear**||
|---|---|---|---|
|cone(S)<br>aff(S)<br>conv(S)|the|**conic**<br>**affine**<br>**convex**|**hull**of the elements of_S,_|



that is, the set of all vectors that are linear (conic, affine, convex) combinations of finitely many vectors of _S._ For the empty set, we define lin(0) := cone(0) := {0} and aff(0) := conv(0) := 0. 

A subset _S_ **R**<sup>n</sup> is called 

|a**linear subspace**|
|---|
|a**cone**|
|an**affine subspace**|
|a**convex set**|



A subset _S_ R<sup>n</sup> is called **linearly (affinely) independent** if none of its members is a proper linear (affine) combination of elements of _S_ ; otherwise _S_ is called **linearly (affinely) dependent.** It is well-known that a linearly (affinely) independent subset of **R**<sup>n</sup> contains at most _n_ elements _(n_ + 1 elements). For any set _S_ **R**<sup>**n**</sup> **,** the **rank** of **_S_ (affine rank** of S) denoted by rank(S) (arank(S)), is the cardinality of the largest linearly (affinely) independent subset of _S._ For any subset _S_ **R**<sup>**n**</sup> **,** the **dimension** of S, denoted by dim(S), is the cardinality of a largest affinely independent subset of _S_ minus one, i. e., dim(S) = arank(S) — 1. A set _S_ **R**<sup>n</sup> with dim(S) = _n_ is called **full-dimensional.** 

The **rank of a matrix** _A_ (notation: rank( _A_ )), is the rank of the set of its column vectors. This is known to be equal to the rank of the set of its row vectors. An mxn-matrix _A_ is said to have **full row rank (full column rank)** if rank _A_ = m (rank _A_ = _n)._

<!-- page 16 -->

###### **Eigenvalues, Positive Definite Matrices** 

If _A_ is an nxn-matrix, then every complex number _k_ with the property that there is a nonzero vector u e C " such that _Au_ = _ku_ is called an **eigenvalue** of _A._ The vector _u_ is called an eigenvector of _A_ associated with _k._ The function _f(k)_ := _det(kIn—A)_ is a polynomial of degree _n,_ called the **characteristic polynomial** of _A._ Thus the equation 

has _n_ (complex) roots (multiple roots counted with their multiplicity). These roots are the (not necessarily distinct) _n_ eigenvalues of _A._ 

We will often consider **symmetric matrices** (i. e., Mxn-matrices _A =_ (a,y) with _ciy = ciju_ 1 < _i <j < n)._ It is easy to see that all eigenvalues of real symmetric matrices are real numbers. 

There are useful relations between the eigenvalues _k\,_ ..., _kn_ of a matrix _A,_ its determinant and its trace, namely 

(0.1.1) 

**j = i** 

(0.1.2) 

An wxn-matrix _A_ is called **positive definite (positive semidefinite)** if _A_ is symmetric and if positive definite then _A_ is nonsingular and its inverse is also positive definite. In fact, for a symmetric nxn-matrix _A_ the following conditions are equivalent: 

- (0.1.3) (i) _A_ is positive definite. 

   - (ii) _A~_<sup>_l_</sup> is positive definite. 

   - (iii) All eigenvalues of _A_ are positive real numbers. 

   - (iv) _A = B_<sup>_T_</sup> _B_ for some nonsingular matrix _B._ 

   - (v) detv4fc > 0 for _k_ = 1, ..., _n,_ where _Ak_ is the /c-th leading principal submatrix of _A._ 

It is well known that for any positive definite matrix _A,_ there is exactly one matrix among the matrices _B_ satisfying (0.1.3) (iv) that is itself positive definite. This matrix is called the **(square) root** of _A_ and is denoted by _A_<sup>_l/2_</sup> _._ 

Positive semidefinite matrices can be characterized in a similar way, namely, for a symmetric nxn-matrix _A_ the following conditions are equivalent: 

- (0.1.4) (i) _A_ is positive semidefinite. 

   - (ii) All eigenvalues of _A_ are nonnegative real numbers. 

   - (iii) _A = B_<sup>_T_</sup> _B_ for some matrix _B._ 

   - (iv) dety4// > 0 for all principal submatrices _An of A._ (v) There is a positive definite principal submatrix _An_ of _A_ with |/| = rank A

<!-- page 17 -->

###### **Vector Norms, Balls** 

A function _N_ : IR" -► IR is called a **norm** if the following three conditions are satisfied: 

(0.1.5) 

**(triangle inequality).** 

Every norm _N_ on R<sup>n</sup> induces a **distance** _dN_ defined by 

For our purposes four norms will be especially important: 



(This norm induces the **Euclidean distance** _d{x,y) = \\x—y\\._ Usually, the Euclidean norm is denoted by || • H2. But we use it so often that we write simply || • ||.) 





where _A_ is a positive definite nxn-matrix. Recall that _A_ induces an inner product _x_<sup>_T_</sup> _A~_<sup>_{_</sup> _y_ on IR". Norms of type || • |U are sometimes called **general Euclidean** or **ellipsoidal norms.** We always consider the space IR" as a Euclidean space endowed with the Euclidean norm || • ||, unless otherwise specified. So all notions related to distances and the like are defined via the Euclidean norm. 

For all _x_ **_e_** IR", the following relations hold between the norms introduced above: 

(0.1.6) (0.1.7) (0.1.8) 

If _A_ is a positive definite Mxn-matrix with smallest eigenvalue _X_ and largest eigenvalue A then 

(0.1.9)

<!-- page 18 -->

The **diameter** of a set _K_ c R<sup>n</sup> , denoted by diam(X), is the largest distance between two points of _K_ ; more exactly: 

The **width** of _K_ is the minimum distance of two parallel hyperplanes with _K_ between them; that is, 

For any set X c R " and any positive real number e, the set 

(0.1.10) 

is called the **ball of radius e around** _K_ (with respect to the Euclidean norm). For 

and call _S(a,s)_ the **ball of radius** **_E_ with center** **_a. S(0,_ 1)** is the **unit ball** around zero. 

The "unit ball around zero" with respect to the maximum norm is the hypercube (x e R" | - 1 < x,- < 1,/ = 1, ..., «}. For any positive definite matrix _A,_ the "unit ball around zero" with respect to || • |U is the ellipsoid {x e R" | _x_<sup>_T_</sup> _A~_<sup>_l_</sup> _x_ < 1} - see Section 3.1 for further details. We shall frequently use the **interior e-ball** of _K_ defined by 

(0.1.11) 

The elements of _S(Ky—_ e) can be viewed as the points "deep inside of _K"._ Note that if _K_ is convex, then 

(0.1.12) 

and that 

(0.1.13) 

Equality does not always hold in the containment relation of (0.1.12). (Take, But if diam(X) < _2R_ for some _R >_ 0, and if we know that _K_ contains a ball with radius r, then one can easily see that 

###### (0.1.14) 

for all

<!-- page 19 -->

###### **Matrix Norms** 

Any norm on the linear space R<sup>mxn</sup> of mxn-matrices is called a **matrix norm.** If _N\_ is a norm on R" and _N2_ a norm on R<sup>m</sup> , then a matrix norm M on R<sup>mxn</sup> is said to be **compatible** with _N\_ and _N2_ if 

If _N_ is a vector norm on R" and M a matrix norm on R<sup>wxn</sup> such that _N(Ax) < M{A)N(x)_ for all _x_ e R" and A **e** R"<sup>xn</sup> , then we say that M is **compatible** with _N._ A matrix norm _M_ on R<sup>nxn</sup> is called **submultiplicative** if 

_nxn_ 

Every vector norm _N_ on R" induces a matrix norm on R<sup>nxn</sup> , called the norm **subordinate** to _N_ and denoted by lub# **(least upper bound),** as follows: 

(0.1.15) 

Clearly, lub/v is the smallest among the matrix norms compatible with _N_ ; and lubjv is submultiplicative. The norm subordinate to the Euclidean norm || • || is 

(0.1.16) 

where _A(A_<sup>_T_</sup> _A)_ is the largest eigenvalue of _A_<sup>_T_</sup> _A. \\A\\_ is called the **spectral norm** of _A._ If _A_ is a symmetric «xn-matrix then one can show 

(0.1.17) eigenvalue of _A_ 

Moreover, if _A_ is symmetric and nonsingular then 

(0.1.18) eigenvalue of _A_ 

The norm subordinate to the maximum norm || • lU is 



The norm subordinate to the 1-norm || • ||i is

<!-- page 20 -->

###### **8 Chapter 0. Mathematical Preliminaries** 

Further submultiplicative matrix norms are 



and 

(0.1.22) MlUax := "max _{\atj\ \ ij =_ 1,...,«}. 

The matrix norm || • ||max is compatible with the vector norms || • ||, || • ||i, and || ■ || oo, and the matrix norm || H2 is compatible with the Euclidean norm || • ||. The following inequalities hold: 





If _M_ is a matrix norm on R<sup>nxn</sup> that is compatible to some vector norm on IR<sup>n</sup> , then 



###### **Some Inequalities** 

The following well-known inequality will be used frequently: 



This inequality holds with equality if and only if _x_ and _y_ are linearly dependent. 

The **parallelepiped** spanned by _a\,_ ..., _am e_ R" is the convex hull of the zero vector and all vectors that are sums of different vectors of the set _{a\, ..., am)._ Let _A_ be the nxm-matrix with columns _a\,_ ..., _am._ Then 



is the **volume** of the parallelepiped spanned by _a\9 ...,am._ This observation implies 



Equality holds in (0.1.27) if and only if the vectors af are **orthogonal** (i. e., _afcij —_ 0 for 1 < 1 < _j <_ m), in other words, if and only if the parallelepiped is a rectangular box. In particular, for an nxn-matrix _A_ the Hadamard inequality reads 



where _a\9_ ..., _an_ denote the columns of _A._

<!-- page 21 -->

###### **Polyhedra, Inequality** Systems 

If _A_ is a real _m_ x n-matrix and _b e_ R<sup>m</sup> , then _Ax < b_ is called a **system of (linear) inequalities,** and **_Ax_ =** **_b_** a **system of (linear) equations.** The solution set _{xelRJ_<sup>_1_</sup> _\ Ax < b)_ of a system of inequalities is called a **polyhedron.** A polyhedron _P_ that is **bounded** (i. e., _P_ **c** _S(Q,R)_ for some _R >_ 0) is called a **polytope A polyhedral cone** is a cone that is also a polyhedron. 

If _a e_ R<sup>n</sup> \ {0} and ao e R, then the polyhedron {xeR"| _a_<sup>_T_</sup> _x < ao}_ is called a **halfspace,** and the polyhedron _{x e_ **R"** | _a_<sup>_T_</sup> _x_ = a0} a **hyperplane.** To shorten notation we shall sometimes speak of the hyperplane _a_<sup>_T_</sup> _x_ = a0 and the halfspace _a_<sup>_T_</sup> _x < ao._ Every polyhedron is the intersection of finitely many halfspaces. 

An inequality _a_<sup>_T_</sup> _x < a0_ is called **valid** with respect to a polyhedron _P_ if ? ^ { x | _a_<sup>_T_</sup> _x <_ ao}. A set F c p is called a **face** of _P_ if there exists a valid inequality _a_<sup>_T_</sup> _x < a0_ for _P_ such that _F = {x e P \ a_<sup>_T_</sup> _x = a0}._ We say that _F_ is the **face defined** (or **induced)** by _a_<sup>_T_</sup> _x < ao._ If _v_ is a point in a polyhedron _P_ such that _{v}_ is a face of _P,_ then i; is called a **vertex** of P. A polyhedron is called **pointed** if it has a vertex. One can easily prove that a nonempty polyhedron _P = {x \ Ax <b} is_ pointed if and only if _A_ has full column rank. A **facet** of _P_ is an inclusionwise maximal face _F_ with 0 _=fi F 4" P._ Equivalently, a facet is a nonempty face of _P_ of dimension dim(P) — 1. 

Note that the linear subspaces of R" are the solution sets of homogeneous equation systems _Ax_ = 0, and that the affine subspaces are the solution sets of equation systems _Ax = b._ Hence they are polyhedra. 

Let us remark at this point that the description of a polyhedron as the solution set of linear inequalities is by no means unique. Sometimes it will be convenient to have a kind of "standard" representation of a polyhedron. If the polyhedron _P_ is full-dimensional then it is well known that _P_ has a representation _P = {x e_ R<sup>w</sup> | _Ax < b}_ such that each of the inequalities _Ax.x < bt_ defines a facet of _P_ and such that each facet of _P_ is defined by exactly one of these inequalities. If we normalize the inequalities so that ||4;.||oo = 1 for all rows _At._ of _A,_ then this representation of _P_ is unique. We call this representation the **standard representation** of the full-dimensional polyhedron _P._ 

If the polyhedron _P_ is not full-dimensional, then one can find a system _Cx_ = _d_ of linear equations whose solution set is the affine hull of _P._ We can choose - after permuting coordinates, if necessary - the matrix _C_ and the right hand side _d_ so that _C = (I,C)_ holds. Moreover, given such a matrix C, we can find an inequality system _Ax < b_ such that each of the inequalities _Aux < bt_ defines a facet of P, each facet of _P_ is defined by exactly one of these inequalities, each row of _A_ is orthogonal to each row of C, and ||^,.||QO = 1 holds for each _i._ A representation of a polyhedron _P_ of the form 

_P = {x_ e R" | _Cx_ = _d,Ax < b},_ 

where C, _d, A, b_ satisfy the above requirements will be called a **standard repre­ sentation** of _P._ This representation is unique up to the choice of the columns forming the identity matrix /. 

Let _A e_ R<sup>mxn</sup> be a matrix of rank r. A submatrix _B_ of _A_ is called a **basis** of _A_ if it is a nonsingular rxr-matrix. Let _A_ e R<sup>mxn</sup> have full column rank, and let

<!-- page 22 -->

_b e_ R<sup>m</sup> . For any basis _B = A\._ of _A,_ let _b\_ be the subvector of _b_ corresponding to _B._ Then the vector _B~_<sup>_x_</sup> _b\_ is called a **basic solution** of _Ax < b._ Warning: _B~~_<sup>_l_</sup> _bi_ need not satisfy _Ax < b._ If _B~_<sup>_l_</sup> _bi_ satisfies _Ax < b_ it is called a **basic feasible solution** of this inequality system. It is easy to see that a vector is a vertex of the polyhedron P = {x | _Ax < b}, A_ with full column rank, if and only if it is a basic feasible solution of _Ax < b_ for some basis _B._ Note that this basis need not be unique. 

There is another way of representing polyhedra, using the convex and conic hull operation, that is in some sense "polar" to the one given above. Polytopes are the convex hulls of finitely many points. In fact, every polytope is the convex hull of its vertices. Every polyhedron _P_ has a representation of the form 

_P =_ conv(F) + cone(£), 

where _V_ and _E_ are finite subsets of R<sup>n</sup> . Moreover, every point in a polytope P **c** R" is a convex combination of at most dim(P) + 1, and thus of at most n-t-1, affinely independent vertices of _P_ (Caratheodory's theorem). The following type of polytopes will come up frequently. A set D ^ R<sup>n</sup> is called a **{/-simplex** (where 1 < _d < n)_ if D = conv(K) and _V_ is a set of _d +_ 1 affinely independent points in R<sup>w</sup> . Instead of n-simplex in R<sup>rt</sup> we often say just **simplex.** 

For any nonempty set _S_ £ R", 

rec(S) := _{y e_ R" | x + _ky_ **e** _S_ for all x e _S_ and all _X >_ 0} 

denotes the **recession cone** (or characteristic cone) of _S._ We set rec(0) := {0}. Intuitively, every vector of rec(S) represents a "direction to infinity" in _S. A_ more general version of Caratheodory's theorem states that every point in a {/-dimensional polyhedron _P_ can be represented as a convex combination of affinely independent points _v\, ...,vs,v\+eu_ ...,Pi+c r , where 5 +1 < _d_ + 1, the points _v\,_ • ■ • j _vs_ are elements of minimal nonempty faces of P, and the points _e\>_ • • •, _et_ are elements of minimal nonzero faces of the recession cone of _P._ By 

lineal(S) := {v **e** rec(S) | -y e rec(S)} = rec(S) f! (-rec(S)) 

we denote the **lineality space** of a set _S_ c **R**<sup>**w**</sup> **.** If S ^ 0, the lineality space of _S_ is the largest linear subspace _L_ of R" such that x + _L_ ^ _S_ for all x e _S._ The recession cone and the lineality space of polyhedra can be characterized nicely. Namely, if _P_ = {x | _Ax < b}_ is nonempty, then 

rec(P) = {x| _Ax<0},_ **_\inea\(P) = {x\Ax = 0}._** 

If _P_ = conv(F) + cone(£) and _V ±_ 0, then 

rec(P) = cone(£), 

lineal(P) = lin({e **_e_** _E_ | _-e e_ cone(£)}) = cone(£) H (cone(-£)).

<!-- page 23 -->

**0.1 Linear Algebra and Linear Programming 11** 

A set _S_ c R<sup>n</sup> is called **up-monotone (down-monotone)** if for each _y e S_ all vectors x **e** R<sup>n</sup> with _x > y_ (x _< y)_ are in _S._ Sometimes we shall restrict our attention to subsets of a given set _T_ (for instance _T =_ R" or _T_ = [0, l]<sup>n</sup> ), in which case we call a set _S_ **c r up-monotone (down-monotone) in r** if, for each _y e S,_ all vectors _xeT_ with x > y _(x < y)_ are in _S._ 

The **dominant** of a set _S_ is the smallest up-monotone convex set containing S, that is, the dominant is the set conv(S) + R+. Similarly the **antidominant** of _S_ is the smallest down-monotone convex set containing S, i. e., conv(S) — R+. The **dominant** and **antidominant in a convex set** _T_ are defined in the obvious way. 

For any set _S_ **c** R<sup>M</sup> , 



is called the **polar cone** of _S,_ and 



is called the **polar** of S. S is a closed cone if and only if _(S°)° = S. S_ is a closed convex set containing zero if and only if (5*)* = _S._ Moreover, if _P_ = conv(F) + cone(£) is a nonempty polyhedron then 



There are two related operations which are important in combinatorial ap­ plications. For any set _S_ ^ **R"** , its **blocker** is 



and its **antiblocker** is 



It is well known that bl(bl(S)) = _S_ if and only if _S_ **s** R^ and _S_ is closed, convex, and up-monotone. Furthermore, abl(abl(S)) = _S_ if and only if _S_ £ R^ and S is nonempty, closed, convex, and down-monotone in **R"** . 

###### **Linear (Diophantine) Equations and Inequalities** 

There are some basic problems concerning linear spaces and polyhedra which will occur frequently in our book and which play an important role in applications. 

Let an mxn-matrix _A_ and a vector _b e_ R<sup>w</sup> be given. Consider the system of linear equations 

(0.1.29) **_Ax_ =** **_b._**

<!-- page 24 -->

Then we can formulate the following four problems: 

(0.1.30) Find a solution of (0.1.29). (0.1.31) Find an integral solution of (0.1.29). (0.1.32) Find a nonnegative solution of (0.1.29). (0.1.33) Find a nonnegative integral solution of (0.1.29). 

Borrowing a term from number theory, we could call problems (0.1.31) and (0.1.33) the _diophantine_ versions of (0.1.30) and (0.1.32), respectively. 

We can ask similar questions about the solvability of the system of linear inequalities 

(0.1.34) _Ax < b,_ 

namely: 

(0.1.35) Find a solution of (0.1.34). (0.1.36) Find an integral solution of (0.1.34). (0.1.37) Find a nonnegative solution of (0.1.34). (0.1.38) Find a nonnegative integral solution of (0.1.34). 

Obviously, the nonnegativity conditions in (0.1.37) and (0.1.38) could be included in (0.1.34); hence, (0.1.37) is equivalent to (0.1.35), and (0.1.38) is equivalent to (0.1.36). Furthermore, it is rather easy to see that problem (0.1.35) is equivalent to (0.1.32); and if _A_ and _b_ are rational then (0.1.36) is equivalent to (0.1.33). 

For problems (0.1.30), (0.1.31), and (0.1.32), there are classical necessary and sufficient conditions for their solvability. 

**(0.1.39) Theorem** (Solvability of Linear Equations). _There exists a vector x e_ lR<sup>n</sup> _such that Ax_ = _b if and only if there does not exist a vector y e_ R<sup>n</sup> _such that y_<sup>_T_</sup> _A = 0 andy_<sup>_T_</sup> _b^0._ □ 

**(0.1.40) Theorem** (Integral Solvability of Linear Equations). _Assume A and b are rational. Then there exists a vector_ x e Z " _such that Ax = b if and only if there does not exist a vector y e M_<sup>_m_</sup> _such that y_<sup>_T_</sup> _A is integral and y_<sup>_T_</sup> _b is not integral_ □ 

**(0.1.41) Theorem** (Nonnegative Solvability of Linear Equations). _There exists a vector x e_ lR<sup>n</sup> _such that Ax_ = _b, x_ > 0 _if and only if there does not exist a vector y elR"_<sup>_1_</sup> _such thaty_<sup>_T_</sup> _A >_ 0 _andy_<sup>_T_</sup> _b_ < 0. □ 

Theorem (0.1.41) is known as the **Farkas lemma.** The Farkas lemma has the following equivalent version which gives a necessary and sufficient condition for (0.1.35).

<!-- page 25 -->

**(0.1.42) Theorem.** _There exists a vector_ x e R " _such that Ax < b if and only if there does not exist a vector y_ e R<sup>m</sup> _such thaty_<sup>_T_</sup> _A_ = 0, _y >_ 0 _andy_<sup>_T_</sup> _b_ < 0. □ 

We leave it to the reader as an exercise to formulate the version of the Farkas lemma characterizing the solvability of (0.1.37). 

Problem (0.1.33) (equivalently (0.1.36) and (0.1.38)) is much more difficult than the other problems. A kind of characterization was obtained by CHVATAL (1973) and SCHRIJVER (1980a), based on work of GOMORY (1958, 1960). We shall formulate this criterion for problem (0.1.38) only, and leave its adaptation to problems (0.1.33) and (0.1.36) to the reader. 

The essence of the solvability characterizations (0.1.39), (0.1.40), and (0.1.41) is that if _Ax = b_ does not have a solution of a certain type, then we can infer one single linear equation from _Ax = b_ for which it is obvious that it does not have a solution of this type. Here "infer" means that we take a linear combination of the given equations. The version (0.1.42) of the Farkas lemma characterizing the solvability of (0.1.35) may be viewed similarly, but here we use the inference rule that we can take a _nonnegative_ linear combination of the given linear inequalities. 

The solvability criterion for (0.1.38) can be formulated along the same lines, but we have to allow the following more complicated rules. 

**(0.1.43) Rules of Inference.** 

**Rule 1.** _Given inequalities a\x < fiu ..., a_<sup>_T_</sup> _m_<sup>_x < p_</sup> _m_<sup>_and X\, ._..,</sup><sup>_X_</sup> _m_<sup>> 0,</sup><sup>_infer_</sup> _the inequality (YZi W)* ^ Iti Wi-_ 

**Rule 2.** _Given an inequality_ ai*i +... + _ocnxn < p, infer the inequality_ [ai J xi +... **D + kJ*<L/*J.** 

It is obvious that, if a nonnegative integral vector _x_ satisfies the given inequalities in Rule 1 or Rule 2, it also satisfies the inferred inequality. This observation gives the trivial direction of the following theorem. 

**(0.1.44) Theorem** (Nonnegative Integral Solvability of Linear Inequalities). _As­ sume that A and b are rational. Then there exists a vector x_ **e** _Z_<sup>_n_</sup> _, x >_ 0 _such that Ax<b if and only if we cannot infer from Ax<bbya repeated application of Rule 1 and Rule 2_ of (0.1.43) _the inequality 0_<sup>_T_</sup> _x <_ - 1 . □ 

It is important to note here that to derive the inequality _0_<sup>_T_</sup> _x <_ - 1 , it may be necessary to apply the Rules 1 and 2 of (0.1.43) a large number of times. 

**(0.1.45) Example.** Consider the following inequality system in R<sup>2</sup> : 

_x_ + _y <_ 3.5, _x-y<_ 0.5, _-x_ + _y <_ 0.5, _-x - y <_ -2.5.

<!-- page 26 -->

This system does not have a nonnegative integral solution. First we apply Rule 2 to each of the given inequalities to obtain 

From the first two inequalities above we infer by Rule 1 that 



Similarly, the last two inequalities yield, by Rule 1, that 



Now applying Rule 2 gives 



adding these by Rule 1 gives 

**Ox + Oy < - l .** 

The reader is invited to verify that, in this example, to infer Ox -f _Oy <_ —1 from the given system, Rule 2 has to be applied more than once; in fact, Rule 2 has to be applied to an inequality that itself was obtained by using Rule 2 at some earlier step. □ 

It is also true that if we start with any system of inequalities _Ax < b_ with at least one nonnegative integral solution, we can derive, using Rules 1 and 2 a finite number of times, every inequality that is valid for all nonnegative integral solutions of _Ax < b._ 

###### **Linear Programming and Duality** 

One of the most important problems of mathematical programming, and in various ways the central subject of this book, is the following problem. 

**(0.1.46) Linear Programming Problem (LP).** _Given an mxn-matrix A, a vector_ **_b e JR.™, and a vector c e JR", find a vector x* e P_ =** **_{x e_ R" |** **_Ax < b] maximizing the linear function c_**<sup>**_T_**</sup> **_x over P_ .** 

A linear programming problem (we also say just **linear program)** is usually written in one of the following short forms: 

(0.1.47) max _c_<sup>_T_</sup> _x_ **_Ax < b,_** or max{c<sup>r</sup> x | _Ax < b},_ **or max** **_c_**<sup>**_T_**</sup> **_x, Ax < b,_** or maxc<sup>r</sup> x, _x e P._

<!-- page 27 -->

As we will see in the sequel there are various other ways to present a linear program. A vector x satisfying _Ax < b_ is called a **feasible solution** of the linear program, and a feasible solution x is called an **optimal solution** if _c_<sup>_T_</sup> _x > c_<sup>_T_</sup> _x_ for all feasible vectors x. The linear function _c_<sup>_T_</sup> _x_ is called the **objective function** of the linear program. If we replace "maximizing" in (0.1.46) by "minimizing", the resulting problem is also called a linear program and the same terminology applies. 

With every linear program maxc<sup>r</sup> x, _Ax < b,_ another program, called its **dual,** can be associated; this reads as follows: 



where y is the variable vector. Using trivial transformations this program can be brought into the form of a linear program as defined above. The original program is sometimes referred to as the **primal** program. The following fundamental theorem establishes an important connection between a primal problem and its dual. 

**(0.1.49) Duality Theorem.** _Let_ (P) maxc<sup>r</sup> x, _Ax < b be a linear program and (D) min y_<sup>_T_</sup> _b, y_<sup>_T_</sup> _A = c_<sup>_T_</sup> _, y_ > 0 _be its dual If (?) and (D) both have feasible solutions then both problems have optimal solutions and the optimum values of the objective functions are equal_ 

_If one of the programs_ (P) _or (D) has no feasible solution, then the other is either unbounded or has no feasible solution. If one of the programs (P) or (D) is unbounded then the other has no feasible solution._ □ 

This theorem can be derived from, and is equivalent to, the Farkas lemma (0.1.41). A useful optimality condition for linear programming problems is the following result. 

**(0.1.50) Complementary Slackness Theorem.** _Suppose u is a feasible solution to the primal linear programming problem (P)_ max _c_<sup>_T_</sup> _x, Ax <b and v is a feasible solution for the dual (D) miny_<sup>_T_</sup> _b, y_<sup>_T_</sup> _A_ = _c_<sup>_T_</sup> _, y >_ 0. _A necessary and sufficient condition for u and v to be optimal for_ (P) _and (D), respectively, is that for all i_ 



It follows from the definition of optimality that the set of optimum solutions of a linear program over a polyhedron _P_ is a face of the polyhedron _P._ If _P_ is a pointed polyhedron, then every face contains at least one vertex. Hence, if _P_ is pointed and the linear program maxc<sup>r</sup> x, x e _P_ is bounded then it has at least one optimum solution x* that is a vertex of P. In particular, this implies that every linear program over a nonempty polytope has an optimum vertex solution. 

There is a diophantine version of the linear programming problem, important in view of combinatorial applications.

<!-- page 28 -->

**(0.1.51) Integer Linear Programming Problem.** _Given an mxn-matrix A, vectors b_ e R<sup>m</sup> _and c_ **e** R<sup>M</sup> , _find an integral vector x* e P = {x_ e R" | _Ax < b} maximizing the linear function c_<sup>_T_</sup> _x over the integral vectors in P._ 

Almost every combinatorial optimization problem can be formulated as such an integer linear programming problem. 

Given an integer linear program, the linear program which arises by dropping the integrality stipulation is called its **LP-relaxation.** We may also consider the dual of this LP-relaxation and the associated integer linear program. Then we have the following inequalities (provided that the optima involved exist): 



In general, one or both of these inequalities can be strict. 

We say that the system _Ax < b_ is **totally primal integral (TPI)** if _A_ and _b_ are rational and the first inequality in (0.1.52) holds with equality for each integral vector _c,_ for which the maxima are finite. The system _Ax < b_ is **totally dual integral (TDI)** if _A_ and _b_ are rational and the second inequality in (0.1.52) holds with equality for each integral vector c, for which the minima are finite. The following theorem due to EDMONDS and GILES (1977) relates these two concepts. 

**(0.1.53) Theorem.** _Ifb is an integral vector and Ax < b is totally dual integral, then it is also totally primal integral_ □ 

Note that total primal integrality and total dual integrality are not dual concepts (the roles of _b_ and _c_ are not symmetric); in fact, the converse of Theorem (0.1.53) does not hold. Observe that the condition that _c_ is an integral vector can be dropped from the definition of total primal integrality without changing this notion. Geometrically, total primal integrality means that _P_ is equal to the convex hull of the integral points contained in _P_ - in particular, if _P_ is pointed then all vertices of _P_ are integral. A further property equivalent to total primal integrality is that for each integral vector _c_ the optimum value of max _c_<sup>_T_</sup> _x, Ax < b_ is an integer (if it is finite). 

###### **0.2 Graph Theory** 

Unfortunately there is no standard terminology in graph theory. We shall use a mixture of BERGE (1973), BOLLOBAS (1978), BONDY and MURTY (1976), and LAWLER (1976) but we shall also introduce some new symbols which are more appropriate for our purposes.

<!-- page 29 -->

###### **Graphs** 

**A graph** _G = (V9E)_ consists of a finite nonempty set _V_ of **nodes** and a finite set _E_ of **edges.** With every edge, an unordered pair of nodes, called its **endnodes,** is associated and we say that an edge is **incident** to its endnodes. Note that we usually assume that the two endnodes of an edge are distinct, i. e., we do not allow loops, unless specified otherwise. If there is no danger of confusion we denote an edge _e_ with endnodes _i_ and _j_ by _ij._ Two edges are called **parallel** if they have the same endnodes. A graph without parallel edges is called **simple.** The number of nodes of G is called the **order** of G. 

A node that is not incident to any edge is called **isolated.** Two nodes that are joined by an edge are called **adjacent** or **neighbors.** For a node set _W, T{W)_ denotes the set of neighbors of nodes in _W._ We write _T(v)_ for r({t?}). The set of edges having a node _v e V_ as one of their endnodes is denoted by _5(v)._ The number _\S(v)\_ is the **degree** of node _v e V._ More generally, if _W_ £ _v,_ then _6{W)_ denotes the set of edges with one endnode in _W_ and the other endnode in _V \W._ Any edge set of the form _&{W)9_ where 0 _=fi W ± V,_ is called a **cut.** 

If _s_ and _t_ are two different nodes of G, then an edge set _F_ £ _E_ is called an [s,f]-cut if there exists a node set _W_ e _y_ with _seW^tgW_ such that _F_ = _S(W)._ (We shall often use the symbol [.,.] to denote a pair of objects where the order of the objects does not play a role; here in particular, an [s,f]-cut is also a [£,s]-cut.) 

If _W_ £ _y_ and _F_ **c** _E_ then _E(W)_ denotes the set of edges _in G = (V,E)_ with both endnodes in _W,_ and _V(F)_ denotes the nodes of G which occur as an endnode of at least one edge in F. 

If _W_ is a node set in G = (K,£), then _G—W_ denotes the graph obtained by **removing** (or **deleting)** _W,_ i. e., the node set of G— _W_ is _V\W_ and _G—W_ contains all edges of G which are not incident to a node in _W._ By _G[W]_ we denote the subgraph of G **induced by** a node set _W_ <= K, i. e., _G[W] = G - (V \ W)._ For _F_ **c** _E9_ the graph _G- F := (V9E\F) is_ called the graph obtained from G by **removing** (or **deleting)** _F._ For _veV_ and ee£,we write _G — v_ and _G — e_ instead of _G-{v}_ andG-{e}. 

For a node set _W_ £ K, the graph G • _W_ denotes the graph obtained by **contracting** _W,_ i. _e.9G-W_ contains all nodes _V \ W_ and a new node, say w, that replaces the node set _W._ All edges of G not incident to a node in _W_ are kept, all edges of G with both endnodes in _W_ are removed, and for all edges of G with exactly one endnode in _Wy_ this endnode is replaced by w (so parallel edges may result). If _e = uv_ **_e_** _E_ and G contains no edge parallel to _e,_ then the contraction G • _e_ of _e_ is the graph G • {w, i;}. If G contains edges parallel to _e, G_ • _e_ is obtained by adding as many loops to G • _{v9 w}_ containing the new node w as there are edges parallel to _e_ in G. Since here loops come up, we will be careful with this operation. The contraction of a loop results in the same graph as its deletion. The contraction G • _F_ of an edge set _F_ is the graph obtained by contracting the edges of _F_ (in any order). 

A **matching (or 1-matching)** M in a graph G = (F,£) is a set of edges such that no two edges of M have a common endnode. A matching M is called **perfect** if every node is contained in one edge of M.

<!-- page 30 -->

**18 Chapter 0. Mathematical Preliminaries** 

A simple graph is called **complete** if every two of its nodes are joined by an edge. The (up to isomorphism unique) complete graph of order _n_ is denoted by _Kn._ A graph G whose node set _V_ can be partitioned into two nonempty disjoint sets _V\9 Vi_ with _V\_ U _V2_ = _V_ such that no two nodes in _V\_ and no two nodes in _V2_ are adjacent is called **bipartite.** The node sets _V\9 V2_ are called **color classes,** a **2-coloring,** or a **bipartition** of _V._ If G is simple and bipartite, _\V\\ =_ m, _\V2\ = n,_ and every node in _V\_ is adjacent to every node in _V2,_ then G is called **complete bipartite** and is denoted by _Km,n._ The complete bipartite graph _K\>n_ is called a **star,** and the star _K\$_ a **claw.** 

If _G_ is a graph, then the **complement** of G, denoted by G, is the simple graph which has the same node set as G and in which two nodes are adjacent if and only if they are nonadjacent in G. 

The **line graph** L(G) of a graph G is the simple graph whose node set is the edge set of G and in which two nodes are adjacent if and only if the corresponding edges of G have a common endnode. 

A **stable set (clique)** in a graph G = _(V,E)_ is a set of nodes any two of which are nonadjacent (adjacent). A **coloring (clique covering)** of a graph G = _{V 9E)_ is a partition of _V_ into disjoint stable sets (cliques). 

Clearly, every graph G = _(V9E)_ can be drawn in the plane by representing nodes as points and edges as lines linking the two points which represent their endnodes. A graph is called **planar,** if it can be drawn in the plane in such a way that no two edges (i. e., the lines representing the edges) intersect, except possibly in their endpoints. 

###### **Digraphs** 

**A directed graph** (or **digraph)** _D_ = _(V,A)_ consists of a finite nonempty set _V_ of **nodes** and a set _A_ of **arcs.** With every arc a, an ordered pair (u, _v)_ of nodes, called its **endnodes,** is associated; _u_ is the **initial endnode** (or **tail)** and _v_ the **terminal endnode** (or **head)** of _a._ As in the undirected case, loops (w, _u)_ will only be allowed if explicitly stated. If there is no danger of confusion we denote an arc _a_ with tail _u_ and head _v_ by (w, _v)_ ; we also say that _a_ **goes from** _u_ **to** _v,_ that _a_ is **incident from** _u_ and **incident to** _v9_ and that _a_ leaves _u_ and **enters** _v._ If there is an arc going from _u_ to _v,_ we say that w is a **predecessor** of _v_ and that _v_ is a **successor** of _u._ 

If _D = (V,A)_ is a digraph and _W_ **s** K, _B_ **c** _A9_ then _V(B)_ is the set of nodes occurring at least once as an endnode of an arc in _B,_ and _A(W)_ is the set arcs with head and tail in _W._ Deletion and contraction of node or arc sets is defined in the same way as for undirected graphs. 

If _D_ = _(V,A)_ is a digraph, then the graph G = _(V9E)_ having an edge _ij_ whenever _(ij)_ e _A_ or (/, 0 **e** _A_ is called the **underlying graph** of _D._ A digraph has an "undirected property" whenever its underlying graph has this property. For example, a digraph is planar if its underlying graph is planar. 

If _v_ G _V_ then the set of arcs having _v_ as initial (terminal) node is denoted **by** **_S_**<sup>**_+_**</sup> **_(v) (S-(v));_ we set** **_S(v)_ :=** **_8+(v)_ U** **_5~(v)._ The numbers |<5**<sup>**+**</sup> **(i>)|,** **_\8~(v)\9_ and** _\5(v)\_ are called the **outdegree, indegree,** and **degree** of _v9_ respectively. **For any set** **_W_ s** **_v9_ 0 ^** **_W + V9_ we set** **_S_**<sup>**_+_**</sup> **_(W) :=_ {(/,;)** **_eA\ie WJ 4 W}9 8-(W) :=d_**<sup>**_+_**</sup> **_(V\W)93Lndd{W)_ :=** **_S_**<sup>**_+_**</sup> **_(W)U5-(W)._ If** **_s,t_ are two different nodes**

<!-- page 31 -->

of a digraph _D = (V,A),_ then an arc set _F_ **c** _A_ is called an (s,0-cut ([s,£]-cut) in _D_ if there is a node set _W_ with _s e W_ and _t $ W_ such that _F_ = _S_<sup>_+_</sup> _(W) (F = S(W))._ An arc set of the form _d_<sup>_+_</sup> _(W),_ 0 _+ W ± V,_ is called a **directed cut or dicut** if _d~(W)_ = 0, i. e., _S(W)_ = <5<sup>+</sup> (W) = (5~(F \ PF). If r **e** K then every arc set of the form _3~(W),_ where 0 _=£ W_ **c** K \ {r} is called an **r-rooted cut** or just **r-cut.** 

###### **Walks, Paths, Circuits, Trees** 

In a graph or digraph, a **walk** is a finite sequence _W — vo,e\,v\,e2,V2,_ •.., _e^Vk (k >_ 0), beginning and ending with a node, in which nodes _v\_ and edges (arcs) _ej_ appear alternately, such that for _i_ = 1,2, ..., _k_ the endnodes of every edge (arc) _et_ are the nodes _vt-\, vt._ The nodes _vo_ and i;* are called the **origin** and the **terminus,** respectively, or the **endnodes** of _W._ The nodes i?i, ..., _Vk-i_ are called the **internal nodes** of _W._ The number _k_ is the **length** of the walk. If (in a digraph) all arcs e, are of the form (t?,_i, t;,) then _W_ is called a **directed walk or diwalk.** An edge (arc) connecting two nodes of a walk but not contained in the walk is called a **chord** of the walk. 

A walk in which all nodes (edges or arcs) are distinct is called a **path (trail).** A path in a digraph that is a diwalk is called a **directed path or dipath.** If a node _s_ is the origin of a walk (diwalk) _W_ and _t_ the terminus of _W,_ then _W_ is called an [s, **£]-walk** ((s, **r)-diwalk).** 

Two nodes s, _t_ of a graph _G_ are said to be **connected** if _G_ contains an [s, _t]-_ path. G is called **connected** if every two nodes of _G_ are connected. A digraph _D_ is called **strongly connected (or diconnected)** if for every two nodes s, _t_ of _D_ there are an (s,t)-dipath and a (t,s)-dipath in _D._ 

_A_ graph G (digraph _D)_ is called **/c-connected** _(k_ **-diconnected)** if every pair s,t of nodes is connected by at least _k_ [s,t]-paths ((s, t)-dipaths) whose sets of internal nodes are mutually disjoint. The **components** of a graph are the maximal connected subgraphs of the graph. An edge _e_ of G is called a **bridge (or isthmus)** if G — _e_ has more components than G. A **block** of a graph is a node induced subgraph _(W,F)_ such that either _F = {/}_ and / is a bridge, or _(IV,F)_ is 2-connected and maximal with respect to this property. 

A walk is called **closed** if it has nonzero length and its origin and terminus are identical. A closed walk (diwalk) in which the origin and all internal nodes are different and all edges (arcs) are different is called a **circuit (dicycle or directed cycle).** A circuit (dicycle) of odd (even) length is called **odd (even).** A circuit of length three (five) is called a **triangle (pentagon).** 

A walk (diwalk) that traverses every edge (arc) of a graph (digraph) exactly once is called an **Eulerian trail (Eulerian ditrail).** We refer to a closed Eulerian trail (ditrail) as an **Eulerian tour. An Eulerian graph (Eulerian digraph)** is a graph (digraph) containing an Eulerian tour. 

A circuit of length _n_ in a graph of order _n_ is called a **Hamiltonian circuit.** A graph G that contains a Hamiltonian circuit is called **Hamiltonian.** Similarly, a digraph _D_ is called **Hamiltonian** if it contains a Hamiltonian dicycle. Hamiltonian circuits or dicycles are often called **(Hamiltonian) tours.**

<!-- page 32 -->

We shall also use the words "path, circuit, dipath, dicycle, Eulerian tour" to denote the edge or arc set of a path, circuit, dipath, dicycle, Eulerian tour. Thus, whenever we speak of the incidence vector of a circuit etc., we mean the incidence vector of the edge (arc) set of the circuit etc. 

A **forest** is an edge set in a graph which does not contain a circuit. A connected forest is called a **tree. A spanning tree** of a graph is a tree containing all nodes of the graph. A digraph or arc set which does not contain a dicycle is called **acyclic.** 

**A branching** _B_ is an arc set in a digraph _D_ that is a forest such that every node of _D_ is the head of at most one arc of _B. A_ branching that is a tree is called an **arborescence.** A branching that is a spanning tree of _D_ is called a **spanning arborescence** of _D._ Clearly, in a spanning arborescence _B_ of _D_ every node of _D_ is the head of one arc of _B_ except for one node. This node is called the **root** of _B._ If _r_ is the root of arborescence _B_ we also say that _B_ is **rooted at** **_r_ or r-rooted.**

<!-- page 33 -->

##### **Chapter 1** 

### **Complexity, Oracles, and Numerical Computation** 

This chapter is still of a preliminary nature. It contains some basic notions of complexity theory and outlines some well-known algorithms. In addition, less standard concepts and results are described. Among others, we treat oracle algorithms, encoding lengths, and approximation and computation of numbers, and we analyse the running time of Gaussian elimination and related procedures. The notions introduced in this chapter constitute the framework in which algo­ rithms are designed and analysed in this book. We intend to stay on a more or less informal level; nevertheless, all notions introduced here can be made completely precise - see for instance AHO, HOPCROFT and ULLMAN (1974), GAREY and JOHNSON (1979). 

##### **1.1 Complexity Theory:** **_P_ and** **_NP_** 

###### **Problems** 

In mathematics (and elsewhere) the word "problem" is used with different mean­ ings. For our purposes, a **problem** will be a general question to be answered which can have several parameters (or variables), whose values are left open. A problem is defined by giving a description of all its parameters and specifying what properties an (optimal) **solution** is required to satisfy. If all the parameters are set to certain values, we speak of an **instance** of the problem. 

For example, the open parameters of the linear programming problem (0.1.46) are the mxn-matrix _A,_ and the vectors _c e_ R \ _b_ e R<sup>w</sup> . If a partic­ ular matrix _A,_ and particular vectors _c, b_ are given, we have an instance of the linear programming problem. A solution of an instance of (0.1.46) is one of the following: the statement that _P_ = _{x_ | _Ax < b}_ is empty, the statement that _c_<sup>_T_</sup> _x_ is unbounded over P, or a vector _x* e P_ maximizing _c_<sup>_T_</sup> _x_ over _P._ 

Two problems of a different sort are the following. Suppose a graph G = _(V,E)_ is given, and we ask whether _G_ contains a circuit, or whether G contains a Hamiltonian circuit. The first problem is called the **circuit problem,** the second one the **Hamiltonian circuit problem.** In both cases the open parameter is the graph G, and the answer is not a vector or a statement as in the LP-problem, but just a "yes" or "no" decision.

<!-- page 34 -->

These two problems have natural optimization versions. Namely, suppose in addition to the graph _G = (V,E) a._ "length" or "weight" _ce e Z+_ is given for every edge _e e E._ The problem of finding a circuit such that the sum of the lengths of the edges of the circuit is as small as possible is called the **shortest circuit problem.** The problem of finding a Hamiltonian circuit of minimum total length is called the (symmetric) **traveling salesman problem** (on _G)._ 

To give a formal definition of "problem", we assume that we have an **encoding scheme** which represents each instance of the problem as well as each solution as a string of O's and l's. So mathematically, a problem is nothing else than a subset **n** of {0,1}* x{0,1}*, where {0,1}* denotes the set of all finite strings of O's and l's. Each string _G_ e {0,1}* is called an **instance** or **input** of **n** while a T e {0,1}* with (<r, t) e **n** is called a corresponding **solution** or **output** of IT. We shall assume that, for each instance ae{0,l}*, there exists at least one solution T e {0,1}* such that (O-,T) e EL (Informally, this only means that if, in its natural setting, an instance of a problem has no solution we declare "no solution" as the solution.) 

###### **Algorithms and Turing Machines** 

In many books or papers it suffices to define an **algorithm** as anything called an algorithm by the authors. In our case, however, algorithms using oracles will play a major role. Since this notion is less standard, we have to go into some details. 

Informally, an algorithm is a program to solve a problem. It can have the shape of a sequence of instructions or of a computer program. Mathematically, an algorithm often is identified with some computer model. We want to describe one such model, the **(Mape) Turing machine.** For the reader not familiar with Turing machines it helps to imagine a real-world computer. 

The machine consists of a central unit, _t_ tapes, and _t_ heads, where _t_ is some positive integer. Each head is able to read from and write on its tape. The central unit can be in a finite number of states. A tape is a 2-way infinite string of squares (or cells), and each square is either blank or has "0" or "1" written on it. At a particular moment, each head is reading a particular square of its own tape. Depending on what the heads read and on the state of the central unit, each head overwrites or erases the symbol it has read, possibly moves one square to the left or right, and the central unit possibly goes into another state. 

At the beginning of the computation, the first tape contains the input string and the first head is reading the first symbol on the tape. The other tapes are blank and the central unit is in a special state _B_ called "beginning state". The computation ends when the central unit reaches another special state _E_ called the "end state". At this moment, the first tape contains the result of the computation (blanks are ignored). So a Turing machine can be described formally as a 6-tuple **r** = (*,£,£,<D,¥,E) where: 

- (i) _X is a Unite set_ o/* **states;** 

- (ii) _B9E are special elements ofXf B is the_ **beginning state** _and_ **_E_** _the_ **end state;** 

- (iii) **O** : _X_ x {0, **1,** *}' — **►** _X is the function describing the new state of the central unit;_

<!-- page 35 -->

- (iv) *F : _Xx{0,l,*Y_ -> {0,1,*}' _is the function determining the new symbols written on the tapes;_ 

- (v) S : _X_ x{0,1,*}' -> {0,1,-1 _Y is the function determining the movement of the heads._ 

(Here "*" stands for blank.) Now an algorithm can be considered as nothing else than a Turing machine _T._ It solves problem II c {0,1}* x{0,1}* if, for each string _G_ e {0,1}*, when we give strings _G\_ := _G,G2_ •= 0, • • • > _°t_ := 0 to _T_ with beginning state _B,_ then, after a finite number of moves of the read-write heads, it stops in state £, while "on tape 1" we have a string _G\ = z_ which is a solution of the problem, i. e., (<T,T) G II. 

There are other computer models that can be used to define an algorithm (like the RAM (= random access machine) or the RASP (= random access stored program machine)), but for our purposes - deciding the polynomial-time solvability of problems - most of them are equivalent. 

###### **Encoding** 

It is obvious that, for almost any imaginable problem, the running time of an algorithm to solve a problem instance depends on the "size" of the instance. The concept of "size" can be formalized by considering an **encoding scheme** that maps problem instances into strings of symbols describing them. The **encoding length** or **input** size (or just **length** or size) of a problem instance is defined to be the length of this string of symbols. 

Different encoding schemes may give rise to different encoding lengths. For our purposes, most of the standard encoding schemes are equivalent, and for the generality of our results it is not necessary to specify which encoding scheme is used. However, when using encoding lengths in calculations we have to fix one scheme. In these cases we will use the usual binary encoding - details will be given in Sections 1.3 and 2.1. 

We would like to point out here that the publication of the ellipsoid method put into focus various controversies about which parameters should be counted in the encoding length. In particular, for an instance of a linear programming problem given by a matrix _A e_ Q<sup>mxn</sup> and vectors _b e_ Q<sup>m</sup> , _c e_ Q", the question is whether the number _n_ • _m_ (of variables times constraints) should be considered as the size of the instance, or whether, in addition, the space needed to encode _A, b_ and _c_ should be counted. Both points of view have their merit. They lead, however, to different notions of complexity. 

###### **Time and Space Complexity** 

Given an encoding scheme and an algorithmic model, the **time complexity function** or **running time function** / : N -> N of an algorithm expresses the maximum time _f(n)_ needed to solve any problem instance of encoding length at most _n_ E N. In the Turing machine model "time" means the number of steps in which the machine reaches the end state _E_ from the beginning state _B,_ for a certain input string _G._

<!-- page 36 -->

- 24 Chapter 1. Complexity, Oracles, and Numerical Computation 

Similarly, the **space complexity function** g : N -> N of an algorithm expresses the maximum space _g(n)_ needed to solve any problem instance of encoding length at most _n e_ N. In the t-tape Turing machine model "space" means the maximum length of strings occuring throughout executing the steps on tape i, summed over _i_ = 1 to _t._ 

A **polynomial time (space) algorithm** is an algorithm whose time (space) complexity function _f(n)_ satisfies _f(n) < p(n)_ for all _n_ e N, for some poly­ nomial p. 

The main purpose of this book is to derive - with geometric methods - that many interesting problems can be solved by means of a polynomial time algorithm. There are, however, many problems for which such algorithms are not known to exist, and which appear to be much harder. 

###### **Decision Problems: The Classes** **_P_ and** **_NP_** 

In order to distinguish between "hard" and "easy" problems it is convenient to restrict the notion of problem, and to analyse decision problems only. **Decision Problems** are problems having merely two possible solutions, either "yes" or "no". Decision problems are for instance the circuit problem and the Hamiltonian circuit problem. The class of all those decision problems for which a polynomial time algorithm exists is called the class _&._ 

More exactly, a **decision problem** is a problem **n** such that for each _a e {0,1}*,_ exactly one of (<r,0), (ex, 1) belongs to n, and if (<T,T) e II then _z_ e {0,1}. (0 stands for "no", and 1 for "yes".) The class **_P_** consists of all decision problems that can be solved by a polynomial time algorithm. 

An example of a problem in **_P_** is the circuit problem, since the existence of a circuit in a graph _G_ = _{V ,E)_ can be checked in _0(\E\)_ time by depth-first search. Recall that a function _f(n)_ is 0(g(n)), in words " / is of order g", if there is a constant _c_ such that _\f(n)\ < c\g(n)\_ for all integers _n >_ 0. 

It is by no means the case that all combinatorial problems one encounters are known to be solvable in polynomial time. For example, no polynomial time algorithm is known for the Hamiltonian circuit problem. In fact, it is generally believed that no polynomial time algorithm exists for this problem. Similarly, many other combinatorial problems are expected not to be solvable in polynomial time. Most of these problems have been proved to be equivalent in the sense that if one of them is solvable in polynomial time then the others are as well. In order to sketch the theory behind this, we first describe a class of problems, most probably wider than **_P_** , that contains many of the combinatorial problems one encounters. 

Informally, this class of problems, denoted by **_NP,_** can be defined as the class of decision problems **n** with the following property: 

_If the answer to an instance ofll is in the affirmative, then this fact has a proof of polynomial length._ 

Note that this definition does not require any method for finding the short proof. For example, if a graph is Hamiltonian then somebody may find a Hamiltonian circuit (by pure luck, intuition, or supernatural power) and mark it with a red

<!-- page 37 -->

pencil. This yields a proof that the graph is Hamiltonian, and even if we write out all steps of this proof right from the axioms of set theory, its length is polynomial in the size of the graph. 

The definition of class **_NP_** is nonsymmetric in "yes" and "no" answers. In order to get the point, and thus to see that the definition of **_NP_** is not pointless, the reader is invited to try to see whether for a non-Hamiltonian graph the nonexistence of a Hamiltonian circuit has a proof of polynomial length. 

The example above motivates the following formal definition. **_NP_** consists of all decision problems **n** for which there exists a decision problem E in **_P_** and a polynomial <D such that for each _a e_ {0,1}*, 

(<7,l)en<=>3T e{0,l}* such that (((J,T), 1) **e** Z and encoding length (T) < ^(encoding length (<?)). 

The string _x_ is called a **succinct certificate** for _o._ 

A third equivalent way to define the class **_NP_** is via **nondeterministic polyno­ mial time algorithms;** in fact, this is the definition from which the notation **_NP_** is derived. Roughly speaking, these are algorithms in which "guesses" are allowed, provided the correctness of the guess is verified; e. g., we "guess" a Hamiltonian circuit and then verify in polynomial time that the guess was correct. We shall not, however, go into the details of this definition; the reader may find them in the literature cited above. 

It is clear that **_P_** c **_NP_** . It also appears natural that **_P_** _±_ **_NP_** _,_ since nondeterministic algorithms seem to be more powerful than deterministic ones. However, despite enormous research efforts the problem whether or not **_P_** = **_NP_** is still one of the major open problems in mathematics. 

The problem obtained by negating the question of a decision problem **n** is called the problem **complementary** to FL That is, the complementary problem to II is {(a, 1 — T) I (<T,T) _e_ n } . The class of decision problems that are complementary to problems in a class C of decision problems is denoted by co-C. For example, the class complementary to **_NP_** is the class co _-_ **_NP_** which, e. g., contains as a member the problem "Does a given graph _G_ contain no Hamiltonian circuit?". 

Trivially **_P_** _=_ co- **_P_** , hence **_P_ c** **_NP_** f] co- **_NP_** . The class **_NP_** (1 co _-_ **_NP_** _>_ is of particular importance, since for every problem in this class any answer (positive or negative) to an instance has a proof of polynomial length. Following J. Edmonds these problems are called **well-characterized.** Many deep and wellknown theorems in combinatorics (Kuratowski's, Menger's, Konig's, Tutte's) in fact prove that certain problems are in **_NP_** D co _-_ **_NP_** _._ 

Another outstanding question is whether **_P_** equals **_NP_** _f)_ co- **_NP_** , i. e., can every well-characterized problem be solved in polynomial time. The Farkas lemma (0.1.41) actually yields that the question: "Given a system of linear equations, does it have a nonnegative solution?" is well-characterized. But no polynomial algorithm for this problem was known until 1979, when Khachiyan published his solution using the ellipsoid method. Much of the interest in the ellipsoid method derives from this fact. Several applications of the ellipsoid method treated in this book can be viewed as methods to make use of good characterizations in the design of algorithms.

<!-- page 38 -->

26 Chapter 1. Complexity, Oracles, and Numerical Computation 

It is also unknown whether **_NP_** equals co _-_ **_NP_** _._ Note that **_NP_** ^ co _-_ **_NP_** would imply **_P_** ^ **_NP._** 

###### **1.2 Oracles** 

Informally, we imagine an oracle as a device that solves certain problems for us, i. e., that, for any instance _a,_ supplies a solution T . We make no assumption on how a solution is found. 

An **oracle algorithm** is an algorithm which can "ask questions" from an oracle, and can use the answers supplied. So an oracle algorithm is an algorithm in the usual sense, whose power is enlarged by allowing as further elementary operations the following: if some string _a e_ {0,1}* has been produced by the algorithm, it may "call the oracle II," with input _c,_ and obtain a string T such that (<X,T) e **II,.** A **realization** of an oracle **n** is an algorithm solving (problem) n. 

Mathematically, when working in the Turing machine model, this means that we have to enlarge the concept of Turing machine slightly to that of a (Mape) /c-oracle **Turing machine.** (The reader not familiar with these concepts may view an oracle Turing machine as a (real-world) computer which can employ satelite computers, or as a computer program having access to subroutines.) 

Let ( X , J B , £ , 0 , * P , S ) be a Turing machine with _t_ tapes; the last _k_ of these are called **oracle tapes.** On the oracle tapes special "oracles" for problems ITi, ..., Il/t are sitting. The set _X_ of states contains a special subset {xi, ..., x/J. If the central unit is in state x„ _i e_ {1, ..., _k}9_ then nothing happens to the heads and tapes except that the string _a_ on the j-th oracle tape is erased and (miraculously) replaced by some other string T such that (<r, T) e n,; the string T starts at the position currently read by the corresponding head. 

Note that the _(k_ + l)-tuple _(T;Uu_ ..., _TIk)_ entirely describes the machine. 

We say that such an oracle Turing machine solves problem **n** c {0, l}*x{0,1}* if for each _a e_ {0,1}*, when we give strings _GX_ := cr, _oi_ := 0, ..., _ot_ := 0 to it with beginning state _B9_ then, whatever answers _p_ are given by the oracle when we are in one of the states xi, ..., Xfc, it stops after a finite number of steps in state _E_ with _o\_ = T such that (<T,T) G n. 

###### **The Running Time of Oracle Algorithms** 

The introduction of a running time function for oracle algorithms requires some care. For our purposes, it is convenient to make one general assumption about oracles: 

**(1.2.1) General Assumption.** _We assume that with every oracle we have a polynomial_ O _such that for every question of encoding length at most n the answer of the oracle has encoding length at most_ <£(n). 

This assumption is natural for our purposes, since if an algorithm uses an oracle which produces an exponentially long output, then it would take exponential time just to read the output.

<!-- page 39 -->

Mathematically, this general assumption means that an **oracle** is a pair (IT, $), where _U_ c (0,1}* x{0,1}* and _Q>_ is a polynomial such that for each <r e {0,1}* of encoding length n, say, there is a T **e** {0,1}* of encoding length at most O(n) with (<T,T) e II. 

We define the **number of steps** performed by an oracle Turing machine as the number of interations needed to transform the machine from the beginning state _B_ to the end state £, where a call on an oracle as described above counts as one step. (Reading the answer of an oracle may require more than one step.) 

Let POL define the collections of polynomials _p_ : N -> N. Thus we define the **time complexity function** or **running time function** / : (Nx(POL)*) —► N of a /c-oracle Turing machine (7, 111, ..., 11*) by: _f(n;_ Oi, ..., O*) is the maximum number of steps performed by the Turing machine when giving any input of encoding length at most _n_ to the machine (7\Ili D <t>i, ...,11*0 O*), where O,- := {(CT,T) G {0, 1}*X{0, 1}* | encoding length (T) < ^(encoding length (<r))}. Here the maximum ranges over all possible inputs of encoding length at most n, and over all possible answers given by the oracles (IIi,<I>i), ..., (II*, O*), while executing the algorithm. 

It follows from the General Assumption (1.2.1) by a compactness argument that there are only a finite number of possible runs of the algorithm for any given input. Hence the "maximum" in the definition of / is finite. 

An oracle algorithm is called **oracle-polynomial,** or just **polynomial** if, for each fixed d>i, ...,<Dfc e POL, the function _f(n,Q>\,_ ...,<!>*) is bounded by a polynomial in _n._ 

So if we substitute each problem II, in a polynomial time oracle Turing ma­ chine _T_ by a polynomial time algorithm, we obtain a polynomial time algorithm for the problem solved by _T._ 

###### **Transformation and Reduction** 

Suppose we have two decision problems II and II' and a fixed encoding scheme. A **polynomial transformation** is an algorithm which, given an encoded instance of II, produces in polynomial time an encoded instance of IT such that the following holds: For every instance _a_ of II, the answer to _a_ is "yes" if and only if the answer to the transformation of _o_ (as an instance of II') is "yes". Clearly, if there is a polynomial algorithm to solve IT then by polynomially transforming any instance of II to an instance of II' there is also a polynomial algorithm to solve II. 

Optimization problems are of course not decision problems. But we can associate decision problems with them in a natural way. Assume a maximization (or minimization) problem, e. g., a linear program, is given. Then we introduce an additional input _Q_ e Q and ask "Is there a feasible solution (e. g., to the LP) whose value is at least (or at most) _QT._ Supposing there is a polynomial algorithm to solve the optimization problem, we can solve the associated decision problem in the following way. We first compute the optimal solution and its value, then we compare the optimal value with the bound _Q_ and hence are able to solve the decision problem in polynomial time.

<!-- page 40 -->

Conversely, one can often use a polynomial time algorithm for the associated decision problem to solve a given optimization problem in polynomial time. For example, consider the traveling salesman (optimization) problem and its decision version. Let 5 and _t_ be the smallest and largest numbers occuring as edge lengths, respectively. Since every tour contains exactly _n_ = _\V\_ edges, the shortest tour cannot be shorter than _ns_ and cannot be longer than _nt._ Suppose now there is a polynomial time algorithm for the traveling salesman decision problem, then we can ask whether there is a tour of length at most _n(t — s)/2._ If this is the case we ask whether there is a tour of length at most _n(t_ — s)/4; if not we ask whether there is a tour of length at most _3n(t —_ s)/4, and continue by successively halving the remaining interval of uncertainty. Since the optimum value is integral, the decision problem has to be solved at most [log2(n(t — s))] + 1 times. Hence, if the traveling salesman decision problem could be solved in polynomial time, the traveling salesman (optimization) problem could be solved in polynomial time with this so-called **binary search method.** 

The polynomial transformation and the binary search method described above are special cases of a general technique. Suppose **n** and n' are two problems. Informally, a **polynomial time Turing reduction** (or just **Turing reduction)** from **n** to IT is an algorithm _A_ which solves **n** by using a hypothetical subroutine _A'_ for solving _Tl_<sup>_f_</sup> such that, if _A'_ were a polynomial time algorithm for IT, then _A_ would be a polynomial time algorithm for II. 

More precisely, a **polynomial time Turing reduction** from **n** to _H_<sup>_f_</sup> is a poly­ nomial 1-oracle Turing machine _(T;Yi_<sup>_r_</sup> _)_ solving n. If such a reduction exists, we say that **II** can be **Turing reduced** to IT. 

Now we can state some more notions relating the complexity of one problem to that of others. 

###### **_NP_ -Completeness and Related Notions** 

COOK (1971) and KARP (1972) introduced a class of decision problems which are in a well-defined sense the hardest problems in **_NP_** _._ We call a decision problem **n** **_NP_ -complete** if **II** e **_NP_** and if every other problem in **_NP_** can be polynomially transformed to n. Thus, every **_NP_** -complete problem II has the following property: If II can be solved in polynomial time then all **_NP_** _-_ problems can be solved in polynomial time, i. e., if II is **_NP_** -complete and if _He_ **_P_** then **_P_** = **_NP_** _._ This justifies saying that **_NP_** -complete problems are the hardest **_NP_** -problems. The Hamiltonian circuit problem, for instance, is known to be **_NP_** -complete, and in fact, many of the natural problems coming up in practice are **_NP_** -complete - see GAREY and JOHNSON (1979) and the ongoing "^^-Completeness Column" of D. S. Johnson in the Journal of Algorithms for extensive lists of **_NP_** -complete problems. 

The main significance of the notion of **_NP_** -completeness is that it lends a mathematically exact meaning to the assertion that a certain problem is "hard". But the fact that **_NP_** -complete problems exist also suggests a way to standardize problems in **_NP:_** we may consider every problem in **_NP_** as a special case of, say, the Hamiltonian circuit problem. The usefulness of such a standardization depends on whether or not the natural special features of various problems in

<!-- page 41 -->

**_NP_** are translated into manageable properties by the reductions. So far, the most succesful **_NP_** -complete problem used for such standardization has been the integer programming problem. Various combinatorial problems (e. g., matching, stable set, matroid intersection, etc.), when reduced to integer programming problems, give rise to polyhedra having good properties from the point of view of integer programming. _Polyhedral combinatorics_ is the branch of combinatorics dealing with such questions; this will be our main approach to combinatorial optimization problems in the second half of the book. 

A problem **n** is called **_NP_** -easy ("not more difficult than some problem in **_NP'_** _')_ if there is a problem IT _e_ **_NP_** such that **n** can be Turing reduced to IT. A problem IT is called **_NP_ -hard** ("at least as difficult as any problem in **_NP_** _")_ if there is an **_NP_** -complete decision problem IT such that IT can be Turing reduced to FT The discussion above shows, for instance, that the traveling salesman problem is **_NP_** -easy, and also, that optimization problems are **_NP_** _-_ hard if their associated decision problems are **_NP_** -complete. In particular, the traveling salesman problem is **_NP_** -hard. 

An optimization problem that is both **_NP_** -hard and **_NP_** -easy is called **_NP_** _-_ **equivalent.** By definition, if **_P_** _=/=_ **_NP_** then no **_NP_** -hard problem can be solved in polynomial time, and if **_P_** _=_ **_NP_** then every **_NP_** -easy problem can be solved in polynomial time. Therefore, any **_NP_** -equivalent problem can be solved in polynomial time if and only if **_P_** = **_NP._** 

Since we do not want to elaborate on the subtle differences between the various problem classes related to the class **_NP_** we shall use the following quite customary convention. In addition to all decision problems that are **_NP_** -complete, we call every optimization problem **_NP_ -complete** for which the associated decision problem is **_NP_** -complete. 

To close this section we would like to remark that Turing reductions will be the most frequent tools of our complexity analysis. We shall often show that a polynomial algorithm _A_ for one problem implies the existence of a polynomial time algorithm for another problem by using _A_ as an oracle. 

###### **1.3 Approximation and Computation of Numbers** 

The introduction to complexity theory in the foregoing two sections has made some informal assumptions which we would like to discuss now in more detail. One important assumption is that all instances of a problem can be encoded in a finite string of, say, 0's and l's. 

###### **Encoding Length of Numbers** 

For integers, the most usual encoding is the binary representation, and we will use this encoding, unless we specify differently. To encode an integer _n =£_ 0, we need one cell (or bit) for the sign and |"log2(M + 1)1<sup>cells f o r t h e</sup> {°> l}-string of the binary representation of its absolute value. For 0, only one cell is needed.

<!-- page 42 -->

30 Chapter 1. Complexity, Oracles, and Numerical Computation Hence, the space needed to encode an integer is 



and we call _(n)_ the **encoding length** (or the **input** size or just size) of _n._ If we say that an algorithm computes an integer, we mean that its output is the binary encoding of this integer. 

Every rational number _r_ can be written uniquely as _p/q_ with _q >_ 0 and _p_ and _q_ coprime integers; so the space needed to encode _r_ is 



and we call this the **encoding length** of r. Similarly, if _x_ is a rational vector or matrix then the **encoding length** _(x)_ is defined as the sum of the encoding lengths of its entries. If _a_<sup>_T_</sup> _x < b_ is an inequality with a e Q " and 5 e Q then we say that _(a)_ + _(b)_ is the **encoding length of the inequality;** and the **encoding length of an inequality system** is the sum of the encoding lengths of its inequalities. To shorten notation, for any sequence _audi,_ ..., _an_ of matrices and vectors, we will write (ai, ..., _an)_ to denote the sum of the encoding lengths of _a\9_ ..., _an._ In particular, we write _(A,b9c)_ to denote the **encoding length of the linear program** max{c<sup>r</sup> x | _Ax < b}._ 

There are some useful relations between encoding lengths and other functions of vectors and matrices. 

(1.3.3) **Lemma.** 



**Proof,** (a) follows directly from the definition. To prove (b), let _x = (xu_ ..., _*n)_<sup>_T_</sup> _._ By (0.1.6) ||x|| < _\\x\\{._ Then by (a) 



To prove (c), let _du .-.,dn_ be the rows of _D._ Then by Hadamard's inequality (0.1.28) and (b): 



**a**

<!-- page 43 -->

**Proof,** (a) is trivial. The second statement of (b) follows immediately from (1.3.3) (c). To prove the first statement of (b), let _D_ = _(Pij/qij)ij=\,...,n_ be such that _ptj_ and _qij >_ 1 are comprime integers for _ij —_ 1,..., _n._ The same argument as in the proof of Lemma (1.3.3) shows that 



Let _Q = Y[lj=i qtj._ Then detD = _(Q_ detD)/g, where _Q_ detD and _Q_ are integers. Hence 







(a) _Prove that for any z\,_ . . . , z „ e Z : 



- (b) _Prove that for any ru_ ..., _rn e_ Q: 



- (c) _Show that the coefficient 2 in Lemma_ (1.3.4) (b) _and in_ (b) _above cannot be repfaced by any smafler constant._ 

- (d) _Prove that if A e_ Q<sup>nx</sup> " _is nonsingular then_ 



(e) _Prove that if A e <Qf"*_<sup>_n_</sup> _, B e_ Q"<sup>xp</sup> _then_ 



**□**

<!-- page 44 -->

###### **Polynomial and Strongly Polynomial Computations** 

We will now discuss our model of computing with numbers in more detail. We assume that every integral or rational number is represented in binary notation in the way described above. Then, in the Turing machine model, an arithmetic operation like addition of two integers takes a number of steps (moves of the read-write head) which is bounded by a polynomial in the encoding lengths of the two integers. Unless we state a different model we mean this model of computation throughout the book. 

It is often more natural and realistic (cf. real-life computers) to consider the **elementary arithmetic operations:** 

addition, subtraction, multiplication, division, comparison, 

rather than the number of moves of a head of some fictitious Turing machine, as one step. If we count elementary arithmetic operations, we say that we analyse an algorithm in the **arithmetic model.** For instance, computing the product of two nxn-matrices in the standard way takes 0(w<sup>3</sup> ) steps in the arithmetic model, while in the Turing machine model its running time depends on the encoding lengths of the entries of the matrix. In the arithmetic model, the **encoding length** of an instance of a problem is the number of numbers occuring in the input (so we do not count the encoding length of the input numbers). If the input has some nonnumerical part (e. g., a graph or a name) we assume that it is encoded as a {0, l}-sequence. Each entry of this sequence is considered a number. Correspondingly, we consider nonnumeric steps in the algorithm (like setting or removing a label, deleting an edge from a graph) as arithmetic operations. 

The running time of an algorithm may be bounded by a polynomial in the Turing machine model but not in the arithmetic model, and vice versa. For instance, the well-known Euclidean algorithm to compute the greatest common divisor of two integers runs in polynomial time in the Turing machine model but not in the arithmetic model. On the other hand, the algorithm that reads _n_ numbers and computes _2_<sup>_2_</sup> _"_ by repeated squaring is polynomial in the arithmetic model but not in the Turing model since the number of digits of the result is exponentially large. 

It is easy to see that the elementary arithmetic operations listed above can be executed on a Turing machine in polynomial time. Using this we can further develop the idea of counting arithmetic operations (instead of moves of a readwrite head) if we supplement it by verifying that the number of digits of the numbers occuring during the run of the algorithm is bounded by a polynomial in the encoding length. Then, of course, a polynomial number of arithmetic operations can be executed in polynomial time on a Turing machine. 

We say that an algorithm runs in **strongly polynomial time** if the algorithm is a polynomial space algorithm and performs a number of elementary arithmetic operations (addition, subtraction, multiplication, division, comparison) which is bounded by a polynomial in the number of input numbers. So a strongly polynomial algorithm is a polynomial space algorithm (in our standard Turing machine model) and a polynomial time algorithm in the arithmetic model. The

<!-- page 45 -->

notion of strong polynomiality involves some subtleties which we will discuss in more detail now. 

Since the definition of strong polynomiality mixes the arithmetic and the Turing model in some sense we have to make precise how numbers and the results of arithmetic operations are encoded. Let us begin with integers. Integers are encoded in the usual binary notation. Adding, subtracting, multiplying and comparing two integers does not cause any problems. However, we have to specify what dividing two integers means. There are at least four alternatives to define the result of the division "a : 6" for _a, b e Z, b ^_ 0: 

- the rational number _a/b,_ 

- the rational number _a/b,_ and if it is known in advance that _a/b_ is an integer, the integer _a/b,_ 

- the rational number _a/b,_ and if _a/b_ is an integer, the integer _a/b_ (so this operation involves a routine testing whether _b_ divides _a),_ 

- the integer _[a/b\_ (this is equivalent to division with remainder). 

We reduce the arithmetic for rational numbers to that for integers by setting 



It is important to note that in this model of computation we do not assume that a rational number is represented in coprime form. The reason is that a rational number, for instance coming up as a result of a computation as above, may not be in its coprime form. To bring it into coprime form is a polynomial but not a strongly polynomial procedure. 

The four versions of division of integers mentioned above lead to increasingly more powerful models of computation. However, it has to be pointed out that a strongly polynomial algorithm - using any of these kinds of division - is always a polynomial time algorithm in the Turing machine model. 

We regard the first version of division as too weak. Namely, consider the following example. Given _a_ e _TL, a =fi_ 0, square _a/a_ repeatedly to obtain _a_<sup>_2_</sup> _"/a_<sup>_2_</sup> _"._ Even though the result is just 1, the first version of division does not allow us to get rid of many factors of _a._ Throughout the book we will adopt the second notion of division. It will allow us to turn most of the polynomial time algorithms (in the Turing machine sense) into strongly polynomial ones. However, there are a few examples where we could obtain a strongly polynomial algorithm only in the sense of making use of the fourth version of division. On the other hand, we will describe a number of strongly polynomial algorithms which could be described in such a way that no multiplication or division is performed at all. 

###### **Polynomial Time Approximation of Restf Numbers** 

Since there is no encoding scheme with which all irrational numbers can be represented by finite strings of O's and l's it is customary to accept only rational

<!-- page 46 -->

34 Chapter 1. Complexity, Oracles, and Numerical Computation 

numbers as inputs or outputs of algorithms. It will, however, be convenient to speak about certain irrational numbers as inputs and outputs. This is done by making use of the fact that irrational numbers can be approximated by rationals. To make this precise, we have to discuss how errors of approximations can be measured. 

We say that a rational number r approximates the real number p with **absolute error** _e >_ 0 if 

**_\p-r\<£_** 

holds, and we say that a rational number r approximates p with **relative error** £ > 0 i f 

_\p-r\<e\p\._ 

These two kinds of error measurements are in general not equivalent. In particular, statements about relative errors are very sensitive with respect to addition of constants, while statements about absolute errors are sensitive with respect to multiplication by constants. 

Given some input, we shall say that a real number p is **polynomially com­ putable with absolute (relative) error** from this input if for every rational _s >_ 0 a rational number _r_ can be computed in time polynomial in the encoding length of the input and in (e) that approximates p with absolute (relative) error _e._ An algorithm accomplishing this will be called a **polynomial computation algorithm with absolute (relative) error.** 

We now want to show that a polynomial computation algorithm with relative error can be used to obtain a polynomial computation algorithm with absolute error. Suppose we have a polynomial computation algorithm _A_ which guarantees a relative error and we want to find a polynomial computation algorithm _B_ which guarantees an absolute error. Assume _e >_ 0 is the absolute error we want to achieve. Then we call _B_ with relative error _S\_ := 1/2 and obtain a rational number n satisfying _\p — r\\ < \\p\,_ and hence _\p\ < 2\r\\._ If _r\_ = 0, then p = 0 and we are finished. Since _B_ is a polynomial computation algorithm, _(r\)_ is bounded by a polynomial of the original encoding length. Now we run _B_ again with relative error _62_ := fi/(2|ri|) which yields a rational number _r2_ satisfying _\p — r2\ <_ £|p|/(2|ri|) < £ and obtain the desired polynomial computation with absolute error _e._ 

The reverse implication is not true in general: small numbers cause problems. If we assume, however, that p is nonzero and that a positive lower bound on _\p\_ can be computed in polynomial time, say 0 < _b <_ |p|, then the existence of a polynomial computation algorithm _A_ with absolute error implies the existence of a polynomial computation algorithm _B_ with relative error as follows. We simply call _A_ with absolute error _5_ := _eb_ and obtain a rational number _r_ satisfying _\p-r\<sb<s\p\._ 

From now on we call a real number p **polynomially computable from a given input** if it is polynomially computable with relative error. This is equivalent to the existence of a polynomial computation algorithm with absolute error, together with a polynomial auxiliary algorithm that determines whether or not p = 0 and if not, computes a positive lower bound for |p|. In fact, it suffices to have a polynomial auxiliary algorithm that computes a positive rational _b_ such that

<!-- page 47 -->

either _p_ = 0 or _\p\ > b._ Then whether or not _p_ = 0 can be decided by running the computation algorithm with absolute error _b/3._ 

If the number _p_ to be computed is known to be an integer, then the existence of a polynomial computation algorithm with absolute error (and hence with relative error) means that _p_ can be computed exactly in polynomial time. We only have to run the algorithm with absolute error 1/3 and round the result to the nearest integer. 

More generally, if _p_ is a rational number polynomially computable from a given input and an upper bound for its denominator can be polynomially computed, then _p_ can be computed exactly in polynomial time. This can be done in a manner similar to that above, but for the final rounding one must use the technique of continued fractions - see Section 5.1. 

Sometimes an approximation algorithm with relative error _a_ can be obtained whose running time is bounded by a polynomial in 1/e (but not necessarily in (g)) and the encoding length of the original input. Such an algorithm is called a **fully polynomial approximation algorithm** (or **scheme).** An even weaker notion is an algorithm that is polynomial in the original encoding length for every fixed _s >_ 0. Such an algorithm is called a **polynomial approximation algorithm** (or **scheme).** 

An integer (depending on some input) for which a fully polynomial approx­ imation algorithm exists is not necessarily computable in polynomial time (at least if ^ ^ _JV&>)._ In fact, a fully polynomial approximation algorithm exists for the ^T^-complete knapsack problem (IBARRA and KIM (1975)). We remark that the well-known Agmon-Motzkin-Schonberg relaxation method yields a fully polynomial approximation algorithm, but not a polynomial algorithm, for the optimum value of a linear program. 

If _p_ is a real number for which upper and lower bounds are polynomially computable, and if we have a polynomial time algorithm to decide whether or not a rational number _r_ is smaller than _p,_ then binary search can be used to obtain a polynomial computation algorithm with absolute error for _p._ (The simple-minded way of finding an approximation of _p_ with absolute error _s_ by searching the given interval in steps of length _e_ would yield just a fully polynomial approximation algorithm.) 

As an illustration we mention that to approximate the irrational number 



by the partial sums is a fully polynomial approximation algorithm (the absolute error of the sum of the first _k_ terms is about l/(2/c<sup>2</sup> )). However, if we use the expansion 



due to R. Apery - see VAN DER POORTEN (1979) - then we get a polynomial computation algorithm. The difference between these two notions is illuminated by the fact that, to obtain the above 10 digits behind the point, about 100,000

<!-- page 48 -->

36 Chapter 1. Complexity, Oracles, and Numerical Computation terms of the first expansion have to be added up, while only 14 terms of the second suffice. 

###### **1.4 Pivoting and Related Procedures** 

We shall now describe four fundamental matrix manipulation algorithms in linear algebra, linear programming, and number theory, and we shall prove that three of them have polynomial running time. The running time analyses of these algorithms will show some of the basic techniques used in the sequel. 

###### **Gaussian Elimination** 

Perhaps the most frequently used algorithm in linear algebra is the Gaussian elimination method. This algorithm is mainly employed for solving linear equa­ tions but it can also be viewed as a method that transforms a matrix into some "canonical" form. It consists of a successive application of an iteratively applied forward step and an iteratively applied backward step. Let us describe it as a matrix manipulation algorithm. 

Suppose an mxn-matrix _A_ is given. We would like to transform _A_ into an mxn-matrix of the following form 



where A is a diagonal _r_ x r-matrix and _r_ is the rank of _A,_ using the following operations only: 



The Gaussian elimination method works as follows. For any given mxn-matrix _A,_ we first find matrices _AQ,A\,_ ..., _Ar_ where each of the matrices _Ak,_ 0 < _k <_ r, has the form 



and where _B_ is a nonsingular upper triangular /cx/c-matrix. We start with _A$_ := _A_ (so _B_ is an empty matrix). The matrix _A^+i_ is determined from _Ak_ in the following way : 

**(1.4.4) Forward Step.** _Given a matrix Ak of form_ (1.4.3), _choose a nonzero element ofD, called the_ **pivot element,** _and permute the rows and columns of Ak so that this pivot element is &\\. Now add multiples of the first row ofD to the_

<!-- page 49 -->

**1.4 Pivoting and Related Procedures 37** 

_other rows ofD in such a way that d\\ becomes the only nonzero element in the first column ofD. So_ 



_The resulting matrix is called Ak+\._ 



The Forward Step (1.4.4) is applied until _D_ contains no nonzero element. So the last matrix, say _Ar,_ in this sequence has the form _Ar_ = f J, with _B_ an upper triangular rxr-matrix. It is obvious that _r_ is the rank of _A._ 

Now we go backwards. Starting with _Er_ := _Ar,_ matrices £ r,£ r_i, ..., £0 are determined which have the form 

(1.4.5) 

such that _B_ is a nonsingular upper triangular /cx/c-matrix and A is a diagonal (r — _k)x(r_ — /c)-matrix. Given the matrix _Ek,_ the matrix _Ek-\_ is determined with the following procedure. 

**(1.4.6) Backward Step.** _Add multiples of the h-th row of Ek to the other rows ofEk so that bkk will be the only nonzero entry in the h-th column of Ek. The matrix obtained in this way is called_ E/c-iD 

After _r_ applications of the Backward Step (1.4.6) we obtain the matrix £0 which - by construction - is of form (1.4.1). 

It is obvious from the descriptions of the Forward Step (1.4.4) and the Backward Step (1.4.6) that the number of elementary arithmetic operations (additions, subtractions, multiplications, divisions, comparisons) of the method is bounded by a polynomial in _n_ and _m._ For instance, if _n_ = m, then _(9(n_<sup>_2_</sup> _)_ divisions and _&(n_<sup>_3_</sup> _)_ additions and multiplications have to be performed. To show polynomiality, one only has to prove that none of the numbers calculated during the execution of the algorithm becomes too large. This has been done by EDMONDS (1967b)). In fact, Edmonds showed that Gaussian elimination is strongly polynomial in the sense described in Section 1.3. To be precise, we have to specify in which form the rational numbers occuring are stored and which divisions are carried out as integer divisions (recall the four divisions "a : _b_<sup>_n_</sup> mentioned in 1.3). 

One version would be to present each rational number in its coprime form and bringing each update into this form. This procedure is not strongly polynomial, but polynomial as will follow from the discussion below. Another possibility is to store each rational number in the form it is computed. This is polynomial in the arithmetic model but it leads to an exponential growth in the encoding lengths. 

To see this, let us assume that the initial matrix _A_ is an integral nxn-matrix. (If _A_ is not integral, we multiply all entries of _A_ by the product of the denominators

<!-- page 50 -->

38 Chapter 1. Complexity, Oracles, and Numerical Computation 

of all entries.) After the Ac-th step, the entries _dy_ of the (n — _k) x (n_ — _k)_ -matrix _D_ in (1.4.3) can be represented in the form 



where g<sup>(/c)</sup> is a common denominator for all _dy._ The update formula in (1.4.4) yields that we can take 



These formulas are not good for our purposes. Namely if we start the procedure with the ttxn-matrix _A_ with 2's on the main diagonal, l's below the main diagonal, and O's above the main diagonal and we always pivot on the elements of the main diagonal then, for _k =_ 0,1, ..., _n —_ 1, we get 



Clearly, it takes exponential space to represent these numbers in binary. 

To achieve strong polynomiality we use a third way of encoding the rationals occuring. This is based on an analysis of the update formula. We assume - as stated before - that _A_ is an integral mxn-matrix. For _k =_ 0,1, ..., _m_ — 1, we write each entry _dy_ of _D -_ see (1.4.3) - in the form 



where _q^_ = detiJ. We claim that _p\9_ and _q^_ are integers, in fact, they are subdeterminants of _A._ Let us assume for simplicity that we have pivoted along the first fc elements of the main diagonal. Setting _K_ := {1, ...,fc}, / := {1, ..., _k,k + i}9 J_ := {1, ..., _k,k_ +7}, we see that _(Ak)KK = B_ and that _(Ak)u_ is an upper triangular matrix with the entry _dy_ of _D_ in the lower right hand corner. Thus 



Now recall that the determinant of a matrix does not change if a multiple of one row is added to another. Since _Ak_ arises from _A_ by adding multiples of the first _k_ rows of _A_ to the other rows of _A,_ we observe that _dct(Au)_ = _dct((Ak)u)_ and **_det(AKK) = det((Ak)KK)_ hold. Therefore** **_pf =_ det(A7J) and** **_q™ = det(AKK),_** and hence 



By Lemma (1.3.4), the encoding of _dtj_ as the ratio of _p^_ and _q^_<sup>_k)_</sup> takes only polynomial space. Hence the coprime representation of _dy_ takes only polynomial

<!-- page 51 -->

**1.4 Pivoting and Related Procedures 39** 

space, and therefore the version of the forward step using coprime representations of all rationals can be executed in polynomial time. 

Now we show that, using representation (1.4.7), the updates can be performed in strongly polynomial time. In fact, an easy computation shows that the update formulas are the following 



Since we know from the above discussion that _p\j_<sup>_+1)_</sup> is an integer, we can obtain it by an integer division. 

To analyse the Backward Step (1.4.6), view _Ek,_ 0 < _k < r,_ as a matrix of form (1.4.5). Subdivide the matrix _Ar_ accordingly, say 



Z?i and £3 are upper triangular matrices of order _kxk_ and (r — _k)_ x (r — k), respectively. Note that by construction _B\ = B,_ and that the diagonal entries of #3 are the same as those of A. So - by the previous part of the proof - we only have to show that the entries of C and _D_ are small. Let us write the r — _k_ executions of the Backward Step (1.4.6) to obtain _Ek_ from _Ar = Er_ in compact matrix form. We see that 



and so C = Ci _—B2B^_<sup>_X_</sup> _C\, D = ABJ_<sup>_1_</sup> _C2-_ Since £2, £3, _C\_ and _C2_ are submatrices of _Ar_ their encoding lengths are bounded by a polynomial in _(A)._ The same holds for _A_ as remarked above. Since the entries of the inverse of a matrix are quotients of subdeterminants of the original matrix, we can conclude that the encoding length of each entry of _B^_<sup>_1_</sup> is bounded by a polynomial in _(A) -_ see also (1.3.5) (d). Therefore, the encoding lengths of _C_ and _D_ are bounded by a polynomial in _(A)._ This shows that the backward step can be performed in polynomial time using coprime representation for all rationals occuring. By a similar analysis as carried out above for the forward step, one can show that the backward step can also be executed in strongly polynomial time. Thus we have Edmonds' theorem: 

**(1.4.8) Theorem.** _For any rational mxn-matrix A, the Gaussian elimination me­ thod (using coprime representation of rationals) runs in time polynomial in (A). There is a representation scheme for rationals so that the Gaussian elimination method runs in strongly polynomial time._ □

<!-- page 52 -->

- 40 Chapter 1. Complexity, Oracles, and Numerical Computation 

Let us remark that the general results of STRASSEN (1973) for eliminating division imply that det _A_ can be computed in strongly polynomial time without any division - see also BERKOWITZ (1984). 

The fact that Gaussian elimination runs in polynomial time implies the polynomial time solvability of a number of basic problems in linear algebra. In fact, (1.4.8) shows that these problems are also solvable in strongly polynomial time. 

- **(1.4.9) Corollary.** _There are strongly polynomial algorithms for the following problems:_ 

- (a) _finding a solution of a rational equation system Ax = b,_ 

- (b) _determining the rank of a rational matrix,_ 

- (c) _determining the determinant of a rational matrix,_ 

- (d) _determining the inverse of a nonsingular rational matrix,_ 

- (e) _testing whether m given rational vectors are linearly independent_ □ 

###### **Gram-Schmidt Orthogonalization** 

The forward step of the Gaussian elimination method transforms a given nonsingular matrix into an upper triangular matrix, using only row operations. We briefly mention another very useful algorithm, the **Gram-Schmidt orthogonaliza­ tion procedure,** which transforms any nonsingular matrix into one whose column vectors are orthogonal, using only column operations. 

If _(b\,_ ..., _bn)_ is an ordered basis of R<sup>n</sup> then its **Gram-Schmidt orthogonal­ ization** _(b],_ ...,£*) is another ordered basis of R" defined by the recurrence 



This formula implies that, for every _j e_ {1, ..., «}, the vectors _b\, -,bn_ and _b\, ...,b*n_ span the same subspace of R" and that fc*+1 is the "component" of b/+i orthogonal to this subspace. For orthogonal vectors, the Hadamard inequality (0.1.28) holds with equality, and thus 

||6;i|-...-||6;i| = |det(6;, ...,6;)l = ldet(6i, ...,fc„)|, 

where the last equation follows from the fact that _b\9 ...,b*n_ is obtained from _b\9 ...,bn_ by column operations. In fact, observe that, to obtain _(b\, ...,b*n)_ from _(b\,_ ..., _bn),_ a multiple of a column is only added to a column with larger index. Moreover, it is also trivial from the definition that each vector _bj_ can be expressed as a linear combination of the vectors _b\, ..._ , _b*_ as follows: 



and that in this formula % = 1. 

The running time analysis of the Gram-Schmidt orthogonalization procedure is similar to that of the Gaussian elimination method and is omitted here. Gram-Schmidt orthogonalization will be used in Section 5.3.

<!-- page 53 -->

1.4 Pivoting and Related Procedures 41 

###### **The Simplex Method** 

The simplex method for solving linear programs, due to DANTZIG (1951), is one of the backbones of mathematical programming. It is usually described for linear programs in so-called **standard form:** maxc<sup>r</sup> x, _Ax = b, x >_ 0. We will outline it for linear programs of the form 



Let us assume first that _A_ has full column rank. In this case the polyhedron _P = {x_ | _Ax < b}_ has a vertex. Now, roughly speaking, the simplex method starts at a vertex of _P_ and checks whether there is an edge containing this vertex along which the objective function can be increased. If this is not so, the current vertex is an optimum solution of (1.4.10). If there are such edges, we go in the direction of one of these edges. Either we find a new vertex, in which case we repeat the procedure, or the edge is infinite, in which case (1.4.10) is unbounded. The technical problem is to identify edges along which the objective function can be increased. We describe how this can be done. 

Let us call every row index set / of cardinality _n_ for which _A{._ is a basis of _A_ and _Aj}bi_ satisfies _Ax < b_ a **basic feasible index** set. We know that for every vertex _v_ of _P_ there is at least one basic feasible index set / such that _v = Aj}bj._ Instead of creating a sequence of vertices as described above, the simplex method constructs a sequence /i,/2,... of basic feasible index sets. In the corresponding sequence _AJ^bi^Aj^bi^..._ of vertices of _P_ two consecutive vertices of this sequence need not be different. 

We now describe one iteration of the simplex method. Suppose we have a basic feasible index set / with corresponding vertex Calculate 



Note that _u_ is an w-vector indexed by /. We distinguish two cases. 

**Case** 1. _u >_ 0. Then _v_ is an optimum solution of (1.4.10) because for each _x_ satisfying _Ax < b_ we have 



Case 2. _u £_ 0. Choose _i e I_ such that u2 < 0. Define the following "direction" 



where _et_ is the unit basis vector in IR<sup>7</sup> with 1 in coordinate _i._ Let A* be the largest real number _X_ so that

<!-- page 54 -->

**42 Chapter 1. Complexity, Oracles, and Numerical Computation** 

Case 2a. _X*_ is finite. This is equivalent to: _Ad £_ 0. Clearly, _k*_ can be computed as follows: 



Let this minimum be attained at index _k._ Note that _k £ I_ because _A\A_ = —e, < 0. As new basic feasible index set we choose _V \— (I \ {i})_ U {&}, which corresponds to the vertex _v'_ := _v_ + AV. We replace / by /' and repeat the iteration. Case 2b. _k*_ is infinite. This is equivalent to: _Ad_ < 0. So d belongs to the recession cone of _P_ and, moreover, 



Thus the objective function can be increased along _d_ to infinity which shows that (1.4.10) is unbounded. 

It can be proved that by appropriately choosing indices _i_ and _k_ (such choices are called **pivoting rules)** this method terminates. For instance, BLAND (1977) proved that the pivoting rule "always choose the smallest _i_ such that w, < 0 and the smallest _k_ attaining the minimum in (1.4.13)" guarantees finite termination. This finishes the description of the simplex method. 

Unfortunately, for almost all known pivoting rules, sequences of examples have been constructed - see for instance KLEE and MINTY (1972) - such that the number of iterations is exponential in _n_ -f _m._ No pivoting rule is known - to date - to yield a polynomial time method. In practice, however, the simplex method turns out to be very fast. Moreover, BORGWARDT (1982) proved that in a certain natural probabilistic model and with the so-called "Schattenecken" pivoting rule, the expected running time of the simplex method is polynomial - see also SMALE (1983). 

The observed practical success of the simplex method is based on skillful pivoting rules which empirically lead to small numbers of iterations and on the fact that each iteration can be performed efficiently. Note that the total work of one iteration is dominated by the determination of the inverse matrix _Aj}_ . This inverse, however, does not have to be computed from scratch in each iteration. The inverse _AT,]_ needed in the next iteration can be computed from the inverse _AJ*_ of the previous iteration with a simple **pivoting** operation, namely we have 



These updates can be executed in practice very efficiently. 

We still have to show how the assumptions we made for describing the simplex method can be achieved. To check whether the matrix _A_ in (1.4.10) has full column rank, we use Gaussian elimination. If rank(v4) < _n_ we check whether _c_ is a linear combination of the rows of _A_ by solving the equation system _A_<sup>_T_</sup> _k = c._

<!-- page 55 -->

1.4 Pivoting and Related Procedures 43 

If this system has no solution then (1.4.10) has no optimal solution. Otherwise we can delete some columns of _A_ and the corresponding components of _c_ to obtain an equivalent linear program with a constraint matrix of full column rank. So this preprocessing can be done with methods based on Gaussian elimination. 

If we do not have an initial basic feasible index set, we proceed as follows. We add one new variable _X_ and consider the following linear program 



An initial basic feasible index set for this program is easily found: take an arbitrary basis _AK._ of _A_ and set / := _K_ U _{m_ + 1}. The basic feasible solution corresponding to / is the zero vector. Next solve (1.4.15) with the simplex method. If the optimum value of (1.4.15) is 0, (1.4.10) has no solution. Otherwise the optimum value is 1. Let, in this case, J be the final basic feasible index set, and let _(v_<sup>_T_</sup> _, \)_<sup>_T_</sup> be the corresponding optimum solution. Set _K := I \ {m_ + 2}; then _AK._ is a basis of _A._ Clearly, _AK.v = b&_ and _Av < b;_ hence _K_ is a basic feasible index set that can be used as the initial basic feasible index set for solving (1.4.10) with the simplex method. 

###### **Computation of the Hermite Normal Form** 

We shall now describe some results and a pivoting algorithm from elementary number theory that are useful in integer linear programming. 

A rational _m_ x n-matrix of rank _m_ (i. e., of full row rank) is said to be in **Hermite normal form** if it has the form _(B_ 0) where _B_ is a nonsingular, lower triangular, nonnegative matrix in which each row has a unique maximum entry, and this entry is on the main diagonal of _B._ Usually, the Hermite normal form is only defined for integral matrices, but for our purposes it is more appropriate to work with this more general definition. 

We shall now discuss whether and, if so, how matrices of full rank can be brought into Hermite normal form and what properties this normal form has. Let us call the following operations on a matrix **elementary column operations** : 

- (1.4.16) (i) exchanging two columns , (ii) multiplying a column by — 1 , 

(iii) adding an integral multiple of one column to another column . 

The next result is due to HERMITE (1851). 

**(1.4.17) Theorem,** (a) _Every rational matrix A of full row rank, can be brought into Hermite normal form by a series of elementary column operations_ (1.4.16). (b) _This Hermite normal form of A is uniquely determined by A._ □

<!-- page 56 -->

44 Chapter 1. Complexity, Oracles, and Numerical Computation 

We shall describe an algorithm that proves (a) of Theorem (1.4.17). So suppose that _A_ is a rational mxn-matrix of full row rank. We construct a sequence _AQ,AU ...9Am_ of _m_ xn-matrices such that _Am_ is lower triangular. We start with _AQ := A._ In the general step we assume that the matrix _Ak, k >_ 0, has been constructed from _A_ by elementary column operations such that 



where _B_ is lower triangular of order _kxk_ (for _k =_ 0, this means _B_ is empty). Now apply the following procedure. 

**(1.4.18) Triangularization Step.** _Use elementary column operations to transform D in such a way that the first row D\._ = _{du,_ ..., _d\ n—k) of D has the following properties:_ 

(a) _du > d\i >_ ... > _d\9n-k_ ^ 0 _and_ 

(b) _du_ + _dn_ +. •. + _diji-k is as small as possible._ D 

It should be clear that the result required in (1.4.18) can be obtained by the operations (1.4.16) and that the number of times elementary column operations must be applied to achieve this is bounded by a polynomial in _n_ — _k._ So each step (1.4.18) can be executed using a number of elementary arithmetic operations bounded by a polynomial in _n._ 

Now note that, since _A_ has full row rank, _du_ must be positive. Moreover, _du = ... = d^n-ic_ = 0, for if _d\2 >_ 0, then we can subtract the second column of _D_ from the first column obtaining a new matrix _D_ for which the sum of the entries of the first row is smaller, contradicting (b). So the output of the Triangularization Step (1.4.18) is a matrix with a larger lower triangular matrix _B_ in the upper left hand corner than _A^._ Call this new matrix _A^+i_ and repeat. 

After m applications of (1.4.18) we end up with a matrix _Am_ = _(B_ 0) with _B = (bij)_ a lower triangular mxm-matrix with positive entries on the main diagonal. Now we apply the following procedure to _Am,_ resp. _B_ : 

###### **(1.4.19) Row Reduction.** 

_For_ i = 2, ..., m _do the following:_ 

_For_ 7 = 1, ...,/— 1 _do the following:_ 

_Add an integer multiple of the i-th column ofB to thej-th column ofB such that the (ij)-th entry b\} ofB is nonnegative and smaller than bu._ □ 

It is straightforward to see that after termination of (1.4.19) the resulting matrix is in Hermite normal form. Moreover, it is also clear that the number of elementary arithmetic operations necessary to execute (1.4.19) is bounded by a polynomial in _n._ 

So altogether we have shown the correctness of part (a) of Theorem (1.4.17) by designing an algorithm whose total number of elementary arithmetic operations is bounded by a polynomial in _n._ Moreover, as in the proof of Theorem

<!-- page 57 -->

1.4 Pivoting and Related Procedures 45 

(1.4.8) (showing that the entries _d^_ of _D_ are small) we can conclude that all entries on the main diagonal of the Hermite normal form of _A_ are quotients of subdeterminants of _A,_ and thus the encoding length of each of these entries is bounded by a polynomial in _(A)._ From this and the fact that the largest element of the Hermite normal form is on the main diagonal we can conclude : 

**(1.4.20) Proposition.** _The encoding length of the Hermite normal form (B_ 0) _of a rational matrix A of full row rank is bounded by a polynomial in (A)._ □ 

Can we now conclude that the algorithm described above for the construction of the Hermite normal form has polynomial running time? We cannot! The reason is that although we have a polynomial bound on the size of the final output of the algorithm through (1.4.20) and a polynomial bound on the number of elementary arithmetic operations we cannot guarantee that the sizes of the intermediate numbers do not grow too large. In fact, by performing this algorithm in practice on rather small, say integral 10x10-m at rices, one can observe frequently that the intermediate numbers calculated during the execution of the algorithm will grow enormously large. Quite a number of schemes for the order of performing the elementary column operations have been suggested. The first polynomial time algorithm for finding the Hermite normal form was found by FRUMKIN (1976C)) - see also KANNAN and BACHEM (1979) and DOMICH, KANNAN and TROTTER (1987) for more efficient methods. 

We will not elaborate on these methods since our results on basis reduction in lattices, to be described in Chapter 5, will yield a polynomial time algorithm for the computation of the Hermite normal form - see (5.4.13). However, we would like to mention a consequence proved by FRUMKIN (1976a,b) and VON ZUR GATHEN and SIEVEKING (1976). 

**(1.4.21) Theorem.** _For any matrix A e_ Q<sup>mxn</sup> _and any vector b_ e Q<sup>m</sup> , _one can decide whether Ax = b has an integral solution and, if so, find one in time polynomial in (A) -\-{b)._ □ 

This shows that the linear diophantine equations problem (0.1.31) can be solved in polynomial time for rational data. 

One may wonder whether the Hermite normal form can be computed in strongly polynomial time. However, the problem of finding the greatest common divisor of two integers is a special case, and one can show that, within our model of strongly polynomial time computation, the greatest common divisor of two integers cannot be computed in strongly polynomial time, that is, in a bounded number of elementary arithmetic operations, where the bound is independent of the two integers.

<!-- page 58 -->

#### Chapter 2 

### **Algorithmic Aspects of Convex Sets: Formulation of the Problems** 

Convex sets and convex functions are typical objects of study in mathematical programming, convex analysis, and related areas. Here are some key questions one encounters frequently: 

- _Given a point y and a set K, is y a member ofK, i. e., is y contained in K?_ 

- _Ify is not a member ofK, find a hyperplane separating y from K._ 

- _Given a linear inequality, is it valid for each vector in K ?_ 

- _Given a linear function, find a point maximizing (or minimizing) the function onK._ 

- _Given a convex function, find its minimum._ 

Membership, separation, validity, and optimization problems are fundamental problems in these theories. Optimization problems have been intensively studied, in particular from an algorithmic point of view, because of their relevance for practical applications. Research on membership, separation, and validity problems concentrated much less on algorithmic aspects; existence theorems, characterizations by necessary and/or sufficient conditions and the like were the main lines of investigation. The proof techniques here are often very elegant but nonconstructive. 

The basic difference between optimization and separation, membership, and validity is typically that optimization results (theorems or algorithms) are the ultimate goals (from an applied point of view) while separation results etc. are used as important tools for the derivation of such results. Clearly, optimization algorithms are what mathematical programming is looking for, but even so, it is surprising how little attempt has been made to devise efficient separation, membership, or validity algorithms. 

We only know of a few examples of good separation algorithms that have been designed (but not published) before the ellipsoid method occured. These are the separation algorithm for the subtour elimination constraints of the traveling salesman problem - see CROWDER and PADBERG (1980) - and the separation algorithm for capacitated (perfect) fc-matchings described in PADBERG and RAO (1982). These polynomial time methods came up in attempts to design practically fast cutting plane algorithms for the traveling salesman problem. On the other hand, let us mention that, while optimization over matroid polytopes has been a very extensively studied problem since the pioneering work of EDMONDS (1970, 1971), the first combinatorial algorithm to solve the separation problem for these polytopes was only recently found by CUNNINGHAM (1984) and was prompted by more general results derived from the ellipsoid method.

<!-- page 59 -->

2.1 Basic Algorithmic Problems for Convex Sets 47 

In Chapter 3 we shall show that there is a strong relation between the poly­ nomial time solvability of the optimization problem and that of the separation problem. In fact, they are equivalent if one is a little careful in defining the concepts to be considered. The precise definition of the problems we want to treat is the purpose of this chapter. 

###### **2.1 Basic Algorithmic Problems for Convex Sets** 

In this section we will introduce a number of notions and problems which will be used throughout the book. The problems we will define are the basic objects of our investigations. One of the main goals of this book is the determination of the algorithmic relations between these problems. 

Let _K_ be a convex and compact set in R<sup>n</sup> . Then we can formulate the following five algorithmic problems (2.1.1),..., (2.1.5) in connection with _K._ 

###### **(2.1.1) The Strong Optimization Problem (SOFT).** 

_Given a vector c e_ R", _find a vector y e K that maximizes c_<sup>_T_</sup> _x on K, or assert that K is empty._ 

A closely related but slightly weaker question is the following. 

###### **(2.1.2) The Strong Violation Problem (SVIOL).** 

_Given a vector c_ e R" _and a number y e_ R, _decide whether c_<sup>_T_</sup> _x < y holds for all x e K, and if not, find a vector y e K with c_<sup>_T_</sup> _y > y._ 

Note that taking _c_ = 0 and _y_ = — 1, the strong violation problem reduces to the problem of checking whether _K_ is empty, and if not, finding a point in _K._ This problem will be called **strong nonemptiness problem (SNEMPT).** 

###### **(2.1.3) The Strong Validity Problem** (SVAL). 

_Given a vector c e_ R" _and a number y_ e R, _decide whether c_<sup>_T_</sup> _x < y holds for all x e K._

<!-- page 60 -->

48 Chapter 2. Algorithmic Aspects of Convex Sets 

The following two problems are - in a sense to be made precise later - polar to the ones above. 

###### **(2.1.4) The Strong Separation Problem** (SSEP). 

_Given a vector y e_ R", _decide whether y_ e _K, and if not, find a hyperplane that separates y from K; more exactly, find a vector c e_ R" _such that c_<sup>_T_</sup> _y >_ max{ _c_<sup>_T_</sup> _x_ | _x e K_ }. 

###### **(2.1.5) The Strong Membership Problem (SMEM).** 

_Given a vector y_ e R", _decide whether y_ e _K._ 

Clearly, if we can solve (2.1.1) we can also solve (2.1.2), and if we can solve (2.1.2) we can solve (2.1.3). Similarly, (2.1.5) can be solved if (2.1.4) is solvable. So there are some obvious algorithmic relations between these five problems. In Figure 2.1 we have graphically displayed these trivial relations between SOPT, SVIOL, SVAL, SSEP, and SMEM (and SNEMPT in addition). An arrow here means that the problem at the head of the arrow can be solved in oraclepolynomial time given an oracle for the problem at the tail of the arrow. (The relation is transitive, but arrows following from transitivity are not shown.) 



<!-- Start of picture text -->
SNEMPT  SVIOL<br>SMEM<br><!-- End of picture text -->

**Figure 2.1** 

These problem formulations immediately give rise to a number of questions. For instance: Is our requirement to provide "exact" solutions of the problems (2.1.1),..., (2.1.5) too restrictive? Are the assumptions that _K_ should be convex

<!-- page 61 -->

2.1 Basic Algorithmic Problems for Convex Sets 49 

and compact too general or too strong? Are these problems algorithmically solvable at all? Moreover, are there other implications between SOPT,..., SMEM different from those depicted in Figure 2.1? As mentioned before, this last question is among the central topics of this book. But before discussing all these matters let us look at some typical examples. 

(2.1.6) **Example.** Let K c R" be a polyhedron defined by a given system of linear inequalities _ajx_ < b, , _i =_ 1,..., m. For any vector _y e_ R", the separation problem (2.1.4) and the membership problem (2.1.5) are trivial to solve. We simply substitute _y_ for _x_ in the inequalities. If _y_ satisfies them all, then y is a member of _K,_ otherwise _y_ is not; and any violated inequality yields a separating hyperplane. The strong optimization problem (2.1.1) for _K_ is nothing but a linear program. Linear programs can be solved by several algorithms but not as easily as the separation problem above. □ 

(2.1.7) **Example.** Let X c R" be a polytope defined as the convex hull of a given finite set of vectors, i. e., _K_ = conv({z;i,..., t>/J). Here the strong optimization problem (2.1.1) (and similarly problems (2.1.2), (2.1.3)) for _K_ can be solved easily by evaluating the function _c_<sup>_T_</sup> _x_ at all points _vt_ and selecting the one with the largest value _c_<sup>_T_</sup> _Vj._ To solve the strong membership problem (2.1.5) for a vector y G R<sup>n</sup> , one has to check whether _y_ is a convex combination of the t;, or not. So this problem requires deciding whether a system of linear equations and inequalities has a feasible solution. To solve the strong separation problem (2.1.4) requires, in addition, finding a vector c e R " with _c_<sup>_T_</sup> _y > c_<sup>_T_</sup> _Vj (i_ = 1,..., _k)_ if the system has no solution. □ 

**(2.1.8) Example.** Let **/:R**<sup>**n**</sup> -> **R** be a convex function and _Gf_ := _{(x_<sup>_T_</sup> _, t)_<sup>_T_</sup> _e_ R"<sup>+1</sup> | _fix) < t_ } be the "epigraph" of /. If _f(x)_ can be computed, then the membership problem (2.1.5) for _Gf_ is trivial to solve; if in addition a subgradient of / at _x_ can be computed, then the separation problem (2.1.4) for _Gf_ can be solved easily. Namely, suppose _(y_<sup>_T_</sup> _,s)_<sup>_T_</sup> _4_ Gy. Then, by definition, _n_ e R" is a subgradient of/ at _y_ if _f(x) > fiy) + n_<sup>_T_</sup> _ix-y)_ for all _x_ e R<sup>w</sup> . So _c_ := _in_<sup>_T_</sup> _,-l)_<sup>_T_</sup> e R"<sup>+1</sup> satisfies (y<sup>r</sup> , _s)c = n_<sup>_T_</sup> _y -s> n_<sup>_T_</sup> _y - fiy) > n_<sup>_T_</sup> _x - fix) >_ (x<sup>r</sup> , _t)c_ for all (x<sup>r</sup> , _t)_<sup>_T_</sup> e _Gf._ So _c_ yields a separating hyperplane. □ 

**(2.1.9) Example.** In classical geometry, convex sets _K_ are often described in terms of the support function - see BONNESEN and FENCHEL (1934) for instance. For every vector _v e_ R" with ||v|| = 1, consider the supporting hyperplane _H_ of _K_ with outer normal _v,_ and let _p(v)_ be the signed distance of _H_ from zero; i. e., _piv) :=_ max{t;<sup>r</sup> x | _x_ **e** X}, _H = {x \ v_<sup>_T_</sup> _x_ = p(u)}, _H_ PI _K ±_ 0, _{x_ | _v_<sup>_T_</sup> _x > p[v)}_ n _K_ = 0. If the function _p_ is given, then the validity problem (2.1.3) is solvable trivially, since _c_<sup>_T_</sup> _x < c0_ is valid if and only if _p(c/\\c\\) < c0/\\c\\_ (if _c ±_ 0; the case _c =_ 0 is solved trivially, as _K £_ 0). □ 

The examples above show that the way a set _K_ is given makes an essential difference. The strong separation problem is trivial for a polytope given as in

<!-- page 62 -->

50 Chapter 2. Algorithmic Aspects of Convex Sets 

(2.1.6), whereas it turns out to be nontrivial for a polytope given as in (2.1.7). For the strong optimization problem it is just the other way around! 

It is well known that a polytope _K_ given in the form (2.1.6) also has a rep­ resentation in the form (2.1.7) (and vice versa). Moreover, such a representation can be found in finite time. This fact is of little use in designing polynomial time algorithms, since, to describe the convex hull _K_ of _k_ points, one may need a number of inequalities that is exponential in _k._ (Consider, for instance, the convex hull of the 2n vectors (0,..., 0, ±1,0,..., _0)_<sup>_T_</sup> _.)_ Similarly, the solution set of _m_ inequalities may have a number of vertices that is exponential in m. (Consider the n-cube.) So the size of the description may grow exponentially if one goes from one representation of a polytope to another. This illustrates that the polynomial time solvability aspects of the strong optimization (separation etc.) problem depend on the way _K_ is given and not only on _K._ 

Our approach is to describe a set _K_ by certain parameters and algorithms (oracles) that define the set _K_ uniquely. So _K_ is not necessarily given by any of the usual representations. For instance, _K_ can be given by the dimension of the space together with a "membership algorithm" that, for any given point, decides whether it is in _K_ or not. This will allow us to take also nonpolyhedral convex sets into consideration. 

But clearly, we have to pay for such a generality. Namely, if we allow arbitrary convex sets, it may well be that _K_ contains only one vector maximizing c<sup>r</sup> xon _K_ and that this vector has irrational coordinates. To make the formulation of our problems correct in such cases we recall the discussion of computability of numbers in Section 1.3. In the spirit of this, we introduce the following five problems which come from their strong versions by allowing margins in all inequalities and around the surface of the given set _K._ It may help to understand the following if we recall that _x e S(K,s)_ means "x is almost in K", and that x G _S(K,— s)_ means "x is deep in _K"._ In the following definitions _K_ denotes a compact and convex set in R". 

For easy reference the five basic problems are also listed on the inner side of the back cover. 

###### **(2.1 .10) The Weak Optimization Problem (WOPT).** 

_Given a vector c_ e Q" _and a rational number e_ > 0, _either_ 

- (i) _find a vector y e_ Q<sup>rt</sup> _such that y e S(K,s) and c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y + e forallxeS(K,-e)_ 

   - (i. e., _y_ is almost in _K_ and almost maximizes _c_<sup>_T_</sup> _x_ over the points deep in _K), or_ 

- (ii) _assert that S(K, ~e) is empty._

<!-- page 63 -->

51 

2.1 Basic Algorithmic Problems for Convex Sets 

###### **(2.1.11) The Weak Violation Problem (WVIOL).** 

_Given a vector c e_ Q", _a rational number y, and a rational number_ s > 0, _either_ 

- (i) _assert that c_<sup>_T_</sup> _x <y_ -he _for all x e S(K, —e)_ 

   - (i. e., _c_<sup>_T_</sup> _x < y_ is almost valid), _or_ 

- (ii) _find a vector y e S(K,e) with c_<sup>_T_</sup> _y >y — e_ 

   - (a vector almost violating _c_<sup>_T_</sup> _x < y)._ 

###### **(2.1.12) The Weak Validity Problem** (WVAL). 

_Given a vector c_ e Q<sup>n</sup> , _a rational number y, and a rational number s >_ 0, _either_ 

- (i) _assert that c_<sup>_T_</sup> _x <y + e for all x e S(K,_ —e), _or_ 

- (ii) _assert that c_<sup>_T_</sup> _x >y — e for some x e S{K,e)_ 

   - (i. e., _c_<sup>_T_</sup> _x < y_ is almost nonvalid). 

###### **(2.1.13) The Weak Separation Problem (WSEP).** 

_Given a vector y_ e Q<sup>M</sup> _and a rational number 6 >_ 0, _either_ 

- (i) _assert that y e S(K,d), or_ 

- (ii) _find a vector_ c e Q " _with_ ||c||oo = 1 _such that c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y + S for every x e S(K,—S)_ 

   - (i. e., find an almost separating hyperplane). 

###### **(2.1.14) The Weak Membership Problem (WMEM).** 

_Given a vector y e_ Q" _and a rational number S >_ 0, _either_ 

- (i) _assert that y e S(K,d), or_ 

- (ii) _assert that y 4 S(K,-5)._ 

Similarly as in the strong version SVIOL (2.1.2), the special case of (2.1.11) where _c =_ 0 and _y_ = — 1 is of particular importance. Note, however, that (for _e <_ 1) output (i) of WVIOL only means that S(X,-e) is empty _(K_ might still be nonempty) and output (ii) means finding a point almost in _K._ We call this special case of WVIOL the **weak nonemptiness problem (WNEMPT).**

<!-- page 64 -->

52 Chapter 2. Algorithmic Aspects of Convex Sets 

**(2.1.15) Remark,** (a) All the strict inequalities appearing in the strong versions (2.1.1), ...,(2.1.5) have been turned into weak inequalities in problems (2.1.10), ..., (2.1.14). Clearly, this makes no difference here, since little errors are allowed everywhere. Strict inequalities, if needed, may be obtained by decreasing the e's and <5's. Moreover, the reader may have noticed that in some of the weak problems above several e's and <5's are redundant. For example, solving the weak validity problem (2.1.12) with input _c, y'_ := _y_ -fe/2 and _e'_ := _e/2_ gives a solution to a stronger version of (2.1.12) where we require that _c_<sup>_T_</sup> _x > y_ in (ii). The use of our weaker versions has the advantage of uniformity and will also make the application of polarity easier. 

(b) There is one additional, purely technical change in the separation problem. By introducing the _6_ -error in (ii) of (2.1.13) we have to normalize the vector _c,_ because otherwise every small enough vector _c_ would satisfy (ii). We could not require the Euclidean norm to be 1 since this might lead to scaling by an irrational factor. 

(c) Note also that the weak problems above have been modelled so that the output is "continuous" in the input. As an illustration consider the weak optimization problem (2.1.10). Given a vector _c e_ Q<sup>w</sup> , a rational number _e >_ 0 and in addition a vector _y e_ Q", we can compute a rational number _S >_ 0 in polynomial time such that if _c\ y'_ e Q", _\\d — c\\ <_ (5, _\\y' — y\\ < 3_ and if _y'_ is a valid output for the weak optimization problem with input _d_ and _3_ then _y_ is a valid output for the weak optimization problem with input _c_ and e. We shall not elaborate on this point further, but we feel that this property is essential for the correct posing of the problems. □ 

Just as in the strong versions of our problems, there are immediate im­ plications between our weak versions. Most of these directly follow from the definitions. For instance, if WVIOL can be solved for _K_ in polynomial time then, obviously, WVAL is polynomially solvable. A little less direct, but still trivial is the implication from WSEP to WMEM. If we have an algorithm for the weak separation problem for _K_ and we want to solve the weak membership problem for _K,_ we proceed as follows. Given j e Q " and _3 e_ Q, _8 >_ 0, we solve WSEP for the input _y,8._ If our algorithm concludes that v e _S(K,8)_ we can assert (i) of (2.1.14). If the weak separation algorithm finds an almost separating hyperplane we call it again, but now with input _y_ and (5/3. If the algorithm asserts that _y e S(K,8/3)_ then we know that _y e S(K,8)._ If the weak separation algorithm finds a vector _c e_ Q" with ||c||oo = 1 and _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y + 8/3_ for all x e _S(K,—_ <5/3), we can conclude that _y 4 S(K,— 3)._ Namely, suppose this is not so. Then consider the vector _y'_ := _y_ + (<5/(2||c||))c, which has distance _d/2_ from _y._ Since _y e S(K,—d)_ we see that / e _S(K,—S/3)._ But on the other hand we have 



which contradicts the assertion of the weak separation algorithm. 

The trivial relations between the weak problems introduced above are dis­ played in Figure 2.2 (the arrows have the same interpretations as those of Figure 2.1 - arrows following from transitivity are not drawn.)

<!-- page 65 -->

2.1 Basic Algorithmic Problems for Convex Sets 53 



<!-- Start of picture text -->
WOPT<br>WNEMPT  WVIOL<br>WVAL  WMEM<br><!-- End of picture text -->

**Figure 2.2** 

We will show in Chapter 4 that there are several more arrows in Figure 2.2, in some cases by making further assumptions on the convex set _K_ under consideration. We shall discuss later to what extent these requirements are necessary. 

**(2.1.16) Definition.** _A convex set K is called_ **circumscribed** ;/ _the following information about K is given explicitly:_ 

- (a) _the integer n = n(K) sucht that K_ **c** R<sup>w</sup> , 

- (b) a _positive rational number R = R(K) such that K_ ^ S(0, _R)._ 

_So a circumscribed convex set is a triple (K;n,R)._ 

_A circumscribed convex set (K;n,R) is called_ **well-bounded** _if, moreover, the following is given:_ 

- (c) _a positive rational number r = r(K) for which K contains a ball of radius r._ (The center of the ball need not be known explicitly.) 

_Thus, a well-bounded convex set is a quadruple (K_ ; _n, R, r)._ 

_A well-bounded convex set (K;n,R,r) is called_ **<2o-centered** _(or just_ **centered** _if, moreover, the following is given:_ 

- (d) _a vector a0 = OQ(K) e_ Q" _such that_ S(ao,r)cX. 

_Thus, an a^-centered convex set is a quintuple (K;n,R,r,ao) with the above properties._ □ 

A centered convex set is always well-bounded, and a well-bounded convex set is always circumscribed. Most of the convex sets we will encounter in our applications are compact and full-dimensional. Convex sets with these two properties are called **convex bodies.** We will speak in such cases of **circumscribed,** or **well-bounded,** or **centered convex bodies.** If X is a convex set containing some ball of radius _r_ we call _r_ an **inner radius** of _K._ If _K_ **c** _S(0,R)_ then _R_ is called an **outer radius** of _K._

<!-- page 66 -->

- 54 Chapter _2._ Algorithmic Aspects of Convex Sets 

Before continuing, we would like to mention that assumption (c) of (2.1.16) provides a lower bound on the volume of _K._ In fact, it follows from the proofs of the results shown later that we could have required equivalently that a lower bound on the volume of _K_ is given. Explicit knowledge of _r{K)_ is not necessary, but more convenient. 

In formulating some of our results we shall have to restrict ourselves to convex sets _K_ for which some mathematical description is given, called the **name** of _K_ and denoted by **Name(K).** The same convex set may of course be given by different definitions and therefore may have different names. **(2.1.17) Definition.** _A convex set (or body) K together with its encoded name_ Name(K) _will be called a_ **named convex set** _(or_ **body/** _The length of the encoding of the name ofK will be denoted by_ (Name(X)). □ 

To give an example, consider the polytope _P_ defined in the following two ways. 

- (2.1.18) The set of vectors (xi,x 2)<sup>r</sup> _e_ R<sup>2</sup> satisfying xi > 0, _x^ >_ 0, xi + X2 < 1. 

- (2.1.19) The convex hull of the vectors 

Either one of these two definitions could be used to name _P._ The encoding length of the name of _P_ would be either the length of the encoding of the inequality system in (2.1.18) or the length of the encoding of the three vectors in (2.1.19). 

More interesting examples of names will come up in combinatorial applica­ tions. For instance, if we study the matching polytope _P_ of a graph G, _P_ may be named by the graph G, and moreover, the name may be used to compute the parameters _n, R,r,_ or ao. 

We still have to specify how we measure the encoding length of a convex set _K._ 

**(2.1.20) Definition.** _Let K be a convex set. Then we denote the_ **encoding length** _of K by (K). For the various kinds of convex sets defined above, (K) shall have the following meaning_ (recall the definition of encoding length for vectors in Section 1.3): 

- (a) _IfK is circumscribed, then (K) := n{K)_ + _(R(K))._ 

- (b) _If K is well-bounded, then (K) := n(K)_ + _(R(K))_ + _(r(K))._ 

- (c) _IfK is centered, then (K)_ := _n(K) + (R(K))_ + _(r(K))_ + _(a0(K))._ 

- (d) _IfK is named and circumscribed, then (K)_ := _n(K)_ + _(R(K))_ + (Name(K)). 

- (e) _If K is named and well-bounded, then (K)_ := _n(K)_ + _(R(K))_ + _(r(K)) +_ (Name(X)). 

- (f) _IfK is named and centered, then (K) := n(K)_ + _(R(K))_ + _(r(K))_ + _(a0(K))_ + **(Name(X)). □** 

In most cases treated in the following, the convex sets considered are not given by a name but by an oracle (or in practice: by a computer subroutine). An oracle for instance may tell us whether a given point is (almost) contained in _K_ or not. Such an oracle would be called a **(weak) membership** oracle. Similarly, we

<!-- page 67 -->

2.1 Basic Algorithmic Problems for Convex Sets 55 

will consider **separation, optimization, violation,** or **validity oracles** in the weak as well as in strong sense. If oracles are used then of course we have to consider the running times of the oracle algorithms for our complexity calculations. This will make it necessary to utilize the concept of oracle Turing machines introduced in Section 1.2. 

In the following we shall speak of a **polynomial time** or **oracle-polynomial time algorithm for a certain problem defined on a class of convex sets** if the running time of the algorithm is bounded by a polynomial in _(K)_ and in the encoding length of the possibly existing further input (objective functions, error parameters etc.), for every convex set _K_ in the given class. 

We shall now briefly discuss the reasons for restricting our attention to convex sets as defined in (2.1.16). 

First, convexity seems basic for our method. The requirement (a) simply states that we have to know the number of variables involved. 

The outer radius _R_ tells us about in which portion of R<sup>w</sup> our set _K_ is located. It gives us a rough estimate of the space we have to search for _K_ . Requiring (b) rules out the treatment of unbounded sets; it can be viewed as a strong explicit boundedness condition. (We will show later that - under some extra conditions - unbounded convex sets can also be handled by our methods. This, however, involves several technicalities.) Similarly, condition (c) is an explicit full-dimensionality condition. The roles of (b) and (c), in particular the necessity of knowing r and _R,_ will be discussed in detail in Chapter 4. 

In some applications, requirements (a), (b), and (c) of (2.1.16) for a convex set are sufficient to calculate an interior point in polynomial time. This, however, is not always the case, and we may need the explicit a priori knowledge of an interior point _ao(K)_ with the properties described in (2.1.16). 

We shall also show that by strengthening the assumption "K is convex" to "K is a polytope" or _"K_ is given by an inequality system" the requirements (a), (b), and (c) of (2.1.16) can either be removed or be replaced by much simpler and more natural ones. Such investigations will be the subject matter of Chapter 6. 

In most cases treated in the sequel we will restrict ourselves to well-bounded convex bodies (K;n,jR,r), since they are the relevant objects for our appli­ cations. A short look at our definitions shows that, for the weak versions (2.1.10),..., (2.1.14) of our five problems, closedness is a completely irrelevant assumption. Since we allow errors, it does not make any (essential) difference whether we optimize (or separate etc.) over a full-dimensional set X, or its closure, or its interior. In some of the strong versions closedness is however needed, otherwise no solutions of the problems may exist and the problems could not even theoretically be solved. For reasons of uniformity, we have therefore decided to state and prove our results for closed convex sets only. 

To close this section, let us formulate one more problem (in its strong and weak version), which is fundamental in mathematical programming. 

**(2.1.21) The Strong Unconstrained Convex Function Minimization Problem.** _Gi­ ven a convex function f:_ R" -► R, _find a vector_ v e R<sup>n</sup> _such that f(y) < f(x) for all x_ e R".

<!-- page 68 -->

56 Chapter 2. Algorithmic Aspects of Convex Sets 

The algorithmic solution of (2.1.21) clearly depends on the way the function / is given to us. It may be given by an oracle that gives us the value of _f(x)_ for any given _x e_ R". In addition, we have to know a radius JR such that the minimum in (2.1.21), if it exists, is contained in the ball _S(0,R)._ Otherwise no algorithm can be guaranteed to find the minimum. 

**(2.1.22) The Weak Constrained Convex Function Minimization Problem.** _Given a compact convex set K_ c ]R<sup>n</sup> ?<sup>_a convex function_/:IR"</sup><sup>_-+_1R,</sup><sup>_and a rational_</sup> _number e > 0, find a vector y e_ Q" n _S(K,e) such that f(y) < f(x)_ + _e for all x€S(K,-s)._ 

Problem (2.1,22) is a special case of the weak optimization problem (2.1.10), which can be seen as follows. Following example (2.1.8), we set 



where _B_ is any upper bound on the minimum value of / on _K._ It is obvious that G(/,X) is a compact convex set in JR<sup>n+1</sup> , and that (2.1.22) can be solved by maximizing the objective function _—xn+\._ 

If subgradients of / - cf. (2.1,8) - can be computed, then (2.1.22) can also be reduced to (2.1.10) without adding an additional variable by using "subgradient cuts". This leads back to one of the sources of the subject of our book. Namely, the ellipsoid method arose from the work of SHOR (1977) on minimizing nondifferentiable convex functions with subgradient techniques. 

###### ***2.2 Nondeterministic Decision Problems for Convex Sets** 

Before discussing polynomial time algorithms for the problems introduced above, we deal with their membership in _Jf&_ and _QO-Jf0>._ The results of this section are rather technical and will not be needed in what follows; but we believe that an investigation of these problems helps to understand the subtleties of the subject that come up when complexity theory is applied to geometric questions. 

The problems that are usually discussed in the ^-J^-framework have the property that exactly one of two possible decisions is a legal answer (a graph is either Hamiltonian or not, but never both). In our weak problems (2.1.10),..., (2.1.14) there may be instances for which either of the two possible conclusions is a correct answer. Our definitions of these problems being in _Jf&_ or in c o - J ^ have to take those "fuzzy" instances into account, and we will therefore require a positive answer to have a polynomial length proof only if the other alternative does not hold. Thus our definitions are the following. 

Let JT be a class of named well-bounded convex bodies. The **weak membership problem for** Jf **is in** _Jf0>_ means that for any _(K_ ; n, _R, r)_ **e** Jf, any rational number _3 >_ 0, and any _y e_ Q<sup>w</sup> such that y _e S(K,—d)_ (i. e., _y_ is deep in X), there exists a certificate of the fact that _y_ e _S(K,S)_ (i. e., _y_ is almost in _K),_ not longer than a polynomial in the encoding length, that is, in _n+(R)+(r)+(Name(K))+(y)+(8)._

<!-- page 69 -->

2.2 Nondeterministic Decision Problems for Convex Sets 57 

The **weak membership problem for** Jf **is in** co-J^ means that for any _(K_ ; n, _R, r)_ G JT, any rational number _3 >_ 0 and any _y_ G Q" such that y ^ S (K, _3),_ there exists a certificate of the fact that _y 4 S(K,— 3)_ not longer than a polynomial in the encoding length. 

Similarly, we say that the **weak validity problem for** _X_ **is in** _Jf&_ if, for any _(K_ ; n, JR, _r)_ e Jf~, any rational number _e >_ 0, any c e Q", and any y e Q such that c<sup>r</sup> x < _y — e_ for all x e _S(K,s),_ there exists a certificate of the fact that c<sup>r</sup> x < y + e for all x e _S(K9—_ e), not longer than a polynomial in the encoding length. 

We say that the **weak validity problem for** _X_ **is in co-** J ^ , if for any _(K_ ; n, K, r) e Jf, any rational number _e >_ 0, any CGQ" and y e Q such that c<sup>r</sup> x > _y_ + a for some x G S(K, —e), there exists a certificate of the fact that _c_<sup>_T_</sup> _x > y_ — e for some x G S(K,£) not longer than a polynomial in the encoding length. 

The violation and separation problems are not decision problems, and there­ fore they do not fit in the ^K^-framework. Motivated by the definitions above, however, we can formulate two further complexity properties of the class Jf. If the membership problem is in co-,/4^, it is often the case that the infeasibility of a point is proved by exhibiting a separating hyperplane. This motivates the following definitions. 

We say that the **weak separation problem for** JT **is in** _Jf0>_ if, for any _(K;n,R,r)_ G JT, any rational number _d >_ 0, and any _y e_ Q" such that _y 4 S(K9S),_ there exists _ace_ Q", ||c||oo = 1 for which the fact that _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ + _S_ for all x G _S(K,— 3)_ has a certificate whose encoding length is polynomial in _n + (R)_ + (r) + (Name(K))-f- _(y)_ + _(3)._ This in particular includes that _(c)_ is also bounded by such a polynomial. Finally, we say that the **weak violation problem for** X **is in** _Jf&_ if, for any _(K;n,R,r) e_ Jf, any rational number _s >_ 0, any _c e_ Q" and _y e_ Q such that _c_<sup>_T_</sup> _x > y + e_ for some x **_e_** _S(K,—e),_ there exists a y e _S(K,e)_ for which _c_<sup>_T_</sup> _y > y—e_ and the fact that _y_ G _S(K,E)_ has a certificate whose length is polynomial in _n + (R) + (r)_ + (Name(X)) + _(c)_ + _(y)_ + <£>. 

It is natural to define the weak violation problem for _X_ to be in co-«yF^ if the weak validity problem for Jf is in _Jf&._ Similarly, weak separation for JT is in _Q,o-Jf&_ if weak membership is in _Jf&._ Some implications between these complexity properties of Jf are immediate. 

- **(2.2.1) Proposition.** _Let_ Jf _be a class of named well-bounded convex bodies._ 

- (a) _If the weak membership problem for X is in Jf0>, then also the weak violation problem for X is in JV<P._ 

- (b) _If the weak validity problem for_ Jf is _in Jf0>, then also the weak separation problem for_ JT _is in Jf0>._ 

- (c) _If the weak violation problem for X is in JV0>, then the weak validity problem for_ Jf _is in co-Jf@._ 

- (d) _If the weak separation problem for_ Jf _is in J/°0>, then the weak membership problem for_ Jf _is in co-JfgP._ □ 

The geometrical contents of these statements is trivial, but arithmetic details require some care. For example, when proving (b), one should check that there

<!-- page 70 -->

58 Chapter 2. Algorithmic Aspects of Convex Sets 

exists indeed a vector _c_ with the required properties such that _(c)_ is bounded by a polynomial in the encoding length. 



<!-- Start of picture text -->
WSEP  e Jf9><br>(2.2.10)<br>WVAL G  JT&  WMET  G co-.4^<br>(2.2.11)<br>WVAL G co-  JP9  WME  6 / ^<br>|  f (2.2.9)<br>WVIOL  e Jf&<br><!-- End of picture text -->

**Figure 2.3** 

The relations between the various complexity properties of JT are depicted in Figure 2.3. An arrow in this diagram means "implication"; e. g., Proposition (2.2.1) (a) is schematically shown by the arrow from the box containing WMEM G _Jf0>_ to the box WVIOL G _JT&._ Arrows drawn with one straight line correspond to the trivial implications of Proposition (2.2.1). The other relations between memberships in _JfSP_ and co- _Jf0>_ respectively are more complicated to prove. The corresponding arrows in Figure 2.3 are drawn with double lines. These relations are proved in the remaining part of this section. 

We start with some lemmas. The first of them is an analogue of the wellknown Krein-Milman characterization of convex hulls. 

Let _F_ be a compact subset of R", _t_ and _R_ be positive real numbers with _F_ e 5(0, _R)_ and _t > R._ Let the **f-hull of** _F_ (denoted by hull,(F)) be defined as the intersection of all balls of radius _t_ containing _F_ . Clearly, 

conv(F) s hull,(F) , 

and in fact, 



_A_ point _x_ G _F_ is called f **-extremal** if there exists a ball _S(a91)_ of radius _t_ around some point A G R " such that _F_ e _S(a,t)_ and x lies on the boundary of _S(a,t)._ We denote by ext(F) the set of all r-extremal points in F.

<!-- page 71 -->

**2.2 Nondeterministic Decision Problems for Convex Sets 59** 



hull,(F) = hullf(ex,(F)). 

**Proof.** Since ext(F) c F, it is trivial that hull,(ex,(F)) c hull,(F). 

To prove the reverse inclusion, we show that every ball _S(a,t)_ containing eXf(F) also contains F. 

Suppose there is a ball _S(a,t)_ 3 exr(F) with _S(a,t) £ F._ Since F c S(0,r), as _t>R,_ the value Ao := max{ A | 0 < A < 1, F ^ ^(Aa, t)} exists and is less than 1 by assumption. Clearly, F must contain a point _z_ from the hemisphere 

{xeR" | ||x-A0tf|| = *, (x-/L 0a)<sup>7,</sup> a<0} 

(i. e., from the hemisphere of S(Aoa, _t)_ visible from infinity in the direction _a)._ But then _z_ e ex,(F) and _z 4 S(a,t)9_ a contradiction. □ 





**Proof.** Let _H =_ exr(F). By Lemma (2.2.3) it suffices to prove 



Let _a_ e hull,(if). If _a e_ conv(if), we have nothing to prove. So suppose _a 4_ conv(#). Let _a\_ be the point of conv(//) nearest to _a_ and set 





The halfspace M contains conv(H) and thus _H_ by construction, and therefore, _H_ is contained in M _0 S(0,R)._ We now include this intersection in a ball _S(b,i)_ with as small a piece outside M as possible. By elementary computations we obtain that the center of this ball is 



and the height of the section _S(b, t)\M_ is at most _t - Vt_<sup>_2_</sup> _- R_<sup>_2_</sup> _< R_<sup>_2_</sup> _/t._ Since _a_ G hullf(if), we have _a e S(b9t)9_ and so by the definition of M, _a e S(b,t)_ \ M. But then the distance of _a_ from M, and hence from _au_ is less than _R_<sup>_2_</sup> _/t._ Thus **_aeS(conv(H),R_**<sup>**_2_**</sup> **_/t)._ □**

<!-- page 72 -->

60 Chapter 2. Algorithmic Aspects of Convex Sets 

**(2.2.5) Lemma.** _Let z e_ exf(F) _and e >_ 0. _Then there exists a simplex_ Z c ]R" 5Zic/? £/?a£ S(z, e) ^ 2, diam(Z) < 4ni/2t£, _and all but one of the facet defining inequalities ofZ are valid for F. Moreover, the facet defining inequalities ofH, have encoding length bounded by a polynomial ofn_ + (e) + _(t)._ 

**Proof.** We may assume that _e <_ 1/2. Note that _t > R._ By the definition of _ext(F)9_ there exists a vector _a e_ R<sup>n</sup> such that _\\a — z\\ = t_ and _F_ £ _S(a,t)._ Then we may assume that _F_ = _S(a,t)._ 

Let //o be the hyperplane perpendicular to the vector _z — a_ and tangent to the ball _S(z,s)_ at point _u_ separating z from _a._ Then _Ho_ intersects _F_ in an _(n_ — 1)-dimensional ball _F'._ Let _v\, ...,vn_ be the vertices of any regular simplex inscribed in _F_<sup>_r_</sup> and let Hi, ..., _H„_ be the hyperplanes tangent to _F_ at _v\, •_ • •, i>n> respectively. It follows by elementary geometry that _H\,_ ..., ff„ are also tangent to _S(z,e)._ So if X is the simplex bounded by //0, ...,//„, then S(z,e) ^ Z. Moreover, _n_ of the facet defining inequalities for Z are valid for F. 

The diameter of Z can be estimated by computing the distances of its vertices from the point _u:_ they turn out to be _(n — i)y/e(2t — e) (n_ times) and _s(2t — e)/(t_ — e). Hence diam(Z) < _2n\/2te._ 

To obtain a rational simplex with such properties and with small encoding length, round z to a rational vector z with small encoding length, such that II z — _z\\ < e/2._ Then we can write the facet defining inequalities of Z in the form 



Since _z + j^\\_<sup>_c_</sup> _i_ e S(z, e) c Z, we know ||c,-|| < 2/e. Round each vector (1 + e/(8t))c, to a rational vector c, with small encoding length such that 



We claim that the following inequalities define a simplex E' with the right properties: 



It is straightforward to see that E' contains the ball _S (z, e),_ and that all but one of these constraints are valid for _S(a,t)._ To see that diam(E') < _4nV2ts,_ we consider the simplex E" obtained by blowing up E from z by a factor of 2. If E' _$._ £" there exists a vector _v_ in E' fl E" so that c^y — 2) = 2 for some i e {0, ...,«} (as **r** n E" ^ 0, since z e E' D E"). Thus

<!-- page 73 -->

2.2 Nondeterministic Decision Problems for Convex Sets 61 

**D** 

(here we use that ||i? — _z\\ <_ diam(E") = 2diam(Z) < 4n\/2te), contradicting the fact that _v_ e I'. So Z' c E", and hence 

diam(I') < diam(E") = 2diam(Z) < _4nV2te._ 

**(2.2.6) Lemma.** _Let X be a class of named well-bounded convex bodies. Suppose that for any {K;n,R,r) E_ Jf, _any rational numbers e >_ 0 _and t > R, and any_ } / G Q " _such that y E S(ext(K),£), there exists a certificate of the fact that y e S(K,_ 2e) _not longer than a polynomial of the encoding length. Then the weak membership problem for Jf is in Jf0>._ 

**Proof.** Given any (K;n,R,r) e «f*, a rational number _6 >_ 0 and _y_ e Q<sup>w</sup> such that _y e S(K,—_ <S), we have to find a proof of the fact that _y e S(K,S)_ not longer than a polynomial in the encoding length _n_ + _(R)_ -f _(r)_ + (Name(K)) + _(y)_ + (<5) using the assumption of the lemma. To do this we will prove the existence of points Mo,Mi, ..., M„ e Q" such that: 

(2.2.7) M0, ..., _un E S(K,d/2)_ and this fact can be shown in time polynomial in the encoding length, 



Clearly, if (2.2.7) and (2.2.8) hold, then _y_ e _S(K,S)._ For given vectors _y,_ MO, ..., M„ e Q", (2.2.8) can be verified in time polynomial in _(y)_ + (MO) + ... + _(un)_ + _(S)_ (this is left as an exercise). Note that (2.2.7) in particular implies that the numbers (M,) are bounded by a polynomial in the encoding length. So if points M0, ..., _un_ e Q" satisfying (2.2.7) and (2.2.8) exist, _y_ e _S(K,S)_ has a polynomial length proof. The existence of such points can be shown as follows. Let _t_ = _R_<sup>_2_</sup> _/S._ Then it follows from Lemma (2.2.4) that 



and hence by (0.1.12), 



In particular, _y E_ conv(exr(X)). By Caratheodory's theorem, there exist points zo, • • • _, zn E ext(K)_ such that _y_ e conv{z0, ..., _zn}._ 

Now guess points _ut E S(zi9S/4)_ such that M, _E_ Q" and (M,) < _(R) + n + (8) + 3_ (such M,'s clearly exist). Then, by hypothesis, there is a polynomial length proof of the fact that M, _E S(K,S/2) (i =_ 0, ...,n). Moreover, trivially _y E_ 5(conv{M0, ..., w„},<5/2). So (2.2.7) and (2.2.8) hold. □ 

**(2.2.9) Theorem.** _Let_ Jf _be a class of named well-bounded convex bodies. If the weak violation problem for Jt is in Jf& then the weak membership problem for X is also in JV0>._ 

**Proof.** We prove that the condition of Lemma (2.2.6) is satisfied. Let _y E_ S(exr(X), e); we describe a polynomial length certificate of the fact that _y E S(K,2e)._ There

<!-- page 74 -->

###### **62 Chapter 2. Algorithmic Aspects of Convex Sets** 

exists a vector _z e ext(K)_ such that _\\z — y\\_ < e. By Lemma (2.2.5), there exists a simplex I g R " such that diam(I) < e/3, _S(z,8)_ £ I, where _5_ := e<sup>2</sup> /(96ta<sup>2</sup> ), all but one facet-inequalities are valid for _K,_ and £ is described by inequalities of polynomial encoding length. Suppose that all facet-inequalities except possibly _c_<sup>_T_</sup> _x < y_ are valid for _K;_ we may assume that HCIIQO = 1. Then consider the inequality _c_<sup>_T_</sup> _x > y —_ <5||c||/2. This inequality is not valid for _S(K,—3r/(SR)),_ since, if it were, then by (0.1.14) the inequality _c_<sup>_T_</sup> _x >y — 3S \\c\\/4_ would be valid for _K._ But it is in fact violated by _z._ 

Hence by the hypothesis that the weak violation problem is in _Jf&,_ there is a rational vector u e _S(K,5)_ such that _c_<sup>_T_</sup> _u < y_ + <5||c|| and there exists a polynomial length certificate of the fact that _u_ e _S(K,S)._ Let Z' be the simplex obtained by blowing up S from _z_ by a factor of 2. Then _u e_ £' and hence ||K-Z|| < diam(r) < 2e/3. Hence ||y-w|| < 5e/3. 

So if we present the vector u, together with the (direct) computation showing c that ||y — w|| < 5e/3, and the above mentioned certificate for _u e S(K,S) S(K,_ e/3), we have certified that _y_ e _S(K,_ 2e). D 

The following result is in a sense dual to Theorem (2.2.9). 

**(2.2.10) Theorem.** _Let Jf ba a class of named well-bounded convex bodies. If the weak separation problem for_ Jf _is in Jf^, then the weak validity problem for X is also in Jf&._ □ 

The proof of this fact is analogous to the proof of Theorem (2.2.9) and is omitted. We prove one more result of this type. 

**(2.2.11) Theorem.** _Let X be a class of named well-bounded convex bodies. The weak membership problem for_ JT 75 _in Jf& f) co-J^ if and only if the weak validity problem for_ JT _is in Jf@> D co-J^._ 

**Proof.** We only give the proof of the "if" part, the reverse direction is analogous. So suppose that the weak validity problem for Jf is in _J^&nco-jV^._ It is obvious that the weak membership problem for Jf is in _QO-JT0>._ TO show that it is in J ^ , we use Lemma (2.2.6). So we have to show that for every _y e S(ext(K),s)_ there exists a concise certificate of the fact that _y_ e _S(K,2s)._ This is done quite analogously to the previous proof. Let _z e_ exf(X) be a vector such that _\\y — z\\ <_ e. By Lemma (2.2.5), there exists a simplex £ such that diam(L) < e/3 and _S(z,S)_ c £, where _5_ = e<sup>2</sup> /(200£n<sup>2</sup> ). Moreover, £ is described by inequalities 



of polynomial encoding length for which _cjx <_ y, is valid for _K_ if _i_ = 1, ..., _n._ 

Since, just as in the previous proof, the inequality _c^x >_ 70 — <5|koll/2 is not valid for _S(K,— 5r/(%R)),_ it follows by the hypothesis that the weak validity problem is in co-^^, that there exists a polynomial length certificate "Co" of the fact that the inequality _c$x >_ yo + _8_ II Co 11/2 is not valid for _S(K,S/2)._ Hence _CQX >_ yo + 51| Co || is not vahd for _K._ Furthermore, _cjx < yt_ (1 < _i < n)_ is valid

<!-- page 75 -->

**2.2 Nondeterministic Decision Problems for Convex Sets 63** 

for _K_ and so _cjx < y\ + d_ ||c,||/4 is valid for all _x e S{K,d/4)._ Hence, as the weak validity problem for Jf is in _JW,_ there exists a polynomial length certificate "C,-" of the fact that _cjx < yt+ S\\d\\/2_ is valid for _S(K,-dr/(SR))._ This also certifies, by (0.1.14), that _cjx < y{_ + _S \\a\\_ is valid for _K._ Let £' be the solution set of 



The certificates Co, ..., _Cn_ imply that _K_ contains a point from £'. Moreover, diam(I/) < _s_ since 1/ is contained in the simplex obtained by blowing up S by a factor of 2 from _z._ Hence Z<sup>7</sup> c S(y,2fi). So the certificates C0, ..., C„, together with a (direct) computation showing that S' £ S (>;, 2e), give a certificate of the **fact that** **_yeS(K,2e),_ D**

<!-- page 76 -->

#### Chapter 3 

### **The Ellipsoid Method** 

In 1979 a note of L. G. Khachiyan indicated how an algorithm, the so-called **ellipsoid method,** originally devised for nonlinear nondifferentiable optimization, can be modified in order to check the feasibility of a system of linear inequalities in polynomial time. This result caused great excitement in the world of math­ ematical programming since it implies the polynomial time solvability of linear programming problems. 

This excitement had several causes. First of all, many researchers all over the world had worked hard on the problem of finding a polynomial time algorithm for linear programming for a long time without success. So a really major open problem had been solved. 

Secondly, many people believe that _& — Jf$P_ D c o - J ^ - cf. Section 1.1 - and the linear programming problem was one of the few problems known to belong to _*W& C\_ co-^/K^ but that had not been shown to be in ^. Thus, a further indication for the correctness of this conjecture was obtained. 

Thirdly, the ellipsoid method together with the additional number theoret­ ical "tricks" was so different from all the algorithms for linear programming considered so far that the method itself and the correctness proof were a real surprise. 

Fourthly, the ellipsoid method, although "theoretically efficient", did not prove to be "practically efficient". Therefore, controversies in complexity theory about the value of polynomiality of algorithms and about how to measure encoding lengths and running times - cf. Chapter 1 - were put into focus. 

For almost all presently known versions of the simplex method, there exist a few (artificial) examples for which this algorithm has exponential running time. The first examples of this type have been discovered by KLEE and MINTY (1972). Such bad examples do not exist for the ellipsoid method. But the ellipsoid method has been observed to be much slower than the simplex algorithm on the average in practical computation. In fact, BORGWARDT (1982) has shown that the expected running time of a version of the simplex method is polynomial and much better than the running time of the ellipsoid method. Although the ellipsoid method does not seem to be a breakthrough in applied linear programming, it is of value in nonlinear (in particular nondifferentiable) optimization - see for instance ECKER and KUPFERSCHMID (1983). 

As mentioned, nonlinear optimization is one of the roots of the ellipsoid method. The method grew out of work in convex nondifferential optimization (relaxation, subgradient, space dilatation methods, methods of central sections) as well as of studies on computational complexity of convex programming

<!-- page 77 -->

Chapter 3. The Ellipsoid Method 65 

problems. The history of the ellipsoid method and its antecedents has been covered extensively by BLAND, GOLDFARB and TODD (1981) and SCHRADER (1982). Briefly, the development was as follows. 

Based on his earlier work, SHOR (1970a,b) described a new gradient projection algorithm with space dilatation for convex nondifferential programming. YUDIN and NEMIROVSKII (1976a,b) observed that Shor's algorithm provides an answer to a problem discussed by LEVIN (1965) and - in a somewhat cryptical way - gave an outline of the ellipsoid method. The first explicit statement of the ellipsoid method, as we know it today, is due to SHOR (1977). In the language of nonlinear programming, it can be viewed as a rank-one update algorithm and is quite analogous to a variable metric quasi-Newton method - see GOFFIN (1984) for such interpretations of the ellipsoid method. This method was adapted by KHACHIYAN (1979) to state the polynomial time solvability of linear programming. The proofs appeared in KHACHIYAN (1980). Khachiyan's 1979-paper stimulated a flood of research aiming at accelerating the method and making it more stable for numerical purposes - cf. BLAND, GOLDFARB and TODD (1981) and SCHRADER (1982) for surveys. We will not go into the numerical details of these modifications. Our aim is to give more general versions of this algorithm which will enable us to show that the problems discussed in Chapter 2 are equivalent with respect to polynomial time solvability and, by applying these results, to unify various algorithmic approaches to combinatorial optimization. The applicability of the ellipsoid method to combinatorial optimization was discovered independently by KARP and PAPADIMITRIOU (1980), PADBERG and RAO (1981), and GROTSCHEL, LOVASZ and SCHRIJVER (1981). 

We do not believe that the ellipsoid method will become a true competitor of the simplex algorithm for practical calculations. We do, however, believe that the ellipsoid method has fundamental theoretical power since it is an elegant tool for proving the polynomial time solvability of many geometric and combinatorial optimization problems. 

YAMNITSKI and LEVIN (1982) gave an algorithm - in the spirit of the ellipsoid method and also based on the research in the Soviet Union mentioned above - in which ellipsoids are replaced by simplices. This algorithm is somewhat slower than the ellipsoid method, but it seems to have the same theoretical applicability. 

Khachiyan's achievement received an attention in the nonscientific press that is - to our knowledge - unpreceded in mathematics. Newspapers and journals like The Guardian, Der Spiegel, Nieuwe Rotterdamsche Courant, Nepszabadsag, The Daily Yomiuri wrote about the "major breakthrough in the solution of real-world problems". The ellipsoid method even jumped on the front page of The New York Times: "A Soviet Discovery Rocks World of Mathematics" (November 7, 1979). Much of the excitement of the journalists was, however, due to exaggerations and misinterpretations - see LAWLER (1980) for an account of the treatment of the implications of the ellipsoid method in the public press. 

Similar attention has recently been given to the new method of KARMARKAR (1984) for linear programming. Karmarkar's algorithm uses an approach different from the ellipsoid method and from the simplex method. Karmarkar's algorithm has a better worst-case running time than the ellipsoid method, and it seems that this method runs as fast or even faster than the simplex algorithm in practice.

<!-- page 78 -->

66 Chapter 3. The Ellipsoid Method 

But Karmarkar's algorithm requires - like the simplex method - the complete knowledge of the constraint system for the linear programmming problem. And thus - as far as we can see - it cannot be used to derive the consequences to be discussed in this book. 

The unexpected theoretical and practical developments in linear programming in the recent years have prompted a revival of research in this area. The nonlinear approach to linear programming - using techniques like the Newton method and related descent procedures - receives particular attention. A number of further polynomial time methods for the solution of linear programming problems have been suggested - see for instance IRI and IMAI (1986), DE GHELLINCK and VIAL (1986), BETKE and GRITZMANN (1986), and SONNEVEND (1986) - and are under investigation with respect to their theoretical and practical behaviour. It is conceivable that careful implementations of these methods and, possibly, combinations of these methods with the simplex algorithm will lead to good codes for linear programming problems. Such codes may become serious competitors for the simplex codes that presently dominate the "LP-market". A thorough computational and theoretical study of such prospects is the recent paper GILL, MURRAY, SAUNDERS, TOMLIN and WRIGHT (1986), where variants of Karmarkar's algorithm are discussed in a general framework of projected Newton barrier methods and where these are compared with several versions of the simplex method with respect to practical efficiency for various classes of LP-problems. 

###### **3.1 Geometric Background and an Informal Description** 

The purpose of this section is to explain the geometric idea behind the ellip­ soid method, to give an informal description of it, to demonstrate some proof techniques, and to discuss various modifications. We begin by summarizing wellknown geometric facts about ellipsoids. Then we describe the ellipsoid method for the special case of finding a point in a polytope that is explicitly given by linear inequalities and known to be empty or full-dimensional. We also present proofs of a few basic lemmas, and finally, computational aspects of the ellipsoid method are discussed, in particular questions of "rounding" and quicker "shrink­ ing". Proofs of more general results than described in this section can be found in Sections 3.2 and 3.3. 

The problems we address are trivial for the case of one variable. So we assume in the proofs throughout Chapter 3 that _n >_ 2. 

###### **Properties of Ellipsoids** 

**A** set **_E_ £ R**<sup>**n**</sup> is an **ellipsoid** if there exists a vector a e R " and a positive definite nxn-matrix _A_ such that 

**(3.1.1)** **_E =E(A,a) :=_ {xeR**<sup>**w**</sup> **|** **_(x - a)_**<sup>**_T_**</sup> **_A~_**<sup>**_l_**</sup> **_(x - a) <_ 1}.** 

(It will become clear soon that using _A'_<sup>_1_</sup> here, which is also a positive definite matrix, is more convenient than using _A.)_ Employing the ellipsoidal norm || _\\A_

<!-- page 79 -->

3.1 Geometric Background and an Informal Description 67 

defined in Section 0.1 we can write equivalently 

**(3.1.2)** **_E(A9a) = {x_ e R" |** **_\\x-a\\A <_ 1},** 

that is, the ellipsoid _E(A,a)_ is the unit ball around _a_ in the vector space R" endowed with the norm || _\\A._ So in particular, the unit ball S(0,1) around zero (in the Euclidean norm) is the ellipsoid _E(I,0)._ Note that _E_ determines _A_ and _a_ uniquely. The vector _a_ is called the **center** of £, and we say that _E(A9a)_ is the **ellipsoid associated with** _A_ **and** _a._ 

For every positive definite matrix _A_ there exists a unique positive definite matrix, denoted by _A_<sup>_l/2_</sup> _,_ such that _A = A_<sup>_l/2_</sup> _A_<sup>_l/2_</sup> _._ It follows by a simple calculation that 



Thus every ellipsoid is the image of the unit ball under a bijective affine trans­ formation. 

There are some interesting connections between geometric properties of the ellipsoid _E_ = _E(A,a)_ and algebraic properties of the matrix _A_ which we want to point out here. Recall from (0.1.3) that all eigenvalues of _A_ are positive reals. The diameter of _E_ is the length of a longest axis and is equal to 2>/A, where A is the largest eigenvalue of _A._ The longest axes of _E_ correspond to the eigenvectors belonging to A. The width of _E_ is the length of a shortest axis which is 2V% where _X_ is the smallest eigenvalue of _A._ These observations imply that the ball _S(a, y/X)_ is the largest ball contained in _E(A,a)_ and that _S(a,V\)_ is the smallest ball containing _E(A,a)._ In fact, this is the geometric contents of inequality (0.1.9). Moreover, the axes of symmetry of _E_ correspond to the eigenvectors of _A._ 

Figure 3.1 shows an ellipsoid graphically. It is the ellipsoid _E(A,0)_ ^ R<sup>2</sup> with _A =_ diag((16,4)<sup>r</sup> ). The eigenvalues of _A_ are A = 16 and _X =_ 4 with corresponding eigenvectors _e\ =_ (l,0)<sup>r</sup> and _e2 =_ (0, l)<sup>r</sup> . So the diameter of £(,4,0) is _2y/X_ = 8, while the width is _2Vl =_ 4. 

**Figure 3.1** 

The volume of an ellipsoid _E = E(A,a)9_ denoted by vol(E), depends only on the determinant of _A_ and on the dimension of the space. More exactly, we have (3.1.4) **_vo\(E(A9a)) = VdetA- Vn9_**

<!-- page 80 -->

###### **68 Chapter 3. The Ellipsoid Method** 

where _Vn_ is the volume of the unit ball 5(0,1) in R". It is well known that 



where 



is the **gamma-function.** The gamma-function satisfies 



We will frequently need bounds on _Vn._ It turns out that for our purposes it will be enough to use the very rough estimates 



which are derived from the facts that 5(0,1) contains { x e R " | 0 < x , < _1/nJ_ = 1, ..., _n}_ and that 5(0,1) is contained in {xeR"| HxH^ < 1}. 

If x i—» _Dx_ + _d_ is a bijective affine transformation _T_ then _vo\(T(E(A,a))) = detDVdeiA_ • _Vn._ This in particular shows that 



that is, the quotient of the volumes of two ellipsoids is invariant under bijective affine transformations. 

It will be necessary for us to optimize linear objective functions over ellipsoids. This is easy and can be derived from the obvious fact that, for _c_ ^ 0, max _c_<sup>_T_</sup> _x, x_ G 5(a, 1) is achieved at the vector a + c/||c||. Namely, suppose that _E(A,a)_ c ]R<sup>n</sup> is an ellipsoid and let c e R" \ {0}. Set _Q_ := _A_<sup>_l/2_</sup> _._ Recall from (3.1.3) that _QT_<sup>_l_</sup> _E(A9a)_ = 5(0,1) + _Q~_<sup>_x_</sup> _a = S(Q~_<sup>_l_</sup> _a,_ 1) and thus 



By setting

<!-- page 81 -->

3.1 Geometric Background and an Informal Description 69 

we therefore obtain 



This means that zmax maximizes and _zm{n_ minimizes _c_<sup>_T_</sup> _x_ over _E(A9a)._ The line connecting zmax and zmjn goes through the center _a_ of _E(A,a)_ and has direction _b._ In Figure 3.2 we show the ellipsoid _E(A,a)_ with _A =_ diag((16,4)<sup>r</sup> ), _a_<sup>_T_</sup> _=_ (1,0.5) and objective function _c_<sup>_T_</sup> = (—2,-3). From (3.1.7) we obtain _b_<sup>_T_</sup> _=_ (—3.2,-1.2), z£ax = (1,0.5) + (-3.2,-1.2) = (-2.2,-0.7) and z£in = (1,0.5) - (-3.2,-1.2) - (4.2,1.7). 

**Figure 3.2** 

It is a well-known fact that every convex body is contained in a unique ellipsoid of minimal volume and contains a unique ellipsoid of maximal volume. Apparently, these two results have been discovered independently by several mathematicians - see for instance DANZER, GRUNBAUM and KLEE (1963, p. 139). In particular, these authors attribute the first result to K. Lowner. JOHN (1948) proved the following more general theorem, the "moreover" part of which will be of interest later. 

**(3.1.9) Theorem.** _For every convex body K_ c IR" _there exists a unique ellipsoid E of minimal volume containing K. Moreover, K contains the ellipsoid obtained from E by shrinking it from its center by a factor ofn._ □ 

Let us call the minimum volume ellipsoid containing a convex body _K_ the **Lowner-John ellipsoid** of _K._ In formulas, the second part of Theorem (3.1.9) states that, if _E(A,a)_ is the Lowner-John ellipsoid of _K,_ then _K_ contains the ellipsoid _E(n~_<sup>_2_</sup> _A,a)._ 

For a regular simplex S, the Lowner-John ellipsoid is a ball _E(R_<sup>_2_</sup> _I,a)_ with an appropriate radius _R_ around the center of gravity _a_ of _S._ The concentrical ball _E(n~_<sup>_2_</sup> _R_<sup>_2_</sup> _I,a)_ is the largest ellipsoid contained in _S._ This shows that the parameter _n_ in Theorem (3.1.9) is best possible.

<!-- page 82 -->

###### **70 Chapter 3. The Ellipsoid Method** 



<!-- Start of picture text -->
(a)  (b)<br><!-- End of picture text -->

**Figure 3.3** 

In general, the Lowner-John ellipsoid of a convex body _K_ is hard to compute. We will, however, show in Section 4.6 that, under certain assumptions on _K,_ good approximations of it can be computed in polynomial time. In the ellipsoid method and its variants, Lowner-John ellipsoids of certain ellipsoidal sections are used; and for these Lowner-John ellipsoids, explicit formulas are known. We will describe some of them. 

Suppose _E(A9a)_ is an ellipsoid and _c eJRJ_<sup>_1_</sup> \ {0}. Set 



So _E'(A, a9c)_ is one half of the ellipsoid _E(A,a)_ obtained by cutting _E(A,a)_ through the center _a_ using the hyperplane {x e R" | _c_<sup>_T_</sup> _x_ = _c_<sup>_T_</sup> _a}._ The LownerJohn ellipsoid of _E'(A,_ a, _c)_ is the ellipsoid _E(A\a')_ given by the following formu­ las: 







where _b_ is the vector defined in (3.1.7). In Figure 3.3 we show the LownerJohn ellipsoids _E(A\d)_ of two halfellipsoids _E\A,a,c),_ where in (a), _A_ = diag((l,25/4)<sup>r</sup> ), _a_ = 0, _c_ = (25,-4) and in (b), _A =_ diag((16,4)<sup>r</sup> ), _a =_ 0, _c_ = (—2,— _3)_<sup>_T_</sup> _._ The halfellipsoids _E'(A,a,c)_ are the dotted regions. 

Note that the center _d_ of the Lowner-John ellipsoid _E(A',a!)_ of _E'(A9 a, c)_ lies on the line through the vectors _zmSLX_ and _zm\n_ - see (3.1.7). More exactly, one can

<!-- page 83 -->

3.1 Geometric Background and an Informal Description 71 

get from _a_ to _d_ by making a step from _a_ towards zmin of length ^||z m i n — tf||Moreover, the boundary of _E(A\a')_ touches _E'(A,a,c)_ in the point zmjn and in the set {x | ||x — _a\\A_ = 1} H {x | _c_<sup>_T_</sup> _x = c_<sup>_T_</sup> _a}._ In R<sup>2</sup> the last set consists of two points only - see Figure 3.3 - while in R<sup>3</sup> this is an ellipse. 

We will see later that the algorithm described by Khachiyan makes use of the Lowner-John ellipsoid of _E'(A,_ a, _c)._ There are modifications of this method using Lowner-John ellipsoids of other ellipsoidal sections. Here we will describe those that we use later - see BLAND, GOLDFARB and TODD (1981) for further details. So suppose _E(A,a)_ is an ellipsoid and _c e_ R" \ {0}, _y_ e R. It follows from (3.1.8) that the hyperplane 



has a nonempty intersection with _E(A,a)_ if and only if _c_<sup>_T_</sup> _zm\n < y < c_<sup>_T_</sup> _zmsiX,_ that is, if and only if 



For notational convenience, let us set 





Then _H_ intersects _E(A,a)_ if and only if 



The number a can be interpreted as the signed distance of the center _a_ from the boundary of the halfspace {x | _c_<sup>_T_</sup> _x < y}_ in the space R" endowed with the norm || _\\A-i._ (The distance is nonpositive if a is contained in the halfspace.) 

We want to cut _E(A,a)_ into two pieces using _H_ and to compute the LownerJohn ellipsoid of the piece contained in {x | _c_<sup>_T_</sup> _x < y}._ For 



the Lowner-John ellipsoid _E(A\a!)_ can be determined as follows. 

_If-I_ < a < -1/n _then E{A\a!)_ = _E(A,a). If—l/n_ < a < 1 _then E(A\d) is given by_ 



where _b_ is the vector defined in (3.1.7). Note that if y = _c_<sup>_T_</sup> _a_ then _E'{A,a,c,y)_ = _E'{A,a,c)_ and formulas (3.1.16) and (3.1.17) reduce to formulas (3.1.11) and

<!-- page 84 -->

72 Chapter 3. The Ellipsoid Method 

(3.1.12). So in formulas (3.1.11) and (3.1.12) we compute the Lowner-John ellipsoid of the section _E(A,a,c)_ of _E(A,a)_ that is obtained by cutting with _H_ through the center _a._ We call this a **central cut.** If 0 < a < 1 then _E'(A,a,c9y)_ is strictly contained in _E'{A,_ a, c). This means that we cut off a larger piece of _E(A,a),_ and therefore _c_<sup>_T_</sup> _x < y_ is called a **deep cut.** If —1/n < a < 0 then we leave more of _E(A,a)_ than the "half" £'(v4,a,c), and we call _c_<sup>_T_</sup> _x < y SL_ **shallow cut;** but in this case the Lowner-John ellipsoid of _E'(A,_ a, _c,y)_ is still strictly smaller than _E{A,a),_ in the sense that it has a smaller volume. (We shall see later that a volume reduction argument will prove the polynomial time termination of the ellipsoid method.) 

It is also possible to compute explicit formulas for the Lowner-John ellipsoid of _E(A,a)_ fl _{x_ | / < _c_<sup>_T_</sup> _x <_ y}, i. e., for an ellipsoidal section determined by **parallel cuts.** However, the formulas are quite horrible - see BLAND, GOLDFARB and TODD (1981). We will need a special case of this, namely the Lowner-John ellipsoid of an ellipsoidal section determined by **centrally symmetric parallel cuts,** i. e., of 

**(3.1.18)** **_E"(A,_ a, c,** **_y) := E(A, a) f) {x_ e R**<sup>**n**</sup> **|** **_c_**<sup>**_T_**</sup> **_a - y < c_**<sup>**_T_**</sup> **_x < c_**<sup>**_T_**</sup> **_a_ +** **_y}9_** 

where _y >_ 0. Similarly as in (3.1.13), let a = _—y/Vc_<sup>_T_</sup> _Ac._ It turns out that the Lowner-John ellipsoid of _E"(A9a,c,y)_ is the ellipsoid _E(A\a')_ defined as follows. 

**_If oi < -1/y/n then E(A!,d) = E(A,a). If-l/y/n_ < a < 0** **_then E(A\a') is given by_** 





<!-- Start of picture text -->
W  (b)  (c)  (d)<br><!-- End of picture text -->

**Figure 3.4a-d** 

Figure 3.4 shows the four types of cuts used in various versions of the ellipsoid method. In all cases we assume that _E(A,a)_ is the unit ball 5(0,1). Let _c :=_

<!-- page 85 -->

3.1 Geometric Background and an Informal Description 73 

(—1,0)' be the vector used to cut through _E(A,a)._ Picture (b) shows the LownerJohn ellipsoid of the dotted area _E'(A,a,c)_ = 5(0,1) fl {x | _x\ >_ 0}, a central cut. Picture (a) shows the Lowner-John ellipsoid of the dotted set _E'(A,a,c,—_ 1/2) = 5(0, l)fl{x | xj > 1/2}, a deep cut. Picture (c) shows the Lowner-John ellipsoid of _E'(A,a,c,_ 1/3) = 5(0,1) fl {x | xi > —1/3}, a shallow cut; while the Lowner-John ellipsoid of _E"{A,a,c,_ 1/4) = 5(0,1) D {x | -1/4 < _Xl_ < 1/4} is displayed in picture (d). This set is determined by a centrally symmetric parallel cut. 

###### **Description of the Basic Ellipsoid Method** 

To show the basic idea behind the ellipsoid method, we describe it now as a method to solve the strong nonemptiness problem for explicitly given polytopes that are either empty or full-dimensional. The input for our algorithm is a **system of inequalities** _c[x < yi9 i_ = 1,..., m, with _n_ variables in **integral coefficients.** We would like to determine whether 

(3.1.21) _P_ := {x e R<sup>n</sup> | _cfx < yi9 i_ = 1, ..., _m}_ = {x | _Cx < d]_ 

is empty or not, and if it is nonempty, we would like to find a point in _P_ . In order to get a correct answer the input must be accompanied by the following guarantees : 

(3.1.22) _P_ is bounded. 

(3.1.23) If _P_ is nonempty, then _P_ is full-dimensional. 

It will turn out later that the certificates (3.1.22) and (3.1.23) are not necessary. The (appropriately modified) method also works for possibly unbounded polyhedra that are not full-dimensional. Moreover, we can handle polyhedra defined by inequalities that are provided by a separation oracle, that is, the inequalities need not be given in advance. To treat all these additional possibilities now would only obscure the lines of thought. Thus, in order to explain the ideas underlying the ellipsoid method, we restrict ourselves to the special case described above. 

Recall the well-known method of catching a lion in the Sahara. It works as follows. Fence in the Sahara, and split it into two parts; check which part does not contain the lion, fence the other part in, and continue. After a finite number of steps we will have caught the lion - if there was any - because the fenced-in zone will be so small that the lion cannot move anymore. Or we realize that the fenced-in zone is so small that it cannot contain any lion, i. e., there was no lion at all. In order to illustrate the ellipsoid method by this old hunter's story we have to describe what our Sahara is, how we split it into two parts, how we fence these in, and when we can declare the lion caught or nonexistent. 

For the Sahara we choose a ball around the origin, say 5(0,/*), that contains our polytope P, the lion. If the system of inequalities (3.1.21) contains explicit upper and lower bounds on the variables, say /, < x, < _uh i_ = 1, ..., _n_ then a radius _R_ with _P_ ^ _S(0,R)_ is easily found. Take for instance 

**(3.1.24)** **_R_ :=** **_y/TUmaxlujjf}._** 

If bounds on the variables are not given explicitly we can use the information that _C_ and _d_ are integral and that _P_ is a polytope to compute such a radius _R,_ namely we have:

<!-- page 86 -->

###### **74 Chapter 3. The Ellipsoid Method** 



Recall that _(C,d)_ denotes the encoding length of C and _d -_ see Section 1.3. (Since we do not want to interrupt the flow of thought, the proofs of all lemmas stated in this subsection are postponed to the next subsection.) 

Now we have the starting point for the ellipsoid method. We know that _P_ is in S(0,ft) with _R_ given by (3.1.24) or (3.1.25). This ball around the origin will be our first ellipsoid _E(Aoyao)_ (which is clearly given by setting _AQ_ := _R_<sup>_2_</sup> _I_ and ao = 0). 

Let us now describe the /c-th step, _k >_ 0, of the procedure. By construction, the current ellipsoid 



contains P. The ellipsoid _Ek_ has one distinguished point, its center _ak,_ and we have it explicitly at hand. So we can substitute _ak_ into the inequality system (3.1.21) and check whether all inequalities are satisfied. If this is the case, we can stop, having found a feasible solution. If the center is not feasible, then at least one inequality of the system (3.1.21) must be violated, let us say _c_<sup>_T_</sup> _x < y._ So we have _c_<sup>_T_</sup> _ak > y._ The hyperplane _{x \ c_<sup>_T_</sup> _x_ = _c_<sup>_T_</sup> _ak)_ through the center _ak_ of _Ek_ cuts _Ek_ into two "halves", and we know from the construction that the polytope _P_ is contained in the half 



Therefore we choose, as the next ellipsoid £fc+i in our sequence, the Lowner-John ellipsoid of _E'{Ak,ak,c),_ which is given by formulas (3.1.11) and (3.1.12). And we continue this way by successively including _P_ into smaller and smaller ellipsoids. 

The question to be answered now is: When can we stop? Clearly, if we find a point in P, we terminate. But how long do we have to continue the iterations if no feasible point is obtained? The stopping criterion comes from a volume argument. Namely, we know the initial ellipsoid _S(OyR)_ and therefore we can estimate its volume, e. g., through (3.1.6). In each step _k_ we construct a new ellipsoid _Ek+i_ whose volume is strictly smaller than that of _Ek._ More precisely, one can show: 

**(3.1.28) Lemma.** 



By our guarantees (3.1.22) and (3.1.23) we are sure that our polytope _P_ has a positive volume, unless it is empty. One can use the integrality of the data and the fact that _P_ is a polytope to prove

<!-- page 87 -->

**3.1 Geometric Background and an Informal Description 75** 







Now we can finish our analysis. We can estimate the volume of the initial ellipsoid from above, and the volume of P, if P is nonempty, from below; and we know the shrinking rate of the volumes. Therefore, we iterate until the present ellipsoid has a volume that is smaller than the lower bound (3.1.29) on the volume _of P._ If we have reached this situation, in step _N_ say, we can stop since we know that 





This is clearly impossible, and we can conclude that P is empty. The number _N_ of iterations that have to be done in the worst case can be estimated as follows. If we choose 

(3.1.31) JV := _2n((2n +_ 1)<C) + _n(d) -_ n<sup>3</sup> ) 

then it is easy to see that _vol(EN) <_ 2~(<sup>n+1</sup> ^<sup>c</sup> ><sup>+</sup> " (for an elaboration, see Lemma (3.1.36)). Combining this with (3.1.29) we see that (3.1.30) holds for this _N._ Our description of the ellipsoid method (except for implementational details) is complete and we can summarize the procedure. 

**(3.1.32) The Basic Ellipsoid Method** (for the strong nonemptiness problem for full-dimensional or empty polytopes). 

**Input:** _An mxn-inequality system Cx < d with integral coefficients. We assume that the data are accompanied by a guarantee that P = {x e_ R" | Cx < _d] is bounded and either empty or full-dimensional._ 

###### **Initialization:** _Set_ 

(a) _k :=_ 0, (b) _N_ :=2n((2n+l)(C) + n(</)-n<sup>3</sup> ), 

(c) _A0_ := _R_<sup>_2_</sup> _I_ with _R_ := v / "2 < c ^"" 2 (or use any valid smaller _R_ as, for example, given in (3.1.24)), _OQ_ := 0 (so _EQ_ := _E(Ao,ao)_ is the initial ellipsoid). 

###### **General Step:** 

- (d) _Ifk = N, STOP!_ (Declare P empty.) 

- (e) _If ak_ e P, _STOP!_ (A feasible solution is found.) 

- (f) _Ifak $ P9 then choose an inequality, say c_<sup>_T_</sup> _x < y, of the system Cx <d that is violated by ak._

<!-- page 88 -->

###### **76 Chapter 3. The Ellipsoid Method** 

_Set_ 





We call algorithm (3.1.32) the **basic** ellipsoid method since it contains all the fundamental ideas of the procedure. To make it a polynomial time algorithm or to make it more efficient certain technical details have to be added. For instance, we have to specify how the vector _ak+\_ in (h) is to be calculated. Our formula on the right hand side of (h) leads to irrational numbers in general since a square root is computed in the formula for _b_ in (g). Nevertheless, the lemmas stated before prove that the basic ellipsoid method works - provided that the single steps of algorithm (3.1.32) can be implemented correctly (and efficiently). We will discuss this issue in the subsection after the next one. 

###### **Proofs of Some Lemmas** 

We now give the proofs of the lemmas stated above. We begin with a slight generalization of Lemma (3.1.25). 

(3.1.33) Lemma. _If P_ = {x e R" | _Cx < d) is a polyhedron and C, d are integral, then all vertices of P are contained in the ball around 0 with radius R_ := _y/nl^_<sup>_C4)_</sup> _-_<sup>_n_</sup> _\ In particular, ifP is a polytope then P_ c _S(0,R)._ 

**Proof.** In order to show that the vertices of _P_ are in 5(0, _R)_ with the _R_ given above, we estimate the largest (in absolute value) component of a vertex of _P_ . Clearly, if we can find a number _t >_ 0 such that no vertex of _P_ has a component which (in absolute value) is larger than _ty_ then the vertices of _P_ are contained in _{x_ | — _t <_ Xjf < _tj_ = 1, ..., n}, and thus in 5(0, _y/nt)._ From polyhedral theory we know that for each vertex _v_ of _P_ there is a nonsingular subsystem of _Cx < d_ containing _n_ inequalities, say _Bx < b,_ such that _v_ is the unique solution of _Bx = b._ By Cramer's rule, each component u, of _v_ is given by 



where we obtain J5, from _B_ by replacing the i-th column of _B_ by the vector _b._ Since _B_ is integral and nonsingular, we have that | _detB\ >_ 1, and so |t?,-| < | det _Bt\._ By (1.3.3) (c)

<!-- page 89 -->

**3.1 Geometric Background and an Informal Description 77** 

And thus, since (£,) < (C,d), 



Therefore, setting _R_ := _y/n2^_<sup>_c_</sup> _^~_<sup>_n_</sup> we can conclude that all vertices of _P_ are contained in _S(0,R)._ □ 

The reader is invited to find better estimates for _R,_ for instance by using the Hadamard inequality (0.1.28) directly and not only via (1.3.3). 

Next we prove (3.1.28) and estimate how much the volume of the LownerJohn ellipsoid of the halfellipsoid _E'(Ak,ak,c)_ shrinks compared with the volume **of** **_E(Ak,ak)._** 

**(3.1.34) Lemma.** _Let E ^IR" be an ellipsoid and E' be the ellipsoid obtained fromE using formulas_ (3.1.7), (3.1.11), (3.1.12) _for some vector c_ e!R"\{0}. _Then_ 



**Proof.** To estimate the volume quotient, let us assume first, that the initial ellipsoid is _F_ := £(/,0) i. e., the unit ball around zero, and that the update vector _c_ used to compute _b_ in (3.1.7) is the vector (—1,0, ..., _0)_<sup>_T_</sup> _._ In this case we obtain from (3.1.7), (3.1.11), and (3.1.12): 



From this and (3.1.4) we conclude for the volumes of _F_ and _F'_ := _E(A\a'):_ 



**Hence, by taking the natural logarithm In, we obtain:**

<!-- page 90 -->

###### **78 Chapter 3. The Ellipsoid Method** 

**Using the power series expansion lnx = XT=1(—1)***<sup>**+1**</sup> **(*** **_—_ 1)V& for 0 < x < 2, we obtain** 



**and thus the claim is proved for our special choice of the initial ellipsoid and** **_c._ Now let** **_E — E(A9a)_ be any ellipsoid and** **_E_**<sup>**_r_**</sup> **_= E(A\d)_ be an ellipsoid constructed from** **_E_ using the formulas (3.1.7), (3.1.11), and (3.1.12) for some vector** **_ceR_**<sup>**_n_**</sup> **_\_ {0}. By (3.1.3),** **_E = A_**<sup>**_l_**</sup> **_'_**<sup>**_2_**</sup> **_E(I90) + a = A_**<sup>**_l_**</sup> **_'_**<sup>**_2_**</sup> **_F_ +** **_a._ Clearly, there is an orthogonal matrix, say** **_Q,_ which rotates** **_A_**<sup>**_l/2_**</sup> **_c_ into a positive multiple of (—1,0, ..., 0), that is, there is an orthogonal matrix** **_Q_ such that** 



###### **Then** 



**is a bijective affine transformation with** **_T~_**<sup>**_l_**</sup> **_(x)_ =** **_QA~_**<sup>**_l_**</sup> **_/_**<sup>**_2_**</sup> **_(x_ —** **_a)._ Now** 



**and similarly for the ellipsoid** **_F'_ defined above, we obtain** **_T{F')_ = £'. In the subsection about properties of ellipsoids we have seen that the quotient of the volumes of two ellipsoids is invariant under bijective transformations. Thus we have** 



**which completes the proof.** 

**□**

<!-- page 91 -->

**3.1 Geometric Background and an Informal Description 79** 

The following lemma proves (3.1.29) and shows the interesting fact that the volume of a full-dimensional polytope cannot be "extremely small", that is, a lower bound on vol(P) can be computed in polynomial time. 

**(3.1.35) Lemma.** _If P = {x e JR._<sup>_n_</sup> _\ Cx < d} is a full-dimensional polytope and the matrix C and the vector d are integral then_ 



**Proof.** From polyhedral theory we know that every full-dimensional polytope P in R" contains _n_ + 1 vertices _vo,v\,_ ..., _vn,_ say, that are affinely independent. The convex hull of these vertices forms a simplex _S_ that is contained in P. Thus, the volume of P is bounded from below by the volume of _S._ The volume of a simplex can be determined by a well-known formula, namely we have 



det _Bn_ 

Now recall that, for every vertex _Vj,_ its i-th component is of the form ——-r- by Cramers rule, where _Bj_ is a submatrix of C and £,, a submatrix of (C,d). So we obtain 



where w0, ..., _un_ are integral vectors in R". Since the last determinant above is a nonzero integer, and since by (1.3.3) (c), |detP ;| < _2_<sup>_{c)_</sup> _~_<sup>_n_</sup> holds, we get 



Therefore, using _n\ < 2_<sup>_n_</sup> , we obtain 





The last lemma in this sequence justifies the choice (3.1.31) of the number _N_ of iterations of the general step in the basic ellipsoid method. 

**(3.1.36) Lemma.** _Suppose P_ = {x e R<sup>w</sup> | _Cx < d) is a full-dimensional polytope and Cx < d is an integral inequality system. If EQ_ = _E(A0,ao) with OQ_ = 0, _Ao_ = _R_<sup>_2_</sup> _I and R_ = _\/n2^_<sup>_C4)_</sup> _~_<sup>_n2_</sup> _is the initial ellipsoid, and if the general step of the basic ellipsoid method_ (3.1.32) _is applied N_ := 2n((2n + 1)<C) + _n(d) - n_<sup>_3_</sup> _) times then_ 

_vo\(EN) < 2^_<sup>_n+X){c)W_</sup> _<_ vol(P).

<!-- page 92 -->

**80 Chapter 3. The Ellipsoid Method** 

**Proof.** Since £ 0 £ {* **e** R" | ||x||oo < _R}y_ we have 

vol(£0) < 2"#<sup>w</sup> = _nnl22n^c4)~nl+n_ = 2<sup>n</sup> (<<sup>c</sup> '^-<sup>n2</sup> +<sup>1+lo</sup> sM/<sup>2</sup> ) < 2<sup>M(c</sup> '<sup>d></sup> . 

By (3.1.34), in each step of the basic ellipsoid method the volume of the next ellipsoid shrinks at least with the factor _e~_<sup>_l_</sup> _^_<sup>_2n)_</sup> _._ Thus after _N_ steps we get 

vol(£N) < _e-_<sup>_N/i7n)_</sup> vol(£0) < 2-<sup>N/(2</sup> "<sup>)+</sup> "<<sup>c</sup> ^ = 2-<sup>(</sup> "<sup>+1)(c>+n3</sup> < vol(P), 

where the last inequality follows from (3.1.35). The equality above is, in fact, the defining equality for _N_ . This proves our claim. □ 

The reader will have noticed that most of the estimates in the proofs above are quite generous. By a somewhat more careful analysis one can improve all crucial parameters slightly to obtain a smaller upper bound _N_ on the number of iterations of the ellipsoid method. Since our main point is that the upper bound is polynomial we have chosen a short way to achieve this. As far as we can see, however, the order of magnitude of _N9_ which is _0(n_<sup>_2_</sup> _(C,d)),_ cannot be improved. 

###### **Implementation Problems and Polynomiality** 

To estimate the running time of the basic ellipsoid method (3.1.32) in the worst case, let us count each arithmetic operation as one elementary step of the algorithm. The initialization (a), (b), (c) can obviously be done in _0(m_ • _n)_ elementary steps. In each execution of the general step (d),..., (i) of (3.1.32) we have to substitute _a^_ into the system _Cx < d_ which requires _0(mn)_ elementary steps, and we have to update a* and _Ak_ in (h), (i). Clearly (h) needs _0(n)_ elementary steps while (i) requires _0(n_<sup>_2_</sup> _)_ elementary steps. The maximum number of times the general step of (3.1.32) is executed is bounded from above by _N = 2n((2n_ + 1)(C) + _n{d)_ - n<sup>3</sup> ) = _0(n_<sup>_2_</sup> _(C,d))._ Since _P_ is a polytope we have _m > n,_ and thus the total number of elementary steps of the basic ellipsoid method is _0(mn_<sup>_3_</sup> _(C9d))._ So we have found a polynomial upper bound on the number of elementary steps of the basic ellipsoid method. 

However, there are certain problems concerning the implementation of some of the elementary steps. We take a square root in step (c) to calculate JR, SO we may obtain an irrational number. One can take care of this by rounding _R_ up to the next integer. But, in fact, we only need the rational number JR<sup>2</sup> in the initialization of _Ao,_ so we do not have to compute _R_ at all. A more serious problem comes up in the general step. The vector _b_ calculated in (g) is in general irrational, and so is a*+i. Since irrational numbers have no finite representation in binary encoding, we are not able to calculate the center a*+i exactly. Thus, in any implementation of the ellipsoid method we have to round the coefficients of the entries of the center of the next ellipsoid. This causes difficulties in our analysis. Namely, by rounding _a^\_ to some vector 3*+i 6 Q", say, we will translate the ellipsoid _Ek+\_ slightly to the ellipsoid _Ek+i '•= E(Ak+u3k+i)-_ Recalling that **_Ek+\_** is the ellipsoid of minimum volume containing the halfellipsoid _E'(Ak,ak,c)_ -

<!-- page 93 -->

**3.1 Geometric Background and an Informal Description 81** 

cf. (3.1.27) - we see that _Ek+\_ does not contain £'(^,^,c) any more. So it may happen that the polytope _P_ c _E'iA^a^c)_ is not contained in £fc+i either. And therefore, our central proof idea of constructing a sequence of shrinking ellipsoids each containing _P_ is not valid any more. 

There is a further issue. Observe that the new matrix _Ak+\_ calculated in (i) is rational, provided _Ak_ and _c_ are. But it is not clear a priori that the entries of _Ak+i_ do not grow too fast. 

All these difficulties can be overcome with some effort. We will describe here the geometric ideas behind this. The concrete mathematical analysis of the correctness and implementability of these ideas will be given in Section 3.2. 

We have seen that rounding is unavoidable in the calculation of the center afc+i- We will do this as follows. We write each entry of _ak+\_ in its binary representation and cut off after _p_ digits behind the binary point, where _p_ is to be specified. In other words, we fix a denominator _2_<sup>_P_</sup> and approximate each number by a rational number with this denominator. To keep the growth of the encoding lengths of the matrices _Ak+\_ under control, we apply the same rounding method to the entries of _Ak+\._ As remarked before, rounding of the entries of the center results in a translation of the ellipsoid. By rounding the entries of _Ak+\_ we induce a change of the shape of the ellipsoid in addition. The two roundings may produce a new ellipsoid which does not contain P. Moreover, by rounding a positive definite matrix too roughly positive definiteness may be lost. So we also have to take care that the rounded matrix is still positive definite. It follows that we should make _p_ large enough, subject to the condition that all numbers coming up during the execution of the algorithm are of polynomial encoding length. 

We still have to find a way to keep _P_ inside the newly calculated ellipsoid. Since we cannot move P, we have to do something with the new ellipsoid. One idea that works is to maintain the (rounded) center and to blow up the ellipsoid obtained by rounding the entries of _Ak+\_ in such a way that the blow-up will compensate the translation and the change of shape of the Lowner-John ellipsoid induced by rounding. The blow-up factor must be so large that the enlarged ellipsoid contains _P._ Clearly, we have to blow up carefully. We know from (3.1.28) that the shrinking rate is below 1; but it is very close to 1. In order to keep polynomial time termination, we have to choose a blow-up factor that on the one hand gives a sufficient shrinking rate and on the other, guarantees that _P_ is contained in the blown-up ellipsoid. This shows that the blow-up factor and the number _p_ determining the precision of the arithmetic influence each other, and they have to be chosen simultaneously to achieve all the goals at the same time. 

It turns out that appropriate choices of _N, p,_ and the blow-up factor <J can be made, namely if we choose

<!-- page 94 -->

**82 Chapter 3. The Ellipsoid Method** 

we can make all the desired conclusions. These modifications turn the basic ellipsoid method (3.1.32) into an algorithm that runs in polynomial time. 

From the practical point of view these considerations and modifications seem quite irrelevant. Note that the ellipsoid method requires problem-specific precision. But usually, our computers have fixed precision. Even software that allows the use of variable precision would not help, since the precision demands of the ellipsoid method in this version are so gigantic that they are hardly satisfiable in practice. Thus, in a computer implementation of the ellipsoid method with fixed precision it will be possible to conclude that one of the calculated centers is contained in P, but by stopping after _N_ steps we cannot surely declare _P_ empty. To prove emptiness, additional tests have to be added, based for instance on the Farkas lemma. 

By looking at the formulas we have stated for Lowner-John ellipsoids of various ellipsoidal sections - see (3.1.11), (3.1.12); (3.1.16), (3.1.17); (3.1.19), (3.1.20) - one can immediately see that a speed-up of the shrinking can be obtained by using deep or other cuts. There are many possibilities to "play" with the parameters of the ellipsoid method. To describe some of them let us write the basic iteration of the ellipsoid method in the following form 



where " « " means cutting off after the _p-th_ digit behind the point in the binary representation of the number on the right hand side. Following BLAND, GOLDFARB and TODD (1981) we call _p_ the **step parameter** (it determines the length of the step from _ak_ in the direction of _—b_ to obtain _ak+\)9_ <x the **dilatation parameter, r** the **expansion parameter** and **C** the **blow-up parameter** (this is the factor used to blow up the ellipsoid to compensate for the rounding errors). The ellipsoid method in perfect arithmetic (no rounding) as stated in (3.1.32) is thus given by 



It is a so-called central-cut method since it always uses cuts through the center of the current ellipsoid. The ellipsoid method with rounding and blow-up, i. e., the polynomial time version of (3.1.32) is thus defined by 



If _c_<sup>_T_</sup> _x < y_ is the violated inequality found in (f) of (3.1.32), then defining _a_ := _(c_<sup>_T_</sup> _ak_ — _y)/y/c_<sup>_T_</sup> _AkC_ as in (3.1.13) and setting

<!-- page 95 -->

**3.1 Geometric Background and an Informal Description 83** 

we obtain the **deep-cut ellipsoid method** (in perfect arithmetic). Note that since _c_<sup>_T_</sup> _cik > y,_ the hyperplane _{x \ c_<sup>_T_</sup> _x = y}_ is indeed a deep cut, and so the LownerJohn ellipsoid of _E'(Ak,ak,c,y) -_ see (3.1.15) - which is given through formulas (3.1.38), (3.1.39) (without rounding), and (3.1.42) has indeed a smaller volume than that of _E'(Ak,ak,c)_ used in (3.1.32). 

The use of deep cuts will - due to faster shrinking - in general speed up the convergence of the ellipsoid method. But one can also easily construct examples where the standard method finds a feasible solution more quickly. However, the use of deep cuts does not seem to change the order of magnitude of the number _N_ of iterations of the general step necessary to correctly conclude that _P_ is empty. So from a theoretical point of view, deep cuts do not improve the worst-case running time of the algorithm. 

Using a number a in (3.1.42) with — _\/n <_ a < 0 we obtain a **shallow-cut ellipsoid method.** Although - from a practical point of view - it seems ridiculous to use a shallow-cut method, since we do not shrink as much as we can, it will turn out that this version of the ellipsoid method is of particular theoretical power. Using this method we will be able to prove results which - as far as we can see - cannot be derived from the central-cut or deep-cut ellipsoid method. 

###### **Some Examples** 

The following examples have been made up to illustrate the iterations of the ellipsoid method geometrically. Let us first consider the polytope _P_ ^ R<sup>2</sup> defined by the inequalities 



This polytope is contained in the ball of radius 7 around zero. To find a point in _P,_ we start the basic ellipsoid method (3.1.32) with _E(A0,ao)_ where 



see Figure 3.5. The center _a0_ violates inequality (1). One iteration of the algorithm yields the ellipsoid _E(Aua\)_ also shown in Figure 3.5. The new center _a\_ violates (2). We update and continue this way. The fifth iteration produces the ellipsoid _E(A5,a5)_ displayed in Figure 3.6. In the 7-th iteration the ellipsoid _E(Al9a-j)_ shown in Figure 3.7 is found. Its center _a7 =_ (1.2661,2.3217)<sup>r</sup> is contained in _P._ The whole sequence of ellipsoids _E(AO,OQ)9_ ..., _E{A1,a1)_ produced in this example is shown in Figure 3.8.

<!-- page 96 -->

84 Chapter 3. The Ellipsoid Method 

**Figure 3.5** 

**Figure 3.6**

<!-- page 97 -->

85 

3.1 Geometric Background and An Informal Description 

**Figure 3.7** 

**Figure 3.8**

<!-- page 98 -->

86 Chapter 3. The Ellipsoid Method 

The pictures of the iterations of the ellipsoid method show clearly that in an update the ellipsoid is squeezed in the direction of _c_ while it is expanded in the direction orthogonal to _c._ If many updates are done with one and the same vector _c_ the ellipsoids become "needles". To demonstrate this effect, let us consider the polytope _P_ c R<sup>2</sup> defined by 



Starting the basic ellipsoid method with _E(Ao,ao)_ = S(0,1), we make five it­ erations until the center _a5_ = (211/243,0)<sup>r</sup> of the fifth ellipsoid _E(A5,a5)_ is contained in _P._ The six ellipsoids _E(Ao,ao),_ ..., _E(As,as)_ of this sequence are displayed in Figure 3.9 (a). If the ellipsoid method receives "flat" polytopes as its input, it is likely that the algorithm produces extremely flat ellipsoids, say of several kilometers length and a few millimeters width. This inevitably leads to numerical difficulties in practice. In such cases, some variants of the ellipsoid method frequently perform better empirically. For instance, the deep-cut ellipsoid method finds a feasible point of the polytope _P_ defined above in one iteration. This iteration is shown in Figure 3.9 (b). But there is no general result quantifying this improvement in performance. 



<!-- Start of picture text -->
(a)  (b)<br>Figure 3.9<br><!-- End of picture text -->

###### ***3.2 The Central-Cut Ellipsoid Method** 

We shall now give a description and analysis of the version of the basic ellipsoid method (3.1.32) where arithmetic operations are performed in finite precision and the errors induced by rounding are compensated for by blowing up the

<!-- page 99 -->

**3.2 The Central-Cut Ellipsoid Method 87** 

"rounded" Lowner-John ellipsoid. This section provides proofs of the claims about this method made in the previous section. In particular, the polynomial running time is established. Moreover, we do not restrict ourselves to the case of an explicitly given polytope, but we treat the general case of a circumscribed closed convex set given by a certain separation oracle. Our main result of this section can be stated as follows. 

**(3.2.1) Theorem.** _There exists an oracle-polynomial time algorithm, called the_ **central-cut ellipsoid method,** _that solves the following problem :_ 

**Input:** _A rational number s >_ 0 _and a circumscribed closed convex set (K_ ; n, _R) given by an oracle_ SEP* _that, for any y e_ Q<sup>M</sup> _and any rational number 5 >_ 0, _either asserts that y_ **e** _S(K,S) or finds a vector c e_ Q" _with_ ||e||oo = 1 _such that c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ + _5 for every xe K._ 

**Output:** _One of the following:_ 

- (i) _a vector ae S(K,e),_ 

- (ii) _a positive definite matrix A_ e Q<sup>nx</sup> " _and a point a_ e Q" _such that K_ **c** _E(Ay a) and\o\(E(A,a)) <_ e. 

Whenever we speak of the ellipsoid method without referring to a special version we will mean the central-cut ellipsoid method, to be described in the proof of Theorem (3.2.1). This method specifies a sequence of ellipsoids _Eo,Eu_ ..., _EN_ (i. e., a sequence of positive definite matrices _AQ,A\, ...9AN,_ and a sequence of centers _ao,a\,_ ..., _aN,_ with _Ek_ = _E(Ak,ak), k =_ 0, ..., N), that contain the given set _K,_ such that either at least one of the centers _a^_ satisfies _a^_ e _S(K,s)_ (so alternative (i) of (3.2.1) is achieved), or the last ellipsoid _EN_ has volume at most e. 

**Proof of Theorem** (3.2.1). The proof will be given in several steps. We first describe the method, then prove its correctness assuming that several lemmas hold. Finally the truth of the lemmas will be established. 

So let numbers n, _R, e_ and an oracle SEP^ be given as required in the theorem. Without loss of generality _e <_ 1. 

I. For the precise description of the algorithm we need the following parameters: 



The integer _N_ is the maximum number of iterations of the central-cut ellipsoid method, the rational number _8_ is the error we allow the oracle SEP* to make, and the integer _p_ is the precision parameter for representation of numbers. We assume throughout the algorithm that all numbers occurring are represented in binary form and are rounded to _p_ digits behind the point. Clearly, for every rational number given by a numerator and denominator, this binary approximation can be easily computed.

<!-- page 100 -->

###### **88 Chapter 3. The Ellipsoid Method** 

We initialize the procedure by setting: 



so that £ 0 = _S(0,R)_ and hence _K_ c £0. 

Assume _ak, Ak_ are found for some _k >_ 0. If /c = N, then the ellipsoid £^ = _E(AN,aN)_ has the property required in (ii) of (3.2.1) (we shall prove this later), and we stop. 

If _k < N,_ we call the oracle SEP^ with _y_ = _ak_ and the error parameter _6_ defined in (3.2.4). 

If SEP* concludes that a* _e_ S(X,<5), then by the choice of <5, _ak e S(K,e)9_ and we stop having achieved (i) of (3.2.1). 

If SEP* gives a vector _c e_ Q<sup>n</sup> with ||c||oo = 1 and _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _ak_ + (5 for all x e X, then we do the following computations: 



where the sign " « " in (3.2.6), (3.2.7) means that the left hand side is obtained by cutting the binary expansions of the numbers on right hand side after _p_ digits behind the binary point. This finishes the description of the central-cut ellipsoid method. 

II. To prove the correctness of the algorithm, we establish the following facts. (Recall that for a vector x, ||x|| denotes the Euclidean norm, and for a matrix _A, \\A\\_ denotes the spectral norm (0.1.16).) 







We shall prove these lemmas in III, IV, and V below. 

It follows from Lemma (3.2.8) that all the formulas on the right hand sides of (3.2.6), (3.2.7) are meaningful (no division by 0) and that the intermediate numbers (entries of _ak_ and _Ak)_ do not grow too large, i. e., have polynomial encoding lengths. This shows that all the arithmetic operations can be carried out in polynomial time. 

If the algorithm stops with _ak_ e _S(K,e)9_ then of course we have nothing to prove. If it stops with _k_ = _N,_ then by Lemma (3.2.9), _EN_ indeed contains _K._ Moreover, by Lemma (3.2.10) the volume of _EN_ satisfies

<!-- page 101 -->

3.2 The Central-Cut Ellipsoid Method 89 

_Eo_ is the ball around zero with radius _R,_ so _EQ_ is contained in the hypercube _Q_ = _{x e_ 1R<sup>W</sup> | — _R < Xii < R9 i =_ 1, ..., _n)._ From the very rough estimate vol(£0) < vol(g) = _(2R)_<sup>_n_</sup> we get 



The last inequality in (3.2.11) in fact is the inequality from which the value of _N_ is derived. So the truth of this inequality directly follows from the choice of _N._ This finishes the proof of Theorem (3.2.1) subject to the correctness of (3.2.8), (3.2.9), (3.2.10), which we show now. □ 

III. **Proof of Lemma** (3.2.8). We prove the lemma by induction on _k._ Since ao = 0 and since the largest eigenvalue of _Ao_ is _R_<sup>_2_</sup> _,_ all the statements of (3.2.8) are clearly true for _k =_ 0. Assume that they are true for _k >_ 0. Let _a*k+l, A*k+l_ be the right hand sides of (3.2.6) and (3.2.7) without rounding, i. e., 



Then note first that 



which is easy to verify by computation. Thus, _(A*k+X)~_<sup>_l_</sup> is the sum of a positive definite and a positive semidefinite matrix, and so it is positive definite. Hence also _A*M_ is positive definite. 

Equation (0.1.17) immediately implies that for positive semidefinite matrices _A_ and _B, \\A\\ < \\A_ + 2*|| holds. Using this, the fact that _A*k+X_ is positive definite, and the induction hypothesis, we have: 



Further, since each entry of _Ak+i_ differs from the corresponding entry of _A*k+l_ by at most _2~_<sup>_p_</sup> (due to our rounding procedure) we have from (0.1.23) 



So (3.2.15), (3.2.16), and the choice of _p_ give

<!-- page 102 -->

###### **90 Chapter 3. The Ellipsoid Method** 

This proves the second claim of Lemma (3.2.8). Moreover, setting _Q_ := _A_<sup>_l_</sup> _k/2,_ using formula (3.2.12) and the definition of the spectral norm (0.1.16) we obtain 



Our rounding procedure and (0.1.7) give 

(3.2.19) _\\ak+\-aM\\ < M\ak+i -ak+xU < y/n2~_<sup>_p_</sup> _;_ and therefore, by the induction hypothesis, the choice of p, and the inequalities (3.2.18) and (3.2.19) derived above we get (3.2.20) _\\aM\\ < \\aM-aM\\ + \\ak+l-ak\\_ + ||a*|| < v^2~<sup>p</sup> + _-^-rR2_<sup>_k_</sup> _-_<sup>_{_</sup> + _R2_<sup>_k_</sup> n + 1 



This proves the first claim of (3.2.8). Finally, we observe that 



_£ 3R'_<sup>_2_</sup> _4_<sup>_k_</sup> _._ 

(The first inequality above follows from (3.2.14). To get the second inequality, note that (0.1.16) immediately yields _\\cc_<sup>_T_</sup> _\\_ = _c_<sup>_T_</sup> _c._ Setting _Q_ = _A_<sup>_1_</sup> _/_<sup>_2_</sup> _,_ by (0.1.18) **W6haVe** 



The last inequality in (3.2.21) follows from _n > 2_ and our induction hypothesis.) Let _XQ_ denote the least eigenvalue of _Ak+\_ and let y be a corresponding eigenvector with ||t>|| = 1. Then by (3.2.16), (3.2.21), and (0.1.17), (0.1.23), and the choice of _p:_ 



From Ao > 0 we can conclude that _Ak+\_ is positive definite. Moreover, by (0.1.18) and (3.2.22),

<!-- page 103 -->

**3.2 The Central-Cut Ellipsoid Method 91** 

IV. **Proof of Lemma** (3.2.9). By induction on _k._ The claim holds by construction for _k =_ 0. Suppose the claim is true for k, and let _ak+l_ and _A*k+l_ be the vector resp. matrix defined in (3.2.12) and (3.2.13) in the proof of the previous lemma. Take any _x e K._ We have to prove that 



We shall estimate the left-hand side of (3.2.23) in several steps. Using (3.2.14) we get 





By induction hypothesis, we know that _K_ £ _Ek._ So x belongs to _Ek,_ and thus the first term in the last formula of (3.2.24) above is at most 1. Setting 



we therefore obtain 



To estimate _t(t+\),_ we proceed as follows. Using the fact that _Ak_ can be written as _QQ,_ where _Q = Ak_ , we can bound _t_ from above employing the Cauchy-Schwarz inequality (0.1.26): 



and hence, since _xe Ek_

<!-- page 104 -->

92 Chapter 3. The Ellipsoid Method 

The oracle SEP*: guarantees that _c (x — ak)<S,_ and so 



Using this estimate and (3.2.27), we can conclude 



Substituting this upper bound for _t(t+_ 1) in (3.2.26), we get 





The rest of the proof is standard error estimation: 





To continue the estimation, we observe that by Lemma (3.2.8), by the choice of p, and by the facts that _x e S(0,R)_ and _k < N -_ 1 : 

II* - «*+i || < ||x|| + 110*+, || < _R + R2_<sup>_k+l_</sup> _< R2_<sup>_N+l_</sup> _,_ 

**_\\x_** _-_ **_a*k+l_ 1|** < **||x** - **_aM_** || **+ ||aA+i** - **_a'M_** || < **_R + R2_**<sup>**_k+l_**</sup> **_+_ v^2""** < **_R2_**<sup>**_N+l_**</sup> **_._** So again by (3.2.8) and by (3.2.21), we conclude: 



Now we can put the estimates (3.2.28) and (3.2.29) together to get (3.2.23): 



where the last inequality follows from the choice of _p._ 

□

<!-- page 105 -->

3.2 The Central-Cut Ellipsoid Method 93 

V. **Proof of Lemma** (3.2.10). As mentioned in (3.1.4), the volume of an ellipsoid _E(A,a)_ c R" is known to be _y/dct(A)_ vol(S(0,1)). Hence we obtain 



where /4£+1 is the matrix defined in (3.2.13). To estimate the first factor on the right hand side of (3.2.30), write _A^ = QQ_ where _Q = Ak_ and use the definition o f 4t+i : 



Since _Qcc_<sup>_T_</sup> _Q/c_<sup>_T_</sup> _QQc_ has rank one and trace one, the matrix in the last determi­ nant has eigenvalues 1, ..., 1,1 — _2/(n_ + 1). So 



To obtain the last estimate we have used the well-known facts that 1 + _x < e_<sup>_x_</sup> for all _x e_ 1R and (1 + _^)_<sup>_n_</sup> _> e_<sup>_2_</sup> _,_ for _n > 2_ - cf. POLYA and SZEGO (1978), I. 172. To estimate the second factor of (3.2.30) write it as follows (and recall inequality (3.2.21) and the fact that detfl < ||B||<sup>n</sup> ): 



where the last inequality follows from the choice of _N_ and _p._ Thus, from the estimates (3.2.31) and (3.2.32) we get 



This finishes the proof of Lemma (3.2.10). 



Thus the proof of Theorem (3.2.1) is complete.

<!-- page 106 -->

###### **94 Chapter 3. The Ellipsoid Method** 

**(3.2.33) Remark.** Suppose that, instead of the oracle SEP* in the input of Theorem (3.2.1), we have an oracle SEP*,*, (for some fixed subset _K\_ c _K),_ which is weaker than SEP* in the following sense: for any _y_ e <Q<sup>n</sup> and any rational _5 >_ 0, SEP*,*, either asserts that _y_ e _S(K93)_ or finds a vector _c e_ Q<sup>n</sup> with ||c||oo = 1 such that _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y+S_ for every x _e K\._ Then we obtain the same conclusion as in (3.2.1) except that we can only guarantee that _K\_ is contained in£(/4,a). □ 

**(3.2.34) Remark.** For technical reasons, the "separation" oracle used in Theorem (3.2.1) is slightly stronger than a weak separation oracle. However, for wellbounded convex bodies (where we know an inner radius for the convex set), any weak separation oracle can be turned into one necessary for Theorem (3.2.1). This is immediate from the following lemma. □ 

**(3.2.35) Lemma.** _Let (K\n9R,r) be a well-bounded convex body,_ c e R " _with_ ||c||oo = 1, _and_ y,(5 **e** R _with r > 3 >_ 0. _Suppose that c_<sup>_T_</sup> _x < y is valid for S(K,-S). Then_ 



_r_ 

**Proof.** Let xo be a point in _K_ maximizing _c_<sup>_T_</sup> _x_ over _K._ By definition (2.1.16), there is a point ooeR" with S(ao,r) £ _K._ Consider the function _f(x) :=_ £x + (l — £)xo. Set _a :=_ /(ao), then _f(S(ao,r))_ = £(a,<5), and moreover, _S(a,5)_ is contained in conv({xo} U S(ao,r)). Since xo e X, and S(ao,r) c _K, S(a,5)_ is contained in _K_ by convexity. Hence _a e S(K,—d),_ and so we know that _c_<sup>_1_</sup> _a < y._ Now note that xo = _a+ j(xo —_ ao). Thus in order to estimate _C_<sup>_T_</sup> _XQ,_ we have to find a bound on _c_<sup>_T_</sup> _(xo — oo)-_ Since xo,ao e X and X £ S(0,K), we can conclude that **|** JCO — aoll ^ 2R, and since ||c||oo = 1, we know that ||c|| < _y/n._ Putting this together and using the Cauchy-Schwarz inequality (0.1.26) we get: 



###### **^3.3 The Shallow-Cut Ellipsoid Method** 

We have already mentioned before that the central-cut ellipsoid method as described in the previous section does not make full use of the geometric idea behind it. It has been observed by many authors that, for instance, using deep cuts can speed up the method (see SHOR and GERSHOVICH (1979), and BLAND, GOLDFARB and TODD (1981) for a survey). A deeper idea due to YUDIN and NEMIROVSKI! (1976b) is the use of shallow cuts. These provide slower (though still polynomial time) termination but work for substantially weaker separation oracles. This method will allow us to derive (among other results) the polynomial

<!-- page 107 -->

**3.3 The Shallow-Cut Ellipsoid Method 95** 

time equivalence of the weak membership (2.1.14) and weak separation problems (2.1.13) for centered convex bodies. 

To formulate this method precisely, we have to define a **shallow separation oracle** for a convex set _K._ Before giving an exact definition, we describe the geometric idea on which the shallow-cut method is based. In the central-cut ellipsoid method we stop as soon as we have found a point almost in the convex set _K._ Now we want to find a point deep in _K -_ even more, we are looking for an ellipsoid _E(A,a)_ containing _K_ such that the concentrical ellipsoid _E((n+ l)~_<sup>_2_</sup> _A,a)_ is contained in _K._ The method stops as soon as such an ellipsoid _E(A9a)_ is found. If an ellipsoid _E(A,a)_ does not have this property, then _E((n_ + _\)~_<sup>_2_</sup> _A,a) \ K_ is nonempty, and we look for a halfspace _c_<sup>_T_</sup> _x < y_ which contains _K_ but does not completely contain _E((n+ \)~_<sup>_2_</sup> _A,a)._ Such a halfspace will be called a **shallow cut** since it may contain the center _a_ of _E(A,a)_ in its interior - see Figure 3.10. 

**Figure 3.10** 

The method proceeds by determining the minimum volume ellipsoid containing 



and continues this way. Of course, since irrational numbers may come up, it will be necessary to round, and therefore the Lowner-John-ellipsoid has to be blown up a little bit as in the central-cut ellipsoid method. 

= Note that, by (3.1.8), the right hand side _c_<sup>_T_</sup> _a+{n+\)~Wc_<sup>_T_</sup> _Ac c_<sup>_T_</sup> _a+(n+l)-_<sup>_{_</sup> IkH^-i in (3.3.1) is the maximum value the linear function _c_<sup>_T_</sup> _x_ assumes on the **ellipsoid** **_E((n+l)-_**<sup>**_2_**</sup> **_A,a)._ So the halfspace** **_{x e_ IR" |** **_c_**<sup>**_T_**</sup> **_x < c_**<sup>**_T_**</sup> **_a+{n+ \)~Wc_**<sup>**_T_**</sup> **_Ac}_** contains this ellipsoid and supports it at the point _a_ + _{{n_ + _l)y/c_<sup>_T_</sup> _Ac)~_<sup>_1_</sup> _Ac._ 

**(3.3.2) Definition.** **_A_ shallow separation oracle for a convex set** _K_ £ **R"** _is an_ **_oracle whose input is an ellipsoid E(A,d) described by a positive definite matrix A_ e Q"**<sup>**xn**</sup> **_and a vector a e_ Q".** **_A shallow separation oracle for K can write one of the following two possible answers on its output tape:_**

<!-- page 108 -->

###### **96 Chapter 3. The Ellipsoid Method** 

- (i) _a vector c_ **e** Q<sup>n</sup> , _c ±_ 0, _so that the halfspace H_ := {x **e** R<sup>n</sup> | c<sup>r</sup> x < c<sup>r</sup> a + (« + 1)<sup>_1</sup> _Vc_<sup>_T_</sup> _Ac} contains KnE(A, a) (a vector c with this property is called a_ **shallow cut** _for K and E(A9a))t_ 

- (ii) _the assertion that E(A,a) is_ **tough.** 

**□** 

At least two remarks are necessary to explain this definition. In answer (i), the inequality _c_<sup>_T_</sup> _x < y_ with _y = c_<sup>_T_</sup> _a_ + _-^ Vc_<sup>_T_</sup> _Ac_ defining the halfspace _H_ containing _K n E(A9a)_ has an irrational right hand side in general. But note that this right hand side _y_ is not written on the output tape. The oracle only confirms that _H_ contains _K C\ E(A,a)._ In answer (ii) we have used the yet undefined word "tough". Loosely speaking, the word "tough" stands for "cutting is impossible". "Toughness" is a parameter left open, and in every instance of a shallow separation oracle the particular meaning of "tough" has to be specified. For instance, in the example described above a tough ellipsoid would be an ellipsoid _E(A,a)_ such that _E((n+ l)~_<sup>_2_</sup> _A,a)_ is contained in _K._ But there are other meaningful and interesting definitions of toughness possible. 

We assume, as usual, that with each shallow separation oracle a polynomial function <£ is associated such that for every input to the oracle of encoding length at most _L_ the encoding length of its output is at most O(L). 

The aim of this section is to prove the following. 

**(3.3.3) Theorem.** _There exists an oracle-polynomial time algorithm, called the_ **shallow-cut ellipsoid method,** _that, for any rational number_ e > 0 _and for any circumscribed closed convex set (K;n,R) given by a shallow separation oracle, finds a positive definite matrix A_ **_e_** Q"<sup>xn</sup> _and a point_ a e Q" _such that one of the following holds:_ 

- (i) _E(A,a) has been declared tough by the oracle,_ 

- (ii) _K_ **c** _E(A,a) and vol(E(A,a)) < e._ 

_D_ 

Before giving a proof of a slightly more general version of this theorem, we want to illustrate it by three special cases. 

**(3.3.4) Example.** Suppose that _K_ c R<sup>M</sup> , n > 2, is a full-dimensional polytope given as the solution set of a system of linear inequalities 



where a, e Q", a, 6 Q for i = 1, ..., m. We design a shallow separation oracle as follows. Let _E(A9a)_ be an ellipsoid given by _A_ and _a._ For _i_ = 1, ..., m, determine whether all points in the ellipsoid £((«+1)~<sup>2</sup> 4, _a)_ satisfy _ajx <_ a,. It follows from (3.1.8) that this can be done by checking whether _(n+ l)~_<sup>_2_</sup> _ajAax < (oci — a[a)_<sup>_2_</sup> holds. If an index _i_ is found for which this inequality does not hold, then the oracle gives the shallow cut a, as answer. If all inequalities of the given system are satisfied by all points in _E((n_ + _l)~_<sup>_2_</sup> _A9a),_ then the oracle declares _E(A,a)_ tough.

<!-- page 109 -->

**3.3 The Shallow-Cut Ellipsoid Method 97** 

If _L_ denotes the encoding length of the inequality system _ajx <_ a„ _i_ = 1, ..., m, then we know from Lemma (3.1.33) that _K_ c S(0, _R(K))_ with _R(K)_ := _y/nl_<sup>_L_</sup> _-_<sup>_n2_</sup> and from Lemma (3.1.35) that vol(K) > e(X) := 2-<sup>(n+1)L+</sup> "<sup>3</sup> . So, by running the shallow-cut ellipsoid method of Theorem (3.3.3) with input _(K;n,R(K))_ and _e = e(K)_ and with the shallow separation oracle defined above, we will obtain an ellipsoid _E(A,a)_ containing _K_ such that the concentrical ellipsoid _E((n_ + _l)~_<sup>_2_</sup> _A,a)_ is contained in _K._ □ 

Example (3.3.4) applies to more general situations. Namely, if for a circum­ scribed convex set _K_ we have a shallow separation oracle where toughness of an ellipsoid _E(A,a)_ means that _E((n_ + _\)~_<sup>_2_</sup> _A,a)_ £ _K,_ then the shallow-cut ellip­ soid method solves the weak nonemptiness problem for _K_ with the additional advantage that it gives a point deep inside _K._ 

**(3.3.5) Example.** The central-cut ellipsoid method can be simulated by the shallow-cut ellipsoid method, and Theorem (3.2.1) is a consequence of Theorem (3.3.3). In fact, suppose that we have an oracle SEP^ as in (3.2.1) for a circumscribed closed convex set _(K;n,R)_ and that a positive rational number e > 0 is given. Then we can design a shallow separation oracle for _K_ as follows. Let an ellipsoid _E(A,a)_ be given by _A_ and _a._ Compute a positive strict lower bound £i for the square root of the least eigenvalue _X_ of _A._ Let _5'_ := min{a,ei} and _5 := (n_ + 1)<sup>-1</sup> <5'. Call the oracle SEP*; for _K_ with input _y_ := _a_ and error parameter _S._ If the oracle SEP# asserts that _y e S(K,S),_ then we declare the ellipsoid _E(A,a)_ tough. If SEP* finds a vector C G Q " with ||e||oo = 1 and _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ + <5 for all _x_ e K, then we take the vector _c_ as output of the shallow separation oracle. By the choice of _S,_ the vector _c_ is indeed a shallow cut for _K_ and _E(A,a)9_ namely, for all x **e** _K_ we have 



where the last inequality follows from (0.1.9). In this case, toughness implies that the center of the tough ellipsoid is in _S(K,d)_ and hence in _S(K,e). D_ 

**(3.3.7) Example.** We can also turn a weak separation oracle into a shallow separation oracle provided an inner radius r for _K_ is known. This follows directly by combining Remark (3.2.33) with Example (3.3.5). □ 

By definition (3.3.2), a shallow cut for _K_ and _E(A,a)_ is a vector _c_ e Q" such that _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _a_ + _(n_ + l)"<sup>1</sup> _Vc_<sup>_T_</sup> _Ac_ for all _x_ e _K_ fl £(^, a). The parameter (n +1)"<sup>1</sup> used in the right hand side of this inequality is just a convenient choice out of an interval of possible parameters with which a shallow-cut method can be defined and for which it works. For our applications, greater generality is not necessary. But we will state and prove a slightly more general theorem to show what can be done.

<!-- page 110 -->

###### **98 Chapter 3. The Ellipsoid Method** 

**(3.3.8) Definition.** _For any rational number p with_ 0 < _P < \/n a_ **shallow /^-separation oracle for a convex set** _K ^IRJ_<sup>_1_</sup> _is an oracle which, for an input a, A, where a_ **e** Q" _and A is a rational positive definite nxn-matrix, writes one of the following two answers on its output tape:_ (i) _a vector c e_ Q<sup>w</sup> , _c j=_ 0, _such that the halfspace {x_ | _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _a_ + _pVc_<sup>_T_</sup> _Ac} contains K_ n _E(A,d) (such a vector c is called a_ **shallow 0-cut for** _K_ **and** _E(A,a)),_ 

- (ii) _the assertion that E(A,d) is tough._ □ 

Observe that the halfspace {x e R" | _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _a_ + _ft Vc_<sup>_T_</sup> _Ac_ } contains and supports the ellipsoid _E(P_<sup>_2_</sup> _A,a)._ Clearly a shallow separation oracle as defined in (3.3.2) is a shallow ^-oracle as defined above. 

**(3.3.9) Theorem.** _There exists an algorithm, called the_ **shalIow-/?-cut ellipsoid method,** _that, for any ft e_ Q, 0 < _p_ < _1/n, and for any circumscribed closed convex set (K;n, R) given by a shallow p-separation oracle, and for any rational e>0, finds, in time oracle-polynomial inn+ (R)_ + (e) _+ \(l — nP)~_<sup>_l_</sup> _], a positive definite matrix A e_ Q<sup>nxn</sup> _and a vector a_ e Q" _such that one of the following holds:_ 

- (i) _E(A,d) has been declared tough by the oracle;_ 

- (ii) _K_ **c** _E(A9a) and\o\{E(A,a)) <_ e. 

Note that the algorithm we are going to design is not polynomial in the encoding length _(p)_ of _p._ But if we choose _P_ such that the encoding length of the number (1 — _nP)~_<sup>_{_</sup> is bounded by a polynomial in the encoding length n + (.R) + (e) of the other input (e. g., if we set _P_ := (n+ l)"<sup>1</sup> ), then the algorithm is truely oracle-polynomial. So Theorem (3.3.3) directly follows from Theorem (3.3.9). 

**Proof of Theorem** (3.3.9). As in the proof of Theorem (3.2.1) we are going to describe a sequence of ellipsoids _EQ,E\,..._ ,i. e., we are going to construct a sequence of positive definite matrices _Ao,Ai,..._ and a sequence of centers ao, _a\,_ ... such that _Ek_ = _E(Ak,ak)._ The algorithm we describe is the **shallow-/?-cut ellipsoid method.** Set 



**We** initialize the procedure by setting 



**Assume** a*, _Ak_ **are** defined for **some** _k >_ 0. If _k_ = _N,_ **we** stop. In **this** case **the ellipsoid** **_EN_ contains** **_K_ and has volume at most e, so alternative (ii) of (3.3.9) is achieved. If** **_k < N,_ we call the shallow** /?-separation **oracle with** _a — a^_ **and** **_A=Ak._**

<!-- page 111 -->

**3.3 The Shallow-Cut Ellipsoid Method 99** 

If the oracle concludes that _E(A,a)_ is tough, then _Ek_ has the desired property. If the oracle gives a shallow jS-cut c, then we perform the following compu­ tations. 



where 



Again " « " means that the left hand side is obtained by rounding the right hand side to _p_ digits behind the point. (Note that without rounding and without blowing-up (i. e., with setting £ := 1) the update formulas above determine the Lowner-John-eUipsoid of _E'k(A,a,c,y)_ with _y := c_<sup>_T_</sup> _ak + PVc_<sup>_r_</sup> _Akc -_ cf. (3.1.15), (3.1.16), (3.1.17).) 

Similarly as in the case of the central-cut ellipsoid method, to establish the correctness of the algorithm we need the following lemmas. 







The first two of these lemmas can be proved along the same lines as Lemmas (3.2.8) and (3.2.9). We will prove Lemma (3.3.21), where the crucial condition _P < l/n_ plays a role. 

**Proof of Lemma** (3.3.21). As in the proof of Lemma (3.2.10) we write

<!-- page 112 -->

100 Chapter 3. The Ellipsoid Method 

where _Ak+\_ is defined in (3.3.14), and we obtain for the first factor in (3.3.22) 



The first of the three factors in (3.3.23) can be easily estimated as follows: 



To derive an upper bound for the last two factors in (3.3.23) take the natural logarithm In (and recall the power series expansion of ln(l + _x)_ and ln(l — _x))\_ 



The last inequality follows from the observation that each term of the series on the left hand side is negative as _nfi <_ 1. Hence the first term —(1 _—n(})_<sup>_2_</sup> _/(2ri)_ of this last sum is an upper bound for it. 

Thus, from (3.3.24) and (3.3.25) we get 



The second factor in (3.3.22) can be estimated just like in the proof of Lemma (3.2.10), and we obtain 



Combining inequalities (3.3.26) and (3.3.27) gives the desired result. This com­ pletes the proof of Lemma (3.3.21) and, by the same argument as in the proof of Theorem (3.2.1), also the proof of Theorem (3.3.9). D

<!-- page 113 -->

**3.3 The Shallow-Cut Ellipsoid Method 101** 

As mentioned above, we will only use the shallow /?-cut ellipsoid method for _P_ = ^ - in the sequel, and that is what we call the shallow-cut ellipsoid method. Similarly, if _P_ = ^ , a shallow ^-separation oracle is called just a **shallow separation oracle.** The parameters used in the shallow-cut ellipsoid method are the following (compare with (3.3.10),..., (3.3.18) and (3.2.2),..., (3.2.7)): 





So, in particular one can see that the number _N_ of iterations of the shallow-cut ellipsoid method is about _(n +_ l)<sup>2</sup> times as large as the number of iterations of the central-cut ellipsoid method. This, of course, matters for practical purposes, but is of no significance if one is only interested in polynomial time solvability.

<!-- page 114 -->

##### **Chapter 4** 

### **Algorithms for Convex Bodies** 

We shall now exploit the ellipsoid method (the central-cut and the shallow-cut version) described in Chapter 3. In Sections 4.2, 4.3, and 4.4 we study the algorithmic relations between problems (2.1.10),..., (2.1.14), and we will prove that - under certain assumptions - these problems are equivalent with respect to polynomial time solvability. Section 4.5 serves to show that these assumptions cannot be weakened. In Section 4.6 we investigate various other basic questions of convex geometry from an algorithmic point of view and prove algorithmic analogues of some well-known theorems. Finally, in Section 4.7 we discuss to what extent algorithmic properties of convex bodies are preserved when they are subjected to operations like sum, intersection etc. 

As in Chapter 3, we will assume in the proofs that _n >_ 2, if the one-variable case is trivial. 

##### **4.1 Summary of Results** 

In Chapter 2 we have introduced five fundamental problems concerning con­ vex sets: the weak optimization problem (WOPT) (2.1.10), the weak violation problem (WVIOL) (2.1.11), the weak validity problem (WVAL) (2.1.12), the weak separation problem (WSEP) (2.1.13), and the weak membership problem (WMEM) (2.1.14). Moreover, as a special case of WVIOL, we have mentioned the weak nonemptiness problem (WNEMPT). 

In Sections 4.2, 4.3, and 4.4 we study the algorithmic relations between these problems using the oracle concept. The idea behind this is the following. Suppose, for instance, that we have a convex set _K_ for which we have an algorithm that solves the weak separation problem for _K._ We now want to see whether we can solve the weak optimization problem for _K_ using the separation algorithm as a subroutine (oracle). Of course, what we are looking for is an algorithm solving WOPT for _K_ that calls the separation subroutine only a polynomial number of times and whose further computations can be performed in a number of steps that is bounded by a polynomial function in the encoding length _(K) + (c)_ + _(e)_ of the weak optimization problem. If we can achieve this, we say that WOPT for _K_ can be solved in oracle-polynomial time using a separation oracle for _K._ 

Such an algorithm for the weak optimization problem for _K_ is not necessarily polynomial in _(K)_ + _(c)_ + _(e),_ since we did not make any assumptions on the running time of the weak separation algorithm for _K._ But - and this is the

<!-- page 115 -->

4.1 Summary of Results 103 

most interesting application of such a result - if the algorithm solving the weak separation problem for _K_ runs in time polynomial in the encoding length of K, then "oracle-polynomial" implies that the weak optimization problem can be solved in time polynomial in _(K) + {c) + (e)_ as well. 

In Figure 2.2 we indicated the trivial relations between the five problems in question. For instance, if WOPT can be solved for some convex set _K_ in polynomial time it is immediately clear from the definition that WVIOL can also be solved in polynomial time. We displayed this in Figure 2.2 by an arrow from WOPT to WVIOL. In Sections 4.2, 4.3, and 4.4 we show that many more arrows can be added to Figure 2.2 (not only those following from transitivity). From a weak optimization oracle for _K_ we can derive oracle-polynomial time algorithms for all other problems. Some more implications follow if we assume that _K_ is circumscribed, and in some cases additionally, that _K_ is centered. Let us first remark that for uniformity reasons we restrict ourselves to considering convex _bodies K_ only. (Most of the results also hold for bounded convex sets, as the proofs show.) 

Figure 4.1 summarizes the results of Sections 4.2, 4.3, and 4.4. Unbroken lines correspond to the trivial implications already contained in Figure 2.2. Broken lines represent new implications derived in this chapter. 



<!-- Start of picture text -->
WOPT<br>WVIOL 1  < itHl*. J WSEP<br>WVAL  WMEM<br>Figure 4.1<br><!-- End of picture text -->

The implications represented in Figure 4.1 by unbroken lines are valid for any convex body _K._ To derive the implications represented by broken lines we assume that we know a radius JR so that _K_ ^ _S(0,R)_ (lines labeled with _R),_ and, in some cases, that we know an inner radius _r_ and a center ao (lines labeled with _R9r9ao)._ The only exception is the broken line from WOPT to WSEP. We can derive this implication for any convex body. Moreover, the arrows carry the additional information where a proof of the corresponding implication can be found. It is clear that, from the implications given in Figure 4.1, many more implications can be derived by transitivity.

<!-- page 116 -->

104 Chapter 4. Algorithms for Convex Bodies 

For instance, if a convex body _K_ is given by a weak violation oracle and an outer radius _R_ then the weak optimization problem for _K_ can be solved in oracle-polynomial time. The information along the arrow from WVIOL to WOPT states that this result can be found in Remark (4.2.5). If a circumscribed convex body _K_ is given by a weak separation oracle and an outer radius _R_ then we show in Theorem (4.2.2) that the weak violation problem for _K_ is solvable in oracle-polynomial time. The proof uses the central-cut ellipsoid method. By transitivity it follows that if for a circumscribed convex body _K_ the weak separation problem can be solved in polynomial time, the weak optimization problem can be solved in polynomial time. (We consider this as one of the most important results in this book.) Similarly, if a convex body _K_ is given by a weak optimization oracle then the weak separation problem for _K_ is solvable in oracle-polynomial time. This result is shown in Theorem (4.4.7). 

The arrows from WMEM to WVIOL and further to WOPT show that for centered convex bodies given by a weak membership oracle the weak optimiza­ tion problem can be solved in oracle-polynomial time (see Theorem (4.3.2) and Corollary (4.2.5)). This result, due to Yudin and Nemirovskil, is surprising, be­ cause - at first sight - it does not seem apparent that a point almost optimizing a linear function over _K_ can be found just by testing weak membership in _K_ a polynomial number of times. For the derivation of this result the use of the shallow-cut ellipsoid method was necessary. 

We do - of course - not claim that the (nontrivial) results shown in Figure 4.1 can only be derived from the ellipsoid method. For instance, Theorem (4.2.2), i. e., the arrow from WSEP to WVIOL can also be shown using the new "simplex method" due to YAMNITSKI and LEVIN (1982). We were not able to prove Theorem (4.3.2), i. e., the arrow from WMEM to WVIOL, using the central-cut ellipsoid method only. Our proof method only worked with the shallow-cut ellipsoid method, and probably, with a shallow-cut version of the new "simplex method" the same result can be obtained. Maybe there is a smart way to get Theorem (4.3.2) from the central-cut ellipsoid method or something even simpler. But we were not able to find such a proof. 

In Section 4.5 we give some negative results showing that the assumptions made in the results of Sections 4.2, 4.3, and 4.4 cannot be weakened further. To illustrate the proof ideas we present here an example of this type. We show that we cannot derive an oracle-polynomial time weak optimization algorithm from a weak membership oracle, even if we know an outer radius _R_ and an inner radius r (but not a center ao). 

Suppose that somebody claims he has such an algorithm. We volunteer to play the role of the oracle for a well-bounded convex body _(K;1,R,1)_ and challenge him to maximize the linear objective function 1 • _x_ over _K_ in the weak sense with _e_ = 1. To the first _R_ queries, we answer "no _x_ is not in _K"._ Note that this is a valid weak (even strong) membership oracle for some _K,_ since after _R_ questions there will be still a subinterval _K_ c [— _R,R]_ of length 2 not containing any point asked for so far. So to solve the weak optimization problem he has to ask more than _R_ questions. Since _R_ is exponential in the encoding length of _(K; 19R9_ 1) and _e_ = 1, his algorithm has to take exponential time. 

In Section 4.6 we show that some other algorithmic problems on a well-

<!-- page 117 -->

**4.2 Optimization from Separation 105** 

bounded convex body can be solved in oracle-polynomial time, if we have a weak separation oracle for this convex body. Among these problems are those of finding an approximation of the Lowner-John ellipsoid - cf. Theorem (3.1.9) - and of approximating the diameter and width of a convex body. The results use again the shallow-cut ellipsoid method. 

Finally, in Section 4.7, we study how algorithmic properties of convex bodies _K\_ and _K2_ behave under operations like the sum _K\_ + _K2i_ the convex hull conv(Ki U _K2)_ of the union, and the intersection Xi fl _K2,_ and under taking polars, blockers and anti-blockers. Basically, the polynomial time solvability of, say, the optimization problem is preserved by these operations, but the exact side conditions sometimes need a careful study. 

###### ***4.2 Optimization from Separation** 

We shall now show that, under reasonable assumptions, the fundamental prob­ lems concerning convex bodies introduced in Chapter 2 are equivalent with respect to polynomial time solvability. A main result of this book is that, for circumscribed convex bodies, we can derive a good weak optimization algorithm from a weak separation oracle. Our basic tool will be the central-cut ellipsoid method described in Chapter 3. The theorem to be described, can be stated in short-hand notation by: 



Here _R_ means that if we know a radius _R_ such that the convex body is contained in S(0, _R),_ then we can derive an oracle-polynomial time weak violation algorithm from a weak separation oracle. To state the result formally: 

**(4.2.2) Theorem.** _There exists an oracle-polynomial time algorithm that solves the weak violation problem for every circumscribed convex body (K;n,R) given by a weak separation oracle._ 

**Proof.** We describe the algorithm. An instance of the weak violation problem is given by the following input: a circumscribed convex body _(K;n,R)_ given by a weak separation oracle SEP*, a vector _c e_ Q", and rational numbers _y9 a_ with _s >_ 0. Without loss of generality we may assume ||c||oo = 1. Set 



We design an oracle _SEP K'JS(K'9-^)_ in the sense of Remark (3.2.33) as follows. Suppose _y e_ Q" and a rational number _S >_ 0 are given. We first check whether

<!-- page 118 -->

###### **106 Chapter 4. Algorithms for Convex Bodies** 

holds. If the answer is no, then we let SEPK'^K',-^) give — _c_ as its output. If the answer is yes, call SEP* with the input _y_ and _S\_ := min{e',c)/n}. If SEP* gives a vector _d_ with H^Hoo = 1 and _d_<sup>_T_</sup> _x < d_<sup>_T_</sup> _y + S_ for _x e S(K9— S\),_ then _SET*K<is(K'-£')_ can give the same output (since _S(K\—e_<sup>_f_</sup> _)_ ^ _S(K,—S\))._ If SEP* asserts that _y e S(KyS{),_ then SEP/C^K',-^ can assert that _y e S(K',S)_ (since, if _y_ e _S(K,S\)_ satisfies (4.2.3), then _y e S(K\5))._ This describes _SEPK\s(K-e?)>_ 

We now run the central-cut ellipsoid method with input oracle _SEPK\s(K'-e?), e\_ := minje', _(s'/ri)_<sup>_n_</sup> _},_ and _R._ 

The output will be either a point _y e S(K\s\)_ or an ellipsoid _E_ containing _S(K'9—_ e') of volume at most ei. In the first case, _y e S(K,e)_ and _c_<sup>_T_</sup> _y >y — \\c\\e\ >y — e._ Thus _y_ satisfies (2.1.11) (ii). 

In the second case, we show that _c_<sup>_T_</sup> _x < y_ 4- _e_ for all _x_ e _S_ (X, —e). Suppose to the contrary that _x_ e _S(K,—e)_ and _c_<sup>_T_</sup> _x > y_ + e. Then _S(x,e/n)_ c _K\_ and hence _S(x,s')_ s _S(K'9-eT)_ c £. However, 



which is a contradiction. □ 

Using binary search one can easily see the following implication: 



That is: 

**(4.2.5) Remark.** _There exists an oracle-polynomial time algorithm that solves the weak optimization problem for every circumscribed convex body (K;n,R) given by a weak violation oracle._ □ 

Combining Theorem (4.2.2) and Remark (4.2.5) we get the following impli­ cation, which, from the optimization point of view, has a number of significant consequences: 



That is: 

**(4.2.7) Corollary.** _There exists an oracle-polynomial time algorithm that solves the weak optimization problem for every circumscribed convex body (K;n,R) given by a weak separation oracle._ □ 

By looking into the details of the ellipsoid method, a more direct algorithm can be obtained to maximize a linear objective function _c_ over a circumscribed convex body _(K_ ; n, _R)_ given by a weak separation oracle. Informally, this method does the following.

<!-- page 119 -->

**4.3 Optimization from Membership 107** 

Given some _e >_ 0, it constructs a sequence of ellipsoids that do not necessarily contain _S(K,e)_ but do include the set of optimal points. If the center of the current ellipsoid is not in _S(K,e)_ we cut like in the central-cut ellipsoid method. 

Whenever the center of the current ellipsoid is in _S(K,e),_ then we use the objective function as a cut. Consider those ellipsoid centers among the first _t_ that are in _S(K,s)_ and let _ct_ be the maximum of their objective function values. If copt denotes the optimum value of the optimization problem over _K,_ then 



This method is called the **sliding objective function technique** - see BLAND, GOLDFARB and TODD (1981) or GROTSCHEL, LOVASZ and SCHRIJVER (1981) for details. 

###### ***4.3 Optimization from Membership** 

We prove now an important theorem due to YUDIN and NEMIROVSKII (1976b). It states that one can derive an oracle-polynomial time weak violation algorithm from a weak membership oracle for a convex body _K,_ if one knows _ao,r9R_ such that % r ) c K c _S(0,R)._ In our notation: 

(4.3.1) 



That is: 

**(4.3.2) Theorem.** _There exists an oracle-polynomial time algorithm that solves the weak violation problem for every centered convex body (K_ ; _n, R9_ r, ao) _given by a weak membership oracle._ 

The natural approach to derive such an algorithm would be to derive a weak separation algorithm from the weak membership oracle and then to apply Theorem (4.2.2). There is, however, no direct way known at present to solve the weak separation problem in oracle-polynomial time using a weak membership oracle. As we shall see, Theorem (4.3.2) combined with a polarity argument implies that for a centered convex body given by a weak membership oracle, the weak separation problem can be solved in oracle-polynomial time. But this algorithm would involve the ellipsoid method for solving the weak violation problem and again the ellipsoid method to solve the weak separation problem. It is surprising that this back-and-forth argument has to be used, and it may be that a better understanding of the connection between membership and separation will lead to an algorithm that solves the weak separation problem in oracle-polynomial time using a weak membership oracle but not the ellipsoid method. 

We shall, however, derive in Lemma (4.3.4) a "very weak" separation algo­ rithm from a membership oracle (not using the ellipsoid method) which turns out to be the key to applying the shallow cut ellipsoid method to this problem. As a preparation we prove a simple lemma which shows that any weak membership algorithm can be used to strengthen itself.

<!-- page 120 -->

108 Chapter 4. Algorithms for Convex Bodies 

**(4.3.3) Lemma.** _There exists an oracle-polynomial time algorithm that, for any centered convex body (K;n,R,r, a) given by a weak membership oracle, for any vector y_ eQ" _and any positive rational number S, either_ 

- (i) _asserts that y e S(K,3), or_ 

- (ii) _asserts that y £ K._ 

**Proof.** Let _(K_ ; _n,R,r,a), y_ e **Q",** and _3_ e **Q,** _3_ > 0 be given as above. If || _y_ — _a\\ > 2R,_ then _y # K._ So we may assume that _\\y — a\\ < 2R._ Call the weak membership oracle for _K_ with 

If it answers that _y_<sup>_r_</sup> belongs to _S{K,3')_ then, since 



we know _ye S(K,3' + 3/2) <=S(K,3)._ 

If the weak membership oracle answers that _y_<sup>_r_</sup> _$ S(K,—3_<sup>_f_</sup> _),_ then we assert that _y 4 K-_ For, suppose by way of contradiction that _y e K._ Then, since _K_ is convex and _S(a,r)_ is contained in _K,_ we know that _S(y',3r/(4R))_ c _K._ But this contradicts the conclusion of the membership oracle. □ 

The next lemma establishes a further (non-ellipsoidal) separation algorithm. 

**(4.3.4) Lemma.** _There exists an algorithm that, for a point y e_ Q", _for any two rational numbers_ 0 < _3, P < i, and for any centered convex body (K;n, R,_ r, _a) given by a weak membership oracle, either_ 

- (i) _asserts that y e S(K,3), or_ 

- (ii) _finds a vector_ c e Q " _such that c±0 and for every x e K,_ 

   - _c_<sup>_T_</sup> _x<c_<sup>_T_</sup> _y + (3+p\\x-y\\)\\cl_ 

_The running time of the algorithm is oracle-polynomial in \l/ff\, (K), (y), and (5)._ 

Note that an oracle-polynomial time weak separation algorithm for _K_ could be obtained if the running time of the algorithm of (4.3.4) could be improved to be oracle-polynomial in (/?) rather than in [1//9]. 

**Proof.** Let _(K;n,R,r,d), y, 3, ft,_ be given as above. If ||j; — _a\\ > 2R_ then _c_ := _(y—a)/\\y — a\\_ satisfies _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ for all _x e K_ and therefore (ii) is satisfied. So we may suppose in the following that _\\y — a\\ <2R._ 

Call the algorithm of Lemma (4.3.3) with input _K, y,_ and _3._ If the algorithm concludes that _y e S(K,3),_ then we are done.

<!-- page 121 -->

**4.3 Optimization from Membership 109** 

Assume the algorithm concludes _y & K._ Set 



(To facilitate understanding the idea, we shall do real calculations and ignore the problems arising from rounding. We believe that the reader is convinced by the calculations of Chapter 3 that these roundings can be made precise, but also that he has enough from this.) 

By binary search we find two points _v_ and _v\_ say, on the line segment _ay_ between _a_ and _y_ such that _v_<sup>_f_</sup> is between _a_ and _v, \\v — v'\\ < S\/(2n), v & K,_ but _v_<sup>_f_</sup> eS(K,£i). Then for the point 



we have _S(v",r\)_ ^ _K_ (since otherwise there exist _d e_ R<sup>n</sup> and y e R such that ||d|| = 1, _d_<sup>_T_</sup> _x < y_ for all _x e K,_ and _d_<sup>_T_</sup> _v" > y_ — n; but then _d_<sup>_T_</sup> _v < y + E\_ and **_d_**<sup>**_T_**</sup> **_a <y-r9_ implying** **_d_**<sup>**_T_**</sup> **_v"_ = (r + ei)**<sup>**_1**</sup> **((r -** **_r{)d_**<sup>**_T_**</sup> **_v_**<sup>**_f_**</sup> **+** **_(r{_ +** **_e{)d_**<sup>**_T_**</sup> **_a) <yr{)._** Note that (using elementary geometry again) 



Without loss of generality we may assume that _v"_ = 0. 

Let _H_ be the hyperplane perpendicular to _v_ and going through the point (cos<sup>2</sup> _OL)V._ Let _v\, ._ .., _vn_ be the vertices of a regular simplex in _H_ with center in (cos<sup>2</sup> a)i? such that the angle between _v_ and i>, equals a, for _i =_ 1, ..., n. (Note that in real arithmetic such points are easy to construct. The rounding (which we do not consider here) has to be done with some care so that the subsequent estimates still hold.) Thus 

IMI^cosoONI. 

For each of the points t?„ run the algorithm of Lemma (4.3.3) with error parameter ei. Assume first that the algorithm concludes that one of the vectors _v\, ...,vn_ is not in _K,_ say _v\ i K._ Then perform the construction of the regular simplex described above again, now using _v\_ as the point _v,_ and repeat the calls of the algorithm of Lemma (4.3.3). Suppose we have iterated this step _p_ times. Since || n|| = (cos a) ||t; || it follows that after the _p-th_ iteration we have a vector _v £ K_ with ||F|| < (cos a)<sup>p</sup> ||i;|| < _(cosa)_<sup>_p_</sup> _R._ But since S(0,ri) e _K,_ this can only happen as long as

<!-- page 122 -->

**110 Chapter 4. Algorithms for Convex Bodies** 



where In denotes the natural logarithm. Using the inequality ln(l +x) < x for all x, we get 



It follows that after a number of iterations that is polynomial in n, (r), _(R)_ and _\l/p]_ we find that the algorithm of Lemma (4.3.3) concludes with tJi, _...,vne S(K,s\),_ where the vectors _v\,_ • • •, _vn_ have been constructed from a vector _v 4 K._ We claim now that 



satisfies (ii) of Lemma (4.3.4). 

First we show that for all x 6 _K_ 

(4.3.6) c<sup>r</sup> x<0||x||+(5i. 

Consider any _xeK._ Set 



Note that, by construction, w = _yv_ for 



Similarly as before, since 5(0, n) ^ _K,_ it follows that ujeX for _i_ = 1, ..., n. Let us represent x in the following form 



where u<sup>r</sup> y = 0. 

**Case 1.** _X <_ **1.** Then by (4.3.5) 



which gives (4.3.6).

<!-- page 123 -->

**4.3 Optimization from Membership 111** 

**Case 2.** **_X >_ 1. Then we transform (4.3.7) into the following form** 

**Let z denote the point determined by either side of (4.3.8). Looking at the right hand side of (4.3.8) we see that** **_v_ is a convex combination of z and x, i. e.,** **_v_ is a point on the line segment connecting z to x, and since** **_x e K_ and U ^ K it follows that z ^ K. On the other hand, the left hand side of (4.3.8) tells us that z is on the hyperplane through** **_v[, ...9v'n._ Since z** **_4 K_ and hence z** **_4_ convlfj, ...,** **_v'n}_ it follows that** 



**where the last equation follows from the fact that the angle between w and** **_v[_ is a. Hence** 



**Using (4.3.7) again we obtain** 



**Hence** 



**Again from (4.3.7) we get** 



**So, by (4.3.5)** 



**This completes the proof of inequality (4.3.6) for all x** **_e K._ Finally, to show that (ii) holds for all x e** **_K,_ consider**

<!-- page 124 -->

112 Chapter 4. Algorithms for Convex Bodies 

Then _x' e K,_ since _x'_ is the following convex combination 



where _x_ is in _K_ by assumption and (— _r/R)y_ is in _K_ as this is a point on the segment connecting OeX and _a — (r/\\y\\)y e K._ Substituting _x_<sup>_f_</sup> into (4.3.6) we obtain 



and hence 



Now we are prepared to prove Theorem (4.3.2). 

**Proof of Theorem** (4.3.2). Let _(K;nyR,r,ao)_ be a centered convex body given by a weak membership oracle. We design a weak violation algorithm for _K._ To this end let further a vector _c_ e Q<sup>n</sup> and rational numbers y, s with e > 0 be given. Let 



We define a shallow separation oracle for _K'._ Let _E(A, a)_ be any ellipsoid. First check if _c_<sup>_T_</sup> _a < y._ If so, then the vector — _c_ and the number _—y_ are a valid output for the shallow separation oracle for _K'._ Suppose now 



Let _Q_ be the positive definite matrix such that _(n_ + _\)_<sup>_2_</sup> _A~_<sup>_X_</sup> _= QQ_ and consider the well-bounded convex body _(QK;n,\\Q~_<sup>_{_</sup> _\\~_<sup>_l_</sup> _r,\\Q\\R,Qao)._ From the weak membership oracle for _K_ we easily get a weak membership oracle for _QK._ Now we apply the algorithm of Lemma (4.3.4) for _QK_ to the input _y_ := _Qa e_ Q", _5_ :=min{(w + 2)-<sup>2</sup> ,fi/||e-<sup>1</sup> ||} and _fi_ := (n + 2)"<sup>1</sup> . 

If the algorithm concludes that _Qa e S(QK,5)_ then the shallow separation oracle for _K_<sup>_f_</sup> should declare the ellipsoid _E(A,a)_ tough. Note that in this case _aeS(K95\\Q-_<sup>_l_</sup> _\\)<=:S(K9e)._ 

If the algorithm of Lemma (4.3.4) finds a vector J e Q " such that _d_ ^ 0 and 



holds for all _x e QK,_ then this is equivalent to saying that 



holds for all _z e K._ If _z e E(A, a)_ then 

_\\Q(z_ - _a)_ || = _y/(z-a)_<sup>_T_</sup> _QQ(z-a)_ = (n + 1) _\/(z - a)_<sup>_T_</sup> _A~\z_ - _a) < n_ + 1

<!-- page 125 -->

**4.3 Optimization from Membership 113** 

by the definition of _E(A,a)._ Hence if _z_ e _K_ fl _E(A,a)_ then 



So the halfspace _d_<sup>_T_</sup> _Qz < d_<sup>_T_</sup> _Qa_ + (1 - l/(n + 2)<sup>2</sup> )||d|| =: y includes _K_ (1 £(A,a). On the other hand, this halfspace does not completely include _E((n+ l)~_<sup>_2_</sup> _A,a)_ as the vector 



belongs to _E((n+ l)~_<sup>_2_</sup> _A,a)_ but violates _d_<sup>_T_</sup> _Qz < y._ Hence the vector _d!_ := _Qd_ and the number _y_ are a valid output of the shallow separation oracle. 

To the convex set _K'_ given by the shallow separation algorithm defined above, the rational numbers _e\_ := _((re/(2Rn))_<sup>_n_</sup> and (the given) _R_ we now apply the shallow-cut ellipsoid method (Theorem (3.3.3)). If the shallow-cut ellipsoid method concludes with a tough ellipsoid _E(A,a),_ then by the remark made above, _a_ e _S(K,e),_ and so the vector _a_ is a solution of the weak violation problem for _K_ by (4.3.9). 

If the shallow-cut ellipsoid method concludes with an ellipsoid _E(A,a)_ con­ taining _K_ and volume at most _s,_ then just as in the proof of Theorem (4.2.1) we can assert that _c_<sup>_T_</sup> _x < y + e_ for all _x e S(K,—e)._ □ 

This proves the Yudin-Nemirovskii theorem. Combining this with Remark (4.2.5) we obtain: 



That is: 

**(4.3.12) Corollary.** _There exists an oracle-polynomial time algorithm that solves the weak optimization problem for every centered convex body_ (K;n,R,r,ao) _given by a weak membership oracle._ □ 

As an important application of this result we show that the weak constrained convex function minimization problem (2.1.22) can be solved in oracle-polynomial time. 

**(4.3.13) Theorem.** _There exists an oracle-polynomial time algorithm that solves the following problem :_ 

**Input:** _A rational number e >_ 0, _a centered convex body_ (K;n,jR,r,ao) _given by a weak membership oracle, and a convex function f_ : R" -> R _given by an oracle that, for every_ x e Q " _and S >_ 0, _returns a rational number t such that \f(x) — t\ <S._

<!-- page 126 -->

**114 Chapter 4. Algorithms for Convex Bodies** 

**Output:** _A vector y eS(K,e) such that f(y) < f(x)_ + e _for all x_ **e** _S_ (X,-e). **Proof.** Consider the following set 

_G(f,K)_ := _{(x_<sup>_T_</sup> _j)_<sup>_T_</sup> _e_ R"<sup>+1</sup> | _x e KJ{x) < t < B}9_ 

where _B_ is computed as follows: 

_B_ := r + max{|/(flo)|, |/(oo ± re,)|(i = 1, ..., n)}. 

A simple geometric argument shows that _—6RBn/r_ is a lower bound on the values of / in _K._ Hence 



is a centered convex body. By the definition of G(/,K), one easily derives a weak membership algorithm for this centered convex body from the oracles given in the theorem. So by Theorem (4.3.2), we can solve the weak optimization problem for _G(f,K)_ with input _c_ = (0<sup>r</sup> ,—l)<sup>r</sup> . The solution to this problem yields a solution for the weak constrained convex function minimization problem. □ 

###### ***4.4 Equivalence of the Basic Problems** 

Now we combine the results of the previous two sections with a polarity argument to prove two further implications indicated in Figure 4.1. 

Recall that the polar _K*_ of a set _K_ is defined as follows: 

_K*_ := {y G R<sup>n</sup> | _y_<sup>_T_</sup> _x <_ 1 for all _x e K}._ 

Note that, if _(K;n,R,r,0)_ is a O-centered, convex body, then so is (X*;n, 1/r, 1/K,0); and moreover, _(K*)*_ = _K._ In addition, a weak membership or­ acle for _K*_ is essentially equivalent to a weak validity oracle for _K._ More precisely, 

**(4-4.1) Lemma.** _There exists an oracle-polynomial time algorithm that solves the weak membership problem for K_<sup>_m_</sup> _, where K is a O-centered convex body given by a weak validity oracle._ 

**Proof.** Let (K;n,R,r,0) be a O-centered convex body given by a weak validity oracle. We are going to describe a weak membership algorithm for _K*._ Let _y_ G Q* and _6 e_ Q, _5_ > 0 be given. If _\\y\\ < 1/R,_ then _y e K*._ So we may assume y _4"_ 0. Call the weak validity oracle for _K_ with input _c_ := y, _y_ := 1 and 

_rS £< \\yi+r\\y\\+r5-_

<!-- page 127 -->

**4.4 Equivalence of the Basic Problems 115** 

(i) Suppose the weak violation oracle for _K_ asserts that _c_<sup>_T_</sup> _x <_ 1 + _e_ for all _xe S(K,—e)._ We claim that this implies y e _S(K,S)._ Namely, for every _XE K,_ 



holds by a simple geometric argument. Hence for every _xe K_ 



Therefore, 



By the choice of e, _\\yi —y\\ <S_ and hence _y e S(K*,3)._ 

(ii) Suppose the weak validity oracle for _K_ asserts that _y_<sup>_T_</sup> _x >_ 1 — _e_ for some _x e S(K,e)._ We claim that this implies that _y 4 S(K*,—S)._ Assume to the contrary that _y e S(K\-6)._ Then 



Moreover, by a simple geometric argument, we have 



However, 



This contradicts the definition of polarity. 

By a similar argument, we obtain the following lemma. 

**(4.4.2) Lemma.** _There exists an oracle-polynomial time algorithm that solves the weak separation problem for K*f where K is a O-centered convex body given by a weak violation oracle._ □ 

The theorem we are going to prove is 



That is:

<!-- page 128 -->

###### **116 Chapter 4. Algorithms for Convex Bodies** 

**(4.4.4) Theorem.** _There exists an oracle-polynomial time algorithm that solves the weak separation problem for every circumscribed convex body (K_ ; n, _R) given by a weak validity oracle._ 

**Proof.** I. First we prove the correctness of the theorem for centered convex bodies. So let _(K_ ; n, _R, r,_ ao) be a centered convex body. Set _K := K —_ ao- Then _(K;n,2R,r,0)_ is a O-centered convex body, and it is trivial to obtain a weak validity oracle for _K_ from one for _K._ By Lemma (4.4.1), the weak membership problem for the polar _K_ can be solved in oracle-polynomial time. Now we apply Theorem (4.3.2) and derive that the weak violation problem for _K_ can be solved in oracle-polynomial time, and therefore by Lemma (4.4.2) the weak separation problem for _K_ = _(K_ ) can be solved in oracle-polynomial time. Now we only have to translate _K_ back to _K_ and adjust the weak separation algorithm for _K_ to get one for _K._ 

II. If a circumscribed convex body _(K;n,R)_ is given, we extend _K_ to a convex body _K_ ^ R<sup>n+1</sup> by appending an (n + l)-st coordinate and setting 



where _en+\_ denotes the _(n_ + l)-st unit vector in R"<sup>+1</sup> . Clearly, _(K, n_ + 1, _R_ + 1, 1/2, _en+\)_ is a centered convex body in R<sup>w+1</sup> , and it is trivial to design a weak validity oracle for _K_ given such an oracle for _K._ By Part I, we can solve the weak separation problem for _K_ in oracle-polynomial time. Now we show that we can derive from this a weak separation algorithm for _K._ 

Namely, let v e Q" and a rational _d >_ 0 be given. Set _y := (y_<sup>_T_</sup> _,t)_<sup>_T_</sup> _,_ where _t_ := <5/(10(||y||i -f #)). Call the weak separation algorithm for _K_ with input _y_ and _d_ := _t/(4Rn)._ If this concludes that _y_ e _S(K,_ <5), then a simple geometric argument shows that _y e S(K,S)._ Suppose that the separation algorithm finds a vector _c_ = _(c_<sup>_T_</sup> _,y)_<sup>_T_</sup> _e_ Q<sup>n+1</sup> such that ||c||oo = 1 and _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ + _3_ for each _x e S(K,-S)._ Then by Lemma (3.2.35), 



for all 5c e K. In particular, this holds for all x = (x<sup>7</sup> ,0)<sup>r</sup> where x _e K,_ i. e., 



Inequality (4.4.5) also holds for x = e„+i, and hence _y < c_<sup>_T_</sup> _y_ + yf + 5 + 4R(5n. This implies that 



Set _d_ := c/||c||oo. Then for every x e K we obtain 



So _d_ is a valid output of the weak separation algorithm for _K._

<!-- page 129 -->

**4.4 Equivalence of the Basic Problems 117** 

The above theorem implies that for a circumscribed convex body, given by a weak optimization oracle, the weak separation problem can be solved in oracle polynomial time. Our next result shows that we do not even need the outer radius for this implication: 



That is: 

**(4.4.7) Theorem.** _There exists an oracle-polynomial time algorithm that solves the weak separation problem for every convex body given by a weak optimization oracle._ 

**Proof.** Let _K_ c **R"** be a convex body given by a weak optimization oracle WOPT, and let the input y e Q " and _S >_ 0 for the weak separation problem for _K_ be given. 

We first call WOPT _2n_ times with input e := _3/2_ and _c_ := ±e„ _i_ = 1, ..., _n._ If WOPT ever answers that _S(K,—_ e) is empty, then any vector with maximum norm 1 will be a valid answer for the weak separation problem. Otherwise we obtain a box that contains _S(K,~_ (5/2), and _z e S(K,s),_ and hence we obtain an _R' >_ 0 such that _S{K,-3/2)_ c S(0,K') and _S(0,R_<sup>_f_</sup> _) n K ± 0._ By the General Assumption (1.2.1), the encoding length of _R_<sup>_f_</sup> is bounded by a polynomial in _n_ and _(3)._ Let _R := 3R'._ By a simple geometric argument one can prove: 

**Claim.** Either _S(K,—3)_ is empty or _K_ £ _S(09R)._ (However, we do not know which case occurs!) 

We set _K'_ := _K_ D _S(0,R). (K';n,R)_ is a circumscribed convex body. Now we design a weak optimization subroutine for _K_<sup>_r_</sup> _._ For any input _d_ e Q" and _s_<sup>_f_</sup> _>_ 0 we call WOPT with input _c_ := _c_<sup>_r_</sup> and _e_ := min{<5,e710}. We may assume that WOPT does not give the answer _S(K9— e)_ is empty, nor does it give _a y' e S(K,s)_ such that ||/1| > _R+8,_ because in both cases we can conclude that _S(K,— d)_ = 0, and thus the answer to the weak separation problem for _K_ is trivial. So WOPT returns / e 5(X,e) D _S(0,R_ + _e)_ such that _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y'_ + e for all _x_ e _S(K,-e)._ Since _S(K9e)_ H _S(0,R + e)_ <= _S(K',_ lOe) and S(K',-e) £ S(K,-e), / is a valid output for the weak optimization problem for _K'._ 

By the remark above we can solve the weak separation problem for _(K'\n,R)_ and the given input _y,d_ in oracle-polynomial time. Note that _S(K\S)_ £ _S(K,S)_ and by the claim _S(K_<sup>_f_</sup> _,—_ <5) = _S(K9— 3),_ and hence the output for the weak separation problem for _K'_ is also valid for _K._ □ 

We close this section by proving an implication showing that it is justified to assume the knowledge of a center _OQ_ in Theorem (4.3.2), because such a center can be derived from a weak optimization oracle and an inner radius _r_ : 



That is:

<!-- page 130 -->

118 Chapter 4. Algorithms for Convex Bodies 

**(4.4.9) Theorem.** _There exists an oracle-polynomial time algorithm that, for any given convex body K, specified by a weak optimization oracle, and for any given inner radius r, constructs a vector_ ao _and a rational number r' >_ 0 _so that S{a*S)ciK._ 

**Proof.** Let _K_ c **]R"** be a convex body given by a weak optimization oracle and an inner radius _r._ In the proof of (4.4.7) we saw that we can derive an outer radius JR from this. To determine a ball _S(ao,r_<sup>_f_</sup> _)_ contained in _K,_ let 



First give the input _c :=_ 0, _e_ to the oracle, yielding a vector _y$e S(K9e)._ 

Next determine _yu ->.,yn_ inductively as follows. If _y0, ...,yj-\_ have been found (1 _<j < n),_ choose any nonzero vector _c_ with _c_<sup>_T_</sup> _yo = c_<sup>_T_</sup> _y\ =_ ... = _c_<sup>_T_</sup> _yj-i_ and || _c_ || oo = 1. Give the inputs c,e and —c,e to the oracle. It gives us vectors _y'_ and _y"_ in _S(K,e)_ so that _c_<sup>_T_</sup> _y" — e< c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_<sup>_f_</sup> + e for all _x_ in 5(K,-e). Let _yj_ := _y_<sup>_f_</sup> if _c_<sup>_7_</sup> _y_<sup>_f_</sup> _— c_<sup>_T_</sup> _yo > c_<sup>_T_</sup> _yo — c_<sup>_T_</sup> _y"\_ let y;- := _y_<sup>_n_</sup> otherwise. Since _K_ contains a ball of radius r, _S(K,_ — e) contains a ball of radius _r — s._ So 



Therefore, the induction hypothesis implies that the _j_ -dimensional volume of conv{y0, •. •, _yj}_ is at least _(r - s)_<sup>_1_</sup> _/j_ !. 

On the other hand, for each _j =_ 0, ..., n, the _(n —_ l)-dimensional volume of conv{>>o, ...,#_i, #■+!, ...,}>„} is at most _(2(R+r))_<sup>_n_</sup> _9_<sup>since ||^</sup> 0<sup>|l, ••-,</sup><sup>_\\y_</sup> _n_<sup>_\\_<</sup> _R + £ < R+r._ Hence taking 



we have _S(a0,r_<sup>_f_</sup> + e) c _S(K,s),_ and hence S(flo,r<sup>;</sup> ) £ K. 



###### ***4L5 Some Negative Results** 

In this section we give some negative results showing that there are no reductions between the basic algorithmic problems other than, and no reductions under weaker hypotheses than, those following from Figure 4.1. 

One negative result was shown already in Section 4.1, namely that one cannot derive an oracle-polynomial time weak optimization algorithm from a weak membership oracle, even if one knows an outer radius _R_ and an inner radius r. In our notation:

<!-- page 131 -->

4.5 Some Negative Results 

119 

Most of the other negative results in this section show that knowledge of an outer radius _R_ is quite essential. 

Next we show that one cannot derive an oracle-polynomial time weak vio­ lation algorithm from a weak validity oracle, even if one knows a ball _S{ao,r)_ contained in the convex body. In short-hand notation: 



**Proof.** Suppose, to the contrary, that one can derive such an algorithm. Let n = 2, a0 = (0,0)<sup>r</sup> , r = 1. We give the input _c =_ (0, _\)_<sup>_T_</sup> _, y_ = 3, _e_ = 0.2 to the algorithm. In executing the algorithm, the weak validity oracle turns out to give the following answers, for input _c = (c\,C2)_<sup>_T_</sup> _,y,e:_ 

- (i) if ||c|| > y, or if _c\ >_ 0, or if ci = 0 and _5c2 > %_ it asserts that _c_<sup>_T_</sup> _x >y —I_ for all _x_ in _S(K9e);_ 

- (ii) otherwise, it asserts that _c_<sup>_T_</sup> _x < y_ + _s_ for all _x_ in _S(K,e)._ 

Note that these answers are consistent with 



for arbitrary large _X._ It follows that any output for WVIOL derived from this is unfounded. □ 

Next we show that one cannot derive an oracle-polynomial time algorithm for the weak optimization problem from an oracle for the weak violation problem, even if one knows a ball _S(ao,r)_ contained in the convex body. In short-hand notation: 



**Proof.** Suppose, to the contrary, that one can derive such an algorithm. Let _n_ = 1, a0 = 0, _r_ = 1. We give the input _c =_ 1, e = 1 to the weak optimization algorithm. In executing the algorithm, the weak violation oracle turns out to give the following answers to the input c, _y, e_ : 

(i) if _c 4"_ 0, it asserts that _x := y/c_ belongs to _S(K,e)_ (it satisfies _c_<sup>_T_</sup> _x > y_ — S); (ii) if _c =_ 0, _y >_ 0 it asserts that _c_<sup>_T_</sup> _x < y_ + _e_ for all _x_ in _S(K,~_ e); 

(iii) if _c_ = 0, _y <_ 0, it asserts that _x_ := 0 belongs to _S{K,_ e) (with _c_<sup>_T_</sup> _x >y — e)._ 

It is clear that no conclusion can be drawn with respect to the weak optimization problem. □ 

One cannot derive an oracle-polynomial time weak membership algorithm from a weak violation oracle, even if one knows a ball S(ao,r) contained in the convex body:

<!-- page 132 -->

###### **120 Chapter 4. Algorithms for Convex Bodies** 

**Proof.** Suppose, to the contrary, that one can derive such an algorithm. Let _n =_ 2, _a0_ = (0,0)<sup>r</sup> , _r_ = 1. We give the input _y_ = (8,0)<sup>r</sup> , _S_ = 1 to the weak membership algorithm. In executing the algorithm, the weak violation oracle turns out to give, for any input _c_ = _(c\9c2)_<sup>_T_</sup> _, y e_ Q, _e >_ 0, answer (ii), with _y'_ a vector satisfying: / e 2£<sup>2</sup> , _c_<sup>_T_</sup> _y_<sup>_f_</sup> _> y9 \\y'_ — z||oo < 1, where 



(Note that the encoding length of _y'_ is bounded by a polynomial in the encoding lengths of c, y, and £, since if c = ^ with _d e_ Z<sup>2</sup> , ^ e Z , then 



Observe that _c_<sup>_T_</sup> _z_ = y and that z e C := {(xi,X2)<sup>r</sup> | _x2_ = xi\/2}. It is clear that no conclusion can be drawn with respect to (8,0)<sup>r</sup> . □ 

One cannot derive an oracle-polynomial time weak separation algorithm from a weak membership oracle, even if one knows a ball _S (ao, r)_ contained in the convex body: 



**Proof.** Suppose, to the contrary, that one can derive such an algorithm. Let _n =_ 2, fl0 = (0,0)<sup>r</sup> , _r_ = 1. We give the input _y =_ (0,3)<sup>r</sup> , _S_ = 0.2 to the algorithm. In executing the algorithm, the weak membership oracle turns out to give the following answers for input _y_ = _(y\,y2)_<sup>_T_</sup> _,S:_ 

(i) if _y2 <_ 1, then it asserts that _y e S(K,d);_ 

(ii) if _y2 >_ 1, then it asserts that _y £ S{K,—S)._ 

Clearly, the conclusion that _y_ belongs to _S(K9d)_ cannot be drawn. The algorithm neither can give a vector _c e_ Q" with ||c||oo = 1 and _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ + _S_ for all _x_ in _S(K,—S)._ Indeed, since the oracle has been asked only a finite number of times, there exists a vector _d_ so that _d_<sup>_T_</sup> _y <_ 1 for all _y_ asked to the algorithm with _y2 <_ 1, and _d_<sup>_T_</sup> _y >_ 1 for all _y_ asked to the oracle with _y2 >_ 1, and so that _\\d\\_ = 1 and _d ± c._ Hence it can be the case that _K = {x \ d_<sup>_T_</sup> _x <_ 1} D _S(0,R),_ for arbitrary large _R._ If _R_ is large enough, there exists an _x_ in _S(K,—S)_ with _c_<sup>_T_</sup> _x > c_<sup>_T_</sup> _y_ + <5, contradicting the output of the algorithm. □ 

One cannot derive an oracle-polynomial time weak validity algorithm from a weak separation oracle, even if one knows a ball _S(ao,r)_ contained in the convex body:

<!-- page 133 -->

**4.5 Some Negative Results 121** 

**Proof.** Suppose, to the contrary, that one can derive such an algorithm. Let _n_ = 2, _aQ_ = (0,0)<sup>r</sup> , _r =_ 1. We give the input _c_ = (0, l)<sup>r</sup> , _y_ = 3, £ = 1 to the algorithm. In executing the algorithm, the weak separation oracle turns out to give the following answers, for input _y = {y\,yi)_<sup>_T_</sup> _:_ 

- (i) if _\\y\\ <_ 1, or if _\y2\ <_ 1, _y{ <_ 0, it asserts that _y e S(K,d);_ 

(ii) otherwise, it gives some _c = {cuc2)_<sup>_T_</sup> separating _y_ from S((0,0)<sup>r</sup> , 1) with _cx_ >0. 

It is clear that from these answers no conclusion with respect to the validity of _c_<sup>_T_</sup> _x < y + e_ can be drawn, since _K_ could be equal to _{x_ e R<sup>2</sup> | _c_<sup>_T_</sup> _x < \\c\\_ for each _c_ that has been given as answer by the oracle } f) _S(0,R)_ for some large _R,_ or equal to convjy _e_ R<sup>2</sup> | _y_ has been asked to the oracle leading to output **(i)}. □** 

One cannot derive, in oracle-polynomial time, a vector _ao_ and a rational _r' >_ 0 such that the convex body _K_ contains S(ao,r<sup>r</sup> ), from a weak separation oracle for _K,_ even if one knows some inner radius _r_ for _K_ in advance: 



**Proof.** Let _n_ = 1, _r_ = 1, and suppose the weak separation oracle answers, for any y e Q, _S >_ 0, that _x < y_ for all x in _K._ We cannot conclude with any _ao_ belonging to _K._ □ 

Similarly for a weak violation oracle: 



**Proof.** Let n = 2, r = 1, and suppose the weak violation oracle gives, for input _c — (ci>ci)_<sup>_T_</sup> e Q<sup>2</sup> , y e Q, e > 0, a vector _y_ in _S(K,s)_ with c<sup>r</sup> y *> y + e, where y is some rational vector in 5(z,e), _z_ being the point of intersection of the lines {x | _c_<sup>_T_</sup> _x = y +_ 2e} and _{x_ = (xi,*2)<sup>r</sup> I *2 = xiv^}. Even if one knows that _K_ contains a ball of radius r, one cannot determine, from a finite number of answers, a ball S(oo,r') contained in _K._ □ 

Note that (4.5.7) and (4.5.8) imply 



and 



because of (4.4.8).

<!-- page 134 -->

122 Chapter 4. Algorithms for Convex Bodies 

Finally, we show that one cannot derive, in oracle polynomial time, a rational number _r >_ 0 such that the convex body _K_ contains a ball of radius r, from a weak separation oracle for _K,_ even if one knows a radius _R_ with _K_ c _S(Q,R):_ 

(4.5.11) | WSEP,fl | -f* [7) . 

**Proof.** Let n = 1, _R =_ 2, and suppose the oracle turns out to answer, for any input _y_ eQ, _6_ > 0: 

(i) if _y <_ A/2, that _x > y — 3_ for all x in _K,_ 

(ii) if _y >_ A/2, that _x < y + 5_ for all _x_ in K. 

It is clear that one cannot make any conclusion about the inner radius of _K._ □ 

###### ***4.6 Further Algorithmic Problems for Convex Bodies** 

We shall now investigate some further basic questions of convex geometry from an algorithmic point of view. Our main tool will be an algorithmic version of the Lowner-John theorem (3.1.9). Results of this type have also been obtained by GOFFIN (1984). 

**(4.6.1) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-bounded convex body (K;n,R9r) given by a weak separation oracle, finds an ellipsoid E{A,d) such that_ 



**Proof.** We shall only describe the underlying simple geometric idea of the al­ gorithm, supposing that all calculations with real numbers can be carried out exactly. One could take the necessary rounding into account just like in the shallow-cut ellipsoid method and this would not lead to substantial additional difficulties. 

We derive a shallow separation oracle from the given weak separation oracle as follows. Let _E_ = _E(A,a)_ be any ellipsoid. Determine the axes of _E;_ more precisely, compute a system of orthonormal eigenvectors _v\, ...9vn_ with corre­ sponding eigenvalues _k\,_ ..., An. Then _a ± y/Xlvu i_ = 1, ..., _n_ are the endpoints of the axes. Run the separation oracle for each of the points _a ±_ ^yV^^i- If we obtain a separating hyperplane for one of these points, this yields a shallow cut for _E._ If all these points turn out to belong to _K_ then we declare _E_ tough. Let us remark that for a tough ellipsoid _E(A,a),_ the ellipsoid _E{-r^iA,a)_ is not necessarily contained in _K._ However, the smaller concentrical ellipsoid £(w(w|1)2y4,a) is contained in the convex hull of the points _a ±_ ~^i/I/r„ _i_ = 1, ..., n, and therefore in _K._ 

Using this shallow separation oracle we run a shallow-cut ellipsoid algorithm with _P_ = ~y, _e =_ (£)" and the given _R._ This gives us an ellipsoid _E(A,a)_ 2 _K._ Since _s <_ vol(K), the second possibility of Theorem (3.3.3) is ruled out, and hence _E(A,a)_ is tough. By the remark above, this implies that E( *t^>l,fl) _^ K. O_

<!-- page 135 -->

**4.6 Further Algorithmic Problems for Convex Bodies 123** 

**(4.6.2) Remark.** In the proof above we called the weak separation oracle for _In_ points on the surface of the ellipsoid _E((n_ + _\)~_<sup>_2_</sup> _A,a)._ By calling it for more than _In_ but still polynomially many points, we could find in polynomial time an ellipsoid _E(A,a)_ such that 



for every fixed positive _c_ and _n_ large enough. However the degree of the polynomial will depend on _c._ 

By the Lowner-John theorem there exists an ellipsoid _E (A, a)_ with _E (n~_<sup>_2_</sup> _A, a)_ £ _K_ ^ _E(A, a)._ We do not know how much the factor _n~_<sup>_3_</sup> obtained above can be improved algorithmically if the convex body is given by a weak separation oracle. □ 

For special classes of convex bodies Theorem (4.6.1) can be improved. A set _K_ **c** R<sup>n</sup> is called **centrally symmetric with respect to** _a_ **e R"** if _x e K_ implies _2a — x e K. K_ is called just **centrally symmetric** if _K_ is centrally symmetric with respect to the origin. 

**(4.6.3) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-bounded, convex body (K;n,R,r) centrally symmetric with respect to_ A G Q " _that is given by a weak separation oracle, finds an ellipsoid E(A,a) with_ 





**(4.6.4) Theorem.** _There exists a polynomial time algorithm that, for any wellbounded convex body (P ;n9R,r) given as the solution set of a system of linear inequalities Bx < b, where B e_ Q<sup>mxn</sup> _and b e d^_<sup>_1_</sup> _, finds an ellipsoid E(A9 a) with_ 



**(4.6.5) Theorem.** _There exists a polynomial time algorithm that, for any wellbounded, centrally symmetric, convex body (P;n,R,r) given as the solution set of a system of linear inequalities -b<Bx<b,Be_ Q<sup>mx</sup> ", 6eQ, _finds an ellipsoid E(A,0) with_

<!-- page 136 -->

124 Chapter 4. Algorithms for Convex Bodies 

**(4.6.6) Remark.** Jordan proved - cf. JOHN (1948) - that for a convex body X, centrally symmetric with respect to a, there exists an ellipsoid _E(Aya)_ such that 

_E(iA,a) ^K^E(Aya)._ 

Again we do not know whether the factor _(n(n_ + l))"<sup>1</sup> obtained in Theorem (4.6.3) can be improved algorithmically to a factor closer to the theoretically best possible factor 1/n in Jordan's theorem. 

However, if our convex body is a polytope given as the solution set of a system of linear inequalities, then asymptotically the factors given in the Lowner-John theorem and in Jordan's theorem can be achieved algorithmically, as the last two theorems show. □ 

We sketch the proof of Theorem (4.6.5) which contains the essential ideas needed in the proofs of Theorems (4.6.3) and (4.6.4). 

**Proof of Theorem** (4.6.5). The idea of the proof is to use parallel cuts instead of shallow cuts. We construct a sequence of ellipsoids _Ek_ := £04^,0), including _P,_ as follows. Let _EQ_ be equal to 5(0,/?). Suppose in the Ac-th iteration we have constructed _Ek._ Then we check whether £(-7=^,0) is contained in _P_ - cf. Remark (3.3.4). If not, let _y_ **e** _E(-^Ak,0) \P,_ and let _a_<sup>_T_</sup> _x_ < a be an inequality in the system defining _P_ violated by _y._ Then _a_<sup>_T_</sup> _x >_ —a is also a valid inequality for _P._ Choose as the next ellipsoid _Ek+\_ the Lowner-John ellipsoid of _Ekn{xeJR._<sup>_n_</sup> _\-OL< a_<sup>_T_</sup> _x < <x}_ - see (3.1.18) - (3.1.20). Then we have 



This inequality guarantees that the algorithm terminates in polynomial time. 



**(4.6.7) Remark.** In Theorems (4.6.4) and (4.6.5) we could - alternatively - consider polytopes given as the convex hull of finitely many points and reach the same conclusions. In the case of Theorem (4.6.5) this follows easily by polarity. In the case of Theorem (4.6.4) an algorithm by LENSTRA (1983) can be used. □ 

The algorithms above can be viewed as methods to make a convex body round in the following sense. 

**(4.6.8) Corollary,** _(a) There exists an oracle-polynomial time algorithm that, for any well-bounded, convex body (K;n9R,r) given by a weak separation oracle, finds an affine transformation Q :x*-+Tx + t (T e_ Q<sup>wxn</sup> , _t e_ Q<sup>rt</sup> ) _such that_ 



_If, in addition, K is centrally symmetric then the algorithm achieves_

<!-- page 137 -->

4.6 Further Algorithmic Problems for Convex Bodies 125 

_(b) There exists a polynomial time algorithm that, for any well-bounded, convex body_ (P ; n, _R, r) given as the solution set of a system of linear inequalities, finds an affine transformation Q such that_ 



_If, in addition, P is a centrally symmetric polytope, the algorithm obtains_ 





These results have a further interpretation for normed linear spaces. If we speak about a given norm on R", we shall assume that there is a weak norm oracle (i. e., an oracle that, for every x e Q " and every rational e > 0, produces a rational number _Y\_ such that _\N(x) — rj\ < e)_ and that two rational numbers ci,C2 > 0 are given such that for all _x e_ R", 



The next corollary asserts that for every given norm _N_ on R" an ellipsoidal norm can be computed in polynomial time that is "close" to _N._ 

**(4.6.9) Corollary.** _There exists an oracle-polynomial time algorithm that, for any given norm N on_ R", _computes a linear transformation Q oflR" such that for all x e_ R", 

_\\Qx\\<N(x)< y/n(n+l)\\Qxl_ 

**Proof.** Let _K = {x_ e **R"** _\ N(x) <_ 1}. Then _K_ is a centrally symmetric convex body and 



Further, we have a trivial weak membership algorithm for _K._ Hence by The­ orems (4.3.2) and (4.4.4) we can design a weak separation algorithm for _K._ So by Theorem (4.6.8) (a), we can compute in oracle-polynomial time a linear transformation _Q_ of R<sup>n</sup> such that 



Then, if _x e K,_ then _Qx e Q(K)_ and so ||Qx|| < 1. Since for any nonzero _x e_ R", _j^x e K,_ we have 1 > _\\Q(j^x)\\_ = ^ _\\Q(x)\\,_ and so _\\Qx\\ < N(x)._ Similarly we obtain that _N(x) < y/n(n+_ 1) _\\Q(x)\\_ . □

<!-- page 138 -->

###### **126 Chapter 4. Algorithms for Convex Bodies** 

###### **(4.6.10) Remarks.** 

(a) As described above, the algorithm to compute the ellipsoidal norm ||Qx|| involves three ellipsoid algorithms inside each other (two to obtain separation from membership and one more to calculate _Q)._ With a little care one could combine these into a single shallow-cut ellipsoid method. 

(b) The upper bound _ci_ for JV(x)/||x|| need not be given in advance. One can easily compute it from the norm oracle. In fact, 



is a suitable choice. On the other hand, if _n >_ 3 then no lower bound at all can be computed for JV(x)/||x|| from an oracle to evaluate _N(x)._ For _n_ = 2, 



is a suitable choice. We shall not, however, go into the details of this rather special technical question here. □ 

Instead of finding the Lowner-John ellipsoid of a convex body _K_ it may be more natural to look for the smallest ball including _K_ and for a largest ball contained in _K._ These problems are related to two further problems, namely, to determining the width and the diameter of _K._ 

For a set _K_ £ R" we denote by _R(K)_ and _r(K)_ the radii of the smallest circumscribed ball and a largest inscribed ball, respectively. The following two inequalities are well known from classical geometry. 

**(4.6.11) Theorem.** _For every convex body K_ ^ ]R/^ 



_and_ 



Algorithmically the following can be achieved. 

**(4.6.12) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-bounded, convex body_ (X;n,R,r) _given by a weak separation oracle, finds two points x,y e K and a ball S_ (a, _p) including K such that_ 



(Note that obviously p > _\ \\x — y\\)_

<!-- page 139 -->

**4.6 Further Algorithmic Problems for Convex Bodies 127** 

Proof. For each 1 < _i < n,_ maximize the objective functions _ejx_ and _—ejx_ over _K._ Let _xi_ and _x\_ be the optimum solutions respectively, and suppose, e. g., that ||*i - *i II > _\\xt - x\\\_ (1 < _i < n)._ Set _x_ := _x\_ and _y_ := _x\._ Let 



Then X c 5(a,p), which is easy to check. 



**(4.6.13) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-bounded, convex body (K;n,R,r) given by a weak separation oracle, finds two parallel hyperplanes c_<sup>_T_</sup> _x = y\, c_<sup>_T_</sup> _x_ = _y2 and a ball S(a,p') contained in K such that for all xe K,y\ < c_<sup>_T_</sup> _x < y2 and_ 



Proof. By Theorem (4.6.1), we can find in oracle-polynomial time an ellipsoid _E(A,a)_ such that 



Let _c_ be an eigenvector of _A_ belonging to its smallest eigenvalue _k._ (Note that _c_ and _k_ can be computed in polynomial time using well-known techniques from numerical analysis.) Let 



Then _S(a,p')_ c _K._ Furthermore, let 



Then obviously the requirements of the theorem are satisfied. □ 

There are many other geometric parameters of convex bodies that are not well studied from an algorithmic point of view. For example, from Theorem (4.6.1) we get an estimate for the volume of a convex body _K_ with relative error approximately _m_<sup>_n_</sup> _._ This error is not as bad as it looks in the sense that one can prove that no oracle-polynomial time algorithm can compute the volume of every well-bounded, convex body given by (say) a separation oracle with relative error less than _(cn)_<sup>_n/2_</sup> where _c_ is some constant - see ELEKES (1986) and BARANY and FUREDI (1986). But it is not known, for example, whether the volume of a polytope given as the convex hull of a set of vectors is computable in polynomial time. Further open algorithmic problems are the determination of the center of gravity and the surface area etc. of a convex body.

<!-- page 140 -->

**128 Chapter 4. Algorithms for Convex Bodies** 

###### ***4.7 Operations on Convex Bodies** 

There are many operations that make new convex bodies from others (intersec­ tion, sum, projection, convex hull, polar etc.). In this section we shall study the preservation of algorithmic properties by some of these operations. We restrict our investigation here to well-bounded convex bodies. 

###### **The Sum** 

The **sum** of two convex sets _Ki,K2_ ^ lR<sup>n</sup> is defined as 



The difference _K\ — K2_ is defined analogously. If _(Ki;n9R\9r{)_ and _(K2;n,R2ir2)_ are well-bounded convex bodies then 



is also a well-bounded convex body. Moreover, if we have weak optimization oracles for _K\_ and _K2_ then the weak optimization problem for _K{_ + _K2_ can be solved easily. In fact, given c e Q " and a rational e > 0 (we may assume that ||c||oo = 1), then set e, = min{ri,£ri/(8njR,)}, _i_ = 1,2. We call the weak optimization oracles for _Kt_ with input _c_ and e,. This gives us vectors _y\_ and _y2_ such that _yt_ e S(K,-,e,-) and for all x, e S(Ki5—e,-) we have _c_<sup>_T_</sup> _Xi < c_<sup>_T_</sup> _yi+£i._ Hence by Lemma (3.2.25) we have that for all _xt e Ki9 c_<sup>_T_</sup> _xt < c_<sup>_T_</sup> _yt_ -f £,- + _2Ri£ix/n/ri < c_<sup>_T_</sup> _yt_ + a/2. We claim that _y_ := _y\ +y2_ solves the weak optimization problem for _K\ +K2_ and the given input. For, trivially _y e S(K[,s\)_ + _S(K2,e\)_ ^ 5(X,a), and moreover, letting _xe Ki + K2,_ then there are _x\_ e _K\_ and _x2_ e _K2_ with _x — x\ + x2_ and so 



In view of the results of the previous section, this implies that if we have a weak violation (separation) oracle for _K\_ and _K2,_ then the weak violation (weak separation) problem for J^i + _K2_ can be solved in oracle-polynomial time. 

It is not difficult to show that weak validity oracles for _K{_ and _K2_ yield an oracle-polynomial weak validity algorithm for _K\ +K2._ Namely, given a rational inequality _c_<sup>_T_</sup> _x < y_ and a rational _£ >_ 0, we can use binary search to find rational _yx_ and _y2_ such that _c_<sup>_T_</sup> _xt <_ y, is valid for all x, e _Ki_ but there exist _yt e S(Ki9e/2)_ such that _c_<sup>_T_</sup> _yi >_ y, — _e/2._ Now if _y > y\_ + _y2_ then _c_<sup>_T_</sup> _x < y_ is valid for all _x e K._ If _y < y\+y2_ then >>i-h>>2 e _S(Ki+K2,e)_ satisfies _c_<sup>_T_</sup> _(yx+y2) > y\+y2-e > y-e._ It is impossible to derive an oracle-polynomial algorithm for the weak mem­ bership problem for _K\_ + _K2,_ given weak membership oracles for well-bounded convex bodies _K\_ and _K2._ This follows by the same arguments as given in Section 4.1. For centered convex bodies, however, such a derivation can be made using Yudin and Nemirovskifs theorem.

<!-- page 141 -->

4.7 Operations on Convex Bodies 129 

###### **The Convex Hull of the Union** 

Now we study conv(Xi U _K2)._ The results will be very similar to the results concerning _K\_ + _K2._ Let _(Ki_ ?; _n, Ri9_ r*), _i_ = 1,2, be two well-bounded convex bodies. Then 



is a well-bounded convex body. If we have weak optimization (validity) oracles for _K\_ and _K2i_ then we can solve the weak optimization (validity) problem for conv(Ki U _K2)_ trivially. Hence by the results of the previous sections the same holds for weak separation and violation oracles. To solve the weak membership problem for conv(Ki U _K2)_ using weak (or even strong) membership oracles for _K\_ and _K2_ is again impossible in oracle-polynomial time. 

###### **The Intersection** 

The problem with the intersection of two convex bodies _K\_ and _K2_ is that _K\_ fl _K2_ need not be a convex body at all, and even if it is, we may not be able to compute a radius of a ball inside _K\_ fl _K2_ in polynomial time. So let us assume that we also know a rational number r3 such that _K\_ fl _K2_ contains a ball with radius r3. Set fl3 = _min{R\,R2}._ Then 



is a well-bounded convex body. 

First we show that given weak membership oracles for _K\_ and _K2_ we can solve the weak membership problem for _K\ C\K2_ in oracle-polynomial time quite simply. Let y _e_ Q" and _S e_ Q, _3 >_ 0 be given. Let _6'_ := _Sr3/(2R3)._ Call the weak membership oracles for _K\_ and _K2_ with input _y_ and _S_<sup>_f_</sup> _._ If they conclude that _y 4 S(Ki,—S')_ for _i_ = 1 or 2 then clearly v **_i_** _S(K{_ H _K 2,-S)._ Suppose the oracles conclude that v _e S{Kh5_<sup>_f_</sup> _)_ for _i =_ 1,2. Then we claim that y _e S(K{_ fl _K2,d)._ For, let _S{ao,r3)_ e _K{_ fl X2. We are going to show that 



We first prove that 2 _e K{._ Since y e _S{Kud')_ there exists a point _y{ e K\_ such that ||y-yi|| <<5'. Then 



And so by the convexity of _K\_ 

is **in** _Ki._ Similarly _z e K2._ So z e Ki D K2. Since ||z - y|| = ^'||z - ao||/r3 ^ 25'R3/r3 = _S,_ **this implies that** y e S(X, fl K2,5).

<!-- page 142 -->

130 Chapter 4. Algorithms for Convex Bodies 

The same argument shows that if we have weak separation oracles for _K\_ and _K2_ we can solve the weak separation problem for _K\ D K2_ in oracle-polynomial time. By the results of the previous sections this implies that the same holds for weak optimization, violation and validity. 

The somewhat disturbing hypothesis that _K\ f)K2_ contains a ball with radius r3 can be checked in the following sense. 

**(4.7.1) Theorem.** _There exists an oracle-polynomial time algorithm that, for any two well-bounded, convex bodies_ (K,-; n, JR,-, r,-), _i—_ 1,2, _given by weak separation oracles and for any given rational number r3 > 0, either_ 

- (i) _asserts that K\_ D _K2 contains a ball with radius r3, or_ 

- (ii) _finds a vector c e_ Q<sup>w</sup> _with_ ||c||oo = 1 _and a number y e_ Q _such that c_<sup>_T_</sup> _x < y for all x_ e _S(K\,—s) and c_<sup>_T_</sup> _x > y for all x e S(K2j—e) where e = 9nr3(Rl/r{+R2/r2)._ 

   - (I. e., we find a hyperplane almost separating _K\_ from _K2.)_ 

**Proof.** Let us consider the convex body _(K\ — K2;n,R\_ + _R2,r\_ -f _r2)._ We can solve the weak separation problem for _K\ — K2_ in oracle-polynomial time by the first part of this section. Solve the weak separation problem for _K\—K2 In_ times with inputs _y =_ ±|e, and _S_ = r3, for _i_ = 1, ..., _n._ 

**Case 1.** We find that for all _i =_ 1, ..., _n_ and for all choices of the sign the vector _±eet/4_ belongs to _S(K\ — K2yr3)._ 

Thus S(0,e/(4v/w)) £ _S{KX-K2,r3)._ Weclaim that _S{Ku-r3)f)S(K2,-r3)_ £ 0. This is clearly equivalent to the conclusion that _K\_ D _K2_ contains a ball with radius r3. 

Suppose by contradiction that _S(Ku-r3)_ fl _S(K2,-r3)_ = 0. Then _S(Ku-r3)_ and _S(K2,— r3)_ can be separated by a hyperplane _c^x = yo_ where ||colloo = 1- By Lemma (3.2.35) _CQX < y$ + 2R\r3<Jn/ri_ for all x e _K\_ and _c^x > yo — 2R2r3^/n/r2_ for all x 6 _K2._ But we know that e/(4v/w||co||)co e _K\—K2_ and so e/(4v/w|ko||)co = _y\ ~yi_ for certain _yt e Kh i_ = 1,2. Hence _e/(4y/h\\co\\)c^co_ = _c$y\ -c\y2 < 2r3y/n_ (Ki/ri _+R2/r2) < e/(4y/n)._ On the other hand: 



which is a contradiction. 

**Case 2.** For at least one of _i e_ {1, ..., n} and at least one choice of the sign we obtain an almost separating hyperplane, i. e., we obtain a vector _c_ e Q<sup>n</sup> , **IMU** = 1 such that (say) c<sup>r</sup> (ee,/4) > _c_<sup>_T_</sup> _x—r3_ for all x **_e_** _S(Ki—K2i —r3)._ Compute a number _y_ such that _\y_ — max{c<sup>r</sup> x | x e Ki}| < e/4. Then trivially _c_<sup>_T_</sup> _x < y_ + e/4 — e for all x G _S(Ki,-e)._ On the other hand, _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _(sei/4)_ + r3 < e/2 for all x e 5(Xi — X2,—r3) and hence by Lemma (3.2.35) 



for **all** _xeK{K2._

<!-- page 143 -->

4.7 Operations on Convex Bodies 131 

Let _x2 e K2_ be arbitrary and let xi be a vector in _K\_ maximizing _c_<sup>_T_</sup> _x_ over _K\._ Then _x\ —x2e K\ — K2_ and so 



Hence 





Thus for all x2 G _S(K2,—e)_ we have 





By combining Theorem (4.7.1) with the observations made before, we can conclude that we can either weakly optimize over _K\_ fl _K2_ or weakly separate **_K\_** and **_K2._** 

**(4.7.2) Corollary.** _There exists an oracle-polynomial time algorithm that, for any two well-bounded convex bodies_ (K,-; n, R,-, r,-), _i_ = 1,2, _given by weak separation oracles, for any vector c_ e Q", _and any rational number e > 0, either_ 

- (i) _finds a vector_ >>eQ" _such that y_ e _S(K\_ fl _K2,E) and c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ -f £ _for all xeS(K{ r\K2,-s), or_ 

(ii) _finds a vector d_ e Q<sup>n</sup> , ||d||oo = 1, and _a number_ y e Q sue/? tf?a£ 



_and_ 





###### **Polars, Blockers, Antiblockers** 

Recall that in Section 0.1 we have defined the polar, blocker and antiblocker of a set _K_ c R " as follows: 



Also recall the notions "up-monotone" and "down-monotone" in JR". 

We have seen in Section 4.4 that, if _K_ is a 0-centered convex body, then _K*_ is also a 0-centered convex body. Furthermore, the separation, optimization etc. problem for such _K_ and _K*_ are equivalent. We are going to derive similar results for the blocker and antiblocker.

<!-- page 144 -->

132 Chapter 4. Algorithms for Convex Bodies 

It is easy to see that if _(K;n,R,r)_ is a well-bounded convex body downmonotone in R+ then (abl(X);n, 1/r, _1/nR)_ is a well-bounded convex body down-monotone in R+. Furthermore, along the lines of the proof of Lemma (4.4.1) one can show that if _K_ is given by a weak violation oracle, then the weak separation problem for abl(K) can be solved in oracle-polynomial time. From this we can conclude that the separation, optimization etc. problem for _K_ and abl(K) are polynomially equivalent. 

It is clear that similar results can be worked out for the blocker of a set up-monotone in R". Of course, the machinery developed so far does not work directly, since nonempty up-monotone sets are not bounded. One could get around this difficulty by intersecting the set and its blocker with large balls. We do not go into the details here. For polyhedra the results are elaborated in Chapter 6.

<!-- page 145 -->

#### Chapter 5 

### **Diophantine Approximation and Basis Reduction** 

As mentioned in Chapter 1, combinatorial optimization problems can usually be formulated as linear programs with integrality constraints. The geometric notion reflecting the main issues in linear programming is convexity, and we have discussed the main algorithmic problems on convex sets in the previous chapters. It turns out that it is also useful to formulate integrality constraints in a geometric way. This leads us to "lattices of points". Such lattices have been studied (mostly from a nonalgorithmic point of view) in the "geometry of numbers"; their main application has been the theory of simultaneous diophantine approximation, i. e., the problem of approximating a set of real numbers by rational numbers with a common small denominator. We offer an algorithmic study of lattices and diophantine approximation. 

The main result derived here is an algorithm to approximate a set of numbers by rational numbers with a common small denominator. We have seen previously that the ellipsoid method gives only approximate solutions in various applica­ tions; often the exact solutions can be obtained by appropriate "rounding". Thus, the problem of "rounding", that is, of approximating real numbers by rational numbers with small denominator, arises naturally. It is still somewhat surprising that often a straightforward rounding is not sufficient, and quite involved tech­ niques of simultaneous diophantine approximation are needed. Applications of this sort will occur in Chapter 6. 

In the first section of this chapter we give a quick survey of the classical algorithm of expanding a number into a continued fraction. This can be used to find, for a given real number, the best rational approximation with a denominator bounded by a prescribed integer (this algorithm was referred to in Section 1.3). In Section 5.2 we consider the problem of simultaneous diophantine approximation. Existence theorems for such rationals and good estimates on their denominators are well known in number theory; the important new point here is that there exists a polynomial time algorithm to solve this problem - at least in a sense (LENSTRA, LENSTRA and LOVASZ (1982)). 

In Section 5.3 we describe the algorithm of Lenstra, Lenstra, and Lovasz. Since Minkowski, a main tool in the study of diophantine approximation problems is the geometry of numbers, the theory that investigates the intersections of point lattices with convex sets. The algorithm described here is based on finding a "reduced basis" in an appropriate lattice. 

In Section 5.4 we discuss some algorithmic problems concerning lattices. It seems that the algorithmic theory of lattices is less developed than the algorithmic

<!-- page 146 -->

134 Chapter 5. Diophantine Approximation and Basis Reduction 

theory of convex sets, even though some features are quite analogous. This section is only a first step in this direction. It will not be needed in the rest of the book. 

Let us conclude this introduction with a general remark. There are two branches of mathematics dealing with lattice points in various convex bodies: integer linear programming and the geometry of numbers. There is, however, surprisingly little connection between these two fields. It seems that the methods of either one of them have little use for the problems in the other field. We certainly cannot claim to have established a connection; but possibly Lenstra's work and the other algorithms in this book lay the first planks to build a bridge between these two flourishing branches of mathematics. 

###### **5.1 Continued Fractions** 

It may be instructional to survey first what may be considered as a 1- or 2- dimensional version of the basis reduction algorithm to be discussed later - the technique of continued fractions. The classical books on continued fractions are PERRON (1913) and KHINTCHINE (1956) but this method is treated also in many books on number theory (e. g., NIVEN and ZUCKERMAN (1980)) or approximation theory (e. g., NONWEILER (1984)). Its main algorithmic application will be the solution of the following problem. 

**(5.1.1) Best Approximation Problem.** _Given a rational number_ a _and a positive integer N, find a rational number_ a' _with denominator at most N such that_ |a — a'| _is minimum._ 

This problem can be formulated as a decision problem as follows. 

**(5.1.2) Diophantine Approximation Problem.** _Given a rational number a, a positive integer N and a positive rational number e, decide whether there exists a rational number cd with denominator at most N such that_ |a — a'| < e. 

The following classical result of DIRICHLET (1842) gives a sufficient condition for the solvability of (5.1.2). 

**(5.1.3) Theorem.** _Given a real number_ a _and_ 0 < _s <_ 1, _there exist integers p and q such that_ 1 < _q < l/e and_ |a — _p/q\ < e/q._ 

**Proof.** Consider a circle with circumference 1. Let _k_ := _[l/e\._ Starting from a point _OQ_ on the circle move clockwise distances a, 2a, ..., _ken_ on the circle to get points ao,fli,tf2, •• _->_<sup>_a_</sup> _k'_ Since we have _k_ + 1 points, two of these, say 0, and ty, i < _j \_ have distance _d <_ l/(/c4-l) (measured on the circle). This means that _jet ± d — icz_ is an integer, say _p._ Thus for _q_ := _j_ — _i_ we have _\qa-p\ = d< l/(k+_ 1) < £ and _q <k< l/e. D_

<!-- page 147 -->

**5.1 Continued Fractions 135** 

This application of the pigeon hole principle is "constructive", but it does not yield a polynomial algorithm to find _p_ and _q._ In fact, the running time is polynomial in 1/e but not in _(e),_ i. e., the pigeon hole principle gives a fully polynomial approximation scheme. Continued fractions, which we describe now, give an algorithm polynomial in the encoding length. 

Let ao50i>02> • • • > _ty_ be integers, all positive, except perhaps _a$._ An expression of the following type 



is called a (finite) **continued fractional** t is usual to abbreviate the expression (5.1.4) by (ao,fli, ..., _aj)_ or ao + ljfli + ljfl2 + • • • + lja,. Since (•) denotes the encoding length in our book we will use the second notation. Clearly, r_= ao+ljai-f U<sup>a</sup> 2+- • • + _\\aj_ is a rational number. (The notation _ao + \\a\_ + U«2 +... + Ija/ is also meaningful if _OQ G_ IR and _a\, ...9aj_ are positive real numbers. We shall use this, however, only in one proof.) Conversely, every rational number can be represented by a continued fraction. This can be constructed by the following algorithm: 

Let a = «o e Q be given. Set ao := |_<sup>a</sup> oJ and ai := l/(an —ao). Going on similarly, set for _i_ = 1,2,... 



If a, = a, we stop; otherwise, we let 



The sequence _(ao,ai,a2,...)_ defined this way is called the **continued fraction expansion** of the number a. 

It follows immediately from the definition that _at <_ a, < a, + 1 and so a,-+1 = _l/(a,- — flf) > 1. Thus _ai+{ >_ 0 for _i >_ 0. By induction, a = _OQ_ + _l}a\_ + ... + Uai_i 4- lja/. Hence, if the procedure terminates after the i-th step then a = a0 + Lffli +... + lja,-. Conversely, if, say, a = p/<? with _p_ and <? coprime, _q >_ 0, then ai,a 2,... are also rationals, and it follows trivially from the algorithm that if _an = pt/qi >_ 0 and _a{ ±_ 0 then p, + _qt > pi+\_ + g,+i > 0. So in this case the algorithm must terminate with _am_ = am for some _m_ ^_0. _ 

Let a be an arbitrary rational number and _a0_ + IJaH- • • • + _W_<sup>_a_</sup> _m_ its continued fraction expansion. The rational numbers _pk_ := _OQ_ + ljai +... + _Ijau (0 <k <m)_ are called the **convergents** of a. 

In practice, when determining the continued fraction expansion of a number a, it is convenient to compute the numerators and denominators of its convergents

<!-- page 148 -->

136 Chapter 5. Diophantine Approximation and Basis Reduction 

ft along with _ak_ and a&. In fact, we can compute, along with the a,'s, two auxiliary sequences _gk_ and _hk_ by the recurrence 



It is obvious from the definition of _hi_ that 1 = _h$ < h\ < hi <_ ... < _hm,_ and also that _hk >_ JF^, where _Fk_ is the /c-th Fibonacci number (i. e., F0 := 0, Fi := 1, _Fk_ := jpfc_! + _Fk-i,k >_ 2). So _hk_ grows exponentially. 

The following identities are easily proved by induction on _k:_ 

**(5.1.6) Lemma.** 





A consequence of Lemma (5.1.6) is that the integers _gk_ and _hk_ defined in (5.1.5) are coprime. So for a = _p/q, p_ and _q_ coprime, we have a = _pm_ for some **( l ^ n** m, which implies _p = gm_ and _q = hm._ From _q = hm > Fm_ = - ^ ( t<sup>1</sup> ^ ) V5 we can derive _m_ = O(log^r). These considerations yield: 

**(5.1.7) Theorem.** _The continued fraction expansion of a rational number can be found in polynomial time. O_ 

Next we discuss how well the convergents ft of a rational number a ap­ proximate a. First we show that they are alternately smaller and larger than 

**(5.1.8) Lemma.** _Let_ 0 < _k < m. Then_ ft < a _ifk is even and_ ft > a _ifk is odd._ **Proof.** Consider _f(x)_ := ao + _\\a\_ -f ... -f- l/a^-i + ljx. Then / is a monotone function of _x_ for _x >_ 0 (increasing if _k_ is even and decreasing if _k_ is odd). By definition, _f(ak)_ = ft and _f((Xk)_ = a. Since 0 < a^ < a^, the assertion follows. □ 

We are now able to show how continued fractions can be used to find _p_ and _q_ in Dirichlet's theorem (5.1.3). Let _k_ be the largest index such that _hk <_ 1/e. From Lemmas (5.1.6) and (5.1.8) we get: 



We need a little more work to find a best aproximation. This algorithm is due to KHINTCHINE (1956).

<!-- page 149 -->

**5.1 Continued Fractions 137** 

**(5.1.9) Theorem.** _The Best Approximation Problem_ (5.1.1) _is solvable in time polynomial in (N) and_ (a), 

**Proof.** Let us compute the continued fraction expansion a0 + l M +• • • + _ll_<sup>_a_</sup> _m_ of a. Consider the largest subscript _i_ with _ht <N._ Since _ht >_ F„ we have _i_ = O(logiV). Next, let _j = [{N -_ fc,-_i)/h,J; so 



Clearly,; < _aM,_ as /E,-_I + a,-+ife,- = _hi+i > N._ We claim that 



is the solution of the Best Approximation Problem (5.1.1). 

Suppose _i_ is even. Then by Lemma (5.1.8) _r{ <_ a and, moreover, it follows from the definition that _ai+\_ is the biggest integer _t_ such that (fg, + g,_i)/(r/ii + _hi-i) >_ a. Since; < _ai+[_ we have a < r2, thus 



(Note that in case _i_ is odd we similarly have r2 _<_ a < _r\)_ Let p/g be any rational number with _r\ < p/q <_ r2. Then 



and similarly 



Hence 



On the other hand, we have by Lemma (5.1.6), 

From (5.1.11), (5.1.12) and (5.1.10) we obtain that 



The result follows similarly for _i_ odd. So indeed any rational number closer to a than _rx_ and r2 has denominator larger than _N. O_

<!-- page 150 -->

**138 Chapter 5. Diophantine Approximation and Basis Reduction** 

###### **5.2 Simultaneous Diophantine Approximation: Formulation of the Problems** 

In some applications, we shall have to approximate certain numbers ai, ..., a„ by rationals with a common denominator _q._ Note that this is trivial if we allow an error of _l/(2q)_ in each approximation; but one can do better if only an upper bound on _q_ is prescribed. 

The following classical theorem of DIRICHLET (1842) guarantees that the simultaneous approximation problem has a solution in which _q,_ and hence _Pu_ • • •, _Pn,_ are not too large. 

**(5.2.1) Theorem.** _Given any real numbers_ ai, ..., a„ _and_ 0 < _e <_ 1, _there exist integers_ pi, _..., p„,q such that_ |a, — _pt/q\ < s/q fori_ = 1, ..., _n and_ 1 < _q < e~_<sup>_n_</sup> _._ 

**Proof.** Let a := (ai, ..., a„)<sup>r</sup> and _m_ := _[e~_<sup>_n_</sup> _\._ Consider the set _S_ of all points in R<sup>n</sup> of the form 

_kd_ + z, _z e TL_<sup>_n_</sup> _,_ 0 < _k < m._ 

Draw about each point _v e S_ the open cube 



If these cubes were disjoint then the density of their union would be _(m-\-\)z~_<sup>_n_</sup> _>_ 1, which is impossible. So there are two such cubes which intersect, i. e., there are two different points in S, say fcia+zi and /c2<x-f z2, such that ||fcia-f-zi — _k2OL—_ z2||oo < s. As £ < 1, we have _k\ ± k2,_ say _k\ < k2._ Then _q := k2 — k\_ and _p_ := _z\ — z2_ = (Pi, • • •, Pn)<sup>7</sup> satisfy the requirements of the theorem. D 

Unfortunately, no polynomial time algorithm is known to find such _p\,_ ..., _pn_ and _q_ with denominator _q < s~_<sup>_n_</sup> (even though we know by Dirichlet's theorem that such solutions do exist). In the next section we shall describe an algorithm which does find a simultaneous approximation in polynomial time, but the upper bound on the denominator is 2"<sup>(n+1)/4</sup> e~". 

Similarly as in the case of _n_ = 1, we can ask for the best possible approxima­ tion of several given numbers by rationals with a common small denominator. Formulated as a decision problem, we can state this as follows. 

**(5.2.2) Simultaneous Diophantine Approximation Problem.** _Given rationals <x\,_ ..., a„, e > 0, _and an integer N >_ 0, _decide if there exist integers_ pi, ..., _pn and an integer q >_ 0 _such that q < N and_ |ga, — p,| < e _for i_ = 1, ...,«. 

This problem is c/T^-complete (LAGARIAS (1982)). However, a weaker problem will be solved in the next section. (Note that Dirichlet's theorem says that the answer to this problem is "yes" if _N > e~_<sup>_n_</sup> _)._ 

_A_ closely related number theoretical problem is the following.

<!-- page 151 -->

**5.3 Basis Reduction in Lattices 139** 

**(5.2.3) Small Linear Form Problem.** _Given rationals OLU ...,<*n,_ £ > 0, _and an integer N >_ 0, _find integers pu ..., pn, not all_ 0, _such that_ |p,-| _< N for_ i = l , ..., _n and \OL\P\_ +... + a„/?„ | < e. 

(It would be easy to formulate a common generalization of problems (5.2.2) and (5.2.3) by asking for several linear forms to be simultaneously small, but we postpone this to the next section, where point lattices provide a convenient framework for these algorithmic problems.) 

Again we may want to find _pu_ ..., _pn_ here that are not too large. DIRICHLET (1842) proved the following analogue of Theorem (5.2.1): 

**(5.2.4) Theorem.** _Given any real numbers_ ai, . ..,a„, _and_ 0 < _s <_ 1, _there exist integers po,P\,_ ..., _pn, not all_ 0, _such that \pt\ < e~_<sup>_{/n_</sup> _for i_ = 1, ..., n _and_ |po + aipi + ... + _ocnpn\ <s._ D 

However, problem (5.2.3) is >^-complete (even if we restrict (5.2.3) to _N_ = 1, 8 = 1 / 2 and a, integer, as the so-called subset sum problem can be reduced to this - see Section 7.6). But in the next section we formulate an algorithm which solves a somewhat weaker problem which is, however, still sufficient for most number-theoretic applications. (Again, note that by Theorem (5.2.4) the answer to (5.2.3) is always yes if _N_ is large enough.) 

Let us conclude with the remark that in problems (5.2.2) and (5.2.3) we could replace the hypothesis that ai, ..., an are rational by the hypothesis that (ai, ..., _ocn)_<sup>_T_</sup> is a polynomially computable vector. This observation brings these problems closer to the number-theoretic applications (where the a, are algebraic numbers or numbers like _e, n,_ etc.), but it does not add to the algorithmic aspects. Namely, if ai, ..., an are irrational then we compute a rational approx­ imation first (not necessarily with the same denominator), and then compute a simultaneous approximation or small linear form of this approximation. 

###### **5.3 Basis Reduction in Lattices** 

A **lattice** in **R"** is any set of the form 



where {fci, ..., _bn}_ is a basis of R". We say that _{bu_ • • •, _K}_ is a **basis of** _L._ 

In this book we do not go into the detailed study of lattices; we shall only address the problem of finding a "decent" basis in this section, and discuss a few other elementary problems in the next. For more information on lattice geometry, consult CASSELS (1959) or LEKKERKERKER (1969). 

Clearly, a lattice _L_ may have several bases. If {fri, ..., _bn)_ is a basis of _L_ and if _A =_ (^y)",=1 is any integral matrix with determinant ±1 then _{b\,_ ..., _b'n}_

<!-- page 152 -->

**140 Chapter 5. Diophantine Approximation and Basis Reduction** 

defined by 



is another basis of _L._ It is well known that all bases of the lattice (5.3.1) arise by such a transformation. Hence | det(&i,..., _bn)\_ is independent of the choice of the basis _{b\,_ ..., _bn}_ for the lattice _L._ We set 

detL:=|det(6i,...,M. 

Geometrically speaking, det _L_ is the (common) volume of each parallelepiped that has its vertices in _L_ but no other point in common with _L._ 

Of the many possible bases of a lattice, one would like to select one that is in some sense nice or simple, or "reduced", which is the term used in this area. There are many different notions of "reduced" bases in the literature. One of them consists of requiring that all of its vectors be short in the following sense. 

**(5.3.3) Minimum Basis Problem.** _Given linearly independent vectors_ ai,..., a„ e Q", _find a basis {bu_ ... _, b„} of the lattice_ L(ai,..., _an) such that \\b\_ || •... ■ _\\bn_ || _is minimal_ 

This problem is J^-hard (LOVASZ, unpublished). 

One may ask why do we consider the product, and not, say, the sum of the norms of basis vectors. An explanation is that the product is closely related to the determinant of the lattice. In fact, it follows from Hadamard's inequality (0.1.27) that for any basis _b\,...9bn,_ 



On the other hand, HERMITE (1850) proved the following. 

**(5.3.4) Theorem.** _Every lattice L in_ R" _has a basis {b\, ...,bn} such that_ 



_where cn is a constant that depends only on n._ □ 

The best known value of cn, for large enough n, is about 1.43(0.97n)<sup>n</sup> rc<sup>1/4</sup> . 

One might try to find short linearly independent vectors one after one. This leads to the **theory of successive minima,** developed by Minkowski. We do not want to go into the details of this, but we formulate the first problem suggested by this approach: 

**(5.3.5) Shortest Lattice Vector Problem.** _Given linearly independent vectors a\,..., an€_ Q<sup>n</sup> , _find a nonzero vector v_ e L(ai,..., _an) with \\v\\ minimal._ 

The following classical theorem of Minkowski gives essential information about the shortest vector in different norms.

<!-- page 153 -->

**5.3 Basis Reduction in Lattices 141** 

**(5.3.6) Minkowski's Theorem.** _IfK^lRJ_<sup>_1_</sup> _is a convex body centrally symmetric with respect to the origin, and_ L g R " _is a lattice such that_ 



_then K contains a lattice point different from the origin._ □ 

In other words, the shortest nonzero lattice vector in any vector norm _N_ is not larger than 2(detL/vol(5))<sup>1/n</sup> , where S = { x e R " | _N(x) <_ 1} is the "unit ball" of the norm _N._ 

**(5.3.7) Exercise.** _Derive Dirichlet's theorems_ (5.2.1) _and_ (5.2.4) _from Minkowski's theorem._ □ 

Applying Minkowski's theorem to the Euclidean norm we obtain: 

**(5.3.8) Corollary.** _In every lattice L in_ 1R", _there exists a vector v =fi_ 0 _such that_ 



_where c is a constant._ □ 

The best value of _c_ known is about 0.3196, for large enough _n._ 

It is not known whether the Shortest Lattice Vector Problem (5.3.5) is _N0>-_ hard or not; quite probably it is. It is known to be J^-hard if the Euclidean norm is replaced by the maximum norm (VAN EMDE BOAS (1981)). 

There is a related, but essentially different problem: 

**(5.3.9) Nearest Lattice Vector Problem.** _Given n linearly independent vectors a\9.._ ., _an_ e Q<sup>w</sup> , _and a further vector b_ e Q", _find a vector v_ e L(«i,..., _an) with \\b — v\\ minimal._ 

This problem is known to be J^-hard for any norm (VAN EMDE BOAS (1981)). Unfortunately, none of the known proofs of the above mentioned results (5.3.4), (5.3.6), (5.3.8) is constructive in the sense of a polynomial time algorithm. We shall develop an algorithm which will construct short vectors in polynomial time - but the bounds we obtain will be worse. It is an outstanding open problem to find a polynomial time algorithm to construct a basis with the property in Theorem (5.3.4) and a vector _v_ with the property in Corollary (5.3.8), with the best possible values of _cn_ and _c._ However, if we allow larger values (depending on _n)_ instead of _cn_ and _cy/ii,_ then these problems are polynomially solvable. This result, due to A. K. Lenstra, H. W. Lenstra, Jr., and L. Lovasz is the main topic of this section. 

We shall define a rather technical notion of "reducedness" and then show that a reduced basis in this sense, on the one hand, is polynomially constructive and at the same time, satisfies Theorem (5.3.4) (with a somewhat poor _cn)._

<!-- page 154 -->

###### **142 Chapter 5. Diophantine Approximation and Basis Reduction** 

Recall from Section 1.4 that the Gram-Schmidt orthogonalization (fc*, ..., _b*n)_ of an ordered basis _(b\,_ ..., _bn)_ of R" satisfies 



and that in this formula _fijj_ = 1. A connection between the Gram-Schmidt orthogonalization and our problems is shown by the following lemma. 

**(5.3.11) Lemma.** _Let L be a lattice in_ R<sup>rt</sup> , _(b\9 ..., bn) an ordered basis of L, and (b], ...,b*n) the Gram-Schmidt orthogonalization of {b\y ..., bn). Then for any non-zero vector b in L,_ 



**Proof.** By definition, 



where _kt e TL._ Let _k_ be the last subscript with _fa_ ^ 0. Substituting for 6, by (5.3.10) we obtain 



where _k*k_ = _fa_ is a nonzero integer. Thus 



The key of our algorithmic approach is the following technical definition. Let _L_ be a lattice, _(b\9_ ..., _bn)_ an ordered basis of L, and _(b\, ...,b*n)_ its GramSchmidt orthogonalization; let the number /iy be defined by (5.3.10). We say that the basis _(b\,_ ..., _bn)_ is **reduced,** if the following two conditions hold: 

(5.3.12) 





The first of these conditions is rather natural - it means that the basis is reasonably "almost orthogonal". The mysterious looking second condition can be illuminated as follows. Since the Gram-Schmidt orthogonalization depends on the order of the basis elements, its vectors change if _bj_ and _bj+\_ are interchanged; in fact _b*_ and _b*+l_ will change. Now the new _b*_ is the vector _b*+l + fij+\jbj,_ so (5.3.12) (ii) says that by interchanging _bj_ and fy+i, the length of _b*_ does not drop too much. The choice of 3/4 as the allowed factor of decrease is arbitrary: any number between 1/4 and 1 would do just as well. The most natural choice (giving the best values in Theorem (5.3.13) below) would be 1 instead of 3/4; but we could not guarantee the polynomiality of the resulting algorithm.

<!-- page 155 -->

**5.3 Basis Reduction in Lattices 143** 

- **(5.3.13) Theorem.** _Let L be a lattice in_ R" _and (bu -,bn) a reduced basis of L. Then the following are true:_ 

(a) Hbtll <2^-<sup>1)/4</sup> A/detL ; 

(b) ||fr!|| ^"-^minfll&ll _:beL,b=/=0} ;_ 

**(c) HM-...-IIM <2®/**<sup>**2**</sup> **detL.** 

**Proof.** By property (ii) of (5.3.12) in the definition of a reduced basis, we have 



By property (i), we have |/?+1 . < 1/4, and thus 



Hence it follows by induction that 



In particular, 



Multiplying this inequality for _i=_ 1, ...,«, we obtain 



But the left hand side is just (detL)<sup>2</sup> , from which (a) follows. To prove (b), notice that (5.3.14) implies 



and since by Lemma (5.3.11) the left hand side is a lower bound on any ||fr|| _(beL,b=£0),_ (b) follows. 

Finally, using property (5.3.12) (i) of reduced bases, 

So by (5.3.14), 





Multiplying this for; = 1,2, ..., w, we obtain 



from where (c) follows.

<!-- page 156 -->

**144 Chapter 5. Diophantine Approximation and Basis Reduction** 

**(5.3.16) Theorem.** _There is a polynomial time algorithm that, for any given linearly independent vectors a\, ...,an in_ Q<sup>n</sup> , _finds a reduced basis of the lattice_ **L(aj, ...,a„).** 

Let us remark that, in contrast to the ellipsoid method, the algorithm given below is reasonably efficient in practice. 

**Proof.** Without loss of generality, assume that _a\,_ ..., _an_ are integral. We shall transform the given basis until both conditions in the definition of reduced bases are satisfied. So start with an ordered basis _(b\, ...,bn)_ := _(a\9_ ...,a„). Let _(b],_ ..., _b*n)_ be the Gram-Schmidt orthogonalization of this basis, and let the coefficients /*,-,■ be defined by (5.3.10). 

**Step (I):** _For j =_ 1,2, ..., _n, and, given j , for i =_ 1,2, ..., _j_ — 1, _replace bj by bj_ — _\iiji\bi, where_ f^-J _is the integer nearest to_ ^,-. 

It is clear that this procedure does not change the Gram-Schmidt orthogo­ nalization (&*, ..., _b*n)_ of the basis. Hence, after executing step (I) for a certain y, the new ///, will satisfy |/jy,-| _<_ 1/2 for all _i_ = 1, ... _,j_ — 1, and executing the step for higher _j_ will not spoil this property. If all pairs (/, _i)_ are treated, (i) of (5.3.12) is achieved and we go to Step (II). 

**Step (II):** _If there is a subscript j violating (ii) of_ (5.3.12) _then interchange bj and bj+i and return to Step (I)._ 

To analyse this step, let _(c\,_ ..., c*) be the Gram-Schmidt orthogonalization of the resulting basis. As remarked before, _c* = b*_ unless _i=j_ or _j_ -I-1. Further, _c* = bj+l_ + _fij+\jbj_ and the fact that (ii) fails for _j_ means just that 



The formula for _c*+{_ is somewhat more complicated and we do not need it explicitly. But from 

**iic;n 2-...-iic;ii 2 = ii^ii 2-...-iib;ii 2 = (detL)2 2^ 2^> < it follows that iic;n2. iic;+1n2 = n&;n2 • n*;+1n2. so iic;n +1)|k; +1ii** |||b*||<sup>2(</sup> "~<sup>;+1)</sup> ||Z)*+1||<sup>2(n_y</sup> \ To estimate how many steps have to be carried out before a reduced basis is obtained (if at all), let us study the quantity 



By the remarks above, Step (I) does not change the value of _D,_ while Step (II) decreases it by a factor < 3/4. We get by elementary linear algebra that 



and hence

<!-- page 157 -->

5.3 Basis Reduction in Lattices 145 

Since the vectors _b\, ...,bn_ clearly remain integral during the procedure, _D_ is an integer and hence _D >_ 1. 

At the beginning, we have 



So the number of times Step (II) has to be carried out is at most 

which is polynomial in the encoding length of the input. Between two executions of Steps (II) there is only one execution of Step (I), with _0{n_<sup>_3_</sup> _)_ arithmetic operations, so we obtain that the total number of arithmetic operations in this algorithm is polynomial. 

We shall have to show that the numerators and denominators of the numbers occuring do not grow too large, i. e., their encoding lengths remain polynomial. First, it follows by (5.3.17) and by the definition of _b*_ that _Db*_ is an integral vector. In Step (II), 



since _c* = b*_ if _i_ ^ _j,j_ + 1, ||cj|| < ||b*|| by the condition on this step and ||c*+1|| < ||b*|| since c*+1 is the "component" of _b*_ perpendicular to _c*._ Hence in any step, 



So every entry of _b*_ is a rational number whose denominator is a divisor of _D_ and whose numerator is at most _A0D._ Thus the vectors _b*_ remain "decent". 

We still need to estimate the vectors _bj._ These are integral. After one execution of Step (I) is finished, we have 



Step (II) does not change the vectors _bj_ (only permutes them). Finally, if during Step (I) _bj_ is replaced by _bj - \Hji]bj,_ then we have 

**_\\fiji\\<2\fiji\^2D\\bj\\,_**

<!-- page 158 -->

**146 Chapter 5. Diophantine Approximation and Basis Reduction** 

and so 

ll^-r^-JM < HM + M HMI ^ _WbjW+iDWbtW \\bj\\._ 

Now by the time we are changing fy, the vector _bi_ is "settled" (i. e., it will not be changed until the end of this step (I)), so we already have ||fe,|| < _y/nA0_ from (5.3.18). Hence 



and since _bj_ is changed at most _j — \<n_ times, it follows that _\\bj_ || never exceeds 



This proves that no entry of any b, ever exceeds this bound, and so the number of its digits remains polynomial. 

This completes the proof of Theorem (5.3.16). □ 

If we replace the "technical factor" 3/4 in the definition of reduced basis (5.3.12) (ii) by a number close to 1, we could improve the exponential factors 2(»-i)/4 e t c m Theorem (5.3.13) to (4/3-h s)<sup>(w</sup> ~<sup>1)/4</sup> etc. Moreover, a reduced basis could still be found in time polynomial in _(a\)_ + ... + _(an)_ + 1/e. So this is still polynomial for every fixed _e._ A more substantial improvement was found by SCHNORR (1985). He showed, using a technically quite a bit more involved refinement of the above method, that the exponential factors 2<sup>(n</sup> ~<sup>1)/4</sup> etc. can be replaced by (1 +fi)<sup>(n</sup> ~<sup>l)/4</sup> for every fixed 6 > 0. 

We give some applications of Theorems (5.3.13) and (5.3.16) to diophantine approximation problems. 

**(5.3.19) Theorem.** _There exists a polynomial time algorithm that, given rational numbers OL\, ..., a„, and_ 0 < e < 1, _computes integers p\, ...,pn, and an integer q such that_ 



_and_ 



In view of Dirichlet's theorem (5.2.1), this result is quite unsatisfactory because of the large factor 2<sup>n(w+1)/4</sup> in the upper bound for _q._ Note, however, that for _n_ fixed and _e ->_ 0 the order of magnitude of _q_ is best possible - see SCHMIDT (1980). Also, this result will suffice for the applications in this book. 

Proof of (5.3.19). Let _et =_ (0, ..., 0,1,0, ..., 0)<sup>r</sup> e R<sup>rt+1</sup> (i = 1, ..., _n)_ and _a =_ (ai, ..., a„,2-<sup>n(w+1)/</sup> V+<sup>1</sup> )<sup>7</sup> \ Let _L_ s R<sup>n+1</sup> be the lattice generated by _{eu_ ..., _en,a)._ Then trivially 



By Theorem (5.3.16), we can find a reduced basis in _L_ in polynomial time, and by Theorem (5.3.13) (a), the first vector £?i of this basis satisfies

<!-- page 159 -->

**5.3 Basis Reduction in Lattices 147** 

Let us write _bi = p\e{_ 4- ... + _pnen - qa_ with _pu_ ..., p„, _q e TL._ Since _e <_ 1, _q_ is nonzero, so we may assume that _q >_ 0. Then the i-th coordinate of _b\_ is _p{ — qcLi_ for _i =_ 1, ..., n and is _2-_<sup>_n_</sup> _^_<sup>_n+_</sup> _^_<sup>_4_</sup> _e_<sup>_n+1_</sup> _q_ for i: = _n_ + 1. Thus we have from (5.3.20) 



and 



**D** 

It may be worthwhile to specialize property (5.3.13) (b) of reduced bases as well : 

**(5.3.21) Theorem.** _There exists a polynomial time algorithm that, for any given rational numbers OL\,_ ..., a„, e > 0, _and any given integer N >_ 0, _either_ 

- (a) _asserts that the Simultaneous Diophantine Approximation Problem_ (5.2.2) _has no solution for the given input, or_ 

- (b) _finds integers p\9_ ..., _pn and an integer q such that_ 



**Proof.** Let _e\, ...,ene_ **R**<sup>**n+1**</sup> be as in the proof of Theorem (5.3.19), and let _a :=_ (a, ..., a„, _e/N)_<sup>_T_</sup> _._ Let _L_ be the lattice generated by _{e\,_ ..., _e„9 a}._ If _p\,_ ..., _p'n, q'_ is a solution of the simultaneous diophantine approximation problem, then _p\e\_ + ... + _p_<sup>_r_</sup> _n_<sup>_e_</sup> _n_<sup>_— q'a_is a nonzero vector in</sup><sup>_L_of length less than</sup><sup>_e,\Jn+_1.</sup> So with the basis reduction algorithm we can find in _L_ a vector _b\_ ^ 0 with **|** &i || < 2<sup>n/2</sup> ev/H+ 1. Write _b\ = pie{_ + ... + _pnen - qa_ with _pu ...,pn,qe Z._ If _q_ ^ 0, then _pu_ ..., p„,g is a valid output for (b). If _q =_ 0, then we must have _2_<sup>_n/2_</sup> _e\/n_ + 1 > 1 and so g = 1 and _pt =_ [a/J, i = 1, ..., n is a valid output for **(b). □** 

In a similar way we obtain the following results. 

**(5.3.22) Theorem.** _There exists a polynomial time algorithm that, for any given rational numbers_ aj, ..., a„, _and_ 0 < _s <_ 1, _computes integers p\, ..., pn, not all_ 0, sue/? tf?ar |«ipi +... + anpn| < e and _\Pi\ <_ 2<"+<sup>1</sup> >/V<sup>1/n</sup> . D 

**(5.3.23) Theorem.** _There exists a polynomial time algorithm that, for any given rational numbers_ ai, ..., a„, e > 0, ant/ a/37 given _integer N >_ 0, e/YAer 

- (a) assert f/?af £/?e S/77a// linear FO/TU _Problem_ (5.2.3) Aas /20 _solution for the given input, or_ 

- (b) _finds integers pu_ • • •, _Pn, not all 0, such that_ 

**|£a«Pf| <2**<sup>**n/**</sup> **W^TT, |pj| <2"**<sup>**/2**</sup> **JVV^TT(f = 1, ...,n).** 

**□**

<!-- page 160 -->

148 Chapter 5. Diophantine Approximation and Basis Reduction 

It is easy to modify the basis reduction algorithm described above, replacing the Euclidean norm || • || by any other ellipsoidal norm _\\X\\A = Vx_<sup>_T_</sup> _A~_<sup>_l_</sup> _x_ defined by a positive definite matrix _A._ But in fact the algorithm can be extended to an arbitrary norm with the help of the results in Section 4.6. 

**(5.3.24) Theorem.** _There exists an oracle-polynomial time algorithm that, for any given set of n linearly independent vectors {au_ ..., _an)_ ^ Q" _and for any given norm N on_ R" _(specified as usual by a weak norm oracle and two rational numbers r,R >_ 0 _such that r\\x\\ < N(x) < R\\x\\ for all x e_ R"j, _finds a basis b\, ...,bn of the lattice L = L(a\, ...,an) with the following properties:_ 

(a) _N(bx) < 2_<sup>_{n_</sup> _~_<sup>_l)/4_</sup> _C_<sup>_l_</sup> _N/n(n_ + l)\/detl, 

(b) _N(b{) <_ 2<sup>(n</sup> "<sup>1)/2</sup> ■ (n + 1) • min{N(fe) | _b e L,b +_ 0}, (c) _N(b{)'...-N(bn) <_ (n-f ir2<sup>n</sup> ^-^<sup>4</sup> C N detL. 

(Here C# is the ratio of the volumes of the unit balls with respect to the Euclidean norm and the norm _N.)_ 

**Proof.** By Corollary (4.6.9) we can construct a linear transformation * in oraclepolynomial time such that 

||Ox|| _<N(x)<(n+_ l)||*x||. 

Applying Theorems (5.3.13) and (5.3.16) to the lattice _L!_ = _Q>L_ we obtain, in oracle-polynomial time, a basis _{b\,_ ..., _b'n)_ of <DL such that 

(a') ||6; || < 2<"-<sup>1</sup> >/<sup>4</sup> ^detZ<sup>7</sup> _=_ 2<<sup>w</sup> -^Vl<sup>det<</sup> &l * v^eFZ, (b') 11^ || < 2^~<sup>1</sup> ^<sup>2</sup> min{||fe'|| | _V e L\ V ±_ 0}, 

(C) ||fe<sup>,</sup> 1<sup>||-...-||fe;i|<2G)/2|detO|-detL.</sup> 

Write _bi_ := 0<sup>_1</sup> fe-. Then {fei, ...,fe„} is a basis of _L_ and has the following properties: 

(a") _N(bi) < (n_ + 1)11*6! || = (n 4-1)^, || < 2<<sup>n</sup> ~<sup>1</sup> >/<sup>4</sup> (n + _l)^/ifet¥\_ • _</fetL,_ (b") _N(b{)<(n+l)\\b[\\_ <2^-<sup>1</sup> )<sup>/2</sup> («-fl)min{||fe<sup>,</sup> || |fe'eL',fe'^0} _< 2_<sup>_{n_</sup> _~_<sup>_1)/2_</sup> _(n_ + 1) min{N(fe) | _b_ e _L9b +_ 0}, (O iv(feo-...-iv(fen)<(n + iriife;ii...iife;ii <(n+l)"2(2)/<sup>2</sup> |det<D|detL. To conclude, we only have to estimate det _<b._ From the definition of * we know that the unit ball _K_ of _N_ satisfies _Q>(K)_ c 5(0,1) and hence |det0>| < _CN._ This proves the theorem. D 

The fact that a vector _b\_ with property (5.3.24) (a) can be found may be viewed as a polynomially constructive form of Minkowski's theorem (5.3.6):

<!-- page 161 -->

**5.3 Basis Reduction in Lattices 149** 

**(5.3.25) Corollary.** _There exists an oracle-polynomial time algorithm that, for any lattice L, specified by n linearly independent vectors_ c*i, ..., _an_ e Q", _and for any well-bounded convex body (K_ ; _n, R, r), specified by a weak membership oracle, such that K is centrally symmetric with respect to_ 0 _and_ 



_finds a non-zero lattice point in K._ 

Proof. Consider _K_ as the unit ball of a vector norm _N._ The lattice vector _b\_ found in Theorem (5.3.24) satisfies _N(bx) <_ 1 by (5.3.24) (a). □ 

Basis reduction, in particular in the form of the diophantine approximation procedure, has other applications in number theory. For instance, it can be used to obtain the factorization of a polynomial / _e_ Q[x] into irreducible factors (LENSTRA, LENSTRA and LOVASZ (1982)). ODLYZKO and TE RIELE (1985) used the basis reduction algorithm to disprove a long-standing conjecture in number theory, the so-called Mertens conjecture. Their approach involved basis reduction in a 70-dimensional space. The basis reduction algorithm was also successfully used for breaking certain encryption schemes in cryptology - cf. Section 7.6. The next section contains further applications of this algorithm, mostly in conjunction with the ellipsoid method. 

The basis reduction algorithm described above can also be used to find an "approximately nearest" lattice point (cf. problem (5.3.9)). The following result is due to BABAI (1986): 

**(5.3.26) Theorem.** _There exists a polynomial time algorithm that, for any n given linearly independent vectors a{, ..., an e_ Q" _and for any given further vector b e_ Q", _finds_ w _e_ L(ai, _..., an) such that_ 



Proof. We start with finding a reduced basis _(b\, ...,bn)_ in _L(a\,_ ...,#„), by Theorem (5.3.16). Let _(b\, ...,b*n)_ be the Gram-Schmidt orthogonalization of _(b\9_ ..., _bn)._ Next we find a lattice vector w e _L(a\, ...,an)_ such that we have 



This can be achieved by working "down" on the indices _n,n—_ 1,... : First, we write 



Then we subtract [^-1^<sup>t o</sup> S<sup>et a</sup> representation

<!-- page 162 -->

###### **150 Chapter 5. Diophantine Approximation and Basis Reduction** 

where _\X^\_ < 1/2. Next we subtract r^i-JV-i etc. (The procedure is essentially the same as Step (I) of the proof of Theorem (5.3.16).) 

Now we claim that if w satisfies (5.3.27) then it is an "approximately nearest" lattice vector in the sense formulated in the theorem. For, let _v_ be any other lattice vector and write 



Let _k_ be the largest index such that _nu. ^ h-_ Then 



and hence it follows that Afc _— \ik_ is a nonzero integer, in particular _\X^_ — /x*| > 1 and hence |/i^| > 1/2. So 



and so 





##### ***5.4 More on Lattice Algorithms** 

It appears that the algorithmic theory of lattices in Q" is less developed and understood than the algorithmic theory of convex bodies. We discuss a few questions that can be answered by the methods developed above. The questions are lattice analogues of the oracle results for convex sets in Chapter 4. Let _L_ be a lattice in R". Its **dual lattice** _V_ is defined as follows: 



It is easy to see that _L*_ is a lattice. Furthermore, if _(b\9_ ..., _bn)_ is any basis of _L_ then the vectors _c\,_ ..., _cn_ defined by

<!-- page 163 -->

**5.4 More on Lattice Algorithms 151** 

form a basis of _V._ We shall call _(cu_ ..., _cn)_ the **dual basis** of _(bu_ ..., _bn)._ It follows that _V* = L_ and det _L •_ det _V =_ 1. 

A lattice may be viewed as "nicely described" if a basis of it is known. Often, however, we have other descriptions. A general form of a definition of a lattice _L_ is an oracle which checks, for any _b e_ Q", whether or not _b e L,_ and if not, gives a vector _c_ e Q" such that _c e V_ and _b_<sup>_1_</sup> _c$TL._ Such an oracle will be called a **separation oracle** for _L._ 

One may also want to define an analogue of a violation oracle for lattices; this is, however, just a separation oracle for the dual lattice. 

Similarly as in the case of convex bodies, we need a technical hypothesis about the lattices we consider. A **well-described lattice** is a triple _(L;n, T)_ where _L_ is a lattice in Q", and _T_ e N is an upper bound for all denominators of entries of vectors in _L_ and _V._ If L is given by _n_ linearly independent vectors, then an integer _T_ can be easily computed in polynomial time such that _(L;n, T)_ is a well-described lattice. But if the lattice is given by a separation oracle, then it is necessary to make some assumption on its arithmetical nature. The **encoding length of** _{L;n,_ **_T)_ is** _n_ **+** **_(T)._** 

**(5.4.3) Theorem.** _A basis of a well-described lattice_ (L;n, _T) given by a separa­ tion oracle can be found in oracle-polynomial time._ 

**Proof.** We use the following notation. Let _a\,_ ..., a* e R<sup>n</sup> . Then we set 



Geometrically, _A(a\,_ ..., _ak)_ is the /c-dimensional Lebesque measure of the par­ allelepiped spanned by _a\,_ ..., _ak._ Note that in the case when _k_ = n, we have 



In the algorithm that follows, many of the complications arise from the fact that we have to control the encoding lengths of the numbers that occur. A similar situation comes up in the related algorithm of KANNAN and BACHEM (1979). 

We shall maintain a list C = _{c\, ._ .., _ck)_ of linearly independent vectors in _V._ At each "step" we either increase _\C\_ or keep _\C\_ invariant but decrease A(ci, ..., _ck)._ There is some difference between the cases _k < n_ and _k_ = _n,_ and accordingly, we distinguish two phases. 

**Phase** 1. _k < n._ Compute a vector _b = (flu_ ..., _pn)_<sup>_T_</sup> **e** Q" such that _b_<sup>_T_</sup> _cx_ = ... = _b_<sup>_T_</sup> _ck =_ 0 but _b ±_ 0. We may assume without loss of generality that the largest denominator M of the entries _f}u_ ..., _f$n_ satisfies _T < M < 2T_ (find first an integral vector _b_ with the desired properties and then divide by an appropriate power of 2). 

Let _Q_ be a common denominator of the entries of ci, ..., _ck,_ and define _5t_ := _Pi ~ QlPi/QL_ and _d_ := _(Su_ ..., _Sn)_<sup>_r_</sup> _._ Then we have

<!-- page 164 -->

**152 Chapter 5. Diophantine Approximation and Basis Reduction** 

denoting _c} —: (cy,_ ..., _cnj)_<sup>_T_</sup> _._ Furthermore, since the largest denominator in _d_ (which is the same as the largest denominator in fc) is larger than _T,_ we have that _d 4 L._ So if we call the separation oracle with input d, it gives us a vector **_c e V_ such that** **_d_**<sup>**_T_**</sup> **_c 4 TL._** 

We now check whether _c_ is linearly independent from _c\,_ ..., _c^._ 

**Case** 1. The vector _c_ is linearly independent from _c\,_ ...,c/c. Then we add **_Ck+\_** := _c_ to the list _C._ This step is called an **extension step.** 

**Case 2.** The vector _c_ is linearly dependent from _c\,_ ..., c^. Then we can write 



Consider 



Then _d_ **_e_** _L*_ and furthermore, 



and so _d_<sup>_T_</sup> _c_<sup>_f_</sup> _4_ Z. Hence it follows that for at least one _i_ (1 < _i < k),_ A, — |"AJ ^ 0. Consider the largest such _i._ Then _c\9_ ..., Ci_i,c',c,-+i, ...,Cfc are linearly independent and for all i < j < fc 



Now replace c, by c'. This step is called an **exchange step.** 

Thus in the case _k <_ n, we could either extend _C_ to a system of /c + 1 linearly independent vectors in _V_ or else exchange a vector so that A(ci, ..., c&) decreases by a factor < 1/2. 

**Phase 2.** Suppose that /c = _n._ Then consider the vectors 6, defined by frfc, = <5y (i. e., the basis of Q<sup>w</sup> dual to _{cu_ •. •, c„}). Check whether fc, **e** L for r = 1, ...,«. 

**Case 1.** Suppose that fc, **e** L for _i_ = 1, ..., _n._ Then _b\,_ • • •, _bn_ is a basis of L. To show this, let _a e L_ and write 



Then a, = a<sup>r</sup> c, 6 Z and so indeed every vector of _L_ is an integer linear combination of fci, ..., fc„. So in this case we stop.

<!-- page 165 -->

5.4 More on Lattice Algorithms 153 

**Case** 2. Suppose that _bx 4 L_ for some _i._ Then the separation oracle gives a vector _c e V_ such that _bjc 4_ ^- From here, we go on like in phase 1 and obtain a new list _C_ such that A(<?i, ..., _cn)_ decreases by a factor < 1/2. We call this operation a **phase 2 exchange step.** 

This completes the description of the algorithm. 

We have to prove that it terminates in a polynomial number of steps and also that the encoding lengths of the numbers occurring are bounded by a polynomial in _n_ and _(T)._ The proofs of these two facts are somewhat intertwined. 

We know by the General Assumption (1.2.1) about oracles that there exists a polynomial €> such that for any vector _b e_ Q" with _b 4 L_ the separation oracle gives a vector _c e V_ such that _c_<sup>_T_</sup> _b 4 %_ and (c) < 0((Z?)). Without loss of generality, _<b(x) > x_ for all _x >_ 0. 

First we estimate the vectors _d_ used in phase 1. The numbers _5t_ satisfy _\St\ < Q < T_<sup>_n_</sup> and the denominator of _Si_ is at most _2T._ Hence 



and so 



Note that this bound holds uniformly for all vectors _d_ that occur. Hence by the definition of <I>, we have for any output _c_ of the separation oracle 



and so 



Thus at an extension step, we get 



and so 



Next we show by induction on _k_ that, at any stage of the algorithm, 



Suppose first that c* was just added. Then _ck_ is an output of the separation oracle and so ||c*|| < 2*. Thus by induction, 



Further extension steps or exchange steps of either phase cannot increase A(ci, . . . , c k ) .

<!-- page 166 -->

154 Chapter 5. Diophantine Approximation and Basis Reduction 

We have, from the definition of _Q,_ that A(Qci, ..., _Qck)_ e _TL_ and hence 



Therefore 



It follows from inequalities (5.4.6) and (5.4.7) that between two extension steps, the number of exchange steps is at most 



_A_ similar bound holds for the number of exchange steps in phase 2. Hence it follows that the total number of steps is at most _2n_<sup>_2x_</sup> _¥._ 

Finally, we have to show that the encoding length for the vectors in _C_ remains bounded by a polynomial in _n_ and _(T)._ This is clear for those vectors which are included in _C_ as the result of an extension step. To handle exchange steps, note the following: at an exchange step, the value max{||c|| _\ c e C}_ increases by a factor < _n._ In fact, the new vector _d_ to be included in C can be written as 



and thus 



Hence it follows by induction that any vector _c'_ inserted in _C_ after _t_ steps satisfies 



Since c ' e l ' , the denominators of the entries of _d_ are bounded by _T,_ and hence 



**(5.4.8) Corollary.** _For any given a\, ...,am e_ Q", _a basis of the lattice_ L(ai, ..., _am) can be found in polynomial time._ 

**Proof.** We may assume without loss of generality that _L =_ L(ai, ..., am) is a full-dimensional lattice. Then a separation algorithm for the dual lattice _V_ can be designed easily. In fact, to check whether _b e L*_ it suffices to evaluate the

<!-- page 167 -->

**5.4 More on Lattice Algorithms 155** 

numbers _b_<sup>_T_</sup> _au_ ..., _b_<sup>_T_</sup> _am._ If all these numbers are integral, then _b e V._ If _b_<sup>_T_</sup> _at_ is not integral for some _i_ e {1, . ..,m} then _a{_ **_e_** _L_ is a valid output for the separation algorithm. 

Moreover, if _Q_ is the least common denominator of the entries of _a\, ..., am_ then the denominator of any entry of any vector in _L_ is a divisor of _Q._ Moreover, if fli, ..., _an_ are linearly independent (say) then the denominator of any entry of any vector in _V_ is a divisor of _Q_<sup>_n_</sup> det(#i, ..., _an)._ So if we take 

_T :=max{Q,Q_<sup>_n_</sup> _det(au ...,an)}_ 

then _(L*_ ; _n, T)_ is a well-described lattice. 

Hence Theorem (5.4.3) implies that bases of _L_ and _V_ can be constructed in polynomial time. □ 

As an application of this, we obtain that a system of linear diophantine equations can be solved in polynomial time (VON ZUR GATHEN and SIEVEKING (1976), FRUMKIN (1976a,b)). 

**(5.4.9) Corollary.** _There exists a polynomial time algorithm that, for any given vectors a\, ...,am, c e_ Q<sup>m</sup> , _decides whether c_ e L(ai, ..., _am), i. e., whether the system of linear diophantine equations_ 



_is solvable in integers, and that finds a solution of this equation if one exists._ □ 

**(5.4.10) Corollary.** _For any matrix A e Q_<sup>_mxn_</sup> _, a basis for the integral solutions of the system Ax = 0 can be found in polynomial time._ □ 

As an application of the basis reduction algorithm, we give an algorithm to transform a matrix into Hermite normal form. The first polynomial time algorithm to achieve this has been designed by FRUMKIN (1976c). 

Let _A_ be a nonsingular mxm-matrix. Recall from Section 1.4 that the **Hermite normal form** of _A_ is an mxm-matrix _H = {h^)_ obtained from _A_ by elementary column operations (i. e., by adding a column to another, or multiplying a column by —1) with the following properties: 



and that the Hermite normal form of _A_ is unique.

<!-- page 168 -->

156 Chapter 5. Diophantine Approximation and Basis Reduction 

**(5.4.13) Theorem.** _The Hermite normal form of a nonsingular rational matrix A can be obtained in polynomial time._ 

**Proof.** Without loss of generality assume that _A_ is integral. Let 



Let us multiply the i-th row of _A_ by _M_<sup>_n_</sup> _~\ i =_ 1, ..., _n,_ to get a matrix _A'._ Let _L_ be the lattice generated by the columns of _A'._ 

Construct a basis _{b\,_ ..., _bn}_ of _L_ such that 



using the algorithm of Theorem (5.3.16). We claim that _{b\,_ ...,&„} can be reordered so that we get a lower triangular matrix. 

Since 



there exists a reordering of this basis so that _bn ^_ 0, for _i =_ 1, ..., _n._ We claim that if 1 < _i < j < n_ then _by_ = 0. Suppose there are _ij_ with 1 < _i < j < n_ such that _bij ^_ 0; then 





This contradicts (5.4.14). 

So we have transformed _A\_ and of course also _A9_ into a lower triangular form. Condition (5.4.12) can be easily achieved for / = _n,n_ — 1, ..., 1. □

<!-- page 169 -->

##### **Chapter 6** 

### **Rational Polyhedra** 

In most combinatorial (and real world) applications the convex sets one encoun­ ters are polyhedra. Often these polyhedra have "simple" vertices and facets. It turns out that the knowledge of such additional information on the convex sets in question extends the power of the ellipsoid method considerably. In particular, optimum solutions can be calculated exactly, boundedness and full-dimensionality assumptions can be dropped, and dual solutions can be obtained. In the case of explicitly given linear programs this was the main contribution of Khachiyan to the ellipsoid method. If the linear programs are given by some oracle - which is often the case in combinatorial optimization - then these additional goals can still be achieved, albeit with more involved techniques. In particular, we have to make use of the simultaneous diophantine approximation algorithm described in Chapter 5. 

As we did before, in the proofs we assume that _n >_ 2, if the one-variable case is trivial. 

##### **6.1 Optimization over Polyhedra: A Preview** 

In Chapters 3 and 4 we have seen how the ellipsoid method can be used to solve various algorithmic problems concerning convex sets. These results, however, had some limitations. First, we could only solve the problems in an approximate sense, that is, we could only treat the weak versions of the problems. Second, we had to make various restrictions on the convex sets in question: they had to be bounded and, for many results, also full-dimensional in a very explicit sense. We showed that these restrictions cannot be removed in general. 

Most (although not all) applications of the ellipsoid method in combinatorial optimization concern, however, polyhedra which have integral or half-integral vertices, or at least vertices whose entries are rational numbers with relatively small encoding length. On the other hand, boundedness and full-dimensionality are not always natural conditions (although often they can be guaranteed by _ad hoc_ methods). The aim of this chapter is to discuss versions of the previous results which show that if we know an upper bound on the encoding lengths of the vertices or facets of a polyhedron then the solvability of the weak problems implies the solvability of the strong problems in polynomial time. We shall also see that the conditions on boundedness and full-dimensionality can be dropped. 

Let us preview some of the results of this chapter concerning optimization problems. The most important one is:

<!-- page 170 -->

**158 Chapter 6. Rational Polyhedra** 

- _Linear programs can be solved in polynomial time._ 

This theorem, due to KHACHIYAN (1979), is stated in (6.4.12). In fact, an optimum vertex solution can be found in polynomial time, if such a solution exists, as is shown in Remark (6.5.2). These results will be strengthened in various ways. One of them was developed by TARDOS (1986) who showed (see (6.6.3)): 

- _Any linear program maix{c_<sup>_T_</sup> _x \ Ax < b} can be solved by a polynomial time algorithm, which only performs a number of elementary arithmetic operations bounded by a polynomial in (A)._ 

This result sharpens Khachiyan's since here the number of elementary arith­ metic operations is independent of the encoding lengths of _b_ and c. Tardos' result, for instance, implies that network flow problems can be solved in strongly polynomial time. 

Most of the effort in this chapter is spent on extending Khachiyan's result in another direction. Roughly speaking, one of the main outcomes is the following: 

- _There exists a polynomial time algorithm that, for any polyhedron_ P c]R<sup>n</sup> _and for any c e_ Q", _solves_ max{c<sup>r</sup> x | _x e P}, provided the following two conditions are satisfied:_ 

   - (i) _the strong separation problem for P can be solved in polynomial time;_ 

   - (ii) _a number cp_ e N _is given such that P can be defined by linear inequalities each having encoding length at most cp._ 

(Again, this result can be sharpened in the way Tardos' result sharpens Khachi­ yan's - see (6.6.5).) This result follows from Theorem (6.4.9), one of the central theorems of this book, which reads as follows: 

- _Any one of the following three problems:_ 

   - _strong separation,_ 

   - _strong violation,_ 

   - _strong optimization,_ 

_can be solved in oracle-polynomial time for any "well-described" polyhedron given by an oracle for any of the other two problems._ 

The term "well-described" will be defined in (6.2.2) - it amounts to knowing an upper bound _<p_ as in (ii) above. 

Moreover, we will show that for a linear program _max{c_<sup>_T_</sup> _x \ x e P}_ optimum dual solutions can be found in oracle-polynomial time if conditions (i) and (ii) above are satisfied. For precise statements see (6.5.14), (6.5.17), and (6.6.5). 

In the remaining part of this first section we illustrate how the results men­ tioned above can be achieved by combining the methods of Chapter 5 with the general results on the ellipsoid method. The subsequent sections contain the details which are often quite elaborate. So let us make some remarks about the additional goals and difficulties one by one.

<!-- page 171 -->

**6.1 Optimization over Polyhedra: A Preview 159** 

(6.1.1) _How can we solve the strong problems if we know how to solve the weak ones, i._ e., _how can we obtain exact solutions from approximations?_ 

If we know how to solve, say, the weak optimization problem over a polyhedron P, i. e., if we know how to find a vector "almost in P" that "almost" maximizes a given linear objective function over P, then it is a natural idea to obtain the maximizing vertex by rounding. This is indeed the approach we shall take; in fact, this is the path Khachiyan took when he applied the ellipsoid method to linear programming. The rounding has to be carried out with some care though. Namely, if there is a vertex that is not optimal, but nearly optimal, then the solution to the weak optimization problem found by the ellipsoid method may be very close to this "near-optimal" vertex and rounding may not take us to the true optimum. This difficulty could be overcome by perturbing the objective function, and this method was used, e. g., in GROTSCHEL, LOVASZ and SCHRIJVER (1981). But a more elegant way is the use of simultaneous diophantine approximation for the rounding. Since this method is also used in the handling of non-fulldimensionality, where it seems to be vital, we shall discuss it in connection with the next question: 

(6.1.2) _How can we handle polyhedra that are not full-dimensional?_ 

This question is harder than passing from weak to strong solutions, and no "elementary" trick is known to solve it. The method which we follow depends on how the polytope is given. For the purposes of this introduction, we shall consider just two oracles: separation and violation. 

Assume first that P is a polytope in R" given by a strong separation oracle and assume that we know that all the vertices of P are {0, l}-vectors. Let us consider the first "bad" case, i. e., when P is _(n_ — l)-dimensional. Then P is contained in a unique hyperplane _H._ It can easily happen that the separation oracle returns separating hyperplanes parallel to _H_ unless a vector in _H_ is fed to it. So we must determine this hyperplane along the lines in order to make sure that we get nontrivial information concerning P. 

Conversely, if we can determine _H_ in polynomial time then the problem is reduced to a full-dimensional instance and we can use the methods of the previous chapters. Thus our goal is to find the hyperplane _H_ in polynomial time. (More generally if we do not make any assumption on the dimension of P, then our goal is to determine the affine hull of P. But to give the idea of our approach, we will stick to the case of _(n_ — l)-dimensional polyhedra.) 

The algorithm which achieves this was described in GROTSCHEL, LOVASZ and SCHRIJVER (1984a). It consists of a combination of the ellipsoid method with diophantine approximation. First, let us run the ellipsoid method as if we were trying to find a vector in P. So we obtain a sequence of ellipsoids including the polytope whose volume decreases by a fixed factor at each step. If P is full-dimensional then this sequence is finite. In fact it is not too difficult to show that vol(P) > 1/n!, and from this, one can see that the procedure terminates in polynomial time. But if P is not full-dimensional, the centers of the ellipsoids will never belong to P unless by "accident", and so the sequence generally will

<!-- page 172 -->

**160 Chapter 6. Rational Polyhedra** 

not terminate. (If this "accident" happens then we perturb the center a little to move it out of P.) 

Now the sequence of ellipsoids whose volumes tend to 0 but which all include _P_ must become very "flat" in the direction perpendicular to _H\_ that is, for any of these ellipsoids, the symmetry hyperplane belonging to the shortest axis must be very close to _H._ So we could try to find _H_ by rounding the equation of this symmetry hyperplane. It turns out that just straightforward rounding would not be enough, but if we apply the more involved techniques of Chapter 5 (simultaneous diophantine approximation), then we can indeed recover _H_ . 

The argument runs as follows. Assume that the hyperplane _H_ is described by the equation _a_<sup>_T_</sup> _x = a._ We want to determine a and _a._ One thing we do know a priori is that the vertices of _P_ span _H_ and these vertices are {0, l}-vectors. 

Now we compute an ellipsoid _E_ of volume less than _2~_<sup>_n_</sup> _(3n)~_<sup>_2n_</sup> including _P_ by the ellipsoid method and determine its shortest axis. Let _v_ be the center of _E_ and let w be the unit vector parallel to the shortest axis of _E._ The length of this shortest axis is less than _a := 2~~_<sup>_n_</sup> _~_<sup>_l_</sup> _(3n)~_<sup>_n_</sup> _~_<sup>_{_</sup> by a simple computation. The hyperplane _H'_ defined by the equation _w_<sup>_T_</sup> _x = w_<sup>_T_</sup> _v_ will be a good approximation of _H._ More exactly, if _u_ is any vector in _E_ (in particular, if _u_ is any vector in _P)_ then we have 



To recover _H_ from this hyperplane, let us approximate the vector _(w_<sup>_T_</sup> _, w_<sup>_T_</sup> _v)_<sup>_T_</sup> us­ ing simultaneous diophantine approximation, and find an integral vector _(p_<sup>_T_</sup> _,n)_<sup>_T_</sup> _(p_ e R", _n e_ R) and a positive integer _q_ such that 



and 



We claim that the hyperplane defined by the equation _p_<sup>_T_</sup> _x_ = _n_ contains the polytope _P._ For, let _z_ be any vertex of P. Then _z_ is a {0, l}-vector and so 



Since the left hand side is an integer, this proves the assertion. So we have found the hyperplane containing _P_ . 

The case when _P_ is given by a strong violation oracle can be reduced to the case when it is given by a strong separation oracle by a certain polarity construction. But in this section we describe another way to get around non-fulldimensionality in this case, which is much easier. 

Again, it suffices to show how to find the affine hull of a polyhedron _P_ given by a strong violation oracle. The algorithm to achieve this was described (in a somewhat different context) by EDMONDS, LOVASZ and PULLEYBLANK (1982).

<!-- page 173 -->

**6.1 Optimization over Polyhedra: A Preview 161** 

At any stage of the algorithm, we shall have a list of affinely independent vectors _au ...,ak_ and a list of linearly independent hyperplanes Hi, ..., H/ such that ai, ..., ait e P and Hi H / 2 P . First, suppose that _k + l <n._ Then we compute a hyperplane _H = {x_ e R<sup>n</sup> | c<sup>7</sup> x = _y}_ that contains all the vectors _au ...,ar_ and is linearly independent of the hyperplanes ifi, ...,///. (This is elementary linear algebra.) Next, we call the strong violation oracle for both inequalities 



If both are satisfied for all _x e_ P, then we have H ^ _P_ and so we can append _H_ to our list of hyperplanes as if/+i. If, on the other hand, the oracle returns a vector _a e P_ that violates one of these inequalities, then this vector can be appended to the list of vectors in _P_ as _ak+\._ So in each case we were able to increase _k_ -f / by 1. 

Eventually we reach _k_ + / = _n_ + 1. Then we have the affine hull of _P_ (in fact, we have both a spanning set and a system of equations describing it). 

###### (6.1.3) _How can we handle unbounded polyhedra ?_ 

This is usually easy: since we know an upper bound on the encoding length of the vertices, all the vertices lie inside a cube which we can calculate. In the "combinatorial" case, when all vertices are {0, l}-vectors, this could be the cube _Q_ := _{x e_ JR" | — 1 < _xx <_ 2, _i =_ 1, ..., _n}._ Then we replace the polyhedron _P_ by its intersection with this cube, and this reduces the problem to the bounded case. 

There is a technical point here: the polyhedron in R", _n >_ 2, defined by, say xi > 10<sup>100</sup> has {0, l}-vertices (since it has no vertices at all), but by intersecting it with the cube _Q_ we get the empty set; and we loose all information about the polyhedron itself. So, if we say that a polyhedron has {0,1}-vertices, we tacitly assume that it intersects the unit cube (this is for the purposes of this preview; the precise definition of vertex-complexity, to be given in the next section, takes care of this difficulty). 

To be more specific, assume that _P_ is a polyhedron with {0, l}-vertices given by a strong separation oracle and that we want to maximize a linear objective function _c_<sup>_T_</sup> _x_ over _P._ Let _P'_ be the intersection of _P_ with the cube _Q._ Then it is trivial to design a strong separation algorithm for _P'._ Now let us optimize _c_<sup>_T_</sup> _x_ over _P'._ By perturbing _c a_ little, if necessary, we may assume that the optimum is attained at a unique vertex _v_ of _P_<sup>_f_</sup> _._ Now if _v_ is a vertex of _P_ then it also maximizes our objective function over _P_ . If, on the other hand, _v_ is not a vertex of P, then it lies on the boundary of _Q_ and from this it follows that _c_<sup>_T_</sup> _x_ is unbounded on _P._ 

###### (6.1.4) _Can we solve other problems with these methods?_ 

The remarks above indicate the methods that are used to exploit our two fundamental geometric algorithms, the ellipsoid method and diophantine ap­ proximation, for the solution of some basic questions concerning polyhedra. We employ these techniques in Sections 6.2, ..., 6.7 to solve a number of further interesting algorithmic problems concerning polyhedra. To mention a few, we

<!-- page 174 -->

###### **162 Chapter 6. Rational Polyhedra** 

prove that the affine hull and the lineality space of a polyhedron can be computed in polynomial time, and we design a strong separation algorithm for the recession cone. We can find a vertex of a polyhedron _P,_ if there is any, and decide whether or not two vertices are adjacent, in polynomial time. One can do Caratheodory's theorem algorithmically: given a poly tope _P_ by a strong separation oracle, a bound on its vertex-complexity, and a vector _y e_ P, we can find a representation of _y_ as a convex combination of at most dim _P_ + 1 vertices of _P_ . 

The polar of this last result is of particularly great importance in combinatorial optimization. Suppose that the polyhedron _P_ is given by a strong separation oracle. Then we may view this as a system of linear inequalities (all valid inequalities ever returned by the separation oracle), which is, however, not explicitly given. So optimizing a linear objective function over _P_ is a linear program with this implicit constraint set. From the above we know that we can find an optimal primal solution for this problem in polynomial time. But using the above-mentioned algorithmic version of Caratheodory's theorem and polarity, we obtain a polynomial-time procedure to find an optimal dual solution as well. This result can be strengthened as follows. Suppose that _y_ := max{c<sup>r</sup> x | _x e P}_ is finite. Then we can find inequalities _afx < cc\,_ ..., _a\x <_ a/c and positive rationals _k\,_ • • •, _h_ in polynomial time such that _c = X\a\_ + ... + A/^, _y_ = _X\OL\_ +... + _kkdk_ and the inequalities _ajx <_ a, are either implicit equations or define facets of _P_ . 

In Section 6.6 we show that a combination of simultaneous diophantine approximation and the ellipsoid method runs in strongly polynomial time for a number of interesting linear programs. In particular, the results of Section 6.6 yield that these techniques can be used to design strongly polynomial time algorithms for almost all of the combinatorial optimization problems discussed in Chapters 7-10. Finally, in Section 6.7 we derive from our two basic geometric algorithms the result of H. W. Lenstra, Jr., that, for any fixed number of variables, integer linear programs can be solved in polynomial time. 

##### ***6.2 Complexity of Rational Polyhedra** 

In Chapter 3 we restricted ourselves to bounded sets. This assumption will be removed in the case of polyhedra. (We could remove the boundedness assumption also for general convex sets but too many pathologies and technical difficulties would creep in; for instance a linear objective function could have a finite supremum but no optimum.) To cover the unbounded case we have to modify the definition of the strong optimization problem. 

- **(6.2.1) The Strong Optimization Problem for Polyhedra.** _Given a polyhedron_ 

**_P_ c R**<sup>**n**</sup> **_and a vector c e_ Q",** **_either_** 

- **(i)** **_assert that P is empty, or_** 

- **(ii)** **_find a vector y e P maximizing c_**<sup>**_T_**</sup> **_x over P, or_** 

- (iii) _find a vector z e_ rec(P) _such that c_<sup>_T_</sup> _z >_ 1 (i. e., a direction in which _c_<sup>_T_</sup> _x_ is unbounded over _P)._

<!-- page 175 -->

**6.2 Complexity of Rational Polyhedra 163** 

The strong versions of the other problems do not need any modification for the unbounded case. The weak versions will be discussed later. Analogous to our definitions of various convex bodies (2.1.16) we now intro­ duce the notion of "well-describedness" of polyhedra. 

**(6.2.2) Definition.** _Let P_ ^ **R**<sup>**n**</sup> _be a polyhedron and let cp and_ v _be positive integers._ 

- (a) _We say that P has_ **facet-complexity at most** _cp if there exists a system of inequalities with rational coefficients that has solution set P and such that the encoding length of each inequality of the system is at most cp. In case P =_ R" _we require cp > n_ -h 1. 

- (b) _We say that P has_ **vertex-complexity at most** v _if there exist finite sets V, E of rational vectors such that P =_ conv(F) + cone(E) _and such that each of the vectors in V and E has encoding length at most_ v. _In case P_ = 0 _we require_ v > _n._ 

- (c) _A_ **well-described polyhedron** _is a triple (P_ ; n, _cp) where P_ ^ R" _js a polyhedron with facet-complexity at most cp. The_ **encoding length** _(P) of a well-described_ 

- _polyhedron (P_ ; _n, cp) is cp + n._ □ 

It is obvious that if a polyhedron _P_ ^ R" has facet-complexity at most _cp_ and vertex-complexity at most v then 



In the sequel we will frequently encounter polyhedra _P_ for which we know an upper bound _cp_ on the facet-complexity but for which we do not have explicitly a system _Ax < b_ defining _P._ Even if we know a system defining _P,_ its inequalities may not necessarily have encoding length at most _cp._ But if we turn this system into a standard representation of _P_ - as defined in Section 0.1 - we obtain a system with small encoding length of each inequality resp. equation. 

**(6.2.3) Lemma.** _Let P_ ^ **R"** _be a polyhedron with facet-complexity at most cp. Then each inequality in any standard description of P has encoding length at most 35n_<sup>_2_</sup> _cp._ 

**Proof.** We may assume that _P = {x_ e R" | _Cx_ = _d, Ax < b)_ is a representation of _P_ such that each equation and inequality has encoding length at most _cp._ We may also assume that aff(P) = _{x \ Cx_ = _d}, C_ has full row rank m, the submatrix _F_ of C consisting of the first _m_ columns is nonsingular and each inequality in the system _Ax < b_ defines a facet of _P._ 

Let P = { X G R " | _(I,C')X_ = _d\A'x < b'}_ be any standard representation of P. Then 



Using the formulas for the encoding length in (1.3.5) the result follows. D

<!-- page 176 -->

164 Chapter 6. Rational Polyhedra 

The reader may wonder why we do not use vertex-complexity in the definition of well-described polyhedra. The next lemma shows that from the point of view of polynomial algorithms both measures of complexity are equivalent. 

**(6.2.4) Lemma.** _Let P <^W be a polyhedron._ 

- (a) _If P has facet-complexity at most <p, then P has vertex-complexity at most 4n_<sup>_2_</sup> _(p._ 

- (b) _If P has vertex-complexity at most_ v, _then P has facet-complexity at most 3n_<sup>_2_</sup> _v._ 

**Proof,** (a) Suppose that _P_ has facet-complexity at most cp, i. e., there are inequalities _ajx < b\_ (a, e Q", _h-x e_ Q, _i =_ 1, ..., _m)_ defining _P_ such that each inequality has encoding length at most _(p._ 

It is well known that there exist finite sets F , £ c Q " with _P_ = conv(K) + cone(£) such that every nonzero entry of every vector in _V_ U _E_ is the quotient of two subdeterminants, of order at most «, of the matrix 



Let _D = I I_ ) be a square submatrix of C, _k < n._ Then by Lemma (1.3.4) (b) 



Thus every entry of every vector in _V_ U _E_ has encoding length at most _4ncp_ and hence every vector in _V_ U _E_ has encoding length at most _4n_<sup>_2_</sup> _cp._ 

(b) Suppose that _P_ has vertex-complexity at most v. If _P =_ 0 or _P_ = {0} the assertion is trivial. In any other case v > _n_ + 1. Let us assume first that _P_ is full-dimensional. Choose finite sets of vectors ^ , £ c Q " such that _P_ = conv(F) + cone(£) and every vector in _V_ U _E_ has encoding length at most v. Every facet of _P_ determines a hyperplane given by a linear equation of the form 



where _v\,_ ..., _Vk_ e _V_ and _e\,_ ..., _en-k_ e _E._ Expanding the determinant by the first column, we get 



where _Dt_ is the matrix obtained by deleting the (i-f l)-st row from the matrix

<!-- page 177 -->

6.2 Complexity of Rational Polyhedra 165 

Using Lemma (1.3.4), we estimate the encoding length of this equation as follows: 



The last expression is clearly at most _3n_<sup>_2_</sup> _v._ 

Second, if _P_ is not full dimensional, then consider the polyhedra _P_ + S, where Si, ..., S2« are the 2" simplices of R" spanned by the zero vector and _n_ linearly independent vectors of the vectors (0, ..., ±1, ..., 0)<sup>r</sup> . Obviously for every i, _P_ + _St_ is a full-dimensional polyhedron with vertex-complexity at most v + 1. By the previous part of the proof, _P_ + S; has facet-complexity at most _2n_<sup>_2_</sup> _(v_ - h i ) - _n_<sup>_2_</sup> _((n_ + 1) - 4) = _2n_<sup>_2_</sup> _v_ - _n_<sup>_2_</sup> _((n_ + 1) - 6) and as v > _n +_ 1 > 3, this is at most 3n<sup>2</sup> v. Since 



it follows that _P_ has facet-complexity at most 3n<sup>2</sup> v. □ 

The following two lemmas show that bounded full-dimensional well-described polyhedra may be viewed as well-bounded convex bodies. 

**(6.2.5) Lemma.** _Let P be a polyhedron with vertex-complexity at most_ v. _Then all vertices of P are contained in the ball_ S(0,2<sup>V</sup> ). _If P is bounded then P_ c=S(0,2<sup>v</sup> ). 

**Proof.** Trivial. □ 

**(6.2.6) Lemma.** _Let P_ c **R"** _be a full-dimensional polyhedron with facetcomplexity at most (p. Then P contains a ball with radius 2~_<sup>_ln<p_</sup> _. Moreover, this ball is contained in_ S(0,2<sup>5</sup> "<sup>2</sup> ^). 

**Proof.** By Lemma (6.2.4) (a), _P_ has vertex-complexity at most v := _4n_<sup>_2_</sup> _(p._ So there are (minimal) sets _V,E_ ^ Q" such that _P =_ conv(K) +cone(£) and each vector in _V_ U _E_ has encoding length at most v. 

By the full-dimensionality of _P_ there exist an affinely independent subset _{vu_ ..., _vk}_ of F and a linearly independent subset _{e\, ...,et}_ of _E_ such that _k_ + _1 = n_ + 1 and the vectors _vu_ . • •, _vk, v\_ 4- _eu_ • • •, _v\_ -f _et_ span an n-dimensional simplex. 

Consider the barycenter _c_ of this simplex, i. e.,

<!-- page 178 -->

###### **166 Chapter 6. Rational Polyhedra** 

Clearly, _c_ is an interior point of P. We claim that the ball _S(cy2~_<sup>_7n_<p</sup> ) is contained in _P._ To prove this we show that the distance of _c_ from every facet of _P_ is at least _2~_<sup>_lnZ(p_</sup> _._ So, let _a_<sup>_T_</sup> _x < b_ define a facet of _P_ which we may assume to have encoding length at most _(p._ Multiplying thte inequality with the product of the denominators of the coefficients of _a_ and _b_ gives an inequality _a_<sup>_T_</sup> _x < b_ with integral coefficients and encoding length at most _ncp._ The distance of _c_ from this facet is 



Here _b — a_<sup>_T_</sup> _c_ is a positive rational number whose denominator is at most the least common denominator of the coefficients of _c_ (as _b_ and _a_ are integral), which in turn is at most _(n_ + 1) times the least common denominator of the entries of _v\,_ . _._ ., _Vk, e\, ...yet._ This denominator is at most 2<<sup>rt+1)v</sup> . Therefore, 



Since furthermore 



we get that the distance of _c_ from the facet defined by _a_<sup>_T_</sup> _x < b_ is at least _2~(n+i)v-n<p un_ _| \\ —_ 2<sup>-4</sup> (<sup>n+1</sup> )"<sup>2<</sup> P<sup>-m</sup> P/(n + 1) > _2~_<sup>_ln3(p_</sup> _._ To prove the second assertion of the Lemma, observe that 



So, S(c,2-<sup>7</sup> "<sup>3</sup> ^) is contained in 5(0,2<sup>V+1</sup> + _2~_<sup>_ln_</sup> _^)_ s 5(0,2<sup>5</sup> "^). D 

The above estimates can be improved considerably, but we have chosen a quick and rather straightforward way to derive polynomial bounds. The main trick to make use of the rationality hypothesis is summarized in the following lemma. 

**(6.2.7) Lemma.** _Let P_ ^ **R"** _be a. polyhedron with facet-complexity at most cp and let y e_ Q" _be a vector whose entries have common denominator at most q. Suppose that_ 



_Then y_ e _P._ 

**Proof.** Let _a_<sup>_T_</sup> _x < b_ be any valid inequality for _P_ with encoding length at most _<p._ Then the hypothesis that _y e S(Py2~_<sup>_2cf>_</sup> _/q)_ and Lemma (1.3.3) imply 



But _a_<sup>_T_</sup> _y — b_ is a rational number with denominator at most _q2_<sup>_q>_</sup> _._ Hence **_a_**<sup>**_T_**</sup> **_y< b._ □**

<!-- page 179 -->

**6.2 Complexity of Rational Polyhedra 167** 

The following polar form of Lemma (6.2.7) is proved in the same way. 

**(6.2.8) Lemma.** _Let P be a polyhedron with vertex-complexity at most_ v _and let a_<sup>_T_</sup> _x <b be an integral inequality such that_ 



_is valid for P_ . _Then a_<sup>_T_</sup> _x <b is also valid for P_ . □ 

Lemma (6.2.7) says that if a point close to a polyhedron has small enough encoding length, then it is in fact contained in the polyhedron. What we describe next is that, if a point is close to a polyhedron, then we try to round it to a nearby point with sufficiently small encoding length, which would therefore belong to the polyhedron. This can be achieved with the method of simultaneous diophantine approximation derived in Chapter 5. 

It is interesting to notice that this rounding procedure is independent of the polyhedron (it only depends on the complexity of the polyhedron). Similarly, almost valid inequalities can be rounded to valid ones. 

###### **(6.2.9) Lemma.** 

(a) _Let v_ e 1R" _and cp be a positive integer. Suppose q_ e _TL and_ w e F _satisfy_ 



_Then -w is contained in every polyhedron P of facet-complexity at most cp for which veS(P,2-_<sup>_6n_</sup> _v)._ 

- (b) _Let a e_ R", feelR _and let_ v _be a positive integer. Suppose that q eZ, c_ eZ" _and de% satisfy_ 



_and_ 



_Then the inequality c_<sup>_T_</sup> _x < d is valid for every polyhedron P of vertexcomplexity at most_ v _for which a_<sup>_T_</sup> _x <b + 2~_<sup>_6nv_</sup> _is a valid inequality_ 

**Proof,** (a) By Lemma (6.2.7) it suffices to show that _±we S(P, ft-_<sup>_1_</sup> _*)._ This is clear since

<!-- page 180 -->

**168 Chapter 6. Rational Polyhedra** 

**(6.2.10) Remark.** In part (a) of Lemma (6.2.9), for every rational vector _v_ and every positive integer _cp,_ the number _q_ and the vector _w_ can be found in time polynomial in _cp_ and _(v)_ by the algorithm of Theorem (5.3.19). A similar remark applies to (b) of (6.2.9). □ 

The previous lemma gives a "rounding" procedure that assigns to each vector _v_ a "rounded" vector ^w, w _e TL_<sup>_n_</sup> _,_ with "small" denominator _q_ such that, if _v_ lies in, or near, any polyhedron with low facet complexity, then the vector -w belongs to the polyhedron. 

Sometimes it is more desirable to round so that points outside the polyhedron should stay outside. Such a procedure was given by FRANK and TARDOS (1987). It solves the following two problems. 

**(6.2.11)** _Given a vector_ y e Q " _and a natural number q>, find a vector z e_ flj" _with the following properties:_ 

- (i) _for each inequality c_<sup>_T_</sup> _x < y, with encoding length at most cp, we have c_<sup>_T_</sup> _y < y if and only ifc_<sup>_T_</sup> _z < y, and_ 

- (ii) _the encoding length ofz is at most 44n(n_ + l)<sup>2</sup> <p. 

**(6.2.12)** _Given a rational inequality c_<sup>_T_</sup> _x < y in n variables, and a natural number v, find a rational inequality a_<sup>_T_</sup> _x < a, in n variables, with the following properties:_ 

- (i) _for each y in_ Q" _with encoding length at most v, we have c_<sup>_T_</sup> _y < y if and only ifa_<sup>_T_</sup> _y < on;_ 

- (ii) _the encoding length of a_<sup>_1_</sup> _x <_ a _is at most 22(n_ + l)<sup>3</sup> (v + 4). 

Frank and Tardos showed that these two problems are polynomially solvable. 

**(6.2.13) Theorem.** _There exist polynomial time algorithms to solve problems_ (6.2.11) _and_ (6.2.12). _Moreover, the number of elementary arithmetic operations performed by these algorithms is polynomial in cp (v, respectively)._ 

**Proof. I.** We first consider problem (6.2.11) for the case where we restrict (i) to inequalities _c_<sup>_T_</sup> _x < y_ with _y =_ 0. Let a vector y e Q " and _cp e_ N be given. Define 



Determine vectors zi,z2,... successively as follows. First set _z\_ := _y._ Suppose _z\,_ ..., z, have been found. If _zt ^_ 0, let 



(Here [ J means the componentwise round-down. Note that _v_ can be determined by _14n_<sup>_2_</sup> _cp_ comparisons through binary search.)

<!-- page 181 -->

6.2 Complexity of Rational Polyhedra 169 

By the algorithm of Theorem (5.3.19) we can find _ut e Z_<sup>_n_</sup> _, q{ e_ Z so that 



(Note that i/,, _qt_ can be found in time polynomially bounded by _(v)_ and <p, and that _(v)_ is polynomially bounded by _(p.)_ 

Set 



If z, = 0, stop. Otherwise repeat with _i_ := j + 1. 

Since z,-+i has at least one more 0-component than z, has, as one easily derives from (6.2.14), (6.2.15), and (6.2.16), the algorithm stops after _k < n_ iterations. Let _z\,_ ..., _zk_ be the sequence generated. Note that by (6.2.16), 



We claim that 



is a vector as required. 

To show this, choose _c_ e Q" with encoding length at most _cp,_ so that c<sup>r</sup> y < 0. If _cTu{ =_ ... = crufc = 0, then (6.2.18) implies _cTz <_ 0. 

If _c_<sup>_T_</sup> _ut =fi_ 0 for some _i,_ choose the smallest such _i._ We show that _cTU[ <_ 0. Indeed, since by (6.2.16) 



and since _c_<sup>_T_</sup> _y <_ 0, c<sup>r</sup> wi = ... = c<sup>r</sup> U;_i = 0, we know _c_<sup>_T_</sup> _zt <_ 0. Then 



Since M, is integral and (c) < (?, it follows that _c_<sup>_T_</sup> _ut <_ 0. As _c_<sup>_T_</sup> _ut_ ^ 0 we know _c_<sup>_T_</sup> _ut <_ 0. Hence even 



Therefore, by (6.2.18), 



(using |c<sup>r</sup> tt,| < ||c||, • _\\uj_ Boo < 2" • 3, < 2" • _2""" <_ 2<sup>5</sup> "*).

<!-- page 182 -->

###### **170 Chapter 6. Rational Polyhedra** 

So, if _c_<sup>_T_</sup> _y <_ 0 then _c_<sup>_T_</sup> _z <_ 0; and if _c_<sup>_T_</sup> _y <_ 0 then _c_<sup>_T_</sup> _z <_ 0. Similarly, if _c_<sup>_T_</sup> _y >_ 0 then _c_<sup>_T_</sup> _z >_ 0. Hence _c_<sup>_T_</sup> _y_ < 0 iff _c_<sup>_T_</sup> _z <_ 0. 

One easily checks that each component of _z_ has encoding length at most _22n_<sup>_2_</sup> _(p._ 

II. We next consider problem (6.2.11) for general _y._ Let _y e<Q_<sup>_n_</sup> and (peNbe given. With I. applied to _(y_<sup>_T_</sup> _, 1)_<sup>_T_</sup> e Q<sup>n+1</sup> , we can find a vector (z<sup>r</sup> , _k)_<sup>_T_</sup> _e_ Q<sup>n+1</sup> so that for each linear inequality _c_<sup>_T_</sup> _x < y_ of encoding length at most _cp_ we have: _c_<sup>_T_</sup> _y — y <_ 0 iff _c_<sup>_T_</sup> _z — ky <_ 0, and so that each component of _(z_<sup>_T_</sup> _,k)_<sup>_T_</sup> has encoding length at most _22(n_ + l)<sup>2</sup> <p. Since _0_<sup>_T_</sup> _y —_ 1 < 0, this implies _0_<sup>_T_</sup> _z — k <_ 0, and thus _k >_ 0. Then _z := k~_<sup>_l_</sup> _z_ has the following property: for each inequality _c_<sup>_T_</sup> _x < y_ of encoding length at most _cp, c_<sup>_T_</sup> _y < y_ holds if and only if _c_<sup>_T_</sup> _z < y_ holds. 

Moreover, for each component of _z_ the encoding length is at most _44(n+\)_<sup>_2_</sup> _(p._ Hence _z_ has encoding length at most _44n(n_ + l)<sup>2</sup> <p. 

III. Finally we consider problem (6.2.12). Let be given an inequality _c_<sup>_T_</sup> _x < y_ in _n_ variables and v _e_ N. We apply I. to the vector (c<sup>7</sup> _\y)_<sup>_T_</sup> _e_ Q<sup>m+1</sup> and _q>_ = v +4. We obtain _(a_<sup>_T_</sup> _,(x)_<sup>_T_</sup> _e_ Q<sup>n+1</sup> such that 

- (i) for each vector _(z_<sup>_T_</sup> _\k)_<sup>_T_</sup> _e_ Q"<sup>+1</sup> of encoding length at most v + 4 we have _c_<sup>_T_</sup> _z < ky_ if and only if _a_<sup>_T_</sup> _z < ka;_ 

- (ii) each component of _(a_<sup>_T_</sup> _\OL)_<sup>_T_</sup> has encoding length at most _22(n-\-_ l)<sup>2</sup> (v +4). 

Property (i) gives that for each vector _z e_ Q<sup>n</sup> with encoding length at most v, we have _c_<sup>_T_</sup> _z < y_ if and only if _a_<sup>_T_</sup> _z <_ a. Property (ii) gives that the inequality _a_<sup>_T_</sup> _x <_ a has encoding length at most 22(n + l)<sup>3</sup> (v + 4). □ 

One of the main applications of the technique described above is the following consequence of the algorithm for problem (6.2.12). 

**(6.2.19) Corollary.** _There exists a polynomial time algorithm that, given a vector c e_ Q" _and a natural number_ v, _computes a vector_ a e Q " _with the following properties:_ 

- (i) _for each polyhedron P_ ^ IR" _with vertex-complexity at most_ v, _the objective functions c_<sup>_T_</sup> _x and a_<sup>_T_</sup> _x are optimized by the same vectors in P, and_ 

- (ii) <a)<88(n+l)<sup>3</sup> (v + l). 

_Moreover, the number of elementary arithmetic operations the algorithm performs is bounded by a polynomial in v._ □ 

###### ***6.3 Weak and Strong Problems** 

We shall now show that for bounded, full-dimensional, well-described polyhedra the weak and strong versions of the five basic problems introduced in Section 2.1 are polynomially equivalent - with the exception of the membership problem, where some additional information is needed. Remark (6.2.10) gives the following direct corollary.

<!-- page 183 -->

**6.3 Weak and Strong Problems 171** 

**(6.3.1) Corollary.** _There exists an oracle-polynomial time algorithm that, for any well-described, full-dimensional polyhedron (P_ ; _n, cp) given by a weak nonemptiness oracle, solves the strong nonemptiness problem, i. e., for every such polyhe­ dron P a point in P can be found in oracle-polynomial time._ □ 

The next theorem is a major result. It shows that, for well-described, fulldimensional polytopes, oracle-polynomial time algorithms for the strong problems (2.1.1),..., (2.1.5) can be derived from oracles for the weak problems (2.1.10), (2.1.14). 

**(6.3.2) Theorem.** 

- (a) _There exists an oracle-polynomial time algorithm that, for any bounded, full-dimensional, well-described polyhedron (P_ ; n, _(p) given by a weak opti­ mization (violation, validity, separation) oracle, solves the strong optimization (violation, validity, separation) problem._ 

- (b) _There exists an oracle-polynomial time algorithm that, given any bounded, full-dimensional, well-described polyhedron (P;n,(p) specified by a weak membership oracle, and given any interior point do e P, solves the strong membership problem._ 

**Proof,** (a) 1. First we prove that weak optimization yields strong optimization. Let _c_ e Q" with c ^ 0 be given. Call the weak optimization oracle for _P_ with input _c_ and e, where 



By the choice of e, _S{P,—s)_ ^ 0, and so the oracle gives an "almost optimal" point _v._ Using the simultaneous diophantine approximation algorithm described in Chapter 5, find an integer _q_ and an integer vector w such that 



Then _v, q, w_ and _P_ satisfy the hypothesis of Lemma (6.2.9) (a), and hence ^w is in _P._ Moreover, let M := max{c<sup>r</sup> x _\ x e P}._ Then _v, q, w_ and the hyperplane _c_<sup>_T_</sup> _x = M_ also satisfy the hypothesis of this lemma and hence _c_<sup>_T_</sup> _(^w) =_ M, i. e., ^w is a solution of the strong optimization problem. 

2. Second, we show that weak validity yields strong validity. Let _cs<Q_<sup>_n_</sup> and y e Q b e given. Call the weak validity oracle with _c_ and 



If it concludes that _c_<sup>_T_</sup> _x > y' - s_ for some _x e S(P,s)_ then there exists a n x ' e P such that Hx-x'H < _e._ So _c_<sup>_T_</sup> _x' > c_<sup>_T_</sup> _x- \\c\\{e > y'-e\\c\\xe > y._ Hence _c_<sup>_T_</sup> _x < y_ is invalid for _P_ .

<!-- page 184 -->

172 Chapter 6. Rational Polyhedra 

If the oracle concludes that _c_<sup>_T_</sup> _x <_ y' _+ e_ for all x _e S(P_ ,—e), then consider any vertex _v_ of _P._ By Lemma (6.2.6), _P_ contains a ball _S(ao,2~_<sup>_ln (p_</sup> _),_ and by Lemma (6.2.5), _\\a0-v\\ < 2_<sup>_5_</sup> _***_<sup>_1_</sup> _._ Let 



Then _S(x,e)_ is contained in _P,_ and hence _x_ is in _S(P,—e)._ Therefore 



Since the left hand side is a rational number with denominator at most _2{c)+ii)+*n_ <p? jt follows that _c_<sup>_T_</sup> _v <_ y. As the vertex _v_ is arbitrarily chosen, the inequality _c_<sup>_T_</sup> _x_ < y is valid for _P._ 

3. It follows by similar arguments that weak violation yields strong violation. 

4. To show that weak separation yields strong separation turns out to be more difficult in the sense that we have to use a more complex tool. Let _y e_ Q" be given. First we use Corollary (4.2.7) and Theorem (4.4.9) to find a point ao in the interior of _P_ . Without loss of generality assume that _ao =_ 0. Let _P *_ be the polar polyhedron of _P_ . The weak separation oracle for _P_ yields a weak violation oracle for _P*._ By part 2 of this proof this yields a strong violation algorithm for _P_ * which in turn yields a strong separation algorithm for _P_ . 

(b) The proof could be done analogous to part 4 above. A more direct proof is the following. 

Let _y_ e Q<sup>w</sup> be given. We may assume _y =fc ao._ Define 

Choose any rational point _y_<sup>_!_</sup> ^ _y_ on the line segment connecting _ao_ and _y_ such that | | y - / | | <e/2. Set 



Call the weak membership oracle for _P_ with input _y_<sup>_f_</sup> and e'. If the oracle concludes that _y_<sup>_f_</sup> e _S(P,e')_ then _y_ e _S(P,s)_ and so by Lemma (6.2.7) _y e P._ Suppose the oracle concludes that _y_<sup>_f_</sup> _4 S{P,—e_<sup>_r_</sup> _)._ Then there exists an inequality _a_<sup>_T_</sup> _x < b_ valid for _P_ with encoding length at most _cp_ such that / has distance at most _e!_ from the halfspace _H_ = _{x \ a_<sup>_T_</sup> _x > b}._ Since _H_ has facet-complexity at most <p, by Lemma (6.2.7), _y'_ e _H._ Hence _y'_ is not in the interior of _P_ which implies that _y 4 P_ ' • D 

**(6.3.3) Remark.** The hypothesis that _P_ be full-dimensional is essential. It is easy to verify that if _P_ is not full-dimensional then for any of the weak problems (2.1.10),...,(2.1.14) we can design an oracle that does not distinguish _P_ from the empty set, since _S(P,—e)_ is empty. □

<!-- page 185 -->

**6.3 Weak and Strong Problems 173** 

**(6.3.4) Remark.** The hypothesis that _P_ be bounded is, on the other hand, not always essential if we extend the definition of the weak versions of our problems appropriately. We illustrate this by the example of the optimization problem. 

The **weak optimization problem for a (not necessarily bounded) polyhedron** _P_ is as follows. Given a vector _c e_ Q<sup>n</sup> and a rational number e > 0, either 

(6.3.5) (i) assert that _S(P,—e)_ is empty, or (ii) find a vector _y e S(P,e)_ such that **_c_**<sup>**_T_**</sup> **_x <c_**<sup>**_T_**</sup> **_y + E_ for all** **_x e S(P,~e) C\_ 5(0,** **_l/e),_ or** (iii) find a vector _z_ such that _j±-z_ e 5(rec(P),e) and _c_<sup>_T_</sup> _z >_ 1. 

**II**<sup>**2**</sup> **II 00** 

To motivate the occurence of the ball 5(0,1/e) in (ii) of (6.3.5) let us point out that the condition _x e_ 5(P,— e) fl 5(0,1/e) can be interpreted as "x is deep in _P_ " in the sense that _x_ is also separated from infinity. It may be instructive to verify that the use of the ball 5(0,1/e) is necessary to maintain the "continuity" of the output as sketched in Chapter 2. 

One can now show similarly as in Theorem (6.3.2) that for full-dimensional, well-described polyhedra weak and strong optimization are polynomially equiv­ alent. One can modify the definitions of weak violation, weak validity, and weak separation in a similar spirit and obtain analogous results. 

Dropping the boundedness assumption for the membership problem with given interior point no modification is needed in the definition, nor in the statement and the proof of part (b) of Theorem (6.3.2). □ 

**(6.3.6) Remark.** The hypothesis in part (b) of (6.3.2) that an interior point of _P_ is given cannot be dropped. Suppose we have a weak membership oracle for a polyhedron _P_ ^ R" (which we do not know) and we know that _P_ has vertex-complexity _In._ We wish to decide whether OeP. Suppose the oracle gives a negative answer whatever we ask. If we ask less than _2_<sup>_n_</sup> questions, then there exists a unit cube _H_ with {0,+l,— l}-vertices containing zero as a vertex whose interior has never been hit by our questions and therefore all the answers given by the oracle have been legitimate for _P = H._ But they were also legitimate for _P =_ conv{x _e H_ | _x_ a vertex of _H,x_ ^ 0}. Thus it is impossible to decide whether 0 **e** _P_ in less than _2_<sup>_n_</sup> calls on the oracle. 

A similar construction can be given to show that even in dimension two it may be necessary to call the oracle a number of times exponential in the given vertex-complexity of the polyhedron. □ 

**(6.3.7) Remark.** In part 4 of the proof of Theorem (6.3.2) showing the equiv­ alence of weak and strong separation the ellipsoid method was used. One may wonder whether a proof with a more elementary rounding trick could be given (as in the other parts of the proof). We will now show that it is just as difficult to derive strong separation from weak separation as it is to derive strong nonemptiness from weak separation. (Note that the latter includes solving a set of linear inequalities and so also linear programming.)

<!-- page 186 -->

**174 Chapter 6. Rational Polyhedra** 

More precisely, we shall show by an elementary construction that if we have an oracle-polynomial algorithm to solve the strong separation problem for full-dimensional well-described polytopes given by some weak separation oracle, then this can be used to solve the strong nonemptiness problem for such convex bodies. 

Let a full-dimensional well-described polytope (P; _n, q>)_ be given by a weak separation oracle. By hypothesis we may as well assume that we have a strong separation oracle for P. Consider the polytope _P'_ c R<sup>w+1</sup> defined by 



Then the weak separation problem for P' can be solved in oracle-polynomial time as follows. 

Let a point _(y_<sup>_T_</sup> _,n)_<sup>_T_</sup> _e_ Q"<sup>+1</sup> and a rational number _3 >_ 0 be given. If _fx <_ 0 then _x„+\_ > 0 is valid for _P'_ and weakly separates _y_ from P'. If _fi >_ 1 then the same holds for the inequality _xn+\_ < 1. If 0 < _fi <_ 1 then we call the strong separation oracle for P with input _-y._ If the oracle concludes that _-y e P_ then we conclude that _(y_<sup>_T_</sup> _,iu)_<sup>_T_</sup> _e S(P',S)._ If the oracle gives a vector _c_ G Q" such that ||c||oo = 1 and _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _-y_ for all _x_ e P then the vector (c<sup>r</sup> ,— _-c_<sup>_T_</sup> _y)/ma.x{l,\^c_<sup>_T_</sup> _y\} =: d_ is a valid output for the weak separation problem for _P'._ 

Apply now the hypothesized strong separation algorithm to test whether the origin is in P'. It of course concludes with "yes" since P ^= 0. Consider those points for which the weak separation oracle for _P'_ has been called. We claim that for at least one of these points the oracle must have concluded that it was "near to P"\ For, otherwise all answers of the oracle would have been legitimate also for the polyhedron 



which however does not contain zero. But, if the answer is that _(y_<sup>_7_</sup> _\n)_<sup>_T_</sup> is "near to P"' then _-y_ € P and so the strong nonemptiness problem for P can be solved. □ 

###### *** 6.4 Equivalence of Strong Optimization and Separation** 

In this section we shall prove one of the fundamental results of this book, namely that for well-described polyhedra (boundedness and full-dimensionality are not assumed) the strong optimization problem and the strong separation problem are equivalent with respect to polynomial time solvability. As a first step, we show that, for well-described polyhedra, strong separation yields strong nonemptiness. 

**(6.4.1) Theorem.** _The strong nonemptiness problem for well-described polyhedra given by a strong separation oracle, can be solved in oracle-polynomial time._ 

**Proof.** I. We first show the existence of a subroutine.

<!-- page 187 -->

175 

6.4 Equivalence of Strong Optimization and Separation 

(6.4.2) _There exists an oracle-polynomial time algorithm_ ELL" _that, for any well-described bounded polyhedron_ (P ;n, _<p) given by a strong separation oracle, either_ 

- (i) _gives a nonzero vector peZ_<sup>_n_</sup> _and a natural number d such that P_ <= _{x_ e Q<sup>n</sup> | _p_<sup>_T_</sup> _x = d}9 or_ 

- (ii) _gives a vector x in P._ 

Indeed, let (P; _n, cp)_ be a well-described bounded polyhedron, given by the strong separation oracle SEP. Let v := _4n_<sup>_2_</sup> _<p,_ which is an upper bound on the vertex-complexity of _P._ Apply the central-cut ellipsoid method (3.2.1) to _P,_ with 





and the given strong separation oracle SEP. If the central-cut ellipsoid method concludes with a vector _y_ such that _y_ e S(P,e), then we next obtain a vector _x_ in _P_ by applying the simultaneous diophantine approximation algorithm to _y._ With this algorithm we find an integer vector _p eZ_<sup>_n_</sup> and an integer _q_ such that 



The vector _x_ := - • _p_ belongs to _P_ by Lemma (6.2.7). (In fact, if the centralcut ellipsoid method concludes that _y e_ S(P,£), then _y_ itself is in _P,_ since the separation oracle is strong.) 

The other possible outcome is an ellipsoid _E = E(A,d),_ with volume at most e, and containing P. Hence 



where _Vn_ denotes the volume of the n-dimensional unit ball. (Recall that _Vn > n~\)_ 

Now we can find a vector _u_ with _u_<sup>_T_</sup> _Au < 2_<sup>20nv</sup> , IMU = 1 as follows. (Comment: we could find such a vector by computing an eigenvector belonging to the smallest eigenvalue of _A._ However, to avoid discussions on polynomiality and rounding, we describe a different method.) By (6.4.3), 



and hence the largest eigenvalue of _A'_<sup>_1_</sup> is at least _2_<sup>_12n_</sup> _\_ Therefore, tr^"<sup>1</sup> ) > _2_<sup>_22m_</sup> (as _A~_<sup>_l_</sup> is positive definite). We may assume without loss of generality that the maximum element of the main diagonal of _A'_<sup>_1_</sup> is in position (1,1). Then 



Let _v_ be the first column of _A~\_ and let _u_ := _\ • v._ Then

<!-- page 188 -->

###### **176 Chapter 6. Rational Polyhedra** 

Moreover, _u\_ = _(A~_<sup>_x_</sup> _)\\/X =_ 1, and hence ||«||oo = 1 (as _A~_<sup>_l_</sup> is positive definite). Thus we have found the desired u, with, without loss of generality, _u\_ = 1. Let _P_ := _u_<sup>_T_</sup> _a._ Then for each _x_ in P (using the Cauchy-Schwarz inequality (6.4.4), and the fact that P c _E):_ 



With the simultaneous diophantine approximation algorithm (5.3.19) applied to MI, ..., w„, _ji_ we can find an integral vector _p_ = (pi,..., p„)<sup>r</sup> and integers <i and _q_ such that 





Then _p_ =£ 0, as pi > 1, since 



as wi = 1. For each vertex _x_ in P (cf. (6.4.5)), we have 



However, as _p_ and d are integer, and _x_ has encoding length at most v, _p_<sup>_T_</sup> _x — d_ is a rational number with denominator at most 2<sup>V</sup> . Hence p<sup>r</sup> x = _d_ for all vertices _x_ of P, and hence for all vectors JC in P. 

It is easily checked that the above procedure is an oracle-polynomial time algorithm. 

II. The algorithm ELL" is a subroutine for the following algorithm, which is almost as required by the theorem, except for the restriction to bounded polyhedra. 

(6.4.6) _There exists an oracle-polynomial time algorithm_ ELL' _that solves the strong nonemptiness problem for well-described polyhedra given by a strong separation oracle._ 

Indeed, let (P; n, _cp)_ be a well-described polyhedron, given by a strong separa­ tion oracle SEP. Let v := _4n_<sup>_2_</sup> _(p._ We apply the following iteration step repeatedly, starting with _k =_ 0. Suppose we have found linearly independent integer vectors ci, ..., _Ck_ and integers _d\9_ ..., _dk_ such that

<!-- page 189 -->

6.4 Equivalence of Strong Optimization and Separation 

177 

Without loss of generality, assume that we can write 



where _C\_ is a nonsingular matrix of order _k._ Let 



If fc = n, then _C^_<sup>_l_</sup> _d_ is the only possible vector in P. By giving this vector to the separation oracle, we see whether P is empty. So let _k < n._ 

Let the polyhedron _Pk_ be the projection of P arising by forgetting the first _k_ coordinates, i. e., 



By (6.4.7), j/ e P* if and only if _{{C^d - C^_<sup>_l_</sup> _C2y)_<sup>_T_</sup> _,y_<sup>_T_</sup> _)_<sup>_T_</sup> _e_ P. Moreover, all vertices of _Pk_ have encoding length at most v. 

We describe a strong separation oracle SEP^ for _Pk._ If w e Q"~* is given, apply SEP to the vector 



If SEP answers that _z_ is in P, then w belongs to P*. If SEP gives a vector a such that _a_<sup>_T_</sup> _x < a_<sup>_T_</sup> _z_ for all x in P, decompose _a_<sup>_T_</sup> _= (aj,aj),_ with _a\_ and _a2_ vectors of length _k_ and _n — k9_ respectively. Then 



for all _y_ in Pfc, and SEP* gives the vector a2 - (flfCf<sup>l</sup> C2)<sup>r</sup> as answer. 

Now apply the algorithm ELL" of Part I to the well-described polytope (Pk;n-/c,3n<sup>2</sup> v), with the strong separation oracle SEP*. Then ELL" will produce one of the following two answers (i), (ii). 

- (i) ELL" gives a nonzero integral vector _ck+l e TL_<sup>_nk_</sup> and an integer _dk+\_ such that _Pk^{ye_ Q""* | _c_<sup>_T_</sup> _k+{_<sup>_y_=</sup><sup>_d_</sup> _k+x_<sup>_)._</sup> 

   - (Defining c[+1 := (0, ..., 0,c[+1) e Z<sup>n</sup> , we have P c {* e Q" | c[+1x = 4+i}, and therefore we can start the iteration anew, with _k_ replaced by _k_ + 1.) 

- (ii) ELL" gives a vector y in _Pk._ (Then the algorithm ELL' will give the vector ((Cf<sup>1</sup> */- _C^_<sup>_x_</sup> _C2y)_<sup>_T_</sup> _,y_<sup>_T_</sup> _)_<sup>_T_</sup> as an element of P.) 

This describes the algorithm ELL'.

<!-- page 190 -->

###### **178 Chapter 6. Rational Polyhedra** 

Note that throughout the iterations the vertex-complexities of the polyhedra _Pk_ remain uniformly bounded by v, and thus, the encoding lengths of the _c{_ and _di_ are uniformly bounded by a polynomial in v. This implies that the running time of the whole algorithm is oracle-polynomially bounded. 

III. Finally, the unbounded case is easily reduced to the bounded case. If a well-described polyhedron _(P_ ; _n, cp)_ is given let 



Then _P_ =£ 0 if and only if _P' ^_ 0, by Lemma (6.2.4). Moreover, a separation oracle for _P_<sup>_f_</sup> is easily derived from a separation oracle for _P._ So applying ELL' to the well-described bounded polyhedron _(P';n,5n_<sup>_2_</sup> _(p)_ gives the required result. □ 

**(6.4.8) Lemma.** _The strong separation problem for_ rec(P), _where_ (P _;n, cp) is a well-described polyhedron given by a strong separation oracle, can be solved in oracle-polynomial time._ 

**Proof.** By Theorem (6.4.1) we can solve the strong nonemptiness problem for _P_ in oracle-polynomial time. If _P_ is empty, then rec(P) = {0} and the strong separation problem for rec(P) is trivial. 

Suppose that we find a point _XQE P._ Then let _y_ e Q<sup>n</sup> be a given point. Define 



and call the strong separation oracle for _P_ with input xo + _Ny._ 

First, if the separation oracle for _P_ gives a vector _c_ e Q<sup>n</sup> such that _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _(xo + Ny)_ for all x e _P,_ then for all z e rec(P), c<sup>r</sup> (x 0 _+ Nz) < c_<sup>_T_</sup> _(xo+Ny)_ and so _c_<sup>_T_</sup> _z < c_<sup>_T_</sup> _y._ Thus _c_ is a valid strong separation for rec(P) and _y._ 

Second, suppose that the separation oracle for P confirms that xo + _Ny_ is in P. We show that _y_ is in rec(P). To this end, let _a_<sup>_T_</sup> _x_ < a be a valid inequality for P of encoding length at most _cp._ Then in particular we have 



or 



Here _a_<sup>_T_</sup> _y_ is a rational number with denominator at most 2<sup>(iH</sup> ~^ while the right hand side is at most 



Hence _a_<sup>_T_</sup> _y <_ 0 which shows that _y_ e rec(P). _O_ 

We are now prepared to prove one of the main theorems of this book.

<!-- page 191 -->

**6.4 Equivalence of Strong Optimization and Separation** 

**179** 

**(6.4.9) Theorem.** _Any one of the following three problems:_ 

- _strong separation,_ 

- _strong violation,_ 

- _strong optimization,_ 

_can be solved in oracle-polynomial time for any well-described polyhedron given by an oracle for any of the other two problems._ 

**Proof.** I. Suppose first that (P; _n, cp)_ is given by a strong separation oracle. To show that the strong optimization problem is solvable in oracle-polynomial time, let _c_ e <Q<sup>W</sup> be a vector. 

Run the algorithm of Theorem (6.4.1). If it concludes that P is empty, then we are done. Suppose it finds a point _x0 e P._ 

Next we run the strong nonemptiness algorithm of Theorem (6.4.1) for rec(P)H _{x_ | _c_<sup>_T_</sup> _x_ = 1} using the strong separation algorithm for rec(P) given by Lemma (6.4.8). If it gives a vector _z_ e rec(P) _0 {x_ | _c_<sup>_T_</sup> _x =_ 1} then the optimization algorithm asserts that _z e_ rec(P) and _c_<sup>_T_</sup> _z >_ 1. Otherwise we know that _c_<sup>_T_</sup> _x_ is bounded on P from above - in fact _c_<sup>_T_</sup> _x < N,_ where 



Define 



For every rational _y_ we can decide in oracle-polynomial time whether the poly­ hedron 



is empty by Theorem (6.4.1). So by binary search we can find a rational number _y e [c_<sup>_T_</sup> _x0,N]_ such that _Py_ is nonempty but _Py+£_ is empty. By the method of continued fractions find a rational number _r_ = _p/q_ such that 



We claim that 

max{c<sup>r</sup> x | _x e_ P} = r. 

In fact, the left hand side is a rational number _s/t_ with 0 < _t < N_ and with 

Hence 

**D** **_S,_ 1 1 - - - < < —.** _q t Nq qt_ 

Thus _p/q = s/t._ Now the strong nonemptiness algorithm applied to _Pr_ gives a vector _y e P_ maximizing _c_<sup>_T_</sup> _x_ on P.

<!-- page 192 -->

###### **180 Chapter 6. Rational Polyhedra** 

II. Obviously, a strong optimization oracle for P yields an oracle-polynomial strong violation algorithm for P. 

III. Suppose we have a strong violation oracle for (P;n, _cp)._ We are going to design a strong separation algorithm for _P._ Consider (the so-called y-polar of _P)_ 

_Q_ :={(2<sup>r</sup> ,l)<sup>r</sup> eR"<sup>+ 1</sup> | _z_<sup>_T_</sup> _x < X_ forallxeP}. 

Then (<2;n-f l,4n<sup>2</sup> <p + 3) is a well-described rational polyhedron. Moreover, the strong violation oracle for _P_ yields a strong separation algorithm for _Q._ By parts I and II this yields a strong violation algorithm for _Q_ which in turn yields a strong separation algorithm for _P_ . 

We leave it to the reader to check that all the above algorithms are oraclepolynomial. □ 

(6.4.10) Remark, (a) It is clear that if the polyhedron is not full-dimensional then a strong membership oracle is not sufficient to solve any of the three equivalent problems mentioned in Theorem (6.4.9) in oracle-polynomial time. Similarly, for unbounded polyhedra a strong validity oracle does not yield oraclepolynomial algorithms for these other problems. 

(b) In the special case where _P_ is a cone, the strong violation problem for _P_ is obviously the same as a strong separation problem for the polar cone _P*._ So a strong separation algorithm for _P_ yields a strong separation algorithm for **_P\_ □** 

(6.4.11) Remark. In case we know in advance that the well-described polyhedron _(P;n,cp)_ is nonempty, the algorithm described in the proof of Theorem (6.4.1) works even if we replace the strong separation oracle for _P_ by the following weaker separation oracle: Given _y e_ Q", the oracle may conclude that _y e_ P, or it may provide a vector _c e_ Q" such that _c_<sup>_T_</sup> _y > c_<sup>_T_</sup> _x_ for all _x e_ P, and such that in case _y_ £ P, _c_<sup>_T_</sup> _y > c_<sup>_T_</sup> _x_ holds for all _x e P._ So the oracle may provide us with a "separating hyperplane" even if _y_ e P. This implies that for nonempty well-described polyhedra we can relax the strong separation oracle in Theorem (6.4.9) similarly. This technical variation will play an important role in Chapter 10. □ 

At this point we want to remark that Theorem (6.4.9) yields Khachiyan's result on the polynomial time solvability of linear programming problems. We should not go on without mentioning that this result, in fact, was the starting point of most of the research presented in this book. 

(6.4.12) Theorem. _For any A e_ Q<sup>mxn</sup> , _b e_ Q"<sup>1</sup> , _and_ ceQ", _the linear program_ 



_can be solved in polynomial time._

<!-- page 193 -->

**6.5 Further Problems for Polyhedra 181** 

**Proof.** The strong separation problem for P := {x | _Ax < b]_ can be solved trivially in polynomial time by checking whether a given vector _y_ e Q" satisfies _Ax < b_ or not. So the strong optimization for _P_ can be solved in polynomial time by Theorem (6.4.9). □ 

This result was extended to convex quadratic programming by KHACHIYAN, KOZLOV and TARAZOV (1980). 

###### ***6.5 Further Problems for Polyhedra** 

There are many other algorithmic problems concerning polyhedra which one often encounters. In this section we show that many of these problems (finding the dimension, the affine hull, a vertex, dual solutions to linear programs etc.) can be solved in oracle-polynomial time given an oracle for one of the three equivalent basic problems discussed in Theorem (6.4.9). First we settle some of these problems for polytopes. 

**(6.5.1) Lemma.** _There exists an oracle-polynomial time algorithm that, for any nonempty, well-described poly tope (P_ ; n, _cp) given by a strong optimization oracle, finds a vertex of P._ 

**Proof.** Find successively 



**(6.5.2) Remark.** If we want to find an optimum vertex solution of the optimiza­ tion problem max{c<sup>r</sup> x | x e P}, where P is a polytope, then we can find first the optimum value _y_ and then find a vertex of the polytope P f! {x | _c_<sup>_T_</sup> _x = y}._ A more direct way is to "perturb" the objective function, i. e., replace _c_ by _c_ := _c_ + (e,e<sup>2</sup> , ..., _e_<sup>_n_</sup> _)_<sup>_T_</sup> where _e_ is small enough, such that the optimum of _c_<sup>_T_</sup> _x_ over x e P is attained at a single vertex of P that also maximizes _c_<sup>_T_</sup> _x_ over P. 

Another application of the perturbation idea is the following one solving a multiobjective linear programming problem. Suppose we have a strong op­ timization oracle for P and let _c,c_ **e** Q". Let _F_ be the face of points of P maximizing _c_<sup>_T_</sup> _x_ over P. Then we can maximize the objective function _c_<sup>_T_</sup> _x_ over _F_ by maximizing the objective function _(c + ec)_<sup>_T_</sup> _x_ over P for an appropriately small e > 0. d 

The following lemma is due to EDMONDS, LOVASZ and PULLEYBLANK (1982):

<!-- page 194 -->

182 Chapter 6. Rational Polyhedra 

**(6.5.3) Lemma.** _There exists an oracle-polynomial time algorithm that, for any nonempty, well-described poly tope (P_ ; _n, (p) given by a strong optimization oracle, determines the afhne hull of P. Specifically, the algorithm finds affinely independent vertices VQ,V\,_ ..., _Vk ofP and linearly independent equations c\x = yu ..., c_<sup>_T_</sup> _n_<sup>___</sup> _k_<sup>_x_=</sup><sup>_y_</sup> _n_<sup>___</sup> _k_<sup>_valid for P._</sup> 

Note that such vertices and equations necessarily satisfy 

aff(P) = aff({i>0, n »k}) = { ^ R " | _cjx_ = _yi9 i_ = 1, ..., _n - k}._ 

**Proof.** First find any vertex _vo_ of _P_ with the algorithm of Lemma (6.5.1). 

Suppose we have found affinely independent vertices _vo,_ ..., _vi (i >_ 0) of _P_ and linearly independent equations _cfx = y\, ..., cjx = yj (j >_ 0) valid for _P._ In the beginning we have _i =_ 0, _j =_ 0. If _i +j < n_ then we find a basis of the subspace orthogonal to aff({i;o, ..., t?f}) and pick any element _c_ of it linearly independent from _c\, ._ .., _c}._ Determine a vertex _v_<sup>_r_</sup> maximizing _c_<sup>_T_</sup> _x_ over _P_ and a vertex _v"_ minimizing _c_<sup>_T_</sup> _x_ over _P._ If _c_<sup>_T_</sup> _v' = c_<sup>_1_</sup> _v"_ then we set c;-+i := _c_ and y7+i := _c_<sup>_T_</sup> _v_<sup>_r_</sup> _._ If _c_<sup>_T_</sup> _v' > c_<sup>_T_</sup> _v"_ then at least one of _v_<sup>_r_</sup> and _v"_ is not in arT({i>o, . • •, t;,-}) and we can choose this vertex as i?f+i. 

As soon as _i+j_ = _n_ we are finished. □ 

**(6.5.4) Remark,** (a) Note that the encoding length of the equations _cjx — y\_ found in (6.5.3) is bounded by a polynomial in _<p_ and _n._ (b) Lemma (6.5.3) also immediately yields the dimension of P. Moreover, 



is a point in the relative interior of _P_ . □ 

It is now easy to extend the results above to the case of general polyhedra. 

**(6.5.5) Theorem.** _There exists an oracle-polynomial time algorithm that, for any nonempty, well-described polyhedron (P_ ; _n, q>) given by a strong optimization ora­ cle, determines a system of linearly independent equations cfx = y\, ..., c^x = ym such that_ 

aff(P) = _{x G_ R" | _c[x_ = _yu_ ..., _c_<sup>_T_</sup> _m_<sup>_x_=</sup><sup>_y_</sup> _m_<sup>_}_</sup> 

_and a system of affinely independent points VQ,V\, ..., vn-m such that_ 



_Moreover, the algorithm constructs a point in the relative interior of P._ 

**Proof.** Find such a system (resp. point) for 



using the algorithm of Lemma (6.5.3) (resp. Remark (6.5.4) (b)).

<!-- page 195 -->

6.5 Further Problems for Polyhedra 183 

**(6.5.6) Theorem.** _There exists an oracle-polynomial time algorithm that, for any nonempty well-described polyhedron (P ;n,cp) given by a strong separation oracle, finds linearly independent vectors spanning the lineality space of P._ 

**Proof.** By Lemma (6.4.8) we can solve the strong separation problem for rec(P) and hence also for lineal _(P)_ = rec(P)D(-rec(P)) in oracle-polynomial time. The result then follows from Theorem (6.5.5). □ 

**(6.5.7) Theorem.** _There exists an oracle-polynomial time algorithm that, for any nonempty well-described polyhedron (P_ ; n, _cp) given by a strong optimization oracle, finds a vector contained in some minimal face ofP. In particular, ifP is pointed the algorithm obtains a vertex._ 

**Proof.** Without loss of generality we may assume that _P_ is pointed; for otherwise we can replace _P_ by _P_ D (lineal(P))<sup>1</sup> . By Lemma (6.4.8), Remark (6.4.10) (b) and Theorem (6.5.5) we find a vector _c_ in the interior of (rec(P))*. Then the face of P maximizing _c_<sup>_T_</sup> _x_ over P is a polytope, and we can find a vertex of it by Lemma (6.5.1). □ 

**(6.5.8) Theorem.** _There exists an oracle-polynomial time algorithm that, for any given well-described polyhedron_ (P ; _n, cp), specified by a strong separation oracle, and for any given vector xo_ e _P, solves the strong separation problem for the smallest face ofP containing XQ._ 

**Proof.** Let 



Then the strong separation problem for _Q_ can be solved in oracle-polynomial time, since the strong violation problem for P can be solved in oracle-polynomial time by Theorem (6.4.9). Thus we can find a point _(c_<sup>_T_</sup> _,y)_<sup>_T_</sup> in the relative interior of _Q._ Then the minimal face containing _xo_ is 



for which the strong separation problem is trivially solvable. □ 

**(6.5.9) Corollary.** _There exists an oracle-polynomial time algorithm that, for any well-described polyhedron (P ;n, cp) given by a strong separation oracle, and for any c e_ Q<sup>n</sup> , _either_ 

- (i) _finds a system Cx = d such that {xeJR._<sup>_n_</sup> _\Cx = d) is a minimal face of the face of optimum solutions ofmaxc_<sup>_T_</sup> _x, xeP, or_ 

- (ii) _asserts that P is empty or that c_<sup>_T_</sup> _x is unbounded over P. O_ 

**(6.5.10) Corollary.** _There exists an oracle-polynomial time algorithm that, for any well-described polyhedron (P_ ; _n, cp) given by a strong separation oracle, and for any two rational vectors xux2e P, decides whether x\ and x2 are vertices of P, and if this is so, whether x\ and x2 are adjacent on P._ □

<!-- page 196 -->

184 Chapter 6. Rational Polyhedra 

Next we prove an algorithmic version of Caratheodory's theorem. 

**(6.5.11) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-described polyhedron (P;n,cp) given by a strong optimization oracle and for any rational vector yo e P, finds affinely independent vertices_ xo, .. _.,_ x& _of P and positive rational numbers_ Ao, ..., _h with 10_ -f _X\_ -f ... + _h =_ 1 _such that_ y0 = /lo*o + • • • + _h*-k-_ 

**Proof.** By the algorithms described in Theorems (6.5.8) and (6.5.7) we first find a vertex xo of the smallest face Fo of _P_ containing _y._ If _yo =_ xo we are done. 

If y0 ^ *o then draw a semifine starting at _xo_ through yo and let yt be the last point on this semifine contained in _P._ Similarly as above we find a vertex xi of the smallest face _F\_ of _P_ containing yi, and so on. If y„ F„ _xt_ are found and y, ^ *;, we draw the semifine starting in x, through y, and determine the last point, say y,+i of this semifine contained in _P._ Let x,-+i be any vertex of the smallest face F/+i of _P_ containing _yi+\._ The procedure stops if x, = y,. 

Since for all _i >_ 0, y, _& Fi+i_<sup>afl</sup> d<sup>s o</sup><sup>_x_</sup> _t 4 Ft+i_ t><sup>ut</sup> ^/-Hi?xi+25--- e _Fi+\,_ the vectors xo,xi,... are affinely independent. Hence the procedure stops in _k < n_ steps. Clearly, yo e conv{xo, xi, ..., x*}. Since xo, ..., xjt are affinely independent, the _X{_ can be found by elementary linear algebra. 

Since each vector y/ is the unique point of intersection of affine subspaces spanned by yo and vertices of _P_ the encoding length of y, can be bounded by a polynomial of _n_ and _cp._ □ 

**(6.5.12) Corollary.** _There exists an oracle-polynomial time algorithm that, for any well-described, pointed, convex polyhedral cone (P ;n, cp) given by a strong optimization oracle and for any rational vector yo_ e _P, finds linearly independent vectors_ xi, ..., _Xk contained in extremal rays ofP such that yo = x\_ 4-... + Xfe. 

**Proof.** We may assume that yo ^ 0. By Remark (6.4.10) and Theorem (6.5.5) we can find in oracle-polynomial time a vector _c_ in the interior of the polar cone _P\_ Then 



is a polytope containing yo- By Theorem (6.5.11) we can find affinely independent vertices _v\9 ...,Vk_ and positive rationals _k\,_ •.., _h_ such that _X\ +_ ... + _^_ = 1 and yo = _k\v\ +.._ . + _kkVk-_ Take x,- := /l^,-, _i =_ 1, ..., _k._ D 

**(6.5.13) Corollary.** _There exists an oracle-polynomial time algorithm that, for any well-described, pointed polyhedron (P \n,<p) given by a strong optimization oracle and for any rational vector yo_ e _P finds the following:_ 

- (i) _vertices_ xo, _...,xt,t> 0, ofP,_ 

- (ii) _positive rationals_ Ao, _Au •••> h with h_ + • • • + _h_ = 1, 

- (iii) _vectors yu ..., ys> s > 0, in extremal rays of_ rec(P) _such that_ xi — xo, ..., _Xt — xo,yu ■-, ys are linearly independent and_ 

yo = >*o*o +... + _Xtxt + y\+... + y8._

<!-- page 197 -->

**6.5 Further Problems for Polyhedra 185** 

**Proof.** Consider the set 

_C_ :={(Ax<sup>r</sup> ,A)<sup>r</sup> GR"<sup>+1</sup> |xGP}U{(x<sup>r</sup> ,0)<sup>r</sup> eR"<sup>+ I</sup> |xGrec(P)}. 

Then it is well-known that _C_ is a pointed polyhedral cone (sometimes called the **1-homogenization** of _P)_ whose extremal rays are generated by the vectors _(v_<sup>_T_</sup> _, \)_<sup>_T_</sup> where _v_ is a vertex of _P_ and by _(e_<sup>_T_</sup> _,0)_<sup>_T_</sup> where _e_ is a nonzero vector in an extremal ray of rec(P). The optimization problem for _C_ is easily reduced to the optimization problem for _P_ . 

Thus we can apply Corollary (6.5.12) to _(y£9_ l)<sup>r</sup> e C, which gives the required decomposition. □ 

The case of nonpointed polyhedra _P_ can be reduced to the pointed case by intersecting _P_ with an affine subspace that contains y0 and is orthogonal to the lineality space of _P_ . The results are somewhat tedious to formulate and therefore omitted. 

Now we turn to the problem of finding "dual" solutions to the "linear program" max{c<sup>r</sup> x | x e P}, where P is a nonempty polyhedron given by a strong separation oracle and where the maximum exists. Since no system defining P is given explicitly, the set of dual variables is not well-defined. To begin with, let us consider every inequality valid for P as a constraint and define accordingly an **optimum dual solution** as an assignment of positive scalars Ai, ..., _Ik_ to a finite number of valid inequalities _a[x < oc\,_ ..., _a[ < (Xk_ such that _X\a\_ -f... -f Afctf/c = _c_ and _X\cc\_ -f... + _Xk&k_ = max{c<sup>r</sup> x | x e P}. If _a\,_ ..., _a^_ are linearly independent we call the optimum dual solution **basic.** An optimum dual solution in this general sense can be found trivially by setting _X\_ := 1, _a\ := c,_ and _oc\_ := max{c<sup>r</sup> x | x _e_ P}. To get nontrivial results we shall restrict the family of valid inequalities to be considered. 

Two ways of doing this seem meaningful for our purposes: We restrict the valid inequalities _ajx <_ a< to such inequalities where _ax_ is an output of the strong separation oracle, or to inequalities in a standard representation of P - see Section 0.1 - where each equation is considered as a pair of inequalities. In the first case we shall say that the dual solution is an **optimum dual solution with oracle inequalities,** in the second that it is an **optimum standard dual solution.** 

**(6.5.14) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-described polyhedron_ (P ;«, _cp) given by a strong separation oracle and for any c e_ Q", _either_ 

(i) _finds a basic optimum standard dual solution, or_ 

- (ii) _asserts that the dual problem is unbounded or has no solution._ 

**Proof.** First we run the algorithm of Corollary (6.5.9) with input P and _c._ If it asserts that P is empty or _c_<sup>_T_</sup> _x_ is unbounded over P we can assert that the dual problem is unbounded or has no solution. So we may assume that max{c<sup>r</sup> x | x _e_ P} exists. We set _y_ := max{c<sup>r</sup> x | x e P} and assume, to begin with, that P is full-dimensional. Consider the polyhedral cone

<!-- page 198 -->

###### **186 Chapter 6. Rational Polyhedra** 

Since P is full-dimensional, _Q_ is pointed. Moreover, _(c_<sup>_T_</sup> _,y)_<sup>_T_</sup> _e Q._ Thus by Corollary (6.5.12) we can find linearly independent vectors _(a{, a\)_<sup>_T_</sup> ', ..., _{a[, <Xk)_<sup>_T_</sup> contained in extremal rays of _Q_ such that _a\_ +... 4- a* _= c_ and ai -h... + a& = y. It is easy to see that every extremal ray of _Q_ either determines a facet of P or is generated by (0,0, ..., 0, l)<sup>r</sup> . Because of the definition of _y_ this latter ray does not occur. 

Assume now that _P_ is not full-dimensional. Choose a vector _p e P._ We first determine the afflne hull of _P_ via Theorem (6.5.5). Then we can find Co and Go such that _c =_ Co + _OQ, CQ_ is in the linear space _L =_ aff(P) — _{p},_ and ao is orthogonal to L. _P_ — {p} is a full-dimensional polyhedron in _L._ Using the method described above we find a basic optimum standard dual solution for max{c^x | _x e P — {p}}._ This basic optimum dual solution together with the equations from (6.5.5) yield the desired dual solution. □ 

Now we want to find dual solutions with inequalities that are outputs of the separation oracle. However, such a dual solution does not always exist, not even in the full-dimensional case. For instance, if _c_<sup>_T_</sup> _x < y_ defines a facet of P, then the existence of a dual solution as above would imply that a positive multiple of _c_ would occur as an output of the separation oracle. This cannot be expected in general, as for any input _y $ P_ to the separation oracle there is enough play in it to give as output a separating hyperplane not parallel to any facet. But if we know in advance an upper bound _cp_ on the encoding length of the vectors returned by the separation oracle (which is the usual case in our combinatorial applications) we can find a dual solution in the above sense, even if P is not full-dimensional. 

**(6.5.15) Lemma.** _There exists an oracle-polynomial time algorithm that, for any vector c_ e Q<sup>n</sup> _and for any well-described polyhedron_ (P ; n, _cp) given by a strong separation oracle where every output has encoding length at most cp, either_ 

(i) _finds a basic optimum dual solution with oracle inequalities, or_ 

(ii) _asserts that the dual problem is unbounded or has no solution._ 

**Proof.** We first check whether P is empty or _c_<sup>_T_</sup> _x_ is unbounded over P with the algorithm of Corollary (6.5.9). If one of these cases occurs we assert (ii). 

Otherwise, let _<p'_ := _6n_<sup>_2_</sup> _cp._ We apply the ellipsoid method of Theorem (6.4.9) to _(P;n,cp_<sup>_f_</sup> _)_ with the given separation oracle to find _y_ := max{c<sup>r</sup> x | _x_ e P}. Let _b\,_ ..., _b^_ be the outputs of the separation oracle that occured during the execution of the ellipsoid method. Now we can find, again with the ellipsoid method, rational numbers /?i, ...,ftv such that _fo_ = _max{bfx_ | _x e_ P}. Let _P' :==_ {x e R" | _b{x <_ /?i, ..., _bjjx <_ /?#}. Then _P'_ has facet-complexity at most _cp_<sup>_r_</sup> _._ Let _y_<sup>_f_</sup> = max{c<sup>r</sup> x | _x e_ P'}. We claim that _y — y_<sup>_f_</sup> _._ 

Since P £ _p'_ we know that _y < y_<sup>_r_</sup> _._ On the other hand, if the ellipsoid method concludes that _y = max{c_<sup>_T_</sup> _x \ x e P}_ only using the inequalities _bfx < Pi, ...ybftX < fin_ and the fact that P has facet-complexity at most _cp',_ it necessarily has to conclude that _y_ = _max{c_<sup>_T_</sup> _x \ x e P'}_ when applied to _(P',n,(p_<sup>_f_</sup> _)._ So _y_ = / .

<!-- page 199 -->

**6.5 Further Problems for Polyhedra 187** 

Now 

maxc<sup>r</sup> x _b[x <_ ft 

_blx_ <fty 

is an explicitly given linear program for which we can find a basic optimum solution of the (explicitly given) dual program 

min{7ii/?i _+... + nNpN_ | 7Ci, _...,nN >0,nibi+... + nNbN = c]_ 

with the ellipsoid method. This is a basic optimum dual solution with oracle inequalities for the original problem as required. □ 

Now we show that any strong separation oracle for (P ; _n, cp)_ can be modified to a strong separation oracle that always gives facet defining inequalities or implicit equalities as output. More precisely, we can derive a strong facet-separation oracle in the following way. 

**(6.5.16) Theorem.** _The following problem can be solved in oracle-polynomial time for any well-described polyhedron (P;n,<p) given by a strong separation oracle:_ 

_Given y e_ Q<sup>w</sup> , _decide whether y is in P_ . _Ify is not in_ P, _find a valid inequality a_<sup>_T_</sup> _x < a such that a_<sup>_T_</sup> _y > a and_ P D {x | _a_<sup>_T_</sup> _x_ = a} _is a facet of? or is equal to P itself_ 

_Moreover, if the outputs of the strong separation oracle have encoding length at most cp, we can require that the output vector_ a _is an output of the oracle itself_ **Proof.** We may assume that P is nonempty. Call the separation oracle with the given _y e_ Q". If it concludes that _y_ is in P we are done. 

Suppose it returns a vector C G Q " such that _c_<sup>_T_</sup> _x < c_<sup>_T_</sup> _y_ for all x e P. Determine _y_ := max{c<sup>r</sup> x | x e P}. Then _c_<sup>_T_</sup> _x < y_ is a valid inequality and so by Theorem (6.5.14) we can find valid inequalities _a[x < OL\,_ ..., _a[x < ak_ such that P fl {x | _ajx_ = a,} is either P itself or a facet of P and such that _a{_ +... + _ak =c_ and ai + ... + a* < _y < c_<sup>_T_</sup> _y._ Hence for at least one _i e_ {1, ..., _k}_ we have a,- < _aTy_ and hence for every x e P, _ajx <_ a, < _ajy._ 

Suppose now that the outputs of the separation oracle have encoding length at most _cp._ Then by the above we can find a valid inequality _a_<sup>_T_</sup> _x <_ a violated by _y_ such that P fl {x | _a_<sup>_T_</sup> _x_ = a} is equal to P or is a facet of P. Then with Lemma (6.5.15) we can find valid inequalities _bfx <_ ft, ...,fr[x < ft and positive rationals 7ri, ..., _nk_ such that _n\b\+... + nkbk = a_ and rcift +... + _nkPk_ = a and such that each _bt_ occured as output of the separation oracle. Clearly, as _a_<sup>_T_</sup> _y >_ a, there exists an _i e_ {1, ..., _k}_ with _bjy >_ ft. Now again, P fl {x | _bjx_ = ft} is equal to P or is a facet of P, since P H {x | _a_<sup>_T_</sup> _x = ex.}_ c p n {x | _bjx =_ ft}. □ 

Using Theorem (6.5.16) we can strengthen Lemma (6.5.15) so that the positive dual variables correspond to facet-defining inequalities and implicit equalities only.

<!-- page 200 -->

###### **188 Chapter 6. Rational Polyhedra** 

**(6.5.17) Theorem.** _There exists an oracle-polynomial time algorithm that, for any vector c e_ <Q" _and for any well-described polyhedron (P_ ; n, _(p) given by a strong separation oracle where every output has encoding length at most cp, either_ 

- (i) _finds a basic optimum dual solution with oracle inequalities such that each inequality defines either a facet or an implicit equation ofP, or_ 

- (ii) _asserts that the dual problem is unbounded or has no solution._ 

**Proof.** Combine Lemma (6.5.15) and Theorem (6.5.16). 

□ 

Analogously to the results in Section 4.7, various operations on polyhedra preserve the existence of polynomial time algorithms: 

**(6.5.18) Exercise.** _Let (P ;n,<p) and (Q',n,xp) be well-described polyhedra given by strong separation oracles. Prove that the strong separation (optimization, violation) problem is solvable in oracle-polynomial time for each of the following well-described polyhedra:_ 

(a) _(P nQ;n9msix{(p,y)})f_ 

- (b) (P+e;n,24n<sup>4</sup> ((? + T/;)), 

- (c) (conv(P U 0;n, 12n<sup>4</sup> max{(/>,ip}), 

- (d) _(P*;nAn_<sup>_2_</sup> _cp),_ 

- (e) (bl(P);«,4nV), 

- (f) (abl(P);n,4n<sup>2</sup> (p). 

□ 

Finally let us turn to a special nonlinear optimization problem. The problem of minimizing a convex function can also be solved in a strong version for rational polyhedra. A **polyhedral** (or **piecewise linear) function** is a function which is the maximum of a finite number of linear functions. We say that the encoding length of a polyhedral function is at most _*¥_ if each of these linear functions has encoding length at most<sup>_y_</sup> _¥._ 

**(6.5.19) Theorem.** _The following problem can be solved in oracle-polynomial time:_ 

**Input:** _A well-described polyhedron (P ;n,(p) given by a strong separation oracle and a polyhedral function f_ : Q" -> Q _of encoding length at most_ *F _given by an oracle that for any_ x e Q " _returns f(x)._ 

**Output:** _A vector x*_ e _P minimizing f over P._ 

**Proof.** Exercise. 

□ 

##### ***6.6 Strongly Polynomial Algorithms** 

The ellipsoid method solves linear programs in polynomial time. This means that it solves any given LP-problem 

max{c<sup>r</sup> x | _Ax < b}_ 

in at most _p((A,b,c))_ binary operations, for some polynomial _p._ Although such an algorithm is by definition "efficient", it can have some drawbacks. In the

<!-- page 201 -->

**6.6 Strongly Polynomial Algorithms 189** 

ellipsoid method the encoding lengths of the input numbers influence the number of arithmetic steps to be performed. This does not conflict with the definition of polynomiality, but it would be nicer, if the encoding lengths of the input numbers only influenced the numbers to which these arithmetic operations are applied and if the number of arithmetic operations could be bounded polynomially by the problem dimensions (i. e., by the number of rationals in the input). An algorithm with these properties is called strongly polynomial (see Section 1.3). More precisely, an algorithm is **strongly polynomial** if: 

- (a) it consists of the (elementary) arithmetic operations: 

   - addition, subtraction, comparison, multiplication and division; 

- (b) the number of times such operations are performed is polynomially bounded in the dimension of the input; 

- (c) the encoding lengths of the numbers occurring during the algorithm are polynomially bounded in the encoding length of the input. 

MEGIDDO (1983) showed that any linear program with _n_ variables and _m_ con­ straints, such that each of the constraints, and the objective function, has at most two nonzero coefficients, can be solved in _0(mn_<sup>_3_</sup> log _n)_ arithmetic operations. Another interesting result was obtained by TARDOS (1985, 1986), who showed that any linear program max{c<sup>r</sup> x _\ Ax < b}_ can be solved in at most _p{(A))_ arithmetic operations on numbers of size polynomially bounded by _(A9b9c),_ where _p_ is a polynomial. Thus the encoding length of _b_ and _c_ do not contribute to the number of arithmetic steps. In particular, there is a strongly polynomial algorithm for the class of LP-problems where _A_ is a {0,±l}-matrix. This class includes network flow problems - see Section 7.1 - and also multicommodity flow problems - see Section 8.6. Therefore, Tardos' result answers a long-standing open question asked by EDMONDS and KARP (1972). 

FRANK and TARDOS (1987) extended this result to "nonexplicit" linear pro­ grams, and showed thereby the strongly polynomial time solvability of most polynomially solvable combinatorial optimization problems. 

First we will prove Tardos' results, using simultaneous diophantine approxi­ mation, in particular the Frank-Tardos rounding procedures (6.2.13). We remark that Tardos' algorithm avoids the use of diophantine approximation - of course at the expense of more subtle considerations. The heart of the procedure is the following lemma. 

**(6.6.1) Lemma.** _Let A e_ **Q**<sup>**mxn**</sup> **,** _b9b_ e **Q**<sup>**w**</sup> _and c9c e_ **Q"** _be given. Assume that for each linear inequality p_<sup>_T_</sup> _y <n (pe_ Q"<sup>1</sup> , _n e <Q) with encoding length at most I2m_<sup>_2_</sup> _(n_ + _m)_<sup>_2_</sup> _((A) + m + 2) we have p_<sup>_T_</sup> _b < n if and only if p_<sup>_T_</sup> _b < n. Similarly assume that for each linear inequality r_<sup>_T_</sup> _x < p (r e_ Q", _p e_ Qj _with encoding length at most 12n_<sup>_2_</sup> _(n_ + _m)_<sup>_2_</sup> _((A)_ + _n_ + 2) _we have r_<sup>_T_</sup> _c < p if and only ifr_<sup>_T_</sup> _c < p._ 

- (a) _For each optimum solution x of the program_ max{c<sup>r</sup> x _\ Ax <b} there exists an optimum solution x of the program_ max{c<sup>r</sup> x _\ Ax <b] such that for all_ 1 _<i <m Ai.x = hi iffAi.x_ = b,-. 

- (b) _For each optimum solution y of the dual program min{b_<sup>_T_</sup> _y_ | _A_<sup>_T_</sup> _y_ = _c,y >_ 0} _there exists an optimum solution y ofmin{b_<sup>_T_</sup> _y_ | _A_<sup>_T_</sup> _y_ = _c,y >_ 0} _such that y and y have the same support._

<!-- page 202 -->

**190 Chapter 6. Rational Polyhedra** 

**Proof.** We prove (a) and (b) simultaneously. We may assume that the matrix _A_ has the form _A =_ ( _A )_ and that _b = [ r )_ such that _A\x =_ Si, _A2x <_ S2. **_\MJ \b2J_** Consider the polyhedron 



Then _(x_<sup>_T_</sup> _,b_<sup>_T_</sup> _)_<sup>_T_</sup> _e_ P, and moreover, since _(x_<sup>_T_</sup> _,b_<sup>_T_</sup> _)_<sup>_T_</sup> satisfies each inequality in the definition of _P_ with strict inequality, _(x_<sup>_T_</sup> _,b_<sup>_T_</sup> _)_<sup>_T_</sup> is in the relative interior of P. It also follows that the definition of _P_ contains no implicit equations. Let 



It follows from the definition that _b_ is in the relative interior of _P_<sup>_r_</sup> _._ Since the vertex-complexity of _P_<sup>_r_</sup> is not larger than the vertex-complexity of _P_ we obtain from Lemma (6.2.4) that the facet-complexity of _P_<sup>_f_</sup> is at most _l2m_<sup>_2_</sup> _(n + m)_<sup>_2_</sup> _((A) + m_ 4- 2). By the hypothesis of the lemma, _b_ is also in the relative interior of _P'._ Hence there is a vector _x e_ R" such that _(x_<sup>_T_</sup> _,b_<sup>_T_</sup> _)_<sup>_T_</sup> is in the relative interior of P, i. e., _A\x_ = _b\_ and _Ajx < b2_ where _b =_ (6f,6f)<sup>r</sup> corresponds to the partition of S. By the same projection argument we can find a vector _J_ e R<sup>m</sup> such that _A_<sup>_T_</sup> _y_ = c, _y >_ 0, and _y_ has the same support as _y._ It follows from the Complementary Slackness Theorem (0.1.50) that x and _J_ form a pair of optimum □ primal and dual solutions for _max{c_<sup>_T_</sup> _x_ | _Ax < b)._ 

**(6.6.2) Remark.** Note that Lemma (6.6.1) implies that if one of the two linear programs max{c<sup>r</sup> x _\ Ax < b}_ and max{c<sup>r</sup> x _\ Ax <b)_ has an optimum solution so does the other. By considering the objective function _c = c =_ 0, we see that if one of these linear programs is infeasible so is the other. Hence if one of them is unbounded so is the other. □ 

Now we can prove a result due to TARDOS (1986). 

**(6.6.3) Theorem.** _There exists a polynomial time algorithm that, for any given A e_ (Q<sup>mxn</sup> , _b e_ Q"<sup>1</sup> , _c_ **e** Q", _solves the linear program max{c_<sup>_T_</sup> _x \ Ax < b}. The number of elementary arithmetic operations used by the algorithm is bounded by a polynomial in (A). The algorithm finds an optimum vertex solution if one exists._ 

**Proof.** Using the algorithm of Frank and Tardos - see Theorem (6.2.13) - for Problem (6.2.11), we find vectors _c_ and _b_ with the properties required in Lemma (6.6.1) such that

<!-- page 203 -->

**6.6 Strongly Polynomial Algorithms 191** 

So the encoding lengths of _b_ and _c_ are bounded by a polynomial in _(A)._ Thus we can solve the linear program 



in time polynomial in _(A)_ by the ellipsoid method. 

If this linear program is infeasible or unbounded, we are done by Remark (6.6.2). Otherwise we use the algorithm of Theorem (6.5.7) to find a vector x that is on a minimal face of the optimum face. This can be done in time polynomial in _(A,b,c)_ and hence in _(A)._ We partition _A_ and _b_ such that _A\x = b\_ and _A2x < b2._ Let _b_ = _(bf,^)_<sup>_7_</sup> be the corresponding partition of _b._ 

**Claim.** Every solution of _A\x_ = _b\_ is an optimum solution of max{c<sup>T</sup> x | _Ax < b)._ **Proof.** By Lemma (6.6.1) (a) there is an optimum solution x of this LP such that _A\x = b\_ and _A2x < b2._ By complementary slackness, it suffices to show that every solution of _A\x_ = _b\_ satisfies _Ax_ < _b._ Suppose not. Then there is a vector _y_ satisfying _Ay < b, A\y = b\_ and at least one of the inequalities _A2y < b2_ with equation. Using Lemma (6.6.1) (a) again, there is an optimum solution x* of max{c<sup>7</sup> x | _Ax < b]_ satisfying _A\x* = b\_ and satisfying at least one of the inequalities _A2x* < b2_ with equation. So _x*_ is contained in a smaller face than x, which contradicts the choice of x. This proves the claim. 

Using Gaussian elimination, we find a solution of the equation system _A\x = b\._ This is an optimum solution of max{c<sup>r</sup> x _\ Ax <b}_ which lies on the minimal face. In particular, if the set of feasible solutions is pointed, it is a vertex solution. □ 

**(6.6.4) Corollary.** _There exists a strongly polynomial time algorithm for rational LP-problems with_ {0, ±1} _-constraint matrix._ □ 

In this section we have so far considered explicitly given linear programs only. We shall now give a general result about optimization problems for polyhedra and their dual problems in "strongly polynomial" time. More exactly, we show that the number of elementary arithmetic operations to solve an optimization problem over a well-described polyhedron and to solve its dual problem does not depend on the encoding length of the objective function. 

**(6.6.5) Theorem.** _There exist algorithms that, for any well-described polyhedron (P_ ; n, _cp) specified by a strong separation oracle, and for any given vector c e_ Q", 

(a) _solve the strong optimization problem_ max{c<sup>r</sup> x _\ xe P}, and_ 

- (b) _find an optimum vertex solution ofmax{c_<sup>_T_</sup> _x \ c e P} if one exists, and_ 

- (c) _find a basic optimum standard dual solution if one exists._ 

_The number of calls on the separation oracle, and the number of elementary arithmetic operations executed by the algorithms are bounded by a polynomial in (p. All arithmetic operations are performed on numbers whose encoding length is bounded by a polynomial in <p-{- (c)._

<!-- page 204 -->

###### **192 Chapter 6. Rational Polyhedra** 

**Proof.** Using the algorithm of Lemma (6.2.19) we can find a vector ce(Q" such that 

_(c) <_ 88(n + l)<sup>3</sup> (4n<sup>2</sup> <p + 1) < 400<p<sup>6</sup> 

and the objective functions _c_<sup>_T_</sup> _x_ and _c_<sup>_T_</sup> _x_ are maximized by the same vectors in P. Now we solve max{c<sup>r</sup> x _\ xe P}_ using the algorithm of Theorem (6.4.9). The size of the input to this algorithm is bounded by a polynomial in _cpy_ and hence so is its running time. The output of this algorithm is also a valid output for max{c<sup>r</sup> x | _x e P}._ This solves (a). By Remark (6.5.2) we can find a vertex solution of max{c<sup>r</sup> x | _x_ e P}, if any. This is also a vertex solution of _max{c_<sup>_T_</sup> _x \ x e P}._ 

To get an optimum dual solution (if there is any), we have to round _c_ a little more carefully. Using the algorithm of Theorem (6.2.13) for Problem (6.2.12), we find a vector c e Q " such that 

- (i) for each _y_ e Q" with encoding length at most _105n_<sup>_4_</sup> _(p,_ we have _c_<sup>_T_</sup> _y_ < 0 if and only if _c_<sup>_T_</sup> _y <_ 0, 

- (ii) <c)<4620n<sup>5</sup> (n+l)V 

Now we find a basic optimum standard dual solution for max{c<sup>r</sup> x _\ x e P},_ say Ai, ..., Afc > 0 and _afx < OL\,_ ..., _a\x <_ a^. So _c_ = _k\a\ +_ ... -f _X^a^_ e cone{#i, ..., _cik}._ Since by Lemma (6.2.3) cone{ai, ..., a/J has vertex-complexity at most _35n_<sup>_2_</sup> _(p,_ by Lemma (6.2.4) it has facet-complexity at most 105n<sup>4</sup> <p- Hence by (i), the vector _c_ is in this cone. Since the vectors a, are linearly independent, we can use Gaussian elimination to determine scalars _ji\,_ ..., ju/c > 0 such that _c =_ /iiai + ... + /^a/c. By complementary slackness, _fi\,_ ..., ^ and the inequalities _afx <_ oci, _...,a[x < VL^_ form a basic optimum standard dual solution. It is obvious that the running times are as claimed. □ 

An important application of this theorem will be that one can turn many polynomial time combinatorial optimization algorithms into strongly polynomial algorithms. For, consider a class of polyhedra defined, e. g., by graphs. If we can solve the optimization problem max{c<sup>r</sup> x | _x_ e P} for each polyhedron P in this class in time polynomial in _(c)_ and in the encoding length of the associated graph, then we can also solve the optimization problem in strongly polynomial time, i. e., with an algorithm in which the number of arithmetic operations does not depend on _(c)._ 

###### ***6.7 Integer Programming in Bounded Dimension** 

Recall from Section 0.1 that the linear diophantine inequalities problem is as follows : 

**(6.7.1) Linear Diophantine Inequalities Problem.** _Given a system of linear inequalities_

<!-- page 205 -->

**6.7 Integer Programming in Bounded Dimension 193** 

_where_ a, e Q<sup>w</sup> , _b{ e_ Q, _either find an integral solution or conclude that no integral solution exists._ 

In this section we show that this problem is solvable in polynomial time for every fixed n, a celebrated result due to LENSTRA (1983). The approach given here is described in GROTSCHEL, LOVASZ and SCHRIJVER (1984a). 

First we solve the following problem. 

- (6.7.3) _Given a system of linear inequalities_ (6.7.2), _either_ 

- (i) _find an integral solution x of_ '(6.7.2), _or_ 

- (ii) _find a vector c e Z_<sup>_n_</sup> _\_ {0} _such that c_<sup>_T_</sup> _(x_ - _x') < n(n_ + 1)2*©<sup>+1</sup> _for any two (not necessarily integral) solutions x, x' of_ '(6.7.2). 

Roughly speaking, by solving this auxiliary problem (6.7.3) we either find a solution of the integer programming problem or find a direction in which the solution set is "flat". The important thing about (6.7.3) is that it can be solved in polynomial time even for varying _n._ 



Proof. I. First we show that the problem can be reduced to the case when the solution set _P_ of (6.7.2) is bounded. Let _cp_ be the maximum encoding length for the inequalities in (6.7.2). Then the vertex-complexity of _P_ is at most v = _4n_<sup>_2_</sup> _(p._ Consider the inequality system 



Suppose we can solve problem (6.7.3) for this system of linear inequalities. If the output is an integral solution, then we are done. Suppose that the output is an integral vector _c ±_ 0 such that _y < c_<sup>_T_</sup> _x < y_ + _n(n_ + 1)2 ^ )<sup>+ 1</sup> for some y e Q and for all solutions _x_ of (6.7.5). Then we claim the same is true for all solutions of (6.7.2). In fact, every solution of (6.7.2) can be written in the form 



where _Ai9pj >_ 0, X^« = *><sup>a n d</sup> _v>> e p> UJ e_ r e c ( p ) a n d ("A^) ^<sup>v</sup> - T h e n _\\vi\\ <_ 2<sup>V</sup> and hence **_k_** _x_ := V _kvt_ **i=i** 

is a solution of (6.7.5). So

<!-- page 206 -->

194 Chapter 6. Rational Polyhedra 

Furthermore, we claim that _c_<sup>_T_</sup> _u{ =_ 0. Suppose not; then _\c_<sup>_T_</sup> _ui\ > 2_<sup>v</sup> , say _c_<sup>_T_</sup> _Ui >_ 2~<sup>v</sup> . Consider the vector 



Then 



which is a contradiction since _x"_ is a solution of (6.7.5). This contradiction proves that _c_<sup>_T_</sup> _Ui_ ; = 0 for all _i_ and hence 



as claimed. 

II. So we may assume that _P_ ^ S(0,2<sup>V</sup> ), where v := _4n_<sup>_2_</sup> _(p._ Let us define a shallow separation oracle for _P_ as follows. Given an ellipsoid _E{A, a),_ check whether _P_ contains the concentrical ellipsoid _E{(n+ l)~_<sup>_2_</sup> _A,a)._ This can be done by checking, for / = 1, ..., m, whether _(n_ + _\)~_<sup>_2_</sup> _aJAat < (bi — a]a)_<sup>_2_</sup> holds. If so, declare _E(A,a)_ "tough". If not, then for any index _i_ violating it, the inequality _ajx < bi_ is a shallow cut. 

Apply the shallow-cut ellipsoid method with this shallow separation oracle, with _R_ = 2<sup>V</sup> and _e =_ 1. 

Case 1. The output is an ellipsoid _E(A,a)_ containing P, of volume at most 1. Then consider the norm _N(x)_ := _y/x_<sup>_T_</sup> _Ax._ By Theorems (5.3.16) and (5.3.13), we find a vector _c e Z_<sup>_n_</sup> such that _N(c) <_ 2<"-<sup>,</sup> >/<sup>4</sup> ■ (det,4)<sup>1/(2</sup> "> < _2_<sup>_{n_</sup> _-_<sup>_X),4_</sup> _V~_<sup>_{/n_</sup> _<_ **_n_**<sup>**.**</sup> **2**<sup>**(«-i)/4_**</sup> 

Hence for any vector _x_ e P, we have _c_<sup>_T_</sup> _(x — a) < (c_<sup>_T_</sup> _Ac)((x — a)_<sup>_T_</sup> _A~_<sup>_l_</sup> _(x — a)) < n_<sup>_2_</sup> _2_<sup>_(n-D/2_</sup> _< n_<sup>_(_</sup> _n_ +<sup>j). 2C)/2. So c is a vector satisfying (b) of (6.7.3).</sup> 

**Case 2.** Suppose the shallow-cut ellipsoid method ends up with a tough ellipsoid _E(A,a)._ Consider the norm _N(x)_ := _Vx_<sup>_T_</sup> _A~_<sup>_l_</sup> _x._ By Theorems (5.3.16) and (5.3.13), we find a basis _{b\9_ ..., £>„} of _Z_<sup>_n_</sup> such that 



Write 



and consider the vector 



If a' e P we are done, so suppose that _d' $ P_ . Then a' is not contained in the concentrical ellipsoid _E((n_ + l)~<sup>2</sup> ,4,a), and hence _N{d — a)>(n+_ l)<sup>- 1</sup> . But

<!-- page 207 -->

6.7 Integer Programming in Bounded Dimension 195 

Hence there is an index i, 1 < _i <_ n, so that _N(bi) >_ (n(w + l))<sup>- 1</sup> . Without loss of generality, assume that _i = n._ 

Define an integral vector c by 



Then for any _x e P,_ we can estimate _c_<sup>_T_</sup> _(x — a)_ as follows. Write _A~_<sup>_x_</sup> _= B_<sup>_T_</sup> _B._ Then 



Let us mention that, with the methods of BABAI (1986) and LOVASZ (1986) the factor 22© could be improved to _c_<sup>_n_</sup> _,_ where _c_ is some positive contstant - cf. also Theorem (5.3.26). 

We are now able to derive the main result of this section, the theorem of LENSTRA (1983). 

**(6.7.6) Theorem.** _For each fixed integer n >_ 1, _the linear diophantine inequalities problem_ (6.7.1) _for n variables can be solved in polynomial time._ 

**Proof.** By induction on _n._ Let us run the algorithm of Theorem (6.7.4) first, with the given system of inequalities as input. If its output is an integral solution, we are done. Suppose that its output is an integer vector _c =/=_ 0 such that _c_<sup>_T_</sup> _{x\ —xi) < n(n_ -I- 1)2H")<sup>+1</sup> for any two solutions _x\_ and _xi_ of (6.7.2). Let 



and 



For every integer _k_ with _j \ < h <_ 72, consider the diophantine inequalities problem for the system of linear inequalities (6.7.2) joined with 



We can transform the system (6.7.2), (6.7.7) by eliminating one of the variables to a form 

(6.7.8) _Akx < h_ 

where _Ak_ e Q<sup>(n</sup> ~<sup>1)xw</sup> and _bk e_ Q<sup>m</sup> . Now it is clear that (6.7.2) has an integral solution if and only if (6.7.8) has an integral solution for at least one /c, _y{ <_

<!-- page 208 -->

196 Chapter 6. Rational Polyhedra 

_k <_ )>2- Thus to solve (6.7.2) it suffices to solve at most _[y2_ — yij + 1 < _2n(n +_ 1)2<sup>5</sup> W<sup>+1</sup> + l diophantine inequalities problems with _n—_ 1 variables. By the induction hypothesis, these can be solved in polynomial time. Since _n_ (and thus _2n(n_ + 1)2<sup>5</sup> W<sup>+1</sup> ) is a constant, it follows that (6.7.2) can be solved in integers in polynomial time. 

We have to point out that we omitted an important detail: one must show that the encoding length for (6.7.8) is bounded by a polynomial of the encoding length of (6.7.2), uniformly for all _k_ with _y\ <k < y2._ This is, however, easily checked. □ 

By the same method one can prove the following theorems. 

**(6.7.9) Theorem.** _There exists an oracle-polynomial time algorithm that, for any well-bounded convex body_ (X;n, _R,r) given by a weak separation oracle, either_ 

- (i) _finds an integral point xe K3 or_ 

- (ii) _finds a nonzero integral vector_ ceP _such that \c_<sup>_T_</sup> _x_ — _c_<sup>_T_</sup> _x'\ < n_<sup>_3_</sup> _2^^_<sup>_+l_</sup> _for any two vectors_ x, _x_<sup>_f_</sup> _e K._ 

**□** 

**(6.7.10) Theorem.** _For any fixed integer n>\, there exists an oracle-polynomial time algorithm that, for any well-bounded convex body (K;n,R,r) given by a weak separation oracle, and for any rational number e >_ 0, _either finds an integral point in_ S(K,e), _or concludes that K contains no integral point._ □ 

Finally, Lenstra's theorem (6.7.6) immediately yields - via binary search - the following important corollary for integer programming. 

**(6.7.11) Corollary.** _For any fixed integer n >_ 1, _the integer linear programming problem max{c_<sup>_T_</sup> _x \ Ax < b, x integral} in n variables can be solved in polynomial time._ □ 

A similar corollary for the integer linear programming problem over welldescribed polyhedra _(P;n, cp)_ can be derived from Theorem (6.7.10). 

One may wonder whether the polynomial time algorithms for the integer programming problems discussed above may be modified to run in strongly polynomial time. However, in our model of strongly polynomial computation even such a simple problem as "Given an integer a, find an integral solution of _2x_ = a" cannot be solved in strongly polynomial time, i. e., the parity of an integer _a_ cannot be decided in a fixed number of elementary arithmetic operations.

<!-- page 209 -->

##### **Chapter 7** 

### **Combinatorial Optimization: Some Basic Examples** 

In the remaining part of this book we apply the methods developed in the first part to combinatorial optimization. In this chapter we give some illumi­ nating examples to explain the basic techniques of deriving polynomial time algorithms for combinatorial optimization problems. These techniques are based on combining the ellipsoid method and basis reduction with results from the field called "polyhedral combinatorics", where combinatorial optimization problems are formulated as linear programs. Chapter 8 contains a comprehensive survey of combinatorial problems to which these methods apply. Finally, in the last two chapters we discuss some more advanced examples in greater detail. 

##### **7.1 Flows and Cuts** 

A well-known problem, with many real-world applications, is the **maximum flow problem.** An instance of this is given by a directed graph _D = (V,A), a._ "source" _r e V,_ a "sink" _s_ e _V_ \ {r}, and a "capacity function" c : _A_ -> Q+. We want to send through this "capacitated network" a maximum amount of "flow" from r to _s_ such that, for any arc, the flow going through it does not exceed its capacity. Here a flow should satisfy the conservation law, i.e., in any node _v±.r,s_ the total flow entering _v_ is equal to the total flow leaving _v._ The value (or amount) of flow means the "net flow" leaving the source r, that is the total flow leaving r minus the total flow entering r. Because of the conservation law this is equal to the net flow entering the sink s. 

Recall that, for a set _W_ of nodes, we denote the set of arcs of _D_ entering _W_ by _S~~(W)_ and leaving _W_ by _S_<sup>_+_</sup> _(W),_ while we write _5~(v)_ and _S_<sup>_+_</sup> _(v)_ instead of _S~({v})_ and _5_<sup>_+_</sup> _({v})._ Moreover, if _x_ **e** IR/<sup>4</sup> and _A!_ £ _A_ is a set of arcs, then _x{A!)_ := _Y,aeA_<sup>_,x_</sup> _a-_ Using this notation we can formulate the maximum flow problem as a linear programming problem as follows. 



Every vector _x_ e R<sup>A</sup> satisfying the constraints of (7.1.1) is called an **(r,s)-flow subject to** _c_ or just a **flow** (from _r_ to s), and its **value** is _x(3_<sup>_+_</sup> _(r)) - x(d~(r))._ FORD and FULKERSON (1957) devised an algorithm to solve this max-flow problem,

<!-- page 210 -->

198 Chapter 7. Combinatorial Optimization: Some Basic Examples 

which DINITS (1970) showed to be implementable as a strongly polynomial time algorithm. The polynomial time solvability also follows directly from Khachiyan's version of the ellipsoid method for linear programming, since the linear program (7.1.1) can be set up in time polynomial in the encoding length of the input data _V_ , _A,_ c, r, _s._ (Khachiyan's method does not directly give strong polynomiality, but indirectly it follows with Tardos' method - see Corollary (6.6.4).) 

If the capacities _ca_ are integral, it turns out that Ford and Fulkerson's algorithm gives an integer valued optimum flow _x._ So the Ford and Fulkerson algorithm solves at the same time the integer linear programming problem obtained from (7.1.1) by adding the condition 



It also follows that, if the capacities are integers, adding (7.1.2) to (7.1.1) does not make the maximum value smaller. This is a prime example of an integer linear program in which the integrality conditions turn out to be superfluous. In fact, Ford and Fulkerson showed that the feasible region of (7.1.1) is a polytope with integral vertices if the capacities are integral. Since we can find a vertex solution with the ellipsoid method we can therefore also find an integer solution to (7.1.1) with the ellipsoid method. 

Let us now consider the dual program of (7.1.1). By introducing variables _ya_ for all _a e A_ and _zv_ for all _v e V_ we can write the dual as follows: 



We want to show that this dual program has a combinatorial interpretation which yields one of the central min-max relations in combinatorial optimization, the max-flow min-cut theorem. 

If _W_ is a node set with r _e W_ and _s 4 W,_ then it is common to call the arc set _S_<sup>_+_</sup> _(W) (= b~{V \ XV))_ a **cut separating** _r_ **from** 5, or just an (r,s)-cut. The name derives from the fact that if the arc set _6_<sup>_+_</sup> _{W)_ is removed from _D,_ then all the links from _r_ to _s_ are cut and there is no way to send flow of positive value from _r_ to _s._ Since every (r,s)-flow _x_ satisfies the capacity constraints, we have _x(S_<sup>_+_</sup> _(W)) < c(S_<sup>_+_</sup> _(W))_ for all cuts _b_<sup>_+_</sup> _(W)_ separating _r_ from _s._ For all (r,s)-cuts **we have** **_x(S_**<sup>**_+_**</sup> **_(W))_ —** **_x(S~(W)) = x(S_**<sup>**_+_**</sup> **_(r)) — x(S~(r))_ from the conservation law,** thus the maximum flow value through the capacitated network is not larger than the minimum capacity of a cut separating _r_ from _s._ To see that these two quantities are equal, we construct an (r,s)-cut whose capacity is equal to the maximum value of a flow as follows. 

Let _ya, aeA,_ and z„, _v e V,_ be an optimum solution (possibly fractional) to (7.1.3) and let _x_ be an optimum solution to (7.1.1), i. e., an optimum flow. Next **let** **_V_ := {i? e** **_V_ |** **_zv >_ 0}. If** **_a = (v,w) e 8+{V_**<sup>**_f_**</sup> **_)_ then** **_ya > zv - zw >_ 0, and**

<!-- page 211 -->

**7.1 Flows and Cuts 199** 

hence by the Complementary Slackness Theorem (0.1.50) we have _xa_ = _ca._ If _a = (v,_ w) 6 _S~(V_<sup>_f_</sup> _),_ then _zw—zv+ya > zw—zv >_ 0, and so again by complementary slackness _xa =_ 0. Therefore 

_c(6_<sup>_+_</sup> _(V')) = x(S_<sup>_+_</sup> _(V_<sup>_f_</sup> _)) - x(S-(V')) = x(8+(r)) - x(5~{r)),_ 

which is the net amount of flow leaving _r._ So _5 + {V)_ is a cut separating _r_ from _s_ with capacity equal to the maximum value of a flow from _r_ to _s._ Thus we have the following famous result due to FORD and FULKERSON (1956) and ELIAS, FEINSTEIN and SHANNON (1956). 

**(7.1.4) Max-Flow Min-Cut Theorem.** _The maximum value of a flow from r to s subject to the capacities is equal to the minimum capacity of a cut separating r from s._ □ 

The (constructive) argument above shows that if we have an optimum solution to (7.1.3) we can find a minimum capacity cut separating _r_ from 5 in polynomial time. As we can find an optimum solution to (7.1.3) with the ellipsoid method, it follows that we can find a minimum capacity cut in polynomial time. Actually, also the maximum flow algorithm of Ford and Fulkerson yields, as a by-product, a minimum cut. 

Note that every cut separating _r_ from _s_ defines a feasible {0, l}-solution of (7.1.3), and a minimum cut defines an optimum solution. Thus (7.1.3) always has an integral optimum solution. So, similarly to (7.1.1), adding integrality conditions to (7.1.3) does not change the optimum value. 

The example of flows and cuts discussed above is an instance of a more general phenomenon: total unimodularity of matrices. A matrix M is called **totally unimodular** if every square submatrix of it has determinant 0, +1, or — 1. In particular, each entry of _M_ is 0, +1, or - 1 . There are quite a number of useful characterizations of totally unimodular matrices - see SCHRIJVER (1986) for a survey. For our purposes, the following observation - due to HOFFMAN and KRUSKAL (1956) - is of special interest. 

**(7.1.5) Theorem.** _IfM is a totally unimodular matrix and b is an integral vector, then for each objective function c the linear programming problem_ 

max{c<sup>r</sup> x | _Mx < b}_ 

_has an integral optimum solution (provided the maximum is Unite)._ 

**Proof.** If the maximum is finite, M has a submatrix _M'_ with full row rank so that each solution _of M'x = b'_ is an optimum solution of the linear program (here _V_ denotes the sub vector of _b_ corresponding to M'). Without loss of generality _M'_ = (Mi,M2) with Mi nonsingular. Then 



is an optimum solution, which is integral, since _M^_<sup>_{_</sup> is an integer matrix by the total unimodularity of M. ^

<!-- page 212 -->

200 Chapter 7. Combinatorial Optimization: Some Basic Examples 

If _M_ is totally unimodular then the matrices _M_<sup>_T_</sup> _,_ —M, _(M,—M),_ (7,M), (/,—/,M,—M), and _M~_<sup>_{_</sup> (if M is nonsingular) and all submatrices of _M_ are also totally unimodular. Theorem (7.1.5) thus yields that each of the following linear programs has integral optimum solutions (for integral vectors /, _u, b, b',_ and _c)_ 

- (7.1.6) max{c<sup>r</sup> x | _Mx < b,x >_ 0} = _min{y_<sup>_T_</sup> _b_ | _y_<sup>_T_</sup> _M >c_<sup>_T_</sup> _,y>_ 0}, max{c<sup>r</sup> jc | _Mx_ = _b,x >_ 0} = _min{y_<sup>_T_</sup> _b_ | _y_<sup>_T_</sup> _M > c_<sup>_T_</sup> _), max{c_<sup>_T_</sup> _x_ | _b_<sup>_f_</sup> _< Mx_ < b, / < _x < u)._ 

This implies that the constraint systems of all linear programs in (7.1.6) are totally dual integral and thus totally primal integral - see Section 0.1. Note also that Theorem (7.1.5) implies that each face of _P := {x \ Mx < b}_ contains integral vectors. (Polyhedra with this property are called integral.) So if _P_ has vertices, all vertices are integral. Therefore, if the linear program stated in Theorem (7.1.5) has a finite optimum solution and the polyhedron _P_ has vertices (this is equivalent to: _M_ has full column rank) then we can find an integral optimum solution with the ellipsoid method. (If _P_ has no vertices we can also find an optimum solution by adding appropriate upper and lower bounds on the variables. More generally, for any integral polyhedron _P_ we can proceed in polynomial time, as follows. We find a system of equations _Cx — d_ determining a minimal face of the optimum face with the algorithm of Corollary (6.5.9). Then we can find an integral vector in this minimal face with the algorithm of (1.4.21).) 

Totally unimodular matrices come up in some combinatorial problems. A prime example is the incidence matrix _M_ of a digraph _D = (V, A). M_ is a matrix whose rows are indexed by the nodes and whose columns are indexed by the arcs of _D._ An entry _Mva_ of M is equal to 1 if _v_ is the head of _a,_ is equal to —1, if t? is the tail of a, and is 0 otherwise. Note that the matrix of the equation system in (7.1.1) is obtained from the incidence matrix of D by deleting the rows corresponding to the source r and the sink _s._ Then Theorem (7.1.5) gives that, if the capacities are integral, the optimum flow can be chosen to be integral. 

For an undirected graph _G_ = _(V,E),_ the incidence matrix _M_ has |£| columns and | _V_ | rows, and an entry _Mve_ is equal to 1 if node _v_ is an endnode of edge e, and is 0 otherwise. If _G_ contains an odd cycle, then the incidence matrix of this cycle is a nonsingular square submatrix of the incidence matrix of _G_ with determinant _+2_ or —2. In fact, it is easy to see by induction that the incidence matrix _M_ of a graph _G_ is totally unimodular if and only if _G_ contains no odd cycle, i. e., if and only if _G_ is bipartite. This observation goes back to EGERVARY (1931). 

Another interesting class of totally unimodular matrices consists of those matrices that have the consecutive-ones-property. These are matrices _A_ in which every row _At._ looks like _At._ = (0, ..., 0,1, ..., 1,0, ..., 0), i. e., there are at most three strings of equal numbers, the first string is a string of zeros which is followed by a string of ones which is followed by a string of zeros. (Some of the strings can be empty.) 

SEYMOUR (1980a) gave a characterization of totally unimodular matrices showing that all totally unimodular matrices arise by applying certain operations

<!-- page 213 -->

7.2 Arborescences 201 

to incidence matrices of digraphs and to two special 5 x 5-matrices. This char­ acterization can be used to determine in polynomial time whether a matrix is totally unimodular or not. Thus, totally unimodular matrices are algorithmically "well under control". The fastest method for testing total unimodularity known at present is the algorithm of TRUEMPER (1987). 

###### **7.2 Arborescences** 

The example of maximum flows and minimum cuts (or more generally, of totally unimodular matrices) is not typical for the combinatorial applications of the ellipsoid method. These problems can be formulated as explicit linear programs and therefore their polynomial time solvability follows already from the polynomial time solvability of explicitly given linear programs. So in these cases the power of the ellipsoid method as described in the foregoing chapters is not fully exploited. In this and the next sections we shall see some more illustrative examples. 

Let _D_ = _(V,A)_ be a digraph, let _r_ e _V_ be a fixed node, called the **root.** A set _A'_ of arcs is called an **arborescence rooted at** **_r_ or** an **r-arborescence** if the arcs in _A'_ form a spanning tree of _D_ and every node different from _r_ is the head of exactly one arc in _A!._ So for every node _s e V, A'_ contains a unique directed path from _r_ to _s._ A set _C_ c _A_ is called a **cut rooted at r, or** an **r-cut,** if _C_ = _S~(V)_ for some nonempty subset _V_ of _V \ {r}._ Note that an r-cut may contain another one as a subset, and sometimes we will consider (inclusionwise) minimal r-cuts. 

The arborescences and minimal cuts rooted at _r_ are related by the following so-called **blocking relation.** The r-arborescences are exactly the (inclusionwise) minimal sets intersecting all r-cuts, and conversely: the minimal r-cuts are exactly the minimal sets intersecting all r-arborescences. We shall elaborate on this relation in a general setting in Section 8.1. 

Let a digraph _D = (V,A)_ with root _r_ **e** _V_ and a "length" _ca >_ 0, for every arc a, be given. The **shortest r-arborescence problem** is to find an arborescence _A!_ rooted at _r_ such that _c(A')_ := _J^, ca_ is as small as possible. Polynomial time algorithms for this problem have been designed by CHU and Liu (1965), EDMONDS (1967a) and others. To apply the ellipsoid method to this problem, we have to find a linear programming formulation of it. 

To this end, we associate with every arc _a_ **e** _A_ a variable _xa._ Let IR/<sup>4</sup> be the vector space of mappings from _A_ into R. As usual, we view the elements of 1R/<sup>4</sup> as vectors whose components are indexed by the elements of _A,_ For each subset B c ^ w e define its **incidence vector** _x_<sup>_B_</sup> _= (Xa)aeA_ **e** R'<sup>4</sup> by 



The length function _c_ : _A_ -+ Q+ is also an element of R-<sup>4</sup> , and for every r-arborescence £, _c(B)_ = _c_<sup>_T_</sup> _i_<sup>_B_</sup> _._ 

First we formulate our problem as an integer linear program. So we are looking for a set of inequalities whose integral solutions are exactly the incidence

<!-- page 214 -->

202 Chapter 7. Combinatorial Optimization: Some Basic Examples 

vectors of r-arborescences. The observation that each r-arborescence intersects each r-cut suggests the following integer linear programming formulation: 



Since every r-arborescence intersects every r-cut, the incidence vector of any r-arborescence is a feasible solution for (7.2.1). Conversely, if _x*_ is an optimum solution for (7.2.1) then the set _{a e A \ x*a_ = 1} contains an r-arborescence, since it is a set intersecting all r-cuts. Hence _x* > x_<sup>_B_</sup> for some r-arborescence _B._ In fact, x* must be equal to _%_<sup>_B_</sup> since otherwise _c_<sup>_T_</sup> _x* > c_<sup>_T_</sup> _x_<sup>_B_</sup> (as _c_ is positive) contradicting the fact that x* attains the minimum of (7.2.1). Therefore, the minimum of (7.2.1) is achieved by the incidence vector of an r-arborescence, and thus, (7.2.1) is equivalent to the shortest r-arborescence problem. 

EDMONDS (1967a) showed that one may skip the integrality condition in (7.2.1) without changing the minimum. That is, (7.2.1) has the same optimum value as the following linear programming problem 



In other words, Edmonds showed that the feasible region of (7.2.2) is exactly the polytope 

ARB(D) := conv{#<sup>5</sup> _e_ R/<sup>4</sup> _\ B_ contains an r-arborescence }. 

So we could try to solve (7.2.2) (and hence (7.2.1)) with LP-techniques. However, just to write down the linear program (7.2.2) takes exponential time and space. Yet the ellipsoid method applies, since we can solve the strong separation problem for the polytopes ARB(D) in polynomial time. 

To see this, let _y_ be a vector in Q*<sup>4</sup> . We first test whether 0 < _ya <_ 1 for all _a e A._ This clearly can be done in polynomial time, and if one of these inequalities is violated we have a hyperplane separating _y_ from ARB(D). If _y_ satisfies 0 < _ya <_ 1 then we continue as follows. Consider _y_ as a capacity function on the arcs of _D._ For every node s ^ r w e determine an (r,5)-cut _Cs_ of minimum capacity. In Section 7.1 we saw that this can be done in polynomial time, e. g., with the Ford-Fulkerson algorithm or the ellipsoid method. Now it is easy to see that 

min{y(Cs) _\seV\_ {r}} = min{y(<T(W0) I 0 _* W_ c _V \_ {r}}. 

So by calculating _\V\ —_ 1 minimum capacity (r,s)-cuts, we can find a minimum capacity r-cut, say _S~(W_ *). If _y(S~(W*)) >_ 1, all r-cut constraints of (7.2.2) are satisfied, and hence we conclude that _y_ belongs to ARB(D). Otherwise, the

<!-- page 215 -->

**7.3 Matching 203** 

inequality _x(S~(W*)) >_ 1 is violated by _y_ and a separating hyperplane is found. As the vertices of ARB(D) are {0,1}-vectors, by Theorem (6.4.9) we know that the class of problems (7.2.2) can be solved in polynomial time, and since we can find an optimum vertex solution of (7.2.2) by Lemma (6.5.1) we thus can find the incidence vector of an optimum r-arborescence in polynomial time. 

The above shows that from the polynomial time solvability of the minimum capacity r-cut problem we can derive the polynomial time solvability of the min­ imum length r-arborescence problem, using the ellipsoid method and polyhedral combinatorics. In Chapter 8 we shall see that this derivation can also be made the other way around: From the polynomial time solvability of the minimum length r-arborescence problem the polynomial time solvability of the minimum capacity r-cut problem follows. This is essentially due to the equivalence of the strong optimization problem and the strong separation problem for polyhedra - see Chapter 6. It is a special case of a more general duality relation between certain combinatorial optimization problems where the polynomial solvability of one class of combinatorial optimization problems follows from that of the class of dual problems, and conversely. This duality phenomenon is often based on the theory of blocking and antiblocking polyhedra - see Section 8.1 and Chapter 9. Other examples are the duality of the shortest (r,s)-path problem and the minimum capacity (r,s)-cut problem, of the shortest directed cut covering problem and the minimum capacitated directed cut problem, and of the weighted matching problem and the minimum capacitated odd cut problem. The last pair of problems is considered in the following section. 

###### **7.3 Matching** 

In the foregoing section we demonstrated one major approach to handle a com­ binatorial optimization problem. The problem was formulated as an integer linear program in which the integrality stipulations turned out superfluous. How­ ever, most combinatorial optimization problems have a "natural" integer linear programming formulation where skipping the integrality conditions does change the optimum value. This can always be repaired by adding some additional inequalities, called "cutting planes". But in many cases these extra constraints are difficult to describe explicitly. What is even worse for our purposes, it is usually hard to check whether a given point satisfies them. This prohibits the use of the ellipsoid method for deriving the polynomial time solvability of many combinatorial optimization problem. (We will make some further comments on this matter in Section 7.7.) In this section, however, we shall give an example where this approach does work. 

Let G = _(V,E)_ be an undirected graph with an even number of nodes. An edge set M £ £ is called a **perfect matching** if every node of _G_ is contained in exactly one edge in M. The problem whether a given graph contains a perfect matching is a classical problem in graph theory. For the bipartite case it has been solved by FROBENIUS (1917).

<!-- page 216 -->

204 Chapter 7. Combinatorial Optimization: Some Basic Examples 

**(7.3.1) Frobenius' Marriage Theorem.** _A bipartite graph G with bipartition A, B of the node set V has a perfect matching if and only if\A\ — \B\ and each X_ c _A has at least \X\ neighbours in B._ □ 

It is not difficult to derive this result from the Max-Flow Min-Cut Theorem (7.1.4). The general case was characterized by TUTTE (1947). 

**(7.3.2) Tutte's Perfect Matching Theorem.** _A graph G has a perfect matching if and only if for each X ^ V the graph G — X has at most \X\ components with an odd number of nodes._ □ 

In combinatorial optimization, besides the existence of perfect matchings one is interested in finding an optimum perfect matching. 

Given, in addition to G, a weight function _c_ : _E_ -* **Q,** the **minimum weighted perfect matching problem** is to find a perfect matching _M_ in _G_ of minimum weight _c(M)._ EDMONDS (1965b) designed a polynomial time algorithm for this problem. We show here that the polynomial time solvability also follows from the ellipsoid method. 

The perfect matching problem is easily seen to be equivalent to the integer linear programming problem 



Here _3 (v)_ denotes the set of edges incident to _v._ 

Note that the matrix of the equation system of (7.3.3) is the incidence matrix of _G._ We have mentioned in Section 7.1 that this matrix is totally unimodular if and only if G is bipartite, thus: 

(7.3.4) _IfG is bipartite, then we can drop the integrality conditions from_ (7.3.3). 

In general, however, we cannot simply drop the integrality constraints without changing the optimum value. E. g., if G is the graph shown in Figure 7.1 with weights as indicated, then (7.3.3) has optimum value 4 while its "LP-relaxation" (i. e., the program (7.3.3) without integrality stipulations) has optimum value 3. 

**Figure 7.1**

<!-- page 217 -->

7.3 Matching 205 

To apply LP-techniques to the solution of the perfect matching problem, we have to study the so-called **perfect matching polytope** PM(G) of G, which is the convex hull of the incidence vectors of perfect matchings in G, i. e., 



So PM(G) is equal to the convex hull of the feasible solutions of (7.3.3). It is clear that min{c<sup>r</sup> x | x _e_ PM(G)} is equal to the minimum weight of a perfect matching in G. To write (7.3.3) as a linear program, we need to describe PM(G) by a system of linear inequalities. This was done by EDMONDS (1965b): 

**(7.3.5) Edmonds**<sup>**9**</sup> **Perfect Matching Polytope Theorem.** _The perfect matching polytope_ PM(G) _ofa graph G_ = (K, _E) is determined by the following inequalities and equations:_ 



(The sets _6(W)_ = _{ij e E \ i e WJ e V \ W)_ are called cuts, and the sets _6(W)_ with _\W\_ odd are called **odd cuts;** therefore, the inequalities (ii) are called **odd cut constraints.)** 

**Proof.** Let _P_ be the polytope defined by the constraints (i), (ii), and (iii). It is clear that the incidence vectors of the perfect matchings of G satisfy (i), (ii), and (iii), hence PM(G) ^ p . 

To show _P_ c PM(G), suppose to the contrary that G = _{V,E)_ is a graph such that _P_ £ PM(G), and moreover, that _\V\_ +1£| is as small as possible. Then _P_ must have a vertex x, say, that is not in PM(G). 

Our assumption implies that 0 < _xe <_ 1 for all _e e E,_ since otherwise we could delete from G the edge _e,_ and, if _xe_ = 1, also the two endnodes of _e_ and obtain a smaller counterexample. Moreover, G has no isolated nodes, as they could be removed; also G has no node of degree 1, since then the edge _e_ containing this node would have _xe_ = 1 by (i). Finally, not all nodes of G have degree 2 as this would imply that G is the disjoint union of cycles for which the theorem obviously holds. It follows that |£| > _\V\._ 

As x is a vertex, there are |E| linearly independent constraints among (i), (ii) which are satisfied by _x_ with equality. Hence there is a subset _W_ c _V_ of odd size such that _x(6(W)) =_ 1, _\W\ >_ 3, and _\V \ W\ >_ 3. Now we contract _V \ W_ to a single new node, say u, to obtain _G_<sup>_r_</sup> _= (W_ U _{u},E')._ Define _x_<sup>_r_</sup> _e_ Q<sup>£</sup> ' by _x'e := xe_ for all _e e E{W),_ and _x'wu_ := _Y.vev\W^E X™_ f o r a11 _w e w-_ ( We c a l 1 *' the projection of _x_ on _G')_ It is easy to see that _x'_ satisfies (i), (ii), and (iii) with respect to G'. As G is a smallest counterexample, we know that x' e PM(G') and thus x' is a convex combination of incidence vectors of perfect matchings M' in G', say _x_<sup>_l_</sup> = £ M , _XM>x_<sup>_M_</sup> '• 

Similarly, by contracting _W_ to a single neyy node, say _U_ we obtain a graph _G" = ((V \ W)_ U _{t},E")_ and a vector x" G Q<sup>£</sup> ', which by the same reasoning is

<!-- page 218 -->

206 Chapter 7. Combinatorial Optimization: Some Basic Examples 

contained in PM(G"). Let _x" = Y^M" ^M"X_<sup>_M_</sup> _\_ where _M"_ ranges over all perfect matchings in G". 

Now for each perfect matching _M_ in G with _\M C\8(W)\ =_ 1, let M' and _M"_ denote the associated perfect matchings in _G'_ and _G"_ obtained by contraction. Then 



We leave it to the reader to show that this equality holds and that it represents x as a convex combination of incidence vectors of perfect matchings in G. This contradicts our assumption that _x_ is not in PM(G). □ 

This theorem can be used to obtain a good characterization of those graphs having a perfect matching. Namely, a graph G has no perfect matching if and only if its perfect matching polyhedron PM(G) is empty. By the Farkas lemma (0.1.41) this is equivalent to the existence of real numbers ("multipliers") _Xv (v e V)_ and _\iw_ > 0 _(W_ ^ _V_ and _\W\_ odd) such that for each edge _e_ **_e_** _E_ 



but 



How does this condition relate to Tutte's, given in (7.3.2)? If Tutte's condition is violated then such multipliers are easily obtained as follows. Suppose there exists a **Tutte-set,** i. e., a set _X_ ^ _y_ such that G — _X_ has odd components _W\9_ ..., _Wt_ with t > |X|. Then we set 



and set all other multipliers equal to zero. Then the conditions (7.3.6) and (7.3.7) are satisfied. Conversely, from any solution of (7.3.6) and (7.3.7) we can obtain a Tutte-set. However, the argument is quite complicated and we omit it. 

Edmonds' perfect matching polyhedron theorem (7.3.5) immediately implies that the minimum perfect matching problem (and thus also the integer linear program (7.3.3)) is equivalent to the linear programming problem

<!-- page 219 -->

7.3 Matching 207 

So the odd cut constraints give us the cutting planes to be added to (7.3.3) to transform (7.3.3) to a linear program. As in the previous section, we cannot view this as an explicit linear program since there are exponentially many constraints. But again the ellipsoid method can be applied if we have a polynomial time algorithm to test the constraints. Such an algorithm indeed exists. 

For a given point y e Q<sup>£</sup> , we can check (i) and (iii) in polynomial time by substitution. So we may assume that _y_ satisfies (i) and (iii). Then the problem to check (ii) can be formulated as follows. Consider the values _ye, e e E,_ as capacities on the edges of G. The task is to decide whether there is an odd cut _S(W)_ of capacity _y(S(W))_ less than 1. This is clearly equivalent to finding a minimum capacity odd cut. A polynomial time algorithm to solve this problem was first designed by PADBERG and RAO (1982). It is convenient to describe an algorithm which solves a more general problem. 

Let a graph _G = (V,E)_ be given and a set 0 _+ T_ £ _V_ with _\T\_ even. A **T-cut** is a set of edges of the form _d(W)_ with _\T_ f! _W\_ odd. Thus odd cuts are just K-cuts (if | _V_ | is even, what we have assumed for the perfect matching problem). Now the more general problem, called **minimum weighted T-cut problem,** is: "Given a capacity function _y_ : _E_ -> Q + on the edges of G, find a minimum capacity 7-cut". 

First we remark that one can find in polynomial time a minimum capacity cut _3(U)_ with _U_ fl _T ±_ 0 and _T \ U +_ 0, i. e., a cut **separating** _T._ To see this, we transform G into a digraph _D_ replacing each edge _ij e E_ with capacity _ytj_ by two arcs _(ij)_ and _(j,i)_ both with capacity _ytj._ Then we run the algorithm to find a minimum (r,s)-cut in _D_ for all pairs _r,se T,r_ ^ s, described in Section 7.1. This way we get a minimum capacity cut in _D_ separating _T,_ which by construction yields a minimum capacity cut in G separating _T,_ say _S(U)._ 

If _\T_ fl _U\_ is odd, we are done. So let us suppose that _\T_ fl _U\_ is even. 

**(7.3.9) Lemma.** _There exists a minimum capacity T-cutS{W) in G with U_ e _W orW_ c [ / . 

**Proof.** Let _d(W)_ determine any minimum capacity T-cut. As _\W_ fl _T\ = \W_ (1 _T_ 0 _U\_ + _\W_ fl _T_ fl _(V \ U)\_ is odd, we may assume that _\W'nT(MJ\_ is even (otherwise replace _U_ by its complement and note that the statement of the lemma is invariant under taking the complement of _U)._ Furthermore, since _\U_ fl _T\_ = _\U_ fl _T_ n _W'\_ + _\U_ fl _T_ fl _(V \ W')\_ is nonzero we may assume that _\U_ D _T_ n _W'\_ is nonzero (otherwise replace _W_ by its complement). Note that 

**1(1/ u** **_W)_ n** **_T\_ =** **_\u_ n** **_T\_ +** **_\w_ n** **_T\ - \u_ n** **_w_ n n** 

is odd. The following inequality is easy to verify: 

(7.3.10) _y(S(U_ U _W')) + y(d(U_ 0 _IV')) < y(S(U)) + y(8{W))._ 

But 

_y{d{UUW'))>y{d{W%_ 

since _S(W)_ is a minimum capacity T-cut, and

<!-- page 220 -->

208 Chapter 7. Combinatorial Optimization: Some Basic Examples 

since _S(U)_ is a minimum capacity cut separating _T._ Hence we must have equality in (7.3.10) and the two subsequent inequalities. In particular, this shows that _W \— U_ U _W_ determines a minimum capacity T-cut. □ 

This lemma shows that, if | _T_ f! _U_ | is even, then the problem of finding a minimum capacity T-cut in G can be reduced to two smaller problems. Namely, let _G'_ and _G"_ be the graphs obtained from G by contracting _U_ and _V \U9_ respectively, let _T_ := _T\U9 T"_ := _TCMJ_ , and let _y'_ and _y"_ be the corresponding projections of _y_ on _G_ and G". Find a minimum capacity 7"-cut in _G_ and a minimum capacity r"-cut in _G"._ By Lemma (7.3.9) the smaller of these two cuts will correspond to a minimum capacity T-cut in G. 

This defines a polynomial time algorithm inductively. In fact, let _p((y)y\V\)_ be a polynomial upper bound on the time needed to find a minimum capacity cut _S(U)_ separating _T_ together with the time needed to carry out the contractions. We showed above that such a polynomial exists. Then it follows by induction on _\T\_ that the whole algorithm needs at most _(\T\_ — _l)p((y), \V\)_ time. 

This completes the description of the algorithm for finding a minimum capacity 7-cut. It shows in particular that we can find a minimum capacity odd cut in polynomial time. Therefore, we can solve the separation problem for the perfect matching polyhedron in polynomial time. And hence, by the ellipsoid method, the weighted perfect matching problem can be solved in polynomial time. 

Moreover, we can also decide in polynomial time whether a given graph has a perfect matching. If the answer is yes, we can actually find a perfect matching, i. e., a vertex of PM(G). If the answer is no, then the methods of Chapter 6 yield a solution of (7.3.6), (7.3.7). (One can use this solution to obtain a Tutte-set in polynomial time, but this procedure is rather involved.) 

###### **7.4 Edge Coloring** 

There are some combinatorial optimization problems that do not have a natural formulation as an optimization problem over nice polytopes. One class of examples consists of coloring problems. As an illustration, we consider the edge coloring problem for graphs. 

Let G = _(V,E)_ be a graph. An **edge coloring** of G is a coloring of the edges of G so that no two adjacent edges have the same color. Equivalently, an edge coloring is a partition of the edge set into matchings (since clearly all edges with the same color form a matching). The **edge coloring number (or chromatic index)** _y(G)_ is the minimum number of colors in any edge coloring of G. 

It is again a classical problem of graph theory to determine y(G). HOLYER (1981) proved that this problem is J^-complete. Clearly, the following inequality holds between the maximum degree A(G) and the chromatic index y(G) of any graph: 

A(G) < y(G), 

(7.4.1)

<!-- page 221 -->

7.4 Edge Coloring 209 

and the triangle K3 shows that strict inequality may occur. On the other hand VIZING (1964) proved that for every simple graph G: 





So, for a simple graph G, _y(G)_ is either equal to A(G) or equal to A(G) + 1 (this makes Holyer's result surprising). KONIG (1916) showed that for bipartite graphs equality holds in (7.4.1). 

**(7.4.3) Konig's Edge Coloring Theorem.** _If G is a bipartite graph then the maximum degree_ A(G) _is equal to the edge coloring number y(G)._ □ 

Since the maximum degree A(G) of a graph can be computed trivially, the edge coloring number _y(G)_ of a bipartite graph G can be determined in polynomial time. Konig's original proof of (7.4.3) (using alternating path techniques) also provides a polynomial time algorithm to find an explicit optimum edge coloring. 

To formulate the edge coloring problem for bipartite graphs as a linear program over a polyhedron is not immediate. In order to explain the difficulty let us first formulate the **maximum degree problem** as a linear program (even though this problem is trivial). The problem is to find a maximum cardinality star in a graph _G = (V,E)._ (A **star** is an edge set in which all edges have a common endnode.) It is easy to see that for a bipartite graph the incidence vectors of stars are just the integral solutions of the following system of linear inequalities: 



So the maximum degree in a bipartite graph G is the optimum value of the integral solutions of the following linear program 



The dual of (7.4.4) is 



Note that every edge coloring of G yields an integral solution of (7.4.5). So if we denote the common optimum value of (7.4.4) and (7.4.5) by /z, then we have

<!-- page 222 -->

210 Chapter 7. Combinatorial Optimization: Some Basic Examples 

Konig's edge coloring theorem (7.4.3) implies that for bipartite graphs we have equality above. Equivalently, for bipartite graphs, (7.4.4) and (7.4.5) both have optimum solutions which are integral. By a similar argument we can show that for bipartite graphs, the feasible region of (7.4.4) has only integral vertices. This is not true for the feasible region of (7.4.5). Consider the bipartite graph G of Figure 7.2. The four matchings _{a,c,e}, {a,d,f},_ {6,c,/}, _{b,d,e}_ of G taken with coefficient _\_ and all other matchings of _G_ with coefficient 0 form a vertex of the feasible region of (7.4.5) for G. 

**Figure 7.2** 

Let us see what the general results obtained by the ellipsoid method give us in this situation. 

Suppose G is a bipartite graph. First of all, we can maximize any linear objective function _c_<sup>_T_</sup> _x_ over the feasible region of (7.4.4) by inspecting the sets _8(v)9 v e V(G)._ Hence, by the general methods developed in Chapter 6 we can find a basic optimum solution of the dual problem (7.4.5). Unfortunately, this basic optimum solution need not be integral. Even though we do know that there is a basic integer optimum solution for (7.4.5), we do not know a general method to find it. 

But in this special case (and some other cases that we will describe later) we can find additional properties of the linear programs which enable us to construct an optimum integral solution from an optimum solution. Here is one such trick: 

Let _y_ be any optimum solution of (7.4.5), and let _M_ be a matching of G with _yM >_ 0. Then by complementary slackness - see (0.1.50) - _M_ intersects each maximum size star, as each such star gives an optimum solution for the primal problem (7.4.4). So A(G — _M) =_ A(G) — 1. Deleting M and repeating this procedure we obtain a collection of A(G) matchings partitioning the edges of G, i. e., we obtain in polynomial time a minimum edge coloring of the bipartite graph G. 

##### **7.5 Matroids** 

Matroids are combinatorial abstractions of linear dependence in vector spaces and of certain aspects of graphs. They appear to become more and more central objects in combinatorics, especially in combinatorial optimization and combinatorial geometry. For an introduction to the subject we recommend

<!-- page 223 -->

**7.5 Matroids 211** 

WELSH (1976), and for applications, see BIXBY (1982), IRI (1983), and RECSKI (1988). Here we discuss only some polyhedral and optimization aspects of matroids. 

A **matroid** is a pair (£, _J)_ where £ is a finite set and / i s a set of subsets of _E_ satisfying 

- (7.5.1) _QeJ,_ 

- (7.5.2) _IfT eJ andS ^T then S eJ?,_ 

- (7.5.3) _If_ S, _T eJ and \T\ > \S\ then there exists an element teT\S such that SU{t}e Jf._ 

The elements of _J>_ are called the **independent** sets of the matroid. Three standard examples of matroids are the following. 

**(7.5.4) Linear Matroids.** £ is a finite set of vectors in a linear space and «/ is the collection of linearly independent subsets of _E._ In this case axiom (7.5.3) is equivalent to the Steinitz exchange property. □ 

**(7.5.5) Graphic Matroids.** _E_ is the set of edges of an undirected graph G and _J_ is the collection of all forests in G. □ 

**(7.5.6) Transversal Matroids.** Let _G = (V,E)_ be a bipartite graph with bipartition _{U, W)._ Let _J_ be the collection of subsets of _U_ covered by some matching in G. Then _(U,^)_ is a matroid. 

A simple special case is obtained when all degrees in _U_ are 1. Then the components of the bipartite graph are stars which induce a partition _{U\,_ ..., _Uk}_ of _U,_ and _U'_ £ _U_ is independent if and only if _\U'_ PI _Ui\ <_ 1 for _i =_ 1, ..., fc. These matroids are called **partition matroids.** □ 

If (£, _J)_ is a matroid and _F_ **c** _E,_ then all maximal independent subsets of _F_ have the same cardinality, by (7.5.3). These maximal independent subsets of _F_ are called the **bases** of _F,_ and their cardinality is called the **rank** of _F,_ denoted by _r(F)._ The rank function has the following properties. 

- (7.5.7) r(0) = 0, 

(7.5.8) _S_ <= r _implies r(S) < r(T),_ 

- (7.5.9) _r{S) <_ |S | _for all S_ <= £, 

- (7.5.10) _r(S UT) + r(S_ fl _T) < r(S) + r(T) for all S,T_ c _E._ 

Note that _S_ e _J_ if and only if _r(S) = \S\9_ so a matroid is uniquely determined by its rank function. Property (7.5.8) is called **monotonicity,** property **(7.5.9) subcardinality,** and property (7.5.10) **submodularity.** One can show that every integer valued function _r_ : _2_<sup>_E_</sup> -> _TL_ that satisfies (7.5.7) - (7.5.10) is the rank function of a (unique) matroid. (An example of a submodular function that

<!-- page 224 -->

212 Chapter 7. Combinatorial Optimization: Some Basic Examples 

does not satisfy (7.5.8) and (7.5.9) is the function / : _2_<sup>_V_</sup> -» R that associates with every node set _W_ ^ _V_ of a graph _G = (V,E)_ with edge capacities _ce, e e E,_ the capacity _f{W) :== c(S(W))_ of its cut.) Generalizing the well-known techniques of deleting and contracting edges of a graph we define **deletion** and **contraction** of an element _e e E_ in a matroid _(E, J)_ as follows. Deletion of _e_ results in the matroid _(E \ {e},JV\_ 2<sup>E</sup> ^ ) . Contraction of _e_ results in the matroid _(E \ {e},{S \{e} \ e_ **_e S_** _6 J})_ **if** _{e}_ **_e_** _J,_ **and in the matroid** _(E \ {e},J)_ if _{e} $ J'._ Deletion leaves the rank function on subsets of _E \ [e]_ unchanged, while contraction of _e_ yields the following rank function: 



These operations are very helpful in inductive proofs. 

Matroids are important for combinatorial optimization, since a maximum weighted independent set can be found by a very elementary algorithm, called the greedy algorithm. Let _{E9J)_ be a matroid and _c : E -+_ Q + be a weight function. The problem is to find an independent set of maximum weight. The following method works. 

###### **(7.5.11) Greedy Algorithm.** 

- **(i)** **_Choose an element e\ e E such that_** _{e\}_ **_e J and c(e\) is maximal._** 

- **(ii)** **_Assuming thate\,_ ..., e,** **_are chosen, chooseei+i in E \{e\, ...,_** _et}_ **_such that_** _{e\9_ ..., £j+i} **e** «/ **_and_** _c(ei+\)_ **_is maximal._** 

- **(iii)** **_Repeat (ii) until no such ei+i exists._** 



**(7.5.12) Theorem.** **_The greedy algorithm ends up with a set {e\y ..., er) e J of maximum weight_** 

**Proof.** By axiom (7.5.3) it is clear that the greedy algorithm produces a basis of _E._ So r = _r{E)._ Suppose that the greedy algorithm does not work, i. e., that there is a set {/i,..., _ft} e J_ with larger weight than the greedy solution. As _r_ = _r(E)_ we have _t < r._ Without loss of generality let _c(f) > ... > c{ft)._ As **_c({f\,_** ..., _f}) > c({e\,..., er})_ there is an index _j ,_ 1 < _j < t_ with _c(f) > c(ej)._ By axiom (7.5.3) applied to {/i,...,//} and _{e\9_ ..., ^_i} there is an index / with 1 < _i < j_ such **that** **_f $_** _{eu_ **• • •,** **_ej-i}_ and** _{eu_ **...,** **_eHUfi]_ 6** **_J._ But** **_c{f) > c(fj) > c(ej)9_ which** contradicts the choice of _e}._ D 

It can be shown that matroids are exactly those structures (£,</) satisfying (7.5.1) and (7.5.2) for which the greedy algorithm gives a maximum independent set in _J_ for every weight function _c_ : _E_ -* Q+. 

To discuss the running time of the greedy algorithm we should first understand how a matroid is given. Clearly, if it is given by listing all its independent sets, it is trivial to find an optimum independent set by scanning through this list. This trivial algorithm is polynomial (even linear) in the encoding length. In our examples (7.5.4), (7.5.5), (7.5.6), however, the matroids are given in a

<!-- page 225 -->

**7.5 Matroids 213** 

much more compact form, viz. by a matrix, a graph, and a bipartite graph, respectively. Then enumerating all independent sets would of course require running time exponential in the encoding length of this compact input. The greedy algorithm, however, works in polynomial time, given that any set can be tested for independence in polynomial time. 

This is indeed the case in our examples. For linear matroids (7.5.4) we need to check whether a set of vectors is linearly independent, and this can be done by Gaussian elimination. For graphic matroids (7.5.5) we can decide by depth-first search whether a set contains no cycle (i. e., is a forest), and for transversal matroids (7.5.6) we can test whether a subset of _U_ is covered by some matching with the help of the maximum flow algorithm of Section 7.1 or the matching algorithm of Section 7.3. 

One might think that to describe a matroid by listing all its independent sets is an uneconomical way to do. But in general one cannot do much better. It is known that there are at least 2<sup>2</sup> " matroids on _n_ elements, and so for any encoding there would be n-element matroids with code length at least 2<sup>n/2</sup> . 

So, to get nontrivial algorithmic results about matroids we define the encoding length of a matroid as the number of the elements of _E._ In the running time of a matroid algorithm we count an independence testing as one step. That is, we assume that the matroid is given by some oracle that can be asked if a given set is independent or not. In this model the greedy algorithm is oracle-polynomial. 

As in the previous sections we can formulate the matroid optimization prob­ lem in terms of polyhedra. For any matroid _M = {E,J>)_ let IND(M) be the convex hull of the incidence vectors of independent sets of M, i. e., 



IND(M) is called the **matroid polytope** of M. Then the matroid optimization problem is equivalent to finding max{c<sup>r</sup> x | x **e** IND(M)}. Of course, we know how to solve this (by the greedy algorithm), but yet it will be interesting to formulate this problem as a linear programming problem. The following inequalities, for vectors x **e** R<sup>£</sup> , are trivially satisfied by the incidence vectors of the independent sets of M : 





EDMONDS (1970, 1971) proved that these inequalities suffice: 

**(7.5.15) Theorem.** _For every matroid M_ = _(E,J),_ IND(M) _is the set of all vectors_ x e R<sup>£</sup> _satisfying_ (7.5.13) _and_ (7.5.14). 

**Proof.** Without loss of generality we may assume that each singleton _{e}_ is independent in M. Then IND(M) contains all unit vectors and the zero vector - hence IND(M) has full dimension |£|. 

Let _a_<sup>_T_</sup> _x < b_ be an inequality defining a facet of IND(M). We want to show that _a_<sup>_T_</sup> _x < b_ is a positive multiple of one of the inqualities (7.5.13) or (7.5.14).

<!-- page 226 -->

###### **214 Chapter 7. Combinatorial Optimization: Some Basic Examples** 

Suppose first that _ae <_ 0 for some _e e E._ If there is a set / e _J_ with _eel_ and _a_<sup>_T_</sup> _x_<sup>_l_</sup> = _b,_ then _J := I \ {e}_ e _J_ and _a_<sup>_T_</sup> _x_<sup>_J_</sup> _> b_ which contradicts the validity of _a_<sup>_T_</sup> _x < b._ Hence _xe_ = 0 holds for all points of the facet IND(M) fl _{x e_ R<sup>£</sup> | _a_<sup>_T_</sup> _x_ = 6}. Thus, this is the same facet as IND(M) _H {x \ xe =_ 0}, which implies that _a_<sup>_T_</sup> _x < b_ is a positive multiple of —xe < 0. Suppose now that _ae >_ 0 for all e e £ , and set F := _{e e E \ ae >_ 0}. We claim that _a_<sup>_T_</sup> _x < b_ is a positive multiple of x(F) < _r(F)._ To prove this we show that if / e _J_ and a<sup>r</sup> /<sup>7</sup> = b then _y}(F) — r(F),_ i. e., / fl _F_ is a basis of _F._ For, suppose there is an element _f e F \I_ such that /' := (/ fl _F)_ U {/} e _J'._ Then a<sup>r</sup> /<sup>7</sup> = _a_<sup>_1_</sup> _x_<sup>_1_</sup> _+_<sup>_a_</sup> _f> aTll = b,_ contradicting that _aTx < b_ is a valid inequality for IND(M). □ 

Now that we have a description of IND(M) by linear inequalities we could try to replace the greedy algorithm by the ellipsoid method. But there is no obvious way known to check whether a vector _y e d^_ satisfies the inequalities (7.5.13) and (7.5.14). 

We can, however, use the ellipsoid method the other way around: since we can solve the strong optimization problem for IND(M) in polynomial time by the greedy algorithm, we can also solve the strong separation problem for IND(M) in polynomial time - see Theorem (6.4.9). That is, we can test in polynomial time whether a given nonnegative vector y e Q<sup>£</sup> satisfies _y(F) < r(F)_ for all _F ^ E._ This algorithm for testing membership in IND(M), resulting from the ellipsoid method, is far from being practical - it shows just the polynomial solvability of this problem. CUNNINGHAM (1984) designed a direct combinatorial algorithm for the separation problem for matroid polytopes based on augmenting path techniques. 

The above can be extended considerably by considering _intersections_ of matroids. Many combinatorial structures can be viewed as the common independent sets (or common bases) of two matroids. For instance, the set of r-arborescences in a digraph _D = (V9A)_ is the set of common bases of the graphic matroid of the underlying undirected graph of _{V,A \ d~(r))_ and the partition matroid coming from the partition _{S~(v) \ v_ e _V \ {r}}_ of _A \ S~(r)._ Furthermore, matchings in a bipartite graph are the common independent sets of two partition matroids. 

If Mi = _(E^i)_ and M2 = _(E,J2)_ are two matroids on the same ground set _E,_ their **intersection** is the pair _M\_ fl M2 := _{E,J\_ H ^ ) - In general this intersection is not a matroid; nevertheless, as was detected by Edmonds, two nice properties are maintained: the polynomial time solvability of the optimization problem over _J\_ fl _J1_ and the linear description of the associated polytope. Let us consider the polytope associated with the intersection of two matroids, defined as follows: 

IND(Mj fl M2) := conv{*<sup>7</sup> | / _e Jx_ fl _J2}._ 

EDMONDS (1970) proved the following theorem. 

**(7.5.16) Theorem.** _Let M\,Mi be two matroids on the same ground set E. Then_ 

IND(Mj HM2) = IND(Mj) fl IND(M2),

<!-- page 227 -->

**7.5 Matroids 215** 

**/. e., IND(Mi H M2)** **_is determined by the inequality system_** 



w/?ere rf /s /7?e _rank function ofMu i =_ 1,2. 

**Proof.** Clearly IND(M, H M2) c IND(M0 H IND(M2). To show the reverse inclusion, we use induction on |£|. For _E_ = 0, the theorem is trivial. So let £ ^ 0 and let y be a vertex of the polytope IND(Mi) H IND(M2). We prove that y is integral, which clearly implies that _y_ e IND(Mi HM2). 

We first show that _y_ has at least one integral component. We may assume _y >_ 0. Let _3T{ := {S ^ E \ y(S)_ = _rt(S)}, i_ = 1,2. Then note that ^ , and ^ 2 are closed under union and intersection, since, if S, _T e 2rx,_ then by (7.5.10): 



and so we must have equality throughout. We define two equivalence relations ~z _(i =_ 1,2) on _E_ as follows: 

e ~,- / if either _e =_ /, or there is no subset S c £ with _S_ e ^ , and |sn{«,/H = i. 

Let _Ai, ...9Ak_ be the equivalence classes of ~i and let _B\,_ . . . , 5 / be the equivalence classes of ~2. If 5 _e&~u_ then _S_ is the union of classes _A\._ Similarly, if _S_ e ^"2, then _S_ is the union of classes _Bj._ 

Since _y_ is a vertex of the polytope defined by the inequalities (i) and (ii) having no 0-component, it is the unique solution of equations of the form _x(F) =_ min{ri(F),r2(F)}. By our definitions, _y_ is therefore the unique solution of the equations 



It follows that the normal vectors of these equations, i. e., the incidence vectors _X_<sup>_s_</sup> _,_ Se«fiU _9~ly_ span R<sup>£</sup> ; and since / , S e J j U n is the sum of vectors _x_<sup>_Aj_</sup> or _x_<sup>_Bj_</sup> by the remark above, the vectors _{x_<sup>_Al_</sup> I _i_ = 1, . • •, _k]_ U _{x_<sup>_Bj_;</sup> I _j_ = 1, .. •, /} also span R<sup>£</sup> . This implies that _k + l >\E\,_ and in fact, strict inequality must hold as _x_<sup>_M_</sup> + • • • + _X_<sup>_Ak_</sup> _= X_<sup>_Bl_</sup> + • • • + _X_<sup>_8_</sup> _'-_ 

Without loss of generality we may assume that _k >_ ±|E|. Then one of the classes _At_ must be a singleton, say _A\ =_ {/}. Let 



Since «^i is closed under union and intersection, _U_ and _V_ are also in n Moreover, K \ 1/ = {/}. Namely, e e F \ [ / implies that for every set _S eFu e_ G 5 if and only if / e S, and this means, _e ~\ f._ But since 4i = {/} there is no

<!-- page 228 -->

**D** 

216 Chapter 7. Combinatorial Optimization: Some Basic Examples 

no element _e j^f_ with _e ~\ f._ Therefore, we get _U_ U {/} = _U_ U _V,_ and since _U_ and _V_ are in _STX, U_ U {/} e ^ j . Hence 

_y, = y(U_ U K) _-y(U)_ = r,(C/ U K) - r,((/); 

and thus )>/ is an integer. Therefore, _y_ has at least one integral component, say _y/9_ which clearly is either 0 or 1. 

If _y/_ = 0 then delete / from _M\_ and M2 to obtain _M[_ and M 3. The vector _y'_ obtained from _y_ by projecting _y_ onto R<sup>£</sup> ^^ is a vertex of IND(M[) H IND(M2). So, by the induction hypothesis, _y'_ is integral. Thus _y_ is also integral. 

If _yf_ = 1 we conclude similarly by contracting / in the matroids _M\_ and **M2. □** 

From this theorem one can derive the following important formula. 

**(7.5.17) Corollary.** _Let M\ = (E,J\) and_ M2 = _{E,J2) be two matroids, with rank functions r\ and_ r2, _respectively. Then_ 

max{|/| 1 / 6 / ^ / 2 } = minjr^S) + _r2(E \ S) \ S_ c _E}._ 

Polynomial time algorithms to find a maximum weight common independent set of two matroids were given by EDMONDS (1979), FRANK (1981a), and LAWLER (1975). These algorithms are much more involved than the greedy algorithm. Here we show that polynomial solvability of this problem also follows from the ellipsoid method and the greedy algorithm. 

In fact, we mentioned before that the strong separation problem for matroid polytopes is solvable in polynomial time using the greedy algorithm and the ellipsoid method. Therefore, we can solve the strong separation problem for the intersection of two matroid polytopes. So by the ellipsoid method again we can solve the optimization problem for the intersection of two matroid polytopes in polynomial time - see Exercise (6.5.18). As we have shown in Theorem (7.5.16), the convex hull of the incidence vectors of the common independent sets of two matroids is equal to the intersection of two matroid polytopes, we can find a maximum weight common independent set of two matroids in polynomial time (as we can find an optimum vertex of IND(Mi H _Mi))._ 

By the same procedure, we can optimize over the intersection of three or more matroid polytopes. Alas, the vertices of such an intersection are generally not integral, i. e., there is no extension of Theorem (7.5.16) to three or more matroids. Actually, the problem of finding a maximum cardinality common independent set of three matroids (even of three matroids as simple as partition matroids) is J^-complete. One such example is the asymmetric traveling salesman problem which can be represented as the intersection of two partition matroids and a graphic matroid. 

We now give some examples of matroid polyhedra. First, consider the graphic matroid (7.5.5) of a graph _G_ = _(V,E)._ By Theorem (7.5.15), the convex hull of the incidence vectors of all forests of G, called the forest polytope of G,

<!-- page 229 -->

**7.5 Matroids 217** 

is the polytope defined by the nonnegativity constraints (7.5.13) and the rank inequalities (7.5.14). In the graphic matroid on £, the rank of a set _F_ c £ is the maximum number of edges of a forest contained in _F,_ i. e., 

_r(F) = \V\-_ number of components of ( _V_ , _F)_ . 

We show that the system 



is a complete linear description of the forest polytope. First of all, each of the inequalities (7.5.18) is implied by the system given in Theorem (7.5.15), as _r{E{W)) < \W\ — \._ Conversely, given a rank inequality _x(F) < r(F),_ let (Fi,Fi), ..., _(Vk,Fk)_ be the components of _{V,F)._ Then 



holds for each vector _x_ satisfying (7.5.18). So _x(F) < r(F)_ is implied by (7.5.18). Since we can optimize over (7.5.18) in polynomial time with the greedy algorithm we can solve the strong separation problem for (7.5.18) in polynomial time. (A combinatorial algorithm for this problem based on flow techniques has been designed by PADBERG and WOLSEY (1984).) 

Second, let _D_ = _(V,A)_ be a digraph and, for every node _v_ e _V,_ let a nonnegative integer _bv_ be given. Call a set _B_ c _A_ independent if _\B_ H _5~(v)\ < bv_ for all _v e V._ These independent sets form a partition matroid on _A -_ cf. (7.5.6). It is easy to see that for a complete description of the convex hull of all incidence vectors of this partition matroid on _A,_ the following inequalities suffice 



So the separation problem for the polytope associated with the partition matroid defined above and a given vector _y_ can be solved by substituting _y_ into the inequalities (7.5.19). 

We shall now intersect these two matroid polyhedra. Let _D = (V,A)_ be a digraph and let r e _V_ be a vertex, called the root. We may assume that r is not entered by any arc. Let _bv =_ 1 for all _v_ e _V._ Consider the forest matroid on _A_ (induced by the underlying graph of _D)_ and the partition matroid defined by the vector _b_ e _WL_<sup>_V_</sup> _._ Theorem (7.5.16) then implies that the convex hull of the incidence vectors of the sets independent in both matroids is given by

<!-- page 230 -->

218 Chapter 7. Combinatorial Optimization: Some Basic Examples 

The vertices of this polytope are the incidence vectors of all branchings in _D._ To obtain the convex hull of the r-arborescences we may simply set the constraints (ii) of (7.5.20) to equality; namely, by this we obtain a face of the polytope defined by (7.5.20) whose vertices are integral (since the polytope is integral) and which are incidence vectors of branchings in which every node except r is entered by exactly one arc. These arc sets are the r-arborescences in _D._ Now we observe that the inequalities _x{A(W)) < \W\_ — 1 with _r e W_ are superfluous, namely in this case _x(A(W)) < ^JV&[y^^r_ Moreover, if 0 _4_<sup>_1_</sup> _W_ ^ _V \_ {r} then we can transform inequality (iii) as follows: 

**_x{A{W)) <_ |** **_W\ -_ 1 <^=>** **_x(A(W))_ - ]T** **_x(S-(v))_ < -1 <=^>** **_x(3-{W)) >_ 1.** _veW_ 

Therefore, we can conclude that the convex hull of the incidence vectors of all r-arborescences in _D_ is given by 



Again, we can optimize over this polytope in polynomial time, and we can solve the strong separation problem for (7.5.21) in polynomial time. 

We leave it to the reader to explore the relation of the polytope (7.5.21) to the polytope (7.2.2), in particular to derive from the integrality of (7.5.21) the integrality of (7.2.2). 

###### **7.6 Subset Sums** 

Most of the polynomial time combinatorial optimization algorithms we have treated in this chapter were obtained using just the ellipsoid method. In Chapter 6, the main role of basis reduction was in handling non-full-dimensional polyhedra. Typically, the polyhedra occurring in combinatorial optimization are, however, either full-dimensional or can easily be transformed into such polyhedra. In fact, in GROTSCHEL, LOVASZ and SCHRIJVER (1981) a number of combinatorial applications were derived using rounding procedures not more sophisticated than continued fractions. (To obtain strongly polynomial algorithms, however, the use of basis reduction seems much more essential.) In this section we illustrate that basis reduction can sometimes be used directly in designing polynomial time algorithms in combinatorial optimization. This application is due to LAGARIAS and ODLYZKO (1983). 

Let us start with a story. Assume that a small company sends out bills for amounts _a^ai,_ ..., _am_ respectively. After a month, they get a report from their bank that a total amount of _b_ has been transferred to their account. Since this is less than the total outstanding amount, they want to write letters to those

<!-- page 231 -->

7.6 Subset Sums 219 

costumers who have not paid. But the bank does not tell _which_ of the amounts a, have arrived, and the company tries to figure this out by trying to find a subset of the numbers _at_ that adds up to _b._ 

Of course, there may be several solutions (the most trivial way in that this can happen is when two of the af's are equal), and then finding this subset does not definitely indicate whom the company should urge. But if the numbers a, are large compared with _n_ and sufficiently random then - as we shall see - it is unlikely that two subsets of them would sum up to exactly the same amount. Mathematically, the problem is the following: 

**(7.6.1) Subset Sum Problem.** _Given n positive integers a\, ..., an, and a positive integer b, find a subset {iu_ .., _ik] of {I, ..., n) such that_ 



Another way to put this is that we are looking for a nontrivial {0, l}-solution to the following equation: 

(7.6.2) _a\X\_ + ... + _anxn — by=Q._ 

Problem (7.6.1) is known to be >"^-complete - see GAREY and JOHNSON (1979). This seems to be of little help to the company. But the company can try to make use of some special features of the problem. First of all, we know: 

- (7.6.3) _Equation_ (7.6.2) _has a nonzero_ {0,1} _-solution._ 

To locate the customers who have paid it is essential to be sure that (7.6.2) has a unique nontrivial {0, l}-solution. In fact, if the a, are large and random the subsequent Lemma (7.6.5) shows that the company may even expect the following stronger condition to hold: 

- (7.6.4) _Equation_ (7.6.2) _has a unique nonzero_ {0, _1}-solution, and every nonzero integral solution of_ (7.6.2) _that is not a multiple of this unique solution has at least one component whose absolute value is at least 2_<sup>_n_</sup> _._ 

**(7.6.5) Lemma.** _Let {iu ...,ik} ^ {U .-,*} be nonempty and let N be a posi­ tive integer. Suppose that the integers ax■ (i =_ 1, ..., _n) are chosen independently and uniformly from {I, ..., N} and let b := ah+... + ak. Then_ (7.6.4) _is satisfied with probability larger than_ 1 - _2_<sup>_{n+2)n_</sup> _/N._ 

**Proof.** By the choice of _b,_ (7.6.2) has a nonzero {0, l}-solution _(xux2,_ ..., x„, _y)_<sup>_T_</sup> _,_ say. Suppose (7.6.2) has a solution violating (7.6.4), i. e., there is a nonzero integral vector (*!,..., _xn,y)_<sup>_T_</sup> satisfying (7.6.2) and |x,| < _2_<sup>_n_</sup> _(i =_ 1, ..., «), _\y\ < 2_<sup>_n_</sup> that is not a multiple of (xi, ..., _xn,y)_<sup>_T_</sup> _._ Then

<!-- page 232 -->

220 Chapter 7. Combinatorial Optimization: Some Basic Examples 

gives a nonzero vector (xi, ..., _xn)_<sup>_T_</sup> satisfying 



Consider now any fixed nonzero integral vector x := (xi, ..., _xn)_<sup>_T_</sup> _._ Since the a,are chosen uniformly and independently from {1, ..., _N}9_ trivially the probability that the a* satisfy (7.6.6) is not larger than _1/N._ Since the number of integral vectors satisfying (7.6.7) is smaller than 2<sup>(n+2)n</sup> , it follows that the probability that (7.6.6) has a solution satisfying (7.6.7) is smaller than _2^_<sup>_2)n_</sup> _/N._ This implies the statement of the lemma. □ 

The significance of assumption (7.6.4) is not only that it is satisfied with high probability (if _N_ is large enough) but also that, if it is satisfied, the subset sum problem can be solved in polynomial time, using basis reduction: 

**(7.6.8) Lemma.** _There exists a polynomial time algorithm that, forgiven positive integers a\, ._ .., _an, and b, either_ 

- (i) _supplies a nonzero integral solution of (1.6.2) where all components have absolute value less than 2_<sup>_n_</sup> _, or_ 

- (ii) _proves that the subset sum problem has no solution._ 

_In particular, if (7.6.4) is satisfied the algorithm solves the subset sum problem._ 

**Proof.** For _n_ = 1 the problem is trivial. So assume _n > 2._ First, consider the integral vectors (xi, ..., _xn,y)_<sup>_T_</sup> that satisfy equation (7.6.2). These form a lattice _L._ Using the polynomial time algorithm of Corollary (5.4.10) we can construct a basis of _L._ Next we run the algorithm of Theorem (5.3.16) to find a reduced basis (fei, ..., _bn,bn+\)_ of the lattice _L._ 

We consider 2 cases. 

Case 1: ||fci||oo < _2_<sup>_n_</sup> _._ So we can conclude with (i). 

Case 2: **HMoo** > 2". By Theorem (5.3.13) (b), _\\bx\\ < 2_<sup>_n/2_</sup> _min{\\b\\ \beL,b^0}._ Hence min{||fc|| | _b e L,b =fi_ 0} > _2_<sup>_n/2_</sup> _> y/n +_ 1. This shows that _L_ contains no nonzero {0, l}-vector, and thus we can conclude with (ii). 

In particular, if (7.6.4) is satisfied, the vector _b\_ yields a solution for the subset sum problem. □ 

Combining these two lemmas, we immediately have the following theorem due to LAGARIAS and ODLYZKO (1983). 

**(7.6.9) Theorem.** _There exists a polynomial time algorithm that finds a solution of the subset sum problem_ (7.6.1) _with probability at least_ 1 _—2^_<sup>_n+2)n_</sup> _/N, if the given integers a\, ...,an are chosen independently and uniformly from_ {1, ...,N} _and if the given integer b is chosen such that the subset sum problem has a solution._ □

<!-- page 233 -->

7.7 Concluding Remarks 221 

The condition (7.6.4), which guarantees the success of the algorithm of Lemma (7.6.8), seems, even in the case of the introductory example, rather strong and somewhat artificial. But exactly this condition is satisfied if one tries to break so-called knapsack-based cryptosystems with high redundancy rate. The methods sketched in this section imply that most such cryptosystems are insecure in some sense. 

For instance, the basis reduction method was employed by ADLEMAN (1983) to break the single iteration Graham-Shamir scheme, by ADLEMAN (1983) and LAGARIAS (1984) to attack doubly iterated Merkle-Hellman schemes, by LAGARIAS and ODLYZKO (1983) to cryptoanalyse Merkle-Hellman und Graham-Shamir schemes with low information rate and by BRICKELL (1985) to show the insecurity of the iterated Merkle-Hellman, iterated Graham-Shamir schemes and Shamir's ultimate knapsack scheme. 

###### **7.7 Concluding Remarks** 

In this chapter we have discussed several problems that illustrate some of the standard techniques that are used to apply the ellipsoid method and diophantine approximation to combinatorial optimization problems. The framework of this approach can be described as follows. Most combinatorial optimization problems can be transformed into the following form: 

_Given a finite set S of vectors in_ R" _and a linear objective function c, find a vector x e S maximizing c_<sup>_T_</sup> _x over S._ 

There is of course a trivial finite algorithm to solve this problem: Scan all elements of _S._ To do better we have to assume that _S_ is structured, i. e., that _S_ is encoded in much less space than the encoding length of _S._ For instance, _S_ may be the set of incidence vectors of r-arborescences, r-cuts, perfect matchings, odd cuts etc. in a digraph or graph; so in these cases 5 is given by specifying this digraph or graph (plus an expression (name) of bounded length like "perfect matchings in", "odd cuts in" ...). 

Our starting point for investigating these problems from a polyhedral point of view and for applying the ellipsoid method is the observation that 



The set conv(S) is a poly tope, and hence it can be described by a finite system of linear inequalities 



So our combinatorial optimization problem is equivalent to the linear program

<!-- page 234 -->

222 Chapter 7. Combinatorial Optimization: Some Basic Examples 

It may happen in some very fortunate cases that such inequalities can be easily found and listed as in the case of perfect matchings of bipartite graphs - cf. (7.3.4). 

In other cases, _m_ is exponentially large but the system still has a nice characterization in the sense that there is a polynomial time algorithm to test whether a given point satisfies all inequalities, and if not, to find a violated inequality. Then the ellipsoid method can be applied to solve the combinatorial optimization problem in polynomial time. In this approach the combinatorial difficulties are concentrated on finding the set of inequalities describing conv(S). Historically, such systems of inequalities were frequently derived as by-products of polynomial time algorithms. As we saw before, often there are fairly short direct proofs of such polyhedral characterizations. The ellipsoid method shows that the implication can be turned around and that a polyhedral characterization can directly give the polynomial solvability of a problem. 

Sometimes, dual solutions of (7.7.2) are of combinatorial interest, e. g., they may give a Tutte-set as in Section 7.3. We have also seen an example where certain integral dual solutions are of primary interest, namely the edge colorings of bipartite graphs in Section 7.4. If the primal problem can be solved in polynomial time, the general methods of Chapter 6 enable us to find basic optimum dual solutions in polynomial time. However, these basic dual solutions may not be integral, even if integral optimal dual solutions exist. So they may not correspond to the desired combinatorial structures (like Tutte-sets or edge colorings). No general method is known to obtain integral optimum dual solutions, but in many cases special properties of the problem may be used to construct such solutions from any optimal dual solution. 

In most cases the original linear program (7.7.2) is also beyond control in various respects: 

- _There is (usually) no (nontrivial) characterization of a linear system known describing_ conv(S). 

- _The problem of deciding whether an inequality belongs to such a system is often at least as hard as the original optimization problem._ 

- _Sometimes, even if such a system of inequalities is known, deciding whether a point satisfies all these inequalities is not the least bit easier than the original problem._ 

But even in such cases the methodology described before might be quite helpful - even for practical purposes, a matter we were not concerned too much about yet. The idea behind this approach is the following. 

Quite frequently it is possible to determine some large classes of inequalities that define facets of conv(S) and for which one can check in polynomial time whether a given point satisfies them or not. Thus, using the ellipsoid method, one can optimize over these inequalities in polynomial time - theoretically. 

It is known that the ellipsoid method is not the most efficient algorithm in practice. So one simply replaces the ellipsoid method by the simplex method (or whatever linear programming algorithm one prefers) and proceeds in the same manner by iteratively adding cutting planes. That is, one chooses some classes of valid inequalities for conv(S), all facet defining if possible, for which the separation problem is solvable in polynomial time. If no polynomial time

<!-- page 235 -->

7.7 Concluding Remarks 223 

separation algorithms exist (or if they are too time consuming), well-designed and fast separation heuristics may also do. Then one chooses an initial linear programming relaxation, finds an optimum vertex solution, and checks whether the optimum solution is in _S._ If not, one searches the chosen classes for inequalities violated by the present optimum, adds them to the linear program and continues until a point is found that optimizes the given objective function over the inequalities considered. If the point is in _S_ the problem is solved. If it is not in S, usually a very good bound on the optimum value of the original problem is obtained. 

There are a number of hard combinatorial optimization problems where the known classes of facet defining inequalities are rather good approximations of conv(S), so that in practical computations optimum solutions over these inequalities often turn out to be in _S._ Even if the solutions obtained this way are not in conv(S) they may be very helpful in a branch-and-bound framework - see GROTSCHEL (1982), PADBERG and GROTSCHEL (1985). These methods are not polynomial, but they work reasonably well in practice. 

Inspired by this practical experience one may even go back to the starting point and use these ideas to solve problems known to be in _&>_ with nonpolynomial cutting plane techniques. This has for instance been done in GROTSCHEL and HOLLAND (1985) for the perfect matching problem. The simplex method is used to solve the linear program (7.3.3) (without integrality conditions). If the solution is integral, one terminates. Otherwise separation heuristics and, if these fail, the separation algorithm of PADBERG and RAO (1982) for this problem - cf. Section 7.3 - is used to find violated odd cut constraints. These are added to the present LP, and the simplex method is called again, etc. This method is guaranteed to terminate in finite (but not in polynomial) time. Practical computational experi­ ence has shown that for large problems, say at least 300 nodes, this cutting plane method is compatible with the best known combinatorial algorithms. Whether for other combinatorial optimization problems such cutting plane algorithms are also competitive with the best combinatorial methods remains to be explored. 

The significance of the ellipsoid method in combinatorics is not in suggesting alternative techniques to efficient algorithms. Rather, one can _prove the existence_ of a polynomial time algorithm for many problems by the techniques described above quite easily. This points out those problems for which the search for practically efficient (combinatorial and not ellipsoidal) polynomial time methods should start. We shall give a number of examples in subsequent chapters where the only polynomial time algorithms known to date use the ellipsoid method (minimization of submodular functions, finding maximum stable sets and minimum colorings of perfect graphs). Here a field of research is opened, namely, finding "really good" combinatorial algorithms for these problems. 

One way to view the techniques described in this chapter is that the ellipsoid method reduces one combinatorial problem to another one. Examples, already mentioned, are the reduction of the minimum r-arborescence problem to the minimum r-cut problem, the reduction of the minimum perfect matching problem to the minimum odd cut problem, etc. The ellipsoid method can again be applied to reduce the minimum r-cut problem to the minimum r-arborescence problem, and the minimum odd cut problem to the minimum perfect matching problem,

<!-- page 236 -->

224 Chapter 7. Combinatorial Optimization: Some Basic Examples 

etc. It is thus a matter of taste for which of these problems one wants to design a polynomial time algorithm. The ellipsoid method automatically yields a polynomial time algorithm for the other. 

To go further, one might think of using the ellipsoid method as a unifying procedure that - supplemented with trivial transformations - reduces any polynormally solvable combinatorial optimization problem to a "basic problem" for which a very simple polynomial time algorithm is known. As we shall see in Chapter 10, one such "almost basic problem" is the polymatroid optimization problem, which can be easily solved with the greedy algorithm. We shall show that quite a large number of combinatorial optimization problems can be reduced to this problem using the ellipsoid method and simple transformations.

<!-- page 237 -->

##### *** Chapter 8** 

### **Combinatorial Optimization: A Tour d'Horizon** 

In Chapter 7 we have introduced several basic combinatorial optimization prob­ lems, and we have shown in detail how the ellipsoid method and basis reduction together with polyhedral information about these problems can be used to design polynomial time algorithms. In this chapter we give an overview about combi­ natorial optimization problems that are solvable in polynomial time. We also survey important theorems that provide polyhedral descriptions of the polytopes associated with these problems. We indicate how these results can be employed to derive polynomial time algorithms based on the ellipsoid method and basis reduction. The results of this chapter are presented in a condensed form, to cover as much material as possible. 

For most of the problems considered, the strongly polynomial time solvability of the problems follows directly from Theorem (6.6.5). This holds for all "primal" problems in particular. Among the "dual" problems we treat, there are a few exceptions. Sometimes the standard procedure does not work but there are ad hoc methods with which strong polynomiality can be derived. For instance, the algorithm given for the arborescence packing problem (8.4.11) is not strongly polynomial, but using a method of MADER (1983) it can be made strongly polynomial. In a few cases our polynomial time procedures do not translate into strongly polynomial ones, e. g., the algorithm given for the halflntegral multicommodity cut packing problem (8.6.4) for certain types of graphs does not seem to be modifyable into a strongly polynomial one. If we allow the operation of rounding a number to the nearest integer among the elementary arithmetic operations, all these algorithms can, however, be made strongly polynomial. 

##### ***8.1 Blocking Hypergraphs and Polyhedra** 

Many combinatorial optimization problems can be nicely treated in the following framework, due to FULKERSON (1968, 1971) and LEHMAN (1965). 

A **hypergraph** _H_ is a finite set of finite sets. The elements of Utf are called the **nodes** of f/, and the elements of _H_ are called the **edges** of _H._ A **clutter** is a hypergraph in which no edge contains another. 

The **blocker** BL(tf) of a hypergraph _H_ is the set of all inclusion-minimal sets intersecting all edges of _H._ So BL(tf) is a clutter. For example, given a strongly connected digraph _D = {V,A)_ and r e _V,_ the set _H_ of all r-cuts of _D_ forms a hypergraph with node set _A \ S~(r);_ its blocker BL(H) is the set of all r-arborescences of _D_ - see Section 7.2.

<!-- page 238 -->

226 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

The following result is elementary. If _H_ is a clutter, then 



We shall be interested in finding an edge with minimum weight in a hy­ pergraph with nonnegative weights on its nodes. To formulate this problem polyhedrally, we consider the **dominant of the incidence vectors of the edges of** _H,_ denoted by dmt(H), i. e.: 



We can use the blocker _BL(H)_ of _H_ to obtain valid inequalities for the dominant of if: 



where _x(F) := J]eeF xe. A_ hypergraph _H_ has the **max-flow min-cut property** (or **Q+-max-flow min-cut property,** or Q+-M **FMC property)** if (8.1.3) is sufficient to describe dmt(H). Clearly this is equivalent to saying that the polyhedron described by (8.1.3) has integral vertices only, i. e., the system (8.1.3) is TPI. To digest the name, the reader may work out that the hypergraph of (r,s)-cuts in a digraph has the max-flow min-cut property. This definition is due to LEHMAN (1965). The significance of it is that _H_ has the max-flow min-cut property if and only if for every weight function w : _UH_ -> Z +, 



This is an immediate consequence of the duality theorem of linear program­ ming. Lehman proved the following interesting fact. 

**(8.1.5) Theorem.** _A hypergraph has the max-flow min-cut property if and only if its blocker has._ 

**Proof.** Recall the definition of the blocker bl(5) of a set _S_ c ]R^ given in Section 0.1, and observe that the max-flow min-cut property is equivalent to the equation 



Using (8.1.1) and applying the operator bl to (8.1.6), we get 

bl(dmt(BL(BL(tf)))) = bl(dmt(tf)) = bl(bl(dmt(BL(tf)))) 

= dmt(BL(//)). 

**□**

<!-- page 239 -->

**8.1 Blocking Hypergraphs and Polyhedra 227** 

It will be interesting to see in the examples that follow how this simple result implies the equivalence of rather different min-max results. 

The right hand side of equation (8.1.4) is of additional combinatorial interest if there is an integral optimal system of the 2's. In this case, the maximum can be interpreted as a maximum packing of edges of the blocker. If this happens for each w : _\JH_ -► _Z+,_ the hypergraph BL(H) is said to have the _Z+_ **-max-flow mincut property** (Z+-MFMC **property).** In other words, _BL(H)_ has the Z+-MFMC property if the system (8.1.3) is TDI. Lehman's theorem (8.1.5), however, does not extend to the _Z+_ -max-flow min-cut property - consider, e. g., the hypergraph of triangles in X4. 

Even if it does not have the max-flow min-cut property, the blocker of a hypergraph _H_ provides an integer programming formulation of the problem of finding a minimum weight member of a hypergraph, namely, for every weight function w : UH -> Q+, 



Then we may consider the LP-relaxation, its dual, and the associated integer linear program, which are related as follows: 















Similarly for the blocker BL(H) of _H_ we have:

<!-- page 240 -->

228 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 



The first and last programs in (8.1.8) and (8.1.9) have combinatorial contents. The first lines express the problem of finding a minimum weight edge of a clutter or, equivalently, finding a minimum weight node cover for its blocker. The last lines are problems of packing edges of a clutter. The two middle lines may be viewed as fractional versions of these problems. 

We know by Lehman's theorem that, if the first inequality in (8.1.8) holds with equality for all _w >_ 0, then so does the first inequality in (8.1.9), and vice versa. We also know from Theorem (0.1.53) that, if the second inequality in (8.1.8) holds with equality for all w > 0 then so does the first inequality in (8.1.8). So in this case, _BL(H)_ has the Z+-MFMC property. Similar results hold with _H_ and BL(H) interchanged. 

The results described above can be exploited algorithmically in the following way. Whenever _H_ has the max-flow min-cut property, equality holds in the first inequality of (8.1.8), and thus, we have a linear programming formulation of the problem of finding a minimum weight edge of a hypergraph. By the results of Chapter 6, this linear program can be solved in polynomial time if and only if the separation problem for the inequality system (8.1.3) can be solved in polynomial time. Given _y e_ R<sup>u//</sup> , the nonnegativity constraints here are easy to check. The separation problem for the blocking constraints (b) of (8.1.3) is equivalent to finding an edge _F* e BL(H)_ of minimum weight _y(F*)._ If _y{F*) <_ 1, then _x(F_<sup>_m_</sup> _)_ > 1 is a violated inequality, otherwise _y_ satisfies (8.1.3). Summing up these considerations and using Theorems (6.4.9) and (6.5.14) we obtain the following result. 

**(8.1.10) Theorem.** _There exist oracle-polynomial time algorithms that, for any hypergraph H with_ f/?eQ+-MFMC _property given by its underlying set V_ = _[j H and by an oracle that, for every weight function c_ : _V_ -► Q+, _returns a minimum weight edge ofH, solve the following problems:_ 

- (a) _given any weight function w_ : _V_ —► Q+, _find a minimum weight edge of_ BL(H); 

- (b) _given any weight function w_ : _V_ -► Q +, _find edges E\, ..., Et of H and positive rationals X\, ...,kt such that A\x_<sup>_E[_</sup> + ... + _hx_<sup>_Et_</sup> _<_ w _and such that k\+ ... + Xt is as large as possible;_ 

- (c) _the problem in_ (b) _with H replaced byBL(H)._ □ 

If a hypergraph _H_ has the Z+-max-flow min-cut property then (8.1.4) provides a linear programming formulation of the problem of finding a maximum un­ packing of the edges of _H._ However, though the existence of an integral optimum solution of this LP is guaranteed, the ellipsoid method may fail to find

<!-- page 241 -->

**8.2 Problems on Bipartite Graphs 229** 

it, and we do not know any general procedure to calculate an integral optimum solution from a fractional one that works for all hypergraphs with the Z+-maxflow min-cut property. Nevertheless, in all cases we know of, special techniques like "uncrossing" (to be described later in this chapter - see, e. g., (8.4.5)) yield such integral optimum solutions. 

As described above for hypergraphs with the max-flow min-cut property, there is an oracle-polynomial time algorithm to find a minimum weight edge of a hypergraph _H_ if and only if there is such an algorithm for the same problem for the blocker of _H._ For all hypergraphs with the max-flow min-cut property we know, the minimum weight edge problem is in fact solvable in oracle-polynomial time. An outstanding open problem is the following: Is there an oracle-polynomial time algorithm that, for any hypergraph _H_ (given by an oracle telling whether a given set belongs to _H_ or not) with the max-flow min-cut property and for any w : _UH_ -► Q +, finds a minimum weight edge? 

In Section 0.1 we have not only introduced blocking polyhedra but also antiblocking polyhedra. Analogously, one can define the antiblocker of a hyper­ graph. This notion gives rise, at least partially, to similar results as above, but is best treated in the framework of perfect graphs, and is therefore postponed to Section 9.2. 

###### ***8.2 Problems on Bipartite Graphs** 

In this section we discuss a number of optimization problems defined on bipartite graphs that will turn out to be basic to many other combinatorial optimization problems. They are basic in the sense that a wide range of combinatorial optimization problems and almost all combinatorial min-max relations contain a bipartite graph problem as a - generally nontrivial - special case. For instance, the matching problem for bipartite graphs can be considered as a special case of the max-flow problem, of the matching problem for general graphs, of the stable set problem for perfect graphs, and of the matroid intersection problem. 

First let us recall some definitions and notation. Let _G =_ (K,£) be a graph. A **matching** is a collection of pairwise disjoint edges. The **matching number** of G, denoted by v(G), is the maximum size of a matching. A **stable set (clique,** respectively) is a subset _S_ of the node set _V_ such that each two nodes in _S_ are nonadjacent (adjacent, respectively). The **stability number** resp. the **clique number** is the maximum cardinality of a stable set resp. clique in G, and is denoted by a(G) resp. _a>(G). A_ **node covering (edge covering,** respectively) is a subset _W <^V (F_ £ £, respectively) such that every edge contains at least one node in _W_ (every node is contained in at least one edge in F, respectively). The minimum cardinality of a node covering resp. edge covering is called the **node covering number** resp. the **edge covering number,** and is denoted by T(G) resp. p(G). A partition of _V_ into stable sets (cliques, respectively) is called a **coloring (clique covering,** respectively) of G. The **coloring number** resp. the **clique covering number** is the smallest number of stable sets in a coloring resp. cliques in a clique covering of G, and is denoted by _x{G)_ resp. _x(G)._ An **edge coloring** is a partition of _E_

<!-- page 242 -->

230 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

into matchings. The **edge coloring number** is the smallest number of matchings in an edge coloring of G, and is denoted by _y(G)._ The **maximum degree** in _G_ is denoted by A(G), and the **minimum degree** by _5(G)._ 

We will see that for a bipartite graph G, various relations exist between the v(G), T(G), a(G), _co(G\ p(G),_ *(G), x(G), y(G), A(G), _3(G),_ and that each of these numbers can be computed in polynomial time (the last two trivially, of course). 

First of all, for each graph G = _(V,E)_ without isolated nodes, one has the following obvious relations: 





In addition, we have the following identities - see GALLAI (1959): 

(8.2.2) a(G) + T(G) = |H, **v(G) + p(G) = |*a** 

where the last equation only holds if G has no isolated nodes. 

The triangle X3 shows that strict inequalities can occur in (8.2.1). By Gallai's identities (8.2.2), equality in one of the inequalities (8.2.1) implies equality in the other (provided G has no isolated nodes). 

Konig was one of the first to study optimization problems for graphs. The following theorem was presented in KONIG (1931), but finds its roots in earlier papers by FROBENIUS (1912, 1917) - see Theorem (7.3.1) - and KONIG (1915, 1916) (for an account of the history of these and related results, and for proofs see LOVASZ and PLUMMER (1986)). 

**(8.2.3) Konig's Matching Theorem.** _IfG is a bipartite graph, then the matching number_ v(G) _is equal to the node covering number x(G)._ □ 

This theorem combined with Gallai's identities gives another result of KONIG (1933). 

**(8.2.4) Konig's Edge Covering Theorem.** _If G is a bipartite graph without isolated nodes, then the edge covering number p(G) is equal to the stability number_ a(G). □ 

These two theorems of Konig are among the first in a row of useful min-max relations. Konig's matching theorem (8.2.3) gives a good characterization of both the matching problem and the node covering problem for bipartite graphs. That is, these problems belong to _Jf&_ f! _Q,o-Jf@>._ A similar conclusion follows from Konig's edge covering theorem (8.2.4). This is typical for most of the min-max relations to be dealt with in this chapter: they all yield good characterizations for the corresponding optimization problems. 

In fact, each of the optimization problems corresponding to the Konig's theorems is in ^\ Polynomial algorithms to find explicitly a matching of maximum

<!-- page 243 -->

**8.2 Problems on Bipartite Graphs 231** 

size and a node covering of minimum size in a bipartite graph have been designed by FORD and FULKERSON (1957) and HALL (1956) (running time 0(|K|<sup>3</sup> )), and by HOPCROFT and KARP (1973) (0(|K|<sup>5/2</sup> )). In fact, the running time of the Hopcroft-Karp algorithm is _0(\E\\V\_<sup>_{/2_</sup> _),_ as was shown by GALIL (1983). Using the fact that also Gallai's identities are polynomially constructive, one easily transforms these algorithms to solving the stable set and edge covering problems for bipartite graphs. 

Since cliques in bipartite graphs have size one or two, Konig's edge covering theorem, equivalently states that, for bipartite graphs G, the stability number a(G) is equal to the clique covering number #(G). Similarly, the clique covering problem for bipartite graphs is polynomially solvable. 

These methods and results can be extended to the weighted case. If G = _(V ,E)_ is a graph and w : _E —>_ Q is a weight function on the edges then we denote the maximum weight _w(M)_ := _Y,eeM_<sup>_w_</sup> _*_ °f<sup>a</sup> matching M in G by vw(G). If w : _V_ -> Q is a weight function on the nodes, then we denote the maximum weight _w(S)_ := £ yeS _wv_ of a stable set _S_ in G by aw(G). 

In general, if w is some weight function and _cp(G)_ is some graph parameter (like T(G), _CO(G)_ etc. as defined above) we denote the weighted version of this parameter by _cpw(G)_ (like TW(G), _CQW(G)_ etc.), or - if the indices become too clumsy - we write _cp(G,_ w) etc.. 

Konig's theorems have the following weighted versions. 

**(8.2.5) Theorem.** _For any bipartite graph G = (V_ ,£) _and any weight function w_ : _E -+Z+ on the edges, the maximum weight_ vw(G) _of a matching is equal to the minimum value of^^y yv> where, for each node v e V_ ', _yv is a nonnegative integer such that yu_ + _yv > wuv for each edge uv e E._ □ 

**(8.2.6) Theorem.** _For any bipartite graph G = (V_ ',£) _and any weight function w : V ->Z+ on the nodes, the minimum weight_ TW(G) _of a node covering is equal to the maximum value of^eE x*> wnere> f°r each edBe ee E,xe is a nonnegative integer such that x(S(v)) < wv for each node ve V._ □ 

**(8.2.7) Theorem.** _For any bipartite graph G = (V,E) without isolated nodes and any weight function w_ : _E_ -► Z + _on the edges, the minimum weight pw(G) of an edge covering is equal to the maximum value ofY,VEy }>v> where, for each node v e V, yv is a nonnegative integer such that yu + yv < wuv for each edge uv eE._ a 

**(8.2.8) Theorem.** _For any bipartite graph G = (V,E) without isolated nodes and any weight function w :V -+Z+ on the nodes, the maximum weight_ aw(G) _of a stable set is equal to the minimum value of^eeE xe, where, for each edge ee E, xe is a nonnegative integer such that x(S(v)) > wv for each node veV._ □ 

These results contain Konig's theorems by taking all weights equal to one. Result (8.2.5) was first stated by EGERVARY (1931). The assertions easily follow

<!-- page 244 -->

232 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

from the total unimodularity of the node-edge incidence matrix _M_ of the bipartite graph G - see Section 7.1. Indeed, the four theorems above correspond to the following four linear programming duality equations: 

(8.2.9) max{w<sup>r</sup> x | _x >_ 0,Mx < 1} = min{l<sup>7</sup> >> | _y > 0,y_<sup>_T_</sup> _M > w_<sup>_T_</sup> _}, mm{y_<sup>_T_</sup> _w \ y > 0,y_<sup>_T_</sup> _M > t_<sup>_T_</sup> _}_ = max{H<sup>r</sup> x | _x > 0,Mx <_ w}, min{w<sup>r</sup> x | _x > 0,Mx_ > 1} = _max{t_<sup>_T_</sup> _y_ | _y > 0,y_<sup>_T_</sup> _M < w_<sup>_T_</sup> _},_ max{y<sup>r</sup> w | _y > 0,y_<sup>_T_</sup> _M < t_<sup>_T_</sup> _)_ = min{i<sup>7</sup> x | _x >_ 0,Mx > w}, 

where in the last two cases the underlying bipartite graph G is assumed to have no isolated nodes. 

The total unimodularity of M yields that each of these linear programming problems has integer optimum solutions, which implies the results (8.2.5) up to (8.2.8). (Alternatively, results (8.2.6) and (8.2.8) can be derived directly from Konig's theorems (8.2.3) and (8.2.4) by splitting each node _v_ into _wv_ mutually nonadjacent new nodes.) 

So each of the numbers aw(G), TW(G), VW(G), _pw(G)_ can be defined as the optimum value of a linear program whose constraints can be trivially constructed from the given bipartite graph. Hence it follows that they can be computed in polynomial time using the ellipsoid method. Note that this is a direct application of Khachiyan's original version of the ellipsoid method. By finding vertex solutions we can also determine maximum stable sets, minimum node coverings, maximum matchings, and minimum edge coverings in polynomial time. 

Result (8.2.8) implies that _ocw(G)_ = /W(G) for all bipartite graphs. It is trivial to see that also the (complementary) relation _(o^{G)_ = #W(G) holds for bipartite graphs (EGERVARY (1931)). 

There are many closely related optimization problems which are important in practical applications and which can be handled along similar lines, e. g.: 

**(8.2.10) Optima] Assignment Problem.** _Given an integral nxn-matrix {Wy), find a permutation a of {I,_ ...,«} _such that_ JXi w,^,) _is as large as possible._ 

**(8.2.11) The (Hitchcock-Koopmans) Transportation Problem.** _Given an integral m x n-cost matrix_ (c,y), _an integral "supply" vector b = (b\,..., bm)_<sup>_T_</sup> _, and an integral "demand" vector d = {du_ • •., _dn)_<sup>_T_</sup> _, find nonnegative integers xtj (i = l,...,m;j =_ 1,..., _n), such that_ £"=1 _xtj < bt (i =_ 1,..., m) _and YZi_<sup>_x_</sup> _v_ ^<sup>_d_</sup> _j (j_ = 1,..., _n), and such that Y,ij cij*ij is as small as possible._ 

**(8.2.12) The Capacitated (Hitchcock-Koopmans) Transportation Problem.** _This is problem_ (8.2.11) _where in addition integral upper bounds are given for_ **_the Xij._** 

Again, good characterizations may be derived from the total unimodularity of the corresponding matrices. A common generalization of many of these problems is the following. 

**(8.2.13)** _Given a bipartite graph G_ = _(V9E) and functions bub2 : V -+ Z,_ ci,C2,w : _E_ -> _TL9 find a vector x e Z_<sup>_E_</sup> _satisfying c\(e) < x(e) < c2(e) for each_

<!-- page 245 -->

8.3 Flows, Paths, Chains, and Cuts 233 

_edge e and b\(v) < x(S(v)) < b2(v) for each node v, such that Y,eeE_ w(*)*(*) _is as small as possible._ 

By the total unimodularity of the corresponding matrix, the optimum value of problem (8.2.13) is equal to the maximum value of 



where _yuy2_ are nonnegative integral vectors in 1R*<sup>7</sup> and _z\,z2_ are nonnegative integral vectors in 1R<sup>£</sup> such that _zy(e)-Z2(e)+YdVee{y\{v)—y2{v))_ is equal to w(e), for each edge _eeE._ 

Therefore, problem (8.2.13) and its dual include the problems given by (8.2.3) up to (8.2.12). Note that in (8.2.13) we may have negative values, and that problem (8.2.13) can be reduced easily to the case where _c\ =_ 0 and _b\ >_ 0. 

As a special case of the previous min-max result we obtain: 

**(8.2.15) Supply-Demand Theorem.** _Let G_ = _(V,E) be a bipartite graph with color classes S and T. Let b_ : _T_ -► R+ _be a "supply function_<sup>_9_</sup> _] and d_ : _S_ -» R +, _a "demand function". Then this demand is "satisfiable from the supply_<sup>_9_</sup> _] i. e., there exists a function y : E -+_ 1R+ _such that_ 



_if and only if_ 



Here _T(U)_ denotes the set of nodes in _T_ adjacent to at least one node in _U._ KUHN (1955, 1956) developed a polynomial time algorithm to solve the assignment problem. This algorithm, called the "Hungarian method", at the same time also solves the dual of the assignment problem and has a running time of order _\V\_<sup>_3_</sup> (see also MUNKRES (1957) and BALINSKI and GOMORY (1964)). With some adaptations, this method also solves the problems (8.2.6) up to (8.2.12). In fact, also the general problem (8.2.13) can be solved in polynomial time, viz. by the minimum cost flow algorithm - cf. Section 8.3. In the same way as described above these problems can be solved with the ellipsoid method in polynomial time. 

###### ***8.3 Flows, Paths, Chains, and Cuts** 

We next discuss a first type of generalization of the problems on bipartite graphs dealt with in Section 8.2, namely problems on flows, dipaths and cuts in directed

<!-- page 246 -->

234 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

graphs, and on chains and antichains in partially ordered sets. The problems and results treated below are in terms of _directed_ graphs. The corresponding problems and methods for _undirected_ graphs mostly follow straightforwardly by replacing undirected edges _uv_ by two (directed) arcs _(u,v)_ and _(v,u)._ 

One of the most important classes of combinatorial optimization problems is formed by the so-called **network flow problems.** The first breakthroughs in the theory and the applications of combinatorial optimization were obtained in this field, and they initiated various areas of research like "polyhedral combinatorics" and "good algorithms". The classical monograph on flow theory is FORD and FULKERSON (1962). 

We start with some easy problems and results. 

Let _D — (V,A)_ be a digraph. A **potential** is a function </> : _V_ -► Q. Consider the following problem. 

**(8.3.1) Maximum Potential Problem.** _Given a digraph D = (V,A), two different nodes r,s_ e _V, and a length function I_ : _A_ -> Q +, _find a potential (j) such that <f)(v) — (j)(u) < 1(a) for each arc a = (u,v) e A and such that the potential difference <f)(s) — (j)(r) is as large as possible._ 

It is trivial to show that the optimum value _of_ this problem is equal to the optimum value of the following problem. 

**(8.3.2) Shortest Dipath Problem.** _Given a digraph D = (V,A), two different nodes r,s e V, and a length function I : A -+_ Q +, _find an (r,s)-dipath in D of minimum length._ 

The following (easy) theorem will turn out to be analogous to the Max-Flow Min-Cut Theorem (7.1.4). 

**(8.3.3) Max-Potential Min-Work Theorem.** _For any digraph D = (V,A), any two different nodes r,s e V, and any length function I_ : _A_ -* Q +, _the maximum potential difference <f)(s)_ — _4>(r) subject to (j)(v) — (j){u) < 1(a) for each arc a_ = _(u,v) e A is equal to the minimum length of an (r,s)-dipath in D. Moreover, if all lengths are integral, there exists an integral optimum potential_ **Proof.** To see that both optimum values are equal, first observe that the optimum value of (8.3.1) cannot be more than the optimum value of (8.3.2), and second that defining _<f>(v)_ := the minimum length of an (r,i;)-dipath, for _v_ in _V,_ yields a potential for which equality holds. □ 

These results can also be derived from the total unimodularity of the corre­ sponding matrices. 

If _<f)_ is an integer potential _on D = (V,A)_ with _(f)(s) — 4>(r)_ = _t,_ then there exist (r,s)-cuts Ci, ..., _Ct_ such that for each arc _a_ = _(u,v)_ the number of those i for which arc _a_ belongs to C, is at most _<p(v)_ — _(f)(u)._ This then implies the following combinatorial version of the max-potential min-work theorem, which seems to have been first observed by FULKERSON (1968).

<!-- page 247 -->

8.3 Flows, Paths, Chains, and Cuts 235 

**(8.3.4) Theorem.** _For any digraph D_ = _(V,A) and any two different nodes r,s_ **e** _V, the maximum number of pairwise disjoint (r,s)-cuts is equal to the minimum number of arcs in an (r,s)-dipath._ □ 

Both problems (8.3.1) and (8.3.2) can be solved in polynomial time by simple algorithms, e. g., the ones by DIJKSTRA (1959), PRIM (1957), MOORE (1959), FLOYD (1962), WARSHALL (1962). 

The maximum potential problem (8.3.1) is an explicit linear program and can hence be solved in polynomial time by Khachiyan's method as well. The shortest (r,s)-dipath problem (8.3.2) is the dual of this linear program, namely (8.3.2) can be written as: 



The incidence vector of any (r,s)-dipath is obviously a feasible solution of (8.3.5). Suppose we have any optimum solution _x*_ of (8.3.5). We can construct from _x*_ an integral solution as follows. By depth-first search we can easily find an (r,s)-dipath in _D_ = _(V,A*)_ where _A* = {a_ **e** _A \ x*a >_ 0}. This dipath t>o>i>i,t;2, ■• • J ^ ) sav> w i t n _vo = r, Vk = s,_ is a shortest (r, s)-dipath, since for the optimal potential </>* we have by complementary slackness - see (0.1.50) - 



and hence by adding these equations, _<j>*{s)_ — 0*(r) = _lVoVl_ + _lVlV2_ + ••• + _hk^vk-_ Another way to obtain a shortest (r,s)-dipath is to find an optimum vertex solution of (8.3.5). From the total unimodularity of (8.3.5) it follows that this is the incidence vector of a shortest (r, s)-dipath. 

Some of the algorithms mentioned above allow negative lengths, provided that no directed cycle of negative total length occurs. If we did not pose any condition like this the problem would become J^-complete. 

When negative lengths occur we should be careful in deriving similar results for undirected graphs: replacing an undirected edge of negative length by two oppositely oriented arcs would create a directed cycle of negative length. Yet the shortest path problem for undirected graphs is polynomially solvable also if negative lengths occur, provided that no (undirected) circuit of negative total length occurs. This however is more difficult - see the remarks after (8.5.17). 

Shortest dipath algorithms can be applied to solve several other combinatorial optimization problems. The problems of finding a shortest directed cycle in a digraph or a shortest circuit in a graph can be trivially reduced to the shortest dipath problem. As a less trivial example, consider the following problem: 

**(8.3.6) Shortest Odd Cycle Problem.** _Given a digraph D = (V,A) and a length function I_ : _A_ -> Q + , _find an odd directed cycle of minimum length._

<!-- page 248 -->

236 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

Problem (8.3.6) can be solved by at most | _V_ | applications of a shortest dipath algorithm as follows. Split each node _v e V_ into two nodes _v\_ and i;2. For each arc _(v,w)_ G _A_ make new arcs _(v\,W2)_ and (t>2,wi), both of length _lvw._ Let _D_<sup>_r_</sup> be the digraph constructed this way. For each _v e V,_ find a shortest (t;i,i?2)-dipath in _D'._ The shortest among these dipaths will give us the shortest odd directed cycle in _D._ 

This algorithm also gives us a method to find a shortest odd circuit in an undirected graph. The problem of finding a shortest even circuit in an undirected graph with nonnegative edge lengths is also polynomially solvable. Namely, this problem can be reduced trivially to |£| shortest odd path problems. This latter problem can be reduced to a minimum weight perfect matching problem by taking two copies of the graph and joining corresponding nodes by edges of weight 0. 

Because of the polynomial solvability of (8.3.6) one might expect similarly that the even version of (8.3.6) is also easy. But at present it is not known whether the problem of deciding whether a digraph contains an even directed cycle is hard or easy. In fact, THOMASSEN (1985) showed that the problem of deciding whether a digraph _D = (V,A)_ contains an even resp. odd directed cycle containing a prescribed arc _a e A_ is cyf^-complete. This also implies that it is ./T^-complete to find a shortest dipath of even resp. odd length in a digraph. 

As a side remark we mention that there are some open polyhedral questions with respect to odd and even cycles, circuits and paths. Since - for nonnegative weight functions - we can solve the shortest cycle and odd cycle problem in digraphs and the shortest circuit, odd circuit, even circuit, odd path, and even path problem in undirected graphs, we can minimize nonnegative weight functions over the dominant of the convex hull of the incidence vectors of cycles, odd cycles, circuits, odd circuits etc.. Hence by the ellipsoid method, for every inequality _c_<sup>_T_</sup> _x_ > y, c > 0 valid for one of these dominants we can find inequalities _a\x > OL\,_ • • •, _a[x > &k_ defining facets of the dominant such that _c_ = _a\_ +.. .-ha* and y < ai + ... + a* in polynomial time. But for none of these dominants is an explicit description by a system of linear inequalities (let alone a list of facets) known. 

We now relate the results stated above to flow problems. Recall the following fundamental problem of flow theory from Section 7.1. 

**(8.3.7) Maximum (r, s)-Flow Problem.** _Given a digraph D = (V,A), two different nodes r,s e V_ **_and_** _a capacity function c_ : _A_ -> Q +, _find an_ (r, _s)-flow subject to c of maximum value._ 

There are numerous good algorithms to solve the maximum flow problem with which instances of tremendous sizes can be solved very quickly in practice. As mentioned in Section 7.1, the most prominent algorithm among these is the Ford-Fulkerson method. A polynomial implementation of this method was found by DINITS (1970). Surveys of the state-of-the-art on theoretical efficiency can be found in GALIL (1981) and PAPADIMITRIOU and STEIGLITZ (1982), and on practical efficiency in GLOVER, KLINGMAN, MOTE and WHITMAN (1979), CHEUNG (1980),

<!-- page 249 -->

8.3 Flows, Paths, Chains, and Cuts 237 

TARJAN (1986). An interesting new method was recently discovered by GOLDBERG and TARJAN (1986). 

We have discussed that Ford and Fulkerson's algorithm directly also solves the following problem: 

**(8.3.8) Minimum** (r,s)-Cut **Problem.** _Given a digraph D = (V,A), two different nodes r,se V, and a capacity function c_ : _A_ -> Q+, _find an_ (r, _s)-cut of minimum capacity._ 

The famous max-flow min-cut theorem has already been stated in (7.1.4). There is an alternative way of formulating this theorem. Notice that if _D = (V,A)_ is a digraph, _r,s e V,_ and x is an integer (r,s)-flow of value t, then there exist (r,s)-dipaths Pi, ..., _Pt_ in _D_ such that for each arc a, the number of those _i_ for which arc _a_ belongs to P; is at most _xa._ This implies: 

**(8.3.9) Max-Flow Min-Cut Theorem** (second version). _For any digraph D_ = _(V,A), any two different nodes r,s e V and any capacity function c_ : _A_ -> 2£+, _the minimum capacity of an (r,s)-cut is equal to the maximum number of (not necessarily distinct) (r,s)-dipaths such that each arc a is contained in at most ca of these dipaths._ □ 

This version of the max-flow min-cut theorem may be less appealing than the original one, but there is an interesting point to make here. We have seen that the problem of finding a minimum (r,s)-cut is equivalent to solving the linear programming dual of the max-flow problem - cf. (7.1.1) and (7.1.3). Let us try to treat the minimum cut problem more directly. Let _S_ be the set of all incidence vectors of (r,s)-cuts and consider the polyhedron conv(S) + R^, i. e., the dominant of conv(S). The Max-Flow Min-Cut Theorem (8.3.9) implies that this polyhedron is determined by the inequalities 



And so, for _c >_ 0, the minimum (r,s)-cut problem (8.3.8) is equivalent to the linear program: 



Now the second version (8.3.9) of the max-flow min-cut theorem states that if _c_ is nonnegative and integral, problem (8.3.11) and its LP-dual have integral optimum solutions. 

These observations also show that the minimum cut problem can be reduced to the shortest (r,s)-dipath problem using the ellipsoid method in a way different from the treatment in Section 7.1. In fact, the shortest dipath problem is just

<!-- page 250 -->

238 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

the separation problem for the polyhedron (8.3.10). So we can solve (8.3.11) in polynomial time using a shortest dipath algorithm as separation subroutine. 

Moreover, we can determine an optimum dual solution of (8.3.11) which yields a maximum (r,s)-flow. Thus, also in this manner the ellipsoid method gives us a (quite inefficient) polynomial time max-flow algorithm. 

The second version of the max-flow min-cut theorem (8.3.9) implies a classical theorem of MENGER (1927). Namely, if we take all capacities equal to 1 in (8.3.9) we obtain: 

**(8.3.12) Menger's Theorem.** _For any digraph D = (V,A) and any two different nodes r,se V, the maximum number of pairwise arc-disjoint_ (r, _s)-paths is equal to the minimum cardinality of an (r,s)-cut._ □ 

In turn, one can derive (8.3.9) from (8.3.12) by replacing each arc _a_ by _c(a)_ parallel arcs. 

Konig's matching theorem (8.2.3) is a special case of Menger's theorem. To see this, let _G — (V,E)_ be a bipartite graph, say with color classes _V\_ and _Vi._ Then orient the edges of G from _V\_ to _V2,_ add two new nodes _r_ and s, and add arcs (r, _v)_ for each _v_ in _Vu_ and arcs _(v,s)_ for each _v_ in _V2._ Then Menger's theorem for this directed graph gives Konig's matching theorem. Also Theorem (8.2.6) can be derived in a similar way from the max-flow min-cut theorem. In fact, ORDEN (1956) and HOFFMAN (1960) showed that by a direct construction also the converse implication holds. 

The pairs of problems described above (shortest path and maximum flow) are contained in one problem, the minimum cost flow problem: 

**(8.3.13) Minimum-Cost Flow Problem.** _Given a digraph D = (V9A), two different nodes r,s e V and a capacity function d_ : _A_ -► Q +, _a cost function c_ : _A_ —► Q +, _and a rational number t, find an_ (r, _s)-flow x, subject to the capacity function d, of value t, and with minimum cost Y^aeA_<sup>_c_</sup> _a_<sup>_x_</sup> _a-_ 

The minimum-cost flow problem (8.3.13) can be solved with the famous "out-of-kilter" method developed independently by YAKOVLEVA (1959), MINTY (1960), and FULKERSON (1961). This algorithm works very fast in practice; for a polynomially bounded version see EDMONDS and KARP (1972). TARDOS (1985) found a strongly polynomial time algorithm for the minimum cost flow problem; another such algorithm was given by ORLIN (1987). 

The minimum-cost flow problem can be conceived of as a linear programming problem, with a totally unimodular constraint matrix. This yields a min-max relation for the minimum cost (and a good characterization) and gives that, if _t_ and _d_ are integer, there is an integer minimum-cost flow. This also shows that (8.3.13) can be solved by the ellipsoid method in polynomial time. By taking _t =_ 1 and _d_ = 00 (or very large), problem (8.3.13) is equivalent to the shortest dipath problem (8.3.2). By taking _c_ = 0, the problem is equivalent to the maximum (r,s)-flow problem (for instance, by binary search over _t)._ 

Note that, e. g., also the transportation problems (8.2.11) and (8.2.12) are special cases of the minimum-cost flow problem. But, as ORDEN (1956) and

<!-- page 251 -->

8.3 Flows, Paths, Chains, and Cuts 239 

HOFFMAN (1960) observed, also the converse is true! (See FORD and FULKERSON (1962) and PAPADIMITRIOU and STEIGLITZ (1982).) 

A similar analysis can be made when studying flows satisfying lower bounds instead of upper bounds. This will lead to results analogous to the above. First consider the following problem. 

**(8.3.14) Minimum (r,s)-FIow Problem.** _Given an acyclic digraph D_ = _(V,A), two different nodes_ r,s _e V such that each arc ofD is contained in some (r9s)dipath, and a "requirement" function d : A-+_ <Q+, _find an (r,s)-flow x satisfying x > d with minimum value._ 

(The restrictions on _D_ and _r_ and _s_ made here and below seem necessary, as otherwise the problems may become meaningless (by unboundedness or infeasibility), and since arcs contained in directed cycles or not contained in any (r,s)-dipath may be contracted or deleted.) 

It is not difficult to derive from any max-flow algorithm an algorithm for problem (8.3.14). Indeed, let xo be an integer (r,s)-flow such that x0 > _d_ (which exists by the assumptions), and let _M_ be a large number. Then the minimum (r,s)flow problem is equivalent to the maximum (r, s)-flow problem for the capacity function _MXQ_ — _d._ Moreover, this construction yields that the optimum value for (8.3.14) is equal to the optimum value of the following problem, where an **(r,s)-dicut** is an (r,s)-cut of the form _d_<sup>_+_</sup> _(V),_ with **_r e_** _V\ s 4 V_ and _d~(V_<sup>_f_</sup> _)_ = 0. 

**(8.3.15) Maximum (r,s)-Dicut Problem.** _Given D,_ r, _s, d as in_ (8.3.14), _find an (r,s)-dicut of maximum requirement._ 

Note that the following related problem is J^-complete, as was shown by KARP (1972). 

**(8.3.16) Maximum (r,s)-Cut Problem.** _Given a digraph (or graph) and two nodes r and s, find an (r,s)-cut (or [r,s]-cut) of maximum cardinality._ 

By the construction described above, the Max-Flow Min-Cut Theorem (7.1.4) gives: 

**(8.3.17) Min-Flow Max-Cut Theorem.** _For D, r,_ s, _d as in_ (8.3.14), _the minimum value of an (r,s)-flow x with x > d is equal to the maximum requirement of an (r,s)-dicut. Moreover, ifd is integer there exists an integer flow of minimum value._ O 

This result can be derived alternatively from the total unimodularity of the corresponding matrix. Since an integer (r,s)-flow in an acyclic directed graph can always be decomposed into a sum of incidence vectors of (r,s)-dipaths, the following theorem is equivalent to (8.3.17): 

**(8.3.18) Theorem.** _For any acyclic digraph D = (V,A), and any r, s in V such that each arc ofD is contained in some (r,s)-dipath, the minimum number of {r,s)-dipaths needed to cover A is equal to the maximum size of an (r,s)dicut._ a

<!-- page 252 -->

240 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

It is not difficult to see that Theorem (8.3.18) is equivalent to a classical theorem of DILWORTH (1950). Recall that a chain (antichain) in a partially ordered set is a set of pairwise comparable (incomparable) elements. 

**(8.3.19) Dilworth's Theorem.** _If (X,_ <) _is a partially ordered set, then the minimum number of chains needed to cover X is equal to the maximum size of an antichain._ □ 

One easily derives Konig's edge covering Theorem (8.2.4) and Theorem (8.2.7) as special cases of each of the last three theorems above. Polynomial algorithms to find maximum antichains and minimum coverings by chains can be derived from any maximum flow algorithm. 

Again, there are easier parallel problems to these results, in terms of potentials. Consider the following problems. 

**(8.3.20) Minimum Potential Problem.** _Given an acyclic digraph D = (V ,A), r,s e V', and a length function I : A_ -► Q +, _find a potential_ </> : _V_ -► Q _such that (f>(v)_ — _<p(u) > 1(d) for each arc a = (u, v), and such that_ 0(s) — _(j)(r) is as small as possible._ 

**(8.3.21) Longest Dipath Problem.** _Given a directed graph D_ = _(V,A),_ ^ e _V, and a length function I : A_ -► Q +, _find an (r,s)-dipath of maximum length._ 

In general, this second problem is ./^-complete. (The first is just a linear program.) However, for acyclic digraphs there is an easy, straightforward way to solve the problems (8.3.20) and (8.3.21) in polynomial time. This method is the basis of widely used project scheduling methods like PERT and CPM. In fact, the optimum values of (8.3.20) and (8.3.21) for acyclic digraphs are the same: 

**(8.3.22) Min-Potential Max-Work Theorem.** _For any acyclic digraph D_ = _(V,A), two different nodes r,s e V, and any length function I_ : _A_ -> Q+, _the minimum value of(j)(s)_ — _(j>(r), where_ </> _is a potential such that <j){v) — (j)(u) > 1(d) for each arc a_ = (w,f), _is equal to the maximum length of an (r,s)-dipath. If I is integer then there is an optimum potential that is integer._ □ 

Interpretation: _la_ is the time needed for the job represented by arc a, and _<j)(s) — <f)(r)_ is the time needed for the total project. So by (8.3.22), the minimum time to finish the whole project (min-potential) equals the maximum time spent on a series of jobs (max-work). 

Again, one easily derives the following equivalent theorems. 

**(8.3.23) Theorem.** _If D = (V\A) is an acyclic digraph and r, s are different nodes ofD such that each arc ofD is contained in some (r,s)-dipath, then the maximum number of arcs in an (r,s)-dipath is equal to the minimum number of_ (r, s) _-dicuts needed to cover A._ □

<!-- page 253 -->

8.3 Flows, Paths, Chains, and Cuts 241 

**(8.3.24) Theorem.** _If{X, <) is a partially ordered set, then the maximum size of a chain is equal to the minimum number ofantichains needed to cover X._ □ 

Similarly to the combination of the max-flow and the shortest path problems to the minimum-cost flow problem, the problems above can be combined to a "maximum-gain" flow problem. 

**(8.3.25) Maximum-Gain Flow Problem.** _Given an acyclic digraph D = (V,A), different nodes r, s ofD such that each arc ofD is contained in some (r,s)-dipath, a requirement function d_ : _A_ -► Q +, _a gain function c : A -+_ Q+, _and a rational number t, find an (r,s)-flow x of value t satisfying x > d of maximum gain Y*eA c(a)x(a)._ 

By the total unimodularity of the corresponding matrix one easily derives a good characterization (a min-max relation) for (8.3.25). It also yields that if _d_ and _t_ are integral, there is an integer optimum flow. It is not difficult to derive the minimum (r, s)-flow problem (8.3.14) and the longest path problem (8.3.21) for acyclic digraphs as special cases. Moreover, the maximum-gain flow problem can be reduced to the minimum-cost flow problem (8.3.13) in the same way as we reduced the minimum (r,s)-flow problem (8.3.14) to the maximum (r,s)-flow problem (8.3.7). Hence, also problem (8.3.25) is polynomially solvable. 

Finally, we consider the combined case of flows satisfying upper and lower bounds, or, rather, we consider circulations. Given a directed graph _D = (V,A)y_ a **circulation** is a function _x_ : _A_ -> Q+ such that for _each_ node _v_ of _D_ one has 

(8.3.26) _x(S-(v)) = x(8+(v))._ 

Now the following problem contains both the minimum-cost flow problem and the maximum-gain flow problem. 

**(8.3.27) Minimum-Cost Circulation Problem.** _Given a digraph D = (V\A\ functions dud2_ : _A_ -> Q + _and a cost function c_ : _A_ -» Q, _find a circulation x satisfying dx < x < d2 such that J^aeA c{a)x(a) is as small as possible._ 

This problem reduces to the minimum-cost (r,s)-flow problem (8.3.13) in case _c >_ 0 and _d\_ has only one nonzero component. Similarly the max-gain flow problem (8.3.25) is contained in (8.3.27). 

Again a min-max relation follows from the total unimodularity of the inci­ dence matrix of D. Moreover, if _d{_ and _d2_ are integral such that (8.3.27) has an optimum solution then there is an integer optimum circulation. Note that if _c =_ 0, (8.3.27) reduces to the existence problem for circulations - see HOFFMAN (1960). 

The minimum-cost circulation problem can be solved in polynomial time by adapting the out-of-kilter method of Yakovleva, Minty and Fulkerson for the minimum-cost flow problem. In fact, this algorithm also solves the following, even more general problem.

<!-- page 254 -->

242 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

**(8.3.28) Problem.** _Given a digraph D = (V,A), and functions r\,ri_ : _V_ -> Q _and d\,d2,c_ : _A_ -» Q, /md a _function x_ : /4 -* R sac/? r/?a£ di < x < ^2 a^d _r\(v) < x(S~(v)) — x(S_<sup>_+_</sup> _(v)) < r2(v) for each vertex v, and such that YuaeA c(a)x(a) is as small as possible._ 

Clearly, problem (8.3.28) contains many of the problems treated in this section and in the previous section on bipartite graphs as special cases. 

The total unimodularity of the incidence matrix of _D_ gives a good charac­ terization for problem (8.3.28) and the integrality of an optimum solution, if rt, r2, _du_ and _d^_ are integer. Thus, problem (8.3.28) (and therefore all its special cases) can be viewed as explicit linear programs, and hence they can be solved with Khachiyan's version of the ellipsoid method in polynomial time. Integral optimum solutions (given integral constraints) can be obtained by calculating optimum vertex solutions. 

###### ***8.4 Trees, Branchings, and Rooted and Directed Cuts** 

In Section 8.3 we studied problems on connecting _one_ specified pair of nodes in a digraph by dipaths or flows. We now look at problems in which we wish to connect _several_ pairs of nodes at the same time. That is, instead of (r,s)dipaths we consider sets of arcs which connect all given pairs _(rus\),_ ..., _(rt,st)._ (This type of problems differs from the one to be treated in Section 8.6 on multicommodity flows, where we consider sets of arcs which connect at least one of the given pairs _(r\,s\),_ ..., _(rt,st)._ As dual combinatorial objects we obtain in this section cuts that separate _at least one pair_ among the given pairs, whereas in Section 8.6 on multicommodity flows, cuts are studied that separate _all given pairs_ of nodes.) 

###### **Arborescences and Rooted Cuts** 

We first study arborescences and rooted cuts, a subject to which we gave an introduction in Section 7.2. Recall that an **arborescence** in a digraph _D_ = _(V\A)_ is a set _A'_ of arcs making up a spanning tree such that each node of _D_ is entered by at most one arc in _A'._ It follows that there is exactly one node r that is not entered by any arc of _A_<sup>_1_</sup> _._ This node is called the **root** of _A',_ and _A_<sup>_r_</sup> is called **rooted** in **r, or** an **r-arborescence.** 

So an r-arborescence has exactly | _V \ —_ 1 arcs, and contains a unique (r, _v)-_ dipath, for each node _v_ of _D._ In fact, r-arborescences can be considered as the inclusion wise minimal sets of arcs that contain (r, _v)_ -dipaths for all _v_ in _V._ 

Now consider the following analogue of the shortest dipath problem (8.3.2): 

**(8.4.1) Shortest r-Arborescence Problem.** _Given a digraph D = (V,A), a node r e V, and a length function I_ : _A_ -► Q, _find an r-arborescence of shortest length._ 

Note that / may have negative values, so that the problem of finding a longest r-arborescence is included. CHU and Liu (1965), EDMONDS (1967a), BOCK (1971), and TARJAN (1977) designed polynomial algorithms to solve this problem. The

<!-- page 255 -->

8.4 Trees, Branchings, and Rooted and Directed Cuts 243 

fastest method to solve (8.4.1) known at present is described in GABOW, GALIL, SPENCER and TARJAN (1986). It turned out that the the algorithms for the shortest r-arborescence problem also solve the following dual problem: 

_Given a digraph D = (V,A), a node reV, and a length function I :A-^Z+, find a maximum family of (not necessarily distinct) r-cuts such that no arc a is contained in more than 1(d) of these r-cuts._ 

There is a difficulty with the posing of this problem since the output may take exponential space. For example, if all lengths _1(a)_ are equal to the same value L then the solution contains at least L r-cuts while the input has size 0(| _V_ |<sup>2</sup> log L). Therefore, we have to encode the output more compactly by listing only the distinct cuts together with their multiplicity. This leads to the following formulation of the problem. 

(8.4.2) **Rooted Cut Packing Problem.** _Given a directed graph D = (V,A),r e V, and a length function I_ : _A_ -► Z +, _find r-cuts C\, ..., Ck and nonnegative integers k\, •_ .., _kk such that for each arc aofD the sum_ £ifleC _^_<sup>i5</sup><sup>_not_</sup> _m°re than 1(a) and such that k\_ +... + _kk is as large as possible._ 

It follows from the results below that there is always an optimum solution of (8.4.2) with at most _2\V\_ — 1 distinct r-cuts. The solution of (8.4.2) can therefore be described in space polynomial in the input length of the problem. In fact, FULKERSON (1974) showed that for nonnegative integral /, the optimum values of (8.4.1) and (8.4.2) are equal, and hence the following theorem follows. 

**(8.4.3) Fulkerson's Optimum Arborescence Theorem.** _For any digraph D = (V,A), any node r in V, and any length function I_ : _A_ -> _Z+, the minimum length of an r-arborescence is equal to the maximum number of (not necessarily distinct) r-cuts such that each arc a ofD is contained in at most 1(a) of them._ □ 

(Note that the cardinality version (/ = 1) is trivial.) Fulkerson's theorem (8.4.3) can be equivalently stated as: the clutter of r-cuts has the Z+-MFMC property. In other words, both sides of the linear programming duality relation 



have integer optimum solutions, if / 6 Z^. This in particular implies that the solution set of the minimization problem in (8.4.4) is the polyhedron conv{/ e IR/<sup>4</sup> | Br-arborescence in /)}+R+, i. e., is equal to the dominant of the convex hull of incidence vectors of r-arborescences (see also Section 7.2). We have shown in Section 7.2 that the minimization problem in (8.4.4) can be solved in polynomial time using the ellipsoid method with a minimum capacity r-cut algorithm as

<!-- page 256 -->

244 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

separation subroutine. As we can find an optimum vertex with the ellipsoid method, we can find an integer optimum solution, and thus we can solve the shortest r-arborescence problem (8.4.1) in polynomial time. 

With the ellipsoid method, we can also find an optimum dual solution, but we do not know a direct way to find an integer optimum solution, although we know that integral optimum solutions to the minimization problem in (8.4.4) exist. There is, however, an ad-hoc trick to construct an integral optimum solution from a fractional one. The method goes as follows. 

Suppose we have found an optimum fractional solution Ac,, ..., _^ck_ to the maximization problem in (8.4.4). Without loss of generality _Xc, >_ 0 for _i =_ 1, ..., _k._ We can trivially find nonempty subsets Si, ..., _Sk_ ^ _V \ {r}_ such that C, = _S~(Sj), i =_ 1, ..., _k._ From the system Si, ..., _Sk_ of node sets we want to construct a new system S|, ..., _Sk,_ ^ _V \ {r}_ such that no two sets cross, i. e., such that S/ H _Sj_ ^ 0 implies S/ **c** _sj_ or _Sj_ c S/. We proceed by the following **uncrossing technique.** If S, H _Sj =£_ 0, S, £ S7, and _Sj £_ S,- then we set 



This means, we replace the two sets S, and _Sj_ in the system {Si, ..., _Sk}_ by _Si_ U _Sj9 Si_ n _Sj_ and one of the sets S„ S;, and adjust the A's such that the new A's form an optimum dual solution. It is easy to see that after a finite number of steps a cross-free collection S{, ..., _S'k,_ ^ K is obtained with associated values Aj, . ..JAJJ/. In fact, one can prove that 0(|K|<sup>2</sup> ) uncrossing steps (8.4.5) suffice to get such a collection - cf. the proof of Theorem (10.3.28). Now consider the following linear programming problem (restricted dual): 



Since the values Aj, ...,A<sup>r</sup> fc/<sup>constructed above form a feasible solution of</sup> (8.4.6) we know that the optimum value of (8.4.6) is the same as the optimum value of the minimization problem in (8.4.4). Moreover, since the node sets S{, ..., _S'k,_ are crossfree, the constraint matrix in (8.4.6) is totally unimodular - see EDMONDS and GILES (1977). This shows that (8.4.6) has an integer optimum solution, which we can compute in polynomial time with the ellipsoid method. This solution is of course also an integral optimum solution to the maximization problem in (8.4.4) and therefore an optimum solution to the rooted cut packing problem (8.4.2).

<!-- page 257 -->

8.4 Trees, Branchings, and Rooted and Directed Cuts 245 

The Shortest Dipath Problem (8.3.2) and Theorem (8.3.4) are special cases of (8.4.1) and (8.4.3): to find a shortest (r, s)-dipath, add arcs _(s9v)_ for all _v_ in _V,_ with length 0, and solve the shortest r-arborescence problem. 

Furthermore, the shortest r-arborescence problem is easily seen to be equiva­ lent to the following problems. 

**(8.4.7) Shortest Arborescence Problem.** _Given a digraph D_ = _{V,A) and a length function I_ : _A-+Q, find an arborescence of minimum length._ 

**A branching** in a directed graph _D_ = _(V,A)_ is a set _A!_ of arcs not containing circuits such that each node of _D_ is entered by at most one arc in _A'_ (so the arcs in _A_ make up a forest). 

**(8.4.8) Longest Branching Problem.** _Given a digraph D = (V,A) and a function I_ : _A_ -> Q, _find a branching of maximum length._ 

EDMONDS (1967a) not only designed a polynomial time algorithm to solve (8.4.8), but also gave a complete linear characterization of the branching polytope. He proved 



This relates to the theory discussed in Section 7.5. The polytope defined by the system of inequalities (2) and (3) is a matroid polytope, the vertices of which are the incidence vectors of the forests in _D._ Since the strong separation problem for matroid poly topes is solvable in polynomial time, and since the inequalities (1) in (8.4.9) are easy to check by substitution, we have a polynomial time algorithm to solve the separation problem for the inequality system (1), (2), (3). Hence, the polynomial time solvability of the longest branching problem (8.3.8) follows from the ellipsoid method. In fact, as we saw in Section 7.5, there is another matroid hidden in this problem. Inequalities (1) and (3) define a polytope whose vertices are the incidence vectors of the partition matroid on _A_ defined by the partition _S~(v)9 v e V -_ cf. (7.5.19). So the branching polytope (8.4.9) can be viewed as the intersection of two matroid polytopes and therefore our analysis of the 2-matroid intersection problem in Section 7.5 applies for this case. 

We have seen a linear description of the convex hull of incidence vectors of r-arborescences (Section 7.2). It is easy to derive from (8.4.9) a linear description of the convex hull of the incidence vectors of _all_ arborescences of a digraph _D._ One can simply add the equation _x(A) = n-_ 1 to the system (1), (2), (3) in (8.4.9) to obtain such a characterization. This gives another possible line of attack on the shortest arborescence problem (8.4.7) via the ellipsoid method. 

Again, as we did with flows, these problems and results can be "dualized". 

**(8.4.10) Minimum Rooted Cut Problem.** _Given a digraph D = (V,A),a node r ofD, and a capacity function c_ : A -> Q +, _find an r-cut of minimum capacity._

<!-- page 258 -->

246 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

**(8.4.11) Arborescence Packing Problem.** _Given a digraph D = (V\A)y a node r ofD, and a capacity function c_ : _A_ -> _7L+, find nonnegative integers_ Ai, _..., Ak and r-arborescences Bu .._ ., _Bk such that, for each arc a of D, the sum Y^iaeB h is at most c(d), and such that_ Ai +... -f _Xk is as large as possible._ 

EDMONDS (1973) showed that both problems (8.4.10) and (8.4.11) have the same optimum value: 

**(8.4.12) Edmonds**<sup>**9**</sup> **Disjoint Arborescence Theorem.** _For any digraph D = (V,A) and any node r of D, the minimum cardinality of an r-cut is equal to the maximum number of pairwise disjoint r-arborescences._ □ 

Edmonds' theorem (8.4.12) is equivalent to the fact that the clutter of r- arborescences has the 2K+-MFMC property. In other words, both sides of the linear programming duality relation 



have integral optimum solutions, if _c e_ Z+ (where _stf_ is the set of all r- arborescences in _D)._ This in particular implies that the solution set of the minimization problem in (8.4.13) is the polyhedron conv{^<sup>c</sup> e 1R/<sup>4</sup> | C r-cut in _D}_ +1R+, i. e., is equal to the dominant of the convex hull of incidence vectors of r-cuts. This last statement also follows from Fulkerson's optimum arborescence theorem (8.4.3) via Lehman's theorem (8.1.5). However, the integrality of the dual solution does not follow from (8.4.3) via (8.1.5). We have seen in Section 7.2 that not only the dominant but also the convex hull ARB(D) of the incidence vectors of the r-arborescences of _D_ can be described by a nice system of linear inequalities. In particular one can optimize over ARB(D) in polynomial time. This does not remain true for the convex hull of the incidence vectors of r-cuts. In fact, it is J^-complete to find a maximum size r-cut. 

It is not difficult to show that the minimum rooted cut problem is polynomially solvable: to this end just solve the minimum (r,s)-cut problem for each node 5 ^ r, and take the minimum of the optimum values. TARJAN (1974) and LOVASZ (1976) showed that the arborescence packing problem (8.4.11) can be solved in polynomial time if _c(a)_ = 1 for all _aeA._ 

Problem (8.4.11) can be reduced to the case _c =_ **_t_** by replacing each arc _a_ by _ca_ parallel arcs. But this reduction is not polynomial. However, a polynomial time reduction can be obtained using the ellipsoid method as follows. 

First consider the dual pair of linear programs (8.4.13), where _c e Z+._ As mentioned above, for any objective function the primal problem in (8.4.13) is equivalent to finding a minimum r-cut and therefore it is easily solved. Hence we can also find a basic optimum dual solution in polynomial time, say _y*._ So _y*_ has no more than _\A\_ positive components. Set

<!-- page 259 -->

8.4 Trees, Branchings, and Rooted and Directed Cuts 247 

Clearly, _yB - \y_<sup>_m_</sup> _B_<sup>_\,_is an optimum solution for the maximization problem in</sup> (8.4.13) if we replace _c_ by _d_ (in fact, / - [ . / J is a feasible solution in (8.4.13) and satisfies the complementary slackness conditions with the same optimal primal solution). Conversely if, say z \ is any optimal solution of the dual problem with capacities _c\_ then _\y*\_ + z* is an optimum solution for the original capacities _c._ So it suffices to find an integral optimum solution for the capacities _c'._ But for these new capacities the trivial reduction of adding parallel arcs described above works in polynomial time, since _c_<sup>_r_</sup> _a_<sup>_< \A\_for all</sup><sup>_ae A._</sup> 

Observe that this algorithm is only strongly polynomial if we allow rounding as an elementary operation. As pointed out to us by A. Frank, the proof of (8.4.12) given by MADER (1983) can be turned into a strongly polynomial algorithm for the arborescence packing problem, which is strongly polynomial even in the stronger sense. 

So, to a large extent there exists an analogy between (r, s)-dipaths and _(r,s)-_ cuts on the one side and r-arborescences and r-cuts on the other side. There arise more complications if we do not want to fix _r_ either. When pursuing analogy, we will arrive at the problem of connecting _all_ pairs of nodes in a directed graph. Therefore, consider the following problem. 

**(8.4.15) Minimum Strongly Connected Subdigraph Problem.** _Given a digraph D = (V9A) and a length function I_ : _A_ -> Q + , _find a set A' of arcs such that (V\A') is strongly connected and A' has minimum length._ 

However, this problem is yK^-complete (as the asymmetric traveling salesman problem is included). Also the problem of packing strongly connected subdigraphs turns out to be >^-complete. Yet, the following problem can be solved in polynomial time, e.g., by applying _\V\ (\V\_ - 1) times a minimum (r,s)-cut algorithm (in fact, | _V_ | applications suffice): 

**(8.4.16) Minimum Cut Problem.** _Given a digraph D_ = _(V,A) and a capacity function c_ : _A_ -> Q + , _find a cut of minimum capacity._ 

###### **Trees and Cuts in Undirected Graphs** 

Some optimization problems for directed graphs turn out to be easier in their undirected version. 

**(8.4.17) Minimum Spanning Tree Problem.** _Given an undirected graph G = (V,E) and a length function I : E_ -> Q, _find a spanning tree of minimum length._ 

This problem is the undirected analogue of (8.4.15). It is polynomially solvable, e.g., by the optimum arborescence methods treated above; much simpler, however, by the greedy algorithm, since spanning trees form the bases of the graphic matroid of a graph - see BORUVKA (1926), KRUSKAL (1956), PRIM (1957), DIJKSTRA (1959), YAO (1975), CHERITON and TARJAN (1976). The - at present - theoretically fastest method for solving (8.4.17) is described in GABOW, GALIL, SPENCER and TARJAN (1986). An account of the history of spanning tree

<!-- page 260 -->

248 Chapter 8. Combinatorial Optimization: A Tour cTHorizon 

algorithms can be found in GRAHAM and HELL (1985). Since lengths may be negative, the maximum spanning tree problem is included in (8.4.17). 

One may ask for a min-max relation corresponding to (8.4.17). The most obvious one in terms of packing of cuts turns out not to hold, but a good characterization in terms of more general cuts was given by EDMONDS (1970). 

A fractional version of the minimum spanning tree problem is as follows. 

**(8.4.18) Problem.** _Given an undirected graph G = (V_ ,£) _and a length function I_ : _E_ -► Q +, _find a nonnegative vector x_ e JR<sup>£</sup> _such that x(5{W)) >_ 1 _for each set W of nodes with_ 0 ^ _W ^ V and such that Y^eeE l(_<sup>_e_</sup> _)_<sup>_x_</sup> _(_<sup>_e_</sup> _) *_<sup>_s as_</sup> _small as possible._ 

Note that requiring _x_ to be integer makes the problem equivalent to the minimum spanning tree problem, but that requiring _x_ to be half-integer (i. e., _xe e \ TL_ for all _e e E)_ would make the problem J^-complete as the symmetric traveling salesman problem would be included. However, requiring _x_ to be just fractional gives again a polynomially solvable problem (which can be used as lower bound in a branch-and-bound procedure for the traveling salesman problem). In fact, the following more general problem is polynomially solvable. 

**(8.4.19) Network Synthesis Problem.** _Given a natural number n, and nonnegative integers ly,_ r,y _for_ 1 < _i < j < n, design a graph G on n nodes with (possibly fractional) capacities_ c,y _on edge ij_ (1 < _i <j < n), such that between every pair ij of nodes there exists an [i J]-flow (subject to c) of value at least ry, and such that the cost_ Xi<;<;<« _lyCy is as small as possible._ 

By the max-flow min-cut theorem (7.1.4), problem (8.4.18) is the special case of (8.4.19) where _rtj =_ 1 for all _ij._ 

GOMORY and Hu (1964) showed that the network synthesis problem is poly­ nomially solvable if _Uj =_ 1 for all _ij._ BLAND, GOLDFARB and TODD (1981) showed that the general problem is polynomially solvable with the ellipsoid method. 

To see this, problem (8.4.19) can be viewed as the following linear program: 



The separation problem for the feasible region of (8.4.20) can be easily solved by running ('2') minimum [ij]-cut algorithms. A similar approach works for the directed case. 

Now consider the dual problems of minimizing cuts and packing spanning trees in undirected graphs. 

**(8.4.21) Minimum Cut Problem (undirected** case). _Given a graph G =_ (K,E) _and a capacity function c : E_ —► Q+, _find a cut of minimum capacity._ 

Clearly, this problem can be solved in polynomial time, for instance, by solving _\ \V\_ (|F| — 1) times a minimum [r,s]-cut problem. GOMORY and Hu

<!-- page 261 -->

8.4 Trees, Branchings, and Rooted and Directed Cuts 

249 

(1961) - cf. Hu (1969) - showed that the following problem (which includes the minimum cut problem) can be solved by applying not more than | _V \ —_ 1 minimum [r, s]-cut algorithms. 

**(8.4.22) Multiterminal Flow Problem.** _Given a graph G_ = _(V,E) and a capacity function c_ : _E_ —► Q + , _find, for all r, s in V, an [r,s]-cut of minimum capacity._ 

In fact, minimum cuts for all pairs of nodes can be described in the following compact and elegant form. Let _G_ = _(V ,E)_ be an undirected graph and _c_ : _E_ —► Q+ a capacity function. A Gomory-Hu tree for _G_ is a tree _T = (V,F)_ on the same set of nodes such that, for each edge _ij e F,_ the cut _Ctj_ of G formed by those edges of _G_ connecting the two components of _T — ij_ is a minimum [fj]-cut in G. We define the capacity d,y of _ij_ e _F_ as the capacity of _CVi_ in G. (Note that _F_ is not necessarily a subset of _E_ !) It follows that for any two nodes _r,s e V_ a minimum [r,s]-cut in G can be found by selecting an edge _ij e F_ on the unique [r,s]-path in _T_ such that _dy_ is minimum. Then the cut Cy is a minimum [r,s]-cut in G. This implies that the Gomory-Hu tree is **flow-equivalent,** i. e., for any pair _r,se V_ the maximum value of an [r, s]-flow in G is the same as that in _T._ 

**(8.4.23) Theorem.** _Each undirected graph with nonnegative capacities has a Gomory-Hu tree._ □ 

Such a tree can be found in polynomial time by choosing _\V\ —_ 1 cuts recursively so that each new cut is a minimum cut for some pair of nodes which was not yet separated by the previously chosen cuts and which does not cross the previously chosen cuts. A pair of nodes _ij_ is then connected by an edge _ij_ in _T_ if and only if it is separated by exactly one of the cuts chosen, and _dy_ is equal to the capacity of this cut - for details see Hu (1969). 

In contrast to the minimum cut problem, the following problem (even in its noncapacitated version) is ./K^-complete (KARP (1972)): 

**(8.4.24) Maximum Cut Problem.** _Given an undirected graph G = (V_ ,£) _and a capacity function c_ : _E_ —► Q, _find a cut of maximum capacity._ 

It is customary to consider, in this case, the empty set also as a cut. Even though this problem is J^-complete, it is worthwhile to see what the polyhedral approach gives. Let G = _(V,E)_ be an undirected graph, and let CUT(G) denote the convex hull of the incidence vectors of the cuts of G. As usual, by solving 



we can solve the maximum cut problem for G. The cut polytope CUT(G) and the closely related bipartite subgraph polytope have been studied in BARAHONA, GROTSCHEL and MAHJOUB (1985) and BARAHONA and MAHJOUB (1986). It is easy to see that the inequalities

<!-- page 262 -->

250 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

are valid for CUT(G). In fact, the inequalities (i) define facets of CUT(G), if _e_ is not contained in a triangle, and (ii) defines a facet, for each _F_ ^ C with |F| odd, if C has no chord. Moreover, the integral vectors satisfying (8.4.25) (i), (ii) are the vertices of CUT(G). So, _max{c_<sup>_T_</sup> _x \ x_ satisfies (8.4.25) (i), (ii), and _x_ integer} is an integer programming formulation of the maximum cut problem. BARAHONA and MAHJOUB (1986) have shown that the solution set of (8.4.25) is equal to CUT(G) if and only if G has no subgraph contractible to _K5_ (this result also follows from SEYMOUR (1981b)); hence in this case, (8.4.25) provides an LP-formulation of (8.4.24). 

We now show that the separation problem for the system (8.4.25) can be solved in polynomial time for any graph G = _(V9E)._ So choose v e Q<sup>£</sup> . We first check whether 0 < _ye <_ 1 for all _e_ e _E_ by substitution. If not, a separating hyperplane is at hand. Otherwise we construct a new graph _H = (V U V",E'_ U _E"_ U _E"')_ consisting of two disjoint copies G' = _(V',E')_ and G" = (K",£") of G and an additional edge set _E_<sup>_m_</sup> that contains, for each _uv e_ £, the two edges wV, i/V. The edges _vlv'_ e _E'_ and u'V e _E"_ get the weight _yUV9_ while the edges wV',t/V e _E'"_ get the weight 1 — _yuv._ For each node _ue V,_ we calculate a shortest (with respect to the weights just defined) path in _H_ from _u! e V_ to _u" e V"._ Such a path contains an odd number of edges of _E_<sup>_f_</sup> _"_ and corresponds to a closed walk in G containing _u._ Clearly, if the shortest of these [t/,M"]-path has length at least 1 then _y_ satisfies (8.4.25) (ii), otherwise there exists a cycle C and a set F c c, |F| odd such that _y_ violates the corresponding inequality. 

This separation algorithm - due to BARAHONA and MAHJOUB (1986) - yields, via the ellipsoid method, a polynomial time algorithm for the solution of linear programs over (8.4.25) for any graph, and thus, for graphs not contractible to _K5,_ a polynomial time algorithm for the max-cut problem. (For the special case of planar graphs, polynomial time algorithms, that are based on matching techniques (in fact, the T-join problem (8.5.17) comes up here) and planar duality, were given by ORLOVA and DORFMAN (1972) and HADLOCK (1975); and for graphs not contractible to _K5,_ a combinatorial polynomial algorithm, based on decomposition techniques and matching, was designed by BARAHONA (1983).) Linear programs over (8.4.25) give very good bounds for the maximum weight of a cut, as was demonstrated empirically in BARAHONA, GROTSCHEL, JUNGER and REINELT (1986), where a cutting plane algorithm - using the simplex method - is described with which real-world problems (from physics and layout design) of considerable size could be solved to optimality. A (simpler) version of the separation algorithm described above can also be used to design a polynomial time (ellipsoidal) algorithm for the max-cut problem with nonnegative edge weights in weakly bipartite graphs - see GROTSCHEL and PULLEYBLANK (1981). This class of graphs contains the graphs not contractible to X5, as was shown by FONLUPT, MAHJOUB and UHRY (1984). 

Let us return to trees. The packing problem for spanning trees is also poly­ nomial^ solvable - see EDMONDS (1968), KNUTH (1973), GREENE and MAGNANTI (1975):

<!-- page 263 -->

251 

8.4 Trees, Branchings, and Rooted and Directed Cuts 

**(8.4.26) Spanning Tree Packing Problem.** _Given an undirected graph, find as many pairwise edge-disjoint spanning trees as possible._ 

Again we can formulate a weighted version: 

**(8.4.27) Capacitated Spanning Tree Packing Problem.** _Given an undirected graph G = (V,E) and a capacity function c_ : _E_ —► _Z+, find nonnegative integers ku ••-, kk and spanning trees T\, ..., T^ such that, for each edge e e E, the sum Y,i,eeT, h_<sup>_1S at mos_</sup> _t c(e) and such that k\ +... + kk is as large as possible._ 

However, the optimum value of (8.4.27) can be less than the optimum value of the minimum cut problem (8.4.21) (it cannot be more). NASH-WILLIAMS (1961) and TUTTE (1961) derived a min-max relation corresponding to the capacitated spanning tree packing problem (8.4.27). It is not difficult to reduce the spanning tree covering problem to the spanning tree packing problem - cf. NASH-WILLIAMS (1964). These results extend to the packing of bases in a matroid - see the end of Section 10.2. 

###### **Dicuts and Dijoins** 

Recall that a set _A!_ of arcs in a directed graph _D = (V,A) is_ called a **directed cut or** a **dicut** if _A'_ = _5~(V_<sup>_r_</sup> _)_ for some set _V_ of nodes with 0 ^ _V =fc V_ and _d+(V')_ = 0. A **dicut covering, or** a **dijoin** is a set of arcs intersecting each dicut. It follows that a set _A'_ of arcs is a dijoin if and only if the addition to _D_ of all arcs _(v, u)_ for (w, i;) in _A!_ makes _D_ strongly connected (equivalently, if and only if contracting the arcs in _A!_ makes _D_ strongly connected). Two natural problems then are to ask for minimum dijoins and minimum dicuts. 

**(8.4.28) Minimum Dicut Problem.** _Given a digraph D = (V,A) and a capacity function c_ : A -► <Q+, _find a dicut of minimum capacity_ 

**(8.4.29) Minimum Dijoin Problem.** _Given a digraph D = (V,A) and a length function I_ : _A ->_ Q+, _find a dijoin of minimum length._ 

LUCCHESI and YOUNGER (1978) showed that the optimum values of these problems are equal to the optimum values of the following "dual" problems. 

**(8.4.30) Dijoin Packing Problem.** _Given a digraph D = (V,A) and a capacity function c_ : _A-* H+, find nonnegative rationals k\, ..., kk and dijoins J\, ..., Jk such that Y,i,aej, k_ ^<sup>c</sup> (<sup>a</sup> ) _f°_<sup>_r eac_</sup> _h_<sup>_arc a_</sup> _>_<sup>_dD_</sup> _d_<sup>_suc_</sup> _^ that k\+... + kk is as large as possible._ 

**(8.4.31) Dicut Packing Problem.** _Given a digraph D = (V,A) and a length function I_ : _A -> TL+, find nonnegative rationals k\, ..., kk and dicuts_ Ci,...C^ _such that Y,iaec h_ ^ *(<sup>a</sup> ) _f°_<sup>_r ea_</sup> _°h_<sup>_arc a_</sup> _>_<sup>_an<_</sup> _^_<sup>_su_</sup> _°h &at k\ +_ ... + _kk is as large as possible._ 

In the framework of blocking clutters, Lucchesi and Younger's result states that the clutter of dicuts has the Q+-MFMC property. In terms of polyhedra it is the following result.

<!-- page 264 -->

252 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

**(8.4.32) Theorem.** _Let D = (V,A) be a digraph. Then the dominant of the incidence vectors of dijoins is determined by_ 

(i) _xa >_ 0 _for all ae A,_ 

(ii) _x(C) >_ 1 _for each dicut C_ c _A._ 

**□** 

By Lehman's theorem (8.1.5) we also have an analogous polyhedral descrip­ tion of the dominant of dicuts by interchanging the roles of dicuts and dijoins. 

Lucchesi and Younger also showed that (8.4.31), always has an integral optimum solution. As the optimum value is equal to that of (8.4.29), in a more combinatorial way it can be formulated as follows. 

**(8.4.33) Lucchesi-Younger Theorem.** _For any digraph, the minimum cardinality of a dijoin is equal to the maximum number ofpairwise disjoint dicuts._ □ 

This is equivalent to saying that the clutter of dicuts has the 2+-MFMC property, and to saying that the system in (8.4.32) is TDI. However, SCHRIJVER (1980b) showed by an example that the Z+-MFMC does not always hold for the clutter of dijoins. This is another example showing that Lehman's theorem cannot be extended to the Z+-MFMC property. But if _D_ is acyclic and each pair of source and sink is connected by a directed path, then the clutter of dijoins has the Z+-MFMC property - see FEOFILOFF and YOUNGER (1985), SCHRIJVER (1982). Another such class is formed by those digraphs that can be obtained from oriented trees by adding some of the arcs (w, _v)_ for which the tree contains a (w,i;)-dipath - see SCHRIJVER (1983). 

What does this mean algorithmically? The minimum dicut problem (8.4.28) can easily be solved in polynomial time, e. g., by adding an arc _(v,u)_ to _D_ for each arc (w, _v)_ of D, where the new arc has high capacity. Then (8.4.28) is reduced to the minimum cut problem (8.4.16). This implies by Theorem (8.1.10) that also the other three problems (8.4.29), (8.4.30), and (8.4.31) are solvable in polynomial time. We know by the Lucchesi-Younger theorem that the dicut packing problem (8.4.31) has integral optimum solutions. Although Theorem (8.1.10) does not directly supply these, we can construct from the fractional optimum solution an integral one by applying uncrossing techniques similar to those described earlier in this section for the rooted cut packing problem (8.4.2). LUCCHESI (1976), FRANK (1981b), and A. V. Karzanov designed combinatorial polynomial algorithms for (8.4.29) and (8.4.31). It is not known whether optimum integral packings of dijoins can be found in polynomial time. In the special cases mentioned above when the clutter of dijoins has the Z+-MFMC property, the proofs yield polynomial time algorithms to find an optimum integral packing of dijoins. 

The following results (SCHRIJVER (1982)) generalize the above results on dijoins. Let _D = (V,A)_ and _D_<sup>_f_</sup> _= (V,A_<sup>_f_</sup> _)_ be digraphs, both with node set _V._ Call a set _A"_ of arcs of _D_ a **strong connector (for** _D_<sup>_r_</sup> _)_ if the digraph _(V,A'_ U _A")_ is strongly connected. A set _A"_ of arcs of _D_ is called a **strong cut (induced by** _D')_ if there exists a set _V_ of nodes with 0 ^ _V =fi_ K, such that no arc of _D_<sup>_f_</sup> enters

<!-- page 265 -->

253 

8.4 Trees, Branchings, and Rooted and Directed Cuts 

_V\_ and _A"_ is the set of arcs of _D_ entering _V._ Now asking for a strong cut of minimum capacity can be reduced to the minimum cut problem (8.4.16), and is hence polynomially solvable. But the problem of finding a strong connector of minimum length contains the minimum strongly connected subdigraph problem (8.4.15) as special case (by taking _A_<sup>_f_</sup> = 0), and is hence ^/T^-complete. However, in some special cases one does have a good characterization. 

**(8.4.34) Theorem.** _Let D_<sup>_r_</sup> _= (V,A_<sup>_r_</sup> _) be a digraph such that D' is acyclic and each source ofD' is connected to each sink ofD_<sup>_r_</sup> _by a dipath. Then for each digraph D_ = _(V,A) we have the following._ 

- (a) _For any length function I_ : _A_ -> Z +, _the minimum length of a strong connector for D_<sup>_f_</sup> _is equal to the maximum number of (not necessarily distinct) strong cuts such that each arc a of D is contained in at most 1(d) of these strong cuts._ 

- (b) _For any capacity function c : A -+ TL+, the minimum capacity of a strong cut is equal to the maximum number of (not necessarily distinct) strong connectors such that each arc ofD is contained in at most c(d) of these strong connectors._ □ 

This theorem means that under the conditions on _D'_ stated above, the clutter of minimal strong connectors as well as the clutter of minimal strong cuts have the Z+-MFMC property. The problems and equalities contained in (8.4.34) (a), (b) include those on shortest paths, maximum flows, minimum (r,s)-cuts, minimum r-arborescences, maximum arborescence packings, minimum r-cuts, r-cut packings, edge coverings in bipartite graph, stable sets in bipartite graphs, and edge colorings in bipartite graphs. 

As remarked above, the minimum strong cut problem can be solved in polynomial time, hence we obtain by the same arguments as for dijoins that the minimum strong connector problem can be solved in polynomial time for pairs of digraphs satisfying the assumptions of Theorem (8.4.34). However, to obtain integral dual solutions we refer to the special algorithm described in SCHRIJVER (1982). Schrijver's algorithm is not strongly polynomial since it uses rounding of rational numbers to integers. 

The problem of minimum dijoins is related to the following. A set _A_ of arcs of a digraph _D_ = _(V,A)_ is called a **feedback arc set** if each directed cycle of _D_ contains at least one arc in _A',_ i. e., if the digraph _(V,A \ A')_ is acyclic. 

**(8.4.35) Minimum Feedback Arc Set Problem.** _Given a digraph D = (V,A) and a length function I_ : _A_ -> Q+, _find a feedback arc set of minimum length._ 

In general, this problem (equivalent to the **acyclic subgraph problem,** where a maximum length set of arcs containing no directed cycle is sought) is _Jf&-_ complete. However, for a planar digraph we can construct the planar dual. Then directed cycles and feedback arc sets pass into dicuts and dijoins, respectively. Hence the minimum feedback arc set problem passes into the minimum dijoin problem, which is polynomially solvable. The Lucchesi-Younger theorem (8.4.32) then gives the optimum value of the following problem.

<!-- page 266 -->

**254 Chapter 8. Combinatorial Optimization: A Tour d'Horizon** 

**(8.4.36) Directed Cycle Packing Problem.** _Given a digraph D = (V,A) and a capacity function c_ : _A_ -* _Z+, find nonnegative integers k\9 ..., h and dicycles C\,... Ck such that_ X/^eC, _^_ ^<sup>_c_</sup> _(_<sup>_a_</sup> _) f°_<sup>_r eacn_</sup> _arca and sucn that A\+... + Ak is as large as possible._ 

For general digraphs this problem is ./(^-complete (also if we would skip the condition of ^, being integer). 

The Lucchesi-Younger theorem thus gives as a corollary: 

**(8.4.37) Theorem.** _In a planar digraph, the minimum cardinality of a feed­ back arc set is equal to the maximum number of pairwise arc-disjoint directed cycles._ □ 

Again, one easily derives a weighted version from this theorem. Polyhedrally this can be stated as follows. Consider the following system of inequalities for a digraph _D = (V,A):_ 



**(8.4.39) Corollary.** _IfD is planar, the dominant of the incidence vectors of the feedback arc sets ofD is given by_ (8.4.38) (i), (ii). □ 

Above, planarity is a sufficient but not a necessary condition. E. g., the corollary holds trivially for all acyclic digraphs, and one can glue together planar and acyclic digraphs in certain ways to get less trivial examples - for more detail see for instance GROTSCHEL, JUNGER and REINELT (1985) and BARAHONA and MAHJOUB (1985). 

Since we can find a shortest dicycle in polynomial time, the separation problem for the solution set of (8.4.38) can be solved in polynomial time. Hence for all digraphs for which the dominant of the incidence vectors of the feedback arc sets is given by (8.4.38), a minimum feedback arc set can be found in polynomial time. (These and further observations have been used in GROTSCHEL, JUNGER and REINELT (1984) to design an empirically efficient cutting plane algorithm for the closely related (^T^-hard) linear ordering problem with which large practical problems can be solved to optimality.) Blocking theory, in particular Theorem (8.1.5), implies that for these digraphs we also have a description of the dominant of the incidence vectors of dicycles - see the remarks after (8.3.6). 

##### ***8.5 Matchings, Odd Cuts, and Generalizations** 

Flows, paths, trees, and branchings represent one stream of generalization of the problems and results on bipartite graphs mentioned in Section 8.2. There is another important stream of generalization, namely to matchings in arbitrary, not necessarily bipartite, graphs. A preview of these results was given in Section 7.3. Now we go into the subject in greater depth.

<!-- page 267 -->

8.5 Matchings, Odd Cuts, and Generalizations 255 

TUTTE (1947) laid the foundation of optimum matching theory for nonbipartite graphs by giving a good characterization for the existence problem for perfect matchings - see Theorem (7.3.2). Further research in matching theory followed - cf. TUTTE (1952, 1954), GALLAI (1950, 1963, 1964), ORE (1957, 1959), BERGE (1958). The papers of EDMONDS (1965a, 1965b) brought the breakthrough in the algorithmic side of matching, giving a polynomial algorithm for the maximum (weighted) matching problem and an explicit linear characterization of the polyhedra related to matching problems, thus describing the matching problem as a linear program - cf. Theorem (7.3.5). Although these programs have an exponential number of constraints, Edmonds was able to solve them in polynomial time by using structural properties of the underlying combinatorial problem. 

###### **Matching** 

Let us start with one of the most simple, but basic problems. 

**(8.5.1) (Cardinality) Matching Problem.** _Given an undirected graph, find a matching of maximum cardinality._ 

BERGE (1958) derived the following result from Tutte's characterization (7.3.2) of graphs with perfect matchings. 

**(8.5.2) Tutte-Berge Theorem.** _For any undirected graph G = (V_ ',£), _the maxi­ mum size_ v(G) _of a matching is equal to_ 



_where_ odd(K \ _V_<sup>_f_</sup> _) denotes the number of components in the subgraph G_ — _V ofG with an odd number of nodes._ □ 

The Tutte-Berge theorem shows that the matching problem is in _JV^OCO-AW,_ EDMONDS (1965a) was the first to give a polynomial algorithm to solve (8.5.1), thereby showing that it is in _&._ More recently, EVEN and KARIV (1975) and MICALI and VAZIRANI (1980) published improvements yielding an algorithm of complexity |K|<sup>1/2</sup> |£|. Note that Edmonds' result also provides a polynomial test for a graph to have a perfect matching. Since Gallai's identities (8.2.2) have a polynomially constructive proof, it also implies the polynomial solvability of the minimum edge covering problem. With Gallai's identities a similar min-max equality for the edge covering number _p(G)_ can be derived from the Tutte-Berge theorem. 

The weighted matching problem is also polynomially solvable, as was shown by EDMONDS (1965b). 

**(8.5.3) Weighted Matching Problem.** _Given an undirected graph G = (V,E) and a weight function_ w : _E_ -> Q +, _find a matching of maximum weight._ 

Edmonds obtained, as a by-product, a good characterization of this problem in terms of polyhedra. The **matching polytope** of G = _(V,E)_ is the convex hull of the incidence vectors of matchings in G.

<!-- page 268 -->

256 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

**(8.5.4) Theorem.** _The matching poly tope is determined by the following inequal­ ities:_ 



It is not difficult to see that this theorem is equivalent to Edmonds' perfect matching polytope theorem (7.3.5). 

This indeed provides a good characterization for the weighted matching problem, as now it can be described as a linear program with constraints (8.5.4) (i), (ii), (iii), and hence the duality theorem of linear programming yields a good characterization. We should note here that, although there are exponentially many constraints in (8.5.4), an optimum dual solution can be described by specifying the dual variables belonging to at most |£| of the constraints - the other dual variables are zero. 

The Tutte-Berge theorem (8.5.2) is equivalent to saying that the dual of the linear program of maximizing i<sup>r</sup> x over (8.5.4) (i), (ii), (iii) has an integral optimum solution. CUNNINGHAM and MARSH (1979) generalized this by showing that for any integral weight function w, the dual program has an integral optimum solution, and they gave a polynomial time method to find this solution. 

Using elementary constructions it is easy to see that the weighted matching problem (8.5.3) is equivalent to the: 

**(8.5.5) Weighted Perfect Matching Problem.** _Given an undirected graph G = (V,E) with \V\ even, and a weight function_ w : _E ->_ Q, _find a perfect matching of maximum weight._ 

Since weights may be negative, this includes the minimum weighted perfect matching problem. 

As mentioned, the characterization (8.5.4) of the matching polytope is equiv­ alent to the characterization of the perfect matching polytope (7.3.5). Recall that the perfect matching polytope is determined by the inequalities: 



Also recall that a set of edges of the form _3(W)_ with _\W\_ odd is called an **odd cut.** Describing the weighted perfect matching problem as a linear program with constraints (8.5.6) will give as dual program a packing problem of odd cuts. From the above mentioned results of Cunningham and Marsh it follows that, for an integer weight function w, the dual program has a half-integer optimum solution, and that this solution can be found in polynomial time. 

So, following the lines of the previous sections, we formulate a polar to the weighted matching problem:

<!-- page 269 -->

8.5 Matchings, Odd Cuts, and Generalizations 

257 

**(8.5.7) Minimum Odd Cut Problem.** _Given an undirected graph G = (V,E) with_ | _V_ | _even, and a capacity function c_ : _E_ -> Q + , _find an odd cut of minimum capacity._ 

PADBERG and RAO (1982) gave a polynomial algorithm for this problem, using the Gomory-Hu method for the minimum cut problem (8.4.21) - see Section 7.3 and (8.4.23). 

###### **b-Matching** 

We next treat some further, more general problems. If _G = (V ,E)_ is an undirected graph, and _b_ : _V —_ ► Z + , then a **^-matching** is a function _x : E —> TL+_ such that _x(S(v)) < b(v)_ for each node _v._ The 6-matching is **perfect** if we have equality for all _v._ So (perfect) 1-matchings are just the incidence vectors of (perfect) matchings. 

**(8.5.8) Weighted (Perfect) ^-Matching Problem.** _Given an undirected graph G = (V,E), a weight function w : E_ -* Q, _and a function b_ : _V_ -> Z+, _find a (perfect) b-matching x with_ £ p e E _w(e)x(e) as large as possible._ 

So this problem reduces to the weighted (perfect) matching problem if _b =_ 1. The weighted ^-matching problem could be reduced to the weighted matching problem by replacing each node _v_ by a stable set of _b{v)_ nodes, where two of the new nodes are adjacent iff their originals are adjacent. In this way one obtains from (8.5.4) that the **/^-matching polytope** (i. e., the convex hull of the fr-matchings), is given by: 



Hence also for the weighted ^-matching problem a good characterization exists. PULLEYBLANK (1980, 1981) showed that for integral weight functions w, the linear program corresponding to (8.5.8) (with constraints (8.5.9)) has an integral optimum dual solution. 

However, splitting a node _v_ into _b(v)_ new nodes is, in general, not a polynomial time procedure (as _b(v)_ is exponential in the encoding length of _b(v))._ So Edmonds' weighted matching algorithm cannot be extended straightforwardly in this way. Yet, the weighted b-matching problem is polynomially solvable, as was shown by Cunningham and Marsh (see MARSH (1979)) - see also EDMONDS and JOHNSON (1970), PULLEYBLANK (1973), and PADBERG and RAO (1982). 

Again, the b-matching problem is trivially polynomially equivalent to the perfect 6-matching problem. Moreover, from (8.5.9) it follows that the **perfect ^-matching polytope** (i. e., the convex hull of the perfect b-matchings) is given by the linear constraints: 



As a dual problem to the ^-matching problems one could take the following.

<!-- page 270 -->

258 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

**(8.5.11) Minimum Weighted J-Cut Problem.** _Given an undirected graph G = (V9E), T_ g _V with \T\ even, and a capacity function c_ : _E ->_ Q +, _find a T-cut of minimum capacity._ 

This indeed contains the separation problem for the perfect b-matching polytope, by taking _T_ := _{v_ | _b(v)_ odd }. (If _\T\_ is odd there are no perfect b- matchings.) PADBERG and RAO (1982) showed that the minimum 7-cut problem is polynomially solvable. This algorithm was described in Section 7.3. Hence by the ellipsoid method, the (perfect) b-matching problem is solvable in polynomial time. 

Often one is interested in b-matchings in which a certain edge may not be used more than once (in which case we just get a subgraph problem), or more than a given number of times. If _G = {V,E)_ is an undirected graph, and _c : E_ -► _Z+,_ then a b-matching _x_ is called c-capacitated if _x(e) < c(e)_ for each edge _e_ of G. 

**(8.5.12) Capacitated Weighted (Perfect) b-Matching Problem.** _Given an undi­ rected graph G = (V,E), a function b_ : _V_ -> Z +, _a capacity function c_ : _E_ -> _%+, and a function w_ : _E_ -► Q+ _find a c-capacitated (perfect) b-matching x such that Y^eeE w(e)x(e) is as large as possible._ 

Cunningham and Marsh (see MARSH (1979)), EDMONDS and JOHNSON (1970), and PULLEYBLANK (1973) gave polynomial algorithms for this problem. There is a way of reducing (8.5.12) to the weighted perfect b-matching problem. First, the capacitated weighted b-matching problem can be reduced to the capacitated weighted perfect ^-matching problem - this is easy, by taking a disjoint copy _G_ of G, and joining a node in _G_ to its copy in _G'_ by an edge of high capacity and zero weight. Next, the capacitated weighted perfect ^-matching problem can be reduced to the (uncapacitated) weighted perfect b-matching problem, by replacing each edge _e = {u,v}_ of G by three edges _{u,ue}, {ue,ve}, {ve,v}_ in series (where for each edge _e, ue_ and _ve_ are two new nodes of degree two), with weights _w(e),_ 0, _w(e),_ respectively. If we define _b(ue) := b(ve)_ := _c(e),_ the perfect b-matching problem for the new graph is equivalent to the capacitated perfect b-matching problem in the original graph - see TUTTE (1952). 

The same construction yields that the following inequalities define the c- capacitated perfect b-matching polytope: 



Similarly, the c-capacitated b-matching polytope is given by:

<!-- page 271 -->

8.5 Matchings, Odd Cuts, and Generalizations 

259 

By taking _c_ = oo (or very large), the characterizations (8.5.9) and (8.5.10) follow. Descriptions (8.5.13) and (8.5.14) give good characterizations for the capacitated weighted (perfect) ^-matching problem. 

PADBERG and RAO (1982) proved that the separation problem for the capaci­ tated fr-matching polytope is polynomially solvable. Their algorithm is based on the same reduction to a T-cut problem as outlined above. 

Also the problem of finding a minimum weighted edge covering can be reduced by the two constructions given above directly to the weighted matching problem. Indeed, the weighted edge covering problem is equivalent to the maximum weighted 1-capacitated ^-matching problem, with _b(v)_ equal to one less than the degree of node _v_ (so each node can be split into _b(v)_ copies in polynomial time). Moreover, this yields the following characterization of the edge covering polytope (i. e., the convex hull of the incidence vectors of edge coverings): 



One of the most general problems in this direction (comparable with (8.2.13) and (8.3.28)) is the following: 

**(8.5.16) Problem.** _Given an undirected graph G_ = _(V_ ,£), _and functions b\,bi_ : _V -+ TL, c\,C2_ : _E -> 7L, and_ w : _E_ -> Q _find a function x_ : _E_ —► _Z such that c\(e) < x(e) < c2{e) for each edge e of G and b\(v) < x(d(v)) < b2(v) for each node v ofG, and such that Y.eeE w(e)x(_<sup>_e_</sup> _) I_<sup>_s as_</sup> _large as possible._ 

It is not difficult to reduce this problem to the case with _c\_ = 0 and _b\ >_ 0. By some further elementary constructions, this problem can be reduced in polynomial time to the capacitated ^-matching problem, and is hence polynomially solvable. Also the corresponding linear inequalities can be found in this way - cf. LOVASZ (1970), TUTTE (1974, 1978), SCHRIJVER and SEYMOUR (1977). For a survey of capacitated and uncapacitated ^-matching polyhedra (characterizing also facets and minimal TDI-systems) see COOK and PULLEYBLANK (1987). 

###### r-Joins and T-Cuts 

In Section 7.3 we found it handy to extend the notion of odd cuts and consid­ ered T-cuts. Matching theory yields several min-max relations and polyhedra corresponding to this more general class of cuts. 

Let there be given an undirected graph _G = (V,E)_ and a subset _T_ of _V_ with _\T\_ even. A set _F_ of edges is called a T-join if _T_ coincides with the set of nodes of odd degree in the graph _G'_ = _(V\F)._ Recall that a r-cut is a set of edges of the form _S(W),_ where _W_ is a set of nodes with _\T_ D _W\_ odd. 

T-joins and T-cuts have turned out to form a suitable generalization of many interesting special cases. For instance, if _T = {r,s},_ then (inclusionwise) minimal T-joins are just paths from _r_ to _s. lfT=V,_ the T-joins of size | | K | are the perfect matchings. Later on we shall see that also the Chinese postman problem fits into this framework.

<!-- page 272 -->

260 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

It is not difficult to show that the minimal T-cuts are exactly the minimal sets of edges intersecting all T-joins, and conversely, minimal T-joins are exactly the minimal sets of edges intersecting all T-cuts, i. e., minimal T-cuts and minimal T-joins form blockers of each other. Note that each T-join is the disjoint union of _\\T\_ paths, each connecting two nodes in T, and a number of circuits. 

We formulated the minimum T-cut problem in (8.5.11). Now we also study its counterpart. 

**(8.5.17) Minimum Weighted T-Join Problem.** _Given an undirected graph G = (V,E), a subset T of V with \T\ even, and a length function I_ : _E -*_ Q, _hnd a T-join of minimum length._ 

This problem contains as special cases several problems discussed before. If _T = V_ problem (8.5.17) contains the weighted perfect matching problem (8.5.5). If _T =_ {r, 5} for nodes _r_ and 5 of G, and each circuit of _G_ has nonnegative length, problem (8.5.17) reduces to finding an [r,s]-path of minimum length. If _T =_ 0, problem (8.5.17) is equivalent to finding a subgraph with all degrees even, with minimum length. 

EDMONDS and JOHNSON (1973) showed that the minimum T-join problem is polynomially solvable, by reducing it to the weighted perfect matching problem. A simple reduction to describe is splitting each node _v e V_ into a clique of size _tv,_ where _tv_ = deg(u) or _tv =_ deg(y) + 1 such that _tv_ is odd if and only if _v e_ T. From a complexity point of view the following reduction turns out to be more satisfactory. First let _E_<sup>_f_</sup> _:= {e e E \ le <_ 0}. Then for all _e e E_ replace the edge length _le_ by _l'e := \le\_ and replace T by _V := TA {v_ e _V_ I t? is incident with an odd number of edges in _E'_ }. (Here A denotes the symmetric difference.) Then J is a minimum length T-join with respect to / if and only if _J AE'_ is a minimum length T^-join with respect to _V._ In this way the minimum T-join problem is reduced to the case with nonnegative edge length. So we may assume / > 0. Next for each pair r, _s_ e _T_ we determine a shortest [r,s]-path _Prs_ of length _krs_ (say). Consider the complete graph on _T_ with edge weights _Xrs_ and find a minimum weight perfect matching in this graph, say nsi, ..., rfcSfe. Then _J_ := PriSl A... _APrkSk_ is a minimum length T-join in the original graph G. 

The problem dual to the T-join problem is the following. 

**(8.5.18)** T-Cut **Packing Problem.** _Given an undirected graph G = {V,E), a subset T of V with \T\ even, and a length function I_ : _E_ -► _Z+, hnd T-cuts E\9 ..., Ek and nonnegative rationals_ /li, ..., _Xk such that_ £eG£, _h < 1(e) for each edge e G E, and such that k\_ +... + A* _is as large as possible._ 

And similarly, the dual to the T-cut problem is: 

**(8.5.19) T-Join Packing Problem.** _Given an undirected graph G = (V,E), a subset T of V with \T\ even, a capacity function c_ : _E_ -> _Z+, hnd T-joins_ Ji, ..., _Jk and nonnegative rationals ku_ . • ■ _, kk such that_ Xeej, _kt < c(e) for each edge e e E, and such that k\+ ... + kk is as large as possible._

<!-- page 273 -->

8.5 Matchings, Odd Cuts, and Generalizations 261 

If _\T\ =_ 2, then the T-join packing problem contains the maximum flow problem (8.3.7) for undirected graphs - see (8.3.9) - while, if T = _V,_ then it includes the fractional edge coloring problem - see Section 7.4. 

Edmonds and Johnson showed that if / is nonnegative the optimum value of (8.5.17) is equal to the optimum value of (8.5.18). It can be derived from their proof- cf. LOVASZ (1975) - that the optimum A* can be taken to be half-integral. SEYMOUR (1981a) showed that there are integer optimum A, if for each circuit of G the sum of its edge lengths is even. From this the half-integrality result follows by multiplying / by 2. Seymour's results can be stated combinatorially as follows. 

**(8.5.20) Theorem.** _If G is a bipartite graph and T is a set of nodes of G of even size, then the minimum size of a T-join is equal to the maximum number ofpairwise disjoint T-cuts._ □ 

The graph _G = K4_ shows that we may not delete "bipartite", but there are other classes of graphs, like series-parallel graphs, for which a similar theorem holds - see SEYMOUR (1977). 

The result of Edmonds and Johnson implies that the clutter of T-cuts has the Q+-MFMC property. Hence the dominant of the incidence vectors of the T-joins of G is given by the linear inequalities 



Moreover, the convex hull of the incidence vectors of T-joins is given by 



By (8.1.5) we obtain from (8.5.21) that the clutter of T-joins also has the Q+-MFMC property. Hence the dominant of the incidence vectors of T-cuts is given by 



Both polyhedral results (8.5.21) and (8.5.22) can be used to show the poly­ nomial time solvability of the T-join problem. In fact, the separation problem for (8.5.21) is just the minimum T-cut problem, and hence we can optimize in polynomial time over (8.5.21), which solves the T-join problem for nonnegative edge lengths. We saw above that this implies that we can solve the minimum T-join problem for any length function. Hence the optimization and also the separation problem for (8.5.22) is solvable in polynomial time. The separation problem for (8.5.22) can be directly reduced to a T'-cut problem on a larger graph.

<!-- page 274 -->

262 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

By Theorem (8.1.10), also the T-cut packing problem can be solved in polynomial time. To find an integral optimum solution to (8.5.18) is _Jf&-_ complete. However, half-integral optimum solutions can be found in polynomial time. This again follows from the fact that if every cycle has even length with respect to / then optimum integral solutions can be found in polynomial time. Like for packing rooted cuts and dicuts, the algorithm is based on uncrossing techniques, but it is more involved, as in the case of 7-cuts we cannot appeal to total unimodularity. But from LOVASZ (1975) and SEYMOUR (1979) a polynomial time algorithm can be derived. 

By blocking theory, Theorem (8.4.20) implies that the optimum value of the weighted 7-cut problem (8.5.11) is equivalent to the optimum value of the T-join packing problem (8.5.19). If 17*1 = 2 this extends the (fractional version of the) max-flow min-cut theorem (8.3.9) for undirected graphs. 

A (fractional) optimum solution to the 7-join packing problem (8.5.19) can be obtained in polynomial time by Theorem (8.1.10). As the integer version of this problem contains the edge coloring problem, it is ./(^-complete. If _G = {V,E)_ is a planar graph and _T_ £ _V_ is a set of nodes such that all nodes are contained in a cycle bounding one face of a plane embedding of G, then Barahona and Conforti (personal communication) showed that the minimum weight of a 7-cut of G equals the maximum weight of an integral 7-join packing of G. So in this case the clutter of 7-joins has the Z+-MFMC-property. 

###### **Chinese Postmen and Traveling Salesmen** 

Two optimization problems which are important in practice and related to matching theory are the following. 

**(8.5.24) Chinese Postman Problem.** _Given a connected undirected graph G_ = _{V,E) and a length function I_ : _E_ -► Q, _find a closed walk in G such that every edge is traversed at least once and such that the total length is as small as possible._ 

**(8.5.25) (Symmetric) Traveling Salesman Problem.** _Given an undirected graph G_ = _(V,E) and a length function I_ : _E_ -> Q, _find a Hamiltonian cycle in G with minimum length._ 

The Chinese postman problem was formulated by MEI-KO KWAN (1960), and EDMONDS and JOHNSON (1973) gave a polynomial time algorithm, by the following easy reduction to the minimum weighted 7-join problem. One first finds a minimum length 7-join where 7 is the set of nodes with odd degree. If we duplicate in G the edges of this 7-join we obtain an Eulerian graph _G'._ Any Eulerian trail in _G_ gives an optimum Chinese postman walk. 

The Chinese postman problem is also solvable in polynomial time for directed graphs (with essentially the same idea). But for mixed graphs (i. e., graphs with both directed and undirected edges) the Chinese postman problem is _Jf&-_ complete- see PAPADIMITRIOU (1976).

<!-- page 275 -->

8.5 Matchings, Odd Cuts, and Generalizations 263 

The traveling salesman problem is ./(^-complete, and therefore it is unlikely that a complete linear description of the associated polytope can be obtained explicitly. But the polyhedral approach was quite successful with respect to designing practically efficient cutting plane algorithms for the solution of traveling salesman problems - see PADBERG and GROTSCHEL (1985) for these algorithmic aspects. The theoretical investigations of the traveling salesman polytope 

TSP(G) := conv{x" e R<sup>£</sup> | _H_ **c** £ a Hamiltonian cycle (tour) in G } 

have been summarized in GROTSCHEL and PADBERG (1985). We outline here some of the results. 

Note that every tour in a graph passes through every node exactly once, thus every incidence vector of a tour satisfies 



The integral solutions of (8.5.26) are the incidence vectors of the H-capacitated perfect 2-matchings contained in G, in other words, the incidence vectors of the disjoint unions of circuits such that every node of G is on exactly one circuit. But the polytope defined by (8.5.26) also has fractional vertices. From (8.5.13) we know how to cut these off. By adding the inequality system 



to (8.5.26) we obtain the convex hull of the 1-capacitated perfect 2-matchings of G. In order to get the traveling salesman polytope, the 2-matchings, that are not tours, have to be cut off. It is obvious that every such 2-matching violates one of the following **subtour elimination constraints** 



The integral points in the polytope P(G) defined by (8.5.26), (8.5.27), and (8.5.28) are exactly the incidence vectors of tours. However, _P_ (G) has further fractional vertices. What is important about _P{G)_ is that linear programs over _P(G)_ can be solved in polynomial time and that the traveling salesman problem can be viewed as the integer linear program min{c<sup>7</sup> x _\ x e P(G)_ and _x_ integral}. 

To see the polynomial time solvability of min{c<sup>r</sup> x | _x e P(G)}_ observe first that for any _y e d^_ the system (8.5.26) can be checked by substitution. So we may assume that _y_ satisfies (8.5.26). The separation problem for the 2-matching inequalities (8.5.27) is a T-cut problem (as described earlier) and so it can be solved in polynomial time. (In fact, the design of an efficient algorithm for the separation problem for (8.5.27), to be used in a cutting plane algorithm for the traveling salesman problem, was the motivation for the paper PADBERG and RAO (1982), which solved the 7-cut problem and the separation problem for

<!-- page 276 -->

###### 264 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

general matching polyhedra. So a computational problem was the stimulus for this pre-ellipsoid separation algorithm.) 

To solve the separation problem for (8.5.28), we consider the values _ye, e e E,_ as capacities on the edges of G. Then we solve the minimum cut problem (8.4.21) for this graph. If the minimum capacity _y(S{W*))_ of a cut is smaller than 2, then _x(S(W*))_ > 2 is a violated subtour elimination constraint; otherwise _y_ satisfies all inequalities (8.5.28). So again, the separation problem can be reduced to a cut problem that is solvable in polynomial time. Since we can solve the separation problems for (8.5.26), (8.5.27), and (8.5.28) in polynomial time, we can optimize over _P_ (G) in polynomial time. 

There is a further "handy looking" class of inequalities, valid for TSP(G), which can be defined as follows. A **clique tree** is a connected graph C for which the maximal cliques satisfy the following properties: 

- The cliques are partitioned into two sets, the set of **handles** **_H\,_ ...,** **_Hr_** and the set **of teeth** _Tu_ ..., _Ts._ 

- No two teeth intersect. 

- No two handles intersect. 

- Each tooth contains at least two nodes, at most _n — 2_ nodes, and at least one node belonging to no handle. 

- For each handle, the number of teeth intersecting it is odd and at least three. 

- If a tooth _T_ and a handle _H_ have a nonempty intersection, then _C — (HC\T)_ is disconnected. 

Figure 8.1 shows a clique tree with 19 teeth and 7 handles schematically. The ellipses containing a star correspond to teeth, the other ellipses to handles. 

**Figure 8.1**

<!-- page 277 -->

8.5 Matchings, Odd Cuts, and Generalizations 265 

GROTSCHEL and PULLEYBLANK (1986) showed that for each clique tree (with handles _H\,_ ..., ffr and teeth _T\,_ ..., _Ts)_ the following **clique tree inequality** 



defines a facet of TSP(G), if G is a complete graph. In (8.5.29), for every tooth 7}, the integer _tj_ denotes the number of handles that intersect 7}, _j =_ 1, ..., s. At present it is unknown whether the separation problem for (8.5.29) can be solved in polynomial time. (The only solved special case is the class of 2-matching inequalities (8.5.27).) In PADBERG and GROTSCHEL (1985) some heuristics are described that check whether a point satisfies some of the inequalities (8.5.29) or not and that have been used in cutting plane procedures. 

Several further classes of facet defining inequalities, much more complicated than the ones given above, are known. It follows, however, from a result of KARP and PAPADIMITRIOU (1980) that, if _JV& 4- CO-JV@>,_ there is no way to describe a list of inequalities sufficient to define TSP(G) - cf. also Section 2.2. 

On the other hand, it has turned out that viewing the traveling salesman problem polyhedrally and using the inequalities described above in a simplex method based cutting plane algorithm (with final branch and bound phase), gives an empirically quite efficient procedure to solve this problem - see, for instance, CROWDER and PADBERG (1980) and PADBERG and RINALDI (1987). In the latter paper, a traveling salesman problem with 2392 cities (and thus an integer linear program with almost 3 million variables) has been solved to optimality. Such results demonstrate the computational success of this approach. 

Moreover, the study of problems (in particular matching problems) related to the traveling salesman problem has resulted in a number of further interesting results. One instance is formed by the 2-matchings without small circuits. Note that the convex hull of the incidence vectors of perfect 2-matchings (no capacities) is given by the system (8.5.26) without the upper bounds _xe <_ 1, _e e E._ The vertices of this poly tope have coefficients that are 0, 1, or 2. The edges of value 2 form a 1-matching, the edges of value 1 disjoint circuits of odd length. CORNUEJOLS and PULLEYBLANK (1980) have given a polynomial time algorithm for finding maximum weight 2-matchings without triangles, and they showed that, by adding the inequalities _x{E(W)) <_ 2 for all _W_ £ _V_ with _\W\ =_ 3 to the system, the convex hull of perfect 2-matchings without triangles is obtained. Since the number of constraints in this case is polynomial in |£|, we can find a minimum perfect 2-matching without triangles in polynomial time through an explicit linear program by Khachiyan's method. It is interesting to note that by excluding circuits of length at most 5 or 7 or 9 etc. the problem becomes J^-complete (C. H. Papadimitriou - see CORNUEJOLS and PULLEYBLANK (1980)). 

HARTVIGSEN (1984) designed a polynomial time algorithm for finding a max­ imum weight i-capacitated 2-matching without triangles (this is an interesting relaxation of the TSP). A system of inequalities describing the convex hull of H-capacitated 2-matchings without triangles is not known at present. Hartvigsen conjectures that for any graph _G — (V,E)_ such a system is given by 0 < _xe <_ 1 for all _e e E, x(S(v)) < 2_ for all _v e_ K, together with certain clique tree inequalities (8.5.29) with teeth of size two or three.

<!-- page 278 -->

**266 Chapter 8. Combinatorial Optimization: A Tour d'Horizon** 

###### ***8.6 Multicommodity Flows** 

In Section 8.3 we studied problems involving the flow of a single "commodity". That is, only one pair of nodes was joined by the flow. Obviously, many real world problems involve multicommodity flows, i. e., flows of multiple, differentiated commodities. For instance, in a telephone network a great number of connections must be handled simultaneously. 

To be more precise, in this section we study problems on flows and paths each of which connects one of a given collection of node-pairs {n,si}, ..., {rfc,Sfc}. This differs from the approach in Section 8.4, where we considered problems on connecting all given node-pairs by one set of arcs or edges. As blocking problems we shall meet here problems on cuts separating all given pairs, whereas in Section 8.4 the blocking problems involved cuts separating at least one of the given pairs. Let _G = (V,E)_ be an undirected graph, and let _{r\,s\},_ ..., _{rk,Sk}_ be pairs of nodes of G. These pairs are called the **commodities.** Then a **multicommodity flow** is given by an orientation of G for each _i_ = 1, ..., _k,_ forming the digraph _(V,At),_ together with an (r,,s,)-flow x, in _(V,Ai)._ The **i-th value** of this multicommodity flow is the value of the flow x„ for _i_ = 1, ..., _k,_ and the **total value** is the sum of these values. If a capacity function _c_ : _E ->_ Q + is given, then the multicommodity flow is said to be **subject to** _c_ if for each edge _e_ of G, the sum of the flows through _e_ (in both directions) does not exceed _c{e)._ 

For the problems to be dealt with below, it is convenient to have an alternative, but in a sense equivalent, representation of multicommodity flows. Let _G = (V,E)_ be an undirected graph, and let {ri,si}, ..., {r^s^} be (different) pairs of nodes of G, called the **commodities.** Then a **multicommodity flow** is given by paths Pi, ..., _Ps_ and nonnegative rational numbers _X\,_ ..., _Xs_ such that for each _j_ = I, ..., _s, Pj_ is an [r„ s,]-path for some _i_ = 1, ..., _k._ For _i =_ 1, ..., _k,_ the i-th **value** of the multicommodity flow is equal to the sum of those _Xj_ for which _Pj_ is an [r,-,s/]-path. The **total value** of the multicommodity flow is the sum of these values, i. e., is equal to _X\_ + ... -f _Xs._ If a capacity function _c : E_ -> Q + is given, the multicommodity flow is said to be **subject to** _c_ if, for each edge _e_ of G, the sum of the _Xj_ for which _Pj_ contains _e_ is at most _c(e)._ 

It is easy to see that both representations of a multicommodity flow are equivalent to the following extent: given a multicommodity flow in one repre­ sentation one can find in polynomial time a multicommodity flow in the other representation, with the same values, and subject to the same capacity functions. Moreover, if the _xf_ in the first representation are (half)-integer, one can take the _Xj_ in the second representation (half)-integer, and conversely. 

Now consider the following problem. 

- **(8.6.1) Multicommodity Flow Problem.** _Given an undirected graph G = (V,E), a collection of commodities_ {ri,si}, ..., _{rk,Sk}, and a capacity function c : E_ -> 

- (a) _find a multicommodity flow subject to c with maximum total value,_ 

- (b) _given in addition "demands_<sup>_9_</sup> pi, ..., _pk, find, if possible, a multicommodity flow subject to c for which the i-th value is equal to piffori=l,_ ..., _k._

<!-- page 279 -->

8.6 Multicommodity Flows 267 

This problem is solvable in polynomial time, as it can be formulated as a linear program. For every edge _uv e_ £, we assign variables xj^xj^, ..., _x_<sup>_k_</sup> _uv_<sup>and</sup> _x\u,x_<sup>_2_</sup> _vu_<sup>_,_...,</sup><sup>_xk_</sup> _vu_<sup>where</sup><sup>_xl_</sup> _uv_<sup>represents the value of the i-th flow through the edge</sup> _uv_ in the direction from _u_ to _v._ Now part (a) of (8.6.1) is equivalent to the linear program 



Similarly, one can formulate part (b) of (8.6.1) as a nonemptiness problem. Hence, multicommodity flow problems can be solved in polynomial time. On the other hand, we may view version (a) of the multicommodity flow problem (8.6.1) as a (fractional) packing problem for the clutter consisting of all [r,,s,]paths, _i =_ 1, ..., _k._ We call the elements of this clutter **multicommodity paths** (with respect to {r,,s,}, _i =_ 1, ..., _k)._ The blocker of this clutter consists of all minimal sets _E'_ of edges separating all pairs of {r,-,s;}. We call these minimal sets **multicommodity cuts** (with respect to {r,,sj, _i =_ 1, ...,/c). (Note that multicommodity cuts are not necessarily cuts in the usual sense.) This pair of clutters does not have the max-flow min-cut property in general. They yield three more combinatorial optimization problems. 

**(8.6.2) Shortest Multicommodity Path Problem.** _Given a graph G = (V,E), a collection of commodities_ {ri,si}, ..., {n^s/J, _and a length function c_ : _E_ -> Q +, _find a multicommodity path of minimum length._ 

**(8.6.3) Minimum Multicommodity Cut Problem.** _Given a graph G = (V,E), a collection of commodities_ {n,si}, ..., _{rk,Sk}, and a capacity function c_ : _E —>_ Q +, _find a multicommodity cut of minimum capacity._ 

**(8.6.4) Multicommodity Cut Packing Problem.** _Given a graph G_ = _{V,E), a collection of commodities {r\,s\}9 ...,_ {^,5^}, _and a length function c_ : _E_ -> Q +, _find a collection of multicommodity cuts C\9_ ..., _Ct and nonnegative rationals X\, ..., Xt such that Y.ieed^_ ^<sup>c</sup> (<sup>e</sup> ) _f°_<sup>_r a_</sup> _H_<sup>_e_</sup> _€ E and such that k\+ ... + kt is as large as possible._ 

Problem (8.6.2) is trivially solvable in polynomial time: we simply find, for each _i e_ {1, ..., /c}, a shortest [r,,s,]-path; the shortest among these shortest paths will be a shortest multicommodity path. We do not know the complexity of problem (8.6.4), while JOHNSON, PAPADIMITRIOU, SEYMOUR and YANNAKAKIS (1984) showed that (8.6.3) is J^-hard, even for the case of three commodities. 

Similar techniques solve the directed versions of the multi-commodity flow problem. The **integer** and **half-integer multicommodity flow problems** (obtained from (8.6.1) by adding the condition that the multicommodity flow must be integer or half-integer), are J^-hard. We close this chapter by discussing some

<!-- page 280 -->

268 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 

special cases, where the integral and half-integral multicommodity flow problems can be solved in polynomial time. They are restricted to the undirected case. 

First note the following: if there exists a multicommodity flow subject to _c_ for which the i-th value is at least pt- (i = 1, ..., _k)9_ then: 

(8.6.5) for each subset _W_ of _v9 IHeff{w) Pi < c(S(W))9_ 

where _o{W)_ := _{i =_ 1, ..., _k\ \{riiSi} f) W\ = 1}._ 

- **(8.6.6) Theorem.** _In the following cases,_ (8.6.5) _is also_ **sufficient** _for the solvability of_ (8.6.1) (b); 

- (a) _\{rusu ...,rkisk}\_ < 4. 

- (b) _The graph {{r\9s\9 ..., rk9sk}9 {r\S\9 ..., rksk}) is a circuit of length five or is the union of two stars._ 

- (c) _G is planar, and G has two faces F\ and Fi so that for each i =_ 1, ..., _k, ri9steFi orri9SieF2._ 

- (d) _The graph (V 9 E_ U _{r\S\9 ..., rksk}) is planar_ □ 

For proofs, we refer for (a) to Hu (1963) and SEYMOUR (1980b); for (b) to LOMONOSOV (1979); for (c) to OKAMURA and SEYMOUR (1981) and OKAMURA (1983); for (d) to SEYMOUR (1981a). 

It was shown moreover, that, in each of the cases (a), ..., (d) of (8.6.6), if all capacities and demands are integral, and (8.6.5) is satisfied, then there exists a half-integral multicommodity flow. More generally, if (8.6.5) is satisfied and if the capacities and demands are integral, so that 



then there exists an integral multicommodity flow. 

Polyhedrally, the above can be described as follows. For a given graph G = (K,£) and commodities _{r\,s\}9_ ..., _{rk9sk}9_ define the cone C in the space R* x R<sup>£</sup> by 



By definition, C is the convex cone generated by the following vectors :

<!-- page 281 -->

8.6 Multicommodity Flows 269 

Here we use the following notation: g,- is the i-th unit vector in R<sup>k</sup> ; _s€_ is the e-th unit vector in R<sup>£</sup> ; _%_<sup>_p_</sup> is the incidence vector of _P_ in R<sup>£</sup> . 

Sufficiency of (8.6.5) (for each choice of capacities and demands) means that C is determined by the following linear inequalities: 



So we know that in each of the cases (a), ..., (d) of (8.6.6), C is determined by (8.6.10). Moreover, if _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> e _C_ is integral, it is a half-integral combination of the generators (8.6.9). If _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> also satisfies (8.6.7), it is an integral combination of the generators (8.6.9). 

Note that the optimization problem is polynomially solvable for the class of cones _C_ defined in (8.6.8): we have to test whether the inner product of any given vector _(t_<sup>_T_</sup> _J_<sup>_T_</sup> _)_<sup>_T_</sup> E R<sup>fc</sup> x R<sup>£</sup> with each of the vectors (8.6.9) is nonnegative. To do this, we first test whether / is nonnegative; if not, _(t_<sup>_T_</sup> _J_<sup>_T_</sup> _)_<sup>_T_</sup> has negative inner product with one of the vectors (8.6.9) (ii); if so, we next test, for each i = l, ..., _k,_ whether —r, is not larger than the length of the shortest [r„s,]-path (length with respect to /). 

Hence also the separation problem for the cones C is polynomially solvable. It implies that for each _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> e R<sup>k</sup> x R<sup>£</sup> we can find linearly independent vectors _z\,_ ...,z r among the vectors defined in (8.6.9), together with scalars Pi, ..., pr so that 



or decide that _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> does not belong to C. Therefore, if we are in one of the cases (a), ..., (d) of (8.6.6), and if _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> _£_ C, we can find in polynomial time a violated inequality among the inequalities (8.6.10). So if _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> _>_ 0, then we find a subset _F_ of _E_ violating (8.6.5). As mentioned above, if we are in one of the cases (a), ..., (d) of (8.6.6) and if _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> is integral and satisfies (8.6.7), then we can decompose _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> as (8.6.11) with integral p*. We describe a polynomial time algorithm to find such a decomposition. 

First we decompose _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> as in (8.6.11) with possibly fractional p„ where _z\,_ •.., _Zt_ are linearly independent vectors from (8.6.9) (this is possible in poly­ nomial time). Without loss of generality, _z\, •••■> zP_ are of type (8.6.9) (i), and _zp+u_ • • •, _Zt_ are of type (8.6.9) (ii). Next we replace _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> by 



Then _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> belongs to C, and it is integral and satisfies (8.6.7). (Observe that (8.6.12) involves rounding of rationals to integers. So the procedure we describe here is not strongly polynomial in the stricter sense.) So if we can decompose _(p_<sup>_T_</sup> _,c_<sup>_T_</sup> _)_<sup>_T_</sup> into an integral combination of vectors (8.6.9), we are finished.

<!-- page 282 -->

270 Chapter 8. Combinatorial Optimization: A Tour d'Horizon 



<!-- Start of picture text -->
(a)  (b)<br><!-- End of picture text -->

**Figure 8.2** 

Note that 



So in polynomial time we can replace each commodity _{ri,Si}_ by _pi_ identical commodities {r,-,s,}, and each edge of _G_ by _ce_ parallel edges. If we take, in the new structure, all capacities and demands equal to 1, we have a problem equivalent to the original problem. Note that if we add to this new graph an edge _rs_ for each commodity {r,s}, then condition (8.6.7) implies that the graph obtained is Eulerian. 

In this way our problem is reduced to the following: 

**(8.6.14) Problem.** _Given an Eulerian graph G_ = _(V,E) (possibly with loops and multiple edges) and a subset D ofE such that for each subset WofV we have_ (8.6.15) _\SE\F(W)\>\SF(W)1_ 

_partition E into circuits C\, ..., Cq so that \Q_ ? fl _D\ <_ 1 _for all i =_ 1, ..., _q._ 

Here _SL(W)_ := _{e e L \ \e_ D _W\_ = 1} for _L_ c _E._ 

Suppose we are in one of the cases (a) and (b) of (8.6.6) (i. e., | U _D\_ < 4, or _D_ forms a circuit of length 5 (with parallel edges), or there are two nodes _v, w_ so that each edge of _D_ contains either _v_ or _w)._ If there exists a node _v_ in which two edges of _E \ D_ meet, say _uv_ and _wv,_ we could "try" to replace the two edges by one edge _uw_ : for each choice of such a pair of edges we test if, after the replacement, condition (8.6.5) is still satisfied (this can be done in polynomial time, as (8.6.10) can be tested in polynomial time). As soon as we find a pair _uv, wv_ which we can replace by _uw,_ we solve (8.6.14) for the smaller graph, which directly gives a solution for the original graph. If no such pair of edges exists, it follows that each of the circuits C, must either be a loop, or consists of one edge in _D_ and one edge in _E \ D._ In that case, solving (8.6.14) is trivial. It is not difficult to see that this yields a polynomial time procedure. 

The cases (c) and (d) of (8.6.6) are slightly more difficult. We sketch a method. First we argue that we may assume that all nodes of G have degree at most 4. Indeed, we can replace any node of degree _2k (k >_ 3) by _k_<sup>_2_</sup> _— k —_ 1 nodes of degree 4 as indicated for the case _k_ = 5 in Figure 8.2.

<!-- page 283 -->

**8.6 Multicommodity Flows 271** 

One may check that if we choose any partition of the edges _e\, .._ . _, e2k_ into _k_ pairs of edges, there are _k_ edge-disjoint paths in Figure 8.2 (b) so that each of these paths connects two edges of some pair of edges in the chosen partition. So (8.6.14) is solvable in the original graph, if and only if it is solvable in the new graph. Note moreover, that Figure 8.2 (b) is planar, so these replacements maintain cases (c) or (d). So we may assume that all nodes of _G_ have degree at most 4. 

Now consider any planar embedding of G (in case (c), the edges in _D_ may cross in the faces Fi or F2). Let _uv_ and _vw_ be two "neighboring" edges in _E \ D_ (i. e., they occur consecutively, if we follow the edges incident with _v_ in clockwise orientation). Again we try to replace _uv_ and _vw_ by one edge _uw._ If (8.6.15) still holds after the replacement, we recursively solve (8.6.14) for the smaller graph, which gives directly a solution for the original graph. Suppose next that no such pair of edges exists. By Theorem (8.6.6), we know that there exist circuits as described in (8.6.14). The edges in any node of degree 2 should go into the same circuit. Let _v_ be a node of degree 4. If all edges incident with _v_ belong to _E_ \ D, then an edge and its "opposite" edge (in the planar embedding) should go into the same circuit. If all but one edge incident with _v_ belong to _E_ \ D, then again opposite edges should go into the same circuit. This implies that we can determine in polynomial time the sets _C\\F,_ ..., _Cq \ F._ Hence, we easily find also the sets _C\,_ ..., _Cq._ Summing up, we get: 

**(8.6.16) Theorem.** _For any given graph G_ = _(V,E) and given commodities {r\,s\}9_ ..., {rfc,Sfc}, _satisfying one of the conditions_ (a), ..., (d) _of_ (8.6.6), _and any given integral demands p\, ..._ , _pk and integral capacities ce (e e E), satisfying_ (8.6.5) _and_ (8.6.7), _one can find in polynomial time an integral multicommodity flow subject to c satisfying the demands._ □ 

**(8.6.17) Corollary.** _For any given graph G_ = _(V,E) and given commodities_ {ri,si}, ..., {rjcSfc}, _satisfying one of the conditions_ (a), ..., (d) _of_ (8.6.6), _and any given integral demands p\, ..., pk and integral capacities ce (e e E), satisfying_ (8.6.5), _one can find in polynomial time a half-integral multicommodity flow subject to c satisfying the demands._ 

**Proof.** Multiply all capacities and demands by 2. Then the premise of Theorem (8.6.16) is satisfied. Find a feasible integral multicommodity flow _x._ Then _\x_ is feasible for the original capacities and demands. □

<!-- page 284 -->

##### **•Chapter 9** 

### **Stable Sets in Graphs** 

In this chapter we survey the results of the polyhedral approach to a particular J^-hard combinatorial optimization problem, the stable set problem in graphs. (Alternative names for this problem used in the literature are vertex packing, or coclique, or independent set problem.) Our basic technique will be to look for various classes of inequalities valid for the stable set polytope, and then develop polynomial time algorithms to check if a given vector satisfies all these constraints. Such an algorithm solves a relaxation of the stable set problem in polynomial time, i. e., provides an upper bound for the maximum weight of a stable set. If certain graphs have the property that every facet of the stable set polytope occurs in the given family of valid inequalities, then, for these graphs, the stable set problem can be solved in polynomial time. It turns out that there are very interesting classes of graphs which are in fact characterized by such a condition, most notably the class of perfect graphs. Using this approach, we shall develop a polynomial time algorithm for the stable set problem for perfect graphs. So far no purely combinatorial algorithm has been found to solve this problem in polynomial time. 

Let us mention that all algorithms presented in this chapter can be made strongly polynomial using Theorem (6.6.5), with the natural exception of the algorithm designed to prove Theorem (9.3.30), which optimizes a linear objective function over a nonpolyhedral set. 

##### ***9.1 Odd Circuit Constraints and t-Perfect Graphs** 

Throughout this chapter, _G = (V\E)_ denotes a graph with node set _V_ = {1,2, ..., _n)._ Let w : _V_ -► Q + be any weighting of the nodes of G, and let a(G, w) denote the maximum weight of a stable set in G. It is well known that to determine a(G, w) is .yT^-hard, even in the special case when _w_ = H - see, for instance, GAREY and JOHNSON (1979). 

Similarly as, say, in the case of matchings - see Sections 7.3 and 8.5 - we introduce the **stable set polytope** 

STAB(G) := conv{ / G R F | S C F stable set} 

defined as the convex hull of the incidence vectors of all stable sets of nodes of G. Then a(G,w) is equal to the maximum value of the linear function _w_<sup>_T_</sup> _x_ for x _e_ STAB(G). For this observation to be of any use, however, we need

<!-- page 285 -->

9.1 Odd Circuit Constraints and ^-Perfect Graphs 273 

information about inequalities defining STAB(G). So let us collect inequalities valid for STAB(G), and see if they are enough to describe this polytope. 

The following sets of linear inequalities are obviously all valid for STAB(G) : 



It is also easy to see that the integral solutions of (9.1.1), (9.1.2) are exactly the incidence vectors of stable sets of nodes of G. Theorem (8.2.8) implies : 

**(9.1.3) Proposition.** _The inequalities_ (9.1.1), (9.1.2) _are sufficient to describe_ STAB(G) _if and only ifG is bipartite and has no isolated nodes._ □ 

We can take care of isolated nodes by adding, for each isolated node i, the inequality JC, < 1. So in particular, we see that the stable set problem for bipartite graphs can be solved using linear programming, since (9.1.1), (9.1.2) is an explicit system of linear inequalities, whose encoding length is polynomially bounded in the encoding length of G. (Combinatorial polynomial time methods for the stable set problem for bipartite graphs were mentioned in Section 8.2.) 

The minimal graphs for which inequalities (9.1.1) and (9.1.2) are not sufficient to describe STAB(G) are the odd circuits. In fact, if G = _(V,E)_ is an odd circuit, the point (^, ..., _\)_<sup>_T_</sup> **e** _M._<sup>_v_</sup> satisfies all inequalities in (9.1.1) and (9.1.2) but is not in STAB(G). This suggests a new class of inequalities valid for STAB(G), the so-called **odd circuit constraints:** 



Let us call a graph **^-perfect** if (9.1.1), (9.1.2), and (9.1.4) are enough to describe STAB(G) (the "r" stands for "trou", the French word for hole). The study of these graphs was suggested by CHVATAL (1975). Although t-perfect graphs do not seem to occur in such an abundance as perfect graphs (to be described in the next section), there are some interesting classes of these graphs known. 



<!-- Start of picture text -->
(a)<br><!-- End of picture text -->



<!-- Start of picture text -->
(b)<br><!-- End of picture text -->



<!-- Start of picture text -->
(c)<br><!-- End of picture text -->

**Figure 9.1**

<!-- page 286 -->

**274 Chapter 9. Stable Sets in Graphs** 

###### **(9.1.5) Examples.** 

**I. Bipartite graphs.** This follows trivially from Proposition (9.1.3), as odd circuit inequalities do not occur at all. 

**II. Almost bipartite graphs.** A graph is **almost bipartite** if it has a node _v_ such that all odd circuits go through _v_ (equivalently, G — _v_ is bipartite) - see Figure 9.1 (a) for an example. The r-perfectness of this class was shown by FONLUPT and UHRY (1982). It is trivial to check if a graph is almost bipartite, and also the stable set problem for such graphs is easily reduced to the stable set problem for bipartite graphs. 

**III. Series-parallel graphs.** A graph is **series-parallel** if it can be obtained from a forest by repeated application of the following operations: adding an edge parallel to an existing edge and replacing an edge by a path. DIRAC (1952) and DUFFIN (1965) characterized these graphs as those containing no subdivision of _K4._ It is easy to check whether a graph is series-parallel. CHVATAL (1975) conjectured that series-parallel graphs are ^-perfect. This was proved by BOULALA and UHRY (1979), who also designed a combinatorial polynomial time algorithm for the weighted stable set problem in series-parallel graphs. Series-parallel graphs include **cacti** which are graphs in which every block is either a bridge (i. e., an edge that is a cut) or a chordless circuit. A series-parallel graph is shown in Figure 9.1 (b). 

**IV. Nearly bipartite planar graphs.** These are planar graphs in which at most two faces are bounded by an odd number of edges - see Figure 9.1 (c).Using a polynomial time planarity testing algorithm (HOPCROFT and TARJAN (1974)), these graphs can also be recognized in polynomial time. Their t-perfectness follows from the results of Gerards and Schrijver (see below). 

**V. Strongly r-perfect graphs.** These are graphs that do not contain a subdivision of _K4_ such that all four circuits corresponding to triangles in _K4_ are odd. GERARDS and SCHRIJVER (1986) proved that these graphs are t-perfect. In fact, they proved that these graphs are characterized by the following property stronger than £-perfectness: 

_Let a.V_ -» _TL and b:V_ -» _TL be two integral weightings of the nodes, and let c:E_ -► _TL and d:E_ -► Z _be two integral weightings of the edges. Consider the inequalities_ 



_and, for each circuit C = (v\,...,Vk) and each choice of_ £, = ±1 _(i_ = 1,..., _k), the inequality_ 



_taking indices_ mod/c. _Then the solution set of_ (9.1.6), (9.1.7), (9.1.8) _has integral vertices._

<!-- page 287 -->

**9.1 Odd Circuit Constraints and (-Perfect Graphs 275** 

So the inequalities (9.1.6), (9.1.7), (9.1.8) describe the convex hull of the integer solutions of (9.1.6), (9.1.7). 

GERARDS, LOVASZ, SEYMOUR, SCHRIJVER and TRUEMPER (1987) proved that every strongly (-perfect graph can be "glued together" from almost bipartite graphs and nearly bipartite planar graphs. We do not go into the details of this decomposition, but remark that it yields combinatorial polynomial time procedures to recognize whether a graph is strongly (-perfect and to find a maximum weight stable set. 

Not every (-perfect graph is strongly (-perfect, as is shown by the graph obtained from K4 by subdividing the lines of a 4-circuit - see Figure 9.2. □ 

Let _G_ be any graph. We set 

(9.1.9) CSTAB(G) : = { X G ! R<sup>K</sup> | X satisfies (9.1.1), (9.1.2), (9.1.4)} 

(CSTAB stands for, say, **circuit-constrained stable set polytope).** The main result in this section is the following. 

**(9.1.10) Theorem.** _The strong optimization problem for_ CSTAB(G) _can be solved in polynomial time for any graph G. Moreover, an optimum vertex solution can be found in polynomial time._ 

By Theorem (6.4.9) and Lemma (6.5.1), it suffices to prove that the strong separation problem can be solved in polynomial time. Thus (9.1.10) is implied by the next lemma. 

**(9.1.11) Lemma.** _There exists a polynomial time algorithm that, for any graph G = (V,E) and for any vector y e_ Q<sup>K</sup> , _either_ 

- (a) _asserts that y_ e CSTAB(G), _or_ 

- (b) _finds an inequality from_ (9.1.1), (9.1.2), _or_ (9.1.4) _violated by y._ 

**Proof.** The inequalities in (9.1.1) and (9.1.2) are easily checked by substitution. So we may assume that _y >_ 0 and that, for each edge _uv e_ £, _yu_ + _yv <_ 1. 

Define, for each edge _e_ = _uv_ e _E, ze_ := 1 — _yu — yv._ So _ze >_ 0. Then (9.1.4) is equivalent to the following set of inequalities :

<!-- page 288 -->

276 Chapter 9. Stable Sets in Graphs 

If we view _ze_ as the "length" of edge _e,_ then (9.1.12) says that the length of a shortest odd circuit is at least 1. But a shortest odd circuit can be found in polynomial time (see (8.3.6) and the remarks thereafter). This proves the lemma. □ 

Since for t-perfect graphs CSTAB(G) = STAB(G) holds, we can conclude: 

**(9.1.13) Corollary.** _A maximum weight stable set in a t-perfect graph can be found in polynomial time._ □ 

Theorem (9.1.10) implies that the property of f-perfectness is in _co-j^gP._ In fact, to show that G is not t-perfect, it suffices to exhibit a vertex of CSTAB(G) which is nonintegral, and since we can optimize over CSTAB(G) in polynomial time, we can prove that the exhibited vector is indeed a vertex of CSTAB(G) in polynomial time by Corollary (6.5.10). We do not know whether the problem of checking t-perfectness is in _Jf&_ or in _&._ 

###### ***9.2 Clique Constraints and Perfect Graphs** 

Instead of the odd circuit constraints, it is also natural to consider the following system of so-called **clique constraints** : 



Note that (9.2.1) contains (9.1.2) as a special case, and also contains the triangle constraints from (9.1.4), but in general, (9.1.4) and (9.2.1) do not imply each other. The graphs G for which the constraints (9.1.1) and (9.2.1) suffice to describe STAB(G) are called **perfect.** 

While polyhedrally this is a natural way to arrive at the notion of perfect graphs, there are several equivalent definitions, some of them in terms of more elementary graph theory. Perfect graphs were introduced by BERGE (1961) as common generalizations of several nice classes of graphs (see below for these special cases). 

To motivate these elementary definitions of perfect graphs, observe that each graph G satisfies the following inequalities for the clique number **_co(G),_** the coloring number #(G), the stability number a(G) and the clique covering number **_1(G)_ :** 



**The** pentagon _C$_ shows **that** strict inequality **can** occur in both inequalities above. Now BERGE **(1961,1962) called a graph** _G_ **perfect if** 



holds for **each induced** subgraph _G'_ of G.

<!-- page 289 -->

**9.2 Clique Constraints and Perfect Graphs 277** 

We will give a list of known classes of perfect graphs later, but observe that, e. g., not only bipartite graphs (trivially), line graphs of bipartite graphs (by Konig's edge-coloring theorem (7.4.3)) and comparability graphs (trivially) are perfect, but so are their complements (by Konig's edge covering theorem (8.2.4), Konig's matching theorem (8.2.3) and Dilworth's theorem (8.3.19), respectively). These results made BERGE (1961,1962) conjecture that the complement of a perfect graph is perfect again. This was proved by LOVASZ (1972). Note that this result generalizes the theorems of Konig and Dilworth mentioned above. 

To illustrate the ideas relating combinatorial and polyhedral properties of perfect graphs, we give the proof of the following theorem, which is a combination of results of FULKERSON (1970) and LOVASZ (1972). 

Let w: _V_ -► _7L+_ be any weighting of the nodes of the graph G, and let /(G, w) denote fhe weighted chromatic number of G, i. e., the minimum number _k_ of stable sets Si, S2,..., _Sk_ such that each _i e V_ is contained in w, of these sets. Note that for w = H this number is just the chromatic number of G, for arbitrary w, it could be defined as the chromatic number of the graph obtained from G by replacing each _i e V_ by a complete subgraph of w, nodes. 



- (i) _x(G_<sup>_r_</sup> _) = co(G_<sup>_r_</sup> _) for each induced subgraph G ofG._ 

- (ii) _x{G,_ w) = _w(G,_ w) _for each weighting w_ : _V_ -► _Z+._ 

- (iii) STAB(G) _is determined by the constraints_ (9.1.1) _and_ (9.2.1). 

- (iv) _The complement GofG satisfies_ (i). 

- (v) _The complement GofG satisfies_ (ii). 

- (vi) 77?e _complement GofG satisfies_ (iii) . 

Proof, (i) _=>_ (ii). We use induction on _w(V)_ = _Y^vev_<sup>_w_</sup> _(_<sup>_v_</sup> _)-_ If w < H then (ii) specializes to just (i), so we may assume that there is a node i'o e _V_ such that w(£o) > 1. Consider the weights 



Then by the induction hypothesis, _x(G,_<sup>_w_</sup> _) =_ &>(G,w'), that is, there exists a family _S\,S2,_ ..., SJV of stable sets such that each node _i_ is contained in w'(i) of them and _N = co(G,w_<sup>_f_</sup> _)._ Since w'(i'o) = w(io) — 1 > 1, there is a stable set _Sj_ containing the node I'O, say io e Si. 

Now consider the weighting 



Let _Q_ be a clique so that w"(Q) = co(G, _W_<sup>_f_</sup> _)._ If Si n _Q =_ 0 then

<!-- page 290 -->

278 Chapter 9. Stable Sets in Graphs 

If Si fl Q ^ 0 then 

_co(G,_ w") = _W'(Q) < w(Q)_ - 1 < co(G, w) - 1. 

So it follows that 

**_(D(G,W")<CD(G,W)-\._** 

By the induction hypothesis, there is a family SJ,^, • • • > SW(G,W") of stable sets in G such that each node _i_ is contained in w"(i) of them. Adding Si to this family, we see that _x{G,w) < w(G,w)._ Since the reverse inequality holds trivially, (ii) is proved. 

(ii) => (hi). Let _x e_ Q<sup>K</sup> be any vector satisfying (9.1.1) and (9.2.1). We show that _x_ e STAB(G). Let _q_ be the least common denominator of the entries in _x._ Then _qx_ e _Z+_ and (9.2.1) says that _co(G,qx) < q._ Hence by (ii), _x(G,qx) < q,_ i. e., there exists a family Si,S2, ..., _Sq_ of stable sets such that each _i e V_ is contained in exactly _qxt_ of them. In other words 



which shows that x e STAB(G). 

(iii) => (iv). If STAB(G) is determined by (9.1.1) and (9.2.1) then the same is true for every induced subgraph _G_ of G. So we only have to show that G can be partitioned into a(G) complete subgraphs. We use induction on _\V\._ Let _F_ be the face of STAB(G) spanned by all stable sets of size a(G); obviously, there is a facet of the form _x(Q) <_ 1 containing F, where _Q_ is a clique. But this means that for each maximum stable set S, _\S_ D _Q\_ = _X_<sup>_s_</sup> _(Q)_<sup>_=_</sup> 1- Hence a(G — _Q) <_ a(G). By the induction hypothesis, G — _Q_ can be partitioned into <x(G — _Q)_ complete subgraphs. Adding _Q_ to this system, we obtain a partition of G into a(G) complete subgraphs. 

The implications (iv) => (v) => (vi) => (i) follow by interchanging the roles of G and G. □ 

It follows from these characterizations that, for perfect graphs, the clique, stable set, coloring, and clique covering problems, as well as their weighted versions, belong to the class _Jf0> C\ zo-Jf$P._ 

In fact, as we shall see later, in the perfect graph case these problems belong to the class _9_ of polynomially solvable problems. So this implies the polynomial time solvability of these four problems for several classes of graphs which were shown to be perfect. 

First we shall list a number of classes of perfect graphs discovered until now. Clearly, with each graph automatically the class of complementary graphs is associated, which are perfect again. At each of the classes we shall give references to polynomial algorithms developed for those graphs for the four combinatorial optimization problems mentioned above (in a combinatorial, non-ellipsoidal way).

<!-- page 291 -->

**9.2 Clique Constraints and Perfect Graphs 279** 

One should keep in mind that for perfect graphs determining _co(G)_ is the same as determining x(G). However, finding an explicit coloring of size #(G) and finding an explicit maximum clique may be more complex (similarly, for a(G) and x(G)). Moreover, the clique problem (coloring problem) for a class of graphs is equivalent to the stable set problem (clique covering problem) for the class of complementary graphs. 

Beside the four combinatorial optimization problems mentioned, there is the **recognition problem** for a class # of graphs: given a graph G, does G belong to #? Clearly, one can speak of this problem being in _Jf0>,_ in co-J^, in ^, or J^-complete. With each of the classes below we shall also discuss what is known on the complexity of the corresponding recognition problem. Obviously, the recognition problem for a class of graphs is equivalent to the recognition problem for the class of complements. 

The status of the recognition problem of the class of all perfect graphs is unknown. It is well-known that this problem belongs to co-J^. That is, one can prove in polynomial time that a given graph is not perfect. This would also follow directly from the strong perfect graph conjecture, posed by BERGE (1962), which is still unsolved. 

**(9.2.5) Strong Perfect Graph Conjecture.** _A graph is perfect if and only if it does not contain an odd circuit of length at least five, or its complement, as an induced subgraph._ □ 

The content of this conjecture is that the minimal (under taking induced subgraphs) imperfect graphs (these graphs are also called critically imperfect graphs) are the odd circuits of length at least five and their complements. 

We now give a list of classes of perfect graphs. Note that each class is closed under taking induced subgraphs. In these notes, by perfectness we mean that (9.2.3) is satisfied. Since a number of perfectness results appeared before Theorem (9.2.4) was established, we mention the results for classes of graphs and their complements separately. 

**(9.2.6) Classes of perfect graphs.** 

**I. Bipartite graphs, and their complements.** Bipartite graphs are trivially perfect. The perfectness of their complements follows from Konig's edge covering theorem (8.2.4). For bipartite graphs, the weighted clique and coloring problems are easily polynomially solvable, while the weighted stable set and clique covering problems were shown to be polynomially solvable by KUHN (1955) and FORD and FULKERSON (1956) - cf. Section 8.2. The recognition problem for bipartite graphs is easily solvable in polynomial time. 

**II. Line graphs of bipartite graphs, and their complements.** The perfectness of line graphs of bipartite graphs follows from Konig's edge-coloring theorem (7.4.3), and that of their complements from Konig's Matching Theorem (8.2.3). For line graphs of bipartite graphs, the weighted clique problem is trivial. A polynomial algorithm for the unweighted coloring problem follows from Konig's proof in KONIG (1916). The weighted case follows from the proof of Satz 15 in Kapitel

<!-- page 292 -->

###### **280 Chapter 9. Stable Sets in Graphs** 

XI given in KONIG (1936). Polynomial algorithms for the weighted stable set and clique covering problems were given by KUHN (1955) and FORD and FULKERSON (1956) - cf. Section 8.2. VAN ROOIJ and WILF (1965) showed that line graphs can be recognized and that their "ancestors" can be reconstructed in polynomial time. Hence, the recognition problem for line graphs of bipartite graphs is polynomially solvable. 

**III. Interval graphs, and their complements.** A graph is an **interval graph** if its nodes can be represented by intervals on the real line such that two nodes are adjacent if and only if the corresponding intervals have a nonempty intersection. The perfectness of interval graphs follows from Dilworth's theorem (8.3.19). The perfectness of their complements was observed by Gallai. The polynomial solv­ ability of the weighted clique, stable set, coloring, and clique covering problems is not difficult. The recognition problem can be solved in polynomial time (FULKER­ SON and GROSS (1965)), even in linear time - see BOOTH and LUEKER (1976) (see LEKKERKERKER and BOLAND (1962) and GILMORE and HOFFMAN (1964) for good characterizations). A graph is an interval graph if and only if it is triangulated and its complement is a comparability graph - see IV and V below. 

**IV. Comparability graphs, and their complements.** A graph is a **comparability graph** if its edges can be oriented to obtain a transitive acyclic digraph _D = (V ,A),_ i. e., a digraph satisfying: _if{u,v) e A and (v,w)_ e _A then_ (u, w) e _A._ The perfectness of comparability graphs is easy, while that of their complements is equivalent to Dilworth's theorem (8.3.19). For comparability graphs polynomial algorithms for the weighted clique and coloring problems are trivial. Polynomial algorithms for the weighted stable set and clique covering problems can be easily derived from min-cost flow algorithms. Such an algorithm can also be derived from any maximum flow algorithm by the construction of FORD and FULKERSON (1962). The recognition problem for comparability graphs is polynomially solvable by the method of GALLAI (1967) (membership in _J^_ is trivial, while membership in c o - J ^ was shown by GHOUILA-HOURI (1962) and GILMORE and HOFFMAN (1964)). 

Note that comparability graphs include bipartite graphs and complements of interval graphs. Another subclass is formed by the **permutation graphs,** which can be defined as those comparability graphs whose complement is again a comparability graph - see EVEN, PNUELI and LEMPEL (1972). 

**V. Triangulated graphs, and their complements.** A graph is a **triangulated** (or chordal) **graph** if it does not contain a circuit of length at least four as induced subgraph. BERGE (1960) proved perfectness of triangulated graphs, and HAJNAL and SURANYI (1958) proved perfectness of their complements. DIRAC (1961) showed that a triangulated graph always contains a node all of whose neighbors form a clique. This yields that an undirected graph is triangulated if and only if its edges can be oriented to obtain an acyclic directed graph _D_ = _(V\A)_ satisfying: _if(u9 v)_ **_e_** _A and_ (u, w) _e A then (v_ , w) e _A or_ (w, _v)_ e _A._ Dirac's theorem also gives that a graph is triangulated if and only if it is the intersection graph of a collection of subtrees of a tree. The polynomial solvability of the weighted clique, stable set, coloring, and clique covering problems was shown by GAVRIL (1972) and FRANK (1976) (here again Dirac's result is used). Also the recognition

<!-- page 293 -->

9.2 Clique Constraints and Perfect Graphs 281 

problem can be shown to be polynomially solvable with Dirac's result. For linear time algorithms - see LUEKER (1974), ROSE and TARJAN (1975), and ROSE, TARJAN and LUEKER (1976). Triangulated graphs include interval graphs. They also include **split graphs,** which are graphs whose node set is the union of a clique and a stable set. These graphs can be characterized by the property that they are triangulated and their complements are triangulated. 

**VI. Parity graphs, and their complements.** A graph is a **parity graph** if each odd circuit of length at least five has two crossing chords. The perfectness of this class of graphs was shown by E. Olaru - see SACHS (1970). The polynomial solvability of the weighted clique, stable set, coloring, and clique covering problems was shown by BURLET and UHRY (1982), who also proved the polynomial time solvability of the recognition problem for parity graphs. Clearly, parity graphs include bipartite graphs. They also include **line perfect** graphs (which are graphs _G_ for which the line graph _L(G)_ is perfect), since TROTTER (1977) showed that a graph is line perfect if and only if it does not contain an odd circuit of length larger than three. 

**VII. Gallai graphs, and their complements.** A graph is a **Gallai graph** (or _i-_ triangulated graph) if each odd circuit of length at least five has two noncrossing chords. The perfectness of this class of graphs was shown by GALLAI (1962). BURLET and FONLUPT (1984) gave combinatorial algorithms that solve the un­ weighted versions of the four basic problems in polynomial time, and they also showed that Gallai graphs can be recognized in polynomial time. The recognition problem was also solved by WHITESIDES (1984). Gallai graphs include bipartite graphs, interval graphs, line perfect graphs, and triangulated graphs. 

**VIII. Meyniel graphs, and their complements.** A graph is a **Meyniel graph** if each odd circuit of length at least five has two chords. The perfectness of this class of graphs was shown by MEYNIEL (1976). Again BURLET and FONLUPT (1984) found polynomial time combinatorial algorithms for the unweighted versions of all problems in question. Meyniel graphs include bipartite graphs, interval graphs, triangulated graphs, parity graphs, and Gallai graphs. 

**IX. Perfectly orderable graphs, and their complements.** A graph is a **perfectly orderable** graph if its edges can be oriented to obtain an acyclic directed graph _(V, A)_ with no induced subgraph isomorphic to ({t, w, _v, w_ }, { _(t,u),_ («, _v),_ (w, _v)_ }). The perfectness of perfectly orderable graphs was shown by CHVATAL (1984). The recognition problem for perfectly orderable graphs trivially is in _J^^,_ but no polynomial time algorithm for recognizing these graphs is known. Once an orientation with the above property is found, a maximum clique and a minimum coloring can be obtained by a greedy algorithm - see CHVATAL (1984). Combinatorial polynomial time algorithms for the problems in question are not known. Perfectly orderable graphs include bipartite graphs, interval graphs, complements of interval graphs, comparability graphs, triangulated graphs, and complements of triangulated graphs. CHVATAL, HOANG, MAHADEV and DE WERRA (1985) showed that a number of further classes of graphs are perfectly orderable. 

**X. Unimodular graphs, and their complements.** An undirected graph is **unimodular** if the matrix whose rows are the incidence vectors of its maximal cliques is

<!-- page 294 -->

282 Chapter 9. Stable Sets in Graphs 

totally unimodular. The perfectness of unimodular graphs follows from results of BERGE and LAS VERGNAS (1970). The perfectness of complements of unimodular graphs follows from the results of HOFFMAN and KRUSKAL (1956) on totally unimodular matrices. W. H. Cunningham (private communication) observed that the recognition problem for unimodular graphs can be solved in polynomial time using the algorithm of SEYMOUR (1980a) to recognize totally unimodular matrices. The stable set and clique cover problems for unimodular graphs can be written as explicit linear programs with totally unimodular matrix and therefore they are solvable by any linear programming algorithm. MAURRAS, TRUEMPER and AKGUL (1981) designed a special algorithm for such linear programs while Bland and Edmonds (unpublished) remarked that Seymour's decomposition of totally unimodular matrices yields a combinatorial algorithm for such LP's. The clique problem is trivial, since, by a result of HELLER (1957), there are at most (") maximal cliques. Also the coloring problem can be reduced to linear programs over totally unimodular matrices. Unimodular graphs include bipartite graphs and their line graphs, interval graphs, and the class of graphs which do not contain an odd circuit of length at least five, the complement of such a circuit, or a _K4 — e_ as an induced subgraph. 

**XI. Parthasarathy-Ravindra graphs, and their complements.** A graph is a **Parthasarathy-Ravindra graph** if it does not contain a claw, an odd circuit of length at least five, or the complement of such an odd circuit as an induced subgraph. Perfectness of these graphs was proved by PARTHASARATHY and RAVINDRA (1976). SBIHI (1978, 1980) and MINTY (1980) showed that the stable set problem can be solved in polynomial time for claw-free (not necessarily perfect) graphs (this class of graphs contains the line graphs, and thus the matching problem is included). Minty's algorithm extends to the weighted case. For Parthasarathy-Ravindra graphs polynomial time algorithms for the cardinality coloring problem resp. the weighted clique and weighted clique covering problems were given by Hsu (1981) resp. Hsu and NEMHAUSER (1981, 1982). Parthasarathy-Ravindra graphs can be recognized in polynomial time by a method of V. Chvatal and N. Sbihi (personal communication). This class of graphs includes line graphs of bipartite graphs and complements of bipartite graphs. 

**XII. Strongly perfect graphs, and their complements.** A graph is **strongly perfect** if every induced subgraph contains a stable set of nodes that meets all its (inclusionwise) maximal cliques. Perfectness of these graphs was observed by BERGE and DUCHET (1984) who also proved that the recognition problem for strongly perfect graphs is in _co-J^._ A polynomial time algorithm for recognizing these graphs is not known. Moreover, combinatorial polynomial time algorithms for the four optimization problems in question have not been found yet. The class of strongly perfect graphs contains Meyniel graphs, comparability graphs, and perfectly orderable graphs. 

**XIII. Weakly triangulated graphs.** A graph is **weakly triangulated** if it does neither contain a circuit of length at least five nor the complement of a circuit of length at least five as an induced subgraph. HAYWARD (1985) proved that weakly triangulated graphs are perfect. The recognition problem for weakly triangulated graphs is trivially in _o,o-Jf2P._ No polynomial time algorithm for the recognition

<!-- page 295 -->

9.2 Clique Constraints and Perfect Graphs 283 

problem, and no combinatorial polynomial time algorithm for any of the four optimization problems for weakly triangulated graphs is known. Triangulated graphs and their complements are weakly triangulated. 

**XIV. Quasi parity graphs, and their complements.** A graph is a **quasi parity** graph if every induced subgraph G' that is not a clique has two nodes that are not connected by a chordless path of odd length in G'. Perfectness of quasi parity graphs was shown by MEYNIEL (1985). Berge (personal communication) observed that this class of graphs can be enlarged by the graphs for which every induced subgraph _G_ with at least two nodes has the property that either _G_<sup>_f_</sup> or the complement of _G_<sup>_r_</sup> has two nodes that are not connected by a chordless path of odd length. The recognition problem for this class (resp. these two classes) of graphs is in co- _N&_ but is not known to be in _0>._ No combinatorial polynomial time algorithm for the four optimization problems is known. Quasi parity graphs include Meyniel graphs, and hence parity graphs and Gallai graphs. □ 

More information about perfect graphs and their properties can be found in GOLUMBIC (1980), LOVASZ (1983a), and the collection of papers BERGE and CHVATAL (1984). 

Now we continue our study of the inequality systems (9.1.1) and (9.2.1). Let _G = (V,E)_ be any graph. We set 

(9.2.7) QSTAB(G) _:={xeH_<sup>_y_</sup> _\x_ satisfies (9.1.1) and (9.2.1)}, 

and call it the **clique-constrained stable set polytope.** (In the literature QSTAB (G) is often called the "fractional stable set polytope".) The following immediate observation relates stable set properties of a graph G and its complement G : 

**(9.2.8) Proposition.** _The antiblocker of_ STAB(G) _is_ QSTAB(G), _and the antibiocker_ o/QSTAB(G) _is_ STAB(G). □ 

By analogy with the preceding section, one may expect that the optimization problem over QSTAB(G) is polynomially solvable. This expectation is even more justified since QSTAB(G) has nice and "easily recognizable" facets. However GROTSCHEL, LOVASZ and SCHRIJVER (1981) proved the following : 

**(9.2.9) Theorem.** _The optimization problem for_ QSTAB(G) _is Jf&-hard._ 

Although we usually do not prove J^-hardness results in this book, we sketch the proof of Theorem (9.2.9) because it makes use of the ellipsoid method. **Proof.** (Sketch). The optimization problem for QSTAB(G) is polynomially equiv­ alent to the optimization problem for its antiblocker (see Exercise (6.5.18)), which is just the polytope STAB(G). So this problem is equivalent to the stable set problem for G, which is ./T^-hard for general graphs. □ 

In the next section, however, we introduce an infinite class of valid inequalities for STAB(G) which includes the clique constraints (9.2.1) and for which the separation problem can be solved in polynomial time.

<!-- page 296 -->

284 Chapter 9. Stable Sets in Graphs 

###### **Antiblockers of Hypergraphs** 

Before doing this let us come back -just for a side remark - to an issue raised in Section 8.1. We have seen there how the notion of blocking hypergraphs and its relation to blocking polyhedra provides a common framework for quite a number of combinatorial optimization problems. We now introduce the analogous notion of antiblocking hypergraphs and relate it to antiblocking polyhedra. It will turn out that this is equivalent to the study of perfect graphs. These results are due to FULKERSON (1971, 1972). 

Given a hypergraph _H,_ its **antiblocker** _ABL(H)_ is the set of all inclusionwise maximal subsets of _UH_ that intersect each edge of _H_ in at most one element. So ABL(H) is a clutter. Define a graph _G(H)_ on the node set _UH_ by connecting two nodes if and only if they are contained in an edge of _H._ Then _ABL(H)_ is the collection of maximal stable sets of _G(H)._ In contrast to (8.1.1), which states that BL(BL(f/)) = _H_ holds for each clutter _H,_ there are clutters _H_ for which ABL(ABL(//)) ^ _H;_ e. g., take _H_ = {{1,2}, {2,3}, {1,3}}. In fact, ABL(ABL(//)) = _H_ if and only if _H_ is the clutter of all maximal stable sets of a graph. Such an _H_ is called a **conformal clutter.** In this case, ABL(H) is just the clutter of maximal cliques of the graph, i. e., the clutter of maximal stable sets of the complementary graph. Note that this complementary graph is just _G(H)._ 

In analogy to blocking theory we consider the antidominant in _JR^_<sup>_H_</sup> - see Section 0.1 - of incidence vectors of a clutter _H_ and denote it by admt(#), i. e., 



If _H_ is conformal then this is just the stable set polytope of the complement _G(H)_ of _G(H)._ Again valid inequalities for admt(i/) are 





The question when these inequalities suffice to describe admt(JJ) is completely answered by the following theorem which can easily be derived from the previous results on perfect graphs. 

- **(9.2.11) Theorem.** _For a clutter H the following are equivalent:_ (i) (9.2.10) _suffices to describe_ admt(H), _L e.,_ (9.2.10) _is TPL_ 

(ii) (9.2.10) _is TBI._ 

(iii) _H is conformal and G(H) is perfect_ 

- (iv) _The following system is TPI: xv >_ 0 _for all v_ e Uif, _x(F) <_ 1 _for all F eH._ 

- (v) _The system in_ (iv) _is TDI._ 



So the analogue of Lehman's theorem (8.1.5) holds even with dual integrality. The above shows that instead of antiblocking hypergraphs it suffices to study stable sets in graphs.

<!-- page 297 -->

**9.3 Orthonormal Representations 285** 

###### ***9.3 Orthonormal Representations** 

The approach described in this section is based on LOVASZ (1979). The extension to the weighted case and a discussion of its algorithmic implications can be found in GROTSCHEL, LOVASZ and SCHRIJVER (1981, 1984b, 1986). 

Let _G = {V,E)_ be a graph. An **orthonormal representation of** G is a sequence _(ui_ | _i e V)_ of | K | vectors _u\ e_ IR^, where _N_ is some positive integer, such that ||u2-|| = 1 for all _i e V_ and _ufuj_ = 0 for all pairs _ij_ of nonadjacent vertices. Trivially, every graph has an orthonormal representation (just take all the vectors u, mutually orthogonal in _'R_<sup>_v_</sup> _)._ Figure 9.3 shows a less trivial orthonormal representation of the pentagon C5 in 1R<sup>3</sup> . It is constructed as follows. Consider an umbrella with five ribs of unit length (representing the nodes of C5) and open it in such a way that nonadjacent ribs are orthogonal. Clearly, this can be achieved in 1R<sup>3</sup> and gives an orthonormal representation of the pentagon. The central handle (of unit length) is also shown. 

**Figure 9.3** 

Let _(ut \ i e V), ut e_ 1R , be any orthonormal representation of G and let _c e_ 1R<sup>N</sup> with ||c|| = 1. Then for any stable set _S_ c _v,_ the vectors w„ i e S , are mutually orthogonal and hence, 



Since X,-er (c^u,-)<sup>2</sup> *? = ZI6S (c<sup>r</sup> M/)<sup>2</sup> , we see that the inequality 



holds for the incidence vector _x_<sup>_S_</sup> £ _^_ °f<sup>a n v</sup> stable _S_ set of nodes of G. Thus, (9.3.2) is a valid inequality for STAB(G) for any orthonormal representation _(ui_ I _i e V)_ of G, where _u(_ **e** JR<sup>N</sup> , and any unit vector _c e_ IR<sup>N</sup> . We shall call (9.3.2) the **orthonormal representation constraints** for STAB(G). 

If _Q_ is any clique of G, we can define an orthonormal representation _(ut \ieV)_ as follows. Let _{ut_ | _i_ e _V \ Q}_ U {c} be mutually orthogonal unit vectors and set _Uj_ = _c_ for _j_ G _Q._ Then the constraint (9.3.2) is just the clique constraint (9.2.1)

<!-- page 298 -->

286 Chapter 9. Stable Sets in Graphs 

determined by _Q._ The orthonormal representation of C5 depicted in Figure 9.3, with _c_ pointing along its axis of symmetry, yields the inequality XieC5 4^x, < 1 or Xiec5 _Xi —_ v ^' w r n c r i *s n o t a s strong as the odd circuit constraint but is not implied by the clique constraints. For any graph _G = (V,E),_ set 

(9.3.3) TH(G) := { _x e_ R*<sup>7</sup> | _x >_ 0 and _x_ satisfies all orthonormal represen­ tation constraints (9.3.2) }. 

(TH comes from the function "#" to be studied below.) TH(G) is the intersection of infinitely many halfspaces, so TH(G) is a convex set. From the remarks above, it follows that 

(9.3.4) STAB(G) <= TH(G) c QSTAB(G). 

In general, TH(G) is not a poly tope. In fact, we will prove later that TH(G) is a poly tope if and only if G is perfect. The most important property of TH(G) - for our purposes - is that one can optimize any linear objective function over TH(G) in polynomial time. The algorithm to achieve this depends on a number of somewhat involved formulas for the maximum value of such an objective function. 

Given a graph G = _(V\E)_ and weights w e R+, we are going to study the value 



Let us (temporarily) introduce a number of further values (which eventually will all turn out to be equal to _Q(G,xv))._ 

Where (u, | _i_ e K), w, e R \ ranges over all orthonormal representations of G and _c e_ R<sup>N</sup> over all vectors of unit length, let 



The quotient in (9.3.6) has to be interpreted as follows. If w, = 0 then we take _Wi/(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> = 0, even if _c_<sup>_1_</sup> _ut =_ 0. If w, > 0 but _c_<sup>_T_</sup> _ut =_ 0 then we take _Wi/(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> _=_ -foo. For notational convenience we introduce a number of further sets associated with the graph _G = (V9E):_ 





Clearly, _Jt_ is a linear subspace of the space _£f_ of symmetric |F|x|K|-matrices, and _Jt_<sup>_1_</sup> _-_ is the orthogonal complement of _M_ in _9>._ For _w e_ R^, let moreover

<!-- page 299 -->

9.3 Orthonormal Representations 

287 

Define 



where A(D) denotes the largest eigenvalue of D, and 



Finally, let (#,- _\ i e V)_ with u, G JRN range over all orthonormal representations of the complementary graph G, and _d_ e JR<sup>N</sup> over all vectors of Euclidean norm 1; define 



We now show the following result. 





**Proof.** First we remark that the theorem trivially holds if w = 0. So we may assume w ^ 0. The proof will consist of showing _& <_ #i < #2 < #3 < #4 < & First we show 



Choose a vector _x_ e TH(G) that maximizes the linear objective function _w_<sup>_T_</sup> _x._ Let _(ut \ i e V)_ with u, e IR^ be any orthonormal representation of G and _c e_ 1R<sup>N</sup> any vector with ||c|| = 1. Then by (9.3.5) and (9.3.2) 



Here we have used the convention that if _c_<sup>_T_</sup> _Ui —_ 0, then _Wi/(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> _=_ +00 if _w(_ > 0, while _Wi/(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> = 0 if _wt =_ 0. By (9.3.6), this proves (9.3.13). Now we show 



Choose a matrix /I e .^f<sup>1</sup> , and set _t := A(A_ + W). (Note that r > 0 since _tv(A+W)_ = tr(PT) > 0.) Then the matrix _tl — A — W_ is positive semidefinite. And so by (0.1.4) we can write _tl - A_ - _W = X_<sup>_T_</sup> _X_ with some matrix _X e l^_<sup>_VxV_</sup> _._ Let

<!-- page 300 -->

288 Chapter 9. Stable Sets in Graphs 

x, e R<sup>K</sup> denote the column of _X_ corresponding to _i e V._ Then our definitions imply 



and 



Let _c e 1R_<sup>_V_</sup> be a vector with ||c|| = 1 and orthogonal to all _xi9 i e V_ (such a vector exists since _X_ is singular), and consider the vectors w, := >/w,y£c-hr~<sup>1/2</sup> x;. Then for each _i_ e K, we obtain from (9.3.15) 



and from (9.3.16) for any two nonadjacent nodes _ij,_ 



Hence (MZ- | _i e V)_ is an orthonormal representation of G, and so by (9.3.6) and the definition of w, 



Since this holds for each _A e Ji_<sup>_L_</sup> _,_ by (9.3.9) this proves (9.3.14). Next we show 



This relation is the heart of the proof; it provides the good characterization of _Q(G,w)_ by going from "min" to "max". By the definition of #3 := _S3(Gyw)_ in (9.3.10) the inequality 



is valid for all matrices _B e 3i C\ Jt._ But this can be viewed as a linear inequality for _B_ in the space _Sf,_ namely the inequality can be written as 



where "•" denotes the Euclidean inner product in _^R_<sup>_VxV_</sup> _,_ i. e., _A_ • _B_ = _tr(A_<sup>_T_</sup> _B)._ Note that _&_ and _Ji_ are cones. So _$)_ D _M_ is a cone, and recall that the cone polar to this cone in the linear space _Sf_ is _(9_ D _JK)°_ := _{A e Sf \ A_ • _B <_ 0 for all _B e @ C\ J?}._ Moreover, we know that (0 D ^ ) ° = ^° + ^ ° ; hence the inequality above gives

<!-- page 301 -->

9.3 Orthonormal Representations 289 

It is easy to see that _Q)° = —Q)_ and _Ji° = Jt_<sup>_L_</sup> _,_ and so we can write 



where _D e @_ and _—A e Ji_<sup>_L_</sup> _._ So #3 J — _(A_ + _W)_ is positive semidefinite, and hence #3 is not smaller than the largest eigenvalue of _A_ + _W._ Thus by definition (9.3.9), we have 



which proves (9.3.17). We now show 



Choose 5 e ^ n j such that _tr(B) =_ 1 and _w_<sup>_T_</sup> _Bw =_ S3(G,w) = : S3. Since _B_ is positive semidefinite, we can write it in the form _B = Y_<sup>_T_</sup> _Y_ with _Y el&_<sup>_VxV_</sup> _-_ see (0.1.4). Let _et_ e R<sup>r</sup> be the incidence vector of the singleton {*}, _i e V._ Then y, := _Yei_ is the i-th column of _Y_ . Let P := {i e K | _y\ ±_ 0} and set _vt_ := |r~y, for all _i e P._ Moreover, choose an orthonormal basis of (lin{t>, | _i e P})_<sup>_1_</sup> and let for each _i e V \P_ one of the elements of this basis represent _i;_ call this vector i?,-. Since _yfyj_ = _by =_ 0 for all _ij e V_ that are adjacent, we see that (i?,- | £ e K) is an orthonormal representation of G. Furthermore, _(Yw)_<sup>_T_</sup> _Yw_ = vv<sup>r</sup> 7<sup>r</sup> FW = W<sup>r</sup> 5w = S3 and hence _d_ := ~7r ^w is a vector of unit length. Moreover, for _i_ e _P_ , we have 



and so ||yi||d<sup>r</sup> Ui = -4=vv<sup>r</sup> Be, holds for all _i e V._ Hence 



Thus by the Cauchy-Schwarz inequality (0.1.26) and by (9.3.11) 



This proves (9.3.18).

<!-- page 302 -->

###### **290 Chapter 9. Stable Sets in Graphs** 

Finally, we prove 

(9.3.19) S4(G,w) _<$(G,w)_ . 

Choose an orthonormal representation _(it \ie V), vt e_ R<sup>N</sup> , of _G_ and a vector _d e_ R<sup>N</sup> , ||rf|| = 1, such that the maximum in the definition of _9t{G,_ w) is achieved - see (9.3.11). We claim that the vector ((d<sup>7</sup> ^,-)<sup>2</sup> _\ieV)_<sup>_T_</sup> belongs to TH(G). To see this, let _(ut_ | _i e_ K),u, e R<sup>N</sup> , be any orthonormal representation of G and _c e_ R<sup>N</sup> be any vector with unit length. We consider the matrices _u(oJ_ e R<sup>N x N</sup> . Note that these matrices are mutually orthogonal with respect to the inner product • in R<sup>N</sup> _*_<sup>_N_</sup> and have unit length, that is 



Similarly, the matrix _cd_<sup>_T_</sup> has unit length with respect to this inner product. Hence 



This shows that the vector _((d_<sup>_T_</sup> _Vi)_<sup>_2_</sup> _\ i e V)_<sup>_T_</sup> is in TH(G), and so 



by the definition of S(G, w) in (9.3.5). 

The inequalities (9.3.13), (9.3.14), (9.3.17), (9.3.18), and (9.3.19) immediately imply Theorem (9.3.12). □ 

**(9.3.20) Remarks,** (a) Since we have equality in all estimates (9.3.13), (9.3.14), (9.3.17), (9.3.18), and (9.3.19), it follows that the inequalities in their proofs must be tight, and this yields a number of further structural properties of optimal orthogonal representations and optimal matrices. In particular, equality in (9.3.14) implies that for every graph G and every weighting w : _V_ -* R+ there exists an orthonormal representation (u, | _i e V), ut_ e R<sup>N</sup> , of G and a vector _c e_ R<sup>N</sup> , ||c|| = 1, such that _9(G,w)(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> _= wt_ for all _i_ **e** _V._ 

(b) It is easy to see from the previous considerations - details will follow in Section 9.4 - that we have also obtained a lower bound on the weighted chromatic number of a graph, namely the following inequality holds 



In particular, we have 





The next lemma formulates a further property of orthonormal representations which will be needed in the sequel.

<!-- page 303 -->

**9.3 Orthonormal Representations 291** 

(9.3.21) Lemma. _Let_ (i;, _\ieV), vx_ e R<sup>N</sup> , _be an orthonormal representation of G and d e_ R<sup>N</sup> _with \\d\\_ = 1. _Let w_ : _V_ -> R+ _be any weighting of the nodes of G, and assume that_ 



_Then_ 



**Proof.** By (9.3.11) and (9.3.12) we have 



for all unit vectors _y s_ R<sup>N</sup> , and so by assumption, the left hand side is maximized by _y = d._ But the left hand side can be written as a quadratic form in _y_ as follows: 



and so its maximum over all vectors _y_ of unit length is attained when _y_ is an eigenvector of _^ieV w^vf,_ and the maximum value is the corresponding eigenvalue. Hence _d_ is an eigenvector of this matrix associated with the eigenvalue _$(G,w)._ This implies 



Let us mention some corollaries of Theorem (9.3.12). We will first show that there are a number of further ways to describe the convex set TH(G) defined in (9.3.3). 

(9.3.22) Corollary. _Each of the following expressions defines_ TH(G) _:_ 

(a) TH(G) = { _x_ e R^ | 3(G,x) < 1}; 



(c) TH(G) = { _((d_<sup>_T_</sup> _Vi)_<sup>_2_</sup> | _i_ e _V) \ where (vt \ i_ e _V), vt e_ R<sup>N</sup> , _is an orthonormal representation ofG and d e_ R<sup>N</sup> _satisfies \\d\\ =_ 1}. 

**Proof,** (a) follows if, using that S = #4 by Theorem (9.3.12), we substitute

<!-- page 304 -->

292 Chapter 9. Stable Sets in Graphs 

where (w, _\ i e V), Ui_ e R , is an orthonormal representation of G and _c_ e R , **Ml = l.** 

(b) Each _x e_ TH(G) satisfies _x_<sup>_T_</sup> _y < S(Gyy)_ by the definition of _9(G,y)_ in (9.3.5). On the other hand, setting for each orthonormal representation (w, | _i e V)_ and each vector _c_ with ||c|| = 1, y, := _(c_<sup>_T_</sup> _ut)_<sup>_2_</sup> and _y_ := (y, | _i e V),_ we conclude from (9.3.6) and (9.3.12) that _9(G,y) <_ 1. And thus the inequalities (9.3.2) are implied by the inequalities _x_<sup>_T_</sup> _y < 9(G,y)_ for all _y_ e R+. 

(c) In the proof of inequality (9.3.19) we have already shown that _{(d_<sup>_T_</sup> _Vi)_<sup>_2_</sup> | _is V)_ e TH(G) for each orthonormal representation (i?,) of G and each unit vector _d._ Conversely, let _x_ e TH(G). Then by (a) _t_ := _9(G,x) <_ 1. By Remark (9.3.20) (a), G has an orthonormal representation (u, | _i e_ K), u/ e R^, and there is a vector J e R<sup>N</sup> , _\\d\\_ = 1 such that _t(d_<sup>_T_</sup> _Vi)_<sup>_2_</sup> = x, for all _i e V._ Let <ii be a vector orthogonal to _d,_ and all t;,, i _e V_ (in any linear space containing R^) with _\\di_ || = 1, and set _d0_ := _y/i d+>/\- t dh_ Then ||d0|| = 1 and _(d^vt)_<sup>_2_</sup> _= t(d_<sup>_T_</sup> _vt)_<sup>_2_</sup> _= xt_ for all _i e V._ This proves (c). □ 

Combining definition (9.3.3) of TH(G) with (9.3.22) (c) we get as an immediate consequence: 

**(9.3.23) Corollary.** _The antiblocker_ o/TH(G) _is equal to_ TH(G). □ 

We have already mentioned that TH(G) is not a poly tope in general. We will now characterize its facets. 

**(9.3.24) Theorem.** _If an inequality defines a facet of_ TH(G), _then it is a positive multiple of one of the nonnegativity constraints_ (9.1.1) _or of one of the clique constraints_ (9.2.1). 

**Proof.** Suppose that _a_<sup>_T_</sup> _x < cc_ defines a facet of TH(G), and let _z_ be a point in the relative interior of _F := {xe_ TH(G) | _a_<sup>_T_</sup> _x_ = a}. Then either z,- = 0 for some z, or _3(G,z)_ = 1 by (9.3.22) (a). In the first case _a_<sup>_T_</sup> _x < cc_ is trivially equivalent to _xi >_ 0. So suppose that _$(G,z)_ = 1. Since _9 =_ S4 by Theorem (9.3.12), there exists an orthonormal representation (w,) of G and a unit vector _c_ such that 



Since by definition (9.3.3) the orthonormal representation constraint 



is satisfied by all _x_ e TH(G), it follows that (9.3.25) must be equivalent with _a_<sup>_T_</sup> _x <_ a, and hence we may assume that a = 1 and _ax_ = _(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> _._ We also see that

<!-- page 305 -->

9.3 Orthonormal Representations 293 

for all _x e F,_ and thus by Lemma (9.3.21) 



holds for all _x e F_ , in other words, 



for all; _e V._ Since _F_ is _(n—_ l)-dimensional, these equations must follow from the equation (9.3.26), and hence _Cj(c_<sup>_T_</sup> _Ui)_<sup>_2_</sup> _= {c_<sup>_T_</sup> _Ui)(ui)j_ for all _ij e V._ Hence for any _i e V_ such that _c_<sup>_1_</sup> _U[_ ^ 0 we have _(c_<sup>_T_</sup> _ut)c_ = w,-. Since ||w,|| = ||c|| = 1, this yields that _u-x = ±c._ Clearly, we may assume that M, = _c._ 

So we see that for each _i,_ either _c_<sup>_T_</sup> _ut_ = 0 or M,- = _c._ Set _Q_ := { _i e V \ ut_ = _c_ }. Then _Q_ is a complete subgraph, since for any two nodes _ij e Q, ufuj = c_<sup>_T_</sup> _c =_ 1 T^ 0. So (9.3.25) is just the clique inequality 



which proves the theorem. 



**(9.3.27) Corollary.** TH(G) _is a polytope if and only ifG is a perfect graph._ 

**Proof.** If _G_ is perfect then by definition STAB(G) = QSTAB(G). Thus by (9.3.4) STAB(G) = TH(G), which implies that TH(G) is a polytope. 

Conversely, suppose that TH(G) is a polytope. Then TH(G) is the solution set of all inequalities determining a facet of TH(G). By Theorem (9.3.24), all these inequalities are either nonnegativity constraints (9.1.1) or clique constraints (9.2.1), and so TH(G) = QSTAB(G). By Corollary (9.3.23) TH(G) = abl(TH(G)), and hence TH(G) is also a polytope. Using the same arguments as above we conclude_that TH(G) = QSTAB(G). But now STAB(G) = abl(QSTAB(G)) = abl(TH(G)) = TH(G) = QSTAB(G), and thus G is a perfect graph. □ 

Two immediate corollaries are the following: 





The theorems and corollaries above show that in spite of its complicated definition, TH(G) does have nice and useful properties. For our purposes the following property of TH(G) is the most important.

<!-- page 306 -->

**294 Chapter 9. Stable Sets in Graphs** 

**(9.3.30) Theorem.** _The weak optimization problem for_ TH(G) _is solvable in polynomial time._ 

It is necessary to restrict our attention to weak optimization, because TH(G) is not a polyhedron in general and so the results of Chapter 6 do not apply. To see an example, let G be the pentagon _C$_ and let _XQ_ E R<sup>5</sup> be the vector maximizing the linear objective function 1 = (l,l,l,l,l)<sup>r</sup> over TH(Cs). By symmetry, we may assume that x0 = _{t9t,t,t,t)_<sup>_T_</sup> for some _t_ > 0. So 



is valid for all _x e_ TH(G) and so the vector ^ i belongs to the antiblocker of TH(Cs). But C5 is self-complementary and hence ^ i e TH(Cs) by Corollary (9.3.23). Thus i<sup>r</sup> ( ^ i ) < 5f, whence _t >_ 4=. As remarked before, the orthonormal representation constraint derived from the orthonormal representation of C5 shown in Figure 9.3 reads £feCs _xt < V5._ This implies _t_ = 4=. So neither the maximizing vector nor the maximum value are rational. 

Another preliminary remark : it would not do much good to apply the optimization-separation equivalence at this point. In fact, the separation problem for TH(G) is equivalent to the violation problem for its antiblocker; but this is just TH(G), and so all we can achieve by this is to reduce the optimization (or violation) problem for TH(G) to the same problem for the complementary graph. 

**Proof of (9.3.30).** Since TH(G) is closed and convex, and it is trivial to find inscribed and circumscribed balls, it suffices to solve the weak validity problem. 

So let _c_<sup>_T_</sup> _x < y_ be any inequality, _c e <Q_<sup>_V_</sup> , _y e_ Q. If c, < 0 for some _i e V_ then clearly it suffices to check whether, dropping the Mh coordinate, the remaining inequality is valid for TH(G — _i)._ So we may assume that _c >_ 0. 

By the definition of 3, our task is done if we can compute _$(G,c)_ in polynomial time (in the sense of computing real numbers in polynomial time). For this, we can use formula (9.3.10): 

_3(G,c) = 93(G9c) = max{c_<sup>_T_</sup> _Bc \ B_ e _2_ fl _J(_ and tr(fl) = 1}, 

where _2_ and _Ji_ are the sets defined in (9.3.7). To see that this maximum is indeed computable in polynomial time, we apply Yudin and Nemirovskifs theorem (4.3.2). For this, consider the affine subspace 



and the set 

Jf := _Jtx_ D 0 . 

So we have S(G,c) = _max{c_<sup>_T_</sup> _Bc_ | _B e_ JT}. 

**Claim 1.** JT is convex. 

This follows since both _M\_ and _2_ are convex. 

**Claim 2.** Jf <=S(0,n).

<!-- page 307 -->

**9.3 Orthonormal Representations 295** 

Indeed, let _B_ = _(by) e_ Jf. Since _B_ is positive semidefinite, _bu >_ 0. Since _tvB_ = 1, we also have _bu <_ 1. Using that _B_ is positive semidefinite again, we have that _b„bjj — by >_ 0, and hence _\by\ < \fbubjj <_ 1. Hence ||#||max < «, and so by (0.1.24) _BeS(0,n)._ 

**Claim 3.** S (£/,£) f l ^ c j f . 

For, let 5 e ^ i be any symmetric matrix in _]&_<sup>_yxV_</sup> such that U/ — £ < £. Then by (0.1.25) the largest eigenvalue of £/ — i? is at most £. So the smallest eigenvalue of _B_ is at least 0. Thus by (0.1.4) _B e_ 0, and so _B_ e ® fl UfiTi = Jf. 

The first three claims show that Jf is a centered, well-bounded, convex body in ^ i . In what follows, we shall work in the space _Jt\._ (To be precise, we project **_Jt\_ (and** **_Jf)_ on the space R**<sup>**s**</sup> **where** **_S = {(ij)_ |** **_ij 4 E, i <j, (Uj)_ ^** **_(n,n)_ }.)** 

**Claim 4.** The weak membership problem for JT is solvable in polynomial time. 

All we have to do is to check whether a given symmetric matrix _B_ is positive semidefinite. There are various characterizations of positive semidefiniteness - see (0.1.4) - which can be used for the design of an efficient proof of this property. 

For instance, polynomial time algorithms can be obtained from Gaussian elimination and Cholesky decomposition. In Gaussian elimination we allow pivots on the main diagonal only; if the rank of the matrix is found and only positive pivots have been carried out, then the matrix is positive semidefinite. Cholesky decomposition can be used in a similar way. A further method is to compute the smallest eigenvalue A„; if _ln_ is nonnegative then the matrix is positive semidefinite. This algorithm may be fast in practice but it is not so easy to implement it in polynomial time. 

Let us describe in detail the algorithm based on Gaussian elimination - see Section 1.4. To check positive semidefiniteness we use criterion (0.1.4) (iv). So let _B_ = _(by)_ be a symmetric rational nxn-matrix. If _b\\ <_ 0 then _B_ is not positive semidefinite. If fcn = 0 but _bu_ ^ 0 for some 2 < _i < n_ then _B_ is not positive semidefinite (in fact, its principal submatrix [ ,<sup>n</sup> ,<sup>lf</sup> ) has determinant 

_—b\i <_ 0). _If b\\_ = 0 and also _bu =_ 0 for all i, then we can drop the first row and column and restrict our attention to the remaining (n — l)x(n— l)-matrix. If fen > 0 then pivot on _bu,_ i. e., consider the matrix _B' —_ (fej7)^=2 where _b[j_<sup>:</sup> = _by — j^bij._ Then _B_<sup>_f_</sup> is positive semidefinite if and only if _B_ is, and so again we have reduced our task to an _(n-l)x(n—_ 1) problem. 

It has to be checked, however, that the entries of the smaller matrices obtained this way do not grow too large, i. e., their encoding lengths remain bounded by the encoding length of _B._ This is easy to see, however, since these entries are subdeterminants of the original matrix _B -_ see the proof of Theorem (1.4.8). □ 

**(9.3.31) Remark.** One could also use formula (9.3.9) 

S(G, w) = min{ _\(A_ + _W) \ A_ **e** _Ji_<sup>_L_</sup> } 

to obtain #(G, w). Namely, A(^4 + _W)_ is a convex function of _A,_ and _A_ ranges through a linear space. So we obtain an unconstrained convex function minimiza­ tion problem. Using standard linear algebra, one can design an evaluation oracle

<!-- page 308 -->

###### **296 Chapter 9. Stable Sets in Graphs** 

for _A(A+ W)_ and also derive a bound _R_ on the Frobenius norm of the minimizing matrix. Then Theorem (4.3.13) can be applied to compute _Q(G,w)._ □ 

Corollary (9.3.27), Theorem (9.3.30), and Theorem (6.3.2) immediately give : 

**(9.3.32) Corollary.** _The weighted stable set problem for perfect graphs is solvable in polynomial time._ □ 

Trivially, we also obtain the following: 

**(9.3.33) Corollary.** _The weighted clique problem for perfect graphs is solvable in polynomial time._ □ 

###### ***9.4 Coloring Perfect Graphs** 

We shall now describe how the results of Section 9.3 can be used to solve further optimization problems for perfect graphs in polynomial time. Recall the following two problems. 

**(9.4.1) Minimum Weighted Coloring Problem.** _Given a graph G = (V\E) with node weights_ w : _V_ -► Z+, _find stable sets Su •■, Sk_ £ **_y_** _and nonnegative integers fa,_ ... _, fa such that for each node v e V the sum Y,i,VeS, fa *_<sup>_s not_</sup> _smaller than w(v) and such that fa +... + fa is as small as possible._ 

**(9.4.2) Minimum Weighted Clique Covering Problem.** _Given a graph G = {V,E) with node weights_ w : _V_ -> Z+, _find cliques_ Qi, _..., Qk_ £ _V and nonnegative integers_ Ai, _..., fa such that for each node v e V the sum_ S,>GQ, _fa *_<sup>_s n_</sup> _°t smaller than w(v) and such that fa_ + ... + _fa is as small as possible._ 

As before, we denote the optimum value of (9.4.1) by #(G, w) and the optimum value of (9.4.2) by _x{G,w)._ Clearly, the coloring problem (9.4.1) for G_is nothing but the clique covering problem (9.4.2) for the complementary graph G, and vice versa. Both problems are _jvW-hard_ for general graphs. We will now show that they are solvable in polynomial time for perfect graphs. It suffices to discuss problem (9.4.2). 

**(9.4.3) Theorem.** _There is an algorithm that solves the minimum weighted clique covering problem for perfect graphs in polynomial time._ 

**Proof.** An integer programming formulation of (9.4.2) can be given as follows.

<!-- page 309 -->

9.4 Coloring Perfect Graphs 297 



The linear program (9.4.4) without the integrality stipulation (iii) is the dual of the linear program 



where QSTAB(G) is the polytope defined by the nonnegativity and clique con­ straints - see (9.2.7). (By Theorem (9.2.9), problem (9.4.5) is ^T^-hard in general, hence even the LP-relaxation of (9.4.4) is >^-hard.) By (9.3.28) and (9.3.29) we have QSTAB(G) = STAB(G) = TH(G) if and only if G is perfect, and thus by (9.3.32), an optimum solution of (9.4.5) can be found in polynomial time if G is a perfect graph. 

Therefore, our general results of Chapter 6 imply that we can find an optimum solution of the linear program dual to (9.4.5) in polynomial time, and thus an optimum solution of (9.4.4) without the integrality condition (iii) can be computed in polynomial time, in case G is a perfect graph. But by Theorem (9.2.4), if G is a perfect graph, the integrality condition (iii) of (9.4.4) is superfluous, i. e., the linear program (9.4.4) (i), (ii) always has an optimum solution which is integral. Our method, however, for finding an optimum dual solution is only guaranteed to find a basic optimum solution, and since (9.4.4) without (iii) may have nonintegral basic optimum solutions (in addition to the integral ones) we are not sure that the general techniques solve (9.4.4). But in this special case it is possible to construct an integral optimum solution from a fractional one. This goes as follows. 

By finding a basic optimal solution of the LP-dual of (9.4.5) we obtain a basic optimum solution of (9.4.4) without (iii). It is a trivial matter to modify this solution such that it is optimal for 



Let Qi be any clique such that _XQ1_ > 0 in this optimum solution. Because of condition (i) of (9.4.6) we have _w(q) >_ 0 for all _q e Q\._ Moreover by complementary slackness, _Q\_ has a nonempty intersection with all stable sets _S_ e _V_ satisfying _w(S)_ = a(G,w). 

We define _w'(v)_ := _w(v)_ for all _v e_ F \ g i , and using the algorithm of Corollary (9.3.32), we compute a(G- _Qi,w_<sup>_f_</sup> _)._ We set 



Clearly, _HQX_ is a positive integer. Consider the new weighting

<!-- page 310 -->

**298 Chapter 9. Stable Sets in Graphs** 

By our choice of _\IQX_ we have _w\ >_ 0, and our construction yields 



To see that this equation holds, observe first that a(G, wi) > a(G, w) — _HQ^_ since there exists a stable set S with a(G, w) = _w(S) < w\(S) -\-^ <_ a(G, _w\)_ + _[XQV_ TO show the converse inequality, let S be any stable set satisfying u>i(S) = a(G, u>i). If _S HQi_ = 0 then a(G,wO = wi(S) = w'(S) < a(G-<2i,w') < a(G,w)-/x ei. If S fl 6i ^ 0 then a(G,wi) = w,(S) < _w(S) - fiQl <_ a(G,w) -^ G l . 

If wi ^ 0 we repeat this procedure, with w replaced by wj. 

This algorithm ends up with a list of cliques _Q\, ...,Qk_ and of positive integers _nQi,_ ..., _HQk_ such that 





Thus we have found an integral solution of (9.4.6) and hence a solution of (9.4.4). Clearly, each step of the iteration described above can be executed in polynomial time. To finish the running time analysis of our algorithm we prove the following: **Claim.** The vectors _y^\_ ..., _x_<sup>_Qk_</sup> are linearly independent. 

We show this by proving that for each i, 1 < _i < k,_ there exists a vector orthogonal to /<sup>G,+1</sup> , ..., _x_<sup>_Qk_</sup> but not to _x_<sup>_Qi_</sup> _-_ Let us denote the vector _w\_ defined in (9.4.7) in the i-th iteration of the algorithm by w„ _i_ = 1, ..., _k._ By the definition of _fiQt_ there are two cases. Either there is a node _q e Qt_ such that w,(g) = 0 or there exists a stable set _S_ c _V(G)\ Qi_ such that w,(S) = a(G,w;). In the first case, _wj(q)_ = 0 for all _i <j < k_ — 1 and hence _q 4 Qj+\>_ So _x^_ is orthogonal to _X_<sup>_Qi+l_</sup> _9_<sup>• • •, Xe* but not to</sup><sup>_xQl-_In the second case observe that - by construction</sup> - _S_ is a maximum weight stable set of G not only with respect to the weighting w, but also with respect to w,+i, ..., _Wk-\._ Hence by complementary slackness |5 fl _Qj+\_ | = 1 for _j_ = i, ..., fc — 1. If So is a maximum weight stable set of G with respect to the initial weighting w then _\SoC\Qj\_ = 1 for all;, and hence /<sup>5</sup> ° — _x_<sup>_s_</sup> is a vector orthogonal to #<sup>e,+1</sup> , ..., _x_<sup>_Qk_</sup> but not to /&. This proves the claim. 

It follows from our claim that _k < n,_ and hence the algorithm terminates in polynomial time. Moreover, the claim shows that /^,, ..., _\x§k_ yields a basic optimum dual solution of (9.4.5). □ 

Since the coloring problem (9.4.1) for a graph G is the clique covering problem (9.4.2) for the complementary graph G, and since a graph is perfect if and only if its complement is perfect we obtain : 

**(9.4.8) Corollary.** _There is an algorithm that solves the minimum weighted coloring problem for perfect graphs in polynomial time._ □

<!-- page 311 -->

###### ***9.5 More Algorithmic Results on Stable Sets** 

In this last section we survey some further classes of graphs for which the stable set problem can be solved in polynomial time. 

Given any class if of valid inequalities for STAB(G), we can consider the polyhedron 



and ask ourselves the question whether the optimization problem for _S£_ STAB(G) can be solved in polynomial time. By the general results of Chapters 4 and 6, this is equivalent to checking whether or not a given vector _y e_ IR+ belongs to if STAB(G), i. e., whether or not _y_ satisfies all the inequalities in if. If this problem can be solved in polynomial time, then the stable set problem can be solved in polynomial time for all graphs G such that if STAB(G) = STAB(G). Let us call a graph G imperfect if if STAB(G) = STAB(G). 

The significance of such a result depends on whether or not there are any interesting examples of if-perfect graphs. In Sections 9.1, 9.2, and 9.3 we have studied two classes _5£_ of valid inequalities for which such examples do exist. Here we shall mention some further classes for which the membership problem for J2<sup>7</sup> STAB(G) can be solved in polynomial time, even though we do not know really interesting classes of if-perfect graphs. 

As a first remark, note that if the membership problem is solvable for if i STAB(G) and _££2_ STAB(G) in polynomial time then it is also solvable for _&{_ STAB(G) (1 if2 STAB(G) = _(£>{_ U jSf 2) STAB(G). So we may take the nonnegativity constraints (9.1.1) and the odd circuit constraints (9.1.4) together with the orthonormal representation constraints (9.3.2) and obtain a convex set containing STAB(G) for which the optimization problem can be solved in polynomial time. The corresponding "perfect" graphs are defined by 

(9.5.2) TH(G) (1 CSTAB(G) = STAB(G) . 

It follows from Theorem (9.3.24) that this condition is equivalent to the following: 

###### (9.5.3) QSTAB(G) _C\_ CSTAB(G) = STAB(G) . 

Graphs satisfying (9.5.3) are called /i-perfect; these are those graphs for which the nonnegativity, clique, and odd circuit constraints suffice to describe STAB(G). Since every fc-perfect graph also satisfies (9.5.2), we obtain the following. 

**(9.5.4) Corollary.** _The stable set problem for h-perfect graphs can be solved in polynomial time._ □ 

We do not know any interesting classes of /i-perfect graphs that are neither perfect, nor f-perfect, nor combinations of these. But, of course, there are such graphs. For instance, the graph in Figure 9.4 is h-perfect but neither perfect nor t-perfect.

<!-- page 312 -->

**300 Chapter 9. Stable Sets in Graphs** 

**Figure 9.4** 

The **wheel constraints** for STAB(G) are determined by the **odd wheels** in G, i. e., induced subgraphs _G[W]_ of G containing a node w (the **center)** such that w is adjacent to all other nodes of _G[W]_ and _G[W] — w_ is an odd circuit. Figure 9.5 shows a wheel, where _G[W]_ — w is a 7-circuit. 

**Figure 9.5** 

Given such a subgraph GfW], where _\W\_ is even, we can write up the following **odd wheel constraint:** 



Note that (9.5.5) is stronger than the odd circuit constraint determined by _G[W]-w._ Let _Or_ denote the class of constraints (9.1.1), (9.1.2), (9.1.4), (9.5.5). Then we have

<!-- page 313 -->

**(9.5.6) Theorem.** _The strong separation (and the strong optimization) problem for iV_ STAB(G) _can be solved in polynomial time._ 

**Proof.** Let _y e_ **Q**<sup>**F**</sup> . We know that we can check in polynomial time whether _y_ satisfies the nonnegativity constraints (9.1.1), the edge constraints (9.1.2), and the odd circuit constraints (9.1.4). Suppose that we find that it does. Then define, for each node _w e V,_ a weighting of the edges spanned by the set T(w) of neighbors of w, by 

_lw(uv)_ := 1 — _yu_ — _yv — yw_ for all _uv_ **e** _E_ with _u,v e T(w)._ 

Since _y_ satisfies the odd circuit constraints, we know that _lw(uv) >_ 0. So for each node w _e V,_ we can find, by the algorithm solving problem (8.3.6), an odd circuit of (r(w),£(r(w))) with smallest /^-length. Suppose that we find this way an odd circuit (uo, ..., _U2k)_ with /^-length less than 1 — _y(w)._ This means 



and so 



Hence, _y_ violates an odd wheel constraint. Conversely, if for every w _e V_ every odd circuit in T(w) has /w-length at least 1 — y(w), then clearly _y_ e TTSTAB(G). □ 

It follows that the stable set problem can be solved in polynomial time for ^-perfect graphs. Unfortunately, we are not aware of any interesting examples of such graphs. 

There are further classes of inequalities known that are valid for STAB(G) or define facets - see for instance PADBERG (1973), NEMHAUSER and TROTTER (1974), or - for a survey - BALAS and PADBERG (1975). For most of these classes we do not know whether or not the associated separation problem can be solve in polynomial time. An example of such a class is the class of **odd antihole inequalities.** These are inequalities of the form _x(W) < 2_ where the subgraph of _G_ induced by _W_ is the complement of a chordless odd circuit of length at least five. 

The papers NEMHAUSER and TROTTER (1974) and PADBERG (1975) describe general methods - so-called lifting techniques - with which, for each induced subgraph _G_ of G, valid (or facet defining) inequalities for STAB(G') can be turned into valid (or facet defining) inequalities for STAB(G). (These methods apply to integral polyhedra in general.) In fact, the odd wheel constraints can be obtained from the odd circuit constraints with this lifting technique, and we are able to modify the trick described in the proof of Theorem (9.5.6) to solve the separation problem for further classes of lifted inequalities. Similarly, we can solve the separation problem for the separation problem for _S£_ STAB(G) if _S£_ consists of

<!-- page 314 -->

constraints derived from odd subdivisions of K4, or, more generally, from odd subdivisions of wheels. But a general theory of such classes of inequalities is not known. It is also an open question whether the more involved linear algebraic methods of Section 9.3 can be pushed any further. 

We conclude with some classes of graphs for which the stable set problem is polynomially solvable, although not directly by polyhedral methods. 

Since the stable set problem for the line graph of a graph is trivially equivalent to the matching problem for the original graph, it is solvable in polynomial time (see Section 7.3). MINTY (1980) and SBIHI (1978, 1980) extended this result to the stable set problem of claw-free graphs, i. e., graphs not containing a 3-star as an induced subgraph. (It is easy to see that every line graph is claw-free, but not vice versa.) Minty also solved the weighted version in polynomial time. However, in spite of considerable efforts, no decent system of inequalities describing STAB(G) for claw-free graphs is known - cf. GILES and TROTTER (1981). 

Let us remark that for some interesting classes of graphs, the number of all maximal stable sets is polynomial in _\V\,_ and all such sets can be actually listed in polynomial time : 

###### complements of triangulated graphs, complements of bipartite graphs, and complements of line-graphs 

are some examples. Now, if _G =_ (K, _E)_ is a graph whose nodes can be partitioned into two classes _V\_ and _V2_ such that both _G[V\]_ and _G[V{\_ belong to one of the classes above, then the stable set problem for _G_ is easily solved in polynomial time, by solving it for all bipartite graphs _G[S\_ US2I where 5, is a maximal stable **set in** **_G[Vi\._** 

One of the fastest branch and bound methods for the cardinality version of the stable set (resp. clique) problem in arbitrary graphs known to date is based on observations of this type. The algorithm is due to BALAS and Yu (1984). It iteratively generates maximal triangulated induced subgraphs or complements of these and heavily exploits the fact that maximum stable sets in such graphs can be computed in time linear in |F| + |£|. The algorithm terminates in polynomial time for instance for complements of triangulated graphs, but also for some classes of graphs that include some imperfect graphs. BALAS, CHVATAL and NESETRIL (1985) have modified and extended these ideas to obtain algorithms that solve the weighted stable set problem for several further classes of graphs in polynomial time. The common feature of these classes of graphs is that every stable set of any of these graphs is contained in some member of a polynomial-sized collection of induced subgraphs that are bipartite. 

Hsu, IKURA and NEMHAUSER (1981) showed that for each fixed _k_ the weighted stable set problem can be solved in polynomial time by enumerative methods if the longest odd cycle in the graph is bounded by _k._ 

It follows from the results of Chapter 6 that, for each of the classes of graphs mentioned above, the facets of STAB(G) can in a sense be described : we can decide in polynomial time whether or not a given inequality is valid for STAB(G), and also whether or not it determines a facet of STAB(G). Moreover, we can

<!-- page 315 -->

represent every valid inequality as a nonnegative combination of facet defining inequalities of STAB(G). We can also find, for any vector not in STAB(G), a facet separating it from STAB(G) in polynomial time. But of course, it would be interesting to find a direct description of STAB(G) by linear inequalities and then use this to solve the stable set problem. For none of the three classes of graphs mentioned above, such a description of STAB(G) is known.

<!-- page 316 -->

###### *** Chapter 10** 

### **Submodular Functions** 

The concept of a **submodular function** in discrete optimization appears to be in several respects analogous to that of a convex function in continuous optimiza­ tion. In many combinatorial theorems and problems, submodularity is involved, in one form or another, and submodularity often plays an essential role in a proof or an algorithm. Moreover, analogous to the fast methods for convex function minimization, it turns out that submodular functions can also be minimized fast, viz. in polynomial time. However, the only method known for this is, as yet, the ellipsoid method. 

Submodular functions were studied first in relation to matroids (RADO (1942), INGLETON (1959)) and lattices (DILWORTH (1944)). Its importance for optimiza­ tion was revealed by RADO (1957) and EDMONDS (1970), who proved several fundamental theorems and introduced the corresponding geometric concept of **polymatroid.** (The terminology is not uniform and alternative names have been proposed for submodular functions and polymatroids in the literature.) 

In this chapter we give a survey on submodular functions and polymatroids, and we discuss methods to handle associated algorithmic problems with the ellipsoid method. 

Let us remark that all polynomial time algorithms for "primal" problems presented in this chapter can be turned into strongly polynomial ones using the general theory developed in Section 6.6. Some difficulties arise in connection with minimizing a submodular function, but these can be overcome as will be explained. As usual, difficulties occur with "dual" problems. In some cases we will use ad hoc methods (based on making collections of sets "cross-free"), to turn the algorithms into strongly polynomial ones. 

###### ***10.1 Submodular Functions and Polymatroids** 

Let £ be a finite set. A function / : _2_<sup>_E_</sup> -► R is called **submodular** on _2_<sup>_E_</sup> if 

**(10.1.1)** **_f(S_ H** **_T)+f(S UT)< f(S)+f(T)_ for all** **_S9T ^ E._** 

The main question studied in this chapter is how to find the minimum of such a function. Let us describe some examples of submodular functions and illustrate that a variety of combinatorial optimization problems are special cases of submodular function minimization.

<!-- page 317 -->

**(10.1.2) Examples.** 

**I. Capacity of cuts.** Let _D = (V,A)9_ be a directed graph, and let _c_ : _A_ -> Q + be a "capacity" function. Choose _r,s e V,_ and let _E := V \ {r,s}._ Define, for _S_ ^ _E,_ 



i. e., let _f(S)_ be the capacity of the cut of _D_ determined by _S_ U {r}. Then / is submodular on 2<sup>£</sup> , as one easily checks. Minimizing / means finding a cut of minimum capacity separating _r_ and _s_ - see (8.3.8). 

**II. Number of neighbors.** Let _G = {V,E)_ be a bipartite graph, with color classes _S_ and _T._ Let _T(U)_ denote the set of neighbors of nodes in _U_ . Then the function |T((7)| is submodular on _2_<sup>_s_</sup> _,_ as can be easily seen. Hence so is the function 



Moreover, the minimum value of / is equal to the node covering number _z_ (G) which, by Konig's matching theorem (8.2.3), is equal to the matching number v(G). 

**III. Supply of neighbors.** Let _G = (V,E)_ be a bipartite graph with color classes _S_ and _T._ Let _b_ : _T_ -► <Q+ describe the "supply" available at node _t e T_ - cf. (8.2.11). Define, for _U_ **c** 5, 

###### **_f(U):=b(T(U)y_** 

Then / is a submodular function on _2_<sup>_s_</sup> _._ The value _f(U)_ may be interpreted as the maximum amount of goods the set _U_ can receive over the given edges of _G._ Let _d_ : _S_ -► Q+ describe the demand at node _s e S._ Recall that _d_ is called satisfiable if there exists a function _y_ : _E_ -► Q + such that 





By Theorem (8.2.15), a vector _d_ is satisfiable if and only if 



These inequalities can be tested by minimizing the submodular function 



**IV. Rank function of a matroid.** Let _M = (E, J)_ be a matroid, with rank function r. Then r is a submodular function - see (7.5.10). Recall that the convex hull IND(M) of the incidence vectors of the independent sets in _M_ is given by the inequalities (7.5.13) and (7.5.14):

<!-- page 318 -->

Given a vector _y_ e Q<sup>£</sup> we want to check whether _y_ is in IND(M). Checking the nonnegativity constraints is trivial. To check the "rank inequalities", note that the function 



is submodular. We want to know whether the minimum value of _f_ is nonnegative. If we can find the minimum value of _f_ we are done. 

**V. Mixed rank function of two matroids.** Let _M\_ = _(E,J\)_ and _M2 = {E,J2)_ be matroids with rank functions _r\_ and r2, respectively. Since both _r\_ and _r2_ are submodular, also the function / : _2_<sup>_E_</sup> -► _Z+_ defined by 



is submodular. A theorem of EDMONDS (1970) - see Corollary (7.5.17) - states that the minimum value of / is equal to the maximum cardinality of a set in **y i n** **_J2._ □** 

Two polyhedra can be associated with a submodular function / : 2<sup>£</sup> -> R in a natural way: 



The polytope (10.1.3) is called the **polymatroid** _Pf_ associated with /, while the polyhedron (10.1.4) we call the **extended polymatroid** _EPf_ associated with /. Note that _EPf +_ 0 iff /(0) > 0, whereas _Pj +_ 0 iff _f>_ 0. 

Optimizing linear objective functions over extended polymatroids is an easy task. It can be done by a natural extension of the greedy algorithm (7.5.11) which can be formalized as follows. Let _X_ £ R" and _c e_ Q". Let us order the coordinates of _c_ so that _c\ > c2 >_ ... > _cn._ Find successively 





So x* = (xj, ..., _x*n)_<sup>_T_</sup> is in _X,_ if it exists. We say that the **greedy algorithm works** for _c_ if for every nonincreasing ordering of the components of _c_ the maxima in (10.1.5) exist and the vector x* thus obtained maximizes the linear objective function _c_<sup>_T_</sup> _x_ over _X._ The following result is due to EDMONDS (1970). 

**(10.1.6) Theorem.** _Let X =£_ 0 _be a down-monotone polyhedron in_ R<sup>n</sup> . _Then the greedy algorithm works for every_ c e Q!J if and only ifX is an extended polymatroid._ D

<!-- page 319 -->

10.1 Submodular Functions and Polymatroids 307 

An equivalent version of this theorem characterizes polymatroids among down-monotone sets in R+ by the greedy algorithm. 

Let _X = EPf_ be an extended polymatroid associated with the submodular function / : _2_<sup>_E_</sup> -» R. Then the maxima in (10.1.5) can easily be computed by the following formulas. Let _c_ e Q^, and let us order the elements of _E = {e\,_ ..., _en]_ so that _c(e\)_ > ... > _c(en)._ Then 



defines a vertex x* of £P/ maximizing _c_<sup>_T_</sup> _x_ over £P/. (This can be proved using the submodularity of /.) The maximum value is given by 







Another way to state this formula is the following. First note that every nonzero vector _c_ e R+ can be written uniquely as 



such that _kt >_ 0 and 0 ^ _T\_ <= _T2_ c ... c _Tk_ c £. Then 



This shows in particular that 



This formula proves that the extended polymatroid _EPf_ uniquely determines /, except for /(0). 

The situation is somewhat more complicated for polymatroids, since in that case the formulas (10.1.7) only apply if/is monotone (i. e., _S_ c _T_ c £ => /(S) < **_AT))._** 

It is easy to monotonize any submodular function / by defining 



Then / mon is again submodular, and we obviously have

<!-- page 320 -->

So every polymatroid can be defined by a monotone submodular function. If _Pf j=_ 0 then this monotone submodular function is uniquely determined by P/, except on 0, by the formula 

/mon(S) := _max{x(S)_ | _x e P,}_ for 0 _+ S_ c _E._ 

By formula (10.1.10) the function / may be viewed as an extension of / to R+. In fact, (10.1.10) defines an extension of any set function / : _2_<sup>_E_</sup> _->_ IR to a function / : R+ —► R. If / is submodular then / is convex since, by definition (10.1.8), it is the value function of a linear program. It is not difficult to show conversely that if / i s convex then / is submodular. 

It follows from formula (10.1.7) that if / is an integer valued submodular set function then all vertices of _EPf_ are integral. It is easy to derive from this that all vertices of _Pf_ are integral. EDMONDS (1970) proved the following much deeper result. 

**(10.1.13) Theorem.** / / / _and g are integer valued submodular functions on the same ground set then all vertices of Pf C\ Pg as well as all vertices ofEPf_ D _EPg are integral_ D 

This theorem contains a large number of integrality results in polyhedral combinatorics. In particular it generalizes the matroid intersection theorem (7.5.16). 

###### ***10.2 Algorithms for Polymatroids and Submodular Functions** 

Now we come to the algorithmic aspects of the structures introduced in Section 10.1. Since all problems we encounter will concern submodular functions, we start with the discussion of how such a function / : _2_<sup>_E_</sup> _->_ R is given. If / were given by an explicit table of all subsets _S_ of _E_ together with the values /(5), the question of minimizing the function in polynomial time would become trivial. Similarly to the case of matroids - see Section 7.5 - we assume that the function / is given by an oracle returning _f(S)_ for each query _S ^ E._ Note that for each of the examples (10.1.2), realizations of the oracles can be designed easily whose running time is polynomial in the "natural" encoding lengths of the structures involved. In the examples involving matroids we assume that the matroids are given by an independence oracle or equivalently by a rank oracle. It follows from our General Assumption (1.2.1) on oracles that with the oracle we know an upper bound /? on the encoding lengths of its outputs. Therefore, we can define the encoding length (/) of a submodular function / on _2_<sup>_E_</sup> as follows: 

**_(J):=\E\+p._** 

Let us start with problems concerning polymatroids.

<!-- page 321 -->

**(10.2.1) Optimization over Extended Polymatroids.** _Given a submodular function f_ : _2_<sup>_E_</sup> -► Q _(by an oracle) and a vector c_ e Q+, _find a vector x_ e _EPf maximizing_ **_T C_**<sup>**_1_**</sup> **_X._** 

This problem is clearly solvable in oracle-polynomial time by the greedy algorithm (10.1.7). While this problem is trivial, it is somewhat surprising that the following one can only be solved in oracle-polynomial time by the ellipsoid method - as yet. 

**(10.2.2) Optimization over Polymatroids.** _Given a submodular function f_ : _2_<sup>_E_</sup> —► Q _and a vector c e_ Q<sup>£</sup> , _find a vector x e Pf maximizing c_<sup>_T_</sup> _x._ 

We may restrict our attention to the case when _c >_ 0 since the variables _xe_ with _ce <_ 0 can be set to zero. By our remark after Theorem (10.1.6) the greedy algorithm (10.1.5) can still be used to find this optimum. However, formulas (10.1.7) only yield the greedy solution if / i s monotone. If/is not monotone, then it is not known (without the ellipsoid method) how to perform the first iteration of the greedy algorithm (10.1.5), namely to maximize _x\_ over _Pf._ Even the nonemptiness problem for P/, i. e., deciding whether or not / > 0, is not known to be solvable by a combinatorial polynomial time algorithm. Equivalently, there is no fast combinatorial way known to compute the monotonization / mon (10.1.12) from /. On the other hand, as 

(10.2.3) _Pf=EPfm&l_ 

and as we can optimize both over _EPf_ and over IR+ in oracle-polynomial time, we can also optimize over _Pf_ in oracle-polynomial time by Exercise (6.5.18). Consider now the integral version of problem (10.2.1). 

**(10.2.4) Integral Optimization over Extended Polymatroids.** _Given a submodular function f_ : _2_<sup>_E_</sup> -► Q _and a vector c_ e Q<sup>£</sup> , _find an integral vector z e EPf maximizing c_<sup>_T_</sup> _z over the integral vectors in EPf._ 

If/is integral valued, then Problem (10.2.4) is trivial as each vertex of _EPf_ is integral. In general, however, (10.2.4) is not solvable in oracle-polynomial time, even if we restrict ourselves to monotone half-integral valued functions / such that _f(S) < \S\_ for all _S_ £ _E._ Indeed, this special case is equivalent to the matroid matching (or "matroid parity") problem - see JENSEN and KORTE (1981), LOVASZ (1980). 

**(10.2.5) Separation from Extended Polymatroids.** _Given a submodular function f_ : _2_<sup>_E_</sup> -► Q _and a vector y_ e Q<sup>£</sup> , _decide whether y e EPf, and ify is not, find a setS ^E such that y(S) > f(S)._ 

By the equivalence of optimization and separation, this problem can be solved in oracle-polynomial time since the optimization problem for extended polymatroids can be solved in oracle-polynomial time. There is no combinatorial polynomial time algorithm for solving problem (10.2.5) known. 

By the intersection formula (10.2.3), we can also solve the separation problem for polymatroids _Pf_ in oracle-polynomial time. Again, there is no combinatorial

<!-- page 322 -->

polynomial time algorithm for this problem known, but for the special case where the submodular function / i s the rank function of a matroid, CUNNINGHAM (1984) has designed a combinatorial separation algorithm for _Pf._ 

**(10.2.6) Optimization over Intersections of Extended Polymatroids.** _Given two submodular functions f,g_ : _2_<sup>_E_</sup> —► Q _and a vector c e_ Q<sup>£</sup> , _find a vertex x of EPf_ fl _EPg maximizing c_<sup>_T_</sup> _x._ 

Since we can optimize over _EPf_ and _EPg_ in oracle-polynomial time we can also solve (10.2.6) in oracle-polynomial time by Exercise (6.5.18). Edmonds' theorem (10.1.13) implies that if / and g are integral valued then the optimum vertex of _EPf_ fl _EPg_ is an integral vector. Optimization over the intersection of three or more extended polymatroids can also be carried out in oracle-polynomial time. However, in this case the optimum vertex may not be integral even if the submodular functions involved are integer valued. In fact, to find an integral vector that maximizes a linear objective function over the integral vectors in the intersection of three matroid polytopes is J^-hard. Similarly as in the previous chapters it is also of interest to look for optimum dual or optimum integral dual solutions to linear programs over _Pf, EPf,_ and intersections of such polyhedra. We will treat these questions in the next section in a more general setting. Now we come to what is perhaps the most important algorithmic problem on submodular functions. 

**(10.2.7) Submodular Function Minimization.** _Given a submodular function f_ : 2<sup>£</sup> -> Q, _find a set S ^ E minimizing f._ 

Our preparations allow three ways of attack on this problem. First note that the separation of the zero vector from _EPf_ is equivalent to deciding whether / > 0 and finding a set _S_ c _E_ with _f(S) <_ 0, if any such set exists. Since we can decide similarly whether the submodular function / minus a constant is nonnegative, we can find by binary search the minimum value /i of / (using the fact that this value _\i_ has encoding length at most /?) and also a minimizing set S. 

The second approach uses the extension function / defined in (10.1.8) - see also (10.1.10). By replacing / by /—/(0) we may assume that _f(0)_ = 0. Then the following identity holds: 

(10.2.8) min{/(x) | 0 < _x <_ 1} = min{/(S) | S c £ } . 

Moreover, if x* minimizes /(x), and if we write _x* = Aix_<sup>_Tl_</sup> _+ ••• + hx_<sup>_Tk_</sup> a s m (10.1.9), then each of the sets _T\_ minimizes /. Namely, as _f(S)_ = _f(x_<sup>_s_</sup> _)_ we have min{/(x) | 0 < x < 1} < min{/(S) | _S_ **c** £} = : _^_ On the other hand 



since ||x*||oo < 1 and _\i <_ 0. So it suffices to minimize / over the unit cube. But / is polyhedral and computable in oracle-polynomial time, so this can be done in oracle-polynomial time by Theorem (6.5.19).

<!-- page 323 -->

Note that none of the two algorithms presented above is strongly polynomial: The first uses binary search over the range of /, while the second calls the algorithm of Theorem (6.5.19) which cannot be turned into a strongly polynomial one. 

However, we will now describe a third method to minimize a submodular function / which is strongly polynomial. Let _F_ c ]R<sup>£</sup> denote the set of vectors in the unit hypercube minimizing /. By the remark above, _F_ is a nonempty polytope with {0, l}-vertices. So the vertex-complexity of _F_ is at most _2\E\._ Now we design a separation algorithm for _F_ in the sense of Remark (6.4.11). 

Let a vector _y_ e Q<sup>E</sup> be given. If _y_ has a component that is larger than 1 or smaller than 0, then (strong) separation is trivial. If 0 < _y <_ 1, then we order the elements of _E = {e\,_ ••.,£«} such that _y{e\) > y(e2) > ._ .. > _y(en)_ and compute the vector _x*_ given by formula (10.1.7). So _x*_ maximizes _y_<sup>_T_</sup> _x_ over the extended polymatroid _EPf._ Moreover, _x*_ can be viewed as a subgradient of / at v. For, by the definition of / and _x*_ we have _y_<sup>_T_</sup> _x* = f(y)9 x_<sup>_T_</sup> _x* < f(x)_ for all _x_ in the unit hypercube, and thus for all these vectors _x_ 



In particular, if _x_ e _F_ then _f(y) > f(x)_ and so 



and if _y 4 F_ then _f(y) > f(_<sup>_x_</sup> _)_ a n d so (x*)rx < _(x*)Ty._ This proves that the vector _x*_ has the properties required in Remark (6.4.11). And thus we can solve the strong nonemptiness problem for _F_ in oracle-polynomial time. By Theorem (6.6.5), this algorithm can be turned into a strongly polynomial one. In fact, a more careful analysis shows that it is already strongly polynomial. 

There is no combinatorial algorithm known that minimizes a submodular function in polynomial time; although for the case where / is an integral submodular function, CUNNINGHAM (1985) has given a combinatorial algorithm that is polynomial in _\E\_ + 2^ (a so-called pseudo-polynomial algorithm). Cunning­ ham's algorithm, for instance, finds a minimum of the submodular function defined in Example (10.1.2) V. (matroid intersection) in polynomial time. 

At first sight the problem of maximizing a submodular function would seem analogous. However, this problem is much more difficult; it contains ^in­ complete special cases like the max-cut problem, and it is easy to show that it cannot be solved in oracle-polynomial time. For a discussion of some approxima­ tion schemes as well as some special cases when it can be solved in polynomial time, we refer to LOVASZ (1983b) and NEMHAUSER and WOLSEY (1981). 

###### **Packing Bases of a Matroid** 

We finish this section by studying the problem of packing bases of a matroid, which applies, e. g., to the problems (8.4.26) and (8.4.27) on packing spanning trees in an undirected graph. Let _M_ = _(E,J)_ be a matroid, with rank function r. Consider the polyhedron _P_ in R<sup>£</sup> determined by the following linear inequalities:

<!-- page 324 -->

So _P_ is equal to the blocking polyhedron of the convex hull of the incidence vector of bases of M. This convex hull itself is a face of the matroid polytope IND(M) of _M_ defined in Section 7.5. 

Hence bl(P) is equal to the dominant of the incidence vectors of bases of M, which is determined by the following linear inequalities: 



(It is not difficult to derive this from the fact that the extended polymatroid _EPj_ has integral vertices only, where / is the submodular function defined by _f(S) := r(E\S)-r(E).)_ 

Hence _P_ is equal to the dominant of the vectors 



for _S_ c _E_ with _r(E \S) < r(E)._ In particular, for _c e Z+,_ the minimum value of _c_<sup>_T_</sup> _x_ over _P_ is equal to 



By linear programming duality this minimum value is equal to 



The maximum value of (10.2.11) can be considered as the maximum size of a fractional packing of bases, subject to _c._ 

It was shown by EDMONDS (1965C) that, if we add to (10.2.11) the condition 

(10.2.12) _XB_ integer for all bases _B_ of M, 

then the maximum value of (10.2.11) might go down, but by less than 1. That is, the maximum value of the integer linear program (10.2.11), (10.2.12) is equal to the lower integer part of the maximum value of the linear program (10.2.11). Since the LP-maximum is equal to (10.2.10), it is not difficult to see that this statement is equivalent to the following theorem of EDMONDS (1965C). 

**(10.2.13) Theorem.** _The maximum number of pairwise disjoint bases in M_ = (£, _J) is equal to_

<!-- page 325 -->

10.3 Submodular Functions on Lattice and other Families 313 

Although this theorem seems to cover the case _c =_ **i** only, the case of arbitrary _c_ e _Z+_ can be derived by the following "multiplication". Replace each _e e E_ by _ce_ "copies" _e\, ...9eCe_ and, for _E := [jeeE{_<sup>_e_</sup> _^_ • • ><sup>_e_</sup> _<--e}i_ define a collection _J_ of subsets of £ by: 



Then (£,«/) is a matroid, and a maximum packing of bases in (£,,/) corresponds to an optimum solution of the integer LP (10.2.11) with (10.2.12). 

EDMONDS (1965c) also gave an oracle-polynomial time algorithm for finding a maximum packing of bases as required in (10.2.13). As a special case this gives a polynomial time algorithm for the spanning tree packing problem (8.4.26). 

We cannot obtain an oracle-polynomial time algorithm for the capacitated case (i. e., the integer LP (10.2.11) with (10.2.12)) from the uncapacitated case by the above "multiplication". However, we can proceed as follows. First solve the linear program (10.2.11), with the method of Theorem (6.5.14). This can be done in oracle-polynomial time, since the separation problem for polyhedra _P_ determined by (10.2.9) is solvable in oracle-polynomial time (by the greedy algorithm). This gives bases _B\,_ ..., _Bn_ and rationals ABP ..., AB„ > 0, so that _n < \E\9_ forming an optimum solution for the LP (10.2.11) (with _Is_ •'= 0 if _B 4 {Bu_ • • • 5 _Bn})'_ Hence, setting 



the _X_<sup>_r_</sup> _B_<sup>form an optimum solution for the linear program (10.2.11), with</sup><sup>_c_replaced</sup> by _c_<sup>_r_</sup> _._ Now _Y.eeE_<sup>_c_</sup> _'e ^ \E\ - n < \E\_<sup>_2_</sup> _._ We can multiply each _e_ e _E_ by _c'e_ copies _eu_ ■-., _ec'e,_ as we explained above, to obtain the matroid (£,«/). We can find a maximum packing of bases in _(E,J)_ with Edmonds' algorithm. This gives an optimum solution _iiB_ for the integer LP (10.2.11) with (10.2.12), where _c_ is replaced by _c'._ Then _[XB\ + [IB_ form an optimum solution for the integer LP (10.2.11) with (10.2.12), for the original objective function _c._ 

As a special case, we have a polynomial time algorithm for the capacitated spanning tree packing problem (8.4.27). 

###### ***10.3 Submodular Functions on Lattice, Intersecting, and Crossing Families** 

We now extend the results of Sections 10.1 and 10.2 to submodular functions of a more general type. Let £ be a finite set. A nonempty collection # of subsets of _E_ is called a **lattice family** or a **ring family** on _E_ if 

**(10.3.1)** **_S,Te<£_ =>** **_SHTeW_ and** **_SUTe <€._**

<!-- page 326 -->

An important class of lattice families comes from posets. An **ideal** of a partially ordered set (P,<) is a subset _I of P_ such that if x _e I_ and y _< x_ then _y e I._ The ideals of a poset form a lattice family. Conversely, every lattice family can be derived from a poset by duplicating elements and adding dummy elements. More precisely, every lattice family ^ on a finite set _E_ can be described by a digraph as follows. Let 



_A<t_ := _{(ij) eE xE\_ for each _T e % ifieT_ then; _e T}._ 

So _(E,A<#)_ is a digraph. 

**(10.3.3) Proposition.** _The lattice family <£ is determined by E, R<$, U<#, and A<#. In fact, T e %> if and only if_ 

(10.3.4) _Rq^T <^U<$ and there is no (ij) e A% with i e TJ_ **_i_** _T._ 

**Proof.** Every _T e%>_ satisfies (10.3.4) by the definitions in (10.3.2). Conversely, let _T_ satisfy (10.3.4). The definition of _A<$_ implies that for each pair _i e T, j $ T_ there exists a set _Ty_ in ^ with _i e Ty_ and _j & Ty._ If _T =_ 0 then _R<#_ = 0, and hence _T_ e _%>_ as _R%_ = _f)Se&S_ belongs to # (since ^ is a lattice family). Similarly, if _T = E,_ then _T_ **e** *. So we may assume that **r** ^ 0 and T _+ E._ Now for each _i_ in J" we know that _Tt := f]j^T Ty e_<sup>_c_</sup> _€._ Note that _i e Tx_ c 7\ Therefore, _T_ = y f e r T, belongs to *. D 

The structures defined in (10.3.2) yield an encoding of a lattice family # whose space requirements are polynomial in _\E\_ only. From this encoding it is easy to decide whether a set belongs to # or not. From now on we assume that every lattice family is given this way. For our purposes we may also assume without loss of generality that _R<$_ = 0 and _U<g_ = £, so # is just given by the digraph _(E,Av)._ 

A lattice family # gives rise to a closure operator on _<&_ defined for every _X_ <= U#: 

(10.3.5) _X :=Ci{S e<£\X_ <= s}. 

So .Y is the smallest set in # containing X as a subset. Note that _X_ can easily be determined from the digraph _(E,A<$): X_ is the union of _X_ with the set of all nodes _j e E_ that can be reached from some node _i e X_ by an arc. 

A function / : # -> R is called **submodular** (on the lattice family #) if 

(10.3.6) /(S fl _T)_ + /(S U T ) < /(S) + / ( r ) for all _S,Te<$._ Every submodular function defined on a lattice family ^ on £ can be extended to a submodular function / o n 2<sup>£</sup> by the formula 



where X is a sufficiently large constant (e. g., X := 2^ suffices, where j? is an upper bound on _(f(X))_ for all _X_ c £). It is easy to see that (10.3.7) defines a submodular function on _2_<sup>_E_</sup> _._

<!-- page 327 -->

10.3 Submodular Functions on Lattice and other Families 315 

**(10.3.8) Minimization of a Submodular Function on a Lattice Family.** _Given a lattice family <€ on E by the encoding_ (10.3.2) _and a submodular function f on <% by an oracle, find a set T e%> such that f(T) is as small as possible._ 

Using the previous discussion, this problem is easily reduced to the problem of minimizing a submodular function defined on all subsets. It suffices to observe that the function ^defined in (10.3.7) has the same minimizing sets and the same minimum value as / and that the additional computations (calculating _X_ and _f(X))_ can be carried out in time oracle-polynomial in _(f)_ and _\A<#\._ So (10.3.8) can be solved in oracle-polynomial time. 

This result can be extended to more general structures. A family # of subsets of _E_ is called: 

(10.3.9) an **intersecting family** if 

S , r e # , S n 7 V 0 => _SOT e<£,SUT eW,_ 

a **crossing family** if 

_S,TeW,Sr)Tj=QySUT^E_ => _S HT eV,S \J T e<g._ 

So each lattice family is an intersecting family, and each intersecting family is a crossing family. If we have a crossing family #, then those members of _<&_ missing a given element _e e E_ form an intersecting family. If we have an intersecting family # then those members of # containing a given element _e e E_ form a lattice family. The complements of the members of a crossing family form another crossing family. 

A trivial example of an intersecting family is the family of nonempty subsets of a set _E._ The family of all nonempty proper subsets of _E_ forms a crossing family. If _G_ is any graph then those node sets 0 _¥" W 4" V{G)_ for which _8{W)_ is a minimum cardinality cut form a crossing family. If _D_ is any digraph and r G K(D), then those node sets 0 _+ W_ £ _V{D) \ {r}_ for which _d~{W)_ is a minimum cardinality r-cut form an intersecting family. 

As is the case for lattice families, also crossing families have a compact specification: For any # c 2<sup>£</sup> , and any pair _ij_ e _E_ set: 



It is easy to see that ^ is a crossing family if and only if ## is a lattice family for each pair _ij_ G _E._ By specifying each _%j_ by _R<gij9_ £/#,., _A<#.]_ (like in (10.3.2)), by Proposition (10.3.3), we can describe # in space bounded by a polynomial in |£|. (Note that we should tell separately whether 0 belongs to # and whether _E_ belongs to #, as they do not belong to any ##.) 

Let / : # -» R. If # is an intersecting family, then / is called **submodular on intersecting pairs** if 



for all 5, _T_ in _<€_ with _S_ fl _T ±_ 0. If « is a crossing family, then / is called **submodular on crossing pairs** if this inequality holds for all 5, _T_ in # with s n r ^ 0 , _SUT^E._

<!-- page 328 -->

**(10.3.11) Minimization of a Submodular Function on a Crossing Family.** _Given a crossing family <£ (by R^ijf U^ijf A^ for all ij e E, and by V_ H _{Q9E}), and a function f_ : ^ -► Q _submodular on crossing pairs (by an oracle), find a set T e <& such that f(T) is as small as possible._ 

The problem of minimizing a submodular function on a lattice family is of course a special case of (10.3.11). We now show that (10.3.11) can be solved in polynomial time. In fact, it is easily reduced to the case of lattice families. For each pair _ij e E_ we set _fy := f \ <&$._ For each pair _ij,_ the function /y is a submodular function on the lattice family #,y. So we can find a set _Ttj_ in #,y minimizing _fy_ in oracle-polynomial time. Now, over all pairs _ij,_ we determine _Tij_ with _f(Tij)_ minimal. We compare this value with /(0), (if _Qetf)_ and _f(E)_ (if _E e_<sup>_(_</sup> _€)._ This yields the minimum of /. 

Just as we have extended the notion of a submodular function on _2_<sup>_E_</sup> to more general set systems we will now generalize polymatroids and results about these in a similar way. Let # **c** _2_<sup>_E_</sup> be an intersecting family and / : ^ -> Q submodular on intersecting pairs of #. We define the **polymatroid** **_Pf(^)_** and the **extended polymatroid** _EPf {%?)_ **corresponding to** / as follows: 



Now there are the following fundamental integrality results, due to EDMONDS (1970) and EDMONDS and GILES (1977), generalizing Theorem (10.1.13). Let ^i and ^2 be intersecting families, and let _f\_ : _<%\_ -> Q and _f2 :_ #2 _~*_ Q be submodular on intersecting pairs. Let _l,u_ e (RU {±oo})<sup>E</sup> . Consider the system of linear inequalities for vectors _x_ e R<sup>£</sup> : 



**(10.3.14) Polymatroid Intersection Theorem.** _Assume that for a given objective function c_<sup>_T_</sup> _x, c_ e Q<sup>£</sup> , _the maximization problem over_ (10.3.13) _has an optimum solution. If lf u, f\, and fi in_ (10.3.13) _are integral (allowing infinity for I and u) then this maximization problem has an integral optimum solution. Ifc is integral then the dual problem has an integral optimum solution._ □ 

Note that the polyhedra _Pf(<g)_ and _EPf(^)_ - see (10.3.12) - can also be defined for a submodular function / : _<€_ -► Q, where ^ is a crossing family. But it turns out that even for the case of a single integral submodular function / : # -► Z, ^ a crossing family, the polyhedra _Pf {<$)_ and _EPf \_<sup>_c_</sup> _£)_ may have nonintegral vertices. Consider for instance the crossing family _<€_ consisting of all 2-element subsets of a 3-element set and the function / assigning the value 1 to each of these sets. Then the vector _{\,\,\)_<sup>_T_</sup> is a vertex of both _Pf(%>)_ and _EPf^€)._ This shows in particular that Theorem (10.3.14) does not extend to crossing families.

<!-- page 329 -->

The first part of Theorem (10.3.14) states that _EPfl(<gx)_ fl _EPf2(<g2)_ H _B_ has integral vertices, for each "integral box" _B_ = _{x_ | / < _x < u)._ The second part states that the system (10.3.13) is totally dual integral for all /, u, in other words (10.3.13) (ii), (iii) is "box-TDI". 

As each intersecting family is a crossing family, and as we can minimize submodular functions on crossing families (see the remarks after (10.3.11)), we can solve the separation problem for _EPfl(%>\)_ (and a given vector _y e d^)_ in oracle-polynomial time, since it amounts to minimizing the function _f\_ : _^\ —>_ Q, where _f\{T)_ := _f\(T) —y(T)_ for all _T e_ #i, which is submodular on intersecting pairs. This observation also applies to _EPf^i)._ The strong separation problem for the box _B_ is trivial; we just check the upper and lower bounds. Hence we can solve the strong separation problem for _EPf{(%>\)_ fl _EPSl^€i)_ H _B._ Therefore, by Exercise (6.5.18), also the strong optimization problem for _EPfi {_<sup>_(_</sup> _$\)ftEPf2(_<sup>_(_</sup> _$2)^B_ is polynomially solvable. That is, any linear program over (10.3.13) is solvable in oracle-polynomial time. 

If _fu f2,_ /, _u_ are integer-valued and the solution set of (10.3.13) has a vertex, then by finding an optimum vertex solution we will automatically get an integral optimum solution. Since we have allowed infinite components for / and w, it may happen that the solution set of (10.3.13) has no vertices. Then we can find an integer optimum solution as follows. Let _x*_ be any optimum solution obtained by maximizing _c_<sup>_T_</sup> _x_ over (10.3.13). Then _x*_ is also an optimum solution after intersecting the feasible region with the box 



For the new linear program we can find an optimum solution _x*_ that is a vertex of _EPfl(<gi)_ (1 _EPf2(^2)_ fl _B_<sup>_f_</sup> (by Exercise (6.5.18)). Clearly, x* is again an optimum solution of the original linear program. By Theorem (10.3.14), this vertex is integral. 

It is less direct to find an integral dual optimum solution, if the objective vector _c_ is integral. Finding this is based not only on the ellipsoid method, but also on a variant of an "uncrossing" technique. With the ellipsoid method we can find in polynomial time an optimum solution for the dual problem: 



such that at most _\E\_ of the components of _y_<sup>_l_</sup> and _y_<sup>_2_</sup> are strictly positive. 

We will now modify the vector _y_<sup>_x_</sup> so that the corresponding collection #"i := _{T_ G _<#i_ | _y_<sup>_{_</sup> _T_<sup>_>_0} is</sup><sup>**laminar,**i. e., if 5,</sup><sup>_T_e</sup><sup>_&\_and</sup><sup>_S_fl</sup><sup>_T +_0</sup> then r c 5 or 5 £ T. Define, for the current vector _y\_

<!-- page 330 -->

318 Chapter 10. Submodular Functions 

and for each _e e E_ : 



Now we easily find sets _T{, ...,Tk_ such that 0 ^ _Tx_ c _T2_ c= ... <= _Tk_ and 

for certain _Xu_ . . . , ^ > 0. For each _i =_ 1, ...,/c, let Cn, ...,C iri be the components of the hypergraph 



(Recall that the components of a hypergraph _H_ are the equivalence classes with respect to the following equivalence relation: for two nodes _u,v_ of _H_ we set _u ~ v_ :<=> 3 edges _E\, ._ .., _Ek_ of _H_ with £, fl _Ei+\ ±_ 0, _i_ = 1, ..., _k_ — 1 and u e Ei, i; e £/<.) 

- Note that for each _e e Th_ we have _Re_ c j ; . Namely, suppose / ^ 7J. Then 

- d/ < dg, and hence _e e T, f& T for_ some _T e ^\._ Therefore, / ^ Ke. Now we claim: 



The fact that the collection in (i) is laminar follows easily from the way of constructing the _Cy._ Also the fact that the _y_<sup>_l_</sup> _T_<sup>give again a feasible solution</sup> follows easily, as: 

Next observe that each Cy- arises from sets in _&\_ by making intersections and unions of intersecting pairs of sets. Hence each Cy belongs to _%>\._ Moreover, if _x*_ is an optimum primal solution, then x*(Cy-) = /i(Cy) for each Cy, as ,f i c {J G ^i | _x*(T)_ = /i(r)}, and as the latter set is closed under taking intersections and unions of intersecting pairs. Therefore, by complementary slackness, the _y_<sup>_l_</sup> _T_<sup>give again an optimum solution. So we may assume that</sup><sup>_3F_</sup> _X_<sup>is</sup> laminar. 

Similarly we can transform _y\_ so that the collection J<sup>5</sup> ^ •= _{T_ e #2 I _y\ >_ 0} is laminar. Thus, the minimum value of (10.3.15) is equal to the minimum value of:

<!-- page 331 -->

As both _$F\_ and _<Fi_ are laminar, the constraint matrix in (10.3.17) is totally unimodular. Therefore we can find an integral optimum solution for (10.3.17) in polynomial time - see Section 7.1. Extending this solution appropriately with 0's, we obtain an integral optimum solution for the original minimization problem (10.3.15). This argument also yields a proof of the Edmonds-Giles theorem (10.3.14). 

So we have the following conclusion. 

**(10.3.18) Theorem,** _(a) For any integer-valued functions f\, fi, I, u (allowing infinity for I and u) and for any rational vector c, the integer linear program_ max{c<sup>r</sup> x | x _satisfies_ (10.3.13) _and_ x _integral} can be solved in oracle-polynomial time._ 

_(b) For any rational-valued functions f\, f2, I, u (allowing infinity for I and u) and for any integral vector c, the dual of the linear program_ max{c<sup>r</sup> x | x _satisfies_ (10.3.13)} _can be solved in integers in oracle-polynomial time._ □ 

We describe two consequences of this result. Let # c _2_<sup>_E_</sup> be an intersecting family, and let / : _%>_ —> Q be submodular on intersecting pairs. Define ^ and / : # - Q b y 

(10.3.19) t : = { r c £ | J c a n b e partitioned into sets _Tu ...,Tte<g}, f(T):=mm{f(Tl) + ... + f(Tt)\t>0;Tu ._ .., _Tt_ e<^\{0} 

form a partition of _T}._ 

As a degenerate case, this definition gives that 0 e t and _f(0)_ = 0. It can be shown that # is a lattice family, and that / i s submodular (on all pairs of #). In fact, # is the smallest lattice family containing #, and / is the unique maximal submodular function g o n f such that g(0) = 0 and _g(T) < f(T)_ for all _T_ in _<€ \_ {0}. (That is, if _h_ is submodular on #, _h(0) =_ 0 and _h(T) < f(T)_ for all _T e <€ \_ {0}, then _h(T) < f(T)_ for all _T_ in **f** .) Note that 

_Rv = Q, U%=[JU%), A% = {(iJ)eExE\%=0}. ijeE_ 

So the compact encoding for the lattice family # can be derived easily from that for the intersecting family<sup>_(_</sup> _€._ Now we have: 

**(10.3.20) Corollary.** _For any intersecting family <&_ c _2_<sup>_E_</sup> _(given by the rep­ resentation scheme described before), any function f : <& -+_ Q _submodular on intersecting pairs (given by an oracle), and any given set T e %>, one can determine the value f(T) defined in_ (10.3.19) _in oracle-polynomial time._ 

**Proof.** Clearly # \ {0} is an intersecting family, and so by Theorem (10.3.18) we can find in oracle-polynomial time an integral optimum solution for

<!-- page 332 -->

It follows that _ys =_ 0 or 1 for all _S,_ and that if _T\,_ . _._ ., _Tk_ are the sets _S_ with _ys_ = 1 then these sets partition _T_ and _f(T)_ = _f(T\)_ +... + _f(Tk)_ holds. □ 

A special case of (10.3.19) is the following. Let # c 2<sup>£</sup> be an intersecting family. Let / : # —► Q be submodular on intersecting pairs. Let g : _<€_ -> Q be defined by 



Trivially, g is again submodular on intersecting pairs. The function g, derived from g as defined in (10.3.19), is called the **Dilworth truncation** of/. In particular, if ^ = 2<sup>£</sup> , then g is the maximal submodular function _h_ : _2_<sup>_E_</sup> -* dj such that fc(0) = 0 and fc(r) < _f(T) -_ 1 for all _T ±_ 0. 

**(10.3.21) Corollary.** For a/?y _intersecting family <$_ c 2<sup>£</sup> ^g/Ve/2 fty fAe repre- _sentation scheme described before), any function f_ : ^ —► Q _submodular on intersecting pairs (given by an oracle), and any given set T in %?, one can deter­ mine h(T) in oracle-polynomial time, where h denotes the Dilworth truncation off._ □ 

The following construction of EDMONDS and GILES (1977) brings together flows (discussed in Sections 7.1 and 8.3) and submodular functions. Let _D = (V,A)_ be a directed graph. Recall that for _W_ e _v, S_<sup>_+_</sup> _(W) (S~(W))_ denotes the set of arcs in _A_ leaving _W_ (entering _W)._ Let ^ be a crossing family of subsets of _V,_ and let / : # -> Q be submodular on crossing pairs. Let /, w, _c e_ (Q U {±00})^, and consider the linear program 



A solution of this linear program is called a **submodular circulation.** If ^ = _{{v}_ | 1? e _V}_ and / = 0, then we get just the circulations of a digraph - see (8.3.27). The following was shown by Edmonds and Giles: 

**(10.3.23) Theorem.** _Suppose that program_ (10.3.22) _has an optimum solution. Iff, I, and u are integral, then_ (10.3.22) _has an integral optimum solution. Ifc is integral, then the dual of_ (10.3.22) _has an integral optimum solution._ □ 

The first assertion here means that each minimal face of the feasible region of (10.3.22) contains an integral point. So, if this feasible region has a vertex, all vertices are integral. The second assertion says that the inequality system (10.3.22) is box-TDI.

<!-- page 333 -->

10.3 Submodular Functions on Lattice and other Families 321 

Edmonds and Giles' result contains several other results as special cases. It contains the Polymatroid Intersection Theorem (10.3.14), by taking 

(10.3.24) _V :={he\eeE}U{te\ee_ £}, _A_ := _{(te,he)_ | _e e E},_ 

where, for each _e e E,_ the _he_ and _te_ are new nodes. Moreover, # is the collection of all subsets _W_ of _V_ such that 



and / : # -* Q is defined by 



Then ^ is a crossing family and / is submodular on crossing pairs. By identifying every arc _{te,he)_ e _A_ with its corresponding element _e e E_ we see that the inequalities in (10.3.22) are equivalent to those in (10.3.13). Thus, Theorem (10.3.14) is a special case of Theorem (10.3.23). In particular, the matroid intersection theorem (7.5.16) is a special case. 

As remarked before, another special case of (10.3.22) is the minimum-cost circulation problem (8.3.27), and hence so is the min-cost flow problem. 

A further special case is the Lucchesi-Younger theorem (8.4.32). This is the case where, for a given digraph _D = (V,A),_ 



For these data, Theorem (10.3.23) is equivalent to the Lucchesi-Younger theorem: the maximum number of pairwise disjoint dicuts in a digraph is equal to the minimum number of arcs intersecting all dicuts (i. e., the minimum cardinality of a dijoin). 

**(10.3.28) Theorem.** _The submodular circulation problem_ (10.3.22) _can be solved in oracle-polynomial time. If f, I, u are integral, one can find an integral optimum solution in oracle-polynomial time. If c is integral, one can find an integral optimum dual solution in oracle-polynomial time._ 

**Proof.** Again, we can solve (10.3.22) in oracle-polynomial time, as the separation problem for the feasible region can be solved in oracle-polynomial time: checking (10.3.22) (ii) is easy, while checking (10.3.22) (i) means checking whether, for a given j / e d ^ , the submodular function g : # -► Q on the crossing family # defined by 



is nonnegative. This can be done by the method described after (10.3.11).

<!-- page 334 -->

Suppose now that /, /, _u_ are integral. Let _x*_ be a (possibly fractional) optimum solution. Next, find a vertex as optimum solution of problem (10.3.22) with _1(a)_ replaced by |_**(<sup>a</sup> )J<sup>a n</sup> d _u(a)_ replaced by |V(a)]. By the Edmonds-Giles theorem, this vertex is integral, and one easily checks that it also is an optimum solution of the original problem (10.3.22). 

To prove the last assertion of the theorem, we use the familiar uncrossing technique. It will, however, be quite tricky to guarantee the polynomiality of the procedure. Let us start with the following lemma. For any collection J* of subsets of a set F, let cr(^) denote the smallest crossing family on _V_ containing 

**(10.3.30) Lemma.** _There exists a polynomial time algorithm for the following problem: given a finite set V, subsets U\, ••-, Ut of V, rationals Xu_ ..., _Xt >_ 0, _and a subset TofV such that there exists a rational \i with_ 



_find sets Vu ...,VP in CT({UU_ ..., _Ut}) so that_ 

(10.3.32) j ^<sup>1</sup> + . . . + / ' = X<sup>r</sup> + vl 

_for some integer_ v. 

**Proof.** We describe the algorithm. Set # := _cv({U\,_ ..., _Ut})._ For each _v e T,_ let _Rv :=n{Ui\v€Ui}._ 

From (10.3.31) we know _v e Rv_ ^ _T._ Let _Du_ • • •, _Ds_ be the components of the hypergraph _{Rv_ | _v e T}._ So the sets _Du -^Ds_ partition _T._ For each 7 = 1, ..., _s_ and for each _u $ Dj,_ let 



One easily checks that _Eju_ belongs to #, and that _Dj_ c _Eju._ For; = 1, ..., s, let 



be the components of the hypergraph _{V\Eju\ u£ Dj}._ Then (10.3.33) partitions _V \Dj,_ and each _V_ \ C,/ belongs to<sup>_c_</sup> _€._ Moreover, 

Hence 



for some integer v. So we have found sets and a number as required.

<!-- page 335 -->

We continue with the proof of Theorem (10.3.28). With the ellipsoid method we can find in oracle-polynomial time an optimum solution _z,w,y_ for the dual problem of (10.3.22): 



such that at most _\A\_ of the components of _y_ are strictly positive. 

We will now replace the vector _y_ by a vector _y_ so that z, w, _y_ again forms an optimum solution for (10.3.34), and so that the collection _&_ := _{W_ ^ _V \ yw_ > **0} is cross-free,** i. e., _ifU,We&_ then _wnu=0orWUU = V or W^U or U ^W._ 

Let J* := {W | _yw_ > 0}. We first determine sets _Tu ..., Tm_ and A l5..., Am > 0 with 



so that _T\ ■=> T2 =>...=> Tm._ By applying Lemma (10.3.30) to J,, = _{v e V \ (Live* y»X_<sup>_W_</sup> _)v_ > Ai +... + /l/}, we can find for each _i_ = 1,..., m, sets K/9..., K^ in cr(J*) so that 

for some vf. Hence, if we write _V{\ ...,Vp\, V{2,_ ..., _V{"9_ ..., _V£_ as W l9..., JFp (note that this sequence can contain repeated sets), then 



Now if there are _ij_ so that **_Wt_** and _Wj_ **cross** (i. **e.,** **_Wt_** fW;- ^ **0** and _Wx \JW-,±V_ and ^ £ **JK;** and **J*;** £ ^ ) , we can replace ^ and _Wj_ by W,n W) and _WiUWj._ Then (10.3.36) is maintained, Xf=i l^il does<sup>n o t</sup> change, and Xf=1 l^il<sup>2</sup> increases. 

Thus, after a polynomial number of applications of this uncrossing technique we find cross-free _W\9...9 Wp e_ cr(J^) satisfying (10.3.36). Since _cr({W\9...9 WP}) = {WU...9WP}9_ by applying Lemma (10.3.30) to _Tt = {v e V \ (X^_<sup>_1_</sup> + ... + _x^_<sup>_p_</sup> _)v >_ i + (vi + ... + _vm)}_ we can find, for each _i =_ 1,..., m, sets **_U[9...9U_**<sup>**_l_**</sup> **_qi_**<sup>**_m{W_**</sup> **_{9_**<sup>**_..._**</sup> **_9_**<sup>**_W_**</sup> **_p_**<sup>**_}_**</sup> such that 



for some K,-. Hence by (10.3.35),

<!-- page 336 -->

Therefore, 



for each _ae A._ Hence, by defining 



for W e #, we obtain a feasible solution z, w,y for (10.3.34) so that _{W \ yw >_ 0} is cross-free (as it is a subcollection of {f?^,..., _Wp})._ Moreover, as each _Wt_ belongs to c r ^ ) , we know that z, w, y again satisfies the complementary slackness conditions (0.1.50): 



for all _U_ with y^ > 0 and any primal optimum solution _x*_ (as (10.3.37) holds for each _U_ in #", and as (10.3.37) is maintained under intersecting and joining crossing pairs of sets). 

Defining _& := {W \ yw >_ 0}, it follows that the minimum value of (10.3.34) is equal to the minimum value of: 



As ^ is cross-free, the constraint matrix in (10.3.38) is totally unimodular. Therefore we can find an integral optimum solution for (10.3.38) in oraclepolynomial time. Extending this solution appropriately with O's, we obtain an integral optimum solution for the original minimization problem (10.3.34). □ 

There are several further theorems with a content related to the EdmondsGiles theorem (e. g., results on "kernel systems" of FRANK (1979), "polymatroid network flows" of HASSIN (1978) and LAWLER and MARTEL (1982), "generalized polymatroids" of FRANK (1984)). These can be treated algorithmically along similar lines as in Theorem (10.3.28) - see SCHRIJVER (1984) for a survey.

<!-- page 337 -->

###### *** 10.4 Odd Submodular Function Minimization and Extensions** 

We showed in Section 7.3 that the separation problem for the perfect matching polytope is equivalent to 

(10.4.1) _mm{c{S(W))_ | _W_ c _V,\W\_ odd}, 

for some undirected graph _G = (V,E)_ with _\V\_ even and some function _c_ : _E_ -» Q+, that is, to finding a minimum-capacity odd cut. This problem is, as we saw, indeed polynomially solvable. Since the minimum cut problem is a special case of the submodular function minimization problem - cf. (10.1.2) I. - the question arises whether we can generalize this "odd variant" to arbitrary submodular functions. So the question is: can we solve, for any given submodular function _f_ : _2_<sup>_E_</sup> _-+_ Q, the problem 

(10.4.2) min{/(S) | _S_ c _E, \S_ | odd} 

in polynomial time? In this section we shall see that this is indeed the case. 

More generally, consider the following. Let £ be a finite set, and let ^ be a lattice family on _E._ Let ^ be a subcollection of _<&_ satisfying the following condition for all _S, T ^E:_ 

- (10.4.3) If three of the sets _S,T,S nT,SUT_ belong to _<€ \ <3,_ then also the fourth belongs to # \ ^. 

Note that for any lattice family #, the collection ^ := _{S e %?_ | _\S\_ odd} satisfies (10.4.3). More generally, for any _a,b_ e Z, the collection _9_ := _{S e % \ \S\_ # _a(modb)}_ satisfies (10.4.3). Another example is obtained if ^ is any subcollection of # such that # \ ^ is an antichain (i. e., no two sets in # \ ^ are contained in each other). 

Let us consider another, similar condition: 

(10.4.4) If _S e 9_ and _T e % \ $_ then _SnTe& or SUTe<#._ 

The relation between (10.4.3) and (10.4.4) is the following. 

**(10.4.5) Lemma,** (a) (10.4.3) _implies_ (10.4.4). 

(b) _If<g = 2_<sup>_E_</sup> _and_ 0,£ _4<§ then_ (10.4.4) _implies_ (10.4.3). 

**Proof,** (a) Suppose that _S e &_ and I e ^ \ i Then, since ^ is a lattice family, i. e., # is closed under union and intersection, we have that _S_ U _T, S C\ T e_<sup>_c_</sup> _€._ If both _SUT, SC\T e<g\y_ then exactly three of the sets S, _T, S_ U 7\ and _S_ H _T_ belong to _<€ \ <$,_ which contradicts (10.4.3). So at least one of _S_ U _T_ and _S f) T_ must belong to ^. 

(b) Suppose three of the sets 5, 7\ _S_ U _T,_ and _S_ H _T_ belong to ^ \ ^; we show that so does the fourth. There are essentially two cases to consider. 

_Case 1. S_ U 7\ _S_ n 7\ and _S_ belong to * \ #. Then r **e** # would immediately contradict (10.4.4). 

_Case 2._ S, _T,_ and (say) SH7<sup>1</sup> belong to _<€\<§._ Consider f : = T U ( £ \ _S ) ._ Since S G ^ \ ^ 5 n r = S n r € ^ \ ^ a n d S u r = £ € ^ \ ^ w e have by (10.4.4) that r _e <g\9._ But also r _n(SUT)_ = 7 € tf\SF and _T'U(SUT) = Ee <K\99_ and hence again by (10.4.4), _SUT £<g\&._ □

<!-- page 338 -->

Now We will prove that if _9_ satisfies (10.4.3), then we can minimize in polynomial time any function /, submodular on ^, over sets in _9._ We assume - as before - that the lattice family # c _2_<sup>_E_</sup> is given by the structure (10.3.2), that / is given by an oracle and that we know an upper bound _ft_ on the encoding lengths of the outputs of this oracle. Moreover, _9_ is also given by a membership oracle: we can give any set _S_ to the oracle, and it answers whether _S_ belongs to _9_ or not. Let us mention as a side remark that, for any oracle-algorithm for the minimization of a submodular function over set-systems _9_ satisfying (10.4.4), there are instances forcing the algorithm to call the oracle for _9_ an exponential number of times - see GROTSCHEL, LOVASZ and SCHRIJVER (1984C). 

**(10.4.6) Theorem.** _For any_<sup>_<_</sup> _€, <§, f,_ /? _(given as described above), where 9 satisfies_ (10.4.3), _one can find a set T e % with f(T) =_ min{/(5) _\ S e 9} in oracle-polynomial time._ 

Proof. I. We may assume that _E_ e #, since those elements of _E_ not contained in the unique largest member of # (and hence in any member of #) can be deleted. We may even assume that # = _2_<sup>_E_</sup> _._ Namely, let, for each _X_ ^ _E, X_ denote the unique smallest member of # containing _X._ Set 

_B:= 2?_ 

(so _\f(X)\ < B_ for all _X_ c #) and define a setfunction g on _2_<sup>_E_</sup> by 



Then g is obviously submodular, and _g(X) = f(X)_ holds for every _X e_<sup>_c_</sup> _€._ Furthermore, define ^ 0 := # U (2<sup>£</sup> \ *). Then, since _2_<sup>_E_</sup> _\ 90 = % \ 9,_ (10.4.3) is fulfilled with _2_<sup>_E_</sup> in place of # and _&o_ in place of _9._ By the definition of _B, g(X) > f(Y)_ for a n y l c £ and any _Y e <£,_ unless _X_ = _X,_ i. e., _X e V._ Hence, if _9^0_ 

_min{g(X)_ | _X e 90}_ = min{g(X) | I e ^ } = min{/(AT) | X e ^}. 

Thus we shall assume in the sequel that _<& = 2_<sup>_E_</sup> _._ 

II. Set _T(9)_ := I : = { x e £ | {x} e »}, S : = { x e £ | £ \ { x } e *}, t := |T|. Let us make a few observations about the sets _T_ and _S._ 

Claim 1. If 0 _4 9_ and £ ^ #, then S = 7\ 

In fact if, e. g., {*} e * but £ \ _{x} 4 9_ then - in view of (10.4.5) (a) - by (10.4.4), one of 0 and _E_ must belong to _9._ 

Claim 2. If 0 _4 <S9_ then for any _A_ c £, one has ,4 e # iff _A_ (1 T e #. For, let >1 D T G ^, and choose a maximal set /!' such that _AH T ^ A' ^ A_ and 4' e _9. If A £ A'_ then choose any _u_ e _A \ A'._ Then _A'_ e #, {u} ^ ^ and >4'n{ii} = 0 ^ _9._ Hence by (10.4.3), /l'U{w} e #, which contradicts the maximality of A'. So 4' = _A_ and thus i e i The reverse implication follows by the same argument. 

Claim 3. If 0,£ _4 9_ then _X e&_ <=> _E\X e&._ This follows immediately from condition (10.4.3).

<!-- page 339 -->

III. We now describe the algorithm in the case when 0 _4 &_<sup>a n</sup> d _E 4 *$•_ This will be the most difficult case; in the other cases the necessary modifications will simplify the argument. 

So let £,0 _4 *&-_ We shall describe an algorithm to minimize / over ^ in time _0(\E\_<sup>_3_</sup> _p(\E\,fi))_ where _p{n,fi)_ is an upper bound on the time needed to minimize a submodular setfunction over all subsets of a set of cardinality at most n, whose values have encoding length at most /?. 

Note that if _T_ = 0 then ^ = 0 by Claim 2, and so in this case we are done. If _T^Q_ then by Claims 2 and 3, _\T\ >_ 2. First we find a set _A_ such that _TClA^Q, T \A j=_ 0 and _f(A)_ is minimal. This can be done by _t(t —_ 1) applications of the submodular function minimization algorithm described after (10.2.7), by applying it to find the minimum of / over all sets _A_ with _{u}_ c _A_ c _E \ {v}_ for all pairs u, _v e T, u =fc v._ We call _A_ a **splitter.** 

If _A e &_ then we are done. In fact, any set _A' e <£_ satisfies _T_ fl _A'_ ^ 0 and _T \ A' ±_ 0, by Claims 2 and 3 above, and so _f(A) < f(A')_ for each _A' e 99_ by the choice of _A._ So we may assume that _A 4_ ^- 

**Set** **_Ax := AC)T,A2:=T\A._ By Claim 2,** **_A{ 4 <S._ By Claim** **_3,E\Ai4&,_** and so by Claim 2, _A2 = (E\A\) C\T 4<&._ Take two new elements _a\_ and _a2>_ and define, for _i =_ 1,2, 





and 



It is straightforward to check that _fx_ is a submodular setfunction on the subsets of _Et_ and that the #,- c 2<sup>£</sup> ' satisfy (10.4.4). Furthermore, 0,£, ^ #,-. 

We claim that 

**_min{f(X) \X e&} = min{m\n{fi(X)_ |** **_X e <8{} \ i =_ 1,2}.** 

The sign < is obvious: if _X_ is a set minimizing the right hand side, and say _X e&u_ then either _X'_ := _X or X' := X \ {at}_ U _A\_ is a set such that JT e 0 and **/PO=/i(*).** 

To show the reverse inequality, let _X e &_ be a set minimizing the left hand side. _If X C\ A\_ = 0 then X e ^i and /(X) = _f\{X),_ and so we are done. So we may assume that _X C\ A\ ±_ 0. Similarly, if _A2_ £ X then X' := (X \4 2 ) U {a2} e ^ 2 and _f(X) = f2{X'),_ and the assertion follows again. So we may also assume that **_A2£X._** 

Since _X e 9_ but _A 4<$,_ it follows by (10.4.4) that _X UAe<$_ or _XHAelf._ We treat the first case; the second is similar. Since _X_ U _A_ e ^, we have that /(*IM) > /(X) by the choice of _X._ Furthermore, since _{X f)A)nT = X_ fUj _+_ 0, and T \ _(X_ fl ,4) 2 _T \ A j*_ 0, we have that _f(X PiA)> f(A)_ by the choice of _A._ Using the submodularity of /, we get _f(X_ U _A)_ + / ( * D ,4) < /(*) + /(A). So equality must hold everywhere, in particular _f(X_ U _A)_ = /(X). So X U /I is also

<!-- page 340 -->

minimizing /over #. But then _X' := ((XUA)\Ai)U{ax}_ e #1 and /H*') = /pf), whence the assertion follows again. 

Thus we have found that in order to find the minimum of / over ^, it suffices to find the minimum of _fa_ over _<gy_ and the minimum of _fa_ over ^2- Going on similarly, we can split each of these subproblems into two, or find the minimizing set right away. This describes the algorithm to find the minimum of _f_ over _<£._ 

We still have to show that this algorithm has the claimed running time. The main observation is that _T(&i) = At,_ i. e., the set of singletons in _9_ is split into two nonempty parts to obtain the sets of singletons in _<$\_ and _@2-_ This implies that the number of splitters to compute during the procedure is at most _t—_ 1 < _\E\._ To compute one splitter takes less than _\E\_<sup>_2_</sup> submodular function minimizations, and so the whole algorithm takes only about |£|<sup>3</sup> p(|£|,/?) time. This completes the case when 0, _E 4 &._ 

IV. Suppose that 0 _4 &_ but _E e <&._ We follow the same argument as in III with slight modifications. First we find a set _A_ such that _T_ fl _A fi_ 0 and _f(A)_ is minimal. This is easily achieved by _t_ applications of the submodular function minimization algorithm. 

If _A_ e _9_ then we are done again. So suppose that _A 4 *&•_ Set _A\ := AD T\_ take a new element _a\_ and define 



and 

#i _:={X e<$\ X ^E\Ai}U{X_ <= £i | _a{ eX,(X \ {ax})_ U _Ax e&}._ 

Also define _E2_ := _A, f2(X) := f(X)_ for _X_ c _A_ and _<$2_ := _2_<sup>_A_</sup> H _9._ Then _ft_ is submodular on the subsets of £, and the ^ ^ _2_<sup>_El_</sup> satisfy (10.4.3). It also follows just like in part III that 

_min{f(X)_ | _X_ e _9}_ = _min{min{fi(X) \ X e <#>} \ i_ = 1,2}. 

So again it suffices to minimize _fa_ over _*8\_ and _fa_ over 02- The second of these tasks can be solved in polynomial time by III. Since _\T{&\)\_ = _\A\\ < \T\9_ we are finished by induction. 

V. The cases when 0 e ^ but _E 4 *&_ and when 0, _E e 9_ can be treated simi­ larly. □ 

Let us rephrase Theorem (10.4.6) for two special cases of set systems # and _9_ satisfying (10.4.3) mentioned above. 

**(10.4.7) Corollary.** _For any lattice family_ # _(given by the encoding_ (10.3.2) _), any a,b_ e Z _and any submodular function f on ^ (given by an oracle), an optimum solution ofmin{f(X) \ X_ e #, _\X\_ ^ a(mod _b)} can be found in oracle-polynomial time. D_

<!-- page 341 -->

10.4 Odd Submodular Function Minimization and Extensions 329 

Corollary (10.4.7) in particular implies that the minimum odd cut problem (8.5.7) can be solved in polynomial time, and through this, that the matching problem (8.5.5) is solvable in polynomial time. 

**(10.4.8) Corollary.** _For any lattice family W (given by the encoding_ (10.3.2)7, _any antichain stf in <€ (given by an oracle), and any submodular function f on <& (given by an oracle), an optimum solution ofmin{f(X)_ | _X e <£ \ stf) can be found in oracle-polynomial time._ □

<!-- page 342 -->



<!-- page 343 -->

### **References** 

The page numbers in brackets at the end of a citation refer to the text. 

- L. Adleman (1983), "On breaking the iterated Merkle-Hellman public key cryptosystem", in: _Advances in Cryptology,_ Proceedings of CRYPTO 82, Plenum Press, New York, 1983, 303-308. [221] 

- A. V. Aho, J. E. Hopcroft and J. D. Ullman (1974), _The Design and Analysis of Computer Algorithms,_ Addison-Wesley, Reading, Massachusetts, 1974. [21] 

- L. Babai (1986), "On Lovasz' lattice reduction and the nearest lattice point problem", _Combinatorica_ 6 (1986) 1-13. [149, 195] 

- E. Balas, V. Chvatal and J. Nesetril (1985), "On the maximum-weight clique problem", MSRR No. 518, Carnegie-Mellon University, Pittsburgh, Pennsylvania, 1985. [302] 

- E. Balas and M. W. Padberg (1975), "Set partitioning", in: B. Roy (ed.), _Combinatorial Programming: Methods and Applications,_ Reidel, Dordrecht, 1975, 205-258. [301] 

- E. Balas and C. S. Yu (1984), "Finding a maximum clique in an arbitrary graph", MSRR No. 515, Carnegie-Mellon University, Pittsburgh, Pennsylvania, 1984. [302] 

- M. L. Balinski and R. E. Gomory (1964), "A primal method for the assignment and transporta­ tion problem", _Management Science_ 10 (1964) 578-593. [233] 

- F. Barahona (1983), "The max cut problem in graphs not contractible to _K$\ Operations Research Letters_ 2 (1983) 107-111. [250] 

- F. Barahona, M. Grotschel, M. Junger and G. Reinelt (1986), "An application of combinatorial optimization to statistical physics and circuit layout design", Preprint No. 95, Institut fur Mathematik, Universitat Augsburg, Augsburg, 1986. [250] 

- F. Barahona, M. Grotschel and A. R. Mahjoub (1985), "Facets of the bipartite subgraph polytope", _Mathematics of Operations Research_ 10 (1985) 340-358. [249] 

- F. Barahona and A. R. Mahjoub (1985), "Composition in the acyclic subgraph polytope", Report No. 85371-OR, Institut fur Okonometrie und Operations Research, Universitat Bonn, Bonn, 1985. [254] 

- F. Barahona and A. R. Mahjoub (1986), "On the cut polytope", _Mathematical Programming_ 36 (1986) 157-173. [249, 250] 

- I. Barany and Z. Füredi (1986), "Computing the volume is difficult", in: Proceedings of the Eighteenth Annual ACM Symposium on Theory of Computing (Berkeley, California, 1986), ACM, New York, 1986, 442^47. [127] 

- C. Berge (1958), "Sur le couplage maximum d'un graphe", _Comptes Rendus Hebdomadaires_ **_des Seances de VAcademie des Sciences (Paris)_ 247 (1958) 258-259. [255]** 

- C. Berge (1960), "Les problemes de coloration en theorie des graphes", _Publications de ITnstitut_ **_de Statistique de VUniversite de Paris_ 9 (1960) 123-160. [280]** 

- C. Berge (1961), "Färbung von Graphen, deren sämtliche bzw. deren ungerade Kreise starr sind (Zusammenfassung)", _Wissenschaftliche Zeitschrift,_ Martin Luther Universität HalleWittenberg, Mathematisch-Naturwissenschaftliche Reihe (1961) 114-115. [277] 

- C. Berge (1962), "Sur une conjecture relative au probleme des codes optimaux", Communication, 13eme assemblee generale de l'URSI, Tokyo, 1962. [277, 279] 

- C. Berge (1973), _Graphs and Hypergraphs,_ North-Holland, Amsterdam, 1973. [16]

<!-- page 344 -->

- C. Berge and V. Chvatal (eds.) (1984), _Topics on Perfect Graphs,_ Annals of Discrete Mathe­ matics 21, North-Holland, Amsterdam, 1984. [283] 

- C. Berge and R Duchet (1984), "Strongly perfect graphs", _Annals of Discrete Mathematics_ 21 (1984) 57-61. [282] 

- C. Berge and M. Las Vergnas (1970), "Sur un theoreme du type Konig pour hypergraphes", (in: A. Gewirtz and L. V. Quintas (eds.), _International Conference on Combinatorial Mathematics,_ New York, 1970), Annals of the New York Academy of Sciences 175 [Article 1] (1970) 32-40. [282] 

- S. J. Berkowitz (1984), "On computing the determinant in small parallel time using a small number of processors", _Information Processing Letters_ 18 (1984) 147-150. [40] 

- U. Betke and R Gritzmann (1986), "Projection algorithms for linear programming", Mathematischer Forschungsbericht 176/1986, Universitat Gesamthochschule Siegen, Siegen, 1986. [66] 

- R. E. Bixby (1982), "Matroids and operations research", in: H. Greenberg, F. Murphy and S. Shaw (eds.), _Advanced Techniques in the Practice of Operations Research,_ North-Holland, New York, 1982, 333^58. [211] 

- R. Bland (1977), "New finite pivoting rules for the simplex method,", _Mathematics of Operations Research 2_ (1977), 103-107. [42] 

- R. G. Bland, D. Goldfarb and M. J. Todd (1981), "The ellipsoid method: a survey", _Operations Research_ 29 (1981) 1039-1091. [65, 71, 72, 82, 94, 107, 248] 

- F. Bock (1971), "An algorithm to construct a minimum directed spanning tree in a directed network", in: B. Avi-Itzhak (ed.), _Developments in Operations Research,_ Vol. 1, Gordon and Breach, New York, 1971, 29-^4. [242] 

- B. Bollobas (1978), _Extremal Graph Theory,_ Academic Press, London, 1978. [16] 

- J. A. Bondy and U. S. R. Murty (1976), _Graph Theory with Applications,_ American Elsevier, New York, and Macmillan, London, 1976. [16] 

- T. Bonnesen and W. Fenchel (1934), _Theorie der konvexen Korper,_ Springer, Berlin, 1934 (reprinted: Chelsea, New York, 1948). [49] 

- K. S. Booth and G. S. Luecker (1976), "Testing for the consecutive ones property, interval graphs, and graph planarity using PQ-tree algorithms", _Journal of Computing System Sciences_ 13 (1976) 335-379. [280] 

- K.-H. Borgwardt (1982), "Some distribution-independent results about the asymptotic order of the average number of pivot steps of the simplex method", _Mathe­ matics of Operations Research_ 7 (1982) 441-462. [42, 64] 

- O. Boruvka (1926), "O jistem problemu minimalnim", ("On a minimal problem"), _Prace Moravske Pfirodovedecke Spolecnosti v Brne (Acta Societ. Scient Natur. Moravicae)_ 3 (1926) 37-58. [247] 

- M. Boulala and J. P. Uhry (1979), "Polytope des independants dans un graphe serie-parallele", _Discrete Mathematics_ 27 (1979) 225-243. [274] 

- E. F. Brickell (1985), "Breaking iterated knapsacks", in: _Advances in Cryptology,_ Proceedings of CRYPTO 84, Springer, Berlin, 1985, 342-358. [221] 

- M. Burlet and J. Fonlupt (1984), "Polynomial algorithm to recognize a Meyniel graph", in: W. R. Pulleyblank (ed.), _Progress in Combinatorial Optimization,_ Academic Press, Toronto, 1984, 69-99. [281] 

- M. Burlet and J. P. Uhry (1982), "Parity graphs", _Annals of Discrete Mathematics_ 16 (1982) 1-26. [281] 

- J. W. S. Cassels (1959), _An Introduction to the Geometry of Numbers,_ Springer, Berlin, 1959. [139] 

- D. Cheriton and R. E. Tarjan (1976), "Finding minimum spanning trees", _SIAM Journal on Computings_ (1976) 724-742. [247]

<!-- page 345 -->

- T.-Y. Cheung (1980), "Computational comparison of eight methods for the maximum network **flow problem",** **_ACM Transactions on Mathematical Software_ 6 (1980) 1-16. [236]** 

- Y.-J. Chu and T.-H. Liu (1965), "On the shortest arborescence of a directed graph", _Scientia Sinica_ 4 (1965) 1396-1400. [201, 242] 

- V. Chvatal (1973), "Edmonds polytopes and a hierarchy of combinatorial problems", _Discrete Mathematics_ 4 (1973) 305-337. [13] 

- V. Chvatal (1975), "On certain polytopes associated with graphs", _Journal of Combinatorial Theory BIS_ (1975) 138-154. [273, 274] 

- V. Chvatal (1983), _Linear Programming,_ Freeman, New York, 1983. [1] 

- V. Chvatal (1984), "Perfectly orderable graphs", _Annals of Discrete Mathematics_ 21 (1984) 63-65. [281] 

- V. Chvatal, C. T. Hoang, N. V. R. Mahadev and D. de Werra (1985), "Four classes of perfectly orderable graphs", Tech. Report ORWP 85/3, Ecole Polytechnique Federate de Lausanne, Lausanne, 1985. [281] 

- S. A. Cook (1971), "The complexity of theorem-proving procedures", in: Proceedings of the Third Annual ACM Symposium on Theory of Computing (Shaker Heights, Ohio, 1971), ACM, New York, 1971, 151-158. [28] 

- W. Cook and W. R. Pulleyblank (1987), "Linear systems for constrained matching problems", **_Mathematics of Operations Research,_ to appear. [259]** 

- G. Cornuejols and W. R. Pulleyblank (1980), "A matching problem with side constraints", _Discrete Mathematics_ 29 (1980) 135-159. [265] 

- H. Crowder and M. W. Padberg (1980), "Solving large-scale symmetric travelling salesman problems to optimality", _Management Science_ 26 (1980) 495-509. [46, 265] 

- W. H. Cunningham (1984), "Testing membership in matroid polyhedra", _Journal of Combina­ torial Theory (B)_ 36 (1984) 161-188. [46, 214, 310] 

- W. H. Cunningham (1985), "On submodular function minimization", _Combinatorica_ 5 (1985) 185-192. [311] 

- W. H. Cunningham and A. B. Marsh III. (1978), "A primal algorithm for optimum matching", **_Mathematical Programming Study_ 8 (1978) 50-72. [256]** 

- G. B. Dantzig (1951), "Maximization of a linear function of variables subject to linear inequal­ ities", **Chapter 21 in: T. C. Koopmans (ed.),** **_Activity Analysis of Production and Allocation_** (Cowles Commission Monograph No. 13), Wiley, New York, 1951, 339-347. [41] 

- G. B. Dantzig (1963), _Linear Programming and Extensions,_ Princeton University Press, Prince­ ton, New Jersey, 1963. [1] 

- L. Danzer, B. Grunbaum and V. Klee (1963), "Helly's theorem and its relatives", in: V. L. Klee (ed.), _Convexity,_ American Mathematical Society, Providence, Rhode Island, 1963, 101-180. [69] 

- E. W. Dijkstra (1959), "A note on two problems in connexion with graphs", _Numerische Mathematik_ 1 (1959) 269-271. [235, 247] 

- R. P. Dilworth (1944), "Dependence relations in a semimodular lattice", _Duke Mathematical Journal_ 11 (1944) 575-587. [304] 

- R. P. Dilworth (1950), "A decomposition theorem for partially ordered sets", _Annals of Mathematics (2)_ 51 (1950) 161-166. [240] 

- E. A. Dinits (1970), "Algorithm for solution of a problem of maximum flow in a network with power estimation" (in Russian), _Doklady Akademii Nauk SSSR_ 194 (1970) 754-757 (English translation: _Soviet Mathematics Doklady_ 11 (1970) 1277-1280). [198, 236] 

- G. A. Dirac (1952), "A property of 4-chromatic graphs and some remarks on critical graphs", **_Journal of the London Mathematical Society_ 27 (1952) 85-92. [274]** 

- G. A. Dirac (1961), "On rigid circuit graphs", _Abhandlungen aus dem Mathematischen Seminar_ **_der Universitat Hamburg_ 25 (1961) 71-76. [280]**

<!-- page 346 -->

- **G. L. Dirichlet (1842), "Verallgemeinerung eines Satzes aus der Lehre von den Kettenbriichen nebst einigen Anwendungen auf die Theorie der Zahlen", Bericht iiber die zur Bekanntmachung geeigneten Verhandlungen der Koniglich Preussischen Akademie der Wissenschaften zu Berlin (1842) 93-95 (reprinted in: L. Kronecker (ed.),** **_G L. Dirichlet's Werke_ Vol. I, G. Reimer, Berlin, 1889 (reprinted: Chelsea, New York, 1969), 635-638). [134, 138, 139]** 

- **P. D. Domich, R. Kannan and L. E. Trotter (1987), "Hermite normal form computation using modulo determinant arithmetic",** **_Mathematics of Operations Research_ 12 (1987) 50-59. [45]** 

- **R. J. Duffin (1965), "Topology of series-parallel networks",** **_Journal of Mathematical Analysis and Applications_ 10 (1965) 303-318. [274]** 

- **J. G. Ecker and M. Kupferschmidt (1983), "An ellipsoid algorithm for nonlinear programming",** **_Mathematical Programming_ 27 (1983) 83-106. [64]** 

- **J. Edmonds (1965a), "Paths, trees, and flowers",** **_Canadian Journal of Mathematics_ 17 (1965) 449-467. [255]** 

- **J. Edmonds (1965b), "Maximum matching and a polyhedron with 0,1-vertices",** **_Journal of Research of the National Bureau of Standards B_ 69 (1965) 125-130. [204, 205, 255]** 

- **J. Edmonds (1965c), "Minimum partition of a matroid into independent subsets",** **_Journal of Research of the National Bureau of Standards B_ 69 (1965) 67-72. [312, 313]** 

- **J. Edmonds (1967a), "Optimum branchings",** **_Journal of Research of the National Bureau of Standards B_ 71 (1967) 233-240. [201, 202, 242, 245]** 

- **J. Edmonds (1967b), "Systems of distinct representatives and linear algebra",** **_Journal of Research of the National Bureau of Standards B_ 71 (1967) 241-245. [37]** 

- **J. Edmonds (1968), "Matroid partition", in: G. B. Dantzig and A. F. Veinott (eds.),** **_Mathematics of the Decision Sciences_ (Lectures in Applied Mathematics, Vol. 11), American Mathematical Society, Providence, Rhode Island, 1968, 335-345. [250] .** 

- **J. Edmonds (1970), "Submodular functions, matroids, and certain polyhedra", in: R. Guy, H. Hanani, N. Sauer and J. Schonheim (eds.),** **_Combinatorial Structures and Their Appli­ cations,_ Gordon and Breach, New York, 1970, 69-87. [46, 213, 214, 248, 304, 306, 308, 316]** 

- **J. Edmonds (1971), "Matroids and the greedy algorithm",** **_Mathematical Programming_ 1 (1971) 127-136. [46, 213]** 

- **J. Edmonds (1973), "Edge-disjoint branchings", in: R. Rustin (ed.),** **_Combinatorial Algorithms,_ Academic Press, New York, 1973, 91-96. [246]** 

- **J. Edmonds (1979), "Matroid intersection",** **_Annals of Discrete Mathematics_ 4 (1979) 39-49. [216]** 

- **J. Edmonds and R. Giles (1977), "A min-max relation for submodular functions on graphs",** **_Annals of Discrete Mathematics_ 1 (1977) 185-204. [16, 244, 316, 320]** 

- **J. Edmonds and E. L. Johnson (1970), "Matching, a well-solved class of integer linear programs", in: R. Guy, H. Hanani, N. Sauer and J. Schonheim (eds.),** **_Combinatorial Structures and Their Applications,_ Gordon and Breach, New York, 1970, 89-92. [257, 258]** 

- **J. Edmonds and E. L. Johnson (1973), "Matching, Euler tours and the Chinese postman",** **_Mathematical Programming 5_ (1973) 88-124. [260, 262]** 

- **J. Edmonds and R. M. Karp (1972), "Theoretical improvements in algorithmic efficiency for network flow problems",** **_Journal of the Association for Computing Machinery_ 19 (1972) 248-264. [189, 238]** 

- **J. Edmonds, L. Lovasz and W. R. Pulleyblank (1982), "Brick decompositions and the matching rank of graphs",** **_Combinatorica_ 2 (1982) 247-274. [160, 181]** 

- **E. Egervary (1931), "Matrixok kombinatorius tulajdonsagairol" (Hungarian), ("On combina­ torial properties of matrices"),** **_Matematikai es Fizikai Lapok_ 38 (1931) 16-28. [200, 231, 232]** 

- **G. Elekes (1986), "A geometric inequality and the complexity of computing volume",** **_Discrete and Computational Geometry_ 1 (1986) 289-292. [127]**

<!-- page 347 -->

- P. Elias, A. Feinstein and C. E. Shannon (1956), "A note on the maximum flow through a **network",** **_IRE Transactions on Information Theory IT 2_ (1956) 117-119. [199]** 

- P. van Emde Boas (1981), "Another _NP_ -complete partition problem and the complexity of computing short vectors in a lattice", Report 81-04, Mathematical Institute, University of Amsterdam, Amsterdam, 1981. [141] 

- S. Even and O. Kariv (1975), "An _0(n_<sup>_2.5_</sup> _)_ algorithm for maximum matching in general graphs", in: 16th Annual Symposium on Foundations of Computer Science (Berkeley, California, 1975), IEEE, New York, 1975, 100-112. [255] 

- S. Even, A. Pnueli and A. Lempel (1972), "Permutation graphs and transitive graphs", _Journal_ **_of the Association for Computing Machinery_ 19 (1972) 400-410. [280]** 

- D. K. Faddeev and V. N. Faddeeva (1963), _Computational Methods of Linear Algebra,_ Freeman, San Francisco, 1963. [1] 

- P. Feofiloff and D. H. Younger (1985), "Directed cut transversal packing for source-sink connected graphs", preprint, 1985. [252] 

- R. W. Floyd (1962), "Algorithm 97, Shortest Path", _Communications of the ACM 5_ (1962) 345. [235] 

- J. Fonlupt, A. R. Mahjoub and J.-P. Uhry (1984), "Composition of graphs and the bipartite subgraph polytope", Research Report No. 459, Laboratoire ARTEMIS (IMAG), Universite de Grenoble, Grenoble, 1984. [250] 

- J. Fonlupt and J. P. Uhry (1982), "Transformations which preserve perfectness and /i-perfectness of graphs", _Annals of Discrete Mathematics_ 16 (1982) 83-95. [274] 

- L. R. Ford, Jr. and D. R. Fulkerson (1956), "Maximal flow through a network", _Canadian Journal of Mathematics_ 8 (1956) 399-404. [199, 279, 280] 

- L. R. Ford, Jr. and D. R. Fulkerson (1957), "A simple algorithm for finding maximal network flows and an application to the Hitchcock problem", _Canadian Journal of Mathematics 9_ (1957) 210-218. [197, 231] 

- L. R. Ford, Jr. and D. R. Fulkerson (1962), _Flows in Networks,_ Princeton University Press, Princeton, N. J., 1962. [234, 239, 280] 

- A. Frank (1976), "Some polynomial algorithms for certain graphs and hypergraphs", in: C. St. J. A. Nash-Williams and J. Sheehan (eds.), Proceedings of the 5th British Combinatorial Conference, 1975, Congressus Numerantium No. XV, Utilitas Mathematica, Winnipeg, 1976, 211-226. [280] 

- A. Frank (1979), "Kernel systems of directed graphs", _Acta Scientiarum Mathematicarum (Szeged)_ 41 (1979) 63-76. [324] 

- A. Frank (1981a), "A weighted matroid intersection algorithm", _Journal of Algorithms!_ (1981) 328-336. [216] 

- A. Frank (1981b), "How to make a digraph strongly connected", _Combinatorica_ 1 (1981) 145-153. [252] 

- A. Frank (1984), "Generalized polymatroids", in: A. Hajnal et al. (eds.), _Finite and Infinite Sets_ (Colloquia Mathematica Societatis Janos Bolyai 37), North-Holland, Amsterdam, 1984, 285-294. [324] 

- A. Frank and E. Tardos (1987), "An application of simultaneous approximation in combinatorial optimization", _Combinatorica_ 7 (1987), to appear. [168, 189] 

- F. G. Frobenius (1912), "Uber Matrizen aus nicht negativen Elementen", Sitzungsberichte der Koniglich Preussischen Akademie der Wissenschaften zu Berlin (1912) 456-477 (reprinted in: **J.-P. Serre (ed.),** **_Ferdinand Georg Frobenius Gesammelte Abhandlungen_ Band III, Springer,** Berlin, 1968, 546-567). [230] 

- F. G. Frobenius (1917), "Uber zerlegbare Determinanten", Sitzungsberichte der Koniglich Preussischen Akademie der Wissenschaften zu Berlin (1917) 274-277 (reprinted in: J.-P. Serre **(ed.),** **_Ferdinand Georg Frobenius Gesammelte Abhandlungen_ Band III, Springer, Berlin,** 1968, 701-704). [203, 230]

<!-- page 348 -->

- M. A. Frumkin (1976a), "An application of modular arithmetic to the construction of algorithms for solving systems of linear equations" (in Russian), _Doklady Akademii Nauk SSSR_ 229 (1976) 1067-1070 (English translation: _Soviet Mathematics Doklady_ 17 (1976) 1165-1168). [45, 155] 

- M. A. Frumkin (1976b), "Algorithms for the solution in integers of systems of linear equations" (in Russian), in: A. A. Fridman (ed.), _Issledovaniya po diskretnoi optimizatsii_ (Studies in Discrete Optimization), Izdat. "Nauka", Moscow, 1976, 97-127. [45, 155] 

- M. A. Frumkin (1976c), "An algorithm for the reduction of a matrix of integers to triangular form with power complexity of the computations" (in Russian), _Ekonomika i Matematicheskie Metody_ 12 (1976) 173-178. [45, 155] 

- D. R. Fulkerson (1961), "An out-of-kilter method for minimal cost flow problems", _Journal of_ **_the Society for Industrial and Applied Mathematics_ 9 (1961) 18-27. [238]** 

- D. R. Fulkerson (1968), "Networks, frames, blocking systems", in: G. B. Dantzig and A. F. Veinott, Jr. (eds.), _Mathematics of the Decision Sciences, Part 1_ (Lectures in Ap­ plied Mathematics Vol. 11), American Mathematical Society, Providence, Rhode Island, 1968, 303-334. [225, 234] 

- D. R. Fulkerson (1970), "The perfect graph conjecture and pluperfect graph theorem", in: **R. C. Bose, et al. (eds.),** **_Proceedings of the Second Chapel Hill Conference on Combina­ torial_** _Mathematics and Its Applications,_ University of North Carolina, Chapel Hill, North Carolina, 1970, 171-175. [277] 

- D. R. Fulkerson (1971), "Blocking and anti-blocking pairs of polyhedra", _Mathematical Pro­ gramming_ 1 (1971) 168-194. [225, 284] 

- D. R. Fulkerson (1972), "Anti-blocking polyhedra", _Journal of Combinatorial Theory B_ 12 (1972) 50-71. [284] 

- D. R. Fulkerson (1974), "Packing rooted directed cuts in a weighted directed graph", _Mathe­ matical Programming 6_ (1974) 1-13. [243] 

- D. R. Fulkerson and O. A. Gross (1965), "Incidence matrices and interval graphs", _Pacific Journal of Mathematics_ 15 (1965) 835-855. [280] 

- H. N. Gabow, Z. Galil, T. Spencer and R. E. Tarjan (1986), "Efficient algorithms for finding minimum spanning trees in undirected and directed graphs", _Combinatorica_ 6 (1986) 109-122. [243, 247] 

- Z. Galil (1981), "On the theoretical efficiency of various network flow algorithms", _Theoretical Computer Science_ 14 (1981) 103-112. [236] 

- Z. Galil (1983), "Efficient algorithms for finding maximal matchings in graphs", preprint, 1983. [231] 

- T. Gallai (1950), "On factorization of graphs", _Acta Mathematica Hungarica_ 1 (1950) 133-153. [255] 

- T. Gallai (1959), "Uber extreme Punkt- und Kantenmengen", _Annales Universitatis Scientiarum_ **_Budapestinensis de Rolando Eotvos Nominatae, Sectio Mathematica 2_ (1959) 133-138. [230]** 

- T. Gallai (1962), "Graphen mit triangulierbaren ungeraden Vielecken", _A Magyar Tudomanyos_ **_Akademia Matematikai Kutato Intezetenek Kozlemenyei 7_ (1962) 3-36. [281]** 

- T. Gallai (1963), "Neuer Beweis eines Tutte'schen Satzes", _A Magyar Tudomanyos Akademia_ **_Matematikai Kutato Intezetenek Kozlemenyei_ 8 (1963) 135-139. [255]** 

- T. Gallai (1964), "Maximale Systeme unabhangiger Kanten", _A Magyar Tudomanyos Akademia_ **_Matematikai Kutato Intezetenek Kozlemenyei 9_ (1964) 401-413. [255]** 

- T. Gallai (1967), "Transitiv orientierbare Graphen", _Acta Mathematicae Academiae Scientiarum Hungaricae_ 18 (1967) 25-66. [280] 

- F. R. Gantmacher (1959), _The Theory of Matrices,_ Volumes I, II (translated from the Russian), Chelsea, New York, 1959. [1] 

- **M. R. Garey and D. S. Johnson (1979),** **_Computers and Intractability: A Guide to the Theory_** _of JV&-Completeness,_ Freeman, San Francisco, 1979. [21, 28, 219, 272]

<!-- page 349 -->

- S. I. Gass (1975), _Linear Programming Methods and Applications,_ fourth edition, McGraw-Hill, New York, 1975. [1] 

- J. von zur Gathen and M. Sieveking (1976), "Weitere zum Erfullungsproblem polynomial aquivalente kombinatorische Aufgaben", in: E. Specker and V. Strassen (eds.), _Komplexitat von Entscheidungsproblemen,_ Lecture Notes in Computer Science 43, Springer, Heidelberg, 1976, 49-71. [45, 155] 

- F. Gavril (1972), "Algorithms for minimum coloring, maximum clique, minimum covering by cliques, and maximum independent set of a chordal graph", _SIAM Journal on Computing_ 1 (1972) 180-187. [280] 

- A. M. H. Gerards, L. Lovasz, R Seymour, A. Schrijver and K. Truemper (1987), "Regular matroids from graphs", to appear. [275] 

- A. M. H. Gerards and A. Schrijver (1986), "Matrices with the Edmonds-Johnson property", _Combinatorica_ 6 (1986) 403-417. [274] 

- G. de Ghellinck and J.-R Vial (1986), "A polynomial Newton method for linear programming", _Algorithmica_ 1 (1986) 425-^53. [66] 

- A. Ghouila-Houri (1962), "Caracterisation des graphes non orientes dont on peut orienter les aretes de maniere a obtenir le graphe d'une relation d'ordre", _Comptes Rendus Hebdo-_ **_madaires des Seances de VAcademie des Sciences. Paris_ 254 (1962) 1370—1371. [280]** 

- R. Giles and L. E. Trotter, Jr. (1981), "On stable set polyhedra for _K\_ 3-free graphs", _Journal_ **_of Combinatorial Theory B_ 31 (1981) 313-326. [302]** 

- P. E. Gill, W. Murray, M. A. Saunders, J. A. Tomlin and M. H. Wright (1986), "On pro­ jected Newton barrier methods for linear programming and an equivalence to Karmarkar's projective method", _Mathematical Programming_ 36 (1986) 183-209. [66] 

- P. C. Gilmore and A. J. Hoffman (1964), "A characterization of comparability graphs and of interval graphs", _Canadian Journal of Mathematics_ 16 (1964) 539-548. [280] 

- F. Glover, D. Klingman, J. Mote and D. Whitman (1979), "Comprehensive computer evaluation and enhancement of maximum flow algorithms", Research Report 356, Center of Cybernetic Studies, The University of Texas, Austin, Texas, 1979. [236] 

- J.-L. Goffin (1984), "Variable metric relaxation methods, Part II: The ellipsoid method", _Mathematical Programming_ 30 (1984) 147-162. [65, 122] 

- A. V. Goldberg and R. E. Tarjan (1986), "A new approach to the maximum flow problem", Proceedings of the Eighteenth Annual ACM Symposium on Theory of Computing (Berkeley, California, 1986), ACM, New York, 1986, 136-146. [237] 

- **M. Golumbic (1980),** **_Algorithmic Graph Theory and Perfect Graphs,_ Academic Press, New** York, 1980. [283] 

- R. E. Gomory (1958), "Outline of an algorithm for integer solutions to linear programs", **_Bulletin of the American Mathematical Society_ 64 (1958) 275-278. [13]** 

- R. E. Gomory (1960), "Solving linear programming problems in integers", in: R. Bellman and M. Hall, Jr. (eds.), _Combinatorial Analysis,_ Proceedings of Symposia in Applied Mathematics, Volume X, American Mathematical Society, Providence, Rhode Island, 1960, 211-216. [13] 

- R. E. Gomory and T. C. Hu (1961), "Multi-terminal network flows", _Journal of the Society for_ **_Industrial and Applied Mathematics 9_ (1961) 551-570. [248]** 

- R. E. Gomory and T. C. Hu (1964), "Synthesis of a communication network", _Journal of the_ **_Society for Industrial and Applied Mathematics_ 12 (1964) 348-369. [248]** 

- R. L. Graham and P. Hell (1985), "On the history of the minimum spanning tree problem", **_Annals of the History of Computing 1_ (1985) 43-57. [248]** 

- C. Greene and T. L. Magnanti (1975), "Some abstract pivot algorithms", _SIAM Journal on Applied Mathematics_ 29 (1975) 530-539. [250] 

- M. Grötschel (1982), "Approaches to hard combinatorial optimization problems", in: B. **Korte (ed.),** **_Modern Applied Mathematics - Optimization and Operations Research,_ North-** Holland, Amsterdam, 1982, 437-515. [223]

<!-- page 350 -->

- M. Grötschel and O. Holland (1985), "Solving matching problems with linear programming", **_Mathematical Programming_ 33 (1985) 243-259. [223]** 

- M. Grötschel, M. Junger and G. Reinelt (1984), "A cutting plane algorithm for the linear ordering problem", _Operations Research_ 32 (1984) 1195-1220. [254] 

- M. Grötschel, M. Junger and G. Reinelt (1985), "On the acyclic subgraph polytope", _Mathe­ matical Programming_ 33 (1985) 28-42. [254] 

- M. Grötschel, L. Lovasz and A. Schrijver (1981), "The ellipsoid method and its consequences in combinatorial optimization", _Combinatorica_ 1 (1981) 169-197. [65, 107, 159, 218, 283, 285] 

- M. Grötschel, L. Lovasz and A. Schrijver (1984a), "Geometric methods in combinatorial optimization", in: W. R. Pulley blank (ed.), _Progress in Combinatorial Optimization,_ Academic Press, Toronto, 1984, 167-183. [159, 193] 

- M. Grötschel, L. Lovasz and A. Schrijver (1984b), "Polynomial algorithms for perfect graphs", **_Annals of Discrete Mathematics_ 21 (1984) 325-356. [285]** 

- M. Grötschel, L. Lovasz and A. Schrijver (1984c), "Corrigendum to our paper "The ellipsoid method and its consequences in combinatorial optimization"", _Combinatorica_ 4 (1984) 291— 295. [326] 

- M. Grötschel, L. Lovasz and A. Schrijver (1986), "Relaxations of vertex packing", _Journal of_ **_Combinatorial Theory (B)_ 40 (1986) 330-343. [285]** 

- M. Grötschel and M. W. Padberg (1985), "Polyhedral theory", in: E. L. Lawler, J. K. Lenstra, A. H. G. Rinnooy Kan and D. Shmoys (eds.), _The Traveling Salesman Problem,_ Wiley, Chichester, 1985, 251-305. [263] 

- M. Grötschel and W. R. Pulleyblank (1981), "Weakly bipartite graphs and the max-cut problem", **_Operations Research Letters_ 1 (1981) 23-27. [250]** 

- M. Grötschel and W. R. Pulleyblank (1986), "Clique tree inequalities and the symmetric travelling salesman problem", _Mathematics of Operations Research_ 11 (1986) 537-569. [265] 

- B. Griinbaum (1967), _Convex Polytopes,_ Interscience-Wiley, London, 1967. [1] 

- F. Hadlock (1975), "Finding a maximum cut of a planar graph in polynomial time", _SI AM Journal on Computing A_ (1975) 221-225. [250] 

- A. Hajnal and J. Suranyi (1958), "Über die Auflösung von Graphen in vollständige Teilgraphen", **_Annales Universitatis Scientiarum Budapestinensis de Rolando Eötvös Nominatae, Sectio_** _Mathematica_ 1 (1958) 113-121. [280] 

- M. Hall, Jr. (1956), "An algorithm for distinct representatives", _American Mathematical Monthly_ 63 (1956) 716-717. [231] 

- D. B. Hartvigsen (1984), "Extensions of matching theory", Ph. D. Thesis, Department of Mathematics, Carnegie-Mellon University, Pittsburgh, Pennsylvania, 1984. [265] 

- R. Hassin (1978), "On network flows", Ph. D. Thesis, Yale University, New Haven, Connecticut, 1978. [324] 

- R. B. Hayward (1985), "Weakly triangulated graphs", _Journal of Combinatorial Theory (B)_ 39 (1985) 200-209. [282] 

- I. Heller (1957), "On linear systems with integral valued solutions", _Pacific Journal of Mathe­ matics_ 7 (1957) 1351-1364. [282] 

- Ch. Hermite (1850), "Extraits de lettres de M. Ch. Hermite a M. Jacobi sur differents objets de **la theorie des nombres",** **_Journal fur die Reine und Angewandte Mathematik_ 40 (1850) 261—** 278, 279-290, 291-307, 308-315 (reprinted in: E. Picard (ed.), _Oeuvres de Charles Hermite_ Vol. I, Gauthier-Villars, Paris, 1905, 100-121, 122-135, 136-155, 155-163). [140] 

- Ch. Hermite (1851), "Sur Introduction des variables continues dans la theorie des nom­ bres", **_Journal fur die Reine und Angewandte Mathematik_ 41 (1851) 191-216 (reprinted in:** K. Hensel (ed.), _Oeuvres de Charles Hermite_ Vol. Ill, Gauthier-Villars, Paris, 1905, 164-192). [43]

<!-- page 351 -->

- A. J. Hoffman (1960), "Some recent applications of the theory of linear inequalities to extremal combinatorial analysis", in: R. Bellman and M. Hall, Jr. (eds.), _Combinatorial Analysis,_ **_Proceedings of Symposia in Applied Mathematics,_ Volume X, American Mathematical** Society, Providence, Rhode Island, 1960, 113-127. [238, 239, 241] 

- A. J. Hoffman and J. B. Kruskal (1956), "Integral boundary points of convex polyhedra", in: H. W. Kuhn and A. W. Tucker (eds.), _Linear Inequalities and Related Systems,_ Princeton University Press, Princeton, New Jersey, 1956, 223-246. [199, 282] 

- I. Holyer (1981), "The ^(^-completeness of edge-colouring", _SIAM Journal on Computing_ 10 (1981) 718-721. [208] 

- J. Hopcroft and R. M. Karp (1973), "An _n?-_ algorithm for maximum matching in bipartite graphs", _SIAM Journal on Computing!_ (1973) 225-231. [231] 

- J. Hopcroft and R. E. Tarjan (1974), "Efficient planarity testing", _Journal of the Association for Computing Machinery_ 21 (1974) 549-568. [274] 

- W.-L. Hsu (1981), "How to color claw-free perfect graphs", _Discrete Mathematics_ 11 (1981) 189-197. [282] 

- W.-L. Hsu, Y. Ikura and G. L. Nemhauser (1981), "A polynomial algorithm for maximum weighted vertex packings in graphs without long odd cycles", _Mathematical Programming_ 20 (1981) 225-232. [302] 

- W.-L. Hsu and G. L. Nemhauser (1981), "Algorithms for minimum covering by cliques and maximum clique in claw-free perfect graphs", _Discrete Mathematics_ 37 (1981) 181-191. [282] 

- W.-L. Hsu and G. L. Nemhauser (1982), "A polynomial algorithm for the minimum weighted clique cover problem on claw-free perfect graphs", _Discrete Mathematics_ 38 (1982) 65-71. [282] 

- T. C. Hu (1963), "Multicommodity network flows", _Operations Research_ 11 (1963) 344-360. [268] 

- T. C. Hu (1969), _Integer Programming and Network Flows,_ Addison-Wesley, Reading, Mas­ sachusetts, 1969. [249] 

- O. H. Ibarra and C. E. Kim (1975), "Fast approximation algorithms for the knapsack and **sum of subset problems",** **_Journal of the Association for Computing Machinery_ 22 (1975)** 463-468. [35] 

- A. W. Ingleton (1959), "A note on independence functions and rank", _Journal of the London Mathematical Society_ 34 (1959) 49-56. [304] 

- M. Iri (1983), "Applications of matroid theory", in: A. Bachem, M. Grotschel and B. Korte **(eds.),** **_Mathematical Programming: The State of the Art - Bonn 1982,_ Springer, Berlin, 1983,** 158-201. [211] 

- M. Iri and H. Imai (1986), "A multiplicative barrier function method for linear programming", **_Algorithmica_ 1 (1986) 455-482.** **_[66]_** 

- P. M. Jensen and B. Korte (1981), "Complexity of matroid property algorithms", _SIAM Journal on Computing_ 11 (1982) 184^190. [309] 

- F. John (1948), "Extremum problems with inequalities as subsidiary conditions", in: _Studies_ **_and Essays, presented to R. Courant on his 60th Birthday, January 8, 1948,_ Interscience,** New York, 1948, 187-204 (reprinted in: J. Moser (ed.), _Fritz John, Collected Papers Volume 2,_ Birkhauser, Boston, Massachusetts, 1985, 543-560). [69, 124] 

- D. S. Johnson, C. H. Papadimitriou, P. Seymour and M. Yannakakis (1984), "The complexity of multiway cuts", preprint, 1984. [267] 

- R. Kannan and A. Bachem (1979), "Polynomial algorithms for computing the Smith and Hermite normal forms of an integer matrix", _SIAM Journal on Computing_ 8 (1979) 499507. [45, 151] 

- N. Karmarkar (1984), "A new polynomial-time algorithm for linear programming", in: Pro­ ceedings of the Sixteenth Annual ACM Symposium on Theory of Computing (Washington,

<!-- page 352 -->

- D. C, 1984), The Association for Computing Machinery, New York, 1984, 302-311 (revised version: _Combinatorica_ 4 (1984) 373-395). [65] 

- R. M. Karp (1972), "Reducibility among combinatorial problems", in: R. E. Miller and J. W. Thatcher (eds.), _Complexity of Computer Computations,_ Plenum Press, New York, 1972, 85-103. [28, 239, 249] 

- R. M. Karp and C. H. Papadimitriou (1980), "On linear characterization of combinatorial optimization problems", in: 21th Annual Symposium on Foundations of Computer Science (Syracuse, New York, 1980), IEEE, New York, 1980, 1-9 (final publication: _SI AM Journal on Computing_ 11 (1982) 620-632). [65, 265] 

- L. G. Khachiyan (1979), "A polynomial algorithm in linear programming" (in Russian), _Doklady Akademii Nauk SSSR_ 244 (1979) 1093-1096 (English translation: _Soviet Mathematics Doklady_ 20 (1979) 191-194). [65, 158] 

- L. G. Khachiyan (1980), "Polynomial algorithms in linear programming" (in Russian), _Zhurnal_ **_Vychislitelnoi Matematiki i Matematicheskoi Fiziki_ 20 (1980) 51-68 (English translation:** **_USSR Computational Mathematics and Mathematical Physics_ 20 (1980) 53-72). [65]** 

- L. G. Khachiyan, M. K. Kozlov and S. P. Tarasov (1980), "The polynomial solvability of convex **quadratic programming" (in Russian),** **_Zhurnal Vychislitelnoi Matematiki i Matematicheskoi_** _Fiziki_ 20 (1980) 1319-1323. [181] 

- A. Khintchine (1956), _Kettenbriiche,_ (translated from the Russian, published 1935), Teubner, Leipzig, 1956 (English translation: _Continued Fractions,_ NoordhofT, Groningen, 1963). [132, 136] 

- V. Klee and G. J. Minty (1972), "How good is the simplex algorithm?", in: O. Shisha (ed.), _Inequalities III,_ Academic Press, New York, 1972, 159-175. [42, 64] 

- D. E. Knuth (1973), "Matroid partitioning", Stanford University Report STAN-CS-73-342, Stanford, California, 1973. [250] 

- D. König (1915), "Vonalrendszerek es determinansok" (Hungarian), ("Line-systems and deter­ minants"), **_Mathematikai es Termeszettudomanyi Ertesito_ 33 (1915) 221-229. [230]** 

- D. König (1916), "Grafok es alkalmazasuk a determinansok es halmazok elmeleteben" (Hun­ garian), **_Mathematikai es Termeszettudomanyi Ertesito_ 34 (1916) 104-119 (German trans­ lation: Ü** ber Graphen und ihre Anwendung auf Determinantentheorie und Mengenlehre, _Mathematische Annalen 11_ (1916) 453-65). [209, 230, 279] 

- D. König (1931), "Graphok es matrixok" (Hungarian), ("Graphs and matrices"), _Matematikai es Fizikai Lapok_ 38 (1931) 116-119. [230] 

- D. König (1933), "Uber trennende Knotenpunkte in Graphen (nebst Anwendungen auf Deter- **minanten und Matrizen)",** **_Acta Litterarum ac Scientiarum Regiae Universitatis Hungaricae Francisco-Josephinae (Szeged), Sectio Scientiarum Mathematicarum_ 6 (1933) 155-179. [230]** 

- **D. König (1936),** **_Theorie der endlichen und unendlichen Graphen,_ Teubner, Leipzig, 1936** (reprinted: Chelsea, New York, 1950). [280] 

- J. B. Kruskal (1956), "On the shortest spanning subtree of a graph and the traveling salesman **problem",** **_Proceedings of the American Mathematical Society 1_ (1956) 48-50. [247]** 

- H. W. Kuhn (1955), "The Hungarian method for the assignment problem", _Naval Research Logistics Quarterly 2_ (1955) 83-97. [233, 279, 280] 

- H. W. Kuhn (1956), "Variants of the Hungarian method for assignment problems", _Naval_ **_Research Logistics Quarterly_ 3 (1956) 253-258. [233]** 

- Mei-Ko Kwan (1960), "Graphic programming using odd or even points" (in Chinese), _Acta Mathematica Sinica_ 10 (1960) 263-266 (English translation: _Chinese Mathematics_ 1 (1962) 273-277). [262] 

- J. C. Lagarias (1982), "The computational complexity of simultaneous diophantine approxima­ tion problems", in: 23rd Annual Symposium on Foundations of Computer Science, IEEE, New York, 1982, 32-39 (final version: _SI AM Journal on Computing_ 14 (1985) 196-209). [138]

<!-- page 353 -->

- J. C. Lagarias (1984), "Knapsack public key cryptosystems and diophantine approximation", _Advances in Cryptology,_ Proceedings of CRYPTO 83, Plenum Press, New York, 1984, 3-23. [221] 

- J. C. Lagarias and A. M. Odlyzko (1983), "Solving low-density subset sum problems", in: 24th Annual Symposium on Foundations of Computer Science, IEEE, New York, 1983, 1-10 (final version: _Journal of the Association for Computing Machinery_ 32 (1985) 229-246). [218, 220, 221] 

- P. Lancaster and M. Tismenetsky (1985), _The Theory of Matrices,_ Second Edition, _with Applications,_ Academic Press, Orlando, 1985. [1] 

- E. L. Lawler (1975), "Matroid intersection algorithms", _Mathematical Programming_ 9 (1975) 31-56. [216] 

- E. L. Lawler (1976), _Combinatorial Optimization: Networks and Matroids,_ Holt, Rinehart and Winston, New York, 1976. [16] 

- E. L. Lawler (1980), "The great mathematical Sputnik of 1979", _The Mathematical Intelligencer 2_ (1980) 191-198. [65] 

- E. L. Lawler and C. U. Martel (1982), "Flow network formulations of polymatroid optimization problems", _Annals of Discrete Mathematics_ 16 (1982) 189-200. [324] 

- A. Lehman (1965), "On the width-length inequality", Mimeographic Notes, 1965, published in _Mathematical Programming_ 16 (1979) 245-259 (without proof corrections), and 17 (1979) 403-417 (with proof corrections). [225, 226] 

- C. G. Lekkerkerker (1969), _Geometry of Numbers,_ Wolters-Noordhoff, Groningen and NorthHolland, Amsterdam, 1969. [139] 

- C. G. Lekkerkerker and J. Ch. Boland (1962), "Representation of a finite graph by a set of intervals on the real line", _Fundamenta Mathematicae_ 51 (1962) 45-64. [280] 

- A. K. Lenstra, H. W. Lenstra, Jr. and L. Lovasz (1982), "Factoring polynomials with rational coefficients", _Mathematische Annalen_ 261 (1982) 515-534. [133, 149] 

- H. W. Lenstra, Jr. (1983), "Integer programming with a fixed number of variables", _Mathematics of Operations Research_ 8 (1983) 538-548. [124, 193, 195] 

- A. Yu. Levin (1965), "On an algorithm for the minimization of convex functions" (in Rus­ sian), _Doklady Akademii Nauk SSSR_ 160 (1965) 1244-1247 (English translation: _Soviet Mathematics Doklady_ 6 (1965) 286-290). [65] 

- M. V. Lomonosov (1979), "Multiflow feasibility depending on cuts", _Graph Theory Newsletter 9_ (1) (1979) 4. [268] 

- L. Lovasz (1970), "Subgraphs with prescribed valencies", _Journal of Combinatorial Theory_ 8 (1970) 391-416. [259] 

- L. Lovasz (1972), "Normal hypergraphs and the perfect graph conjecture", _Discrete Mathemat­ ics 2_ (1972) 253-267. [277] 

- L. Lovasz (1975), "2-Matchings and 2-covers of hypergraphs", _Acta Mathematica Academiae Scientiarum Hungaricae_ 26 (1975) 433-444. [261, 262] 

- L. Lovasz (1976), "On two minimax theorems in graph", _Journal of Combinatorial Theory (B)_ 21 (1976) 96-103. [246] 

- L. Lovasz (1979), "On the Shannon capacity of a graph", _IEEE Transactions on Information Theory_ 25 (1979) 1-7. [285] 

- L. Lovasz (1980), "Matroid matching and some applications", _Journal of Combinatorial Theory B_ 28 (1980) 208-236. [309] 

- L. Lovasz (1983a), "Perfect graphs", in: L. W. Beineke and R. J. Wilson (eds.), _Selected Topics in Graph Theory 2,_ Academic Press, London, 1983, 55-87. [283] 

- L. Lovasz (1983b), "Submodular functions and convexity", in: A. Bachem, M. Grotschel and B. Korte (eds.), _Mathematical Programming: The State of the Art, Bonn, 1982,_ Springer, Berlin, 1983,235-257. [311]

<!-- page 354 -->

- 342 References 

- **L. Lovasz (1986),** **_An Algorithmic Theory of Numbers, Graphs and Convexity_ (CBMS-NSF** Regional Conference Series in Applied Mathematics 50), S1AM, Philadelphia, Pennsylvania, 1986. [195] 

- L. Lovasz and M. D. Plummer (1986), _Matching Theory,_ Akademiai Kiado, Budapest, 1986. [230] 

- C. L. Lucchesi (1976), "A minimax equality for directed graphs", Ph. D. Thesis, University of Waterloo, Waterloo, Ontario, 1976. [252] 

- C. L. Lucchesi and D. H. Younger (1978), "A minimax theorem for directed graphs", _Journal_ **_of the London Mathematical Society (2)_ 17 (1978) 369-374. [251]** 

- G. Lueker (1974), "Structured breadth first search and chordal graphs", Technical Report TR-158, Princeton University, Princeton, New Jersey, 1974. [281] 

- W. Mader (1983), "On n-edge-connected digraphs", _Annals of Discrete Mathematics_ 17 (1983) 439-441. [225, 247] 

- **M. Marcus and H. Mine (1964),** **_A Survey of Matrix Theory and Matrix Inequalities,_ Allyn** and Bacon, Boston, Mass., 1964. [1] 

- A. B. Marsh (1979), "Matching algorithms", Ph. D. Thesis, Johns Hopkins University, Baltimore, Maryland, 1979. [257, 258] 

- J. F. Maurras, K. Truemper and M. Akgiil (1981), "Polynomial algorithms for a class of linear programs", _Mathematical Programming_ 21 (1981) 121-136. [282] 

- N. Megiddo (1983), "Towards a genuinely polynomial algorithm for linear programming", **_SIAM Journal on Computing_ 12 (1983) 347-353. [189]** 

- K. Menger (1927), "Zur allgemeinen Kurventheorie", _Fundamenta Mathematicae_ 10 (1927) 96-115. [238] 

- H. Meyniel (1976), "On the perfect graph conjecture", _Discrete Mathematics_ 16 (1976) 339-342. [281] 

- H. Meyniel (1985), "A new property of imperfect graphs and some consequences", Working Paper, E. R. 1975 CNRS, Paris, 1985. [283] 

- S. Micali and V. V. Vazirani (1980), "An _0(V_<sup>_l_</sup> _^_<sup>_2_</sup> _E)_ algorithm for finding a maximum matching in general graphs", in: 21st Annual Symposium on Foundations of Computer Science (Syracuse, New York), IEEE, New York, 1980, 17-27. [255] 

- **G. J. Minty (1960), "Monotone networks",** **_Proceedings of the Royal Society of London, Series_** _A_ 257 (1960) 194^212. [238] 

- G. J. Minty (1980), "On maximal independent sets of vertices in claw-free graphs", _Journal of Combinatorial Theory B_ 28 (1980) 284-304. [282, 302] 

- E. F. Moore (1959), "The shortest path through a maze", Proceedings of the International Symposium on Switching Theory 1957, Part II, Harvard University Press, Cambridge, Mas­ sachusetts, 1959, 285-292. [235] 

- J. Munkres (1957), "Algorithms for the assignment and transportation problems", _Journal of_ **_the Society for Industrial and Applied Mathematics_ 5 (1957) 32-38. [233]** 

- C. St. J. A. Nash-Williams (1961), "Edge-disjoint spanning trees of finite graphs", _Journal of_ **_the London Mathematical Society_ 36 (1961) 445-450. [251]** 

- C. St. J. A. Nash-Williams (1964), "Decomposition of finite graphs into forests", _Journal of the_ **_London Mathematical Society_ 39 (1964) 12. [251]** 

- G. L. Nemhauser and L. E. Trotter (1974), "Properties of vertex packing and independence system polyhedra", _Mathematical Programming 6_ (1974) 48-61. [301] 

- G. L. Nemhauser and L. A. Wolsey (1981), "Maximizing submodular set functions: formulations and analysis of algorithms", _Annals of Discrete Mathematics_ 11 (1981) 279-301. [311] 

- I. Niven and H. S. Zuckerman (1980), _Introduction to the Theory of Numbers_ (4-th edition), Wiley, New York, 1980. [134]

<!-- page 355 -->

- T. R. F. Nonweiler (1984), _Computational Mathematics_ — _An Introduction to Numerical Approximation,_ Ellis Horwood, Chichester, 1984. [134] 

- A. M. Odlyzko and H. J. J. te Riele (1985), "Disproof of the Mertens conjecture", _Journal fur die Reine und Angewandte Mathematik_ 357 (1985) 138-160. [149] 

- H. Okamura (1983), "Multicommodity flows in graphs", _Discrete Applied Mathematics 6_ (1983) 55-62. [268] 

- H. Okamura and P. D. Seymour (1981), "Multicommodity flows in planar graphs", _Journal of Combinatorial Theory (B)_ 31 (1981) 75-81. [268] 

- A. Orden (1956), "The transhipment problem", _Management Science 2_ (1956) 276-285. [238] 

- O. Ore (1957), "Graphs and subgraphs I", _Transactions of the American Mathematical Society_ 84 (1957) 109-136. [255] 

- O. Ore (1959), "Graphs and subgraphs II", _Transactions of the American Mathematical Society_ 93 (1959) 185-204. [255] 

- J. B. Orlin (1987), "Genuinely polynomial simplex and non-simplex algorithms for the minimum cost flow problem", _Operations Research,_ to appear. [238] 

- G. I. Orlova and Y. G. Dorfman (1972), "Finding the maximum cut in a graph" (in Russian), Izvestija Akademii Nauk SSSR, Tehniceskaja Kibernetika (1972) (3) 155-159, (English translation: _Engineering Cybernetics_ 10 (3) (1972) 502-506). [250] 

- M. W. Padberg (1973), "On the facial structure of set packing polyhedra", _Mathematical Programming 5_ (1973) 199-215. [301] 

- M. W. Padberg (1975), "A note on zero-one programming", _Operations Research_ 23 (1975) 833-837. [301] 

- M. W. Padberg and M. Grotschel (1985), "Polyhedral computations", in: E. L. Lawler, J. K. Lenstra, A. H. G. Rinnooy Kan and D. Shmoys (eds.), _The Traveling Salesman Problem,_ Wiley, Chichester, 1985, 307-360. [223, 263, 265] 

- M. W. Padberg and M. R. Rao (1981), "The Russian method for linear programming III: Bounded integer programming", Research Report 81-39, New York University, Graduate School of Business Administration, New York, 1981. [65] 

- M. W. Padberg and M. R. Rao (1982), "Odd minimum cut-sets and b-matchings", _Mathematics of Operations Research 1_ (1982) 67-80. [46, 207, 223, 257, 258, 259, 263] 

- M. W. Padberg and G. Rinaldi (1987), "Optimization of a 532 city symmetric travelling salesman problem by branch and cut", _Operations Research Letters 6_ (1987) 1-7. [265] 

- M. W. Padberg and L. A. Wolsey (1984), "Fractional covers for forests and matchings", _Mathematical Programming_ 29 (1984) 1-14. [217] 

- C. H. Papadimitriou (1976), "On the complexity of edge traversing", _Journal of the Association for Computing Machinery_ 23 (1976) 544-554. [262] 

- C. H. Papadimitriou and K. Steiglitz (1982), _Combinatorial Optimization: Algorithms and Complexity_ Prentice-Hall, Englewood Cliffs, New Jersey, 1982. [236, 239] 

- K. R. Parthasarathy and G. Ravindra (1976), "The strong perfect graph conjecture is true for K1,3-free graphs", _Journal of Combinatorial Theory (B)_ 21 (1976) 212-223. [282] 

- O. Perron (1913), _Die Lehre von den Kettenbriichen,_ Teubner, Leipzig, 1913 (2nd revised edition: 1929, (reprinted: Chelsea, New York, 1950), 3rd revised edition: Teubner, Stuttgart, 1954 (Vol. I), 1957 (Vol. II)). [134] 

- G. Polya and G. Szegö (1978), _Problems and Theorems in Analysis I: Series, Integral Calculus, Theory of Functions,_ (Corrected Printing), Springer-Verlag, Berlin, 1978. [93] 

- A. van der Poorten (1979), "A proof that Euler missed ... Apery's proof of the irrationality C(3). An informal report", _The Mathematical Intelligencer_ 1 (1978/1979) 195-203. [35] 

- R. C. Prim (1957), "Shortest connection networks and some generalizations", _The Bell System Technical Journal_ 36 (1957) 1389-1401. [235, 247] 

- W. R. Pulleyblank (1973), "Faces of matching polyhedra", Ph. D. Thesis, University of Waterloo, Waterloo, Ontario, 1973. [257, 258]

<!-- page 356 -->

344 References 

- W. R. Pulleyblank (1980), "Dual integrality in ^-matching problems", _Mathematical Program­ ming Study_ 12 (1980) 176-196. [257] 

- W. R. Pulleyblank (1981), "Total dual integrality and 6-matchings", _Operations Research Letters_ 1 (1981) 28-30. [257] 

- R. Rado (1942), "A theorem on independence relations", _The Quarterly Journal of Mathematics_ Oxford (2) 13 (1942) 83-89. [304] 

- R. Rado (1957), "A note on independence functions", _Proceedings of the London Mathematical Society_ 7 (1957) 300-320. [304] 

- A. Recski (1988), _Matroid Theory and its Applications in Electrical Networks and Statics,_ Springer, Heidelberg, 1988, to appear. [211] 

- R. T. Rockafellar (1970), _Convex Analysis,_ Princeton University Press, Princeton, New Jersey, 1970. [1] 

- A. van Rooij and H. Wilf (1965), "The interchange graph of a finite graph", _Acta Mathematica Academiae Scientiarum Hungaricae_ 16 (1965) 263-269. [280] 

- D. J. Rose and R. E. Tarjan (1975), "Algorithmic aspects of vertex elimination", in: Proceedings of the 7th Annual ACM Symposium on the Theory of Computing (Albuquerque, New Mexico, 1975), ACM, New York, 1975, 245-254. [281] 

- D. J. Rose, R. E. Tarjan and G. S. Lueker (1976), "Algorithmic aspects of vertex elimination on graphs", _SI AM Journal on Computing_ 5 (1976) 266-283. [281] 

- H. Sachs (1970), "On the Berge conjecture concerning perfect graphs", in: R. Guy, H. Hanani, N. Sauer and J. Schonheim (eds.), _Combinatorial Structures and Their Applications,_ Gordon and Breach, New York, 1970, 377-384. [281] 

- N. Sbihi (1978), "Etude des stables dans les graphes sans etoile", M. Sc. Thesis, Universite Scientifique et Medicale, Grenoble, 1978. [282, 302] 

- N. Sbihi (1980), "Algorithme de recherche d'un stable de cardinality maximum dans un graphe sans etoile", _Discrete Mathematics_ 29 (1980) 53-76. [282, 302] 

- W. M. Schmidt (1980), _Diophantine Approximation,_ Lecture Notes in Mathematics 785, Springer-Verlag, Berlin, 1980. [146] 

- C. P. Schnorr (1985), "A hierarchy of polynomial time basis reduction algorithms", in: L. Lovasz and E. Szemeredi (eds.), _Theory of Algorithms,_ North-Holland, Amsterdam, 1985, 375-386. [146] 

- R. Schrader (1982), "Ellipsoid methods", in: B. Korte (ed.), _Modern Applied Mathematics_ — _Optimization and Operations Research,_ North-Holland, Amsterdam, 1982, 265-311. [65] 

- A. Schrijver (1980a), "On cutting planes", _Annals of Discrete Mathematics_ 9 (1980) 291-296. [13] 

- A. Schrijver (1980b), "A counterexample to a conjecture of Edmonds and Giles", _Discrete Mathematics_ 32 (1980) 213-214. [252] 

- A. Schrijver (1982), "Min-max relations for directed graphs", _Annals of Discrete Mathematics_ 16 (1982) 261-280. [252] 

- A. Schrijver (1983), "Packing and covering of crossing families of cuts", _Journal of Combina­ torial Theory (B)_ 35 (1983) 104-128. [252] 

- A. Schrijver (1984), "Total dual integrality from directed graphs, crossing families, and suband supermodular functions", in: W. R. Pulleyblank (ed.), _Progress in Combinatorial Optimization,_ Academic Press, Toronto, 1984, 315-361. [324] 

- A. Schrijver (1986), _Theory of Linear and Integer Programming,_ Wiley, Chichester, 1986. [1, 199] 

- A. Schrijver and P. D. Seymour (1977), "A proof of total dual integrality of matching polyhedra", Report ZN 79/77, Mathematisch Centrum, Amsterdam, 1977. [259] 

- P. D. Seymour (1977), "The matroids with the max-flow min-cut property", _Journal of Combi­ natorial Theory (B)_ 23 (1977) 189-222. [261]

<!-- page 357 -->

- P. D. Seymour (1979), "On multicolourings of cubic graphs, and conjectures of Fulkerson and Tutte", Proceedings of the London Mathematical Society (3) 38 (1979) 423-460. [262] 

- P. D. Seymour (1980a), "Decomposition of regular matroids", _Journal of Combinatorial Theory B_ 28 (1980) 305-359. [200, 282] 

- P. D. Seymour (1980b), "Four-terminus flows", _Networks_ 10 (1980) 79-86. [268] 

- P. D. Seymour (1981a), "On odd cuts and plane multicommodity flows", Proceedings of the London Mathematical Society (3) 42 (1981) 178-192. [261, 268] 

- P. D. Seymour (1981b), "Matroids and multicommodity flows", _European Journal of Combi­ natorics 2_ (1981) 257-290. [250] 

- N. Z. Shor (1970a), "Utilization of the operation of space dilatation in the minimization of convex functions" (in Russian), _Kibernetika (Kiev)_ 1970 (1) (1970) 6-12 (English translation: _Cybernetics 6_ (1970) 7-15). [65] 

- N. Z. Shor (1970b), "Convergence rate of the gradient descent method with dilatation of the space" (in Russian), _Kibernetika (Kiev)_ 1970 (2) (1970) 80-85 (English translation: _Cybernetics_ 6 (1970) 102-108). [65] 

- N. Z. Shor (1977), "Cut-off method with space extension in convex programming problems" (in Russian), _Kibernetika (Kiev)_ 1977 (1) (1977) 94-95 (English translation: _Cybernetics_ 13 (1977) 94-96). [56, 65] 

- N. Z. Shor and V. I. Gershovich (1979), "Family of algorithms for solving convex programming problems" (in Russian), _Kibernetika (Kiev)_ 1979 (4) (1979) 62-67 (English translation: _Cybernetics_ 15 (1979) 502-508). [94] 

- S. Smale (1983), "On the average number of steps in the simplex method of linear programming", _Mathematical Programming 21_ (1983) 241-262. [42] 

- G. Sonnevend (1986), "An "analytical centre" for polyhedrons and new classes of global algorithms for linear (smooth, convex) programming", in: A. Prekopa, J. Szelezsan and B. Strazicky (eds.), _System Modelling and Optimization_ (Proceedings of the 12-th IFIP Conference, Budapest, 1985), Lecture Notes in Control and Information Sciences 84, Springer, Berlin 1986, 866-875. [66] 

- J. Stoer and C. Witzgall (1970), _Convexity and Optimization in Finite Dimensions I,_ Springer, Berlin, 1970. [1] 

- G. Strang (1980), _Linear Algebra and Its Applications,_ (2nd edition), Academic Press, New York, 1980. [1] 

- V. Strassen (1973), "Vermeidung von Divisionen", _Journal fur die Reine und Angewandte Mathematik_ 264 (1973) 184-202. [40] 

- E. Tardos (1985), "A strongly polynomial minimum cost circulation algorithm", _Combinatorica_ 5 (1985) 247-255. [189, 238] 

- E. Tardos (1986), "A strongly polynomial algorithm to solve combinatorial linear programs", _Operations Research_ 34 (1986) 250-256. [158, 189, 190] 

- R. E. Tarjan (1974), "A good algorithm for edge-disjoint branchings", _Information Processing Letters_ 3 (1974) 51-53. [246] 

- R. E. Tarjan (1977), "Finding optimum branchings", _Networks_ 7 (1977) 25-35. [242] 

- R. E. Tarjan (1986), "Algorithms for maximum network flow", _Mathematical Programming Study 26_ (1986) 1-11. [237] 

- C. Thomassen (1985), "Even cycles in directed graphs", _European Journal of Combinatorics_ 6 (1985) 85-89. [236] 

- L. E. Trotter (1977), "Line perfect graphs", _Mathematical Programming_ 12 (1977) 255-259. [281] 

- K. Truemper (1987), "A decomposition theory for matroids V: testing of matrix total unimodularity", Working Paper, University of Texas at Dallas, Richardson, Texas, January 1987. [201]

<!-- page 358 -->

- W. T. Tutte (1947), "The factorization of linear graphs", _Journal of the London Mathematical Society_ 22 (1947) 107-111. [204, 255] 

- W. T. Tutte (1952), "The factors of graphs", _Canadian Journal of Mathematics_ 4 (1952) 314-328. [255, 258] 

- W. T. Tutte (1954), "A short proof of the factor theorem for finite graphs", _Canadian Journal of Mathematics_ 6 (1954) 347-352. [255] 

- W. T. Tutte (1961), "On the problem of decomposing a graph into _n_ connected factors", _Journal_ **_of the London Mathematical Society_ 36 (1961) 221-230. [251]** 

- W. T. Tutte (1974), "Spanning subgraphs with specified valencies", _Discrete Mathematics 9_ (1974) 97-108. [259] 

- W. T. Tutte (1978), "The subgraph problem", _Annals of Discrete Mathematics_ 3 (1978) 289-295. [259] 

- V. G. Vizing (1964), "On an estimate of the chromatic class of a p-graph" (in Russian), _Diskretnyi Analiz_ 3 (1964) 25-30. [209] 

- S. Warshall (1962), "A theorem on boolean matrices", _Journal of the Association for Computing Machinery 9_ (1962) 11-12. [235] 

- D. J. A. Welsh (1976), _Matroid Theory,_ Academic Press, London, 1976. [211] 

- S. H. Whitesides (1984), "A classification of certain graphs with minimal imperfection proper­ ties", **_Annals of Discrete Mathematics_ 21 (1984) 207-218. [281]** 

- M. A. Yakovleva (1959), "A problem on minimum transportation cost", in: V. S. Nemchi- **nov (ed.),** **_Applications of Mathematics in Economic Research,_ Izdat. Social'no-Ekon. Lit.,** Moscow, 1959, 390-399. [238] 

- B. Yamnitsky and L. A. Levin (1982), "An old linear programming algorithm runs in polynomial time", in: 23rd Annual Symposium on Foundations of Computer Science, IEEE, New York, 1982, 327-328. [65, 104] 

- A. C. Yao (1975), "An _(\E\loglog\V\)_ algorithm for finding minimum spanning trees", _Infor­ mation_ **_Processing Letters 4_ (1975) 21-23. [247]** 

- D. B. Yudin and A. S. Nemirovskii (1976a), "Evaluation of the informational complexity of mathematical programming problems" (in Russian), _Ekonomika i Matematicheskie Metody_ 12 (1976) 128-142 (English translation: _Matekon_ 13 (2) (1976-7) 3-25). [65] 

- D. B. Yudin and A. S. Nemirovskii (1976b), "Informational complexity and efficient methods for the solution of convex extremal problems" (in Russian), _Ekonomika i Matematicheskie Metody_ 12 (1976) 357-369 (English translation: _Matekon_ 13 (3) (1977) 25-45). [65, 94, 107]

<!-- page 359 -->

### **Notation Index** 

In the order of first occurrence in the text. 

|IR||set of real numbers|
|---|---|---|
|Q||set of rational numbers|
|<br>_TL_||set of integral numbers|
|N||set of natural numbers|
|**C**||set of complex numbers|
|**R+ **||set of nonnegative reals|
|Q+||set of nonnegative rationals|
|<br>**z+**||set of nonnegative integers|
|R"||set of real n-vectors|
|Q"||set of rational n-vectors|
|_Z_<sup>_n_</sup>||set of integral n-vectors|
|N"||<br>set of natural n-vectors|
|C"||set of complex n-vectors|
|||<br>set of mappings from_E to R_|
|**/**||incidence vector of_F_|
||_2_|transpose vector|
||2|<br>lower integer part of a|
|**M**|2|<br>upper integer part of a|
|**r«j**|2|<br>integer nearest to a|
||2|_M_subset of_N_|
|M czN|_2_|<br>_M_strict subset of_N_|
|_M\N_|_2_|difference of sets_M_and_N_|
|_MAN_|_2_|symmetric difference of sets M and_N_|
|_2_<sup>_M_</sup>|_2_|power set of_M_|
|_M + N_|_2_|sum of sets_M_and_N_|
|_-M_|_2_|negative set of M|
|_OLM_|2|<br>a multiple of a set_M_|
|_M-N_|_2_|algebraic difference of sets M and_N_|
|**_nmxn_**|_2_|set of mxn-matrices with entries in_R_|
|_AU _|_2_|submatrix with row index set / and column index set_J_|
|**_4_**|_2_|<br>_i-th_row of matrix_A_|
|**_._**<br>_A-J_|_2_|_j-th_column of matrix_A_|
|<br>_I_|_2_|identity matrix|
|_In_|2|<br>identity matrix of dimension_n_|
|0|_2_|zero vector or matrix|
|H|2|<br>vector with all entries equal to 1|
||2|7-th unit vector|
|diag(x)|2|<br>diagonal matrix, with diagonal_x\,_...,<br>_xn _|
|det(^)|_2_|determinant of matrix_A_|
|_ti{A)_|_2_|trace of matrix_A_|

<!-- page 360 -->

|**_A'_**<sup>**_x_**</sup>|3|<br>inverse of matrix_A_|
|---|---|---|
|lin(S)|3|<br>linear hull of_S_|
|cone(S)|3|<br>conical hull of_S_|
|aff(S)|3|<br>affine hull of_S_|
|rank(S)|3|<br>rank of_S_|
|arank(S)|3|<br>affine rank of_S_|
|dim(S)|3|<br>dimension of_S_|
|rank_(A)_<br>|3|<br>rank of matrix_A_|
|**_A_**<sup>**_\H_**</sup>|4|root of a positive definite matrix_A_|
|**llxll**|5|Euclidean norm of_x_|
|**Nil**|5|1-normof_x_|
|**II* II oo**|5|maximum norm of_x_|
|**_\M\A _**|5|ellipsoidal norm of_x_|
|<br>diam(K)|6|diameter of_K_|
|width(X)|6|width of_K_|
|**_S(K,e)_**|6|ball of radius e around_K_|
|**_S(a,s)_**|6|ball of radius e around_a_|
|**_S(K,-e)_**|6|interiore-ballof_K_|
|**_\ubN(A)_**|7|matrix norm subordinate to_N_|
|Mil|7|spectral norm of matrix_A_|
|<br>**Mllao**|7|row sum norm of matrix_A_|
|**Mill**|7|column sum norm of matrix_A_|
|Mb|8|Frobenius norm of matrix_A_|
|**Mil max**|8|max-norm of matrix_A_|
|rec(S)|10|recession cone of_S_|
|lineal(S)|10|lineality space of 5|
|5°|11|polar cone of S|
|5*|11|polar of_S_|
|bl(S)|11|blocker of_S_|
|abl(S)|11|antiblocker of_S_|
|**_G = (V,E)_**|17|graph|
|**0**|17|edge of a graph connecting / and_j_|
|**_T(W)_**|17|set of neighbors of_W_|
|**_T(v)_**|17|set of neighbors of_v_|
|**_S(v)_**|17|star of_v_|
|**_S(W)_**|17|cut induced by_W_|
|**_E(W)_**|17|set of edges with both endnodes in_W_|
|**_V(F)_**|17|set of nodes covered by edges in_F_|
|**_G-W_**|17|subgraph of_G_obtained by deleting node set_W_|
|**_G[W]_**|17|subgraph of_G_induced by_W_|
|**_G-F_**|17|subgraph of G obtained by deleting edge set_F_|
|**_G-v_**|17|<br>subgraph of G obtained by deleting node_v_from G|
|**_G-e_**|17|subgraph of G obtained by deleting edge_e_from G|
|**_G- W_**|17|graph obtained from G by contracting node set_W_|
|**_Ge_**|17|<br>graph obtained from G by contracting edge_e_|
|**_G-F_**|17|graph obtained from G by contracting edge set_F_|
|**_Kn _**|18|complete graph on_n_nodes|
|**_Km,n_**|18|complete bipartite graph with color classes of|
|||cardinality_m_and_n_|
|**_G_**|18|complementary graph of G|
|L(G)|18|line graph of G|

<!-- page 361 -->

|_D = (V,A)_<br>|18<br>|digraph<br>|
|---|---|---|
|_(u,v)_|18|arc of a digraph from_u_to_v_|
|<br>_V(B)_|18|<br>set of nodes covered by arcs in_B_|
|_A{W)_|18|set of arcs with both endnodes in_W_|
|_8 + {v)_|18|set of arcs leaving_v_|
|_S-(v)_|18|set of arcs entering_v_|
|_S(v)_|18|set of arcs leaving or entering_v_|
|_S + (W)_|18|set of arcs leaving_W_|
|_8~(W)_|18|set of arcs entering_W_|
|_3(W)_|18|set of arcs leaving or entering_W_|
|_0>_|24|problems solvable in polynomial time|
|_0(g(n))_|24|of order g|
|_JV0>_|24|problems solvable in nondeterministic polynomial time|
|co-C|25|problems complementary to C|
|_co-AW_|25|problems complementary to_Jf&_|
|_(x)_|30|encoding length of_x_|
|_(A,b,c)_|30|encoding length of a linear program|
|SOPT|47|strong optimization problem|
|SVIOL|47|<br>strong violation problem|
|SNEMPT|47|<br>strong nonemptiness problem|
|SVAL|47|strong validity problem|
|SSEP|48|strong separation problem|
|SMEM|48|strong membership problem|
|WOPT|50|weak optimization problem|
|WVIOL|51|weak violation problem|
|WVAL|51|weak validity problem|
|WSEP|51|weak separation problem|
|WMEM|51|weak membership problem|
|WNEMPT|51|weak nonemptiness problem|
|_(K;n,R)_|53|circumscribed convex body_K_|
|_(K;n,R,r)_|53|well-bounded convex body_K_|
|_(K;n,R,r,a0) _|53|centered convex body_K_|
|Name(K)|54|name of convex body_K_|
|<*>|54|encoding length of a convex body_K_|
|hullr(F)|58|t-hullof_F_|
|_ext(F)_|58|set of ^-extremal points|
|<br>_E(A,a)_|67|ellipsoid associated with_A_and_a_|
|vol(E)|67|volume of_E_|
|_Vn _|68|volume of the unit ball in R"|
|_E'(Aa,c)_|70||
|_E'{A,a,c,y)_|71||
|_E"(A,a,c,y)_|72||
|_a0_+l_ffli+ ... + 1[aj_|135|continued fraction|
|_L(bh...,bn) _|139|lattice defined by_b\,..._,<br>_bn _|
|<br>_L*_|150|<br> <br>dual lattice of_L_|
|_(L;n,T)_|151|well-described lattice_L_|
|<br>_(P;n,<p)_|163|well-described polyhedron_P_|
|<br>_(P)_|163|encoding length of a polyhedron_P_|
|<br>ARB(D)|202|polytope of arc sets containing an r-arborescence in_D_|
|PM(G)|205|perfect matching polytope of_G_|
|_y(G)_|208|edge coloring number of_G_|

<!-- page 362 -->

|`A(G)`|`208`|<br>maximum degree of G|
|---|---|---|
|**_(E,J)_**|`211`|<br>matroid|
|`IND(M)`|`213`|<br>matroid polytope of_M_|
|`BL(tf)`|`225`|<br>blocker of hypergraph_H_|
|**_dmt{H)_**|`226`|<br>dominant of hypergraph_H_|
|`v(G)`|`229`|<br>matching number of G|
|_0L(G)_|`229`|<br>stability number of G|
|**_co(G)_**|`229`|<br>clique number of G|
|**_z(G)_**|`229`|<br>node covering number of G|
|**_P(G)_**|`229`|<br>edge covering number of G|
|**_X(G)_**|`229`|<br>coloring number of G|
|**_X(G)_**|`229`|<br>clique covering number of G|
|**_vw(G)_**|`231`|<br>weighted matching number of G|
|**_rw(G)_**|`231`|<br>weighted node covering number of G|
|**_Pw(G)_**|`231`|<br>weighted edge covering number of G|
|**_<*AG)_**|`231`|<br>weighted stability number of G|
|`TSP(G)`|`263`|<br>traveling salesman polytope of G|
|`a(G, w)`|`272`|<br>weighted stability number of G|
|`STAB(G)`|`272`|<br>stable set polytope of G|
|`CSTAB(G)`|`275`|<br>circuit-constrained stable set polytope of G|
|`QSTAB(G)`|`283`|<br>clique-constrained stable set polytope of G|
|**_ABL(H)_**|`284`|<br>antiblocker of hypergraph_H_|
|`admt(tf)`|`284`|<br>antidominant of hypergraph_H_|
|`TH(G)`|`286`||
|**_$(G,w)_**|`286`||
|**_X(G,w)_**|`296`|<br>weighted coloring number of G|
|**_X(G,w)_**|`296`|<br>weighted clique covering number of G|
|**_Pf _**|`306`|<br>polymatroid defined by /|
|<br>**_EJ>f_**|`306`|<br>extended polymatroid defined by /|
|<br>**_f_**|`307`||
|<br>**_fmon_**|`307`|<br>monotonization of submodular function /|
|<br>**_(f)_**|`308`|<br>encoding length of a submodular function /|
|<br>**_f_**|`314`||
|<br>**_Pf(V)_**|`316`|<br>polymatroid on intersecting family ^|
|**_EPfm _**|`316`|<br>extended polymatroid on intersecting family ^|

<!-- page 363 -->

### **Author Index** 

Adleman, L. 221, 331 Agmon, S. 35 Aho, A. V. 21,331 Akgul, M. 282, 342 Apery, R. 35, 343 Avi-ltzhak, B. 332 Babai, L. 149, 195, 331 Bachem, A. 45, 150, 339, 341 Balas, E. 301, 302, 331 Balinski, M. L. 233, 331 Barahona, F. 249, 250, 254, 262, 331 Barany, I. 127, 331 Beineke, L. W. 341 Bellman, R. 337, 339 Berge, C. 16, 255, 256, 277, 279, 280, 282, 283, 331, 332, 344 Berkowitz, S. J. 40, 332 Betke, U. 66, 332 Bixby, R. E. vii, 211, 332 Bland, R. E. 42, 65, 71, 72, 82, 94, 107, 248, 282, 332 Bock, F. 242, 332 Boland, J. Ch. 280, 341 Bollobas, B. 16, 332 Bondy, J. A. 16, 332 Bonnesen, T. 49, 332 Booth, K. S. 280, 332 Borgwardt, K. H. 42, 64, 332 Boruvka, O. 247, 332 Bose, R. C. 336 Boulala, M. 274, 332 Brickell, E. F. 221, 332 Burlet, M. 281, 332 

Caratheodory, C. 10, 162, 184 Cassels, J. W. S. 139, 332 Cheriton, D. 247, 332 Cheung, T.-Y. 236, 333 Chu, Y. J. 201, 242, 333 Chvatal, V. 1, 13, 273, 274, 281, 282, 302, 332, 333 Conforti, M. 262 Cook, S. A. 28, 333 Cook, W. 259, 333 Cornuejols, G. 265, 333 

Courant, R. 339 Cramer, G. 76 Crowder, H. 46, 265, 333 Cunningham, W. H. 46, 214, 256, 257, 258, 282,310,311,333 Dantzig, G. B. 1, 41, 333, 334, 336 Danzer, L. 69, 333 Dijkstra, E. W. 235, 247, 333 Dilworth, R. R 240, 277, 280, 304, 320, 333 Dinits, E. A. 198, 236, 333 Dirac, G. A. 274, 280, 281, 333 Dirichlet, G. L. 134, 138, 139, 141, 146, 334 Domich, R D. 45, 334 Dorfman, Y G. 250, 343 Duchet, R 282, 332 Duffin, R. J. 274, 334 Ecker, J. G. 64, 334 Edmonds, J. 16, 25, 37, 39, 46, 160, 181, 189, 201, 202, 204, 205, 206, 213, 214, 216, 238, 242, 244, 245, 246, 250, 255, 256, 257, 258, 260, 261, 262, 282, 304, 306, 308, 312, 313, 316, 319, 320, 321, 322, 333, 334, 344 Egervary, E. 200, 231, 232, 334 Elekes, G. 127,334 Elias, P. 199, 335 Emde Boas, P. van 141, 335 Euler, L. 343 Even, S. 255, 280, 335 Faddeev, D. K. 1, 335 Faddeeva, V. N. 1, 335 Farkas, Gy. 15 Feinstein, A. 199, 335 Fenchel, W. 49, 332 Feofiloff, P. 252, 335 Floyd, R. W. 235, 335 Fonlupt, J. 250, 274, 281, 332, 335 Ford, L. R., Jr. 197, 198, 199, 202, 231, 234, 237, 239, 279, 280, 335 Frank, A. vii, 168, 189, 190, 216, 247, 252, 280, 324, 335 Fridman, A. A. 336 Frobenius, F G. 203, 204, 230, 335 Frumkin, M. A. 45, 155,336

<!-- page 364 -->

Fulkerson, D. R. 197, 198, 199, 202, 225, 231, 234, 237, 238, 239, 241, 243, 246, 277, 279, 280, 284, 335, 336 Furedi, Z. 127, 331 Gabow, H. N. 243, 247, 336 Galil, Z. 231,236,243,247,336 Gallai, T. 230, 231, 255, 280, 281, 336 Gantmacher, F. R. 1, 336 Garey, M. R. 21, 28, 219, 272, 336 Gass, S. I. 1, 337 Gathen, J. von zur 45, 155, 337 Gavril, F. 280, 337 Gerards, A. M. H. 274, 275, 337 Gershovich, V. I. 94, 345 Gewirtz, A. 332 Ghellinck, G. de 66, 337 Ghouila-Houri, A. 280, 337 Giles, R. 16, 244, 302, 316, 319, 320, 321, 322, 334, 337, 344 Gill, P. E. 66, 337 Gilmore, P. C. 280, 337 Glover, F. 236, 337 Goffin, J.-L. 65, 122, 337 Goldberg, A. V. 237, 337 Goldfarb, D. 65, 71, 72, 82, 94, 107, 248, 332 Golumbic, M. 283, 337 Gomory, R. E. 13, 233, 248, 249, 257, 331, 337 Graham, R. L. 221, 248, 337 Greenberg, H. 332 Greene, C. 250, 337 Gritzmann, P. 66, 332 Gross, O. A. 280, 336 Grötschel, M. 65, 107, 159, 193, 218, 223, 249, 250, 254, 263, 265, 283, 285, 326, 331, 337, 338, 341, 343 Grünbaum, B. 1, 69, 333, 338 Guy, R. 334, 344 Hadlock, F 250, 338 Hajnal, A. 280, 335, 338 Hall, M., Jr. 231,337, 338 Hanani, H. 334, 344 Hartvigsen, D. B. 265, 338 Hassin, R. 324, 338 Hayward, R. B. 282, 338 Hell, P. 248, 337 Heller, I. 282, 338 Hellman, M. E. 221, 331 Hensel, K. 338 Hermite, C. i, 43, 140, 338 Hoang, C. T. 281, 333 Hoffman, A. J. 199, 238, 239, 241, 280, 282, 337, 339 Holland, O. 223, 338 Holyer, I. 208, 209, 339 Hopcroft, J. E. 21, 231, 274, 339 

Hsu, W.-L. 282, 302, 339 Hu, T. C. 248, 249, 257, 268, 337, 339 Ibarra, O. H. 35, 339 Ikura, Y. 302, 339 Imai, H. 66, 339 Ingleton, A. W. 304, 339 Iri, M. 66,211,339 Jensen, P. M. 309, 339 John, F. 69, 124, 339 Johnson, D. S. 21, 28, 219, 267, 272, 336, 339 Johnson, E. L. 257, 258, 260, 261, 262, 334 Jordan, W. 124 Jiinger, M. _\ii,_ 250, 254, 331, 338 Kannan, R. 45, 151, 334, 339 Kariv, O. 255, 335 Karmarkar, N. 65, 66, 339 Karp, R. M. vii, 28, 65, 189, 231, 238, 239, 249, 265, 334, 339, 340 Karzanov, A V. 252 Khachiyan, L. G. v, 25, 64, 65, 71, 157, 158, 180, 181, 198, 232, 235, 242, 265, 340 Khintchine, A. 132, 136, 340 Kim, C. E. 35, 339 Klee, V. 42, 64, 69, 333, 340 Klingman, D. 236, 337 Knuth, D. E. 250, 340 Konig, D. 25, 209, 210, 230, 231, 232, 238, 240, 277, 279, 280, 305, 332, 340 Konnerth, T. vii Koopmans, T. C. 232, 333 Korte, B. 309, 337, 339, 341, 344 Kozlov, M. K. 181, 340 Kronecker, L. 334 Kruskal, J. B. 199, 247, 282, 339, 340 Kuhn, H. W. 233, 279, 280, 339, 340 Kupferschmid, M. 64, 334 Kuratowski, C. 25 Kwan, M.-K. 262, 340 Lagarias, J. C. 138, 218, 220, 221, 340, 341 Lancaster, P. 1, 341 Las Vergnas, M. 282, 332 Lawler, E. L. 16, 65, 216, 324, 338, 341, 343 Lehman, A. 225, 226, 227, 228, 246, 252, 284, 341 Lekkerkerker, C. G. 139, 280, 341 Lempel, A. 280, 335 Lenstra, A. K. 133, 141, 149, 341 Lenstra, H. W., Jr. v, vi, 124, 133, 134, 141, 149, 162, 193, 195, 196, 341 Lenstra, J. K. 338, 343 Levin, A. Yu. 65, 341 Levin, L. A. 65, 104, 346 Liu, T. H. 201, 242, 333 Lomonossov, M. V. 268, 341

<!-- page 365 -->

Lovasz, L. 65, 107, 133, 140, 141, 149, 159, 160, 181, 193, 195, 218, 230, 246, 259, 261, 262, 275, 277, 283, 285, 309, 311, 326, 334, 337, 338, 341, 342, 344 Löwner, K. 69 Lucchesi, C. L. 251, 252, 253, 254, 321, 342 Lueker, G. S. 280, 281, 332, 342, 344 

Mader, W. 225, 247, 342 Magnanti, T. L. 250, 337 Mahadev, N. V. R. 281, 333 Mahjoub, A. R. 249, 250, 254, 331, 335 Marcus, M. 1, 342 Marsh, A. B., III. 256, 257, 258, 333, 342 Martel, C. U. 324, 341 Maurras, J. F. 282, 342 Megiddo, N. 189, 342 Menger, K. 25, 238, 342 Merkle, R. C. 221, 331 Mertens, F. 149, 343 Meyniel, H. 281, 282, 283, 342 Micali, S. 255, 342 Miller, R. E. 340 Mine, H. 1, 342 Minkowski, H. v, 131, 140, 141, 148 Minty, G. J. 42, 64, 238, 241, 282, 302, 340, 342 Moore, E. F. 235, 342 Moser, J. 339 Mote, J. 236, 337 Motzkin, T. S. 35 Munkres, J. 233, 342 Murray, W. 66, 337 Murphy, F. 332 Murty, U. S. R. 16, 332 Nash-Williams, C. St. J. A. 251, 335, 342 Nemchinov, V. S. 346 Nemhauser, G. L. 282, 301, 302, 311, 339, 342 Nemirovskii, A. S. v, 65, 94, 104, 107, 113, 346 Nesetril, J. 302,331 Niven, I. 134, 342 Nonweiler, T. R. F. 134, 343 Odlyzko, A. M. 149, 218, 220, 221, 341, 343 Okamura, H. 268, 343 Olaru, E. 281 Orden, A. 238, 343 Ore, O. 255, 343 Orlin, J. B. 238, 343 Orlova, G. I. 250, 343 Padberg, M. W. vii, 46, 65, 207, 217, 223, 257, 258, 259, 263, 265, 301, 331, 333, 338, 343 Papadimitriou, C. H. vii, 65, 236, 239, 262, 265, 267, 339, 343 Parthasarathy, K. R. 282, 343 

Perron, O. 134, 343 Picard, E. 338 Plummer, M. D. 230, 342 Pnueli, A. 280, 335 Polya, G. 93, 343 Poorten, A. van der 35, 343 Prekopa, A. 345 Prim, R. C. 235, 247, 343 Pulleyblank, W. R. 160, 181, 250, 257, 258, 259, 265, 332, 333, 334, 338, 343, 344 

Quintas, L. V. 332 

Rado, R. 304, 344 Rao, M. R. vii, 46, 65, 207, 223, 257, 258, 259, 263, 343 Ravindra, G. 282, 343 Recski, A. 211,344 Reinelt, G. vii, 250, 254, 331, 338 Riele, H. J. J. te 149, 343 Rinaldi, G. 265, 343 Rinnooy Kan, A. H. G. 338, 343 Rockafellar, R. T. 1, 344 Rooij, A. van 280, 344 Rose, D. J. 281, 344 Roy, B. 331 Rustin, R. 334 Sachs, H. 281, 344 Sauer, N. 334, 344 Saunders, M. A. 66, 337 Sbihi, N. 282, 302, 344 Schmidt, W. M. 146, 344 Schnorr, C. P. 146, 344 Schönberg, I. J. 35 Schönheim, J. 334, 344 Schrader, R. 65, 344 Schrijver, A. 1, 13, 65, 107, 159, 193, 199, 218, 252, 253, 259, 274, 275, 283, 285, 324, 326, 337, 338, 344 Serre, J.-P. 335 Seymour, P. D. 200, 250, 259, 261, 262, 267, 268, 275, 282, 337, 339, 343, 344, 345 Shamir, A. 221 Shannon, C. E. 199, 335 Sheehan, J. 335 Shisha, O. 340 Shmoys, D. 338, 343 Shor, N. Z. v, 56, 65, 94, 345 Sieveking, M. 45, 155, 337 Smale, S. 42, 345 Sonnevend, G. 66, 345 Specker, E. 337 Spencer, T. 243, 247, 336 Steiglitz, K. 236, 239, 343 Stoer, J. 1, 345 Strang, G. 1, 345 Strassen, V. 40, 337, 345 Strazicky, B. 345

<!-- page 366 -->

Suranyi, J. 280, 338 Szegö, G. 93, 343 Szemeredi, E. 344 Szelezsan, J. 345 Tarasov, S. P. 181, 340 Tardos, E. vi, vii, 158, 168, 169, 189, 190, 198, 238, 335, 345 Tarjan, R. E. 237, 242, 243, 246, 247, 274, 281, 332, 337, 339, 344, 345 Thatcher, J. W. 340 Thomassen, C. 236, 345 Tismenetsky, M. 1, 341 Todd, M. J. 65, 71, 72, 82, 94, 107, 248, 332 Tomlin, J. A. 66, 337 Trotter, L. E„ Jr. 45, 281, 301, 302, 334, 337, 342, 345 Truemper, K. vii, 201, 275, 282, 336, 342, 345 Tucker, A. W 339 Tutte, W. T. 25, 204, 206, 208, 222, 251, 255, 256, 258, 259, 346 Uhry, J. P. 250, 274, 281, 332, 335 Ullman, J. D. 21,331 Vazirani, V. V. 255, 342 Veinott, A. F. 334, 336 

Vial, J. P. 66, 337 Vizing, V. G. 209, 346 Wakabayashi, Y. vii Warshall, S. 235, 346 Welsh, D.J. A. 211, 346 Werra, D. de 281, 333 Whitesides, S. H. 281, 346 Whitman, D. 236, 337 Wilf, H. 280, 344 Wilson, R. J. 341 Witzgall, C. 1, 345 Wolsey, L. A. 217,311, 342, 343 Wright, M. H. 66, 337 

Yakovleva, M. A. 238, 241, 346 Yamnitski, B. 65, 104, 346 Yannakakis, M. 267, 339 Yao, A. C. 247, 346 Younger, D. H. 251, 252, 253, 254, 321, 342 Yu, C. S. 302, 331 Yudin, D. B. v, 65, 94, 104, 107, 113, 346 

Zaw Win vii Zuckerman, H. S. 134, 342

<!-- page 367 -->

**Subject Index** Boldface numbers refer to pages on which items are introduced. 

absolute error **34** 229-233, 273-274, 279, 305 acyclic digraph **20** bipartite planar graph, nearly **274,** 274—275 acyclic subgraph problem **253** bipartition **18** adjacency on a polyhedon 183 block **19** adjacent **17** blocker of a set **11,** 130-131, 188, 225-229 affine combination 3 blocker of a hypergraph **225,** 225-229 affine hull 3, 182-184 blow-up parameter **82** affine rank 3 _b_ -matching 46, **257,** 257-259, 265 affine subspace 3 _b_ -matching polytope **257** bounded set 9 affinely (in)dependent 3 branching **20, 245,** 245-247 algorithm **22,** 22-23 bridge **19** almost bipartite graph **274** antiblocker (of a hypergraph) **284** antiblocker (of a convex set) **11,** 130-131, cactus **274** 188,283 capacitated ^-matching **258** antidominant **11** capacitated (Hitchcock-Koopmans) transpor­ approximation of numbers 29-36 tation problem **232** approximation problem, best **134,** 137 capacitated spanning tree packing problem , diophantine 133-156, **134,** 168-170 **251** , simultaneous diophantine **138,** 138— capacitated weighted (perfect) b-matching 139, 146-156, 168-170 problem **258** arborescence **20,** 201-203, 218, **242,** 242-247 Caratheodory's theorem **10** arborescence packing problem **246** Cauchy-Schwarz inequality 8 arborescence, rooted **20, 201, 242** ceiling 2 arc **18** center of a wheel **300** arithmetic model **32** center of an ellipsoid **67** assignment problem, optimal **232,** 232-233 centered convex set **53** central cut **72** ball of radius _e_ around _K_ 6 central-cut ellipsoid method 86-94, **87** ball of radius e with center _a 6_ centrally symmetric set **123** basic ellipsoid method 73-86, **75** centrally symmetric parallel cuts **72** basic feasible index set **41** characteristic polynomial 4 basic feasible solution **10** Chinese postman problem **262** basic optimum dual solution of a linear pro­ chord **19** gram **185** chordal graph **280** basic solution **10** chromatic index **208** basis 9 circuit **19** basis of a lattice **139** circuit, odd **19,** 272-276 basis of a set in a matroid **21** 1 circuit problem **21** basis, reduced reduced **142,** 142-146 circuit-constrained stable set polytope **275** basis reduction 139-156, 220 circulation **241** beginning state **22** circumscribed convex set **53** best approximation problem **134,** 137 claw **18** binary search method **28** claw-free graph 302 bipartite graph **18,** 200, 204, 208-210, clique **18, 229,** 272-303 

ball of radius _e_ around _K_ 6 ball of radius e with center _a 6_ basic ellipsoid method 73-86, **75** basic feasible index set **41** basic feasible solution **10** basic optimum dual solution of a linear pro­ gram **185** basic solution **10** basis 9 basis of a lattice **139** basis of a set in a matroid **21** 1 basis, reduced reduced **142,** 142-146 basis reduction 139-156, 220 beginning state **22** best approximation problem **134,** 137 binary search method **28** bipartite graph **18,** 200, 204, 208-210,

<!-- page 368 -->

clique constraint **276,** 276-298 clique covering **18** clique covering number **229,** 277-279, 296298 clique number **229** clique tree **264,** 264-265 clique tree inequality **265** clique-constrained stable set polytope **283** closed walk **20** clutter **225** color classes **18** coloring **18** coloring, edge 208-210, 229 coloring number **229,** 277-279, 296-298 column sum norm 7 column vector 1 combination, affine 3 —, conic 3 —, convex 3 —, linear 3 —, proper 3 commodity **266** comparability graph **280** compatible norm 7 complement of a graph **18** complementary problem **25** complementary slackness theorem **15** complete bipartite graph **18** complete graph **18** complexity, space 23-24 complexity theory 21-36 complexity, time 23-24 component of a graph **19** cone 3 conformal clutter **284** conic combination 3 conic hull 3 connected graph **19** connected nodes **19** continued fraction 134-137, **135** continued fraction expansion **135** contraction in a graph **17** contraction in a matroid **212** convergent **135** convex body **53** convex combination 3 convex function 49, 55-56, 188 convex function minimization problem **55, 56** convex hull 3 convex set 3 , 46-132 cross-free **323** crossing family **315,** 315-324 crossing of two sets **244, 323** crypto-analysis 221 cut **17, 198, 201,** 247-254 cut, directed **19, 239, 251,** 251-254, 321 —, odd **205,** 207-208, 256, 256-257, 329 

—, rooted **19,** 197-203, **201,** 242-247, 251254, 305 —, separating _r_ from _s_ 197-201, **198,** 237242, 248-252 cut polytope 248-249 cycle, even 236 —, odd 235-236 decision problem **24** deep cut **72** deep-cut ellipsoid method **83** degree **17,18** deletion in a matroid **212** deletion of a node set **17** deletion of an edge set **17** determinant 2, 30-31, 40 diameter 6, 126 diconnected digraph **19** dicut **19, 239, 251,** 251-254, 321 dicut covering **251,** 251-254, 321 dicut packing problem **251** dicycle **19** digraph **18,** 18-20 dijoin **251,** 251-254, 321 dijoin packing problem **251** dilatation parameter **82** Dilworth truncation **320** Dilworth's theorem **240** dimension 3 diophantine approximation problem 133-156, **134,** 168-170 diophantine approximation problem, simulta­ neous **138,** 138-139, 146-156, 168-170 diophantine equations, linear 11-12, 45, 155156 diophantine inequalities problem, linear 1114, **192,** 192-196 dipath **19** dipath, longest 240 dipath, shortest 234^236 directed cut **19, 239, 251,** 251-254, 321 directed cycle **19** directed cycle packing problem **254** directed graph **18** directed path **19** directed walk **19** distance 5 diwalk **19** dominant **11, 226** down-monotone **11** _d_ -simplex **10** dual basis of a lattice **151** dual lattice **150** dual program **15** dual solution **185,** 185-188, 189-192 duality, linear programming 15 duality theorem **15**

<!-- page 369 -->

edge **17** edge coloring **208,** 208-210, 229 edge coloring number 208, 230 edge covering 229, 229-233, 259 edge covering number **229** edge covering polytope **259** edge of a hypergraph **225** Edmonds' disjoint arborescence theorem 246 Edmonds' perfect matching polytope theorem **205** eigenvalue 4 eigenvector 4 elementary arithmetic operation **32** elementary column operation **43** elimination, Gaussian 36-40 ellipsoid **66,** 66-72 ellipsoid method **64,** 64-101 ellipsoid method, basic 73-86 , central-cut 86-94 , shallow-cut 94-101 ellipsoidal norm 5 encoding 23 encoding length **23, 29-31, 30, 32** encoding length of a convex set **54** a lattice **151** a linear program **30** a number **30** a polyhedron **136** an inequality (system) **30** encoding scheme **22, 23** end state **22** endnode **17, 19** equations, linear 11-12, 36-40 —, linear diophantine 11-12, 45, 155-156 Euclidean distance 5 Euclidean norm 5 Eulerian digraph **19** Eulerian ditrail **19** Eulerian graph **19** Eulerian tour **19** Eulerian trail **19** even circuit **19** even cycle 236 expansion parameter **82** extended polymatroid **306,** 306-324, **316** extremal ray 184 face 9 facet 9 facet-complexity **163,** 163-165 family, crossing **315,** 315-324 —, intersecting **315,** 315-324 —, lattice **313,** 313-319, 325-329 —, ring **313,** 313-319, 325-329 Farkas lemma **12** feasible solution **15** feedback arc set **253,** 253-254 

floor 2 flow **197,** 197-201, 233-242 flow, minimum-cost 238-242 —, multicommodity 266-271 —, multiterminal 249 flow value **197** flow-equivalent **249** forest **20** forest polytope **216,** 216-217 Frobenius' marriage theorem **204** Frobenius norm 8 Fulkerson's optimum arborescence theorem **243** full column rank 3 full row rank 3 full-dimensional 3 fully polynomial approximation algorithm (scheme) **35** function, convex 49, 55-56, 188 function minimization, odd submodular 325329 , submodular **310,** 310-311, **315, 316,** 325-329 function, submodular **304** , 304-308 —, support 49 gain, maximum 241 Gallai graph **281** y-polar **180** gamma-function **68** Gaussian elimination 36-40 general Euclidean norm 5 geometry of numbers 138-156 Gomory-Hu tree **249** Gram-Schmidt orthogonalization **40** graph 16-18, **17** greedy algorithm **212,** 212-213, 246, 306-308 Hadamard inequality 8 half-integer multicommodity flow problem **267** halfspace 9 Hamiltonian circuit **19** Hamiltonian circuit problem **21** Hamiltonian digraph **19** Hamiltonian graph **19** Hamiltonian tour **19** handle **264** head **18** Hermite normal form **43,** 43-45, **155,** 155-156 (Hitchcock-Koopmans) transportation prob­ lem **232** homogenization, 1- **185** _h_ -perfect graph **299** hull, affine 3, 182-184, —, conic 3 —, convex 3 —, linear 3

<!-- page 370 -->

hypergraph **225** hyperplane 9 ideal in a partially ordered set **314** identity matrix 2 incidence vector 1 incident **17** incident from **18** incident to **18** indegree **18** independence testing, linear 40 independent set of a matroid **211** induced graph **17** inequalities, linear 9-13, 41-43, 49, 75, 189 191 inequalities problem, linear diophantine 1114, **192,** 192-196 inequality system 9-11, 75 initial endnode **18** inner product 2 inner radius **53** input of a problem **22** input size **23, 30** instance of a problem **21, 22** integer linear programming 15-16, 192-196 integer linear programming problem **16** integer multicommodity flow problem **267** integral optimization over extended polymatroids **309** integral polyhedron **200** interior e-ball of _K_ 6 internal node **19** intersecting family **315,** 315-324 intersection of convex sets 129-131, 188 intersection of two matroids **214,** 214-218, 306, 310 interval graph **279** inverse matrix 40 isolated node **17** isthmus **19** 

join, _T-_ **259,** 259-262 

Karmarkar's method 65-66 _k_ -connected graph **19** König's edge coloring theorem **209** König's edge covering theorem **230** König's matching theorem **230** 

laminar **317** lattice **139,** 139-156 lattice family **313,** 313-319, 325-329 lattice vector problem, nearest **141** , shortest **140,** 143 leading principal submatrix 2 length **19, 23** line graph **18,** 279, 302 line perfect graph **281** lineality space **10,** 183 

linear combination 3 linear diophantine equations 11-12,45, 155156 linear diophantine inequalities problem 1114, **192** , 192-196 linear equations 11-12, 36-40 linear form problem, small **139,** 147 linear hull 3 linear independence testing 40 linear inequalities 9-13, 41^43, 49, 75, 189191 linear program **14** linear programming 14-16, 41-43, 49, 180, 188,192 linear programming duality 15 linear programming, integer 15-16, 192-196 linear programming problem **14** linear subspace 3 linearly (in) dependent 3 longest branching problem **245** longest dipath problem **240** lower integer part 2 Löwner-John ellipsoid **69,** 69-73, 122-127 _L_ -perfect graph **299** LP-relaxation **16** Lucchesi-Younger theorem **252** matching **17,** 203-208, **229,** 229-233, 253-254, 305 matching, **1-17** —, _b-_ 46, **257,** 257-259, 265 matching number **229** matching polytope 204-206, **255,** 255-256 , _b-_ **257** matching problem **255** matrix 2 matrix norm 7, 7-8 matroid 210-218, **211,** 305-306, 311-313 matroid intersection **214,** 214-218, 306, 310 matroid polytope **213,** 213-218 max-flow min-cut property **226,** 226-229, 252 max-flow min-cut theorem **199, 237** maximum cut problem **249** maximum degree **230** maximum degree problem **209** maximum flow problem **197, 236** maximum norm 5 maximum potential problem **234** maximum (r, s)-cut problem **239** maximum (r, s)-dicut problem **239** maximum (r, s)-flow problem **197, 236** maximum-gain flow problem **241** max-potential min-work theorem **234** membership oracle **54** membership problem, strong **48,** 48-50, 170174 , weak **51,** 51-55, 56-58, 61-63, 102-122,

<!-- page 371 -->

128-132, 170-174 Menger's theorem **238** Meyniel graph **281** minimal face 183 minimization of a submodular function **310,** 310-311,315,316,325-329 minimum basis problem **140** minimum cut problem **247, 248** minimum degree **230** minimum dicut problem **251** minimum dijoin problem **251** minimum feedback arc set problem **253** minimum multicommodity cut problem **267** minimum odd cut problem **257** minimum potential problem **240** minimum rooted cut problem **245** minimum (r, s)-cut problem **237** minimum (r,s)-flow problem **239** minimum spanning tree problem **247** minimum strongly connected subdigraph problem **247** minimum weighted clique covering problem **296,** 296-298 minimum weighted coloring problem **296,** 296-298 minimum weighted perfect matching problem **204** minimum weighted T-cut problem **207, 258** minimum weighted T-join problem **260** minimum-cost circulation problem **241** minimum-cost flow problem **238,** 238-242 min-potential max-work theorem **240** multicommodity cut **267** multicommodity cut packing problem **267** multicommodity flow problem **266,** 266-271 multicommodity path **267** multiterminal flow problem **249** 

name of a convex set 53 named convex set 53 nearest lattice vector problem **141** nearly bipartite planar graph **274** neighbor **17** network flow problem 197-201, 233-242, **234** network synthesis problem **248** node **17,18** node covering **229,** 229-233 node covering number **229** node of a hypergraph **225** nondeterministic polynomial time algorithm 24-26, 25, 56-63 nonemptiness problem, strong **47,** 47-48, 75, 171, 173-178 , weak 51, 51-53, 171 nonsingular matrix 3 norm 5, 5-8, 125-126, 148 normal form, Hermite 43-45, 155-156 

_NP_ -complete **28, 29** _NP_ -easy **29** _NP_ -equivalent **29** _NP_ -hard **29** objective function 15 odd antihole inequality **301** odd circuit **19,** 272-276 odd circuit constraints 273 odd cut **205,** 207-208, **256,** 256-257, 329 odd cut constraints **205** odd cycle 235-236 odd submodular function minimization 325329 odd wheel constraints **300,** 300-301 optimal assignment problem **232,** 232-233 optimal solution 15 optimization oracle 55 optimization over extended polymatroids **309** optimization over intersections of extended polymatroids **310** optimization over polymatroids **309** optimization problem, strong **47,** 47-50, 162— 163, 171-172, 179-180, 191-192 , weak 50, 50-53, 102-122, 170-174, 173 optimum dual solution **185,** 185-188, 189-192 oracle 26-29, **27** oracle algorithm **26** oracle tape 26 oracle-polynomial time algorithm **27,** 54 order of a graph **17** origin **19** orthogonal 8 orthogonalization, Gram-Schmidt **40** orthonormal representation 285, 285-296 orthonormal representation constraint **285** outdegree **18** outer radius 53 output of a problem **22** 

parallel edges **17** parallel cuts **72** parallelepiped 8 parity graph **281** Parthasarathy-Ravindra graph **282** partially ordered set 240-241, 280 partition matroid **211** path **19** pentagon **19** perfect ^-matching **257** perfect ^-matching polytope **257** perfect graph **276,** 276-298 perfect graph, _h-_ **299** , _SB-_ **299** , _t-_ 272-276, **273** perfect matching **17, 203,** 203-208, 230-233, 255-259 perfect matching polytope **205**

<!-- page 372 -->

perfectly orderable graph **281** permutation graph **280** piece wise linear function **188** pivot element **36** pivoting 36-45 pivoting rule **42** planar graph **18** pointed polyhedron 9 polar **11,** 131, 188 polar cone 11 polar, _y-_ **180** polyhedral cone 9 polyhedral function **188** polyhedron 9, 9-11 polymatroid 304^324, **306, 316** polymatroid, extended **306,** 306-324, **316** polymatroid intersection theorem **316** polynomial approximation algorithm (scheme) **35** polynomial computation algorithm with ab­ solute (relative) error **34** polynomial space algorithm **24** polynomial time algorithm **24, 27, 54** , strongly **32,** 32-33, 188-192, **189,** 238 -, nondeterministic 24-26, **25,** 56-63 polynomial time Turing reduction **28** polynomial transformation **27** polynomially computable from a given input **34** polynomially computable with absolute (rela­ tive) error **34** polytope 9 positive definite matrix 4 positive semidefinite matrix 4 potential **234,** 234^235, 240 power set 2 predecessor **18** primal program **15** principal submatrix 2 problem **21,** 21-22 _Q+_ -max-flow min-cut property **226,** 226-229 Q+-MFMC property **226,** 226-229 quasi parity graph **283** rank of a matrix 3, 40 rank of a matroid **211** r-arborescence **201, 242** r-arborescence problem, shortest **201,** 201203, **242,** 242-243 ray, extremal 184 r-cut **19** realization of an oracle **26** recession cone **10,** 178 recognition problem **279** reduced basis 141-146, **142** reduction, basis 139-156 

relative error **34** removal of a node set **17** removal of an edge set **17** ring family **313,** 313-319, 325-329 root of a digraph **19, 201, 242** root of a matrix 4 rooted arborescence **20, 201, 242** rooted cut **19, 201** rooted cut packing problem **243** row sum norm 7 (r,s)-cut **198** (r,s)-dicut **239** running time function **23, 24** scheme, fully polynomial approximation **35** —, polynomial approximation **35** separating cut **207** separation from extended polymatroids **309** separation oracle **55** separation oracle of a lattice **151,** 151-154 separation problem, shallow 94-101 , strong **48,** 48-50, 170-181 , weak **51,** 51-53, 55, 57-58, 62, 102-122, 128-132, 170-174 series-parallel graph **273** shallow £-cut **98** shallow /^-separation oracle **98** shallow cut **72, 95, 96** shallow separation problem 94-101 shallow separation oracle **95, 101** shallow-/?-cut ellipsoid method **98** shallow-cut ellipsoid method **83,** 94-101, **96** shortest arborescence problem **245** shortest circuit problem **22** shortest (di)path problem **234,** 234-236 shortest lattice vector problem **140,** 143 shortest multicommodity path problem **267** shortest odd cycle problem **235** shortest r-arborescence problem **201, 242** simple graph **17** simplex **10** simplex method 41-43, 64-66 simultaneous diophantine approximation problem **138,** 138-139, 146-156, 168-170 singular matrix 3 size **23, 30** sliding objective function technique **107** small linear form problem **139,** 147 SMEM **48** SNEMPT **47** solution of a problem **21,** 21-22 SOPT **47** space complexity function **24** spanning arborescence **20** spanning tree **20** spanning tree packing problem **251** spectral norm 7

<!-- page 373 -->

split graph 281 tail 18 splitter 327 tape 22 SSEP 48 T-cut 207, 207-208, 257-262, 259, 263 stability number 229, 229-233, 272-303 T-cut packing problem 260 stable set 18, 229, 229-233, 272-303 TDI 16 stable set polytope 272, 272-303 terminal endnode 18 standard form of a linear program 41 terminus 19 standard representation of a polyhedron 9 ^-extremal 58 star 18, 209 MiullofF 58 state 23 time complexity function 23, 23-24, 27 [s,r]-cut 17,19 T-join 259, 259-262 (s, t)-cut 19 T-join packing problem 260 (M)-diwalk 19 tooth 264 step parameter 82 total value of a multicommodity flow 266 strong connector 252, 252-253 totally dual integral 16 strong cut 252 totally primal integral 16 strong membership problem 48, 48-50, 170totally unimodular matrix 199, 199-201, 282174 283 strong nonemptiness problem 47, 47-48, 75, tough ellipsoid 96 172, 173-178 tour 19 strong optimization problem 47, 47-50, 162, r-perfect graph 273, 273-276 162-163, 171-172, 179-180, 191-192 TPI 16 strong perfect graph conjecture 279 trace 2 strong separation problem 48, 48-50, 170-181 trail 19 strong unconstrained convex function mini­ transportation problem 232, 232-233 mization problem 55 transposition 2 strong validity problem 47, 47-50, 170-172 traveling salesman problem 22, 46, 262, 262strong violation problem 47, 47-50, 170-172, 265 179-180 tree 20,247-251,311-313 strongly connected digraph 19 tree, Gomory-Hu 249 strongly connected subdigraph 247, 252-253 triangle 19 strongly perfect graph 282 triangle inequality 5 strongly polynomial time algorithm 32, 32triangulated graph 280, 302 33, 188-192, 189, 238 r-tape /c-oracle Turing machine 26 strongly r-perfect graph 274, 274-275 Turing machine 22, 22-23, 26 _[s,_ t]-walk 19 Turing reduction 28 submodular circulation 320 Tutte-Berge theorem 255 submodular function 304, 304-308 Tutte's perfect matching theorem 204 submodular function minimization 310, 310Tutte-set 206 311,315,316,325-329 uncrossing technique 244 submodular on crossing pairs 315 underlying graph 18 submodular on intersecting pairs 315 unimodular graph 281, 281-282 submultiplicative norm 7 union of convex sets 129, 188 subordinate norm 7 unit ball 6 subset sum problem 218-221, 219 unit vector 2 subtour elimination constraints 263 up-monotone 11 successor 18 upper integer part 2 succinct certificate 25 sum of two sets 128, 188 valid inequality 9 supply-demand theorem 233, 305 validity oracle 55 support function 49 validity problem, strong 47, 47-50, 170-172 SVAL 47 , weak 51, 51-53, 55, 57-58, 62-63, 102SVIOL 47 122, 128-132, 170-172 symmetric difference 2 vertex 9 symmetric matrix 4 vertex of a polyhedron 181, 183, 184, 190-192 system of (linear) equations 9 vertex-complexity 163, 163-165 system of (linear) inequalities 9 violation oracle 55

<!-- page 374 -->

violation problem, strong 47, 47-50, 170-172, 179-180 , weak 50, 51-53, 55, 57-58, 61-62, 102122, 128-132, 170-172 volume 8, 126 

walk 19 

weak constrained convex function minimiza­ tion problem 55 weak membership problem 51, 51-55, 56-58, 61-63, 102-122, 128-132, 170-174 weak membership problem _e CO-JVW_ 57 weak membership problem _e_ **_JfgP_** 56 weak nonemptiness problem 51, 51-53, 171 weak optimization problem 50, 50-53, 102122, 170-174, **173,** 

weak separation problem 51, 51-53, 55, 5758, 62, 102-122, 128-132, 170-174 weak separation problem G _J/&_ 57 weak validity problem 51, 51-53, 55, 57-58, 62-63, 102-122, 128-132, 170-172 weak validity problem _e CO-JY&_ 57 weak validity problem e _JfgP_ 57 

weak violation problem 50, 51-53, 55, 57-58, 61-62, 102-122, 128-132, 170-172 weak violation problem e _JT&_ 57 weakly triangulated graph **282** weighted (perfect) b-matching problem **257** weighted (perfect) matching problem **255, 256** well-bounded convex set 53 well-characterized problem 25 well-described lattice **151** well-described polyhedron **163** wheel constraint **300** width 6, 125 WMEM 51 WNEMPT 51 YVOPT50 WSEP 51 WVAL 51 WVIOL 51 

Z+ -max-flow min-cut property **227,** 227-229, 252 

Z+-MFMC property **227,** 227-229, 252
