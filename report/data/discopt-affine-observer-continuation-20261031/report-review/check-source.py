from pathlib import Path
from fractions import Fraction
import difflib,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'affine-observer-next-intake-20261031/report-review';N=R/'report/data/discopt-affine-observer-continuation-20261031';A=B/'affine-observer-next-intake-20261031/root/application.json';head='f3be14920181387a7ec71b1fa7ee6c6d3438bb25'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def ck(name,cond):
 checks.append({'check':name,'pass':bool(cond)});assert cond,name
app=json.loads(A.read_text());ck('antecedent',app['antecedent']==head)
for x in app['changes']:
 p=R/x['path'];before=subprocess.check_output(['git','-C',str(R),'show',head+':'+x['path']]);after=p.read_bytes()
 ck('before '+x['path'],hashlib.sha256(before).hexdigest()==x['before_sha256'])
 ck('after '+x['path'],h(p)==x['after_sha256'])
 ck('ROOT saved preimage '+x['path'],before==(B/'affine-observer-next-intake-20261031/root/preimages'/x['path']).read_bytes())
 if x['kind']=='append':ck('exact retained prefix '+x['path'],after.startswith(before))
 else:
  ops=[o for o in difflib.SequenceMatcher(None,before.splitlines(keepends=True),after.splitlines(keepends=True),autojunk=False).get_opcodes() if o[0]!='equal']
  ck('single insertion only '+x['path'],len(ops)==1 and ops[0][0]=='insert')
for x in app['new_files']:
 p=R/x['path'];ck('new postimage '+x['path'],h(p)==x['sha256'] and p.stat().st_size==x['bytes'])
for stem,label,source in [
 ('discopt-certified-affine-correction-20261031','sec:discopt-affine-correction-contract-20261031',N/'readable/theory/report-theory.tex'),
 ('discopt-root-transaction-observer-20261031','sec:discopt-root-transaction-observer-20261031',N/'readable/observer/report-ready.tex')]:
 p=R/'report/chapters/evidence'/(stem+'.tex');token=('\\label{'+label+'}\n').encode();data=p.read_bytes();ck('unique heading label '+stem,data.count(token)==1);ck('exact body minus label '+stem,data.replace(token,b'')==source.read_bytes())
# Reuse new reviewed payloads exactly, no execution of their scientific checkers.
t=N/'readable/theory';subject=json.loads((t/'SUBJECT.json').read_text())
for x in subject['files']:ck('new theory subject '+x['path'],h(t/x['path'])==x['sha256'] and (t/x['path']).stat().st_size==x['bytes'])
for side in ['a','b']:
 q=json.loads((t/'reviews'/side/'receipt.json').read_text());ck('theory review '+side,q['verdict']=='PASS' and not q['conditions'] and not q['required_findings'] and q['subject_sha256']==h(t/'SUBJECT.json'))
# Authorities untouched by this report-only delta.
prior=R/'report/data/native-followup-integration-20261031/source-inputs.json';oldinputs=json.loads(prior.read_text());changed={x['path'] for x in app['changes']}
for n,v in oldinputs.items():
 if n not in changed:ck('unchanged prior TeX input '+n,h(R/n)==v['sha256'])
guards=json.loads((B/'report-discopt-native-followups-20261031/unchanged-authority-guards.json').read_text())['files']
for n,v in guards.items():ck('unchanged authority '+n,h(R/n)==v['sha256'])
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():ck('protected exact UNSTAGED '+n,h(R/n)==v and n not in staged)
# Fresh independent arithmetic for critical copied formulas, not execution of old checks.
L=2**126-1;ck('bounded normal lower',Fraction(1,L)>Fraction(1,2**126));ck('bounded normal upper',L<2**126)
acc=0.0
for v in [float(2**53),1.0,-float(2**53),-1.0]:acc+=v
ck('ordered merge',acc==-1.0 and sum([2**53,1,-2**53,-1])==0)
ck('tiny drop witness',Fraction(1)+Fraction(1,2**54)*(-2**54)==0)
ck('positive target witness',Fraction(1,2**21)**2==Fraction(1,2**42))
ck('zero product witness',Fraction(0)**2*Fraction(1)**2==0)
# Exhaust all nonvacuous small-grid equality/signed projection cases and all row senses.
points=0
from itertools import product
for co in product([-2,-1,1,2],repeat=2):
 for c in [Fraction(-1,3),Fraction(0),Fraction(1,3)]:
  for sense in ['le','ge','eq']:
   for rhs in [Fraction(-2),Fraction(0),Fraction(2)]:
    for x in product([Fraction(-1),Fraction(0),Fraction(1)],repeat=2):
     val=c+sum(a*v for a,v in zip(co,x));feasible=val<=rhs if sense=='le' else val>=rhs if sense=='ge' else val==rhs
     if not feasible:continue
     for i in range(2):
      rest=[c+co[1-i]*v for v in [Fraction(-1),Fraction(1)]];amin,amax=min(rest),max(rest)
      if sense in ['le','eq']:ck('signed <= projection '+str(points),co[i]*x[i]<=rhs-amin);points+=1
      if sense in ['ge','eq']:ck('signed >= projection '+str(points),co[i]*x[i]>=rhs-amax);points+=1
# Exact dyadic square exporter numerator limits in the copied report.
ck('square coefficient significand bound',(2**26)**2<=2**52 and 2*2**26*2**16<=2**43 and 2*(2**16)**2<=2**33)
out={'status':'PASS','checks':checks,'count':len(checks),'projection_inequalities':points,'new_postimages':len(app['new_files']),'old_TeX_inputs_verified':len(oldinputs)-sum(n in changed for n in oldinputs),'authority_guards':len(guards),'protected_exact_UNSTAGED':len(pro),'application_sha256':h(A),'source_scope':'Changed components and exact reused authorities; no whole-report/SOURCE/DATA vote; no archived program or native execution.'};(D/'source-check-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='checks'}))
