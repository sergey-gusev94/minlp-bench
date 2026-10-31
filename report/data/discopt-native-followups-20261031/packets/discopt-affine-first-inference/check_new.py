"""Independent stdlib readback: never imports Discopt or an acquisition program."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,struct,re,collections,copy
D=Path(__file__).resolve().parent
H=lambda v:hashlib.sha256(json.dumps(v,sort_keys=True).encode()).hexdigest()
def load_events(n):return [json.loads(s) for s in (D/'raw'/n/'events.jsonl').read_text().splitlines()]
def val(v):return float.fromhex(v['hex'])
def leaf(a):
 assert a['shape']==[] and a['dtype'] in ['<f8','<i8'];return Q(struct.unpack('<d' if a['dtype']=='<f8' else '<q',bytes.fromhex(a['bytes_hex']))[0])
def changes(a,b,path=''):
 if type(a)!=type(b):return [(path,a,b)]
 if isinstance(a,dict):return sum((changes(a.get(k),b.get(k),path+'/'+k) for k in a.keys()|b.keys()),[])
 if isinstance(a,list):return [(path,a,b)] if len(a)!=len(b) else sum((changes(x,y,path+'/'+str(i)) for i,(x,y) in enumerate(zip(a,b))),[])
 return [] if a==b else [(path,a,b)]
allr={n:load_events(n) for n in ['direct','direct-complete','ordinary']}
continuity={};math={}
for n,events in allr.items():
 pre=events[0]['snapshot'];post=next(x['snapshot'] for x in events if x['event']=='source_exit');assert pre==post
 states={H(pre):pre}
 for e in events:
  if e['event']=='source_new_state':assert e['sha256']==H(e['snapshot']);states[e['sha256']]=e['snapshot']
 before=[];callback_changes=[];count=collections.Counter()
 for i,e in enumerate(events):
  if e['event']=='callback_enter':before.append(e);count[e['method']]+=1
  if e['event']=='callback_return':
   enter=before.pop();assert enter['method']==e['method'];assert enter['source_sha256'] in states and e['source_sha256'] in states
   if enter['source_sha256']!=e['source_sha256']:callback_changes.append(i)
 assert not before and not callback_changes
 diffs={k:changes(pre,s) for k,s in states.items()};assert all('/lb/bytes_hex' in d[0] or '/ub/bytes_hex' in d[0] for ds in diffs.values() for d in ds)
 domain_states=[]
 for k,s in states.items():
  domain_states.append(dict(sha256=k,boxes=[dict(name=s['nodes'][i]['name'],lo=str(leaf(s['nodes'][i]['lb'])),hi=str(leaf(s['nodes'][i]['ub']))) for i in s['columns']],diffs=diffs[k]))
 continuity[n]=dict(entry_sha256=H(pre),exit_sha256=H(post),entry_equals_exit=True,states=domain_states,callbacks=dict(count),callbacks_changed_source=callback_changes,full_boundary_snapshots=[i for i,x in enumerate(events) if 'source' in x or 'snapshot' in x])
 # Full original source exact scalar affine check (objective separately evaluated, never affine admitted).
 nodes=pre['nodes'];cols={i:j for j,i in enumerate(pre['columns'])}
 def poly(i):
  e=nodes[i]
  if e['type']=='Constant':return ({},leaf(e['value']))
  if e['type']=='Variable':return ({cols[i]:Q(1)},Q(0))
  a,ac=poly(e['left']);b,bc=poly(e['right']);op=e['op']
  if op in ['+','-']:
   sign=1 if op=='+' else -1;c={k:a.get(k,Q(0))+sign*b.get(k,Q(0)) for k in a.keys()|b.keys()};return ({k:v for k,v in c.items() if v},ac+sign*bc)
  if op=='*' and (not a or not b):
   if not a:return ({k:ac*v for k,v in b.items()},ac*bc)
   return ({k:bc*v for k,v in a.items()},ac*bc)
  raise ValueError('outside scalar affine grammar')
 rows=[]
 for r in pre['rows']:
  c,c0=poly(r['root']);rows.append(dict(ordinal=r['ordinal'],coefficients={str(k):str(v) for k,v in c.items()},constant=str(c0),rhs=str(leaf(r['rhs'])),sense=r['sense']))
 assert rows[5]['coefficients']=={} and rows[5]['constant']=='0'
 math[n]=rows
j=json.loads((D/'raw/direct-complete/native.json').read_text());direct=allr['direct-complete'];out=next(e for e in direct if e['event']=='implied_only_return');s=out['stats'];assert [val(x) for x in s['bounds_hi']]==[6,0,1,6,1,1] and s['deltas'][0]['bounds_tightened']==1
ordinary=allr['ordinary'];rootin=next(e for e in ordinary if e['event']=='root_enter');rootout=next(e for e in ordinary if e['event']=='root_return');assert rootin['metadata']==j and rootin['source']==ordinary[0]['snapshot'] and rootout['source']==ordinary[0]['snapshot']
deltas=rootout['stats']['deltas'];assert [(r['pass_name'],r['bounds_tightened']) for r in deltas if r['bounds_tightened']][:2]==[('implied_bounds',1),('probing',5)]
assert [val(v) for v in rootout['stats']['bounds_lo']]==[6,0,1,3,1,0]==[val(v) for v in rootout['stats']['bounds_hi']]
result=next(e for e in ordinary if e['event']=='ordinary_return');r=result['result'];assert r['status']=='optimal' and val(r['bound'])==5000 and r['bound_valid'] and r['gap_certified'] and r['termination']=='exhausted'
# Check every native node against the immutable Python original graph by recursive meaning.
pre=direct[0]['snapshot'];nodes=pre['nodes'];native=j['nodes']
def pyexpr(i):
 e=nodes[i]
 if e['type']=='Constant':return ('constant',leaf(e['value']))
 if e['type']=='Variable':return ('variable',e['index'],e['name'])
 return (e['op'],pyexpr(e['left']),pyexpr(e['right']))
def nexpr(i):
 e=native[i]
 if e['type']=='constant':return ('constant',Q(val(e['value'])))
 if e['type']=='variable':return ('variable',e['index'],e['name'])
 return (e['op'],nexpr(e['left']),nexpr(e['right']))
for a,b in zip(pre['rows'],j['rows']):assert pyexpr(a['root'])==nexpr(b['info'][0]) and a['sense']==b['info'][1] and leaf(a['rhs'])==Q(val(b['info'][2]))
assert pyexpr(pre['objective'])==nexpr(j['objective']);assert native[32]['right']==30==native[31]['left']
# Native observer collector, per-row transitions, ordered bit-level merges.
text=(D/'raw/observer-runtime/stdout').read_text();assert text==(D/'raw/observer/stdout').read_text()
lines=text.splitlines();assert next(s for s in lines if s.startswith('MODEL_BEFORE '))[13:]==next(s for s in lines if s.startswith('MODEL_AFTER '))[12:]
start=next(i for i,s in enumerate(lines) if s.startswith('POLY_BEFORE root=35 '));merges=[]
for s in lines[start+1:]:
 if not s.startswith('MERGE '):break
 a,b,c=map(int,s.rsplit(' ',3)[1:]);f=lambda u:struct.unpack('<d',struct.pack('<Q',u))[0]
 assert f(a)+f(b)==f(c);merges.append(dict(before=f(a).hex(),addend=f(b).hex(),after=f(c).hex(),exact_after=str(Q(f(a))+Q(f(b))),rounded_away=(Q(f(a))+Q(f(b))!=Q(f(c)))))
assert len(merges)==4 and sum(Q(float.fromhex(x['addend'])) for x in merges)==0 and merges[1]['rounded_away'] and float.fromhex(merges[-1]['after'])==-1
linear=[s for s in lines if s.startswith('LINEAR_ROW ')];assert len(linear)==6 and 'terms: [(1, -1.0)], constant: 0.0' in linear[5]
for i in range(5):
 en=next(s for s in lines if s.startswith(f'ROW_ENTER {i} '));ex=next(s for s in lines if s.startswith(f'ROW_EXIT {i} '));assert en[en.index('[Interval'):]==ex[ex.index('[Interval'):ex.index(' ImpliedBoundsStats')]
assert 'bounds_tightened: 1' in next(s for s in lines if s.startswith('ROW_EXIT 5 ')) and 'lo: -0.0, hi: -0.0' in next(s for s in lines if s.startswith('ROW_EXIT 5 '))
processes=[json.loads(x.read_text()) for x in sorted((D/'raw').glob('*/process.json'))];calls=[json.loads(s) for s in (D/'calls.jsonl').read_text().splitlines()];assert len(processes)==5 and len(calls)==4 and sum(p['kind']=='ordinary' for p in processes)==1
(D/'continuity.json').write_text(json.dumps(continuity,indent=2,sort_keys=True)+'\n')
(D/'new-results.json').write_text(json.dumps(dict(exact_original_rows=math['ordinary'],observer_merges=merges,observer_linear_rows=linear,unchanged_native_model=True,ordinary_callback_count=sum(continuity['ordinary']['callbacks'].values()),source_entry_exit_equal=True,temporary_domain_states=len(continuity['ordinary']['states']),source_identity_authority='sampled detached bytes at documented boundaries, no guarantee against unobserved mutate-and-restore',new_totals=dict(processes=5,ordinary_solves=1,extra_explicit_calls=4),cumulative_totals=dict(processes=13,ordinary_solves=5,extra_explicit_calls=34),process_costs=processes),indent=2)+'\n');print('new source/native/observer/continuity/cap readback passed')
