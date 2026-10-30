# Executed commands and evidence limits

All commands ran locally; no network, installation, native build, solver-tree mutation, feature switch or benchmark dispatch. Source reads used `git show` at the two pinned sources and bounded `rg`/`sed` on the copied files. `prepare.py` copied 137 original source/authority files; the later source authentication also copied harness/scope files and six pinned NL bytes. Rerunning preparation is not a scientific replay and would replace its capture manifest; use `verify_packet.py` instead.

The initial capture attempt failed because q-only provenance uses `source-state.json`, not `sources.sha256`; the corrected capture reads that actual format. The first SCIP reader locator `.c` was missing; Git inspection found `reader_nl.cpp`, which was then captured. These failed locators establish no absence. An exploratory inline native residual print had a syntax error; corrected exact replay produced the recorded failures. No source/correctness conclusion depends on those failed commands.

The immutable Discopt runtime reused from BT03 had all 412 runtime file hashes rechecked before execution. Its provenance records verified baseline package/source/configuration and extension-wheel binding. We ran one numerical observation process at a time, with one library thread. From this packet directory:

```
PYTHONPATH=/home/sgusev/work/minlp-theory-speed-20261030/theory/bt03-objective-stopping/source-gate/runtime \
PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1 DISCOPT_MILP_CONCURRENT_CROSS=0 \
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 JAX_ENABLE_COMPILATION_CACHE=false \
timeout 55s /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
source-gate/capture_baseline.py pooling_adhya2pq > source-gate/discopt-observation.log 2>&1
```

The copied observer was narrowed from BT03: it has no post-solve objective LP. Pass-through wrappers return every original result unchanged and capture root calls, generated models and sweep work. Solve kwargs were `threads=1, deterministic=True, max_nodes=1, time_limit=60`; the external bound did not bind. The trace establishes one native-spatial root observation, not completed-solve performance or a native exact primal. Its inherited diagnostic text mentions the removed checkpoint; the actual script and absence of `post_solve_checkpoint` are authoritative.

The existing SCIP AB5 release binary was rehashed as `b5cef6077b523e2267f1e41590571dba1ae358b08e6ea572699bfaf6fbbdb006`, matching the copied snapshot/build receipt. Its linked-library provenance is inherited from that immutable facility, not independently rebuilt/rehashed here. Settings are saved in `scip.set`, with default presolve and node/time/thread limits. Actual command:

```
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib timeout 40s \
/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/release/bin/scip \
-s source-gate/scip.set \
-c 'read /home/sgusev/minlp-bench-data/minlplib/nl/pooling_adhya2pq.nl' \
-c optimize -c 'display statistics' \
-c 'write transproblem source-gate/scip-transformed.cip' -c quit \
> source-gate/scip-observation.log 2>&1
```

It exited 0 at the one-node limit. The transformed CIP is the full transformed problem, not a dump of the live LP. Numerical solution/bound statistics are not exact certificates. No solver process was repeated to search for favorable outcomes.

The pinned archive and metadata hashes were checked against `data/minlplib.sha256`; all six saved input bytes matched their archive members and names were in the exact 1609-name set. This was a bounded source selection, not a full semantic corpus scan.

Targeted exact author checks, all exit 0:

```
python -B antecedents/notes/research-20261026-bound-tightening/directions/retained-certificate-acquisition/derive.py --output checks/reconstructed-acquisition.json --matrix-output checks/reconstructed-relaxation.json
python -B antecedents/notes/research-20261026-bound-tightening/directions/shared-affine-repair/check_retained.py --repo-root antecedents/notes --package antecedents/notes/research-20261026-bound-tightening/directions/retained-certificate-acquisition --output checks/shared-affine-replay.json
python -B antecedents/notes/research-20261026-bound-tightening/directions/pq-repair-bridge/check_exact.py
python -B antecedents/notes/research-20261026-bound-tightening/directions/pq-native-repair/check_exact.py
python -B antecedents/notes/research-20261026-bound-tightening/directions/pq-repair-bridge/check_retained.py --output checks/five-source-fit.json
python -B checks/check_native_rebase_dense.py > checks/native-rebase-dense.json
python -B checks/check_native_rebase.py > checks/native-rebase.json
python -B verify_packet.py
```

`checks/*.log` retain original outputs. The retained acquisition/matrix reconstructions equal the captured reference JSON semantically. Dense and sparse native replays have identical scientific fields, excluding elapsed seconds and the accurate variant description. The final sparse checker additionally authenticates the entire 175-row layout. Fresh final reviews must assess those changes, rather than infer acceptance from earlier checker passes. No CI or global scientific suite was inspected or replayed.
