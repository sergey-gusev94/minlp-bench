# JC03 independent mathematical development

Author: `/root/derive`, inherited GPT gpt-6.1-sol. This is development, not an independent final review. All mathematical claims below have been reconstructed from their displayed formulas. Existing source acceptances are antecedent evidence, not reviews of this new packet. No solver source, build, branch, report registry, legacy notes, or experiment was changed.

## 1. Authority and definitions

A unit-box star has center `t` and physical leaves `y_i`. Its retained coordinates are means `p=E(t),m_i=E(y_i)`, squares `u=E(t²),Q_i=E(y_i²)`, and products `V_i=E(ty_i)`. `K_n` is the convex hull of these atom vectors, including their exact squares. `H_n=K_n+D_+` adds independent nonnegative rays only in the square coordinates. A rational query is any vector of these coordinates; it need not belong to either set.

The family is supplied by a rational copositive book

`h(r,s,z)=a r²+2b rs+c s²+Σ[d_j z_j²+2(e_j r+f_j s)z_j]`, with fixed role count four and `d_j>0`.

Copositivity means `h>=0` on the whole nonnegative orthant. Its constructor cannot infer this from positive diagonals. A separately proved fixed form or family is required. Copositivity implies `a,c>=0`.

For complementary hubs substitute `r=alpha(1-t),s=beta t,z_j=gamma_j ell_j`, with all scales nonnegative and `ell_j` equal to `y_i` or `1-y_i`. Repeated physical indices are allowed. There are no interrole products, so the expansion needs no leaf-leaf carriers even when roles repeat. The physical leaf-square coefficient is the sum of `d_j gamma_j²` over that physical index and remains nonnegative after literal complementation. The center-square coefficient is `kappa=a alpha²-2b alpha beta+c beta²`. Consequently every scale gives a `K_n` row; precisely the subfamily with `kappa>=0` gives rows valid for arbitrary square slack in `H_n`. In particular `b<=0` makes every scale legal.

For constant first hub substitute `r=alpha,s=beta t`; the center-square coefficient is `c beta²>=0`, so every scale is epigraph-valid for every copositive book. These two families are separate. No equivalence of their diagonal scalings is needed or asserted.

## 2. Five-cell proof for the seed

The requested seed has `(a,b,c)=(7,-5/2,1)` and roles

`(d,e,f)=(1,-1/2,1/2),(3,-9/2,3/2),(3,3,-3/2),(1,2,-1/2)`.

At fixed hubs the strict leaf minimizer is `z_j=max(0,-(e_j r+f_j s))/d_j`. For `r>0`, put `v=s/r`. The minimizing leaves divided by `r` are `(1-v)_+/2,(3-v)_+/2,(v-2)_+/2,(v-4)_+/2`. Substitution gives

- `0` on `[0,1]`;
- `(v-1)²/4` on `[1,2]`;
- `(-2v²+10v-11)/4` on `[2,3]`;
- `(v-4)²/4` on `[3,4]`;
- `0` on `[4,infinity)`.

The middle piece is concave, with value `1/4` at both endpoints. Every piece is nonnegative. At `r=0`, direct completion gives `z1²+s z1+3z2²+3s z2+3(z3-s/2)²+(z4-s/2)²`; hence the proof includes the missing hub boundary. At `r=s=0` only positive leaf squares remain. This is an independent elementary global proof and uses no non-SPN, all-power SOS, or finite-lift claim.

With scales `(alpha,beta,gamma)=(1,1,1,2,2,1)` the bounded row is

`q=7-19t+13t²+y1²+12y2²+12y3²+y4²+(2t-1)y1+(24t-18)y2+(12-18t)y3+(4-5t)y4`.

It has maximum coefficient magnitude 24 and monomial coefficient L1 norm 149 including the constant. The bounded leaf responses stay inside the box and its zero center bands are `[0,1/2]` and `[4/5,1]`. This is the exact modest-coefficient source witness, not solver activation or timing evidence.

## 3. Substantial extension: rational interlacing four-threshold family

This development gives a larger proved form family without a generic copositivity oracle. Let rational thresholds satisfy `0<a0<b0<c0<d0`, and let `W>0` be rational. Define

`delta=(b0-a0)+(d0-c0)`,

`mu=(b0*d0-a0*c0)/delta`,

