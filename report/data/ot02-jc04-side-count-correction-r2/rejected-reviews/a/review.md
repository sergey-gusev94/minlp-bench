# Independent actual-report review A — FAIL

This frozen subject receives an explicit **FAIL**. A numerical statement in the integrated JC04 exposition assigns 41 negative fixed slacks to the upper family; the exact data contain **12 lower-family and 29 upper-family negative slacks**. I confirmed a lower-family counterexample directly against the native snapshot and confirmed the erroneous statement in the actual PDF.

**full_scope: false.** This is a fresh independent whole-actual review attempt, but it does not complete every requested semantic and visual read. It must not be counted as a complete full-scope vote, or as a conditional PASS. The detailed coverage and remaining scope are in `scope.json`. The concrete defect supports rejection independently of that coverage limitation. No earlier vote or preliminary readback is transferred to this subject.

Reviewer identity: `WHOLE-ACTUAL-A-OT02-JC04-B883-b563d657-584a-4b0f-8b70-7eb6b8af2f63`. Model/settings are inherited gpt-6.1-sol / ultra as supplied by this session, without provider/model/settings override. This is a session identity statement, not a provider-signed runtime attestation.

## Exact frozen subject

- Task: `/home/sgusev/worktrees/minlp-campaign-report/report/data/ot02-jc04-followup-integration-b883/ROOT-checks/WHOLE-actual-review-task.txt`, SHA256 `82f8d2dcc30ec4a0e50404cbacfd6e2e6fb0a0c12b29e7f0e4dca9eea078c388`. I read the entire task.
- Publication manifest: `/home/sgusev/worktrees/minlp-campaign-report/report/data/ot02-jc04-followup-integration-b883/publication-inputs.json`, SHA256 `ceb0965e51466c1c889eea81cedfc237deb34ef39e501eb9be8b13c455054362`.
- Actual PDF: `/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf`, 5,368,111 bytes, 1,427 physical pages, SHA256 `8cfe32d409ec97146b1f3d57a5dbcaf3e0fc4ea105cdf8d0eec916994fc8cc48`.
- New OT02 leaf: 350,144 bytes, SHA256 `664ea4b4b8a20d9c178483aaad1fdc26a3292d17d007ad468f129eae68ec958d`.
- New JC04 leaf: 26,529 bytes, SHA256 `d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64`.

These identities still matched at the recorded end-state check. This review concerns the actual combined subject, including its current summaries, source/data bindings and PDF; it is not approval of a private proposal or just its diff.

## Blocking finding A-01: wrong fixed-slack side attribution

Location: `report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex:95`, actual PDF physical page 771, printed page 760. The report states:

> Forty-one upper fixed slacks remain negative

Independent exact sign classification of all 156 saved fixed controls gives 12 negative A/lower slacks and 29 negative B/upper slacks. Their roots are disjoint, so there are 41 negative slacks on 41 triples in total. `numerical-results.json` lists the exact rational values and roots for both sides.

A direct lower-side witness avoids relying only on the derived control JSON. In the preserved observer stream, original constraint 79 is the equality `x48^3 = x972`. Original cube carrier 972 maps directly to transformed variable 1968, which has native COLUMN status 2 and is present in this LP. Its ACTIVE value is `-0x1.cc1ca390e3999p-30`, exactly

`-8094373632686489/4835703278458516698824704`.

The original scalar lower endpoint is zero. The fixed A row at center zero therefore has slack `t-a*v = t`, equal to that negative value, exactly as recorded in `fixed-controls.json`. It is a lower-family negative slack, contrary to the statement that all 41 are upper-family slacks. The source and displayed claim are both present on the frozen subject; `pdf-page771.png` is my independent readable rendering.

This is a P2 factual error in the numerical explanation. The total 41 and the separate 13 significant centered directions need not change. Some negative slacks are tiny floating-query residuals; sign counts must not be conflated with significant efficacy or exact feasible-point violations. This finding does not demonstrate an invalid native row, a solver correctness bug, centered acceptance or a changed OFF decision.

