"""Bind new publication files; all writes stay in this proposal directory."""
from pathlib import Path
import gzip
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
PROPOSED = HERE/'proposed'
BASE = HERE.parent
ACTUAL = Path('/home/sgusev/worktrees/minlp-campaign-report')
PIN = 'a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
DATA = 'report/data/im06-bt12-theory'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def dump(p, d):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')

inputs = []
for original, dest, compress in [
    (BASE/'preserved-worktree.json', 'protected-worktree.json.gz', True),
    (BASE/'jc07-bt04-root/published-verification.json', 'parent-published-verification.json', False),
    (BASE/'jc07-bt04-root/im06-bt12-intake.json', 'root-integrity-intake.json', False),
]:
    b = original.read_bytes()
    payload = gzip.compress(b,compresslevel=9,mtime=0) if compress else b
    p = PROPOSED/DATA/'inputs'/dest
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(payload)
    inputs.append({'source':str(original),'source_bytes':len(b),'source_sha256':sha(b),
        'destination':p.relative_to(PROPOSED).as_posix(),'payload_sha256':sha(payload),
        'encoding':'gzip' if compress else 'identity','authority':'integrity/provenance only; no new mathematical/native/DATA vote'})
paths = ['report/main.tex','report/tools/measured_extension.py',
    'report/data/measured-topic-extension/tranche.json',
    'report/data/jc07-bt04-theory/root-integration.json',
    'report/data/jc07-bt04-theory/publication-inputs.json']
gate = json.loads(subprocess.check_output(['git','-C',str(ACTUAL),'show',PIN+':'+paths[3]]))
assert gate['manifest']['sha256'] == '6782b78df99994eb63873cffedcf50d84d15c9c4796e7105b7f68d37acf97bb6'
for review in gate['two_fresh_whole_actual_reviews']:
    paths += [review['receipt'],review['report']]
parent = []
for path in paths:
    b = subprocess.check_output(['git','-C',str(ACTUAL),'show',PIN+':'+path])
    parent.append({'reference_kind':'immutable-published-Git','repository':str(ACTUAL),
        'commit':PIN,'path':path,'bytes':len(b),'sha256':sha(b),
        'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()})
assert sha((ACTUAL/'report/main.pdf').read_bytes()) == gate['PDF']['sha256']
dump(PROPOSED/DATA/'parent-binding.json',{'parent_commit':PIN,
    'PR_background_only':'https://github.com/sergey-gusev94/minlp-bench/pull/1',
    'published_parent_PDF':gate['PDF'],'published_parent_whole_actual_reviews':gate['two_fresh_whole_actual_reviews'],
    'published_parent_references':parent,'additional_exact_inputs':inputs,
    'new_IM06_BT12_actual_report_reviews':'pending; the parent reviews do not approve this addition',
    'current_pending_descriptor_count':14,
    'note':'Earlier next-report-accounting.json is not current authority; no 15-entry assumption used.'})
dump(HERE/'pending-entries.json',{'planning_only':True,'actual_descriptor_modified':False,
    'actual_pin_modified':False,'current_descriptor_preimage_sha256':'5a432553fa2d10b4de137ae51c60d0a2b77d698efa13177bca9f74186da39a47',
    'entries':[{'topic_id':'im06-nonsteady-growth-chains','solvers':{'discopt':'deferred','scip':'deferred'}},
               {'topic_id':'bt12-integer-cutoff-events','solvers':{'discopt':'deferred','scip':'deferred'}}],
    'owner':'ROOT decides actual metadata and renewed pin after applying and reviewing the actual report; no admission is proposed.'})
log = (HERE/'build-r1/standalone.log').read_bytes()
pdf = (HERE/'build-r1/standalone.pdf').read_bytes()
dump(HERE/'build-readback.json',{'status':'PASS','scope':'Isolated two-chapter compilation only; no actual report approval',
    'preamble':'Exact bytes before begin{document} in published a1b8f833 report/main.tex; no additional packages/macros',
    'wrapper_formatting':'Locally scoped sloppy; original leaves unchanged',
    'compile_passes':2,'final_errors':0,'final_warnings':0,'overfull_boxes':0,
    'undefined_references':0,'duplicate_label_check':'Full current active graph plus the four new TeX files checked by verify_proposal.py',
    'PDF':{'path':'build-r1/standalone.pdf','pages':13,'bytes':len(pdf),'sha256':sha(pdf)},
    'log':{'path':'build-r1/standalone.log','sha256':sha(log)},
    'text':{'path':'standalone-readback.txt','sha256':sha((HERE/'standalone-readback.txt').read_bytes()),
        'readback':'All 13 pages inspected; full proofs, original coefficients, adverse/unknown evidence, capture table, gates and wrappers retained'},
    'representative_visual_readback':[{'page':2,'path':'readback-im06-proof.png','assessment':'Complete theorem, hashes, forward/backward displays legible and inside margins'},
        {'page':9,'path':'readback-bt12-proof.png','assessment':'Strict cascade conclusion, N3 path, costs and demand-only proof legible'},
        {'page':11,'path':'readback-bt12-table.png','assessment':'Capture table, one finite cutoff, missing SCIP demand and invalidation caveats legible'}],
    'first_pass_rerun_notices':'Expected label/outlines rerun notices; resolved on second pass',
    'scientific_checker_or_capture_reruns':0,'native_runs':0,'actual_report_publication':False})
files = []
for p in sorted(PROPOSED.rglob('*')):
    if not p.is_file():
        continue
    rel = p.relative_to(PROPOSED).as_posix()
    assert not (ACTUAL/rel).exists(), 'New-file preimage must be absent: '+rel
    b = p.read_bytes()
    files.append({'source':'proposed/'+rel,'destination':rel,'bytes':len(b),'sha256':sha(b),
        'operation':'create-new-file','preimage':{'state':'absent','sha256':None}})
dump(HERE/'application-manifest.json',{'schema':1,'required_parent_commit':PIN,
    'scope':'Only these new files may be copied by ROOT. Existing main/metadata/pin changes remain separate ROOT work.',
    'files':files,'main_insertion':'main-insertion.tex','main_edit_preimage':'application-inputs.json',
    'pin_descriptor_change':None,'implementation_release':False})
print(json.dumps({'status':'PASS','application_new_files':len(files),'payload_bytes':sum(e['bytes'] for e in files)}))
