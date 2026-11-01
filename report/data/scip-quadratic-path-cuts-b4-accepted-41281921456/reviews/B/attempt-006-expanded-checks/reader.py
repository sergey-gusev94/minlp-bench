import pathlib,json,csv,io,re,hashlib,os,subprocess,datetime,xml.etree.ElementTree as ET
O=pathlib.Path(__file__).parent;P=O.parent.parent/'DATA-intake-quadratic-path-cuts';F=P/'attempt-008-custody';own=O.parent/'attempt-002-numerics'
load=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
def write(n,a):
 with (O/n).open('x') as f:json.dump(a,f,indent=2);f.write('\n')
pairs=[json.loads(s) for s in (own/'independent-pairs.jsonl').read_text().splitlines()];views=load(own/'views.json');quality=load(own/'quality.json');pop={'full':pairs,'cohort':[r for r in pairs if r['cohort']],'complement':[r for r in pairs if not r['cohort']]};checks=[]
rows=list(csv.DictReader(io.StringIO((own/'independent-original.csv').read_text())));byname={r['instance']:r for r in rows}
for label,xs in pop.items():
 rawrows=list(csv.DictReader(io.StringIO((P/f'attempt-014-completeness/{label}-raw-endpoints.csv').read_text())))
 expected=[]
 for v in xs:
  r={'instance':v['name'],'cohort':v['cohort'],'objective_sense':v['sense'],'reference_primal':v['reference']['primalbound'],'reference_dual':v['reference']['dualbound']}
  for k in ['incumbent_change','bound_change','incumbent_availability','bound_availability']:r[k]=v[k]
  for a,A in [('base','BASE'),('cand','CAND')]:
   for k in ['status','rc','killed','cpu','wall','solver_time','objective','bound','nodes']:r[a+'_'+k]=v[A].get(k)
   r[a+'_class']=v[A+'_class'];r[a+'_charged_seconds']=v['charged_'+A]
   for k in ['final_gap','primal_reference_gap','dual_reference_primal_gap','supplemental_dual_reference_dual_gap']:r[a+'_'+k]=v[a+'_'+k]
  expected.append({k:'' if val is None else str(val) for k,val in r.items()})
 assert rawrows==expected
 csvsubset=list(csv.DictReader(io.StringIO((P/f'attempt-014-completeness/{label}-originalCSV-endpoints.csv').read_text())));assert csvsubset==[byname[v['name']] for v in xs]
 md=(P/f'attempt-014-completeness/{label}-complete-endpoints.md').read_text().splitlines()[2:];assert len(md)==len(xs)
 for v,line in zip(xs,md):
  cells=line.split('|')[1:-1];t=[]
  for a,A in [('base','BASE'),('cand','CAND')]:
   rr=v[A];t.append('; '.join(str(x) for x in [v[A+'_class'],rr['status'],rr['rc'],rr['killed'],rr['wall'],rr.get('solver_time'),rr['objective'],rr['bound'],rr['nodes'],v[a+'_final_gap']]))
  assert cells==[v['name'],str(v['cohort']),v['sense'],v['reference']['primalbound']+' / '+v['reference']['dualbound'],*t,v['incumbent_change']+'; '+v['bound_change']]
 checks.append({'population':label,'complete_raw_CSV_rows':len(xs),'complete_originalCSV_rows':len(xs),'complete_readable_endpoint_rows':len(xs)})
 # Original CSV displayed final gaps retain their six-place rounding and denominator.
 gm=load(P/'attempt-014-completeness/originalCSV-gap-means.json')[label]
 for a in ['base','cand']:
  vals=[float(byname[v['name']][a+'_gap']) for v in xs if byname[v['name']][a+'_gap']!=''];assert gm[a]=={'displayed_gap_nonblank_n':len(vals),'displayed_gap_mean':sum(vals)/len(vals),'blank_n':len(xs)-len(vals)}
