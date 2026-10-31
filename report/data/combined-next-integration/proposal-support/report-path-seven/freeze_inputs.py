from common import *
import difflib,collections
base=load(O/'input-files.json');protected=load(C/'preserved-worktree.json')['files'];rows=[]
transient={'.aux','.fls','.fdb_latexmk','.out','.toc','.pyc'}
for p in sorted((P/'report').rglob('*')):
 if not p.is_file() or '__pycache__' in p.parts:continue
 n=p.relative_to(P).as_posix()
 if '/data/' not in n and (p.suffix in transient or p.suffix=='.log'):continue
 b=p.read_bytes();old=base.get(n)
 if old and h(b)==old['sha256']:continue
 assert n not in protected,n
 rows.append({'source':str(p),'destination':n,'bytes':len(b),'sha256':h(b),'required_input_sha256':old['sha256'] if old else None,'action':'replace' if old else 'add'})
allowed={'report/README.md','report/main.tex','report/main.pdf','report/chapters/introduction.tex','report/chapters/features.tex','report/chapters/final.tex','report/chapters/measurement-provenance.tex','report/features/generated/decision-impact.tex','report/features/generated/decision-impact-final.tex','report/tools/README.md','report/tools/measured_extension.py','report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/data/measured-topic-extension/tranche.json'}
assert {r['destination'] for r in rows if r['action']=='replace'}<=allowed
canonical=[]
for p in sorted((P/'report/data/discopt-quadratic-path-cuts/41002436370').iterdir()):
 if p.is_file():canonical.append({'source':str(p),'destination':p.relative_to(P).as_posix(),'sha256':sha(p),'required_input_sha256':sha(p),'action':'retain-and-include-in-publication','bytes':p.stat().st_size})
assert len(canonical)==5
j={'schema':1,'proposal_only':True,'required_report_head':HEAD,'root':str(R),'rule':'ROOT alone applies after verifying HEAD, all preimages/add absences, retained canonical inputs and protected-file hashes. Apply only listed exact files. No installer or Git/PR/workflow action supplied. Actual ROOT integration reviews/publication are separately required.','files':rows,'unchanged_uncommitted_canonical_publication_inputs':canonical,'protected_files':{'manifest':str(C/'preserved-worktree.json'),'sha256':sha(C/'preserved-worktree.json'),'count':476,'write_destination_overlap':[]}}
dump(O/'application-manifest.json',j)
patch=[]
for r in rows:
 if r['action']=='replace' and r['destination']!='report/main.pdf':
  n=r['destination'];patch.extend(difflib.unified_diff((R/n).read_text().splitlines(True),(P/n).read_text().splitlines(True),fromfile='a/'+n,tofile='b/'+n))
(O/'existing-files.patch').write_text(''.join(patch))
# Require every inventory destination to be included or identical to an existing preimage.
published={r['destination']:r['sha256'] for r in rows}
for r in load(P/E/'copy-omission-manifest.json')['files']:
 if r['action']!='omit':assert published.get(r['destination'],base.get(r['destination'],{}).get('sha256'))==r['destination_sha256'],r['destination']
log=(P/'report/main.log').read_text();assert not any(w in log for w in ['Overfull \\hbox','Overfull \\vbox','undefined','multiply defined','LaTeX Error','pdfTeX warning'])
text=(O/'pdf-readback.txt').read_text();pages=text.split('\f');assert len(pages)-1==915
for t in ['1.038338319','58.828859','13092','12992','41010769189','41010901828','semantically','source/cost'] :assert t in text,t
renders=[{'pdf_page':i,'path':'readback/'+n+'.png','sha256':sha(O/'readback'/ (n+'.png')),'finding':'Visually inspected: equations, table columns and prose legible within margins; no clipping.'} for n,i in [('path-losses',345),('status',377),('integer-floor',387),('curvature',392),('pq-ceiling',403),('dc08',420)]]
dump(O/'build-readback.json',{'status':'PASS','pdf':{'path':'proposed/report/main.pdf','sha256':sha(P/'report/main.pdf'),'pages':915},'text_sha256':sha(O/'pdf-readback.txt'),'log_sha256':sha(P/'report/main.log'),'no_overfull_undefined_duplicate_warnings':True,'inspected_renders':renders,'scope':'External proposed mirror only. Actual report integration is not reviewed.'})
dump(O/'proposed-files.json',{p.relative_to(P).as_posix():{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(P.rglob('*')) if p.is_file() and '__pycache__' not in p.parts})
# Stable input target excludes reviewer outputs and the final seal to avoid self reference.
names=['common.py','capture.py','prepare_evidence.py','assemble.py','layout.py','stabilize_inventory.py','audit.py','freeze_inputs.py','README.md','correction-history.md','validation-commands.json','input-files.json','input-status.txt','capture.json','application-manifest.json','existing-files.patch','proposed-files.json','source-audit.json','source-audit.log','checker-final.json','checker-final.log','extension-tests.log','impact-tests.log','calculator-full.log','calculator-raw-leads.log','table-regeneration.log','build-readback.json','pdf-readback.txt','latex-build.log','inventory-reference-corrections.json']
dump(O/'review-inputs.json',{'schema':1,'scope':'Entire exact publication proposal including all proof leaves, authored assembly/audit code, source/checker/DATA evidence and build/readback. Both independent reviewers bind this identical target.','files':{n:sha(O/n) for n in names},'proposed_snapshot':{'path':'proposed-files.json','sha256':sha(O/'proposed-files.json')},'application_manifest':{'path':'application-manifest.json','sha256':sha(O/'application-manifest.json')}})
print('Frozen',len(rows),'application files,',dict(collections.Counter(r['action'] for r in rows)),'plus5 retained canonical inputs; target',sha(O/'review-inputs.json'))
