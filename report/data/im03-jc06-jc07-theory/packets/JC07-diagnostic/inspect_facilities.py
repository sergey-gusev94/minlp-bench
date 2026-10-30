"""Query existing interface metadata only: no model construction or optimization."""
from pathlib import Path
import ctypes,hashlib,inspect,json,subprocess,sys,os
R=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
if sys.argv[1]=='discopt':
 import discopt,discopt._rust
 d={'python':sys.executable,'package':discopt.__file__,'extension':discopt._rust.__file__,'extension_sha256':sha(discopt._rust.__file__),'solve_spatial_tree_py_signature':str(inspect.signature(discopt._rust.solve_spatial_tree_py)),'solve_spatial_tree_py_doc':discopt._rust.solve_spatial_tree_py.__doc__,'note':'Metadata only; no Model.solve, observer, callback, LP reconstruction or solve.'}
else:
 import pyscipopt
 p=Path(inspect.getfile(pyscipopt.scip));libs=sorted((p.parent.parent/'pyscipopt.libs').glob('libscip*'))
 d={'python':sys.executable,'binding_version':pyscipopt.__version__,'binding_extension':str(p),'binding_sha256':sha(p),'libraries':[{'path':str(q),'sha256':sha(q)} for q in libs],'ldd':subprocess.run(['ldd',str(p)],capture_output=True,text=True).stdout,'note':'Metadata only; no SCIP model construction, read or optimization. Installed binding is not admitted as AB5.'}
 if len(libs)==1:
  lib=ctypes.CDLL(str(libs[0]));ver={}
  for name in ['SCIPmajorVersion','SCIPminorVersion','SCIPtechVersion','SCIPgetGitHash']:
   try:
    f=getattr(lib,name);f.argtypes=[];f.restype=ctypes.c_char_p if name=='SCIPgetGitHash' else ctypes.c_int;v=f();ver[name]=v.decode() if isinstance(v,bytes) else v
   except AttributeError:ver[name]='symbol absent'
  d['loaded_library_identity']=ver
 d['available_read_only_APIs']={k:str(getattr(pyscipopt.Model,k).__doc__) for k in ['getLPColsData','getLPRowsData','getLPObjVal','getSolVal','catchEvent'] if hasattr(pyscipopt.Model,k)}
 d['binding_search_bounds']=['Current Python import path','Existing Discopt baseline venv','AB5 common immutable release snapshot','File-name search *pyscip* in baseline-transition-20261028 and minlp-theory-speed-20261030; zero hits. Not a global search.']
(R/'evidence'/('facilities-'+sys.argv[1]+'.json')).write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps(d,indent=2))
