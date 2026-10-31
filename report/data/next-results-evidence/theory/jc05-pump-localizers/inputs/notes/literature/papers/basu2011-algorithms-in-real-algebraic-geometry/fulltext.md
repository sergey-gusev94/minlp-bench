<!-- page 1 -->

# **ALGORITHMS IN REAL ALGEBRAIC GEOMETRY: A SURVEY** 

## SAUGATA BASU 

Abstract. We survey both old and new developments in the theory of algorithms in real algebraic geometry – starting from effective quantifier elimination in the first order theory of reals due to Tarski and Seidenberg, to more recent algorithms for computing topological invariants of semi-algebraic sets. We emphasize throughout the complexity aspects of these algorithms and also discuss the computational hardness of the underlying problems. We also describe some recent results linking the computational hardness of decision problems in the first order theory of the reals, with that of computing certain topological invariants of semi-algebraic sets. Even though we mostly concentrate on exact algorithms, we also discuss some numerical approaches involving semi-definite programming that have gained popularity in recent times. 

# 1. Introduction 

We survey developments in the theory of algorithms in real algebraic geometry – starting from the first effective quantifier elimination procedure due to Tarski and Seidenberg, to more recent work on efficient algorithms for quantifier elimination, as well as algorithms for computing topological invariants of semi-algebraic sets – such as the number semi-algebraically connected components, Euler-Poincar´e characteristic, Betti numbers etc. Throughout the survey, the emphasis is on the worst-case complexity bounds of these algorithms, and the continuing effort to design algorithms with better complexity. Our goal in this survey is to describe these algorithmic results (including stating precise complexity bounds in most cases), and also give some indications of the techniques involved in designing them. We also describe some hardness results which show the intrinsic difficulty of some of these problems. 

1.1. **Notation.** We first fix some notation. Throughout, R will denote a **_real closed field_** (for example, the field R of real numbers or Ralg of real algebraic numbers), and we will denote by C the algebraic closure of R. 

A **_semi-algebraic subset_** of R<sup>_k_</sup> is a set defined by a finite system of polynomial equalities and inequalities, or more generally by a Boolean formula whose atoms are polynomial equalities and inequalities. Given a finite set _P_ of polynomials in R[ _X_ 1 _, . . . , Xk_ ], a subset _S_ of R<sup>_k_</sup> is _P_ **_-semi-algebraic_** if _S_ is the realization of a Boolean formula with atoms _P_ = 0, _P >_ 0 or _P <_ 0 with _P ∈P_ (we will call such a formula a quantifier-free _P_ -formula). 

> _Key words and phrases._ Algorithms, Complexity, Semi-algebraic Sets, Betti Numbers . 2000 MATHEMATICS SUBJECT CLASSIFICATION PRIMARY 14P10, 14P25; SECONDARY 68W30 

1

<!-- page 2 -->

SAUGATA BASU 

2 

It is clear that for every semi-algebraic subset _S_ of R<sup>_k_</sup> there exists a finite set _P_ of polynomials in R[ _X_ 1 _, . . . , Xk_ ] such that _S_ is _P_ -semi-algebraic. We call a semialgebraic set a _P_ **_-closed_** semi-algebraic set if it is defined by a Boolean formula with no negations with atoms _P_ = 0, _P ≥_ 0, or _P ≤_ 0 with _P ∈P_ . 

For an element _a ∈_ R we let 



A **_sign condition_** on _P_ is an element of _{_ 0 _,_ 1 _, −_ 1 _}_<sup>_P_</sup> . For any semi-algebraic set _Z ⊂_ R<sup>_k_</sup> the **_realization of the sign condition_** _σ_ **_over_** _Z_ , _R_ ( _σ, Z_ ), is the semi-algebraic set 



and in case _Z_ = R<sup>_k_</sup> we will denote _R_ ( _σ, Z_ ) by just _R_ ( _σ_ ). 

If _P_ is a finite subset of R[ _X_ 1 _, . . . , Xk_ ], we write the set of zeros of _P_ in R<sup>_k_</sup> as 



Given a semi-algebraic set _S ⊂_ R<sup>_k_</sup> , we will denote by _bi_ ( _S_ ) the _i_ -th **_Betti number_** of _S_ , that is the rank of the _i_ -th homology group of _S_ (see [18] for precise definitions of homology groups for semi-algebraic sets defined over arbitrary real closed fields). Note that _b_ 0( _S_ ) is the number of semi-algebraically connected components of _S_ . We will denote by _b_ ( _S_ ) the sum<sup>�</sup> _i≥_ 0<sup>_bi_(</sup><sup>_S_).</sup> 

For _x ∈_ R<sup>_k_</sup> and _r >_ 0, we will denote by B _k_ ( _x, r_ ) (resp. **S**<sup>_k−_1</sup> ( _x, r_ )) the open ball (resp. the sphere) with center _x_ and radius _r_ in R<sup>_k_</sup> . When _x_ = 0, we will write _Bk_ ( _r_ ) (resp. **S**<sup>_k−_1</sup> ( _r_ )) instead of _Bk_ (0 _, r_ ) (resp. **S**<sup>_k−_1</sup> (0 _, r_ )). We will also denote the unit ball (resp. sphere) in R<sup>_k_</sup> centered at 0 by _Bk_ (resp. **S**<sup>_k−_1</sup> ). 

1.2. **Main algorithmic problems.** Algorithmic problems in semi-algebraic geometry typically consist of the following. We are given as input a finite family, _P ⊂_ R[ _X_ 1 _, . . . , Xk_ ]. The main algorithmic problems can be roughly divided into two classes (though we will see later in Section 3.4 how they are related from the point of computational complexity). 

The first class of problems has a logical flavor. It includes the following. 

- Given a quantified _P_ -formula Φ (with or without free variables), the task is to: (1) ( **_The Quantifier Elimination Problem_** ) Compute a quantifier-free formula equivalent to Φ. 

- (2) ( **_The General Decision Problem_** ) This is a special case of the previous problem when Φ has no free variables, and the problem is to decide the truth or falsity of Φ. 

- (3) ( **_The Existential Problem_** ) This is a special case of the last problem when there is exactly one block of existential quantifiers; equivalently, the problem can be stated as deciding whether a given _P_ -semi-algebraic set is empty or not. 

The second class of problems has a more geometric and/or topological flavor. Given a description of a _P_ -semi-algebraic set _S ⊂_ R<sup>_k_</sup> the task is to decide whether certain geometric and topological properties hold for _S_ , and in some cases also

<!-- page 3 -->

3 

computing certain topological invariants of _S_ . Some of the most basic problems include the following. 

- (1) ( **_Deciding Emptiness_** ) Decide whether _S_ is empty or not (this is the same as the Existential Problem described above). 

- (2) ( **_Deciding Connectivity_** ) Given two points _x, y ∈ S,_ decide if they are in the same semi-algebraically connected component of _S_ and if so output a semi-algebraic path in _S_ connecting them. 

- (3) **_(Describing Connected Components)_** Compute semi-algebraic descriptions of the semi-algebraically connected components of _S_ . 

At a slightly deeper level we have problems of a more topological flavor, such as: 

   - (4) **_(Computing Betti Numbers)_** Compute the cohomology groups of _S_ , its Betti numbers, its Euler-Poincar´e characteristic etc.. 

   - (5) **_(Computing Triangulations)_** Compute a semi-algebraic triangulation of _S_ as well as, 

- (6) **_(Computing Regular Stratifications)_** compute a decomposition of _S_ into semi-algebraic smooth pieces of various dimensions satisfying certain extra regularity conditions ( for example, Whitney conditions (a) and(b)). 

- The complexity of an algorithm (see Definition 1.1 below) for solving any of the 

- above problems is measured in terms of the following three parameters: 

   - the number of polynomials, _s_ = card _P_ , 

   - the maximum degree, _d_ = max _P ∈P_ deg( _P_ ), and 

   - the number of variables, _k_ (and in case of quantifier elimination problems, the block decomposition of the _k_ variables). 

**Definition 1.1** (Complexity) **.** A typical input to the algorithms considered in this survey will be a set of polynomials with coefficients in an ordered ring D (which can be taken to be the ring generated by the coefficients of the input polynomials). By **_complexity of an algorithm_** we will mean the number of arithmetic operations (including comparisons) performed by the algorithm in the ring D. In case the input polynomials have integer coefficients with bounded bit-size, then we will often give the bit-complexity, which is the number of bit operations performed by the algorithm. We refer the reader to [18, Chapter 8] for a full discussion about the various measures of complexity. 

The rest of the paper is organized as follows. In Section 2, we describe known algorithms for quantifier elimination in the theory of the reals, starting from Tarski’s algorithm, algorithms via cylindrical algebraic decomposition, and finally more modern algorithms using the critical points method. We also discuss some variants of quantifier elimination problem that arise in applications, as well as certain approaches using complex geometry of polar varieties that give efficient probabilistic algorithms. We also discuss the known lower bounds for real quantifier elimination. 

In Section 3, we concentrate on algorithms for computing topological properties of semi-algebraic sets – including connectivity property via construction of roadmaps, computing the generalized Euler-Poincar´e characteristic of semi-algebraic sets, as well as computing the Betti numbers of semi-algebraic sets. Throughout this section the emphasis is on algorithms with singly exponential complexity bounds. We also discuss certain results that are special to semi-algebraic sets defined by quadratic inequalities, or more generally where the defining polynomials have at most quadratic dependence on most of the variables. We also point out the significance

<!-- page 4 -->

SAUGATA BASU 

4 

of some of the results from the point of view of computational complexity theory. Finally, we discuss a recent reduction result linking the complexity of the problem of computing the Betti numbers of semi-algebraic sets, with that of the decision problem in the first order theory of the real with a fixed number of quantifier block. 

In Section 4, we discuss numerical algorithms for polynomial optimization using the “sums-of-square” approach. The main algorithmic tool here is “interior-point algorithms for semi-definite programming” and we discuss the known results on the computational complexity of the semi-definite programming problem. 

We end with a list of open problems (Section 5). 

_Warning._ There are several interesting topics which come under the purview of algorithms in real algebraic geometry that have been left out of this survey (because of lack of space as well as the author’s lack of expertise in some of these topics). For example, we do not make any attempt to survey the extremely broad area of research concerning efficient implementation of theoretically efficient algorithms, specific low dimensional applications such as computing the topology of curves and surfaces, computing certificates of positivity of polynomials (for archimedean as well as non-archimedean real closed fields), homotopy continuation algorithms for solving real systems etc. There are multiple excellent sources available for most of these topics. Finally, algorithmic real algebraic geometry has a great variety of applications, due to the ubiquity of semi-algebraic sets arising in different areas of science and engineering – including robotics, molecular chemistry, theoretical computer science, database theory etc. We do not make any attempt to survey these applications. 

2. Quantifier elimination and related problems 

We begin appropriately with the first algorithm (in the modern sense) in real algebraic geometry which is a starting point of the subject. 

2.1. **The Tarski-Seidenberg Theorem and effective quantifier elimination.** Let _P_ = _{P_ 1 _, . . . , Ps} ⊂_ R[ _X_ 1 _, . . . , Xk, Y_ 1 _, . . . , Yℓ_ ] _,_ and Φ( _Y_ ) a first-order formula given by 

( _QωX_<sup>[</sup><sup>_ω_]</sup> ) _. . ._ ( _Q_ 1 _X_<sup>[1]</sup> ) _F_ ( _P_ 1 _, . . . , Ps_ ) _,_ 

where _Qi ∈{∀, ∃}, Qi̸_ = _Qi_ +1, _Y_ = ( _Y_ 1 _, . . . , Yℓ_ ) is a block of _ℓ_ free variables, _X_<sup>[</sup><sup>_i_]</sup> is a block of _ki_ variables with<sup>�</sup> 1 _≤i≤ω_<sup>_ki_=</sup><sup>_k,_and</sup><sup>_F_(</sup><sup>_P_1</sup><sup>_, . . . , Ps_) is a quantifier-free</sup> Boolean formula with atomic predicates of the form sign( _Pi_ ( _Y, X_<sup>[</sup><sup>_ω_]</sup> _, . . . , X_<sup>[1]</sup> )) = _σ_ where _σ ∈{_ 0 _,_ 1 _, −_ 1 _}_ . (Letting Π denote the partition of the blocks of variables _X_ 1 _, . . . , Xk_ into the _ω_ blocks of sizes _k_ 1 _, . . . , kω_ , we call a formula such as Φ, having the block structure specified by Π to be a ( _P,_ Π)-formula.) 

The Tarski-Seidenberg theorem states that 

**Theorem 2.1.** [72] _There exists a quantifier-free formula,_ Ψ( _Y_ ) _, such that for any y ∈ R_<sup>_ℓ_</sup> _,_ Φ( _y_ ) _is true if and only if_ Ψ( _y_ ) _is true._ 

The quantifier elimination problem is to algorithmically construct such a formula. 

2.1.1. _Algorithm arising from Tarski’s proof._ Tarski’s proof [72] of the existence of quantifier elimination in the theory of the reals was effective and was based on Sturm’s theorem for counting real roots of polynomials in one variable with real coefficients used in a parametric way. A modern treatment of this proof can

<!-- page 5 -->

5 

be found in [18, Chapter 2]. The complexity of this procedure was not formally analysed in Tarski’s paper. However, the algorithm eliminates one variable at a time using a parametrized version of Euclidean remainder sequence, and as a result the number and degrees of the polynomials in the remaining variables grow rather fast, and it is not possible to bound the complexity of the algorithm by any function which is a tower of exponents (in the input parameters) of a fixed height, which implies that the complexity of Tarski’s algorithm is not _elementary recursive_ . An elementary recursive algorithm for the General Decision Problem was found later by Monck [54]. 

2.1.2. _Cylindrical Algebraic Decomposition._ One fundamental technique for computing topological invariants of semi-algebraic sets is through _Cylindrical Algebraic Decomposition_ . Even though the mathematical ideas behind cylindrical algebraic decomposition were known before (see for example [52]), Collins [33, 34] was the first to apply cylindrical algebraic decomposition in the setting of algorithmic semialgebraic geometry. Schwartz and Sharir [70] realized its importance in trying to solve the motion planning problem in robotics, as well as computing topological properties of semi-algebraic sets. Similar ideas leading to doubly exponential algorithms was also developed by W¨uthrich [74]. 

**Definition 2.2** (Cylindrical Algebraic Decomposition) **.** A **_cylindrical algebraic decomposition_** of R<sup>_k_</sup> is a sequence _S_ 1 _, . . . , Sk_ where, for each 1 _≤ i ≤ k_ , _Si_ is a finite partition of R<sup>_i_</sup> into semi-algebraic subsets, called the cells of level _i_ , which satisfy the following properties: 

- Each cell _S ∈S_ 1 is either a point or an open interval. 

- For every 1 _≤ i < k_ and every _S ∈Si_ , there are finitely many continuous semi-algebraic functions 



such that the cylinder _S ×_ R _⊂_ R<sup>_i_+1</sup> is the disjoint union of cells of _Si_ +1 which are: 

- either the graph of one of the functions _ξS,j_ , for _j_ = 1 _, . . . , ℓS_ : 



