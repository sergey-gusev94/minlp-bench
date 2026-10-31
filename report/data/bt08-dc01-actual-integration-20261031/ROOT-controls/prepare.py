from pathlib import Path
import json,hashlib,subprocess,copy
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-bt08-dc01-proposal-20261031';D=B/'bt08-dc01-integration-20261031';O=D/'postimages';N='report/data/bt08-dc01-actual-integration-20261031';HEAD='b458640466936c2764738b2d2366c9ae372c155a'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def put(n,s):p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(s if isinstance(s,bytes) else s.encode())
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD;assert not O.exists();O.mkdir();ops={}
assert h(P/'SEAL.json')=='d8985b94800d92b045067c051eed65e0183e31326c97a36d25b5b5e9135d5439';seal=json.loads((P/'SEAL.json').read_text());assert h(P/'MANIFEST.json')==seal['manifest']['sha256']
for x in json.loads((P/'MANIFEST.json').read_text())['files']:assert (P/x['path']).stat().st_size==x['bytes'] and h(P/x['path'])==x['sha256'],x['path']
a=json.loads((P/'application-manifest.json').read_text())
for x in a['operations']:
 dst=Path(x['target']);assert dst.is_relative_to(R);n=str(dst.relative_to(R));src=Path(x['postimage']['path']);assert src.resolve().is_relative_to(P.resolve());assert src.stat().st_size==x['postimage']['bytes'] and h(src)==x['postimage']['sha256'];before=None if x['preimage'] is None else x['preimage']['sha256'];assert not dst.exists() if before is None else h(dst)==before,n
 put(n,src.read_bytes());ops[n]={'before_sha256':before,'proposal_postimage_sha256':x['postimage']['sha256']}
def edit(n,old,new):
 p=O/n
 if not p.exists():put(n,(R/n).read_bytes());ops[n]={'before_sha256':h(R/n)}
 s=p.read_text();assert s.count(old)==1,(n,old[:100],s.count(old));p.write_text(s.replace(old,new))
