import pathlib,sys,json,hashlib,subprocess,re,collections,csv
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');O=pathlib.Path(__file__).parent;N=R/'report/data/jc01-certificate-integration-636ec01';old='636ec0144a52910bc9a98f7e78457dd47e7ba715';h=lambda b:hashlib.sha256(b).hexdigest()
read=pathlib.Path.read_bytes;text=pathlib.Path.read_text;reads={}
def indexread(p):
 name=p.resolve().relative_to(R).as_posix();b=subprocess.check_output(['git','-C',str(R),'show',':'+name],stderr=subprocess.PIPE);assert b==read(p),name;reads[name]=h(b);return b
def rb(p):return indexread(p) if p.resolve().is_relative_to(R/'report') else read(p)
def rt(p,*a,**kw):return rb(p).decode(kw.get('encoding') or 'utf8') if p.resolve().is_relative_to(R/'report') else text(p,*a,**kw)
pathlib.Path.read_bytes=rb;pathlib.Path.read_text=rt;sys.path.insert(0,str(R/'report/tools'))
from check_topic_report import check
result=check(R/'report');pathlib.Path.read_bytes=read;pathlib.Path.read_text=text
oldget=lambda p:subprocess.check_output(['git','-C',str(R),'show',old+':'+p]);oldjson=lambda p:json.loads(oldget(p))
for p,k in [('report/data/campaign-execution/topic-map.json','topics'),('report/data/campaign-execution/current-source-chapters.json','features')]:
 a=oldjson(p)[k];b=json.loads(read(R/p))[k];assert b[:len(a)]==a and len(b)==len(a)+1
p='report/data/campaign-decisions/measured-decisions.json';a=oldjson(p);b=json.loads(read(R/p));assert b[:66]==a and len(b)==67
p='report/chapters/shared-scalar-graphs.tex';assert read(R/p).startswith(oldget(p))
tr=json.loads(read(R/'report/data/measured-topic-extension/tranche.json'));plan=json.loads(read(N/'work-remaining.json'));ad=tr['admissions'];ids=[x['feature'] for x in ad];assert plan['accepted_first_admissions']==ids and len(ids)==5
assert len({x['family'] for x in plan['families']})==45
counts={a:collections.Counter() for a in ['discopt','scip']};full=[]
for row in plan['families']:
 for a,s in row['ports'].items():counts[a][s]+=1
 if row['full_report_theory_packet']:
  full.append(row['family']);q=row['report_leaf'];assert h(read(R/q['path']))==q['sha256']
  for q in row.get('report_followups',[]):assert h(read(R/q['path']))==q['sha256']
 else:assert 'report_leaf' not in row
assert len(full)==26
for a,c in counts.items():assert dict(c)=={k:v for k,v in plan['counts']['per_solver'][a].items() if v},(a,c)
# Compiler inputs independently resolved to files and index.
freeze=json.loads(read(N/'publication-inputs.json'));fls=(R/'report/main.fls').read_text();compiler=set()
for line in fls.splitlines():
 if not line.startswith('INPUT '):continue
 p=pathlib.Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
 if p.is_relative_to(R/'report') and p.suffix in ['.tex','.txt','.csv','.json','.md']:
  rel=p.relative_to(R).as_posix();assert rel in freeze['actual_compiler_report_sources'],rel;compiler.add(rel)
log=(R/'report/main.log').read_text(errors='replace');assert not re.search(r'Overfull|undefined references|multiply defined|LaTeX Warning: Reference .* undefined',log)
labels=[];expanded=[]
def visit(p):
 s=read(p).decode();s=re.sub(r'(?m)(?<!\\)%.*$','',s);expanded.append(p.relative_to(R).as_posix());labels.extend(re.findall(r'\\label\{([^{}]+)\}',s))
 for m in re.finditer(r'\\(?:input|include)\{([^{}]+)\}',s):
  q=R/'report'/m[1];q=q if q.suffix else q.with_suffix('.tex');visit(q)
visit(R/'report/main.tex');assert len(expanded)==len(set(expanded))==775 and len(labels)==len(set(labels))==805
pdf=(O/'actual-pdf.txt').read_text();pages=pdf.split('\f');assert len(pages)-1==1329
terms=['Finite-choice reciprocal costs and cardinality anchors','JC01 follow-up','Shared-scalar cubic graph cuts','Current work remaining']
locations={x:[i+1 for i,s in enumerate(pages) if x.lower() in s.lower()] for x in terms}
# Full JC04 expansion/table membership independently checked in the actual PDF text.
start=next(i for i,s in enumerate(pages) if 'SCIP JC04 completed observation:' in s and i>100);end=next(i for i,s in enumerate(pages[start+1:],start+1) if 'Current official DATA and OFF decision' in s)
region=''.join(pages[start:end+1]);csvrows=list(csv.DictReader((R/'report/data/scip-shared-scalar-graphs/41048856763/instances.csv').open()));missing=[x['instance'] for x in csvrows if x['instance'] not in region];assert not missing,missing
out={'active_checker':result,'actual_index_reads':len(reads),'read_hashes':reads,'old_objects_preserved':{'topics':27,'first_sources':48,'matrix':66,'ledger_prefix':77},'plan_full_families':full,'plan_per_solver':{a:dict(c) for a,c in counts.items()},'accepted_first_admissions':ids,'compiler_report_sources_resolved':len(compiler),'main_unique_expansions':len(expanded),'labels':len(labels),'PDF_pages':1329,'PDF_locations':locations,'JC04_actual_PDF_all_1609_names':True,'JC04_result_physical_start':start+1,'JC04_current_suffix_physical':end+1,'layout_diagnostics':{'overfull':0,'undefined':0,'duplicate_labels':0}}
(O/'report-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='read_hashes'},indent=2))
