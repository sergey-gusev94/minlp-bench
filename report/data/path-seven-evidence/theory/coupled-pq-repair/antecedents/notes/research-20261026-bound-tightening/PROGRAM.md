# Research program

## Objective

Develop important, potentially practical new results on deciding where,
when, and how accurately to perform optimization-based bound tightening
(OBBT). Continue with new directions when a line is exhausted, until the
user requests a stop or usage limits intervene.

## Source and novelty boundary

Only repository sources may be consulted. The existing adaptive-OBBT
paper and its antecedent studies are mandatory comparisons. Earlier work
already contains repeated tightening, fixed-point and contraction tools,
finite protected-box witnesses, cutoff certificates, dual reuse, current-round
filtering, parametric-LP and feasible-repair bounds, and generic scheduling
safeguards. Repackaging them is insufficient.

Each direction must state a concrete unresolved question, existing closest
results, precise new statements and complete proofs or counterexamples,
practical interpretation, computational premises and limitations, and exact
local source locators. Claims of publication priority remain unestablished.

## Initial priorities

1. Cheap certificates from native information, with costs counted explicitly.
2. Automatically verifiable useful sensitivity and repair constants.
3. Certified inexact solves and stopping rules tied to downstream value.
4. Adaptive coordinate selection with provable gains under testable structure.
5. Amortized reuse under domains, cutoffs, and relaxation changes.
6. Objective-relevant measures of tightening benefit beyond raw width change.
7. Structural obstructions identifying when OBBT should be replaced or skipped.

Favor nontrivial positive results on broad or practically meaningful classes.
Negative results should identify a useful repair or decision boundary.

## Verification and review

Run only narrow mathematical checks. Numerical experiments do not prove
general statements. Every result, including supporting lemmas and
counterexamples, must receive proof/issue review by at least two distinct
independent agents and a local prior-art comparison. Source-only reviews
do not replace mathematical reviews. Track reviewers per result and obtain
fresh review for substantive changes. Keep findings,
responses, and unresolved objections. Review is by research agents, not
external peer review or formal theorem verification.

## Collaboration

Delegate separate files and avoid shared writes. Use at most 30 live child
agents. Reserve capacity for independent reviewers. Track T3 task IDs and
model options. Do not start unrelated studies or modify solver packages.