- or a band of the cylinder bounded from below and from above by the graphs of the functions _ξS,j_ and _ξS,j_ +1, for _j_ = 0 _, . . . , ℓS_ , where we take _ξS,_ 0 = _−∞_ and _ξi,ℓS_ +1 = + _∞_ : 

_{_ ( _x_<sup>_′_</sup> _, xj_ +1) _∈ S ×_ R _| ξS,j_ ( _x_<sup>_′_</sup> ) _< xj_ +1 _< ξS,j_ +1( _x_<sup>_′_</sup> ) _} ._ 

**Definition 2.3.** Given a finite set _P ⊂_ R[ _X_ 1 _, . . . , Xk_ ], a subset _S_ of R<sup>_k_</sup> is is _P_ **_invariant_** if every polynomial _P ∈P_ has a constant sign ( _>_ 0, _<_ 0, or = 0) on _S_ . A **_cylindrical algebraic decomposition of_** R<sup>_k_</sup> **_adapted to_** _P_ is a cylindrical algebraic decomposition for which each cell _C ∈Sk_ is _P_ -invariant. It is clear that if _S_ is _P_ -semi-algebraic, a cylindrical algebraic decomposition adapted to _P_ is a cylindrical algebraic decomposition adapted to _S_ . 

One important result which underlies most algorithmic applications of cylindrical algebraic decomposition is the following (see [18, Chapter 11] for an easily accessible exposition).

<!-- page 6 -->

SAUGATA BASU 

6 

**Theorem 2.4.** [34, 74] _For every finite set P of polynomials in_ R[ _X_ 1 _, . . . , Xk_ ] _, there is a cylindrical decomposition of_ R<sup>_k_</sup> _adapted to P. Moreover, such a decomposition can be computed in time_ ( _sd_ )<sup>2</sup><sup>_O_(</sup><sup>_k_)</sup> _, where s_ = card _P and d_ = max _P ∈P_ deg( _P_ ) _._ 

Cylindrical algebraic decomposition provides an alternative (and more efficient compared to Tarski’s) algorithm for quantifier elimination, since (using the same notation as in the previous section) the semi-algebraic subset of R<sup>_ℓ_</sup> defined by Φ( _Y_ ), is a union of cells (of various dimensions) in a cylindrical algebraic decomposition of R<sup>_k_+</sup><sup>_ℓ_</sup> adapted to _P_ (cf. Definition 2.3), where _Y_ 1 _, . . . , Yℓ_ are the last _ℓ_ variables. This last fact is a consequence of the “cylindrical” structure of the decomposition. The complexity of such an algorithm is bounded by the complexity of computing the cylindrical decomposition and is doubly exponential. More precisely, the complexity is bounded by ( _sd_ )<sup>2</sup><sup>_O_(</sup><sup>_k_+</sup><sup>_ℓ_)</sup> . 

_Remark_ 2.5 _._ The technique of cylindrical algebraic decomposition is also used in algorithms for computing topological properties of semi-algebraic sets. After making a generic linear change of co-ordinates, the cylindrical algebraic decomposition algorithm yields a finite cell complex from which topological invariants of the underlying semi-algebraic sets can be extracted. It should be noted that a change of co-ordinates is needed to obtain a cell complex. However, in certain applications a change of co-ordinates is not allowed (see [21] for one such application). It is an interesting open question if there always exists a semi-algebraic cell decomposition adapted to a given finite family of polynomials, having a cylindrical structure with respect to the given co-ordinates. 

2.1.3. _Lower bound._ Given the doubly exponential upper bound on the complexity of quantifier elimination algorithm that follows from cylindrical algebraic decomposition, it is interesting to ask whether it is at all possible to do better. This question was investigated by Davenport and Heintz [38] who proved a doubly exponential _lower bound_ on the complexity of real quantifier elimination, by constructing a sequence of quantified formula having the property that any equivalent sequence of quantifier-free formulas would necessarily have doubly exponential growth in size. However, the quantified formulas in the sequence they constructed had a large number of quantifier alternations (linear in the number of variables). Thus, while it is impossible to hope for better than doubly exponential dependence in the number, _ω_ , of quantifier alternations, it might still be possible to obtain algorithms with much better complexity (i.e. singly exponential in the number of variables) if we fix the number of quantifier alternations. This is what we describe next. 

