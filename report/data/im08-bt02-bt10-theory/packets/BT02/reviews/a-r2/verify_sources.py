import hashlib,json,pathlib,subprocess,difflib
p=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/face-first-protected-box')
sha=lambda b:hashlib.sha256(b).hexdigest()
result={'frozen_inputs':[],'git_objects':[],'external_authority_artifacts':[],'prior_round_entries':0}
manifest=json.loads((p/'source-manifest.json').read_text())
for e in manifest['files']:
 b=(p/e['path']).read_bytes();assert sha(b)==e['sha256'] and len(b)==e['bytes'];result['frozen_inputs'].append(e['path'])
 if 'commit' in e:
  repo,rel=e['origin'].split(':',1)
  original=subprocess.check_output(['git','-C',repo,'show',e['commit']+':'+rel])
  assert original==b
  blob=subprocess.check_output(['git','-C',repo,'rev-parse',e['commit']+':'+rel],text=True).strip()
  if 'blob' in e:assert blob==e['blob']
  result['git_objects'].append({'path':e['path'],'commit':e['commit'],'git_blob':blob,'sha256':sha(original)})
old=p/'inputs/notes/research-20261026-bound-tightening/reviews/inputs/face-first-discovery-r1/main.md'
live=p/'inputs/notes/research-20261026-bound-tightening/directions/face-first-discovery/main.md'
diff=''.join(difflib.unified_diff(old.read_text().splitlines(True),live.read_text().splitlines(True),fromfile='historical-reviewed-main',tofile='captured-live-main'))
assert diff==(p/'live-frozen.diff').read_text();result['live_frozen_diff_exact']=True
release=json.loads((p/'inputs/authority/root-release.json').read_text())
def verify_external(path,h):
 b=pathlib.Path(path).read_bytes();assert sha(b)==h;result['external_authority_artifacts'].append({'path':str(path),'sha256':h})
gate=release['actual_report_gate'];verify_external(gate['path'],gate['sha256'])
base=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
for r in gate['two_fresh_whole_actual_reviews']:
 for k in ('receipt','review'):verify_external(base/r[k]['path'],r[k]['sha256'])
# The preserved r1 manifest should still bind every old payload to its copied path.
r1=p/'superseded/r1';m=json.loads((r1/'content-manifest.json').read_text())
for e in m['files']:
 b=(r1/e['path']).read_bytes();assert sha(b)==e['sha256'] and len(b)==e['bytes'];result['prior_round_entries']+=1
assert sha((r1/'content-manifest.json').read_bytes())=='99fbb467a4d122919ad3c526b777cb19211ea8e9fff801630b8a012db962bab0'
assert sha((r1/'report.tex').read_bytes())=='7d85b4c9af8ebd8a480555c49820e37c359976876acfa45121b60c8de92841be'
triage={e['path']:e for e in json.loads((p/'inputs/authority/source-identities.json').read_text())['notes_files']}
result['triage_note_matches']=[]
for e in manifest['files']:
 if e['path'].startswith('inputs/notes/'):
  rel=e['path'][len('inputs/notes/'):]
  if rel in triage:
   assert triage[rel]['sha256']==e['sha256'];result['triage_note_matches'].append(rel)
result['status']='PASS'
print(json.dumps(result,indent=2))
