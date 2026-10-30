from pathlib import Path
import hashlib,json,subprocess,collections,re
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).parent;B=Path('/home/sgusev/work/minlp-theory-speed-20261030');O=R/'report/data/measurement-followup-3db-integration'
h=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((O/'publication-inputs.json').read_bytes());out={'manifest_sha256':h((O/'publication-inputs.json').read_bytes()),'groups':{}}
idx=dict((v.split(b'\t',1)[1].decode(),v.split(b'\t',1)[0].decode().split()[1]) for v in subprocess.check_output(['git','-C',str(R),'ls-files','-s','-z']).split(b'\0') if v)
for group in ('publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts'):
 bad=[];indexbad=[]
 for p,expected in m[group].items():
  b=(R/p).read_bytes()
  if h(b)!=expected:bad.append(p)
  if idx.get(p)!=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest():indexbad.append(p)
 out['groups'][group]={'count':len(m[group]),'working_mismatches':bad,'index_mismatches':indexbad}
p=json.loads((B/'preserved-worktree.json').read_bytes());cached=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only'],text=True).splitlines())
out['protected']={'inventory_sha256':h((B/'preserved-worktree.json').read_bytes()),'count':len(p['files']),'mismatches':[n for n,d in p['files'].items() if h((R/n).read_bytes())!=d],'staged':sorted(cached&set(p['files']))}
pdf=R/m['PDF']['path'];out['pdf']={'sha256':h(pdf.read_bytes()),'bytes':pdf.stat().st_size,'info':subprocess.check_output(['pdfinfo',str(pdf)],text=True)}
base='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
out['diff']=subprocess.check_output(['git','-C',str(R),'diff','--cached','--numstat',base],text=True)
(A/'custody.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='diff'},indent=2))
