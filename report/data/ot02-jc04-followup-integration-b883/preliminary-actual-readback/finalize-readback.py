from pathlib import Path
import json,hashlib,re,shutil,datetime,xml.etree.ElementTree as ET
R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;B=D.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
bind=lambda p:{'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
I=R/'report/data/ot02-results-41097288193-b883/evidence/intake/intake'
pairs=json.loads((I/'paired-all1609.json').read_bytes());quality=json.loads((I/'all-limit-quality.json').read_bytes())['rows']
pnames=[r['instance'] for r in pairs];qnames=[r['instance'] for r in quality]
assert len(pnames)==len(set(pnames))==1609 and len(qnames)==len(set(qnames))==802
coverage={}
for label,fn,names in [('paired','paired-bbox.html',pnames),('quality','quality-bbox.html',qnames)]:
 sections=[]
 for pg in ET.parse(D/fn).getroot().iter():
  if not pg.tag.endswith('page'):continue
  words=[w for w in pg.iter() if w.tag.endswith('word') and 79<=float(w.attrib['xMin'])<169 and float(w.attrib['xMax'])<169]
  words.sort(key=lambda w:(round(float(w.attrib['yMin']),1),float(w.attrib['xMin'])))
  sections.append(''.join(w.text or '' for w in words))
 text=''.join(sections);missing=[n for n in names if n not in text];assert not missing,missing
 coverage[label]={'cases':len(names),'distinct':len(set(names)),'missing_pdf_name_column':missing,'physical_pages':[459,485] if label=='paired' else [489,513]}
for label,n in [('adverse',1423),('favorable',698)]:
 rows=json.loads((I/(label+'-register.json')).read_bytes());names=[r['instance'] for r in rows];assert len(names)==len(set(names))==n and set(names)<=set(pnames)
 coverage[label]={'cases':n,'distinct':len(set(names)),'all_in_complete_paired_pdf':True,'source':bind(I/(label+'-register.json'))}
coverage['method']='Own stdlib metadata/string checks against PDF bounding-box name columns. Plain interleaved text cannot join wrapped names; column-specific extraction restores every name. Exact table fields rely on byte-exact reviewed leaf and independent private-preflight table fidelity; no scientific arithmetic was replayed.'
(D/'case-coverage.json').write_text(json.dumps(coverage,indent=2)+'\n')
owners=[]
o=json.loads((B/'report-ot02-results-proposal-41097288193-b883/application-manifest.json').read_bytes())['owner']
j=next(x for x in json.loads((B/'report-jc04-post-fixed-proposal-b883/application-manifest.json').read_bytes())['files'] if x['action']=='append_existing_owner_at_eof')
for owner in [o,j]:
 raw=(R/owner['path']).read_bytes();n=owner['preimage']['bytes'];assert hashlib.sha256(raw[:n]).hexdigest()==owner['preimage']['sha256'];assert hashlib.sha256(raw[n:]).hexdigest()==owner['append']['sha256']
 owners.append({'path':owner['path'],'prefix':owner['preimage'],'append':owner['append'],'postimage':bind(R/owner['path'])})
(D/'owner-prefix-append-check.json').write_text(json.dumps(owners,indent=2)+'\n')
log=(D/'initial-main.log').read_text();warnings={'overfull':len(re.findall(r'^Overfull',log,re.M)),'underfull_spacing_diagnostics':len(re.findall(r'^Underfull',log,re.M)),'missing_characters':len(re.findall(r'^Missing character',log,re.M)),'undefined_references':len(re.findall(r'Reference .* undefined',log)),'duplicate_labels':len(re.findall(r'multiply defined',log)),'package_warnings':re.findall(r'^.*Warning:.*$',log,re.M),'history':'The one amsmath foreign-over warning is inherited from prior b883 builds. Underfull spacing diagnostics do not indicate clipping; every affected page was visually checked.'}
assert warnings['overfull']==warnings['missing_characters']==warnings['undefined_references']==warnings['duplicate_labels']==0
assert warnings['package_warnings']==['Package amsmath Warning: Foreign command \\over;']
(D/'compiler-warning-readback.json').write_text(json.dumps(warnings,indent=2)+'\n')
changed=[]
for fn in ['initial-source-hashes.json','initial-compiler-source-hashes.json']:
 data=json.loads((D/fn).read_bytes())
 for path,old in data.items():
  p=R/path
  if not p.is_file() or p.stat().st_size!=old['bytes'] or sha(p)!=old['sha256']:changed.append(path)
assert not changed,changed
extra={}
for f in ['main.aux','main.toc','main.fls','main.log']:
 p=R/'report'/f;extra[f]=bind(p);shutil.copyfile(p,D/('final-'+f))
(D/'final-source-check.json').write_text(json.dumps({'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'selected_sources':14,'compiler_inputs':807,'changed':changed,'auxiliary_bindings':extra},indent=2)+'\n')
preflight=B/'ot02-results-private-independent-preflight/receipt.json';assert sha(preflight)=='04012ab3315a5a30d6daba694063f0bad03f7c4e1e692be31550f982838f84d1'
groups=json.loads((D/'page-groups.json').read_bytes());pages=[p for group in groups.values() for p in group];assert len(pages)==len(set(pages))==87
individual=[449,452,453,459,502,514,769,770,771,772,773]
report='''PASS. The combined actual report preserves both new scientific leaves and their authority boundaries. No required correction was found. This is a preliminary actual-report readback, not either fresh final whole-actual review, official DATA review, performance judgment, admission or code release.

The frozen actual PDF has 1,427 pages and SHA-256 8cfe32d409ec97146b1f3d57a5dbcaf3e0fc4ea105cdf8d0eec916994fc8cc48. All 87 affected physical pages were extracted, fully read and visually inspected through 22 four-page contact sheets. The page groups are introduction 12–14; final discussion 409–413; development status/current work 438–441; nuclear owner and complete OT02 results 449–515; shared-scalar acquisition and conditional selection 766–773. Physical pages exceed the printed Arabic page numbers by 11. Additional individual views cover pages 449, 452, 453, 459, 502, 514, 769, 770, 771, 772 and 773, including formulas, complete table headers, quality rows, exceptional processes, export mathematics, outcome columns and conditional policy.

The OT02 350,144-byte leaf and JC04 26,529-byte leaf match their required exact hashes. Both complete owner postimages match the author manifests. Their original prefixes and exact EOF suffixes also match separately. All twelve prior IM02/JC04 mapped admission-layer files match immutable published b883 objects. All 5,625 original private files resolve to installed bytes with the recorded sizes and SHA-256 values. ROOT's application record and custody guide correctly distinguish archival preimage verifiers from current post-application validation.

Every one of the 1,609 distinct paired cases and 802 distinct limit-quality cases is present in the actual PDF's correct name column. Wrapped names were recovered from bounding-box coordinates; plain text interleaves neighboring columns and cannot safely join such names. All 1,423 adverse and 698 favorable register identities occur in the complete paired table. The byte-exact scientific source carries the complete fields checked by the separate private independent preflight. This readback checked actual placement, complete case identity and readable column association; it did not replay arithmetic or treat the prior preflight as official DATA acceptance. Original registers, raw precision, wrong/error and process evidence remain in custody.

OT02 remains a completed UNACCEPTED comparison. Full numerical ON criteria fail, but there is no new official DATA vote, ROOT performance judgment or admission. The prospective nuclearva singleton remains unfinished: better reported quality does not establish activation or faster solving. The weaker qualified cap, lost nuclearvc incumbent, all four wrong results, seven errors, borderline completion losses, process overruns, missing counters and unknown causes remain explicit. The general bound uses a complete-objective cap; the sign change to the minimization floor and its distinction from an optimum or incumbent survive the actual equation rendering.

JC04 closes acquisition only for the authenticated first post-one-fixed-row state. Its thirteen significant centered directions on fixed-satisfied triples and forty-one other fixed gaps survive. Full-family/general implication and native centered publication, cost and speed remain unqualified. The fixed 8cb OFF/no-override decision and independent Discopt acquisition deferral remain. The conditional next attempt selects an existing fixed row over a bounded eligible prefix, with at most 64 cumulative materializations, one accepted row, one million shared work credits and the inherited deadline. The actual first-callback winner is unknown; the offline root21 choice is no guarantee. No full-family maximizer or implementation release is implied. Matrix, sign, inequality, code identifier and export relations render intact.

The current introduction, conclusion, development status, work-remaining table, README and JSON plan agree: 27 of 45 inventory families have complete theory/source packets; 18 remain. Ninety conditional first-port slots split into five accepted OFF, one qualified without an accepted measurement, 48 other reviewed and 36 unreviewed. Main accepted membership stays 24 measured topics, 45 assessments, 13 ON and 32 OFF. Older pending/count prose is explicitly retained as dated checkpoints. No silent coverage or new acceptance is asserted.

No affected page has clipped content, lost text, unreadable column association, a missing comparison glyph or unresolved reference. The actual compiler log contains zero overfull boxes, missing-character reports, undefined references or duplicate labels. Its one amsmath foreign-over warning is inherited; 222 underfull spacing diagnostics are recorded separately. Dense table typography is intact. All fourteen selected source/PDF bindings and all 807 compiler-input bindings are unchanged at final verification.

Limits: this is the assigned affected-page readback, not a reread of the other 1,340 unchanged PDF pages. It is not an independent mathematical or numerical reproduction. No solver, native run, scientific producer/checker/calculator, report build, archived verifier, remote action, shared edit or child agent was used. Only document extraction/rendering, visual inspection, immutable Git reads and own metadata/hash/text checks were performed. The actual-report publication, official DATA and later implementation gates remain separate.
'''
(D/'report.md').write_text(report)
manifest={p.relative_to(D).as_posix():{'bytes':p.stat().st_size,'sha256':sha(p)} for p in sorted(D.rglob('*')) if p.is_file() and p.name not in ['output-manifest.json','receipt.json']}
(D/'output-manifest.json').write_text(json.dumps({'files':manifest,'excludes':['output-manifest.json','receipt.json']},indent=2)+'\n')
receipt={'verdict':'PASS','required_findings':[],'conditions':[],'role':'preliminary affected-page actual report PDF/source readback only','not_final_whole_actual_vote':True,'not_official_DATA_review':True,'not_code_release':True,'subject':bind(R/'report/main.pdf'),'page_count':1427,'physical_page_groups':groups,'all_visually_viewed_pages':pages,'all_full_text_read_pages':pages,'contact_sheets':22,'individual_views':individual,'report':bind(D/'report.md'),'source_hashes':bind(D/'initial-source-hashes.json'),'compiler_input_hashes':bind(D/'initial-compiler-source-hashes.json'),'final_unchanged_check':bind(D/'final-source-check.json'),'page_map':bind(D/'contacts-map.json'),'case_coverage':bind(D/'case-coverage.json'),'private_originals':bind(D/'transport-verification.json'),'owner_prefixes_and_appends':bind(D/'owner-prefix-append-check.json'),'old_twelve_layers':bind(D/'twelve-admission-layer-check.json'),'compiler_warnings':bind(D/'compiler-warning-readback.json'),'prior_private_table_fidelity_preflight':bind(preflight),'output_manifest':bind(D/'output-manifest.json'),'warning_history':'One inherited amsmath foreign-over; 222 underfull spacing diagnostics; zero clipping-related/compiler-reference faults.','limits':['Only affected 87 pages reread visually; all 1427 pages extracted.','No scientific arithmetic replay.','Not official DATA or final whole-actual vote.','No solver/build/remote/shared edit/children.']}
(D/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'verdict':'PASS','report':str(D/'report.md'),'receipt':str(D/'receipt.json'),'pages':len(pages),'private_originals':5625,'sources_unchanged':True,'receipt_sha256':sha(D/'receipt.json')}))
