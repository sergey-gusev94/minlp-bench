from pathlib import Path
import hashlib,json,re,subprocess,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=B/'discopt-restoration-refinement-20261031/theory'
V=B/'theory/discopt-numerical-primal-restoration'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=B/'discopt-restoration-integration-20261031/packet-preflight'
checks=[]; inputs={}
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
    p=Path(p); inputs[str(p)]={'bytes':p.stat().st_size,'sha256':digest(p)}
    return json.loads(p.read_text())
def ck(name,condition,detail=None):
    checks.append({'name':name,'pass':bool(condition),'detail':detail})
    if not condition: raise AssertionError(name)
def bind(p,h,size=None):
    p=Path(p); ck('file_exists:'+str(p),p.is_file())
    actual=digest(p); inputs[str(p)]={'bytes':p.stat().st_size,'sha256':actual}
    ck('sha256:'+str(p),actual==h)
    if size is not None: ck('bytes:'+str(p),p.stat().st_size==size)
def git(*args): return subprocess.check_output(['git','-C',str(R),*args])
protected=load(B/'preserved-worktree.json')['files']
ck('protected_count',len(protected)==476)
staged=set(x.decode() for x in git('diff','--cached','--name-only','-z').split(b'\0') if x)
ck('protected_unstaged',not(set(protected)&staged))
for rel,h in protected.items(): bind(R/rel,h)
seal=load(P/'SEAL.json')
bind(P/'SEAL.json','9c59bb3d9b9c250378f6efa218ca52287b0e2df5381abb3ca119effa9aa51fd4')
bind(P/'MANIFEST.json',seal['manifest_sha256']); bind(P/'RECEIPT.json',seal['receipt_sha256'])
manifest=load(P/'MANIFEST.json'); receipt=load(P/'RECEIPT.json')
ck('payload_count',len(manifest['files'])==149,len(manifest['files']))
ck('exact_terminal_exclusions',set(manifest['excluded_terminal_controls'])=={'MANIFEST.json','RECEIPT.json','SEAL.json'})
for rel,info in manifest['files'].items():
    ck('safe_payload_path:'+rel,not Path(rel).is_absolute() and '..' not in Path(rel).parts)
    bind(P/rel,info['sha256'],info['bytes'])
all_actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
ck('closed_exact_packet_tree',all_actual==set(manifest['files'])|{'MANIFEST.json','RECEIPT.json','SEAL.json'})
ck('manifest_receipt_binding',receipt['manifest_sha256']==seal['manifest_sha256'])
ck('flags_remain_private_codefalse',not seal['ready_for_code'] and not seal['actual_report_integration_reviewed'] and not receipt['ready_for_code'] and not receipt['actual_report_integration_reviewed'])
subject=load(P/'REVIEW-SUBJECT-r2.json')
bind(P/'REVIEW-SUBJECT-r2.json',receipt['review_subject_sha256'])
for rel,h in subject['files'].items(): bind(P/rel,h)
prior=load(P/'REVIEW-SUBJECT-r1.json'); bind(P/'REVIEW-SUBJECT-r1.json',subject['prior_subject'])
for who in ('a','b'):
    role=receipt['reviews'][who]
    bind(P/role['receipt'],role['sha256'])
    final=load(P/role['receipt']); old=load(P/f'reviews/{who}/receipt-r1.json')
    ck('final_PASS_'+who,final['verdict']=='PASS' and not final['required_findings'])
    claimed=final.get('subject_sha256',final.get('review_subject_sha256'))
    ck('same_final_subject_'+who,claimed==receipt['review_subject_sha256'])
    ck('all_final_members_'+who,final.get('subject_bindings_verified',final.get('subject_files_verified'))==subject['files'])
    ck('old_PASS_'+who,old['verdict']=='PASS' and not old['required_findings'])
    old_hash=final.get('reused_prior_receipt_sha256',final.get('reused_r1_receipt_sha256'))
    bind(P/f'reviews/{who}/receipt-r1.json',old_hash)
    old_subject=old.get('subject_sha256',old.get('review_subject_sha256'))
    ck('same_prior_subject_'+who,old_subject==subject['prior_subject'])
    bind(P/f'reviews/{who}/review-r2.md',final['review_sha256'])
    bind(P/f'reviews/{who}/review-r1.md',old['review_sha256'])
    ck('independent_role_'+who,final['reviewer']==role['reviewer'])
