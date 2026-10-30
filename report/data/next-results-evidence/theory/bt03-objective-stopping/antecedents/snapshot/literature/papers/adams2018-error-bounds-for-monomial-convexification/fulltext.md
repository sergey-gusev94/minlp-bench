<!-- page 1 -->

# Error bounds for monomial convexification in polynomial optimization 

Warren Adams, Akshay Gupte, and Yibo Xu 

November 23, 2017 

##### Abstract 

Convex hulls of monomials have been widely studied in the literature, and monomial convexifications are implemented in global optimization software for relaxing polynomials. However, there has been no study of the error in the global optimum from such approaches. We give bounds on the worst-case error for convexifying a monomial over subsets of [0, 1]<sup>n</sup> . This implies additive error bounds for relaxing a polynomial optimization problem by convexifying each monomial separately. Our main error bounds depend primarily on the degree of the monomial, making them easy to compute. Since monomial convexification studies depend on the bounds on the associated variables, in the second part, we conduct an error analysis for a multilinear monomial over two different types of box constraints. As part of this analysis, we also derive the convex hull of a multilinear monomial over [−1, 1]<sup>n</sup> . 

Keywords. Polynomial optimization, Monomial, Multilinear, Convex hull, Error analysis, Means inequality 

AMS subject classification. 90C26, 65G99, 52A27 

## 1 Introduction 

A polynomial p ∈ R[x], where R[x] = R[x1, . . . , xn] is the ring of n-variate polynomials, is a linear combination of monomials and is expressed as p(x) =<sup>�</sup> α<sup>cαxαwherethesumisfinite,</sup> x<sup>α</sup> :=<sup>�n</sup> j=1<sup>xα</sup> j<sup>j</sup> is a monomial, and every αj is a nonnegative integer. A polynomial optimization problem is 

zS<sup>∗= min {p(x) | x ∈S}</sup> 

for a compact convex set S and p ∈ R[x]. It is common to assume that the degree of the polynomial is bounded by some constant m and this is denoted by p ∈ R[x]m. Polynomials, in general, are nonconvex functions, thereby necessitating the use of global optimization algorithms for optimizing them. Strong and efficiently computable convex relaxations are a major component of these algorithms, making them a subject of ongoing research. One approach for devising good relaxations is based on taking the convex envelope of each polynomial p(x) over S. However, since this computation is NP-hard even in the most basic cases having m = 2 and S = [0, 1]<sup>n</sup> or S being a standard simplex, a main emphasis of the envelope studies has been on finding the envelope either under structural assumptions on S or by considering only a subset of all the monomials appearing in p(x). 

> Department of Mathematical Sciences, Clemson University 

> Email address: {wadams,agupte,yibox}@clemson.edu 

1

<!-- page 2 -->

Also, one is interested in obtaining polyhedral relaxations of the envelope so that lower bounds can be computed cheaply by solving linear programs (LPs) iteratively [LS14; MF05; SDL12; TRX13]. If p(x) is a multilinear polynomial (i.e. αj ∈{0, 1} for all j) and S is a box, then the envelopes are polyhedral and we know exponential sized extended formulations [Rik97; She97], as well as valid inequalities [CRH17; DPK16] and efficient cutting planes [Bao+15; MSF15] in projected spaces. A second method for obtaining lower bounds on the polynomial optimization problem has been to use the moments approach and Lasserre [Las01] hierarchy of semidefinite relaxations (SDPs) that converges to the global optimum [Las15; Lau09]. All of these techniques can of course also be used for relaxing a optimization problem that has polynomials in both the objective and constraints. 

For a general polynomial p(x) =<sup>�</sup> α<sup>cαxα,giventhatitishardtofindtheenvelopeexplicitly</sup> and that computability of the SDP bounds does not scale well, a common relaxation technique, motivated by the classical work of McCormick [McC76], has been to replace each monomial x<sup>α</sup> with a continuous variable, say w, and then add inequalities to convexify the graph of x<sup>α</sup> over S, which is the set {(x, w) ∈ S × R | w = x<sup>α</sup> }. This is referred to as monomial convexification, and it typically yields a weaker relaxation than the envelope of the polynomial due to the fact that the envelope operator does not distribute over sums in general. However, because they may be cheaper and easier to generate than convexification of the entire polynomial, convex hulls of monomials have received significant attention [Bao+15; Bel+09; BD17; LP03] and are also routinely implemented in leading global optimization software [DS16; MF14; TS05]. We still do not know an explicit form for the convex hull of a general monomial, but a number of results are available for bivariate monomials [Loc16] and n-variate multilinear monomials [AKF83; BMN10; Ben04; Cra93; LNL12; MF04; RS01]. Moreover, there also exist challenging applications [BMW10] where the constraints can be formulated as having only monomial terms, thereby making monomial convexifications necessary for obtaining strong relaxations. 

To quantify the strength of a relaxation of p(x), one is interested in bounding the error produced with respect to the global optimum zS<sup>∗byoptimizingoverthisrelaxation.Errorbounds</sup> for converging solutions of iterative optimization algorithms have been the subject of study before [Pan97], but since these are not suited for studying relaxation strengths, different error measures have been proposed. Luedtke, Namazifar, and Linderoth [LNL12] studied a relative error measure for the relaxation of a bilinear polynomial p ∈ R[x]2 over S = [0, 1]<sup>n</sup> obtained by convexifying each monomial with its McCormick envelopes. They showed that for every x ∈ [0, 1]<sup>n</sup> , the ratio of the difference between the McCormick overestimator and underestimator values at x and the difference between the concave and convex envelope values at x can be bounded by a constant that is solely in terms of the chromatic number of the co-occurrence graph of the bilinear polynomial. Recently, Boland et al. [Bol+17] showed that this same ratio cannot be bounded by a constant independent of n. Another, and somewhat natural, way of measuring the error from a relaxation is to bound the absolute gap zS<sup>∗−z˜S,wherez˜Sis alowerbound onz</sup> S<sup>∗due tosomeconvexrelaxation</sup> of {(x, w) ∈ S × R | w = p(x)}. Such a bound helps determine how close one is to optimality in a global optimization algorithm. Also, there are examples (cf.<sup>�n</sup> j=1<sup>xjover[1, r]nin[LNL12,pp.</sup> 332]) where the relative error gap of McCormick relaxation goes to ∞, while this can never happen with the absolute gap. The only result that we know of on bounding absolute gaps for general polynomials is due to De Klerk and Laurent [DKL10] who used Bernstein approximation of polynomials for a hierarchy of LP and SDP relaxations. (On the contrary, [DKLS15; DKLS16] bound the absolute error from upper bounds on zS<sup>∗.).Wementionthattheabsoluteerrorsarisingfrom</sup> piecewise linear relaxations of bilinear monomials appearing in a specific application were studied by Dey and Gupte [DG15]. Finally, a third error measure is based on comparing the volume of a convex relaxation to the volume of the convex hull. This has been done for McCormick relaxations of a trilinear monomial over a box by Speakman and Lee [SL17]. 

2

<!-- page 3 -->

Our contribution. In this paper, we bound the absolute gap to zS<sup>∗from monomial convexification</sup> and thereby add to the small number of explicit error bounds for polynomial optimization. To bound this gap, we analyze the error in relaxing a monomial with its convex hull. This error analysis not only implies a bound on the absolute gap to zS<sup>∗butitalsocanbeusedforboundingtheerrorin</sup> relaxing any optimization problem with polynomials in both the objective and constraints. Our error measure is the maximum absolute deviation between the actual value and the approximate value of the monomial. Thus for any set X in the (x, w)-space, we denote the error of X with respect to x<sup>α</sup> by µ (X), which is defined as 



We will mostly be interested in the error µ (·) for the convex hull of the graph of x<sup>α</sup> and for the convex and concave envelopes of x<sup>α</sup> . As mentioned earlier, monomial convexification errors have gone largely unnoticed in the literature, the only results being for the bilinear monomial x1x2. The folklore result [cf. AKF83] for x1x2 over a rectangle [l1, u1] × [l2, u2] states that the convex hull and envelope errors are attained at (x1, x2) = (<sup>u1</sup> 2<sup>+l1</sup> ,<sup>u2+</sup> 2<sup>l2</sup> ), which is the midpoint of the two diagonals of the box. Linderoth [Lin05] derived error formulae for x1x2 over triangles created by the two diagonals of [l1, u1] × [l2, u2]. Since convex hull and envelope results for a bilinear polynomial are invariant to affine transformations, it is equivalent to consider x1x2 over [0, 1]<sup>2</sup> . Substituting n = 2 and α1 = α2 = 1 in our forthcoming error bounds recover these known errors. 

Notation. The vector of ones is `1` , the i<sup>th</sup> unit coordinate vector is ei, and the vector of zeros is 0; the dimensions will be apparent from the context in which these vectors are used. The convex hull of a set X is conv X and the relative interior of conv X is rel. int X. A nonempty box in R<sup>n</sup> is [l, u] := [l1, u1] × · · · × [ln, un]. The standard boxes that we focus on in this paper are [0, 1]<sup>n</sup> , [−1, 1]<sup>n</sup> , and [1, r]<sup>n</sup> , for arbitrary scalar r > 1. Another compact convex set of interest to us is the standard n-simplex ∆n := conv{0, e1, . . . , en} = �x ≥ 0 |<sup>�n</sup> j=1<sup>xj≤1</sup> �. For convenience, we write f (x) := x<sup>α</sup> , fS<sup>min</sup> := minx∈S f (x), fS<sup>max</sup> := maxx∈S f (x). The convex envelope of x<sup>α</sup> over S, which is defined as the pointwise supremum of all convex underestimators of x<sup>α</sup> over S, is denoted by vexS[f ]. The concave envelope, which is analogously defined, is cavS[f ]. The graph of a function g(x) with domain S is denoted by GS(g) := {(x, w) ∈ S × R | w = g(x)}. The graphs of the monomial and its envelopes are GS(f ), G (vexS[f ]) and G (cavS[f ]). Two special types of monomials are the symmetric monomial and the multilinear monomial. The former has α = α0 `1` for some α0 ∈ Z≥1, and the latter, denoted by m(x) :=<sup>�n</sup> j=1<sup>xj,isaspecialcaseoftheformerwithα=</sup><sup>`1`.</sup> For β ∈ R<sup>n</sup> +<sup>,wedenote |β| := �n</sup> j=1<sup>βj.</sup> 

### 1.1 Main results 

We obtain strong and explicit upper bounds on µ (·) for different types of monomials. In the polynomial optimization literature, it is common to assume, upto scaling and translation, that the domain S of the problem is a subset of [0, 1]<sup>n</sup> . When analyzing a single monomial, this assumption is not without loss of generality since the monomial basis of R[x] is not closed upto translating and scaling the variables. Hence we divide our analysis into two parts. First, we consider a general monomial f (x) = x<sup>α</sup> over a compact convex set S ⊆ [0, 1]<sup>n</sup> , and bound the errors without using explicit analytic forms of the envelopes, which are hard to compute and unknown in closed form for arbitrary S. The concave error is bounded by computing the error from a specific concave overestimator that is precisely the concave envelope of x<sup>α</sup> over [0, 1]<sup>n</sup> . On the convex side, we bound the error for any convex underestimator given as the pointwise supremum of (possibly uncountably 

3

<!-- page 4 -->

many) linear functions, each of which underestimates x<sup>α</sup> over S. Thus our error analysis has a distinctly polyhedral flavor. 

In the second part, we limit our attention to a multilinear monomial m(x) =<sup>�n</sup> j=1<sup>xj,butthe</sup> domain S is either a box with constant ratio or a symmetric box. By a box with constant ratio, we mean any box [l, u] for which there exists a scalar r > 1 such that ui/li = r for all i with li > 0, and li/ui = r for all i with li < 0. By a symmetric box, we mean any box [l, u] that has ui = −li for all i. Since these boxes are simple scalings of [1, r]<sup>n</sup> and [−1, 1]<sup>n</sup> , respectively, and our error measure µ (·) scales, we restrict our attention to only [1, r]<sup>n</sup> and [−1, 1]<sup>n</sup> . Contrary to the first part, here we first derive explicit polyhedral characterizations of the envelopes and convex hulls over [1, r]<sup>n</sup> and [−1, 1]<sup>n</sup> and use them to perform a tight error analysis. The polyhedral representations for the [1, r]<sup>n</sup> case follow from the literature, whereas those over [−1, 1]<sup>n</sup> are established in this paper. 

#### 1.1.1 General monomial 



Theorem 1.1. For the monomial f (x) = x<sup>α</sup> over S ⊆ [0, 1]<sup>n</sup> , we have 



where for σj := 1 − max{xj | x ∈ S}, we define 



If 0, `1` ∈ S, then µ �conv GS(f )� = µ �G (cavS[f ])� = C<sup>1</sup> d<sup>.</sup> 

The monotonicity of C<sup>1</sup> d<sup>andC</sup> d<sup>2withrespecttodsuggeststheintuitiveresultthatconvexifying</sup> higher degree monomials will likely produce greater errors. As d →∞, we have C<sup>1</sup> d<sup>→1and</sup> C<sup>2</sup> d<sup>→1/e.</sup> 

The bounds C<sup>1</sup> d<sup>andC2</sup> d<sup>dependonlyonthedegreeofthemonomial.Theyareaconsequenceof</sup> some general error bounds, established in Theorem 3.1 for the concave error and in Theorem 3.2 for the convex error, that depend on how the monomial behaves over the domain S. The arguments used in proving Theorem 1.1 also imply that a family of convex relaxations of GS(f ) has error equal to C<sup>1</sup> d<sup>.WeshowthisinProposition3.6.WealsoguaranteeinCorollary3.4thattheconvex</sup> envelope error bound C<sup>2</sup> d<sup>istightform(x)overS= [0, 1]n.</sup> 

Theorem 1.1 has two immediate implications. First, we obtain the error in convexifying a monomial over [0, 1]<sup>n</sup> . 



Second, we obtain an additive error bound on polynomial optimization over subsets of [0, 1]<sup>n</sup> . For a polynomial p =<sup>�</sup> α<sup>cαxα∈R[x],denote</sup> 



4

<!-- page 5 -->

Let zS<sup>mono</sup> := min{<sup>�</sup> α<sup>cαwα|(x, wα)∈conv GS(f )∀α}bethelowerbound1frommonomial</sup> convexification on the global optimum zS<sup>∗= minx∈S p(x).</sup> 

Corollary 1.2. For any p ∈ R[x]m and compact convex S ⊆ [0, 1]<sup>n</sup> , 



Applying Theorem 1.1 and the construction of L<sup>′</sup> (p) gives us zS<sup>∗−z</sup> S<sup>mono</sup> ≤ L<sup>′</sup> (p)<sup>�</sup> α<sup>1.</sup> Since p ∈ R[x]m, there are at most �n+nm� monomials in p(x), leading to the claimed error bound. 

