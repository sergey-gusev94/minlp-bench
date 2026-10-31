# Independent scoped SCIP mathematical and arithmetic review

Reviewer: `/root/integer_energy/math_review`, independent of the implementation author.

Reviewed `src/scip/presol_integerenergy.cpp` at SHA-256 `ac45a9c18c746c12a775c314c2c860eb67289f030f2a1ef8117de32c8de6e05e`, plus its header, plugin/build registration changes, and the five test groups present at review. No commit-bound final approval or local SCIP test outcome is claimed in this scoped receipt.

No correctness finding in the reviewed source. The exact graph-square proof is valid. Relaxing original variable bounds to all integers preserves a valid lower bound; it can only weaken the certificate. Only explicit integer/binary variable types enter the proof. The original nonlinear expression tree is captured through a bounded polynomial grammar; unsupported children are read and refused even under zero coefficients. The plugin confirms the corresponding transformed row exists and is enabled, and refuses modifiable, unchecked or unenforced rows. The switch is off by default and the callback returns immediately after reading it when disabled.

The bounded dyadic arithmetic was checked for integer overflow, comparison sign/zero cases, normalized mantissas, widely separated exponents, and floor division. Mantissas remain within `2^60`; multiplication/addition explicitly refuse excessive values; equal-top-bit comparison shifts stay within unsigned 64-bit storage. The candidate integer loop cannot overflow because its floor is bounded by the checked quotient inputs.

Independent check: extracted the actual dyadic code into `/tmp/minlp-energy-review/test.cpp`, compiled with

```sh
g++ -std=c++11 -O2 -fsanitize=undefined -fno-sanitize-recover=all \
  /tmp/minlp-energy-review/test.cpp -o /tmp/minlp-energy-review/test
```

A fixed-seed Python driver generated 24,000 operations, including cap endpoints, zero, negative values, and exponents from -1100 through 1100. Every accepted output agreed with an independent `fractions.Fraction` oracle: 6,000 comparisons, 1,287 accepted sums, 2,948 accepted products, and 437 accepted floors. Refusal is permitted by the bounded arithmetic contract. UBSan reported no finding.

The same independent theorem audit checked all six original `ball_mk3_*`/`ball_mk4_*` row certificates and 600 random rational quadratics against full enumeration; details are recorded in the discopt independent review receipt.

Suggested extra regression coverage: an unsupported hidden-domain expression, a disabled original row, and a quadratic with a non-half-integral center. These suggestions do not identify a current code defect. The author and final reviewers still need to record actual native test results, activation, off-checks, and a final commit-bound review.
