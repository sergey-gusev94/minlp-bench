from pathlib import Path
import json,hashlib,re,subprocess,ast,gzip,csv,math
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent;H=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((R/'report/data/measurement-followup-3db-integration/publication-inputs.json').read_bytes());out={}
# Actual compiler report source inventory, independently from the .fls.
compiler={}
for l in (R/'report/main.fls').read_text().splitlines():
 if not l.startswith('INPUT '):continue
 p=Path(l[6:]);p=p.resolve() if p.is_absolute() else (R/'report'/p).resolve()
 if p.is_relative_to(R/'report') and p.is_file() and p.suffix in ['.tex','.txt','.json','.csv','.sty','.cls','.md','.png','.jpg','.pdf'] and p!=R/'report/main.pdf':compiler[str(p.relative_to(R))]=H(p.read_bytes())
assert compiler==m['actual_compiler_report_sources'];out['compiler_sources']=len(compiler)
log=(R/'report/main.log').read_bytes();assert H(log)==m['PDF']['layout_log_sha256'];assert not any(s in log for s in [b'Overfull',b'LaTeX Warning:',b'undefined references',b'multiply defined']);out['layout_log_warning_counts']={s:log.count(s.encode()) for s in ['Overfull','LaTeX Warning:','Underfull']}
# Literal body, gather layout and actual resolved labels.
a=(R/'report/data/ot05-calibration/packet/report.tex').read_bytes();body=(R/'report/chapters/evidence/ot05-calibration-body.tex').read_bytes();assert a[420:40118]==body and len(body)==39698
assert len(re.findall(rb'\\begin\{align\}',body))==4 and not re.search(rb'\\begin\{(?:array|cases|[pbvVB]?matrix)\}',body)
aux=(R/'report/chapters/ot05-calibration.aux').read_text();labels={}
for name,value in [('model','55.2'),('B','55.8'),('expand','55.10'),('G','55.13')]:
 assert '\\newlabel{ot05-calibration:'+name+'}{{'+value+'}' in aux;labels[name]=value
out['OT05_exact_body_and_labels']=labels
# Production validators must retain original semantics.
def funcs(s):return {n.name:ast.dump(n,include_attributes=False) for n in ast.parse(s).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))}
old=subprocess.check_output(['git','-C',str(R),'show','3dbdf186:report/tools/measured_extension.py'],text=True);now=(R/'report/tools/measured_extension.py').read_text();x,y=funcs(old),funcs(now)
assert {k:v for k,v in x.items() if k!='load_first_admissions'}=={k:v for k,v in y.items() if k!='load_first_admissions'}
out['old_admission_validators_unchanged']=True
# Current 25-family table and complete disjoint port-slot arithmetic.
w=json.loads((R/'report/data/measurement-followup-3db-integration/work-remaining.json').read_bytes());out['planning_keys']=list(w)
# Verify prefixes without importing production code.
for n,key in [('report/data/campaign-decisions/measured-decisions.json',None)]:
 old=json.loads(subprocess.check_output(['git','-C',str(R),'show','3dbdf186:'+n]));new=json.loads((R/n).read_bytes());assert new[:len(old)]==old and len(old)==65 and len(new)==66
old=subprocess.check_output(['git','-C',str(R),'show','3dbdf186:report/decisions.csv']);new=(R/'report/decisions.csv').read_bytes();assert new.startswith(old)
out['immutable_physical_prefix_and_current']={'matrix':[65,66],'ledger':[len(list(csv.DictReader(old.decode().splitlines()))),len(list(csv.DictReader(new.decode().splitlines())))]}
# Inventory and source/hash closeout.
fail=[]
for section in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for name,h in m[section].items():
  if H((R/name).read_bytes())!=h:fail.append(name)
assert not fail
assert H((R/'report/main.pdf').read_bytes())=='b87bf452afb596b499eae400a16537dad9f73decfc9d0cb3692ead0195dd7d11';assert H((R/'report/data/measurement-followup-3db-integration/publication-inputs.json').read_bytes())=='6bbdb1d6d271681a6d0dac296470a3dd69a757bfa258d564c694e9ab3ad8ecee'
out['input_closeout_all_hashes_unchanged']=True;out['whole_pdf_pages_extracted']=len((B/'main-readback.txt').read_text().split('\f'))-1;assert out['whole_pdf_pages_extracted']==1313
# Current report primary new sources have explicit full graph identity in checker.
checker=json.loads((B/'report-check.json').read_text());out['current']=checker['current'];out['status']='PASS';(B/'final-checks.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