2.2. **The critical points method and singly exponential algorithms.** As mentioned earlier, all algorithms using cylindrical algebraic decomposition have doubly exponential complexity. Algorithms with singly exponential complexity for solving problems in semi-algebraic geometry are mostly based on the _critical points method_ . This method was pioneered by several researchers including Grigoriev and Vorobjov [44, 43], Renegar [65], Canny [31], Heintz, Roy and Solern`o [46], Basu, Pollack and Roy [13] amongst others. In simple terms, the **_critical points method_** is nothing but a method for finding at least one point in every semialgebraically connected component of an algebraic set. It can be shown that for a bounded nonsingular algebraic hyper-surface, it is possible to change coordinates so that its projection to the _X_ 1-axis has a finite number of non-degenerate critical

<!-- page 7 -->

7 

points. These points provide at least one point in every semi-algebraically connected component of the bounded nonsingular algebraic hyper-surface. Unfortunately this is not very useful in algorithms since it provides no method for performing this linear change of variables. Moreover when we deal with the case of a general algebraic set, which may be unbounded or singular, this method no longer works. 

In order to reduce the general case to the case of bounded nonsingular algebraic sets, we use an important technique in algorithmic semi-algebraic geometry – namely, perturbation of a given real algebraic set in R<sup>_k_</sup> using one or more infinitesimals. The perturbed variety is then defined over a non-archimedean real closed extension of the ground field – namely the field of algebraic Puiseux series in the infinitesimal elements with coefficients in R. 

Since the theory behind such extensions might be unfamiliar to some readers, we introduce here the necessary algebraic background referring the reader to [18, Section 2.6] for full detail and proofs. 

2.2.1. _Infinitesimals and the field of algebraic Puiseux series._ 

**Definition 2.6** (Puiseux series) **.** A **_Puiseux series_** in _ε_ with coefficients in R is a series of the form 



with _k ∈_ Z, _i ∈_ Z, _ai ∈_ R, _q_ a positive integer. 

It is a straightforward exercise to verify that the field of all Puiseux series in _ε_ with coefficients in R is an ordered field. The order extends the order of R, and _ε_ is an infinitesimally small and positive, i.e. is positive and smaller than any positive _r ∈_ R. 

Notation 1. The field of Puiseux series in _ε_ with coefficients in R contains as a subfield, the field of Puiseux series which are algebraic over R[ _ε_ ]. We denote by R _⟨ε⟩_ the **_field of algebraic Puiseux series_** in _ε_ with coefficients in R. 

The following theorem is classical (see for example [18, Section 2.6] for a proof). 

**Theorem 2.7.** _The field_ R _⟨ε⟩ is real closed._ 

**Definition 2.8** (The lim _ε_ map) **.** When _a ∈_ R _⟨ε⟩_ is bounded by an element of R, lim _ε_ ( _a_ ) is the constant term of _a_ , obtained by substituting 0 for _ε_ in _a_ . 

**Example 2.9.** A typical example of the application of the lim map can be seen in Figures 1 and 2 below. The first picture depicts the algebraic set Z( _Q,_ R<sup>3</sup> ), while the second depicts the algebraic set Z(Def( _Q, ζ,_ 4) _,_ R _⟨ζ⟩_<sup>3</sup> ) (where we substituted a very small positive number for _ζ_ in order to able display this set), where _Q_ and Def( _Q, ζ,_ 4) are defined by Eqn. (2.4) and Eqn. (2.3) respectively The algebraic sets Z( _Q,_ R<sup>3</sup> ) and Z(Def( _Q, ζ,_ 4) _,_ R _⟨ζ⟩_<sup>3</sup> ) are related by 



Since we will often consider the semi-algebraic sets defined by the same formula, but over different real closed extensions of the ground field, the following notation is useful.

<!-- page 8 -->

SAUGATA BASU 

8 

Notation 2. Let R<sup>_′_</sup> be a real closed field containing R. Given a semi-algebraic set _S_ in R<sup>_k_</sup> , the **_extension_** of _S_ to R<sup>_′_</sup> , denoted Ext( _S,_ R<sup>_′_</sup> ), is the semi-algebraic subset of R<sup>_′k_</sup> defined by the same quantifier free formula that defines _S_ . 

The set Ext( _S,_ R<sup>_′_</sup> ) is well defined (i.e. it only depends on the set _S_ and not on the quantifier free formula chosen to describe it). This is an easy consequence of the transfer principle. 

We now return to the discussion of the critical points method. In order for the critical points method to work for all algebraic sets, we associate to a possibly unbounded algebraic set _Z ⊂_ R<sup>_k_</sup> a bounded algebraic set _Z_ b _⊂_ R _⟨ε⟩_<sup>_k_+1</sup> _,_ whose semi-algebraically connected components are closely related to those of _Z_ . Let _Z_ = Z( _Q,_ R<sup>_k_</sup> ) and consider 



The variety _Z_ b is the intersection of the sphere _S_<sup>_k_</sup> (0 _,_ 1 _/ε_ ) of center 0 and radius 1 _ε_<sup>withacylinderbasedExt(</sup><sup>_Z,_R</sup><sup>_⟨ε⟩_)(andishenceboundedoverR</sup><sup>_⟨ε⟩_).</sup> The intersection of _Z_ b with the hyper-plane _Xk_ +1 = 0 is the intersection of _Z_ with the sphere _S_<sup>_k−_1</sup> (0 _,_ 1 _/ε_ ) of center 0 and radius<sup>1</sup> _ε_<sup>.Denoteby</sup><sup>_π_theprojectionfrom</sup> R _⟨ε⟩_<sup>_k_+1</sup> to R _⟨ε⟩_<sup>_k_</sup> _._ 

The following proposition which appears in [18] then relates the semi-algebraically connected component of _Z_ with those of _Z_ b and this allows us to reduce the problem of finding points on every semi-algebraically connected component of a possibly unbounded algebraic set to the same problem on bounded algebraic sets. 

**Proposition 2.10.** _Let N be a finite number of points meeting every semi-algebraically connected component of Z_ b _. Then π_ ( _N_ ) _meets every semi-algebraically connected component of the extension_ Ext( _Z,_ R _⟨ε⟩_ ) _._ 

We obtain immediately using Proposition 2.10 a method for finding a point in every semi-algebraically connected component of an algebraic set. Note that these points have coordinates in the extension R _⟨ε⟩_ rather than in the real closed field R we started with. However, the extension from R to R _⟨ε⟩_ preserves semi-algebraically connected components. 

2.2.2. _Representation of points._ One important aspect in any algorithm in real algebraic geometry is how to represent points whose co-ordinates belong to some real algebraic extension of the ordered ring D generated by the coefficients of the input polynomials. There are as usual several options, such as representing an arbitrary real algebraic number using isolating intervals, or by Thom encodings etc. In the singly-exponential algorithms described in the book [18], points in R<sup>_k_</sup> are represented by _univariate representations_ and an associated _Thom encoding_ . Even though we will not need any further detail about these representations in this survey, given their importance in most of the algorithms that we refer to, we include their precise definitions below. 

**Definition 2.11** (Thom encoding) **.** Let _P ∈_ R[ _X_ ] and _σ ∈{_ 0 _,_ 1 _, −_ 1 _}_<sup>Der(</sup><sup>_P_)</sup> , a sign condition on the set Der( _P_ ) of derivatives of _P_ . The sign condition _σ_ is a **_Thom encoding_** of _x ∈_ R if _σ_ ( _P_ ) = 0 and _σ_ is the sign condition taken by the set Der( _P_ ) at _x_ . Given a Thom encoding _σ_ , we denote by _x_ ( _σ_ ) the root of _P_ in R specified by _σ_ .

<!-- page 9 -->

9 

(Note that the use of Thom encoding to represent algebraic numbers was introduced in algorithmic real algebraic geometry by Coste and Roy in [35].) 

**Definition 2.12** (Univariate representations and real univariate representations) **.** A _k_ **_-univariate representation_** is a _k_ + 2-tuple of polynomials of R[ _T_ ], 



such that _f_ and _g_ 0 are coprime. 

The **_points associated_** to a univariate representation are the points 



where _t ∈_ C is a root of _f_ ( _T_ ). 

A **_real_** _k_ **_-univariate representation_** is a pair _u, σ_ where _u_ is a _k_ -univariate representation and _σ_ is the Thom encoding of a root of _f_ , _tσ ∈_ R. The **_point associated_** to the real univariate representation is the point 



_Remark_ 2.13 _._ By parametrizing the definition of a real _k_ -univariate representation (lets say by a co-ordinate function such as _X_ 1) one obtains descriptions of semialgebraic curves. These **_curve segment representations_** play an important role in algorithms for computing roadmaps of semi-algebraic sets (see Section 3.1 below). 

2.2.3. _Deformation techniques to deal with singular varieties._ For dealing with possibly singular algebraic sets we define _X_ 1 **_-pseudo-critical points_** of Z( _Q,_ R<sup>_k_</sup> ) when Z( _Q,_ R<sup>_k_</sup> ) is a bounded algebraic set. These pseudo-critical points are a finite set of points meeting every semi-algebraically connected component of Z( _Q,_ R<sup>_k_</sup> ). They are the limits of the critical points of the projection to the _X_ 1 coordinate of a bounded nonsingular algebraic hyper-surface defined by a particular infinitesimal perturbation, Def( _Q, ζ, d_ ), of the polynomial _Q_ (where _d_ = deg( _Q_ )). Moreover, the equations defining the critical points of the projection on the _X_ 1 coordinate on the perturbed algebraic set have a very special algebraic structure (they form a Gr¨obner basis [18, Section 12.1]), which makes possible efficient computation of these pseudo-critical values and points. We refer the reader to [18, Chapter 12] for a full exposition including the definition and basic properties of Gr¨obner basis. 

The deformation Def( _Q, ζ, d_ ) of _Q_ is defined as follows. Suppose that Z( _Q,_ R<sup>_k_</sup> ) is contained in the ball of center 0 and radius 1 _/c_ . Let _d_<sup>¯</sup> be an even integer bigger than the degree _d_ of _Q_ and let 





The algebraic set Z(Def( _Q, ζ, d_ ) _,_ R _⟨ζ⟩_<sup>_k_</sup> ) is a bounded and non-singular hypersurface lying infinitesimally close to Z( _Q,_ R<sup>_k_</sup> ) and the critical points of the projection map onto the _X_ 1 co-ordinate restricted to Z(Def( _Q, ζ, d_ ) _,_ R _⟨ζ⟩_<sup>_k_</sup> ) form a finite set of points. We take the images of these points under lim _ζ_ (cf. Definition 2.8) and we call the points obtained in this manner the _X_ 1-pseudo-critical points of Z( _Q,_ R<sup>_k_</sup> ). Their projections on the _X_ 1-axis are called pseudo-critical values.

<!-- page 10 -->

SAUGATA BASU 

10 



Then, Z( _Q,_ R<sup>3</sup> ) is a bounded algebraic subset of R<sup>3</sup> shown below in Figure 1. Notice that Z( _Q,_ R<sup>3</sup> ) has a singularity at the origin. The surface Z(Def( _Q, ζ,_ 4) _,_ R<sup>3</sup> ) with a small positive real number substituted for _ζ_ is shown in Figure 2. Notice that this surface is non-singular, but has a different homotopy type than Z( _Q,_ R<sup>3</sup> ) (it has three semi-algebraically connected components compared to only one of Z( _Q,_ R<sup>3</sup> )). However, the semi-algebraic set bounded by Z(Def( _Q, ζ,_ 4) _,_ R<sup>3</sup> ) (i.e. the part inside the larger component but outside the smaller ones) is homotopy equivalent to Z( _Q,_ R<sup>3</sup> ). 



Figure 1. The algebraic set Z( _Q,_ R<sup>3</sup> ). 



Figure 2. The algebraic set Z(Def( _Q, ζ,_ 4) _,_ R<sup>3</sup> ). 

By computing algebraic representations (see [18, Section 12.4] for the precise definition of such a representation) of the pseudo-critical points one obtains for any given algebraic set a finite set of points guaranteed to meet every semi-algebraically connected component of this algebraic set. Using some more arguments from real algebraic geometry one can also reduce the problem of computing a finite set of points guaranteed to meet every semi-algebraically connected component of the realization of every realizable sign condition on a given family of polynomials to finding points on certain algebraic sets defined by the input polynomials (or infinitesimal perturbations of these polynomials). The details of this argument can be found in [18, Proposition 13.2]. 

The following theorem which is the best result of this kind appears in [14].

<!-- page 11 -->

11 

**Theorem 2.15.** [14] _Let_ Z( _Q,_ R<sup>_k_</sup> ) _be an algebraic set of real dimension k_<sup>_′_</sup> _, where Q is a polynomial in_ R[ _X_ 1 _, . . . , Xk_ ] _of degree at most d, and let P ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _be a set of s polynomials with each P ∈P also of degree at most d. Let_ D _be the ring generated by the coefficients of Q and the polynomials in P. There is an algorithm which computes a set of points meeting every semi-algebraically connected component of every realizable sign condition on P over_ Z( _Q,_ R _⟨ε, δ⟩_<sup>_k_</sup> ) _. The algorithm has complexity_ 



_in_ D _. There is also an algorithm providing the list of signs of all the polynomials of P at each of these points with complexity_ 



_in_ D _._ 

Notice that the combinatorial complexity (i.e. the part that depends on _s_ ) of the algorithm in Theorem 2.15 depends on the dimension of the variety rather than that of the ambient space. 

2.3. **Singly exponential quantifier elimination algorithms.** The algorithm with singly exponential algorithm for computing sample points in every semialgebraically connected component of every realizable sign condition of a family of polynomials used in a parametrized way is a very important ingredient in designing algorithms with singly exponential complexity for real quantifier elimination. More precisely, it allows us the eliminate one whole block of variables (quantified by the same quantifier) at one time, unlike in algorithms based on cylindrical algebraic decomposition, where the elimination has to proceed one variable at a time _regardless of the block structure of the quantifiers_ . The singly exponential algorithm for eliminating one block of variables at a time is formalized as the **_Block Elimination Algorithm_** [18, Chapter 14] and does the following. Given a finite family of polynomials _P ⊂_ R[ _X_ 1 _, . . . , Xk, Y_ 1 _, . . . , Yℓ_ ], the Block Elimination Algorithm produces as output a family of polynomials BElim _X_ ( _P_ ) _⊂_ R[ _Y_ 1 _, . . . , Yℓ_ ]. The family BElim _X_ ( _P_ ) has the following important property that justifies its name. For each semi-algebraically connected component, _C ⊂_ R<sup>_ℓ_</sup> , of each realizable sign condition of BElim _X_ ( _P_ ), the set of realizable sign conditions of _P_ ( _y_ ) _⊂_ R[ _X_ 1 _, . . . , Xk_ ] stay invariant as _y_ is allowed to vary over _C_ . The Block Elimination Algorithm also produces a set of parametrized (by _y_ ) sample points which are guaranteed to meet each semi-algebraically connected component of the set of realizable sign conditions of _P_ ( _y_ ) _⊂_ R[ _X_ 1 _, . . . , Xk_ ]. The complexity of this algorithm is bounded by _s_<sup>_k_+1</sup> _d_<sup>_O_(</sup><sup>_ℓ_+</sup><sup>_k_)</sup> , where as usual _s_ = card _P_ and _d_ is a bound on the degrees of the polynomials in _P_ . 

2.3.1. _Sign Determination Algorithm._ The _Block Elimination Algorithm_ is one important ingredient of the critical point based quantifier elimination algorithm. The other important ingredient is a **_Sign Determination Algorithm_** that allows one to compute the vector of signs of a family, _P_ , of _s_ polynomials in D[ _X_ ] at the real roots of a fixed polynomial _Q ∈_ D[ _X_ ], with complexity _sd_<sup>_O_(1)</sup> , where _d_ is a bound on the degrees of the polynomials in _P_ and _Q_ . This algorithm was first discovered

<!-- page 12 -->

SAUGATA BASU 

12 

by Ben-Or, Kozen and Reif [25] and extended by Roy and Szpirglas [67] (see also [58] for recent improvements). This algorithm has also been generalized to the multi-variate case (where the zeros of _Q_ could be positive dimensional), and this is described below in Section 3.3. 

2.3.2. _Quantifier Elimination Algorithm._ The above ingredients (namely, the _Block Elimination Algorithm_ and the _Sign Determination Algorithm_ ), along with numerous technical detail which we omit in this survey, allows one to prove the following result. 

**Theorem 2.16.** [18] _Let P be a set of at most s polynomials each of degree at most d in k_ + _ℓ variables with coefficients in a real closed field_ R _, and let_ Π _denote a partition of the list of variables_ ( _X_ 1 _, . . . , Xk_ ) _into blocks, X_ [1] _, . . . , X_ [ _ω_ ] _, where the block X_ [ _i_ ] _has size ki,_ 1 _≤ i ≤ ω. Given_ Φ( _Y_ ) _, a_ ( _P,_ Π) _-formula, there exists an equivalent quantifier free formula,_ 



_where Pijn_ ( _Y_ ) _are polynomials in the variables Y , σijn ∈{_ 0 _,_ 1 _, −_ 1 _},_ 



_and the degrees of the polynomials Pijk_ ( _y_ ) _are bounded by d_<sup>_O_(</sup><sup>_kω_)</sup><sup>_···O_(</sup><sup>_k_1)</sup> _. Moreover, there is an algorithm to compute_ Ψ( _Y_ ) _with complexity_ 



_in_ D _, denoting by_ D _the ring generated by the coefficients of P._ 

_If_ D = Z _, and the bit-sizes of the coefficients of the polynomials are bounded by τ , then the bit-sizes of the integers appearing in the intermediate computations and the output are bounded by τd_<sup>_O_(</sup><sup>_kω_)</sup><sup>_···O_(</sup><sup>_k_1)</sup><sup>_O_(</sup><sup>_ℓ_)</sup> _._ 

_Remark_ 2.17 _._ The algorithmic results described in Section 2.2 are based on one common technique – namely, by taking a well chosen infinitesimal perturbation, one can replace any bounded, real (possibly singular) variety _V ⊂_ R<sup>_k_</sup> , by a non-singular variety defined over an (non-archimedean) extension of R, and the projection map on some co-cordinate (say _X_ 1) restricted to this variety has non-degenerate critical points, which moreover are defined by a zero-dimensional system of equations which is nicely behaved (is automatically a Gr¨obner basis). The limits of these critical points belong to the given variety _V_ and moreover they meet every semialgebraically connected component of _V_ . This technique (which is rather special to real algebraic geometry as opposed to complex geometry) has several advantages from the point of view of algorithmic complexity. The first advantage is that it is not necessary to choose any generic co-ordinate system or direction to project on. Secondly, the method does not care about how singular the given variety _V_ is or even its dimension. Moreover, it is possible to relate the topology (up to semialgebraic homotopy equivalence) of _V_ with the infinitesimal “tube” around it which is bounded by the perturbed hyper-surface (say _V_<sup>_′_</sup> ). This reduces most algorithmic problems of computing topological invariants of _V_ , to that of the well-behaved

<!-- page 13 -->

13 

hyper-surface _V_<sup>_′_</sup> . Since the degree of the polynomial defining _V_<sup>_′_</sup> is at most twice that of the one defining _V_ , and the computations take place in the original ring adjoined with at most a constant many (i.e. their number is independent of the input parameters _s, d_ and _k_ ) infinitesimals, the complexity is well controlled. The main disadvantage of the approach (which could a drawback from the point of view of practical implementation point) is that computations with even a constant many infinitesimals are quite expensive (even though they do not affect the asymptotic complexity bounds). Also, the process of taking algebraic limits at the end can be quite cumbersome. Nevertheless, this perturbation approach remains the only one which gives deterministic algorithms with the best known worst case complexity estimates. 

2.4. **Intrinsic complexity and complex algebraic techniques.** The model for studying complexity of algorithms in this survey is that the size of the input is measured in terms of the number of coefficients needed to specify the input polynomials in the dense representation. Since this number is determined by the following parameters: 

- (1) the number of variables, _k_ ; 

- (2) the number of polynomials, _s_ ; 

- (3) the degrees of the polynomials, _d_ ; 

it makes sense to state the complexity estimates in terms of _s, d_ and _k_ . 

There is another body of work (see for example [1, 2, 68, 69, 47]) in which the goal is to obtain algorithms for computing sample points on each semi-algebraically connected component of a given real algebraic variety _V ⊂_ R<sup>_k_</sup> , whose complexity is bounded by a _polynomial_ function of some _intrinsic_ invariant of the variety _V_ or in some cases the length of _straight line programs_ encoding the input polynomials. In this approach, the real variety _V_ is considered as the real part of the complex variety _V_ C _⊂_ C<sup>_k_</sup> (where C is the algebraic closure of R), and the intrinsic invariant, _δ_ ( _V_ ) = _δ_ ( _V_ C) depends only on the geometry of the complex variety _V_ C, and not on the particular presentation of it by the given input polynomials. If _d_ is a bound on the degrees of the polynomials defining _V_ , then _δ_ ( _V_ ) is bounded by _O_ ( _d_ )<sup>_k_</sup> and could be as large as _d_<sup>_k_</sup> in the worst case. However, _δ_ ( _V_ ) could be smaller in special cases. 

Since these algorithms aim at complexity in terms of some geometric invariant of the variety itself, the infinitesimal perturbation techniques described in the previous sections is not available, since such a perturbation will not in general preserve this invariant. Hence, one needs to work directly with the given variety. For example, one needs to prove that under certain assumptions on the variety, the critical points of a generic projection (also called the polar variety) is non-singular (see [3]). The theory of _geometric resolutions_ (see [2]) play an important role in these algorithms. 

One feature of the algorithms that follow from these techniques is that it is necessary to choose generic co-ordinates which cannot be done deterministically within the claimed complexity bounds. As such one obtains _probabilistic_ (as opposed to deterministic) algorithms, meaning that these algorithms always run within the stated complexity time bounds, but is guaranteed to give correct results only with high probability. 

2.5. **Variants of quantifier elimination and applications.** In certain applications (most notably in the theory of constraint databases) one needs to perform

<!-- page 14 -->

SAUGATA BASU 

14 

quantifier elimination in a more generalized setting than that discussed above. For instance, it is sometimes necessary to eliminate quantifiers not just from one formula, but a whole sequence of formulas described in some finite terms, where the number of free variables is allowed to grow in the sequence. Clearly, the quantifier elimination algorithms described previously is not sufficient for this purpose since their complexity depends on the number of free variables. 

We describe below a variant of the quantifier elimination problem which was introduced in [6] motivated by a problem in constraint databases. 

# 2.5.1. _The Uniform Quantifier Elimination Problem._ 

**Definition 2.18.** We call a sequence, 



of first-order formulas _φn_ in the language of ordered fields, to be a **_uniform sequence_** if each _φn_ has the form, 





where _Q_<sup>_i_</sup> _∈{∨, ∧},_ 1 _≤ i ≤ ω_ and _φ_ is some fixed ( _ℓ_ + _ω_ )-ary quantifier-free firstorder formula. 

Thus for every _n, φn_ is a first order formula with _ℓ_ + _n_ free variables. We will refer to the variables _T_ 1 _, . . . , Tℓ_ as _parameters_ . 

Given a uniform sequence of formulas Φ = _{φn | n >_ 0 _},_ where 





we define the _size_ of Φ to be the length of the formula _φ_ . 

**Example 2.19.** Consider the uniform sequence of formulas 



Consider the sequence of quantified formulas, ( _∃T_ 1) _φn_ ( _T_ 1 _, Y_ 1 _, . . . , Yn_ ) _._ In this example, it is easily seen that letting 



we get a uniform sequence of quantifier-free formulas satisfying, 



for every _n >_ 0. 

The **_uniform quantifier elimination problem_** is to eliminate quantifiers from a uniform sequence of formulas and obtain another _uniform_ sequence of quantifier free formulas. 

The following is proved in [6].

<!-- page 15 -->

15 

**Theorem 2.20.** _(Uniform Quantifier Elimination) Let,_ 



_be a uniform sequence of formulas with parameters T_ 1 _, . . . , Tℓ, where_ 



_Let the number of different_ ( _ℓ_ + _ω_ ) _-variate polynomials appearing in φ be s and let their degrees be bounded by d._ 

_Let R_ 1 _, . . . , Rm ∈{∃, ∀}, Ri̸_ = _Ri_ +1 _, and let T_<sup>[1]</sup> _, . . . , T_<sup>[</sup><sup>_m_]</sup> _be a partition of the variables, T_ 1 _, . . . , Tℓ into m blocks of size ℓ_ 1 _, . . . , ℓm, where_<sup>�</sup> 1 _≤i≤m_<sup>_ℓi_=</sup><sup>_ℓ._</sup> _Then, there exists an algorithm that outputs a quantifier-free first order formula, ψ_ ( _Yk_ 1 _, . . . , Ykω′_ ) _, along with Q_<sup>_i_</sup> _∈{_<sup>�</sup> _,_<sup>�</sup> _},_ 1 _≤ i ≤ ω_<sup>_′_</sup> _, such that for every n >_ 0 



_The complexity of the algorithm is bounded by_ 



_and the size of the formula ψ is bounded by_ 



_Remark_ 2.21 _._ In [6] Theorem 2.20 is used to prove the equivalence of two different semantics and in the theory of constraint databases. However, it also has applications in logic. For example, in the same paper it is used to prove that semi-algebraic connectivity is not expressible by a first-order formula (see [6] for a precise definition of first-order expressibility). This inexpressibility result has as a consequence that we cannot hope to use quantifier-elimination directly to check whether a given semi-algebraic set is semi-algebraically connected (unlike other first-order expressible topological properties such as being open or closed etc. where it is possible to do so). Note that the inexpressibility result was also proved by more abstract model theoretic methods in [26]. 

The technique used in the proof of Theorem 2.20 is also used in [6] to give an algorithm for ordinary quantifier elimination whose complexity depends on the size of the input formula, and which has better complexity than the algorithm in Theorem 2.16 in case the input formula has a small size. This algorithm is called **_Local Quantifier Elimination Algorithm_** in [18]. 

# 3. Computing topological invariants of semi-algebraic sets 

As remarked above (see Remark 2.21), an effective algorithm for deciding connectivity of semi-algebraic sets does not automatically follow from the TarskiSeidenberg principle. However, one can decide questions about connectivity (as well as compute other topological invariants such as the Betti numbers) using effective triangulation of semi-algebraic sets via Cylindrical Algebraic Decomposition. However, such an algorithm will necessarily have doubly exponential complexity. 

Most of the recent work in algorithmic semi-algebraic geometry has focused on obtaining _singly exponential time_ algorithms – that is algorithms with complexity

<!-- page 16 -->

SAUGATA BASU 

16 

of the order of ( _sd_ )<sup>_kO_(1)</sup> rather than ( _sd_ )<sup>2</sup><sup>_k_</sup> . An important motivating reason behind the search for such algorithms, is the following theorem due to Gabrielov and Vorobjov [41] (see also [40]) (see [59, 73, 53, 7], as well as the survey article [16], for work leading up to this result) which gives singly exponential upper bound on the topological complexity of semi-algebraic sets measured by the sum of their Betti numbers. 

**Theorem 3.1.** [41] _For a P-semi-algebraic set S ⊂_ R<sup>_k_</sup> _, the sum of the Betti numbers of S is bounded by_ ( _O_ ( _skd_ ))<sup>_k_</sup> _, where s_ = card _P, and d_ = max _P ∈P_ deg( _P_ ) _._ 

For the special case of _P_ -closed semi-algebraic sets the following slightly better bound was known before [7] (and this bound is used in an essential way in the proof of Theorem 3.1). Using the same notation as in Theorem 3.1 above we have 

**Theorem 3.2.** [7] _For a P-closed semi-algebraic set S ⊂_ R<sup>_k_</sup> _, the sum of the Betti numbers of S is bounded by_ ( _O_ ( _sd_ ))<sup>_k_</sup> _._ 

_Remark_ 3.3 _._ These bounds are asymptotically tight, as can be already seen from the example where each _P ∈P_ is a product of _d_ generic polynomials of degree one. The number of semi-algebraically connected components of the _P_ -semi-algebraic set defined as the subset of R<sup>_k_</sup> where all polynomials in _P_ are non-zero is clearly bounded from below by ( _Csd_ )<sup>_k_</sup> for some constant _C_ . 

3.1. **Roadmaps.** Theorem 2.15 gives a singly exponential time algorithm for testing if a given semi-algebraic set is empty or not. However, it gives no way of testing if any two sample points computed by it belong to the same semi-algebraically connected component of the given semi-algebraic set, even though the set of sample points is guaranteed to meet each such semi-algebraically connected component. In order to obtain connectivity information in singly exponential time a more sophisticated construction is required – namely that of a _roadmap_ of a semi-algebraic set, which is an one dimensional semi-algebraic subset of the given semi-algebraic set which is non-empty and semi-algebraically connected inside each semi-algebraically connected component of the given set. Roadmaps were first introduced by Canny [31], but similar constructions were considered as well by Grigoriev and Vorobjov [43] and Gournay and Risler [42]. Our exposition below follows that in [15, 18] where the most efficient algorithm for computing roadmaps is given. The notions of pseudo-critical points and values defined above play a critical role in the design of efficient algorithms for computing roadmaps of semi-algebraic sets. 

We first define a **_roadmap of a semi-algebraic set_** . We use the following notation. We denote by _π_ 1 _...j_ the projection, _x �→_ ( _x_ 1 _, . . . , xj_ ) _._ Given a set _S ⊂_ R<sup>_k_</sup> and _y ∈_ R<sup>_j_</sup> , we denote by _Sy_ = _S ∩ π_ 1<sup>_−_</sup> _...j_<sup>1(</sup><sup>_y_).</sup> 

**Definition 3.4** (Roadmap of a semi-algebraic set) **.** Let _S ⊂_ R<sup>_k_</sup> be a semi-algebraic set. A _roadmap_ for _S_ is a semi-algebraic set _M_ of dimension at most one contained in _S_ which satisfies the following roadmap conditions: 

- RM1 For every semi-algebraically connected component _D_ of _S_ , _D ∩ M_ is semi-algebraically connected. 

- RM2 For every _x ∈_ R and for every semi-algebraically connected component _D_<sup>_′_</sup> of _Sx_ , _D_<sup>_′_</sup> _∩ M̸_ = _∅._ 

We describe the construction of a roadmap RM(Z( _Q,_ R<sup>_k_</sup> ) _, N_ ) for a bounded algebraic set Z( _Q,_ R<sup>_k_</sup> ) which contains a finite set of points _N_ of Z( _Q,_ R<sup>_k_</sup> ). A

<!-- page 17 -->

17 



<!-- Start of picture text -->
X 3<br>Input points<br>X 2<br>X 1<br>v 1 v 2 v 3 v 4 v 5 v 6<br><!-- End of picture text -->

Figure 3. Roadmap of the torus in R<sup>3</sup> . 

precise description of how the construction can be performed algorithmically can be found in [18]. We should emphasize here that RM(Z( _Q,_ R<sup>_k_</sup> ) _, N_ ) denotes the semi-algebraic set output by the specific algorithm described below which satisfies the properties stated in Definition 3.4 (cf. Proposition 3.5). 

Also, in order to understand the roadmap algorithm it is easier to first concentrate on the case of a bounded and non-singular real algebraic set in R<sup>_k_</sup> (see Figure 3 below). In this case several definitions get simplified. For example, the pseudocritical values defined below are in this case ordinary critical values of the projection map on the first co-ordinate. However, one should keep in mind that even if one starts with a bounded non-singular algebraic set, the input to the recursive calls corresponding to the critical sections (see below) are necessarily singular and thus it is not possible to treat the non-singular case independently. 

A key ingredient of the roadmap is the construction of pseudo-critical points and values defined above. The construction of the roadmap of an algebraic set containing a finite number of input points _N_ of this algebraic set is as follows. We first construct _X_ 2-pseudo-critical points on Z( _Q,_ R<sup>_k_</sup> ) in a parametric way along the _X_ 1-axis by following continuously, as _x_ varies on the _X_ 1-axis, the _X_ 2-pseudocritical points on Z( _Q,_ R<sup>_k_</sup> ) _x_ . This results in curve segments and their endpoints on Z( _Q,_ R<sup>_k_</sup> ) _._ The curve segments are continuous semi-algebraic curves parametrized by open intervals on the _X_ 1-axis and their endpoints are points of Z( _Q,_ R<sup>_k_</sup> ) above the corresponding endpoints of the open intervals. Since these curves and their endpoints include for every _x ∈_ R the _X_ 2 _−_ pseudo-critical points of Z( _Q,_ R<sup>_k_</sup> ) _x_ , they meet every semi-algebraically connected component of Z( _Q,_ R<sup>_k_</sup> ) _x_ . Thus, the set of curve segments and their endpoints already satisfy RM2 _._ However, it is clear that this set might not be semi-algebraically connected in a semi-algebraically connected component and so RM1 might not be satisfied. We add additional curve segments

<!-- page 18 -->

SAUGATA BASU 

18 

to ensure connectedness by recursing in certain distinguished hyper-planes defined by _X_ 1 = _z_ for distinguished values _z_ . 

The set of _distinguished values_ is the union of the _X_ 1-pseudo-critical values, the first coordinates of the input points _N_ , and the first coordinates of the endpoints of the curve segments. A _distinguished hyper-plane_ is an hyper-plane defined by _X_ 1 = _v_ , where _v_ is a distinguished value. The input points, the endpoints of the curve segments, and the intersections of the curve segments with the distinguished hyper-planes define the set of _distinguished points_ . 

Let the distinguished values be _v_ 1 _< . . . < vℓ._ Note that amongst these are the _X_ 1-pseudo-critical values. Above each interval ( _vi, vi_ +1) we have constructed a collection of curve segments _Ci_ meeting every semi-algebraically connected component of Z( _Q,_ R<sup>_k_</sup> ) _v_ for every _v ∈_ ( _vi, vi_ +1). Above each distinguished value _vi_ we have a set of distinguished points _Ni_ . Each curve segment in _Ci_ has an endpoint in _Ni_ and another in _Ni_ +1. Moreover, the union of the _Ni_ contains _N_ . 

We then repeat this construction in each distinguished hyper-plane _Hi_ defined by _X_ 1 = _vi_ with input _Q_ ( _vi, X_ 2 _, . . . , Xk_ ) and the distinguished points in _Ni_ . Thus, we construct distinguished values _vi,_ 1 _, . . . , vi,ℓ_ ( _i_ ) of Z( _Q_ ( _vi, X_ 2 _, . . . , Xk_ ) _,_ R<sup>_k−_1</sup> ) (with the role of _X_ 1 being now played by _X_ 2) and the process is iterated until for _I_ = ( _i_ 1 _, . . . , ik−_ 2) _,_ 1 _≤ i_ 1 _≤ ℓ, . . . ,_ 1 _≤ ik−_ 2 _≤ ℓ_ ( _i_ 1 _, . . . , ik−_ 3) _,_ we have distinguished values _vI,_ 1 _< . . . < vI,ℓ_ ( _I_ ) along the _Xk−_ 1 axis with corresponding sets of curve segments and sets of distinguished points with the required incidences between them. 

The following theorem is proved in [15] (see also [18]). 

**Proposition 3.5.** _The semi-algebraic set_ RM(Z( _Q,_ R<sup>_k_</sup> ) _, N_ ) _obtained by this construction is a roadmap for_ Z( _Q,_ R<sup>_k_</sup> ) _containing N ._ 

Note that if _x ∈_ Z( _Q,_ R<sup>_k_</sup> ), RM(Z( _Q,_ R<sup>_k_</sup> ) _, {x}_ ) contains a path, _γ_ ( _x_ ), connecting a distinguished point _p_ of RM(Z( _Q,_ R<sup>_k_</sup> )) to _x_ . 

3.1.1. _Roadmaps of general semi-algebraic sets._ Using the same ideas as above and some additional techniques for controlling the combinatorial complexity of the algorithm it is possible to extend the roadmap algorithm to the case of semi-algebraic sets. The following theorem appears in [15, 18]. 

**Theorem 3.6.** [15, 18] _Let Q ∈_ R[ _X_ 1 _, . . . , Xk_ ] _with_ Z( _Q,_ R<sup>_k_</sup> ) _of dimension k_<sup>_′_</sup> _and let P ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _be a set of at most s polynomials for which the degrees of the polynomials in P and Q are bounded by d. Let S be a P-semi-algebraic subset of_ Z( _Q,_ R<sup>_k_</sup> ) _. There is an algorithm which computes a roadmap_ RM( _S_ ) _for S with complexity s_<sup>_k′_+1</sup> _d_<sup>_O_(</sup><sup>_k_2)</sup> _in the ring_ D _generated by the coefficients of Q and the elements of P. If_ D = Z _, and the bit-sizes of the coefficients of the polynomials are bounded by τ , then the bit-sizes of the integers appearing in the intermediate computations and the output are bounded by τd_<sup>_O_(</sup><sup>_k_2)</sup> _._ 

Theorem 3.6 immediately implies that there is an algorithm whose output is exactly one point in every semi-algebraically connected component of _S_ and whose complexity in the ring generated by the coefficients of _Q_ and _P_ is bounded by _s_<sup>_k′_+1</sup> _d_<sup>_O_(</sup><sup>_k_2)</sup> . In particular, this algorithm counts the number semi-algebraically connected component of _S_ within the same time bound.

<!-- page 19 -->

19 

3.1.2. _Recent developments._ Very recently Schost and Safey el Din [39] have given a _probabilistic_ algorithm for computing the roadmap of a smooth, bounded real algebraic hyper-surface in R<sup>_k_</sup> defined by a polynomial of degree _d_ , whose complexity is bounded by _d_<sup>_O_(</sup><sup>_k_3</sup><sup>_/_2)</sup> . Complex algebraic techniques related to the geometry of polar varieties play an important role in this algorithm. More recently, a _deterministic_ algorithm for computing roadmaps of _arbitrary_ real algebraic sets with the same complexity bound, has also been obtained [20]. This algorithm is based on techniques coming from semi-algebraic geometry and can be seen as a direct generalization of Proposition 3.5 above. The main new idea is to consider the critical points of projection maps onto a co-ordinate subspace of dimension bigger than 1 (in fact, of dimension _√k_ <u>).</u> As a result the dimensions in the recursive calls to the algorithm decreases by _√k_ at each step of the recursion (compared to the case of the ordinary roadmap algorithms where it decreases by 1 in each step). This results in the improved complexity. One also needs to prove suitable generalizations of the results guaranteeing the connectivity of the roadmap (see [18, Chapter 15]) in this more general situation. 

3.1.3. _Parametrized paths._ One important idea in the algorithm for computing the first Betti number of semi-algebraic sets, is the construction of certain semialgebraic sets called _parametrized paths_ . Under a certain hypothesis, these sets are semi-algebraically contractible. Moreover, there exists an algorithm for computing a covering of a given basic semi-algebraic set, _S ⊂_ R<sup>_k_</sup> , by a singly exponential number of parametrized paths. 

Parametrized Paths. We are given a polynomial _Q ∈_ R[ _X_ 1 _, . . . , Xk_ ] such that Z( _Q,_ R<sup>_k_</sup> ) is bounded and a finite set of polynomials _P ⊂_ R[ _X_ 1 _, . . . , Xk_ ]. 

The main technical construction underlying the algorithm for computing the first Betti number in [19], is to obtain a covering of a given _P_ -closed semi-algebraic set contained in Z( _Q,_ R<sup>_k_</sup> ) by a family of semi-algebraically contractible subsets. This construction is based on a parametrized version of the connecting algorithm: we compute a family of polynomials such that for each realizable sign condition _σ_ on this family, the description of the connecting paths of different points in the realization, _R_ ( _σ,_ Z( _Q,_ R<sup>_k_</sup> )) _,_ are uniform. We first define parametrized paths. A parametrized path is a semi-algebraic set which is a union of semi-algebraic paths having a special property called the _divergence property_ in [19]. 

More precisely, 

**Definition 3.7** (Parametrized paths) **.** A **_parametrized path_** _γ_ is a continuous semi-algebraic mapping from _V ⊂_ R<sup>_k_+1</sup> _→_ R<sup>_k_</sup> _,_ such that, denoting by _U_ = _π_ 1 _...k_ ( _V_ ) _⊂_ R<sup>_k_</sup> , there exists a semi-algebraic continuous function _ℓ_ : _U →_ [0 _,_ + _∞_ ) _,_ and there exists a point _a_ in R<sup>_k_</sup> , such that 

(1) _V_ = _{_ ( _x, t_ ) _| x ∈ U,_ 0 _≤ t ≤ ℓ_ ( _x_ ) _},_ (2) _∀ x ∈ U, γ_ ( _x,_ 0) = _a_ , (3) _∀ x ∈ U, γ_ ( _x, ℓ_ ( _x_ )) = _x_ , (4) _∀ x ∈ U, ∀ y ∈ U, ∀ s ∈_ [0 _, ℓ_ ( _x_ )] _, ∀ t ∈_ [0 _, ℓ_ ( _y_ )] ( _γ_ ( _x, s_ ) = _γ_ ( _y, t_ ) _⇒ s_ = _t_ ) _,_ (5) _∀ x ∈ U, ∀ y ∈ U, ∀ s ∈_ [0 _,_ min( _ℓ_ ( _x_ ) _, ℓ_ ( _y_ ))]

<!-- page 20 -->

20 

### SAUGATA BASU 



<!-- Start of picture text -->
a<br><!-- End of picture text -->



<!-- Start of picture text -->
U<br><!-- End of picture text -->

Figure 4. A parametrized path 

( _γ_ ( _x, s_ ) = _γ_ ( _y, s_ ) _⇒∀ t ≤ s γ_ ( _x, t_ ) = _γ_ ( _y, t_ )) _._ 

Given a parametrized path, _γ_ : _V →_ R<sup>_k_</sup> , we will refer to _U_ = _π_ 1 _...k_ ( _V_ ) as its _base_ . Also, any semi-algebraic subset _U_<sup>_′_</sup> _⊂ U_ of the base of such a parametrized path, defines in a natural way the restriction of _γ_ to the base _U_<sup>_′_</sup> , which is another parametrized path, obtained by restricting _γ_ to the set _V_<sup>_′_</sup> _⊂ V_ , defined by _V_<sup>_′_</sup> = _{_ ( _x, t_ ) _| x ∈ U_<sup>_′_</sup> _,_ 0 _≤ t ≤ ℓ_ ( _x_ ) _}_ . 

The following proposition which appears in [19] describes a crucial property of parametrized paths, which makes them useful in algorithms for computing Betti numbers of semi-algebraic sets. 

**Proposition 3.8.** [19] _Let γ_ : _V → R_<sup>_k_</sup> _be a parametrized path such that U_ = _π_ 1 _...k_ ( _V_ ) _is closed and bounded. Then, the image of γ is semi-algebraically contractible._ 

For every point _x_ of Z( _Q,_ R<sup>_k_</sup> ), denote by _σ_ ( _x_ ) the sign condition on _P_ at _x_ . Let _R_ <u>(</u> _<u>σ</u>_ <u>(</u> _x_ ) _,_ Z( _Q,_ R<sup>_k_</sup> )) = _{x ∈_ Z( _Q,_ R<sup>_k_</sup> ) _|_<sup>�</sup> _P ∈P_ sign( _P_ ( _x_ )) _∈_ _<u>σ</u>_ <u>(</u> _x_ )( _P_ ) _},_ where _<u>σ</u>_ is the relaxation of _σ_ defined by 



We say that _<u>σ</u>_ <u>(</u> _x_ ) is the **_weak sign condition_** defined by _x_ on _P_ . We denote by _P_ ( _x_ ) the union of _{Q}_ and the set of polynomials in _P_ vanishing at _x_ . The following theorem appears in [19]. 

**Theorem 3.9.** _Moreover, there exists an algorithm that takes as input a finite set of polynomials P ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _, and produces as output,_ 

- _a finite set of polynomials A ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _,_

<!-- page 21 -->

21 

- _a finite set_ Θ _of quantifier free formulas, with atoms of the form P_ = 0 _, P >_ 0 _, P <_ 0 _, P ∈A, such that for every semi-algebraically connected component S of the realization of every weak sign condition on P on_ Z( _Q,_ R<sup>_k_</sup> ) _, there exists a subset_ Θ( _S_ ) _⊂_ Θ _such that S_ = � _R_ ( _θ,_ Z( _Q,_ R<sup>_k_</sup> )) _, θ∈_ Θ( _S_ ) 

- _for every θ ∈_ Θ _, a parametrized path_ 



_with base Uθ_ = _R_ ( _θ,_ Z( _Q,_ R<sup>_k_</sup> )) _, such that for each y ∈R_ ( _θ,_ Z( _Q,_ R<sup>_k_</sup> )) _,_ Im _γθ_ ( _y, ·_ ) _is a semi-algebraic path which connects the point y to a distinguished point aθ of some roadmap_ RM(Z( _P_<sup>_′_</sup> _∪{Q},_ R<sup>_k_</sup> )) _where P_<sup>_′_</sup> _⊂P, staying inside R_ <u>(</u> _<u>σ</u>_ <u>(</u> _y_ ) _,_ Z( _Q,_ R<sup>_k_</sup> )) _._ 

_Moreover, the complexity of the algorithm is s_<sup>_k′_+1</sup> _d_<sup>_O_(</sup><sup>_k_4)</sup> _, where s is a bound on the number of elements of P and d is a bound on the degrees of Q and the elements of P._ 

3.2. **Computing higher Betti numbers.** It clear that the Betti numbers of a semi-algebraic set which is closed and bounded can be computed using elementary linear algebra once we have a triangulation of the set. However, triangulations of semi-algebraic sets are expensive to compute, requiring doubly exponential time. 

One basic idea that underlies some of the recent progress in designing algorithms for computing the Betti numbers of semi-algebraic sets is that the cohomology groups of a semi-algebraic set can often be computed from a sufficiently well-behaved covering of the set _without having to triangulate the set_ . 

The idea of computing cohomology from “good” covers is an old one in algebraic topology and the first result in this direction is often called the “Nerve Lemma”. In this section we give a brief introduction to the Nerve Lemma and its generalizations. 

We first define formally the notion of a cover of a closed, bounded semi-algebraic set. 

**Definition 3.10** (Cover) **.** Let _S ⊂_ R<sup>_k_</sup> be a closed and bounded semi-algebraic set. A cover, _C_ ( _S_ ), of _S_ consists of an ordered index set, which by a slight abuse of language we also denote by _C_ ( _S_ ), and a map that associates to each _α ∈C_ ( _S_ ) a closed and bounded semi-algebraic subset _Sα ⊂ S_ such that 



For _α_ 0 _, . . . , αp, ∈C_ ( _S_ ), we associate to the formal product, _α_ 0 _· · · αp_ , the closed and bounded semi-algebraic set 



Recall that the 0-th simplicial cohomology group of a closed and bounded semialgebraic set _X_ , H<sup>0</sup> ( _X_ ), can be identified with the Q-vector space of Q-valued locally constant functions on _X_ . Clearly the dimension of H<sup>0</sup> ( _X_ ) is equal to the number of connected components of _X_ . 

For _α_ 0 _, α_ 1 _, . . . , αp, β ∈C_ ( _S_ ), and _β̸ ∈{α_ 0 _, . . . , αp}_ , let

<!-- page 22 -->

SAUGATA BASU 

22 

be the homomorphism defined as follows. Given a locally constant function, _φ ∈_ H<sup>0</sup> ( _Sα_ 0 _···αp_ ), _rα_ 0 _···αp_ ; _β_ ( _φ_ ) is the locally constant function on _Sα_ 0 _···αp·β_ obtained by restricting _φ_ to _Sα_ 0 _···αp·β_ . 

We define the generalized restriction homomorphisms 





where _φ ∈_<sup>�</sup> _α_ 0 _<···<αp∈C_ ( _S_ )<sup>H0(</sup><sup>_Sα_0</sup><sup>_···αp_)and</sup><sup>_rα_0</sup><sup>_···_</sup> _α_<sup>ˆ</sup> _i···αp_ +1; _αi_<sup>istherestrictionho-</sup> momorphism defined previously. The sequence of homomorphisms _δ_<sup>_p_</sup> gives rise to a complex, L<sup>_•_</sup> ( _C_ ( _S_ )), defined by 



with the differentials _δ_<sup>_p_</sup> : L<sup>_p_</sup> ( _C_ ( _S_ )) _→_ L<sup>_p_+1</sup> ( _C_ ( _S_ )) defined as in Eqn. (3.2). 

**Definition 3.11** (Nerve complex) **.** The complex L<sup>_•_</sup> ( _C_ ( _S_ )) is called the _nerve complex_ of the cover _C_ ( _S_ ). 

For _ℓ ≥_ 0 we will denote by L<sup>_•_</sup> _ℓ_<sup>(</sup><sup>_C_(</sup><sup>_S_))thetruncatedcomplexdefinedby</sup> 



Notice that once we have a cover of _S_ and we identify the semi-algebraically connected components of the various intersections, _Sα_ 0 _···αp_ , we have natural bases for the vector spaces 



appearing as terms of the nerve complex. Moreover, the matrices corresponding to the homomorphisms _δ_<sup>_p_</sup> in this basis depend only on the inclusion relationships between the semi-algebraically connected components of _Sα_ 0 _···αp_ +1 and those of _Sα_ 0 _···αp_ . 

**Definition 3.12** (Leray Property) **.** We say that the cover _C_ ( _S_ ) _satisfies the Leray property_ if each non-empty intersection _Sα_ 0 _···αp_ is contractible. 

Clearly, in this case 



It is a classical fact (usually referred to as the _Nerve Lemma_ ) that 

**Theorem 3.13** (Nerve Lemma) **.** _Suppose that the cover C_ ( _S_ ) _satisfies the Leray property. Then for each i ≥_ 0 _,_ 



(See for instance [66] for a proof.)

<!-- page 23 -->

23 

_Remark_ 3.14 _._ There are several interesting extensions of Theorem 3.13 (Nerve Lemma). For instance, if the Leray property is weakened to say that each _t_ -ary intersection is ( _k − t_ + 1)-connected, then one can conclude that the nerve complex is _k_ -connected. We refer the reader to the article by Bj¨orner [27] for more details. 

Notice that Theorem 3.13 gives a method for computing the Betti numbers of _S_ using linear algebra from a cover of _S_ by contractible sets for which all non-empty intersections are also contractible, once we are able to test emptiness of the various intersections _Sα_ 0 _···αp_ . 

Now suppose that each individual member, _Sα_ 0, of the cover is contractible, but the various intersections _Sα_ 0 _···αp_ are not necessarily contractible for _p ≥_ 1. Theorem 3.13 does not hold in this case. However, the following theorem is proved in [19] and underlies the singly exponential algorithm for computing the first Betti number of semi-algebraic sets described there. 

**Theorem 3.15.** [19] _Suppose that each individual member, Sα_ 0 _, of the cover C_ ( _S_ ) _is contractible. Then,_ 



_Remark_ 3.16 _._ Notice that from a cover by contractible sets Theorem 3.15 allows us to compute using linear algebra, _b_ 0( _S_ ) and _b_ 1( _S_ ), once we have identified the non-empty semi-algebraically connected components of the pair-wise and triple-wise intersections of the sets in the cover and their inclusion relationships. 

3.2.1. _Constructing coverings of closed semi-algebraic sets by closed contractible sets._ The parametrized paths obtained in Theorem 3.9 are not necessarily closed or even contractible, but become so after making appropriate modifications. At the same time it is possible to maintain the covering property, namely for any given _P_ -closed semi-algebraic _S_ set, there exists a set of modified parametrized paths, whose union is _S_ . Moreover, these modified sets are closed and contractible. We omit the details of this (technical) construction referring the reader to [19] for more detail. Putting together the constructions outlined above we have: 

**Theorem 3.17.** _There exists an algorithm that given as input a P-closed and bounded semi-algebraic set S, outputs a set of formulas {φ_ 1 _, . . . , φM } such that_ 

_• each R_ ( _φi,_ R<sup>_′k_</sup> ) _is semi-algebraically contractible, and •_ � _R_ ( _φi,_ R<sup>_′k_</sup> ) = Ext( _S,_ R<sup>_′_</sup> ) _,_ 1 _≤i≤M_ 

_where_ R<sup>_′_</sup> _is some real closed extension of_ R _. The complexity of the algorithm is bounded by s_<sup>(</sup><sup>_k_+1)2</sup> _d_<sup>_O_(</sup><sup>_k_5)</sup> _, where s_ = card _P and d_ = max _P ∈P deg_ ( _P_ ) _._ 

3.2.2. _Computing the First Betti Number._ It is now an easy consequence of the existence of singly exponential time covering algorithm (Theorem 3.17), and Theorem 3.15 stated above, along with the fact that we can compute descriptions of the semi-algebraically connected components of semi-algebraic sets in singly exponential time, that we can compute the first Betti number of closed and bounded semi-algebraic sets in singly exponential time (see Remark 3.16 above), since the dimensions of the images and kernels of the homomorphisms of the complex, L<sup>_•_</sup> 2<sup>(</sup><sup>_C_(</sup><sup>_S_))</sup> in Theorem 3.15, can then be computed using traditional algorithms from linear algebra. As mentioned earlier, for arbitrary semi-algebraic sets (not necessarily closed and bounded), there is a singly exponential time reduction to the closed and bounded case using the construction of Gabrielov and Vorobjov [40].

<!-- page 24 -->

SAUGATA BASU 

24 

3.2.3. _Algorithm for Computing the First Few Betti Numbers._ Using the same ideas as above but with a more complicated recursive procedure to construct a suitable complex one has the following: 

**Theorem 3.18.** [9] _For any given ℓ, there is an algorithm that takes as input a P- formula describing a semi-algebraic set S ⊂_ R<sup>_k_</sup> _, and outputs b_ 0( _S_ ) _, . . . , bℓ_ ( _S_ ) _. The complexity of the algorithm is_ ( _sd_ )<sup>_kO_(</sup><sup>_ℓ_)</sup> _, where s_ = card ( _P_ ) _and d_ = max _P ∈P_ deg( _P_ ) _._ 

Note that the complexity is singly exponential in _k_ for every fixed _ℓ_ . 

3.3. **Computing generalized Euler-Poincar´e characteristic.** As mentioned before in Section 2.3.1, efficient algorithms for sign determination of univariate polynomials described in [25, 67] are amongst the most basic algorithms in algorithmic real algebraic geometry. Given _P ⊂_ R[ _X_ ] _, Q ∈_ R[ _X_ ] with card _P_ = _s,_ and deg( _P_ ) _≤ d_ for _P ∈P ∪{Q}_ , these algorithms count for each realizable sign condition of the family _P_ , the cardinality of the set of real zeros of _Q_ , lying in the realization of that sign condition. The complexity of the algorithm in [67] is _sd_<sup>_O_(1)</sup> . 

In the multidimensional case, it is no longer meaningful to talk about the cardinalities of the zero set of _Q_ lying in the realizations of different sign conditions of _P_ . However, there exists another discrete valuation on semi-algebraic sets that properly generalizes the notion of cardinality. This valuation is the Euler-Poincar´e characteristic. 

The **_Euler-Poincar´e characteristic_** , _χ_ ( _S_ ), of a closed and bounded semialgebraic set _S ⊂_ R<sup>_k_</sup> is defined as 



where _bi_ ( _S_ ) is the rank of the _i_ -th simplicial homology group of _S_ . Note that with this definition, _χ_ ( _∅_ ) = 0, and _χ_ ( _S_ ) = card _S,_ whenever card _S < ∞_ . Moreover, _χ_ is additive. 

The Euler-Poincar´e characteristic defined above for closed and bounded semialgebraic set can be extended additively to all semi-algebraic sets. This **_generalized Euler-Poincar´e characteristic_** is then a homeomorphism (but not a homotopy) invariant, and establishes an isomorphism between the **_Grothendieck ring,_** _K_ 0(sa), of homeomorphism classes of semi-algebraic sets and Z. 

The problem of determining the Euler-Poincar´e characteristic of closed semialgebraic sets was considered in [7] where an algorithm was presented for computing the Euler-Poincar´e characteristic of a given closed semi-algebraic set defined by a quantifier-free Boolean formula without negation, with atoms of the form, _Pi ≥_ 0 _, Pi ≤_ 0 _,_ for 1 _≤ i ≤ s,_ deg( _Pi_ ) _≤ d_ . The complexity of the algorithm is ( _ksd_ )<sup>_O_(</sup><sup>_k_)</sup> . Moreover, in the special case when the coefficients of the polynomials in _P_ are integers of bit lengths bounded by _τ_ , the algorithm performs at most ( _ksd_ )<sup>_O_(</sup><sup>_k_)</sup> _τ_<sup>_O_(1)</sup> bit operations. 

The following result (which should be viewed as a generalization of the univariate sign determination algorithm) appears in [17]. 

**Theorem 3.19.** _There exists an algorithm which given an algebraic set Z_ = Z( _Q,_ R<sup>_k_</sup> ) _⊂_ R<sup>_k_</sup> _and a finite set of polynomials P_ = _{P_ 1 _, . . . , Ps} ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _, computes the list χ_ ( _P, Z_ ) _indexed by elements, σ, of_ Sign( _P, Z_ ) _. If the degrees of the polynomials in P ∪{Q} are bounded by d, and the real dimension of Z_ = Z( _Q,_ R<sup>_k_</sup> )

<!-- page 25 -->

25 

_is k_<sup>_′_</sup> _, then the complexity of the algorithm is_ 



_If the coefficients of the polynomials in P ∪{Q} are integers of bit-sizes bounded by τ , then the bit-sizes of the integers appearing in the intermediate computations and the output are bounded by τ_ (( _k_<sup>_′_</sup> log2( _s_ ) + _k_ log2( _d_ )) _d_ )<sup>_O_(</sup><sup>_k_)</sup> _._ 

3.4. **Relation between the complexity of quantifier elimination and the complexity of computing Betti numbers.** It is clear from the previous sections that there are two important strands of research in algorithms in real algebraic geometry, namely 

- (1) Algorithms for deciding sentences in the first-order theory of the reals (with several blocks of quantifiers); 

- (2) Computing topological invariants of semi-algebraic sets (such as their Betti numbers). 

While these two classes of problems might seem quite different, the following reduction result gives a polynomial time reduction of the problem of deciding quantified sentences in the first order theory of the reals with a fixed number of quantifiers to the problem of computing Betti numbers of semi-algebraic sets. For technical reasons, the reduction is only proved for a certain sub-class of formulas which is defined more precisely below. 

**Definition 3.20.** (Compact general decision problem with at most _ω_ quantifier alternations ( **GDP**<sup>**c**</sup> _ω_<sup>))</sup> 

Input. A sentence Φ in the first order theory of R 



where for each _i,_ 1 _≤ i ≤ ω_ , **X**<sup>_i_</sup> = ( _X_ 0<sup>_i, . . . , X_</sup> _k_<sup>_i_</sup> _i_<sup>) is a block of</sup><sup>_ki_+1 variables,</sup> _Qi ∈{∃, ∀}_ , with _Qj̸_ = _Qj_ +1 _,_ 1 _≤ j < ω_ , and _φ_ is a quantifier-free formula defining a _closed_ semi-algebraic subset _S_ of **S**<sup>_k_1</sup> _× · · · ×_ **S**<sup>_kω_</sup> . Output. True or False depending on whether Φ is true or false in the first order theory of R. 

Notation 3. For any semi-algebraic set _S ⊂_ R<sup>_k_</sup> , we denote by _PS_ ( _T_ ), denote the **_Poincar´e polynomial_** of _S_ – namely, 



**Definition 3.21.** (Computing the Poincar´e polynomial of semi-algebraic sets ( **Poincar´e** )) 

Input. A quantifier-free formula defining a semi-algebraic set _S ⊂_ R<sup>_k_</sup> . Output. The Poincar´e polynomial _PS_ ( _T_ ). 

The following reduction result appears in [24]. It says that with a mild hypothesis of compactness, the General Decision Problem with a fixed number of quantifier alternations can be reduced in polynomial time to the problem of computing Betti numbers of semi-algebraic sets. 

**Theorem 3.22.** _For every ω >_ 0 _, there is a deterministic polynomial time reduction of_ **GDP**<sup>**c**</sup> _ω_<sup>_to_</sup><sup>**Poincar´e**.</sup>

<!-- page 26 -->

SAUGATA BASU 

26 

The main ingredients in the proof of Theorem 3.22 is an efficient semi-algebraic realization of the iterated fibered join of a semi-algebraic set with itself over a semi-algebraic map, and Alexander duality that allows one to express the Poincar´e polynomial of a semi-algebraic subset of the sphere in terms of its complement in the sphere. 

3.5. **Effective semi-algebraic triangulation and stratification.** As mentioned above in Section 2.1.2 one obtains an algorithm for computing a semi-algebraic triangulation of semi-algebraic sets using cylindrical algebraic decomposition (after making a generic linear change of co-ordinates). The complexity of this is algorithm dominated by the cost of the performing the cylindrical algebraic decomposition, and is thus doubly exponential. 

Algorithms for computing stratifications of semi-algebraic sets, such that the strata satisfy additional regularity conditions (such as Whitney conditions (a) and (b)) have been considered by several authors. Rannou [63] gave an algorithm for obtaining stratification with regularity conditions that imply the Whitney conditions. The complexity of this algorithm is doubly exponential in the depth of the stratification. Finding a singly exponential algorithm for computing stratifications of semi-algebraic sets remains a major open problem (see Section 5). 

3.6. **Semi-algebraic sets defined by quadratic and partially quadratic systems.** A restricted class of semi-algebraic sets - namely, semi-algebraic sets defined by quadratic inequalities – has been considered by several researchers [4, 5, 45, 12]. As in the case of general semi-algebraic sets, the Betti numbers of such sets can be exponentially large in the number of variables, as can be seen in the following example. 

**Example 3.23.** The set _S ⊂_ R<sup>_ℓ_</sup> defined by 



satisfies _b_ 0( _S_ ) = 2<sup>_ℓ_</sup> . 

However, it turns out that for a semi-algebraic set _S ⊂_ R<sup>_ℓ_</sup> defined by _m_ quadratic inequalities, it is possible to obtain upper bounds on the Betti numbers of _S_ which are polynomial in _ℓ_ and exponential only in _m_ . The first such result is due to Barvinok [5], who proved the following theorem. 

**Theorem 3.24.** [5] _Let S ⊂_ R<sup>_ℓ_</sup> _be defined by Q_ 1 _≥_ 0 _, . . . , Qm ≥_ 0 _,_ deg( _Qi_ ) _≤_ 2 _,_ 1 _≤ i ≤ m. Then b_ ( _S_ ) _≤ ℓ_<sup>_O_(</sup><sup>_m_)</sup> _._ 

_Remark_ 3.25 _._ Notice that the bound in Theorem 3.24 is polynomial in the dimension _ℓ_ for fixed _m_ , and this fact depends crucially on the assumption that the degrees of the polynomials _Q_ 1 _, . . . , Qm_ are at most two. For instance, the semi-algebraic set defined by a _single_ polynomial of degree 4 can have Betti numbers exponentially large in _ℓ_ , as exhibited by the semi-algebraic subset of R<sup>_ℓ_</sup> defined by 



The above example illustrates the delicate nature of the bound in Theorem 3.24, since a single inequality of degree 4 is enough to destroy the polynomial nature of the bound. In contrast to this, it is shown in Theorem 3.30 below that a polynomial

<!-- page 27 -->

27 

bound on the Betti numbers of _S_ continues to hold, even if we allow a few (meaning any constant number) of the variables to occur with degrees larger than two in the polynomials used to describe the set _S_ . 

The bound on the sum of all the Betti numbers in Theorem 3.24 has exponential dependence on the number of inequalities. This dependence is unavoidable, since the semi-algebraic set _S ⊂_ R<sup>_k_</sup> defined by 



has _b_ 0( _S_ ) = 2<sup>_k_</sup> . 

Hence, it is somewhat surprising that for any fixed constant _ℓ_ , the Betti numbers _bk−_ 1( _S_ ) _, . . . , bk−ℓ_ ( _S_ ), of a basic closed semi-algebraic set _S ⊂_ R<sup>_k_</sup> defined by quadratic inequalities, are polynomially bounded. The following theorem appears in [8]. 

**Theorem 3.26.** _Let_ R _a real closed field and S ⊂_ R<sup>_k_</sup> _be defined by_ 



_Then, for ℓ ≥_ 0 _,_ 



3.6.1. _Algorithm for testing emptiness._ The problem of deciding whether a given semi-algebraic set defined by a finite set of quadratic inequalities is empty or not was considered first by Barvinok [4] who proved the following theorem. 

**Theorem 3.27.** [4] _There exists an algorithm which decides if a given system of inequalities Q_ 1 _≥_ 0 _, . . . , Qℓ ≥_ 0 _, with each Qi ∈_ R[ _X_ 1 _, . . . , Xk_ ] _,_ deg( _Qi_ ) _≤_ 2 _, has a solution in_ R<sup>_k_</sup> _, whose complexity is bounded by k_<sup>_O_(</sup><sup>_ℓ_)</sup> _._ 

Barvinok’s algorithm did not produce explicit sample points meeting every semialgebraically connected component of the set of solutions (in the style of Theorem 2.15 in the general case). This was done by Grigoriev and Pasechnik [45]. In fact, they consider the following more general situation. 

Let _S ⊂_ R<sup>_k_</sup> be the pull-back of a _P_ -semi-algebraic subset _T ⊂_ R<sup>_ℓ_</sup> via a quadratic map _Q_ = ( _Q_ 1 _, . . . , Qℓ_ ) : R<sup>_k_</sup> _→_ R<sup>_ℓ_</sup> , where _P ⊂_ R[ _Y_ 1 _, . . . , Yℓ_ ], _Q_ 1 _, . . . , Qℓ ∈_ R[ _X_ 1 _, . . . , Xk_ ] with deg( _Qi_ ) _≤_ 2 for _i_ = 1 _, . . . , ℓ_ . 

In [45] Grigoriev and Pasechnik give an algorithm that computes a set of sample points guaranteed to meet every semi-algebraically connected component of _S_ whose complexity is bounded by ( _ksd_ )<sup>_O_(</sup><sup>_ℓ_)</sup> where _s_ = card _P_ , and _d_ is a bound on the degrees of the polynomials in _P_ . 

_Remark_ 3.28 _._ Note that the problem of deciding the feasibility of even one quartic real polynomial equation is an **NP** -hard problem, and the same is true for systems of quadratic equations. Thus, there is little hope for obtaining a polynomial-time algorithm for either of these problems. The above results are somewhat surprising in that they imply in the quadratic case one obtains polynomial time algorithms for testing feasibility, provided the number of polynomials is kept fixed (see also Section 3.6.3 below). We refer the reader to [56] and [29] for precise definitions of the computational complexity classes that we refer to here and elsewhere in this survey.

<!-- page 28 -->

SAUGATA BASU 

28 

3.6.2. _Computing the top few Betti numbers of basic semi-algebraic sets defined by quadratic inequalities._ Motivated by the polynomial bound on the top few Betti numbers of sets defined by quadratic inequalities (Theorem 3.26), the problem of obtaining a polynomial time algorithm to compute these numbers was investigated in [11] where the following result is proved. 

**Theorem 3.29.** [11] _There exists an algorithm which given a set of s polynomials, P_ = _{P_ 1 _, . . . , Ps} ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _, with_ deg( _Pi_ ) _≤_ 2 _,_ 1 _≤ i ≤ s, computes bk−_ 1( _S_ ) _, . . . , bk−ℓ_ ( _S_ ) _, where S is the set defined by P_ 1 _≤_ 0 _, . . . , Ps ≤_ 0 _. The complexity of the algorithm is_ 

# (3.4) 



_If the coefficients of the polynomials in P are integers of bit-sizes bounded by τ , then the bit-sizes of the integers appearing in the intermediate computations and the output are bounded by τ_ ( _sk_ )<sup>2</sup><sup>_O_(min(</sup><sup>_ℓ,s_))</sup> _._ 

3.6.3. _Significance from the computational complexity theory viewpoint._ Semi-algebraic sets defined by a system of quadratic inequalities have a special significance in the theory of computational complexity. Even though such sets might seem to be the next simplest class of semi-algebraic sets after sets defined by linear inequalities, from the point of view of computational complexity they represent a quantum leap. Whereas there exist (weakly) polynomial time algorithms for solving linear programming, solving quadratic feasibility problem is provably hard. For instance, it follows from an easy reduction from the problem of testing feasibility of a real quartic equation in many variables, that the problem of testing whether a system of quadratic inequalities is feasible is **NP** R-complete in the Blum-Shub-Smale model of computation (see [29]). Assuming the input polynomials to have integer coefficients, the same problem is **NP** -hard in the classical Turing machine model, since it is also not difficult to see that the Boolean satisfiability problem can be posed as the problem of deciding whether a certain semi-algebraic set defined by quadratic inequalities is empty or not. Counting the number of semi-algebraically connected components of such sets is even harder. In fact, it is **PSPACE** -hard [64] ( **PSPACE** is a complexity class which contains the entire polynomial hierarchy), and the proof of this results extend easily to the quadratic case. Moreover, it is proved in [11] for _ℓ_ = _O_ (log _k_ ), computing the _ℓ_ -th Betti number of a basic semialgebraic set defined by quadratic inequalities in R<sup>_k_</sup> is **PSPACE** -hard. In view of these hardness results, it is unlikely that there exist polynomial time algorithms for computing the Betti numbers (or even the first few Betti numbers) of such a set. 

From this point of view, Theorem 3.29 is quite surprising, since it gives a polynomial time algorithm for computing certain Betti numbers of a class of semi-algebraic sets for which computing the zero-th Betti number is already **PSPACE** -hard. 

3.6.4. _Semi-algebraic sets defined by partially quadratic systems._ We have discussed topological as well as algorithmic results concerning general semi-algebraic sets, as well as those defined by quadratic constraints In [23], the authors try to interpolate between results known for general semi-algebraic sets (defined by polynomials of arbitrary degrees) and those known for semi-algebraic sets defined by polynomials of degree at most 2. In order to do so they consider semi-algebraic sets defined by polynomial inequalities, in which the dependence of the polynomials on

<!-- page 29 -->

29 

a _subset of the variables_ is at most quadratic. As a result we obtain common generalizations of the bounds stated in Theorems 3.2 and 3.24. Given any polynomial _P ∈_ R[ _X_ 1 _, . . . , Xk, Y_ 1 _, . . . , Yℓ_ ], we will denote by deg _X_ ( _P_ ) (resp. deg _Y_ ( _P_ )) the total degree of _P_ with respect to the variables _X_ 1 _, . . . , Xk_ (resp. _Y_ 1 _, . . . , Yℓ_ ). Denote by 







The following theorem that interpolates between Theorems 3.1 and 3.24 above is proved in [23]. 

**Theorem 3.30.** _Let S ⊂_ R<sup>_ℓ_+</sup><sup>_k_</sup> _be a_ ( _P ∪Q_ ) _-closed semi-algebraic set. Then_ 



_In particular, for m ≤ ℓ, we have b_ ( _S_ ) _≤ ℓ_<sup>2</sup> ( _O_ ( _s_ + _ℓ_ ) _ℓd_ )<sup>_k_+2</sup><sup>_m_</sup> _._ 

Notice that Theorem 3.30 can be seen as a common generalization of Theorems 3.2 and 3.24, in the sense that we recover similar bounds (that is bounds having the same shape) as in Theorem 3.2 (respectively Theorem 3.24) by setting _ℓ_ and _m_ (respectively _s_ , _d_ and _k_ ) to _O_ (1). 

Note also that as a special case of Theorem 3.30 we obtain a bound on the sum of the Betti numbers of a semi-algebraic set defined over a quadratic map. As mentioned before, such sets have been considered from an algorithmic point of view in [45], where an efficient algorithm is described for computing sample points in every semi-algebraically connected component, as well as testing emptiness, of such sets. 

More precisely we have: 

**Corollary 3.31.** _Let Q_ = ( _Q_ 1 _, . . . , Qk_ ) : R<sup>_ℓ_</sup> _→_ R<sup>_k_</sup> _be a map where each Qi ∈_ R[ _Y_ 1 _, . . . , Yℓ_ ] _and_ deg( _Qi_ ) _≤_ 2 _. Let V ⊂_ R<sup>_k_</sup> _be a P-closed semi-algebraic set for some family P ⊂_ R[ _X_ 1 _, . . . , Xk_ ] _, with_ card _P_ = _s and_ deg( _P_ ) _≤ d, P ∈P. Let S_ = _Q_<sup>_−_1</sup> ( _V_ ) _. Then_ 



The techniques developed in this paper for obtaining tight bounds on the Betti numbers of semi-algebraic sets defined by partly quadratic systems of polynomials also pave the way towards designing more efficient algorithms for computing the Euler-Poincar´e characteristic as well as the Betti numbers of such sets. 

The following theorem appears in [23]. 

**Theorem 3.32.** _There exists an algorithm that takes as input the description of a_ ( _P ∪Q_ ) _-closed semi-algebraic set S (following the same notation as in Theorem 3.30) and outputs its the Euler-Poincar´e characteristic χ_ ( _S_ ) _. The complexity of this algorithm is bounded by_ ( _ℓsmd_ )<sup>_O_(</sup><sup>_m_(</sup><sup>_m_+</sup><sup>_k_))</sup> _. In the case when S is a basic closed semi-algebraic set the complexity of the algorithm is_ ( _ℓsmd_ )<sup>_O_(</sup><sup>_m_+</sup><sup>_k_)</sup> _._ 

The algorithm for computing all the Betti numbers has complexity ( _ℓsmd_ )<sup>2</sup><sup>_O_(</sup><sup>_m_+</sup><sup>_k_)</sup> and its description can be found in [22]. While the complexity of both the algorithms discussed above is _polynomial_ for fixed _m_ and _k_ , the complexity of the algorithm

<!-- page 30 -->

SAUGATA BASU 

30 

for computing the Euler-Poincar´e characteristic is significantly better than that of the algorithm for computing all the Betti numbers. 

Note that the first versions of both these algorithms for computing the EulerPoincar´e characteristic as well as the Betti numbers of semi-algebraic sets defined by purely quadratic constraints having complexity which is polynomial for fixed number of constraints, appeared first in [10] and [11] respectively. The extensions of these algorithms to semi-algebraic sets defined by partially quadratic systems were made in [23] and [22] respectively. 

These latter results indicate that the problem of computing the Betti numbers of semi-algebraic sets defined by a constant number of polynomial inequalities is solvable in polynomial time, even if we allow a small (constant sized) subset of the variables to occur with degrees larger than two in the polynomials defining the given set. 

# 4. Sums of squares and semi-definite programming 

All the algorithms surveyed above have the feature that they are exact, and most of them work over arbitrary real closed fields (even non-archimedean ones). For example, the ring generated by the coefficients, D, could be the ordered ring, Z[ _ε_ ] with _ε_ positive and infinitesimal, contained in the real closed field R = Ralg _⟨ε⟩_ and all algorithms reported above would still work without any modification. 

There are some other approaches to designing algorithms for solving systems of real polynomial equations or testing emptiness of semi-algebraic sets that deserve mention. These approaches strictly assume that the underlying real closed field is the field R of real numbers, and the computations are done with some finite precision. In other words, the algorithms are numerical rather than exact, and as such there is some possibility of error in the outputs. These algorithms are often used in practical applications, where exact or symbolic algorithms are deemed to be too expensive and small errors are considered not very significant. 

We mention one such approach below. 

4.1. **Deciding non-negativity of polynomials using sums-of-squares.** The problem is to decide whether a given polynomial _P ∈_ R[ _X_ 1 _, . . . , Xk_ ] is non-negative in R<sup>_k_</sup> . More generally, the problem is to decide whether a given polynomial _P ∈_ R[ _X_ 1 _, . . . , Xk_ ] is non-negative over a given basic, semi-algebraic subset _K ⊂_ R<sup>_k_</sup> . There are also optimization versions of these problems namely. 

Given _P ∈_ R[ _X_ 1 _, . . . , Xk_ ] compute 



More generally, Given _P ∈_ R[ _X_ 1 _, . . . , Xk_ ] and _K ⊂_ R<sup>_k_</sup> a basic semi-algebraic set, compute 

_p_<sup>min</sup> := _x_ inf _∈K_<sup>_P_(</sup><sup>_x_)</sup><sup>_._</sup> 

For purposes of exposition we concentrate on the first versions of these problems. 

Let the degree of _P_ be 2 _d_ and let Pos _k,d_ (resp. Σ _k,d_ ) denote the cone of nonnegative polynomials (resp. cone of sum of squares) in R[ _X_ 1 _, . . . , Xk_ ] of degree at most 2 _d_ . Clearly Σ _k,d ⊂_ Pos _k,d_ and as known since Hilbert, the inclusion is strict unless the pair ( _k, d_ ) is of the form (1 _, d_ ) _,_ ( _k,_ 1) or ( _k, d_ ) = (2 _,_ 2) [30, Chapter 6]. Note that the cones Pos _k,d_ are in general not understood very well (for instance, their face structure, extreme rays etc.) and testing membership in them is clearly an

<!-- page 31 -->

31 

**NP** -hard problem. On the other hand, the cones Σ _k,d_ are relatively well understood and membership in Σ _k,d_ can be tested via semi-definite programming as a result of the following theorem. 

For any symmetric, square matrix _X ∈_ R<sup>_k×k_</sup> , we let _X ⪰_ 0 denote that _X_ is positive, semi-definite. For each _k, d ≥_ 0, we denote by _Mk,d_ the set of exponent vectors _α_ = ( _α_ 1 _, . . . , αk_ ) _∈_ N<sup>_k_</sup> with _|α|_ =<sup>�</sup><sup>_k_</sup> _i_ =1<sup>_αi≤d_.</sup> 

**Theorem 4.1.** [32, 61] _The following are equivalent._ 

(1) _P_ =<sup>�</sup> _α∈Mk,d_<sup>_pαXα∈_Σ</sup><sup>_k,d._</sup> 

(2) _The following system in matrix variables X_ = ( _Xα,β_ ) _α,β∈Mk,d is feasible:_ 



The feasibility problem in the above theorem is an instance of the feasibility problem in the theory of **_semi-definite programming_** . Semi-definite programming (or semi-definite optimization) is a generalization of linear programming, where the problem is to optimize a linear functional over some affine section of the cone of real symmetric positive semi-definite matrices in the space of _k × k_ real symmetric matrices. Because of its wide ranging applicability, semi-definite programming has been the focus of intense effort on the part of researchers in optimization for developing efficient algorithms for solving semi-definite programming problems. As a result very efficient algorithms based on “interior point methods” (see [55]) have been developed for solving semi-definite optimization problems such as the one in Theorem 4.1. These algorithms are very efficient in practice, but there seems to be no definitive mathematical result which states that the running time is polynomial (in the bit-size of the input) (unlike in the case of linear programming). 

Note that the polynomial optimization problems can also be “approximated” using the sum of squares cone just like above. For example, in order to compute 



one computes 



Since, this latter problem is an example of semi-definite _optimization_ problem and can be solved in practice using efficient interior points methods. Also note that since the latter problem involves optimization over a smaller cone we have that 



The idea of “relaxing” polynomial optimization problems to semi-definite programming has been utilized by Lasserre [48, 50, 49], Parrilo [57] and others to obtain algorithms for performing polynomial optimization which perform well in practice (but see Remark 4.2 below). 

_Remark_ 4.2 _._ While the idea of approximating the cone of non-negative polynomials by the smaller cone of sums of square seems to work well in practice for solving or approximating well solutions of polynomial optimization problems, one should be aware of certain negative results. Blekherman [28] proved that the ratio of the volumes of certain fixed sections of the cones Σ _k,d_ and Pos _k,d_ goes to 0 with _k_

<!-- page 32 -->

SAUGATA BASU 

32 

exponentially fast. This seems to indicate that the approximation of Pos _k,d_ by Σ _k,d_ is very inaccurate as _k_ grows (with _d_ fixed). 

We refer the reader to the excellent survey article by Laurent [51] for more detailed information about the sums-of-squares methods in algorithmic real algebraic geometry. 

4.2. **Complexity of semi-definite programming.** Since semi-definite optimization problems play an important role in the sums-of-square approximation algorithms described above, it is important to be aware of the current complexity status of this problem. As noted above, while interior points algorithms for solving semi-definite programming problems are extremely efficient in practice, there is no definite result known placing the semi-definite programming problem in the class **P** . Khachiyan and Prokolab [60] proved that there exists a polynomial time algorithm for semi-definite programming in case the dimension is fixed. Using results proved by Ramana [62] on exact semi-definite duality theory, it can be deduced (see [71]) that semi-definite feasibility cannot be **NP** -complete unless **NP** = **co** - **NP** (a hypothesis not believed to be true). In the Blum-Shub-Smale model of computation over real machines [29], the semi-definite feasibility problem is clearly in the class **NP** R , and it is unknown if it is any easier than ordinary real polynomial feasibility problem in this model. 

# 5. Open problems 

We list here some interesting open problems some of which could possibly be tackled in the near future. 

_Computing Betti numbers in singly exponential time ?_ Suppose _S ⊂_ R<sup>_k_</sup> is a semialgebraic set defined in terms of _s_ polynomials, of degrees bounded by _d_ . One of the most fundamental open questions in algorithmic semi-algebraic geometry, is whether there exists a singly exponential (in _k_ ) time algorithm for computing the Betti numbers of _S_ . The best we can do so far is summarized in Theorem 3.18 which gives the existence of singly exponential time algorithms for computing the first _ℓ_ Betti numbers of _S_ for any constant _ℓ_ . A big challenge is to extend these ideas to design an algorithm for computing all the Betti numbers of _S_ . 

_Computing semi-algebraic triangulations in singly exponential time ?_ A related question is whether there exists an algorithm for computing semi-algebraic triangulations with singly exponential complexity. Clearly, such an algorithm would also make possible the computation of Betti numbers in singly exponential time. 

_More Efficient Algorithms for Computing the Number of Connected Components in the Quadratic Case ?_ As described in Section 3.6 for semi-algebraic sets in R<sup>_k_</sup> defined by _ℓ_ quadratic inequalities, there are algorithms for deciding emptiness, as well as computing sample points in every semi-algebraically connected component whose complexity is bounded by _k_<sup>_O_(</sup><sup>_ℓ_)</sup> . We also have an algorithm for computing the Euler-Poincar´e characteristic of such sets whose complexity is _k_<sup>_O_(</sup><sup>_ℓ_)</sup> . However, the best known algorithm for computing the number of semi-algebraically connected components of such sets has complexity _k_<sup>2</sup><sup>_O_(</sup><sup>_ℓ_)</sup> (as a special case of the algorithm

<!-- page 33 -->

33 

for computing all the Betti numbers given in Theorem 3.26). This raises the question whether there exists a more efficient algorithm with complexity _k_<sup>_O_(</sup><sup>_ℓ_)</sup> or even _k_<sup>_O_(</sup><sup>_ℓ_2)</sup> for counting the number of semi-algebraically connected components of such sets. Roadmap type constructions used for counting semi-algebraically connected components in the case of general semi-algebraic sets cannot be directly employed in this context, because such algorithms will have complexity exponential in _k_ . Recent work by Coste and Moussa [36] on the geodesic diameter of semi-algebraic sets defined by few quadratic inequalities might contain some relevant hints towards this goal. 

_More Efficient Algorithms for Computing the Number of Connected Components for General Semi-algebraic Sets ?_ A very interesting open question is whether the exponent _O_ ( _k_<sup>2</sup> ) in the complexity of roadmap algorithms (cf. Theorem 3.6) can be improved to _O_ ( _k_ ), so that the complexity of testing connectivity becomes asymptotically the same as that of testing emptiness of a semi-algebraic set (cf. Theorem 2.15). Recent improvements in the complexity of roadmap algorithms described in Section 3.1.2 above, certainly gives some hope in this regard. 

Such an improvement would go a long way in making this algorithm practically useful. It would also be of interest for studying metric properties of semi-algebraic sets because of the following. Applying Crofton’s formula from integral geometry one immediately obtains as a corollary of Theorem 3.6 (using the same notation as in the theorem) an upper bound of _s_<sup>_k′_+1</sup> _d_<sup>_O_(</sup><sup>_k_2)</sup> on the length of a semi-algebraic connecting path connecting two points in any semi-algebraically connected component of _S_ (assuming that _S_ is contained in the unit ball centered at the origin). An improvement in the complexity of algorithms for constructing connecting paths (such as the roadmap algorithm) would also improve the bound on the length of connecting paths. Recent results due to D’Acunto and Kurdyka [37] show that it is possible to construct semi-algebraic paths of length _d_<sup>_O_(</sup><sup>_k_)</sup> between two points of _S_ (assuming that _S_ is a semi-algebraically connected component of a real algebraic set contained in the unit ball defined by polynomials of degree _d_ ). However, the semi-algebraic complexity of such paths cannot be bounded in terms of the parameters _d_ and _k_ . The improvement in the complexity suggested above, apart from its algorithmic significance, would also be an effective version of the results in [37]. 

_Remove the compactness assumption in Theorem 3.22._ More generally, investigate the role of compactness in the Blum-Shub-Smale model of computations over real closed fields (see [24] for more details). 

# 6. Acknowledgment 

The author was partially supported by an NSF grant CCF-0915954. 

# References 

> [1] B. Bank, M. Giusti, J. Heintz, and G. M. Mbakop. Polar varieties, real equation solving, and data structures: the hypersurface case. _J. Complexity_ , 13(1):5–27, 1997. 

> [2] B. Bank, M. Giusti, J. Heintz, and G. M. Mbakop. Polar varieties and efficient real elimination. _Math. Z._ , 238(1):115–144, 2001. 

> [3] Bernd Bank, Marc Giusti, Joos Heintz, Mohab Safey El Din, and Eric Schost. On the geometry of polar varieties. _Appl. Algebra Engrg. Comm. Comput._ , 21(1):33–83, 2010.

<!-- page 34 -->

SAUGATA BASU 

34 

- [4] A. I. Barvinok. Feasibility testing for systems of real quadratic equations. _Discrete Comput. Geom._ , 10(1):1–13, 1993. 

- [5] A. I. Barvinok. On the Betti numbers of semialgebraic sets defined by few quadratic inequalities. _Math. Z._ , 225(2):231–244, 1997. 

- [6] S. Basu. New results on quantifier elimination over real closed fields and applications to constraint databases. _J. ACM_ , 46(4):537–555, 1999. 

- [7] S. Basu. On bounding the Betti numbers and computing the Euler characteristic of semialgebraic sets. _Discrete Comput. Geom._ , 22(1):1–18, 1999. 

- [8] S. Basu. Different bounds on the different Betti numbers of semi-algebraic sets. _Discrete Comput. Geom._ , 30(1):65–85, 2003. ACM Symposium on Computational Geometry (Medford, MA, 2001). 

- [9] S. Basu. Computing the first few Betti numbers of semi-algebraic sets in single exponential time. _J. Symbolic Comput._ , 41(10):1125–1154, 2006. 

- [10] S. Basu. Efficient algorithm for computing the Euler-Poincar´e characteristic of a semialgebraic set defined by few quadratic inequalities. _Comput. Complexity_ , 15(3):236–251, 2006. 

- [11] S. Basu. Computing the top few Betti numbers of semi-algebraic sets defined by quadratic inequalities in polynomial time. _Found. Comput. Math._ , 8(1):45–80, 2008. 

- [12] S. Basu and M. Kettner. A sharper estimate on the Betti numbers of sets defined by quadratic inequalities. _Discrete Comput. Geom._ , 39(4):734–746, 2008. 

- [13] S. Basu, R. Pollack, and M.-F. Roy. On the combinatorial and algebraic complexity of quantifier elimination. _J. ACM_ , 43(6):1002–1045, 1996. 

- [14] S. Basu, R. Pollack, and M.-F. Roy. On computing a set of points meeting every cell defined by a family of polynomials on a variety. _J. Complexity_ , 13(1):28–37, 1997. 

- [15] S. Basu, R. Pollack, and M.-F. Roy. Computing roadmaps of semi-algebraic sets on a variety. _J. Amer. Math. Soc._ , 13(1):55–82, 2000. 

- [16] S. Basu, R. Pollack, and M.-F. Roy. Betti number bounds, applications and algorithms. In _Current Trends in Combinatorial and Computational Geometry: Papers from the Special Program at MSRI_ , volume 52 of _MSRI Publications_ , pages 87–97. Cambridge University Press, 2005. 

- [17] S. Basu, R. Pollack, and M.-F. Roy. Computing the Euler-Poincar´e characteristics of sign conditions. _Comput. Complexity_ , 14(1):53–71, 2005. 

- [18] S. Basu, R. Pollack, and M.-F. Roy. _Algorithms in real algebraic geometry_ , volume 10 of _Algorithms and Computation in Mathematics_ . Springer-Verlag, Berlin, 2006 (second edition). 

- [19] S. Basu, R. Pollack, and M.-F. Roy. Computing the first Betti number of a semi-algebraic set. _Found. Comput. Math._ , 8(1):97–136, 2008. 

- [20] Saugata Basu, Marie-Fran¸coise Roy, Mohab Safey El Din, and Eric Schost. Baby step-giant step roadmap algorithm for general algebraic sets. _manuscript_ . 

- [21] Saugata Basu, Andrei Gabrielov, and Nicolai Vorobjov. Semi-monotone sets. _arXiv:1004.5047v1 [math.LO]_ . 

- [22] Saugata Basu, Dmitrii V. Pasechnik, and Marie-Fran¸coise Roy. Computing the Betti numbers of semi-algebraic sets defined by partly quadratic sytems of polynomials. _J. Algebra_ , 321(8):2206–2229, 2009. 

- [23] Saugata Basu, Dmitrii V. Pasechnik, and Marie-Fran¸coise Roy. Bounding the Betti numbers and computing the Euler-Poincar´e characteristic of semi-algebraic sets defined by partly quadratic systems of polynomials. _J. Eur. Math. Soc. (JEMS)_ , 12(2):529–553, 2010. 

- [24] Saugata Basu and Thierry Zell. Polynomial hierarchy, Betti numbers, and a real analogue of Toda’s theorem. _Found. Comput. Math._ , 10(4):429–454, 2010. 

- [25] M. Ben-Or, D. Kozen, and J. Reif. The complexity of elementary algebra and geometry. _J. of Computer and Systems Sciences_ , 18:251–264, 1986. 

- [26] Michael Benedikt, Guozhu Dong, Leonid Libkin, and Limsoon Wong. Relational expressive power of constraint query languages. _J. ACM_ , 45(1):1–34, 1998. 

- [27] A. Bj¨orner. Topological methods. In R. Graham, M. Grotschel, and L. Lovasz, editors, _Handbook of Combinatorics_ , volume II, pages 1819–1872. North-Holland/Elsevier, 1995. 

- [28] Grigoriy Blekherman. There are significantly more nonnegative polynomials than sums of squares. _Israel J. Math._ , 153:355–380, 2006. 

- [29] L. Blum, F. Cucker, M. Shub, and S. Smale. _Complexity and real computation_ . SpringerVerlag, New York, 1998. With a foreword by Richard M. Karp.

<!-- page 35 -->

35 

- [30] J. Bochnak, M. Coste, and M.-F. Roy. _G´eom´etrie alg´ebrique r´eelle (Second edition in english: Real Algebraic Geometry)_ , volume 12 (36) of _Ergebnisse der Mathematik und ihrer Grenzgebiete [Results in Mathematics and Related Areas ]_ . Springer-Verlag, Berlin, 1987 (1998). 

- [31] J. Canny. Computing road maps in general semi-algebraic sets. _The Computer Journal_ , 36:504–514, 1993. 

- [32] M. D. Choi, T. Y. Lam, and B. Reznick. Sums of squares of real polynomials. In _K-theory and algebraic geometry: connections with quadratic forms and division algebras (Santa Barbara, CA, 1992)_ , volume 58 of _Proc. Sympos. Pure Math._ , pages 103–126. Amer. Math. Soc., Providence, RI, 1995. 

- [33] G. E. Collins. Quantifier elimination for real closed fields by cylindric algebraic decomposition. In _Second GI Conference on Automata Theory and Formal Languages_ , volume 33 of _Lecture Notes in Computer Science_ , pages 134–183, Berlin, 1975. Springer- Verlag. 

- [34] G.E. Collins. Quantifier elimination for real closed fields by cylindrical algebraic decomposition. _LNCS_ , 33:134–183, 1975. 

- [35] M. Coste and M.-F. Roy. Thom’s lemma, the coding of real algebraic numbers and the topology of semi-algebraic sets. _Journal of Symbolic Computation_ , 5(1/2):121–129, 1988. 

- [36] Michel Coste and Seydou Moussa. Geodesic diameter of sets defined by few quadratic equations and inequalities. _arXiv:1004.5047v1 [math.LO]_ . 

- [37] D. D’Acunto and K. Kurdyka. Bounds for gradient trajectories and geodesic diameter of real algebraic sets. _Bull. London Math. Soc._ , 38(6):951–965, 2006. 

- [38] James H. Davenport and Joos Heintz. Real quantifier elimination is doubly exponential. _J. Symbolic Comput._ , 5(1-2):29–35, 1988. 

- [39] Mohab Safey el Din and Eric Schost. A baby steps/giant steps probabilistic algorithm for computing roadmaps in smooth bounded real hypersurface. _Discrete Comput. Geom._ , 45(1):181– 220, 2010. 

- [40] A. Gabrielov and N. Vorobjov. Betti numbers of semialgebraic sets defined by quantifier-free formulae. _Discrete Comput. Geom._ , 33(3):395–401, 2005. 

- [41] Andrei Gabrielov and Nicolai Vorobjov. Approximation of definable sets by compact families, and upper bounds on homotopy and homology. _J. Lond. Math. Soc. (2)_ , 80(1):35–54, 2009. 

- [42] L. Gournay and J. J. Risler. Construction of roadmaps of semi-algebraic sets. _Appl. Algebra Eng. Commun. Comput._ , 4(4):239–252, 1993. 

- [43] D. Grigoriev and N. Vorobjov. Counting connected components of a semi-algebraic set in subexponential time. _Comput. Complexity_ , 2(2):133–186, 1992. 

- [44] D. Yu. Grigoriev and N. N. Vorobjov, Jr. Solving systems of polynomial inequalities in subexponential time. _J. Symbolic Comput._ , 5(1-2):37–64, 1988. 

- [45] Dima Grigoriev and Dmitrii V. Pasechnik. Polynomial-time computing over quadratic maps. I. Sampling in real algebraic sets. _Comput. Complexity_ , 14(1):20–52, 2005. 

- [46] J. Heintz, M.-F. Roy, and P. Solern`o. Description of the connected components of a semialgebraic set in single exponential time. _Discrete and Computational Geometry_ , 11:121–140, 1994. 

