from common import *
from pypdf import PdfReader
r=PdfReader(R/'report/main.pdf');names=r.named_destinations
pp=J(O/'pdf-proof.json');toc=read(P/'final-main-build-02/pass-03/main.toc').decode()
entries=[]
# Check actual contents destinations against the final PDF's own page labels.
for line in toc.splitlines():
 m=re.search(r'\}\{([0-9]+)\}\{([^{}]+)\}%',line)
 if not m:continue
 printed,target=m.groups();assert target in names,(target,line)
 physical=r.get_destination_page_number(names[target])+1
 if physical in pp['affected_pages']: assert r.page_labels[physical-1]==printed,(line,physical,r.page_labels[physical-1])
 entries.append({'physical_page':physical,'printed_page':printed,'destination':target,'TOC':line})
assert entries
W('contents-target-proof.json',{'entries':entries,'verified':len(entries),'aggregate_labels':pp['aggregate_labels'],'PDF_page_labels_used_for_affected_targets':True,'out_of_scope_legacy_diagnostic':'Prospective103 paragraph printed650 targets table.37.8 printed649. Historical eighth has same printed597->596 discrepancy; unchanged legacy anchor, not a new-topic target. Original diagnostic retained; no global navigation PASS.'})
# Each imported page paints only its original Form, not a second live body/footer.
ops={}
for name,x in pp['original_forms'].items():
 for y in x['pages']:
  p=r.pages[y['final_page']-1];operations=[op.decode() for args,op in p.get_contents().operations]
  assert set(operations)<=set(['q','Q','cm','Do']), (y['final_page'],operations)
  ops[y['final_page']]=operations
W('import-no-extra-paint.json',{'pages':ops,'original_page_streams_only':True})
comparisons=[]
for name,preview,finalpages,previewpages in [
 ('ninth',P/'ninth-integration-preview-02/wrapper.pdf',[503,504],[11,12]),
 ('path',P/'path-integration-preview-01/wrapper.pdf',[473,474],[1,2]),
 ('Potts',P/'potts-integration-preview-01/wrapper.pdf',[175,176],[13,14])]:
 p=PdfReader(preview);read(preview)
 for fp,sp in zip(finalpages,previewpages):
  # Live-main folios are the sole expected extracted-text difference.
  def text(page):return re.sub(r'\s+',' ',page.extract_text()).strip()
  final=text(r.pages[fp-1]);previous=text(p.pages[sp-1])
  fbody=re.sub(r'\s+[0-9]+$','',final);pbody=re.sub(r'\s+[0-9]+$','',previous)
  assert fbody==pbody,(name,fp)
  # Preserve exact URI action sets checked in the original actual reviews.
  def uris(page):return [str(a.get_object().get('/A',{}).get('/URI')) for a in page.get('/Annots',[]) if a.get_object().get('/A',{}).get('/URI')]
  assert uris(r.pages[fp-1])==uris(p.pages[sp-1])
  comparisons.append({'topic':name,'final_page':fp,'preview_page':sp,'body_and_URI_actions_unchanged':True})
W('prior-advice-final-comparison.json',comparisons)
# Authoritative original science/narrative and canonical admission metadata are unchanged at HEAD.
z=cmd('tracked-changes',['git','diff','--name-only']);changed=z.stdout.decode().splitlines()
assert set(changed)==set(['report/main.pdf','report/main.tex','report/features/generated/decision-impact-final.tex']),changed
z=cmd('final-whole-report-check',[sys.executable,'-B','report/tools/check_topic_report.py','--out',str(O/'current-report-check.json')]);assert z.returncode==1
assert b"'duplicate labels', 'main.tex'" in z.stderr and b"'decision-and-scope': 2" in z.stderr
W('current-whole-check-disposition.json',{'actual_result':'FAIL','exit':1,'same_inherited_groups':J(O/'source-guard-proof.json')['duplicates_actual_FAIL'],'no_global_PASS_or_waiver':True})
print('all contents',len(entries),'import paint, prior advice, tracked scope, actual whole-check failure verified')
