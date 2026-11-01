from reader import *
# Explicitly bind the installed preview PDF opened by the independent PDF tools.
b=read(O/'energy-report-preview-01/pass-02/wrapper.pdf')
save('preview-fingerprint.json',{'path':str(O/'energy-report-preview-01/pass-02/wrapper.pdf'),'sha256':sha(b),'bytes':len(b),'pages':17,'advice_visually_reviewed':[16,17]})
# Last local read-only guards; parent remains sole writer until handback.
assert command('seal-R-head',['git','rev-parse','HEAD'])==read(D/'entry-head/stdout')
assert command('seal-R-status',['git','status','--porcelain=v1','--untracked-files=all'])==read(D/'entry-status/stdout')
assert command('seal-R-staged',['git','diff','--cached','--name-only','-z'])==b''
assert command('seal-H-head',['git','rev-parse','HEAD'],H).decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
assert command('seal-H-status',['git','status','--porcelain=v1','--untracked-files=all'],H)==b''
lines=(D/'reader-attempts.jsonl').read_text().splitlines();bindings={}
for line in lines:
 v=json.loads(line)
 if v.get('result')=='success' and 'read' in v and not Path(v['read']).is_relative_to(D):
  sp={'sha256':v['sha256'],'bytes':v['bytes']};assert v['read'] not in bindings or bindings[v['read']]==sp;bindings[v['read']]=sp
for name,sp in bindings.items():
 b=Path(name).read_bytes();assert sha(b)==sp['sha256'] and len(b)==sp['bytes'],name
save('INPUT-MANIFEST-final.json',{'schema':1,'files':bindings,'count':len(bindings),'all_rehashed_before_seal':True,'scope':'Every externally logged read, including explicitly bound PDF-tool inputs; full original scientific dependency coverage is reused, not re-voted.'})
# Confirm all476 protected bindings are included in this final input audit.
prot=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_bytes())['files']
assert len(prot)==476
for name,h in prot.items():assert bindings[str(R/name)]['sha256']==h
# Retain first receipt and review text before final input-count update.
(D/'receipt-initial.json').write_bytes((D/'receipt.json').read_bytes())
r=json.loads((D/'receipt.json').read_bytes());r['terminal_external_input_count']=len(bindings);r['final_input_manifest']='INPUT-MANIFEST-final.json';r['terminal_seal_check_UTC']=datetime.datetime.now(datetime.timezone.utc).isoformat();r['protection']['external_inputs_rehashed']=len(bindings);r['protection']['preview_PDF_added_to_final_binding']=True
(D/'receipt.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
s=(D/'review.md').read_text();(D/'review-draft-02.md').write_text(s);s=s.replace('rehash 4,150 actually read external files','rehash '+format(len(bindings),',')+' actually read external files').replace('INPUT-MANIFEST.json, exhaustive','INPUT-MANIFEST-final.json, exhaustive');(D/'review.md').write_text(s)
# Every output member is immutable from this point; no open command writes here.
# This sealing program was saved before execution and its stdout is intentionally empty.
files={}
for p in sorted(D.rglob('*')):
 assert not p.is_symlink(),p
 if p.is_file() and p.name not in ['MANIFEST.json','SHA256SUMS','SEAL.json']:
  b=p.read_bytes();files[str(p.relative_to(D))]={'sha256':sha(b),'bytes':len(b)}
manifest={'schema':1,'root':str(D),'verdict':'PASS','unconditional':True,'complete_assigned_scope':True,'files':files,'count':len(files),'bytes':sum(s['bytes'] for s in files.values()),'rule':'Every regular file recursively except terminal MANIFEST.json, SHA256SUMS and SEAL.json. Includes every saved attempt, failure, corrected successor, draft, render and command receipt. No cleanup.'}
(D/'MANIFEST.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
checksums=''.join(sp['sha256']+'  '+n+'\n' for n,sp in files.items())+sha((D/'MANIFEST.json').read_bytes())+'  MANIFEST.json\n';(D/'SHA256SUMS').write_text(checksums)
seal={'schema':1,'status':'SEALED','verdict':'PASS','unconditional':True,'complete_assigned_scope':True,'findings':[],'objections':[],'sealed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'bindings':{n:{'sha256':sha((D/n).read_bytes()),'bytes':(D/n).stat().st_size} for n in ['MANIFEST.json','SHA256SUMS','review.md','receipt.json','INPUT-MANIFEST-final.json']},'payload_files':len(files),'payload_bytes':manifest['bytes'],'cycle_free':True,'private_until_parent_capture':True,'stop':'STOP SEALED; no further output writes, subject changes, cleanup, network or workflow action.'}
(D/'SEAL.json').write_text(json.dumps(seal,indent=2,sort_keys=True)+'\n')
assert set(files)=={str(p.relative_to(D)) for p in D.rglob('*') if p.is_file()}-{'MANIFEST.json','SHA256SUMS','SEAL.json'}
for name,sp in files.items():
 b=(D/name).read_bytes();assert sha(b)==sp['sha256'] and len(b)==sp['bytes'],name
for n,sp in seal['bindings'].items():assert sha((D/n).read_bytes())==sp['sha256']
# No stdout/stderr files are created for this command, so the seal has no open-output race.
print(json.dumps({'verdict':'PASS','sealed':True,'manifest_files':len(files),'input_files':len(bindings),'seal_sha256':sha((D/'SEAL.json').read_bytes()),'review_sha256':sha((D/'review.md').read_bytes()),'output':str(D)}))
