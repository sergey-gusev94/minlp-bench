from pathlib import Path
import copy,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-im09-ot03-proposal-20261031';D=B/'im09-ot03-integration-20261031';O=D/'postimages';N='report/data/im09-ot03-actual-integration-20261031';HEAD='8457cd50bb500ff00d8816a3776e66fd4ca540c1'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def put(n,s):p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(s if isinstance(s,bytes) else s.encode())
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD
assert h(P/'SEAL.json')=='5267f59bae760eea80254283d0e0fa0a135e99fa25274369ff69a8b7b744aaee';seal=json.loads((P/'SEAL.json').read_text());assert h(P/'MANIFEST.json')==seal['manifest_sha256']
for x in json.loads((P/'MANIFEST.json').read_text())['files']:assert (P/x['path']).stat().st_size==x['bytes'] and h(P/x['path'])==x['sha256'],x['path']
assert not O.exists();O.mkdir();ops={};app=json.loads((P/'application-manifest.json').read_text())
for x in app['operations']:
 n=x['target'];src=P/x['source'];dst=R/n;assert src.stat().st_size==x['postimage']['bytes'] and h(src)==x['postimage']['sha256'],n
 if n=='report/main.tex':
  original=subprocess.check_output(['git','-C',str(R),'show',app['base_head']+':report/main.tex']);assert hashlib.sha256(original).hexdigest()==x['preimage']['sha256']
  actual=(R/n).read_text();assert actual.count('\n\\appendix\n')==1;put(n,actual.replace('\n\\appendix\n','\n\\include{chapters/im09-affine-norm-cycle-shortcut}\n\\include{chapters/ot03-regional-augmented-lagrangian-floors}\n\n\\appendix\n'))
  ops[n]={'before_sha256':h(dst),'proposal_original_main_preimage_sha256':x['preimage']['sha256'],'composition':'Append two includes after already-published BT07/OT06, retaining their chapter69/70.'}
 else:
  assert x['preimage']['kind']=='absent' and not dst.exists(),n;put(n,src.read_bytes());ops[n]={'before_sha256':None,'proposal_postimage_sha256':x['postimage']['sha256']}
def edit(n,old,new):
 p=O/n
 if not p.exists():put(n,(R/n).read_bytes());ops[n]={'before_sha256':h(R/n)}
 s=p.read_text();assert s.count(old)==1,(n,old[:110],s.count(old));p.write_text(s.replace(old,new))