`w1=W(c0-mu)/(c0-a0)`, `w2=W(mu-a0)/(c0-a0)`,

`v1=W(d0-mu)/(d0-b0)`, `v2=W(mu-b0)/(d0-b0)`.

Since `mu-b0=(b0-a0)(c0-b0)/delta>0` and `c0-mu=(d0-c0)(c0-b0)/delta>0`, all weights are positive. They satisfy

`w1+w2=v1+v2=W`,

`w1*a0+w2*c0=v1*b0+v2*d0=W*mu`,

`w1*a0²+w2*c0²=v1*b0²+v2*d0²`.

For the final identity, divide by W and observe that the variances around their common mean are `(mu-a0)(c0-mu)` and `(mu-b0)(d0-mu)`. Their difference is `mu(a0+c0-b0-d0)+b0*d0-a0*c0=0` by the formula for mu.

Thus the positive definite hub form

`H(r,s)=w1(a0 r-s)²+w2(c0 r-s)²=v1(s-b0 r)²+v2(s-d0 r)²`

has rational coefficients `(K,-2W*mu,W)` in the monomial basis `(r²,rs,s²)` and negative mixed coefficient. Positive definiteness follows from two positive weights and the independent linear forms with distinct thresholds.

Define

`h_new=H(r,s)+w1[z1²-2(a0 r-s)z1]+w2[z2²-2(c0 r-s)z2]+v1[z3²-2(s-b0 r)z3]+v2[z4²-2(s-d0 r)z4]`.

All role-square coefficients are positive and all coefficients rational. Eliminating the leaves at `r>0`, `v=s/r`, gives exactly

- `0` for `0<=v<=a0`;
- `w1(v-a0)²` for `a0<=v<=b0`;
- `w1(v-a0)²-v1(v-b0)²` for `b0<=v<=c0`;
- `v2(v-d0)²` for `c0<=v<=d0`;
- `0` for `v>=d0`.

The middle coefficient is negative: `v1/w1=(d0-a0)(c0-a0)/[(d0-b0)(c0-b0)]>1`, since the numerator minus denominator equals `(b0-a0)(d0+c0-a0-b0)>0`. At `v=b0` the middle value is `w1(b0-a0)²>0`; at `v=c0` the alternative H decomposition gives `v2(c0-d0)²>0`. Concavity proves nonnegativity throughout. The boundary `r=0` follows from the right completion described below. Hence `h_new` is copositive.

The exact seed mapping is `a0,b0,c0,d0=1,2,3,4`, `W=1`, weights `(1/4,3/4,3/4,1/4)`, and `h_seed(r,s,z)=h_new(r,s,2z)`. Its hub form is exactly `7r²-5rs+s²`; there is no factor-four ambiguity.

This is more than a reparameterization by diagonal scales. Positive diagonal hub scaling multiplies every activation ratio by the same constant; swapping hubs reverses reciprocal ratios. Leaf diagonal scaling does not change a role's activation ratio. The ordered cross ratio `(c0-a0)(d0-b0)/[(b0-a0)(d0-c0)]` is invariant under these operations. It is 4 for `(1,2,3,4)` and 9 for `(1,2,4,5)`. Thus the latter is not a diagonally scaled seed form. This does NOT prove nonredundancy of its resulting inequalities over the entire seed-row cone, improved efficacy, or speed benefit.

Every fixed rational tuple has the same constant-time embedding repricer and near-linear all-embedding theorem. A finite menu or bounded rational parameter proposal therefore extends the safe scoped method with no new carrier types. Complete optimization over all threshold tuples is NOT established. Threshold collisions, zero/negative W, and nonpositive first thresholds are outside the strict family contract and are explicitly refused by the checker. Their limits do not invalidate the strict theorem, but no claimed separation completeness includes those limits. Treat choosing useful tuples as unmeasured discovery work, not a new mandatory production subsystem.

## 4. Extended exact-leaf-hull redundancy screen

The four-threshold family inherits a useful negative gate. Complete either pair:

`h_new=w1[z1-(a0 r-s)]²+w2[z2-(c0 r-s)]²+v1[z3²-2(s-b0 r)z3]+v2[z4²-2(s-d0 r)z4]`,

and symmetrically

`h_new=w1[z1²-2(a0 r-s)z1]+w2[z2²-2(c0 r-s)z2]+v1[z3-(s-b0 r)]²+v2[z4-(s-d0 r)]²`.

