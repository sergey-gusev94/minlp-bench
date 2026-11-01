from reviewlib import *
import sys,pickle,copy
sys.path.insert(0,str(R/'report/tools'))
from measured_extension import load_campaign
# Only the actual installed loader, no validator/transport/pin overrides.
c=load_campaign((R/'report').resolve())
(D/'full-return.pickle').write_bytes(pickle.dumps(c,protocol=5))
nodes=[];seen={}
def encode(o):
 if o is None or type(o) in (str,int,float,bool):return o
 oid=id(o)
 if oid in seen:return {'ref':seen[oid]}
 i=len(nodes);seen[oid]=i;v={'id':i,'type':type(o).__module__+'.'+type(o).__qualname__};nodes.append(v)
 if isinstance(o,Path):v['value']=str(o)
 elif isinstance(o,dict):v['items']=[[encode(k),encode(x)] for k,x in o.items()]
 elif isinstance(o,(list,tuple,set,frozenset)):v['items']=[encode(x) for x in o]
 elif isinstance(o,bytes):v['hex']=o.hex()
 elif hasattr(o,'__dict__'):v['state']=encode(vars(o))
 else:raise TypeError(type(o))
 return {'ref':i}
root=encode(c);dump('full-return-typed-graph.json',{'root':root,'nodes':nodes})
p={k:c[k] for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']};dump('loader-projection.json',p)
parent=load(O/'commands/diagonal15-real-loader/stdout');assert p==parent
prev=load(O/'commands/energy14-real-loader/stdout')
assert [len(c[x]) for x in ['matrix','ledger','current_sources','baseline_events']]==[84,97,51,2]
assert p['matrix'][:-1]==prev['matrix'];assert p['ledger'][:-1]==prev['ledger'];assert p['baseline_events']==prev['baseline_events']
for k,v in prev['current_sources'].items():
 if k!='scip-diagonal-attainment':assert p['current_sources'][k]==v,k
for k,v in prev['current_decisions'].items():
 if k!='scip-diagonal-attainment':assert p['current_decisions'][k]==v,k
prep=load(O/'diagonal15-application-01/prepared.json');oldledger=record(Path(prep['report/decisions.csv']['before']['path']));assert record(R/'report/decisions.csv').startswith(oldledger)
# Current presentation adapter is independently reproduced only on a private copy.
from decision_impact_table import render
mapping=load(R/'report/data/campaign-execution/topic-map.json')['topics'];ids={f['id'] for t in mapping if t['document']=='main' for f in t['features']}
records=copy.deepcopy([v for k,v in c['current_decisions'].items() if k in ids]);changes={}
for r in records:
 if 'borderline_flips' not in r['full']:
  fid=r['feature'];assert fid in ['scip-binary-count-forest','scip-finite-energy-cover','scip-diagonal-attainment']
  if fid=='scip-finite-energy-cover':
   assert r['full']['gained']==[] and r['full']['lost']==['pedigree_ex485']
   b=record(F/'ROOT-review-adoptions-20261101-v2/ROOT-finite-energy-cover-decision.json');assert hashlib.sha256(b).hexdigest()=='dc1783347a6bb82df4f95005d625ce58f55ad8285648e274f1d48cdbe6bddaeb' and 'borderline status' in json.loads(b)['reason'];values=['pedigree_ex485']
  else:assert r['full']['gained']==r['full']['lost']==[];values=[]
  r['full']['borderline_flips']=values;changes[fid]=values
saved=load(O/'diagonal15-overview-render-input.json');assert records==saved['records'];assert changes==saved['presentation_only_borderline_fields'];assert len(records)==47
text=render(records);assert text==read(R/'report/features/generated/decision-impact.tex');assert text.replace('tab:decision-impact','tab:final-decision-impact')==read(R/'report/features/generated/decision-impact-final.tex')
dump('loader-preservation-and-overview.json',{'counts':[84,97,51,2],'projection_equals_parent':True,'prior83_matrix96_ledger_objects_exact':True,'ledger_byte_prefix_exact':True,'other50_sources_advice_exact':True,'baseline_events_exact':True,'full_return_pickle_and_typed_graph':True,'47_records':True,'private_presentation_fields':changes,'tables_exact_render':True,'table_labels_sole_difference':True,'current_diagonal':p['current_decisions']['scip-diagonal-attainment']})
print('PASS one actual full load; true result retained; 84/97/51/2; preservation and both47-row tables exact')
