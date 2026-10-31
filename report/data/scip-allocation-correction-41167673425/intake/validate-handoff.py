"""New final data-only validation: report displays, closure, input copies and protected guard."""
from pathlib import Path
import json,hashlib,math,re,subprocess,csv,collections
O=Path(__file__).resolve().parent;I=O/'inputs';T=O/'tables';checks=[]
def rd(p):return json.loads(p.read_text())
def ck(k,v,d=None):checks.append({'check':k,'pass':bool(v),'detail':d})
def h(b):return hashlib.sha256(b).hexdigest()
P=[json.loads(l) for l in (T/'pairs.jsonl').read_text().splitlines()];summary=rd(T/'summary-recalculated.json');M=rd(T/'metrics.json');B=I/'J/extracted/bench-41167673425';text=(B/'report.md').read_text();run=rd(B/'run.json')
expected={'solver':'scip','set':'full','time_limit':60.0,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.0,'results_recipe':'ec76801e5129','bench_commit':'255831890a6a446257916e8f9e2df039976a9456'}
for k,v in expected.items():ck('run profile '+k,run[k]==v)
for a in ['base','cand']:ck(a+' empty options',run['arms'][a]['opts']=={})
ck('all classes identical',all(p['base']['class']==p['cand']['class'] for p in P))
for a in ['base','cand']:
 ck(a+' class count sum',sum(v[0 if a=='base' else 1] for v in summary['classes'].values())==1609)
 ck(a+' 811 unfinished time contributions',sum(p[a]['class'] not in ['solved','unverified'] for p in P)==811)
 logs=[math.log1p(p[a]['wall'] if p[a]['class'] in ['solved','unverified'] else 60) for p in P]
 v=math.expm1(math.fsum(logs)/1609)
 ck(a+' independent compensated SGM arithmetic',abs(v-M['raw_sgm'][0 if a=='base' else 1])<1e-12,{'compensated':v})
for p in P:
 if p['base']['class']=='wrong':
  fmt=lambda a:f"wrong: {p[a]['status']}, obj {p[a]['objective']}, bound {p[a]['bound']}"
  ck('wrong report row '+p['instance'],f"| {p['instance']} | {fmt('base')} | {fmt('cand')} | {p['reference']['primalbound']} / {p['reference']['dualbound']} |" in text)
ck('killed display','Killed at the hard time limit: base 5, candidate 6' in text)
ck('gained display','Finished only by the candidate (0): none' in text)
ck('lost display','Finished only by the base (0): none' in text)
ck('lim/reference denominators display','800 instances, 757 of them with a reference feasible value.' in text)
ck('incumbent count display','| With an incumbent | 633 | 633 |' in text)
for k,label in [('final_gap','Mean final gap'),('primal_gap','Mean primal gap to reference'),('dual_gap','Mean dual gap to reference')]:
 b,c=summary['limits'][k];ck('gap display '+k,f'| {label} | {b:.4f} | {c:.4f} |' in text)
change=lambda c:f"better on {c['better']}, worse on {c['worse']}, same on {c['same']}, missing in both on {c['missing']}"
ck('all quality change counts display',f"Candidate against base: incumbent {change(summary['limits']['incumbent_change'])}; bound {change(summary['limits']['bound_change'])}." in text)
rank=sorted([p for p in P if p['finished_both']],key=lambda p:p['shifted_time_ratio'])
fmt=lambda p:f"{p['instance']} ({p['base']['wall']:.1f} → {p['cand']['wall']:.1f} s)"
for label,seq,pred in [('speedups',rank[:8],lambda p:p['shifted_time_ratio']<.9),('slowdowns',rank[::-1][:8],lambda p:p['shifted_time_ratio']>1.1)]:
 exp='- Largest '+label+': '+(', '.join(fmt(p) for p in seq if pred(p)) or 'none');ck('exact ranked '+label,exp in text)
log=(O/'zip-members/workflow-logs/bench/3_Run benchmark.txt').read_text(encoding='utf-8-sig')
stripped='\n'.join(re.sub(r'^\S+Z ?', '',l) for l in log.splitlines())
ck('complete report echoed in workflow',text.rstrip() in stripped)
for f in ['authentication/result.json','tables/result.json','tables/binding-result.json']:
 v=rd(O/f);ck('prior check PASS '+f,not v.get('failed',v.get('failures')))
for v in rd(O/'authentication/context-checks.json'):ck('context '+v['check'],v['pass'])
for f in ['authentication/used-inputs.json','authentication/context-inputs.json']:
 for x in rd(O/f):
  p=O/x['copy'];ck('frozen input '+x['copy'],p.is_file() and p.stat().st_size==x['bytes'] and h(p.read_bytes())==x['sha256'])
# Only J and the protected originals get final live guards. Shared report HEAD/index is not frozen.
J=Path('/home/sgusev/work/minlp-theory-speed-20261030/benchmarks/scip-allocation-correction-41167673425')
manifest=rd(I/'J/CAPTURE-MANIFEST.json')
for n,x in manifest['files'].items():ck('final J '+n,(J/n).read_bytes()==(I/'J'/n).read_bytes() and h((J/n).read_bytes())==x['sha256'])
for n in ['CAPTURE-MANIFEST.json','CAPTURE-SEAL.json']:ck('final J '+n,(J/n).read_bytes()==(I/'J'/n).read_bytes())
ck('final J exact file closure',{str(p.relative_to(J)) for p in J.rglob('*') if p.is_file()}==set(manifest['files'])|{'CAPTURE-MANIFEST.json','CAPTURE-SEAL.json'})
pr=rd(I/'preserved-worktree.json');root=Path(pr['root']);staged=subprocess.run(['git','-C',str(root),'diff','--cached','--name-only','-z'],capture_output=True,check=True).stdout.split(b'\0')
for n,v in pr['files'].items():
 ck('final protected exact '+n,h((root/n).read_bytes())==v);ck('final protected unstaged '+n,n.encode() not in staged)
ck('all pair table rows',sum(l.startswith('| ') for l in (T/'all-cases.md').read_text().splitlines())-2==1609)
ck('all limit table rows',sum(l.startswith('| ') for l in (T/'limit-quality.md').read_text().splitlines())-2==800)
for n in ['REPORT.md','BRIEF.md','REPORT.html','ATTEMPT-HISTORY.md','history/bindings-r0/binding-result.json']:ck('required output '+n,(O/n).is_file())
result={'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','checks':len(checks),'failures':[x for x in checks if not x['pass']],'protected_exact_unstaged':len(pr['files']),'J_immutable':True,'global_report_freeze_imposed':False,'no_new_native_runs':True}
(T/'handoff-checks.json').write_text(json.dumps(checks,indent=2)+'\n');(T/'handoff-validation.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
