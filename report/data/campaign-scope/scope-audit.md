# Solver improvement campaign scope audit

Audit date: 2026-10-27. Repository: `/home/sgusev/repo/minlp-notes`.
This is a source and scope audit, not a mathematical proof review or a new performance result. No research files were changed. Older measurements may prioritize an idea; they do not enter the benchmark report as newly established results.

## Selection rule

The user requested all suitable developments in `solver_improvements/`, prioritized by potential solver speed, while excluding topics related to `research-20261026-*` or potentially superseded by them. Select an implementation only when it (1) survives those exclusions, (2) changes the frozen solver rather than duplicating it, (3) has a concrete route to fewer or cheaper solves on identifiable inputs, and (4) can satisfy the protocol's correctness, activation, off-check, review and measurement requirements. A historical positive result alone does not establish a current speed improvement. A historical failure is not rerun unchanged merely because its source exists.

Scope is determined by the actual contract. Shared words such as DP, forest, finite, rank, Monge, or transport do not by themselves establish overlap. Conversely, under the user's conservative boundary, an older continuous quadratic support method is excluded even when no exact duplicate of its implementation is found in the newer continuous hull study.

The October 26 directories are active, untracked research in the local checkout. The audit reflects the files inspected during this campaign and does not assert that their research is finished. The misspelled `research-20261026-joint-convification/` contains one review artifact; it introduces no separate eligible lane.

## Research exclusions

All source paths in this section are relative to `/home/sgusev/repo/minlp-notes/`.

| Excluded mechanism | Exact sources and boundary |
| --- | --- |
| Adaptive or cost-aware optimization-based bound tightening; pinned-row effort filters; protected-box and cutoff witnesses; endpoint precision, sensitivity and coordinate allocation | `research-20261026-bound-tightening/PROGRAM.md:6`, `:13`, `:23`; `REPORT.md:45`. This excludes H02 and variants based on the same OBBT policy knowledge. |
| Residual dual reuse, fusion, screening, repair, facet migration and scalar cache closure | `research-20261026-bound-tightening/REPORT.md:51`, `:94`, `:103`; directions `amortized-dual/RESULTS.md`, `dual-fusion/RESULTS.md`, `facet-migration/main.md`, `scalar-cache-closure/main.md`. Conservatively exclude A02 parent-dual screening/repair because its certificate-reuse mechanism is closely related. |
| Pooling P/PQ q/y repair, native-ratio witness acquisition, star/forest/cyclic flow repair and objective ceilings | `research-20261026-bound-tightening/README.md:42`; `REPORT.md:45`, `:172`, `:193`, `:219`, `:229`. These are primal witness/persistence mechanisms for assessing OBBT, not generic evaluation of already fixed auxiliary expressions. |
| Shared-service perspectives and cheap admission screens | `research-20261026-joint-convexification/CANDIDATES.md:50`; `directions/shared-service/note.md`. New endpoint/grid hulls directly overlap S01/S02 and give stronger comparisons. |
| Common-factor square/reciprocal stars, cardinality/packing/binary-cover anchor cuts | `research-20261026-joint-convexification/PROGRAM.md:57`; `CANDIDATES.md:20`, `:25`; directions `global-scout/note.md`, `scalar-matroid/quadratic-cut-cone.md`, `two-sided-anchor-moments/note.md`; R4/R5/R14 in `RESULTS.md`. |
| Continuous box quadratic path/star/forest/triple hulls and PSD–RLT extensions | `research-20261026-joint-convexification/PROGRAM.md:65`; R1–R3/R8–R9/R11/R15–R17 in `RESULTS.md`; `STATUS.md`. Some earlier constructions are explicitly superseded by smaller formulations. Exclude continuous Q01/Q02 support profiles and F03 continuous active-face/KKT optimization conservatively as related. |
| Dense-resource and low-rank continuous quadratic support/hulls | `research-20261026-joint-convexification/directions/quadratic-coupling/note.md`, `bipartite-resource-rank/note.md`, `capped-bipartite-resource-rank/note.md`; R7/R13. Purely finite integer exact optimization remains a separate contract. |
| Coupled ratio/division hulls and collinear denominator support | Joint directions `matrix-ratios/note.md`, `coordinate-moment-hull/note.md`, `low-rank-ratio-support/note.md`, and R5 anchor work. |
| Pump/head moments, repeated kinetic-rate hulls and Underwood hulls | Joint `PROGRAM.md`; `CANDIDATES.md:116`, `:131`; directions `pump-*`, `kinetic-rate-hull/note.md`, `underwood-hull/note.md`. |
| Continuous scalar/simplex mixing, contact-transport moments, shared affine ridges and continuous conditional-profile compression | Joint directions `network-coupling/note.md`, `quantitative-gluing/note.md`, `joint-ridges/note.md`, `affine-domains/note.md`, `relaxation-selection/note.md`. |
| Growth/pruned-grid finite optimal projections, order approximation, conditional operating modes, scenario/private recourse and policy catalogs | `research-20261026-decomposition/STATUS.md:9`, `:12`, `:15`, `:30`; results `finite-optimal-projections.md`, `polynomial-finite-projections.md`, `conditional-polynomial-decomposition.md`, `scenario-groups.md`. |
| Continuous affine/network conservation decomposition, injection ports, continuous structured local guards and operating-band switching | `research-20261026-decomposition/STATUS.md:33`, `:42`, `:45`, `:47`, `:48`, `:49`; directions `affine-feasible-decomposition.md`, `large-conservation-components.md`, `network-injection-interfaces.md`, `block-separable-network-baseline.md`, `operating-band-switching.md`. |