- [47] Gabriela Jeronimo, Daniel Perrucci, and Juan Sabia. On sign conditions over real multivariate polynomials. _Discrete Comput. Geom._ , 44(1):195–222, 2010. 

- [48] Jean B. Lasserre. Global optimization with polynomials and the problem of moments. _SIAM J. Optim._ , 11(3):796–817 (electronic), 2000/01. 

- [49] Jean B. Lasserre. Convergent SDP-relaxations in polynomial optimization with sparsity. _SIAM J. Optim._ , 17(3):822–843 (electronic), 2006. 

- [50] Jean B. Lasserre. A sum of squares approximation of nonnegative polynomials. _SIAM J. Optim._ , 16(3):751–765 (electronic), 2006. 

- [51] Monique Laurent. Sums of squares, moment matrices and optimization over polynomials. In _Emerging applications of algebraic geometry_ , volume 149 of _IMA Vol. Math. Appl._ , pages 157–270. Springer, New York, 2009. 

- [52] S. Lojasiewicz. Triangulation of semi-analytic sets. _Ann. Scuola Norm. Sup. Pisa, Sci. Fis. Mat._ , 18(3):449–474, 1964. 

- [53] J. Milnor. On the Betti numbers of real varieties. _Proc. Amer. Math. Soc._ , 15:275–280, 1964. 