For `r>=0>=s`, the nonsquare terms in the first identity are nonnegative. For `s>=0>=r`, those in the second are nonnegative, because all thresholds are positive. Together with copositivity this proves `h_new>=0` whenever leaves are nonnegative and at least one hub is nonnegative.

In either complementary-hub or constant-first-hub specialization, at least one hub is nonnegative for every REAL center value. Thus every resulting row `f(t,y)=A t²+B(y)t+C(y)` is nonnegative for all real t and every box leaf point. If `A>0`, complete the center square:

`f=A[t+B(y)/(2A)]² + P(y)`, `P=C-B²/(4A)>=0` on the leaf box.

One shared PSD matrix makes the affine-square evaluation nonnegative. An exact FULL quadratic graph hull on the selected at most four physical leaves makes the P evaluation nonnegative, using its own true leaf law. No law gluing to the center is required. If A=0, all-real nonnegativity forces the affine B identically zero and the row is leaf-only. For complementary hubs, A is positive unless both hub scales are zero; for constant hubs it is `W beta²`, and beta zero makes the row center-independent. Literal complements, repeated roles, center reversal, and upward observed-square slack preserve the proof.

Therefore the expanded family cannot strengthen this selected-leaf-hull-plus-shared-PSD baseline. Full Shor/RLT plus all exact three-variable hulls is weaker and the seed has a certified gap there. The selected leaf hull must contain every physical leaf used by a row; an unrelated exact hull is insufficient. This is a consequence for the proved four-threshold family, not every copositive book.

## 5. Fixed embedding: exact clipping and all degeneracies

For complementary hubs let `Hrr=1-2p+u,Hrs=p-u,Hss=u`. A positive literal has `(A,B,D)=(m-V,V,Q)` and its complement has `(1-p-m+V,p-V,1-2m+Q)`. Evaluation is

`a Hrr alpha²+2b Hrs alpha beta+c Hss beta²+Σ[d_j D_j gamma_j²+2gamma_j(e_j alpha A_j+f_j beta B_j)]`.

For constant hubs replace `(Hrr,Hrs,Hss)` by `(1,p,u)` and A by `m` or `1-m`; B,D formulas are unchanged.

If D<0, one role with zero hubs and unit leaf scale yields a valid violated square row. If D=0 and either endpoint coupling `eA` or `fB` is negative, choose that hub endpoint. With hub cost C<0 its hub-only row suffices; otherwise `gamma=(C+1)/(-2L)` gives value -1. These endpoints are legal even in the generic epigraph family. If D=0 and both endpoint couplings are nonnegative, that role-literal pair can be assigned zero scale and ignored. The same tests apply to complements.

After these screens positive D permits exact elimination `gamma=max(0,-L)/(dD)`. When both hubs vanish every remaining term is nonnegative. Otherwise homogeneity normalizes `(alpha,beta)=(1-x,x)`, including x=0 and x=1; no infinite scale ratio is lost. Each role's affine `L=e A+(fB-eA)x` has at most one rational interior zero. Group equal roots and discard constant/identically-zero couplings. On at most five cells the reduced objective is a rational quadratic. Evaluate each distinct knot and each in-cell vertex with positive curvature. Linear, concave, and flat cells need only endpoints. There are at most six knots and five vertices, eleven DISTINCT candidates; a program may revisit shared endpoints. Any negative candidate yields rational exact scales with polynomial input-bit length.

For a fixed role count this is constant rational arithmetic, storage and output size, with polynomial bit work. For m roles it is O(m log m) sorting plus O(m) updates and candidates, O(m) words, and polynomial full-input bit work. This is exact repricing of ONE embedding, not complete discovery of all embeddings.

## 6. Global repeated-embedding separation

At fixed x, independent roles select independently because there are no interrole cross terms. For each role and eligible literal define the line

`lambda_ji(x)=[-e_j A_i+(e_j A_i-f_j B_i)x]/sqrt(D_i)`.

Include the zero line. Its upper envelope E_j is nonnegative. The exact minimum over all embeddings and leaf scales is

`F(x)=a Hrr(1-x)²+2b Hrs x(1-x)+c Hss x²-Σ E_j(x)²/d_j`.

Choosing the maximum absolute score would be wrong; positive L forces zero scale. Repeated assignments are essential to this independent optimization. There are N=n or 2n candidate literals.