Computing L<sup>′</sup> (p) may get tedious if p(x) has a large number of monomials. A cheaper bound is possible by considering only the largest coefficient in p(x). 

Corollary 1.3. For any p ∈ R[x]m and compact convex S ⊆ [0, 1]<sup>n</sup> , 



Proof. Follows from Corollary 1.2 after using d ≤ m and C<sup>1</sup> d<sup>beingmonotoneind.</sup> 

The bounds from Theorem 1.1, although applicable to arbitrary S ⊆ [0, 1]<sup>n</sup> , can be weak if 0 ∈ S and `1` ∈/ S. To emphasize this, we consider a monomial over the standard simplex ∆n and obtain error bounds that depend on not just the degree of the monomial but also the exponent of each variable. These bounds are stronger than the bounds C<sup>1</sup> d<sup>andC2</sup> d<sup>.</sup> 

Theorem 1.2. 



All of the above bounds are tight for a symmetric monomial. 

#### 1.1.2 Multilinear monomial 

Consider the multilinear monomial m(x) =<sup>�n</sup> j=1<sup>xj.</sup> 

Theorem 1.3. Denote 



For m(x) over [1, r]<sup>n</sup> , 



All bounds are attained only on rel. int { `1` , r `1` }. 

> 1To avoid tediousness and with a slight abuse of notation, for each monomial we write (x, wα) ∈ conv GS(f ) with the understanding that those xj that appear in the monomial are included. 

5

<!-- page 6 -->

We conjecture that Dr,n ≤ Er,n for all r, n and provide a strong empirical evidence in support of this claim. We prove this conjecture to be asymptotically true by showing that limn→∞ Dr,n/Er,n ≤ 1/e. 

For S = [−1, 1]<sup>n</sup> , we characterize the convex hull in Theorem 4.1 and show that it has the following errors. 

Theorem 1.4. For m(x) over [−1, 1]<sup>n</sup> , 



The exact description of the reflected points will be provided when we prove this theorem. Taking n →∞, this error approaches 1 + 1/e<sup>2</sup> from below. 

#### 1.1.3 Outline 

Our analysis begins with some preliminaries on the error measure. We observe that the error scales with the box and present a lower bound on the error, which we remark is also the proposed upper bound for the two cases S = [0, 1]<sup>n</sup> and S = [1, r]<sup>n</sup> . We also formally note the intuition that the convex hull error can be computed as the maximum of the two envelope errors, due to which our error analysis in the remainder of the paper involves analyzing the concave envelope and the convex envelope separately. §3.1 and §3.2 analyze these errors for a general monomial x<sup>α</sup> over S ⊆ [0, 1]<sup>n</sup> . The main error bounds presented in §1.1.1 are proved in §3.3 and we compare them to those from literature in §3.4. The multilinear monomial over [1, r]<sup>n</sup> and [−1, 1]<sup>n</sup> is analyzed in §4.1 and §4.2. 

## 2 Preliminaries on µ (·) 

The error defined in (1) is obviously monotone with respect to set inclusion: µ (X1) ≤ µ (X2) for any X1 ⊆ X2. This enables us to upper bound the convex hull error by using µ �conv GS(f )� ≤ µ (X) for any convex relaxation X of GS(f ), and also implies that the convex hull error over a smaller variable domain is upper bounded by the convex hull error over a larger domain. Another property we observe is that computing the convex hull error is equivalent to computing the error due to the convex envelope vexS[f ] and that due to the concave envelope cavS[f ]. This intuitively seems correct given the well-known fact that conv GS(f ) = {(x, w) ∈ S × R | vexS[f ](x) ≤ w ≤ cavS[f ](x)}, and the fact that the monomial convexification and envelope errors are 



Observation 2.1. Let X := {(x, w) ∈ S × R | f1(x) ≤ w ≤ f2(x)}, where f1 and f2 are, respectively, convex and concave continuous functions with f1(x) ≤ x<sup>α</sup> ≤ f2(x) for all x ∈ S. Then 



and equality holds if f1 = vexS[f ] and f2 = cavS[f ]. 

6

<!-- page 7 -->

The proof is straightforward and is left to the reader. Based on this observation, our error analysis in the rest of the paper involves analyzing the concave envelope and the convex envelope separately. 

A third and final property we note is that the error scales with the box. For c ∈ R<sup>n</sup> =0<sup>,</sup> 

[cl, cu] := {x ∈ R<sup>n</sup> | cjlj ≤ xj ≤ cjuj ∀j s.t. cj > 0, cjlj ≥ xj ≥ cjuj ∀j s.t. cj < 0} 

is the coordinate-wise scaled version of [l, u]. The bijective linear map D(x) := (c1x1, . . . , cnxn) gives us the relation [cl, cu] = D([l, u]). Denote c<sup>α</sup> :=<sup>�n</sup> j=1<sup>cα</sup> j<sup>j.</sup> 

Observation 2.2. For any c ∈ R<sup>n</sup> =0<sup>,wehaveµ</sup> �conv G[cl,cu](f )� = |c<sup>α</sup> | µ �conv G[l,u](f )�, with (x, w) being optimal to µ �conv G[l,u](f )� if and only if (D(x), c<sup>α</sup> w) is optimal to µ �conv G[cl,cu](f )�. 

Observation 2.2 allows us to focus on boxes with specific bounds lj and uj, and to then extend to slightly more general boxes via scalings. In particular, error results for 

- [0, 1]<sup>n</sup> scale to any box having a vertex at 0, 

- [1, r]<sup>n</sup> scale to any box for which the ratio between lower and upper bounds is the same positive scalar in each coordinate, and 

- [−1, 1]<sup>n</sup> scale to any box that is symmetric with respect to 0. 

Finally, we observe a lower bound on µ �G (cavS[f ])�, and hence on µ �conv GS(f )�, when S contains two points on the ray {t `1` | t ≥ 0}, which happens for example when S = [t1, t2]<sup>n</sup> for some t1 < t2 with t2 > 0. Lemma 2.1. Suppose S ∩{t `1` | t ≥ 0}̸ = ∅ and let t1, t2 ≥ 0 be the minimum and maximum values such that t1 `1` , t2 `1` ∈ S. Let f<sup>˜</sup> be a concave overestimator of x<sup>α</sup> on S and let X be a convex relaxation of GS(f ). Then, µ GS( f<sup>˜</sup> ) ≥ φ(ξ<sup>′</sup> ) and µ (X) ≥ φ(ξ<sup>′</sup> ), where φ : ξ ∈ [0, 1] �→ � � t<sup>d</sup> 1<sup>+ (td</sup> 2<sup>−td</sup> 1<sup>)ξ −(t1 + (t2 −t1)ξ)dand</sup> 



Proof. The assumption t1 `1` , t2 `1` ∈ S implies (t1 `1` , t<sup>d</sup> 1<sup>), (t2</sup><sup>`1`, td</sup> 2<sup>) ∈GS(f ).Convexity of Xand GS(f ) ⊂</sup> X lead to (((1 − ξ)t1 + ξt2) `1` , (1 − ξ)t<sup>d</sup> 1<sup>+ ξtd</sup> 2<sup>) ∈Xforallξ∈[0, 1].Therefore</sup> 



where the equality is due to t1, t2 ≥ 0 and convexity of the function t �→ t<sup>d</sup> on R+. Since φ(0) = φ(1) = 0, by Rolle’s theorem, there exists a stationary point in [0, 1] and this point is exactly ξ<sup>′</sup> stated above. Since φ is concave, ξ<sup>′</sup> must be a maxima. For a concave overestimator f<sup>˜</sup> , we have 



7

<!-- page 8 -->

Remark 1. For lower bounding µ (X), the above proof really only requires (t1 `1` , t<sup>d</sup> 1<sup>), (t2</sup><sup>`1`, td</sup> 2<sup>)∈X.</sup> The stronger assumption t1 `1` , t2 `1` ∈ S is made for convenience. 

Remark 2. The above method of lower bounding the error can also be utilized by considering arbitrary l, u ∈ S with 0 ≤ l ≤ u. This generalization is made possible by the observation that the function ξ �→<sup>�n</sup> j=1<sup>(lj +(uj −lj)ξ)αjis convexoverR</sup> +<sup>.Since the derivationgets extremelytedious</sup> and does not yield new insight, we omit the general case here. 

Substituting t1 = 0, t2 = 1 in Lemma 2.1 yields the critical point to be ξ<sup>′</sup> = (1/d)<sup>1/(d−1)</sup> so that φ(ξ<sup>′</sup> ) = ξ<sup>′</sup> − ξ<sup>′d</sup> = ξ<sup>′</sup> (1 − ξ<sup>′d−1</sup> ) = (1/d) d−1 1 (1 − 1/d) = C<sup>1</sup> d<sup>,wheretheconstantC1</sup> d<sup>was</sup> introduced in equation (2). Thus the significance of the lower bound from this lemma is that we prove in Theorem 1.1 that it is indeed equal to the maximum error of the convex hull when {0, `1` } ⊂ S ⊆ [0, 1]<sup>n</sup> . For a multilinear monomial over S = [1, r]<sup>n</sup> for some r > 1, or equivalently S = [<sup>1</sup> r<sup>, 1]nusingthescalingfromObservation2.2,theconstantEr,ndefinedinthestatementof</sup> Theorem 1.3 is exactly the lower bound obtained from Lemma 2.1 by substituting t1 = 1, t2 = r and we prove that this is the maximum concave envelope error and conjecture, with strong empirical evidence in support, that it is also the maximum convex hull error. 

## 3 Monomial over [0, 1]<sup>n</sup> 

This section considers a general multivariate monomial x<sup>α</sup> , for some α ∈ Z<sup>n</sup> ≥1<sup>,overanonempty</sup> compact convex set S ⊆ [0, 1]<sup>n</sup> . It follows that GS(f ) ⊆ [0, 1]<sup>n+1</sup> . Our main error bounds on µ �conv GS(f )� depend only on the degree d :=<sup>�n</sup> j=1<sup>αjofthemonomialandthereforearein-</sup> dependent of how the monomial behaves on its domain S. However, en route to deriving these formulas, we establish tighter bounds that depend on the minimum and maximum value of x<sup>α</sup> over S and thus are expensive to compute in general. The error formulas for the multilinear case will follow after substituting α = `1` . Motivated by Observation 2.1, we bound the convex hull error by bounding the envelope errors separately. 

Before we begin, we recall that the envelopes of m(x) were shown by Crama [Cra93] to be 



Remark 3. The envelopes of m(x) over a box [l, u] having one of its vertices at the origin, i.e., ljuj = 0 for all j, can be obtained by scaling the variables in (4a) as xj ← ujxj for j ∈ J1 := {j | lj = 0}, xj ← ljxj for j ∈ J2 := {j | uj = 0}, and wj ← w<sup>�</sup> j∈J1<sup>uj</sup> �j∈J2<sup>lj.</sup> 

The concave envelope in (4a) is also the concave envelope of x<sup>α</sup> over [0, 1]<sup>n</sup> for every α ≥ `1` , i.e. 



This is because f (x) = m(x) for x ∈{0, 1}<sup>n</sup> and a monomial x<sup>α</sup> with α ≥ `1` is known to be concaveextendable from the vertices of [0, 1]<sup>n</sup> (meaning that cav[0,1]n[f ] can be obtained by looking at the values of f (x) solely at {0, 1}<sup>n</sup> ); see [TS02]. One can also establish this fact independently without using concave-extendability of f (x). 

For notational convenience throughout this section, we denote 



That is, E0 is the union of all the coordinate plane facets of [0, 1]<sup>n</sup> and Ej is the j<sup>th</sup> edge of [0, 1]<sup>n</sup> that is incident to the vertex `1` . 

8

<!-- page 9 -->

### 3.1 Concave overestimator error 

Throughout, we consider the piecewise linear concave function f<sup>conc</sup> (x) := minj=1...n xj, which we noted in (4b) to be the concave envelope of f (x) over [0, 1]<sup>n</sup> . First, we treat the general case where S is any subset of [0, 1]<sup>n</sup> , and later we consider the case of S being a standard simplex. 

#### 3.1.1 General case 

For arbitrary S ⊆ [0, 1]<sup>n</sup> , we have cavS[f ](·) ≤ f<sup>conc</sup> (·) due to α ≥ `1` and x ∈ [0, 1]<sup>n</sup> implying 0 ≤ x<sup>α</sup> ≤ x<sup>α</sup> j<sup>j</sup> ≤ xj for all j. We observe that this overestimator is exact only on E0 or on edges Ei’s along which the monomial is linear. 

Proposition 3.1. f<sup>conc</sup> (x) = x<sup>α</sup> if and only if x = `1` or x ∈ E0 or x ∈ Ei for some i with αi = 1. Proof. For S ⊆ [0, 1]<sup>n</sup> and α ≥ `1` , f<sup>conc</sup> (x) ≥ x<sup>α</sup> follows from the facts and x<sup>α</sup> i<sup>ixα</sup> j<sup>j</sup> ≤ x<sup>α</sup> i<sup>i</sup> ∀i̸ = j. The equalities f<sup>conc</sup> ( `1` ) = `1`<sup>α</sup> = 1 and f<sup>conc</sup> (x) = x<sup>α</sup> = 0, for all x ∈ E0, are obvious. For any x ∈ rel. int Ei, xi ∈ (0, 1) and xj = 1 ∀j̸ = i give us f<sup>conc</sup> (x) = xi and f (x) = x<sup>α</sup> i<sup>i.Thusitis</sup> obvious that for x ∈ rel. int Ei, f<sup>conc</sup> (x) = f (x) if and only if αi = 1. Now let x be any point in S that does not belong to a coordinate plane nor to any edge Ei. Then there exist distinct indices i, j with xi, xj ∈ (0, 1) and xi ≤ xj ≤ xk ∀k̸ = i, j. Therefore 0 < x<sup>α</sup> ≤ x<sup>α</sup> i<sup>ixα</sup> j<sup>j</sup> < xi = f<sup>conc</sup> (x). 

Since cavS[f ](·) ≤ f<sup>conc</sup> (·), the error due to f<sup>conc</sup> , which is the maximum value of the difference f<sup>conc</sup> (x) − x<sup>α</sup> over S, provides an upper bound on the error from cavS[f ]. Proposition 3.1 tells us that this maximum difference occurs either in the interior of [0, 1]<sup>n</sup> or in the relative interior of some face of [0, 1]<sup>n</sup> passing through `1` . In the following result, we give a tight upper bound on f<sup>conc</sup> (x) − x<sup>α</sup> that is attained at a specific point on the diagonal between 0 and `1` . This is our main error bound for cavS[f ]. 