## Decisive boundaries

**Boolean low-reach DP, exact Potts elimination and integer LDL are eligible.** Their exact finite-state or integer-lattice contracts differ from continuous moment hulls and growth-dependent approximation. The newer joint study explicitly distinguishes continuous resource-coupled leaves from older binary conditional/count-forest kernels at `research-20261026-joint-convexification/directions/quadratic-coupling/note.md:40`. The older R60 replication source is `solver_improvements/unpacked/r73/README-R60.txt` and `research/build_report_r60.py:15` under that release. Its old timing is prioritization evidence only.

**R199/R200 graphpart count allocation is eligible.** It proves exact discrete clique costs and simultaneous attainment by consecutive ordered blocks. The newer continuous network hull and operating-band QP theorems have different generating sets and outputs. The corrected domain-safe version must be used as the source of ideas; the historical R199/R200 parser's zero-multiplier/exponent domain omission must not be copied. See `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/README.txt:825` and `:836`.

**Q01/Q02 are split by domain.** Finite integer rank-one/factored/rank-two image methods may remain eligible if they really enumerate or optimize a finite image. Continuous box/rank/factored profiles, shared-law relaxations, linking-row hulls and resource/anchor extensions are conservatively excluded. The broad installed adapter does not enforce an integer-only distinction by its name: see `solver_improvements/consolidated/features/quadratic_oracles.py:1` and `:49`. Do not create a generic Q01/Q02 port and assume all its routes survive scope selection.

**F01 and F02 are narrow finite methods; F03 is excluded.** F01 optimizes a finite integer monomial image, with no free continuous coordinate. F02 enumerates a finite integer core and uniquely reconstructs every remaining coordinate by rational triangular equalities; it is not a continuous recourse optimization or a new relaxation. Older R18/R21/R22 Laurent routes also explicitly reject free continuous variables (`solver_improvements/unpacked/r73/work/discopt/python/discopt/solvers/laurent_fiber_source.py:51`) and optimize exact integer fibers; they remain eligible. R23 projects independent affine latent groups to exact finite sets before the product-image method. F03 explicitly optimizes one to four free continuous coordinates by active-face KKT enumeration and is conservatively excluded. Installed contracts are in `solver_improvements/consolidated/features/structured_proofs.py:1`, `:153`, `:207`, `:271`, `:303`; earlier precise contracts are in r73 `README-R18.txt`, `README-R21.txt`, `README-R22.txt` and `README-R23.txt`. These scope verdicts do not establish that the frozen solver lacks the methods.

