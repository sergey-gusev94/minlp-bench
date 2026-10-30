#!/usr/bin/env python3
"""Targeted immutable-input, source and math checks. Never invokes a solver."""
from pathlib import Path
import argparse, hashlib, json, subprocess, sys
P=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify_content():
 m=json.loads((P/'CONTENT-MANIFEST.json').read_text())
 for x in m['files']:
  f=P/x['path'];assert f.is_file(),x['path'];assert sha(f)==x['sha256'],x['path'];assert f.stat().st_size==x['bytes'],x['path']
 # No unbound theory/checker can be added alongside the reviewed packet.
 expected={x['path'] for x in m['files']}
 actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file() and not str(f.relative_to(P)).startswith('reviews/') and f.name not in {'CONTENT-MANIFEST.json','SEAL.json'} and '__pycache__' not in f.parts}
 assert actual==expected,('unbound files',actual-expected,'missing',expected-actual)
 return m

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--record',action='store_true');ap.add_argument('--sealed',action='store_true');args=ap.parse_args()
 if (P/'CONTENT-MANIFEST.json').exists():verify_content()
 a=json.loads((P/'input-manifest.json').read_text())
 for x in a['files']:assert sha(P/x['copy'])==x['sha256'],x['copy']
 s=json.loads((P/'source-gate/source-manifest.json').read_text())
 for x in s['files']:assert sha(P/'source-gate'/x['path'])==x['sha256'],x['path']
 cmds=['math/check_math.py','improvements/check_sparse.py','source-gate/check_source.py','replay_antecedents.py']
 for c in cmds:
  r=subprocess.run([sys.executable,'-B',str(P/c)],cwd=P,text=True,capture_output=True)
  assert r.returncode==0,(c,r.stdout,r.stderr)
  print(c+': PASS')
 m=json.loads((P/'source-gate/full-source-map.json').read_text())
 assert m['all_rows_exactly_matched']==1234 and len(m['blocks'])==12 and len(m['variable_map_zero_based'])==996
 assert len(m['gms_equation_to_nl_row_zero_based'])==1234
 text=(P/'report-ready.tex').read_text();dev=(P/'development.md').read_text()
 for x in ['8740242d1688072bd9b444cc106a5b2370ccad86','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf']:
  assert x in text and x in dev
 state=json.loads((P/'STATUS.json').read_text());assert state['ready_for_code'] is False and state['decision']=='DEFER_SOURCE_COST_EFFICACY'
 result=dict(status='PASS',captured_note_context_inputs=len(a['files']),captured_native_source_inputs=len(s['files']),standalone_check_commands=cmds,source_blocks=12,native_implementation='NOT STARTED',measurement='NOT STARTED',solver_runs=0,builds=0,shared_report_edits=0)
 if args.record:
  assert not (P/'CONTENT-MANIFEST.json').exists(),'Cannot record into frozen content'
  (P/'checks-summary.json').write_text(json.dumps(result,indent=2)+'\n')
 if (P/'CONTENT-MANIFEST.json').exists():verify_content()
 if args.sealed:
  seal=json.loads((P/'SEAL.json').read_text());mh=sha(P/'CONTENT-MANIFEST.json');assert seal['content_manifest_sha256']==mh
  reviews=[]
  for x in seal['reviews']:
   f=P/x['path'];assert sha(f)==x['sha256'],x['path'];r=json.loads(f.read_text());assert r['content_manifest_sha256']==mh and r['verdict']=='PASS' and r['whole_packet'] is True
   reviews.append(r)
  assert len(reviews)>=2 and len({r['reviewer'] for r in reviews})==len(reviews)
  assert any('gpt-6.1-sol' in r['model'] for r in reviews)
  assert seal['ready_for_code'] is False and seal['decision']==state['decision']
  print('Final seal and independent whole-review hash bindings: PASS')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
