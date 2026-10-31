#!/usr/bin/env python3
"""Read-only verification of the preliminary SCIP JC04 preparation packet."""
import argparse,csv,hashlib,json,math
from pathlib import Path
from intake import ROOT,INTAKE,ARTIFACT,FILES,HARNESS,BASE,CAND,binding,read_json
from analyze import OUT,read_rows,load_module

def verify(sealed=True):
 freeze=read_json(INTAKE/'original-five-freeze.json')['artifacts']
 assert {f:binding(ARTIFACT/f) for f in FILES}==freeze
 intake=read_json(INTAKE/'artifact-intake.json');assert all(intake['checks'].values())
 run=read_json(ARTIFACT/'run.json');origin=INTAKE/'origin40779254550';old=read_json(origin/'run.json')
 assert run['arms']['base']['sha']==old['arms']['base']['sha']==old['arms']['cand']['sha']==BASE and run['arms']['cand']['sha']==CAND and run['bench_commit']==HARNESS
 assert run['arms']['base']['opts']==old['arms']['base']['opts']==old['arms']['cand']['opts']=={} and run['arms']['cand']['opts']=={'separating/sharedscalar/enabled':'TRUE'}
 assert old['base_reused_from'] is None and run['arms']['base']['build'] is None and run['base_reused_from']['measured']==old['finished']
 current=(ARTIFACT/'results.jsonl').read_bytes().splitlines(keepends=True);previous=(origin/'results.jsonl').read_bytes().splitlines(keepends=True)
 selected=lambda lines:[s for s in lines if json.loads(s)['arm']=='base'];assert selected(current)==selected(previous) and len(selected(current))==1609
 raw={(r['name'],r['arm']):r for r in map(json.loads,current)};assert len(current)==len(raw)==3218
 rows=read_rows(ARTIFACT/'instances.csv');names={r['instance'] for r in rows};assert len(rows)==len(names)==1609 and set(raw)=={(n,a) for n in names for a in ['base','cand']}
 declared=read_json(INTAKE/'source-packet/cohort-binding.json')['structural_expected_names'];cohort=(INTAKE/'prospective9.txt').read_text().splitlines();assert [n+'.nl' for n in cohort]==declared and len(set(cohort))==9
 full=[s.strip() for s in (INTAKE/'harness'/HARNESS/'sets/full.txt').read_text().splitlines() if s.strip() and not s.startswith('#')];assert names==set(full) and len(full)==1609
 reconciliation=read_json(OUT/'raw-csv-reconciliation.json');assert not reconciliation['mismatches'] and all(reconciliation['measured_harness_replayed_bytes_equal'].values())
 for f in ['summary.json','instances.csv','report.md']:assert (ARTIFACT/f).read_bytes()==(OUT/'measured-harness-report'/f).read_bytes()
 for f in FILES:
  if (INTAKE/'canonical40779254550'/f).exists():assert (origin/f).read_bytes()==(INTAKE/'canonical40779254550'/f).read_bytes()
 for f,h in read_json(INTAKE/'source-packet/final-manifest.json')['files'].items():assert binding(INTAKE/'source-packet'/f)['sha256']==h
 assert binding(INTAKE/'source-packet/root-independent-preflight/receipt.json')['sha256']=='d5a151a679dcc42b2dccbfe2a8ab89763825f42638a547633afb9b225464eccf'
 source=read_json(OUT/'source-qualification-binding.json');assert source['source_archives'][BASE]['blob_count']==2928 and source['source_archives'][CAND]['blob_count']==2931 and len(source['fixtures'])==9
 for e in source['fixtures']:assert binding(Path(e['snapshot']['path']))==e['snapshot']
 pinned=next(s.split()[0] for s in (INTAKE/'harness'/HARNESS/'data/minlplib.sha256').read_text().splitlines() if s.endswith('  instancedata.csv'));assert binding(INTAKE/'reference/instancedata.csv')['sha256']==pinned
 bench=load_module('jc04_final_verify_harness',INTAKE/'harness'/HARNESS/'bench.py');bench.DATA=INTAKE/'reference';reference=bench.reference();bycsv={r['instance']:r for r in rows}
 for (n,a),r in raw.items():assert bench.classify(r,reference[n])==bycsv[n][a+'_class']
 metrics=read_json(OUT/'independent-metrics.json');assert metrics['full1609']['csv']['finished']=={'base':798,'cand':794} and metrics['prospective9']['csv']['lost']==['waterno2_03']
 for directory,count in [('full1609',1609),('prospective9',9),('target-waterno2-06',1)]:
  calc=read_json(OUT/'calculator'/directory/'analysis.json');assert calc['affected']['instances']==count and calc['self_comparison']['instances']==1609 and 'historical_noise_reference' not in calc
  assert calc['arms']['base']['sha']==BASE and calc['arms']['cand']['sha']==CAND
 exact=read_json(OUT/'paired-limit-metrics-exact-harness.json')['scopes'];assert exact['full1609']==read_json(ARTIFACT/'summary.json')['limits'] and exact['prospective9']['instances']==6 and exact['target_waterno2_06']['instances']==1
 # Exhaustive review-inventory inclusion contracts, independent of display formatting.
 adverse=read_json(OUT/'all-adverse-union.json');union={r['instance'] for r in adverse};assert len(union)==len(adverse)==331
 needed=set(metrics['full1609']['raw']['lost'])
 for n in names:
  b,c=raw[n,'base'],raw[n,'cand']
  if c['wall']-b['wall']>5 or b['status']!=c['status'] or c['killed'] or c['rc']!=0 or c['status'] is None or bycsv[n]['cand_class'] in ['wrong','error']:needed.add(n)
  if b['nodes'] is not None and c['nodes'] is not None and c['nodes']>b['nodes']:needed.add(n)
 for r in read_rows(OUT/'final-quality-any-limit.csv'):
  if 'worse' in (r['incumbent_change'],r['bound_change']):needed.add(r['instance'])
 assert needed<=union
 assert len(read_rows(OUT/'all-raw-missing-markers.csv'))==3218 and len(read_rows(OUT/'all-status-node-LP-markers.csv'))==1609
 assert len(read_rows(OUT/'paired-limit-quality-all.csv'))==800 and len(read_rows(OUT/'final-quality-any-limit.csv'))==804
 assert len(read_rows(OUT/'uncapped-wall-increases-over5s.csv'))==6 and not metrics['full1609']['raw']['strict_large_slowdown_names'] and not metrics['full1609']['csv']['strict_large_slowdown_names']
 assert all(not any('lp' in k.lower() or 'activation' in k.lower() for k in r) for r in raw.values())
 local=read_json(OUT/'local-qualification-counters.json');assert len(local['controls'])==12 and local['activation_counts']['accepted']==local['activation_counts']['applied']==1 and local['activation_counts']['workleft']==961878
 contract=read_json(OUT/'harness-contract.json');assert contract['cache_key']['parse']==2 and contract['cache_key_prefix']=='65f85fdfa75de5ed' and contract['recorded_recipe']=='ec76801e5129' and contract['local_lock_context_recipe']=='3f62bdc1da4b' and not contract['local_context_recipe_matches_recorded']
 for f in ['intake-report.md','fresh-data-review-brief.md','all-adverse-register.md']:assert 'PRELIMINARY / UNACCEPTED' in (ROOT/'preparation'/f).read_text()
 result={'status':'VERIFIED_PRELIMINARY_UNACCEPTED','original_five_unchanged':True,'csv_instances':1609,'raw_records':3218,'report_replay_original_byte_matches':3,'BASE_original_line_identity_records':1609,'prospective_fixtures':9,'paired_limit_quality_rows':800,'any_limit_quality_rows':804,'adverse_union_rows':331,'native_LP_activation_absence_explicit':True,'official_DATA_vote':False,'runtime_dependency_closure_attested':False}
 if sealed:
  manifest=read_json(ROOT/'preparation/preparation-manifest.json');expected={e['relative_path'] for e in manifest['files']};actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}-set(manifest['excluded_to_avoid_self_reference']);assert actual==expected,(sorted(actual-expected),sorted(expected-actual))
  for e in manifest['files']:
   f=ROOT/e['relative_path'];assert binding(f)['sha256']==e['sha256'] and binding(f)['bytes']==e['bytes'],f
  receipt=read_json(ROOT/'preparation/receipt.json');assert receipt['manifest']==binding(ROOT/'preparation/preparation-manifest.json') and receipt['original_five']==freeze and not any(receipt['authority'].values())
  result['manifest_files_verified']=len(manifest['files']);result['manifest_sha256']=receipt['manifest']['sha256'];result['receipt_sha256']=binding(ROOT/'preparation/receipt.json')['sha256']
 return result
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--unsealed',action='store_true');args=parser.parse_args();print(json.dumps(verify(not args.unsealed),indent=2))
