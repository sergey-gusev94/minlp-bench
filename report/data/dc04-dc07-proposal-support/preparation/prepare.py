"""New stdlib-only custody/static packaging. Never runs captured programs."""
from pathlib import Path
import hashlib, json, os, stat, subprocess

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=B/'report-dc04-dc07-proposal-20261031'
P=O/'proposed'
S='report/data/dc04-dc07-proposal-support'
def sha(b): return hashlib.sha256(b).hexdigest()
def load(p): return json.loads(p.read_bytes())
def put(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),str(p)
    p.write_bytes(b)
def js(p,j): put(p,(json.dumps(j,indent=2,ensure_ascii=False)+'\n').encode())
def record(p):
    b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
checks=[]
def check(ok,context):
    assert ok,context
    checks.append(context)
def verify_manifest(root,name):
    j=load(root/name);f=j['files']
    entries=f if isinstance(f,list) else [dict(path=k,**v) for k,v in f.items()]
    for v in entries:
        p=root/v['path']; b=p.read_bytes()
        check(len(b)==v['bytes'] and sha(b)==v['sha256'],str(p))
    for v in j.get('symlinks',[]):
        p=root/v['path'];check(p.is_symlink() and os.readlink(p)==v['target'],str(p))
    return len(entries)

task=B/'dc04-dc07-report-proposal-task-20261031/TASK.md'
check(sha(task.read_bytes())=='2d8d676c09bd96d9826e790877080b13a4d88843c82fd4ccf805ad7e8dd31f47','task binding')
root=load(B/'six-theory-report-intake-20261031/ROOT-intake.json')
publication=load(B/'im09-ot03-publication-20261031/remote-publication.json')
check(root['published_parent']==publication,'ROOT published parent exact saved receipt')
check(publication['head']=='b458640466936c2764738b2d2366c9ae372c155a','published context')
binding=load(B/'im09-ot03-publication-20261031/next-task-bindings.json')
check(any(x['path']==str(task) and x['sha256']==sha(task.read_bytes()) for x in binding),'ROOT release task binding')
packets={f:Path(root['families'][f]['packet']) for f in ['DC04','DC07']}
intakes={f:Path(root['families'][f]['intake']) for f in packets}
for f,p in packets.items():
    spec=root['families'][f];i=intakes[f]
    check(sha((p/spec['seal']).read_bytes())==spec['seal_sha256'],f+' seal')
    check(sha((i/'receipt.json').read_bytes())==spec['intake_receipt_sha256'],f+' receipt')
    check(sha((i/'output-manifest.json').read_bytes())==spec['intake_manifest_sha256'],f+' intake manifest')
    verify_manifest(i,'output-manifest.json')
    seal=load(p/spec['seal'])
    outer='MANIFEST.json' if f=='DC04' else 'packet-manifest.json'
    content='CONTENT-MANIFEST.json' if f=='DC04' else 'candidate-manifest.json'
    check(sha((p/outer).read_bytes())==seal['manifest_sha256' if f=='DC04' else 'packet_manifest_sha256'],f+' outer binding')
    digest=sha((p/content).read_bytes())
    check(digest==seal['reviewed_content_sha256' if f=='DC04' else 'candidate_manifest_sha256'],f+' reviewed content binding')
    verify_manifest(p,outer);verify_manifest(p,content)
    for review in seal['reviews']:
        check(sha((p/review['path']).read_bytes())==review['sha256'],f+' review '+review['path'])
        check(digest in (p/review['path']).read_text(),f+' prose binds final content')
    if f=='DC04':
        check(load(p/'reviews/a/review-manifest.json')['bound_content_manifest_sha256']==digest,'DC04 A final binding')
        check(load(p/'reviews/b/final-binding-results.json')['final_manifest_sha256']==digest,'DC04 B final binding')
        verify_manifest(p/'reviews/a','review-manifest.json')
    else:
        for rp in ['reviews/A/final-review.json','reviews/B/review.json']:
            check(load(p/rp)['candidate_manifest_sha256']==digest,'DC07 '+rp)
        check(sha((p/'logs/seal-verification.json').read_bytes())==seal['verification_log_sha256'],'DC07 verification log')