for family in ['bt08','dc01']:
 n='report/chapters/bt08-dc01-'+family+'.tex'
 edit(n,'\\section*{Current proposal and evidence limits}','\\section*{Current adoption and evidence limits}')
 edit(n,'''This complete component is proposed privately against published report
\\nolinkurl{b458640466936c2764738b2d2366c9ae372c155a}.
ROOT has accepted its bounded intake for preparation. Actual report
application, build, affected review and publication remain ROOT's work.''','''ROOT adopts this complete final evidence against published report
\\nolinkurl{b458640466936c2764738b2d2366c9ae372c155a}.
The adjacent ROOT record governs application, build, affected review and
publication under the limited-history scope stated below.''')
 edit(n,'This preparation supplies no new proof, SOURCE, DATA,','This adoption supplies no new proof, SOURCE, DATA,')
 edit(n,'\\section*{Custody and later gates}','''\\section*{Custody and later gates}
The private preparation lost its first derived text extraction and some
interpass LaTeX auxiliary files. Authoritative candidate PDFs, source TeX,
failure logs and final outputs remain retained. ROOT documents the surviving
final evidence; the missing intermediate bytes are not authenticated or
represented as retained. Strict complete own-history compliance is not met.
This is separate from the original family-specific limits described above.
''')
edit('report/README.md','**36 of 45 notes families**,\nwith 9 remaining','**38 of 45 notes families**,\nwith 7 remaining')
edit('report/README.md','measurement, 65 other reviewed slots and 18 slots in unreviewed families.','measurement, 69 other reviewed slots and 14 slots in unreviewed families.')
edit('report/README.md','limits retained. These are conditional slots, not promised PRs.','''limits retained. BT08 adds inexact forest endpoint profiles with a paid
full-witness stopping improvement; DC01 adds exact core/hub oracle contracts
and a singular-hub reduction. Both defer both native ports. Their preparation
history has a disclosed derived-output loss; final source and review authority
remain bound. These are conditional slots, not promised PRs.''')
edit('report/README.md','data/im09-ot03-actual-integration-20261031/work-remaining.json','data/bt08-dc01-actual-integration-20261031/work-remaining.json')
edit('report/chapters/development-status.tex','36 complete theory/source families and 9 remaining.','38 complete theory/source families and 7 remaining.')
edit('report/chapters/development-status.tex','fixtures. Their historical raw/source limitations remain explicit.','''fixtures. Their historical raw/source limitations remain explicit.
BT08 and DC01 add full final mathematics and separate native deferrals in
Chapters~\\ref{chapter:bt08-dc01-bt08} and \\ref{chapter:bt08-dc01-dc01}.
BT08's full-witness improvement does not change compact-policy authority;
DC01 still pays exact QP/oracle and original-completion costs. Their final
source/review evidence is distinct from missing intermediate preparation files.''')
edit('report/chapters/features.tex','records 36 complete notes families\nand 9 remaining.','records 38 complete notes families\nand 7 remaining.')
edit('report/chapters/evidence/current-work-remaining.tex','cover 36 of the','cover 38 of the')
edit('report/chapters/evidence/current-work-remaining.tex','BT05, BT06, BT07, BT09','BT05, BT06, BT07, BT08, BT09')
edit('report/chapters/evidence/current-work-remaining.tex','JC09; DC02, DC08, DC10;','JC09; DC01, DC02, DC08, DC10;')
edit('report/chapters/evidence/current-work-remaining.tex','Nine families lack','Seven families lack')
edit('report/chapters/evidence/current-work-remaining.tex','BT06, BT07, BT09, BT11, DC02,','BT06, BT07, BT08, BT09, BT11, DC01, DC02,')
edit('report/chapters/evidence/current-work-remaining.tex','& 32 & 33 & 65','& 34 & 35 & 69')
edit('report/chapters/evidence/current-work-remaining.tex','Port slots in the 9 remaining families & 9 & 9 & 18','Port slots in the 7 remaining families & 7 & 7 & 14')
edit('report/chapters/evidence/current-work-remaining.tex','data/im09-ot03-actual-integration-20261031/work-remaining.json','data/bt08-dc01-actual-integration-20261031/work-remaining.json')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','36 of 45 notes families are integrated, with 9 remaining.','38 of 45 notes families are integrated, with 7 remaining.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','65 other reviewed and 18 unreviewed.','69 other reviewed and 14 unreviewed.')
edit('report/chapters/evidence/root-im09-ot03-adoption-20261031.tex','''The current snapshot preserves all 45 identities, seven accepted first
admissions and other 43 family records. It has 36 complete families and nine
remaining. Its 90 conditional first slots comprise seven accepted OFF, zero
qualified, 65 other reviewed and 18 unreviewed: Discopt is 4/0/32/9 and SCIP
3/0/33/9.''','''At the IM09/OT03 checkpoint the snapshot preserved all 45 identities,
seven accepted first admissions and other 43 family records. It had 36 complete
families and nine remaining. Its 90 slots were seven accepted OFF, zero
qualified, 65 other reviewed and 18 unreviewed: Discopt was 4/0/32/9 and
SCIP 3/0/33/9. The later current inventory is in
Section~\\ref{sec:current-work-remaining}.''')
leaf='''\\section{BT08 and DC01 final-evidence adoption}
\\label{sec:root-bt08-dc01-adoption-20261031}
ROOT adopts the complete final BT08 inexact-response and DC01 core/hub-oracle
mathematical exposition in Chapters~\\ref{chapter:bt08-dc01-bt08} and
\\ref{chapter:bt08-dc01-dc01}, retaining four existing independent scoped
mathematical/affected-contract reviews and both bounded intake authorities.
The mathematical bodies, complete model maps, improvement dispositions and
separate solver source/cost conclusions remain unchanged.

The private preparation's first derived text extraction and some interpass
LaTeX auxiliary files were overwritten. Authoritative candidate PDFs, source
TeX, failure logs and final outputs survive. This adoption documents that
surviving final evidence; it does not authenticate missing intermediate bytes
or assert strict complete own-history compliance. Original BT08 early-raster
limits and DC01's hash-authenticated checker content recovery remain separate.
No original inode or unqualified complete historical retention is claimed.

BT08's terminal actual-cost mixture tightens an already paid full greedy
witness and can avoid a later rebuild under its exact gap certificate.
Compact handles and exact-policy decoding costs remain unchanged. Its
fourfold guarantee concerns conservative reservations, not runtime. DC01
requires exact original QP values, paid strong oracle-LP/SFM and original
feasible completion. CA and all-face positive-definite SH remain distinct;
the singular PSD two-hub interface has its proved narrower CA reduction.
Neither packet establishes a complete useful native model, paying consumer,
safe accepting exporter or net payoff. Both ports remain independently
deferred for each topic, with code readiness false and both feature holds.

The current inventory preserves 45 identities, seven accepted first admissions
and other 43 family records. It has 38 complete families and seven remaining.
The 90 conditional first slots are seven accepted OFF, zero qualified,
69 other reviewed and 14 unreviewed: Discopt is 4/0/34/7 and SCIP 3/0/35/7.
These are conditional opportunities, not promised PRs or additive gains.
Measured 26 topics, 47 assessments, 13 ON/34 OFF, 69 matrix records and
80 ledger rows remain unchanged. Review covers changes and affected parts;
unchanged proof/SOURCE/DATA/report reviews retain their scopes. No native
release, new measurement, baseline/tag/default move, dispatch or merge follows.
'''
put('report/chapters/evidence/root-bt08-dc01-adoption-20261031.tex',leaf)
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/root-im09-ot03-adoption-20261031}','\\input{chapters/evidence/root-im09-ot03-adoption-20261031}\n\n\\input{chapters/evidence/root-bt08-dc01-adoption-20261031}')
fp=json.loads((P/'family-proposal.json').read_text());parent=fp['parent_path'];old=json.loads((R/parent).read_text());v=copy.deepcopy(old);assert h(R/parent)==fp['parent']['sha256']
for x in fp['replacements']:
 i=next(i for i,q in enumerate(v['families']) if q['family']==x['family']);assert v['families'][i]==x['expected_row'];q=copy.deepcopy(x['proposed_row']);q['report_leaf']={'path':x['source_leaf'],'sha256':x['body_sha256']};q.update(ready_for_code=False,native_speed_established=False,source_cost_dispositions={'discopt':'DEFERRED','scip':'DEFERRED'},preparation_history_qualification='Initial derived text/interpass aux overwritten; retained final/source/candidate-PDF authority usable, strict own-history compliance not met.');v['families'][i]=q
