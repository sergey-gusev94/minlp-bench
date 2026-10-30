import pathlib,json,hashlib,subprocess,collections,re
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report'); B=pathlib.Path(__file__).parent; O=R/'report/data/measurement-followup-3db-integration'
h=lambda b:hashlib.sha256(b).hexdigest()
x=json.loads((O/'r2/publication-inputs.json').read_bytes()); out={'manifest_sha256':h((O/'r2/publication-inputs.json').read_bytes()),'task_sha256':h((B.parent/'task.txt').read_bytes())}; errs=[]
allpaths=set()
for name in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 d=x[name]; bad=[]
 for p,v in d.items():
  allpaths.add(p)
  if not (R/p).is_file() or h((R/p).read_bytes())!=v:bad.append(p)
 out[name]={'count':len(d),'mismatches':bad};errs+=bad
proc=subprocess.run(['git','cat-file','--batch'],cwd=R,input=''.join(':'+p+'\n' for p in sorted(allpaths)).encode(),stdout=subprocess.PIPE,check=True)
raw=proc.stdout; pos=0; bad=[]
for p in sorted(allpaths):
 end=raw.index(b'\n',pos); hdr=raw[pos:end].split();pos=end+1
 if len(hdr)<3:bad.append([p,'missing']);continue
 n=int(hdr[2]); b=raw[pos:pos+n];pos+=n+1
 if b!=(R/p).read_bytes():bad.append([p,'bytes'])
out['index']={'checked':len(allpaths),'mismatches':bad}
p=pathlib.Path(x['protected_files']['inventory_path']);d=json.loads(p.read_bytes());staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0'));out['protected']={'inventory_sha256':h(p.read_bytes()),'count':len(d['files']),'mismatches':[p for p,v in d['files'].items() if not (R/p).is_file() or h((R/p).read_bytes())!=v],'staged':sorted(set(d['files'])&staged)}
r1=json.loads((O/'publication-inputs.json').read_bytes());changed=[]
for p,v in r1['publication_files'].items():
 if h((R/p).read_bytes())!=v:changed.append(p)
pre=(O/'review-history-r1/work-remaining.pre-A1.json').read_bytes();out['R1']={'manifest_sha256':h((O/'publication-inputs.json').read_bytes()),'count':len(r1['publication_files']),'changed':changed,'preimage_sha256':h(pre),'original_preimage_match':h(pre)==r1['publication_files']['report/data/measurement-followup-3db-integration/work-remaining.json']}
a=json.loads(pre);b=json.loads((O/'work-remaining.json').read_bytes());out['R1']['semantic_changes']={k:{'old':a.get(k),'new':b.get(k)} for k in set(a)|set(b) if a.get(k)!=b.get(k)}
pdf=R/x['PDF']['path'];out['pdf']={'sha256':h(pdf.read_bytes()),'bytes':pdf.stat().st_size,'info':subprocess.check_output(['pdfinfo',str(pdf)]).decode()}
# Recursive literal graph in source order; local paths are report-root relative.
graph=[];labels=[]
def walk(p):
 s=(R/p).read_text();s=re.sub(r'(?<!\\)%[^\n]*','',s);graph.append(p);labels.extend(re.findall(r'\\label\{([^{}]+)\}',s))
 for m in re.finditer(r'\\(?:input|include)\{([^{}]+)\}',s):
  q='report/'+m[1]+('' if pathlib.Path(m[1]).suffix else '.tex')
  if (R/q).exists():walk(q)
walk('report/main.tex');out['literal_graph']={'expansions':len(graph),'unique':len(set(graph)),'duplicates':[p for p,n in collections.Counter(graph).items() if n>1],'manifest_paths_match':set(graph)==set(x['actual_main_graph']),'labels':len(labels),'duplicate_labels':[p for p,n in collections.Counter(labels).items() if n>1]}
# Exact immutable old matrix prefix and ledger byte prefix.
for p in ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']:
 old=subprocess.check_output(['git','show','3dbdf186668e3c7b9817c269116f9a3c5b1e0b79:'+p],cwd=R);new=(R/p).read_bytes()
 if p.endswith('.csv'):out['ledger_prefix']={'byte_prefix':new.startswith(old),'old_lines':len(old.splitlines()),'new_lines':len(new.splitlines())}
 else:
  a=json.loads(old);b=json.loads(new);out['matrix_shape']=[type(a).__name__,list(a)[:8] if isinstance(a,dict) else len(a)]
  if isinstance(a,list):out['matrix_prefix']={'exact':b[:len(a)]==a,'old':len(a),'new':len(b)}
  else:
   for k,v in a.items():
    if isinstance(v,list):out['matrix_prefix']={'key':k,'exact':b[k][:len(v)]==v,'old':len(v),'new':len(b[k])}
(B/'custody.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='R1'},indent=2));print('R1',json.dumps(out['R1'],indent=2))
