from pathlib import Path
import json, hashlib, re, subprocess, os
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'final-three-DATA-integration-20261031'
A=B/'final-three-DATA-actual-review-20261031'
N=R/'report/data/final-three-DATA-actual-integration-20261031'
T=R/'report/data/final-three-jc10-dc05-dc09-20261031'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):
    with p.open('x') as f: json.dump(z,f,indent=2); f.write('\n')
checks=[]
def ck(n,v): checks.append({'check':n,'pass':bool(v)})
entry=json.loads((A/'entry-binding.json').read_text())
binding=json.loads((D/'actual-input-binding.json').read_text())
ck('Frozen actual PDF unchanged',h(D/'actual-report.pdf')==h(R/'report/main.pdf')==entry['PDF_sha256'])
ck('Actual input-binding unchanged',h(D/'actual-input-binding.json')==entry['input_binding_sha256'])
ck('Exact application unchanged',h(D/'composed-application.json')==entry['application_sha256'])
for f,x in entry['source_inputs'].items(): ck('Exit source '+f,h(R/f)==x['sha256'] and (R/f).stat().st_size==x['bytes'])
for x in entry['postimages']:
    p=R/x['target']; b=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes()
    ck('Exit postimage '+x['target'],len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'])
staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for f,x in prot.items(): ck('Exit protected exact UNSTAGED '+f,h(R/f)==x and f not in staged)
ck('Parent HEAD unchanged',subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==entry['HEAD'])
ck('1960 extracted pages',len((A/'actual-layout.txt').read_text().split('\f'))-1==1960)
index=json.loads((T/'custody/index.json').read_text()); records={(x['root'],x['path']):x for x in index['entries']}
auth=A/'reused-authority'; auth.mkdir()
def recover(root,path):
    x=records[(root,path)]; parts=[]
    for part in x['parts']:
        b=(T/'custody'/part['locator']).read_bytes()
        ck('Authority part '+root+'/'+path,hashlib.sha256(b).hexdigest()==part['sha256'] and len(b)==part['bytes']); parts.append(b)
    b=b''.join(parts); ck('Authority bytes '+root+'/'+path,len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']); return b
nav=json.loads((T/'evidence-navigation.json').read_text()); bodybind=json.loads((T/'body-bindings.json').read_text())
authority=[]
for family in ['jc10','dc05','dc09']:
    f=R/f'report/chapters/evidence/{family}-complete-body.tex'; bb=f.read_bytes(); v=bodybind[family]
    ck('Complete body '+family,len(bb)==v['body_bytes'] and h(f)==v['body_sha256'])
    original=recover('packet-'+family,'report-ready.tex')
    prefix=(T/family/'article-prefix.tex').read_bytes(); suffix=(T/family/'article-suffix.tex').read_bytes()
    ck('Original article body recomposition '+family,prefix+bb+suffix==original)
    for s in nav[family]['subjects']+[nav[family]['intake_receipt'],nav[family]['intake_limits']]:
        b=recover(s['root'],s['path']); ck('Navigation authority binding '+s['root']+'/'+s['path'],hashlib.sha256(b).hexdigest()==s['sha256'] and len(b)==s['bytes'])
        if '/reviews/' in '/'+s['path'] or s['root'].startswith('intake-'):
            out=auth/(s['root']+'--'+s['path'].replace('/','--')); out.write_bytes(b)
            authority.append({'root':s['root'],'path':s['path'],'sha256':s['sha256'],'local':str(out.relative_to(A))})
    wrapper=(R/f'report/chapters/{family}-final-evidence.tex').read_text(); body=bb.decode()
    pairs=re.findall(r'\\edef\\FinalSaved(\w+)\{\\number\\value\{([^}]+)\}\}',wrapper)
    ck('14 content counters plus secnumdepth restored '+family,len(pairs)==15 and all('\\setcounter{'+n+'}{\\FinalSaved'+s+'}' in wrapper for s,n in pairs))
    ck('Local group encloses complete body '+family,wrapper.count('\\begingroup')==wrapper.count('\\endgroup')==1 and wrapper.index('\\begingroup')<wrapper.index('\\input{chapters/evidence/')<wrapper.index('\\endgroup'))
    if family!='dc09':
        labels=re.findall(r'\\label\{([^}]+)\}',body); aliases=re.findall(r'\\hypertarget\{([^}]+)\}',body)
        ck('Paired namespaced local labels '+family,labels==aliases and len(labels)==(11 if family=='jc10' else 16))
        ck('No body reference depending on custom aliases '+family,not re.search(r'\\(?:ref|pageref|hyperlink|eqref)\{',body))
        ck('Namespaced labels and equations '+family,'{final-'+family+'-#1}' in wrapper and '{final-'+family+'.\\arabic{equation}}' in wrapper)
    else: ck('DC09 has no local anchors tags or helper definitions',not re.search(r'\\(?:label|hypertarget|tag|newcommand|renewcommand)\b',body))
    if family=='dc05': ck('DC05 scoped wrap for complete 11 verbatim blocks',body.count('\\begin{verbatim}')==body.count('\\end{verbatim}')==11 and 'breaklines=true,breakanywhere=true' in wrapper)
    if family=='jc10': ck('JC10 manual tags 1 through 8',re.findall(r'\\tag\{([^}]+)\}',body)==[str(i) for i in range(1,9)])
dump(A/'reused-authority-bindings.json',authority)
judgment=json.loads((N/'ROOT-SCIP-DATA-judgment.json').read_text()); official=[]
for side in ['a','b']:
    p=N/'official-DATA'/side; seal=json.loads((p/'SEAL.json').read_text()); receipt=json.loads((p/'receipt.json').read_text()); v=judgment['reviews'][side]
    ck('Official '+side+' receipt bound by seal and ROOT',h(p/'receipt.json')==seal['receipt_sha256']==v['receipt_sha256'])
    ck('Official '+side+' exact manifest',h(p/'output-manifest.json')==seal['manifest_sha256']==v['manifest_sha256'])
    ck('Official '+side+' complete unconditional PASS',receipt.get('status',receipt.get('verdict'))=='PASS' and receipt['full_scope'] and receipt.get('unconditional',receipt.get('unconditional_for_declared_scope')) and not receipt['required_findings'] and not receipt['conditions'])
    ck('Official '+side+' exact review prose',h(p/'review.md')==v['review_md_sha256'])
    ck('Official '+side+' exact structured review',h(p/'review.json')==v['review_json_sha256'])
    manifest=json.loads((p/'output-manifest.json').read_text())['files']
    items=manifest.items() if isinstance(manifest,dict) else [(x['path'],x) for x in manifest]
    for path,x in items: ck('Official '+side+' payload '+path,h(p/path)==x['sha256'] and (p/path).stat().st_size==x['bytes'])
    official.append({'side':side,'receipt_sha256':h(p/'receipt.json'),'manifest_sha256':h(p/'output-manifest.json'),'review_md_sha256':h(p/'review.md')})
dump(A/'official-authority-bindings.json',official)
ck('ROOT accepts DATA only with both holds',judgment['official_DATA_accepted'] and not judgment['optional_feature_decision_or_family_admission_added'] and not judgment['baseline_transition_approved'] and judgment['both_feature_comparison_holds_remain'])
w=json.loads((N/'work-remaining.json').read_text()); old=json.loads((R/w['parent_checkpoint']['path']).read_text())
ck('Exact old snapshot bound',h(R/w['parent_checkpoint']['path'])==w['parent_checkpoint']['sha256'])
ck('45 ordered families retained',len(w['families'])==45 and [x['family'] for x in w['families']]==[x['family'] for x in old['families']])
ck('Only three family records changed',{x['family'] for x,y in zip(w['families'],old['families']) if x!=y}=={'JC10','DC05','DC09'})
ck('Seven original admissions exact',w['accepted_first_admissions']==old['accepted_first_admissions'] and len(w['accepted_first_admissions'])==7)
c=w['counts']; ck('45 completed zero remaining',c['completed_report_theory_packets']==45 and c['remaining_family_theory_source_packets']==0 and all(x['full_report_theory_packet'] for x in w['families']))
for solver,expected in [('discopt',[4,0,41,0]),('scip',[3,0,42,0])]:
    values=list(c['per_solver'][solver].values()); ck('Exact disjoint slot partition '+solver,values==expected and sum(values)==45)
ck('90 total slots seven/zero/83/zero',[c[k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,83,0])
ck('Measured metadata unchanged',w['measured_metadata_unchanged']==old['measured_metadata_unchanged']=={'topics':26,'assessments':47,'ON':13,'OFF':34,'matrix':69,'ledger':80})
for x in w['families']:
    ck('Family leaf bound '+x['family'],h(R/x['report_leaf']['path'])==x['report_leaf']['sha256'])
    if x['family'] in ['JC10','DC05','DC09']: ck('Both new native ports deferred '+x['family'],x.get('ready_for_code') is False and x.get('source_cost_dispositions')=={'discopt':'DEFERRED','scip':'DEFERRED'})
scip='report/chapters/scip-correction-results-41167673425.tex'; oldscip=subprocess.check_output(['git','-C',str(R),'show','HEAD:'+scip]).decode(); newscip=(R/scip).read_text(); marker='\\section{Correctness prerequisite and scope}'
ck('Original entire SCIP chapter tail unchanged',oldscip[oldscip.index(marker):]==newscip[newscip.index(marker):])
inputs=re.findall(r'\\input\{([^}]+)\}',newscip); ck('Four SCIP original leaves retained',len(inputs)==4 and inputs==re.findall(r'\\input\{([^}]+)\}',oldscip))
for f in inputs:
    rel='report/'+f+'.tex'; ck('Old SCIP leaf bound '+rel,binding['source_inputs'][rel]==json.loads((D/'entry.json').read_text())['prior_source_inputs'][rel])
# All application payloads are already independently hash-checked. These specific ordinary locators are reader-facing.
locators=['data/final-three-DATA-actual-integration-20261031/work-remaining.json','data/final-three-DATA-actual-integration-20261031/ROOT-SCIP-DATA-judgment.json','data/final-three-jc10-dc05-dc09-20261031/CUSTODY.md','data/final-three-jc10-dc05-dc09-20261031/evidence-navigation.json']
for path in locators: ck('Reader locator resolves '+path,(R/'report'/path).is_file())
log=(D/'actual-report.log').read_text(); issues=[ln for ln in log.splitlines() if any(x in ln for x in ['Overfull','undefined','multiply defined','duplicate','Missing character'])]
ck('No overfull undefined multiply-defined duplicate-destination missing-glyph diagnostics',not issues)
dump(A/'log-assessment.json',{'blocking_diagnostics':issues,'retained_nonblocking_warnings':[ln for ln in log.splitlines() if 'Warning:' in ln],'underfull_messages':len(re.findall('Underfull',log))})
objects=(A/'pdf-objects.txt').read_text().splitlines(); obj={int(x.split()[0]):x for x in objects if re.match(r'^\d+ 0 obj ',x)}
dest={}
for line in objects:
    if '/Names[' in line:
        for name,num in re.findall(r'\(([^()]*)\)(\d+) 0 R',line):dest[name]=int(num)
pdfpages={int(o):int(n) for n,o in re.findall(r'page (\d+) = (\d+) 0 R',(A/'pdf-pages.txt').read_text())}
def target(name):
    line=obj[dest[name]]; match=re.search(r'/D\[(\d+) 0 R/XYZ(?: ([^\]]+))?\]',line)
    return {'object':dest[name],'physical_page':pdfpages[int(match[1])],'coordinates':match[2],'raw':line} if match else {'unparsed':line}
ordinary={name:target(name) for name in ['chapter.80','chapter.81','chapter.82','appendix.A','section.35.4']}
ck('Actual PDF ordinary chapter and Appendix destinations',[ordinary[x]['physical_page'] for x in ['chapter.80','chapter.81','chapter.82','appendix.A']]==[1434,1442,1452,1462])
ck('Actual PDF current inventory destination',ordinary['section.35.4']['physical_page']==468)
aliases=[]
for family in ['jc10','dc05']:
    aux=(R/f'report/chapters/{family}-final-evidence.aux').read_text()
    for label,printed,d in re.findall(r'\\newlabel\{(final-'+family+r'-[^}]+)\}\{\{[^}]*\}\{(\d+)\}\{.*?\}\{([^}]+)\}\{\}\}',aux):
        t=target(d); custom=target(label); ck('Ordinary body label '+label,t['physical_page']==int(printed)+16)
        aliases.append({'label':label,'ordinary_destination':d,'ordinary':t,'unused_custom_alias':custom,'unused_alias_displacement':custom['physical_page']!=t['physical_page']})
ck('27 ordinary local labels resolve',len(aliases)==27)
toc=(R/'report/main.toc').read_text(); outline=(A/'pdf-outline.txt').read_text()
for ch,pr,title in [(80,1418,'JC10: Selected conic/common-law hull portfolio'),(81,1426,'DC05: Certified local response tables'),(82,1436,'DC09: Fixed-charge flow approximation/compiler')]:
    ck('TOC and PDF outline new chapter '+str(ch),f'{{\\numberline {{{ch}}}{title}}}{{{pr}}}{{chapter.{ch}}}' in toc and f'"{title}"\t#nameddest=chapter.{ch}' in outline)
dump(A/'navigation-and-local-contracts.json',{'ordinary':ordinary,'local_labels':aliases,'unused_custom_alias_displacements':[x['label'] for x in aliases if x['unused_alias_displacement']],'custom_aliases_not_referenced_by_bodies':True,'all_helpers_scoped':True,'retained_content_counters_per_wrapper':14,'secnumdepth_separately_restored':True})
dump(A/'final-static-checks.json',{'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','checks':checks,'total':len(checks),'failures':[x for x in checks if not x['pass']]})
print('FINAL_STATIC',len(checks),'FAILURES',[x['check'] for x in checks if not x['pass']])