d Theorem 3.1. µ �GS(f<sup>conc</sup> )� ≤ ξ<sup>′1/d</sup> − ξ<sup>′</sup> , where ξ<sup>′</sup> = min{max{fS<sup>min</sup> , d 1−d }, fS<sup>max</sup> }. This bound can be attained only at the point ξ<sup>′1/d</sup> `1` ∈ rel. int {0, `1` } and hence is tight if and only if ξ<sup>′1/d</sup> `1` ∈ S. Proof. Since x ∈ [0, 1]<sup>n</sup> and α ≥ `1` , we have (mini xi)<sup>d</sup> ≤ x<sup>α</sup> ≤ mini xi. This implies f<sup>conc</sup> (x) ≤ 1 (x<sup>α</sup> ) d for x ∈ [0, 1]<sup>n</sup> , which leads to 



Since f (x) is a continuous function with minimum and maximum values fS<sup>min</sup> and fS<sup>max</sup> on the closed convex set S, the intermediate value theorem implies that 



We have 0 ≤ fS<sup>min</sup> ≤ fS<sup>max</sup> ≤ 1 due to S ⊆ [0, 1]<sup>n</sup> . Elementary calculus tells us that the function d ξ<sup>1/d</sup> − ξ is concave on [0, 1] with a unique stationary point at ξ0 = d 1−d and is increasing on [0, ξ0) and decreasing on (ξ0, 1]. Hence the maximum value of this function on [fS<sup>min</sup> , fS<sup>max</sup> ] is ξ<sup>′1/d</sup> − ξ<sup>′</sup> , d where ξ<sup>′</sup> = min{max{fS<sup>min</sup> , d 1−d }, fS<sup>max</sup> }. Combining this with (5) gives us the desired upper bound. Now we claim that this bound can be tight only on rel. int {0, `1` }. Suppose this is not true and there exists a y ∈ S \ rel. int {0, `1` } such that f<sup>conc</sup> (y) − y<sup>α</sup> = ξ<sup>′1/d</sup> − ξ<sup>′</sup> . The fact that ξ<sup>′</sup> > 0 and d ≥ 2 makes it obvious that y̸ = 0, `1` . Thus y ∈/ conv{0, `1` }. Since f<sup>conc</sup> (y) ≤ (y<sup>α</sup> )<sup>1/d</sup> and ξ<sup>′1/d</sup> − ξ<sup>′</sup> is the maximum value of the right hand side in (5), we have 



9

<!-- page 10 -->

implying that equality holds throughout. Hence f<sup>conc</sup> (y) = (y<sup>α</sup> )<sup>1/d</sup> . However this is a contradiction to y ∈ S \ conv{0, `1` } because observe that for any x ≥ 0, f<sup>conc</sup> (x) = (x<sup>α</sup> )<sup>1/d</sup> if and only if x1 = x2 = · · · = xn, which is equivalent to x ∈ conv{0, `1` }. Therefore S ∩ rel. int {0, `1` }̸ = ∅ is necessary for the proposed upper bound to be tight. 

Suppose that S ∩ conv{0, `1` } = conv{ξ1 `1` , ξ2 `1` } for some 0 ≤ ξ1 ≤ ξ2 ≤ 1. On rel. int {0, `1` }, the function f<sup>conc</sup> (x) − x<sup>α</sup> transforms to the univariate concave function ξ − ξ<sup>d</sup> for ξ ∈ (0, 1), which has a unique stationary point at ξ<sup>˜</sup> = d<sup>1/(1−d)</sup> , giving us ξ<sup>˜</sup> − ξ<sup>˜d</sup> = d<sup>1/(1−d)</sup> − d<sup>d/(1−d)</sup> = ξ<sup>′1/d</sup> − ξ<sup>′</sup> , if d ξ<sup>′</sup> = d 1−d . The function ξ − ξ<sup>d</sup> is increasing on (0, ˜ξ) and decreasing on (˜ξ, 1). By construction of fS<sup>min</sup> and fS<sup>max</sup> , it follows that 0 ≤ fS<sup>min</sup> ≤ ξ1<sup>d≤ξ</sup> 2<sup>d≤f</sup> S<sup>max</sup> ≤ 1. Therefore f<sup>conc</sup> (x) − x<sup>α</sup> = ξ<sup>′1/d</sup> − ξ<sup>′</sup> for some x ∈ S if and only if x = ξ<sup>′1/d</sup> `1` and ξ1 ≤ ξ<sup>′1/d</sup> ≤ ξ2. 

The upper bound presented in Theorem 3.1 depends on the minimum and maximum values of the monomial over S, which can be hard to compute for arbitrary S, and not just on the degree of the monomial. However, an immediate consequence is that the constant C<sup>1</sup> d<sup>,definedas</sup> d C<sup>1</sup> d<sup>:= (d −1) d</sup> 1−d in equation (2), is a degree-dependent bound on the error from f<sup>conc</sup> (x). Corollary 3.1. µ �GS(f<sup>conc</sup> )� ≤ C<sup>1</sup> d<sup>,andthisboundistightifd1/(1−d)</sup><sup>`1`∈Sandonlyiff</sup> S<sup>min</sup> ≤ d<sup>d/(1−d)</sup> ≤ fS<sup>max</sup> . 

Proof. The function ξ<sup>1/d</sup> − ξ attains its maxima over [0, 1] uniquely at ξ0 = d<sup>d/(1−d)</sup> . The definition of ξ<sup>′</sup> then gives us 



and subsequently, Theorem 3.1 leads to C<sup>1</sup> d<sup>being an upper bound on fconc(x)−xα.The uniqueness</sup> of the maxima of ξ<sup>1/d</sup> − ξ also implies that for C<sup>1</sup> d<sup>tobeatightbound,wemusthaveξ′= dd/(1−d),</sup> which is equivalent to fS<sup>min</sup> ≤ d<sup>d/(1−d)</sup> ≤ fS<sup>max</sup> . 

Notice that the necessity of fS<sup>min</sup> ≤ d<sup>d/(1−d)</sup> ≤ fS<sup>max</sup> in the above corollary is not immediate from the statement of Theorem 3.1. This can be explained as follows. Denote S ∩ conv{0, `1` } = conv{ξ1 `1` , ξ2 `1` } for some 0 ≤ ξ1 ≤ ξ2 ≤ 1. Since we showed that C<sup>1</sup> d<sup>isanupperboundon</sup> ξ<sup>′1/d</sup> − ξ<sup>′</sup> , Theorem 3.1 implies that if C<sup>1</sup> d<sup>isatightboundthenξ1≤ξ′1/d≤ξ2.Byconstruction,</sup> ξ<sup>′</sup> ∈{fS<sup>min</sup> , fS<sup>max</sup> , d<sup>d/(1−d)</sup> } and (fS<sup>min</sup> )<sup>1/d</sup> ≤ ξ1 ≤ ξ2 ≤ (fS<sup>max</sup> )<sup>1/d</sup> . So, by Theorem 3.1, it is possible to have d<sup>1/(1−d)</sup> < (fS<sup>min</sup> )<sup>1/d</sup> or d<sup>1/(1−d)</sup> > (fS<sup>max</sup> )<sup>1/d</sup> , if C<sup>1</sup> d<sup>istight.However,Corollary3.1rulesout</sup> this possibility. Furthermore, the condition fS<sup>min</sup> ≤ d<sup>d/(1−d)</sup> ≤ fS<sup>max</sup> is not sufficient to guarantee tightness of C<sup>1</sup> d<sup>.</sup> The reason being that this condition does not enforce non-emptiness of S ∩ rel. int {0, `1` }, which we know to be necessary from Theorem 3.1. If the minimum and maximum values of x<sup>α</sup> over S are low-enough and high-enough, respectively, as per Corollary 3.1, then we have a precise characterization of when C<sup>1</sup> d<sup>isatightboundon</sup> f<sup>conc</sup> (x) − x<sup>α</sup> . 

Corollary 3.2. For any S ⊆ [0, 1]<sup>n</sup> with fS<sup>min</sup> ≤ d<sup>d/(1−d)</sup> ≤ fS<sup>max</sup> , the upper bound C<sup>1</sup> d<sup>onfconc(x)−</sup> x<sup>α</sup> is tight if and only if d<sup>1/(1−d)</sup> `1` ∈ S. In particular, µ �G(cav[0,1]n[f ])� = C<sup>1</sup> d<sup>.</sup> 

Proof. The assumptions of fS<sup>min</sup> and fS<sup>max</sup> imply ξ<sup>′</sup> = d<sup>d/(1−d)</sup> in Theorem 3.1, thereby leading to the first claim. Since f[0<sup>min</sup> ,1]<sup>n=0,f</sup> [0<sup>max</sup> ,1]<sup>n=1,andd1/(1−d)</sup><sup>`1`∈rel. int{0,</sup><sup>`1`},thesecondclaimfollows</sup> from the first part and f<sup>conc</sup> = cav[0,1]n[f ] from (4b). 

10

<!-- page 11 -->

For the simplex ∆<sup>`1`</sup> n<sup>:= conv{</sup><sup>`1`,</sup><sup>`1`−e1, . . . ,</sup><sup>`1`−en},clearly,f</sup> S<sup>min</sup> = 0, fS<sup>max</sup> = 1 for any S ⊇ ∆<sup>`1`</sup> n<sup>.</sup> This simplex can be described as ∆<sup>`1`</sup> n<sup>= {x | �n</sup> j=1<sup>xj≥n−1,x ≤</sup><sup>`1`}.When d = n, i.e., multilinear</sup> monomial, it is easy to verify graphically that n<sup>1/(1−n)</sup> < 1 − 1/n so that the point n<sup>1/(1−n)</sup> `1` does not belong to ∆<sup>`1`</sup> n<sup>.However,thefunctiond1/(1−d)beingmonotoneind,forlargeenoughvaluesof</sup> d, we have d<sup>1/(1−d)</sup> ≥ 1 − 1/n, as can be verified numerically, and consequently, d<sup>1/(1−d)</sup> `1` ∈ ∆n<sup>`1`.</sup> Hence, the bound C<sup>1</sup> d<sup>fromCorollary3.2istightforarbitraryS⊇∆</sup> n<sup>`1`whenthemonomialdegree</sup> is large. 

#### 3.1.2 Standard simplex 

For monomials considered over the standard n-simplex ∆n, we obtain a bound in Proposition 3.2 that is tight only for symmetric monomials. The proof of this result uses the following lemma which will be useful also in proving Theorem 1.1 later in §3.3. 

Lemma 3.1. d<sup>(d−1)2</sup> > d<sup>d(d−2)</sup> ≥ (d − 1)<sup>(d−1)2</sup> for all d ≥ 2, and d<sup>d(d−2)</sup> = (d − 1)<sup>(d−1)2</sup> if and only if d = 2. 

Proof. Obviously d<sup>(d−1)2</sup> = d<sup>d2−2d+1</sup> > d<sup>d(d−2)</sup> . Since d/(d − 1) = 1+1/(d − 1), binomial expansion gives us 



This is equivalent to d<sup>d(d−2)</sup> ≥ (d − 1)<sup>(d−1)2</sup> . Clearly, equality holds for d = 2. For d ≥ 3, binomial expansion gives us 



thereby leading to d<sup>d(d−2)</sup> > (d − 1)<sup>(d−1)2</sup> . 

Proposition 3.2. 



and this bound is tight if and only if α1 = · · · = αn. 

Proof. f∆<sup>min</sup> n = 0 because 0 ∈ ∆n. The maximum value of x<sup>α</sup> over ∆n is obviously attained in the relative interior of the face defined by the plane<sup>�n</sup> j=1<sup>xj=1.SolvingtheKKTsystemfor</sup> f∆<sup>max</sup> n = maxx {x<sup>α</sup> |<sup>�n</sup> j=1<sup>xj=1}givesusf</sup> ∆<sup>max</sup> n =<sup>α</sup> d<sup>αd .Forfixedintegers2≤n≤d,itiseasyto</sup> argue that 



using the convexity of t �→ t log t and the integrality of the polytope {α ∈ R<sup>n</sup> ≥1<sup>|�</sup> j<sup>αj=d}.</sup> Therefore for fixed d, the maximum value of α<sup>α</sup> is achieved with n = 2 and is equal to (d − 1)<sup>d−1</sup> . Thus, f∆<sup>max</sup> n = α<sup>α</sup> /d<sup>d</sup> ≤ (d − 1)<sup>d−1</sup> /d<sup>d</sup> . By Lemma 3.1, we have d<sup>d(d−2)/(d−1)</sup> ≥ (d − 1)<sup>d−1</sup> and so 



This implies that ξ<sup>′</sup> = f∆<sup>max</sup> n in Theorem 3.1, thereby giving us the proposed upper bound on f<sup>conc</sup> (x) − x<sup>α</sup> . Theorem 3.1 also tells us that this bound is tight if and only if<sup>(αα</sup> d<sup>)1/d</sup> `1` ∈ ∆n, which is equivalent to showing α<sup>α</sup> ≤ (d/n)<sup>d</sup> . Observe the following. 

11

<!-- page 12 -->

Claim 3.1. α<sup>α</sup> ≥ (d/n)<sup>d</sup> for α ≥ `1` , with equality holding if and only if α1 = · · · = αn. 

Proof of Claim. This inequality is obtained by applying Jensen’s inequality to the convex function t ∈ (0, ∞) �→ t log t with the n points being ti = αi ∀i and the convex combination weights being all equal to 1/n. The equality condition is due to t log t being strictly convex. ⋄ 

Therefore our bound is tight if and only if the monomial is symmetric. 

### 3.2 Convex underestimator error 

We address the case of a simplex first because it is easy. 

Proposition 3.3. Suppose that S is a 0\1 polytope with `1` ∈/ S. Then vexS[f ](·) = 0. In particular, vex∆n[f ](·) = 0, and the error due to this envelope is equal to α<sup>α</sup> /d<sup>d</sup> . 

Proof. Observe the following fact which is an immediate consequence of applying Jensen’s inequality to the definition of convex envelope: for a continuous function φ : X �→ [φ0, ∞) for some finite φ0 and bounded polyhedral domain X, if φ(v) = φ0 for every vertex v of X, then vexX [φ](·) = φ0. Since f (x) ≥ 0 for x ≥ 0 and f (x) = 0 for x ∈{0, 1}<sup>n</sup> \ { `1` }, it follows from the assumption on S that vexS[f ](·) = 0. The standard n-simplex ∆n satisfies the assumption on S and so the convex envelope over it is the zero function, thereby making the error equal to f∆<sup>max</sup> n<sup>.This value was argued</sup> in the proof of Proposition 3.2 to be equal to α<sup>α</sup> /d<sup>d</sup> . 

Hereafter, we let S be an arbitrary subset of [0, 1]<sup>n</sup> , with a special interest in S = [0, 1]<sup>n</sup> , or more generally S ⊇ ∆<sup>`1`</sup> n<sup>(λ),where</sup> 



is a n-simplex cornered at `1` . For convenience, we write ∆<sup>`1`</sup> n<sup>(</sup><sup>`1`)simplyas∆</sup> n<sup>`1`.Themotivationfor</sup> studying the case S ⊇ ∆<sup>`1`</sup> n<sup>(λ)isclearfromProposition3.3whichhighlightsthesignificanceofthe</sup> vertex `1` belonging to S. Also note that the polytope ∆<sup>0</sup> n<sup>,thecomplementof∆</sup> n<sup>`1`definedas</sup> 



