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


assert (D / 'application-completed.json').is_file()
# Only this existing pending slot changes. Accepted authorities/history are untouched.
t = R / 'report/data/measured-topic-extension/tranche.json'
old = json.loads(t.read_text())
new = json.loads(t.read_text())
entry = next(x for x in new['pending'] if x['topic_id'] == 'jc01-common-scalar-cardinality-anchors')
assert entry['solvers'] == {'discopt': 'deferred', 'scip': 'deferred'}
entry['solvers']['discopt'] = 'qualified-unmeasured'
new_bytes = (json.dumps(new, indent=2) + '\n').encode()
old_pin = sha(t)
write_new(N / 'preimages/tranche.json', t.read_bytes())
t.write_bytes(new_bytes)
new_pin = sha(t)
tool = R / 'report/tools/measured_extension.py'
write_new(N / 'preimages/measured_extension.py', tool.read_bytes())
replace_once(tool, "TRANCHE_SHA256 = '" + old_pin + "'", "TRANCHE_SHA256 = '" + new_pin + "'")
assert new['admissions'] == old['admissions']

# Publish original completed-run data promptly, without treating download as DATA acceptance.
acq = B / 'benchmarks/discopt-jc01-41125218340'
pending = R / 'report/data/discopt-jc01-pending-results-41125218340'
assert not pending.exists()
for source in sorted(p for p in acq.iterdir() if p.is_file()):
    dest = pending / 'acquisition' / source.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)
for source in sorted((acq / 'artifact-originals').iterdir()):
    dest = pending / 'canonical' / source.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)
for source in sorted(p for p in (acq / 'historical-noise-originals').rglob('*') if p.is_file()):
    dest = pending / 'historical-noise-originals' / source.relative_to(acq / 'historical-noise-originals')
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)
write_new(pending / 'README.md', '''These are exact original downloaded artifacts for completed workflow 41125218340.
They are not an accepted measurement. Complete result exposition, independent official
DATA reviews and ROOT's judgment/admission remain separate pending steps. No server
activation is inferred from the local source qualification or these metadata alone.
The historical self40441271447 is retained as contextual noise, not the current BASE
origin. No copied program is execution authority.
''')

plan = json.loads((R / 'report/data/ot02-jc04-side-count-correction-r2/work-remaining.json').read_text())
plan['scope'] = 'ROOT combined actual-report subject: qualified Discopt JC01 source, complete adverse affine-cancellation theory/native diagnostic, completed original JC01 artifacts held unaccepted. No new measured admission. Two fresh whole-actual reviews pending.'
c = plan['counts']
assert (c['accepted_measured_ports'], c['authorized_unmeasured_investigations'], c['other_unmeasured_ports_in_reviewed_families']) == (5, 1, 48)
c['authorized_unmeasured_investigations'] = 2
c['other_unmeasured_ports_in_reviewed_families'] = 47
c['per_solver']['discopt']['separate_authorized_investigation_without_accepted_measurement'] = 1
c['per_solver']['discopt']['reviewed_family_without_accepted_measurement'] = 23
j = next(x for x in plan['families'] if x['family'] == 'JC01')
j['ports']['discopt'] = 'separate_authorized_investigation_without_accepted_measurement'
for name in ['discopt-jc01-qualified-source.tex', 'jc01-affine-cancellation-theory.tex', 'jc01-affine-cancellation-native.tex']:
    p = R / 'report/chapters/evidence' / name
    j.setdefault('report_followups', []).append({'path': p.relative_to(R).as_posix(), 'sha256': sha(p)})
plan['JC01_resource_followup'] = 'Source optimum independently certified; Discopt source bd5948af is separately qualified and default OFF, with completed comparison41125218340 unaccepted. SCIP independently source/cost deferred. Full affine cancellation limitation remains supporting evidence, production fix deferred. No new family or accepted port.'
plan['JC01_qualified_source'] = {
    'source': 'bd5948afd2051bf44833dd07fbbbf405dbbea83c',
    'PR': 'https://github.com/sergey-gusev94/discopt-dev/pull/29',
    'run': '41125218340', 'status': 'SOURCE_QUALIFIED_COMPLETED_COMPARISON_UNACCEPTED',
    'speed_judgment': 'PENDING_COMPLETE_RESULT_EXPOSITION_OFFICIAL_DATA_AND_ROOT'}
plan['not_a_PR_commitment'] = 'The85slots without accepted first-port results are conditional opportunities, including two completed comparisons awaiting DATA/ROOT decisions and possible deferrals. No promised PR, engineering-week or speed forecast.'
write_new(N / 'work-remaining.json', json.dumps(plan, indent=2) + '\n')

p = R / 'report/chapters/evidence/current-work-remaining.tex'
write_new(N / 'preimages/current-work-remaining.tex', p.read_bytes())
replace_once(p, 'Qualified port without accepted measurement & 0 & 1 & 1', 'Qualified port without accepted measurement & 1 & 1 & 2')
replace_once(p, 'Other ports in reviewed families without accepted measurements & 24 & 24 & 48', 'Other ports in reviewed families without accepted measurements & 23 & 24 & 47')
replace_once(p, r'''The qualified slot is SCIP OT02 at \texttt{d0faf8be}. Its completed run
\texttt{41097288193} now has a complete unaccepted results report; official
DATA reviews and ROOT judgment remain pending. This category does not mean that no experiment
has run. The 48 other slots in documented families still lack accepted
measurements. Native deferrals and ongoing permission-only tasks remain
within those slots until their separate gates pass.''',
'''The two qualified slots are SCIP OT02 at \\texttt{d0faf8be} and Discopt
JC01 at \\texttt{bd5948af}. Both standard comparisons have completed.
OT02 run \\texttt{41097288193} has a full unaccepted results report; its
official DATA reviews and ROOT judgment remain pending. JC01 run
\\texttt{41125218340} has its complete original artifacts preserved;
complete results exposition, official DATA reviews and ROOT judgment remain
pending. This category does not mean no experiment has run. The 47 other
slots in documented families lack accepted measurements; native deferrals
remain within those slots until their separate gates pass.''')
replace_once(p, 'data/ot02-jc04-side-count-correction-r2/work-remaining.json', 'data/jc01-qualified-cancellation-integration-b4ca/work-remaining.json')
replace_once(p, '''27 of 45 inventory families, with 18 remaining. The published b883 gate below
binds its earlier 26-family subject.''', '''27 of 45 inventory families, with 18 remaining. The published b4ca gate
binds the prior 27-family subject before these JC01 source and limitation
appendices.''')
replace_once(p, '[published b883 gate](data/jc01-certificate-integration-636ec01/root-integration.json)', '[published b4ca gate](data/ot02-jc04-side-count-correction-r2/root-integration.json)')
replace_once(p, 'The preceding b883 26-family plan remains unchanged as a dated checkpoint.', 'The preceding b883 26-family and b4ca 27-family plans remain unchanged as dated checkpoints.')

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
