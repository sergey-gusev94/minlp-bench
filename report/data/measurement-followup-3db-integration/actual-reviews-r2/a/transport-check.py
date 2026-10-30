from pathlib import Path
import json,gzip,hashlib,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();results={}
def check(c,s):
 if not c:raise ValueError(s)
for file in ['im08-bt02-bt10-theory/transport-inventory.json','ot05-calibration/transport-inventory.json','im02-compact-threshold-followup/transport.json','measurement-followup-3db-integration/review-history-r1/transport.json']:
 d=json.loads((R/'report/data'/file).read_text());rs=d.get('files',d.get('records'));kinds=collections.Counter()
 for i,rec in enumerate(rs):
  dest=rec.get('destination',rec.get('transport_path',rec.get('published_path')))
  if dest:
   b=(R/dest).read_bytes();enc=rec.get('encoded_sha256',rec.get('transport_sha256',rec.get('stored_sha256',rec.get('sha256'))));check(enc==H(b),f'{file} stored {i}');s=gzip.decompress(b) if rec.get('encoding')=='gzip' or rec.get('transport')=='gzip' or dest.endswith('.gz') and rec.get('method')!='exact copy' else b
   expected=rec.get('source_sha256',rec.get('original_sha256',rec.get('sha256')));check(H(s)==expected,f'{file} decoded {i}');kinds['file']+=1
  else:
   ref=rec['reference'];b=subprocess.check_output(['git','-C',ref['repository'],'show',ref['commit']+':'+ref['path']]);s=gzip.decompress(b) if ref.get('encoding')=='gzip' else b;check(H(s)==rec['sha256'],f'{file} Git {i}');kinds['immutable Git']+=1
 results[file]={'entries':len(rs),'methods':dict(kinds),'mismatches':[]}
# A1 exact preimage, two changes, all family/source bindings and tranche IDs.
base=R/'report/data/measurement-followup-3db-integration';old=json.loads((base/'review-history-r1/work-remaining.pre-A1.json').read_text());new=json.loads((base/'work-remaining.json').read_text());changes=[k for k in old if old[k]!=new[k]];check(set(changes)=={'accepted_first_admissions','not_a_PR_commitment'},'only two A1 edits');tr=json.loads((R/'report/data/measured-topic-extension/tranche.json').read_text());check(new['accepted_first_admissions']==[x['feature'] for x in tr['admissions']],'adopted IDs');fs=new['families'];check(len(fs)==45 and len({f['family'] for f in fs})==45 and sum(f['full_report_theory_packet'] for f in fs)==25,'family counts');cs=collections.Counter()
for f in fs:
 for solver,status in f['ports'].items():cs[solver,status]+=1
 if 'report_leaf' in f:check(H((R/f['report_leaf']['path']).read_bytes())==f['report_leaf']['sha256'],'family leaf')
results['A1']={'changes':changes,'accepted':new['accepted_first_admissions'],'not_a_PR_commitment':new['not_a_PR_commitment'],'per_solver':{str(k):v for k,v in cs.items()}}
# OT05 source slice and namespaced compiled references.
body=(R/'report/chapters/evidence/ot05-calibration-body.tex').read_bytes();src=(R/'report/data/ot05-calibration/packet/report.tex').read_bytes();check(body==src[420:40118] and len(body)==39698,'OT05 exact slice');aux=(R/'report/chapters/ot05-calibration.aux').read_text() if (R/'report/chapters/ot05-calibration.aux').exists() else (R/'report/main.aux').read_text();refs={}
import re
for name in ['model','B','expand','G']:
 m=re.search(r'\\newlabel\{ot05-calibration:'+name+r'\}\{\{([^}]+)',aux);check(m is not None,'OT05 label '+name);refs[name]=m.group(1)
results['OT05_layout']={'body_exact':True,'refs':refs,'aligns':body.count(b'\\begin{align}'),'forbidden_layout_environments':sum(body.count(b'\\begin{'+x+b'}') for x in [b'array',b'cases',b'matrix'])}
(O/'transport-check.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
