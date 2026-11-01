# Complete bounded coverage

All 21 author traces were read and independently checked. PASS here means the stipulated conditional contract and refusal are correct, not that a native case was observed or an executable transition was validated.

| Trace | Independent result |
|---|---|
| H01 | PASS. Lower endpoint attained at x=0; exact min is 0 in the stated cutoff LP. |
| H02 | PASS. y=1 is attained; y<=1 makes it an exact upper endpoint. |
| H03 | PASS. x=1/4 is feasible but max x=1/2<1; movement ceilings are 1/4 and 3/4. |
| H04 | PASS. Existing native processed/filtered sides create no new avoided-solve opportunity. |
| H05 | PASS. Ordinary root genvbound work has its own genvboundprop gate and consumes dual state. |
| H06 | PASS. Existing-LP filtering reads primal/basis and may solve again; no certificate-driven branch entry or count. |
| H07 | PASS. Same-root continuation resets found, retains done/filtered and does not prove an unchanged epoch. |
| H08 | PASS. x>=1/4 removes the y=1 witness and gives y<=3/4. |
| H09 | PASS. The added row has the same witness-removal effect; no automatic admission of the new row is claimed. |
| H10 | PASS. Decreasing cutoff to 1/4 removes x=1/2 without changing endpoint bytes. |
| H11 | PASS. The exact equality q(1)=2 lies strictly in [3/2,3]; nondyadic kink prevents finite dyadic equality resolution. |
| H12 | PASS. Stop preserves ordinary termination; budget refusal does not invent a solve or infeasibility. |
| H13 | PASS. Failed/incomplete acquisition or arithmetic commits no certificate, flags or result. |
| H14 | PASS. For nonconvex=true,indicator=false the OR holds in both phases; distinct permission must handle both. |
| H15 | PASS. Ordering 1/2 reads primal state before the proposed scalar boundary; no-stale-read authority remains conditional. |
| H16 | PASS. Lower-side existence does not certify the upper side or a joint/bilinear witness. |
| H17 | PASS. Target exclusion, global cutoff emptiness and empty fiber remain distinct from existence scheduling. |
| H18 | PASS. Separation can change rows and strengthen the LP; missing work requires explicit accepted policy. |
| H19 | PASS. A preexisting propagation threshold can trigger without new success; simple bypass can lose it. |
| H20 | PASS. Mathematical ceil(1/4)=1 illustrates integral installation risk; no native feasibility/occurrence inference. |
| H21 | PASS. Exhausted certificate-eligible selection changes no native solve/iteration counters or permanent prefix state. |

Source selections are preserved verbatim in `*.stdout.txt` with matching `*.receipt.json`: complete-source hashes, immutable revision, exact range/pattern arguments, Git command return code and stderr are recorded. `source-coverage.json` collects those receipts by owner. The complete b4 lp.c/var.c diff is externally retained at its authenticated author path, not duplicated or executed.

All new mathematical, numeric, transition, capture, cost, custody and readiness claims are covered in review.md. Accepted old T0/T1/T5–T8 premises and the two final old BT11 reviews are reused at their original scope. BT08 original source approvals and BT06 historical reconciliation are context only; no accumulated report, source tree, checker campaign or diagnostic receives a new whole-scope vote.
