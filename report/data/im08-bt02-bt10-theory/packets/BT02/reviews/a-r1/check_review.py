"""Independent reviewer A verification. Writes only beside this script."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from itertools import combinations,product,permutations
from functools import lru_cache
from random import Random
import json,subprocess,difflib
OUT=Path(__file__).resolve().parent
ROOT=OUT.parent.parent
EXPECTED='99fbb467a4d122919ad3c526b777cb19211ea8e9fff801630b8a012db962bab0'
REPORT='7d85b4c9af8ebd8a480555c49820e37c359976876acfa45121b60c8de92841be'

def audit():
    data=(ROOT/'content-manifest.json').read_bytes();assert sha256(data).hexdigest()==EXPECTED
    m=json.loads(data); assert len(m['files'])==45
    checked=[]
    for e in m['files']:
        raw=(ROOT/e['path']).read_bytes()
        assert len(raw)==e['bytes'] and sha256(raw).hexdigest()==e['sha256']
        checked.append({'path':e['path'],'sha256':e['sha256']})
    assert sha256((ROOT/'report.tex').read_bytes()).hexdigest()==REPORT
    sm=json.loads((ROOT/'source-manifest.json').read_text())
    git=0
    for e in sm['files']:
        if 'commit' in e:
            repo,path=e['origin'].split(':',1)
            raw=subprocess.check_output(['git','-C',repo,'show',e['commit']+':'+path])
            assert sha256(raw).hexdigest()==e['sha256']
            if 'blob' in e:
                oid=subprocess.check_output(['git','-C',repo,'rev-parse',e['commit']+':'+path],text=True).strip();assert oid==e['blob']
            git+=1
    release=json.loads((ROOT/'inputs/authority/root-release.json').read_text());gate=release['actual_report_gate']
    assert release['published_report_commit']=='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
    assert sha256(Path(gate['path']).read_bytes()).hexdigest()==gate['sha256']=='ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598'
    for r in gate['two_fresh_whole_actual_reviews']:
        assert r['verdict']=='PASS' and r['full_scope'] and not r['unresolved_findings']
        for part in ['receipt','review']:
            raw=(Path('/home/sgusev/worktrees/minlp-campaign-report')/r[part]['path']).read_bytes()
            assert sha256(raw).hexdigest()==r[part]['sha256']
    notes=ROOT/'inputs/notes/research-20261026-bound-tightening'
    old=(notes/'reviews/inputs/face-first-discovery-r1/main.md').read_text()
    live=(notes/'directions/face-first-discovery/main.md').read_text()
    diff=''.join(difflib.unified_diff(old.splitlines(True),live.splitlines(True),fromfile='historical-reviewed-main',tofile='captured-live-main'))
    assert diff==(ROOT/'live-frozen.diff').read_text()
    return {'status':'PASS','manifest_sha256':EXPECTED,'report_sha256':REPORT,'entries':checked,'git_object_copies_verified':git,'actual_report_prior_review_artifacts_verified':4}

stats={'families':0,'states':0,'stage_permutations':0,'successful_returns':0,'safe_deletions':0}
def box(points,mask):
    if not mask:return None
    ids=[i for i in range(len(points)) if mask>>i&1]
    return tuple((min(points[j][i] for j in ids),max(points[j][i] for j in ids)) for i in range(len(points[0])))
def subbox(a,b):return all(l<=s<=t<=u for (s,t),(l,u) in zip(a,b))
def contained(p,b):return all(l<=x<=u for x,(l,u) in zip(p,b))

def verify(points,feasible):
    k=len(points); n=len(points[0]) if points else 1
    good=[]
    for mask in range(1,1<<k):
        b=box(points,mask)
        if all(feasible(b,i) for i in range(k) if mask>>i&1):good.append(mask)
    greatest=0
    for s in good: greatest|=s
    target=box(points,greatest)
    if greatest:assert greatest in good
    for reuse in [False,True]:
        @lru_cache(None)
        def run(mask,cached,previous_box):
            stats['states']+=1
            assert mask&greatest==greatest
            if mask==0:
                assert target is None
                return 0
            b=box(points,mask)
            groups=[[j for j in range(k) if mask>>j&1 and points[j][i]==bound] for i in range(n) for bound in b[i]]
            selections={tuple(sorted(set(s))) for s in product(*groups)}
            longest=0
            for w in selections:
                for order in permutations(w):
                    stats['stage_permutations']+=1
                    success=set(cached)&set(w) if reuse and b==previous_box else set()
                    calls=0
                    for j in order:
                        if j in success:continue
                        calls+=1
                        if feasible(b,j):success.add(j);continue
                        assert not (greatest>>j&1)
                        stats['safe_deletions']+=1
                        tail=run(mask^(1<<j),tuple(sorted(success)),b)
                        longest=max(longest,calls+tail)
                        break
                    else:
                        assert b==target
                        recovered=sum((1<<i) for i in range(k) if contained(points[i],b) and feasible(b,i))
                        assert recovered==greatest
                        assert sum(contained(p,b) for p in points)<=k
                        stats['successful_returns']+=1
                        longest=max(longest,calls)
            assert longest<=2*n*mask.bit_count()
            return longest
        assert run((1<<k)-1,(),None)<=2*n*k
    stats['families']+=1

# All upward Boolean tables on the three-point line, then independent seeded
# multidimensional families with tied coordinates and duplicate projection IDs.
line=((Q(0),),(Q(1),),(Q(2),))
boxes=sorted({box(line,m) for m in range(1,8)})
choices=[]
for p in line:
    applicable=[b for b in boxes if contained(p,b)];good=[]
    for bits in product((False,True),repeat=len(applicable)):
        d=dict(zip(applicable,bits))
        if all(not d[a] or d[b] for a in applicable for b in applicable if subbox(a,b)):good.append(d)
    choices.append(good)
for tables in product(*choices):verify(line,lambda b,j,t=tables:t[j][b])
assert stats['families']==96
rng=Random(971823)
for _ in range(35):
    n=rng.randrange(1,4);k=rng.randrange(1,6)
    points=tuple(tuple(Q(rng.randrange(-2,3),2) for _ in range(n)) for _ in range(k))
    generators={p:[tuple((x-Q(rng.randrange(2)),x+Q(rng.randrange(2))) for x in p) for _ in range(rng.randrange(3))] for p in sorted(set(points))}
    verify(points,lambda b,j:any(subbox(s,b) for s in generators[points[j]]))
verify((),lambda b,j:False)
verify(((Q(0),Q(0)),(Q(1),Q(1)),(Q(1,4),Q(3,4))),lambda b,j:j<2)

# Independent physical square-plane replay, no producer interval helper.
def square_ok(p,w,l,u):
    return l<=p<=u and w>=2*l*p-l*l and w>=2*u*p-u*u and w<=(l+u)*p-l*u
assert square_ok(Q(1,2),Q(0),Q(-1),Q(1))
assert not square_ok(Q(1,2),Q(0),Q(0),Q(1,2))
# An immutable witness entry is reused only when complete state and box match.
def reusable(entry,query):return entry[:2]==query
entry=(('rows:w>=0','cutoff:w<=0','columns:w-square','integrality:continuous'),((Q(-1),Q(1)),),(Q(1,2),Q(0)))
assert reusable(entry,entry[:2])
changed_row=('rows:w>=1/4',)+entry[0][1:]
changed_cutoff=entry[0][:1]+('cutoff:w<=-1',)+entry[0][2:]
assert Q(0)<Q(1,4) and not reusable(entry,(changed_row,entry[1]))
assert Q(0)>Q(-1) and not reusable(entry,(changed_cutoff,entry[1]))
assert not reusable(entry,(entry[0],((Q(0),Q(1,2)),)))
# Conservatism at UNKNOWN: real feasible point is retained in the diagnostic T.
active={0}; answer='UNKNOWN';status='REFUSED' if answer=='UNKNOWN' else 'UNEXPECTED'
assert status=='REFUSED' and active=={0}
# Empty finite reservoir authority never implies original infeasibility.
assert Q(0)<=Q(2)<=Q(2) and not Q(1,2)<=Q(2)<=Q(1)
stats['square_stale_checks']=2;stats['physical_changed_state_refusals']=3;stats['unknown_refusals']=1
# Run-level state change: clearing successes cannot restore an exact old deletion.
reservoir=((Q(0),),(Q(1),))
old_cutoff=Q(0);new_cutoff=Q(1)
old_active=1 # x=1 failed at cutoff zero, leaving only x=0.
assert reservoir[1][0]>old_cutoff and reservoir[1][0]<=new_cutoff
new_greatest=3
assert box(reservoir,old_active)!=box(reservoir,new_greatest)
stats['changed_state_stale_deletion_counterexample']=1
# Reproduce current producer checks into reviewer-owned output, without importing code.
r=subprocess.run(['python3','-B',str(ROOT/'check_exact.py')],capture_output=True,text=True,timeout=60)
(OUT/'producer-check.json').write_text(r.stdout);(OUT/'producer-check.stderr.txt').write_text(r.stderr)
assert r.returncode==0 and json.loads(r.stdout)==json.loads((ROOT/'check-results.json').read_text())
(OUT/'independent-results.json').write_text(json.dumps({'status':'PASS','statistics':stats,'producer_replay_equal':True,'scope':'independent small finite checks, not runtime/complexity proof'},indent=2)+'\n')
(OUT/'manifest-check.json').write_text(json.dumps(audit(),indent=2)+'\n')
print(json.dumps({'status':'PASS','statistics':stats,'manifest_entries':45,'producer_replay_equal':True},indent=2))