- [54] L. Monck. An elemantary recursive decision procedure for Th(R _,_ + _._ ).<sup>˙</sup> _Univ. of Calif., Berkeley, Dept. of Math., thesis_ .

<!-- page 36 -->

SAUGATA BASU 

### 36 

- [55] Yurii Nesterov and Arkadii Nemirovskii. _Interior-point polynomial algorithms in convex programming_ , volume 13 of _SIAM Studies in Applied Mathematics_ . Society for Industrial and Applied Mathematics (SIAM), Philadelphia, PA, 1994. 

- [56] C. Papadimitriou. _Computational Complexity_ . Addison-Wesley, 1994. 

- [57] Pablo A. Parrilo. Semidefinite programming relaxations for semialgebraic problems. _Math. Program._ , 96(2, Ser. B):293–320, 2003. Algebraic and geometric methods in discrete optimization. 

- [58] Daniel Perrucci. Linear solving for sign determination. _arXiv:0911.5707v1 [math.AG]_ . 

- [59] I. G. Petrovski˘ı and O. A. Ole˘ınik. On the topology of real algebraic surfaces. _Izvestiya Akad. Nauk SSSR. Ser. Mat._ , 13:389–402, 1949. 

- [60] Lorant Porkolab and Leonid Khachiyan. On the complexity of semidefinite programs. _J. Global Optim._ , 10(4):351–365, 1997. 

