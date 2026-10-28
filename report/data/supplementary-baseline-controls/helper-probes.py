"""Isolated dispatch-boundary probes: every remote operation is mocked."""
import copy
import fcntl
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

BASE = Path('/home/sgusev/work/minlp-campaign')
sys.path.insert(0, str(BASE))
spec = importlib.util.spec_from_file_location('controls', BASE/'submit-supplementary-baseline-control.py')
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
c = h.c
HEAD = '255831890a6a446257916e8f9e2df039976a9456'
checks = []


def probe(mode, solver='scip', window=1):
    with tempfile.TemporaryDirectory() as tmp:
        c.ROOT = Path(tmp)
        c.REPORT = c.ROOT/'report'
        c.__file__ = str(BASE/'coordinator.py')
        (c.ROOT/'coordinator-dispatch-hold.json').touch()
        (c.ROOT/'coordinator-stop').touch()
        plan = json.loads((BASE/f'supplementary-baseline-controls/plans/{solver}-{window}.json').read_text())
        plan.update(ready=True, status='prepared')
        plan['root_authorization'].update(state='approved', receipt=str(c.ROOT/'supplementary-baseline-controls/root-authorization.json'))
        path = c.ROOT/f'supplementary-baseline-controls/plans/{solver}-{window}.json'
        records = []
        for s, rid in h.ORIGINS.items():
            dest = c.ROOT/str(rid); dest.mkdir()
            m = dict(solver=s, set='full', time_limit=60, workers=24, cpus=None, memory_mb=16000,
                     bench_commit=HEAD, arms={'base':{'sha':c.BASELINES[s], 'opts':{}}},
                     base_reused_from=None, dir=f'/scratch/{rid}-{s}-full',
                     started='2026-10-28T09:00:00', finished='2026-10-28T09:30:00')
            (dest/'run.json').write_text(json.dumps(m))
            records.append(dict(run_id=rid, solver=s, feature='origin', status='completed',
                                conclusion='success', artifacts=str(dest), artifact_validation_errors=[]))
        feature_names = h.MILESTONES[window] + (h.INTERVENING if window == 2 else ())
        for i, name in enumerate(dict.fromkeys(feature_names)):
            rid = 500+i; s,f = name.split('-',1); dest=c.ROOT/str(rid); dest.mkdir()
            (dest/'run.json').write_text(json.dumps({'started':'2026-10-28T11:00:00','finished':'2026-10-28T11:30:00'}))
            c.atomic(c.ROOT/f'ready/{name}.json', {'run_id':rid, 'commit':'f'*40})
            records.append(dict(run_id=rid, solver=s, feature=f, commit='f'*40, status='completed',
                                conclusion='success', artifacts=str(dest), artifact_validation_errors=[]))
        for name in set(h.BEFORE[window]):
            c.atomic(c.ROOT/f'ready/{name}.json', {'publication_status':'prepared'})
        c.atomic(c.ROOT/f'ready/{solver}-grid-counts.json', {'worktree':'fixture'})
        if window==2:
            for s,rid in (('scip',901),('discopt',902)):
                dest=c.ROOT/str(rid);dest.mkdir()
                (dest/'run.json').write_text(json.dumps({'finished':'2026-10-28T10:00:00'}))
                records.append(dict(run_id=rid,solver=s,feature='baseline-control-1',kind=h.KIND,
                                    control_window=1,status='completed',conclusion='success',
                                    artifacts=str(dest),artifact_validation_errors=[]))
            c.atomic(c.ROOT/'supplementary-baseline-controls/window-1-release.json',
                     {'author':'/root','approved':True,'window':1,'controls':{'scip':901,'discopt':902},
                      'input_hashes':{str(c.ROOT/'901/run.json'):h.digest(c.ROOT/'901/run.json')},
                      'checks':{x:True for x in ('timing_boundary','profile_24_auto_16000','baseline_source_identity','base_csv_identity','raw_data_audit')}})
        active=[]; held_lock=None
        if mode=='not approved':plan['root_authorization']['state']='pending'
        if mode=='wrong origin label':plan['expected_comparison_origin_run']=1
        if mode=='feature options':plan['cand_opts']='bad=TRUE'
        if mode=='missing PR key':del plan['pr']
        if mode=='old profile':
            q=c.ROOT/str(h.ORIGINS[solver])/'run.json';m=json.loads(q.read_text());m['workers']=48;q.write_text(json.dumps(m))
        if mode=='missing hold':(c.ROOT/'coordinator-dispatch-hold.json').unlink()
        if mode=='held lock':
            held_lock=(c.ROOT/'coordinator.lock').open('a');fcntl.flock(held_lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        if mode=='missed before boundary':
            q=c.ROOT/f'ready/{h.BEFORE[window][0]}.json';c.atomic(q,{'run_id':777})
        if mode=='before dispatching':
            q=c.ROOT/f'ready/{h.BEFORE[window][0]}.json';c.atomic(q,{'dispatch_status':'dispatching'})
        if mode=='milestone incomplete':next(r for r in records if r['run_id']==500)['status']='in_progress'
        if mode=='active feature':active=[{'databaseId':777,'status':'in_progress'}]
        if mode=='unresolved journal':c.atomic(c.ROOT/'supplementary-baseline-controls/plans/other.json',{'status':'dispatching'})
        if mode=='duplicate':records.append({'kind':h.KIND,'solver':solver,'control_window':window,'run_id':999})
        if mode=='changed coordinator':
            q=c.ROOT/'other-coordinator.py';q.write_text('#changed');c.__file__=str(q)
        if mode=='missing release':(c.ROOT/'supplementary-baseline-controls/window-1-release.json').unlink()
        if mode=='failed release':
            q=c.ROOT/'supplementary-baseline-controls/window-1-release.json';m=json.loads(q.read_text());m['checks']['raw_data_audit']=False;c.atomic(q,m)
        if mode=='intervening too early':
            q=Path(next(r for r in records if f"{r.get('solver')}-{r.get('feature')}"==h.INTERVENING[0])['artifacts'])/'run.json';m=json.loads(q.read_text());m['started']='2026-10-28T09:00:00';c.atomic(q,m)
        if mode=='release input changed':(c.ROOT/'901/run.json').write_text('{}')
        c.atomic(path,plan)
        approval={'author':'/root','approved':True,'helper_sha256':h.digest(Path(h.__file__)),
                  'coordinator_sha256':h.COORDINATOR_SHA256,'contracts':{f'{solver}-{window}':h.contract_digest({**plan,'pr':plan.get('pr')})}}
        if mode=='unsigned receipt':approval['approved']=False
        if mode=='contract mismatch':approval['contracts'][f'{solver}-{window}']='bad'
        c.atomic(c.ROOT/'supplementary-baseline-controls/root-authorization.json',approval)
        calls=[]
        def command(*args, **kw):
            calls.append(args)
            if args[:2]==('gh','api'):return '0'*40 if mode=='changed main' else HEAD
            if args[:2]==('git','rev-parse'):return c.BASELINES[solver]
            if args[:2]==('git','ls-remote'):return c.BASELINES[solver]+'\trefs/tags/baseline^{}'
            assert args[:3]==('gh','workflow','run'),args
            assert json.loads(path.read_text())['status']=='dispatching'
            assert all(x in args for x in ('solver='+solver,'candidate=baseline','base=baseline','workers=24','cpus=','set=full','time_limit=60','cand_opts='))
            assert not any('fresh_base' in x or 'base_opts' in x or 'memory_mb=' in x for x in args)
            return '' if mode=='ambiguous response' else 'https://github.com/test/actions/runs/123456'
        def jc(*args,**kw):
            if args[:3]==('gh','run','list'):return active
            assert args[:3]==('gh','run','view')
            return {'headSha':HEAD,'headBranch':'main','databaseId':123456,'status':'queued'}
        c.command=command;c.json_command=jc;c.registry=lambda:{'runs':records}
        c.save_run=lambda r: records.append(copy.deepcopy(r))
        try:
            h.submit(solver,window)
        except (AssertionError,KeyError,FileNotFoundError,BlockingIOError):
            assert mode!='valid',mode
            submitted=[x for x in calls if x[:3]==('gh','workflow','run')]
            assert len(submitted)==(1 if mode=='ambiguous response' else 0),(mode,calls)
            if mode=='ambiguous response':assert json.loads(path.read_text())['status']=='dispatching'
        else:
            assert mode=='valid',mode
            assert json.loads(path.read_text())['status']=='submitted'
            assert records[-1]['kind']==h.KIND and records[-1]['control_window']==window
            assert records[-1]['expected_comparison_base_source']['run']==f'/scratch/{h.ORIGINS[solver]}-{solver}-full'
        finally:
            if held_lock:held_lock.close()
        checks.append(f'{solver}/{window}: {mode}')


for s in ('scip','discopt'):
    for w in (1,2):probe('valid',s,w)
for mode in ('not approved','unsigned receipt','contract mismatch','wrong origin label','feature options',
             'missing PR key','old profile','missing hold','held lock','missed before boundary',
             'before dispatching',
             'milestone incomplete','active feature','unresolved journal','duplicate','changed coordinator',
             'changed main','ambiguous response'):
    probe(mode)
for mode in ('missing release','failed release','intervening too early','release input changed'):
    probe(mode,window=2)
print(json.dumps({'passed':len(checks),'checks':checks,'remote_actions':0},indent=2))
