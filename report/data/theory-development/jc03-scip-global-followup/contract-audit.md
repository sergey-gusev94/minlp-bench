# Development contract audit

The accepted exact envelope algorithm is a practical basis for this diagnostic, provided the constant-hub branch is implemented explicitly and every cache query is given its actual finite coverage scope. This memo is development work by `/root/contract_audit`, inherited GPT `gpt-6.1-sol`; it is not either required final independent review. No solver, build, workflow, PR or checkout operation was run. All writes are this memo and `contract-identities.json` in the new disjoint output directory.

I read the entire current JC03 theory through inherited context, the original near-linear note, algorithm and checker, the original positive-star note and both parent revision addenda, the entire selected-four-leaf family-screen report, the relevant exact acceptance receipts, the frozen JC03 whole reviews, and its algorithm/witness development memos. Unrelated all-power and finite-lift claims are not inputs to pricing and are not reaccepted here. The accompanying machine identity check independently matches all 66 source-file entries and all six acceptance receipts captured in the JC03 source receipt.

## Accepted identities and precise scope

The original note root below is `/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/`. Its repository HEAD does not reproduce the mostly untracked files; current exact bytes are the identities.

| Source | SHA256 | Relevant authority |
| --- | --- | --- |
| `directions/nearlinear-book-cut-separation/note.md` | `2e886af62342b4d9820b95f038490322c4514192e5cc1ded69f57b570cd95986` | Complete repeated-role fixed-form pricing, exact radicals, qualified recovery and costs |
| `directions/nearlinear-book-cut-separation/algorithm.py` | `66f487e6f789f927a75a290d780ec678f114834e1711578e144517c08469cbf3` | Actual complementary-hub prototype |
| `directions/nearlinear-book-cut-separation/check.py` | `46f833ea24a5e812c1f455925e7f026dde7907a540b832e5e222d4c51928230e` | Exhaustive and degeneracy author tests, not whole proof |
| `parent-checks/nearlinear-book-acceptance/acceptance.json` | `bf0a47151e773a11e4513dc1b082eca5596ff8414b33b89bdb674dd53c781cf1` | ACCEPTED entire theorem and actual code, two other whole reviews |
| `directions/positive-star-followup/note.md` | `5e802c9d72ccc3c1424699916852759de9049d86c09fca9bcfad2e415b627052` | Proposition 4 fixed-assignment rational clipping |
| `parent-checks/star3-shor-acceptance/acceptance.json` | `4a2f6837584fc697fa0179d40653803cbdf12f51a964009f417b4f99a9fb9143` | R15 shared completion promise only |
| `parent-checks/book-family-four-local-acceptance/acceptance.json` | `611e3104e7da4bcf7ab8358823b6e844ecfd1b6381e1be7632a947742c5ae405` | Entire fixed two-band family implied by PSD plus exact selected-leaf hull |
| `parent-checks/star4-flat-band-acceptance/acceptance.json` | `204af9cb458dab6f177100771168d0e027b90a12de82af81d18f8a14a738ce1e` | Accepted modest two-band row and strong-baseline witness |
| `directions/book6-cone-structure/rational-certificate.json` | `1e565778343b28f8015d3e313043a2eeb307d25b8f21c3af1151a71da7c8a508` | Exact shared matrix and fifty triple blocks |

The old positive-star `REVISION-parent-r2.md` clarifies zero/constant couplings create no breakpoint; `REVISION-parent-r3.md` records final note identity and the stale original checksum. Its then-open three-leaf hull status is historical, superseded only by the separate R15 acceptance. Near-linear and four-local author notes likewise retain provisional historical headers; the later exact acceptance receipts establish their current scopes. Neither an administrative closeout nor this memo is a mathematical-review vote.

## Complete diagnostic contract

Use only the four proved movable-band threshold forms with W=1: `(1,2,3,4)`, `(1,2,4,5)`, `(1,3,4,6)` and the Discopt extra `(1,2,4,6)`. Strict `0<A<B<C<D` gives positive role diagonals and `b=-W*mu<0`. The accepted JC03 report proves this entire parameterization, including both hub boundaries, rather than delegating copositivity to a constructor. General user-supplied books need a separate copositivity certificate and are unnecessary here.

For each fixed form and center orientation, price the two distinct families separately. Allow repeated physical roles and both literals. Do not claim arbitrary-query distinct-only optimization: independent-role envelopes rely on repetition. The shared full Shor/RLT promise is not supplied by individual scalar, edge or covariance screens. It is needed only to deduce automatic four-leaf distinctness, never for validity of a returned repeated row.

Complementary hubs use `Hrr=1-2p+u`, `Hrs=p-u`, `Hss=u`; literals use `(A,B,D)=(m-V,V,Q)` and `(1-p-m+V,p-V,1-2m+Q)`. Constant hubs use `(Hrr,Hrs,Hss)=(1,p,u)` and replace A by `m` or `1-m`, leaving B,D unchanged. Center reversal maps `(p,u,V)` to `(1-p,1-2p+u,m-V)` before constructing literals. These are exact rational formulas on stored queries, including infeasible queries.

The original prototype implements only complementary hubs. Its `Query.literals`, `hub_poly`, `scaled_evaluation` and `Cut.row` are family-specific. Its radical comparison, upper-envelope stack and merged-cell machinery can be reused. A constant-hub flag affecting only `hub_poly` would be incomplete.

