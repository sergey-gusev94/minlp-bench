"""Fresh data-only reconstruction and static integrity checks. Stdlib only."""
from pathlib import Path
import os,stat,json,hashlib,re,subprocess
O=Path(__file__).parent;P=O/'proposed';B=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
S='report/data/dc04-dc07-proposal-support'
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
checks=[]
def ck(v,s):
    assert v,s
    checks.append(s)
def emit(p,j):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(j,indent=2)+'\n')
idx=load(P/S/'custody/index.json');dest=O/'reconstructed-originals'
ck(not dest.exists(),'fresh absent reconstruction destination');dest.mkdir()
aliases={};paths={};dirs=[]
for e in idx['entries']:
    p=dest/e['group']/e['path'];paths[e['origin']]=p
    if e['type']=='directory':p.mkdir(parents=True,exist_ok=True);dirs.append((p,e));continue
    p.parent.mkdir(parents=True,exist_ok=True)
    if e['type']=='symlink':os.symlink(e['target'],p)
    else:
        b=(P/e['object']).read_bytes();ck(len(b)==e['bytes'] and sha(b)==e['sha256'],'object '+e['origin'])
        if e['alias'] in aliases:os.link(aliases[e['alias']],p)
        else:p.write_bytes(b);aliases[e['alias']]=p
        os.chmod(p,e['mode'])
    os.utime(p,ns=(e['mtime_ns'],e['mtime_ns']),follow_symlinks=False)
for p,e in reversed(dirs):
    os.chmod(p,e['mode']);os.utime(p,ns=(e['mtime_ns'],e['mtime_ns']))
def inspect(p,e,stage):
    st=p.lstat();ck(stat.S_IMODE(st.st_mode)==e['mode'] and st.st_mtime_ns==e['mtime_ns'],stage+' metadata '+e['origin'])
    kind='symlink' if stat.S_ISLNK(st.st_mode) else 'directory' if stat.S_ISDIR(st.st_mode) else 'regular'
    ck(kind==e['type'],stage+' type '+e['origin'])
    if kind=='symlink':ck(os.readlink(p)==e['target'] and st.st_size==e['bytes'],stage+' link '+e['origin'])
    elif kind=='regular':ck(st.st_size==e['bytes'] and sha(p.read_bytes())==e['sha256'],stage+' bytes '+e['origin'])
for e in idx['entries']:
    inspect(paths[e['origin']],e,'reconstructed');inspect(Path(e['origin']),e,'surviving origin')
reconstructed_alias={}
for e in idx['entries']:
    if e['type']=='regular':
        st=paths[e['origin']].stat();v=(st.st_dev,st.st_ino)
        ck(reconstructed_alias.setdefault(e['alias'],v)==v,'reconstructed alias '+e['origin'])
ck(len(set(reconstructed_alias.values()))==len(reconstructed_alias),'no false physical aliases')
for group,origin in idx['roots'].items():
    def closure(p):
        out=[]
        for d,ds,fs in os.walk(p,followlinks=False):
            for n in ds+fs:out.append(str((Path(d)/n).relative_to(p)))
        return sorted(out)
    ck(closure(Path(origin))==closure(dest/group),'complete tree closure '+group)

root=load(B/'six-theory-report-intake-20261031/ROOT-intake.json')
ck(root['published_parent']==load(B/'im09-ot03-publication-20261031/remote-publication.json'),'ROOT release receipt exact')
task=B/'dc04-dc07-report-proposal-task-20261031/TASK.md'
ck(sha(task.read_bytes())=='2d8d676c09bd96d9826e790877080b13a4d88843c82fd4ccf805ad7e8dd31f47','task exact')
for f in ['DC04','DC07']:
    sp=root['families'][f];p=Path(sp['packet']);i=Path(sp['intake']);seal=load(p/sp['seal'])
    ck(sha((p/sp['seal']).read_bytes())==sp['seal_sha256'],f+' seal')
    ck(sha((i/'receipt.json').read_bytes())==sp['intake_receipt_sha256'],f+' receipt')
    ck(sha((i/'output-manifest.json').read_bytes())==sp['intake_manifest_sha256'],f+' intake manifest')
    outer='MANIFEST.json' if f=='DC04' else 'packet-manifest.json';content='CONTENT-MANIFEST.json' if f=='DC04' else 'candidate-manifest.json'
    ck(sha((p/outer).read_bytes())==seal['manifest_sha256' if f=='DC04' else 'packet_manifest_sha256'],f+' outer binding')
    h=sha((p/content).read_bytes());ck(h==seal['reviewed_content_sha256' if f=='DC04' else 'candidate_manifest_sha256'],f+' final content binding')
    for r,n in [(p,outer),(p,content),(i,'output-manifest.json')]:
        j=load(r/n)['files'];j=j if isinstance(j,list) else [dict(path=k,**v) for k,v in j.items()]
        for v in j:
            b=(r/v['path']).read_bytes();ck(len(b)==v['bytes'] and sha(b)==v['sha256'],'manifest '+str(r/v['path']))
    for v in seal['reviews']:
        b=(p/v['path']).read_bytes();ck(sha(b)==v['sha256'] and h.encode() in b,'final scoped review '+str(p/v['path']))
    if f=='DC04':
        ck(load(p/'reviews/a/review-manifest.json')['bound_content_manifest_sha256']==h,'A final DC04')
        ck(load(p/'reviews/b/final-binding-results.json')['final_manifest_sha256']==h,'B final DC04')
    else:
        for n in ['reviews/A/final-review.json','reviews/B/review.json']:ck(load(p/n)['candidate_manifest_sha256']==h,n)