# Read-only protected-path Git query; neither status nor a Git write.
def protected():
    expected=load(B/'preserved-worktree.json')['files']
    check(len(expected)==476,'476 protected inventory')
    for rel,h in expected.items():check(sha((R/rel).read_bytes())==h,'protected '+rel)
    q=subprocess.run(['git','--no-optional-locks','-C',str(R),'diff','--cached','--name-only','-z','--',*expected],capture_output=True,check=True)
    check(not q.stdout,'protected paths UNSTAGED')
    return {'protected_exact_UNSTAGED':476,'legitimate_other_ROOT_changes_allowed':True,'query':'git --no-optional-locks diff --cached --name-only -z -- <476 exact paths>','stderr':q.stderr.decode()}
js(O/'protected-entry.json',protected())

# Snapshot originals once, storing identical regular bytes once. Aliases are
# physical known-within-capture identities, not just equal-content claims.
roots={f+'-packet':p for f,p in packets.items()}
roots.update({f+'-intake':p for f,p in intakes.items()})
roots.update({'task':task.parent,'ROOT-intake':B/'six-theory-report-intake-20261031'})
single=[B/'im09-ot03-publication-20261031'/x for x in ['remote-publication.json','next-task-bindings.json']]
single += [B/'preserved-worktree.json',R/'report/main.tex',R/'report/preamble/ot05-calibration.tex',R/'report/data/theory-roadmap/candidates.json']
entries=[];aliases={}
def capture(p,group,rel):
    s=p.lstat();mode=stat.S_IMODE(s.st_mode)
    e={'origin':str(p),'group':group,'path':rel,'mode':mode,'mtime_ns':s.st_mtime_ns}
    if stat.S_ISLNK(s.st_mode):
        e.update(type='symlink',target=os.readlink(p),bytes=s.st_size)
    elif stat.S_ISDIR(s.st_mode):
        e.update(type='directory',bytes=0);entries.append(e)
        for child in sorted(p.iterdir()):capture(child,group,(Path(rel)/child.name).as_posix())
        return
    else:
        check(stat.S_ISREG(s.st_mode),'regular capture '+str(p))
        b=p.read_bytes();h=sha(b);obj=f'{S}/custody/objects/{h}'
        check(len(b)<=32*1024*1024,'<=32MiB '+str(p))
        if not (P/obj).exists():put(P/obj,b);os.chmod(P/obj,0o444)
        alias=aliases.setdefault((s.st_dev,s.st_ino),'alias-'+str(len(aliases)+1))
        e.update(type='regular',bytes=len(b),sha256=h,object=obj,alias=alias)
    entries.append(e)
for group,p in roots.items():capture(p,group,'.')
for n,p in enumerate(single):capture(p,'context-'+str(n),p.name)
js(P/S/'custody/index.json',{'schema':1,'roots':{k:str(v) for k,v in roots.items()},'entries':entries,'limits':'Exact captured paths/types/content/mode/nanosecond mtime and known-within-capture aliases/link targets only. No uid/gid/xattr/original-inode/external-alias guarantee. DC07 historical reconstructed checker remains unauthenticated as an original/execution. Reconstructed trees are derived copies, never extra originals.'})

