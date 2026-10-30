"""Verify sealed follow-up evidence without importing Discopt."""
from pathlib import Path
import hashlib,json,subprocess,sys
OUT=Path(__file__).resolve().parent
REPO=Path('/home/sgusev/repo/discopt-dev')
BRANCH='fix/native-seed-absolute-deadline'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git',*args],cwd=REPO,text=True)
def verify_source():
 source=json.loads((OUT/'source.json').read_text())
 for group in ['changed_files','package_python']:
  for rel,h in source[group].items():
   b=subprocess.check_output(['git','show',source['head']+':'+rel],cwd=REPO)
   assert hashlib.sha256(b).hexdigest()==h,rel
 assert git('rev-parse',source['head']+'^{tree}').strip()==source['tree']
 assert git('merge-base',source['base'],source['head']).strip()==source['base']
 assert git('merge-base','--is-ancestor',source['prior_qualified_head'],source['head'])==''
 return source
if __name__=='__main__':
 source=verify_source()
 if '--source-only' in sys.argv:
  print(json.dumps({'status':'PASS','head':source['head'],'package_python':len(source['package_python'])}));sys.exit(0)
 ready=json.loads((OUT/'ready.json').read_text())
 assert sha(OUT/'payload-manifest.json')==ready['payload_manifest']['sha256']
 manifest=json.loads((OUT/'payload-manifest.json').read_text())
 for rel,v in manifest['files'].items():
  p=OUT/rel;assert p.stat().st_size==v['bytes'] and sha(p)==v['sha256'],rel
 assert ready['source']['head']==source['head']
 for v in ready['reviews']:
  r=json.loads((OUT/v['receipt']['path']).read_text())
  assert sha(OUT/v['receipt']['path'])==v['receipt']['sha256']
  assert sha(OUT/v['review']['path'])==v['review']['sha256']
  assert r['status']=='PASS' and not r['findings'] and r['full_scope']
  for k in ['head','base','tree','changed_files']:assert r['source'][k]==source[k],k
  assert r['source']['source_json_sha256']==sha(OUT/'source.json')
 before=json.loads((OUT/'before.json').read_text())
 local=lambda s:dict(line.split() for line in s.splitlines())
 remote=lambda s:dict(reversed(line.split()) for line in s.splitlines())
 refs=local(git('for-each-ref','--format=%(refname) %(objectname)'))
 allowed={'refs/heads/'+BRANCH,'refs/remotes/origin/'+BRANCH}
 for ref,obj in local(before['refs']).items():
  if ref not in allowed:assert refs.get(ref)==obj,ref
 rr=remote(git('ls-remote','origin'))
 for ref,obj in remote(before['remote_refs']).items():
  if ref not in {'refs/heads/'+BRANCH,'refs/pull/28/head','refs/pull/28/merge'}:assert rr.get(ref)==obj,ref
 assert rr['refs/heads/'+BRANCH]==source['head']
 assert git('rev-parse',BRANCH).strip()==source['head']
 assert git('rev-parse','HEAD').strip()==before['head']
 assert git('branch','--show-current').strip()==before['branch']
 assert not git('status','--porcelain')
 link=REPO/'python/discopt/_rust.abi3.so'
 assert str(link.readlink())==before['extension']['link'] and sha(link)==before['extension']['target_sha256']
 old=OUT.parent/'discopt-seed-deadline'
 release=json.loads((OUT/'root-release.json').read_text())
 assert sha(old/'ready.json')==release['clock_followup']['prior_qualified_ready']['sha256']
 for rel,v in json.loads((old/'payload-manifest.json').read_text())['files'].items():assert sha(old/rel)==v['sha256'],rel
 print(json.dumps({'status':'PASS','head':source['head'],'payload_files':len(manifest['files']),'ready_sha256':sha(OUT/'ready.json'),'checkout_restored':True,'unrelated_local_remote_refs_and_tags_preserved':True,'original_seed_packet_preserved':True,'native_extension_link_preserved':True}))
