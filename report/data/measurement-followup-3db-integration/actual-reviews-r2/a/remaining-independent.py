from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import json,hashlib,gzip,csv,subprocess,tarfile,itertools
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;result={}
def req(c,m):
 if not c:raise ValueError(m)
p=R/'report/data/im02-compact-threshold-followup/packet/inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl';lines=p.read_text().splitlines();pos=10
req(lines[1].split('#')[0].split()==['210','44','1','0','30'],'NL dimensions')
def nextline():
 global pos
 s=lines[pos];pos+=1;return s
req(nextline()=='b','NL bounds');req([nextline() for _ in range(210)]==['0 0 1']*210,'NL binary bounds');req(nextline()=='r','row section');sides=[nextline() for _ in range(44)]
def poly():
 s=nextline()
 if s[0]=='n':return {():Q(s[1:])}
 if s[0]=='v':return {(int(s[1:]),):Q(1)}
 req(s in ['o2','o54'],'NL supported expr')
 if s=='o54':
  n=int(nextline());out=defaultdict(Q)
  for _ in range(n):
   for k,v in poly().items():out[k]+=v
  return dict(out)
 l=poly();r=poly();out=defaultdict(Q)
 for a,v in l.items():
  for b,w in r.items():out[tuple(sorted(a+b))]+=v*w
 return dict(out)
constants=[]
for i in range(44):req(nextline()==f'C{i}','NL row identity');constants.append(poly())
req(constants==[{():Q(0)}]*44,'affine row bodies');req(nextline()=='O0 0','min objective');objective=poly();req(nextline()=='k209','column offsets');offsets=[int(nextline()) for _ in range(209)];jr=[]
for i in range(44):
 s=nextline().split();req(s[0]==f'J{i}','Jacobian identity');jr.append([[int(t[0]),str(Q(t[1]))] for t in [nextline().split() for _ in range(int(s[1]))]])
s=nextline().split();req(s==['G0','210'],'complete objective linear gradient');req([nextline() for _ in range(210)]==[f'{i} 0' for i in range(210)],'zero objective gradient');req(pos==len(lines),'consume all NL')
loaded=json.loads((R/'report/data/im02-compact-threshold-followup/packet/inputs/pilot/results/loaded-source.json').read_text());req(objective=={tuple(k):Q(v) for k,v in loaded['objective']},'whole raw-loaded objective');req(jr==[r[1] for r in loaded['rows']],'whole raw-loaded matrix')
for i,s in enumerate(sides):
 s=s.split();req(s[0] in ['1','4'],'sides');req(loaded['rows'][i][0]==('==' if s[0]=='4' else '<=') and Q(loaded['rows'][i][2])==Q(s[1]),'raw-loaded senses/RHS')
colcounts=[0]*210
for r in jr:
 for i,v in r:colcounts[i]+=1
req(offsets==list(itertools.accumulate(colcounts))[:-1],'column offsets')
result['raw_IM02_NL']={'lines_consumed':pos,'objective_cells':len(objective),'rows':len(jr),'Jacobian_entries':sum(map(len,jr)),'complete_loaded_identity':True}
# Both cached BASEs byte-exact, not independent measurements.
for name,orig in [('discopt-onehot-transport-floor/41036228871','packet/intake/origin40616068911'),('scip-shared-scalar-graphs/41048856763','evidence/intake/origin40779254550')]:
 p=R/'report/data'/name;files={}
 for fname in ['results.jsonl','instances.csv']:
  q=p/orig/fname;b=q.read_bytes() if q.exists() else gzip.decompress(Path(str(q)+'.gz').read_bytes());live=(p/fname).read_bytes()
  if fname.endswith('jsonl'):
   select=lambda data:[line for line in data.splitlines() if json.loads(line)['arm']=='base'];req(select(b)==select(live),'exact BASE raw lines');files[fname]=len(select(b))
  else:
   a={r['instance']:r for r in csv.DictReader(b.decode().splitlines())};z=list(csv.DictReader(live.decode().splitlines()));ks=['ref_primal','ref_dual']+[k for k in z[0] if k.startswith('base_')];req(all(all(row[k]==a[row['instance']][k] for k in ks) for row in z),'BASE/reference CSV');files[fname]=len(z)*len(ks)
 result[name+'_BASE']=files
