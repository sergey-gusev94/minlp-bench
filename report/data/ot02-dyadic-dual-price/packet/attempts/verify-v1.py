"""Read-only custody verifier. Does not execute native tools or historical code."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 m=json.loads((P/'payload-manifest.json').read_text())
 for f,z in m['files'].items():assert sha(P/f)==z['sha256'] and (P/f).stat().st_size==z['bytes'],f
 for z in json.loads((P/'input-manifest.json').read_text()):assert sha(z['path'])==z['sha256']==sha(P/z['copy']),z['path']
 for p,h in json.loads((P/'antecedent-custody.json').read_text())['files'].items():assert sha(p)==h,p
 pr=json.loads((P/'provenance.json').read_text())
 for p,h in pr['build_inputs'].items():assert sha(p)==h,p
 for p,h in json.loads((P/'runtime-library-hashes.json').read_text())['libraries'].items():assert sha(p)==h,p
 assert sum(any(str(a).endswith('/capture') for a in z['argv']) for z in json.loads((P/'commands.json').read_text()))==1
 c=json.loads((P/'checks.json').read_text());assert c['source']['native_matches_every_Fraction_shadow']
 assert (P/'raw/source-native-3.log').read_bytes().startswith((P/'source.shadow').read_bytes())
 ready=P/'ready.json'
 if ready.exists():
  r=json.loads(ready.read_text());assert r['payload_manifest_sha256']==sha(P/'payload-manifest.json') and r['ready_for_code'] is False
  for rv in r['review_receipts']:
   assert sha(P/rv['path'])==rv['sha256'];d=json.loads((P/rv['path']).read_text());assert d['payload_manifest_sha256']==r['payload_manifest_sha256'] and d['verdict']=='PASS_DIAGNOSTIC_ONLY'
 print('PASS exact payload/input/original-packet/build/library custody; one original-read; no solver run')
if __name__=='__main__':main()
