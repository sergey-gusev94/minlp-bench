"""Independent saved-record documentary review; no source/test/proof/solve replay."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import re

P = Path(__file__).parent
C = Path('/home/sgusev/work/minlp-campaign')
AD = C / 'campaign-adjudication/scip-assignment-flow-scip-corrected-ab5d7f0d-40823070096'
J = C / 'assignment-flow/scip-corrected-ab5d7f0d/decision-delegated-final-40823070096-v1.json'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
inputs, checks = {}, []

def read(path):
    path = Path(path)
    inputs[str(path)] = sha(path)
    return json.loads(path.read_text()) if path.suffix == '.json' else path.read_text()

def check(name, condition, support):
    assert condition, name
    checks.append({'check': name, 'result': 'PASS', 'support': support})

def apply_delta(text, patch):
    src, lines = text.splitlines(keepends=True), patch.splitlines(keepends=True)
    assert lines[0].startswith('--- ') and lines[1].startswith('+++ ')
    out, pos, i = [], 0, 2
    while i < len(lines):
        m = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\n]*\n', lines[i])
        assert m, lines[i]
        oldn, newn = int(m[2] or 1), int(m[4] or 1)
        start = int(m[1]) - 1 if oldn else int(m[1])
        assert start >= pos
        out.extend(src[pos:start])
        pos, seen_old, seen_new, i = start, 0, 0, i + 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            kind, content = lines[i][0], lines[i][1:]
            assert kind in ' +-'
            if kind in ' -':
                assert src[pos] == content
                pos, seen_old = pos + 1, seen_old + 1
            if kind in ' +':
                out.append(content)
                seen_new += 1
            i += 1
        assert (seen_old, seen_new) == (oldn, newn)
    return ''.join(out + src[pos:])

before, after = read(P / 'method-before.tex'), read(P / 'method-after.tex')
f = read(P / 'frozen-update.json')
check('Exact final payload pin', sha(P / 'method-after.tex') == 'c6106ec4a9e88b93b9f41ebedcf704db523a786bb224ac9ded5f4caff71371a4', 'Parent frozen pin')
check('Exact final freeze and owning parent', sha(P / 'frozen-update.json') == 'cffbaa7da5cd44c4ec3e558f22e55f5c14a26871ee05ec5bd020b8ee2401036c' and f['target_parent'] == '617487bddea9b8705ae88d4f7ed17f91e766474d', 'Frozen source-document identity')
check('All frozen input/output hashes match', all(sha(p) == h for p,h in {**f['input_hashes'], **f['output_hashes']}.items()), 'Twenty input and eight output hashes; bytes only')
old = read(P.parent / 'scip-assignment-docs-3d2bfa98-metric-wording-v0/method-after.tex')
check('Only intended terminology phrase changes from predecessor', old.count('affected/common means') == 1 and old.replace('affected/common means', 'affected and affected-common means') == after, 'Resolved narrow terminology finding')
a, b = before.index('The construction uses integer Bellman'), before.index('\\subsection{Local tests}')
protected = before[a:b]
check('Construction/price authority/algorithm/admission/publication/resources are literal', protected == after[after.index('The construction uses integer Bellman'):after.index('\\subsection{Original a767 local tests}')], 'Byte comparison; no reproof')
limitations = before[before.index('\\subsection{Limitations}'):]
check('Limitations are literal', limitations == after[after.index('\\subsection{Limitations}'):], 'Byte comparison')
old_local = before[before.index('The Release CLI'):before.index('\\subsection{Limitations}')]
new_local = after[after.index('The Release CLI'):after.index('\\subsection{Renewed AB5 qualification and measurement}')]
check('Historical local body is literal after its command label', new_local.replace('The original a767 targeted commands were', 'The targeted commands were') == old_local, 'One historical label substitution')
current = before
for c in f['method_changes']:
    assert current.count(c['before']) == 1
    current = current.replace(c['before'], c['after'], 1)
check('Declared changes reproduce exact final bytes', current == after, 'Seven explicit changes')
current = after
for c in reversed(f['method_changes']):
    assert current.count(c['after']) == 1
    current = current.replace(c['after'], c['before'], 1)
check('Declared changes completely reverse', current == before, 'Exact reverse in memory')
check('Forward unified patch applies exactly', apply_delta(before, read(P / 'method-forward.patch')) == after, 'Strict hunk/context/count application in memory')
check('Reverse unified patch applies exactly', apply_delta(after, read(P / 'method-reverse.patch')) == before, 'Strict hunk/context/count application in memory')

j = read(J)
accepted = read(AD / 'accepted-final-packet-v1.json')
judgment_peer = read(AD / 'review-independent-v1.json')
narrative = read(AD / 'judgment-narrative-v1.md')
assessment = read(AD / 'source-assessment-v1.json')
assessment_md = read(AD / 'source-assessment-v1.md')
static_peer = read(AD / 'static-work-peer-v1.json')
old_result = read('/home/sgusev/worktrees/minlp-campaign-report/report/results/scip-assignment-flow.tex')
check('Canonical/accepted/current source, baseline and run agree', j['candidate'] == accepted['candidate'] == f['candidate'] == '3d2bfa9824bdc76a2117b50c673908171dd5300d' and j['baseline'] == accepted['baseline'] == f['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and j['run_id'] == accepted['run'] == f['run'] == 40823070096, 'Accepted exact source epoch')
check('Header identifies exact current head/baseline/run/option', all(s in after.split('The construction uses')[0] for s in [j['candidate'], j['baseline'], '40823070096', j['candidate_option']]), 'Current metadata table')
check('OFF/default-OFF has no override', j['recommendation'] == j['protocol_default'] == accepted['accepted_recommendation'] == accepted['numerical_default'] == 'off' and j['explicit_override'] is accepted['explicit_default_override'] is False, 'Accepted decision')
check('PR13/default-FALSE/open-unmerged are supported', j['pr'] == 'https://github.com/sergey-gusev94/scip-dev/pull/13' and j['pr'] in after and 'PR open/unmerged' in narrative and 'source-verified FALSE default' in narrative and 'default \\texttt{FALSE}' in after, 'Saved final narrative')
check('Existing judgment peer is PASS47 without findings', judgment_peer['status'] == 'PASS' and judgment_peer['check_count'] == 47 and judgment_peer['findings'] == [], 'Accepted prior narrow judgment review')
check('Old candidate/406067 measurement/48-worker control stay historical', 'eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f' in old_result and '40606733637' in old_result and '48-worker protocol' in old_result and 'older 48-worker control and OFF' in after and 'neither current AB5 BASE/noise nor' in after, 'Historical result and explicit current separation')
check('820 is not promoted as measured current feature', 'earlier 820 qualification is not a measured feature result' in j['code_activation_evidence']['scope'] and '820 composition was not\nserver-measured' in after, 'Canonical local-scope qualifier')
check('Historical finite-bound corrections remain historical', 'Historical finite-bound availability\ncorrections remain under their original source and run.' in after and 'No finite bound disappears;' in old_result and 'very weak finite lower bound' in old_result, 'Retained earlier result')

sol = read(j['source_qualification']['whole_reviews'][0]['path'])
ind = read(j['source_qualification']['whole_reviews'][1]['path'])
qual = read(j['source_qualification']['author_qualification']['path'])
reader = read(j['source_qualification']['factual_reader']['path'])
check('Both current exact-head whole-feature approvals are PASS', sol['result'] == ind['result'] == 'PASS' and sol['source_sha'] == ind['final_head'] == j['candidate'] and sol['baseline_source_sha'] == ind['baseline'] == j['baseline'], 'Existing source qualification receipts')
check('Required existing Sol model and receipt labels match', sol['reviewer'] == 'GPT gpt-6.1-sol' and 'b53820df' in after and 'b3940c33' in after, 'Existing GPT gpt-6.1-sol review, no new gate')
check('Twelve groups pass in each Debug/Release mode', sol['tests_per_mode'] == ind['actual_units_per_mode'] == {'release':12,'debug':12} and 'All 12 unit groups pass in Debug and Release.' in after, 'Saved mode counts')
counts = ind['actual_native_counts']
check('Native qualification is Release-only', qual['required_native_modes'] == ['release'] and 'Native qualification is Release-only' in after, 'Saved author qualification scope')
check('Native counts are three ON plus twenty OFF in five quartets, total23', counts['ON'] == 3 and counts['OFF'] == 20 and counts['four_arm_OFF_groups'] == 5 and counts['native_records'] == len(qual['native_records']) == 23, 'Saved native metadata, no rerun')
check('Constructed ON values/zero nodes are transcribed', '-15, -11 and -55, all zero nodes' in j['code_activation_evidence']['native'] and 'objective/bound $-15$, $-11$ and $-55$ at zero nodes.' in after, 'Canonical activation summary')
check('Default-disabled OFF and nine LP rows/root summaries have current scope', 'Five omitted-option OFF quartets' in j['code_activation_evidence']['native'] and 'all nine LP rows/every printed integer column, root summaries' in j['code_activation_evidence']['native'] and 'Five default-disabled\nOFF quartets supply 20 observations' in after and 'all nine printed LP rows and root summaries' in after, 'Saved current local scope')
check('No new native Debug parity/UBSan/corpus correctness claim', 'No AB5 native Debug parity\nor new UBSan coverage is claimed.' in after and 'no global correctness or official speed gain' in after, 'Explicit local limitations')
check('Separate inherited core diagnostics remain', 'Three inherited LP error diagnostics' in qual['known_core_limits'] and 'Separate inherited core LP diagnostics\nremain' in after, 'Known core scope')
check('Saved factual publication reader is PASS', reader['result'] == 'PASS', 'Existing publication receipt')

contract = accepted['source_contract']
check('Flow remains proposal, not certificate authority', 'Flow status, shortest paths and residual history are not proof authority' in contract['flow_proposal'] and 'The flow constructor remains a proposal.' in after, 'Accepted method contract')
check('Independent prices and complete attainer precede reduction', 'independent_certificate' in contract and 'Independent exact prices and a\ncomplete feasible attainer authorize reduction only after' in after, 'Accepted independent price/attainment contract')
check('Genuine original/current callbacks precede fresh bindings', 'Original and current native feasibility callbacks' in contract['model_and_point_authority'] and 'followed by fresh original/current bindings' in contract['model_and_point_authority'] and 'genuine original\nand current native feasibility callbacks, fresh source/live bindings' in after, 'Accepted callback ordering')
check('Strong-dual/static/stop checks precede fixings', 'strong-dual permission, static publication and stop checks before any fixing' in contract['model_and_point_authority'] and 'strong-dual permission, the static publication contract and final stop\nchecks' in after, 'Accepted publication guards')
check('Authorized fixings include assignment columns and epigraph', 'may fix assignment columns and the reconstructed epigraph' in assessment_md and 'Authorized fixings can include assignment columns and the\nreconstructed epigraph.' in after, 'Own source assessment')
check('No Boolean-only/callback-free/custom-bound policy is imported', 'not a binary-only reduction' in after and 'callback-free numerical replay' in after and 'no custom scalar objective bound is\ninstalled.' in after and 'does not submit a custom scalar objective bound' in assessment_md, 'Own publication scope')
check('Copy/setup/inherited enable costs remain unknown without universal restriction', 'Plugin copying is enabled; inherited enable settings' in assessment_md and 'Setup, copied attempts and inherited enable settings remain\nunmeasured.' in after and 'No universal main-only or copied-instance restriction is added.' in after, 'Own copy/setup scope')

observation = j['bounded_source_investigation']['bounded_work_observation']
check('Exact predicate sums both original continuous partitions', 'SCIPgetNOrigContVars(scip)+SCIPgetNOrigContImplVars(scip)' in observation and '\\texttt{SCIPgetNOrigContVars(scip)}\n +\\texttt{SCIPgetNOrigContImplVars(scip)}\\ne1.' in after, 'Saved independent two-counter observation')
check('Preallocation predicate is after existing256-variable cap', 'After the existing at-most-256 original-variable cap' in observation and 'After the existing 256-variable cap, this condition permits refusal before\nallocating the pair matrix' in after, 'Saved guard order')
check('Avoided pair storage is at most512KiB', 'at most 512 KiB' in observation and 'storage is at most 512\\,KiB' in after, 'Saved size bound; no fresh calculation')
check('Implied category must be included, with no impltype-NONE requirement', 'Both count partitions are necessary' in observation and 'does not require an impltype-NONE carrier' in observation and 'Implied\ncontinuous variables must be counted' in after and 'does not require\nan implied-integrality type of NONE.' in after, 'Own assignment-flow type contract')
check('Shortcut is unimplemented/unmeasured with unknown materiality', 'unimplemented and unmeasured' in accepted['final_status'] and 'This screen is unimplemented and\nunmeasured.' in after and 'incidence, elapsed saving and material benefit remain\nunknown' in after, 'Accepted final source-opportunity scope')
check('Shortcut explains no current losses/availability/watchdog', 'any connection to current losses or watchdog are unmeasured' in observation and 'it supplies no loss, availability or watchdog explanation.' in after, 'Explicit cause limitation')
check('No bug or supported substantial revision is diagnosed', assessment['supported_substantial_revision'] is False and assessment['concrete_correctness_findings'] == [] and static_peer['correctness_findings'] == [] and 'no new correctness defect or supported substantial revision' in static_peer['status'], 'Saved assessment/static peer, no source audit')
check('No source/run or revised-code/topic-completion credit follows', 'supports no implementation or extra comparison request here' in observation and 'requested no\nsource change or run' in after and 'no\nrevised-code credit or topic-completion claim' in after, 'Accepted bounded observation')
cohort = j['cohort_interpretation']
check('Original empty declaration retains e3b0 identity', 'Original EMPTY list, SHA e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855' in cohort and 'The original affected declaration is empty' in after, 'Canonical original declaration')
check('Feature/self/control affected and affected-common metrics are null/N/A', 'Every feature/self/control affected and affected-common mean/ratio is NULL/N_A, not 0 or 1' in cohort and 'affected and affected-common means and ratios are null/N/A' in after, 'Corrected explicit subgroup terminology')
check('All1609 primary and old63 census not runtime inactivity', 'all 1609 full-set cases remain primary' in cohort and 'All 1609 full cases remain primary.' in after and 'older 63-model census is historical structural evidence' in cohort and 'zero-admission census supplies no current runtime-inactivity claim.' in after, 'Canonical cohort/census scope')

receipt = {
 'kind':'Independent bounded frozen assignment-flow method factual/scope review',
 'created_utc':datetime.now(timezone.utc).isoformat(),
 'reviewer':'/root/local_environment/matching_chapters/assignment_method_factual_review',
 'independent_of_doc_author':True,'result':'PASS','findings':[],
 'payload':{'path':str(P/'method-after.tex'),'sha256':sha(P/'method-after.tex')},
 'freeze':{'path':str(P/'frozen-update.json'),'sha256':sha(P/'frozen-update.json')},
 'target_parent':f['target_parent'],'target':f['method_target'],
 'candidate':j['candidate'],'baseline':j['baseline'],'run':j['run_id'],
 'check_count':len(checks),'checks':checks,'input_hashes':inputs,
 'protected_method':{'bytes':len(protected.encode()),'sha256':hashlib.sha256(protected.encode()).hexdigest(),'literal':True},
 'literal_limitations':{'bytes':len(limitations.encode()),'sha256':hashlib.sha256(limitations.encode()).hexdigest(),'literal':True},
 'resolved_prepublication_finding':{'finding':'affected/common could be read as full common-finished metrics','resolution':'Final prose says affected and affected-common; this is the only terminology successor change.','status':'resolved'},
 'review_script':{'path':str(Path(__file__)),'sha256':sha(__file__)},
 'review_scope':'Saved accepted records and frozen documentary bytes only: factual transcription, historical/current role separation, literal protection and reversible deltas. No new proof, source audit, DATA audit or solver qualification.',
 'actions':'Read saved documents and named accepted receipts; write only this external review script, JSON and companion prose. No payload, W, solver source, raw data, tests, calculator, solve, remote, default, merge or queue edits/replay.',
 'limits':'No new theorem, Sol, execution, publication or operational gate. Existing source assessments/reviews remain authority. No global correctness, runtime activity, marginal cost or performance/process-cause conclusion.'
}
(P/'method-factual-review.json').write_text(json.dumps(receipt,indent=2)+'\n')
lines = [
 f"PASS: {len(checks)} bounded factual/scope checks, no findings.",
 "",
 "The final method and freeze pins are bound in the JSON receipt.",
 f"The protected {len(protected.encode()):,}-byte construction, price authority, implementation,",
 f"admission, publication and resource block and the {len(limitations.encode()):,}-byte",
 "Limitations section remain literal. Both unified patches apply and reverse",
 "exactly in memory. Historical local commands/results retain their original scope.",
 "",
 "Current exact-source qualification, OFF/default-OFF advice, genuine native",
 "callbacks with fresh bindings, authorized assignment/epigraph fixings and",
 "the unimplemented two-counter allocation observation match saved authority.",
 "Both original CONTINUOUS partitions are required; no impltype-NONE rule is",
 "imported, and no material performance, source/run or topic-completion credit follows.",
 "",
 "The terminology finding is resolved: affected and affected-common metrics",
 "are explicitly N/A. No full common-finished metric is labeled N/A.",
 "",
 "No payload, shared report, source, raw data, test, proof, calculator, solver,",
 "remote or operational change/replay was performed. No new Sol gate is added."
]
(P/'method-factual-review.md').write_text('\n'.join(lines)+'\n')
print(json.dumps({'result':'PASS','check_count':len(checks),'json_sha256':sha(P/'method-factual-review.json'),'md_sha256':sha(P/'method-factual-review.md'),'protected_method':receipt['protected_method'],'literal_limitations':receipt['literal_limitations']},indent=2))

