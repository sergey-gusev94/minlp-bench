from reviewlib import *
from pypdf import PdfReader
import io,re,collections
for n in ['diagonal-publication-20261101','diagonal15-publication-20261101']:
 v=load(R/('report/data/'+n+'/status.json'));print(n,json.dumps(v,indent=2))
p=O/'commands/energy14-readback/stdout';v=load(p);assert v['state']=='MERGED' and v['mergeCommit']['oid']=='bb18ed49a6af3876c3f5431dd4aaa940300966bd';dump('local-published14-readback.json',v)
main=record(R/'report/main.pdf');assert hashlib.sha256(main).hexdigest()=='3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909'
r=run('historical-main-head',['git','show','HEAD:report/main.pdf']);assert r.returncode==0 and r.stdout==main
assert 'Pages:           2204' in (D/'commands/historical-main-info/stdout').read_text()
# Parent retained recovery is exact; outside file remains intact for ROOT, untouched by this review.
for n,h,size in [('accidental-placeholder-recovery.bin','2f73349cfc4630255319c6c8dfc1b46a8996ace9d14d8e07563b165915918ec2',12),('accidental-placeholder-02-recovery.bin','2f73349cfc4630255319c6c8dfc1b46a8996ace9d14d8e07563b165915918ec2',12),('energy14-reviewer-outside-file-recovery.bin','2a37b3fecb9e5b1ea21167eae81c526f9a1449a226ccb1ce87b83e068ae79f23',7)]:
 b=record(O/n);assert len(b)==size and hashlib.sha256(b).hexdigest()==h
inv=load(O/'energy14-reviewer-outside-file-inventory.json');b=record(Path(inv['path']));assert len(b)==7 and hashlib.sha256(b).hexdigest()==inv['sha256']
# Current view and source checks, without an additional campaign load.
graph=load(D/'source-graph.json');labels=graph['labels'];undefined=set(re.findall(r"Hyper reference `([^']+)'",read(D/'scoped-pass-02/scoped.log')))
assert all(x in labels for x in undefined),sorted(undefined-set(labels))
log=read(D/'scoped-pass-02/scoped.log');assert 'Overfull' not in log and 'Underfull' not in log and 'Undefined control sequence' not in log
preview=PdfReader(io.BytesIO(record(O/'diagonal15-report-preview-01/pass-02/wrapper.pdf')));orig=PdfReader(io.BytesIO(record(R/'report/data/scip-diagonal-b4-accepted-41282132154/original-scientific.pdf')))
for i in range(11):assert list(preview.pages[i].cropbox)==list(preview.pages[i].mediabox)==list(orig.pages[i].cropbox)
for i in range(13):assert preview.get_destination_page_number(preview.named_destinations['page.'+str(i+1)])==i
scoped=PdfReader(io.BytesIO(record(D/'scoped-pass-02/scoped.pdf')))
outline=[]
def walk(items):
 for d in items:
  if isinstance(d,list):walk(d)
  else:outline.append({'title':str(d.title),'page':scoped.get_destination_page_number(d)+1})
walk(scoped.outline)
assert any(x['page']==10 and 'preserved original' in x['title'] for x in outline)
assert any(x['page']==21 and 'accepted DATA' in x['title'] for x in outline)
for n in ['scoped-pass-02/scoped.aux','scoped-pass-02/scoped.toc','scoped-pass-02/topics/diagonal-attainment.aux']:read(D/n)
# Exact table-row and total classifications from the retained projection, without recalculating science.
c=load(D/'loader-projection.json');mapping=load(R/'report/data/campaign-execution/topic-map.json')['topics'];selected={f['id'] for t in mapping if t['document']=='main' for f in t['features']};counts=collections.Counter((r['solver'],r['judgment'].lower()) for k,r in c['current_decisions'].items() if k in selected)
assert counts=={('discopt','on'):7,('discopt','off'):17,('scip','on'):3,('scip','off'):20}
dump('final-document-checks.json',{'historical_main_sha256':hashlib.sha256(main).hexdigest(),'historical_main_pages':2204,'published14_local_readback_only':True,'all13page_named_destinations_ordered':True,'native_crop_media_equal':True,'scoped_outline':outline,'scoped_omitted_reference_names':sorted(undefined),'omitted_targets_present_in_actual_graph':True,'no_overfull_underfull_control_error':True,'selection_counts':{str(k):v for k,v in counts.items()},'outside7byte_file_left_intact_for_ROOT':True,'parent_placeholder_recoveries_exact':True})
print('PASS final document checks; historical2204 main exact; scoped targets resolve in actual source; original incident bytes retained')
