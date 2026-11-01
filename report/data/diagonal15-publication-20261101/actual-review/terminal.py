from reviewlib import *
# Final guards compare the live parent-owned subject and all read external evidence.
for n,cmd,cwd in [('terminal-R-head',['git','rev-parse','HEAD'],R),('terminal-R-index',['git','diff','--cached','--name-only'],R),('terminal-R-status',['git','status','--porcelain=v1','-uall'],R),('terminal-H-head',['git','rev-parse','HEAD'],Path('/home/sgusev/repo/minlp-bench')),('terminal-H-status',['git','status','--porcelain=v1','-uall'],Path('/home/sgusev/repo/minlp-bench'))]:
 r=run(n,cmd,cwd);assert r.returncode==0
 entry=n.replace('terminal','entry');assert r.stdout==(D/'commands'/entry/'stdout').read_bytes(),n
files={};inconsistent=[]
for line in (D/'input-reads.jsonl').read_text().splitlines():
 v=json.loads(line);p=Path(v['path'])
 if p.is_relative_to(D):continue
 if str(p) in files and files[str(p)]!=v:inconsistent.append(str(p))
 files[str(p)]=v
assert not inconsistent,inconsistent
mismatch=[]
for name,v in files.items():
 b=Path(name).read_bytes()
 if len(b)!=v['bytes'] or hashlib.sha256(b).hexdigest()!=v['sha256']:mismatch.append(name)
assert not mismatch,mismatch
dump('INPUT_MANIFEST.json',{'schema':1,'scope':'All regular external files read and hashed in the logged fresh readers; no own-output self cycle','files':files,'exact_at_terminal':True})
for n,h in load(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files'].items():assert hashlib.sha256(record(R/n)).hexdigest()==h
# Verify exact inventory of the sealed input packets without importing their programs.
packets=[P]+[O/n for n in ['review-forest13-01','review-forest13-gates-closure-01','review-energy14-01','review-energy14-R1-R2-closure-01']]+[F/'ROOT-four-admissions-and-two-reports-intake-20261101/four-admissions-admin-review']
membership=[]
for base in packets:
 expected=set(load(base/'MANIFEST.json')['files']);actual={str(p.relative_to(base)) for p in base.rglob('*') if p.is_file() and p.name not in []}
 exclude={'MANIFEST.json','SEAL.json' if (base/'SEAL.json').exists() else 'SEAL.sha256'}
 assert actual-exclude==expected,(str(base),sorted((actual-exclude)^expected)[:10])
 membership.append({'path':str(base),'members':len(expected),'exact_membership':True})
dump('terminal-guards.json',{'same_HEAD':'bb18ed49a6af3876c3f5431dd4aaa940300966bd','same_R_status':True,'empty_index':True,'all476_exact_unstaged':True,'H_clean_at':'255831890a6a446257916e8f9e2df039976a9456','external_regular_inputs':len(files),'external_input_mismatches':mismatch,'packet_membership':membership,'GIT_overrides_removed':True,'optional_locks':'0','R_mutations':0,'reviewer_deletions':0,'reviewer_freed_bytes':0})
print('PASS terminal guards:',len(files),'external input hashes exact; same R HEAD/status;476exact/unstaged; Hclean; sealed input inventories exact')
