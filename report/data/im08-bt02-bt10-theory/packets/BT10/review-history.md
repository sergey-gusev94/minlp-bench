# BT10 review history and resolved fixture finding

The first sealed whole payload had target SHA256 `ef3f148f795ebb82ed63ffc42234fa8a35c7ced2af9094457cd5357ab30f18ab`. All 13 original files and that target are copied without alteration under `history/r1`. Full independent first reviews and exact receipts remain under `reviews/a` and `reviews/b`, with verdicts REVISE and CHANGES_REQUIRED. Neither is a vote on the corrected final target.

A1/B1: the original approximate-feasibility point (0,1,1/10^9) violated both z<=q1 by epsilon and the cutoff by 1/4-epsilon. Its rejection did not substantiate the claim of a nearly feasible full-state point. Both reviewers otherwise completed the whole mathematical/report/improvement/source/event/export/cost scope without another required correction. Review A was informed of the reported issue by the lead and explicitly does not claim independent discovery.

Correction: the final checker uses (1/4-epsilon,3/4+epsilon,1/4), epsilon=1/10^9. It verifies the full violated-row list is exactly z<=q1 with residual epsilon; every other box/equality/cutoff row passes. Since f=-1/4>=T=-1/2 the retarget keeps it, so it remains invalid. checks.json records the exact point and residual. RESULTS.md and VERIFICATION.md describe this correction. The mathematical theorem, LaTeX, native/source dispositions and readiness contract are unchanged. This is a material evidence correction and receives a new complete independent pair on the final target. Prior records are preserved, not silently overwritten.

First review/receipt bindings:

- reviews/a/review.md: `22a2fe533f6a3b92f20581380ad8454bbf0c0913a2f410f631d1b9c0f5d286d3`
- reviews/a/receipt.json: `30bd15bc975b0c2db39e8bf99fea4aa892569ed1811adb8dc461bee03be1aef7`
- reviews/b/review.md: `803187ba0baaa3cb13bec3568d246c9df1b2551c1a8f226b6d96c5f88e32018d`
- reviews/b/receipt.json: `a5bcb95642d5a5608de54a67ef885344d125a5807b1d0305bc6d4cf4bf6557d1`
