# Verification and review boundary

Date: 2026-10-26. All new files are confined to this assigned directory.
Only local repository sources were used. No browsing, fetch, download,
dependency installation, solver integration, project-wide tests, or CI
inspection was performed. No agents were spawned.

## Targeted commands actually run

From `/home/sgusev/repo/minlp-notes`:

```sh
python3 research-20261026-bound-tightening/directions/objective-benefit/check_objective_benefit.py
python3 research-20261026-bound-tightening/directions/objective-benefit/check_objective_benefit.py > research-20261026-bound-tightening/directions/objective-benefit/exact-checks.json
python3 -O research-20261026-bound-tightening/directions/objective-benefit/check_objective_benefit.py
```

All exited zero. The first run preceded addition of the strict sub-incumbent
fixture, the explicit base-feasibility check for the row-rejection example,
and the untouched-lift recourse fixture. The JSON-producing and optimized
commands were rerun after these additions. The saved JSON and last optimized
run reflect the final checker. Its checks use
explicit exceptions; optimization does not disable certificate rejection.

Final exact results:

* 2,592 pointwise McCormick error identities and width-product inequalities,
  including signed, shifted, and zero-width intervals.
* 1,000 rational subbox checks across all coordinate subsets of a
  three-variable signed bilinear objective. These check the containment
  lemma and resulting ceiling, rather than simulate a solver trajectory.
* Seven recourse/amplification/cancellation/rejection cases, including
  coefficient `2^80` and a product correction rejected by a fixed row.
* Seven subset-budget and boundary cases: every subset witness passes at
  the stated budget, while tightened recourse bounds, row slack, and cutoff
  each produce the expected rejection.
* A restricted-action ceiling `1/4` strictly below the original nonlinear
  optimum `1/2`.
* A partial product repair rejected by a fixed equality, followed by a
  feasible correction of an untouched lift giving exact slice value `1/2`.
* Exact vertex enumeration for C1 gives relaxed values
  `(1/4,1/4,1/4,1/2)` for no action, A, B, and both. The minimum of the
  cached ceilings has the same values and violates submodularity.
* A recursively lifted DAG repair that leaves a relaxed parent is rejected:
  original-expression value `b=1/8` conflicts with `a=0` and fixed `x3=1/2`.

These finite checks do not prove T1–T5. The general arguments are in
`main.md`, §§3–7; C1 is proved there in §8. The checker deliberately uses a
small exact vertex enumerator only for the two-product C1 polytope and
does not claim to solve general LPs or discover useful certificates.

## Source and proof review

Read the root `AGENTS.md`, this research program's `AGENTS.md` and
`PROGRAM.md`, the relevant adaptive-OBBT paper sections/appendices and
literature audit, the October 3 theory and closeout, the September 22
iterated-OBBT theory/proofs/literature, and the later local results listed
in `main.md`, §1. Searches used `rg`; source reads used `cat` and `sed`.
No archived snapshot was unpacked or recursively scanned.

Self-audit checked the following substantive boundaries:

* T1 inductively preserves one supplied point under a named restricted
  coordinate procedure; it makes no full-box protection claim.
* Lower and upper objective certificates have different roles. `Lcert`
  bounds the current LP from below; the repaired witness bounds future
  LP values from above.
* All fixed rows and recourse bounds are checked after repair. Equality
  recourse is optional and not presumed to exist.
* Cutoff, fixed rows, unaffected variable bounds, and allowed coordinate
  set cannot silently change during reuse.
* T2's coverage function is a ceiling. C1 prevents transferring its
  submodularity to actual benefit or composing different singleton witnesses.
* T5 is complete only within the class of common witnesses at one fixed
  original-input point. The smallest comparison box need not be reachable
  by actual OBBT, and computing the slice optimum can require another LP.
* If every product is touched, this exact-repair construction returns an
  original feasible point. It cannot replace the earlier protected-box
  certificate for a permanent relaxation floor below the original optimum.
* The stated bit-cost bound concerns supplied finite rational certificates;
  it does not treat their production or exact transcendental evaluation as
  free.

**Independent proof review remains pending.** The assigned task prohibits
spawning agents, so none was requested from this child. The parent should
obtain a fresh review before promoting these candidate constructions to
independently reviewed results. Publication novelty is also unestablished;
the local comparison deliberately attributes the underlying witness,
envelope, duality, recourse, and positive-part budgeting principles.