ROOT can correct the publication-level wording or add an explicit adjacent erratum while preserving immutable author history: 41 exact negative fixed slacks, split 12 lower and 29 upper. Any correction belongs to a new subject and the required fresh review round. I changed no shared file.

## Integrity, history, counts and authority

My own stdlib metadata checker verified every entry in the 6,361 publication-file, 781 main-graph, 807 compiler-input, 35 canonical-artifact and 1,231 active-checker-read maps. These combine into 7,602 unique paths. Every working-file SHA256 and staged-blob SHA256 matched its expected binding. There were no conflicting expected hashes. The independent literal input walk reproduces the 781-file main graph, 813 unique labels, no duplicate labels and no missing literal references. Compiler bindings separately cover nonliteral source reads; a literal walk alone is not a TeX execution proof.

All 476 protected user files match the preserved inventory and have no staged change relative to HEAD. All 5,625 private-original transport destinations match their recorded lengths and hashes. The normal report-source checker completed successfully with bytecode writes disabled and its output confined here. Its result agrees with main 24 topics / 45 assessments / 13 ON / 32 OFF, master 28 topics / 49 features / 67 matrix records, 78 ledger rows, five measured first ports, six extension measurements and one successor. I did not rerun the historical 53 tests.

Independent immutable-b883 comparison finds 767 current literal graph sources unchanged, eight modified context/owner files, and six new literal graph files. Both nuclear and shared-scalar owner files retain their complete old b883 bytes as exact prefixes. The old ledger, selected source/decision records, old publication manifest, old ROOT gate and fixed JC04 acceptance match immutable b883. Thirty canonical artifacts were already in b883 and remain identical; the five OT02 artifacts are new, not incorrectly treated as historical b883 artifacts. Historical identity supports custody and prior authority; it is not a new mathematical vote on every unchanged chapter.

The reviewed current contexts distinguish dated 26/19 and earlier registry statements from the proposed 27/18 inventory. The disjoint slot arithmetic is 5 + 1 + 48 + 36 = 90; 27 + 18 = 45. OT02's one qualified slot has a completed but unaccepted comparison. These are conditional counts, not a promise of PRs or a time forecast. This FAIL does not grant the final publication authority needed for the new family count.

The production-tool diff examined changes the TRANCHE hash pin, not an algorithm. The pending metadata changes do not introduce an official OT02 DATA/admission or alter the fixed JC04 OFF event. Historical ROOT publication authority was read and authenticated as historical evidence, without inheriting its vote.

## OT02 mathematics, source, results and cost assessment

The read source contract requires exact original objective `min(-lambda_T)`, unit scale, zero offset, original/global/enforced/checked/nonmodifiable witnesses, direct explicit integral unit selectors, complete type/node weights and fresh-terminated acyclic predecessor averages. Burn monotonicity and those averages give nonnegative reactivities bounded by K. With physical nonnegative flux and eigenvalues, `p=phi*k`, normalization `V^T p=1` and peaking `0<=p<=c` imply `lambda<=A^T p`. For every finite real beta, the displayed residual-price identity bounds this by `beta + sum c*max(0,A-beta*V)`. I checked the algebra and independent exact fixtures, including negative prices. The 1.2020200000000016 outward bound is weaker than the separate historical 1.2009658132060967 eight-CW bound. Neither supplies an optimum, incumbent or reload completion.

I statically read the complete 363-line stored presolver and its relevant implementation/cost exposition. Exact lower-domain nonnegativity is checked without a feasibility tolerance; negative subnormals and small negative values cannot be admitted by that predicate. The finite dyadic widths, interval/platform refusals, rounding restoration, original-to-active unit consumer mapping, reset/copy lifetime, inherited clock and shared work/memory envelope are explicit contracts. This reading does not attest a server binary or replace the separate historical final C/D source gates. A/B failures remain history. Discopt remains independently deferred.

