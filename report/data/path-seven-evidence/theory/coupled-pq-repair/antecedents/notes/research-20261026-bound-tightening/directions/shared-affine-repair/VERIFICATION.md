# Targeted author verification

2026-10-26. All SR0--SR6 claims require two independent full reviews. These
finite exact checks do not replace proofs or that pair. No solver call,
network research, installation, integration, project-wide verification,
child agent or CI inspection was performed.

Commands actually run from `/home/sgusev/repo/minlp-notes`:

```bash
python3 -B research-20261026-bound-tightening/directions/shared-affine-repair/check_exact.py
python3 -B research-20261026-bound-tightening/directions/shared-affine-repair/check_retained.py --output research-20261026-bound-tightening/directions/shared-affine-repair/retained-evaluation.json
python3 -B research-20261026-bound-tightening/directions/shared-affine-repair/check_retained.py
sha256sum -c research-20261026-bound-tightening/directions/shared-affine-repair/sources.sha256
```

The exact matrix checker passed216 deterministic rational projector/range/
minimum-norm fixtures, with redundant equality rows and empty/single/full
supports. Its final seven boundary groups check empty residual dimension,
full equality rank, singular consistent/inconsistent Grams with explicit
left-null certificates, one-sided active inequalities versus artificial
equalities, and minimum-norm failure despite an alternative feasible
inequality/bound repair. It uses standard-library fractions and exact
row operations, not a numeric pseudoinverse or optimizer.

The retained command uses the frozen reviewed RC acquisition/matrix, checks
the raw OSiL and source-hashed decoder, independently reconstructs every
row, validates the actual primal/bounds/cutoff/objective and raw lower
identity, and constructs a20-variable fixed-input slice. It checks all
constant rows, ten equality rows of rank8 and160 inequality sides including
bounds. Cached A*P evaluation equals direct A*h for every action, followed
by a separate complete original-coordinate row/box/cutoff recheck. All five
minimum-norm proposals fail. The generated JSON stores every patch, target,
full point, proposed objective and violation with exact fractions.

The initial `--output` writes only the explicitly named author file. The
final default invocation recomputes and byte-compares against the record
beside the invoked script without writing. Frozen reviewers can run:

```text
python3 -B <frozen>/check_exact.py
python3 -B <frozen>/check_retained.py --repo-root /home/sgusev/repo/minlp-notes
```

`--output <review-scratch>` is available for independent records. The default
reviewed RC dependency remains at its exact frozen repository path; an
explicit `--package` accepts another complete copy but records its path,
so compare its mathematical fields rather than expect identical provenance
bytes under a renamed dependency path. The only imported external Python
source is the pinned exact raw decoder
`audit/native-structure-fit/check_structure.py`. `check_exact.py` is loaded
beside the invoked retained checker and must be frozen with it. No Gurobi-
creating modules are imported, and bytecode writes are suppressed.

Targeted source inspection used named `rg -n`, `sed -n`, `cat` and directory
listings. An initial listing of the not-yet-created assigned direction
failed; no absence conclusion was drawn. Some combined source reads were
truncated and were replaced by focused relevant excerpts. No repository-
wide verification, empirical solver experiment or CI outcome is inferred.

Final exact runs, source-hash validation and authored-file whitespace checks
are recorded under `checks/shared-affine-repair-author/`. The proof of the
general dense cost is analytical, not inferred from finite runtimes. The
retained original-gap theorem is a declared reviewed dependency; the new
checker does not claim to reprove it merely by reading its scalar output.
