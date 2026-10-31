# Separate baseline correctness discoveries

These reviewed, feature-free fixes are separate from solver-speed measurements. The frozen baseline has not moved and no baseline ledger event or benchmark run is recorded. Integer-secant repairs a Debug abort while the original Release reproducer is correct; log-domain repairs a wrong optimum/false infeasibility with a concrete dual-fixing trace.

The selected proof, test/reproduction and review records retain their original bytes and hashes. They include the minimal source patch and pinned full regression patch; neither an upstream PR nor current-master test execution is implied. Publication links are added separately when available, and all PRs remain unmerged.