is a 0\1 polytope not containing `1` . Note that ∆<sup>0</sup> n<sup>isnotthesimplexcorneredat0,whichwas</sup> defined in §1 to be ∆n. If ∆<sup>0</sup> n<sup>⊆S⊆[0, 1]n,vexS[f ](x)=0forallx∈∆</sup> n<sup>0,andthereforeone</sup> would be interested in finding strong convex underestimators of x<sup>α</sup> over S \ ∆n<sup>0.Wewillderivea</sup> piecewise linear convex underestimator later in Proposition 3.5. 

We begin by establishing an error bound in Theorem 3.2. This bound does not have an explicit expression or formula, rather it is stated as the infimum of a certain function. However, it serves as a stepping stone towards deriving explicit error bounds in §3.2.2 that depend only on the degree of the polynomial, and hence towards proving our main result in §3.3. 

12

<!-- page 13 -->

#### 3.2.1 Implicit bound 

Unlike §3.1 where we calculate the error from a specific concave overestimator, here we consider a general convex underestimator defined as the pointwise supremum of a family of affine functions, 



for some nonempty (possibly countably infinite) set B ⊆ `1` + R<sup>n</sup> +<sup>,where</sup> 

n 



for each β ∈B to ensure that the linear function σ(β)+<sup>�n</sup> j=1<sup>βj(xj −1) underestimates and touches</sup> the graph of x<sup>α</sup> . For finite B, fB<sup>cvx</sup> is a piecewise linear convex underestimator, otherwise fB<sup>cvx</sup> could represent the convex envelope of x<sup>α</sup> over S. The assumption of nonnegativity on β is due to the fact that the gradient of x<sup>α</sup> at any point in R<sup>n</sup> +<sup>isanonnegativevector.Forconvenience,weallow</sup> only positive β and scale it greater than equal to 1 by assuming B ⊆ `1` + R<sup>n</sup> +<sup>.Themultilinear</sup> monomial with S = [0, 1]<sup>n</sup> would have fB<sup>cvx</sup> (x) = max{0, 1+<sup>�n</sup> j=1<sup>(xj −1)}(cf.(4a))withB= {</sup><sup>`1`}</sup> and σ( `1` ) = 1. 

Denote |β| :=<sup>�n</sup> j=1<sup>βj.Thisgivesus</sup> 



Towards proving our main error bound in terms of only the degree of the monomial, we first obtain in Theorem 3.2 a error bound that depends on σ(β)’s. We make some remarks on σ(β) here. An explicit formula for σ(β) for arbitrary S seems hard and the function is expected to be nonconvex (σ(β) is a translate of the negative of the Fenchel conjugate of x<sup>α</sup> ). However, it is possible to find bounds on it, which we state next. 

Proposition 3.4. We have the following for σ(β) when S ⊆ [0, 1]<sup>n</sup> : 

1. 0 ≤ σ(β) < |β|. 

2. If S = [0, 1]<sup>n</sup> , then 0 ≤ σ(β) ≤ 1. 

Let (·) be the permutation that sorts β as β(1) ≥ β(2) ≥· · · ≥ β(n). 



The proof is moved to Appendix A. The case S = ∆n is not covered in the above proposition since the error over ∆n was already dealt with in Proposition 3.3 and hence we would have no use of the bounds on σ(β) in this case. 

To establish an upper bound on x<sup>α</sup> − fB<sup>cvx</sup> (x), we define the following constants for every linear underestimator σ(β) +<sup>�</sup> j<sup>βj(xj−1):</sup> 



It is clear that r(β, κ) < |β| and so 0 < r(β, κ)/|β| < 1. Since 0 ≤ σ(β) < |β| by Proposition 3.4, we have 0 < C(β, κ) ≤ 1. For any β ∈B, r(β, ·) is a nonincreasing function and so C(β, ·) is also a nonincreasing function: 



We do not know how C(·, κ) behaves. The significance of the scalar C(β, κ) is as follows. 

13

<!-- page 14 -->

r(β,κ) Lemma 3.2. Define ϕβ,κ : t �→|β| − σ(β) + t −|β| t |β| . For κ, β with κ ≯ β, 



Proof. Since r(β, κ)/|β| ∈ (0, 1), ϕβ,κ is convex over [0, ∞). It is decreasing only over [0, t0], where t0 := r(β, κ)<sup>|β|/(|β|−r(β,κ))</sup> is the unique stationary point of ϕβ,κ. Note that ϕβ,κ(0) = |β| − σ(β) > 0 and observe that C(β, κ), which lies in (0, 1], is the unique fixed point of ϕβ,κ on R. Hence min{t, ϕβ,κ(t)} = t if and only if t ∈ [0, C(β)]. The assumption κ ≯ β is equivalent to r(β, κ) ≥ 1. Therefore |β| /r(β, κ) ≤|β|. We claim that 



The first inequality is obvious whereas the second is due to the monotonicity of the function σ �→ (1 − |β<sup>σ</sup> |<sup>)|β|+ σ−1on[0,|β|].Thuswehavearguedthatϕβ,κ(1)≤ϕβ,κ(C(β, κ)).Nowthe</sup> monotone behavior of ϕβ,κ on [t0, ∞) means that t0 > C(β, κ) because otherwise we would have the contradiction ϕβ,κ(1) > ϕβ,κ(C(β, κ)). This implies that the maximum value of min{t, ϕβ,κ(t)} on the [0, 1] interval occurs at t = C(β, κ) and, since this is a fixed point, it is equal to C(β, κ). 

Since we need κ ≯ β in the above lemma and forthcoming results, define 



The assumption B ⊆ `1` + R<sup>n</sup> +<sup>makesitobviousthat</sup><sup>`1`∈K(B).Thestructureofϕβ,κdiscussedin</sup> the proof of Lemma 3.2 implies the following claim. 

Lemma 3.3. For every κ ∈ K(B), 



We are now ready to state our upper bound on error from the convex underestimator fB<sup>cvx</sup> . Theorem 3.2. 



where κ<sup>∗</sup> is a maximal element of K(B) under the partial order ≤. In particular, if there exists some j such that αj ≤ βj for all β ∈B, then 



and this bound is tight only if β<sup>∗</sup> = α and is attained only at the point C(α, α)<sup>1/d</sup> `1` ∈ rel. int {0, `1` }. 

Proof. Choose some κ ∈ K(B). For every x ∈ [0, 1]<sup>n</sup> and j, βj/κj ≤ r(β, κ) gives us xj<sup>βj/κj</sup> ≥ x<sup>r</sup> j<sup>(β,κ)</sup> ≥ 0 and κj ≤ αj gives us x<sup>κ</sup> j<sup>j</sup> ≥ x<sup>α</sup> j<sup>j</sup> ≥ 0. Thus 



14

<!-- page 15 -->

The generalized arithmetic-geometric means inequality tells us that<sup>�n</sup> j=1<sup>βjxj≥|β| (xβ)1/|β|, which</sup> combined with (11a) leads to<sup>�n</sup> j=1<sup>βjxj≥|β| (xα)r(β,κ)/|β|.Therefore</sup> 



which leads to 



Since f (x) = x<sup>α</sup> is a continuous function with minimum and maximum values fS<sup>min</sup> , fS<sup>max</sup> ∈ [0, 1] on S, the intermediate value theorem implies that (11b) transforms to 



r(β,κ) where ϕβ,κ(t) = |β| − σ(β) + t −|β| t |β| as in Lemma 3.2. Lemma 3.3 leads to maxx∈S x<sup>α</sup> − fB<sup>cvx</sup> (x) ≤ infβ C(β, κ). Since κ was arbitrarily chosen in K(B) and we know from (9) that C(β, ·) is a nonincreasing function for every β, we may set κ equal to a maximal κ<sup>∗</sup> to obtain maxx∈S x<sup>α</sup> − fB<sup>cvx</sup> (x) ≤ infβ∈B C(β, κ<sup>∗</sup> ). If αj ≤ minβ∈B βj for some j, then α is the unique maximal element in K(B) and setting κ<sup>∗</sup> = α yields the upper bound inf β∈B C(β, α). The bound C(β<sup>∗</sup> , α) is tight if and only if there is equality throughout in (11a) with κ = α, β = β<sup>∗</sup> , and in the means inequality<sup>�n</sup> i=1<sup>β</sup> i<sup>∗xi≥|β∗| (xβ∗)1/|β∗|.Equation(11a)isanequalityifand</sup> only if κ = α = β<sup>∗</sup> , implying that β<sup>∗</sup> = α is a necessary condition for tightness. The means inequality is an equality if and only if x1 = x2 = · · · = xn and hence the bound can be attained only at C(α, α)<sup>1/d</sup> `1` . 

Remark 4. We will show in Proposition 3.5 that σ(α) = 1, implying that C(α, α) = (1 − 1/d)<sup>d</sup> , which is exactly the constant C<sup>2</sup> d<sup>definedin(2),andthereforetheaboveboundisattainedonlyat</sup> (1 − 1/d) `1` . 

Any polyhedral relaxation of the epigraph of x<sup>α</sup> can be encoded by the set B in equation (7a). Hence Theorem 3.2 yields an upper bound on the error from any polyhedral relaxation that is chosen apriori. Since we do not know the behavior of C(·, κ), a analytic expression for the infimum in Theorem 3.2 does not seem possible in general. Even if B is finite, C(β, κ) requires the computation of σ(β), which we know to be hard in general. However, one may derive upper bounds on the error using the lower bounds on σ(β) from Proposition 3.4. Note though that this does not help for S = [0, 1]<sup>n</sup> because the lower bound of 0 on σ(β) gives a trivial upper bound of 1 on the error. 

We use the bound in Theorem 3.2 to derive a degree-dependent bound on the convex envelope error. To do so, let us view this upper bound from a different perspective. By construction of C(β, κ), in order to obtain a smaller error bound, we would intuitively want to pick B such that it contains only those β that make σ(β) to be as high as possible. For S = [0, 1]<sup>n</sup> , or more generally S containing `1` , we know the highest that σ(β) can be is 1. Hence we could do the following reverse construction — instead of choosing a set B and then computing σ(β) for each β ∈B as done before, 

15

<!-- page 16 -->

we could fix σ(β) = 1 and find the values of β ≥ `1` that enable 1 +<sup>�n</sup> j=1<sup>βj(xj−1)tobeavalid</sup> linear underestimator (cf. equation (7a)) to x<sup>α</sup> over S. This would alleviate the issue of having to compute σ(β) for C(β, κ) and could possibly lead to simpler and explicit error bounds that depend only on exponent α and degree d. We follow this path for the rest of this section. Note also that the convex envelope of the multilinear monomial<sup>�n</sup> j=1<sup>xjover[0, 1]nismax{0, 1 + �</sup> j<sup>(xj−1)},</sup> meaning that there is only one β, the vector `1` , with σ( `1` ) = 1. Thus our forthcoming derivation implies the error from the convex envelope of a multilinear monomial over [0, 1]<sup>n</sup> . 

#### 3.2.2 Explicit bounds 

Denote 



This linear function is exact at x = `1` : ℓβ( `1` ) = 1 = f ( `1` ). The convex underestimator on x<sup>α</sup> is 



B1 is a closed convex set<sup>2</sup> , due to linearity of ℓβ(x) in β for fixed x, and it represents all the linear functions that are exact at x = `1` and underestimate x<sup>α</sup> everywhere on S ⊆ [0, 1]<sup>n</sup> . Clearly, β ≤ β<sup>′</sup> implies ℓβ(x) ≥ ℓβ′(x) for all x ∈ [0, 1]<sup>n</sup> , and so β ∈B1 implies β<sup>′</sup> ∈B1. But then we could simply delete such a β<sup>′</sup> from B1 without affecting the supremum in gB<sup>cvx</sup> 1<sup>.Hence we define the nondominated</sup> subset of B1 to be the following: 



so that 



A strong error bound from gB<sup>cvx</sup> 1 would obviously depend on the elements in ND(B1) (cf. Theorem 3.2), making it important to obtain a (partial) characterization of B1 and ND(B1) based on the structure of S. We mention two cases where ND(B1) is easily seen to be equal to { `1` }, the most trivial value. 

Multilinear over [0, 1]<sup>n</sup> . Here α = `1` , S = [0, 1]<sup>n</sup> and equation (4a) tells us `1` ∈B1, and therefore ND(B1) = { `1` }. 

We will generalize this in Proposition 3.5 by showing that ND(B1) = {α} when S ⊇ ∆<sup>`1`</sup> n<sup>(λ).</sup> Subsets of ∆<sup>0</sup> n<sup>.HereαisarbitraryandS⊆∆0</sup> n<sup>= conv({0, 1}n\ {</sup><sup>`1`}).Weknowthatℓβisvalid</sup> to S if and only if σ(β) ≥ 1, where σ(β) = minx∈S x<sup>α</sup> −<sup>�</sup> j<sup>βj(xj−1).Clearlyℓβisvalidto</sup> S if it is valid to ∆<sup>0</sup> n<sup>.WearguedinProposition3.4thatσ(β) = β</sup> (n)<sup>for∆</sup> n<sup>0andsinceβ≥</sup><sup>`1`</sup> by assumption, it follows that ℓβ is valid to S for all β ≥ `1` . Therefore ND(B1) = { `1` }. 

> 2It does not seem that B1 will be a polyhedron even for S = [0, 1]n. Since general monomials are not vertexextendable over [0, 1]<sup>n</sup> , it is not clear whether the validity of ℓβ over the entire box can be certified by checking at only a finite number of points. 

16

<!-- page 17 -->

For an arbitrary integer exponent α and S ⊈ ∆n<sup>0,it isnot atallobvious what the setB1should</sup> be. Note that this includes the case of a monomial over S = [0, 1]<sup>n</sup> . As a generalization of the multilinear case, is it true that α ∈B1? The function ℓα(·) is Taylor’s first-order approximation of x<sup>α</sup> at the point x = `1` . Having α ∈B1 would mean that the gradient inequality at x = `1` holds true, which is not at all obvious since x<sup>α</sup> is a nonconvex function. We show in Proposition 3.5 that α ∈B1 is always true, regardless of S, and in fact construct a β ≤ α with β ∈B1, so that α ∈ND/ (B1) in general. This β depends on S and is constructed by taking projections of S onto each coordinate. We also present some conditions under which ND(B1) can be (partially) characterized. 

The following technical lemma will be useful. It is proved in Appendix A. 

Lemma 3.4. Let λ1 ∈ Z≥1, λ2 ≥ 1. Consider the univariate polynomial φ(σ) := (1 − σ)<sup>λ1</sup> + λ2σ − 1 which has a trivial root at 0. 

1. If λ2 ≥ λ1, φ(σ) > 0 for all σ ∈ (0, 1]. 

For λ2 < λ1, 



3. φ(σ) < 0 for all σ ∈ (0, σ<sup>∗</sup> ) and φ(σ) > 0 for all σ ∈ (σ<sup>∗</sup> , 1]. 

