Diagnostic raw base identity check

PASS. All 1,609 complete RAW base JSON records in diagnostic 40555497107 are identical by instance to the preserved base records in native Boolean repeat 40540761157. Parsed whole-record dictionaries match with zero field differences. The original JSON line bytes also match for every base record after matching by instance; file ordering and candidate-arm records are outside that byte-identity claim.

This read-only check compares every stored raw field, including unrounded wall/solver times, CPU assignment, process return code, killed flag, status, objective, bound, nodes and output_tail when present. It is distinct from the prior 11,263 CSV base-field comparisons, which covered seven rounded/published fields per instance. No solver/server action, tests, statistical replay, recommendation or causal inference was made. It confirms reuse of identical saved observations, not a fresh simultaneous-arm self-comparison or new noise reference.

Input files:
- `/home/sgusev/work/minlp-campaign/downloads/40555497107/bench-40555497107/results.jsonl`: SHA256 `7e55747e59d9b4d18a5c3b77d0aa650eb188d7d643ae233e11d7346a3c31748e`.
- `/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl`: SHA256 `4ef79246a5ae05e33f586b5e92b156270d85dfceb1369826e2a95df2da6e31b5`.

Exact union of raw field names in each input: `arm`, `bound`, `cpu`, `killed`, `name`, `nodes`, `objective`, `output_tail`, `rc`, `solver_time`, `status`, `wall`.

Canonical instance-sorted complete-record SHA256 is `cf2943b643d1ca3f33121400552661ef826165d61e27230de1222ab90bf46a28` for both inputs. Instance-sorted original JSON-line-byte SHA256 is `67c3ea4040442d8b1c94de08ab9d619485d1e77c16090f6e401bb48a1bad84cc` for both. The complete mixed-arm file hashes differ because their candidate observations belong to different runs.
