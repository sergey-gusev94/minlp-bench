"""Fresh metadata/static document checks. No scientific or retained program execution."""
from pathlib import Path
import os,json,hashlib,stat,subprocess,re,difflib
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');O=B/'report-im09-ot03-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=O/'proposed/report';C=O/'component'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
def git(*args):return subprocess.check_output(['git','-C',str(R),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
checks=[]
def check(n,v):
 checks.append({'check':n,'pass':bool(v)})
 if not v:raise ValueError(n)
# Inventory and guards apply only the two chapters/evidence trees and two main includes.
base=O/'preimages/report/main.tex';new=P/'main.tex';a=base.read_bytes();b=new.read_bytes();anchor=b'\\include{chapters/bt11-dc02-dc02}\n';added=b'\\include{chapters/im09-affine-norm-cycle-shortcut}\n\\include{chapters/ot03-regional-augmented-lagrangian-floors}\n'
check('only two common-base includes',b==a.replace(anchor,anchor+added) and a.count(anchor)==1)
(O/'application-main.diff').write_text(''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile='a/report/main.tex',tofile='b/report/main.tex')))
operations=[]
for f in sorted(P.rglob('*')):
 if not f.is_file():continue
 n=str(f.relative_to(O/'proposed'));dst=R/n
 if n=='report/main.tex':pre={'kind':'exact','bytes':len(a),'sha256':h(base)};check('main preimage exact',h(dst)==h(base))
 else:pre={'kind':'absent'};check('application file absent '+n,not dst.exists() and not dst.is_symlink())
 operations.append({'target':n,'source':str(f.relative_to(O)),'postimage':{'bytes':f.stat().st_size,'sha256':h(f)},'preimage':pre})
roots=['report/chapters/im09-affine-norm-cycle-shortcut.tex','report/chapters/ot03-regional-augmented-lagrangian-floors.tex','report/data/im09-affine-norm-cycle-shortcut','report/data/ot03-regional-augmented-lagrangian-floors']
for n in roots:check('application root absent '+n,not (R/n).exists())
for n in ['report/preamble/ot05-calibration.tex','report/data/bt11-dc02-actual-integration-20261031/root-integration.json','report/data/bt11-dc02-actual-integration-20261031/work-remaining.json']:
 check('application dependency preimage '+n,h(R/n)==h(O/'preimages'/n))
app={'schema':1,'status':'UNAPPLIED_PRIVATE_PROPOSAL','base_head':'5ede77e8a2be6f6df97e00109628b0e11da4b613','main_preimage_sha256':h(base),'preamble_dependency_sha256':h(O/'preimages/report/preamble/ot05-calibration.tex'),'new_root_absence_guards':roots,'operations':operations,'planning_files_are_not_operations':True,'global_metadata_changes':False,'composition':'ROOT composes with other private proposals. Abort on any preimage/absence mismatch; do not silently refresh hashes.'}
dump(O/'application-manifest.json',app)
# Fresh static normalization and name checks; do not run a saved body/extraction helper.
norm=json.loads((O/'body-normalization.json').read_text());norm['bodies'][1]['id_helper']='text mode: nolinkurl; math mode: original texttt/detokenize; locally scoped, exact body unchanged';dump(O/'body-normalization.json',norm)
for fam,topic in [('im09','affine-norm-cycle-shortcut'),('ot03','regional-augmented-lagrangian-floors')]:
 d=P/f'data/{fam}-{topic}';q=d/'normalization';check(f'{fam} invertible body',b''.join((q/n).read_bytes() for n in ['prefix.tex','body.tex','suffix.tex'])==(d/'packet/report-ready.tex').read_bytes());check(f'{fam} intake exact body',(q/'body.tex').read_bytes()==(d/'ROOT-intake/exact-article-body.tex').read_bytes())
 check(f'{fam} component exact chapter',(C/f'chapters/{fam}-{topic}.tex').read_bytes()==(P/f'chapters/{fam}-{topic}.tex').read_bytes())
