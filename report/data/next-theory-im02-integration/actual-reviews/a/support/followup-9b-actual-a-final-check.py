import pathlib,json,hashlib,subprocess
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');mp=R/'report/data/next-theory-im02-integration/publication-inputs.json';m=json.loads(mp.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();bad=[]
for p,h in m['publication_files'].items():
 if sha((R/p).read_bytes())!=h:bad.append(p+':worktree')
queries=[(':'+p,h) for p,h in m['publication_files'].items()]+[('HEAD:'+p,h) for p,h in m['canonical_prior_artifacts'].items()];raw=subprocess.run(['git','cat-file','--batch'],cwd=R,input=('\n'.join(p for p,h in queries)+'\n').encode(),stdout=subprocess.PIPE,check=True).stdout;off=0
for p,h in queries:
 end=raw.index(b'\n',off);hdr=raw[off:end].split();off=end+1
 if hdr[-1]==b'missing':bad.append(p);continue
 size=int(hdr[-1]);b=raw[off:off+size];off+=size+1
 if sha(b)!=h:bad.append(p)
inv=json.loads(pathlib.Path(m['protected_files']['inventory']).read_text());staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0'))
for p,h in inv['files'].items():
 if sha((R/p).read_bytes())!=h or p in staged:bad.append(p+':protected')
for p,h in m['actual_main_graph'].items():
 if sha((R/p).read_bytes())!=h:bad.append(p+':graph')
assert sha(mp.read_bytes())=='c058e857212cb9a1996cf866470972e2314a2f17cf8c8b27344a4fa93a2749f4'
assert sha((R/m['PDF']['path']).read_bytes())==m['PDF']['sha256'];assert not bad,bad
out={'status':'PASS','manifest_sha256':sha(mp.read_bytes()),'payloads_and_index_blobs':len(m['publication_files']),'canonical_prior_exact_HEAD':len(m['canonical_prior_artifacts']),'canonical_new_unaccepted_IM02':len(m['canonical_new_unaccepted_IM02_artifacts']),'graph_files':len(m['actual_main_graph']),'protected_unchanged_unstaged':len(inv['files']),'PDF':m['PDF'],'pins':{'tranche':m['tranche_sha256'],'source_history':m['source_history_sha256']},'bad':bad};pathlib.Path('/tmp/followup-9b-actual-a-final-check.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
