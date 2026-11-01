REQUEST_CHANGES — complete-tooling-SOURCE review B. Full scope: true.

I independently reviewed the entire frozen tooling proposal, both module deltas and their exact pre/postimages, the new test module, application helper, application contract, failure history and administrative fixtures. I did not read sibling current tooling reviews. All 8,555 candidate manifest members verify. This review is bound to:

- MANIFEST.json: `e265994672570bc7e2a25dec697199afefd6514197156bac67153a2ff99634a4`
- APPLICATION.json: `b035c25a6368de499178d1066e626c05adabe56914efb19686af5cbf53df70de`
- tooling.patch: `b0111a4105b6530053d8d9cfb868f16490551019bd74d937e4cc20245bb7e41c`
- apply_tooling.py: `a811dce29f4ec055d917aff9ba19bf51fd7fa13847ac0f9e3c46c95890296154`
- Assigned TASK.md: `6f4de89daca4219308bb5316ef60b0dcb228b96d9d73488ee35f0f6e8d5e51bd`

One required change: reject symlinked application targets (P2, SOURCE-B-01).

In `apply_tooling.py:19`, `state()` follows symlinks and returns None for a dangling symlink. The preimage checks at line 38 therefore accept both a same-content symlink replacing an existing module and a dangling symlink at the newly added test path. The writes at line 67 follow that link. Postimage verification follows it too and reports COMPLETE even though the helper wrote outside its configured TARGET. Rollback and recovery use the same unguarded write primitive at line 74.

I reproduced both cases with the unchanged helper in a minimal private fake root. One external referent changed; another was created through a dangling link. Both calls reported COMPLETE. Every path involved remained inside this assigned review output. `test_apply_path_safety.py`, its failing log, `apply-path-safety-observed.json` and `apply-dangling-path-observed.json` retain the exact evidence. No actual report file was involved.

ROOT should add one small target-path validator before any mutation: require each target to resolve to its canonical allowed location under TARGET, reject symlink components including dangling links, and distinguish an absent new test from a dangling symlink. Use it for apply, rollback and recovery while retaining the exact byte guards. Add the focused refusal regressions. This finding concerns the complete package; I made no production edit.

The legacy admission design otherwise withstood the reviewed checks. `source_history` retains physical event and descriptor ownership. The b937 checkpoint restricts this branch to the six exact released feature/candidate/run/PR combinations, the historical predecessor and options, one source event and explicit current selection. Existing topic/source maps, accepted history, frozen layers and transitive inputs stay fixed. No new topic or feature is added. The current source projection removes obsolete historical performance fields.

The path requires the independently validated preceding actual b4 freeze, completed workflow identity and UTC order, the frozen runner/profile, own-BASE origin and canonical hashes, and bound cohort/noise context. SOURCE requires two distinct complete exact-final records with release-original hashes. DATA requires two distinct complete new-run records with bound distinct originals, exact evidence/context and completion times. ROOT must explicitly accept accuracy and judgment; OFF alone does not pass. Correctness, explained losses for ON, override reason, no merge and default-off checks remain separate. These records bind administrative assertions; ROOT and DATA reviewers still own their scientific truth.

The existing extension path keeps its rules: the extracted DATA block is byte-identical. I reconstructed tooling.patch exactly from the application pre/postimages. The narrow frozen-closure walker serves byte preservation and does not claim to change include-graph policy. I found no additional material complexity defect; the application repair can remain local.

Independent execution evidence:

- 84 current owned tests passed: 72 unchanged extension/history/interleaving/baseline tests and 12 proposed legacy tests.
- 15 new authority and boundary tests passed, including fully rebound ROOT/SOURCE/DATA mutations, duplicate originals, missing original bytes, missing sol model, UTC, canonical paths/symlink escapes in evidence, current selection, frozen descriptor and ON/loss gates.
- Six released-source positive cases passed with real twelve released SOURCE originals and unmodified Snapshot transport. DATA, numerical values and ROOT authority stayed visibly synthetic.
- Ten minimal fake-root apply/rollback tests passed, covering exact apply/rollback, changed targets/guards/protected originals, staged paths, approval/review binding, mixed state, receipt placement and injected write failure restoration.
- Two helper target-path refusal tests failed, proving SOURCE-B-01. The first staging-fixture attempt had a review-test mock error; its source, log and result remain as `.attempt-01`. Correcting the mock produced the ten passing guard cases; candidate code was unchanged.
- Fresh read-only before/after loader normalizations match across all returned fields, including graph content except reader callables, and produce identical impact output. Matrix69, ledger82, current51 and baseline-events2 remain unchanged; b4 remains frozen. `no-admission-equivalence.json` records this result.

The actual-report checker was not rerun. The candidate's sealed base/overlay summaries disclose the same pre-existing duplicate-label failure in main.tex. It is neither fixed nor newly attributed to this patch. Saved driver programs were read as data and not executed. Current owned tests import their current tooling/checker dependencies only.

All 476 protected original report files are byte-exact and unstaged before and after review. Actual tooling preimages and registry/pin guards are unchanged. The harness remains at 255831890a6a446257916e8f9e2df039976a9456; its local checkout is main and the named measurement branch is absent locally, so no remote branch state is asserted. No ref or runtime change was made. Discopt recovery remains held. No actual application, rollback, admission, pin, publication, new DATA/scientific judgment or experiment occurred.

All private fixtures, exact source originals, failed attempts, logs and runtime dependencies are retained. No disposable tree was removed. `receipt.json`, `MANIFEST.json` and `SEAL.json` complete the handoff. ROOT must repair and refreeze the helper before treating the complete package as passing SOURCE review.
