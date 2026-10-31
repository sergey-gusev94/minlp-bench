from pathlib import Path
import re,json,hashlib
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=B/'im09-ot03-actual-review-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,v):(A/n).write_text(json.dumps(v,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
def rows(x):return x.items() if isinstance(x,dict) else ((q['path'],q) for q in x)
def verify_members(p,x,prefix):
 for f,q in rows(x):
  ck(prefix+' '+f,h(p/f)==q['sha256'] and (p/f).stat().st_size==q['bytes'])
authorities=[]
for family,stem in [('IM09','im09-affine-norm-cycle-shortcut'),('OT03','ot03-regional-augmented-lagrangian-floors')]:
 base=R/'report/data'/stem;packet=base/'packet';manifest=packet/('MANIFEST.json' if family=='IM09' else 'manifest.json');seal=packet/('SEAL.json' if family=='IM09' else 'seal.json');s=json.loads(seal.read_text());ck(family+' final manifest hash',h(manifest)==s['manifest_sha256']);ck(family+' deferred flags',s['ready_for_code'] is False and s['native_speed_established'] is False)
 if family=='IM09':
  ck('IM09 48 outer seal rows',len(s['files'])==48);verify_members(packet,s['files'],'IM09 outer')
  reviewpaths=['reviews/final-A/review.md','reviews/final-B/review.md'];core=manifest;corehash=s['manifest_sha256']
 else:
  core=packet/'core-sha256.json';corehash=s['core_sha256'];ck('OT03 exact final core hash',h(core)==corehash);verify_members(packet,json.loads(core.read_text())['files'],'OT03 final core')
  for q in s['reviews']:ck('OT03 final review/binding '+q['path'],h(packet/q['path'])==q['sha256'])
  reviewpaths=['reviews/A/final-review.md','reviews/B/final-review.md']
  for side in ['A','B']:
   z=json.loads((packet/f'reviews/{side}/final-binding.json').read_text());ck('OT03 '+side+' final PASS core',z['verdict']=='PASS' and z.get('core_sha256',z.get('core_manifest_sha256'))==corehash);verify_members(packet,z['reviewed_core_files'],'OT03 '+side+' reviewed core')
 for q in reviewpaths:
  p=packet/q;t=p.read_text();ck(family+' reviewed final hash in prose '+q,corehash in t and 'PASS' in t);authorities.append({'family':family,'path':str(p),'sha256':h(p),'core_manifest':str(core),'core_sha256':corehash,'scope':'Existing independently complete final theory/checker and affected immutable-source review; reused, no third proof/source audit or native release.'})
 intake=base/'ROOT-intake';si=json.loads((intake/'SEAL.json').read_text())
 for name,key in [('output-manifest.json','manifest_sha256'),('receipt.json','receipt_sha256'),('review.md','review_sha256')]:ck(family+' ROOT intake '+name,h(intake/name)==si[key])
 verify_members(intake,json.loads((intake/'output-manifest.json').read_text())['files'],family+' ROOT intake closure')
 rc=json.loads((intake/'receipt.json').read_text());ck(family+' ROOT PASS bounded authority',rc['verdict']=='PASS' and rc['complete_requested_scope'] and rc['ready_for_code'] is False and (rc.get('native_speed_established') is False if family=='IM09' else rc.get('new_nondominated_native_payoff') is False))
 authorities.append({'family':family,'path':str(intake/'receipt.json'),'sha256':h(intake/'receipt.json'),'seal_sha256':h(intake/'SEAL.json'),'scope':rc['scope'],'no_new_vote':True})
# Read-only ordinary PDF destination and aux/TOC comparison. These are not TeX executions.
dests={}
for line in (A/'destinations.txt').read_text().splitlines():
 m=re.match(r'^\s*(\d+)\s+\[.*\]\s+"([^"]+)"$',line)
 if m:
  page=int(m.group(1));name=m.group(2);ck('unique named PDF destination '+name,name not in dests);dests[name]=page