# Authenticate complete saved solver leaves, without mutable checkout reads.
sources=[]
for f,p in packets.items():
    if f=='DC04':
        maps=load(p/'inputs/source-authentication.json')
        leaves=[dict(x,solver=s,revision=v['revision'],captured=x['copy'],source_path=x['origin'].split(':',1)[1]) for s,v in maps.items() for x in v['files']]
    else:leaves=load(p/'inputs/source-map.json')
    for v in leaves:
        b=(p/v['captured']).read_bytes()
        check(len(b)==v['bytes'] and sha(b)==v['sha256'],f+' source '+v['captured'])
        check(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==v['git_blob'],f+' Git blob '+v['source_path'])
        # Tree membership is independently recomputed from complete saved listing.
        tree=p/('inputs/source/'+v['solver']+'/tree.txt' if f=='DC04' else 'inputs/'+v['solver']+'/tree.txt')
        if not tree.exists():
            candidates=list((p/'inputs/source'/v['solver']).glob('*tree*'))
            check(len(candidates)==1,'unique saved tree listing');tree=candidates[0]
        check(any(line.split('\t')[-1]==v['source_path'] and v['git_blob'] in line for line in tree.read_text().splitlines()),f+' exact tree member '+v['source_path'])
        sources.append(dict(family=f,solver=v['solver'],revision=v['revision'],source_path=v['source_path'],git_blob=v['git_blob'],captured_origin=str(p/v['captured']),**record(p/v['captured'])))
js(O/'source-leaves.json',{'leaves':sources,'scope':'All 37 assigned complete selected leaves freshly hashed against saved exact tree membership; full commit/tree-root authentication is reused from sealed bounded intakes. No new SOURCE vote, live source reads or source execution.'})

# Complete JSON map traversal and original text coverage, no scientific code.
mapread=[]
for p in (packets['DC04']/'model-maps').glob('*.json'):
    j=load(p);b=(packets['DC04']/'inputs/models'/j['file']).read_bytes()
    check(sha(b)==j['sha256'],'map original '+j['file'])
    mapread.append({'path':str(p),**record(p),'keys':{k:len(v) if isinstance(v,(dict,list)) else v for k,v in j.items()}})
for name in ['model-map.json','scip-base-input-map.json','improvements.json','source-dispositions.json','source-screen.json']:
    p=packets['DC07']/name;j=load(p)
    def count(v):
        return 1+sum(count(x) for x in (v.values() if isinstance(v,dict) else v)) if isinstance(v,(dict,list)) else 1
    mapread.append({'path':str(p),**record(p),'complete_JSON_nodes_read':count(j)})
js(O/'model-map-read.json',{'maps':mapread,'scope':'Complete saved maps parsed as inert data, not interpreted GAMS directives, generated scenarios, native numerical semantics or a new mathematical vote.'})

