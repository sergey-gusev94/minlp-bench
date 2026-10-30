from pathlib import Path
import collections,json
O=Path(__file__).resolve().parents[1];A=O/'apply';T=A/'report/data/scip-jc04-implementation';p=T/'copy-omission-manifest.json';d=json.loads(p.read_text());changed=[];fixtures=[]
for e in d['files']:
 if 'full1609-frozen-input' not in e['roles']:continue
 if e['roles']!=['full1609-frozen-input']:
  e['roles']=[('relevant-native-or-inherited-model-fixture' if x=='full1609-frozen-input' else x) for x in e['roles']];fixtures.append(e['source']);continue
 for k in ['destination','payload_sha256','payload_bytes','repository','commit','path','blob','encoding','reference_inventory']:e.pop(k,None)
 e.update(action='external-frozen-input-identity',encoding='identity-reference-only',inventory_source='/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/full1609-identities.json',inventory_sha256='f17456b5431503c1f47ec867b7ce8c169a75773f6131b4da390a25d54c039405',reason='Unneeded official corpus bytes remain external. The exact frozen name, length and SHA256 are preserved as archive provenance; no new corpus copy is proposed and no native execution is implied.')
 changed.append(e['source'])
# Every remaining local object has an explicit preservation owner.
used={e['destination'] for e in d['files'] if 'destination' in e}
removed=[]
for q in (T/'objects').iterdir():
 if str(q.relative_to(A)) not in used:removed.append((q.name,q.stat().st_size));q.unlink()
d['scope']='All 215 sealed author packet files, all 316 before-manifest theory/diagnostic/OT02 files, complete 2928-file AB5 source identity, 439 release inputs, direct libraries, relevant native/cohort/nonmatch/inherited model fixtures, hash-bound external dependencies, separate dated ROOT records and all 3902 preflight input bindings are preserved. The full1609 official corpus remains external names/lengths/hashes, without an additional corpus copy. Exact published 9b332a9f Git references are preferred. All original native/build/checker/solver execution remains historical.'
d['corpus_policy']={'inventory_members':1609,'external_identity_only':len(changed),'preserved_relevant_fixtures':len(fixtures),'fixture_paths':fixtures,'no_new_full_corpus_copy':True,'original_complete_corpus_identity_inventory_preserved':True}
for e in d['omissions']:
 if e.get('source_sha256')=='cb16efbb733aa529267cdf4f5da25d64830ea272ae0668be4b2beb13ec9299b5':e['reason']='Two historical intermediate-build records reference this same uncommitted separator version. Its raw source bytes are absent from the supplied original packet and current source path. The original build records and their identities remain preserved; this source version is not counted as reproduced. Both the rejected initial committed source and complete final committed qualification are preserved separately.'
p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
summary={'external_corpus_identities':len(changed),'relevant_model_fixture_paths':fixtures,'removed_unneeded_objects':len(removed),'removed_payload_bytes':sum(x[1] for x in removed),'remaining_objects':len(list((T/'objects').iterdir())),'remaining_payload_bytes':sum(q.stat().st_size for q in (T/'objects').iterdir()),'actions':dict(collections.Counter(x['action'] for x in d['files']))}
(O/'support/final-capture-summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
