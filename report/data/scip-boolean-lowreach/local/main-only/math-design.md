# Exact Boolean quotient dynamic programming

This note derives the implemented algorithm independently of the prototype recurrence. It describes the mathematical contract; independent implementation review is recorded separately.

## Model admitted

There is one global, nonmodifiable, active, enabled, checked, enforced and nondeleted nonlinear ranged row

    L <= p(x) + a*z <= U,

where L <= U, a is +1 or -1, x consists of independent binary variables with their full [0,1] domains, and z is the sole continuous variable and sole nonzero objective variable. Its transformed objective coefficient c is +1 or -1. SCIP's transformed objective is minimized; objective offsets remain SCIP's responsibility. All other objective coefficients vanish.

Only polynomial operations are accepted: finite integral constants, sums, products, and integral powers from zero through four. Binary powers can be reduced using x_i^k=x_i for k>0. The continuous auxiliary cannot be reduced this way: every product of two nonconstant monomials involving z must be refused. Unsupported operators must be refused even beneath zero multipliers or powers zero; otherwise a canceled expression can retain an original logarithm/division domain restriction. All source variables must map to the inspected active variables.

Set side=U if c*a<0 and side=L otherwise. The relevant row implies

    c*z >= f(x) = c*a*(side-p(x)).

The selected side must be finite. Thus min f is a global objective lower bound independently of the auxiliary's own bounds. If x* minimizes f, z*=c*f(x*) is within z's live global bounds, and SCIP checks the complete witness, then it attains this bound. The other side of the ranged row follows from L<=U. Before publishing, independently re-evaluate f(x*) exactly and check the original witness. Publishing a lower or upper bound on z in the appropriate direction does not guess any individual binary fixing.

## Boolean polynomial to parity costs

Write f(x)=sum_M b_M product_{i in M} x_i, with integer b_M and degree d<=4. Choose D=2^d. Since x_i=(1-(-1)^x_i)/2,

    D*f(x) = sum_S w_S*(-1)^(XOR_{i in S} x_i),
    w_S = sum_{M containing S} b_M*2^(d-|M|)*(-1)^|S|.

Define C=sum_S w_S and A_S=-2*w_S for nonempty S. Then

    D*f(x)=C+sum_{S nonempty} A_S*(XOR_{i in S} x_i).

Terms with zero coefficients are removed. The implementation keeps D=2^d and does not apply a common-gcd normalization. The representation is complement invariant exactly when every nonzero odd-cardinality Walsh coefficient vanishes; refuse otherwise. Uniqueness follows from the linear independence of Walsh characters on the Boolean cube.

## One or two complement gauges

Choose g=2 if every retained S has even cardinality separately among even and odd variable positions. Otherwise choose g=1. For every residue r modulo g, each S has an even number of positions in that residue. Introduce

    y_i=x_i XOR x_{i+g},  0<=i<n-g.

Pair consecutive ordered S positions within each residue. For each pair l<u,

    x_l XOR x_u = XOR_{j=l,l+g,...,u-g} y_j.

XOR these chain intervals to obtain a transformed support T(S). Every original parity cost therefore equals its transformed y parity cost. Conversely, every y assignment extends to source x by setting the last g coordinates to zero and reconstructing backward with x_i=y_i XOR x_{i+g}. The 2^g choices of these final anchors give all members of a symmetry orbit and do not affect the objective. Hence minimizing in y is exactly equivalent to minimizing in x.

If every original support has inclusive span at most W, every nonempty transformed support has inclusive span at most W-g. The original W<=16 admission therefore bounds the transformed reach by 15 for g=1 or 14 for g=2. A constant parity polynomial needs no DP. Width-one costs may be processed using a width-two DP with zero padding.

## Local costs and exact transform

Assign each transformed parity term to its largest index t. Use a common window width w at least two and at least the inclusive span of every transformed support. Shift each support into the w-position window ending at t. Let a_t[M] be the sum of the assigned parity coefficients at mask M, and B_t=sum_M a_t[M]. A Walsh-Hadamard transform computes

    H_t[z]=sum_M a_t[M]*(-1)^parity(M & z).

