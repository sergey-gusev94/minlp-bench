from pathlib import Path
import hashlib,json,subprocess,zipfile,csv
P=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
B=Path('/home/sgusev/repo/minlp-bench')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
names='nuclearva nuclearvb nuclearvc nuclearvd nuclearve nuclearvf nuclear14 nuclear14a nuclear14b nuclear25 nuclear25a nuclear25b nuclear49 nuclear49a nuclear49b nuclear10a nuclear10b nuclear104'.split()
manifest=[]
def save(dst,data,origin):
 p=P/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 manifest.append(dict(path=dst,origin=str(origin),sha256=hashlib.sha256(data).hexdigest()))
def copy(src,dst):save(dst,src.read_bytes(),src)
for f in ['AGENTS.md','research-20260922/benchmark-observations/nuclear-bounds.md','research-20260922/benchmark-observations/review-nuclear-bounds.txt','research-20260922/benchmark-observations/nuclear_cw_bounds.json','research-20260922/nuclear-global/assessment.md','research-20260922/nuclear-global/review-assessment.txt']:
 copy(N/f,'antecedents/'+f)
for d in ['research-20260922/benchmark-observations/code','research-20260922/nuclear-global/code']:
 for f in (N/d).rglob('*.py'):copy(f,'antecedents/'+str(f.relative_to(N)))
for f in (N/'research-20260922/nuclear-global/runs/review').glob('*.txt'):copy(f,'antecedents/'+str(f.relative_to(N)))
for f in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','handoffs/expanded-topic-common.md','handoffs/expanded-topic-specs.json']:
 copy(Path('/home/sgusev/work/minlp-theory-speed-20261030')/f,'authority/'+f)
copy(R/'PROTOCOL.md','authority/PROTOCOL.md');copy(Path('/tmp/minlp-audit-older.md'),'authority/minlp-audit-older.md')
for f in ['bench.py','solvers/discopt_worker.py','data/minlplib.sha256','sets/full.txt']:
 copy(B/f,'harness/'+f)
# Authenticate complete archive then every selected extracted input against its zip member.
D=Path('/home/sgusev/minlp-bench-data/minlplib'); archive=D/'minlplib_nl.zip'
expected=(B/'data/minlplib.sha256').read_text().split()[0]
assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
with zipfile.ZipFile(archive) as z:
 assert len(list((D/'nl').glob('*.nl')))==1609
 selected=[]
 for nm in names:
  f=D/'nl'/f'{nm}.nl'; member=next(x for x in z.namelist() if x.endswith('/'+nm+'.nl') or x==nm+'.nl')
  assert f.read_bytes()==z.read(member)
  copy(f,'inputs/nl/'+f.name);copy(Path('/home/sgusev/.cache/minlplib/minlplib/osil')/(nm+'.osil'),'inputs/osil/'+nm+'.osil')
  selected.append(dict(name=nm,zip_member=member,nl_sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
(P/'source-selection.json').write_text(json.dumps(dict(rule='All 18 historically certified nuclear names, selected before new results; no broader census claim',official_nl_count=1609,archive_sha256=expected,instances=selected),indent=2)+'\n')
for solver,sha,files in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86',['crates/discopt-core/src/nl_parser.rs','python/discopt/modeling/core.py','python/discopt/_relax/presolve_pipeline.py','python/discopt/solvers/_root_presolve.py','python/discopt/solver.py']),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/expr_product.c','src/scip/scip_var.h'])]:
 for f in files:
  data=subprocess.check_output(['git','-C','/home/sgusev/repo/'+solver+'-dev','show',sha+':'+f]);save('frozen/'+solver+'/'+f,data,solver+'@'+sha+':'+f)
for solver,folder in [('scip','scip-baseline-corrected-ab5d7f0d/40779254550'),('discopt','discopt-baseline/40441271447')]:
 for f in ['run.json','instances.csv']:copy(R/'report/data'/folder/f,'baseline/'+solver+'/'+f)
 rows=[r for r in csv.DictReader(open(R/'report/data'/folder/'instances.csv')) if r['instance'] in names];assert len(rows)==18
 (P/'baseline'/solver/'nuclear.json').write_text(json.dumps(rows,indent=2)+'\n')
for f in sorted((R/'report/topics').glob('*.tex')):copy(f,'prior-topics/'+f.name)
receipt=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/snapshot-receipt.json')
copy(receipt,'baseline/scip/snapshot-receipt.json')
(P/'source-manifest.json').write_text(json.dumps(dict(notes_head=subprocess.check_output(['git','-C',str(N),'rev-parse','HEAD'],text=True).strip(),note='HEAD does not reproduce untracked research; exact bytes below are authoritative',files=manifest),indent=2)+'\n')
print('snapshotted',len(manifest),'files; 18 zip-authenticated NL inputs; frozen Git objects only')
