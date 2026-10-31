# Independent review of the bounded source-opportunity note

PASS within the stated scope. Root note `553a32e0…` matches the existing census and the original cardqp_iqp literals. The positive-triangle argument correctly rules out repairing this admission by changing only the Boolean diagonal convention. It does not rule out equivalence on the fixed-count slice or other reformulations.

The saved census `2a2ee13e…` contains 290 examined header candidates from the recorded 1609-instance set, with zero recognitions. Counting those existing records gives 285 domain refusals, one negative-rank-one refusal (cardqp_iqp), one degree refusal (hmittelman), and three unweighted-count refusals (st_miqp1, st_test1, st_test6). This was a record check, not a census rerun.

The original NL file `85bcced1…` declares 50 integer variables with bounds [0,1], one equality sum(x)=10 and a minimized objective. A literal-only read validates all 2500 objective children: 2450 quadratic terms and 50 linear terms, with 1225 distinct unordered offdiagonal pairs and no quadratic diagonal terms. The next section is k49 at line 12469. All 50 G0 linear-gradient additions are zero. No model loader or solver was called.

The exact candidate source efc711 converts finite stored literals to Fraction(float) and requires a negative-rank-one minimized quadratic. The three exact aggregated coefficients agree with the note:

| Pair | Exact coefficient | NL coefficient lines |
| --- | --- | --- |
| (0,1) | 1345058364886907/8796093022208 | 71,316 |
| (0,2) | 37812973598637037/562949953421312 | 76,561 |
| (1,2) | 79013749724626527/1125899906842624 | 321,566 |

All three are strictly positive. If the fixed offdiagonal coefficients came from −A(t·x)² plus linear and constant terms, with A>0, then q01q02q12=(−2A)³(t0t1t2)²≤0. Their positive product contradicts this necessary identity. Moving diagonal terms using x_i²=x_i, or adding diagonal terms with compensating linear changes, leaves these offdiagonal coefficients unchanged and therefore cannot remove the contradiction.

This verifies the bounded mathematical obstruction and the cited existing records. It does not establish a theorem about count-slice-equivalent objectives, all possible transformations or later normalized/copied/internal models. Zero original recognitions do not prove runtime inactivity or zero overhead. No concrete defect or material source revision is established by this inspection, and no experiment or feature/default decision is proposed.

The completed data receipt c460 is unchanged. This review is separate from measured results and ROOT numerical snapshots. It performs no source edit, census, test, solver run, probe, remote action or operational change.
