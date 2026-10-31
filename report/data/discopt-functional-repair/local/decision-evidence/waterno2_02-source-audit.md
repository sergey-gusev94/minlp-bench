# Source-only investigation of waterno2_02

Reviewed implementation: `6bdece656942eb755e4657dfc6ae60424de5ac58`. Decision run: `40571357218`. This investigation reads existing source, metadata and saved results only. It starts no solve, test, benchmark or remote operation and changes no solver source.

The recorded comparison is a real adverse outcome: base 25.96 s/193 nodes and candidate 53.25 s/353 nodes; both are classified solved/optimal. Objectives are 39.571422006066115 and 39.571422006041665, and bounds are 39.56806841234837 and 39.569661750179705. The larger tree rules out explaining the whole difference as identical node work with a simple per-call timer shift. It does not identify the mechanism that changed the tree.

## Admission and evidence

The frozen MINLPLib metadata describes 332 variables, 410 constraints, 314 continuous variables and 18 binary variables, with a linear minimization objective and 130 nonlinear (104 quadratic plus 26 polynomial) constraints. The textual NL header agrees. Its first continuous-variable bound is the non-singleton interval [0,5]. Thus the declared model has genuine free continuous coordinates and is not one of the intended pure-integer functional-completion examples.

At `functional_repair.py:61`, `can_record` permits lifter metadata only if every current independent continuous variable is a finite exact singleton. `_Lifter.__init__` uses that admission at `factorable_reform.py:620`. For a source that retains any of waterno2_02's free continuous coordinates, it records no definition plan. At `functional_repair.py:285`, a repair with no plan can bypass the NLP only if *every* current coordinate is a finite exact singleton. Rounding the 18 binary coordinates alone cannot make 314 free continuous coordinates into a singleton.

This is a conditional source fact, not proof of zero server activations. The owning solve can run presolve, propagation, elimination and reformulations before or during the relevant path. No retained server output, activation list or per-repair trace for waterno2_02 is present in this feature's local packet. The available activation records cover nvs06/nvs09 (and the earlier diagnostic nvs16), not waterno2_02. Source structure makes refusal plausible, but it does not justify claiming this feature never activated on the measured transformed model.

## Owning search dependence

The feature changes only `subnlp` primal proposals and optional lift metadata; it does not change relaxation bounds or the branching rule. `primal_heuristics.py:1173` attempts completion and returns a verified point on success. The ordinary fallback at 1183 otherwise still calls the same backend.

Successful direct completion can differ slightly from an approximate NLP's returned auxiliary values, and it can finish at a different point in the root/primal schedule. The owning solver accepts subnlp points through `_inject_incumbent` (`solver.py:18532` and the subnlp call sites 22075/22175), which feeds the ordinary tree incumbent. Changes in a verified incumbent or its arrival order can change incumbent-driven pruning and subsequent node counts without changing the feature's dual authority.

Even if every completion attempt refuses, the enabled path still adds admission checks and no-plan singleton scans. The owning solver measures heuristic costs with `_observe_heur_nlp` (`solver.py:19731`, 22089 and 22186) and uses the measured maximum plus remaining wall time in `_root_heur_nlp_entry_ok` (`solver.py:19753`, 22160). Therefore enabled overhead or unrelated between-run host variation can change later heuristic admission near a budget boundary and indirectly move the search. Deterministic mode was not imposed on the protocol server run. These are mechanisms allowed by the qualified source, not established causal explanations of this particular run.

## Bounded conclusion

The slowdown is retained and cannot be attributed to invalid answers: both reported optima agree within the reference tolerance. Its exact cause remains unresolved because the decision artifact lacks activation and search-event traces. The metadata suggests that the main functional-completion path is normally ineligible while continuous degrees of freedom remain, but it cannot prove ineligibility after transformations. Do not assert successful completion, proven nonactivation, or timing noise for this instance without further evidence. The adverse result supports leaving the feature off when the aggregate improvement gates also fail. It does not establish an always-harmful algorithm or justify deleting the measured loss.
