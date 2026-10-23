# minlp-bench

Benchmark harness for comparing solver changes against a fixed baseline on
MINLPLib. The benchmark runner on the experiment server is attached to this
repository only.

## Solver repositories and baselines

Each benchmark compares a candidate commit with the `baseline` tag of its
solver repository.

| Repository | Baseline (`baseline` tag) |
| --- | --- |
| [discopt-dev](https://github.com/sergey-gusev94/discopt-dev) | Official `jkitchin/discopt` `main` at `73318f448645cb1a8a05ff090154120810632649` (2026-10-22), the last `main` commit whose full CI passed |
| [scip-dev](https://github.com/sergey-gusev94/scip-dev) | Official SCIP `v10.1.0` (`c8e5737a847219d2811f7dfbd7cc6aa5b96df684`), committed as one snapshot commit with an identical source tree |

The SCIP repository omits upstream history because an old upstream commit
contains a file larger than GitHub's 100 MB limit. The local clone keeps the
official repository as the `upstream` remote.
