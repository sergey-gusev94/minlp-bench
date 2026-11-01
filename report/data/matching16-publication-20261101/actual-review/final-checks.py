from readlib import *
from pypdf import PdfReader
import re,collections
# Finish explicit reuse of the bounded administrative packet, without running it.
p=B/'ROOT-four-admissions-and-two-reports-intake-20261101/four-admissions-admin-review'
admin=js(p/'MANIFEST.json');total=0
for rel,e in admin['files'].items():
 q=p/rel;b=read(q);assert sha(b)==e['sha256'] and len(b)==e['bytes'];total+=len(b)
for f in ['review.md','receipt.json','SEAL.json','EXECUTIONS.json','ATTEMPTS.json']:read(p/f)
save('admin-reuse-verification.json',{'manifest_sha256':sha(read(p/'MANIFEST.json')),'entries':len(admin['files']),'bytes':total,'actual_execution_count':0,'historical_entries':6,'completed_historical_loads':5,'missing_exact_fresh_graphs':[12,13],'strict_retention_PASS':False})
# Parent process incidents stay historical; the seven-byte outside artifact is left intact.
incidents={}
for f in ['13-application-incidents.json','PR33-link-timing-disclosure.json','administrative-incidents-02.json','administrative-incidents-03.json','administrative-incidents-04.json','administrative-incidents-05.json','accidental-placeholder-pre-removal-inventory.json','accidental-placeholder-remediation.json','accidental-placeholder-02-before.json','accidental-placeholder-02-remediation.json','energy14-reviewer-outside-file-inventory.json','continuation-reader-disclosures-01.json','later-reader-incidents-01.json']:
 p=O/f;b=read(p);incidents[f]={'path':str(p),'bytes':len(b),'sha256':sha(b),'contents':json.loads(b)}
for f in ['accidental-placeholder-recovery.bin','accidental-placeholder-02-recovery.bin','energy14-reviewer-outside-file-recovery.bin']:read(O/f)
outside=js(O/'energy14-reviewer-outside-file-inventory.json');b=read(Path(outside['path']));assert len(b)==7 and sha(b)==outside['sha256']
pr=js(O/'commands/diagonal15-readback/stdout');assert pr['state']=='MERGED' and pr['mergeCommit']['oid']=='f55f89498ced00543a18a14d003f2bc0f87df3c6'
for n in ['diagonal15-create','diagonal15-readback']:
 for f in ['command.json','result.json','stdout','stderr']:
  p=O/'commands'/n/f
  if p.is_file():read(p)
incidents['PR36_launch']={'supplied_session_disclosure':'Create launch yielded. Next tool call linked actual PR36 before completion retrieval. Successful URL verified. Original guard throw retained by parent. No link timing waiver or reconstructed tool transcript.','offline_readback':pr}
save('inherited-incidents-and-limits.json',incidents)
# Validate actual PDF outline, TOC/labels/actions and actual preamble inputs together.
pdf=O/'matching16-report-preview-01/pass-02/wrapper.pdf';r=PdfReader(pdf);aux=read(O/'matching16-report-preview-01/pass-02/wrapper.aux').decode()
assert re.search(r'newlabel\{sec:mc41284523701-original\}.*\{1\}.*\{section\.0\.1\}',aux)
assert re.search(r'newlabel\{sec:mc41284523701-advice\}.*\{10\}.*\{section\*\.2\}',aux)
assert [r.get_destination_page_number(d)+1 for d in r.outline]==[1,10]
assert [r.get_destination_page_number(r.named_destinations['page.'+str(i)])+1 for i in range(1,12)]==list(range(1,12))
nav=[]
for i in [9,10]:
 for obj in r.pages[i].get('/Annots',[]):
  a=obj.get_object()['/A'];kind=str(a['/S']);target=str(a.get('/D',a.get('/F',a.get('/URI'))))
  if kind=='/GoTo':assert target in r.named_destinations
  elif kind=='/Launch':assert (R/'report'/target).is_file()
  elif kind=='/URI':assert (R/'report'/target.split('/blob/main/report/')[1]).is_file()
  else:raise ValueError(kind)
  nav.append({'page':i+1,'kind':kind,'target':target})
save('final-navigation.json',{'outline_pages':[1,10],'all11_page_destinations_ordered':True,'actual_labels':{'original':[1,'section.0.1'],'advice':[10,'section*.2']},'actions':nav,'launch_scope':'Relative original-PDF path resolves from report-root publication; private wrapper file remains in private output. No viewer prompt/hosted availability certification.'})
# Combine tracked and untracked change ownership without mutating index or files.
owned=set(js(D/'owned-freeze.json'));protected=set(js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files'])
q=run('owned-diff',['git','-C',R,'diff','--name-only','-z']);changed=set(x.decode() for x in q.stdout.split(b'\0') if x);assert q.returncode==0
q=run('owned-untracked',['git','-C',R,'ls-files','--others','--exclude-standard','-z']);untracked=set(x.decode() for x in q.stdout.split(b'\0') if x);assert q.returncode==0
assert (changed|untracked)<=owned|protected,sorted((changed|untracked)-owned-protected)
q=run('owned-whitespace',['git','-C',R,'diff','--check','--',*sorted(owned)]);assert q.returncode==0
save('ownership-checks.json',{'owned_paths':len(owned),'changed_paths':sorted(changed),'untracked_paths':sorted(untracked),'protected_paths':476,'unowned_changed_or_untracked':[],'scope':'Existing protected working originals are exact and unstaged; no global-clean claim for R.'})
# Personal observations, bound to the exact rasters actually viewed.
observations={}
for n in ['advice-10.png','advice-11.png',*[f'scoped-page-{i:02}.png' for i in [1,14,15,26,27,28,29,30,31,32]]]:
 b=read(D/n);observations[n]={'sha256':sha(b),'bytes':len(b),'personally_viewed':True}
save('visual-inspection.json',{'actual_preview_sha256':sha(read(pdf)),'actual_new_advice_pages_personally_viewed':[10,11],'scoped_pages_personally_viewed':[1,14,15,26,27,28,29,30,31,32],'rasters':observations,'observations':{'actual10':'Complete false numerical ON/OFF/no-override statement, exact profile, all harms and new85/98 authority fit clearly without clipping, overlap or footer collision. Dense identifiers wrap legibly.','actual11':'Quality, raw/CSV, native and unavailable-evidence limits plus original-source/current-index links and all13-16-installed gates fit clearly. Footer stays separate.','scoped1':'TOC entries have unique targets; actual preamble accommodates four-digit1700-series counters. These are explicitly synthetic scoped counters, not final-main page ranges.','scoped14_15':'Historical topic ends before exact original page1 on next page. One original import with no overlaid wrapper folio. This boundary inspection is not a new original-science review.','scoped26_27_31_32':'Both complete47-row tables are legible, including matching OFF row and all inherited caveats. Unique established labels remain; no clipping/overlap.','scoped28_29_30':'Current85/98/51/2, earlier13/14/15 checkpoints, correct feature identities, six admin entries and retention limits, all13-16-installed and frozenb4/separate Discopt hold are readable. Admission16 paragraph continues alone on next page; no material layout defect.'},'original9_science_coverage':'Exact reused accepted full page coverage; this reviewer did not newly rereview all11 science pages.'})
print(json.dumps({'admin_entries':len(admin['files']),'owned':len(owned),'actual_PDF_navigation':True,'outside7byte_left_intact':True}))