My own arithmetic checks read all 3,218 raw records and 1,609 CSV/paired records, reproduce their native classifications and check available stored gap values under the stated sense/tolerance convention. Exact BASE records and their original sequence agree with the earlier corrected self run. The full rounded charged SGM ratio is 1.013617062633995389..., and the 796-common-finish ratio is 1.037719435256740135..., using independent 45-digit Decimal log/exp arithmetic. Raw-wall variants also agree. Finishes are 798 to 796, no gains, losses blend480 and fo8; four wrong and seven error identities remain. The strict >2x AND >5s list is empty, while all three >5s increases remain. I checked all 1,609 actual displayed cost rows and all 802 displayed quality rows against the saved paired inputs, including rounding, missing markers and change-code conventions.

These checks support the stated failure of numerical ON conditions. They issue no official DATA vote, OFF override, performance advice or admission. A completed workflow and compatible dual scalar do not prove server activation. The local/server recipe distinction, missing server executable/dependencies/counters/RSS and unknown loss/kill causes must remain limits. Lower nodes or improved nuclearva quality do not establish speed. The prospective singleton stays fixed, and nuclearvb/nuclearvc observations do not expand it.

The static cost-option conclusion is appropriately bounded: necessary early metadata guards can be sound, but accounting and payoff qualification remain necessary. A raw two-variable-product AST guard loses square/polarization representations. Moving work ahead of allocation needs an explicit envelope; it is not automatically covered by an old charge. No material measured payoff, causal timing explanation, speculative backend or theorem of impossible future improvement is established.

## OT04 mathematics, numerical/export limits and improvement decision

I read the integrated full ray-normalization development. Positive rescaling changes ray restriction coefficients by `(lambda^2 A, lambda B, C, lambda D, E)`, changes the exit parameter inversely and requires division by lambda when returning a newly computed reciprocal coefficient to original units. Both Case4 pieces and the switch must transform consistently. Own Fraction fixtures corroborate this return direction. Scaling continuous coordinates does not qualify monoidal/lattice or negative-coefficient minrep paths.

The convex-free-set argument, inside-step weakening, recession requirement for zero coefficients and structural-coordinate support compensation preserve their stated hypotheses. A finite root of a squared equation needs original signs and membership. Directed arithmetic, basis/spectral enclosures, finite sentinel units and final-row compensation remain separate requirements. The general coefficient support formula is consistent with inequality direction; my fixtures include a legitimately negative support error. Exact representation invariance alone proves neither a valid native export nor a speed benefit.

The completion is presented as the existing Case4 baseline. The depth/convergence claim retains finite term family, closed side sets, nonempty feasible intersection, bounded initial polytope, retained valid cuts, selection coverage and a uniform depth modulus. Arbitrary violated-term selection or local attainment alone does not supply convergence or timing. The 371 retained entries, missing switches/full bases, exact dumped-value refusals, huge roots and failed numerical history do not establish a recovered native row. AB5's default disabled route and independent Discopt owner deferral support no current port or backend release. I did not independently rederive every raw retained-ray certificate from its original stream or read the entire underlying paper and all historical proof evidence; that remains a scope limit.

## JC04 source/query/owner/export, costs and follow-up

The full new author exposition and observer source retain the accepted-row, LP-insertion and first later optimal-floating LPSOLVED distinction. The saved chronology identifies row 10336, accepted at event 27697, inserted at 27698, present once at the selected event 27706 with LP count increased from 566 to 568 and empty pending store. This is an early state following one actual row, not fixed-family closure or a repaired exact-feasible query. The old fixed-source OFF/no-override judgment and its adverse evidence remain.

The 996/1234 original model and 1468/1549/4378 live dimensions, original unit proofs versus raw aggregate histories, mean transport and physical boxes are distinct authority contracts. I independently recomputed every saved native LP row activity/residual and active bound residual. They match the saved audits and retain nonzero infeasibility. I did not reconstruct every original NL polynomial or all 234 role proofs independently; exact byte bindings and the one direct counterexample are not a substitute for that entire semantic audit.

