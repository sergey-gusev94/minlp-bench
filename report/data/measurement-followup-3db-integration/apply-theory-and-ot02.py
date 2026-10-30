from pathlib import Path
import json,hashlib,subprocess,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'report-followup-3dbdf18';O=R/'report/data/measurement-followup-3db-integration'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
paths=set(json.loads((D/'publication-paths.json').read_text()));records=[]
def verify_inventory(P,name):
 j=json.loads((P/name).read_text());items=j['files'];rows=items if isinstance(items,list) else [({'path':k,'sha256':v} if isinstance(v,str) else dict(v,path=k)) for k,v in items.items()]
 for e in rows:
  p=P/e['path'];assert sha(p)==e['sha256'],str(p)
  if 'bytes' in e:assert p.stat().st_size==e['bytes']
def add(P,entries,tag):
 rows=[]
 for e in entries:
  p=R/e['destination'];src=P/e['source'];assert not p.exists(),str(p);assert sha(src)==e['sha256'];assert p.resolve().is_relative_to(R)
 for e in entries:
  p=R/e['destination'];p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as f:f.write((P/e['source']).read_bytes())
  paths.add(e['destination']);rows.append({'source':str(P/e['source']),'destination':e['destination'],'sha256':sha(p)})
 return rows
def support(P,skip,tag):
 rows=[]
 for f in P.rglob('*'):
  if not f.is_file() or any(f.is_relative_to(P/s) for s in skip):continue
  p=O/'proposal-support'/tag/f.relative_to(P);p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();shutil.copyfile(f,p);paths.add(str(p.relative_to(R)));rows.append({'source':str(f),'destination':str(p.relative_to(R)),'sha256':sha(p)})
 return rows
# OT05 full original article and exact scientific body.
P=B/'report-ot05-calibration-proposal-3db';verify_inventory(P,'manifest.json');a=json.loads((P/'application-manifest.json').read_text());rows=add(P,a['new_files'],'ot05');sp=support(P,['proposed'],'ot05')
records.append({'proposal':str(P),'application_manifest_sha256':sha(P/'application-manifest.json'),'copies':rows,'support':sp})
# Three directly includable complete author leaves and all evidence.
P=B/'report-im08-bt02-bt10-proposal-3db';subprocess.run(['python3','-B',str(P/'controls/verify_transport.py')],check=True,stdout=open('/tmp/three-theory-root-verification.log','w'))
a=json.loads((P/'application-manifest.json').read_text());rows=add(P,a['new_paths'],'three-theory');sp=support(P,['proposed'],'three-theory');records.append({'proposal':str(P),'application_manifest_sha256':sha(P/'application-manifest.json'),'copies':rows,'support':sp})
# Latest OT02 completed pilot is preserved as a deferral, not a code/dispatch release.
P=B/'report-ot02-dyadic-pilot-proposal-3db';subprocess.run(['python3','-B',str(P/'support/verify.py')],check=True,stdout=open('/tmp/ot02-deferral-root-verification.log','w'))
a=json.loads((P/'application-manifest.json').read_text());owner='report/chapters/scip-ot02-native-deferral.tex';assert sha(R/owner)=='be4a23dd191be52482f25a4179de4c025a08ade4326a9720001b368f41d7b6ce'
rows=[dict(e,source='apply/'+n,destination=n) for n,e in a['apply_files'].items() if n!=owner];copies=add(P,rows,'ot02')
with (R/owner).open('ab') as f:f.write((P/'wrapper-append.tex').read_bytes())
assert sha(R/owner)==a['apply_files'][owner]['sha256'];paths.add(owner)
rows=[dict(e,source=n) for n,e in a['support_publication'].items()];rows += [dict(e,sha256=sha(P/e['source'])) for e in a['self_excluded_controls_published_verbatim']];copies+=add(P,rows,'ot02-support')
sp=support(P,['apply'],'ot02');records.append({'proposal':str(P),'application_manifest_sha256':sha(P/'application-manifest.json'),'copies':copies,'support':sp,'exact_owner_append':owner})
# Insert only new preamble/chapter includes; preserve every evolving ROOT main edit.
p=R/'report/main.tex';s=p.read_text();pre='\\input{preamble/ot05-calibration}\n';assert pre not in s;anchor='\\usepackage{amsmath,amssymb}\n';assert s.count(anchor)==1;s=s.replace(anchor,anchor+pre)
incs='''\\include{chapters/ot05-calibration}
\\include{chapters/im08-bt02-bt10-im08}
\\include{chapters/im08-bt02-bt10-bt02}
\\include{chapters/im08-bt02-bt10-bt10}
''';assert s.count('\\appendix')==1 and '\\include{chapters/ot05-calibration}' not in s;s=s.replace('\\appendix',incs+'\n\\appendix');p.write_text(s);paths.add('report/main.tex')
p=O/'theory-and-ot02-application.json';dump(p,{'schema':1,'status':'AUTHOR_COMPONENTS_APPLIED_PENDING_ROOT_ACTUAL_GATE','records':records,'no_original_author_scientific_bytes_changed':True,'theory_families_when_gated':25,'remaining_families_when_gated':20,'all_new_native_source_cost_gates_remain_deferred':True});paths.add(str(p.relative_to(R)))
script=O/'apply-theory-and-ot02.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==h for p,h in protected.items());assert not paths&set(protected);dump(D/'publication-paths.json',sorted(paths));print(json.dumps({'status':'COMPONENTS_APPLIED','owned_paths':len(paths),'new_full_theory_families':4,'protected':476,'no_staging':True}))
