from pathlib import Path
import copy,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-bt07-ot06-proposal-20261031';D=B/'bt07-ot06-integration-20261031';O=D/'postimages';N='report/data/bt07-ot06-actual-integration-20261031';HEAD='5ede77e8a2be6f6df97e00109628b0e11da4b613'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def put(n,s):p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(s if isinstance(s,bytes) else s.encode())
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD
assert not O.exists();O.mkdir();ops={}
seal=json.loads((P/'SEAL.json').read_text());assert h(P/'output-manifest.json')==seal['output_manifest_sha256']
for x in json.loads((P/'output-manifest.json').read_text())['files']:
 if x['kind']=='file':assert (P/x['path']).stat().st_size==x['bytes'] and h(P/x['path'])==x['sha256'],x['path']
a=json.loads((P/'application-manifest.json').read_text());assert a['base_HEAD']==HEAD
for x in a['operations']:
 n=x['target'];src=P/x['source'];dst=R/n
 assert src.stat().st_size==x['postimage_bytes'] and h(src)==x['postimage_sha256'],n
 before=x.get('preimage_sha256');assert (not dst.exists()) if before is None else h(dst)==before,n
 put(n,src.read_bytes());ops[n]={'before_sha256':before,'proposal_postimage_sha256':x['postimage_sha256']}
def edit(n,old,new):
 p=O/n
 if not p.exists():put(n,(R/n).read_bytes());ops[n]={'before_sha256':h(R/n)}
 s=p.read_text();assert s.count(old)==1,(n,old[:100],s.count(old));p.write_text(s.replace(old,new))
for f in ['bt07','ot06']:
 n='report/chapters/bt07-ot06-'+f+'.tex'
 start='''This is a private report proposal against published, unmerged report
\\path{5ede77e8a2be6f6df97e00109628b0e11da4b613}.
ROOT has accepted bounded artifact intake for report preparation only.
The two existing final independent scoped mathematical and affected-contract
reviews supply their stated authority; this preparation adds no review vote.
Actual application, the full report build, affected-content review and
publication remain with ROOT. Both Discopt and SCIP ports remain independently
\\textbf{DEFERRED}; \\texttt{ready\\_for\\_code=false},
\\texttt{actual\\_report\\_integration\\_reviewed=false}, and native speed is unknown.'''
 repl='''ROOT adopts this complete final theory/source packet after bounded intake
against published report \\path{5ede77e8a2be6f6df97e00109628b0e11da4b613}.
The two existing final independent scoped mathematical and affected-contract
reviews retain their stated authority; this integration adds no mathematical,
SOURCE or DATA vote. The adjacent ROOT record governs actual application,
full build, affected-content review and publication. Both Discopt and SCIP
ports remain independently \\textbf{DEFERRED};
\\texttt{ready\\_for\\_code=false}, and native speed is unknown.'''
 edit(n,start,repl)
 edit(n,'''The checkpoint has 32 completed report families and 13 remaining. Adoption of
this pair alone would give 34 and 11. Its four conditional port opportunities
would move from unreviewed to other reviewed: the 90 slots would comprise''','''The prior checkpoint had 32 completed report families and 13 remaining.
This adoption gives 34 and 11. Its four conditional port opportunities
move from unreviewed to other reviewed: the 90 slots comprise''')
 if f=='bt07':edit(n,'not met and is not waived by this proposal','not met and is not waived by this adoption')