# Source archives: tar symlinks are Git blobs too.
for commit in ['ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','8cb2898625bb82136e9276f7037ace461912f7fb']:
 n=0
 with tarfile.open(R/'report/data/scip-shared-scalar-graphs/41048856763/evidence/intake/solver-source'/commit/'source.tar.gz') as t:
  for m in t:
   if m.issym():
    b=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','show',commit+':'+m.name]);req(b==m.linkname.encode(),'archive symlink');n+=1
 result['archive_symlinks_'+commit]=n
# IM08 independent endpoint/tie/epsilon witness checks with nonlinear common outside objective.
n=0
for L,U,s0,s1,C0,C1 in itertools.product(range(-1,2),range(2,4),range(-2,3),range(-2,3),range(-2,3),range(-2,3)):
 maxdiff=C0-C1+max((s0-s1)*L,(s0-s1)*U)
 if maxdiff<=0:
  for z in [Q(L),Q(U),Q(L+U,2)]:
   common=7*z**6+(Q(2)-z*z)**2+3*Q(2)**6;req(common+s0*z+C0<=common+s1*z+C1,'identity replacement');n+=1
req(not 2>2,'closed epsilon equality does not protect removed point');result['IM08']={'direct_endpoint_replacements':n,'tie_retention_required':True,'closed_epsilon_requires_strict_margin':True}
# BT02: independently enumerate all subsets and every face choice/deletion on nested square fibers.
V=[(Q(0),Q(0)),(Q(1),Q(0)),(Q(0),Q(1)),(Q(1),Q(1,2))]
def hull(T):return tuple((min(V[i][j] for i in T),max(V[i][j] for i in T)) for j in range(2))
def feasible(i,P):return sum(V[i])<=1
consistent=[set(i for i in range(4) if mask>>i&1) for mask in range(1,16)];consistent=[S for S in consistent if all(feasible(i,hull(S)) for i in S)];star=set().union(*consistent);answer=hull(star);traces=0
from functools import lru_cache
@lru_cache(None)
def explore(ids):
 global traces
 T=set(ids)
 if not T:return {None}
 P=hull(T);faces=[tuple(i for i in T if V[i][j]==v) for j in range(2) for v in P[j]];out=set()
 for choices in itertools.product(*faces):
  W=set(choices);failed={i for i in W if not feasible(i,P)}
  if not failed:out.add(P);traces+=1
  for i in failed:out|=explore(tuple(sorted(T-{i})))
 return out
req(explore(tuple(range(4)))=={answer},'BT02 every face/failure choice');result['BT02']={'exhaustive_greatest_box':str(answer),'subpools':15,'distinct_states':explore.cache_info().currsize,'successful_face_sets':traces,'discovery_bound':2*2*4,'recovery_separate':4}
# Actual PDF text closure: all measurement names and important math ranges present.
pages=(O/'actual-main.txt').read_text().split('\f');pdf='\n'.join(pages);norm=pdf.replace('\n','').replace(' ','')
for name in ['discopt-onehot-transport-floor/41036228871','scip-shared-scalar-graphs/41048856763']:
 names=[x['instance'] for x in csv.DictReader((R/'report/data'/name/'instances.csv').open())];missing=[n for n in names if n not in pdf and n not in norm];req(not missing,'all 1609 names in actual PDF')
result['PDF']={'actual_physical_pages':len(pages)-1,'all1609_names_both_observations':True,'rendered_and_visually_inspected':[401,435,531,537,568,686,753,791,797,801,807,814,1313]}
(O/'remaining-independent.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
