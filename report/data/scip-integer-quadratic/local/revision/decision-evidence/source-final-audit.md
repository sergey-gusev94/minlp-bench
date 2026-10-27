# Final native Q03 source and decision-scope audit

Audited source: `e7656bcdfcac49d6eeed20e714bc23d7b609976e`, clean in
`/home/sgusev/worktrees/minlp-scip-integer-quadratic`. Final repeat
`40558754978` binds this exact SHA, frozen baseline
`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`,
`presolving/integerquadratic/enabled=TRUE`, full set, 60 seconds and 48 workers
in its retained `run.json`. Initial `40530506259` binds
`b67082bb0c61ccc71269f28c00b6e3eb228eb4c1` and remains a USED initial
measurement. This read-only audit checks source scope, not timing causation or
all numerical summaries. No code, tests, solver runs or remote actions changed.
The native API files cited below are byte-unchanged from the frozen baseline.

## Callback and original-source scope

`src/scip/presol_integerquadratic.cpp:648–657` first reads the switch, initializes
`DIDNOTRUN` and returns while off before accessing private state. If enabled,
missing data, `copied=true` or public sub-SCIP depth greater than zero return
`DIDNOTRUN` before `Source`, `Work`, capture, LDL or enumeration. Nonzero
presolve rounds and disallowed strong dual reductions also return early. Only
a normal eligible round-zero attempt sets `DIDNOTFIND`, before `source()`.

Registration is FAST, priority 10,000,000 and default `maxrounds=1`
(lines 700–712). `presol.c:439–441` gates on counted `ncalls`, and lines 519–521
increment only results other than `DIDNOTRUN`. Thus a reached original-size,
exact-search, live-validation or raw-replay refusal consumes the default one
counted attempt. Early eligibility returns can be dispatched repeatedly without
consuming it; they still do no optional model scan/proof work. This is not a
promise of one whole-solve dispatch: users can alter maxrounds, ordinary
initialization may reset counters (`presol.c:254–279`), and plugin instances
have separate lifecycles.

`source()` reads immutable original counts and refuses above 11 original
variables or 24 original constraints before handler scans or captures
(lines 225–231). The integer-coordinate cap remains ten (line 257). The retained
main NL headers for crudeoil_lee2_09 (2079 variables/4827 rows),
crudeoil_lee3_05 (1280/2786), and p_ball_30b_5p_3d_m (195/249) fail these
original-count limits in both candidates. Transformed main-model shrinkage
cannot remove that guard. This excludes direct Q03 proof/fixing on those main
sources, not every whole-solve effect of including the plugin.

## Copy qualification and remaining factory caveat

The final copy callback includes Q03 and sets private `copied=true`
(lines 684–688). That member starts false only at plugin construction
(lines 28–32, 703); there is no transformation reset. Its free callback deletes
the data (lines 692–695). Therefore copied-plugin provenance survives
`freeTransform`/retransform, including when the copied plugin is placed in a
fresh problem whose public depth is zero. The committed regression at
`tests/src/presol/integerquadratic.c:84–114` exercises that distinction; the
separate depth case is at lines 76–81. This audit read those tests but did not
rerun them.

Standard copy machinery still copies plugins and settings
(`set.c:1040–1044`, `presol.c:84–96`, `scip_copy.c:2687–2689,2725–2726`), so an
enabled parent can enable the target switch. FAST resets individual presolver
maxrounds to their registered defaults (`paramset.c:3130–3139,3285–3286`), rather
than proving Q03's Boolean stays off. Neither parameter copying nor FAST can
clear the private copied flag. Independently, ordinary problem copying sets
public depth to parent depth plus one (`scip_copy.c:456–458`); its getter is
legal during presolving and returns that field (lines 2567–2598). A freshly
registered plugin in such a positive-depth copy is also excluded.

The correct claim is exclusion of proof work in ordinary copied-plugin or
positive-depth paths, not universal auxiliary-instance detection. The LP-row
neighborhood factory includes default plugins, copies settings, calls
`SCIPcreateProb`, and creates linear rows (`heuristics.c:974–1005`). It can
therefore produce an enabled, fresh `copied=false`, depth-zero plugin;
statistics initialize depth to zero (`stat.c:119`). This inspected factory's
affine objective/rows give zero quadratic matrix, so the positive-definiteness
check refuses at its first pivot (`presol_integerquadratic.cpp:325–342`), before
sphere enumeration. Registration, dispatch and bounded source/refusal work
are not claimed absent. Arbitrary custom auxiliary factories likewise require
their own ownership convention.

## Raw numerical qualification and interpretation

The final source adds callback-free replay of both retained original and live
rows (`presol_integerquadratic.cpp:432–568,643`), after the separate exact
source-containment and rational-witness proof and before any fixing. Supported
raw children are visited even under zero coefficients/products or powers;
literals, converted coordinates and arithmetic intermediates must be finite
with absolute value below `SCIP_INVALID`. Original/global/local bounds and raw
row sides use ordinary scalar feasibility comparisons. Replay shares the
200,000-operation budget, charges nodes/edges before recursion and uses depth
64. A final stop check precedes fixing (line 670). This is conservative
explicit arithmetic, not bit-identical native handler evaluation or an
arbitrary expression/solution callback.

The retained initial b670 probe established that the correct exact real
polynomial attainer could be fixed while a zero-erased 2^1200 chain produced
the native invalid sentinel. Full ON/OFF/control solves still returned the
correct mathematical optimum within native tolerance. The justified wording
is added native raw-witness qualification; neither a wrong mathematical theorem
nor a demonstrated wrong final answer follows. The exact kernel is unchanged,
and the final raw/copy scope is measured only by the final repeat. It must not
be retroactively attributed to initial b670.

## Report-ready loss note

The final repeat retains the crudeoil_lee2_09 proof-completion loss with the
same incumbent and open upper bound; the node count still differs materially
from baseline. The initial second crude-oil loss and packing gain are absent
as class flips in the final repeat. The three main-source size exclusions hold
throughout. Initial b670 did not exclude supported copied proof work, whereas
e765 excludes the ordinary copy paths described above. These facts do not
identify the cause of any changed time, node count or class. In particular,
the remaining loss cannot be described as identical search delayed solely by
Q03 dispatch overhead, nor does disappearance of another flip prove the scope
qualification repaired it. The retained records do not expose the required
copy/presolver/LP/NLP histories. Both initial and final measurements should stay
explicit, with borderline status and unresolved attribution preserved.

No source blocker or inaccurate scope claim was found in the revision's
mathematics/deployment explanation. At this audit's read time the top-level
manifest, chapter draft and PR body still used pre-repeat “pending/unmeasured”
text. Their final decision editor must bind the completed repeat and retain the
initial USED run; that is packet maintenance, not a source defect. Root owns
the default decision, and the PR remains unmerged.