edit('report/README.md','**32 of 45 notes families**,\nwith 13 remaining','**34 of 45 notes families**,\nwith 11 remaining')
edit('report/README.md','measurement, 57 other reviewed slots and 26 slots in unreviewed families.','measurement, 61 other reviewed slots and 22 slots in unreviewed families.')
edit('report/README.md','qualification. These are conditional slots, not promised PRs.','''qualification. BT07 adds exact immutable forest values, cutoff endpoints and
paid minimizing policies; its missing r3/r4 intermediate-original exception is
explicit. OT06 adds independent-resistance flow envelopes and cheaper certificate
checks, while both complete native gas models fail its admission. Both topics
defer both native ports. These are conditional slots, not promised PRs.''')
edit('report/README.md','data/bt11-dc02-actual-integration-20261031/work-remaining.json','data/bt07-ot06-actual-integration-20261031/work-remaining.json')
edit('report/chapters/development-status.tex','32 complete theory/source families and 13 remaining.','34 complete theory/source families and 11 remaining.')
edit('report/chapters/development-status.tex','speed recommendation follows from their conditional mathematical contracts.','''speed recommendation follows from their conditional mathematical contracts.
BT07 and OT06 add complete theory/source packets in
Chapters~\\ref{ch:bt07-ot06-bt07} and \\ref{ch:bt07-ot06-ot06}, with both
native ports independently deferred. BT07 retains a missing-intermediate-original
exception; OT06 retains one full historical certificate and nine summary-only
records, with both native gas models outside its admitted domain.''')
edit('report/chapters/features.tex','records 32 complete notes families\nand 13 remaining.','records 34 complete notes families\nand 11 remaining.')
edit('report/chapters/evidence/current-work-remaining.tex','cover 32 of the','cover 34 of the')
edit('report/chapters/evidence/current-work-remaining.tex','BT05, BT06, BT09','BT05, BT06, BT07, BT09')
edit('report/chapters/evidence/current-work-remaining.tex','OT02, OT04 and OT05.','OT02, OT04, OT05 and OT06.')
edit('report/chapters/evidence/current-work-remaining.tex','Thirteen families lack','Eleven families lack')
edit('report/chapters/evidence/current-work-remaining.tex','BT06, BT09, BT11, DC02 and DC10 each defer both native','BT06, BT07, BT09, BT11, DC02, DC10 and OT06 each defer both native')
edit('report/chapters/evidence/current-work-remaining.tex','& 28 & 29 & 57','& 30 & 31 & 61')
edit('report/chapters/evidence/current-work-remaining.tex','Port slots in the 13 remaining families & 13 & 13 & 26','Port slots in the 11 remaining families & 11 & 11 & 22')
edit('report/chapters/evidence/current-work-remaining.tex','data/bt11-dc02-actual-integration-20261031/work-remaining.json','data/bt07-ot06-actual-integration-20261031/work-remaining.json')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','32 of 45 notes families are integrated, with 13 remaining.','34 of 45 notes families are integrated, with 11 remaining.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','57 other reviewed and 26 unreviewed.','61 other reviewed and 22 unreviewed.')
edit('report/chapters/evidence/root-bt11-dc02-adoption-20261031.tex','''The current versioned snapshot preserves the same 45 family identities, seven
accepted first admissions and all other 43 family records. It now has 32 complete
families and 13 remaining; its 90 conditional first slots are seven accepted OFF,
zero qualified, 57 other reviewed and 26 unreviewed. Discopt is 4/0/28/13 and
SCIP 3/0/29/13.''','''At the BT11/DC02 checkpoint the versioned snapshot preserved the same 45 family
identities, seven accepted first admissions and all other 43 family records.
It had 32 complete families and 13 remaining; its 90 conditional first slots
were seven accepted OFF, zero qualified, 57 other reviewed and 26 unreviewed.
Discopt was 4/0/28/13 and SCIP 3/0/29/13. The later current inventory is in
Section~\\ref{sec:current-work-remaining}.''')
newleaf='''\\section{BT07 and OT06 reviewed-family adoption}
\\label{sec:root-bt07-ot06-adoption-20261031}
ROOT adopts the complete reviewed BT07 exact response and OT06 uncertainty
packets in Chapters~\\ref{ch:bt07-ot06-bt07} and
\\ref{ch:bt07-ot06-ot06}. The unchanged full mathematical bodies, separate solver
source/cost decisions, simpler baselines, exact finite evidence and improvement
dispositions remain intact. Existing final scoped reviews supply their stated
proof authority. Both native ports remain independently deferred for each family.

BT07 supplies exact conditional values, both cutoff endpoints and predetermined
minimizing policies for one complete immutable bounded rational continuous
forest. Its conservative list setup, all source maps and every invalidation
are paid; dense witnesses pay their full decoding, original replay and output.
No useful stable native query stream or net payoff is qualified. The original
r3/r4 intermediate generated results were overwritten. Labeled reconstructions
cannot authenticate those originals: strict complete intermediate-original
retention is not met or waived. The final input/source/math/checker/results
remain bound and independently reviewed; the wrapper discloses the exception.

OT06 proves fixed-nomination independent-resistance target-flow envelopes and
two cheaper exact verification steps. It retains one full historical certificate
and nine additional summary-only records, not ten complete validations. Both
complete native gas examples fail admission. Active devices, variable nominations
and physical side rows cannot be omitted; DC10 remains a distinct contract.
Selected-source authenticity, current consumer, export and total payoff are
separate gates. Neither packet supplies native speed evidence or code release.

The current snapshot preserves the same 45 identities, seven accepted first
admissions and other 43 family records. It has 34 complete families and 11
remaining. The 90 conditional first slots comprise seven accepted OFF, zero
qualified, 61 other reviewed and 22 unreviewed. Discopt is 4/0/30/11 and
SCIP 3/0/31/11. Conditional slots are not promised PRs or additive speed gains.
The 26 measured topics, 47 assessments, 13 ON/34 OFF, 69 matrix records and
80 ledger rows remain unchanged, as do both feature-comparison holds.
Review covers changes and affected parts; unchanged report/SOURCE/DATA reviews
retain their scopes. No new measurement, baseline/default/tag move, dispatch
or merge follows from this adoption.
'''
put('report/chapters/evidence/root-bt07-ot06-adoption-20261031.tex',newleaf)
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/root-bt11-dc02-adoption-20261031}','\\input{chapters/evidence/root-bt11-dc02-adoption-20261031}\n\n\\input{chapters/evidence/root-bt07-ot06-adoption-20261031}')
parent='report/data/bt11-dc02-actual-integration-20261031/work-remaining.json';old=json.loads((R/parent).read_text());v=copy.deepcopy(old)
for x in json.loads((P/'entry-replacements.json').read_text())['replacements']:
 i=next(i for i,z in enumerate(v['families']) if z['family']==x['family']);assert v['families'][i]==x['preimage'];v['families'][i]=x['proposed_replacement']
