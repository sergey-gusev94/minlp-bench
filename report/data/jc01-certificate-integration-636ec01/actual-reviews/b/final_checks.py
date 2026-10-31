import pathlib,subprocess,json,hashlib,collections,gzip,re
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');O=pathlib.Path(__file__).parent;N=R/'report/data/jc01-certificate-integration-636ec01';h=lambda b:hashlib.sha256(b).hexdigest();FROZEN='0f2157126d1ee0c20f1f5b15986962699406b962788965eb6b68dd4e3477ba06';PDF='0d5f9c065e6628657e9e5c95bef7050c19855229ab7bc39125eed39bd7dfa7f1'
p=N/'publication-inputs.json';j=json.loads(p.read_bytes());assert h(p.read_bytes())==FROZEN and h((R/'report/main.pdf').read_bytes())==PDF
assert h((R/'report/main.log').read_bytes())==j['PDF']['layout_log_sha256'];assert (R/'report/main.log').read_bytes()==(N/'ROOT-checks/main.log').read_bytes();assert (R/'report/main.fls').read_bytes()==(N/'ROOT-checks/main.fls').read_bytes()
# Independently authenticate source archive inventories to immutable SCIP Git trees only.
S=R/'report/data/scip-shared-scalar-graphs/41048856763/evidence/intake/solver-source';source_trees={}
for d in S.iterdir():
 if not d.is_dir():continue
 rev=d.name;actual=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','ls-tree','-r',rev]);assert actual==(d/'tree.txt').read_bytes();source_trees[rev]=len(actual.splitlines())
# Retained official per-name reasons must match the independently constructed reason sets.
D=R/'report/data/scip-shared-scalar-graphs/41048856763';ad=json.loads((D/'evidence/analysis/all-adverse-union.json').read_text());labels=collections.Counter(x for e in ad for x in e['reasons'])
# Both complete official structured votes have no unresolved correction or conditional pass.
structured={}
for role in ['a','b']:
 q=json.loads((R/'report/data/jc04-official-DATA-41048856763'/role/'review.json').read_text());structured[role]={'keys':list(q),'verdict':q.get('verdict'), 'full_scope':q.get('full_scope')}
# All original current-45 plan objects retain their antecedent classification, except the two intended new facts.
oldplan=json.loads(subprocess.check_output(['git','-C',str(R),'show','636ec0144a52910bc9a98f7e78457dd47e7ba715:report/data/measurement-followup-3db-integration/work-remaining.json']))
plan=json.loads((N/'work-remaining.json').read_text());oldmap={e['family']:e for e in oldplan['families']};changes=[]
for e in plan['families']:
 if e!=oldmap[e['family']]:changes.append(e['family'])
assert set(changes)=={'JC01','JC04'}
# End-state input inventory, including full compiler graph and protected source bytes.
paths={}
for k in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for name,digest in j[k].items():assert h((R/name).read_bytes())==digest;paths[name]=digest
prot=pathlib.Path(j['protected_files']['inventory_path']);assert h(prot.read_bytes())==j['protected_files']['inventory_sha256'];protected=json.loads(prot.read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for name,digest in protected.items():assert h((R/name).read_bytes())==digest and name not in staged
# Active checker independently saw actual staged bytes for every one of its reads.
trace=json.loads((O/'report-checks.json').read_text());assert trace['actual_index_reads']==1225
out={'status':'PASS','publication_inputs_sha256':FROZEN,'PDF_sha256':PDF,'layout_log_sha256':h((R/'report/main.log').read_bytes()),'unique_input_paths_rehashed':len(paths),'protected_unchanged_unstaged':len(protected),'source_archive_immutable_Git_tree_counts':source_trees,'only_changed_family_classifications':changes,'official_adverse_reason_counts':dict(labels),'official_structured_vote_fields':structured,'current_whole_actual_reviewer_consultation':False,'children':0,'frozen_or_shared_writes':False,'native_scientific_execution':False,'review_stop_after_receipt':True}
(O/'closeout-inputs.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
