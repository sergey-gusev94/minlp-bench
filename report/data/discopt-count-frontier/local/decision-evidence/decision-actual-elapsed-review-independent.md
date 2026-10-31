# Addendum: actual elapsed-time increases

Reviewer: `/root/discopt_inventory`, 2026-10-28. Run `40616068911`, exact Discopt candidate `10e73b336cc44b802d879c5f1f8251b974dcb3fc`. This is a separate read-only spot check of the root's additive elapsed-time context. It does not replace the original audit, revise root's decision or give a new recommendation.

**Verified.** I independently parsed all 3,218 saved records with `Decimal` for JSON decimal values and scanned all 1,609 base/candidate pairs across every class. The complete set with a strictly greater-than-five-second actual-wall increase is exactly the four rows below. Every base/candidate wall value, decimal subtraction, decimal ratio and listed status/node/objective/bound value agrees with the root's file. No pair meets the separate conjunction of more than 2x base time and more than five additional seconds.

| Instance | Base wall | Candidate wall | Increase | Ratio | Raw base/candidate lines |
| --- | ---: | ---: | ---: | ---: | --- |
| `deb9` | 60.59262495394796 | 67.05387128982693 | 6.46124633587897 | 1.1066342041 | 2907 / 2908 |
| `faclay70` | 63.79841112298891 | 81.52016064012423 | 17.72174951713532 | 1.2777772864 | 1987 / 1989 |
| `mpbp_07` | 60.79450918920338 | 66.20759807480499 | 5.41308888560161 | 1.0890391083 | 2533 / 2536 |
| `rsyn0810m03hfsg` | 35.31272586109117 | 41.520604577846825 | 6.207878716755655 | 1.1757972109 | 823 / 826 |

The unchanged scalar contexts were also checked directly:

- `deb9`: time limit, three nodes, no incumbent, bound `-5.235717583398171E-12` in both arms.
- `faclay70`: time limit, zero nodes, no incumbent or bound in both arms.
- `mpbp_07`: time limit, three nodes, no incumbent, bound `5279.435379698224` in both arms.
- `rsyn0810m03hfsg`: optimal, 51 nodes, objective `2722.4489362572713` and bound `2722.448936300626` in both arms.

All eight processes exit with code zero and are not killed. These final tuples do not establish identical intermediate work or a unique timing cause. The four increases remain real recorded costs even though each ratio is below two and none qualifies as a protocol severe slowdown. The first three are limited cases whose actual elapsed costs are not represented by treating each limited solve as 60 seconds in the protocol timing aggregate. Actual wall and censored aggregate timing must remain distinct.

## Immutable bindings

- Root `decision-actual-elapsed-context.json`: SHA-256 `71338aabc020c7ac8793a1351c70ec906bb51255789b1d0eb2f87f4d27ce91bc`.
- Saved `results.jsonl`: SHA-256 `cd179d25056b2ce18cc1ac731e03d1534dd74cb8e5d4daec132b2e72bb3e71e5`.
- Original `decision-review-evidence.json`: SHA-256 `78fc6c7641678fec03e2e473ab95bb9f1d093aef397c11b2e74efa38733250e3`, verified unchanged.
- Original `decision-review-independent.md`: SHA-256 `c3753b8559241724bb604ea772b9f86153d5c0f42f2da6be42e7d61638e653d7`, verified unchanged.

No original audit file was edited. No source, test, solver, probe or remote action was performed. Root's existing final decision and the report editor's ownership remain unchanged.

Signed: `/root/discopt_inventory`.
