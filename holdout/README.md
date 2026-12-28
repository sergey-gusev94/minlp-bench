# Numerical draws on the same models

Each of the 1,609 models in [full](../sets/full.txt) has one counterpart in each
of two frozen draws. [Holdout](../sets/holdout.txt) uses the suffix `_h` and
[confirmation](../sets/confirmation.txt) uses `_c`. For example, `gear_h` and
`gear_c` have different target gear ratios. Within each draw, all four gear
formulations use the same ratio, including the one that measures deviations in
millionths.

The study asks whether a solver improvement persists when the numbers change
on familiar models. The original models were available during development.
The variants share their applications and structure. They cannot establish
generalization to unseen applications, and the paired formulations are dependent
observations.

## Reproduce the inputs

Use the pinned MINLPLib installation from [the harness](../README.md). Run
these commands in Bash from the repository root. Set `draw=holdout` for the
first draw. Omitting `--set` also selects `holdout`. Neither draw calls a solver.

```bash
draw=confirmation
scratch=$(mktemp -d "$HOME/agent-work/minlp/draw.XXXXXXXX")
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
~/agent-tools/slot.sh --free
(ulimit -v 4194304; ~/agent-tools/slot.sh timeout 600 python3 -m holdout.generate --set "$draw" "$scratch/$draw")
(ulimit -v 4194304; ~/agent-tools/slot.sh timeout 600 python3 -m holdout.generate --set "$draw" --verify "$scratch/$draw")
```

Each draw writes about 910 MiB into a new directory. If the directory
exists, it checks the files without replacing them. Verification regenerates
each model in memory and checks it against both the file and the draw's frozen
manifest. Column names are unchanged, so the `col` directory
links to the original maps in `$BENCH_HOME/minlplib/col`. The default for
`BENCH_HOME` is `~/minlp-bench-data`. Keep those inputs available.

| Draw | Seed | Manifest |
| --- | --- | --- |
| `holdout` | [First seed](seed.txt) | [First draw](manifest.csv) |
| `confirmation` | [Second seed](../confirmation/seed.txt) | [Second draw](../confirmation/manifest.csv) |

Each manifest records the source, generated name, scenario key, method,
objective sense and SHA-256 digests of both NL files and the column map.
Use the exact inputs in [the pin file](../data/minlplib.sha256). A newer public
download may differ. Both draws use CPython 3.13 on Linux.

## Seeds and duplicate models

The second seed is a single independent 128-bit draw from `secrets.token_hex(16)`,
fixed before generation without consulting solver outcomes. Both sets use the
same transformations and 1,364 scenario keys. Each model starts with
`random.Random(seed + "/" + scenario)`. Selected formulations share a key so
their draws agree across encodings. A key does not identify an independent
sampling unit.

The generator compares SHA-256 digests of the NL bytes after the first line,
which contains the model name. Three pairs of originals have identical bodies.
For `confirmation`, it first collects every original body digest and replays
`holdout` in memory, checking the files against the first manifest. No first-draw
directory is needed. It then visits scenarios in order of first appearance in
`full`. If any body matches an original, a first-draw model or another model
in the second draw, the entire current scenario is redrawn. Retries append
`/1`, `/2`, and so on to the random seed string. Generation stops with an error
after 64 unsuccessful attempts. The first draw retains its original rule of
rejecting a collision immediately.

Some transformations offer few choices. The 35 `circle_clearance` models
have eight wall clearances, 0.03 through 0.10 in steps of 0.01. Seven repeated
their first-draw clearance and needed one retry each. The second manifest's
`retry` column is 1 for those cases and 0 for the other 1,602. The point
packing models have 21 height choices, `gastrans` has 26 price changes and
the clique partitions have only ⌊n/3⌋ possible extra charges for n vertices.
Excluding repeats conditions the second draw on the first. Distinct files
do not imply independent observations or different optima.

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

The `nl_change` column distinguishes three cases. Counts are per draw.

| Change | Models | Interpretation |
| --- | ---: | --- |
| `numbers` | 1,482 | Only numeric data and the instance name change. |
| `explicit_weights` | 115 | A weight is written explicitly on an existing term or variable. |
| `edge_signs` | 12 | Signed edge weights are shuffled on the same graph. |

## Checks before using a draw

The source files come from [MINLPLib](https://www.minlplib.org/), maintained by
Stefan Vigerske and distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
These are modified instances. Each manifest identifies the original and the
transformation applied to it.

For an independent parse, compile [read_nl.c](read_nl.c) against the same
AMPL Solver Library as the primal checker. Continue in the same shell after
generation.

```bash
home=${BENCH_HOME:-$HOME/minlp-bench-data}
deps=$home/conda/scip-deps
cc -O2 -Wall -Wextra -I"$deps/include/asl" holdout/read_nl.c \
  -L"$deps/lib" -Wl,-rpath,"$deps/lib" -lasl -lm -o "$scratch/read_nl"
pairs=()
while read -r n variant; do
  pairs+=("$home/minlplib/nl/$n.nl" "$scratch/$draw/nl/$variant.nl")
done < <(paste sets/full.txt "sets/$draw.txt")
~/agent-tools/slot.sh --free
(ulimit -v 4194304; ~/agent-tools/slot.sh timeout 300 "$scratch/read_nl" "${pairs[@]}")
rm "$scratch/read_nl"
```

This checks parsing, model dimensions, objective senses and sparse entry counts.
It cannot certify feasibility, boundedness or optimality. For 1,240 variants per draw
only the objective records change, so the original feasible region carries over.
The other 369 change at least one constraint, bound or related record. Within
this group, 17 instances with methods marked with `sensitivity` in the manifest warrant
particular attention because they change inputs or equations without a
general feasibility argument. The label is a review flag for those instances.
No generated case has a reference bound.

## Future evaluation

Freeze both solver versions, their options and the [reporting rule](study.md) before
examining outcomes for a draw. Use the ordinary [queue](../tools/README.md)
with `--set holdout` or `--set confirmation` once the set is available on
`main`. Both arms use the same generated inputs under the run directory in
`holdout/` or `confirmation/`. The runner records the draw's manifest digest
and objective senses in `run.json` and rejects a different manifest on resume.
`bench.py check` regenerates missing inputs for solution checks. An offline
report only needs the run artifacts. Reports label finished claims without a
reference as unverified and distinguish failing primal checks.
For selected models, the [independent objective checks](audit.md) can flag
contradictions in reported values without changing the run.

Keep all 1,609 cases in the primary result. Separately report the subset with
unchanged operator sequences, the 17 flagged cases and results by source
family. Count disagreements, invalid solutions and timeouts explicitly.
Avoid using these results to tune the submitted builds. If choices depend on
outcomes from the first draw, a further evaluation on that draw is exploratory.
Keep the second draw separate and fix those choices before examining it.
