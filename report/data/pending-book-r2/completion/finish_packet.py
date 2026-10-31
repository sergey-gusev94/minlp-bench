"""Finalize only the review envelope; never edits the sealed core or report."""
from pathlib import Path
import json,hashlib,datetime,subprocess,sys
P=Path(__file__).resolve().parent.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
sha=lambda b:hashlib.sha256(b).hexdigest()
seal=json.load(open(P/'seal.json')); mh=seal['candidate_manifest_sha256']
assert sha((P/'candidate-manifest.json').read_bytes())==mh
m=json.load(open(P/'candidate-manifest.json'))
for s,v in m['files'].items():assert sha((P/s).read_bytes())==v['sha256'],s
reviews=[]
for key in ['a','b']:
 d=P/'reviews'/key;receipt=json.load(open(d/'receipt.json'));text=(d/'review.md').read_text()
 # Schema may vary by independent reviewer; never rewrite their actual receipt.
 assert mh in json.dumps(receipt),key+' receipt must bind exact final core'
 assert 'PASS' in json.dumps(receipt),key+' must explicitly pass'
 assert seal['standalone_pdf_sha256'] in json.dumps(receipt),key+' PDF binding'
 reviews.append({'directory':f'reviews/{key}','receipt_sha256':sha((d/'receipt.json').read_bytes()),'report_sha256':sha((d/'review.md').read_bytes()),'receipt':receipt})
extras=['candidate-manifest.json','seal.json','completion/finish_packet.py','main-preimage.tex','main-proposed.tex','finalize_core.py']
extras += [str(p.relative_to(P)) for p in (P/'reviews').rglob('*') if p.is_file() and '__pycache__' not in p.parts]
extras=sorted(set(extras))
publication=[]
for s in extras:
 # Review files and core seal form a separate publication supplement. main preimages and finalizer are review evidence as well.
 b=(P/s).read_bytes();publication.append({'source':s,'destination':'report/data/pending-book-r2/'+s,'sha256':sha(b),'bytes':len(b),'role':'Supplementary exact proposal-seal/review/application evidence; never accepted DATA or history authority'})
ready={'schema':1,'status':'SEALED_READY_FOR_ROOT_PENDING_R2_REPORT_APPLICATION','core_manifest_sha256':mh,'seal_sha256':sha((P/'seal.json').read_bytes()),'standalone_PDF':{'path':'standalone.pdf','sha256':seal['standalone_pdf_sha256'],'pages':45},'source':'c16c3f4377dcb0c88a1e0a2d314ade7066c65437','baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','run':41010901828,'option':'DISCOPT_BOOK_CUTS=1','calculated_numerical_default':'OFF','accepted_R2_performance_judgment':None,'official_R2_DATA_reviews':[],'proposal_reviews':reviews,'apply_manifest':{'path':'root-apply-manifest.json','sha256':sha((P/'root-apply-manifest.json').read_bytes())},'apply_preflight_at_core_seal':'PASS; main preimage exact, new destinations absent. Fail closed if shared ROOT work has moved main.','publication_supplement':publication,'supplement_interpretation':'These listed exact core-seal/review/preimage/finalizer files complete the audit publication beside the explicit root-apply operations. Preimage files are review evidence, not replacements to execute; root main replacement remains the one operation in root-apply-manifest. No standalone/native relocation guarantee.','root_remaining':['Apply disjoint pending chapter with exact preimages; preserve all prior book six layers, R1 authority, ledger/registry/accepted metadata','Run actual report checks, full build, text/visual readback and complete actual integration reviews; publish exact commit/PDF/component binding','Only afterward assign two fresh official whole-DATA/report reviews; no R2 acceptance or source-history successor exists yet'],'no_solver_build_native_probe_or_remote_mutation':True,'shared_report_written_by_this_assignment':False,'no_merge_default_baseline_tag_change':True,'no_source_history_successor':True,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'completion_command':['python3','completion/finish_packet.py'],'python_version':sys.version}
(P/'ready-for-root.json').write_text(json.dumps(ready,indent=2)+'\n')
envelopefiles=extras+['ready-for-root.json','root-apply-manifest.json']
envelope={'schema':1,'core_manifest_sha256':mh,'files':{s:{'sha256':sha((P/s).read_bytes()),'bytes':(P/s).stat().st_size} for s in sorted(set(envelopefiles))},'scope':'Exact complete proposal+two whole-proposal reviews. No official DATA vote, ROOT application/publication or acceptance.'}
(P/'completion/envelope.json').write_text(json.dumps(envelope,indent=2)+'\n')
(P/'completion/envelope.sha256').write_text(sha((P/'completion/envelope.json').read_bytes())+'  envelope.json\n')
print(json.dumps({'status':ready['status'],'core_manifest_sha256':mh,'PDF_sha256':seal['standalone_pdf_sha256'],'review_directories':[x['directory'] for x in reviews],'envelope_sha256':sha((P/'completion/envelope.json').read_bytes())},indent=2))
