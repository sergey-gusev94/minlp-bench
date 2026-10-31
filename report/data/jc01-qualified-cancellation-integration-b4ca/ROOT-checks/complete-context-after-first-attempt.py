"""Update ROOT-owned current context; preserve captured scientific chapters."""
import hashlib
import json
from pathlib import Path
import re
import shutil
from datetime import datetime, timezone

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = B / 'jc01-qualified-cancellation-root-integration'
N = R / 'report/data/jc01-qualified-cancellation-integration-b4ca'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def write_new(p, data):
    assert not p.exists(), p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode())


def replace_once(p, before, after):
    text = p.read_text()
    assert text.count(before) == 1, (p, before)
    p.write_text(text.replace(before, after, 1))



old_pin = sha(N / 'preimages/tranche.json')
new_pin = sha(R / 'report/data/measured-topic-extension/tranche.json')
c = json.loads((N / 'work-remaining.json').read_text())['counts']

p = R / 'report/chapters/development-status.tex'
write_new(N / 'preimages/development-status.tex', p.read_bytes())
start = p.read_text().index('JC01 now includes the complete finite-choice')
end = p.read_text().index('\nIM08 supplies', start)
text = p.read_text()
text = text[:start] + r'''JC01 includes the complete finite-choice reciprocal cost hull, exact source
and export contract, cardinality/anchor pricing proofs and the cheaper
resource-control baselines. The published b883 theory gate preceded ROOT's
separate Discopt implementation release. Its default-OFF source at
\texttt{bd5948af}, unmerged PR~29, now has local activation and nonbinding
OFF controls, two fresh whole-source PASS reviews and independent ROOT
preflight. Its complete source implementation and qualification evidence
are included below the original theory. Standard full comparison
\texttt{41125218340} completed successfully; all five original artifacts
are retained immediately. Complete result exposition and official DATA/ROOT
judgment remain pending. This supplies no accepted assessment or speed advice.
SCIP remains independently source/cost deferred.

The complete supporting cancellation theory and fresh native diagnostic
are also included. Exact original optimum 4000 contradicts the frozen
baseline's reported lower bound 5000. Actual numerical rejection and
root-presolve exclusion of the exact optimum are observed. The zero-row
control returns the exact 4000 point but stops feasible/node-limit with an
uncertified gap. First internal destructive inference and complete
post-native current-leaf contents remain unknown. Both rejected native
reviews and corrected final passes are preserved. No safe all-consumer
repair or official-input payoff is qualified; implementation stays deferred.
These are adverse baseline limitations within JC01, not a new speed topic.
''' + text[end:]
p.write_text(text)
replace_once(p, '''ROOT's actual-report
publication gate and separate code release still precede that pilot.''', '''The published b4ca actual-report gate preceded ROOT's separate bounded
fixed-row selection release. That continuation is outside this report's
frozen source and measurement cutoff.''')
replace_once(p, '''The complete OT02 results and JC04 native acquisition are included in this
combined subject.''', '''The complete OT02 results, JC04 native acquisition, qualified JC01 source
and both complete cancellation developments are included in this combined
subject. JC01's new original run artifacts are preserved as unaccepted
acquisition; their separate complete result exposition is not included here.''')
replace_once(p, 'data/ot02-jc04-followup-integration-b883/ROOT-application.json', 'data/jc01-qualified-cancellation-integration-b4ca/ROOT-application.json')

p = R / 'report/README.md'
write_new(N / 'preimages/README.md', p.read_bytes())
replace_once(p, '''reformulation remains theory work. JC01's direct certificate has a separate
ongoing Discopt implementation task after the published b883 gate; its permission
is not native qualification. SCIP remains independently deferred.''', '''reformulation remains theory work. JC01's direct certificate now has qualified
default-OFF Discopt source `bd5948af`, unmerged PR29, complete local/source
qualification and completed standard comparison `41125218340`. Its five original
artifacts are copied; full result exposition and official DATA/ROOT judgment
remain pending. The full adverse affine-cancellation proof and native diagnostic
are included, with implementation deferred. SCIP remains independently deferred.''')
replace_once(p, 'data/ot02-jc04-side-count-correction-r2/work-remaining.json', 'data/jc01-qualified-cancellation-integration-b4ca/work-remaining.json')
replace_once(p, '''27 of 45 inventory families, with 18 remaining. The published b883 gate below
binds its earlier 26-family subject.''', '''27 of 45 inventory families, with 18 remaining. The published b4ca gate
binds the prior 27-family subject before these JC01 source and limitation
appendices.''')
replace_once(p, '[published b883 gate](data/jc01-certificate-integration-636ec01/root-integration.json)', '[published b4ca gate](data/ot02-jc04-side-count-correction-r2/root-integration.json)')
write_new(N / 'metadata-delta.json', json.dumps({
    'schema': 1, 'accepted_admissions_unchanged': True, 'history_matrix_ledger_advice_unchanged': True,
    'change': 'Existing JC01 Discopt pending slot: deferred to qualified-unmeasured. This means no accepted measurement, not no experiment.',
    'old_tranche_sha256': old_pin, 'new_tranche_sha256': new_pin,
    'counts': c, 'theory_families_unchanged': [27, 18],
    'original_20_40_checkpoint_unchanged': True, 'new_whole_actual_reviews_required': True}, indent=2) + '\n')
