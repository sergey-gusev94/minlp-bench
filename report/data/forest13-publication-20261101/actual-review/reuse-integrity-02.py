from pathlib import Path
import json,hashlib,subprocess,os
D=Path(__file__).parent;O=D.parent;F=O.parents[2];R=Path('/home/sgusev/worktrees/minlp-campaign-report')
inputs={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def js(p):return json.loads(read(p))
def write(n,x):
 with (D/n).open('x') as f:json.dump(x,f,indent=2);f.write('\n')
reuse=[]
for root,expected,count in [(F/'ROOT-four-admissions-and-two-reports-intake-20261101/four-admissions-admin-review','f3ba33b253bbc5e971fc17e4a0869a06d5b0dab03b6a4cda6ae5c4eb8216200e',16883),(O/'review-forest-01','408762fdf17ae768f135ffcec02782b2be4f33bef83c1cd6e32c0ebc16a62f4e',206)]:
 m=js(root/'MANIFEST.json');assert sha(read(root/'MANIFEST.json'))==expected
 assert len(m['files'])==count
 for n,x in m['files'].items():
  b=read(root/n);assert sha(b)==x['sha256'] and len(b)==x['bytes'],n
 seal=js(root/'SEAL.json');assert (seal['manifest']['sha256'] if 'manifest' in seal else seal['manifest_sha256'])==expected
 for n in ['review.md','receipt.json']:
  b=read(root/n)
  if n.replace('.md','').replace('.json','')+'_sha256' in seal:assert sha(b)==seal[n.split('.')[0]+'_sha256']
 # The review is reused as scoped evidence; no original science or admin vote is redone.
 reuse.append({'root':str(root),'manifest_sha256':expected,'members':count,'payload_bytes':sum(x['bytes'] for x in m['files'].values()),'all_members_exact':True,'reused_verdict':js(root/'receipt.json')['verdict']})
readbacks={}
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
for n,num in [('twelfth',31),('forest',32),('energy',33)]:
 x=js(O/f'commands/{n}-readback/stdout');assert x['state']=='MERGED' and x['url'].endswith('/'+str(num))
 r=subprocess.run(['git','--no-optional-locks','-C',str(R),'merge-base','--is-ancestor',x['mergeCommit']['oid'],'HEAD'],env=env,capture_output=True);assert r.returncode==0
 readbacks[n]=x
energy=F/'ROOT-review-adoptions-20261101-v2/ROOT-finite-energy-cover-decision.json';b=read(energy);assert sha(b)=='dc1783347a6bb82df4f95005d625ce58f55ad8285648e274f1d48cdbe6bddaeb';assert 'borderline status' in json.loads(b)['reason']
for n in ['forest13-owned.json','forest13-preservation.json','forest13-placement-repair-01/incident.json','commands/forest13-real-loader/command.json','commands/forest13-real-loader/stderr','commands/forest13-real-loader/stdout','commands/forest13-real-loader/result.json','commands/forest13-real-loader-02/command.json','commands/forest13-real-loader-02/stdout','commands/forest13-real-loader-02/stderr','commands/forest13-real-loader-02/result.json','commands/forest13-overview/command.json','commands/forest13-overview/stderr','commands/forest13-overview/stdout','commands/forest13-overview/result.json','administrative-incidents-02.json','continuation-reader-disclosures-01.json','accidental-placeholder-remediation.json','accidental-placeholder-recovery.bin','accidental-placeholder-02-before.json','accidental-placeholder-02-remediation.json','accidental-placeholder-02-recovery.bin']:
 read(O/n)
assert read(O/'accidental-placeholder-recovery.bin')==read(O/'accidental-placeholder-02-recovery.bin')==b'placeholder\n'
assert not Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261101-placeholder').exists()
assert not Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261131-placeholder').exists()
write('reuse-integrity.json',{'reused':reuse,'local_retained_PR_readbacks':readbacks,'no_new_network':True,'future_energy_adapter_fact_exact_ROOT_authority':True,'two_placeholders_recovered_exact_and_absent':True,'strict_parent_permissions_zero_deletion_net_storage_saving_not_certified':True})
write('inputs-reuse.json',inputs)
print(json.dumps({'reuse_integrity':'PASS','manifested_outputs_verified':16883+206,'no_new_scientific_admin_vote':True}))
