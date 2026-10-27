This adds a default-off presolver for binary capacity models whose positive rank-one quadratic objective lies on a dense mixed-radix resource lattice. A global carry-fee bound and at most one local contraction retain every minimizing resource; the producer evaluates at most three canonical candidates and fixes the model only when an exact attainer satisfies the complete unchanged original/live source. Unsupported source, metadata, arithmetic or work leaves the normal solve unchanged.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Candidate: `842a7f9fdcba2bd9dd33be6e36f0821859e5b499`. Switch default: `presolving/resourceband/enabled=FALSE`; decision `cand_opts`: `presolving/resourceband/enabled=TRUE`.

Local validation: 29 committed tests pass, including 60 exact original-mask oracle models and native ownership regressions; producer/test UBSan also passes. Three actual NL fixtures activate and return exact optima -40000, -18788 and -14387 with zero nodes and LP iterations. Repeated baseline/off solves on four models match status, objectives, bounds, nodes and every LP iteration category. No local timing claim.

Affected structure is the admitted full binary source with at most 32 bits, one free carrier and 64 rows, the first four affine rows, normalized capacity 257..8190, integral curvature/fees and bounded exact arithmetic; extra rows must be attained by the certified relaxed optimizer. Source-only census: 448/1609 headers selected, 447 parsed, 2 full source captures, 0 accepted proofs; one unsupported-tanh reader error. The parsed official affected list is empty. No official benefit is claimed.

Two full independent reviews, including GPT gpt-6.1-sol, approve this exact commit without required changes. Server decision and report integration are pending. No merge is requested by the author. Root coordinates publication and protocol runs.

