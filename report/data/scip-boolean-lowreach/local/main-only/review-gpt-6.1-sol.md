# Independent Boolean main-only scope review

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of the implementation and committed-test authors.
Date: 2026-10-27.
Exact reviewed commit: `96437b4f9dcb5e05418536c51bac909112791655`.
Delta base: previously reviewed/measured `b056113e71052358c3950b30ba12d7ac83f466c3`.
Frozen solver baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Verdict: **APPROVED for the proposed protocol repeat**, with no unresolved finding in this scope/code delta. This receipt provides independent review; it does not authorize publication, dispatch, merging or a default change.

The full mathematical/source review of `b056113e71` remains valid and is retained in `../review-gpt-6.1-sol-b056113e71.md`. Its approval is **not withdrawn**, and its measurement is not relabeled as an execution of the new revision. This review reads the complete final two-file delta, the unchanged execution/publication context and the new tests, and checks that the new scope composes with the previously approved theorem and guards. No production code or committed tests were edited by this reviewer.

## Scope and code

The change adds seven production lines: one private copied-instance boolean, initialization to FALSE in ordinary inclusion, setting it TRUE in the presolver COPY callback, and an enabled-path early return when either that marker is set or `SCIPgetSubscipDepth(scip)>0`.

This is a conservative execution-policy restriction, not a changed mathematical certificate. The DP, exact source extraction, owner flags, current/original feasibility checks, native metadata/retained-owner refusals and carrier-bound publication are unchanged. The kernel file has no delta. The old Boolean proof remains sound; in a permitted main instance the old path still runs with its original premises. Skipped copies publish nothing through this feature and retain SCIP's ordinary handling.

The private marker is needed in addition to public depth. A plugin-only copy followed by ordinary problem creation can have depth zero. Conversely, a target with independently included plugins may receive a copied problem without invoking this presolver's copy callback; its public copy depth identifies that path. In the pinned SCIP implementation, `SCIPpresolCopyInclude` invokes COPY on the target; the standard copy procedure copies plugins before parameters, and problem copying records source depth plus one. The new marker is not a parameter, so copying an enabled TRUE value afterward cannot reset it. Fresh direct inclusion initializes a separate FALSE marker. Allocation/free use the same updated private data type, with no public ABI or parameter-layout change.

The implemented definition of the permitted context is precise: the presolver was not installed through its COPY callback and the instance has public sub-SCIP depth zero. It is an instance-scope policy, not a process-wide uniqueness claim. The switch-off path still returns before even querying depth. The copied/depth return occurs before source construction, allocation, DP work or incumbent/bound publication, with result `SCIP_DIDNOTRUN`. No enabled parameter mutation, random draw, new tuning surface or fallback state is introduced.

## Test review and independent execution

The new committed integration group constructs the same eligible Boolean objective in a main instance and in three copies while retaining enabled=TRUE:

1. Standard `SCIPcopyOrig`, with copied plugins/parameters/problem and depth one.
2. Plugin-only copying, parameter copying and fresh problem creation, deliberately retaining depth zero to exercise the private marker.
3. Independently included default plugins followed by public original problem/variable/constraint copying, with depth one to exercise the public depth guard.

Each copy retains three original variables and one original row, submits no solution and changes no bound through this feature. The unchanged main control still tightens a bound and returns optimum -3 at zero nodes. The fixture correctly avoids the unsupported full-plugin duplication that would occur when copying all plugins into an already populated target. Native memory is released and the final memory-use assertion is zero. The source/parameter semantics, not an ineligible toy copy, explain the expected refusal.

I independently reran **12 integration groups and 4 kernel groups** with one test job and OPENBLAS/OMP/MKL/BLIS thread variables fixed to one. All pass. Logs: `review-sol-integration.log` and `review-sol-core.log`. The counting fixture's explicit warning that its nontrivial solution is ignored is expected; no ERROR, invalid-stage, failure or crash diagnostic occurs.

I also independently reran all three final clean-marker actual NL activations using the exact recorded commands and option `presolving/booleanlowreach/enabled=TRUE`. They still return matching primal/dual values -416, -960 and -2952 at zero nodes. Logs: `review-sol-autocorr_bern20-05.log`, `review-sol-autocorr_bern25-06.log`, `review-sol-autocorr_bern30-08.log`.

The final qualification has two baseline and two candidate-OFF repetitions of each of four inputs. I checked equality of status, objective, bound, nodes and reported LP iterations and independently reparsed the **entire raw LP tables** from all 16 logs. Every call/iteration row, including strong branching, root subset, diving/probing and conflict analysis, matches within each four-way set. Candidate logs carry clean GitHash `96437b4f9d`; feature activation is absent. Threads are one, node limits are fixed and time does not bind. These checks establish the requested off behavior without a local timing claim.

## Provenance and limits

The worktree is clean and `git diff --check` passes. Bindings:

- Production `src/scip/presol_booleanlowreach.cpp`: SHA-256 `da33fa7e3fea20e682059179ae417b60d9b49d63b10bb6633342d5edaa5bf3af`.
- Unchanged kernel `src/scip/booleanlowreach_internal.hpp`: SHA-256 `55a158c4969f0a3e34e0814eeac1fbdce6e5076ebafb6ea280ba80ebb2b9f0f8`.
- `qualification/local-results.json`: SHA-256 `db9aa531ae095a6a33da4baaac79dc64319661cdbaecd0ecdc7293300e97f0bf`.
- `qualification/lp-counts-check.json`: SHA-256 `05da2bab7556716cc0862a384d0adbc516d433e33a089da606a0342bcba8d259`.

The rationale is a deliberately bounded main-instance policy after the prior run, including unobserved possible copied-instance work. This review does **not** attribute earlier gains or borderline losses to sub-SCIP execution, claim an old wrong answer, or infer the new policy's performance effect. The proposed repeat must be assessed on its own results, with the old run and its exact source preserved as prior evidence. No operational action was taken by this reviewer.