v['scope']='Current ROOT BT07/OT06 adoption of final reviewed mathematics/source-cost evidence with explicit BT07 historical retention exception. No new native release, SOURCE/DATA/measurement or speed decision.';v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)}
c=v['counts'];c.update(completed_report_theory_packets=34,remaining_family_theory_source_packets=11,other_unmeasured_ports_in_reviewed_families=61,port_slots_in_remaining_families=22)
for name,reviewed in [('discopt',30),('scip',31)]:c['per_solver'][name].update(reviewed_family_without_accepted_measurement=reviewed,family_theory_source_packet_not_completed_here=11)
v['not_a_PR_commitment']='The 83 conditional slots without accepted first measurements remain opportunities, not promised implementations or speed gains. Both native ports of BT07 and OT06 remain deferred.'
assert [x for x in v['families'] if x['family'] not in ['BT07','OT06']]==[x for x in old['families'] if x['family'] not in ['BT07','OT06']]
dump(O/N/'work-remaining.json',v)
for p in O.rglob('*'):
 if p.is_file():
  n=str(p.relative_to(O))
  if n not in ops:assert not (R/n).exists();ops[n]={'before_sha256':None}
entries=[dict(x,target=n,source=str((O/n).relative_to(D)),bytes=(O/n).stat().st_size,sha256=h(O/n)) for n,x in sorted(ops.items())]
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'original_application_sha256':h(P/'application-manifest.json'),'operations':entries,'actual_report_reviewed':False,'new_SOURCE_DATA_speed_baseline_decision':False})
print(json.dumps({'prepared':len(entries),'bytes':sum(x['bytes'] for x in entries),'composed_application_sha256':h(D/'composed-application.json')}))
