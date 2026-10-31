# Review A initial affected-contract finding

Candidate content manifest reviewed initially: 51a4924903b6e518afac7e40352e84783e2afc0e6ba3ded48b51c13c43da21b7.

The fallback prose said that arbitrary nonaffine per-count centers could use a root-bit `(last_bit,count)` cycle DP. That state needs an authenticated decomposition into vertex/edge-local costs; it is insufficient for arbitrary nonlocal binary polynomials. This was a real source-contract overstatement outside the main affine-center theorem. I sent the concrete finding to the parent before final approval. No final PASS was issued for that candidate.

The author preserved the earlier candidate at history/candidate-r2, restricted this fallback to local costs, explicitly deferred nonlocal interactions and refreshed the report/manifest. I checked the changed paragraph and its final rendering. The main theorem, exact checker and source dispositions did not change. This finding is resolved by manifest 6a821b55570479dd1e69c9603c7c6706b50b69b2ef604318b035e4020c72af58.
