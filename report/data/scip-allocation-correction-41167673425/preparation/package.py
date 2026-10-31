"""New stdlib private packaging. Generates a guarded plan; never applies it."""
from pathlib import Path
import collections,gzip,hashlib,json,os,shutil,stat
O=Path(__file__).resolve().parent;P=O/'proposed';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=P/'report/data/scip-allocation-correction-41167673425'
h=lambda b:hashlib.sha256(b).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
raw=D/'intake/inputs/J/extracted/bench-41167673425'
for name in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
 q=D/'41167673425'/name;q.parent.mkdir(exist_ok=True);shutil.copy2(raw/name,q)
# Exact additive main include; only these two existing files may change.
main=R/'report/main.tex';before=main.read_bytes();assert before==(D/'report-context/main.tex').read_bytes()
include=b'\\include{chapters/scip-correction-results-41167673425}\n\n'
assert before.count(b'\\appendix\n')==1 and include not in before
after=before.replace(b'\\appendix\n',include+b'\\appendix\n');(P/'report/main.tex').write_bytes(after)
owner=Path('report/chapters/evidence/shared-core-correction-progress-20261031.tex');old=(R/owner).read_bytes();assert old==(D/'report-context'/owner.name).read_bytes()
append=r'''

\paragraph{Later SCIP completion evidence, still unaccepted.}
The dated dispatch observation and all qualification boundaries above remain
unchanged. The later complete comparison for run \texttt{41167673425} is in
Chapter~\ref{chap:scip-correction-results-41167673425}. It retains every pair,
wrong/error case and adverse change, including the added candidate hard kill.
That private proposal supplies no official DATA acceptance, speed or causal
claim, baseline authorization or feature release. Both holds remain.
'''.encode()
(P/owner).write_bytes(old+append);assert (P/owner).read_bytes().startswith(old)
(O/'component/append-only.tex').write_bytes(append)
# Preserve every own failed/superseded byte through simple indexed gzip objects.
hist=[];store=D/'own-history/objects';store.mkdir(parents=True,exist_ok=True)
for p in sorted((O/'history').rglob('*')):
 if p.is_dir():continue
 s=p.lstat();islink=stat.S_ISLNK(s.st_mode);b=os.readlink(p).encode() if islink else p.read_bytes();sha=h(b);q=store/(sha+'.gz')
 if not q.exists():q.write_bytes(gzip.compress(b,mtime=0))
 assert gzip.decompress(q.read_bytes())==b
 hist.append({'original_private_path':str(p.relative_to(O)),'type':'symlink' if islink else 'file','link_target':os.readlink(p) if islink else None,'sha256':sha,'bytes':len(b),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns,'gzip':'objects/'+q.name,'gzip_sha256':h(q.read_bytes())})
dump(D/'own-history/index.json',{'files':hist,'no_history_basename_exclusions':True,'portable_limits':'Original private relative paths, modes and ns mtimes are recorded. Symlink targets are data. No uid/gid/ctime/atime/ACL/xattr or unknown external hardlink is invented.'})
# Keep active preparation sources and complete logs as data too.
for name in ['prepare.py','compose.py','guard.py','recover.py','readback.py','reconstruct.py','package.py','prepare.log','compose.log']:
 q=D/'preparation'/name;q.parent.mkdir(exist_ok=True);shutil.copy2(O/name,q)
for p in (O/'validation').glob('*.json'):shutil.copy2(p,D/'preparation'/p.name)
for p in (O/'validation').glob('*.log'):shutil.copy2(p,D/'preparation'/p.name)
shutil.copy2(O/'custody/input-index.json',D/'preparation/input-index.json')
for name in ['component.tex','external-label.tex','component.pdf','component.txt','component-bbox.html','component.log','render-r3-pass1.log','render-r3-pass2.log']:
 q=D/'component-readback'/name;q.parent.mkdir(exist_ok=True);shutil.copy2(O/'component'/name,q)
for name in ['append-component.tex','append-only.tex','append-label.tex','append-component.pdf','append-component.txt','append-render-pass1.log','append-render-pass2.log']:
 shutil.copy2(O/'component'/name,D/'component-readback'/name)
# Portable resolver: add explicit fixed-source logical keys, retain originals.
resolver=json.loads((D/'logical-path-resolver.json').read_bytes())
for x in resolver['intake_aliases']:
 r=x['original_record']
 if 'git_commit' in r:x['logical_original']='git:'+r['git_commit']+':'+r['git_path']
resolver['candidate_source']='b4a481d944097755c652877421d4d40ba043f3fa'
resolver['candidate_logical_path_rule']='git:b4a481d944097755c652877421d4d40ba043f3fa:<path> resolves to the exact tar member <path>; each file hash, type, mode and tar mtime is in source-archive/index.json.'
dump(D/'logical-path-resolver.json',resolver)
ops=[]
for p in sorted(P.rglob('*')):
 if not p.is_file():continue
 rel=str(p.relative_to(P));b=p.read_bytes();assert len(b)<=32*1024*1024
 r={'target':rel,'payload':str(p.relative_to(O)),'after_sha256':h(b),'after_bytes':len(b)}
 if rel=='report/main.tex':r.update(operation='replace_exact',before_sha256=h(before),before_bytes=len(before),allowed_change='One new include immediately before appendix; all other original bytes retained.')
 elif rel==str(owner):r.update(operation='append_exact_prefix',before_sha256=h(old),before_bytes=len(old),append_sha256=h(append),append_bytes=len(append),allowed_change='Preserve the exact original prefix and add only the later comparison pointer.')
 else:
  assert not (R/rel).exists(),rel
  r.update(operation='add_absent',before_sha256=None,absence_marker_sha256=h(b'ABSENT\0'+rel.encode()))
 ops.append(r)
dump(O/'ROOT-APPLY.json',{'status':'PRIVATE_GUARDED_PROPOSAL_NOT_APPLIED','report_context_head':'b458640466936c2764738b2d2366c9ae372c155a','root':str(R),'operations':ops,'preflight_all_before_any_write':True,'allow_unrelated_ROOT_updates':True,'on_guard_mismatch':'Stop this bounded application, retain current ROOT bytes, and reconcile only the affected contract. No force overwrite or whole-report freeze.','protected_476_must_remain_exact_UNSTAGED':True,'actual_report_integration_reviewed':False,'official_DATA_accepted':False,'baseline_transition_approved':False,'both_feature_holds':True,'no_new_native_runs':True})
print('Guarded private application:',len(ops),'operations; no shared write.')