Sort lines by normalized slope, retain the greatest normalized intercept per tied slope, and build the standard monotone intersection stack. Each line is pushed and popped once. Fixed literal-index tie rules resolve identical lines. At concurrent intersections remove pieces visible only at a point; the envelope value remains continuous. Each role diagram has O(N) pieces. Merge its event lists with endpoints and any epigraph curvature-domain roots. On each merged cell all winners are fixed, and squaring their lines cancels the square-root denominator, giving a rational quadratic. Check endpoints and admissible convex vertices, including isolated legal boundary points. This decides negativity exactly on the specified legal domain.

For generic complementary-hub epigraph rows legal x satisfy `a(1-x)²-2b x(1-x)+c x²>=0`. For compact graphs all x are legal. For the seed and new threshold family b<0, so every x is legal. The constant-first-hub family has no extra curvature restriction for any copositive book.

Every line intersection is in a quadratic field. Slopes/intercepts are compared by signs followed by rational squared-magnitude comparisons. A crossing has form `A+B sqrt(D)` after rationalization. If the rationalizing norm vanishes the root is a rational square and the original nonzero-denominator expression gives a rational result; factorization is unnecessary. Comparing crossings reduces to `sign(A+B sqrt(D)+C sqrt(E))`. First get `sign(X)` for `X=A+B sqrt(D)` by a sign-aware one-radical test. If X and `C sqrt(E)` have opposite signs, compare `X²-C²E=(A²+B²D-C²E)+2AB sqrt(D)` and multiply its sign by `sign(X)`. This uses a fixed number of rational operations. A cell polynomial at one event stays in that event's quadratic field. No cumulative multiradical field or sum-of-square-roots oracle appears.

Thus for fixed role count global decision uses O(n log n) exact rational/index operations and O(n) rational words. All intermediate operands arise through fixed-depth formulas in a bounded number of input leaves and four winner contributions, giving polynomial full-input bit lengths and total bit work. It is not near-linear BIT time or wall-clock prediction. A certificate uses at most four indices, their literal flags, scales, and O(1) row entries; index encoding contributes O(log n) bits.

For compact mode, b<=0 epigraph mode, and all constant-hub modes, rational recovery follows by fixing winners from a negative algebraic point and running the fixed embedding repricer. Its unrestricted x domain stays legal in these modes. This avoids any rational approximation of radical events and costs only constant additional rational operations. Generic b>0 restricted epigraph mode in the accepted source may return an algebraic row; unrestricted fixed repricing there can leave the legal set.

## 7. Optional generic rational recovery improvement

There is an existence extension beyond the accepted source's generic b>0 output. Its legal curvature polynomial is strictly convex, with nonnegative endpoint values, because a,c>=0 and its leading coefficient is a+2b+c>0. Its nonnegative set on [0,1] consists of endpoint intervals, possibly rational singleton endpoints. It has no isolated irrational legal point. If an exact legal algebraic point yields strict negativity for fixed assignments, continuity gives nearby negative rational points on its legal side. Rational endpoints and rational interior vertices are already directly recoverable.

A constructive option is to bisect the quadratic boundary from its legal side, testing the rational fixed-assignment objective and curvature exactly until both conditions hold. Fixed-degree root separation bounds imply polynomial input-bit precision suffices: clear denominators of the two rational quadratics; any distinct roots or endpoint are separated by 2^-poly(B), where B bounds their integer coefficient bit lengths. On the resulting root-separated interval all required signs are fixed and a rational dyadic sample exists at polynomial precision. A common root is harmless because strict negativity excludes the objective's zero there. Endpoint singletons are rational. This yields polynomial BIT work and rational output for generic b>0, but adds bit-dependent bisection work; it does not prove the accepted O(n log n) RATIONAL-OPERATION recovery count. It is outside the practical negative-b family and should be deferred unless a useful positive-b form needs it. Do not silently strengthen the source theorem's operation count.

## 8. Distinctness and baseline authority

Every row is valid with repeated physical roles on arbitrary queries. Exact restriction to four DISTINCT leaves requires care. Accepted R15 is a separate nontrivial antecedent: on a star with at most three physical leaves, a full SHARED PSD moment matrix plus every box RLT inequality, including hidden leaf-leaf entries and diagonal caps before observed square slack, has exactly the retained compact star projection. Adding nonnegative square rays gives its epigraph projection. This is stronger than independent edge pages or selected PSD minors and does not assert a law preserving the hidden completion.

