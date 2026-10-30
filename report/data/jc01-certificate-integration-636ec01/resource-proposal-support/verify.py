"""Read-only proposal/transport/document verifier; no saved scientific imports."""
from pathlib import Path
import json,hashlib,gzip,re
P=Path(__file__).resolve().parent;EXCLUDED={'manifest.json','ready.json','verification.json'}
def hd(b):return hashlib.sha256(b).hexdigest()
def sha(p):return hd(p.read_bytes())
def load(p):return json.loads(p.read_text())
m=load(P/'manifest.json');assert m['controls_self_excluded']==sorted(EXCLUDED);entries={e['path']:e for e in m['files']};actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}-EXCLUDED;assert set(entries)==actual
for n,e in entries.items():assert sha(P/n)==e['sha256'] and (P/n).stat().st_size==e['bytes'],n
app=load(P/'application-manifest.json');assert len(app['files'])==168;assert app['new_files']==167 and app['existing_exact_prefix_appends']==1;apaths={e['path'] for e in app['files']};assert len(apaths)==168 and apaths=={str(f.relative_to(P/'proposed')) for f in (P/'proposed').rglob('*') if f.is_file()};owner='report/chapters/jc01-cardinality-anchors.tex'
for e in app['files']:
 data=(P/e['source']).read_bytes();assert hd(data)==e['sha256'] and len(data)==e['bytes'];assert e['source']=='proposed/'+e['path']
 if e['path']==owner:
  assert e['action']=='APPEND';pre=(P/e['preimage']['path']).read_bytes();a=(P/e['append']['path']).read_bytes();assert hd(pre)==e['preimage']['sha256']=='06d0ea930c5cdea838d735d33c627c1b07a74467bbdaa505283251c335e868ce';assert len(pre)==e['preimage']['bytes'];assert hd(a)==e['append']['sha256'] and len(a)==e['append']['bytes'];assert data==pre+a
 else:assert e['action']=='ADD' and e['preimage'] is None
transport=load(P/'proposed/report/data/jc01-exact-resource-certificate/transport.json');original={}
for e in transport['files']:
 stored=(P/'proposed'/e['published_path']).read_bytes();assert hd(stored)==e['stored_sha256'] and len(stored)==e['stored_bytes'];data=gzip.decompress(stored) if e['transport']=='gzip' else stored;assert hd(data)==e['original_sha256'] and len(data)==e['original_bytes'];assert e['original_path'] not in original;original[e['original_path']]=data
assert len(original)==transport['complete_physical_file_count']==164 and sum(map(len,original.values()))==transport['original_bytes']==3535054
assert hd(original['SEAL.json'])==transport['outer_seal_sha256']=='d58ab923dd2bc5db60de625c80523072d5993fb44c450c6ba21075e3d8652cfc';seal=json.loads(original['SEAL.json']);content=json.loads(original['CONTENT.json']);assert hd(original['CONTENT.json'])==seal['scientific_manifest']['sha256']=='7ffcc01ca5a6bf797f2a09124f8fd72c4e722f0509a313dd7d896cf08a87d7ad';assert len(content['files'])==139;assert len(seal['files'])==163 and set(original)-{e['path'] for e in seal['files']}=={'SEAL.json'}
for j in [seal,content]:
 for e in j['files']:assert hd(original[e['path']])==e['sha256'] and len(original[e['path']])==e['bytes'],e['path']
ident=json.loads(original['input-identities.json']);indirect='inputs/antecedent/SEAL.json';assert indirect not in {e['path'] for e in content['files']};assert hd(original[indirect])==ident['antecedent_packet']['original_SEAL_sha256']==seal['indirect_antecedent_control']['file']['sha256']=='3c2a7a7121314f948cf2ea8da02a3f93469a7796977c60f535fbe3a9c71cfc7f';assert ident['antecedent_packet']['copied_files']==97
ancestor={n.removeprefix('inputs/antecedent/'):v for n,v in original.items() if n.startswith('inputs/antecedent/')};assert len(ancestor)==97;oldseal=json.loads(ancestor['SEAL.json']);assert len(oldseal['files'])==95
for e in oldseal['files']:assert hd(ancestor[e['path']])==e['sha256'] and len(ancestor[e['path']])==e['bytes']
for e in oldseal['fresh_whole_final_reviews']:assert e['result']=='pass' and hd(ancestor[e['receipt']])==e['sha256']
oldcontent=json.loads(ancestor['FINAL-CONTENT.json']);assert hd(ancestor['FINAL-CONTENT.json'])==ident['antecedent_packet']['scientific_manifest_sha256']=='ba6396e77c071169417293990709c1e257c0c48a33c6e1202ac09559bccabc19';assert len(oldcontent['files'])==52
for e in oldcontent['files']:assert hd(ancestor[e['path']])==e['sha256'] and len(ancestor[e['path']])==e['bytes']
for line in ancestor['SHA256SUMS'].decode().splitlines():
 h,n=line.split('  ',1);assert hd(ancestor[n])==h
