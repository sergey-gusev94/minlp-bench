from readlib import *
import sys,pickle
sys.path.insert(0,str(R/'report/tools'))
import source_history
p=R/'report'
assert source_history.__file__==str(R/'report/tools/source_history.py')
read(Path(source_history.__file__))
x=source_history.load_history(p)
# Retain the actual return before reducing it or making diagnostics.
write('full-return.pickle',pickle.dumps(x,protocol=5))
nodes=[]; seen={}
def encode(v):
 if v is None or type(v) in (str,int,float,bool):return {'value':v,'type':type(v).__name__}
 i=id(v)
 if i in seen:return {'ref':seen[i]}
 n=len(nodes);seen[i]=n;node={'id':n,'type':type(v).__module__+'.'+type(v).__qualname__};nodes.append(node)
 if type(v)==dict:node['items']=[[encode(k),encode(a)] for k,a in v.items()]
 elif type(v) in (list,tuple,set,frozenset):node['items']=[encode(a) for a in v]
 elif isinstance(v,Path):node['path']=str(v)
 elif type(v)==bytes:node['hex']=v.hex()
 elif hasattr(v,'__dict__'):node['attributes']=encode(vars(v))
 else:raise TypeError(type(v))
 return {'ref':n}
root=encode(x);save('full-return-typed-graph.json',{'root':root,'nodes':nodes})
projection={k:x[k] for k in ['matrix','ledger','current_sources','current_decisions','baseline_events']}
save('loader-projection.json',projection)
counts=[len(x['matrix']),len(x['ledger']),len(x['current_sources']),x['baseline_events']]
assert counts==[85,98,51,2]
parent=js(O/'commands/matching16-real-loader/stdout');assert projection==parent
save('loader-comparison.json',{'counts':counts,'five_field_projection_equals_parent':True,'return_keys':list(x),'loaded_modules':{k:v.__file__ for k,v in sys.modules.items() if getattr(v,'__file__',None) and str(R/'report/tools') in v.__file__},'retention':'Exact actual full return pickle and typed graph precede projection and diagnostics. No bypasses or overrides.'})
print(json.dumps({'counts':counts,'parent_equal':True,'return_keys':list(x)}))