write_new(N / 'README.md', '''ROOT applied the exact qualified JC01 proposal, then the dependent cancellation
proposal. ROOT-application.json and private-proposals-transport.json retain all
originals, preimages, exact application leaves and rejected histories. Capture-time
private/pending and old queued statements remain historical; current context and
work-remaining.json describe this combined subject. The only active metadata delta
is the existing Discopt JC01 pending slot becoming source-qualified without an
accepted measurement, with its exact tranche pin. Source history, measured
registries, ledger and advice remain unchanged. Completed JC01 canonical artifacts
are acquisition evidence pending complete result exposition, official DATA reviews
and ROOT judgment. Two NEW whole-actual reviews and ROOT publication remain pending.
No archived code is execution authority. No code release or baseline change follows.
''')

# Keep private-proposal bytes intact. This separate current note follows their exact prefixes.
note = R / 'report/chapters/evidence/jc01-root-current-context-b4ca.tex'
write_new(note, r'''\section{Current ROOT integration boundary}
\label{sec:jc01-root-current-context-b4ca}
The preceding complete scientific and source leaves retain their dated
statements. ROOT applied the exact qualified-source proposal and then the
dependent cancellation proposal, preserving both complete original packets,
private builds, rejected reviews, owner preimages and all custody controls.
Independent bounded intake verifies both seals, exact prefix dependency,
complete recovery and corrected native diagnostic. It supplies no new source,
DATA or actual-report vote. The actual combined report requires two new
whole-report reviews before publication.

The standard JC01 workflow \texttt{41125218340} has completed successfully.
All five canonical originals, immutable artifact archive and acquisition
metadata are retained in
\path{data/discopt-jc01-pending-results-41125218340/}. Actual run metadata
resolve candidate \texttt{bd5948af}, BASE \texttt{8740242d}, empty BASE
options, the exact enabled option, full1609/60-second/24-worker automatic
profile, measured harness \texttt{25583189} and BASE origin
\texttt{40616068911}. Complete results exposition and official DATA/ROOT
judgment remain separate pending work. This paragraph records acquisition
and metadata, not server feature activation, a speed conclusion or admission.
The earlier queued statement is explicitly its 20:43 UTC dispatch checkpoint.

Both cancellation developments remain adverse baseline evidence. The exact
4000 optimum, false 5000 lower bound, real gate rejection and observed root
bound exclusion are retained. The zero-row control is feasible/node-limit,
not an ordinary certified optimum. Full post-native current-leaf contents
and the first internal destructive inference remain unknown. No safe
all-consumer source/cache/lifetime repair or native speed payoff is qualified.
The diagnostic's exhausted native-process allowance is not renewed.

No new family, accepted port, measurement judgment or code release follows.
The inventory remains 27 complete and 18 remaining families; its 90 conditional
first slots comprise 5 accepted OFF, 2 source-qualified without accepted
measurements, 47 other reviewed-family slots and 36 unreviewed-family slots.
SCIP's JC01 disposition remains independent. All source histories, measured
registries, ledger and advice are unchanged. No PR is merged and no solver
default, tag or baseline moves.
''')
owner = R / 'report/chapters/jc01-cardinality-anchors.tex'
assert sha(owner) == '89977f70c6b95fecf1e294e853b4e943281217efb137240c9a4b224f33fcc3dd'
suffix = b'\n\\input{chapters/evidence/jc01-root-current-context-b4ca}\n'
write_new(N / 'ROOT-owner-append.tex', suffix)
with owner.open('ab') as handle:
    handle.write(suffix)
print(json.dumps({'status': 'ROOT_CONTEXT_AND_PENDING_SLOT_UPDATED_NO_DATA_ADMISSION',
                  'tranche_sha256': new_pin, 'owner_sha256': sha(owner)}, indent=2))