im='report/chapters/im09-affine-norm-cycle-shortcut.tex';ot='report/chapters/ot03-regional-augmented-lagrangian-floors.tex'
edit(im,'''This is a private proposal against published report
\\nolinkurl{5ede77e8a2be6f6df97e00109628b0e11da4b613}. ROOT accepted the bounded
IM09 intake''','''ROOT adopts this complete final packet against published report
\\nolinkurl{8457cd50bb500ff00d8816a3776e66fd4ca540c1}, following bounded
IM09 intake''')
edit(im,'''This proposal supplies no additional theory, SOURCE, DATA, performance or
baseline vote. Actual report application, affected review and publication
remain pending and belong to ROOT.''','''This adoption supplies no additional theory, SOURCE, DATA, performance or
baseline vote. The adjacent ROOT record governs actual application, affected
review and publication; later native gates remain separate.''')
edit(ot,'''This is a private proposal against published report
\\nolinkurl{5ede77e8a2be6f6df97e00109628b0e11da4b613}. ROOT accepted the bounded
OT03 intake''','''ROOT adopts this complete final packet against published report
\\nolinkurl{8457cd50bb500ff00d8816a3776e66fd4ca540c1}, following bounded
OT03 intake''')
edit(ot,'''proposal is document preparation, with no new inherited proof vote.''','''adoption supplies no new inherited proof vote. The adjacent ROOT record
governs actual application, affected review and publication.''')
edit('report/README.md','**34 of 45 notes families**,\nwith 11 remaining','**36 of 45 notes families**,\nwith 9 remaining')
edit('report/README.md','measurement, 61 other reviewed slots and 22 slots in unreviewed families.','measurement, 65 other reviewed slots and 18 slots in unreviewed families.')
edit('report/README.md','defer both native ports. These are conditional slots, not promised PRs.','''defer both native ports. IM09 adds bounded cycle value/attainment certificates;
OT03 adds regional quadratic floors, dominated by cheaper bounds on both new
fixtures. Both also defer both native ports, with their historical evidence
limits retained. These are conditional slots, not promised PRs.''')
edit('report/README.md','data/bt07-ot06-actual-integration-20261031/work-remaining.json','data/im09-ot03-actual-integration-20261031/work-remaining.json')
edit('report/chapters/development-status.tex','34 complete theory/source families and 11 remaining.','36 complete theory/source families and 9 remaining.')
edit('report/chapters/development-status.tex','records, with both native gas models outside its admitted domain.','''records, with both native gas models outside its admitted domain.
IM09 and OT03 now add complete theory/source packets in
Chapters~\\ref{chapter:im09-affine-norm-cycle-shortcut} and
\\ref{chapter:ot03-regional-augmented-lagrangian-floors}. Both independently
defer both native ports. IM09 needs its exact cycle/free-fiber assumptions;
OT03's stronger same-data floor is dominated by cheaper bounds in both new
fixtures. Their historical raw/source limitations remain explicit.''')
edit('report/chapters/features.tex','records 34 complete notes families\nand 11 remaining.','records 36 complete notes families\nand 9 remaining.')
edit('report/chapters/evidence/current-work-remaining.tex','cover 34 of the','cover 36 of the')
edit('report/chapters/evidence/current-work-remaining.tex','IM07, IM08, IM10; OT02, OT04','IM07, IM08, IM09, IM10; OT02, OT03, OT04')
edit('report/chapters/evidence/current-work-remaining.tex','Eleven families lack','Nine families lack')
edit('report/chapters/evidence/current-work-remaining.tex','DC10 and OT06 each defer both native','DC10, IM09, OT03 and OT06 each defer both native')
edit('report/chapters/evidence/current-work-remaining.tex','& 30 & 31 & 61','& 32 & 33 & 65')
edit('report/chapters/evidence/current-work-remaining.tex','Port slots in the 11 remaining families & 11 & 11 & 22','Port slots in the 9 remaining families & 9 & 9 & 18')
edit('report/chapters/evidence/current-work-remaining.tex','data/bt07-ot06-actual-integration-20261031/work-remaining.json','data/im09-ot03-actual-integration-20261031/work-remaining.json')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','34 of 45 notes families are integrated, with 11 remaining.','36 of 45 notes families are integrated, with 9 remaining.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','61 other reviewed and 22 unreviewed.','65 other reviewed and 18 unreviewed.')
edit('report/chapters/evidence/root-bt07-ot06-adoption-20261031.tex','''The current snapshot preserves the same 45 identities, seven accepted first
admissions and other 43 family records. It has 34 complete families and 11
remaining. The 90 conditional first slots comprise seven accepted OFF, zero
qualified, 61 other reviewed and 22 unreviewed. Discopt is 4/0/30/11 and
SCIP 3/0/31/11.''','''At the BT07/OT06 checkpoint the snapshot preserved the same 45 identities,
seven accepted first admissions and other 43 family records. It had 34 complete
families and 11 remaining. Its 90 conditional first slots were seven accepted
OFF, zero qualified, 61 other reviewed and 22 unreviewed. Discopt was 4/0/30/11
and SCIP 3/0/31/11. The later current inventory is in
Section~\\ref{sec:current-work-remaining}.''')
leaf='''\\section{IM09 and OT03 reviewed-family adoption}
\\label{sec:root-im09-ot03-adoption-20261031}
ROOT adopts the complete independently reviewed IM09 cycle-certificate and
OT03 regional-floor packets in
Chapters~\\ref{chapter:im09-affine-norm-cycle-shortcut} and
\\ref{chapter:ot03-regional-augmented-lagrangian-floors}. The full unchanged
mathematical bodies, exact check evidence, improvement dispositions, complete
source/cost accounts, failed candidates and original reviews remain retained.
Both native ports remain independently deferred for each family.

IM09's one next-count comparison depends on complete exact cycle identities and
free-fiber attainment. Extra restrictions may destroy attainment; a separately
proved relaxation has weaker bound authority. Symbolic values and analytic
points are not native feasible vectors or accepting consumers. The missing
Addendum46 closure, absent raw supplement, memory losses and reused-observation
limits remain. Normal and optimized saved results each report 4,333 checks on the same
fixtures; they are not additive counts or native speed measurements.

OT03's quadratic floor improves the same-data tangent, but cheaper bounds
dominate both new exact fixtures. No nondominated native payoff is established.
Complete lifted coverage, error/lineage/region validity, directed publication
and all setup/query/refusal/output costs remain necessary. The 3,848 historical
records include ten dispatch metadata files; they are not all model solves.
Tight raw records and original benchmark models are absent from this bounded
capture. The final 42 checks are exact fixture evidence, and earlier neutral
or tight-tolerance observations are not new DATA or speed claims.

The current snapshot preserves all 45 identities, seven accepted first
admissions and other 43 family records. It has 36 complete families and nine
remaining. Its 90 conditional first slots comprise seven accepted OFF, zero
qualified, 65 other reviewed and 18 unreviewed: Discopt is 4/0/32/9 and SCIP
3/0/33/9. They are not promised PRs or additive gains. The 26 measured topics,
47 assessments, 13 ON/34 OFF, 69 matrix records and 80 ledger rows remain exact.
Both prospective feature-comparison holds remain. Reviews cover changes and
affected parts; unchanged mathematical/SOURCE/DATA/report reviews retain their
scopes. No native release, measurement, baseline/tag/default move, dispatch or
merge follows from this adoption.
'''
put('report/chapters/evidence/root-im09-ot03-adoption-20261031.tex',leaf)
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/root-bt07-ot06-adoption-20261031}','\\input{chapters/evidence/root-bt07-ot06-adoption-20261031}\n\n\\input{chapters/evidence/root-im09-ot03-adoption-20261031}')
parent='report/data/bt07-ot06-actual-integration-20261031/work-remaining.json';old=json.loads((R/parent).read_text());v=copy.deepcopy(old)
body={'IM09':('im09-affine-norm-cycle-shortcut','84f8213b5df8dee7b5f8b7a970d3e98939f98cddf414e85fde6297acde0601a3'),'OT03':('ot03-regional-augmented-lagrangian-floors','ac33b165299df69c1eab4dff386b27cd9280bf5818f9534627d55d76dced423b')}
for q in json.loads((P/'planning/two-record-replacements-UNAPPLIED.json').read_text()):
 i=next(i for i,x in enumerate(v['families']) if x['family']==q['family']);assert not v['families'][i]['full_report_theory_packet'];name,sha=body[q['family']];q['report_leaf']={'path':'report/data/'+name+'/normalization/body.tex','sha256':sha};q.update(ready_for_code=False,native_speed_established=False,source_cost_dispositions={'discopt':'DEFERRED','scip':'DEFERRED'});v['families'][i]=q