4. (1−σ)<sup>λ1</sup> > 1−λσ for all λ ∈ (λ2, ∞), σ ∈ [σ<sup>∗</sup> , 1], and (1−σ)<sup>λ1</sup> < 1−λσ for all λ ∈ [1, λ2), σ ∈ [0, σ<sup>∗</sup> ) 

Finally, there is a root in (1, ∞) if and only if λ1 is odd, and there is a root in (−∞, 0) if and only if λ2 > λ1. 

Remark 5. Finding an analytic expression for the root σ<sup>∗</sup> seems difficult, and an algebraic root may not even exist, as can be verified using computational algebra software for the polynomial φ(σ) = (1 − σ)<sup>6</sup> + 3σ − 1, whose roots are in bijection to that of σ<sup>6</sup> − 3σ + 2 under the mapping σ �→ 1 − σ. However, our forthcoming analysis circumvents this issue since it does not depend on the exact value of σ<sup>∗</sup> . 

We also need to introduce some notation. For every i, denote the projection of S onto the xi-subspace by 

and define 



This γ is exactly the γ from the statement of Theorem 1.1 in §1.1.1. Note that if S ∩ Ei̸ = ∅, S ∩ Ej̸ = ∅ for distinct i, j, then σ<sup>2</sup> = 0. 

Lemma 3.5. 1 ≤ γi < αi for every i with σi<sup>2> 0.Henceγ= αifandonlyifσ2= 0.</sup> Proof. γi ≥ 1 is obvious due to σi<sup>2∈(0, 1) and αi≥1.Since αi∈Z≥1, we have1−</sup> 1−<sup>χ</sup> χ<sup>αi= 1+χ+χ2+</sup> · · · + χ<sup>αi−1</sup> , making<sup>1−</sup> 1−<sup>χ</sup> χ<sup>αi</sup> an increasing function on [0, 1]. Hence, by complementing to σ = 1 − χ, 1−(1−σ)<sup>αi</sup> 1−(1−σ)<sup>αi</sup> σ is a decreasing function on [0, 1]. L’Hˆopital’s rule gives limσ→0 σ = αi. 

Proposition 3.5. We have the following: 

17

<!-- page 18 -->

1. γ, α ∈B1. 

Consider any β ≥ `1` and suppose I := {i | S ∩ rel. int Ei̸ = ∅, βi ≤ αi} is nonempty. For i ∈ I denote 1 − τi<sup>2= max{xi| x ∈S ∩Ei}.</sup> 

2. β ∈B1 only if αi(1 − τi<sup>2)αi−1≤βi≤αifori∈Iwithτ 2</sup> i<sup>>σ</sup> i<sup>2,andγi≤βi≤αifori∈I</sup> with τi<sup>2= σ</sup> i<sup>2.</sup> 

3. Suppose `1` ∈ S. Then β ∈B1 only if βi = αi for all i ∈ I. Finally, 

4. If S ⊇ ∆<sup>`1`</sup> n<sup>(λ) := conv(∪n</sup> i=1<sup>{</sup><sup>`1`−λiei})forsome0 < λ ≤</sup><sup>`1`,thenND(B1) = {α}.</sup> 

Proof. (1) Observe that showing ℓβ(x) ≤ x<sup>α</sup> for all x ∈ S is equivalent to showing ℓβ(x) ≤ x<sup>α</sup> for all x ∈ S such that x > 0, x̸ = `1` . Indeed, ℓβ(x) is exact at x = `1` and for any x ∈ E0, xi = 0 implies that ℓβ(x) = 1 − βi +<sup>�</sup> j̸=i<sup>βj(xj−1)whichisnonpositiveduetoβ≥</sup><sup>`1`andx∈[0, 1]n.</sup> Therefore to show γ ∈B1, we prove ℓγ(x) ≤ x<sup>α</sup> for every x ∈ S, x > 0, x̸ = `1` . 

Consider such an x and let k = |{i | 0 < xi < 1}|. Assume wlog that xi = 1 − σi for i = 1, . . . , k with σi ∈ [σi<sup>2, σ</sup> i<sup>1], σi∈(0, 1),andxi= 1fori ≥k + 1.Wemustshowthat</sup> 



We argue this inequality by induction on k. Take k = 1. We obtain (1 − σ1)<sup>α1</sup> ≥ 1 − γ1σ1 from the following claim. 

Claim 3.2. For any i and σ ∈ [σi<sup>2, 1],wehave(1 −σ)αi≥1 −βiσforallβi≥γi.</sup> 

Proof of Claim. If σi<sup>2=0,thenγi=αiandapplyingthefirstiteminLemma3.4withλ1=αi</sup> and λ2 = βi tells us (1 − σ)<sup>αi</sup> ≥ 1 − βiσ for all βi ≥ γi. Otherwise σi<sup>2>0andLemma3.5allows</sup> us to apply Lemma 3.4 with λ1 = αi and λ2 = γi. It is readily seen from the construction of γ in (15) that σi<sup>2isarootofφ(ω) = (1 −ω)αi + γiω −1andbytheseconditemofLemma3.4,itisthe</sup> unique root in (0, 1]. Now σ ∈ [σi<sup>2, 1]andthefourthitemofLemma3.4yield(1 −σ)αi≥1 −βiσ</sup> for all βi ≥ γi. ⋄ 

Assume that the inequality is true for k ≥ 1 and let us argue it for k + 1. The induction hypothesis gives us 



Let<sup>�k</sup> i=1<sup>(1−σi)αi= 1+χ for some χ ∈(−1, 0);such aχ exists because σi∈(0, 1)fori = 1, . . . , k.</sup> Hence, the induction hypothesis becomes 



Now, 



18

<!-- page 19 -->

where the inequality is by applying Claim 3.2 to i = k + 1, and using 1 + χ > 0. Since (1 + χ)(1 − γk+1σk+1) = 1 + χ − γk+1σk+1 − γk+1σk+1χ and χ < 0, γk+1, σk+1 > 0, we have 



where ≥ is from the induction hypothesis. This finishes our inductive proof for showing γ ∈B1. Thus every x ∈ S with |{i | xi ∈ (0, 1)}| ≥ 2 has ℓγ(x) < x<sup>α</sup> . The closedness of B1 under monotonicity and γ ≤ α give us α ∈B1. 

(2) Choose some i ∈ I. If βi = αi, then there is nothing to prove because αi ≥ γi and τi<sup>2∈[0, 1].</sup> So assume βi < αi. Consider a point x¯ ∈ S ∩ rel. int Ei, which can be written as x¯i = 1 − τ and x¯j = 1 ∀j̸ = i, where τ = τi<sup>2if τ 2</sup> i<sup>> 0, otherwise τis a small positive real.Note thatx¯α= (1−τ 2</sup> i<sup>)αi</sup> and ℓβ(¯x) = 1 − βiτ . The second and third items of Lemma 3.4 with λ1 = αi, λ2 = βi tell us that 1 1 (1 − τ )<sup>αi</sup> < 1 − βiτ if τ ≤ 1 − (βi/αi) αi−1 . This means that τi<sup>2≥1 −(βi/αi)</sup> αi−1 , which rearranges to βi ≥ αi(1 − τi<sup>2)αi−1,isnecessaryforℓβtobeavalidlinearunderestimator.</sup> 

(3) It is easy to see that the convexity of S makes `1` ∈ S equivalent to τi<sup>2= 0foralli ∈I.We</sup> also have `1` ∈ S implying σ<sup>2</sup> = 0. Therefore γ = α. Now (2) gives us βi = αi for i ∈ I. 

(4) The assumption S ⊇ ∆<sup>`1`</sup> n<sup>(λ)impliesS∩rel. int Ei</sup> ̸<sup>=∅foralli,</sup><sup>`1`∈S,τ 2=σ2=0and</sup> hence γ = α. The claim then follows from (3). 

Remark 6. Due to the functions h1(t) = αi(1 − t)<sup>αi−1</sup> and h2(t) = h1(t) − (1 − (1 − t)<sup>αi</sup> )/t being nonincreasing and nonpositive, respectively, over [0, 1], it follows that αi(1 − τi<sup>2)αi−1≤γiin</sup> Proposition 3.5, meaning that the lower bound on βi with τi<sup>2> σ</sup> i<sup>2isweakerthanthelowerbound</sup> on βi with τi<sup>2=σ</sup> i<sup>2.Thishappensbecausewhilearguingthispart,weusedalowerboundonthe</sup> root of (1 − σ)<sup>λ1</sup> + λ2σ − 1 in (0, 1] from Lemma 3.4, since finding a analytic expression for the root seems difficult (cf. Remark 5). Therefore if I \ I<sup>′̸</sup> = ∅, then there is no guarantee that γ is a nondominated point in B1. 

Remark 7. The second item in Proposition 3.5 indicates that a tight lower bound on a valid β can get arbitrarily close to α. 

The vector γ in (15) can be constructed only when projections of S are readily available or can be computed quickly. When these projections are difficult to compute, we could use the first claim of Proposition 3.5 telling us that ℓα is a underestimator of x<sup>α</sup> . The last item in this proposition provides a clean and simple expression for gB<sup>cvx</sup> 1 in (14). 

The preceding results on B1 and ND(B1), combined with Theorem 3.2, imply explicit bounds on the error from the convex underestimator gB<sup>cvx</sup> 1<sup>.Recalltheconstantsfrom (8).DenotingC(β, β)</sup> simply as C(β), we have for ℓα and ℓγ, respectively,: 



where we recall that C<sup>2</sup> d<sup>wasdefinedin(2)and |γ| = �n</sup> j=1<sup>γj.</sup> 

Corollary 3.3. µ �GS(gB<sup>cvx</sup> 1<sup>)</sup> � ≤ C(γ) ≤ C<sup>2</sup> d<sup>,andequalityholdsthroughoutif0 ∈SandS⊃∆</sup> n<sup>`1`(λ)</sup> for some 0 < λ ≤ `1` . 

Proof. We first observe that maxx∈S x<sup>α</sup> − max{0, ℓγ (x)} ≤ C(γ). This is obtained by applying Theorem 3.2 with fB<sup>cvx</sup> 1 replaced by max{0, ℓγ } and noting that γ is a maximal element of K({γ}). Since γ ∈B1 by Proposition 3.5, gB<sup>cvx</sup> 1<sup>(·)≥max{0, ℓγ(·)}andhencemaxx∈Sxα −g</sup> B<sup>cvx</sup> 1<sup>(x)≤C(γ).</sup> 

19

<!-- page 20 -->

Since t ln (1 −<sup>1</sup> t<sup>)isconcaveincreasingover[2, ∞)andγ≤αbyconstruction,wegetC(γ) ≤C(α).</sup> If S ⊇ ∆<sup>`1`</sup> n<sup>(λ),thenγ=αandthelastclaiminProposition3.5tellsusND(B1)={α}and</sup> gB<sup>cvx</sup> 1<sup>(x)=max{0, ℓα(x)}.NowrecallTheorem3.2.Wehaveβ∗=αduetoND(B1)={α}.This</sup> theorem tells us that the bound on maxx∈S x<sup>α</sup> − gB<sup>cvx</sup> 1<sup>(x)canbeattainedonlyatC(α)</sup><sup>`1`.</sup> The assumptions 0 ∈ S and ∆<sup>`1`</sup> n<sup>(λ) ⊂Sleadtoconv{0,</sup><sup>`1`} ⊂SandthereforeC(α)</sup><sup>`1`∈S.</sup> 

A direct implication is a tight bound on the error of the convex envelope of a multilinear monomial considered over [0, 1]<sup>n</sup> . Corollary 3.4. We have maxx∈[0,1]n x<sup>α</sup> − max{0, ℓα(x)} = Cd<sup>2.Inparticular,foramultilinear</sup> monomial, µ �G (vex[0,1]n[m])� = (1 − n<sup>1)n.</sup> 

Proof. Since S = [0, 1]<sup>n</sup> ⊃ ∆<sup>`1`</sup> n<sup>,thelastiteminProposition3.5tellsusg</sup> B<sup>cvx</sup> 1<sup>(x)=max{0, ℓα(x)}</sup> and then the first equality follows immediately from Corollary 3.3. For a multilinear monomial, equation (4a) gives us vex[0,1]n[m](x) = max{0, ℓ `1` (x)}. The claimed error follows by using α = `1` in the expression for C<sup>2</sup> d<sup>.</sup> 

### 3.3 Convex hull error 

Proof of Theorem 1.1. Since cavS[f ](x) ≤ f<sup>conc</sup> (x) for x ∈ [0, 1]<sup>n</sup> , the upper bound of C<sup>1</sup> d<sup>on</sup> cavS[f ](x) − x<sup>α</sup> is due to µ �GS(f<sup>conc</sup> )� ≤ C<sup>1</sup> d<sup>fromCorollary3.1.Similarlytheupperboundson</sup> x<sup>α</sup> − vexS[f ](x) are due to gB<sup>cvx</sup> 1<sup>(·)≤vexS[f ](·)andCorollary3.3.ByObservation2.1,wethen</sup> have that µ �conv GS(f )� ≤ max{C<sup>1</sup> d<sup>, C</sup> d<sup>2}.Toshowthis erroris upper bounded byC</sup> d<sup>1,wearguethe</sup> following. 

Claim 3.3. C<sup>2</sup> d<sup>≤C1</sup> d<sup>ford ≥2andequalityholdsifandonlyifd = 2.</sup> 

Proof of Claim. The two constants are C<sup>2</sup> d<sup>= C(α) = (1−1/d)dand C</sup> d<sup>1= (1−1/d)d1/(1−d).Therefore</sup> the following equivalence holds: 



Thus we have µ �conv GS(f )� ≤ C<sup>1</sup> d<sup>foranyS⊆[0, 1]n.</sup> If 0, `1` ∈ S, then setting t1 = 0, t2 = 1 in Lemma 2.1 yields the critical point to be ξ<sup>′</sup> = (1/d)<sup>1/(d−1)</sup> so that 



Therefore the convex hull error and the concave envelope error are lower bounded by C<sup>1</sup> d<sup>,making</sup> each of them equal to C<sup>1</sup> d<sup>.</sup> 

The arguments used in proving Theorem 1.1 also imply that a family of convex relaxations of GS(f ) has error equal to C<sup>1</sup> d<sup>.Recalltheconvexunderestimatorf</sup> B<sup>cvx</sup> from (7a) for any B ⊆ `1` + R<sup>n</sup> + and consider the convex relaxation 



Note that x is not restricted to be in S here. Assume α ∈B. Also assume `1` ∈ S so that σ(β) ≤ 1 for every β ∈B, as per Proposition 3.4. We claim that 

20

<!-- page 21 -->

Proposition 3.6. µ (PB) = C<sup>1</sup> d<sup>.</sup> 