lex=[json.loads(s) for s in (P/'attempt-010-supplement/raw-float-lexemes.jsonl').read_text().splitlines()];raw=(P/'attempt-006-safe-extraction/benchmark/results.jsonl').read_text().splitlines();assert len(lex)==len(raw)==3218
for i,(x,s) in enumerate(zip(lex,raw),1):assert x=={'line':i,'object_with_float_lexemes':json.loads(s,parse_float=lambda t:{'raw_float_token':t})}
# Complete readable direction indexes, including every adverse name for every context.
directions=(P/'attempt-010-supplement/quality-directions.md').read_text()
for context,q in quality.items():
 section=directions.split('## '+context+'\n',1)[1].split('\n## ',1)[0]
 for endpoint in ['incumbent','bound']:
  assert ', '.join(q[endpoint+'_adverse_names']) in section
  assert json.dumps(q[endpoint+'_change']) in section
 assert ', '.join(q['adverse_union']) in section and ', '.join(q['adverse_overlap']) in section
# Reused exact ROOT source bindings; nested source and ordinary output inventories.
rel=load(F/'authority/ROOT-two-more-SCIP-release.json');record=next(r for r in rel['records'] if r['feature']=='quadratic-path-cuts');bindings=[]
for r in record['SOURCE_reviews_reused']:
 for k,hk in [('review','review_sha256'),('receipt','receipt_sha256'),('full_review_json','review_json_sha256')]:
  assert sha(pathlib.Path(r[k]).read_bytes())==r[hk];bindings.append({'path':r[k],'sha256':r[hk]})
om=record['ordinary_manifest'];assert sha(pathlib.Path(om['path']).read_bytes())==om['sha256'];ordinary=[]
for line in pathlib.Path(om['path']).read_text().splitlines():
 h,n=line.split(maxsplit=1);n=n.lstrip('*');q=pathlib.Path(om['path']).parent/n;assert sha(q.read_bytes())==h;ordinary.append({'path':str(q),'sha256':h})
manifest=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/parallel-topics-20261031/quadratic-path-cuts/local/manifest.json');sm=load(manifest);smchecks=[]
for n,a in sm['files'].items():
 q=pathlib.Path(n) if pathlib.Path(n).is_absolute() else manifest.parent/n
 h=a['sha256'] if isinstance(a,dict) else a
 assert sha(q.read_bytes())==h;smchecks.append({'path':str(q),'sha256':h})
# All Git calls have inherited GIT_* overrides stripped and optional locks disabled.
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def show(repo,spec):
 r=subprocess.run(['git','-C',str(repo),'show',spec],capture_output=True,env=env);assert r.returncode==0,r.stderr;return r.stdout
H=pathlib.Path('/home/sgusev/repo/minlp-bench');N=pathlib.Path('/home/sgusev/worktrees/minlp-scip-domain-zero-regression');gitchecks=[]
for f in (P/'attempt-007-inputs/pinned').rglob('*'):
 if f.is_file():
  name=str(f.relative_to(P/'attempt-007-inputs/pinned'));b=show(H,'255831890a6a446257916e8f9e2df039976a9456:'+name);assert f.read_bytes()==b;gitchecks.append({'repo':str(H),'path':name,'sha256':sha(b)})
for g in load(F/'git-objects.json'):
 spec=g['command'][-1];b=show(N,spec);assert sha(b)==g['sha256'];assert b==(F/'source-blobs'/spec.split(':',1)[1]).read_bytes();gitchecks.append({'repo':str(N),'spec':spec,'sha256':sha(b)})
