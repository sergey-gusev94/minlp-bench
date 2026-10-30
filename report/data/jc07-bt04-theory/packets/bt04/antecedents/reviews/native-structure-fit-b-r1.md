# Native structure-fit audit: independent full review B, round 1

2026-10-26. **Scoped pass for SF1–SF7 and their supporting claims. No
required mathematical or factual correction found.** This is one independent
non-author full review. A second distinct review and parent reconciliation
are still required. I did not read the other current review, edit producer
files, run a solver, or use external sources.

## Target and identity

The complete target is `inputs/native-structure-fit-r1/`: RESULTS.md,
VERIFICATION.md, both scripts, sources.sha256 and structure.json, identified
by its manifest. The RESULTS.md SHA-256 is
`38fd725c27bcb80fc8440c2e073eb6a820a94537a6154d87361f958020d57a60`.
All six frozen file hashes matched initially and finally. All six producer
files matched the frozen copies at final reconciliation. All 39 retained
supporting-source hashes matched the author's ledger initially and remained
unchanged finally. Exact records are in
`../checks/native-structure-fit-b-r1/{initial,final}-identities.json`.

I read the complete frozen note, verification record and both scripts,
inspected the relevant local predecessor assumptions, and independently
decoded all seven retained OSiL inputs with exact decimal rational arithmetic.
The review covers the machine-readable maps and counts as well as the prose.
It does not certify any unlisted model or another frontend's relaxation.

## Coverage and reasoning

| Claim | Verdict | Independent assessment |
|---|---|---|
| SF1 | Pass | Seven distinct raw hashes and six explicitly named groups are correctly distinguished. The three campaign hashes agree with its original-OSiL manifest. The first 35 Adhya rows match under the stated offset. This is correctly weaker than full formulation equivalence. The three immediate directories have no README. |
| SF2 | Pass | The simplex, product, terminal quality and capacity maps agree with the actual coefficients/supports. Physical graphs have the reported vertex, edge and cycle-rank counts. Independent removal of every physical vertex leaves each graph connected, confirming one biconnected block containing its entire edge set. The graphs are cyclic; no prevalence inference is justified or made. |
| SF3 | Pass | Lee2's coordinates, all nonlinear rows, mass balances, source qualities, terminal sign pairs, finite bounds, objective placement and binary activations agree with the source. Pairing exact opposite polynomial inequalities produces the stated equality factors. The raw and normalized ranks and every action-deletion rank agree. The activation and frontend qualifications are necessary and present. |
| SF4 | Pass | Both projections are correctly distinguished. Independent source decoding reproduces all definition maps, shared products, residual costs, graph ranks and exhaustive singleton shape/deletion classifications. The six unary systems in A do not redistribute fixed path coordinates. Projection B retains the coupled side rows and the nonzero path-objective coefficients. STP's two products remain distinct. |
| SF5 | Pass | No demonstrated nontrivial private-recourse application follows from these declared projections. The wording is appropriately a limitation of the checked mappings, not an impossibility theorem about other separators or eliminations. Unsupported mappings are not infeasibility certificates. |
| SF6 | Pass within the stated evidence | The suggested baseline and research-priority conclusions follow as bounded recommendations. The residual mask in A is elementary; cyclic native flow and the full fixed-input LP are stronger applicable comparators. Neither a general cheap PQ repair oracle nor broad model coverage is established. |
| SF7 | Pass | Independent metadata extraction confirms 8/12/8 retained records and 20/40/36 detected atoms where present. The historical points and solver tolerance checks are correctly excluded as exact current certificate inputs. Point acquisition, useful flags, runtime and search effects remain unverified. |

For Lee2, the raw graph has three components, each with 12 product nodes,
four pool factors and six separate terminal factors: 36 incidences minus
22 vertices plus one gives rank 15 per attribute, hence 45. Pairing the
terminal rows leaves three factors, hence rank 6 per attribute and 18 total.
One outlet action deletes one edge from each physical `K(4,3)`, leaving
rank 5 in each affected attribute, or 15 total. One concentration action
deletes its three products; the nontrivial remainder is `K(3,3)`, rank 4.
The isolated owner pool row contributes no cycle. These calculations agree
with the exhaustive checks and exclude unaffected attribute components in
the local count.