Under that promise, a violated four-role row cannot use fewer than four physical leaves, because its expansion would be a valid inequality of the corresponding exact at-most-three-leaf hull. The same holds for mixed literals of one leaf, center reversal, and the rational recovered row. Therefore the repeated-role separator is complete for distinct four-leaf embeddings ON THAT PROMISE. Its O(n) input inspection does not verify the dense completion. On arbitrary queries it may return fewer than four indices and does not solve the restricted distinct-only problem. The four-threshold extension changes no part of this deduction.

R15 is credited as an accepted antecedent; this development has inspected its definitions, boundary reduction and square-graph implication, but has not reconstructed its entire long positive-square classification into a new independent theorem. The core JC03 separator and its validity do not depend on R15. If a fully self-contained report excludes the R15 proof, mark this extra distinctness corollary expressly conditional on its stated accepted theorem rather than implying a new proof of R15.

## 9. Improvement dispositions and implementation relevance

- Adopted mathematically: all-scale fixed repricing, zero/negative-square handling, useful leaf/center complements, both hub families, exact directed export, and the proved four-threshold extension. These require no new carrier types.
- Adopted as safe scoped alternative: bounded proposal plus independently exact rational repricing. A float proposer selects indices, literals, scales/threshold tuple suggestions only; it has no row authority. Repricing starts from actual stored dyadic coordinates and validated rational form parameters. Budgets/refusal affect coverage, never validity.
- Supported but deferred in the first production scope: complete radical-envelope discovery. It is justified when missed embeddings or high bounded-discovery cost is concretely diagnosed; fixed repricing is much simpler when four-role proposals suffice.
- Deferred: generic b>0 rational recovery improvement above; practical proved forms have b<0 and do not need it.
- Deferred/open: complete optimization over all rational threshold tuples, selection of an efficacy-optimal form, cone dominance, arbitrary-book generation, complete star-hull membership, and speed benefit. No proof/cost/compatibility rationale justifies asserting these.
- Dominated for fixed embeddings: generic 63-simplex-support enumeration; leaf elimination gives five scalar pieces and handles degeneracies directly.
- No gain available under exact selected four-leaf FULL quadratic hull plus shared PSD: center-completion screen proves all proposed threshold-family rows redundant there. All-binary tree-pair hulls likewise already enforce every box-valid retained star row.
- Neither faster fixed support evaluation nor a stronger abstract relaxation proves whole-solver benefit. The plausible mechanism is to cut moment points inconsistent across several nonbinary leaves using existing squares and center-leaf products, without adding leaf-leaf columns, potentially reducing branching/re-solving. Admission frequency, activation, LP overhead, and net finishes remain unmeasured.

A bounded grid cannot be called complete: continuous rational quadratics can have negative intervals arbitrarily narrow between its sample points. For example the copositive hub square `(r-s)²`, with query `p=1-x0,u=p²-epsilon`, has normalized hub evaluation `(x-x0)²-epsilon`; choose rational x0 off the finite grid and epsilon smaller than every sampled squared distance. This is an arbitrary-query illustration, not a full-baseline gap. Exact repricing of a proposed embedding repairs scale-grid misses FOR THAT EMBEDDING, but it cannot discover a missing physical embedding or missing threshold tuple. Neither no proposal nor no family row certifies hull membership.

The source affine normalization of physical variables requires finite scope-correct bounds and positive widths. Fixed coordinates must be eliminated or refused. Graph carriers need exact polynomial identity to normalized squares/products. Original/global bounds give global rows; local bounds give local rows whose ownership and lifetime must follow the node. Upward square slack is legal only with the proved signs. Missing products, implicit auxiliary affine expressions, or unvalidated substitutions must cause refusal, not invented columns or authority.

