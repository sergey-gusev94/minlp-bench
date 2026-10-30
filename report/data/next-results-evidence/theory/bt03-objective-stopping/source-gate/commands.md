# Executed commands and limitations

Source inspection used `git show <pinned-commit>:<path>`, `git ls-tree`, `git rev-parse`, bounded `rg`/`sed`/`cat` reads. Exact copied files/Git blobs are in `immutable-source-manifest.json`. Root authorization, handoff, residual preflight and notes AGENTS were read. No network, Git checkout/fetch, package install, native build, shared-report edit or solver-tree mutation occurred.

Executed from the source-gate packet:

```
python prepare_runtime.py
python census.py
```

`prepare_runtime.py` verified 550 pinned source/configuration files against the existing baseline source snapshot and installed tracked Python files, verified the installed extension against the existing baseline wheel and prior recorded baseline extension hash, then copied the runtime into this packet. `census.py` verified the pinned archive/metadata and every full-set NL byte against its archive member. An initial inline census failed when attempting to decode binary NL as text; the corrected saved script explicitly handles binary headers and leaves binary bounds unknown.

Three separate bounded processes were executed with these environment variables and command, substituting each of `st_iqpbk1`, `ex2_1_8`, `st_bpaf1a`:

```
PYTHONPATH=/home/sgusev/work/minlp-theory-speed-20261030/theory/bt03-objective-stopping/source-gate/runtime \
PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1 \
DISCOPT_MILP_CONCURRENT_CROSS=0 \
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
JAX_ENABLE_COMPILATION_CACHE=false \
timeout 55s \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
capture_baseline.py <name>
```

Each process supplied `threads=1, deterministic=True, max_nodes=1, time_limit=60` to the normal reader-native model solve. The first process was launched with repository cwd, but used absolute packet output paths and disabled bytecode/caches; the latter two used packet cwd. None wrote solver source/build files. All three completed before the 55 s external bound, with no error and native-spatial node-limit outcome; they are not benchmark timing runs. Pass-through in-memory wrappers capture root/sweep/build calls without changing returned solver outputs. A separate post-solve rebuilt objective LP proposal used the existing backend with `time_limit=1.0`; no exact feasibility or dual-bound certification was added.

Executed targeted exact source/trace check:

```
python check_source_gate.py > source-check-result.json
```

It passed. This last command rehashed isolated source/runtime after all observations and checked exact rational coefficient/RHS relations of the three saved pure-bilinear builds. No native reruns, global tests or CI status inspection were performed for the check.
