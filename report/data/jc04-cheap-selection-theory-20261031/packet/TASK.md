# JC04 cheaper fixed-row selection: bounded theory/source preparation

Read ../ROOT-RESUME.md. Investigate a concrete potential speed improvement while
baseline work proceeds: a conservative inexpensive pre-screen before materializing
all native rows in the current bounded fixed-row selector. This is THEORY and
source-as-data work only. No solver imports/builds/native runs, production edits,
server workflows or shared report writes. Work only this output directory.

Read the complete accepted packets
/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04-fixed-selection,
diagnostics/jc04-post-fixed-native-checkpoint, diagnostics/jc04-centered-cost-strength
and current report evidence. Inspect exact source9b8ddca0453f1ffb5e454909dc5f2c68d9332986
from immutable PR32. Do not call its unmeasured selector a demonstrated speedup;
the measured older fixed-row version remains OFF and all adverse data survive.

Derive whether cheap arithmetic can safely reject candidates that cannot beat
the current best or cannot pass native admission, BEFORE allocating their native
rows. The proof must match actual coefficient rounding/reserve, row orientation,
normalization, native efficacy/score, ties, feasibility tolerance and fallback/
cut applicability. Rejection must preserve intended selector decisions or have
an explicit independently justified changed-selection policy; do not assume raw
algebraic slack equals native scored efficacy. Account for extra screening cost
and numerical refusal. Prefer a simple dominating bound to a new framework.
If source contracts do not support a cheap safe bound, document the precise
obstruction and stop rather than manufacture a ready feature.

Use retained queries as data and fresh stdlib exact/interval microchecks only;
no retained diagnostic program execution, new native checkpoint or corpus scan.
Include adverse/tie/cancellation/extreme-scale cases. Do not revive centered-row
production or claim full-family nonredundancy. Native payoff remains unmeasured.

Use two independent scoped reviewers, explicitly authorized for new mathematics
and affected native-score/source contracts. Reuse unchanged theory coverage.
Deliver concise development.md and self-contained report-ready.tex/component PDF,
checked bounds or counterexamples, source map, cost/disposition and ready.json.
No code-ready claim before ROOT actual report adoption and a qualified corrected
baseline source interaction. Preserve important failures and final checks; apply
cleanup policy without redundant complete report copies or repeated full audits.
