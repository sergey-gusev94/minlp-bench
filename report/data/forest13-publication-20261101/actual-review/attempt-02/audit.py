from pathlib import Path
import os, sys, json, hashlib, subprocess, re, ast, pickle, base64, collections, datetime
D=Path(__file__).resolve().parent
O=D.parent.parent
F=O.parents[2]
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
H=Path('/home/sgusev/repo/minlp-bench')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env.update(GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(D/'tmp'))
os.environ.clear();os.environ.update(env)
inputs={}
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p); b=p.read_bytes();inputs[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def js(p): return json.loads(read(p))
def write(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(x if isinstance(x,bytes) else (json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode())
def bound(x):
 b=read(x['path']);assert sha(b)==x['sha256'],x;assert 'bytes' not in x or len(b)==x['bytes'];return b
def git(root,*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(root),*a],env=env)
def capture(name):
 state={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'R_head':git(R,'rev-parse','HEAD').decode().strip(),'R_status':git(R,'status','--porcelain=v1','--untracked-files=all').decode(),'R_staged':git(R,'diff','--cached','--name-only').decode(),'H_head':git(H,'rev-parse','HEAD').decode().strip(),'H_status':git(H,'status','--porcelain=v1','--untracked-files=all').decode()}
 protect=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
 state['protected']={p:sha(read(R/p)) for p in protect['files']};assert state['protected']==protect['files'];assert len(state['protected'])==476
 assert not set(state['R_staged'].splitlines()).intersection(protect['files'])
 assert state['H_head']=='255831890a6a446257916e8f9e2df039976a9456' and state['H_status']==''
 write(name,state);return state
entry=capture('entry.json')
assert entry['R_head']=='eed0579bd68d8ebe385bf02e8c8f938105c8505e'
authority=js(F/'ROOT-four-admissions-adoption-20261101/ROOT-13-scip-binary-count-forest-adoption.json')
app=json.loads(bound(authority['exact_application']));canonical=json.loads(bound(authority['canonical']))
for key in ['scientific_ROOT_decision','subject_manifest','predecessor_application','review_integrity_and_retention_disposition','ROOT_additional_checks','SOURCE_before','SOURCE_after']:bound(authority[key])
for x in authority['bounded_administrative_review'].values():
 if isinstance(x,dict) and 'path' in x:bound(x)
assert js(O/'forest13-application-01/prepared.json')=={**{k:{'before':v['before'],'after':v['after']} for k,v in app['files'].items()},**{k:{'before':v['before'],'after':v['after']} for k,v in app['creates'].items()}}
applied=js(O/'forest13-application-01/applied.json');application={}
for name,x in app['files'].items():
 before=bound(x['before']);after=bound(x['after']);live=read(R/name)
 assert git(R,'show','HEAD:'+name)==before
 assert live==after==read(O/'forest13-application-01/postimages'/name)
 assert applied[name]==sha(after)
 application[name]={'HEAD_preimage':sha(before),'live_postimage':sha(live)}
for name,x in app['creates'].items():
 assert x['before'] is None
 after=bound(x['after']);assert read(R/name)==after==read(O/'forest13-application-01/postimages'/name)
 assert not git(R,'ls-tree','HEAD','--',name)
 assert applied[name]==sha(after);application[name]={'absent_at_HEAD':True,'live_postimage':sha(after)}
assert len(app['files'])==5 and len(app['creates'])==51
assert canonical['files']=={k:v['after'] for k,v in app['creates'].items()}
before=bound(authority['SOURCE_before']).decode();after=bound(authority['SOURCE_after']).decode()
normalize=lambda s:re.sub(r"(?m)^(HISTORY_SHA256 = )'.*'",r"\1'PIN'",re.sub(r"('sha256': )'[0-9a-f]{64}'",r"\1'PIN'",s))
assert normalize(before)==normalize(after)
tools={}
for p in ['report/tools/measured_extension.py','report/tools/measured_extension_v1.py','report/tools/check_topic_report.py','report/tools/test_legacy_admission.py','report/tools/decision_impact_table.py']:
 if (R/p).exists():
  b=read(R/p);assert b==git(R,'show','HEAD:'+p);tools[p]=sha(b)
assert tools['report/tools/test_legacy_admission.py']=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'
write('application-verification.json',{'files':application,'unchanged_tools':tools,'source_only_two_pin_literals':True})
# Exact original and newer authorities are data, never imported or executed.
for n,h in [('TASK.md','dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2')]:assert sha(read(O.parent/n))==h
assert sha(read(F/'ROOT-next-publication-and-intake-20261101/COMMON.md'))=='6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'
for n,h in [('ROOT-ADOPTIONS.json','e7e0ec87ae2ee1c2e54536391825935235993f443c2d51ee31345e02e4a82e73'),('ROOT-13-scip-binary-count-forest-adoption.json','ba5726a8fe0ff2ee2ca1138b7db51a30b5e2a593a9403d43f2e7f01121e98ab4'),('ROOT-review-integrity-and-retention-disposition.json','9bd4e6406deffeb95aa4453597595b84b0587e87c7a7ac4a974706f3307fd03e')]:
 assert sha(read(F/'ROOT-four-admissions-adoption-20261101'/n))==h
# Capture the sole permitted fresh real full load. Retain the entire value, not just its publication projection.
sys.path.insert(0,str(R/'report/tools'))
from measured_extension import load_campaign
write('loader-launch.json',{'function':'measured_extension.load_campaign','report':str(R/'report'),'overrides':False,'entries':1,'source_sha256':sha(read(R/'report/tools/source_history.py'))})
c=load_campaign(R/'report')
write('loader-full.pickle',pickle.dumps(c,protocol=5))
seen={}
def typed(v):
 if v is None or type(v) in (bool,int,float,str):return v
 if isinstance(v,Path):return {'type':type(v).__name__,'value':str(v)}
 if isinstance(v,bytes):return {'type':'bytes','base64':base64.b64encode(v).decode()}
 key=id(v)
 if key in seen:return {'ref':seen[key]}
 ref=len(seen)+1;seen[key]=ref
 if isinstance(v,dict):return {'id':ref,'type':'dict','items':[[typed(k),typed(x)] for k,x in v.items()]}
 if isinstance(v,(list,tuple,set,frozenset)):return {'id':ref,'type':type(v).__name__,'items':[typed(x) for x in v]}
 assert hasattr(v,'__dict__'),type(v)
 return {'id':ref,'type':type(v).__module__+'.'+type(v).__qualname__,'state':typed(vars(v))}
write('loader-full-typed.json',typed(c))
projection={k:c[k] for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']}
write('loader-projection.json',projection)
parent=js(O/'commands/forest13-real-loader-02/stdout');assert projection==parent
old=js(O/'commands/twelfth-real-loader/stdout')
assert c['matrix'][:-1]==old['matrix'] and c['ledger'][:-1]==old['ledger']
assert c['baseline_events']==old['baseline_events']==2
assert all(v==c['current_sources'][k] for k,v in old['current_sources'].items() if k!='scip-binary-count-forest')
assert all(v==c['current_decisions'][k] for k,v in old['current_decisions'].items() if k!='scip-binary-count-forest')
assert len(c['current_sources'])==51 and len(c['matrix'])==82 and len(c['ledger'])==95
old_ledger=bound(app['files']['report/decisions.csv']['before']);assert read(R/'report/decisions.csv').startswith(old_ledger)
for n in ['report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/topic-map.json','report/data/measured-topic-extension/tranche.json']:
 assert read(R/n)==git(R,'show','HEAD:'+n)
write('loader-preservation.json',{'counts':[82,95,51,2],'parent_projection_equal':True,'prior81_matrix94_ledger_objects':True,'ledger_byte_prefix':True,'other50_current_source_advice':True,'immutable_maps_topic_map_tranche_unchanged':True,'full_value_retained_as':['loader-full.pickle','loader-full-typed.json'],'full_keys':list(c)})
# Frozen six source layers and their live transitive closure are checked independently.
src=next(x for x in c['source']['features'] if x['solver']+'-'+x['feature']=='scip-binary-count-forest')
layers={k:src[k] for k in ('chapter','theory','discussion','implementation','results','provenance') if k in src}
frozen={}
def uncomment(s):return re.sub(r'(?<!\\)%[^\n]*','',s)
def walk(name):
 if name in frozen:return
 b=read(R/name);oldb=git(R,'show','b93753a46fe0f4ea0bc9d5338bed83bf2f8c0418:'+name);assert b==oldb
 frozen[name]=sha(b)
 for child in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}',uncomment(b.decode())):walk('report/'+(child if Path(child).suffix else child+'.tex'))
for k,p in layers.items():assert sha(read(R/p))==src[k+'_sha256'];walk(p)
assert len(layers)==6
write('frozen-science.json',{'layers':layers,'transitive':frozen,'unchanged_at_immutable_commit':'b93753a46fe0f4ea0bc9d5338bed83bf2f8c0418'})
write('inputs-audit-01.json',inputs)
print(json.dumps({'PASS':'application/live real loader/preservation/frozen six layers','counts':[82,95,51,2],'full_return_keys':list(c),'frozen_transitive_count':len(frozen),'inputs':len(inputs)}))