main=(R/'report/main.tex').read_bytes();preamble=main.split(b'\\begin{document}',1)[0]
put(O/'context/main.tex',main)
put(O/'component/preamble/ot05-calibration.tex',(R/'report/preamble/ot05-calibration.tex').read_bytes())
normal=[]
for f,p in packets.items():
    slug='dc04-feasible-affine-low-cycle-grids' if f=='DC04' else 'dc07-certified-scenario-grouping-completion'
    base=f'report/data/{slug}'
    i=intakes[f];prefix=i/('exact-article-prefix.tex' if f=='DC04' else 'standalone-prefix.tex')
    suffix=i/('exact-article-suffix.tex' if f=='DC04' else 'standalone-suffix.tex')
    body=(i/'exact-article-body.tex').read_bytes(); spec=root['families'][f]
    check(len(body)==spec['body_bytes'] and sha(body)==spec['body_sha256'],f+' body exact')
    check(prefix.read_bytes()+body+suffix.read_bytes()==(p/'report-ready.tex').read_bytes(),f+' invertible normalization')
    for name,b in [('body.tex',body),('standalone-prefix.tex',prefix.read_bytes()),('standalone-suffix.tex',suffix.read_bytes())]:put(P/base/'normalization'/name,b)
    title='DC04: feasible affine grids and low cyclic-block rank' if f=='DC04' else 'DC07: certified scenario grouping and complete original replay'
    context='''This private proposal uses published parent \\nolinkurl{b458640466936c2764738b2d2366c9ae372c155a} and the authenticated ROOT intake. Adoption, actual integration review and publication remain with ROOT. The complete article body below is unchanged; its pending flags, report identities and counts describe capture time. Its two final scoped reviews are reused; this proposal supplies no new mathematical, SOURCE, DATA, whole-report or baseline vote. Discopt and SCIP each remain DEFERRED with \\nolinkurl{ready_for_code=false}. Native speed is unestablished and both feature comparison holds remain.
'''
    limits=('''The self-contained result is the finite original-feasible affine-grid certificate, paid network transfer and endpoint reduction. The generic graded/FPT controller remains an unchanged unproved antecedent interface. Integer-dependent, nonlinear and extra feasibility rows are excluded. Complete GAMS base-text lexical accounting leaves directives unexpanded and establishes no executed semantics or native admission. The 165,747 intake checks are mostly metadata/line/equation accounting, not mathematical cases. No useful complete native application, new grid consumer or total payoff is established.
''' if f=='DC04' else '''Historical evidence limitation: checker-v1 source and result are unauthenticated reconstructions from a retained edit command, and its old hard-domain diagnostic was vacuous. No contemporaneous original digest or execution authentication is supplied for that reconstruction. Final mathematics, current sources and final results are separately bound and do not rely on that test. Complete authenticated historical originals/executions are not claimed; final mathematical acceptance does not cure a historical retention limit.

Every original scenario requires completion at one common first-stage state under a uniform original response identity and simultaneous cost/load selector. Low dimension and callbacks alone do not establish this. Hard-row, original reserve capacity and moment authority remain separate. Discopt's direct newsvendor scalar baseline is preferred for its complete source template; SCIP generated original realizations and an additive response proof remain absent. No total native payoff is qualified.
''')
    ns=f.lower();helper='dcfour' if f=='DC04' else 'dcseven'
    wrapper='\\chapter{'+title+'}\n\\label{chapter:'+slug+'}\n\\section*{Current proposal and evidence limits}\n'+context+'\n'+limits+r'''
\begingroup
\makeatletter
\let\PREFIXsavedlabel\label
\renewcommand{\label}[1]{\PREFIXsavedlabel{NAMESPACE:#1}}
\let\PREFIXsavedtarget\hypertarget
\renewcommand{\hypertarget}[2]{\PREFIXsavedtarget{NAMESPACE:#1}{#2}}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\c@secnumdepth=-\@m\relax
\makeatother
\input{BODY}
\endgroup
\section*{Evidence custody and later gates}
The evidence index retains every surviving assigned packet and intake file, complete source/model maps, both final scoped reviews, earlier candidates, failures and full review preparation. Standalone prefix/body/suffix recomposition is invertible. Reconstruction is data-only; retained programs were neither run nor imported. All acquisition, exact arithmetic, global bounds, original feasibility replay, output, refusals and invalidation costs remain charged separately for each solver.
\href{data/dc04-dc07-proposal-support/EVIDENCE.md}{Evidence index and portable custody limits}. ROOT owns actual application, affected-page/reference review, publication and any later native gate. No merge is authorized.
'''
    wrapper=wrapper.replace('PREFIX',helper).replace('NAMESPACE',ns).replace('BODY',base.removeprefix('report/')+'/normalization/body')
    put(P/'report/chapters'/f'{slug}.tex',wrapper.encode())
    normal.append({'family':f,'chapter':f'report/chapters/{slug}.tex','body':base+'/normalization/body.tex','prefix':base+'/normalization/standalone-prefix.tex','suffix':base+'/normalization/standalone-suffix.tex','body_record':record(P/base/'normalization/body.tex'),'standalone_record':record(p/'report-ready.tex'),'unchanged_body':True,'namespace':ns,'label_anchor_pairs':14,'body_refs':0,'equation_tags':[] if f=='DC04' else list(range(1,18))})
    # Only assigned components built, using actual report preamble and sentinel contracts.
    component=preamble+b'\\begin{document}\n\\setcounter{chapter}{77}\n\\setcounter{section}{3}\n\\setcounter{equation}{8}\n\\setcounter{secnumdepth}{2}\n\\setcounter{tocdepth}{1}\n\\tableofcontents\n\\clearpage\n'
    component+=('\\input{chapters/'+slug+'}\n').encode()
    component+=b'\\typeout{CONTRACT-SECNUMDEPTH=\\arabic{secnumdepth}}\n\\typeout{CONTRACT-EQUATION=\\arabic{equation}}\n\\appendix\n\\chapter{Appendix contract sentinel}\n\\label{sentinel:appendix}\n\\section{Numbering and helper restoration}\n\\label{sentinel:section}\n\\typeout{CONTRACT-APPENDIX=\\thechapter}\n\\typeout{CONTRACT-SECTION=\\thesection}\n\\ifdefined\\tightlist\\errmessage{tightlist leaked}\\fi\n\\ifdefined\\'+helper.encode()+b'savedlabel\\errmessage{label helper leaked}\\fi\n\\end{document}\n'
    put(O/'component'/f'{ns}.tex',component)
