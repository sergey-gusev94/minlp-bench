"""Authenticate frozen sources and independently inspect the captured native boundary."""
from pathlib import Path
import hashlib, importlib.util, json, math, subprocess, sys
ROOT=Path(__file__).resolve().parent
REPO='/home/sgusev/repo/discopt-dev'
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
auth=json.loads((ROOT/'source-authentication.json').read_text())
for name,entry in auth.items():
 data=(ROOT/name).read_bytes()
 assert hashlib.sha256(data).hexdigest()==entry['sha256']
 assert data==subprocess.check_output(['git','-C',REPO,'show',entry['head']+':'+entry['git_path']])
prior=ROOT.parent/'book-star-cuts/discopt/improvement-investigation'
subprocess.run([sys.executable,'-B',str(prior/'verify_packet.py')],check=True)
record=json.loads((ROOT/'fixed-source-550-result.json').read_text())
assert record['exception']=='OverflowError' and len(record['calls'])==1
assert digest(record['binary'])==record['binary_sha256']
rec={'frozen_object_bindings':len(auth),'prior_sealed_file_bindings':60,'native_query_supplied_by_solver':True,'default_Model_solve_reach_claimed':False,'source_mismatch':{'original_upper':record['spec']['global_hi'][:5],'square_upper':record['spec']['global_hi'][5:10]},'no_row_returned_before_repair':True}
sp=importlib.util.spec_from_file_location('frozen_book',ROOT/'source/book/python/discopt/_relax/book_cuts.py')
book=importlib.util.module_from_spec(sp);sp.loader.exec_module(book)
def trace(frame,event,arg):
 if event=='exception' and frame.f_code.co_name=='_export' and isinstance(arg[1],OverflowError):
  rhs=frame.f_locals['rhs']
  rec['export_exception']={'type':type(arg[1]).__name__,'rhs_numerator_bits':rhs.numerator.bit_length(),'rhs_denominator_bits':rhs.denominator.bit_length(),'rhs_abs_above_max_float':abs(rhs)>book.Q(sys.float_info.max),'max_bits':book.MAX_BITS,'coefficient_count':len(frame.f_locals['coeff']),'normalized_max_coefficient':float(max(map(abs,frame.f_locals['row'].values())))}
 return trace
sys.settrace(trace)
try:book.make_separator(record['spec'])(record['calls'][0]['query'])
except OverflowError:pass
else:raise AssertionError('frozen captured-query overflow was not reproduced')
finally:sys.settrace(None)
assert rec['export_exception']['rhs_numerator_bits']<=4096
assert rec['export_exception']['rhs_denominator_bits']<=4096
sp=importlib.util.spec_from_file_location('frozen_path',ROOT/'source/path/python/discopt/_relax/path_cuts.py')
path=importlib.util.module_from_spec(sp);sp.loader.exec_module(path)
assert path.make_separator(record['spec']) is None
rec['path_large_source_refused']=True
# Exact universal bound for admitted path exports: <=11 physical coefficients,
# magnitude<=1, conversion error<=2^-53, graph endpoint magnitude<1e38.
from fractions import Fraction as F
rec['path_reserve_bound']='1 + 11 * 10^38 / 2^53 < 2^80'
assert 1+F(11*10**38,2**53)<2**80
rec['helper_fixture_reproduced']=subprocess.run([sys.executable,'-B',str(prior/'numerical-limit/check_overflow.py')],stdout=subprocess.PIPE,text=True,check=True).stdout
(ROOT/'reach-checks.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps({k:v for k,v in rec.items() if k!='helper_fixture_reproduced'},indent=2))
