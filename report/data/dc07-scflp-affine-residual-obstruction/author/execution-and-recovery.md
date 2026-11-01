# Execution receipts and recovery

All programs used for substantive checks are new standard-library Python files authored in this assigned directory. Historical programs were treated only as bytes. The interpreter version is recorded in the guard, authentication, calculation and replay stdout. The first discovery-only inline read and its retention exception are disclosed in `limits-and-costs.json`; `reader-discovery-v1.*` is a fresh replay, not an original execution receipt.

| Program and arguments | Named inputs | Retained stdout/stderr/status |
| --- | --- | --- |
| `python3 guard-v1.py before` | External preserved-worktree.json and its 476 files; read-only Git H/R state | `guard-before-v1.stdout.json`, `.stderr.txt`, `.status.txt` |
| `python3 authenticate-v1.py` | Task/common/brief, five shared indices/seal, E08–E12/E14–E18, old packet/candidate members, immutable Git ab5/b4 | `authenticate-v1.stdout.json`, `.stderr.txt`, `.status.txt` |
| `python3 tensor-certificates-v1.py` | Complete cap41.cap and authenticated E11 map; fixed assigned facility/demand identities encoded in the retained program | `tensor-certificates-v1.stdout.json`, `.stderr.txt`, `.status.txt`; semantic map, certificates and results |
| `python3 replay-serialized-v1.py` | Saved CAP map, certificates, results and original CAP bytes | `replay-serialized-v1.stdout.json`, `.stderr.txt`, `.status.txt` |
| `python3 reader-discovery-v1.py` | Complete shared evidence-index/source-bindings JSON | `reader-discovery-v1.stdout.txt`, `.stderr.txt`, `.status.txt` (fresh discovery replay) |
| `python3 guard-v1.py before-handoff` | Same protected files and read-only Git H/R state | `guard-before-handoff-v1.stdout.json`, `.stderr.txt`, `.status.txt` |
| `python3 seal-v1.py` | All final private files and exact external references | `seal-run-v1.stdout.txt`, `.stderr.txt`, `.status.txt`, `MANIFEST.json`, `seal.json` |

The shell receipt pattern redirects stdout and stderr into fresh paths, writes the observed exit status, then returns that status. All successful substantive runs have status 0 and empty stderr. No failed calculation version was discarded. The seal program retains its receipt internally before hashing it and checks the complete result after writing the terminal seal. On a sealing error it preserves a separate failure receipt; it never overwrites an earlier result.

Recovery mapping is lossless within the stated external-input retention contract:

- Complete old source, data, reviews, history and failure artifacts remain at the exact external paths and hashes in `authenticate-v1.stdout.json`; immutable source identity also includes revision/path/blob.
- `cap-token-map-v1.json`, `certificates-v1.json` and `results-v1.json` can be regenerated from the retained calculation program and the two exact named external inputs. The program uses exclusive creation for its outputs, so a later authorized recovery must use a fresh assigned directory rather than overwrite evidence. The elapsed-time field will differ and is not part of the mathematical claim.
- Every sparse variable export expands deterministically from the identity/default rules in the certificates. No original coordinate requires another oracle or generator.
- Handwritten development, handoff, binding, cost and recovery documents, every program and every run receipt remain retained originals, indexed by the manifest. They are not disposable merely because their mathematical outputs are reproducible.
- `MANIFEST.json` lists all regular final private files except itself and `seal.json`. The terminal seal binds the manifest and its exact file set, every external reference, protection/readback results and readiness flags. It excludes its own hash to avoid circularity.

No cleanup was performed. Actual freed bytes: **0**. No unique evidence, another task's files, or shared history was removed. No cache, build, solver process or temporary checkout was created. All writable paths were inside this assigned output directory. Before-work and before-handoff guards check all 476 protected hashes and verify none is staged, and require H clean at `255831890a6a446257916e8f9e2df039976a9456`. Concurrent unprotected R changes belong to its publisher and are outside this input scope.
