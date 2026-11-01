from readers_v2 import *
import re,collections,difflib
try:
 # Independent traversal from actual inputs and exact retained report preimages.
 def graph(overrides={}):
  paths=[];labels=collections.defaultdict(list)
  def walk(n,stack):
   assert n not in stack and '..' not in Path(n).parts
   p=R/n;assert p.is_relative_to(R/'report')
   for q in [p,*p.parents]:
    if q==R:break
    assert not q.is_symlink()
   text=re.sub(r'(?<!\\)%[^\n]*','',overrides.get(n,read(p)).decode());paths.append(n)
   for v in re.findall(r'\\label\{([^{}]+)\}',text):labels[v].append(n)
   for v in re.findall(r'\\(?:input|include)\{([^{}]+)\}',text):
    t=Path('report')/v;t=t if t.suffix else t.with_suffix('.tex');walk(str(t),[*stack,n])
  walk('report/main.tex',[])
  return {'paths':paths,'labels':dict(labels),'duplicates':{k:v for k,v in labels.items() if len(v)>1}}
 overrides={str(f.relative_to(O/'eleventh-report-edit-01/preimages')):read(f) for f in (O/'eleventh-report-edit-01/preimages').rglob('*') if f.is_file()}
 before=graph(overrides);after=graph();assert before==js(O/'eleventh-report-edit-01/graph-before.json');assert after==js(O/'eleventh-report-edit-01/graph-after.json')==js(O/'final-main-build-03/final-graph.json')
 assert len(after['paths'])==len(set(after['paths']))==920 and before['labels']==after['labels'] and len(after['duplicates'])==7
 main=read(R/'report/main.tex');assert sha(main.decode().split('\\begin{document}')[0].encode())=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
 replacements=dict(zip([n for n in before['paths'] if n not in after['paths']],[n for n in after['paths'] if n not in before['paths']]))
 assert len(replacements)==2
 oldbind=js(O/'final-main-build-02/source-bindings.json');newbind=js(O/'final-main-build-03/source-bindings.json');assert set(newbind)==set(after['paths'])
 for n,d in newbind.items():assert desc(read(R/n))==d,n
 changed={n for n in newbind if n in oldbind and newbind[n]!=oldbind[n]}
 assert changed=={'report/main.tex','report/features/generated/decision-impact.tex','report/features/generated/decision-impact-final.tex','report/chapters/evidence/scip-potts-elimination-b4-report-integration-41282093488.tex','report/chapters/evidence/scip-quadratic-path-cuts-b4-accepted-41281921456.tex'},changed
 assert read(O/'final-main-build-03/main-source.tex')==main
 for f in (O/'final-main-build-03').rglob('*'):
  if f.is_file():read(f)
 states=[]
 for i in range(1,4):
  d=O/f'final-main-build-03/pass-{i:02d}';s=js(d/'retained-input-state.json')
  if i==1:assert not s
  else:
   previous=O/f'final-main-build-03/pass-{i-1:02d}'
   references={str(f.relative_to(previous)):sha(read(f)) for f in previous.rglob('*') if f.is_file() and f.suffix in ['.aux','.toc','.out']};assert references==s
  for name in ['main.pdf','main.log','main.aux','main.toc','main.out']:read(d/name)
  cmd=js(O/f'commands/final-main-03-pass-{i:02d}/command.json');assert cmd['cwd']==str(R/'report') and cmd['args'][-1]=='main.tex';assert js(O/f'commands/final-main-03-pass-{i:02d}/result.json')['exit_code']==0;assert not read(O/f'commands/final-main-03-pass-{i:02d}/stderr')
  states.append({'pass':i,'reference_inputs':len(s),'pdf':desc(read(d/'main.pdf'))})
 current=read(R/'report/main.pdf');assert current==read(O/'final-main-build-03/pass-03/main.pdf');assert desc(current)=={'bytes':8007629,'sha256':'77ece969ec4205751a36fa8052d52794deaa13a65a73a81ed3fd31463ad702e2'}
 assert sha(read(O/'final-main-build-03/historical-prefix-nine-main.pdf'))=='3cc20e79f2fdf74531825a4e191b5d2f3751eb4184abc22fa894864a669017e0'
 # Exact predecessor descriptors and six original scientific source files.
 def additive(a,b):
  if isinstance(a,dict):
   assert isinstance(b,dict) and set(a)<=set(b)
   for k,v in a.items():additive(v,b[k])
  elif isinstance(a,list):assert b[:len(a)]==a
  else:assert a==b
 for n in ['report/data/source-history/revisions.json','report/data/source-history/later-legacy-releases.json']:
  additive(js(O/'eleventh-application-01/preimages'/n),js(R/n))
 source=js(R/'report/data/private-11-potts-elimination-normalization-20261101/source.json')
 for k in ['chapter','theory','discussion','implementation','results','provenance']:assert sha(read(R/source[k]))==source[k+'_sha256']
 srcold=js(R/'report/data/private-10-quadratic-path-cuts-normalization-20261101/source.json') if False else None
 # Fresh current loader and table, with exact inputs bound first.
 for f in (R/'report/tools').glob('*.py'):read(f)
 read(R/'report/data/campaign-execution/topic-map.json')
 cmd=js(O/'commands/final-80-real-loader/command.json');fresh=run('fresh-real-loader-v3',cmd['args']);assert json.loads(fresh)==js(O/'commands/final-80-real-loader/stdout')
 run('fresh-current-table-v3',['python','-B','report/tools/decision_impact_table.py','report/data/campaign-decisions/measured-decisions.json','--topic-map','report/data/campaign-execution/topic-map.json','--document','main','--out',D/'fresh-current-table-v3.tex'])
 table=read(D/'fresh-current-table-v3.tex');assert table==read(R/'report/features/generated/decision-impact.tex');assert table.replace(b'tab:decision-impact',b'tab:final-decision-impact')==read(R/'report/features/generated/decision-impact-final.tex')
 targets=re.findall(r'\\hyperref\[([^\]]+)\]',table.decode());assert len(targets)==47 and len(set(targets))==46
 for n in set(targets):assert len(after['labels'][n])==1
 old=read(O/'eleventh-report-edit-01/preimages/report/features/generated/decision-impact.tex').decode();new=table.decode()
 oldrows=[x for x in old.splitlines() if x.startswith('\\hyperref')];newrows=[x for x in new.splitlines() if x.startswith('\\hyperref')]
 assert [x for x in oldrows if '{Potts elimination} & scip' not in x]==[x for x in newrows if '{Potts elimination} & scip' not in x]
 p=R/'report/data/private-potts-elimination-accepted-41282093488-20261101';a=read(p/'current-integration-advice.tex').decode();b=read(p/'current-eleventh-advice.tex').decode()
 write('advice-diff-v3.json',{'diff':list(difflib.unified_diff(a.splitlines(True),b.splitlines(True)))})
 pub=R/'report/data/eleventh-publication-20261101'
 for k in ['INDEX.md','status.json','current-batch-status.json','current-conclusion-status.tex']:read(pub/k)
 for k in ['artifact.json','source-bindings.json','original-form-and-navigation-proof.json','remote-file-links.json','warning-comparison.json']:assert read(pub/('final-'+k))==read(O/'final-main-build-03'/k)
 # Retained old conclusion narrative and both unaffected status histories exact.
 assert read(R/'report/chapters/final.tex')==git(['show','HEAD:report/chapters/final.tex'])
 links=[]
 for f in [pub/'INDEX.md',R/'report/data/potts-publication-20261101/INDEX.md']:
  for target in re.findall(r'\]\(([^)]+)\)',read(f).decode()):
   if target.startswith(('http','file:')):continue
   q=(f.parent/target.split('#')[0]).resolve();assert q.exists(),q
   if q.is_file():read(q)
   links.append({'index':str(f),'target':target,'local_path':str(q)})
 currentlog=read(O/'final-main-build-03/pass-03/main.log').decode(errors='replace');oldlog=read(B/'delegated/finish-IQ-and-seventh/eighth/full-main-build-attempt-01/pass-03/main.log').decode(errors='replace')
 warnings={}
 for key,pattern in [('overfull',r'Overfull \\hbox[^\n]*'),('underfull',r'Underfull \\hbox[^\n]*'),('package',r'Package [^\n]*Warning:[^\n]*')]:
  x=re.findall(pattern,currentlog);y=re.findall(pattern,oldlog);assert [re.sub(r' at lines [0-9]+--[0-9]+','',v) for v in x]==[re.sub(r' at lines [0-9]+--[0-9]+','',v) for v in y],(key,len(x),len(y));warnings[key]=len(x)
 assert warnings=={'overfull':9,'underfull':258,'package':2}
 write('semantic-build-results.json',{'active_paths':920,'label_keys':len(after['labels']),'all_paths_unique':True,'identical_label_locations':True,'duplicate_label_groups_actual_whole_FAIL':after['duplicates'],'input_replacements':replacements,'changes_from_prefix9_source_bindings':sorted(changed),'current_source_bindings':len(newbind),'build_passes':states,'current_pdf':desc(current),'two_tables_exact_fresh_generation':True,'only_Potts_table_row_and_order_changed':True,'table_hyperlinks':47,'table_destinations':46,'local_index_links':links,'warning_cores_exact':warnings})
 print('PASS semantic graph, build chain, current loader and tables')
except Exception:
 import traceback;write('semantic-v3-failure.json',{'traceback':traceback.format_exc()});raise
