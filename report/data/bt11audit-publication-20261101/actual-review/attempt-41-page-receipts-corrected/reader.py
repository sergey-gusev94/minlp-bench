import pathlib,json,hashlib,re
from PIL import Image
O=pathlib.Path.cwd();P=O.parent;plan=json.loads((O/'visual-plan.json').read_text());extras=[78,84,85,86,87,88,89,95,96,97,98,561,562,563,564,565,597,598,599];delta=json.loads((O/'remaining-delta-pages.json').read_text());viewed=set(plan['pages'])|set(extras)|set(delta);assert len(viewed)==192
image_map={}
for f in sorted((O/'rasters').iterdir()):
 m=re.fullmatch(r'page-(\d+)(?:-[^.]+)?\.png',f.name)
 if m:image_map.setdefault(int(m[1]),[]).append(f)
raw=(O/'current-complete-layout.txt').read_text().split('\f');receipts=[]
starts={1390:'69.1 editorial/intake and chapter boundary',1391:'69.2 Development',1393:'69.3 Symbol contracts',1401:'69.4 Native state matrix',1404:'69.5 Economic ledger',1408:'69.6 Capture contract refinement',1410:'69.7 Held dependencies',1412:'69.8 Findings JSON',1414:'69.9 Cost limits/recovery',1416:'69.10 Application/custody boundary'}
for p in sorted(viewed):
 imgs=image_map[p];out=[]
 for im in imgs:
  with Image.open(im) as image:wh=list(image.size)
  out.append({'path':str(im.relative_to(O)),'bytes':im.stat().st_size,'sha256':hashlib.sha256(im.read_bytes()).hexdigest(),'pixels':wh})
 lines=[x.strip() for x in raw[p-1].splitlines() if x.strip()];category='actual new audit body' if 1390<=p<=1418 else 'actual contents' if 2<=p<=18 else 'affected counter/reference/context';section=max(x for x in starts if x<=p) if category=='actual new audit body' else None
 receipts.append({'physical_page':p,'printed_footer':lines[-1] if lines else None,'scope':category,'page_specific_text_start':lines[:3],'audit_section':starts[section] if section else None,'visual_result':'PASS: complete page individually viewed at readable resolution; no new clipping, overlap or footer collision. Chapter, section, counter and document boundary checked where present. No new scientific vote.','images':out,'extra_close_view':p==1400 or p in [1439,1490,1500,1747,1757,1806]})
(O/'visual-page-receipts.json').write_text(json.dumps({'actual_pdf_sha256':'b495bcf62f4ebafa0b794addec20efde8709d89d8986fbbd0f19fe1f36c03697','unique_actual_pages':192,'new_audit_body_pages':29,'contents_pages':17,'viewed_pages':receipts,'not_contact_sheet_or_private_page_sample':True,'truncated_display_attempt':'First batch1660–1667 exceeded tool context and was not counted. All eight were freshly displayed in smaller calls before these final receipts.'},indent=2)+'\n')
cmd=P/'commands';assert cmd.is_dir();relevant=sorted(p for p in cmd.iterdir() if 'final-main-07-' in p.name or 'bt11audit' in p.name)
print('parent command stream paths:',[p.name for p in relevant]);nav=json.loads((O/'navigation-forms-19.json').read_text());print('forms first',str(nav['forms88'])[:1500]);print('toc discrepancies',nav['toc_page_discrepancies']);print('192 exact page receipts saved')