Proof. The proof of µ (PB) ≤ C<sup>1</sup> d<sup>is the same as that in Theorem 1.1, along with using the assumption</sup> α ∈B to get maxx∈S x<sup>α</sup> − fB<sup>cvx</sup> (x) ≤ maxx∈S x<sup>α</sup> − max{0, ℓα(x)} = C<sup>2</sup> d<sup>.Tightnessofthisbound</sup> is obtained by applying Lemma 2.1 and Remark 1 after noting that (0, 0), ( `1` , 1) ∈ PB. The point (0, 0) belongs to PB because f<sup>conc</sup> (0) = 0, and fB<sup>cvx</sup> (0) = max{0, supβ∈B σ(β)−|β|}, which is equal to 0 since Proposition 3.4 states that σ(β) < |β|. The point ( `1` , 1) belongs to PB because f<sup>conc</sup> ( `1` ) = 1, and fB<sup>cvx</sup> ( `1` ) = max{0, supβ∈B σ(β)}, which is less than equal to 1 due to `1` ∈ S. 

The next proof is that of the error bounds over a simplex. 

Proof of Theorem 1.2. The concave envelope error bound is from Proposition 3.2 and the fact that cav∆n[f ] ≤ f<sup>conc</sup> . The convex envelope error bound was observed in Proposition 3.3. To upper bound µ �conv G∆n(f )�, we note that 



Denoting α(n) = maxi αi, we have α<sup>α/d</sup> ≤ α(�n)i<sup>αi/d</sup> = α(n). Thus it suffices to show that d/α(n) ≥ 1 2 d−1 , equivalently, (d/α(n))<sup>d−1</sup> ≥ 2. Since αn ≤ d − 1 due to n ≥ 2, 



where the last inequality is from binomial expansion. 

We end by mentioning that for S = [<sup>1</sup> r<sup>, 1]n,orequivalentlyforS=[1, r]nuptoscaling,our</sup> upper bounds on the convex hull error are the same as those in Theorem 1.1 whereas a lower bound can be obtained by setting t1 = 1/r, t2 = 1 in Lemma 2.1. However these bounds are not tight, which is not all that surprising since we do not know the exact form of the envelopes of a general monomial over [<sup>1</sup> r<sup>, 1]n.In§4,weconsideramultilinearmonomialover[1, r]nandusetheexplicit</sup> characterization of its envelopes to derive tight error bounds. It so happens that in the multilinear case, the lower bound from Lemma 2.1 with t1 = 1, t2 = r seems to be the convex hull error, a claim that is verified empirically for random r, n and shown to be true for every r > 1 as n →∞. 

### 3.4 Comparison with another error bound 

For the problem of optimizing p ∈ R[x]m over S = [0, 1]<sup>n</sup> : z[0<sup>∗</sup> ,1]<sup>n=min{p(x)|x∈[0, 1]n},De</sup> Klerk and Laurent [DKL10] present a LP and a SDP relaxation of z[0<sup>∗</sup> ,1]<sup>nbasedontwodifferent</sup> positivstellensatz and also give a common error bound for these relaxations. Their bound is [DKL10, Theorem 1.4]: 



where z˜[0<sup>δ</sup> ,1]<sup>niseitheroftheirtworelaxations,δ≥misanintegerwithnδbeingadegreebound</sup> on polynomials in the positivstellensatz, and 



21

<!-- page 22 -->

As δ →∞, the two relaxations converge to z[0<sup>∗</sup> ,1]<sup>n(theSDPrelaxationhasfiniteconvergence).</sup> Corollary 1.2 states that the monomial convexification approach would yield a error bound, as per our analysis, of z[0<sup>∗</sup> ,1]<sup>n−z</sup> [0<sup>mono</sup> ,1]<sup>n≤L′(p)</sup> �n+nm� for L<sup>′</sup> (p) defined in (3). This bound was weakened subsequently in Corollary 1.3 for ease of computation. We note that for the LP and SDP relaxations to provide a better worst case guarantee, the degrees of the polynomials considered in the respective positivstellensatz must grow cubic in the degree of p(x). 

Proposition 3.7. For p ∈ R[x]m with cα = 0, ±1, and fixed n, the worst case error bound from z˜[0<sup>δ</sup> ,1]<sup>nisbetterthantheworstcaseerrorboundfromz</sup> [0<sup>mono</sup> ,1]<sup>nonlyifδ= Ω(m3).</sup> 

�j<sup>αj!</sup> Proof. The assumption cα = 0, ±1 implies L(p) = maxα : |cα|=1 |α|!<sup>,whichislowerboundedby</sup> 1 m1!<sup>.</sup> We have L<sup>′</sup> (p) ≤ C<sup>1</sup> m<sup>=(1−</sup> m<sup>1)m</sup> (1−m) from Corollary 1.3. Therefore, the LP and SDP relaxations of [DKL10] give better error bounds than monomial convexification only if 



## 4 Multilinear monomial 

Here we consider a multilinear monomial m(x) =<sup>�n</sup> j=1<sup>xjovereitheraboxwithconstantratio</sup> or a symmetric box. Since these boxes are simple scalings of [1, r]<sup>n</sup> and [−1, 1]<sup>n</sup> , respectively, and our error measure µ (·) scales as noted in Observation 2.2, we henceforth restrict our attention to only [1, r]<sup>n</sup> and [−1, 1]<sup>n</sup> . As in §3, the convex hull error is computed by bounding the convex and concave envelope errors separately. 

### 4.1 Box with constant ratio 

Proposition 4.1 ([Ben04; TRX13]). 



where Σn is the set of all permutations of {1, . . . , n}, and 



Proof. To obtain cav[1,r]n[m], we simply substitute lj = 1, uj = r in [Ben04, Theorem 1] which states cav[l,u][m] for arbitrary l, u with l ≥ 0. The convex envelope can be derived from [TRX13, Theorem 4.6]. This theorem gives a piecewise linear function with n pieces as the convex envelope of a function g(y): [0, 1]<sup>n</sup> �→ R when g is convex-extendable from {0, 1}<sup>n</sup> and there exists a convex function ρ : R+ �→ R such that g(y) = ρ(<sup>�n</sup> j=1<sup>yj)foreveryy∈{0, 1}n.Consider�n</sup> j=1<sup>xj.Writing</sup> xj = 1 + (r − 1)yj, the multilinear term becomes g(y) =<sup>�n</sup> j=1<sup>(1 + (r −1)yj)fory∈[0, 1]n.Since</sup> this g(y) is a multilinear function of y, it is convex-extendable from {0, 1}<sup>n</sup> . Furthermore, for y ∈{0, 1}<sup>n</sup> , g(y) = r�nj=1<sup>yj</sup> , and obviously r<sup>(·)</sup> is convex over R+. Therefore, the convex envelope formula follows from [TRX13, Theorem 4.6]. 

22

<!-- page 23 -->

Applying a straightforward scaling argument, similar to the one used for the [0, 1]<sup>n</sup> box at the beginning of §3, gives us the convex hull of G (m) when liui > 0 for all i and for some r > 0, ui/li = r for all i with li > 0 and li/ui = r for all i with ui < 0. We omit the details. 

Before proving Theorem 1.3 which claims that Dr,n and Er,n are the maximum envelope errors for<sup>�n</sup> j=1<sup>xjover[1, r]n,weprovidesomebackgroundonthesetwoconstants.ThevalueEr,nis</sup> obtained by applying Lemma 2.1: set t1 = 1, t2 = r to get ξ<sup>′</sup> = (<sup>rn</sup> n<sup>−1)</sup> (n−1 1) (r − 1) (1−nn) − (r−1 1)<sup>and</sup> φ(ξ<sup>′</sup> ), upon simplification, becomes equal to Er,n. There is no simple explicit closed form formula for Dr,n. However, Dr,n can be bounded as follows. After replacing t = i/n, the formula for Dr,n requires solving an integer program: Dr,n = max{ψ(t) | t ∈{1/n, 2/n, . . . , 1}}, where ψ(t) = (1 + (r − 1)t)<sup>n</sup> − r<sup>nt</sup> . Note that ψ is a difference of two convex increasing functions ψ1 and ψ2. After separating the maximizations over ψ1 and ψ2, we obtain the trivial upper bound Dr,n ≤ r<sup>n</sup> − r. But this bound can be very weak. A tighter bound can be derived by considering the continuous relaxation of the problem: 

Dr,n ≤ max{ψ(t) | t ∈ [0, 1]}. 

Since ψ is differentiable with ψ(0) = ψ(1) = 0, by Rolle’s theorem, there exists at least one stationary point of ψ in [0, 1]. Based on these stationary points, we can say the following. 

Proposition 4.2. Let t<sup>∗</sup> = min{t ∈ [0, 1] | ψ<sup>′</sup> (t) = 0} be the smallest stationary point of ψ on [0, 1], and t<sup>∗∗</sup> be the global maxima of ψ on [0, 1]. If t<sup>∗</sup> ≥<sup>n−</sup> n<sup>1,thenDr,n= (1+n−</sup> n<sup>1(r−1))n −rn−1,</sup> n n<sup>2</sup> n otherwise if t<sup>∗∗</sup> ≤<sup>n−1</sup> rln− r1 n−1 − rn−1, otherwise Dr,n ≤ r n−1 rln− r1 n−1 − rn. n<sup>,thenDr,n≤rn �</sup> � � � 

The proof is in Appendix A. Obviously, t<sup>∗</sup> ≤ t<sup>∗∗</sup> . We conjecture that t<sup>∗</sup> = t<sup>∗∗</sup> . We now prove our main result in this section. 

#### 4.1.1 Proof of Theorem 1.3 

Proof. We only prove the maximum errors for the envelopes, the formula for µ �conv G[1,r]n(m)� follows subsequently from Observation 2.1. Consider the concave envelope first. We noted earlier that the value Er,n comes from applying Lemma 2.1 with t1 = 1, t2 = r. Hence to prove that the maximum concave envelope error is equal to Er,n, it suffices to argue that there exists a point in rel. int{ `1` , r `1` } which maximizes this error. Suppose, for sake of contradiction, that this is not the case. Since cav[1,r]n[m]( `1` ) = m( `1` ) and cav[1,r]n[m](r `1` ) = m(r `1` ), we know that these two points do not maximize the error. Then our assumption means that for every maximizer x<sup>∗</sup> there exists some index i such that x<sup>∗</sup> (i)<sup><x∗</sup> (i+1)<sup>,where(·)isthepermutationthatpermutesvariables</sup> as x<sup>∗</sup> (1)<sup>≤x∗</sup> (2)<sup>≤· · ·≤x∗</sup> (n)<sup>.</sup> Since r > 1, for every x ∈ [1, r]<sup>n</sup> , the minimum over Σn in the expression for cav[1,r]n[m], which is given in Proposition 4.1, occurs at a permutation σ such that xσ(1) ≥ xσ(2) ≥· · · ≥ xσ(n). Therefore, cav[1,r]n[m](x) =<sup>�n</sup> j=1<sup>rn−jx(j)−�</sup> j<sup>n</sup> =1<sup>−1rj.Inparticular,</sup> cav[1,r]n[m](x<sup>∗</sup> ) =<sup>�n</sup> j=1<sup>rn−jx∗</sup> (j)<sup>−�</sup> j<sup>n</sup> =1<sup>−1rj,andthemaximumerrorisz∗=�n</sup> j=1<sup>rn−jx∗</sup> (j)<sup>−</sup> �nj=1<sup>x</sup> j<sup>∗−�</sup> j<sup>n</sup> =1<sup>−1rj.Nowconsidertwopointsxˆandx˜obtainedfromx∗bysetting,respectively,</sup> xˆ(i) = x<sup>∗</sup> (i+1)<sup>andx˜(i+1)=x∗</sup> (i)<sup>.Sincetheerroratthesepointscannotbelargerthanz∗,wehave</sup> r<sup>n−i</sup> (x<sup>∗</sup> (i+1)<sup>−x∗</sup> (i)<sup>) ≤(x∗</sup> (i+1)<sup>−x∗</sup> (i)<sup>) �</sup> j̸=i<sup>x(j)and r(n−i−1)(x∗</sup> (i)<sup>−x∗</sup> (i+1)<sup>) ≤(x∗</sup> (i)<sup>−x∗</sup> (i+1)<sup>) �</sup> j̸=i+1<sup>x(j),</sup> and consequently, r<sup>n−i</sup> −<sup>�</sup> j̸=i<sup>x∗</sup> (j)<sup>≤0andrn−i−1 −�</sup> j̸=i+1<sup>x∗</sup> (j)<sup>≥0.Hence</sup> 



23

<!-- page 24 -->

Equality holds in above if and only if x<sup>∗</sup> (i)<sup>=1andx∗</sup> (i+1)<sup>=r.Thereforex∗</sup> (1)<sup>=· · ·=x∗</sup> (i)<sup>=1,</sup> x<sup>∗</sup> (i+1)<sup>= · · · = x∗</sup> (n)<sup>= r,butatsuchapoint,theerroriszerodueto</sup> 



Thus we have reached a contradiction to x<sup>∗</sup> being a maximizer. Hence it must be that the error is maximized on rel. int{ `1` , r `1` }. 

Now consider the convex envelope. We follow similar steps as in the proof of Theorem 3.2. 



where we employ the arithmetic-geometric means inequality. By regarding<sup>�</sup> n �nj=1<sup>xjasascalar</sup> variable t, we get 



where ϕ�i : t �→ t<sup>n</sup> − nr<sup>i−1</sup> t + r<sup>i−1</sup> [n − r + i(r − 1)] is a convex function on [1, r]. Therefore we have to find the maximum value of the pointwise minimum function mini ϕ�i(t) on the interval [1, r] and it is apparent that this maximum value is attained at a breakpoint of the function, i.e., at a t<sup>∗</sup> such that ϕ�i(t<sup>∗</sup> ) = ϕ�i+1(t<sup>∗</sup> ) for some 1 ≤ i ≤ n − 1. For any 1 ≤ i ≤ n − 1, solving for t in ϕ�i(t) = ϕ�i+1(t) means that we must find t satisfying t<sup>n</sup> − r<sup>i−1</sup> nt + r<sup>i−1</sup> [n − r + i(r − 1)] = t<sup>n</sup> − r<sup>i</sup> nt + r<sup>i</sup> [n − i − 1+ ir], which upon canceling and rearranging terms leads to r<sup>i−1</sup> (r−1)nt = −r<sup>i−1</sup> (n−i)−2ir<sup>i</sup> +nr<sup>i</sup> +ir<sup>i+1</sup> . Therefore (r − 1)nt = −(n − i) − 2ir + nr + ir<sup>2</sup> = n(r − 1) + i(r − 1)<sup>2</sup> and hence, t = 1 + i(r − 1)/n. Substituting this breakpoint t into ϕ�i yields 



The maximum, with respect to i = 1, . . . , n − 1, over all such values is the maximum of mini ϕ�i(t) and notice that this maximum over i is exactly the constant Dr,n. Hence Dr,n is a upper bound on the convex envelope error. This bound is tight because the means inequality is an equality when all the xj’s are equal to each other, and hence this error is attained on rel. int { `1` , r `1` }. 

