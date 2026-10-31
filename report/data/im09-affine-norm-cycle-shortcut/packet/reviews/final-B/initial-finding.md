# Preserved initial review B objection

Initial content manifest: 51a4924903b6e518afac7e40352e84783e2afc0e6ba3ded48b51c13c43da21b7.

The paragraph beginning “For arbitrary nonaffine per-count centers, a direct cycle DP...” overstated the `(last_bit,count)` state contract. That state and its O(nK) arithmetic/O(K) working-state bound require authenticated vertex/edge-local center costs. A general binary polynomial can contain nonlocal interactions that the last-bit state cannot evaluate. A supplied collection of per-count optimum values also does not establish a local decomposition.

I reported this directly before learning the other reviewer had the same finding. The author preserved the previous development/TeX/PDF/text/images/manifest in history/candidate-r2 and narrowed the fallback paragraph, explicitly deferring nonlocal interactions. The main affine-center bounded theorem and checker code were unchanged. This objection is resolved in manifest 6a821b55570479dd1e69c9603c7c6706b50b69b2ef604318b035e4020c72af58; the initial candidate is not approved retrospectively.