The local cost is G_t[z]=(B_t-H_t[z])/2. Its numerator is even because each character is +1 or -1. This computes the parity table using w*2^w integer additions, without expanding a long y parity into a high-degree multilinear polynomial.

## Dynamic program and traceback

Before adding y_t, the state records the previous w-1 y bits, with zero padding for negative indices. Initialize only the all-zero state to finite cost. For each appended bit, add G_t for the full w-bit window, discard its oldest bit, and minimize over the two possible discarded predecessors. Store the selected predecessor bit for every reachable next state and stage. Every local term is added once, at its largest index; future terms depend on the past only through the retained state. Induction therefore proves that each state cost is the least cost among all prefixes giving that state. The minimum final-state cost plus C is the global numerator optimum.

The final state supplies the last w-1 y bits. Walking stored predecessor bits backward supplies earlier y bits. Reconstruct x with zero final anchors, then evaluate the original polynomial at this x. Require that its scaled value equals the DP numerator and that division by D has zero remainder. Integer source coefficients guarantee integrality mathematically; the divisibility check independently catches implementation errors.

## Arithmetic and work bounds

Let B=sum_M |b_M|. For d<=4, the uncombined Walsh coefficient absolute sum is at most 2^d*B. More specifically, C=D*b_empty because every nonconstant source monomial vanishes at x=0. A nonconstant monomial of degree r contributes at most 2*D*(1-2^(-r))*|b_M| to the nonempty parity coefficient absolute sum. Therefore |C|+sum|A_S| <= D*|b_empty|+2*D*sum_{M nonempty}|b_M| <= 2*D*B, which gives

    |C|+sum_S |A_S| <= 2^(d+1)*B.

With B<2^46 this is below 2^51. Combining terms cannot increase this bound. Every DP path and Walsh intermediate is bounded by the corresponding coefficient absolute sum. The local Walsh numerator has magnitude below 2^52. Signed 64-bit arithmetic therefore suffices after checked source extraction. Multiplication and addition during expression expansion must still be checked before performing a potentially overflowing signed operation; cap violations mean refusal, never clamping.

For m=n-g transformed variables, T parity terms and width w, the DP costs O(m*w*2^w+T*w) integer operations and O(m*2^(w-1)+2^w+T) storage including traceback. Explicit limits are needed on source expression nodes/depth, expansion operations, intermediate monomials, cached monomials, parity terms, window width, estimated DP operations and bytes. The implementation uses the conservative estimate m*2^w*(w+3), including both arithmetic outputs of each Walsh butterfly, local-table construction and DP transitions. Admission requires this estimate <=30,000,000 and DP arrays <=8 MiB. Thus the width and variable maxima do not imply every combination is admitted: a width-15, 120-variable route exceeds the operation cap and is refused.

## Independent small check executed

An independent Python implementation of the quotient transform, Walsh local tables, DP and traceback was run directly from the shell on 720 deterministic cases. The seed was 24360; n ranged from 2 through 10. Random supports had even size two or four and inclusive span at most six, with integer weights -20 through 20. Alternate trials retained only supports even in each parity residue. The set contained 306 one-gauge and 414 two-gauge cases, including empty/constant supports and padded width-one cases. For every case, both the DP value and reconstructed original source point agreed with exhaustive enumeration of all 2^n original assignments. This validates the derived recurrence on this finite panel; it is not a proof of source extraction or native publication correctness.

## Regression challenges

Committed tests should distinguish at least these observable contracts:

- One gauge: a cost on x0 XOR x1; two gauges: a cost on x0 XOR x2; mixed four-way cost on x0 XOR x1 XOR x2 XOR x3.
- Constant/canceled sources and width-one transformed costs.
- Negative weights and ties; the returned source witness must attain the exact reported optimum.
- Both minimization and maximization, both auxiliary coefficient signs, nonzero row sides and objective offsets.
- A ranged row whose unused side is inconsistent, finite auxiliary bounds that exclude the unrestricted minimizer, and additional constraints.
- A source with an odd Walsh coefficient, a fractional coefficient, degree above four, excessive reach, and expansion/arithmetic caps.
- An unsupported-domain expression multiplied by zero or raised to zero.
- z*z or z*x terms; continuous variables must never acquire Boolean idempotence.
- Exact small random instances against exhaustive source enumeration.
- Feature-off baseline equivalence, and refusal preserving the ordinary solver answer.

