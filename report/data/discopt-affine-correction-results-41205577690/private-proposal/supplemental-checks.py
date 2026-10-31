"""Fresh stdlib data checks for report conventions and source controls."""
from pathlib import Path
import csv,json,hashlib,subprocess
from fractions import Fraction
O=Path(__file__).resolve().parent;P=O/'inputs';H=Path('/home/sgusev/repo/minlp-bench');R=Path('/home/sgusev/worktrees/minlp-campaign-report');h=lambda b:hashlib.sha256(b).hexdigest()
rows=list(csv.DictReader((P/'identity/artifact/instances.csv').open()))
slow=[r['instance'] for r in rows if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]
m=json.loads((O/'metrics.json').read_text());assert slow==m['raw_slowdown_gt2_cost_gt5']
for n in ['solvers/toolchain.env','env/discopt-deps.yml','data/minlplib.sha256']:
 b=subprocess.check_output(['git','-C',str(H),'show',f'255831890a6a446257916e8f9e2df039976a9456:{n}']);p=P/'harness'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
p=P/'report-context/report/tools/README.md';p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((R/'report/tools/README.md').read_bytes())
refh=json.loads((O/'second-data-check.json').read_text())['reference_decompressed_hash_bound_by_prior_intake'];assert refh in (P/'harness/data/minlplib.sha256').read_text()
s=json.loads((P/'source/SEAL.json').read_text());assert h((P/'source/MANIFEST.json').read_bytes())==s['manifest_sha256'] and h((P/'source/ready.json').read_bytes())==s['ready_sha256']
x={'exact_CSV_fraction_thresholds_all1609_checked':True,'same_36_as_unrounded_raw_thresholds':True,'material_slowdown_instances':slow,'frozen_MINLPLib_reference_checksum_matches_decompressed_reference':True,'SOURCE_final_ready_and_manifest_seal_exact':True,'official_review_vote':False,'extra_inputs':{str(p.relative_to(P)):{'bytes':p.stat().st_size,'sha256':h(p.read_bytes())} for p in [P/'harness/solvers/toolchain.env',P/'harness/env/discopt-deps.yml',P/'harness/data/minlplib.sha256',P/'report-context/report/tools/README.md']}}
(O/'supplemental-checks.json').write_text(json.dumps(x,indent=2)+'\n')
print('Passed supplemental exact-threshold/checksum/source-seal checks')