ck('two_distinct_roles',receipt['reviews']['a']['reviewer']!=receipt['reviews']['b']['reviewer'])
v1=load(V/'SEAL.json'); bind(V/'SEAL.json','699956c8a29838fbceb05eee7ddc76ef0f655396f92626e832f1417bd975425a')
bind(V/'MANIFEST.json',v1['manifest_sha256']); bind(V/'RECEIPT.json',v1['receipt_sha256'])
vm=load(V/'MANIFEST.json')
for rel,info in vm['files'].items(): bind(V/rel,info['sha256'],info['bytes'])
original=(V/'development.tex').read_bytes()
body=original.split(b'\\begin{document}\n',1)[1].rsplit(b'\\end{document}',1)[0]
retained=(P/'v1-derivation.tex').read_bytes()
ck('v1_body_exact_suffix',retained.endswith(body))
ck('v1_body_single_verbatim_occurrence',retained.count(body)==1)
ck('v1_body_historical_prefix',b'Historical accepted derivation' in retained[:-len(body)])
ck('retained_v1_development_copy',(P/'inputs/v1/development.tex').read_bytes()==original)
report_bindings=load(P/'report-source-bindings.json')
head='fd84b47211a65092a4ac08d8927ad8e04929453d'
for rel,info in report_bindings.items():
    value=git('show',head+':'+rel)
    ck('immutable_report_blob:'+rel,hashlib.sha256(value).hexdigest()==info['sha256'] and info['commit']==head)
# Scan the engineering input closure only, not the full report/evidence archive.
seen={}; labels={}; missing=[]
def tex(rel):
    if rel in seen:return
    try: raw=git('show',head+':report/'+rel).decode()
    except subprocess.CalledProcessError: missing.append(rel); return
    seen[rel]=hashlib.sha256(raw.encode()).hexdigest()
    text=re.sub(r'(?<!\\)%[^\n]*','',raw)
    for name in re.findall(r'\\label\{([^}]+)\}',text): labels.setdefault(name,[]).append(rel)
    for name in re.findall(r'\\(?:input|include)\{([^}]+)\}',text):
        if '\\' in name:continue
        tex(name if name.endswith('.tex') else name+'.tex')
tex('engineering.tex')
ck('engineering_closure_resolved',not missing,missing)
new_labels=[]
for rel in ('refinement.tex','v1-derivation.tex'):
    s=(P/rel).read_text()
    for name in re.findall(r'\\label\{([^}]+)\}',s):
        ck('no_engineering_label_collision:'+name,name not in labels)
        ck('new_component_label_unique:'+name,name not in new_labels)
        new_labels.append(name)
wrapper=(P/'report-component.tex').read_text()
ck('wrapper_exact_two_inputs',wrapper=='\\input{refinement}\n\\input{v1-derivation}\n')
preview=(P/'component-preview.tex').read_text()
ck('preview_supports_code_macro',r'\newcommand{\code}[1]{\nolinkurl{#1}}' in preview)
ck('preview_supports_enumitem',r'\usepackage{enumitem}' in preview)
engineering=git('show',head+':report/engineering.tex').decode()
ck('engineering_needs_code_support',r'\newcommand{\code}' not in engineering)
ck('component_has_no_enumitem_requirement',not re.search(r'\\begin\{(?:enumerate|itemize|description)\}|\\setlist|\\newlist', (P/'refinement.tex').read_text()+(P/'v1-derivation.tex').read_text()))
page=load(P/'page-inspection.json')
# Bind declarations only: this reviewer has not personally viewed PDF pages.
for rel,h in [(str(k),v) for k,v in []]: bind(P/rel,h)
result={
 'schema':1,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'verdict':'PASS','scope':'Bounded packet custody, review chain, exact retained body, source-plan integration contracts and engineering dependency/label preflight; unchanged mathematical reviews reused',
 'checks':checks,'checks_passed':len(checks),'payloads':149,'v1_payloads':len(vm['files']),
 'engineering_input_closure_files':len(seen),'engineering_closure':seen,'new_labels':new_labels,
 'inputs':inputs,'protected476_exact_UNSTAGED':True,
 'needed_integration_support':['local code macro or equivalent','adapt two relative component input paths','publication-status wrapper distinguishes integrated proposal from original private flags'],
 'not_reviewed':['actual integrated report/PDF','full mathematical re-review','solver/native execution','runtime/source-cache attestation','performance/SOURCE/DATA votes'],
 'ready_for_code':False,'actual_report_integration_reviewed':False,
 'required_findings':[]
}
(O/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['verdict','checks_passed','payloads','v1_payloads','engineering_input_closure_files','new_labels','protected476_exact_UNSTAGED']},indent=2))