The mask assertion in SF4 A is exact under its checked-base premise. Each
defining row fixes its new lift to the already fixed path value. Exactifying
an original product factor forces that same lift to the factor product.
Both constraints can hold precisely when the touched product residual is
zero. Untouched unary rows retain their base feasibility. This argument
also applies to each separate STP expression. It does not produce a new
point, change path flows, or establish an objective gap.

For B, I checked that every nonlinear source row is represented by the
listed path definitions. In PQ each path has one expression and can be
used as that expression's lift, with its original bounds retained. In STP,
each path has two distinct expressions and remains recourse linked to both
new product nodes. The equality/product branches add no cycle to the
path-side graph, explaining the common Adhya rank 116. The presence of
nonzero residual coefficients is a syntactic observation; it does not prove
that no alternative identity could make an objective constant. The note
explicitly avoids that stronger claim.

## Targeted checks actually run

The copied author files live only in the assigned review check directory.
Their location preserves their repository-root calculation. These commands
all finished with exit code 0:

```text
python3 -B research-20261026-bound-tightening/checks/native-structure-fit-b-r1/check_structure.py --check
python3 -B research-20261026-bound-tightening/checks/native-structure-fit-b-r1/crosscheck.py
python3 -B research-20261026-bound-tightening/checks/native-structure-fit-b-r1/independent_checks.py
```

The first reproduces the frozen table byte for byte. The second reproduces
the author comparison with the older retained parser and DSU counts. Neither
is treated as independent proof by itself.

The third is this reviewer's separately written exact XML decoder and graph
check; it imports neither author checker. It independently verifies:

- All seven model hashes, finite nonreversed bounds, row counts, monomial
  counts, raw graph ranks, and every original-projection label classification.
- All six path definition maps, complete nonlinear-row coverage, residual
  objective counts, path graph ranks, and every path-projection label
  classification.
- PQ simplex/arc/terminal maps and coefficient/support compatibility, all
  physical graph counts and biconnectivity by vertex deletion.
- Lee2's complete nonlinear algebra and sign pairing, normalized graph and
  singleton deletions; Adhya's common 35 rows; historical metadata counts.

This covers 1,260 label cases under A, 1,236 under B, and 24 additional
normalized Lee2 cases. It is finite static evidence for these files, not
an asymptotic algorithm or an empirical performance result. Results are
retained in `../checks/native-structure-fit-b-r1/independent-results.json`.

The first independent run passed all model assertions through Lee2 but then
failed in the reviewer's summary generation: a terminal-row integer reused
the variable holding projection metadata. I changed only the summary lookup
to use `model['all_original_projection']` and reran the complete command
successfully. This was a reviewer-checker defect, not an audit finding; no
producer source or expected count changed. Initial/final hash checks were
also run as inline standard-library Python commands and are recorded in the
identity JSON files. No project-wide checks or CI inspection were performed.

## Limits retained after the pass

The audit's practical recommendation is supported only as a decision from
these declared mappings and seven selected inputs. It does not establish
that useful small repair blocks cannot be found after a different valid
reformulation or elimination. The retained P core is not a declaration that
Lee2's binary activations meet every continuous or integer certificate
premise. Any consumer must make that binding explicit and supply its point,
box, cutoff and lower certificate.

I directly checked the relevant T5, NB, NS, SA and CL assumptions, the earlier
adaptive-OBBT certificate/acquisition discussion, and the retained pooling
code's simplex-reduction/RLT construction and solver imports. Their roles
are consistent with the audit. Existing filtering, direct residual tests,
bounded circulation and ordinary LP repair remain the proper baselines.
No publication novelty, solver savings, numerical robustness, broad physical
coverage or semantic equivalence of PQ and P relaxations is approved.

No required changes or unresolved correctness objections remain for this
frozen static audit. The files and findings of this review are now frozen.