- [61] Victoria Powers and Thorsten W¨ormann. An algorithm for sums of squares of real polynomials. _J. Pure Appl. Algebra_ , 127(1):99–104, 1998. 

- [62] Motakuri V. Ramana. An exact duality theory for semidefinite programming and its complexity implications. _Math. Programming_ , 77(2, Ser. B):129–162, 1997. Semidefinite programming. 

- [63] E. Rannou. The complexity of stratification computation. _Discrete Comput. Geom._ , 19(1):47– 78, 1998. 

- [64] J. Reif. Complexity of the mover’s problem and generalizations. In _IEEE Transactions on Robotics and Automation_ , pages 421–427, 1979. 

- [65] J. Renegar. On the computational complexity and geometry of the first-order theory of the reals. I-III. _J. Symbolic Comput._ , 13(3):255–352, 1992. 

- [66] J. J. Rotman. _An Introduction to Algebraic Topology_ . Springer-Verlag, 1988. 

- [67] M.-F. Roy and A. Szpirglas. Complexity of the computations with real algebraic numbers. _Journal of Symbolic computation_ , 10:39–51, 1990. 

- [68] Mohab Safey El Din and Eric<sup>´</sup> Schost. Polar varieties and computation of one point in each connected component of a smooth algebraic set. In _Proceedings of the 2003 International Symposium on Symbolic and Algebraic Computation_ , pages 224–231 (electronic), New York, 2003. ACM. 