**Real finite-image/fiber targets are present in the older evidence.** R22 identifies `gear`, whose exact positive optimum is about 2.700857e-12 and must not be rounded to mathematical zero. R23 identifies `gear2`/`gear3` and audits their independent latent affine groups before reusing the gear image proof; it does not enumerate every latent binary assignment. R18/R21 identify `nvs04`/`nvs16` finite integer fibers. A separate remaining-topic audit identified narrow Potts `graphpart_2pm-0044-0044`; its exact source records are `solver_improvements/unpacked/r110/minlp/RESEARCH_DATA.tar.unpacked/research/potts12_results.csv` and the method description is in sibling `RESEARCH_SCRIPTS.tar.xz.unpacked/research/build_report_r8.py`. Thus these are new implementation candidates if missing from the frozen solver, rather than merely hypothetical target searches. Their old costs and numerical reference issues still require new protocol decisions; in particular R18 retained a baseline `ex1252a` reference-bound discrepancy and failed the old default gate, so its complete bundle is not automatically promoted.

**A05 fixed primal shortcuts are eligible.** Singleton fixed-point evaluation and acyclic lifter-owned functional auxiliary completion avoid a redundant subNLP after the original independent values are fixed. They do not optimize coordinate bounds, create protected boxes, reuse dual certificates or assess OBBT improvement. Optional fixed-fiber FBBT propagation is a separate policy and should remain excluded from this campaign. See canonical manifest A05 and `solver_improvements/consolidated/features/feature-manifest.csv:15`. Original feasibility and objective checking remain mandatory.

**Exact integer energy and binary aliases are eligible by topic.** Integer `t(t-1)` floors, graph-square decompositions, positive separable integer residuals and parity/energy covers are discrete row proofs, not continuous support hulls or OBBT. R226–239 exact binary covers, aliases and full quadratic substitution are also different from the newer continuous network decomposition. Their current input coverage, baseline difference and correctness still decide whether a new implementation is suitable.

## Canonical 34-group disposition

The inventory source is `solver_improvements/consolidated/features/feature-manifest.csv`. A group can contain several historical subvariants; retaining a group's topic does not approve every subvariant or justify a separate PR for a shared prerequisite.

