# Targeted commands actually run

All paths below are relative to the repository root. These are local
topic checks, not project-wide or CI results. Only installed packages
were used; no dependency installation or integration was performed.

The assigned input hashes were checked with:

```sh
sha256sum research-20261026-joint-convexification/audits/cardinality-native-applications/report.md research-20261026-joint-convexification/directions/pump-cardinality-transfer/note.md results/shared-variable-term-links.md research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms
```

Result: all four values match the exact input hashes in `check.py`.
Read-only `rg`, `sed` and `cat` calls inspected the cited equations,
bounds, declarations, cubic-cone section and prior passages. They are
source inspection, not model verification.

The numerical discovery commands were:

```sh
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/discover.py --middle 1 --high 4/5 --bernstein --gap-psd
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/discover.py --middle 7/10 --high 9/10 --bernstein --gap-psd
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/discover.py --middle 7/10 --high 9/10 --bernstein
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/discover.py --middle 9/10 --high 7/10 --bernstein --gap-psd
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/discover.py --middle 4/5 --high 1 --bernstein --gap-psd
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/discover.py --middle 4/5 --high 3/5 --bernstein --gap-psd
```

CLARABEL's returned objectives, in that order, were approximately
`-5.14e-12`, `-2.40e-11`, `0.00157581616`, `9.22e-13`,
`3.85e-8`, `1.33e-9`. The last two had `optimal_inaccurate`
status; the others had `optimal` status. These numerical values do not
prove redundancy. The exact identities and PSD argument in `note.md`
prove it. Discovery collapses gates 2 and 3 for this pair-focused
question; the final exact witnesses instead set gate 3 to zero and
verify all three single-gate hulls.

Exact branch-law reconstruction used:

```sh
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/grid_witness.py
```

The first run stopped at a NumPy array-to-scalar conversion. After the
`.item()` fix the same command passed, reconstructing the first witness
from rational active equations and certifying violation `61/42000`.
The LP optimum itself is not needed: `check.py` separately verifies the
explicit rational point and all its declared baseline constraints.

The standalone exact verification command was:

```sh
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/check.py > research-20261026-joint-convexification/directions/pump-order-anchor-strength/checks.json
```

Result: passed; see `checks.json`. It uses SymPy exact arithmetic and
does not invoke a numerical solver. It verifies both full branch-law
certificates, the source bounds and all declared local baseline rows,
the contact-family identities, and the strict hierarchy margins.

Handoff hashes were created and verified with:

```sh
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/freeze.py
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/freeze.py --verify
```

Result: passed. The manifest contains only explicitly named repository
inputs and files in this assigned directory; no repository scan or CI
inspection is performed. No other whole-claim review was performed by
this author task; two OTHER reviewers are still required.
