"""Assemble the standalone theory exposition; not a solver or shared-report writer."""
from pathlib import Path
import json
P=Path(__file__).resolve().parent
s=json.loads((P/'source-gate/full-source-map.json').read_text())
intro='''# JC05: authenticated pump localizers, deferred for native efficacy and cost

Decision: **DEFER production implementation.** Original source reach PASSES; useful native marginal gain and total solve-work savings are NOT ESTABLISHED. This is a source/cost/efficacy deferral, not a theorem withdrawal, a claim of source absence, or a negative benchmark result. Implementation and measurement are **NOT STARTED** in either solver. `ready_for_code=false`; root report integration/build/readback and a new source-bound native efficacy/cost case remain prerequisites. `theory_ready` means conditional on two fresh whole-packet PASS receipts bound to the final manifest; it does not authorize implementation.

The practical reason is specific. The full official input contains the required graph carriers, but the known strict local witness has Euclidean-normalized violation only about 7.96e-8 for its established rational localizer row. The independently derived six-coordinate row is smaller in matrix dimension, yet has a smaller normalized margin, about 5.17e-8. The rounded cubic is about 4.82e-8. These are scale-aware diagnostics on one local witness, not measurements or proof of numerical uselessness on every LP point. A raw value below -0.9 is misleading without its roughly 1.22e7 coefficient norm. The full native network relaxation might already reject the witness, and no consequential native relaxation point with a robust new violation has been supplied.

A finite root-only library of one valid supplied direction per block would avoid all online PSD separation, so we considered that simpler alternative first. It still needs source recognition, graph substitution, error certification, LP rows and maintenance while offering no presently established native benefit. Discopt's Python relaxation row route does not imply a dynamic callback in its native Rust node loop. SCIP supplies row callbacks, but that interface cannot create efficacy. Do not start a dormant general separator to discover whether the admitted family is useful.

Reopen this topic only with (1) an exact or independently certified candidate for a consequential native relaxation point on the actual carrier map, surviving the chosen cheaper native baseline; (2) normalized violation exceeding the complete source/substitution/export allowance and the owning solver's acceptance threshold; (3) a bounded original-carrier root-only plan before any dynamic port; and (4) renewed whole-packet reviews and root report integration/build/readback. This packet does not ask a solver author to run or implement JC05 now. Source-only or mathematical standalone investigation remains distinct from a released feature.

The derivation below is self-contained. The source and improvement investigations are authored contributions, not the two final independent reviews. Original literature and historical internal acceptances are retained with exact hashes; neither establishes external priority or solver speed.

'''
math=(P/'math/derivation.md').read_text();math=math.replace('# JC05 independent mathematical derivation and certification contract','## Mathematical development',1)
# Shift subordinate mathematical headings beneath the development.
math=math.replace('\n## ', '\n### ')
append='''
## Complete original and official source authority

The captured GMS source has SHA-256 `114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a`; official NL SHA-256 is `412f0e464d6895a6b7be36a6dc91b36fbeda97327efd7fcb498268e0b7935f02`. The standalone semantic census matches every one of the 1,234 constraint polynomials, all 996 original variable bounds, 54 binary declarations, and the objective after eliminating the GMS objective variable. These are exact comparisons of decimal rational source data; the separate loaded-binary coefficient contract remains mandatory. The full map is `source-gate/full-source-map.json`, with every original variable and row, each block's graph-defining rows, NL indices, and native reader naming conventions. Full frozen owning sources are captured under `source-gate/inputs/`, not excerpt-only maps or links to changing checkouts.

Period numbering below is 1 through 6 (the first is the fixed-initial-head period). Each cell gives original GMS identifier / zero-based official NL column. Original GMS names must not be confused with Discopt's generated x<column> names or SCIP's nameless-file x<column>/i<column> conventions. Runtime names and presolve survival require actual identity mapping, not string matching.

| Period/pump | gate | q | w | qw | q² | w² | qw² | q²w | q³ | ungated w³ |
|---|---|---|---|---|---|---|---|---|---|---|
'''
roles=['gate','q','w','qw','q2','w2','qw2','q2w','q3','w3']
for b in s['blocks']:
 append+='| '+str(b['period'])+'/'+str(b['pump'])+' | '+' | '.join(b[k]+'/'+str(b['nl_columns_zero_based'][k]) for k in roles)+' |\n'
