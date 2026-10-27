# Native binary-aliases opportunity: source-only check

The audited worktree is clean at `ada5977a9a83b4dfdf7958ef98eda272444d1eee`.
Retained run `40574992593/run.json` binds that exact candidate, frozen SCIP
baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, and the sole candidate
option `presolving/binaryaliases/enabled=TRUE`. I read the complete production
source, final review/source-authority receipts, source-only census, local
activation logs and the six focus models' retained NL source. No code, test,
solver, presolve, server, remote or shared-report action was taken. The separate
raw-data reviewer owns the complete numerical/loss audit.

## Supported route classification

| Focus case | Original source structure | Supported main-model route |
| --- | --- | --- |
| chimera_k64maxcut-01 / -02 | 1101 / 1145 binary coordinates, no constraints, nonlinear quadratic maximization objective | Objective domination; no original endpoint equality |
| ising2_5-300_5555 | 300 binary coordinates, no constraints, nonlinear quadratic maximization objective | Objective domination; no original endpoint equality |
| chimera_mis-01 / -02 | 2032 binary coordinates each, no constraints, nonlinear quadratic maximization objective | Objective domination; no original endpoint equality |
| crudeoil_pooling_ct2 | 403 coordinates, 108 declared binary, 732 rows including 70 nonlinear rows and 208 equalities, linear objective | Endpoint-equality route; not the main full-cube objective route |

These counts and senses are literal NL header/objective data. The first five
cases are also in the predeclared unconstrained quadratic family in
`affected.json`. The retained actual-function source census
(`alias_census.cpp`, `alias-census.tsv`) finds one endpoint proposal for
`crudeoil_pooling_ct2` after import and transformation, without solving. That is
source recognition, not proof of publication or its performance effect in the
server run.

The unconstrained objectives contain weighted terms of the form
`c*x_i*(1-x_j)`, with explicit negations on some terms. The maxcut-01 literal
weights include 0.1 and 0.9; MIS-01/-02 include 0.1, 0.2, 0.3 and 0.4. These
are all supported quadratic source expressions, and their coefficients enter
the same signed Ising transformation. The names or differing coefficient
alphabets do not establish a valid performance gate. No inference here uses a
family name as an algorithmic condition.

## What the actual source does

`src/scip/presol_binaryaliases.cpp:610–633` tries current linear endpoint
identities first. If it finds any, it checks retained-original and current
polynomial syntax and applies those identities through native aggregation;
otherwise it attempts objective domination. Endpoint identities follow from
exact activity/constant alignment in an active, enforced and checked current
binary equality (lines 213–303). They hold at every feasible point, including
points satisfying extra side constraints. The theorem does not promise that
publishing an implied aggregation improves SCIP's relaxation, presolve or
search behavior.

The objective route requires one current nonlinear objective-carrier row, a
free continuous carrier and full binary current coordinates. Native fixed
owners, cliques, implications, variable-bound relations, holes, local/global
box differences, hidden unknown rowless owners and counting mode conservatively
refuse (lines 398–449). It normalizes the live minimized objective, includes
direct binary objective terms, and builds fields and pair interactions
(lines 450–489). The strict single-spin field and bond inequalities are
mathematically sound under that complete-cube contract. Every relation is
substituted into the captured graph before the next search (lines 490–555).
All recognition finishes before fixing/aggregation begins (lines 559–589).
The final independent review receipts found no outstanding correctness issue.

Native aggregation reduces coordinates but can change expression structure,
interaction density, subsequent linearization, cuts, branching and heuristic
behavior. Such effects are plausible mechanisms, not identified explanations
for these losses. The current rule chooses the first admissible vertex/edge
in its existing variable/index order; I found no proof that another order or a
fill threshold preserves the measured gains while avoiding the losses. An
order/cap search would be speculative and outside this bounded check.

Registration uses priority 200,000,000 and default `maxrounds=1`
(lines 646–659). A reached enabled recognition sets `DIDNOTFIND` before either
route, so even no-reduction recognition consumes the normal counted attempt.
There is no private copied-plugin or public-depth exclusion; its copy callback
reincludes the plugin, and ordinary parameter copying can enable it in copies.
Consequently initial main-model structure alone does not prove absence of
optional work or endpoint identities after ordinary transformations or in
auxiliary instances. This observation supplies no measured copied cost or
causal explanation.

## What the retained evidence establishes

The local exact-option activation includes `ising2_5-300_5555`: its retained
statistics show one binary-aliases call and 263 aggregations. The two other local
activation targets are `chimera_k64ising-01/-02`, with 1007/1042 aggregations;
they are different instances from the maxcut gains and MIS losses. The latter
Chimera controls also complete correctly in retained local runs. These traces
qualify actual aggregation on those local targets, not on all server cases.

There are no retained local actual-route/proposal/publication traces for
maxcut-01/-02, MIS-01/-02 or pooling_ct2 in this packet. The server artifact has
terminal records rather than native presolver logs. It therefore does not show
whether a focus case's main callback emitted field fixings, bond aggregations,
only endpoint identities, no proposals, or work in a copy. A zero/few-node
result alone would not answer that question. The MIS and pooling clear losses
are materially different searches from baseline; neither a small constant
recognition delay nor a specific contraction mechanism is established by their
terminal times/nodes.

The separate baseline control `40555497107` retains the original 3/7 nodes and
approximately 8.7/10.5-second solves for MIS-01/-02, and 4926 nodes and about
44.8 seconds for pooling_ct2. Thus those three losses are not reproduced by
that one feature-free control. This increases the importance of retaining the
losses but does not identify binary aliases' marginal mechanism or exclude all
between-run effects. It is not a reason to remove cases from the declared
cohort.

## Opportunity judgment and proposed next observation

No simple, justified structural correction is currently supported that
preserves all three clear gains while avoiding all three clear losses. The
objective gains and MIS losses share the same supported objective route;
pooling's loss belongs to the separate feasibility-implied endpoint route.
Disabling one whole route cannot resolve that combined pattern. Every proved
relation remains mathematically valid, so there is no observed correctness
repair to make. A coefficient cutoff, family exclusion, postselected cohort,
new variable cap or order search would merely tune against these outcomes.

A bounded diagnostic has been proposed to root and has **not been executed**:
read and transform only the six fixed focus files under the pinned library,
then invoke the unmodified actual `endpointAliases`, `polynomialModel` and
`quadraticDominance` recognition functions without `applyRelations`, native
presolve or optimize. Record original/current counts, route admission,
field-fixing versus bond proposal counts, work charges, and the first source
endpoint row's actual coefficients/sides. Include hashes of source, helper and
NL inputs. Optionally record only graph nonzeros/degrees and the deterministic
substitution fill trace corresponding to the returned relations, without
changing their order. This can distinguish no-reduction recognition from a
large graph quotient and test the concrete fill concern; it cannot establish
whole-solve timing causation or guarantee a successful correction. Any further
model modification or solver experiment needs its own explicit authorization.

No source recommendation or default decision is changed by this note. The
current evidence supports documenting the useful gains and material losses
honestly while root decides whether this bounded recognition observation is
worth performing. No speculative code change is proposed.
