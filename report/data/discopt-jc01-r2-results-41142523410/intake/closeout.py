"""Final independent intake checks, plain-language edits and acyclic closure."""
from pathlib import Path
import ast
import csv
import datetime as dt
import hashlib
import io
import json
import re
import stat
import subprocess

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'benchmarks/discopt-jc01-41142523410/intake/independent-20261031'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text())
save=lambda n,x:(D/n).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
F=load(D/'findings.json');inputs=load(D/'input-manifest.json');S=[]
F['passed_total']=F['passed']+sum(x['passed'] for x in F['supplemental_checks'])
F['failed_total']=F['failed']+sum(not x['passed'] for x in F['supplemental_checks'])


def check(name,passed,detail=None):
    S.append({'id':name,'passed':bool(passed),'detail':detail})


def consume(path,capture=None):
    p=Path(path);raw=p.read_bytes();inputs[str(p)]={'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
    if capture:(D/'captured'/capture).write_bytes(raw)
    return raw


def gitdata(commit,rel):
    raw=subprocess.check_output(['git','-C','/home/sgusev/repo/minlp-bench','show',commit+':'+rel])
    inputs['git:/home/sgusev/repo/minlp-bench:'+commit+':'+rel]={'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
    (D/'captured'/(commit[:10]+'-'+rel.replace('/','__'))).write_bytes(raw)
    return raw


current='255831890a6a446257916e8f9e2df039976a9456';historical='172fd5139b7ad508a3a459cbb5027ff51644623a'
oldbench=gitdata(historical,'bench.py');newbench=gitdata(current,'bench.py')
span=lambda src:src[src.index(b'def classify('):src.index(b'\ndef gap(')]
check('historical_classification_function_identical',span(oldbench)==span(newbench))
oldworker=gitdata(historical,'solvers/discopt_worker.py');newworker=gitdata(current,'solvers/discopt_worker.py')
check('historical_worker_executable_AST_identical',ast.dump(ast.parse(oldworker),include_attributes=False)==ast.dump(ast.parse(newworker),include_attributes=False))
for rel in ['solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']:
    check('historical_build_source_identical_'+rel,gitdata(historical,rel)==gitdata(current,rel))
hp=B/'benchmarks/discopt-jc01-41125218340/historical-noise-originals/canonical'
hr=json.loads(consume(hp/'run.json'));hraw=[json.loads(x) for x in consume(hp/'results.jsonl').splitlines()];hcsv=list(csv.DictReader(io.StringIO(consume(hp/'instances.csv').decode(),newline='')));hsummary=json.loads(consume(hp/'summary.json'))
hmap={x['instance']:x for x in hcsv};A=load(D/'analysis.json')
check('historical_SGM_summary_identical',A['historical_noise_raw_full']['sgm']==hsummary['sgm'])
check('historical_complete_name_pairs',len(hraw)==3218 and len(hcsv)==1609 and len({(x['name'],x['arm']) for x in hraw})==3218)
check('historical_CSV_raw_wall_rounding',all(float(hmap[x['name']][x['arm']+'_time'])==round(x['wall'],2) for x in hraw))
current_cases=load(D/'registers/all-case-comparisons.json')
check('historical_reference_columns_match_current',all(x['ref_primal']==current_cases[i]['CSV']['ref_primal'] and x['ref_dual']==current_cases[i]['CSV']['ref_dual'] for i,x in enumerate(sorted(hcsv,key=lambda x:x['instance']))))

C=B/'native-pilots/discopt-jc01-fallback-result-repair'
ready=json.loads(consume(C/'ready.json','qualified-repair-ready.json'))
check('exact_frozen_ready_identity',sha(C/'ready.json')=='c562cdd165d981fa8db57f0756817c9022dfd6708cce60b879fee123e135d0df')
consume(C/'CONTENT.json','qualified-repair-CONTENT.json');consume(C/'source.json','qualified-repair-source.json');consume(C/'qualification.json','qualified-repair-qualification.json')
check('frozen_SOURCE_content_binding',sha(C/'CONTENT.json')==ready['source_subject_sha256'] and sha(C/'source.json')==ready['source_manifest_sha256'] and sha(C/'qualification.json')==ready['qualification_sha256'])
for entry in ready['reviews']:
    rc=json.loads(consume(C/entry['receipt'],'SOURCE-'+entry['reviewer']+'-receipt.json'))
    reviewpath=C/('reviews/round1/'+entry['reviewer']+'/review.md')
    consume(reviewpath,'SOURCE-'+entry['reviewer']+'-review.md')
    check('SOURCE_review_hash_'+entry['reviewer'],sha(reviewpath)==entry['review_sha256']==rc['report']['sha256'])
    check('SOURCE_exact_whole_pass_'+entry['reviewer'],rc['verdict']=='PASS' and rc['subject']['head']==A['run']['arms']['cand']['sha'] and rc['subject']['base']==A['run']['arms']['base']['sha'] and rc['subject']['sha256']==ready['source_subject_sha256'] and rc['whole_scope'] and rc['full_scope'] and rc['unconditional'] and rc['required_findings']==[] and rc['conditions']==[])

for filename in ['report.md','official-DATA-review-brief.md','case-comparisons.md','paired-limit-quality.md']:
    p=D/filename;text=p.read_text()
    replacements={
        'origin40616068911':'origin 40616068911','dual58.828859':'dual 58.828859',
        'optimum4000':'optimum 4000','ordinary-certified5000':'ordinary certified 5000',
        'dual119949':'dual 119949','primal119948.6883':'primal 119948.6883','by0.3117':'by 0.3117','tolerance11.99486983':'tolerance 11.99486983',
        'after55seconds':'after 55 seconds','is-1':'is -1','is+1':'is +1','Common607':'Common 607',
        'charged60seconds':'charged 60 seconds','>5seconds':'>5 seconds','All1,609':'All 1,609',
        'retains1945':'retains 1,945','There are999':'There are 999','cases,957':'cases, 957','and1002':'and 1,002',
        'are563/557':'are 563/557','comparisons434':'comparisons 434','comparisons260':'comparisons 260','all999':'all 999',
        'has200':'has 200','union29':'union 29','of1;':'of 1;','retains1386':'retains 1,386','and298':'and 298','with75':'with 75',
        'paired-quality200/29':'paired-quality 200/29','identical999':'identical 999','had964':'had 964','has140':'has 140','has136':'has 136',
        'complete1,609':'complete 1,609','bd/run41125218340':'bd/run 41125218340','self40441271447':'self 40441271447',
        'approved48-pinned':'approved 48-pinned','versus24-automatic':'versus 24-automatic','finished-1':'finished -1',
        'ratio1.0181294513869614':'ratio 1.0181294513869614','above1.01':'above 1.01','ratio1.0677358082113881':'ratio 1.0677358082113881',
        'All476':'All 476','exact4000':'exact 4000','frozen8740242d':'frozen 8740242d','run41142523410':'run 41142523410',
        'complete1,609/999':'complete 1,609/999','all1609':'all 1,609','all3218':'all 3,218','all999':'all 999',
        'SOURCE/report':'SOURCE/report','source/profile/DATA':'source/profile/DATA'}
    for old,new in replacements.items():text=text.replace(old,new)
    p.write_text(text)

F['closeout_checks']=S;F['passed_total']+=sum(x['passed'] for x in S);F['failed_total']+=sum(not x['passed'] for x in S)
save('findings.json',F);save('input-manifest.json',inputs)
save('historical-context.json',{'historical_run':40441271447,'historical_profile':hr,'current_profile':A['run'],'differences':A['historical_profile_differences'],'checks':S[:9],'scope':'Historical same-source contextual observation only, under prior approved execution-profile exception; not current variability or BASE identity authority.'})
protected=load(B/'preserved-worktree.json')['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
bad=[k for k,h in protected.items() if sha(R/k)!=h or k in staged]
check('last_protected_observation',not bad,{'files':476,'bad':bad})
F['passed_total']+=int(not bad);F['failed_total']+=int(bool(bad));F['last_protected_check']=S[-1];save('findings.json',F)
assert F['failed_total']==0,[x for x in S if not x['passed']]

receipt={'schema':1,'model':'gpt-6.1-sol','settings':'Inherited without overrides; session declaration, not signed attestation','agent':'/root/jc01_repaired_repeat_data_intake','status':'PRELIMINARY_UNACCEPTED_COMPLETE_SAVED_DATA_INTAKE','run':41142523410,'candidate':A['run']['arms']['cand']['sha'],'baseline':A['run']['arms']['base']['sha'],
 'official_DATA_vote':False,'ROOT_performance_judgment_or_admission':False,'whole_actual_vote':False,'numerical_default':'OFF','correctness_scope':'No wrong/error classifications in retained records under exact frozen reference tolerance; unavailable returned points and global solver correctness not certified.',
 'aggregate_checks_passed':F['passed_total'],'aggregate_checks_failed':F['failed_total'],'raw_classifications':3218,'CSV_rows':1609,'CSV_fields':27353,'entire_CSV_bytes_exact':True,'entire_summary_serialization_exact':True,
 'original_artifact_zip_sha256':'85bd7e132e7e3b7cc13c2639fe32e8451b0ce303e7cf0a5a892bcba73fe0882f','reused_BASE_origin':40616068911,'BASE_raw_and_CSV_origin_identity':True,
 'finished':[609,608],'net_finished':-1,'borderline_unexplained_losses':['cvxnonsep_psig20','squfl020-150'],'rounded_full_ratio':A['csv_metrics']['full_ratio'],'common_finished':607,'rounded_common_ratio':A['csv_metrics']['common_finished_ratio'],
 'paired_limits':999,'adverse_paired_quality':200,'favorable_paired_quality':29,'candidate_only_kills':['parabol_p'],'strict_large_slowdowns':[],
 'old_bd_epoch':'Run41125218340 remains preliminary/unaccepted, all original source/data/adverse history preserved; no retrospective cause or repair inference.',
 'server_activation':'UNKNOWN','actual_binary_runtime_build_cache_closure':'UNKNOWN','CPU_RSS_feature_time':'UNAVAILABLE','historical_noise':'40441271447 remains same-source approved-profile context only','protected_files':476,'protected_exact_UNSTAGED':not bad,'perpetual_HEAD_index_PDF_freeze':False,
 'executions':'Own new standard-library metadata/arithmetic/parsing/AST/decompression only and read-only Git. No network, live task/run polling, native/solver/test/build, saved producer/calculator/recovery/scientific import or execution, mutable solver inspection or shared writes.',
 'children':0,'source_changes':False,'shared_report_PR_index_ref_default_tag_baseline_or_merge_changes':False,
 'report':{'path':'report.md','bytes':(D/'report.md').stat().st_size,'sha256':sha(D/'report.md')},'analysis':{'path':'analysis.json','bytes':(D/'analysis.json').stat().st_size,'sha256':sha(D/'analysis.json')},
 'next_gates':['Complete unaccepted report integration preserving all originals/cases/registers','Two complete independent official DATA/report reviews','Actual combined report build/readback and whole-actual gates','ROOT source-specific performance judgment and any explicit append-only admission'],
 'completed_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'closure':'Output manifest binds this receipt and every final physical payload file except itself; no self-hash. Finish/closeout stdout/stderr are process observations outside the scientific claims.'}
save('receipt.json',receipt)
# No output after the manifest: process stdout is intentionally empty, so an
# already-created empty redirected stream does not change during final sealing.
files=[{'path':str(p.relative_to(D)),'bytes':p.stat().st_size,'sha256':sha(p),'mode':stat.S_IMODE(p.stat().st_mode)} for p in sorted(D.rglob('*')) if p.is_file() and p != D/'output-manifest.json']
save('output-manifest.json',{'schema':1,'files':files,'excludes_exact_top_level':['output-manifest.json'],'recursive_basename_exclusions':False,'status':'PRELIMINARY_UNACCEPTED','SOURCE_DATA_or_whole_actual_vote':False})
