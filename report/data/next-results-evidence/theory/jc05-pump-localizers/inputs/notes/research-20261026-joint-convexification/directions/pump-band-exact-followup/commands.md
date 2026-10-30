# Actual scoped commands and results

All commands ran in `/home/sgusev/repo/minlp-notes`. Every write was under
`research-20261026-joint-convexification/directions/pump-band-exact-followup`.
No child agent, external browser, network call, download, installation,
solver integration, commit, project-wide check, or CI inspection was used.

## Discovery and prerequisite reads

These scoped discovery commands were run, with the stated results:

```sh
pwd
cat AGENTS.md
rg --files -g 'AGENTS.md' -g '*pump*' -g '*moment*' -g '*band*' research-20261026-joint-convexification
rg --files research-20261026-joint-convexification/directions/pump-moment-hull research-20261026-joint-convexification/directions/pump-cubic-ideal-followup research-20261026-joint-convexification/directions/pump-head-band-cuts research-20261026-joint-convexification/directions/pump-band-exact-followup
```

The final command returned the three prerequisite inventories and exit 2
because the assigned output directory did not yet exist. It was then
created only inside its authorized path. An initial scoped source query
included nonexistent `sources` and
`research-20261026-joint-convexification/sources` directories; it returned
exit 2. Followup discovery used the actual `literature/papers` directory.
No parent or sibling project was searched.

The three prerequisite author notes were read with `cat`; the remainder of
the first note was also read using

```sh
sed -n '350,620p' research-20261026-joint-convexification/directions/pump-moment-hull/note.md
```

The notes identify the established fixed-head Laurent result, product
superlevel deduction, and rational nine-by-nine localizer. None was treated
as a new claim. No reviewer verdict file was opened.

Local source discovery used these exact scoped patterns:

```sh
rg --files literature/papers -g '*fulltext*' -g '*paper.md' | rg 'he2024|huang2019|basu|scheiderer|lasserre|moment|semi.?algebraic|renegar'
rg --files literature | rg 'basu|raag|renegar|real-algebra|quantifier|scheiderer'
rg --files literature/papers -g 'fulltext.md' -g 'paper.md' | rg 'explicit|subdivision|tawarmalani2013|pottmann2000|bronshteyn1975'
```

They located retained primary sources. One bounded search in `notes`,
`results`, and the three prerequisite directions used the pattern
`quantifier|cylindrical|Bernstein|critical point|resultant|Carath.odory|non.spectra|Scheiderer|support oracle|separation oracle|Hausdorff`.
Its output was too broad, so subsequent comparisons were narrowed to the
three prerequisite directions, the scalar-cubic result, the waterno2 paper
section, and the two pump/moment literature files. The narrowed pattern was
`fixed.ratio|radial|ray.*moment|ratio.*grid|head.*interpol|flow.speed ratio|flow/speed|second.order.*approx`.
No equivalent construction appeared in those inspected passages; that
search result is not a novelty proof.

## Frozen source and original-document reads

A `python3 -B` heredoc copied the 16 explicitly listed files in
`inputs.sha256.json`, recorded their SHA-256 hashes and sizes, and wrote
only their copies under `frozen`. It reported:

```
Frozen 16 inputs; bytes 6035820
```

After this, proof work referred to these copies. Original model reads
included these commands before or after freezing:

```sh
sed -n '300,338p' research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms
sed -n '1637,1663p' research-20261026-joint-convexification/directions/pump-band-exact-followup/frozen/research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms
sed -n '1,110p' research-20261026-joint-convexification/directions/pump-band-exact-followup/frozen/research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms
```

Additional scoped `rg -n` reads selected the literal equations
`e44/e50/e75/e168/e174/e222/e228/e240/e246/e264/e282/e468/e498/e516/e564/e570/e618/e624/e684/e690/e720/e721/e900-e903/e924-e927/e1170-e1180`
and the bounds of their retained coordinates. These confirmed the head,
network loss, active flows, tariff, gate order, monomials and cost bounds.
A subsequent bound query confirmed all six first-pump tariffs/caps and
the later level boxes. The positive-variable declaration was read directly
and is checked by the new script.