js(O/'normalization.json',{'components':normal,'normalization':'Zero token or body-byte changes. Namespacing only through group-local label/hypertarget wrappers; no body refs. Group-local primitive secnumdepth assignment, tightlist and enumerate helpers. No article preamble imported.'})
append=''.join('\\include{'+x['chapter'].removeprefix('report/').removesuffix('.tex')+'}\n' for x in normal).encode()+b'\n'
check(main.count(b'\\appendix')==1,'unique appendix insertion')
put(P/'report/main.tex',main.replace(b'\\appendix',append+b'\\appendix',1))

# Family-only guidance has exact per-entry preimages; it never overwrites registry.
candidates=load(R/'report/data/theory-roadmap/candidates.json')
families=candidates['families'];proposals=[]
for f in packets:
    old=next(x for x in families if x['id']==f);new=json.loads(json.dumps(old))
    new['assessment']=('Finite original-feasible clipped-affine grid, paid low cyclic-block-rank metric/width transfer and endpoint reduction are reviewed. Generic graded/FPT controller is an unchanged unproved antecedent interface. Complete selected GAMS base texts fail the domain grammar; lexical maps are not executed semantics. Both exact-grid consumers and native total payoff remain unestablished.' if f=='DC04' else 'Reviewed finite-atom signed response bounds, exact rank-fragment cover and original reserve correction require uniform original response identity, simultaneous selector and all-original completion at one common state. Direct source-template newsvendor baseline dominates the small Discopt example; SCIP realized scenarios/additive proof remain absent. Historical checker-v1 reconstruction and vacuous-test limits remain explicit. No paying native comparison is qualified.')
    new['report_integration']='proposed; ROOT actual adoption pending'
    new['report_source_leaf']=next(x['body'] for x in normal if x['family']==f)
    new['report_source_sha256']=root['families'][f]['body_sha256']
    new['both_native_ports']='DEFERRED';new['ready_for_code']=False
    proposals.append({'id':f,'preimage_entry':old,'replacement_entry':new,'preimage_canonical_sha256':sha(json.dumps(old,sort_keys=True,separators=(',',':')).encode()),'postimage_canonical_sha256':sha(json.dumps(new,sort_keys=True,separators=(',',':')).encode()),'source_leaf_binding':next(x for x in normal if x['family']==f)})
js(O/'family-entry-replacements.json',{'status':'UNAPPLIED_GUIDANCE_ONLY','target':'report/data/theory-roadmap/candidates.json','captured_whole_file':record(R/'report/data/theory-roadmap/candidates.json'),'operations':proposals,'all_other_entries_must_remain_exact':True,'counts_not_applied':{'pair_alone':{'integrated':38,'remaining':7,'slots':[7,0,69,14],'discopt':[4,0,34,7],'scip':[3,0,35,7]},'all_three_pairs_later':{'integrated':42,'remaining':3,'slots':[7,0,77,6],'discopt':[4,0,38,3],'scip':[3,0,39,3]}},'ROOT_composes_actual_state':True})
js(O/'authentication.json',{'passed':len(checks),'checks':checks,'ROOT_intake':record(B/'six-theory-report-intake-20261031/ROOT-intake.json'),'intake_reviews_reused':True,'new_math_SOURCE_DATA_native_vote':False})
print('Prepared exact assigned bodies, original custody and family-only guidance.')
