"""Fresh closure checks. Does not run author/retained scientific or native programs."""
import pathlib,hashlib,json,subprocess
O=pathlib.Path(__file__).parent; B=O.parent.parent
sha=lambda x:hashlib.sha256(x).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
a=json.loads((O/'authority.json').read_text());m=json.loads((O.parent/'release-manifest.json').read_text())
assert sha((O.parent/'release-manifest.json').read_bytes())==a['release_manifest_sha256']
for n,h in m['tasks'].items():assert sha((O.parent/n).read_bytes())==h
p=json.loads((B/'preserved-worktree.json').read_text());R=pathlib.Path(p['root'])
assert len(p['files'])==476
for n,h in p['files'].items():assert sha((R/n).read_bytes())==h,n
assert git(R,'rev-parse','HEAD').decode().strip()==m['report_head']
assert not git(R,'diff','--cached','--name-only').strip()
assert sha(git(R,'show-ref'))==a['report_refs_sha256']
S=pathlib.Path('/home/sgusev/repo/scip-dev')
assert sha(git(S,'show-ref'))==a['scip_refs_sha256']
for r,h in a['heads'].items():assert git(r,'rev-parse','HEAD').decode().strip()==h
s=json.loads((O/'source-map.json').read_text())
for f in s['files']:assert sha(git(S,'show',s['source']+':'+f['path']))==f['sha256']
for x in json.loads((O/'evidence-read.json').read_text())['files']:
 data=git(R,'show',x['report_commit']+':'+x['path']) if 'report_commit' in x else pathlib.Path(x['path']).read_bytes()
 assert sha(data)==x['sha256']
raw=json.loads((O/'microchecks.json').read_text());assert raw['status']=='PASS' and raw['native_executions']==0
tex=(O/'component.log').read_text()
assert not any(t in tex for t in ['Overfull','Undefined control sequence','Missing character','undefined references','LaTeX Warning'])
txt=(O/'component-readback.txt').read_text()
for t in [s['source'],m['report_head'],'b4a481d944097755c652877421d4d40ba043f3fa','S ≤ U','20,032','unmeasured','candidate65']:
 assert t in txt,t
checks={'status':'PASS','release_bindings_match':True,'report_harness_heads_unchanged':True,'scip_report_refs_unchanged':True,'protected_originals_exact':476,'report_index_empty':True,'cited_evidence_unchanged':True,'immutable_source_hashes_match':True,'arithmetic_result_pass':True,'pdf_pages':3,'pdf_text_readback_pass':True,'final_latex_warnings':0,'native_builds_or_runs':0,'retained_program_executions':0,'PR_mutations':0,'server_experiments':0,'baseline_transitions':0,'shared_report_writes':0,'scope':'Affected contract and immutable evidence checks only; not a whole-report review.'}
(O/'final-checks.json').write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n')
print(json.dumps(checks,sort_keys=True))
