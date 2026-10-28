Approved the test-only baseline successor `820448400fca8c211672399974035ce8f2b3eeac` and publication head `9295b90284b4d98f1c2704d2dfa2b6239231b04d`. Their complete Git trees are equal. Relative to approved `15634418c7c877fdf94502beed302c31db68bbfe`, the only change is the entropy test file; all production and all prior 152 qualified test source bytes remain identical. The complete core approval `70264dd1…` therefore remains the production basis.

The added regression checks undefined negative entropy before and after simplification and preserves the valid zero endpoint. The existing positive-fold shape checks now use x∈[0.25,1], where their strict logarithm domain is satisfied. Other tests keep their original setup.

I independently ran all 8 entropy groups in Debug and Release:8/8 pass per mode. I verified the test/binary hashes and all 436 linked object hashes per mode. The initial a568 obsolete-shape failure is preserved as intermediate evidence. No broader rebuild or mathematical reproof is needed for unchanged production.

This approval does not complete any feature requalification or authorize remote actions, benchmarks, defaults or merges. Prior clock and custom-plugin scope caveats remain.
