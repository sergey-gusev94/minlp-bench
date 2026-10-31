"""Fresh additional custody, original author binding and readable table checks."""
import csv, datetime, hashlib, io, json, subprocess, sys, tarfile
from pathlib import Path
H=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=R/'report/data/scip-baseline-corrected-b4a481d9'
with tarfile.open(D/'intake.tar.gz') as t:
    data={m.name.removeprefix('intake/'):t.extractfile(m).read() for m in t if m.isfile()}
def aj(n):return json.loads(data[n])
def sha(b):return hashlib.sha256(b).hexdigest()
def read(n):return json.loads((H/n).read_text())
checks=[]
def check(n,v):
    checks.append({'check':n,'PASS':bool(v)})
    if not v:
        (H/'supplement-failure.json').write_text(json.dumps(checks,indent=2)+'\n')
        raise AssertionError(n)
def equal(a,b):
    if isinstance(a,dict) and isinstance(b,dict):return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list) and isinstance(b,list):return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if isinstance(a,(int,float)) and not isinstance(a,bool) and isinstance(b,(int,float)) and not isinstance(b,bool):return abs(a-b)<=1e-12*max(1,abs(a),abs(b))
    return type(a)==type(b) and a==b
summary=read('summary-recalculated.json');noise=read('noise-recalculated.json')
binding=aj('tables/calculation-binding.json')
check('Author calculator bound as data only',binding['calculator_sha256']==sha(data['calculate.py']) and binding['DATA_vote'] is False and binding['SOURCE_vote'] is False)
for n,m in binding['input_files'].items():check('Author exact input binding '+n,sha(data[n])==m['sha256'] and len(data[n])==m['bytes'])
author_output=aj('calculator-output.json')
check('Original author output full summary',equal(author_output['summary'],summary))
check('Original author output CSV noise all fields',equal(author_output['csv_noise'],noise['full']['csv']))
check('Original author output exceptions/cache',author_output['over5s']==author_output['severe']==0 and author_output['cache_id']==read('BASE-cache-provenance-recalculated.json')['cache_id'])
check('Author recalculated CSV exact',data['tables/instances-recalculated.csv']==data['artifact/instances.csv'])
check('Author discrepancy table empty',aj('tables/csv-discrepancies.json')==[])
v=aj('validation.json')
for item in v['published_old_to_b4_inputs']:
    p='report/data/scip-allocation-correction-41167673425/41167673425/'+item['input']
    old=subprocess.check_output(['git','show',item['published_commit']+':'+p],cwd=R)
    check('Historical published exact Git input '+item['input'],old==data['inputs/old-to-b4/'+item['input']] and sha(old)==item['sha256'])
pairs=[json.loads(l) for l in (H/'all-pairs-recalculated.jsonl').read_text().splitlines()]
index={p['name']:p for p in pairs};author=data['self-evidence.md'].decode()
fmt=lambda x:'null' if x is None else str(x)
for p in pairs:
    n=p['name'];b=p['base'];c=p['cand']
    if b['killed']:
        check('Readable exact kill row '+n,f"| {n} | {b['wall']} | {c['wall']} |" in author)
    if p['base_class'] in ['wrong','error']:
        cells=[n,p['base_class'],fmt(b['status']),fmt(b['objective']),fmt(b['bound']),fmt(b['nodes']),str(b['rc'])+' / '+str(b['killed'])]
        check('Readable wrong/error exact native tuple '+n,'| '+' | '.join(cells)+' |' in author)
old={(r['name'],r['arm']):r for r in [json.loads(l) for l in data['inputs/old-to-b4/results.jsonl'].decode().splitlines()]}
for n in ['blend480','fo8']:
    for label,a in [('old b4 CAND','old'),('fresh BASE','base'),('fresh CAND','cand')]:
        r=old[n,'cand'] if a=='old' else index[n][a]
        cls='solved' if a=='old' else index[n][a+'_class']
        cells=[n,label,cls+'/'+r['status'],str(r['wall']),fmt(r['objective']),fmt(r['bound']),fmt(r['nodes'])]
        check('Readable historical exact row '+n+'/'+label,'| '+' | '.join(cells)+' |' in author)
labels={'full':'Full','boolean-lowreach':'Boolean','grid-counts':'Grid','binary-aliases':'Binary aliases','integer-quadratic':'Integer quadratic','integer-energy':'Integer energy','reflection-rescue':'Reflection','JC04-original':'JC04 original'}
auth_lines=author.splitlines()
for k,label in labels.items():
    matching=[l for l in auth_lines if l.startswith('| '+label+' |')]
    check('Readable selector row exists '+k,len(matching)==1)
    cells=[c.strip() for c in matching[0].strip('|').split('|')]
    z=noise[k]['csv']
    check('Readable exact selector numbers '+k,int(cells[1])==len(noise[k]['names']) and int(cells[2])==z['common_finished'] and abs(float(cells[3])-z['ratio'])<1e-12 and abs(float(cells[4])-z['common_ratio'])<1e-12)
gh=aj('github/run.json');jobs=aj('github/jobs.json');moved=aj('inputs/transition/actual-moved-receipt.json')
chronology={'actual_move_recorded_UTC':moved['recorded_UTC'],'github_run_created_UTC':gh['created_at'],'github_run_started_UTC':gh.get('run_started_at'),'github_run_updated_UTC':gh['updated_at'],'jobs':jobs,'host_started_naive':aj('artifact/run.json')['started'],'host_finished_naive':aj('artifact/run.json')['finished'],'host_timezone_conversion_inferred':False}
check('Workflow created after actual move UTC',datetime.datetime.fromisoformat(gh['created_at'].replace('Z','+00:00'))>datetime.datetime.fromisoformat(moved['recorded_UTC']))
(H/'chronology.json').write_text(json.dumps(chronology,indent=2,sort_keys=True)+'\n')
(H/'supplement-checks.json').write_text(json.dumps({'checks':checks,'all_passed':True,'count':len(checks)},indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','additional_checks':len(checks),'historical_published_Git_objects_verified':3,'all_readable_tables_exact':True},indent=2))
