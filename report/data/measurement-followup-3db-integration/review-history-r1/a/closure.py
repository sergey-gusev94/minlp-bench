from pathlib import Path
import json,re,gzip,hashlib,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).parent;O=R/'report/data/measurement-followup-3db-integration';m=json.loads((O/'publication-inputs.json').read_bytes());H=lambda b:hashlib.sha256(b).hexdigest();out={};bad=[]
refs=[]
for e in json.loads((R/'report/data/im08-bt02-bt10-theory/transport-inventory.json').read_bytes())['records']:
 if e['disposition']=='immutable_published_git_ref':refs.append((e['reference'],e['sha256']))
for e in json.loads((R/'report/data/ot02-dyadic-native-deferral/copy-omission-manifest.json').read_bytes())['files']:
 if e['action'].startswith('immutable'):refs.append((e,e['source_sha256']))
for ref,sha in refs:
 b=subprocess.check_output(['git','-C',ref['repository'],'show',ref['commit']+':'+ref['path']]);b=gzip.decompress(b) if 'gzip' in ref.get('encoding','') else b
 if H(b)!=sha:bad.append(ref['path'])
out['immutable_references']={'count':len(refs),'bad':bad}
rows=json.loads((R/'report/data/scip-shared-scalar-graphs/41048856763/provenance/evidence-coverage.json').read_bytes())['files'];bad=[]
for e in rows:
 x=e['original'];p=Path(x['path'])
 if not p.is_file() or H(p.read_bytes())!=x['sha256']:bad.append(x['path'])
out['closed_JC04_originals']={'count':len(rows),'bad':bad}
# Independent graph traversal from actual root.
vis=[];labels=[]
def walk(p):
 t='\n'.join(re.split(r'(?<!\\)%',s,maxsplit=1)[0] for s in p.read_text().splitlines());vis.append(p.relative_to(R).as_posix());labels.extend(re.findall(r'\\label\s*\{([^}]+)\}',t))
 for n in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}',t):
  path=R/'report'/n
  if not path.suffix:path=path.with_suffix('.tex')
  walk(path)
walk(R/'report/main.tex');out['graph']={'expansions':len(vis),'unique':len(set(vis)),'labels':len(labels),'duplicate_labels':[x for x,n in collections.Counter(labels).items() if n!=1],'matches_manifest':set(vis)==set(m['actual_main_graph'])}
compiler={}
for line in (O/'build-history/final-main.fls').read_text().splitlines():
 if line.startswith('INPUT '):
  p=Path(line[6:]);p=(R/'report'/p).resolve() if not p.is_absolute() else p.resolve()
  if p.is_relative_to(R/'report') and p.is_file() and p.suffix in ['.tex','.txt','.json','.csv','.sty','.cls','.md','.png','.jpg','.pdf'] and p!=R/'report/main.pdf':compiler[p.relative_to(R).as_posix()]=H(p.read_bytes())
out['compiler_closure']={'count':len(compiler),'matches_manifest':compiler==m['actual_compiler_report_sources']}
old='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79';bad=[]
for name in json.loads((R/'report/data/measured-topic-extension/im02-r1/acceptance.json').read_bytes())['owning_scientific_leaves']:
 if (R/name).read_bytes()!=subprocess.check_output(['git','-C',str(R),'show',old+':'+name]):bad.append(name)
out['unchanged_IM02_owning_leaves']=not bad
# Native source approval is separate; exact patch identity only.
patch=(R/'report/data/discopt-absolute-deadlines-followup/packet/final.patch').read_bytes();actual=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','diff','8740242d1688072bd9b444cc106a5b2370ccad86','784f986e92b6b76f45c915d3fd928ce80c923100']);out['clock_exact_final_patch']=patch==actual
# Full published prefix and current source projection, independent counts.
matrix=json.loads((R/'report/data/campaign-decisions/measured-decisions.json').read_bytes());prefix=json.loads(subprocess.check_output(['git','-C',str(R),'show',old+':report/data/campaign-decisions/measured-decisions.json']));ledger=(R/'report/decisions.csv').read_bytes();oldledger=subprocess.check_output(['git','-C',str(R),'show',old+':report/decisions.csv'])
out['prefixes']={'matrix_old':len(prefix),'matrix_current':len(matrix),'exact':matrix[:len(prefix)]==prefix,'ledger_byte_prefix':ledger.startswith(oldledger),'ledger_current':len(ledger.splitlines())-1}
latest={e['feature']:e for e in matrix};mapping=json.loads((R/'report/data/campaign-execution/topic-map.json').read_bytes());main=[f for t in mapping['topics'] if t['document']=='main' for f in t['features']];out['main_advice']={s:dict(collections.Counter(latest[f['id']]['accepted_recommendation'] for f in main if f['solver']==s)) for s in ('discopt','scip')};out['current_book']=latest['discopt-book-star-cuts']['candidate']
aux='\n'.join(p.read_text() for p in (R/'report').rglob('*.aux') if p.parent in {R/'report',R/'report/chapters'})
out['OT05_labels']={k:re.findall(r'\\newlabel\{ot05-calibration:'+k+r'\}\{\{([^}]+)',aux) for k in ['model','B','expand','G']}
log=(O/'build-history/final-main.log').read_text();out['log']={k:log.count(k) for k in ['Overfull','undefined references','multiply defined','LaTeX Warning:']}
body=(R/'report/chapters/evidence/ot05-calibration-body.tex').read_bytes();source=(R/'report/data/ot05-calibration/packet/report.tex').read_bytes();out['OT05_body_exact_slice']=body==source[420:40118]
out['PDF_index_exact']=subprocess.check_output(['git','-C',str(R),'show',':report/main.pdf'])==(R/'report/main.pdf').read_bytes()
(A/'closure.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
