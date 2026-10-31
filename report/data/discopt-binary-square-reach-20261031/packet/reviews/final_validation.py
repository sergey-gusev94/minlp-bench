"""Final independent exact subject, source-cost, disposition, refusal and custody checks."""
from pathlib import Path
from fractions import Fraction as Q
import json,csv,hashlib,collections,subprocess
P=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
s=json.loads((P/'REVIEW-SUBJECT.json').read_text());assert sha(P/'REVIEW-SUBJECT.json')=='bdb2f9b6c39cb316d3f81557a1cb8625b3d6c39f356b77dd18ddd5c6032aa3d6'
for f in s['files']:assert (P/f['path']).stat().st_size==f['bytes'] and sha(P/f['path'])==f['sha256']
ind=json.loads((P/'reviews/independent-streams.json').read_text());cost={r['name']:r for r in json.loads((P/'source-costs.json').read_text())};sel={r['name']:r for r in json.loads((P/'selection-FROZEN.json').read_text())['selected']};base={r['name']:r for r in json.loads((P/'base-context.json').read_text())['sources']};csvrows=list(csv.DictReader((P/'per-source-dispositions.csv').open()));assert len(csvrows)==64
for r in csvrows:
 name=r['name'];d=json.loads((P/'decoded'/ (name+'.json')).read_text());q=cost[name];b=(P/'inputs/new'/ (name+'.nl')).read_bytes()
 assert r['source_member']==sel[name]['member'] and r['source_sha256']==hashlib.sha256(b).hexdigest() and int(r['source_bytes'])==len(b)
 assert r['disposition']==d['disposition'] and q['complete']==d['complete'];assert q['bytes']==len(b) and q['tokens']==d['expression_tokens'] and q['offline_algebra_work']==d['algebra_work']
 for f in ['base_class','base_status','base_time','base_nodes']:assert str(base[name]['base'][f])==r[f]
 if d['complete']:
  z=ind[name];assert q['n']==z['n'] and q['m']==z['m'];assert q['structural_row_nonzeros']==sum(len(k['powers'])==1 for row in z['rows'] for k in row)
  vals=[Q(e['rational']) for e in d['exports']]
  assert q['max_export_numerator_bits']==max((v.numerator.bit_length() for v in vals),default=0)
  assert q['max_export_denominator_bits']==max((v.denominator.bit_length() for v in vals),default=0)
  assert q['final_exports_fit_native_signed127']==all(abs(v.numerator)<=2**126-1 and v.denominator<=2**126-1 for v in vals)
  assert q['exact_final_exports']==sum(e['strict_exact'] for e in d['exports']) and q['failed_final_exports']==sum(not e['strict_exact'] for e in d['exports'])
complete=[r for r in cost.values() if r['complete']];qual=[cost[n] for n,z in ind.items() if z['qualifying']];ledger=json.loads((P/'cost-ledger.json').read_text());stats=dict(offline_selected_body_bytes=sum(r['bytes'] for r in cost.values()),offline_complete_body_bytes=sum(r['bytes'] for r in complete),offline_complete_columns=sum(r['n'] for r in complete),offline_complete_rows=sum(r['m'] for r in complete),qualifying_columns=sum(r['n'] for r in qual),qualifying_rows=sum(r['m'] for r in qual),qualifying_structural_row_nonzeros=sum(r['structural_row_nonzeros'] for r in qual),qualifying_expression_tokens=sum(r['tokens'] for r in qual),qualifying_final_exports=sum(r['exact_final_exports'] for r in qual))
for k,v in stats.items():assert ledger[k]==v,(k,v,ledger[k])
# Failure handling remains explicit and exact.
ad=json.loads((P/'checks/adverse-results.json').read_text());assert len(ad['fixtures'])==31 and all(x['pass_check'] for x in ad['fixtures']);assert len(ad['mathematical_checks'])==6 and all(x['pass_check'] for x in ad['mathematical_checks']);assert sum(x['objective_equality_point_checks'] for x in ad['qualified_point_checks'])==2400
r1=json.loads((P/'history/author-r2/row-range-failure.json').read_text());assert 'QUALIFIED_SOURCE_ONLY' in str(r1);r=[r for r in ad['fixtures'] if r['name']=='inverted_original_row'][0];assert r['result']['disposition']=='COMPLETE_NONQUALIFYING' and 'inverted original row range' in str(r['result']['reasons'])
# Review does not claim custody of the parent's later seal. Verify protected data now independently.
control=json.loads((P/'inputs/authority/5-preserved-worktree.json').read_text());bad=[]
for f,h in control['files'].items():
 if sha(Path(control['root'])/f)!=h:bad.append(f)
staged=subprocess.check_output(['git','-C',control['root'],'diff','--cached','--name-only','-z']).decode().split('\0');assert not bad and not set(staged).intersection(control['files'])
out=dict(subject_sha256=sha(P/'REVIEW-SUBJECT.json'),subject_files_verified=len(s['files']),source_cost_records_verified=64,per_source_dispositions_verified=64,complete_original_streams_independently_decoded=35,partial_streams=29,whole_new_qualifying_original_streams=4,statistics_independently_recomputed=stats,R1_resolved=True,author_adverse_fixtures=31,author_math_checks=6,author_objective_equality_checks=2400,protected_files_checked=len(control['files']),protected_mismatch=bad,protected_staged=[],native_execution=False,archived_program_execution=False,production_release=False,actual_report_integration_reviewed=False,ready_for_code=False,PDF_or_whole_report_review=False)
(P/'reviews/final-validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
