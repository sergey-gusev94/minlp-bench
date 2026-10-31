"""Read-only static input/hash/count collection. No captured program is imported."""
from pathlib import Path
from collections import Counter
import hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'diagnostics/jc04-post-fixed-native-checkpoint';D=Path(__file__).parent
seen=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def retain(p,rel,scope):
 q=D/'inputs'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);seen.append({'source':str(p),'copy':str(q.relative_to(D)),'bytes':p.stat().st_size,'sha256':sha(p),'read_scope':scope})
assert sha(P/'seal.json')=='f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1'
seal=json.loads((P/'seal.json').read_text());manifest=json.loads((P/'content-manifest.json').read_text());assert sha(P/'content-manifest.json')==seal['manifest_sha256']
assert len(manifest)==20049
for r in manifest:
 p=P/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],r['path']
for r in seal['review_members']:
 p=P/r['path'];assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],r['path']
assert sha(P/'closure-after.json')==seal['closure_after_sha256']
for role in ['a','b']:
 rec=json.loads((P/'reviews'/role/'receipt.json').read_text());assert rec['status']=='PASS' and rec['whole_final'] and rec['manifest_sha256']==seal['manifest_sha256'] and not rec['blocking_findings'];assert sha(P/'reviews'/role/'review.md')==rec.get('review_sha256',sha(P/'reviews'/role/'review.md'))
files={'seal.json':'complete control','content-manifest.json':'complete membership/hash read only, no per-file scientific review','closure-after.json':'complete control','report.md':'complete narrative','report.tex':'complete narrative','assessment.json':'complete metadata','offline-policies.json':'complete metadata','fixed-controls.json':'complete metadata','results.json':'all case metadata/counts, selected fixed21 export; no producer replay','source-map.json':'graph/mean/unit maps and relevant source roles; full byte retention','decision.json':'complete disposition','controls.json':'metadata','ordinary-controls.json':'metadata','checkpoint-repeat.json':'metadata','invocations.json':'metadata','checks.json':'reported check counts only; no scientific rerun','observer.c':'complete bytes retained and final reviewers scoped observer assessment; no new observer source audit','source8cb/src/scip/sepa_sharedscalar.c':'whole production separator','source8cb/src/scip/scip_cut.c':'efficacy owning API excerpts; complete bytes retained','source8cb/src/scip/lp.c':'efficacy formula and live row/LP ownership excerpts; complete retained bytes','source8cb/src/scip/intervalarith.h':'existing directed interval and rounding API declarations; complete retained bytes','source8cb/src/scip/intervalarith.c':'arithmetic/rounding ownership excerpts; complete retained bytes','source8cb/src/scip/set.c':'efficacy default/threshold parameter excerpts; complete retained bytes','source8cb/src/scip/sepa_sharedscalar.h':'whole interface','authority/published/report/chapters/evidence/scip-jc04-implementation.tex':'complete published source contract','authority/published/report/chapters/evidence/shared-scalar-graphs.tex':'accepted cubic theorem and finite-direction/numerical contract excerpts; complete bytes retained','authority/published/report/topics/discussion/shared-scalar-graphs.tex':'complete accepted adverse joint disposition','prior/report.tex':'relevant source/query/strength/cost/improvement/disposition sections; complete bytes retained','prior/decision.json':'complete predecessor disposition'}
for role in ['a','b']:
 files['reviews/'+role+'/review.md']='complete final whole-review narrative';files['reviews/'+role+'/receipt.json']='complete final receipt'
for f,scope in files.items():retain(P/f,Path('packet')/f,scope)
repo='/home/sgusev/repo/scip-dev';head='8cb2898625bb82136e9276f7037ace461912f7fb';gitrefs=[]
for f in ['src/scip/sepa_sharedscalar.c','src/scip/sepa_sharedscalar.h','src/scip/scip_cut.c','src/scip/lp.c','src/scip/intervalarith.h','src/scip/intervalarith.c','src/scip/set.c']:
 raw=subprocess.check_output(['git','--no-optional-locks','-C',repo,'show',head+':'+f]);p=P/'source8cb'/f;assert raw==p.read_bytes();gitrefs.append({'repository':repo,'commit':head,'path':f,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
rows=json.loads((P/'results.json').read_text());assert len(rows)==780;counts={m:dict(Counter(r['status'] for r in rows if r['method']==m)) for m in ['old','fixed','midpoint','mean','finite']};same={m:sum(r['method']==m and r['status']=='SIGNIFICANT' and r['same_triple_fixed_satisfied'] for r in rows) for m in counts};assert same=={'old':13,'fixed':0,'midpoint':13,'mean':13,'finite':13}
fixed=json.loads((P/'fixed-controls.json').read_text());assert len(fixed)==78 and sum(not r['both_satisfied'] for r in fixed)==41
pol=json.loads((P/'offline-policies.json').read_text());assert pol['midpoint']['winner']==pol['finite']['winner']==[21,'B','fixed']
c=(P/'source8cb/src/scip/sepa_sharedscalar.c').read_text();assert 'if( data->added )' in c and 'data->added = TRUE;' in c and '#define MAXROWS 64' in c and '#define MAXWORK 1000000' in c and 'First native-efficacious new row wins' in c
findings={'sealed_payload_hashes_verified':len(manifest),'sealed_review_members_verified':len(seal['review_members']),'no_scientific_or_native_execution':True,'case_metadata':{'cases':780,'status_counts':counts,'same_triple_significant':same,'remaining_fixed_gaps':41,'both_guarded_policy_winners':[21,'B','fixed']},'source_selection':'first native-efficacious new row; one accepted-row latch per transformed problem','materialization_cap':64,'shared_work_cap':1000000,'native_qualifications_or_speed_results_added':False}
dump(D/'input-manifest.json',{'inputs':seen,'immutable_git_authentication':gitrefs,'whole_source_or_DATA_vote':False,'read_scope':'Full current narrative/reviews and whole separator. Relevant API/source/model metadata as recorded; complete hashes are custody checks, not a fresh proof audit of each payload file. No mutable checkout status used.'});dump(D/'static-findings.json',findings);print(json.dumps({'payload_hashes':len(manifest),'selected_inputs':len(seen),'case_counts':same,'fixed_gaps':41,'policy_winner':[21,'B','fixed'],'native_runs':0},indent=2))
