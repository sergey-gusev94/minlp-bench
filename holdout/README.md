# Numerical holdout

Each of the 1,609 models in [full](../sets/full.txt) has one counterpart in
[holdout](../sets/holdout.txt). For example, `gear_h` uses a new target gear
ratio. All four gear formulations use that same ratio, including the one that
measures deviations in millionths.

The study asks whether a solver improvement persists when the numbers change
on familiar models. The original models were available during development.
The variants share their applications and structure. They cannot establish
generalization to unseen applications, and the paired formulations are dependent
observations.

## Reproduce the inputs

Use the pinned MINLPLib installation from [the harness](../README.md). From
the repository root, these commands generate and verify the models locally.
They do not call either solver.

```sh
python3 -m holdout.generate holdout/generated
python3 -m holdout.generate --verify holdout/generated
```

The first command writes about 910 MiB into a new directory. If the directory
exists, it checks the files without replacing them. Verification regenerates
each model in memory and checks it against both the file and the frozen
[manifest](manifest.csv). Column names are unchanged, so the `col` directory
links to the original maps in `$BENCH_HOME/minlplib/col`. The default for
`BENCH_HOME` is `~/minlp-bench-data`. Keep those inputs available.

The [seed](seed.txt) and scenario key determine a model's random stream.
Selected formulations share a key so their draws agree across different
encodings. The key does not identify an independent sampling unit. The manifest
records the source, generated name, scenario key, method, objective sense and
SHA-256 digests of both NL files and the column map. Use the exact inputs in
[the pin file](../data/minlplib.sha256). A newer public download may differ.
The frozen set was generated with CPython 3.13 on Linux.

## What changes

- For a linear cost vector, prices typically change by 3–10 percent in either
  direction. Equal prices usually stay tied. When all prices coincide, the
  generator varies them by column. This also applies to `forest`, where the
  positive contributions are fixed by equations.
- For nonlinear costs, the generator can change the linear part, reweight
  whole terms, or increase the magnitude of diagonal coefficients in a
  semidefinite quadratic. For two concave forms with implicit unit diagonals,
  all cross terms shrink together, preserving concavity.
- The facility and service models use new coordinates and prices. The
  autocorrelation and tournament models keep the sequence lengths and
  schedules, with new weights on their interactions. Other families use
  changes such as new observation targets, flow costs or risk weights.
- Some models have no objective or minimize just one output variable.
  Changes can then involve a physical input, an equation defining the output,
  a bound or a row limit. The three equilibrium models keep the starting
  value of the changed fixed input in sync.

The variants keep the variables, their types, the constraints, the objective
sense and the pattern of variable occurrences. An implicit unit coefficient
can become an explicit multiplication. In signed graph partitions, minus signs
move between existing edges. The serialized expression trees can therefore
differ. A changed input can leave the optimizer or even the optimal value
unchanged, especially when a relaxed limit was slack.

The manifest's `nl_change` column distinguishes three cases.

| Change | Models | Interpretation |
| --- | ---: | --- |
| `numbers` | 1,482 | Only numeric data and the instance name change. |
| `explicit_weights` | 115 | A weight is written explicitly on an existing term or variable. |
| `edge_signs` | 12 | Signed edge weights are shuffled on the same graph. |

## Checks before using the set

The source files come from [MINLPLib](https://www.minlplib.org/), maintained by
Stefan Vigerske and distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
These are modified instances. The manifest identifies each original and the
transformation applied to it. Three pairs of originals have identical model
bodies under different names. The generator rejects any duplicate generated
body or exact match to any original after ignoring the name line.

For an independent parse, compile [read_nl.c](read_nl.c) against the same
AMPL Solver Library as the primal checker. This example runs in Bash from the
repository root after generation, using a new scratch directory.

```bash
home=${BENCH_HOME:-$HOME/minlp-bench-data}
deps=$home/conda/scip-deps
scratch=$(mktemp -d "$HOME/agent-work/minlp/holdout-read.XXXXXXXX")
cc -O2 -Wall -Wextra -I"$deps/include/asl" holdout/read_nl.c \
  -L"$deps/lib" -Wl,-rpath,"$deps/lib" -lasl -lm -o "$scratch/read_nl"
pairs=()
while read -r n; do
  pairs+=("$home/minlplib/nl/$n.nl" "holdout/generated/nl/${n}_h.nl")
done < sets/full.txt
~/agent-tools/slot.sh --free
(ulimit -v 4194304; ~/agent-tools/slot.sh timeout 300 "$scratch/read_nl" "${pairs[@]}")
rm "$scratch/read_nl"
rmdir "$scratch"
```

This checks parsing, model dimensions, objective senses and sparse entry counts.
It cannot certify feasibility, boundedness or optimality. For 1,240 variants
only the objective records change, so the original feasible region carries over.
The other 369 change at least one constraint, bound or related record. Within
this group, 17 instances with methods marked with `sensitivity` in the manifest warrant
particular attention because they change inputs or equations without a
general feasibility argument. The label is a review flag for those instances.
No generated case has a reference bound.

## Future evaluation

Freeze both solver versions, their options and the reporting rule before
examining outcomes. Use the ordinary [queue](../tools/README.md) with
`--set holdout` once this set is available on the branch the workflow uses.
The runner generates the same inputs for both arms under the run directory
and records the manifest digest. It rejects a different manifest on resume.
Solution checks use the generated models. Reports label finished claims
without a reference as unverified and distinguish failing primal checks.
For selected models, the [independent objective checks](audit.md) can flag
contradictions in reported values without changing the run.

Keep all 1,609 cases in the primary result. Separately report the subset with
unchanged operator sequences, the 17 flagged cases and results by source
family. Count disagreements, invalid solutions and timeouts explicitly.
Avoid using these results to tune the submitted builds. Any later evaluation
of changes chosen from these outcomes would be exploratory.