#### 4.1.2 Comparing Dr,n and Er,n 

We conjecture that Dr,n ≤ Er,n for every r, n, which would imply that the convex hull error is equal to Er,n. Although we were unable to prove this in general due to the extremely complicated forms for Er,n, and more specifically, for Dr,n, we ran some simulations, graphed in Figure 1, to 

24

<!-- page 25 -->

support our claim. For every n = 2, . . . , 100 and r ∈{1.01, 1.2, 1.5, 2, 3, 5, 10}, we computed the ratio Dr,n/Er,n and plotted it in Figure 1(a). We also plotted the ratio between the error of the relaxed convex envelope (the relaxation is obtained by taking the maximum over i ∈{1, n} in the expression for vex[1,r]n[m]) and Er,n, see Figure 1(b). As can be seen in these figures, the ratios are never larger than 1, thereby establishing a strong empirical basis in support of our conjecture that the error from the concave envelope dominates that from the convex envelope, and possibly even from the relaxed convex envelope. 



<!-- Start of picture text -->
Comparison of Convex and Concave Envelope Error Comparison of Relaxed Convex Envelope Error and Concave Envelope Error<br>1.2 1.1<br>r=1.01 r=1.01<br>r=1.2 1 r=1.2<br>1 r=1.5 r=1.5<br>r=2 r=2<br>r=3 0.9 r=3<br>0.8 r=5 r=5<br>r=10 0.8 r=10<br>0.6 0.7<br>0.6<br>0.4<br>0.5<br>0.2<br>0.4<br>0 0.3<br>0 10 20 30 40 50 60 70 80 90 100 0 10 20 30 40 50 60 70 80 90 100<br>n Variables n Variables<br>(a) Concave and Convex envelopes (b) Concave and Relaxed Convex envelopes<br>Convex Error/Concave Error<br>Relaxed Convex Error/Concave Error<br><!-- End of picture text -->

Figure 1: Error comparisons for<sup>�n</sup> j=1<sup>xjover[1, r]n.</sup> 

Asymptotically, Er,n dominates Dr,n in the following sense. Recall t<sup>∗</sup> and t<sup>∗∗</sup> defined in Proposition 4.2. 



The above function of r is increasing over [1, ∞) and converges to 1/e ≈ 0.37 as r →∞. The limit on the other value of Dr,n is r<sup>ln</sup> −<sup>r</sup> 1<sup>−1</sup> r<sup>asn→∞,andthevalueofthisfunctionofrneverexceeds</sup> 0.22. 

Thus Er,n seems to grow much more rapidly than Dr,n in some cases. 

25

<!-- page 26 -->

### 4.2 Symmetric box 

#### 4.2.1 Convex hull 

Luedtke, Namazifar, and Linderoth [LNL12] showed that the recursive McCormick relaxation, which Ryoo and Sahinidis [RS01] had used to obtain an extended formulation of conv G[0,1]n(m), yields a compact extended formulation of conv G[−1,1]n(m). However, to the best of our knowledge, there is no known characterization of this convex hull in the (x, w)-space. We provide this next. A different proof based on constructive arguments is presented in a companion paper [AGX17]. 

Theorem 4.1. Partition subsets of {1, . . . , n} into N<sup>even</sup> := {I ⊆{1, . . . , n} | |I| is even} and N<sup>odd</sup> := {I ⊆{1, . . . , n} ||I| is odd}. If n is odd, then 



If n is even, then 



Before presenting our proof, we provide an intuition behind the proposed convex hull description. Denote xn+1 = w to get G[−1,1]n(m) = {x ∈ [−1, 1]<sup>n+1</sup> | xn+1 =<sup>�n</sup> j=1<sup>xj}.Itiswell-known[Rik97;</sup> She97] that for any box [l, u], the extreme points of conv G[−1,1]n(m) are in bijection with the extreme points of [l, u] (this is also true for a multilinear polynomial). Hence the set of extreme points of conv G[−1,1]n(m) is equal to G[−1,1]n(m)∩{−1, 1}<sup>n+1</sup> . A point in {−1, 1}<sup>n+1</sup> violates xn+1 =<sup>�n</sup> j=1<sup>xj</sup> if and only if the set {i ∈{1, . . . , n + 1} | xi = −1} has odd cardinality. Every such inadmissible point in {−1, 1}<sup>n+1</sup> can be cut off using the “no-good” inequality 



for some odd subset I ⊆{1, . . . , n + 1}. The no-good cut for subset I is valid to every point in {−1, 1}<sup>n+1</sup> , except that point which takes the value −1 at exactly those elements indexed by I. This cut rearranges to 



Hence conv G[−1,1]n(m) = conv{x ∈{−1, 1}<sup>n+1</sup> | eq. (17) ∀I ⊆{1, . . . , n + 1}, odd |I|}. Consider the polytope 



which is the LP relaxation of conv G[−1,1]n(m). By construction, this polytope has the property that P<sup>−1,1</sup> ∩{−1, 1}<sup>n+1</sup> ⊆G[−1,1]n(m). We will show in the proof of Theorem 4.1 that the extreme points of P<sup>−1,1</sup> are in {−1, 1}<sup>n+1</sup> , thereby implying that conv G[−1,1]n(m) = P<sup>−1,1</sup> . This equality, along with the following claim that is straightforward to verify, gives us the statement of Theorem 4.1. 

Observation 4.1. After denoting xn+1 = w, each of the convex hull descriptions in Theorem 4.1 becomes equal to the polytope P<sup>−1,1</sup> . 

26

<!-- page 27 -->

Proof of Theorem 4.1. We show that for any c ∈ R<sup>n+1</sup> , the linear program z<sup>LP</sup> = max{c<sup>⊤</sup> x : x ∈ P<sup>−1,1</sup> } has an optimal solution in G[−1,1]n(m) ∩{−1, 1}<sup>n+1</sup> . We proceed by considering cases that are defined using A = {i : ci = 0}, B = {i : ci < 0}, C = {i : ci > 0}. Note two things: (1) z<sup>LP</sup> ≤<sup>�</sup> i∈B∪C<sup>|ci|duetox∈[−1, 1]n+1foreveryfeasiblex,(2)anyx∈{−1, 1}n+1belongsto</sup> P<sup>−1,1</sup> if and only if {i ∈{1, . . . , n + 1} | xi = −1} has even cardinality. 

- Case 1: |B| is even. Since B has even cardinality, the point x<sup>∗</sup> with x<sup>∗</sup> i<sup>=−1fori∈Band</sup> x<sup>∗</sup> i<sup>= 1 for i ∈A∪Cbelongs to P −1,1.This x∗is optimal tozLPbecause c⊤x∗= �</sup> i∈B∪C<sup>|ci|.</sup> 

- Case 2: |B| is odd and |A| ≥ 1. Choose an arbitrary j0 ∈ A and set x<sup>∗</sup> i<sup>=−1fori∈B∪{j0}</sup> and x<sup>∗</sup> i<sup>= 1fori ∈(A \ {j0}) ∪C.Thisx∗belongstoP −1,1becauseB ∪{j0}isevenandis</sup> optimal to z<sup>LP</sup> because c<sup>⊤</sup> x<sup>∗</sup> =<sup>�</sup> i∈B∪C<sup>|ci|.</sup> 

- Case 3: |B| is odd and |A| = 0. Let j1 ∈ arg min1≤i≤n+1|ci|. There are two subcases. When j1 ∈ B, i.e. cj1 < 0, the point xi<sup>∗= −1fori ∈B \ {j1}andx∗</sup> i<sup>= 1fori ∈C ∪{j1}isoptimal</sup> with value<sup>�</sup> i∈B\{j1}<sup>(−ci) + �</sup> i∈C∪{j1}<sup>ci,becauseinthissubcase</sup> 



where the ≤ inequality is obtained by applying (17) with I = B. When j1 ∈ C, i.e. cj1 > 0, then the point x<sup>∗</sup> i<sup>=−1fori∈B∪{j1}andx∗</sup> i<sup>=1fori∈C\ {j1}isoptimalwithvalue</sup> �i∈B∪{j1}<sup>(−ci) + �</sup> i∈C\{j1}<sup>ci,becauseinthissubcase</sup> 



This completes our proof for showing that P<sup>−1,1</sup> has extreme points in {−1, 1}<sup>n+1</sup> . 

A scaling argument yields conv G(m) when li = −ui for all i. 

27

<!-- page 28 -->

#### 4.2.2 Errors 

In order to prove Theorem 1.4, we make use of the reflection symmetry in the sets G[−1,1]n(m) and conv G[−1,1]n(m), as described next. Let sgn(·) denote the sign of a scalar, with sgn(0) considered positive. A point (x, w) ∈ [−1, 1]<sup>n+1</sup> is said to have compatible signs if sgn(w) = sgn(<sup>�n</sup> j=1<sup>xj),i.e.,</sup> sgn(w) is negative if and only if x has no zero entries and has an odd number of negative entries. Define the following binary relation on [−1, 1]<sup>n+1</sup> : (x, w) ∼ (x<sup>′</sup> , w<sup>′</sup> ) if (i) |w<sup>′</sup> | = |w| and |xj| = |x<sup>′</sup> j<sup>|</sup> for all j, and (ii) both (x, w) and (x<sup>′</sup> , w<sup>′</sup> ) have compatible signs or both (x, w) and (x<sup>′</sup> , w<sup>′</sup> ) do not have compatible signs. Thus (x, w) ∼ (x<sup>′</sup> , w<sup>′</sup> ) if and only if x<sup>′</sup> is obtained from x by reversing signs on odd (even) many entries of x and setting w<sup>′</sup> = −w (w<sup>′</sup> = w). This binary relation has two important properties. 

1. It preserves the error measure h(x, w) := ���w − �jn=1<sup>xj</sup> ���. Indeed, one can easily argue that h(x, w) = h(x<sup>′</sup> , w<sup>′</sup> ) if (x, w) ∼ (x<sup>′</sup> , w<sup>′</sup> ). 

2. It is an equivalence relation, i.e., a reflexive symmetric transitive relation. This is obvious by construction of ∼. 

Now consider [(x, w)] := {(x<sup>′</sup> , w<sup>′</sup> ) ∈ [−1, 1]<sup>n</sup> | (x, w) ∼ (x<sup>′</sup> , w<sup>′</sup> )}, the equivalence class of (x, w) induced by ∼. Since ∼ is an equivalence relation on [−1, 1]<sup>n+1</sup> and G[−1,1]n(m) and conv G[−1,1]n(m) are subsets of [−1, 1]<sup>n+1</sup> , each of these sets is partitioned by ∼. Observe that the definition of ∼ means that for every (x<sup>′</sup> , w<sup>′</sup> ) ∈ [−1, 1]<sup>n+1</sup> having compatible (incompatible) signs, there exists (x, w) ∈ [−1, 1]<sup>n+1</sup> such that (x<sup>′</sup> , w<sup>′</sup> ) ∼ (x, w) and (x, w) ≥ 0 (x ≥ 0, w < 0). Now, because every point in G[−1,1]n(m) has compatible signs and (x, w) ∈G[−1,1]n(m) trivially implies [(x, w)] ⊂ G[−1,1]n(m), we have 



To make a similar statement for conv G[−1,1]n(m), we need a small modification because the convex hull contains points with both compatible and incompatible signs. In particular, we must drop the nonnegativity requirement on w. Also, if (x, w) ∈ conv G[−1,1]n(m), then using the fact that (x, w) is a convex combination of points in G[−1,1]n(m), all of which have compatible signs, we get that [(x, w)] ⊂ conv G[−1,1]n(m). Thus we have the following: 



Now, the fact that ∼ is error-preserving leads to 



meaning that we only need to consider nonnegative values of x when computing the convex hull error. 

Proof of Theorem 1.4. To upper bound the convex hull error. We only present arguments for when n is odd, since the even case is almost exactly the same due to similar characterizations of the convex hulls in Theorem 4.1. By equation (19c), we consider only (x, w) ∈ conv G[−1,1]n(m) 

28

<!-- page 29 -->

with x ≥ 0. Thus, µ �conv G[−1,1]n(m)� is equal to the maximum of the maximum errors of vex[−1,1]n[m](x) and cav[−1,1]n[m](x) calculated over [0, 1]<sup>n</sup> . 



where x ≥ 0 has given us the second equality, and the inequality in the last step from applying the arithmetic-geometric means inequality. Therefore, after regarding<sup>�</sup> n �nj=1<sup>xjasascalarvariable</sup> t, we get maxt∈[0,1] min ϕ(t) to be an upper bound on the convex envelope error, where ϕ(t) = min{t<sup>n</sup> − nt + n − 1, t<sup>n</sup> + 1}. The function t<sup>n</sup> − nt + n − 1 is convex decreasing on [0, 1] whereas t<sup>n</sup> + 1 is convex increasing on [0, 1], and hence the maximum value of ϕ on [0, 1] occurs at a breakpoint where the two functions have equal value. Solving for t<sup>n</sup> − nt + n − 1 = t<sup>n</sup> + 1 yields t = 1− 2/n, and so the upper bound is 1+(1− 2/n)<sup>n</sup> . This bound is tight since it is attained at x = (1 − 2/n) `1` where vex[−1,1]n[m]((1 − 2/n) `1` ) = −1. On the concave side, we have cav[−1,1]n[m](x) ≤ 1 and since<sup>�n</sup> j=1<sup>xj≥0forx≥0,theconcaveenvelopeerrorisupperboundedby1.</sup> Thus, µ �conv G[−1,1]n(m)� = max{1 + (1 − 2/n)<sup>n</sup> , 1} = 1 + (1 − 2/n)<sup>n</sup> . To find the points where this bound is attained, we already observed the point (x, w) = ((1 − 2/n) `1` , −1). Since our relation ∼ is error-preserving, all points in the equivalence class of ((1 − 2/n) `1` , −1) have the same error, and there are 2<sup>n</sup> many such points. Finally, note that for any point (x<sup>′</sup> , 1) ∈ [((1 − 2/n) `1` , −1)], the above bounds on the envelopes would be reversed so that both the envelopes have the same maximum error over the entire [−1, 1]<sup>n</sup> box. 

## Acknowledgements 

The first author was supported in part by ONR grant N00014-16-1-2168. The second author was supported in part by ONR grant N00014-16-1-2725. We thank two referees whose meticulous reading helped us clarify some of the technical details. 

## Appendix A Missing Proofs 

Proof of Proposition 3.4. Since S ⊆ [0, 1]<sup>n</sup> and β ≥ `1` make x<sup>α</sup> ≤ minj xj < β<sup>⊤</sup> x for all x ∈ S, we have σ(β) < |β|. The lower bound of 0 comes from 



29

<!-- page 30 -->