v['scope']='Current ROOT BT08/DC01 final-evidence adoption with separate derived-preparation-history qualification. No code/SOURCE/DATA/measurement or speed release.';v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)}
v['counts'].update(completed_report_theory_packets=38,remaining_family_theory_source_packets=7,other_unmeasured_ports_in_reviewed_families=69,port_slots_in_remaining_families=14)
for s,k in [('discopt',34),('scip',35)]:v['counts']['per_solver'][s].update(reviewed_family_without_accepted_measurement=k,family_theory_source_packet_not_completed_here=7)
v['not_a_PR_commitment']='The 83 conditional slots without accepted first measurements remain opportunities, not promised PRs or speed gains. Both new topics defer both native ports.'
assert [q for q in v['families'] if q['family'] not in ['BT08','DC01']]==[q for q in old['families'] if q['family'] not in ['BT08','DC01']]
dump(O/N/'work-remaining.json',v)
for p in O.rglob('*'):
 if p.is_file():
  n=str(p.relative_to(O))
  if n not in ops:assert not (R/n).exists();ops[n]={'before_sha256':None}
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'original_application_sha256':h(P/'application-manifest.json'),'operations':[dict(x,target=n,source=str((O/n).relative_to(D)),bytes=(O/n).stat().st_size,sha256=h(O/n)) for n,x in sorted(ops.items())],'actual_report_reviewed':False,'new_SOURCE_DATA_speed_baseline_decision':False})
print('PREPARED',len(ops),h(D/'composed-application.json'))