pin=show(H,'255831890a6a446257916e8f9e2df039976a9456:data/minlplib.sha256');refhash=sha((F/'self-archive-members/inputs/instancedata.csv').read_bytes());assert refhash in pin.decode();assert pin==(F/'self-archive-members/inputs/harness/data/minlplib.sha256').read_bytes()
# All numerical table rows in current report TeX must agree to displayed precision.
tex=(P/'attempt-013-report-build/report-ready.tex').read_text();tokens=[]
for label in pop:
 for mode,metric,keys,hasn in [('raw','all_charged',['BASE_mean','CAND_mean','BASE_SGM','CAND_SGM','SGM_ratio'],False),('CSV','all_charged',['BASE_SGM','CAND_SGM','SGM_ratio'],False),('raw','common_finished_time',['BASE_mean','CAND_mean','BASE_SGM','CAND_SGM','SGM_ratio'],True)]:
  v=views[label+'/'+mode][metric];ss=[label]+([str(v['n'])] if hasn else [])+[f'{v[k]:.6f}' for k in keys];line=' & '.join(ss)+r'\\';assert line in tex;tokens.append(line)
for context,q in quality.items():
 ss=[context,str(q['n'])]+['/'.join(str(q[ep+'_change'][k]) for k in ['better','worse','same','missing']) for ep in ['incumbent','bound']];assert ' & '.join(ss)+r'\\' in tex;tokens.append(' & '.join(ss))
for label in pop:
 for short,key in [('final','final_gap'),('primal/ref-primal','primal_reference_gap'),('dual/ref-primal','dual_reference_primal_gap'),('dual/ref-dual (supp.)','supplemental_dual_reference_dual_gap')]:
  q=quality[label+'/paired-limit'][key];line=' & '.join([label,short,str(q['base']['n']),f"{q['base']['mean']:.6f}",f"{q['cand']['mean']:.6f}"])+r'\\';assert line in tex;tokens.append(line)
for v in sorted(pairs,key=lambda v:v['wall_delta'],reverse=True)[:5]:
 line=' & '.join([v['name'].replace('_',r'\_'),f"{v['BASE']['wall']:.6f}",f"{v['CAND']['wall']:.6f}",f"{v['wall_delta']:.6f}"])+r'\\';assert line in tex;tokens.append(line)
links=[]
for dest in re.findall(r'\\href\{([^}]+)\}',tex):
 q=(P/'attempt-013-report-build'/dest).resolve();assert q.is_file();links.append({'href':dest,'resolved_path':str(q),'sha256':sha(q.read_bytes())})
pdfdir=O.parent/'attempt-004-pdf';xml=ET.fromstring((pdfdir/'command-4.stdout').read_text());assert len(xml.findall('page'))==10
# Bounds supplement visual review; XML uses its own scaled coordinate units.
geometry=[]
for pg in xml.findall('page'):
 w,h=int(pg.attrib['width']),int(pg.attrib['height']);outside=[]
 for t in pg.findall('text'):
  if int(t.attrib['left'])<0 or int(t.attrib['top'])<0 or int(t.attrib['left'])+int(t.attrib['width'])>w+1 or int(t.attrib['top'])+int(t.attrib['height'])>h+1:outside.append(''.join(t.itertext()))
 assert not outside;geometry.append({'page':int(pg.attrib['number']),'width':w,'height':h,'text_boxes':len(pg.findall('text')),'outside_page':outside})
assert 'Overfull' not in (P/'attempt-013-report-build/chapter.log').read_text()
write('expanded-endpoint-checks.json',checks);write('authority-bindings.json',bindings);write('ordinary-manifest-check.json',ordinary);write('source-manifest-check.json',smchecks);write('git-object-checks.json',gitchecks);write('current-report-numeric-rows.json',tokens);write('current-report-links.json',links);write('page-geometry.json',geometry)
write('receipt.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'expanded_populations_all_exact':True,'all_3218_float_lexemes_exact':True,'direction_indexes_all_exact':True,'ordinary_checksum_entries':len(ordinary),'source_manifest_entries':len(smchecks),'reference_pin_exact':True,'source_binding_count':len(bindings),'current_numeric_table_rows':len(tokens),'current_links':len(links),'page_count':len(geometry),'saved_programs_imported_or_executed':False})
print('PASS expanded endpoints, float lexemes, source and ordinary authority, exact Git bindings, numeric rows and PDF page geometry')