For exact row `a.z>=b` and stored coefficients a', finite coordinate bounds give a valid exported RHS `b'<=b+min_box (a'-a).z`. Use directed rounding in both multiplication/summation and RHS conversion, account for normalized-to-original expansion, and recheck exported efficacy. If an epigraph square has no finite upper bound and a conversion error has a negative coefficient, this box reserve is unbounded below: preserve a safe coefficient direction, use a finite genuine carrier bound, or refuse. Solver feasibility tolerance does not prove row validity. Cap exact-bit work, coefficient spread, row length, proposals and accepted rows; interrupted work publishes nothing.

## 10. Exact checks and source identities

Command actually run:

`python3 -B /home/sgusev/work/minlp-theory-speed-20261030/theory/jc03-book-star/development/family_check.py`

Result: PASS; 72 exact strict-family fixtures, seven domain refusals, exact seed mapping `W=1,new raw roles=2*old raw roles`, cross ratios 4 and 9. The checker uses only standard-library Fractions and polynomial coefficient identities. Finite fixtures guard formulas and refusal boundaries; the quantified proof is Sections 3–4. No run-time comparison or production test is claimed.

All following paths are relative to `/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/`. Full SHA256 values were recomputed directly from current bytes:

| Path | SHA256 |
|---|---|
| `directions/nearlinear-book-cut-separation/note.md` | `2e886af62342b4d9820b95f038490322c4514192e5cc1ded69f57b570cd95986` |
| `directions/nearlinear-book-cut-separation/algorithm.py` | `66f487e6f789f927a75a290d780ec678f114834e1711578e144517c08469cbf3` |
| `directions/nearlinear-book-cut-separation/check.py` | `46f833ea24a5e812c1f455925e7f026dde7907a540b832e5e222d4c51928230e` |
| `directions/positive-star-followup/note.md` | `5e802c9d72ccc3c1424699916852759de9049d86c09fca9bcfad2e415b627052` |
| `directions/book6-cone-structure/report.md` | `aae1f6b3fc9eabc0fd39b2b77ed6ce2b8db85d211860e7666e8aec9e5c700a98` |
| `directions/book6-cone-structure/rational-certificate.json` | `1e565778343b28f8015d3e313043a2eeb307d25b8f21c3af1151a71da7c8a508` |
| `directions/star4-flat-band-obstruction/note.md` | `bb2b56817a31a400e5a5f807dfc17dc1a0d8a23b8ce20a539d25c50a82b104b7` |
| `directions/star3-cheaper-exactness/note.md` | `c81b3c29351f4edf356f66ddf701c8f3dffb8f3850dcabf683c188cc342f3960` |
| `directions/star3-square-graph-followup/note.md` | `1d540afacea89ab019531b1eb3494a437d7c2e948a6d1081d730add35a19b6d0` |
| `directions/star4-four-local-boundary/report.md` | `30e139f1f7b64016926d006da1b1ea0403936ceede76eeb6b61d59445616c4dc` |
| `parent-checks/nearlinear-book-acceptance/acceptance.json` | `bf0a47151e773a11e4513dc1b082eca5596ff8414b33b89bdb674dd53c781cf1` |
| `parent-checks/star3-shor-acceptance/acceptance.json` | `4a2f6837584fc697fa0179d40653803cbdf12f51a964009f417b4f99a9fb9143` |
| `parent-checks/star4-flat-band-acceptance/acceptance.json` | `204af9cb458dab6f177100771168d0e027b90a12de82af81d18f8a14a738ce1e` |
| `parent-checks/book-family-four-local-acceptance/acceptance.json` | `611e3104e7da4bcf7ab8358823b6e844ecfd1b6381e1be7632a947742c5ae405` |

Current nearlinear acceptance is all-scale/repeated-role pricing; b<=0 epigraph/compact rational recovery; generic b>0 restricted-domain algebraic output; promise-only distinctness; constant-hub corollary without a prototype interface. Current flat-band acceptance includes the exact modest-coefficient strong-baseline witness and its fifty tetrahedral blocks. Current four-local acceptance proves the fixed seed's whole-scale selected-leaf-hull redundancy screen; Section 4 newly extends it to the proved interlacing family. Source-reported all-power/nonlift claims are not needed for this packet's separator or improvement and are not being used to infer speed or a stronger algorithm.

The antecedents use scalar quadratic elimination, ordinary upper-envelope stacks, sign-aware bounded-degree radical comparisons, and established CP4=DNN4 local certificates. These classical ingredients deserve credit. Existing source acceptance pins current file bytes, including mostly untracked notes; a notes HEAD commit does not reproduce those bytes. Final packet reviewers must read the entire report, assumptions, checker and these relevant antecedent scopes afresh. Root report integration/build/readback and solver-specific implementation gates remain separate and incomplete.