If S = [0, 1]<sup>n</sup> , then `1` ∈ S implies that minx∈S x<sup>α</sup> − β<sup>⊤</sup> x ≤ 1 −|β| and so by (7c), we have σ(β) ≤ 1. For the fourth claim we have ∆<sup>0</sup> n<sup>∩∆</sup><sup>`1`</sup> n<sup>= {x ∈[0, 1]n| �</sup> i<sup>xi= n −1} = conv{</sup><sup>`1`−e1, . . . ,</sup><sup>`1`−en}.</sup> Denote this simplex by ∆<sup>`1`</sup> n−1<sup>.</sup> The assumption ∆<sup>`1`</sup> n−1<sup>⊆Smeansthat</sup><sup>`1`−ei∈Sforalli.</sup> Substituting this point into (7c) gives us σ(β) ≤<sup>�n</sup> j=1<sup>βj+ 0 −�</sup> j̸=i<sup>βj=βiforalli.Thisleads</sup> to σ(β) ≤ minj βj. Since ∆n<sup>`1`</sup> −1<sup>⊆S⊆∆0</sup> n<sup>,max</sup> x∈∆<sup>`1`</sup> n−1<sup>β⊤x≤maxx∈S β⊤x≤maxx∈∆0nβ⊤x.Note</sup> that ∆<sup>0</sup> n<sup>=conv({x∈{0, 1}n|�</sup> i<sup>xi≤n −2} ∪∆</sup> n<sup>`1`</sup> −1<sup>).Thepositivityofβthenmakesitclear</sup> that maxx∈∆0n β<sup>⊤</sup> x = maxx∈∆ `1` n−1<sup>β⊤x.Hencemaxx∈S β⊤x=maxx∈∆</sup> n<sup>`1`</sup> −1<sup>β⊤x=�</sup> j<sup>n</sup> =1<sup>−1β(j),where</sup> β(1) ≥ β(2) ≥· · · ≥ β(n). Now, 



Since we have already argued σ(β) ≤ minj βj, it follows that σ(β) = minj βj. 

Proof of Lemma 3.4. For nontriviality, assume λ1 > 1. 

(1) The first derivative is φ<sup>′</sup> (σ) = −λ1(1 − σ)<sup>λ1−1</sup> + λ2. If λ2 ≥ λ1, then φ<sup>′</sup> (0) ≥ 0 and φ<sup>′</sup> (σ) > 0 for all σ ∈ (0, 1] and hence φ is strictly increasing over (0, 1) and φ(σ) > φ(0) = 0 for all σ ∈ (0, 1]. 1 (2 & 3) Now assume 1 ≤ λ2 < λ1. Set σ˜ = 1 − (λ2/λ1) λ1−1 and realize that φ<sup>′</sup> (˜σ) = 0 and σ˜ ∈ (0, 1). Then we have φ<sup>′</sup> (σ) < 0 for σ ∈ (0, ˜σ). Therefore φ is decreasing on (0, ˜σ], which implies φ(σ) < φ(0) = 0 for σ ∈ (0, ˜σ]. Hence φ(˜σ) < 0. The construction of σ˜ also implies φ<sup>′</sup> (σ) > 0, and hence φ is increasing, for σ ∈ (˜σ, 1]. Since φ(1) ≥ 0, it follows that there is a unique real number σ<sup>∗</sup> in (˜σ, 1] such that φ(σ<sup>∗</sup> ) = 0. Thus we have φ(σ) ≤ 0 for σ ∈ [0, σ<sup>∗</sup> ] and φ(σ) > 0 for σ ∈ (σ<sup>∗</sup> , 1]. If λ1 is odd, the other root is obtained by applying Descartes’ rule of signs as in the first claim. 

(4) Take λ ∈ (λ2, ∞) and define g(σ) := (1 − σ)<sup>λ1</sup> + λσ − 1. If λ ≥ λ1, then the first claim in this lemma, with λ2 replaced by λ, gives us g(σ) ≥ 0. Now assume λ < λ1. Applying the second claim in this lemma, after replacing λ2 with λ, tells us there is a unique real σ<sup>∗∗</sup> that is a root of g in (0, 1]. Now g(σ<sup>∗</sup> ) = φ(σ<sup>∗</sup> ) + (λ − λ2)σ<sup>∗</sup> > 0 because φ(σ<sup>∗</sup> ) = 0, λ > λ2, σ<sup>∗</sup> > 0. Then the third claim in this lemma, with λ2 replaced by λ, gives us σ<sup>∗</sup> > σ<sup>∗∗</sup> and consequently, the proposed fourth claim. 

For the final part, note that the roots of φ and its complemented polynomial φ<sup>′</sup> (t) := t<sup>λ1</sup> − λ2t + λ2 − 1 are in bijection under the relation σ = 1 − t. Descartes’ rule of signs tells us that φ<sup>′</sup> has exactly one positive root besides t = 1. When λ2 > λ1, this root must be in (1, ∞) because otherwise we would get a contradiction to φ not having any roots in (0, 1]. Descartes’ rule also tells us there is exactly one negative root when λ1 is odd. This translates to φ having a root in (1, ∞) if and only if λ1 is odd. 

Proof of Proposition 4.2. Note that ψ(0) = ψ(1) = 0. We first claim that ψ is strictly increasing on (0, t<sup>∗</sup> ). In fact, we argue the stronger claim that ψ(t) > 0 for all t ∈ (0, 1). This claim is equivalent to showing that (<sup>1+(</sup> r<sup>rt−1)t</sup> )<sup>n</sup> > 1, which is equivalent to r<sup>t</sup> − (r − 1)t − 1 < 0. The function t �→ r<sup>t</sup> − (r − 1)t − 1 is convex and is zero-valued at t = 0 and t = 1. Therefore, by convexity, r<sup>t</sup> − (r − 1)t − 1 < 0 for all t ∈ (0, 1), and hence, we have ψ(t) > 0 for all t ∈ (0, 1). 

Since Dr,n ≤ maxt∈[0,1] ψ(t), ψ is strictly increasing on (0, t<sup>∗</sup> ), and ψ(1) = 0, the condition t<sup>∗</sup> ≥ (n − 1)/n implies that i = (n − 1) yields the maximum value in the formula for Dr,n. Now 

30

<!-- page 31 -->

where the last inequality uses nt<sup>∗∗</sup> ≤ n − 1 and r > 1. Finally, if t<sup>∗</sup> < (n − 1)/n < t<sup>∗∗</sup> , since t<sup>∗∗</sup> can nt<sup>∗∗</sup> n be arbitrarily close to 1, we can only bound r<sup>nt∗∗</sup> and r n−1 in above by r<sup>n</sup> and r n−1 , respectively, to obtain the last proposed bound on Dr,n. 

## References 

- [AGX17] Warren Adams, Akshay Gupte, and Yibo Xu. “An RLT approach for convexifying symmetric multilinear polynomials”. working paper. 2017. 

- [AKF83] F.A. Al-Khayyal and J.E. Falk. “Jointly constrained biconvex programming”. In: Mathematics of Operations Research 8.2 (1983), pp. 273–286. 

- [Bao+15] Xiaowei Bao, Aida Khajavirad, Nikolaos V Sahinidis, and Mohit Tawarmalani. “Global optimization of nonconvex problems with multilinear intermediates”. In: Mathematical Programming Computation 7.1 (2015), pp. 1–37. 

- [Bel+09] P. Belotti, J. Lee, L. Liberti, F. Margot, and A. W¨achter. “Branching and bounds tightening techniques for non-convex MINLP”. In: Optimization Methods and Software 24.4 (2009), pp. 597–634. 

- [BMN10] Pietro Belotti, Andrew J Miller, and Mahdi Namazifar. “Valid inequalities and convex hulls for multilinear functions”. In: Electronic Notes in Discrete Mathematics 36 (2010), pp. 805–812. 

- [Ben04] Harold P Benson. “Concave envelopes of monomial functions over rectangles”. In: Naval Research Logistics (NRL) 51.4 (2004), pp. 467–476. 

- [Bol+17] Natashia Boland, Santanu S Dey, Thomas Kalinowski, Marco Molinaro, and Fabian Rigterink. “Bounding the gap between the McCormick relaxation and the convex hull for bilinear functions”. In: Mathematical Programming 162 (2017), pp. 523–535. 

- [BD17] Christoph Buchheim and Claudia D’Ambrosio. “Monomial-wise optimal separable underestimators for mixed-integer polynomial optimization”. In: Journal of Global Optimization 67.4 (2017), pp. 759–786. 

- [BMW10] Christoph Buchheim, Dennis Michaels, and Robert Weismantel. “Integer programming subject to monomial constraints”. In: SIAM Journal on Optimization 20.6 (2010), pp. 3297–3311. 

- [Cra93] Yves Crama. “Concave extensions for nonlinear 0–1 maximization problems”. In: Mathematical Programming 61.1-3 (1993), pp. 53–60. 

- [CRH17] Yves Crama and Elisabeth Rodr´ıguez-Heck. “A class of valid inequalities for multilinear 0–1 optimization problems”. In: Discrete Optimization (2017). 

- [DS16] Evrim Dalkiran and Hanif D Sherali. “RLT-POS: Reformulation-Linearization Techniquebased optimization software for solving polynomial programming problems”. In: Mathematical Programming Computation (2016), pp. 1–39. 

31

<!-- page 32 -->

|[DKL10]|Etienne De Klerk and Monique Laurent. “Error bounds for some semidefinite program-<br>ming approaches to polynomial minimization on the hypercube”. In:SIAM Journal on<br>Optimization 20.6 (2010), pp. 3104–3120.|
|---|---|
|[DKLS15]|Etienne De Klerk, Monique Laurent, and Zhao Sun. “An error analysis for polynomial<br>optimization over the simplex based on the multivariate hypergeometric distribution”.<br>In: SIAM Journal on Optimization 25.3 (2015), pp. 1498–1514.|
|[DKLS16]|Etienne De Klerk, Monique Laurent, and Zhao Sun. “Convergence analysis for Lasserres<br>measure-based hierarchy of upper bounds for polynomial optimization”. In:Mathemat-<br>ical Programming (2016), pp. 1–30.|
|[DPK16]|Alberto Del Pia and Aida Khajavirad. “A polyhedral study of binary polynomial pro-<br>grams”. In: Mathematics of Operations Research (2016).|
|[DG15]|Santanu S. Dey and Akshay Gupte. “Analysis of MILP techniques for the pooling<br>problem”. In: Operations Research 63.2 (2015), pp. 412–427.|
|[Las01]|Jean B Lasserre. “Global optimization with polynomials and the problem of moments”.<br>In: SIAM Journal on Optimization 11.3 (2001), pp. 796–817.|
|[Las15]|Jean Bernard Lasserre. An Introduction to Polynomial and Semi-Algebraic Optimiza-<br>tion. Vol. 52. Cambridge University Press, 2015.|
|[Lau09]|Monique Laurent. “Sums of squares, moment matrices and optimization over polyno-<br>mials”. In: Emerging applications of algebraic geometry. Springer, 2009, pp. 157–270.|
|[LP03]|Leo Liberti and Constantinos C Pantelides. “Convex envelopes of monomials of odd<br>degree”. In: Journal of Global Optimization 25.2 (2003), pp. 157–168.|
|[Lin05]|Jeff Linderoth. “A simplicial branch-and-bound algorithm for solving quadratically con-<br>strained quadratic programs”. In: Mathematical Programming 103.2 (2005), pp. 251–<br>282.|
|[Loc16]|Marco Locatelli. “Polyhedral subdivisions and functional forms for the convex envelopes<br>of bilinear, fractional and other bivariate functions over general polytopes”. In:Journal<br>of Global Optimization Online First (2016). doi: 10.1007/s10898-016-0418-4.|
|[LS14]|Marco Locatelli and Fabio Schoen. “On convex envelopes for bivariate functions over<br>polytopes”. In: Mathematical Programming 144.1-2 (2014), pp. 65–91.|
|[LNL12]|J. Luedtke, M. Namazifar, and J. Linderoth. “Some Results on the Strength of Relax-<br>ations of Multilinear Functions”. In:Mathematical Programming 136.2 (2012), pp. 325–<br>351.|
|[McC76]|G.P. McCormick. “Computability of global solutions to factorable nonconvex programs:<br>Part I. Convex underestimating problems”. In:Mathematical Programming 10.1 (1976),<br>pp. 147–175.|
|[MF04]|C.A. Meyer and C.A. Floudas. “Trilinear monomials with mixed sign domains: Facets<br>of the convex and concave envelopes”. In: Journal of Global Optimization 29.2 (2004),<br>pp. 125–155.|
|[MF05]|C.A. Meyer and C.A. Floudas. “Convex envelopes for edge-concave functions”. In:<br>Mathematical Programming 103.2 (2005), pp. 207–224.|
|[MF14]|Ruth Misener and Christodoulos A Floudas. “ANTIGONE: algorithms for continu-<br>ous/integer global optimization of nonlinear equations”. In: Journal of Global Opti-<br>mization 59.2-3 (2014), pp. 503–526.|



32

<!-- page 33 -->

- [MSF15] Ruth Misener, James B Smadbeck, and Christodoulos A Floudas. “Dynamically generated cutting planes for mixed-integer quadratically constrained quadratic programs and their incorporation into GloMIQO 2”. In: Optimization Methods and Software 30.1 (2015), pp. 215–249. 

- [Pan97] Jong-Shi Pang. “Error bounds in mathematical programming”. In: Mathematical Programming 79.1-3 (1997), pp. 299–332. 

- [Rik97] A.D. Rikun. “A convex envelope formula for multilinear functions”. In: Journal of Global Optimization 10.4 (1997), pp. 425–437. 

- [RS01] Hong Seo Ryoo and Nikolaos V Sahinidis. “Analysis of bounds for multilinear functions”. In: Journal of Global Optimization 19.4 (2001), pp. 403–424. 

- [SDL12] Hanif D Sherali, Evrim Dalkiran, and Leo Liberti. “Reduced RLT representations for nonconvex polynomial programming problems”. In: Journal of Global Optimization 52.3 (2012), pp. 447–469. 

- [She97] H.D. Sherali. “Convex envelopes of multilinear functions over a unit hypercube and over special discrete sets”. In: Acta Mathematica Vietnamica 22.1 (1997), pp. 245–270. 

- [SL17] Emily Speakman and Jon Lee. “Quantifying Double McCormick”. In: Mathematics of Operations Research 42.4 (2017), pp. 1230–1253. 

- [TS02] M. Tawarmalani and N.V. Sahinidis. “Convex extensions and envelopes of lower semicontinuous functions”. In: Mathematical Programming 93.2 (2002), pp. 247–263. 

- [TS05] M. Tawarmalani and N.V. Sahinidis. “A polyhedral branch-and-cut approach to global optimization”. In: Mathematical Programming 103.2 (2005), pp. 225–249. 

- [TRX13] Mohit Tawarmalani, Jean-Philippe P Richard, and Chuanhui Xiong. “Explicit convex and concave envelopes through polyhedral subdivisions”. In: Mathematical Programming 138.1-2 (2013), pp. 531–577. 

33
