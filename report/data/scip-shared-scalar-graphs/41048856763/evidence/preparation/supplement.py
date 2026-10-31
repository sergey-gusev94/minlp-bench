#!/usr/bin/env python3
"""PRELIMINARY / UNACCEPTED: complete source, local-cost and protocol bindings."""
import collections,hashlib,json,math,re,tarfile
from pathlib import Path
from intake import ROOT,PILOT,INTAKE,HARNESS,REPORT,BASE,CAND,REPORT_REPO,SOLVER_REPO,ARTIFACT,binding,dump,read_json,snapshot,git
from analyze import OUT,load_module,read_rows,save_csv
W=PILOT.parents[1]
def main():
 bindings={};source=INTAKE/'source-packet';baseline=read_json(source/'baseline-source-manifest.json');assert len(baseline)==2928
 # Full archive contents must match each exact source Git tree, not merely a file list.
 archivechecks={}
 for ref in [BASE,CAND]:
  directory=INTAKE/'solver-source'/ref;tree={}
  for line in (directory/'tree.txt').read_text().splitlines():
   meta,name=line.split('\t',1);mode,typ,blob=meta.split();assert typ=='blob';tree[name]=(mode,blob)
  seen={}
  with tarfile.open(directory/'source.tar.gz','r:gz') as tf:
   for m in tf:
    if m.isdir():continue
    data=m.linkname.encode() if m.issym() else tf.extractfile(m).read()
    assert m.name in tree,m.name
    digest=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();assert digest==tree[m.name][1],m.name
    seen[m.name]=hashlib.sha256(data).hexdigest()
  assert set(seen)==set(tree)
  if ref==BASE:assert seen=={e['path']:e['sha256'] for e in baseline}
  archivechecks[ref]={'blob_count':len(tree),'all_git_blob_ids_verified':True,'all_BASE_manifest_sha256_verified':ref==BASE,'archive':binding(directory/'source.tar.gz')}
 ready=read_json(source/'ready.json');build=read_json(source/'build.json');test=read_json(source/'test-build.json')
 assert ready['base']==BASE and ready['head']==build['head']==test['head']==CAND
 assert binding(source/'scip')['sha256']==ready['build']['binary_sha256']==build['binary_sha256'];assert binding(source/'native-test')['sha256']==test['binary_sha256']
 for record in [build,test]:
  for name,h in record['source_sha256'].items():
   relative=Path(name).relative_to(SOLVER_REPO).as_posix();assert hashlib.sha256(git(SOLVER_REPO,'show',CAND+':'+relative)).hexdigest()==h
 for e in ready['reviews']:
  assert binding(source/e['receipt'])['sha256']==e['receipt_sha256'] and binding(source/e['review'])['sha256']==e['review_sha256'];r=read_json(source/e['receipt']);assert r['head']==CAND and r['content_manifest_sha256']==ready['content_manifest_sha256'] and not r['outstanding_blocking_findings']
 F=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
 for f in ['snapshot-receipt.json','release/scip/config.h','release/src/CMakeFiles/scip.dir/flags.make','release/src/CMakeFiles/scip.dir/link.txt']:
  bindings['qualified-local-build/'+f]=snapshot(F/f,INTAKE/'qualified-local-build'/f)
 assert bindings['qualified-local-build/release/scip/config.h']['snapshot']['sha256']==build['config_sha256']
 direct=[]
 for f,h in build['direct_libraries'].items():
  actual=binding(Path(f));assert actual['sha256']==h;direct.append(actual)
 # Keep exact report authorization files from published immutable Git objects.
 release=W/'next-launch-briefs/released-scip-jc04.json';bindings['bounded-release']=snapshot(release,INTAKE/'authority/released-scip-jc04.json');rel=read_json(release);assert binding(release)['sha256']==ready['authorization']['release_receipt_sha256']
 gates={'report/data/combined-next-integration/root-integration.json':'1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e','report/data/growth-cutoff-r2-integration/root-integration.json':'52615f7c0f2b4204ce9185bdd920a1d27992cbc4d9e442833e5c8f68d59df741','report/data/growth-cutoff-r2-integration/custody-followup/root-closeout.json':'6477c1119bc28ebcbad39bf061e74e681bf946df4b6e1430bdbd7e3c15da8c92',**rel['components_sha256']}
 for f,h in gates.items():
  b=git(REPORT_REPO,'show',REPORT+':'+f);assert hashlib.sha256(b).hexdigest()==h;dest=INTAKE/'authority/published-9b'/f;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b);bindings['published9b/'+f]={'commit':REPORT,'git_blob':git(REPORT_REPO,'rev-parse',REPORT+':'+f).decode().strip(),**binding(dest)}
 # Only the nine prospective fixtures; never copy the large full corpus.
 inventory={r['name']:r for r in read_json(source/'full1609-identities.json')};fixtures=[]
 for n in (INTAKE/'prospective9.txt').read_text().splitlines():
  f=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(n+'.nl');actual=binding(f);assert actual['sha256']==inventory[n+'.nl']['sha256'] and actual['bytes']==inventory[n+'.nl']['bytes'];fixtures.append(snapshot(f,INTAKE/'fixtures'/f.name))
 # Independently read saved local SCIP LP statistics; these are not server counters.
 def localmetrics(p):
  text=p.read_text();field=lambda s:re.search(r'^'+re.escape(s)+r'\s*:\s*(.*)',text,re.M)[1].strip();block=text.split('LP                 :',1)[1].splitlines()[1:8];categories={}
  for line in block:
   name,v=line.split(':',1);v=v.split();categories[name.strip()]={'calls':int(v[1]),'iterations':int(v[2])}
  assert len(categories)==7;return {'status':field('SCIP Status'),'nodes':field('Solving Nodes'),'primal':field('Primal Bound'),'dual':field('Dual Bound'),'solver_seconds':float(field('Solving Time (sec)')),'LP_calls_iterations':categories}
 obs=[]
 for r in read_json(source/'controls.json'):
  actual=localmetrics(source/r['log']);assert actual['nodes']=='1' and 'node limit' in actual['status'] and actual['solver_seconds']<180
  obs.append({'model':r['model'],'label':r['label'],'repeat':r['repeat'],'binary_sha256':r['binary_sha256'],'wall_seconds':r['wall_seconds'],'log':binding(source/r['log']),'metrics':actual})
 for model in ['waterno2_06','nuclearva']:
  group=[o for o in obs if o['model']==model];assert len(group)==6;stable=lambda o:{k:v for k,v in o['metrics'].items() if k!='solver_seconds'};assert all(stable(o)==stable(group[0]) for o in group)
 native=(source/'activation-controls.log').read_text();marker=next(l for l in native.splitlines() if l.startswith('ACTIVATION '));readbacks=[l for l in native.splitlines() if l.startswith('READBACK')];counts={k:int(v) for k,v in re.findall(r'(\w+)=(\d+)',marker)};assert counts=={'accepted':1,'applied':1,'source_triples':78,'renamed':54,'points':1,'nonviolated':49,'weak':5,'rows':1,'workleft':961878}
 caps={name:int(value) for name,value in re.findall(r'^#define (MAX\w+) (\d+)$',(source/'source/src/scip/sepa_sharedscalar.c').read_text(),re.M)}
 local={'status':'PRELIMINARY_UNACCEPTED','scope':'Saved source qualification only; no rerun and no server activation or speed attribution.','controls':obs,'ordinary_ON':localmetrics(source/'activation-ordinary.log'),'enabled_nonmatch':localmetrics(source/'nonmatch.log'),'activation_counts':counts,'native_stored_readbacks':readbacks,'source_caps':caps,'cost_policy':read_json(source/'cost-policy.json'),'work_credits_used_at_saved_activation':1000000-counts['workleft'],'work_credits_are_not_walltime_or_instructions':True,'limitations':['Only one accepted/applied local node-limited row; no general reach, final-root persistence or server activation census.','ON target node-limited dual is worse than local baseline/OFF with the same incumbent.','Local build replaces scipdefplugins object and adds sharedscalar object while reusing 434 AB5 objects; no full rebuild or transitive runtime attestation.']}
 dump(OUT/'local-qualification-counters.json',local)
 bench=load_module('jc04_supplement_bench',INTAKE/'harness'/HARNESS/'bench.py');bench.DATA=INTAKE/'reference';reference=bench.reference();records=[json.loads(l) for l in (ARTIFACT/'results.jsonl').read_text().splitlines()];raw={(r['name'],r['arm']):r for r in records};rows=read_rows(ARTIFACT/'instances.csv');csvrows={r['instance']:r for r in rows};names=sorted(csvrows);cohort=(INTAKE/'prospective9.txt').read_text().splitlines();ARMS=['base','cand']
 for r in records:r['class']=bench.classify(r,reference[r['name']])
 norm=lambda n,v:None if bench.fnum(v) is None else (-1 if reference[n].get('objsense')=='max' else 1)*bench.fnum(v);neg=lambda v:None if v is None else -v;mean=lambda xs:sum(xs)/len(xs) if xs else None
 def exact_quality(ns):
  lim=[n for n in ns if all(raw[n,a]['class']=='limit' for a in ARMS)];known=[n for n in lim if norm(n,reference[n].get('primalbound')) is not None];o={a:{n:norm(n,raw[n,a]['objective']) for n in lim} for a in ARMS};d={a:{n:norm(n,raw[n,a]['bound']) for n in lim} for a in ARMS};pref={n:norm(n,reference[n].get('primalbound')) for n in known}
  changes=lambda pairs:dict(collections.Counter('missing' if b is None and c is None else {1:'better',-1:'worse',0:'same'}[bench.compare(b,c)] for b,c in pairs))
  return {'instances':len(lim),'with_reference':len(known),'incumbents':[sum(o[a][n] is not None for n in lim) for a in ARMS],'final_gap':[mean([bench.gap(o[a][n],d[a][n]) for n in lim]) for a in ARMS],'primal_gap':[mean([bench.gap(o[a][n],pref[n]) for n in known]) for a in ARMS],'dual_gap':[mean([bench.gap(d[a][n],pref[n]) for n in known]) for a in ARMS],'incumbent_change':changes([(o['base'][n],o['cand'][n]) for n in lim]),'bound_change':changes([(neg(d['base'][n]),neg(d['cand'][n])) for n in lim])}
 paired={scope:exact_quality(ns) for scope,ns in [('full1609',names),('prospective9',cohort),('target_waterno2_06',['waterno2_06'])]}
 original=read_json(ARTIFACT/'summary.json')['limits']
 # Empty histogram categories are zero in the harness.
 for k in ['incumbent_change','bound_change']:
  for c in ['better','worse','same','missing']:paired['full1609'][k].setdefault(c,0)
 assert paired['full1609']==original
 dump(OUT/'paired-limit-metrics-exact-harness.json',{'status':'PRELIMINARY_UNACCEPTED','scopes':paired,'contract':'Both arms class=limit; both primal and dual reference gaps compare to the reference feasible (primal) value, exactly as measured harness. Lower gaps are descriptively closer.','distinction':'quality-counts.json own_arm_final_limits uses different arm-specific denominators and explicitly labeled finite-reference-dual gap, so those supplemental fields do not reproduce paired harness metrics.'})
 gaps=[];missingtransitions=[]
 for n in names:
  r={'instance':n}
  for a in ARMS:
   q=raw[n,a];r[a+'_class']=q['class'];r[a+'_raw_gap']=bench.gap(bench.fnum(q.get('objective')),bench.fnum(q.get('bound'))) if q['class']=='limit' else None;r[a+'_csv_gap']=csvrows[n][a+'_gap']
  if any(raw[n,a]['class']=='limit' for a in ARMS):gaps.append(r)
  flags={k:bench.fnum(raw[n,'base'].get(k)) is not None and bench.fnum(raw[n,'cand'].get(k)) is None for k in ['objective','bound','nodes','solver_time']}
  if any(flags.values()):missingtransitions.append({'instance':n,**flags})
 save_csv(OUT/'limit-gap-raw-csv-precision.csv',gaps);dump(OUT/'new-missing-numeric-fields.json',missingtransitions)
 adverse=read_json(OUT/'all-adverse-union.json');union={r['instance'] for r in adverse};assert set(r['instance'] for r in missingtransitions)<=union
 dump(OUT/'source-qualification-binding.json',{'status':'PRELIMINARY_UNACCEPTED','source':CAND,'baseline':BASE,'source_archives':archivechecks,'complete_source_available_without_mutating_solver_repository':True,'prior_qualified_packet_all212_files_snapshotted':True,'review_identity_bindings':ready['reviews'],'ROOT_preflight_receipt':binding(source/'root-independent-preflight/receipt.json'),'original_report_gate_preserved':bindings['published9b/report/data/combined-next-integration/root-integration.json'],'fixtures':fixtures,'extra_context_snapshots':bindings,'direct_library_hashes_checked_not_copied':direct,'no_solver_execution_or_build':True,'limits':'Source/build/local evidence bindings are authentic saved qualification inputs, not an official DATA review or server executable/runtime closure attestation.'})
 print(json.dumps({'source_archives':{k:v['blob_count'] for k,v in archivechecks.items()},'fixtures':len(fixtures),'local_controls':len(obs),'activation_counts':counts,'exact_paired_limit_metrics_equal_original':True,'new_missing_numeric_fields':missingtransitions,'extra_snapshots':len(bindings)},indent=2))
if __name__=='__main__':main()