imbody=(P/'data/im09-affine-norm-cycle-shortcut/normalization/body.tex').read_text();labels=re.findall(r'\\label\{([^}]+)\}',imbody);targets=re.findall(r'\\hypertarget\{([^}]+)\}',imbody)
check('14 IM09 labels and hypertargets',len(labels)==14 and set(labels)==set(targets) and len(targets)==14)
aux=(C/'component.aux').read_text();check('all 14 labels effective namespace',all('\\newlabel{im09:'+s+'}' in aux for s in labels));check('no unprefixed body labels in component',all('\\newlabel{'+s+'}' not in aux for s in labels))
existing=[]
for folder in ['chapters','topics','preamble']:
 for p in (R/'report'/folder).rglob('*.tex'):
  t=p.read_text();existing.append((str(p),t))
for s in ['im09:','chapter:im09-affine-norm-cycle-shortcut','chapter:ot03-regional-augmented-lagrangian-floors','imotthreetheorem','imotthreelemma','imotthreeproposition']:
 check('new active source name absent '+s,all(s not in t for _,t in existing))
log=(C/'component.log').read_text();check('no overflow/glyph/reference diagnostics',not re.search(r'Overfull|Missing character|undefined|multiply defined|destination with the same identifier|LaTeX Warning|Package .* Warning',log));check('component exact report preamble',(C/'component.tex').read_bytes().split(b'\\begin{document}')[0]==a.split(b'\\begin{document}')[0]);check('no stored executable document input',not re.search(r'\\(?:write18|immediate\s*\\write18)',(C/'component.tex').read_text()))
pages=(C/'component.txt').read_text().split('\f');check('23 pages text',len(pages)==24 and not pages[-1].strip());check('23 page images',len(list(C.glob('page-*.png')))==23)
notes={1:'Current IM09 wrapper, scope and joined decision; headings and wrapped hash readable.',2:'Complete source contracts and three coefficient identities; signs and fractions legible.',3:'Parity, multiplicity, Cauchy-Schwarz, support radical and optimum; natural continuation.',4:'Next-count convexity, critical-budget cases and derivative sign; all symbols legible.',5:'All-budget guarded radical, 5/4 fixture coefficient, switchback and restriction caveats.',6:'Radical brackets, bound/export directions, source identity and owner contracts.',7:'Charged costs, local-cost DP premise and independent Discopt source contracts.',8:'SCIP disposition, identifiers and historical continuation; underfull paragraph readable.',9:'Missing closure/raw, memory losses and reused observation limits; intentional body newpage follows.',10:'Complete two-column improvement table, all rows and boundaries visible.',11:'Checker limits, failed comparator, both final corrections and custody continuation.',12:'Short natural IM09 evidence/gates continuation, no omitted text.',13:'OT03 current wrapper, 42/50 distinction, dispatch-record caveat and historical article start.',14:'Historical evidence, unavailable raw/models, complete lifted map and units; hash intact.',15:'PHR branches/sign, full Hessian, Lemma2.1 and tangent; all matrix/order glyphs visible.',16:'Theorem2.2, error sign/split minimization, constant floor and conditioned multiplier error.',17:'Fixed-rho/local exactness limits, complete coverage, exact delta and M1 start.',18:'M1 Hessian and dominating price; M2 image comparator; pre-LP contracts and conjunction display.',19:'Gap continuation, SCIP sense/scale/offset, admission and total cost; underfull spacing acceptable.',20:'Checker/improvement limits, full source-cost introduction and exact display start.',21:'Full Discopt source-cost anchors, cutoff, containment, retry and inherited-price comparator.',22:'Independent SCIP source-cost, units and lineage; verbatim wrap arrows are presentation markers.',23:'Short exact source-cost continuation with numerical and total-cost cautions.'}
dump(C/'visual-receipt.json',{'scope':'Personal text and visual readback of all final private component pages; packaging/affected contracts only, no new whole-theory/report vote','pdf_sha256':h(C/'component.pdf'),'text_sha256':h(C/'component.txt'),'personally_read_and_viewed_pages':23,'pages':[{'page':i,'image':f'page-{i:02d}.png','sha256':h(C/f'page-{i:02d}.png'),'text_page_sha256':hashlib.sha256(pages[i-1].encode()).hexdigest(),'inspection':notes[i],'pass':True} for i in range(1,24)],'remaining_diagnostics':['Underfull hbox badness1117, IM09 historical paragraph','Underfull hbox badness1062, OT03 SCIP admission paragraph'],'disposition':'Both spacing warnings are readable. No clipping/overlap/missing glyph/reference problem. Short continuations and one preserved explicit newpage are acceptable. Component chapter numbers are local and actual adoption remains unreviewed.','failures_preserved':['history/component-render-r0','history/component-render-r1-failed','history/layout-correction.md']})
# Recheck every original byte captured in the source inventory, tolerating unrelated ROOT changes.
inv=json.loads((O/'custody/source-inventory.json').read_text())
for e in inv['records']:
 if e['type']=='file':check('original still exact '+e['origin'],h(Path(e['origin']))==e['sha256'] and Path(e['origin']).stat().st_size==e['bytes']);check('included still exact '+e['included'],h(O/e['included'])==e['sha256'])