The source literature was read using:

```sh
sed -n '3690,3875p' literature/papers/huang2019-optimal-operation-of-water-supply/fulltext.md
sed -n '510,575p' literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md
sed -n '285,375p' research-20261026-joint-convexification/directions/pump-band-exact-followup/frozen/literature/papers/basu2011-algorithms-in-real-algebraic-geometry/fulltext.md
pdftotext -f 18 -l 21 -layout research-20261026-joint-convexification/directions/pump-band-exact-followup/frozen/literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf -
pdftotext -f 12 -l 14 -layout research-20261026-joint-convexification/directions/pump-band-exact-followup/frozen/literature/papers/basu2011-algorithms-in-real-algebraic-geometry/original.pdf -
```

The PDF reads restored missing moment equations and confirmed that the
retained 2011 Basu quantifier-elimination theorem is **2.16**, while 2.18
is a definition. The original-source locator for Huang was read in its
fulltext extraction; its original PDF was frozen for independent reviews.
The report does not claim that a `pdftotext` command was run on Huang.

The existing scalar moment result and waterno2 source analysis were read
with scoped text searches and `sed`, including the equal-flow proof at
lines 165--185 of the latter frozen section. A bounded read of
`results/fixed-parameter-linear-fibers-np-membership.md` located a nearby
algorithm-source reference; it is not used as proof of the new result.

## Targeted arithmetic verification

The new checker was run twice, first for the full interpolation/source
arithmetic and then after adding source markers and cone boundary cases:

```sh
python3 -B research-20261026-joint-convexification/directions/pump-band-exact-followup/check_exact.py
```

Both runs exited 0. The latest output was:

```json
{
  "status": "PASS: scoped exact arithmetic checks; independent reviews pending",
  "frozen_inputs": 16,
  "literal_source_markers": 16,
  "ray_cone_boundary_cases": 15,
  "interpolation_coordinate_checks": 5148,
  "moment_second_derivative_bound": 534,
  "normalized_cost_second_derivative_bound": 13500
}
```

The checker writes only its own `certificate.json`. It never runs the
earlier checkers, which would rewrite their certificate files. In
particular, the six-atom weights and the localizer row were reconstructed
by new exact rational code rather than importing the author checker.

An additional `python3 -B` heredoc printed the saved rational constants,
the two rectangle head bounds, all exercised count/bound combinations,
the exact-baseline cut estimate, and the conservative node estimates.
Those floating decimal displays were used only for readable estimates;
all assertions and saved certificates use rational arithmetic or exact
interval bounds. The resulting values include cut expectation about
`-0.9731918542`, row coefficient norm about `30146791.4036`, and sufficient
outer tolerance about `1.6140886e-8`.

A separate hash verification heredoc reread all 16 current originals and
frozen copies after the report was written. It printed:

```
All 16 original/frozen input pairs unchanged.
```

Only these targeted checks were run. CI status and logs were not read.
Neither the complete algebraic support procedure nor the entire root
partition or an SOCP optimization implementation was executed. Finite
arithmetic checks do not establish completeness, novelty, or practical
solver performance. The universal claims depend on the standalone proofs
and still require two other independent complete reviews.

## Final handoff hashes

The final `python3 -B` heredoc rechecked the same 16 original/frozen input
pairs and wrote `HANDOFF.sha256` for `review.md`, `check_exact.py`,
`certificate.json`, `commands.md`, and `inputs.sha256.json`. The handoff
manifest does not hash itself. Subsequent independent reviewers can freeze
these exact candidate inputs and verify them with `sha256sum -c` from
this assigned directory. No report or checker changes followed that hash.
