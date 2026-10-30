# Targeted verification

26 October 2026. All commands ran in `/home/sgusev/repo/minlp-notes` and
wrote only inside the assigned `directions/integer-events` directory. No
solver integration, dependency installation, external research, project-wide
test suite, or CI inspection was performed.

## Exact mathematical checks

Command actually run:

```sh
python research-20261026-bound-tightening/directions/integer-events/check_events.py > research-20261026-bound-tightening/directions/integer-events/check-results.json
```

Result: exit status **0**, `status: PASS`. The saved
[check-results.json](check-results.json) records:

* 1,755 complete closure paths over integer subboxes and three starting
  cutoffs, including initially empty cases.
* 6,790 exact comparisons between event-word replay and a separate direct
  coordinate-support/rounding iteration.
* 10,028 face LP queries on those counted paths, with the per-path
  `2n(W+1)` bound checked and no repeated visited box.
* Exact threshold lists for a line, separable binary box, binary cascade,
  wider cascade, parity equality, and rebuilt square relaxation.
* The two cache-indistinguishability instances and two bounded-feasibility
  reduction fixtures.

The checker uses only Python's standard library. LPs are solved by enumerating
vertices with `fractions.Fraction` and exact Gaussian elimination, in at most
three dimensions. The comparator independently adds the closed objective
cutoff, computes coordinate ranges, rounds, and repeats. It does not use the
face-minimization event procedure. Boundaries are tested at exact event
values, between consecutive events, and on either side. Negative bounds,
negative objectives, ties, singleton coordinates, infeasible faces, and
lower-dimensional polyhedra occur in the fixtures and seeded panels.

These are finite consistency checks. They do not prove the general theorems,
establish publication novelty, satisfy independent review, or demonstrate
practical speed. The checker is exponential vertex enumeration and is not the
polynomial exact LP algorithm assumed conditionally in the draft's cost bound.

## Source comparison

Read the root and research `AGENTS.md` and research `PROGRAM.md`. Used bounded
`rg` searches and selected `sed`/`cat` reads of the source paths and theorem
locators recorded in README §1. Directly checked local primary-source passages
in Gleixner 2017 §§2.3/3.1/3.2, Belotti 2012 §1.1.4, and Caprara 2010 §§4/7.
This found binary face probing/strong branching and finite integer convergence
as important antecedents, and the draft explicitly excludes those ingredients
from its novelty claim. The October 8 strict-sublevel event note is also
explicitly distinguished. No external source was accessed.

## Review status

All result identifiers remain pending two independent mathematical reviews;
see [REVIEW.md](REVIEW.md). No CI result is reported.

## Artifact checks

The following targeted command was also run, with exit status 0 and output
`PASS: checker syntax, saved JSON, and 5 local Markdown links`:

```sh
python - <<'PY'
import ast
import json
import re
from pathlib import Path
root = Path('research-20261026-bound-tightening/directions/integer-events')
ast.parse((root / 'check_events.py').read_text())
result = json.loads((root / 'check-results.json').read_text())
assert result['status'] == 'PASS'
links = []
for source in root.glob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', source.read_text()):
        assert (source.parent / target).exists(), (source, target)
        links.append(target)
print(f'PASS: checker syntax, saved JSON, and {len(links)} local Markdown links')
print('Artifacts: ' + ', '.join(sorted(p.name for p in root.iterdir())))
PY
```

`git diff --check -- research-20261026-bound-tightening/directions/integer-events`
returned status 0, but these new files are untracked, so that command is not
evidence of their whitespace quality. `git status --short` restricted to the
assigned path showed only this new directory. Neither command inspected CI.
