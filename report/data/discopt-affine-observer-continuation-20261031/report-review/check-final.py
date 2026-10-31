from pathlib import Path
from decimal import Decimal
import hashlib,json,re,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'affine-observer-next-intake-20261031/report-review';Q=B/'affine-observer-next-intake-20261031/root';F=Q/'build-r1';N=R/'report/data/discopt-affine-observer-continuation-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
binding=Q/'source-inputs.json';ck('Root source binding hash',h(binding)=='b40aad4d0ecaeebcb43d199581a7946061373e249f729a39733580561ea2d46d');src=json.loads(binding.read_text());ck('817 current project inputs',len(src)==817)
for n,v in src.items():ck('frozen actual input '+n,h(R/n)==v['sha256'] and (R/n).stat().st_size==v['bytes'])
fromfls={}
for line in (F/'main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
 if p.is_relative_to(R) and p.suffix in {'.tex','.sty','.cls','.bib','.bst'}:fromfls[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
ck('binding equals actual compiler source set',src==fromfls)
pdfsha='635dc812a6edf244c3df0b0d06cd6113255d809f1fc83fe85e4740b586fbc235';ck('actual frozen PDF',h(F/'main.pdf')==pdfsha);ck('shared report PDF same',h(R/'report/main.pdf')==pdfsha)
log=(F/'main.log').read_text(errors='replace');bad=[line for line in log.splitlines() if re.search(r'Overfull|undefined|multiply defined|Missing character|duplicate.*destination',line,re.I)];ck('clean relevant final log',not bad)
for path,label,number,page in [
 ('report/chapters/native-cheap-quadratic.aux','sec:discopt-root-transaction-observer-20261031','47.4','808'),
 ('report/chapters/jc01-cardinality-anchors.aux','sec:discopt-affine-correction-contract-20261031','62.20','1141'),
 ('report/chapters/baselines.aux','sec:root-affine-observer-continuation-20261031','2.16','56')]:
 data=(R/path).read_text();ck('resolved public label '+label,('\\newlabel{'+label+'}{{'+number+'}{'+page+'}') in data)
# Complete installed transport controls and part stream authentication, read strictly as data.
c=N/'custody';seal=json.loads((c/'SEAL.json').read_text());ck('custody manifest seal',h(c/'OUTPUT-MANIFEST.json')==seal['output_manifest']['sha256']);cm=json.loads((c/'OUTPUT-MANIFEST.json').read_text());files=cm['files'];pairs=list(files.items()) if isinstance(files,dict) else [(x['path'],x) for x in files]
for n,v in pairs:ck('installed custody member '+n,h(c/n)==v['sha256'] and (c/n).stat().st_size==v['bytes'])
ck('custody exact application set',{p.name for p in c.iterdir() if p.is_file()}=={n for n,v in pairs}|{'OUTPUT-MANIFEST.json','SEAL.json'})
a=json.loads((c/'archive.json').read_text());sha=hashlib.sha256();total=0
for part in a['parts']:
 p=c/part['path'];data=p.read_bytes();ck('part '+part['path'],hashlib.sha256(data).hexdigest()==part['sha256'] and len(data)==part['bytes'] and len(data)<=32*1024*1024);sha.update(data);total+=len(data)
ck('complete gzip stream',sha.hexdigest()==a['gzip_stream_sha256'] and total==a['gzip_stream_bytes']);ck('original inventory hash',h(c/'original-inventory.json')==a['inventory_sha256'])
rt=json.loads((c/'roundtrip.json').read_text());ck('complete physical recovery evidence',rt['status']=='PASS' and rt['files']==1994 and rt['directories']==472 and rt['hardlink_aliases']==54 and rt['all_physical_entries_exact'] and rt['mode_uid_gid_ns_mtime_xattrs_exact'] and not rt['recovered_programs_executed_or_imported'])
# The independent observer intake retains its own exact limits; no new runtime authority is inferred.
o=B/'affine-observer-next-intake-20261031/observer';ck('independent intake manifest',h(o/'output-manifest.json')=='94c63ca554fd89d7c2e4697a0adaa6e55505dedee20c3a8c03cecdf547d45665')
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():ck('final protected UNSTAGED '+n,h(R/n)==v and n not in staged)
app=json.loads((Q/'application.json').read_text());changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''};ck('only allowed existing files changed',changed<=set(pro)|{x['path'] for x in app['changes']}|{'report/main.pdf'})
# Bind every actual consumed source/authority/delivery identity without broad new science review.
paths={R/x['path'] for x in app['new_files']}|{R/x['path'] for x in app['changes']}|{R/n for n in src}|{R/n for n in pro}
paths|={Q/n for n in ['application.json','theory-intake.json','root-dispositions.json','report-check.json','source-inputs.json']};paths|={F/n for n in ['main.pdf','main.log','main.fls','page-plan.json','full-text.txt']};paths|={o/'output-manifest.json',o/'review.md',o/'receipt.json'}
identities={str(p):{'bytes':p.stat().st_size,'sha256':h(p)} for p in sorted(paths)}
(D/'input-identities.json').write_text(json.dumps(identities,indent=2)+'\n')
out={'status':'PASS','checks':checks,'count':len(checks),'source_inputs':len(src),'complete_archive_sha256':sha.hexdigest(),'PDF_sha256':pdfsha,'bad_log_lines':bad,'input_identities':len(identities),'native_solves_builds_and_archived_program_execution':0};(D/'final-check-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='checks'}))