Before envelope division, handle each literal D exactly. If D<0, a one-role square row is negative with both hubs zero. If D=0 and `e*A<0` or `f*B<0`, choose that hub endpoint. Its cost C<0 gives a hub-only row; otherwise gamma=`(C+1)/(-2L)` gives value -1. Both endpoint curvatures are legal. If neither endpoint coupling is negative for any role, that literal contributes no improving direction and can be discarded. Refusal is also sound but must change the coverage to UNKNOWN, never complete no-cut. Tiny positive D is still positive; any numerical floor is a refusal policy, not zero handling.

After these screens, all useful D>0. Hubs zero cannot give a remaining negative direction. Normalize alpha=1-x, beta=x over the closed interval [0,1]. For each role maximize the signed line `(-e*A+(e*A-f*B)*x)/sqrt(D)` together with the explicit zero line. Sort normalized slopes exactly, keep greatest intercept for equal slopes and a deterministic literal index for identical lines, then build the upper hull. Concurrent roots and singleton-only lines are handled by continuity. The merged four diagrams have rational quadratic cell polynomials. Check every closed-cell endpoint and every admissible positive-curvature vertex, including x=0 and x=1. Linear, constant, flat, coincident-root and zero-line cases need no special unproved theorem.

All four adopted forms have b<0, so every complementary-hub scale is epigraph-legal; constant hubs have center-square coefficient c*beta^2>=0 for every copositive b. Generic positive-b complementary epigraph legality and its additional dyadic recovery are outside a minimal diagnostic implementation. Explicitly reject unsupported books rather than imply that the older algebraic interface is a rational solver-row routine.

The exact radical record A+B*sqrt(D) and sign-aware one-/two-radical reductions are sufficient. A crossing uses only the two input lines, and a cell uses four winners; no growing algebraic field is needed. The zero rationalizing-norm branch recovers the positive rational square root as abs(w/z), not an approximate square root.

For a negative envelope point, fix its winning assignments and run a separate rational fixed-assignment clipper. At most four rational coupling roots partition five cells; six distinct endpoints and five vertices give eleven distinct candidates, although helpers may revisit endpoints. Recover gamma=`max(0,-L)/(d*D)`. This independently confirms a rational negative row, even when the identifying envelope event was irrational. Record all selected role/literal identities, including zero roles, before coalescing physical support.

## Row expansion guard for constant hubs

Before center reversal, initialize coefficients `constant=a*alpha^2`, `p=2b*alpha*beta`, `u=c*beta^2`. A positive literal adds `m+=2e*alpha*gamma`, `Q+=d*gamma^2`, `V+=2f*beta*gamma`. A complemented literal adds `constant+=d*gamma^2+2e*alpha*gamma`, `p+=2f*beta*gamma`, `m+=-2d*gamma^2-2e*alpha*gamma`, `Q+=d*gamma^2`, `V+=-2f*beta*gamma`. The generic center-flip substitution can then be shared. Check direct substitution at rational atoms and exact query-row evaluation for both branches, all reflections and repeated/opposite literals.

## Validation and evidence boundaries

The strong witness certificate is the accepted shared 6x6 matrix with minimum full RLT slack 1/400000 and fifty positive-definite entrywise-positive DNN4 blocks reconstructing all ten full triple matrices. Classical CP4=DNN4 converts the blocks to real triple laws. No rational factors or common higher law are required. Its fixed modest seed row has exact value `-50583631/10000000000`, monomial L1 149 including the constant and maximum coefficient 24. `report/data/theory-development/jc03-book-star/checks/witness_check.py` independently verifies these identities using Fraction and determinants. A replay must redirect its OUT into the new directory or suppress writes in memory; never execute it unchanged against the frozen result path. The existing near-linear fixture checks only retained-query behavior and explicitly does not itself authenticate the strong baseline.

Independent small exhaustive fixtures should compare complete ordered literal assignments and an independently implemented fixed clipper with envelope decisions. Use n=1,2 for all hub/reflection combinations, extra n=3 where affordable, exact source-law plus square-slack negatives, repeated and opposite literals, coincident/parallel normalized lines, zero envelopes, all nonpositive D cases and hub endpoints. Include a case where all useful literals disappear, leaving a hub-only decision.

A practical search cap preserves partial positive evidence and makes unfinished negative decisions UNKNOWN. Report arithmetic operations or explicit predicate/loop counts as their actual metric, maximum observed rational numerator/denominator bits, elapsed cost and the exact cap reason. Checking bits only at input/output is not an intermediate arithmetic cap. A whole-query deadline must bound the practical stop; no runtime or near-linear bit-time conclusion follows from the operation theorem.

Cache authentication needs exact original record identity, log hash and line number or equivalent stable query ID, exact hexadecimal binary64-to-dyadic conversion, bound/affine maps and the individual eligible-leaf screen. Completing all embeddings over a leaf cap is complete only for that retained subset. It is not no-cut for the original full star, omitted observations or other forms. Compare the strict screened finite queries with worthwhile tolerant ones; keep the historical 69/3874/0 versus 90/5072/887 as bounded sampling observations.

Exact normalized-coordinate separation does not establish physical exported efficacy, useful root-bound gain or speed. Coalesce roles, retain the exact normalized row and source-affine physical graph expansion, graph ranges, reserve and normalization. Directed export still requires its own actual coefficient correction, square-sign preservation and solver-tolerance gate. Intermediate native LP observations do not prove closure exhaustion; both runtime eigenvalue APIs were already observed available in the corrected packet. A newly discovered large value with one or two physical leaves may diagnose a simpler scalar/edge/PSD gap rather than a useful four-leaf book target. No universal absence, redundancy, safe publication or speed claim is licensed by this diagnostic.
