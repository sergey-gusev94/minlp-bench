# Required affected-cost correction on the first review core

Core SHA256: 6e3e00ca3a3af9b35bdaf86dba2e4e2c2142deaa46873646c7a5d38a2f069331.

T1's O((M+1)(H+n^2)) TOTAL allocated-record charge is not justified for ordinary Gaussian elimination under T7's definition. An n-by-n matrix has quadratic live storage, but cubic rational/arithmetic temporary allocations can occur over one elimination; the new checker explicitly creates these in inner list/Fraction comprehensions. The simpler conservative repair is O((M+1)(H+n^3)) for both rational work and TOTAL. This defect concerns the paid anchor baseline ledger, not validity of the interval or adaptive enclosure.

This finding was independently communicated before the revised review input and before the author's combined correction disposition was read. The first core was not approved. Its prior bytes are retained by the author. Final review checks the corrected cost statement and affected render against the final manifest; no entire unchanged antecedent review was repeated.
