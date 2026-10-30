# Whole-final review B, first round

Verdict: **FAIL — a material proof hypothesis needs correction before freezing.**

Reviewed payload SHA-256: `421788ebf87cf82e335f2cf2a5768d79d48b1e7ca93c6d652f534b0ea3fb4ee8`.

I independently reviewed the complete `tex/body.tex`, README, state, scope/failure records, checker algorithms and results, selected raw records, frozen source claims, adverse-history treatment, cost and improvement dispositions, and built/readback report. This is a whole-packet review, not a numerical-only or split-scope vote. I made no payload edit and started no children. The verdict concerns this identical fixed payload only.

## Material finding

At `tex/body.tex:165`, the report says that sufficient depth for every **selected** persistent violation forces all accumulation points to be feasible. That omits the required selection coverage: a rule may indefinitely postpone another violated term while selecting terms whose violations approach zero. A persistent unselected violation then supplies no deep retained cut for the compactness contradiction. The owning paper explicitly distinguishes cutting every violated term from valid one-term selection rules and rejects arbitrary selection (`evidence/paper/sections/07-repeated-cuts.tex`, uniform-depth theorem and one-selected-term corollary).

State an actual sufficient condition. The simplest is a finite family of closed side sets, nonempty feasible intersection `F` in the bounded initial polytope, nested relaxations containing `F`, and a depth-qualifying cut for **every** violated term in each round. Alternatively, specify the owning maximum-distance selection rule and apply the depth hypothesis to the cut actually selected. Keep the nonempty `F` and containment assumptions explicit: they bound the monotone LP values and justify the optimality conclusion. An approximate practical rule still needs its own uniform accuracy and selection conditions.

## Small self-containment corrections

- `tex/body.tex:133` uses `J` in the completion tangency formula without defining it. Define `J = [[0,1],[-1,0]]` before that use.
- `tex/body.tex:156` uses `\widetilde X,\widetilde Y` without explicitly naming them. Define them as the displayed coordinate maxima used in `D`.

These are small textual corrections; the fairness omission is the material finding requiring a fresh final payload review.

## Independent exact and integrity checks

My new standard-library checker is `reviews/b/recheck.py`, with its result and log under the same directory. It imports neither the packet's numerical producer nor any captured scientific code. It independently confirms:

- All 102 payload files and 65 captured-input identities, including ten approved AB5 source hashes.
- All 1,397 compact-companion payload members, with no duplicate file members; the extra archive self-manifest is kept separate. Expanded member bytes are 81,392,053.
- The full seven-stream metadata scope: 9,995 physical lines, 9,981 attempt records and 45,409,638 expanded bytes. Each of the eight selected copied raw lines exactly matches its full-stream selector.
- All 371 retained ray entries and all 47,859 exponent-candidate scores, best exponents, four-candidate decisions and real-ratio irreducibility flags.
- All 336 finite piece brackets by independent unsquared rational sign tests, with inside/outside signs and achieved relative width; all 12 exact-piece nonexit proofs and 106 norm/interiority refusals.
- Exact stored spectral residuals, recorded-step signs, switch signs where supplied, reciprocal-product residuals and original-quadratic endpoint values.
- Explicit missing-step and missing final-row/value authority. The generated control's five unknown structural LP values are not filled in or replaced by a fabricated final activity.

The first local checker attempt reached its receipt-writing line after the mathematical assertions, then failed because my digest variable had been shadowed by a `Fraction`. I corrected my review script and reran successfully. The initial traceback remains `reviews/b/recheck-initial.log`. This was a reviewer reporting error, not a packet numerical failure.

I independently extracted the PDF to `reviews/b/pdf-readback.txt`; it is byte-identical to the retained `tex/readback.txt`. The PDF builds/readback to eleven pages without the initial overfull clipping; no document rebuild or native build was performed by this review.

## Remaining whole-packet assessment

The positive-ray and switching identities, reciprocal conversion direction, exact-zero semantics, single-piece balancing optimum and irreducible ratio witnesses are sound in the stated scope. The source's minrep cross-term convention and integral/negative strengthening are not silently certified: their native use is explicitly refused. The completion baseline follows the owning retained-normal/closure/exception/maximality argument and the bilinear cap-coordinate identification; defining `J` closes its notation gap. The signed-side, nonexit, squared-root selection, finite sentinel, unsafe rounding, coefficient compensation and missing unsuppressed basis boundaries remain explicit.

Source and harness checks support the disabled-default-route disposition. The retained old enabled/instrumented records are kept separate from current-route authority. Old raw-summary omissions, the ten antiparallel corrections, nonzero-kappa pitfall, LP drift, piece-abort split, root/bisection disagreements, zero-rate flooring, cleanup/efficacy losses, later-round orbit losses, post-selection caveats, withdrawn timing and unresolved debug mappings are not turned into new native validity or speed votes.

The arithmetic, source/acquisition, export, selection and later-LP costs are charged separately. The bounded future acquisition and policy budgets are proposed refusal limits, not achieved native timings. SCIP and Discopt are independently deferred, `ready_for_code=false` and `report_integration_pending=true`; no native row or speed improvement is asserted. I found no additional material defect in these numerical, provenance, cost or disposition claims.

Do not seal this first-round payload. Preserve this review, correct the material convergence statement and notation, rebuild/read back the component, and obtain the required two fresh whole-final reviews of the changed identical bytes. ROOT's later shared-report/implementation gates remain separate.