| ID | Group | Campaign disposition |
| --- | --- | --- |
| C01 | Original-model bound/infeasibility authority | Correctness invariant. Do not make a speed PR merely to port safeguards; fix any relevant defect uncovered in an authorized implementation. |
| C02 | Simplex pivot/artificial cleanup | Correctness repairs, largely retained baseline knowledge. No standalone performance topic without a missing relevant defect. |
| C03 | Objective cutoff/unresolved publication | Correctness invariant, not an independent speed development. |
| C04 | Model ownership/proof lifecycle | Mandatory guards for any retained producer, not a standalone speed topic. |
| C05 | Binary DP cost overflow fallback | Correctness prerequisite if a new DP needs it; avoid duplicating the current solver. |
| C06 | TrySol queue objective sense | Correctness-only SCIP fix; inspect baseline before claiming missing work. |
| E01 | Native routes/LP routing | Eligible engineering only for a concrete missing optimization. Do not port the whole historical route bundle or change unrelated defaults. |
| E02 | Expression arena preprocessing/conversion | Experimental representation variants have no established promotion case. Separate retained cache changes from arena experiments; defer unchanged negative/unqualified variants. |
| E03 | Layout caching/unused LP preparation | Eligible engineering; current baseline comparison determines missing work. |
| A01 | Parent basis reuse | Eligible in principle, but existing backend reuse is a strong duplicate risk. Implement only a concretely missing current path. |
| A02 | Parent-dual screening/repair | Exclude: related active dual certificate reuse. |
| A03 | Augmented-Lagrangian node bounds | No demonstrated general speed gain in the canonical source; continuous bound/certificate proximity makes this a poor fit for the conservative campaign. Defer rather than introduce an invasive new bound producer. |
| A04 | Aggregate branching/native scores | Scope-eligible search policy; retain historical failures and baseline-equivalent variants. Only a distinct positive mechanism merits another trial. |
| A05 | Fixed primal/auxiliary repair | Eligible singleton and functional completion. Exclude repair-FBBT; preserve independent original-point checking. |
| Q01 | Rank-one/factored quadratic certificates | Finite integer exact routes only; exclude continuous support routes. |
| Q02 | Rank-two images/prefixes/flows | Finite integer exact image routes only; exclude continuous/resource/shared-law hull routes. |
| Q03 | Integer ellipsoid/LDL | Eligible and a high-priority discrete certificate lane. |
| Q04 | Exact objective lattice/publication | Eligible; distinguish exact source-grid proofs from a pre-existing native LP rounding switch. |
| Q05 | GMP/frontier arithmetic | Eligible subordinate optimization when a retained exact method proves arithmetic is a bottleneck; not a separate speculative dependency port. |
| Q06 | Terminal sieve/early representatives | Historical failed whole-solver screen. Leave unchanged rejected variant out of scope. |
| B01 | Exact binary polynomial source expansion | Shared correctness/admission prerequisite for retained finite methods. Do not double-count it as an independent feature without independent behavior. |
| B02 | Binary spectral/forest/frontier/polishing | Eligible exact finite methods; many Discopt components already exist. Separate actual missing methods from wrapper reordering and historical failed polishing. |
| B03 | Reflection/resource/matching | Eligible discrete exact methods, conditional on a missing target structure in the current solver. |
| B04 | Window DP/storage/SIMD/modular | Eligible; low-reach exact DP has the strongest older relevant solve evidence. Do not add SIMD/modular paths that never activated in their cited real-case qualification. |
| B05 | Potts categorical/Boolean elimination | Eligible narrow equal-cardinality one-hot signed-pairwise contract, including older graphpart_2pm target; check current-baseline coverage. |
| F01 | Finite product image | Eligible finite integer contract, with older gear target; check current-baseline coverage. |
| F02 | Polynomial/Laurent fibers/continuous lifting | Eligible finite integer Laurent fibers and finite integer core plus unique rational triangular lifting; older nvs04/nvs16 and gear2/gear3 targets exist. General free continuous/algebraic fibers remain out of scope. |
| F03 | Continuous quadratic KKT/faces | Exclude conservatively as related continuous quadratic optimization. Retired uncached/Boolean-auto variants also lack a speed case. |
| S01 | Shared-service perspectives | Exclude: direct new hull/admission research overlap. |
| S02 | Shared-service admission screen | Exclude; also no clear whole-solver gain in old evidence. |
| H01 | Heuristic effort/pump/polishing/rounding | Scope-eligible only if a distinct current speed mechanism exists. Historical rejected schedules and retained baseline defaults are not new work. |
| H02 | Pinned-row OBBT/aggregation effort | Exclude: active bound-tightening research and historical failed speed qualification. |
| H03 | Fixed/restricted/delayed SCIP scheduling | Historical negative result; leave unchanged rejected scheduler out of scope. |
| R01 | Unintegrated theory/oracle backlog | Not a feature by itself. Reclassify a concrete proved mechanism into its owning group, then apply scope/target/baseline gates. |

## October 25 developments and practical suitability

The cumulative latest source status is `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/README.txt`; the R183 transport release is also preserved separately.