The finite-center cubic factor expansions are valid at every finite proposed center; minimizing unscaled slack does not maximize efficacy. The two PSD localizers and moment construction retain the a<b and collapsed-interval cases. Alias accumulation precedes scale/norm/export; signed support E and upward final RHS must apply to the actual columns and physical boxes. My independent check visits all 780 records, verifies 668 exported errors/support maxima/outward RHS/norms/query violations and exact significance decisions, and tests 4,202 box vertices. All five method status counts agree. Thirteen significant centered directions on own-fixed-satisfied triples remain; every general-combination implication remains UNKNOWN_NOT_SOLVED. Finding A-01 concerns the side distribution of the separate 41 fixed gaps.

Observer timing excludes restoration, callback return and dispatch/init/exit. Complete diagnostic parsing, proof walks, output, builds and reviews cost additional work. Incremental changed-unit provenance is not transitive fresh-toolchain attestation. Finite-center and native-efficacy selection costs cannot be inferred from bit sizes or one-row LP growth.

The conditional next contract is limited to reached eligible existing fixed rows after actual publication and a separate ROOT code release. It is not all-78 selection, a promised root21 winner, centered implementation or guaranteed benefit. The one-row latch, 64 cumulative materializations, separate 64 callbacks, shared million credits, inherited deadline, source/owner/publication guards, retained-best cleanup/error work and callback-local owners remain necessary. Centered numerical qualification and Discopt primal acquisition remain separate. No unbounded full-family implication proof is imposed as a prerequisite.

## Custody and actual PDF limits

My own stdlib archive reader checked all 16,953 safe regular TAR object members, stored and decoded identities, 33 immutable-Git objects, all 3,517 new local gzip objects and 16,485 prior reuse bindings. It checks object bindings for all 20,180 new physical entries. P has 20,128 files and 819,945,853 bytes including controls, or 815,827,503 excluding its three controls. The earlier 1,844 explicit CMake omission entries remain historical metadata. My storage program does not independently resolve their entire supplemental mapping; their presence is not reported as a missing-input defect. The current exact transport and working/index hashes are separate checks.

No captured verifier, producer, native binary, source build or saved mathematical/scientific calculator was imported or executed. Native files and source archives were data only. I did not use an archival private-preimage verifier as a current applied-report validator. No signed or transitive runtime claim follows from custody.

The exact PDF has 1,427 pages and its layout-log hash matches the manifest. My scan found no new Overfull/undefined/multiply-defined/missing-character lines; this is not visual proof of unclipped mathematics. I independently extracted text from the entire PDF and inspected readable renderings of physical pages 770 and 771. Page 771 displays the erroneous side-count sentence. I did not visually inspect all 87 affected pages or semantically read all 1,427 pages; the preliminary packet cannot supply my missing vote. A complete subsequent whole review remains necessary even if A-01 is corrected.

## Failed attempts and action limits

All failed own-check attempts remain here. Storage attempt 1 misused a TarInfo handle; attempt 2 assumed an object field on old explicitly omitted entries; attempt 3 completes the declared stored-object scope. Numerical attempt 1 mishandled an unavailable stored gap; attempt 2 passes. Display attempt 1 mishandled an unavailable gap, and attempt 2 reversed the saved comparison-code meaning and omitted the separate both-missing display code. Both failed source versions and the failed generated result remain; corrected attempt 3 passes all 2,411 table rows. These are reviewer-checker corrections, not changes to subject data or extra report defects.

I worked alone, spawned no children, consulted no other reviewer and never inspected the concurrent reviewer's output directory. All writes were confined to this reviewer A directory. I made no shared report/source/index/ref/solver/PR/workflow/default/tag/baseline action and ran no native/source build, solve or benchmark. The normal report checker and own stdlib checks are the only checking programs used; PDF extraction/rendering are document reads.

The final receipt records FAIL and incomplete full-scope coverage. ROOT owns corrections, future matching-subject review rounds, publication, official OT02 DATA/performance judgment and every separate code release. This packet authorizes none of those actions.