protected=json.loads((O/'guards/preserved-worktree.json').read_text())['files'];index=git('ls-files','--stage','-z');staged=git('diff','--cached','--name-only','-z');stagedset=set(x.decode() for x in staged.split(b'\0') if x);entry=json.loads((O/'guards/protected-entry-index.json').read_text());protected_meta=[]
for n,v in protected.items():
 p=R/n;check('protected exact UNSTAGED '+n,h(p)==v and n not in stagedset);current=[x.decode() for x in index.split(b'\0') if x and x.split(b'\t',1)[1].decode()==n];check('protected original index state '+n,current==entry[n]);s=p.lstat();protected_meta.append({'path':n,'sha256':v,'mode':stat.S_IMODE(s.st_mode),'bytes':s.st_size,'device':s.st_dev,'inode':s.st_ino,'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns,'index_entries':current,'staged':False})
(O/'guards/final-index-stage.bin').write_bytes(index);(O/'guards/final-staged-paths.bin').write_bytes(staged)
dump(O/'guards/protected-final.json',{'protected_exact_UNSTAGED':len(protected_meta),'records':protected_meta,'original_protected_paths_and_index_state_exact':True,'entire_index_unchanged':index==(O/'guards/entry-index-stage.bin').read_bytes(),'unrelated_ROOT_changes_allowed':True,'head_at_final_check':git('rev-parse','HEAD').decode().strip()})
old=json.loads((O/'preimages/report/data/bt11-dc02-actual-integration-20261031/work-remaining.json').read_text());candidate=json.loads((O/'planning/families-snapshot-UNAPPLIED.json').read_text());check('45-family order',len(candidate['families'])==45 and [e['family'] for e in old['families']]==[e['family'] for e in candidate['families']]);check('other43 unchanged',sum(x!=y for x,y in zip(old['families'],candidate['families']))==2 and all(x==y for x,y in zip(old['families'],candidate['families']) if x['family'] not in ['IM09','OT03']));check('seven first admissions unchanged',old['accepted_first_admissions']==candidate['accepted_first_admissions'] and len(old['accepted_first_admissions'])==7);check('all outside planning fields unchanged',{k:v for k,v in old.items() if k!='families'}=={k:v for k,v in candidate.items() if k!='families'})
# Report all static/custody checks distinctly from saved scientific results.
dump(O/'guards/final-checks.json',{'status':'PASS','checks':checks,'count':len(checks),'new_scientific_checks_run':0,'protected_exact_UNSTAGED':476,'actual_report_integration_reviewed':False,'report_integration_pending':True,'saved_programs_executed':False,'shared_mutation':False})
print(json.dumps({'status':'PASS','checks':len(checks),'application_files':len(operations),'personally_viewed_pages':23,'protected_exact_UNSTAGED':476}))
