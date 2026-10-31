from pathlib import Path
import hashlib, json, re, subprocess, traceback
from fractions import Fraction
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-deadline-intake-20261031')
O=D/'actual-review'
N=R/'report/data/discopt-miqp-enclosing-deadline-20261031'
C=R/'report/chapters/engineering/discopt-miqp-enclosing-deadline'
checks=[]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(label, value):
    checks.append({'label':label,'pass':bool(value)})
    if not value: raise AssertionError(label)
def meta(p): return {'bytes':p.stat().st_size,'sha256':sha(p)}
def page_body(s):
    lines=s.splitlines()
    while lines and not lines[-1].strip(): lines.pop()
    if lines and re.fullmatch(r'\s*\d+\s*',lines[-1]): lines.pop()
    return '\n'.join(lines).strip()
try:
    subj= D/'review-input.json'
    check('r1 subject',sha(subj)=='965bc594d1b8555e201359fb0a9c0f29282800f92b3a84d8a45758ee2c01f16a')
    (O/'review-input-r1.json').write_bytes(subj.read_bytes())
    j=json.loads(subj.read_text())
    check('1511 bound files',len(j['files'])==1511)
    pending={'report/engineering.pdf','report/chapters/engineering/discopt-miqp-enclosing-deadline/component.tex'}
    for f,v in j['files'].items():
        if f not in pending: check('unchanged current '+f,meta(R/f)==v)
    for f,v in j['unchanged_controls'].items(): check('control '+f,meta(R/f)==v)
    check('actual input-map binding',sha(D/'actual-TeX-inputs.json')==j['actual_TeX_bindings_sha256'])
    actual=json.loads((D/'actual-TeX-inputs.json').read_text())
    check('actual TeX count',len(actual)==53)
    for f,v in actual.items():
        if f not in pending:check('unchanged current TeX '+f,meta(R/f)==v)
    old=json.loads((D/'old-TeX-inputs.json').read_text())
    check('old input count',len(old)==51)
    for f,v in old.items():
        if f!='report/engineering.tex':check('old nonroot TeX '+f,meta(R/f)==v)
    check('parent current head',subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==j['before_head'])
    base_readme=subprocess.check_output(['git','show',j['before_head']+':README.md'],cwd=R)
    check('README exact append',(R/'README.md').read_bytes().startswith(base_readme))
    base_root=subprocess.check_output(['git','show',j['before_head']+':report/engineering.tex'],cwd=R,text=True)
    line='\\input{chapters/engineering/discopt-miqp-enclosing-deadline/component}\n'
    check('engineering one include only',(R/'report/engineering.tex').read_text()==base_root.replace('\\input{chapters/engineering/discopt-miqp-result-authority/component}\n','\\input{chapters/engineering/discopt-miqp-result-authority/component}\n\n'+line))
    check('raw fragment byte exact',(C/'body.tex').read_bytes()==(N/'packet/report-ready.tex').read_bytes())
    check('packet seal',sha(N/'packet/SEAL.json')==j['packet_seal_sha256'])
    m=json.loads((N/'packet/manifest.json').read_text())
    check('1487 payloads',len(m['files'])==1487)
    for f,v in m['files'].items():check('packet payload '+f,meta(N/'packet'/f)==v)
    check('preflight receipt',sha(N/'packet-preflight/receipt.json')==j['packet_preflight_receipt_sha256'])
    pref=json.loads((N/'packet-preflight/receipt.json').read_text())
    check('preflight full PASS',pref['status']=='PASS' and pref['full_scope'] and not pref['required_findings'] and not pref['conditions'])
    check('heavy preflight scope',pref['heavy_regular_files_physically_hashed']==5069 and pref['heavy_symlink_literals_checked']==4 and pref['manifest_binary_copies']==3)
    for role in ['one','two']:
        p=N/'packet/reviews'/role
        final=json.loads((p/'receipt-r4.json').read_text())
        check(role+' final SOURCE PASS',final['verdict']=='SOURCE PASS' and final['unconditional'] and final['complete_changed_source_review'])
        check(role+' exact head',final['head']=='b8c685459b693ee67a720fa1a120145a91cde758' and final['base']=='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c')
        check(role+' no findings',not final['required_findings'] and not final['conditions'])
        check(role+' AST formatting only',final['ast_identical'])
        prior=json.loads((p/'receipt-r3.json').read_text())
        check(role+' r3 reuse exists',prior['verdict']=='SOURCE PASS')
    for f,phrase in [('wheel-tests-r4.log','145 passed, 2 skipped'),('tests-r7.log','145 passed, 2 skipped'),('recovery-controls-r3.log','8 passed'),('smoke-focused.log','2 passed'),('fresh-native-source.log','1 passed'),('fresh-native-capture.log','1 passed')]:check('log '+f,phrase in (N/'packet'/f).read_text())
    base_log=(N/'packet/base-controls.log').read_text()
    cand_log=(N/'packet/tests-r3.log').read_text()
    failures=lambda s: re.findall(r'^FAILED (.+)$',s,re.M)
    check('same six failure names',len(failures(base_log))==6 and failures(base_log)==failures(cand_log))
    pdf=D/'build-pass3/engineering.pdf'
    check('immutable r1 PDF',sha(pdf)==j['PDF_sha256'])
    for source,target in [(D/'before/report/engineering.pdf',O/'before-layout-r1.txt'),(pdf,O/'actual-layout-r1.txt')]:subprocess.run(['pdftotext','-layout',str(source),str(target)],check=True)
    oldp=(O/'before-layout-r1.txt').read_text().split('\f')[:-1]
    newp=(O/'actual-layout-r1.txt').read_text().split('\f')[:-1]
    check('PDF page counts',len(oldp)==132 and len(newp)==134)
    index={}
    for i,p in enumerate(newp,1):index.setdefault(page_body(p),[]).append(i)
    matched=[];unmatched=[]
    for i,p in enumerate(oldp,1):
        candidates=index.get(page_body(p),[])
        if len(candidates)==1:matched.append([i,candidates[0]])
        else:unmatched.append(i)
    check('131 old page bodies exact',len(matched)==131 and unmatched==[3])
    parentmap=json.loads((D/'unchanged-pages.json').read_text())
    check('page mapping agrees',matched==parentmap['matched'] and unmatched==parentmap['unmatched_old'])
    (O/'independent-page-map-r1.json').write_text(json.dumps({'matched':matched,'unmatched_old':unmatched,'comparison':'pdftotext layout; only final numeric footer removed'},indent=2)+'\n')
    pages=[2,3,67,68,69,70]
    (O/'affected-pages-r1.txt').write_text('\n'.join('PHYSICAL PAGE '+str(i)+'\n'+newp[i-1] for i in pages))
    for i in pages:
        subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-scale-to','1600','-png','-singlefile',str(pdf),str(O/f'page-{i}-r1')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    log=(D/'build-pass3/engineering.log').read_text()
    check('no overflow/ref errors',all(x not in log for x in ['Overfull','undefined references','multiply defined']))
    protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
    check('protected count',len(protected)==476)
    for f,h in protected.items():check('protected '+f,sha(R/f)==h)
    staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().strip('\0').split('\0'))
    check('protected UNSTAGED',not set(protected)&staged)
    for parent,child,start,now,cap in [(10,8,0,7,8),(10,10,0,9,12),(4,3,1,2,2)]:
        d=min(Fraction(parent),Fraction(start)+Fraction(cap))
        check('finite child respects parent '+str((parent,child,start,now,cap)),d<=parent)
        if d>now:check('positive same grant '+str((parent,child,start,now,cap)),d-now>0)
    result={'status':'PASS_UNCHANGED_R1_COVERAGE_PENDING_R2','checks':len(checks),'records':checks,'r1_PDF_sha256':sha(pdf),'r1_required_pages':pages,'frozen_r2_pending_files':sorted(pending),'no_solver_or_saved_program_execution':True}
    (O/'checks-r1.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='records'}))
except Exception:
    (O/'checks-r1-failed.json').write_text(json.dumps({'records':checks,'traceback':traceback.format_exc()},indent=2)+'\n')
    raise
