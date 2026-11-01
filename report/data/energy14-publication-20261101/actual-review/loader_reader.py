from common_reader import *
import sys,pickle,base64,math,copy
for k in list(os.environ):
 if k.startswith('GIT_'):del os.environ[k]
os.environ['GIT_OPTIONAL_LOCKS']='0'
sys.path.insert(0,str(R/'report/tools'))
from measured_extension import load_campaign
print('One actual full load_campaign, absolute R/report, installed modules, no overrides',flush=True)
c=load_campaign(R/'report')
# Retain the complete actual return first, then encode every type and reference.
with (D/'full-return.pickle').open('xb') as s:pickle.dump(c,s,protocol=5)
nodes=[];seen={}
def enc(x):
 if x is None or type(x) in (bool,int,str):return x
 if type(x)is float:return {'float':x.hex()}
 oid=id(x)
 if oid in seen:return {'ref':seen[oid]}
 i=len(nodes);seen[oid]=i;n={'id':i,'type':type(x).__module__+'.'+type(x).__qualname__};nodes.append(n)
 if isinstance(x,Path):n['value']=str(x)
 elif isinstance(x,bytes):n['base64']=base64.b64encode(x).decode()
 elif isinstance(x,dict):n['items']=[[enc(k),enc(v)]for k,v in x.items()]
 elif isinstance(x,(tuple,list,set,frozenset)):n['items']=[enc(v)for v in x]
 elif hasattr(x,'__dict__'):n['attributes']=enc(vars(x))
 else:raise TypeError(type(x))
 return {'ref':i}
root=enc(c);save('full-return-typed-graph.json',{'root':root,'nodes':nodes,'encoding':'All values, types and object references retained, byte values base64; float.hex preserves exact float values.'})
projection={k:c[k]for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']};save('five-field-projection.json',projection)
assert projection==js(O/'commands/energy14-real-loader/stdout')
# Compare HEAD projection from retained current prefix13 author output, without invoking it.
prior=js(O/'commands/forest13-real-loader-02/stdout')
assert c['matrix'][:-1]==prior['matrix'] and c['ledger'][:-1]==prior['ledger']
assert c['baseline_events']==prior['baseline_events']==2
for k,v in prior['current_sources'].items():
 if k!='scip-finite-energy-cover':assert c['current_sources'][k]==v and c['current_decisions'][k]==prior['current_decisions'][k],k
assert read(R/'report/decisions.csv').startswith(read(O/'energy14-application-01/preimages/report/decisions.csv'))
assert [len(c['matrix']),len(c['ledger']),len(c['current_sources']),c['baseline_events']]==[83,96,51,2]
assert js(R/'report/data/campaign-execution/current-source-chapters.json')==json.loads(git('loader-immutable-source-maps','show','HEAD:report/data/campaign-execution/current-source-chapters.json'))
# Verify precisely the private render copy. Do not execute/import overview_adapter or its admin imports.
render_input=js(O/'energy14-overview-render-input.json');mapping=js(R/'report/data/campaign-execution/topic-map.json')['topics']
selected={f['id']for t in mapping if t['document']=='main' for f in t['features']};records=copy.deepcopy([v for k,v in c['current_decisions'].items()if k in selected]);changes={}
for r in records:
 if 'borderline_flips' not in r['full']:
  fid=r['feature'];assert fid in ['scip-binary-count-forest','scip-finite-energy-cover']
  if fid=='scip-finite-energy-cover':
   assert r['full']['gained']==[] and r['full']['lost']==['pedigree_ex485'];dec=read(F/'ROOT-review-adoptions-20261101-v2/ROOT-finite-energy-cover-decision.json');assert digest(dec)=='dc1783347a6bb82df4f95005d625ce58f55ad8285648e274f1d48cdbe6bddaeb';assert 'borderline status' in json.loads(dec)['reason'];values=['pedigree_ex485']
  else:assert r['full']['gained']==r['full']['lost']==[];values=[]
  r['full']['borderline_flips']=values;changes[fid]=values
assert len(records)==47 and records==render_input['records'] and changes==render_input['presentation_only_borderline_fields']
from decision_impact_table import render,flips
rendered=render(records);assert rendered.encode()==read(R/'report/features/generated/decision-impact.tex')==read(O/'energy14-overview-02.tex')
assert rendered.replace('tab:decision-impact','tab:final-decision-impact').encode()==read(R/'report/features/generated/decision-impact-final.tex')
from collections import Counter
save('loader-preservation-and-overview.json',{'counts':[83,96,51,2],'complete_return_preserved':True,'typed_graph_nodes':len(nodes),'full_five_field_equal':True,'prior82_matrix_95_ledger_equal':True,'exact_ledger_byte_prefix':True,'immutable51maps_equal':True,'other50selections_equal':True,'baseline_events':2,'private_render_copy_exact':True,'presentation_changes':changes,'47_main_classification':dict(Counter(r['solver']+':'+r['accepted_recommendation']for r in records)),'rows':[{ 'feature':r['feature'],'flips':flips(r),'advice':r['accepted_recommendation'],'full':r['full']['sgm_ratio'],'affected':r['affected'].get('sgm_ratio')}for r in records]})
print('Full return and typed graph retained. Exact five-field projection, prior objects, immutable maps, other50 selections and both 47-row tables verified.',flush=True)