- [69] Mohab Safey El Din and Eric<sup>´</sup> Schost. Properness defects of projections and computation of at least one point in each connected component of a real algebraic set. _Discrete Comput. Geom._ , 32(3):417–430, 2004. 

- [70] J. Schwartz and M. Sharir. On the piano movers’ problem ii. general techniques for computing topological properties of real algebraic manifolds. _Adv. Appl. Math._ , 4:298–351, 1983. 

- [71] Sergey P. Tarasov and Mikhail N. Vyalyi. Semidefinite programming and arithmetic circuit evaluation. _Discrete Appl. Math._ , 156(11):2070–2078, 2008. 

- [72] A. Tarski. _A decision method for elementary algebra and geometry_ . University of California Press, Berkeley and Los Angeles, Calif., 1951. 2nd ed. 

- [73] R. Thom. Sur l’homologie des vari´et´es alg´ebriques r´eelles. In _Differential and Combinatorial Topology (A Symposium in Honor of Marston Morse)_ , pages 255–265. Princeton Univ. Press, Princeton, N.J., 1965. 

- [74] H. R. W¨uthrich. Ein Entschiedungsverfahren f¨ur die Theorie der reell-abgeschlossenen K¨orper. _LNCS_ , 43:138–162, 1976. 

Department of Mathematics, Purdue University, West Lafayette, IN 47907, U.S.A. _E-mail address_ : `sbasu@math.purdue.edu`
