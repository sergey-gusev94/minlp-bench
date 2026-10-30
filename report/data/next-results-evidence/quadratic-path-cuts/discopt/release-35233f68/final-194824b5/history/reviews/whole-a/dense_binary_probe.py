"""Independent cost diagnostic; no solver source mutations or solve claims."""
from discopt._relax.path_cuts import make_separator
from itertools import combinations
import time,json,subprocess
n=32;edges=list(combinations(range(n),2));nc=n*2+len(edges)
s=dict(n_orig=n,n_cols=nc,term_kind=[1]*n,term_i=list(range(n)),term_out=list(range(n,n*2)),term_p=[2]*n,blf_w=list(range(n*2,nc)),blf_a_ptr=list(range(len(edges)+1)),blf_b_ptr=list(range(len(edges)+1)),blf_a_cols=[i for i,j in edges],blf_b_cols=[j for i,j in edges],blf_a_coeffs=[1]*len(edges),blf_b_coeffs=[1]*len(edges),blf_a_const=[0]*len(edges),blf_b_const=[0]*len(edges),global_lo=[0]*nc,global_hi=[1]*nc,integrality=[1]*n+[0]*(nc-n))
t=time.perf_counter();r=make_separator(s)
print(json.dumps({'head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'dense_binary_originals':n,'columns':nc,'seconds':time.perf_counter()-t,'refused':r is None,'role':'single local source-admission cost observation, no speed result'},indent=2))
