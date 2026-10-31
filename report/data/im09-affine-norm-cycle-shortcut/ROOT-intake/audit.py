from pathlib import Path
import hashlib,json,re,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'theory/affine-norm-cycle-shortcut';O=B/'im09-root-intake-20261031/independent';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
checks=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(name,v):
    checks.append({'name':name,'pass':bool(v)});assert v,name
def dump(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
def object_id(kind,data):return hashlib.sha1(kind.encode()+b' '+str(len(data)).encode()+b'\0'+data).hexdigest()
entry_index=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']);(O/'initial-staged-paths.bin').write_bytes(entry_index)
check('report HEAD expected',subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='2f11576658e1530b344c488e4b1d0f5e78abfb66')
manifest=json.loads((P/'MANIFEST.json').read_text());seal=json.loads((P/'SEAL.json').read_text())
check('manifest hash bound by outer seal',h(P/'MANIFEST.json')==seal['manifest_sha256']=='6a821b55570479dd1e69c9603c7c6706b50b69b2ef604318b035e4020c72af58')
paths=set()
for label,entries in [('manifest',manifest['files']),('outerseal',seal['files'])]:
    check(label+' unique names',len(entries)==len({x['path'] for x in entries}))
    for e in entries:
        n=e['path'];check(label+' safe path '+n,not Path(n).is_absolute() and '..' not in Path(n).parts)
        f=P/n;check(label+' bytes '+n,f.is_file() and f.stat().st_size==e['bytes']);check(label+' SHA '+n,h(f)==e['sha256']);paths.add(n)
physical={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}
check('complete physical set',physical==paths|{'SEAL.json'})
check('historical manifests not globally excluded','history/candidate-r2/MANIFEST.json' in paths)
packet_inventory={n:{'bytes':(P/n).stat().st_size,'sha256':h(P/n)} for n in sorted(physical)};dump('packet-input-inventory.json',packet_inventory)
for name in ['inputs/capture-index.json','inputs/source-index.json','inputs/report-index.json','inputs/originals-index.json']:
    for idx,e in enumerate(json.loads((P/name).read_text())):
        if e.get('path') and e.get('sha256'):
            f=P/e['path'];check(name+' receipt hash '+str(idx),h(f)==e['sha256'])
            if 'bytes' in e:check(name+' receipt size '+str(idx),f.stat().st_size==e['bytes'])
        elif name.endswith('originals-index.json') and 'origin' in e:
            f=Path(e['origin']);check('bounded contextual locator '+str(idx),f.is_file() and h(f)==e['sha256'] and f.stat().st_size==e['bytes'])
trees={};auth={}
for repo,commit in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
    commitbytes=(P/'inputs/source'/repo/'commit.txt').read_bytes();check(repo+' saved commit object',object_id('commit',commitbytes)==commit)
    listing=(P/'inputs/source'/repo/'tree.txt').read_bytes();root={};blobs={}
    for line in listing.splitlines():
        meta,path=line.split(b'\t',1);mode,kind,oid=meta.split();name=path.decode();blobs[name]={'mode':mode.decode(),'kind':kind.decode(),'oid':oid.decode()};node=root
        parts=path.split(b'/')
        for part in parts[:-1]:node=node.setdefault(part,{})
        check(repo+' unique tree entry '+name,parts[-1] not in node);node[parts[-1]]=(mode,oid) 
    def tree_id(node):
        entries=[]
        for name,value in node.items():
            if isinstance(value,dict):mode=b'40000';oid=tree_id(value);sort=name+b'/'
            else:mode,oid=value;oid=oid.decode();sort=name
            entries.append((sort,mode+b' '+name+b'\0'+bytes.fromhex(oid)))
        return object_id('tree',b''.join(v for _,v in sorted(entries)))
    rebuilt=tree_id(root);expected=commitbytes.splitlines()[0].split()[1].decode();check(repo+' reconstructed full tree',rebuilt==expected);trees[repo]=blobs;auth[repo]={'commit':commit,'tree':rebuilt,'recursive_entries':len(blobs),'selected_blobs':0}
for e in json.loads((P/'inputs/source-index.json').read_text()):
    if not e.get('path'):
        check('failed immutable lookup retained',e.get('exit')==128 and 'nlpbb.py' in e['origin'] and bool(e.get('stderr')));continue
    path=e['path'];repo=path.split('/')[2];relative='/'.join(path.split('/')[3:]);data=(P/path).read_bytes();blob=object_id('blob',data)
    check('selected Git blob '+path,blob==e['git_blob']==trees[repo][relative]['oid']);auth[repo]['selected_blobs']+=1
check('eleven selected source files',sum(x['selected_blobs'] for x in auth.values())==11);dump('source-authentication.json',auth)
for repo in ['discopt','scip']:
    disposition=(P/(repo+'-disposition.md')).read_text();check(repo+' separate open gates','gate 1' in disposition.lower() and 'gate 2' in disposition.lower() and 'gate 3' in disposition.lower() and 'no native speed' in disposition.lower())
status=json.loads((P/'status.json').read_text());check('readiness false',status['ready_for_code'] is False and status['report_integration_pending'] is True and status['native_speed_established'] is False)
normal=json.loads((P/'checks/results-normal.json').read_text());optimized=json.loads((P/'checks/results-optimized.json').read_text())
check('saved normal and optimized each4333',normal==optimized and normal['status']=='PASS' and normal['checks']==4333 and normal['native_or_archive_programs_executed']==0)
for name in ['reviews/final-A/check-normal.json','reviews/final-A/check-optimized.json','reviews/final-B/check-normal.stdout','reviews/final-B/check-optimized.stdout']:
    check('review saved replay equals final '+name,(P/name).read_bytes()==(P/'checks/results-normal.json').read_bytes())
for label in ['A','B']:
    text=(P/f'reviews/final-{label}/review.md').read_text();check('review '+label+' binds exact content',seal['manifest_sha256'] in text and 'PASS' in text and h(P/'report-ready.tex') in text and h(P/'render/report-ready.pdf') in text)
    check('review '+label+' retained localcost correction','local' in text and 'history/candidate-r2' in text and '4333' in text)
check('failed comparator retained',(P/'checks/results-normal-r0.json').stat().st_size==0 and (P/'logs/check-normal-r0.stderr').stat().st_size>0 and (P/'logs/comparator-diagnostic.txt').stat().st_size>0)
check('prior render retained',(P/'history/render-r0').is_dir())
doc=(P/'report-ready.tex').read_bytes();start=doc.index(b'\\maketitle')+len(b'\\maketitle');end=doc.rindex(b'\\end{document}');body=doc[start:end];(O/'exact-article-body.tex').write_bytes(body)
check('complete invertible article body',doc[:start]+body+doc[end:]==doc)
labels=re.findall(rb'\\label\{([^}]+)\}',body);anchors=re.findall(rb'\\hypertarget\{([^}]+)\}',body)
check('fourteen namespace anchors',len(labels)==14 and len(anchors)==14 and set(labels)==set(anchors));check('no body references requiring mapping',not re.search(rb'\\(?:ref|eqref|hyperref|hyperlink)\b',body))
dump('body-extraction.json',{'original_sha256':h(P/'report-ready.tex'),'prefix_bytes':start,'body_bytes':len(body),'body_sha256':hashlib.sha256(body).hexdigest(),'suffix_bytes':len(doc)-end,'labels':[s.decode() for s in labels],'hypertargets':[s.decode() for s in anchors],'body_environments':sorted(set(x.decode() for x in re.findall(rb'\\begin\{([^}]+)\}',body))),'namespace_required':'Use local im09: wrapper for generic labels/anchors; keep sealed body byteexact; current statuses outside historical body.'})
proc=subprocess.run(['pdftotext','-layout',str(P/'render/report-ready.pdf'),str(O/'fresh-PDF-text.txt')],capture_output=True,text=True);(O/'pdftotext.stderr').write_text(proc.stderr);check('fresh PDF text exit',proc.returncode==0)
readback=json.loads((P/'render/readback.json').read_text());check('fresh PDF text identity',h(O/'fresh-PDF-text.txt')==readback['text_sha256']==h(P/'render/report-ready.txt'));check('saved PDF tex identities',h(P/'render/report-ready.pdf')==readback['pdf_sha256'] and h(P/'report-ready.tex')==readback['tex_sha256'])
for image in readback['visual_readback']:check('saved rendered page '+str(image['page']),h(P/image['image'])==image['sha256'])
text=(P/'development.md').read_text();check('key semantic distinctions recorded',all(s in text for s in ['one comparison','Failure of this certificate means refusal','including counts above any query ceiling','A finite lower bound is not infeasibility','A nonrepresentable point refuses','not a generic IM09 publication slot','raw supplement and full source/checker closure are absent']))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
check('exactly476protected',len(protected)==476)
for n,v in protected.items():check('protected '+n,h(R/n)==v and n not in staged)
check('index listing unchanged',subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z'])==entry_index)
check('all packet originals remain unchanged',all(h(P/n)==v['sha256'] and (P/n).stat().st_size==v['bytes'] for n,v in packet_inventory.items()))
dump('checks.json',checks);dump('audit-summary.json',{'status':'PASS','checks':len(checks),'manifest_members':len(manifest['files']),'outer_seal_members':len(seal['files']),'physical_packet_files':len(physical),'normal_and_optimized_saved_checks_each':4333,'source_blobs':11,'body_bytes':len(body),'body_sha256':hashlib.sha256(body).hexdigest(),'no_saved_program_or_native_execution':True,'protected_exact_UNSTAGED':476})
print(json.dumps(json.loads((O/'audit-summary.json').read_text())))