| Development | Scope and implementation judgment |
| --- | --- |
| R183 exact one-hot transport/Hall/Monge | Not mathematically superseded by continuous contact transport or decomposed-witness W1 recovery. Thematic adjacency warrants lower priority; retain only concrete positive speed mechanisms, not capped quality-only results. Newer flow/Monge and R200 safety corrections must be considered. |
| R199/R200 corrected ordered-grid clique/count profile | Eligible, high priority: actual official graphpart_clique targets and exact whole-model proof. Source `README.txt:825`, `:836`. |
| R213–225 integer floors, graph-square/energy and parity certificates | Eligible, high priority where ball/nvs real targets activate. Source `README.txt:495`, `:547`, `:576`. Shared integer SPD/energy implementation should deduplicate a stable common proof, without combining unrelated features merely for convenience. |
| R226–236 low-energy binary transportation/network mode covers | Eligible exact binary contract. Some panels are constructed-family-only and native modes may already be covered by a simpler integer/Boolean lane. Source `README.txt:134` onward and `:267`, `:305`, `:345`. Do not count equivalent representations of the same synthetic feasible set as independent prevalence evidence. |
| R237–239 extremal binary aliases/dominant selectors | Eligible by topic, but the reported native header admitted zero of 954 official imported models, with 655 skipped. R238 states no new official screen. Source `README.txt:92`, `:112`. Raw nonlinear alias integration has a reproducible log result failure and is not a usable starting route (`:69`). A bounded current-baseline target search is warranted before any new native implementation; synthetic fan speed alone does not establish suitable benchmark scope. |
| R240 strict integer-affine domain cuts | Finite integer domain proof is scope-eligible. The reported enabled route fails six of ten tiny-scale diagnostics at scales 2^-30, 2^-40 and 2^-60. Source `README.txt:58`. Do not port the numerical route as-is or claim failed comparator times as gains. Requires a concrete supported target and repaired numerical/publication contract. |
| R241 finite affine-log image selectors | Mathematically distinct and scope-eligible, but reported official screen found zero hints/admissions after 454 successful source attempts and 1,155 skips in the 1,609-file archive. Source `README.txt:38` onward. MPFR enclosure/reserve corrections are substantive, not optional engineering. Defer a large new port unless current target discovery changes this empty admission result. |
| R242 discrete log epigraph/secant variants | Same finite family and empty-target limitation as R241; old costs are mixed. Source `README.txt:16`. Do not implement every superseded variant; compare selected corrected representation only if the family becomes suitable. |
| R243 exchangeable positive finite-integer concave-log diagonal | Eligible, narrow high-potential exact structure with nvs09 source evidence. Source `README.txt:3`. Preserve imported binary64 exponent semantics; block diagonal, constrained moments and other derived-only extensions have no established solver benefit (`:11`). |
| Continuous norm/SDP/ratio/resource hull proposals | Exclude related continuous joint-convexification lanes. Generic supporting-LP/presolve proposals need an actual distinct speed mechanism; a stronger diagnostic bound alone is insufficient. |

## Remaining discrete topics without an assigned implementation lane

The following are topic-eligible and have real older targets that warrant implementation if absent from the frozen solver: narrow Potts elimination (`graphpart_2pm-0044-0044`); finite product image (`gear`); finite affine decoding/product images (`gear2`, `gear3`); exact finite Laurent fibers (`nvs04`, `nvs16`). Keep these source-level requirements separate from F03 continuous face optimization. The parent should assign coherent missing producers after comparing current-baseline coverage. A port that only replaces a working current equivalent is not a new feature.

Other topic-eligible methods need a bounded current target/baseline check before implementation: unique rational triangular fibers beyond the concrete gear decoding; finite integer rank images; constrained Boolean reflection/matching; finite affine-log image lifts; discrete strict-domain cuts; exact binary equality aliases and low-energy network covers. For each, record one of: already present; no target found under the declared bounded search; superseded by another retained discrete method; historical negative; excluded research relationship; or new suitable feature.

This gives a finite completion criterion. The campaign need not implement every archived prototype, preserve every experimental API, expand a theorem beyond its useful input class, or add a solver route that admits no benchmark input. It must account for every canonical group and every latest positive development, with evidence for omissions. Where a bounded source search finds a new target and a missing coherent mechanism, implement it in its own protocol feature PR. Where a target exists but correctness is unresolved, fix the issue or record why the candidate is unsuitable; do not describe an untested port as completed.

## Review and protocol notes

Two delegated source auditors independently handled joint-convexification and decomposition boundaries. Their agreement is source-scope evidence only, not the protocol's two independent reviews of any future solver PR. Mathematical derivations in each retained report chapter still need independent checking, and one solver reviewer must be GPT gpt-6.1-sol as required by `/home/sgusev/repo/minlp-bench/PROTOCOL.md:147` (locate by heading if lines move).

Branches start at the frozen solver baseline and default off. Unit/regression checks, exact planned candidate-option activation and deterministic off-checks precede review/server measurement. The final report must use newly measured protocol data, investigate every wrong result/loss and preserve artifacts. The user's instruction authorizes completing those steps and opening PRs, but expressly forbids merging them.
