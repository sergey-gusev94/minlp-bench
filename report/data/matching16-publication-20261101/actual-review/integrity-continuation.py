from readlib import *
import difflib
a=js(B/'ROOT-next-native-owner-and-completed-data-20261101/four-private-normalizations-13-16/build-03/16-matching-certificate/APPLICATION.json')
c=js(Path(a['canonical_create_map']['path'])); checks=js(O/'matching16-application-01/prepared.json')
diff=read(D/'source-pins.diff').decode()
changed=[l for l in diff.splitlines() if l[:1] in '+-' and not l.startswith(('+++','---'))]
assert len(changed)==4
assert changed[0]=="-HISTORY_SHA256 = 'da6eaa1f73ccc785cd7ef36b5b4968d0eff7be7bb94a57572b118c22e84dba3d'"
assert changed[1]=="+HISTORY_SHA256 = '86c9d4aae094a14a31b1860f6130594f2f8083a8aaa52c51a74c88583b25e9e2'"
assert changed[2]=="-    'sha256': 'd02dfce095a634873e6359d593058877d471e225be1078c218222c9673edd78e',"
assert changed[3]=="+    'sha256': '41fe7fc4623bc2b2e6bef6ad9063176c274f63f6e5526da59088ccfb04f34239',"
# Stable loader caller, original registries/rules and current source map.
stable=['report/tools/test_legacy_admission.py','report/tools/measured_extension.py','report/tools/check_topic_report.py','report/tools/decision_impact_table.py','report/data/current-source-chapters.json','report/data/tranche.json']
for rel in stable:
 if (R/rel).exists():
  q=run('stable-'+Path(rel).name,['git','-C',R,'show','HEAD:'+rel]);assert q.returncode==0 and q.stdout==read(R/rel)
assert sha(read(R/'report/tools/test_legacy_admission.py'))=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'
new=js(D/'loader-projection.json');old=js(O/'commands/diagonal15-real-loader/stdout')
assert new['matrix'][:-1]==old['matrix'] and len(old['matrix'])==84
assert new['ledger'][:-1]==old['ledger'] and len(old['ledger'])==97
assert read(R/'report/decisions.csv').startswith(read(O/'matching16-application-01/preimages/report/decisions.csv'))
for k in ['current_sources','current_decisions']:
 assert {n:v for n,v in new[k].items() if n!='scip-matching-certificate'}=={n:v for n,v in old[k].items() if n!='scip-matching-certificate'}
assert old['baseline_events']==new['baseline_events']==2
assert js(R/'report/data/campaign-decisions/measured-decisions.json')==new['matrix']
protect=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'));assert len(protect['files'])==476
for rel,h in protect['files'].items():assert sha(read(R/rel))==h
q=run('protected-index',['git','-C',R,'diff','--cached','--name-only','-z','--',*protect['files']]);assert q.returncode==0 and not q.stdout
save('application-and-preservation.json',{'checks':checks,'canonical_creates':len(c['files']),'report_creates':9,'prior_matrix_objects':84,'prior_ledger_objects':97,'ledger_byte_prefix':True,'other50_source_and_advice_selections':True,'source_map_count':51,'baseline_events':2,'protected_exact_unstaged':476,'initial_absence_scope':'Historical initial absence verified by journals, static guard code and HEAD tree; current lstat/ancestor guards independently verified. No retrospective claim of personally observing pre-install state.'})
print('application/preservation complete')
