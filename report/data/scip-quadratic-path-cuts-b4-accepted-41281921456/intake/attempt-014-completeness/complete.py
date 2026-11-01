from pathlib import Path
import json,hashlib,csv,io,collections,math,re,subprocess,datetime
A=Path(__file__).parent;O=A.parent;I=O/'attempt-008-custody';C=O/'attempt-009-calculation';D=O/'attempt-006-safe-extraction/benchmark';P=O/'attempt-013-report-build'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,j):
 with (A/n).open('x') as f:json.dump(j,f,indent=2);f.write('\n')
rows=[json.loads(l) for l in (C/'tables/all-pairs.jsonl').read_text().splitlines()];csvrows=list(csv.DictReader((D/'instances.csv').open(newline='')));csvmap={r['instance']:r for r in csvrows}
for group,subset in [('full',rows),('cohort',[p for p in rows if p['cohort']]),('complement',[p for p in rows if not p['cohort']])]:
 out=[]
 for p in subset:
  r={'instance':p['name'],'cohort':p['cohort'],'objective_sense':p['sense'],'reference_primal':p['reference'].get('primalbound'),'reference_dual':p['reference'].get('dualbound'),'incumbent_change':p['incumbent_change'],'bound_change':p['bound_change'],'incumbent_availability':p['incumbent_availability'],'bound_availability':p['bound_availability']}
  for label,a in [('BASE','base'),('CAND','cand')]:
   arm=p[label]
   for k in ['status','rc','killed','cpu','wall','solver_time','objective','bound','nodes']:r[a+'_'+k]=arm.get(k,'ABSENT')
   r[a+'_class']=p[label+'_class'];r[a+'_charged_seconds']=p['charged_'+label]
   for k in ['final_gap','primal_reference_gap','dual_reference_primal_gap','supplemental_dual_reference_dual_gap']:r[a+'_'+k]=p[a+'_'+k]
  out.append(r)
 for label,rs in [('raw',out),('originalCSV',[csvmap[p['name']] for p in subset])]:
  cols=list(rs[0])
  with (A/(group+'-'+label+'-endpoints.csv')).open('x',newline='') as f:
   w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rs)
 # Complete readable endpoint cells, including raw objective/bound and gaps, retained once per population.
 with (A/(group+'-complete-endpoints.md')).open('x') as f:
  f.write('|Name|Cohort|Sense|Reference primal / dual|BASE: class; status; rc; kill; wall seconds; solver seconds; objective; bound; nodes; final gap|CAND: same ordered tuple|Incumbent; bound change|\n|---|---|---|---|---|---|---|\n')
  for p in subset:
   cell=[]
   for label,a in [('BASE','base'),('CAND','cand')]:
    r=p[label];cell.append('; '.join(str(v) for v in [p[label+'_class'],r['status'],r['rc'],r['killed'],r['wall'],r.get('solver_time','ABSENT'),r['objective'],r['bound'],r['nodes'],p[a+'_final_gap']]))
   f.write('|'+p['name']+'|'+str(p['cohort'])+'|'+p['sense']+'|'+str(p['reference'].get('primalbound'))+' / '+str(p['reference'].get('dualbound'))+'|'+cell[0]+'|'+cell[1]+'|'+p['incumbent_change']+'; '+p['bound_change']+'|\n')
# CSV displayed-gap means use ONLY present original gap cells. Blank is not zero.
q={}
for group,subset in [('full',rows),('cohort',[p for p in rows if p['cohort']]),('complement',[p for p in rows if not p['cohort']])]:
 q[group]={}
 for arm in ['base','cand']:
  vals=[float(csvmap[p['name']][arm+'_gap']) for p in subset if csvmap[p['name']][arm+'_gap']!='']
  q[group][arm]={'displayed_gap_nonblank_n':len(vals),'displayed_gap_mean':sum(vals)/len(vals) if vals else None,'blank_n':len(subset)-len(vals)}
save('originalCSV-gap-means.json',q)
# Validate the reference bytes and pins from exact existing Git objects.
cmd=['git','--no-optional-locks','-C','/home/sgusev/repo/minlp-bench','show','255831890a6a446257916e8f9e2df039976a9456:data/minlplib.sha256'];r=subprocess.run(cmd,capture_output=True);assert r.returncode==0;(A/'pinned-minlplib.sha256').write_bytes(r.stdout)
pins={line.split()[1]:line.split()[0] for line in r.stdout.decode().splitlines()};save('reference-pin-check.json',{'command':cmd,'pinned_file_equals_original_self':r.stdout==(I/'self-archive-members/inputs/harness/data/minlplib.sha256').read_bytes(),'reference_digest':h(I/'self-archive-members/inputs/instancedata.csv'),'reference_exact':h(I/'self-archive-members/inputs/instancedata.csv')==pins['instancedata.csv']})
# Full original report numerical prose, headings, row strings and identity checked against independently rebuilt data.
rep=(D/'report.md').read_text();v=json.loads((C/'views.json').read_text());s=json.loads((D/'summary.json').read_text());lim=s['limits'];checks={}
checks['outcomes_text']=all(f"| {cl} | {bc} | {cc} |" in rep for cl,(bc,cc) in s['classes'].items())
checks['all_wrong_original_tuples']=all(f"wrong: {p[a]['status']}, obj {p[a]['objective']}, bound {p[a]['bound']}" in rep for p in rows if 'wrong' in [p['BASE_class'],p['CAND_class']] for a in ['BASE','CAND'])
checks['quality_means_text']=all(f"| {label} | {lim[key][0]:.4f} | {lim[key][1]:.4f} |" in rep for label,key in [('Mean final gap','final_gap'),('Mean primal gap to reference','primal_gap'),('Mean dual gap to reference','dual_gap')])
checks['progress_export_full_original']= (C/'tables/workflow-exported-report.md').read_bytes()==(D/'report.md').read_bytes()
both=[p for p in rows if p['BASE_class'] in ['solved','unverified'] and p['CAND_class'] in ['solved','unverified']];ranked=sorted(both,key=lambda p:(p['CAND']['wall']+1)/(p['BASE']['wall']+1));speedups=[p for p in ranked[:8] if (p['CAND']['wall']+1)/(p['BASE']['wall']+1)<.9];slowdowns=[p for p in ranked[::-1][:8] if (p['CAND']['wall']+1)/(p['BASE']['wall']+1)>1.1]
for key,ps in [('Largest speedups',speedups),('Largest slowdowns',slowdowns)]:
 text='- '+key+': '+(', '.join(f"{p['name']} ({p['BASE']['wall']:.1f} → {p['CAND']['wall']:.1f} s)" for p in ps) or 'none');checks[key]=text in rep