assert seal['ready_for_code'] is False and seal['report_integration_pending'] is True
for e in seal['fresh_independent_whole_final_reviews']:
 assert e['verdict']=='PASS' and e['full_scope'] is True and e['target_sha256']==hd(original['CONTENT.json'])
 for key in ['receipt','review','output_manifest']:assert hd(original[e[key]['path']])==e[key]['sha256'] and len(original[e[key]['path']])==e[key]['bytes']
 rp=e['receipt']['path'].rsplit('/',1)[0]+'/';om=json.loads(original[e['output_manifest']['path']]);listed={x['path'] for x in om['files']};present={n.removeprefix(rp) for n in original if n.startswith(rp)};assert present==listed|set(om['excluded_controls'])
 for x in om['files']:assert hd(original[rp+x['path']])==x['sha256'] and len(original[rp+x['path']])==x['bytes']
for n in seal['non_authority_generated_bytecode']:assert n in original
assert original['inputs/stockcycle.nl']==ancestor['inputs/stockcycle.nl'];assert hd(original['inputs/stockcycle.nl'])==ident['source']['sha256']=='eef9b17a44178a1465376c08238acfb9c3354654ba155786bddc9ca1dcfa8a97'
# Structural artifact checks only: no source decoding or scientific certificate rerun here.
for mode in ['literal_decimal','conditional_binary64_coefficients']:
 cert=json.loads(original[mode+'-integer-price-certificate.json']);point=json.loads(original[mode+'-point.json']);assert str(cert['lambda'])=='455' and cert['certificate_vertex_checks']==432 and len(point)==480
results=json.loads(original['results.json']);assert results['native']['ready_for_code'] is False and results['native']['reader_consumer_lifetime_cost_speed_qualified'] is False
leaf=P/'proposed/report/chapters/evidence/jc01-exact-resource-certificate.tex';assert leaf.read_bytes()==original['report-ready.tex'];assert sha(leaf)=='2e967a42abcbe38618cce66d1ff6c8f763a5e74df01ffe2cac3a8cce3622ac34'
context=load(P/'proposal-context.json')
for e in context['capture']:assert sha(P/e['capture'])==e['sha256'] and (P/e['capture']).stat().st_size==e['bytes']
assert (P/'proposed'/owner).read_bytes()==(P/'preview/report/chapters/jc01-cardinality-anchors.tex').read_bytes();assert leaf.read_bytes()==(P/'preview/report/chapters/evidence/jc01-exact-resource-certificate.tex').read_bytes();assert (P/'preview/report/chapters/evidence/jc01-cardinality-anchors.tex').read_bytes()==(P/'captured-context/report/chapters/evidence/jc01-cardinality-anchors.tex').read_bytes()
for name in ['chapters/evidence/jc01-cardinality-anchors','chapters/evidence/jc01-exact-resource-certificate']:assert (P/'proposed'/owner).read_text().count('\\input{'+name+'}')==1
readback=load(P/'readback.json');assert sha(P/readback['component'])==readback['component_sha256'];assert readback['physical_pages']==12 and readback['all_pages_visually_inspected']==list(range(1,13));log=(P/'preview/build/standalone.log').read_text();assert not any(x in log for x in ['Overfull','undefined','multiply defined','LaTeX Warning:','! ']);text=(P/'preview/full-text.txt').read_text();assert len([p for p in text.split('\f') if p.strip()])==12 and '??' not in text
for tag in ['JC1','JC2','JC3','JC4','JC5','JC6','JC7','JC8','JC9','RC1','RC2','RC3']:assert '('+tag+')' in text
for e in readback['rendered_pages']:assert sha(P/e['path'])==e['sha256']
for i in [1,2,3,4,5,6,7,9,10,11,12]:assert sha(P/'preview'/('page-'+str(i)+'.png'))==sha(P/'preview/attempt1'/('page-'+str(i)+'.png'))
assert load(P/'new-label-check.json')['new_labels_absent'] is True
ready_checked=False
if (P/'ready.json').exists():
 r=load(P/'ready.json');assert r['manifest_sha256']==sha(P/'manifest.json') and r['application_manifest_sha256']==sha(P/'application-manifest.json') and r['verification_sha256']==sha(P/'verification.json');assert r['ready_for_code'] is False and r['actual_report_integration_reviewed'] is False;assert r['new_files']==167 and r['owner_exact_prefix_appends']==1;assert load(P/'verification.json')['status']=='PASS';ready_checked=True
print(json.dumps({'status':'PASS','proposal_payload_files':len(entries),'application_files':168,'new_files':167,'exact_prefix_owner_appends':1,'source_physical_files':164,'direct_content_bindings':139,'indirect_antecedent_control':'verified','outer_flat_bindings':163,'complete_ancestor_files':97,'both_fresh_whole_review_bindings':'PASS','source_programs_executed':False,'author_leaf_sha256':sha(leaf),'full_component_pages':12,'ready_control_checked':ready_checked,'scope':'Read-only transport/document/custody validation only; no native/scientific execution or actual-report/code/dispatch authority.'},indent=2))
