"""Bounded producer/native diagnostic; immutable book library, no default-route claim."""
import sys, importlib.util, json, hashlib, os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BINARY=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/target/release/lib_rust.so')
assert hashlib.sha256(BINARY.read_bytes()).hexdigest()=='9390e874d757cb9ffa9d0c5ff9221718758f77a17fd640888c4443838dde2b3d'
spec=importlib.util.spec_from_file_location('discopt._rust',BINARY)
rust=importlib.util.module_from_spec(spec);sys.modules[spec.name]=rust;spec.loader.exec_module(rust)
from discopt import Model
from discopt._relax.spatial_producer import build_spatial_kernel_spec
spec=importlib.util.spec_from_file_location('frozen_book',ROOT/'source/book/python/discopt/_relax/book_cuts.py')
book=importlib.util.module_from_spec(spec);spec.loader.exec_module(book)
m=Model('fixed-source-range')
x=[m.continuous('x'+str(i),lb=3,ub=2.0**550) for i in range(5)]
m.minimize(sum(v**2 for v in x)+sum(x[0]*v for v in x[1:]))
for v in x:
 m.subject_to(v==3)
 for _ in range(4):m.subject_to(v**2>=0)
s=build_spatial_kernel_spec(m)
def enc(v):
 if hasattr(v,'tolist'):return v.tolist()
 if isinstance(v,dict):return {k:enc(a) for k,a in v.items()}
 if isinstance(v,(list,tuple)):return [enc(a) for a in v]
 return v
rec={'binary':str(BINARY),'binary_sha256':hashlib.sha256(BINARY.read_bytes()).hexdigest(),'producer':str(sys.modules[build_spatial_kernel_spec.__module__].__file__),'spec':enc(s),'native_options':{'max_nodes':1,'cut_rounds_root':0,'run_obbt':False,'time_limit_s':10},'calls':[]}
if s is not None:
 kw={k:v for k,v in s.items() if not k.startswith('meta_')}
 sep=book.make_separator(s)
 rec['factory_admitted']=sep is not None
 def callback(query):
  entry={'query':enc(query)};rec['calls'].append(entry)
  try:
   rows=sep(query);entry['rows']=enc(rows);return rows
  except Exception as e:
   entry['exception']=type(e).__name__;entry['message']=str(e);raise
 try:rec['result']=enc(rust.solve_spatial_tree_py(**kw,**rec['native_options'],book_cut_callback=callback))
 except Exception as e:rec['exception']=type(e).__name__;rec['message']=str(e)
(ROOT/'fixed-source-550-result.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps({k:v for k,v in rec.items() if k!='spec'},indent=2))