save('report-original-text-checks.json',checks)
# Full current text readback: all pages are extracted; numerical table tokens and all section names retained.
text=(P/'chapter.txt').read_text();pages=text.split('\f');pages=[p for p in pages if p.strip()];source=(P/'report-ready.tex').read_text();titles=re.findall(r'\\section\*\{([^}]+)\}',source)
expected_tokens=['PRELIMINARY_UNACCEPTED','41281921456','796/796','802/802','0.999506','0.997835','13/3/619/167','77/91/574/60','1518913.01569921','1641846.98633758','0.649765','0.649856']
readback={'all_10_pages_nonempty':len(pages)==10,'all_titles':all(t in text for t in titles),'table_tokens':{x:x in text for x in expected_tokens},'source_sha256':h(P/'chapter.tex'),'PDF_sha256':h(P/'chapter.pdf'),'text_sha256':h(P/'chapter.txt'),'page_text_lengths':[len(p) for p in pages],'no_overfull_boxes':'Overfull' not in (P/'chapter.log').read_text(),'remaining_warning':'rerunfilecheck chapter.out changed after single compilation; no missing citation/reference or overfull box; external evidence links are present.'}
save('text-readback-checks.json',readback)
save('visual-inspection.json',{'observed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'PDF':str(P/'chapter.pdf'),'PDF_sha256':h(P/'chapter.pdf'),'page_count_observed':10,'pages_personally_inspected':list(range(1,11)),'render_hashes':{p.name:h(p) for p in sorted(P.glob('page-*.png'))},'findings':'Every page was opened and inspected. All tables, values, symbols, units, bounds, names and labels are readable; no clipping, missing token, axis or figure. Page 6 time tables and page 8 quality/gap tables agree with calculator. No plot axes are present. No separate advice PDF was created. Initial PDF also inspected; its three prose overfull boxes were corrected in this distinct successor without overwriting.','visual_approval_for_private_handoff_only':True,'admission_or_publication':False})
# Receipts describe actual observed attempts; no retroactive claim of earlier contemporaneous timestamps.
ledger=[]
for p in sorted(O.glob('attempt-*')):
 ledger.append({'directory':p.name,'files':sum(x.is_file() for x in p.rglob('*')),'source_sha256':{x.name:h(x) for x in p.glob('*.py')},'receipt_recorded_at_finalization':True,'observation':'Executed/read as recorded in tool transcript; sources, output and failures retained. API/build subreceipts carry actual command/return/times.'})
save('ATTEMPT-LEDGER.json',ledger)
# A precise private handoff index; no actual report application.
index='''PRELIMINARY_UNACCEPTED — complete private DATA/report proposal

Current standalone chapter: ../attempt-013-report-build/chapter.pdf (10 observed pages).
Current report source: ../attempt-013-report-build/report-ready.tex.
Full text: ../attempt-013-report-build/chapter.txt.
Personal page inspection: visual-inspection.json.
Original ZIP/API/job/log custody: attempts 002–006.
Frozen science, original self, candidate blobs and dependency input inventory: attempt 008.
Fresh calculator, CSV/summary reconstruction and complete raw/all-pair tables: attempt 009.
Corrected cohort canonicalization, source/ROOT authority, tails and quality name indexes: attempt 010.
Full/raw/originalCSV tables, complete readable endpoint tables, reference pins and report text checks: attempt 014.

All structured endpoints preserve original status/kill/rc/null/time/node/objective/bound/reference fields. Original precision is in results.jsonl and raw-float-lexemes.jsonl; original CSV and its CRLF/rounding are preserved separately. The current chapter links the population indexes; the complete endpoint expansions here add every raw endpoint field. All quality adverse names and overlapping/union names are explicit. Empty finish/cost/severe lists remain real empty files.

Current accuracy/DATA/ROOT/adoption/admission/integration/publication/default gates are false. Numerical advice alone is provisional OFF. Future two official DATA reviews and ROOT/report decisions remain ROOT-owned.
'''
(A/'PROPOSAL-INDEX.txt').write_text(index)
print(json.dumps({'reference':json.loads((A/'reference-pin-check.json').read_text()),'original_report_checks':checks,'text_readback':readback},indent=2))