## Publication contract retained from b056113e71052358c3950b30ba12d7ac83f466c3

The bound is derived freshly from the live transformed row. It is an implied bound on the live variable contribution c*z, with SCIP owning the objective offset. It is not a reused original-source optimum or a Boolean fixing. Added restrictions cannot invalidate that row-based lower bound, but they can invalidate a minimizing point of the unconstrained binary box. Incumbent publication therefore has a separate feasibility contract.

The current and original variable counts must agree, and there must be no retained fixed or aggregated owner of any origin, including transformed-only owners (SCIPgetNFixedVars must be zero). The implementation refuses any native clique and any original domain hole. Every current variable, including the continuous objective carrier, is scanned for implications, variable lower/upper bounds, and global/local holes; any such restriction refuses this deliberately bounded source. These stores are not all inspected by SCIPcheckSol. A reconstructed point must additionally pass both the complete current SCIPcheckSol and SCIPcheckSolOrig before SCIPtrySolFree. NeedsCons=FALSE handlers and counting mode are exercised by committed checks. The original-point check validates the incumbent; it does not supply the mathematical bound authority. No original/live canonical-polynomial equality is required for the live-row inequality.

Source traversal and cached-copy work, kernel source-term phases, DP stages and Walsh strides poll the solve stop condition. The callback also checks before point creation, between feasibility checks, before point submission, and immediately after SCIPtrySolFree before bound tightening. An interrupted source/kernel computation returns no exact result or new bound. If solution submission itself raises the stop condition, a validated incumbent may already have been stored; the callback then returns without tightening the carrier bound. Raw solution ownership is released on every checker/stop refusal; SCIPtrySolFree owns and frees the submitted solution. This is cooperative cancellation, not preemption inside an individual library call.

The confirmed old be1b1b90 defect affected the incumbent, rather than this live-row bound derivation: legal earlier presolvers replaced explicit relationships with equivalent native cliques or carrier implications/VLBs/VUBs, whose omitted checks allowed an invalid attainer to be stored. The corrected guards and original-point check refuse those states. A bounded multiaggregated original owner is separately covered by a legal public-API regression.

The live proof row must remain active, enabled, checked, enforced, global, nonmodifiable and nondeleted at entry. Merely remaining in SCIPgetConss is insufficient: a legal disabled or optional row is not an imposed inequality. The committed row-lifecycle regression covers unchecked-only and unenforced-only rows and the concrete disabled-row counterexample.

The concrete row-lifecycle counterexample retained one nonlinear row object but disabled its transformed owner after making it unchecked and unenforced. With z in [-10,10], OFF proved optimum -10 while the former ON path used the absent row and returned -1. The corrected path declines this row and agrees with OFF at -10; the bound theorem applies only to an imposed live inequality.

The solve contract is one static mathematical problem. Semantics-preserving presolve transformations are supported and motivated the native-store regressions. Arbitrary model-changing callbacks during solution publication are outside that contract; the feature does not make a concurrent or transaction-isolation claim.

## Main-instance deployment at 96437b4f9dcb5e05418536c51bac909112791655

The mathematical theorem and exact kernel above are unchanged. Before recognition, the enabled callback now refuses a private copied-plugin marker or positive public sub-SCIP depth. Normal inclusion initializes the marker false; COPY marks the new target true, and parameter copying cannot reset this non-parameter field. Public problem-copy APIs separately set target depth to source depth plus one. The disabled callback still returns before either new guard. The supported ownership contract and three eligible copy regressions are documented in policy.md. This does not claim recognition of an external manual clone that uses neither copy callbacks nor public depth metadata.

First decision run 40526279754 remains retained as the used initial measurement of b056. No on judgement is made before the one repeat measuring this main-only deployment policy. The revision does not identify the causes of the three borderline losses and does not withdraw the old mathematical/code approval.
