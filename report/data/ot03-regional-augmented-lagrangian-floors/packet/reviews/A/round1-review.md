# OT03 final scoped review A, first candidate

Verdict: REVISE one narrow checker-quality issue. This is not a mathematical rejection or a request for a wider review.

Candidate core manifest SHA256: 40a34249f34181decd3c0217609248c0f31065c6dbeed3d2bee2ab5bdc416c58.

All 15 core entries and 3,916 evidence entries verify. The new exact checker reproduces exact-results.json byte for byte with 50 named checks. Both immutable complete source tree inventories reauthenticate; 26 captured Git blob IDs match their complete bytes and exact tree membership. All 3,848 retained archival identity records agree with the inventory. The new proofs, fixtures, PSD certificates, robust split minimization, objective mapping, full coverage, exact delta conditions, current affected source routes, deferred payoff decision and preservation of historical neutral/tight evidence pass. Full TeX and development were read; extracted PDF text and all eight retained page images were independently inspected with no clipping or overlap.

Finding: the eight `invalidate_*` checks at the end of check_exact.py mutate a dictionary then assert `other != base`. They cannot reject reuse and do not exercise a certificate owner/lifecycle implementation. They test dictionary inequality rather than the changed behavior or an enforced contract. The user's AGENTS instructions require distinct confidence and prohibit coverage-only tests. The smallest coherent repair is to remove these eight checks, retain the explicit documented owner/invalidation contract, and report the remaining 42 substantive named checks. No speculative native event/cache framework or new validator is needed. Preserve this candidate and review before repairing. This does not alter substantial theory, so the existing reviewers can narrowly check the changed checker/count/report bindings.

No archived/native solver program, build, experiment or mutable solver-checkout read occurred. New verification output and command/source hashes are retained in reviews/A/final-verification.json and companion files. Existing preparation was left unchanged.