# Read all lines, statements, equations and references from both complete saved
# maps. This is lexical/static coverage; no GAMS directives are executed.
mapcounts=[]
for p in (Path(root['families']['DC04']['packet'])/'model-maps').glob('*.json'):
    j=load(p);b=(p.parent.parent/'inputs/models'/j['file']).read_bytes();lines=b.splitlines(keepends=True)
    ck(len(lines)==len(j['line_map']),'line count '+j['file']);offset=0
    for n,(line,v) in enumerate(zip(lines,j['line_map']),1):
        ck(v['line']==n and v['start']==offset and v['end']==offset+len(line),'line span '+j['file']+':'+str(n));offset+=len(line)
    last=0
    for n,v in enumerate(j['statements']):
        ck(v['start']==last and v['end']>last and v['text'].rstrip().endswith(';'),'statement span '+j['file']+':'+str(n));last=v['end']
    for name,v in j['equations'].items():
        text=j['statements'][v['statement']]['text'];ck(re.search(r'\b'+re.escape(name)+r'\s*\.\.',text,re.I) is not None,'equation identity '+j['file']+':'+name)
        ck(all(x in j['variables'] for x in v['variables']),'equation declared refs '+j['file']+':'+name)
    mapcounts.append({'file':j['file'],'lines':len(lines),'variables':len(j['variables']),'equations':len(j['equations']),'statements':len(j['statements']),'directives_unexpanded':len(j['uninterpreted_directives'])})

normal=load(O/'normalization.json')['components'];static=[]
for n in normal:
    body=(P/n['body']).read_bytes();f=n['family'];spec=root['families'][f]
    ck(len(body)==spec['body_bytes'] and sha(body)==spec['body_sha256'],f+' unchanged complete body')
    ck((P/n['prefix']).read_bytes()+body+(P/n['suffix']).read_bytes()==(Path(spec['packet'])/'report-ready.tex').read_bytes(),f+' standalone exact recompose')
    labels=re.findall(rb'\\label\{([^}]+)\}',body);anchors=re.findall(rb'\\hypertarget\{([^}]+)\}',body)
    ck(labels==anchors and len(labels)==14 and len(set(labels))==14,f+' all exact label/anchor pairs')
    ck(not re.findall(rb'\\(?:ref|eqref|autoref|cref|Cref|pageref|hyperlink|hyperref)\b',body),f+' zero body refs')
    tags=re.findall(rb'\\tag\{([^}]+)\}',body);ck(tags==([] if f=='DC04' else [str(x).encode() for x in range(1,18)]),f+' exact tags')
    static.append({'family':f,'labels':[x.decode() for x in labels],'tags':[x.decode() for x in tags],'body_sha256':sha(body)})
pre=(O/'context/main.tex').read_bytes();post=(P/'report/main.tex').read_bytes()
addition=''.join('\\include{'+x['chapter'].removeprefix('report/').removesuffix('.tex')+'}\n' for x in normal).encode()+b'\n'
ck(pre.replace(b'\\appendix',addition+b'\\appendix',1)==post,'only two assigned includes appended before appendix')
replacements=load(O/'family-entry-replacements.json')
candidate=load(R/'report/data/theory-roadmap/candidates.json')['candidates']
for v in replacements['operations']:ck(next(x for x in candidate if x['id']==v['id'])==v['preimage_entry'],'family preimage '+v['id'])
expected=load(B/'preserved-worktree.json')['files']
for rel,h in expected.items():ck(sha((R/rel).read_bytes())==h,'protected '+rel)
q=subprocess.run(['git','--no-optional-locks','-C',str(R),'diff','--cached','--name-only','-z','--',*expected],capture_output=True,check=True);ck(not q.stdout,'protected exact UNSTAGED')
emit(O/'reconstruction-audit.json',{'status':'PASS','fresh_complete_data_only_reconstruction':True,'entries':len(idx['entries']),'regular_files':sum(e['type']=='regular' for e in idx['entries']),'symlinks':sum(e['type']=='symlink' for e in idx['entries']),'within_capture_alias_groups':len(aliases),'portable_limits':idx['limits'],'all_surviving_origin_metadata_still_exact':True,'checks':len(checks),'map_counts':mapcounts,'static_components':static,'protected_exact_UNSTAGED':476,'saved_programs_executed_or_imported':False,'new_math_SOURCE_DATA_whole_report_vote':False})
emit(O/'authentication.json',{'passed':len(checks),'records':checks})
print('PASS:',len(checks),'static/custody checks; all originals reconstructed as inert data.')
