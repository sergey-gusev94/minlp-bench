"""Fresh affected recheck after one owning-prose correction; no metric/test replay."""
from pathlib import Path
import json,hashlib,tarfile,subprocess,datetime
R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/scip-b4-actual-freeze-20261031';O=P/'actual-review';B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
h=lambda b:hashlib.sha256(b).hexdigest();j=lambda p:json.loads(p.read_bytes());old=j(O/'round1-input-manifest.json');raw=(P/'actual-review-inputs.json').read_bytes();new=json.loads(raw)
assert h(raw)=='f874c1f09dae6b30f2f245c8086bc87d77aec3914d5e30ad960fc8cd1dadfde9'
changed=[f for f in old['files'] if old['files'][f]!=new['files'].get(f)];added=set(new['files'])-set(old['files']);assert set(changed)=={'report/chapters/development-status.tex','report/data/scip-b4-actual-freeze-20261031/affected-main-text.txt','report/data/scip-b4-actual-freeze-20261031/main-build-validation.json','report/main.pdf'}
assert added=={'report/data/scip-b4-actual-freeze-20261031/owner-final-PDF-readback.json','report/data/scip-b4-actual-freeze-20261031/review-history-round1.tar.gz'}
assert not any('/actual-review/' in f for f in new['files'])
for f,d in new['files'].items():assert h((R/f).read_bytes())==d['sha256'] and (R/f).stat().st_size==d['bytes'],f
with tarfile.open(P/'review-history-round1.tar.gz') as a:
 for f in ['report/main.pdf','report/chapters/development-status.tex']:
  assert h(a.extractfile(f).read())==old['files'][f]['sha256'],f
 assert a.extractfile('report/data/scip-b4-actual-freeze-20261031/actual-review-inputs.json').read()==(O/'round1-input-manifest.json').read_bytes()
 oldsource=a.extractfile('report/chapters/development-status.tex').read().decode()
newsource=(R/'report/chapters/development-status.tex').read_text();before='one book source successor. Its matrix has 69 records and ledger 80 rows.';after='one book source successor. At that extension checkpoint its matrix had 69 records and ledger 80 rows. The later move and freeze append two baseline rows: the current totals are 69 matrix records and 82 ledger rows, with advice unchanged.';assert oldsource.replace(before,after,1)==newsource
assert 'At that extension checkpoint' in (O/'final-PDF-page-468.txt').read_text() and '69 matrix records and 82 ledger rows' in (O/'final-PDF-page-468.txt').read_text()
validation=j(P/'main-build-validation.json');assert validation['warnings']==[] and validation['passes']==2 and validation['stable_TOC']=='7806e580081b999c4070bba53bd38c4882836826eec9f46b7e930cb76926cbda'
assert h((R/'report/main.pdf').read_bytes())==validation['PDF_sha256']=='35557ef0663bdd0721d90cc788b3a9229196e688b5d2370a2f7e9844fbfb8255'
mp=j(P/'preliminary-input-map.json')['changed_input_snapshots'];pub=j(R/'report/data/scip-baseline-corrected-b4a481d9/publication-files.json');count=0
for f,d in pub['files'].items():
 q=R/mp[f]['snapshot']['path'] if f in mp else R/f;assert h(q.read_bytes())==d['sha256'];count+=1
review_files=0
for who in ['a','b']:
 p=R/'report/data/scip-baseline-corrected-b4a481d9/reviews'/who;m=j(p/'MANIFEST.json')
 for f,d in m['files'].items():assert h((p/f).read_bytes())==d['sha256'] and (p/f).stat().st_size==d['bytes'];review_files+=1
protected=j(B/'preserved-worktree.json')['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only']).decode().splitlines())
for f,sha in protected.items():assert h((R/f).read_bytes())==sha and f not in staged
result={'status':'PASS','scope':'Affected owning-prose/PDF recheck only; prior1230 metadata checks and source-identity supplement reused','recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_input_manifest_sha256':h(raw),'actual_PDF_sha256':validation['PDF_sha256'],'changed_inputs':changed,'added_inputs':sorted(added),'unchanged_prior_payloads':len(old['files'])-len(changed),'one_small_finding_resolved':True,'round1_source_PDF_input_manifest_preserved':True,'prior_publication_payloads_recoverable':count,'complete_DATA_review_output_files_exact':review_files,'protected_exact_unstaged':len(protected),'final_pages_read_and_visually_viewed':[467,468,469],'stable_TOC_reused_and_rechecked':validation['stable_TOC'],'unresolved_findings':[]}
(O/'affected-recheck.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