label_re=re.compile(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}\{([^}]*)\}\{([^}]+)\}\{[^}]*\}\}')
labels=[]
for name in ['im09-affine-norm-cycle-shortcut','ot03-regional-augmented-lagrangian-floors','baselines']:
 for m in label_re.finditer((R/f'report/chapters/{name}.aux').read_text()):
  key,num,p,title,anchor=m.groups()
  if name=='baselines' and key!='sec:root-im09-ot03-adoption-20261031':continue
  logical=int(p);physical=logical+14;ck('label ordinary destination '+key,dests.get(anchor)==physical);ck('label page anchor '+key,dests.get('page.'+p)==physical);labels.append({'label':key,'number':num,'logical_page':logical,'physical_page':physical,'destination':anchor,'title':title})
ck('14 namespaced body labels',sum(q['label'].startswith('im09:') for q in labels)==14)
ck('new root and two chapter labels',len(labels)==17)
toc_re=re.compile(r'\\contentsline \{(chapter|section|subsection)\}\{\\numberline \{([^}]+)\}(.*?)\}\{(\d+)\}\{([^}]+)\}')
toc=[]
for m in toc_re.finditer((R/'report/main.toc').read_text()):
 typ,num,title,p,anchor=m.groups()
 if num not in ['71','72','2.22','A','A.1'] and not num.startswith(('71.','72.')):continue
 ck('TOC ordinary destination '+anchor,dests.get(anchor)==int(p)+14);toc.append({'type':typ,'number':num,'title':title,'logical_page':int(p),'physical_page':int(p)+14,'destination':anchor})
ck('new chapter TOC count',sum(x['number'].startswith(('71.','72.')) or x['number'] in ['71','72'] for x in toc)==31)
body=(R/'report/data/im09-affine-norm-cycle-shortcut/normalization/body.tex').read_text();lab=re.findall(r'\\label\{([^}]+)\}',body);hyp=re.findall(r'\\hypertarget\{([^}]+)\}',body);ck('14 paired IM09 labels and aliases',len(lab)==len(hyp)==14 and set(lab)==set(hyp));ck('no use of unused aliases in exact scientific bodies',not re.search(r'\\(?:ref|eqref|autoref|hyperref|hyperlink)\b',body))
bylabel={x['label']:x for x in labels};aliases=[]
for key in lab:
 alias='im09:'+key;target=dests.get(alias);ordinary=bylabel[alias]['physical_page'];ck('custom alias exists '+alias,target is not None);aliases.append({'alias':alias,'alias_page':target,'ordinary_section_page':ordinary,'unused':True,'displaced':target!=ordinary})
ck('one harmless custom alias displacement',sum(x['displaced'] for x in aliases)==1)
ck('restored Appendix A',dests.get('appendix.A')==1275 and dests.get('section.A.1')==1275)
ot=(R/'report/chapters/ot03-regional-augmented-lagrangian-floors.tex').read_text();ck('OT03 local helper and namespaced theorem owner','\\begingroup' in ot and '\\endgroup' in ot and '\\newtheorem{imotthreetheorem}{Theorem}[chapter]' in ot)
ck('OT03 rendered lemma/theorem counters','Lemma 72.1' in (A/'text/page-1266.txt').read_text() and 'Theorem 72.2' in (A/'text/page-1267.txt').read_text())
dump('reused-authorities.json',{'existing_authorities':authorities,'new_proof_SOURCE_DATA_or_native_vote':False,'scope':'Reused final scoped proof/source authorities and bounded ROOT intakes; source bytes independently bound by primary audit. No archived program executed.'});dump('reference-destinations.json',{'labels':labels,'toc':toc,'custom_aliases':aliases,'appendix_A_physical_page':1275});dump('authority-destination-checks.json',{'total':len(checks),'all_pass':True,'checks':checks});print(json.dumps({'total':len(checks),'all_pass':True,'labels':len(labels),'toc':len(toc),'unused_alias_displacements':[x for x in aliases if x['displaced']]}))