v['scope']='Current ROOT IM09/OT03 adoption of full reviewed mathematics/source-cost evidence with historical evidence limits. No native release or new SOURCE/DATA/measurement/speed judgment.';v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)}
v['counts'].update(completed_report_theory_packets=36,remaining_family_theory_source_packets=9,other_unmeasured_ports_in_reviewed_families=65,port_slots_in_remaining_families=18)
for name,k in [('discopt',32),('scip',33)]:v['counts']['per_solver'][name].update(reviewed_family_without_accepted_measurement=k,family_theory_source_packet_not_completed_here=9)
v['not_a_PR_commitment']='The 83 conditional slots without accepted first measurements are opportunities, not promised implementations or speed gains. IM09 and OT03 defer both native ports.'
assert [q for q in v['families'] if q['family'] not in body]==[q for q in old['families'] if q['family'] not in body]
dump(O/N/'work-remaining.json',v)
for p in O.rglob('*'):
 if p.is_file():
  n=str(p.relative_to(O))
  if n not in ops:assert not (R/n).exists();ops[n]={'before_sha256':None}
entries=[dict(x,target=n,source=str((O/n).relative_to(D)),bytes=(O/n).stat().st_size,sha256=h(O/n)) for n,x in sorted(ops.items())]
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'original_application_sha256':h(P/'application-manifest.json'),'operations':entries,'actual_report_reviewed':False,'new_SOURCE_DATA_speed_baseline_decision':False})
print(json.dumps({'prepared':len(entries),'bytes':sum(q['bytes'] for q in entries),'composed_application_sha256':h(D/'composed-application.json')}))
