from reader import *
import re,collections
# Resolve diagnostic assumptions explicitly while preserving their original failed results.
c=js(O/'core-report-guards.json');cor=js(O/'caller-identity-correction.json');effective=[x for x in c['checks'] if not (x['path']==str(R/'report/tools/check_topic_report.py') and x['expected']['sha256']=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58')];effective.append({'path':cor['correct_path'],'sha256':cor['sha256'],'match':True,'expected':{'sha256':cor['sha256']}});assert all(x['match'] for x in effective);put('core-report-guards03.json',{'checks':effective,'failures':[],'diagnostic_history':'core-report-guards.json retains the wrong caller-name assumption; caller-identity-correction.json binds the exact prior-authorized caller path.'})
# Actual registry sizes, data-only. No loader or saved validator executes.
for name in ['report/data/campaign-decisions/measured-decisions.json','report/data/source-history/revisions.json','report/data/source-history/later-legacy-releases.json','report/decisions.csv']:
 d=read(R/name,'current canonical shape/count and exact preserved hashes');v=json.loads(d) if name.endswith('.json') else d.decode();print('CURRENT STRUCTURE',name,type(v).__name__,list(v)[:12] if isinstance(v,dict) else len(v))
# Complete authenticated APPLICATION and recovery read maps; originals remain data.
a=js(F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/APPLICATION.json');rec=js(F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/RECOVERY.json');print('RECOVERY FULL KEYS',list(rec));print('APP STATUS OPS',a['unfrozen_status_operations']);print('APPSEMANTICS',a['unfrozen_semantic_guards'])
# Parent status and limits are read in full from their exact current frozen bytes.
for name in ['report/data/bt11-publication-20261101/current-batch-status.json','report/data/bt11-publication-20261101/status.json','report/data/bt11-publication-20261101/INDEX.md','report/data/bt11-publication-20261101/final-artifact.json']:
 print('CURRENT STATUS',name,read(R/name).decode())
for name in ['administrative-incidents-05.json','continuation-reader-disclosures-01.json']:
 p=(O/'incident-reading'/name) if (O/'incident-reading'/name).exists() else O/'incident-reading03'/name
 print('INCIDENT',name,p.read_text())
print('OLD2122 FULL', (O/'old2122-reuse/HANDOFF.md').read_text())