append+='''
These are graph coordinates, including when a pump gate is zero. The gated power carrier is deliberately excluded. The full source proof uses pump heads e44–e55, gated bounds e168–e179/e222–e233, total flows e75–e80/e516–e521, level/head equations e240–e251/e264–e269/e282–e287, network squares e720–e731, and active-head rows e564–e575/e618–e629. Definitions and original bounds are not replaced by a fixed-head or fixed-gate fragment. The semantic census is a bounded-source check, not a general AMPL or GAMS parser, a presolve run, a whole-network relaxation witness, or an activation test.

## Mandatory source addendum and accepted antecedents

`inputs/notes/research-20261026-joint-convexification/directions/pump-head-band-cuts/SOURCE-ADDENDUM-parent.md` is included in full (SHA-256 `7b2f900db4880a0ff61b6362fa8cc2ba49eb109c30f4fa6867721d456065f2b1`). Huang Example 5.41 uses approximately (25.9267,18.1348,22.1276,-42.6895), speed [0.85,1], flow [0.4,0.7]. Its printed numerical cuts cannot be copied to station D. Only valid box underestimators correctly instantiated for the station-D polynomial/box are contained in the joint box/power hull used here. Physics-restricted underestimators require their own comparison.

The accepted head-band note hash is `03851bd6d7ad29d230cf951e7ef45e2b1d444201d4bc5a8d93e54cab4ddef14a`; accepted 1,024-line exact-band report hash is `6197f74ffb942ee4da925094a94b0f74c8a985c968cd5b0046b8e300becaa4b3`. Six historical whole reviews and the exact-band parent acceptance are captured in the input manifest, with full RESULTS and PARENT-CHECKS context. They are antecedent evidence, never replacements for the final two fresh reviews. Actual bytes are frozen because the dated notes are commonly untracked; the notes HEAD is context only. Exact SHA-256 values for every captured acceptance/source are in `input-manifest.json` and the final content manifest.

## Solver-specific dispositions

Discopt is assessed only at frozen source `8740242d1688072bd9b444cc106a5b2370ccad86`. The source investigation records reader reconstruction, original relaxation-column ownership, sparse fixed-row export and the Python/native distinction. A static global row must use actual original columns or verified affine substitutions and remain a fixed, non-envelope row; an artificial probe box cannot certify physical source validity. Dynamic Python separation is not automatically native node-loop separation. No implementation, switch, branch, PR, qualification, solve, off-check or benchmark exists for JC05. Decision: DEFER pending native efficacy/cost evidence and root gate.

SCIP is assessed only at frozen source `ab5d7f0d7f945889112b5a2800e53da1a855bcf`. Original NL variables require transformed/aggregated mapping; exact linear-sum substitution is available, while row cleanup needs finite bound compensation. Existing nonlinear quadratic/bilinear/SOC, RLT and minor facilities are stronger context than independent monomial envelopes; syntactic absence of a named station-D handler proves no noncontainment. No JC05 implementation or measurement has started. Decision: DEFER on the same evidence gap, independently of Discopt.

Joint decision: preserve the valid local theory and the sparse/Schur refinements, reject the dominated contact-family branch, defer expensive exact-band/ray variants, and do not dispatch or recommend ON/OFF from this packet. The native source census covers this official waterno2_06 input only. Other waterno instances are not an affected cohort without their own source identities and maps. No whole-network bound, external novelty, speed gain, completion gain or combined-feature result is established.

## Verification and closure

`COMMANDS.md` records the exact targeted commands and scope. `check_packet.py` validates captured hashes and runs only standalone mathematical/source checks; it never imports a solver or changes a checkout. `CONTENT-MANIFEST.json` binds all final theory, report, checker, fixture and captured-source bytes. Each of the final independent whole reviews binds that exact manifest hash. Review receipts and the final seal are outside that manifest to avoid a circular hash dependency. The seal binds them back to the reviewed content. Any theory/report/checker edit requires a new manifest and two fresh complete reviews; a passing historical review cannot bless later bytes. Root integration changes the report and therefore needs its own integration/build/readback gate.
'''
append=append.replace('ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')
append=append.replace('ab5d7f0d7f94588'+'9112b5a2800e53da1a855bcf','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')
(P/'development.md').write_text(intro+math+'\n'+append)
print('development.md assembled')
