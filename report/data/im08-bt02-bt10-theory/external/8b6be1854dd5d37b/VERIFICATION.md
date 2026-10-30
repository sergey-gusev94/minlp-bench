# Targeted exact verification

2026-10-27. Author checks only; FP0--FP6 need two full independent reviews.
No LP, original solve, numerical proposal, external service, installation,
child agent, integration, project-wide verification or CI was used.

Commands actually run from the repository root:

```bash
python3 -B research-20261026-bound-tightening/directions/retained-coupled-floor-projection/check_exact.py --output-dir research-20261026-bound-tightening/directions/retained-coupled-floor-projection
python3 -B research-20261026-bound-tightening/directions/retained-coupled-floor-projection/check_exact.py
sha256sum -c research-20261026-bound-tightening/directions/retained-coupled-floor-projection/sources.sha256
```

The explicit-output command writes only schema.json, examples.json and
boundaries.json in the chosen existing directory. The default recomputes
and compares each canonical JSON record beside the invoked checker without
writing. Frozen reviewers can run:

```text
python3 -B <frozen>/check_exact.py --repo-root /home/sgusev/repo/minlp-notes
```

An optional --output-dir should name review-owned scratch. The only imported
external Python is the pinned CP model constructor and its source-hashed
RCE/RCR/exact-decoder chain. It uses standard library only, with bytecode
suppressed. Actual source roles/fingerprint and every row are checked;
no path is treated as a complete model merely because it exists.

The new universal schema audit checks all1,957 raw rows and every5,705
expanded row identity. It exhausts all17 q-containing simplex rows,787
other affine rows admitting zero,1,153 distinct direct products,4,612
McCormick planes,115 columns and174 RLT rows. It verifies all174 nominal
q boxes, all1,363 non-q lower-zero boxes, every q objective coefficient
and the XML objective/row constants. The proof for arbitrary q subboxes
is the checked templates plus symbolic endpoint inequalities, not the
finite zero-section fixtures.

The optional data stage replays the full122-price/1,537-residual nominal
lower certificate and root primal. It reconstructs four existing points
(root plus q99 lower/q144 lower/q59 upper representatives) from pinned
AS replay data, verifies every1,537 fields and5,705 rows, and scales each
non-q block at the exact same-q alpha to T=Lcert+4. All transformed points
pass their full rows, lower floor and U=-40835 at objective exactly T.
The cache retains113 raw lower/one raw upper direction; no additional
filters or new support optimum acquisition is claimed. Expanded transformed
coordinate numerator/denominator lengths are at most1,356/1,350 bits;
the common alpha itself has1,310/1,310 bits. Compact handles and full
expansion costs are distinct.

Supplementary zero-section fixtures rebuild all q planes simultaneously
on nominal boxes, all174 fixed-q singleton boxes and all174 intermediate
subboxes around the root q vector. T=0 and f=0 branches are checked without
zero division. Nine exact boundary/counterexample groups supplement the
analytical proofs: positive demand/no section, q costs, positive floor,
changed upper cutoff, non-q projection/value change, nonconvex flow,
incompatible/empty cutoffs, and arbitrary old-floor dual pricing. These
are finite exact checks, not generic operator/complexity proofs.

Final output:

```text
PASS universal raw/generated zero-section schema:174q,1363nonq,17simplexes,787flowrows,5705LProws
PASS4 floor-retargeted full1537-field witnesses preserve114 exact q endpoint directions
PASS3 simultaneous q-box zero-section fixtures and exact floor0/f0 boundaries
PASS9 counterexample/boundary groups; no LP or optimization call
```

An initial lower-certificate reader expected a dictionary, but the retained
price format is a list of row/value objects. That inspection failed before
producing new data; the reader was corrected to the actual schema. No
model, source price, result or scalar threshold was altered. The successful
final full coefficient replay supplies the evidence.

Source comparison used bounded named rg/sed/cat reads. A truncated combined
read was replaced by focused cited sections; no absence claim relied on
truncation. sources.sha256 and dependencies.json bind actual files, with
current-reviewed pointers distinguished from frozen author-time status.
The separate retained cut-retargeting author files were not read or used.
Source hashes, local artifact existence, final newlines and whitespace were
checked; final logs are in checks/retained-coupled-floor-projection-author/.
Those local checks imply no CI result or mathematical-review vote.
