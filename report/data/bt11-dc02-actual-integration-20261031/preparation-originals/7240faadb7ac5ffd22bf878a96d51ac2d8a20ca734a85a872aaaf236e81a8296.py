from pathlib import Path
from decimal import Decimal
import datetime,hashlib,io,json,os,re,subprocess,tarfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=B/'report-bt11-dc02-proposal-20261031'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=B/'bt11-dc02-root-preflight-20261031/independent'
O.mkdir(parents=True,exist_ok=True)
checks=[]
def h(p):
    z=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(4*1024*1024),b''):z.update(block)
    return z.hexdigest()
def check(n,v):
    checks.append({'check':n,'pass':bool(v)})
    if not v:
        (O/'checks.json').write_text(json.dumps(checks,indent=2)+'\n')
        raise AssertionError(n)
def dump(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
ready=json.loads((P/'ready.json').read_text());seal=json.loads((P/'seal.json').read_text());outer=json.loads((P/'outer-manifest.json').read_text());app=json.loads((P/'application-manifest.json').read_text());g=json.loads((P/'guards/before.json').read_text())
entry={'HEAD':git('rev-parse','HEAD').decode().strip(),'status_hex':git('status','--porcelain=v1','-z','--untracked-files=all').hex(),'staged_hex':git('diff','--cached','--name-only','-z').hex(),'index_sha256':h(Path(g['index_path']))}
dump('entry.json',entry)
check('ready limited state',ready['ready_for_root_inspection'] and not ready['actual_report_integration_reviewed'] and ready['ready_for_code'] is False)
check('seal hash',h(P/'seal.json')==ready['seal_sha256'])
check('outer hash',h(P/'outer-manifest.json')==ready['outer_manifest_sha256']==seal['outer_manifest_sha256'])
check('application hash',h(P/'application-manifest.json')==ready['application_manifest_sha256']==seal['application_manifest_sha256'])
check('final validation hash',h(P/'final-verification.json')==seal['final_verification_sha256'])
listed={x['path'] for x in outer['files']};physical={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
check('complete outer physical file set',physical==listed|set(outer['excluded_controls']))
for x in outer['files']:
    p=P/x['path'];check('outer '+x['path'],p.stat().st_size==x['bytes'] and h(p)==x['sha256'])
check('outer file count',len(outer['files'])==seal['files']==3512)
check('head guard',entry['HEAD']==g['HEAD']==app['source_HEAD']=='2f11576658e1530b344c488e4b1d0f5e78abfb66')
check('guard hash',h(P/app['guard_source'])==app['guard_sha256'])
check('index guard',entry['index_sha256']==g['index_sha256'] and entry['staged_hex']=='')
check('complete expanded status guard',entry['status_hex']==g['status_hex'])
for n,v in g['authorities'].items():check('current authority '+n,h(R/n)==v)
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];check('same protected authority',pro==g['protected'] and len(pro)==476)
staged=set(bytes.fromhex(entry['staged_hex']).decode().split('\0'))
for n,v in pro.items():check('protected '+n,h(R/n)==v and n not in staged)
for n in app['absent_roots']:check('absent root '+n,not os.path.lexists(R/n))
targets=set()
for x in app['operations']:
    n=x['target'];p=P/x['source'];q=R/n
    check('safe unique target '+n,n not in targets and not Path(n).is_absolute() and '..' not in Path(n).parts);targets.add(n)
    check('application source '+n,p.is_file() and p.stat().st_size==x['bytes'] and h(p)==x['sha256'] and (p.stat().st_mode&0o777)==x['mode'])
    check('application preimage '+n,not os.path.lexists(q) if x['before'] is None else q.is_file() and h(q)==x['before']['sha256'])
    check('bounded source operation '+n,n=='report/main.tex' or n.startswith(('report/chapters/bt11-dc02-','report/chapters/evidence/bt11-dc02-','report/data/bt11-laminar-derivative-screening/','report/data/dc02-ordered-scalar-guard-network/','report/data/bt11-dc02-proposal-support/')))
check('only existing operation is main',[x['target'] for x in app['operations'] if x['before'] is not None]==['report/main.tex'])
before=(P/'preimages/report/main.tex').read_bytes();after=(P/'postimages/report/main.tex').read_bytes();addition=b'\\include{chapters/bt11-dc02-bt11}\n\\include{chapters/bt11-dc02-dc02}\n';anchor=b'\\include{chapters/dc10-passive-mixed-port-gas}\n'
check('sole intended include insertion',after==before.replace(anchor,anchor+addition) and before.count(anchor)==1)
norm=json.loads((P/'normalization/result.json').read_text())
btbody=P/norm[0]['body'];btbody=P/'postimages'/norm[0]['body']
dcbody=P/'postimages'/norm[1]['body']
btroot=P/'postimages/report/data/bt11-laminar-derivative-screening/packet';dcroot=P/'postimages/report/data/dc02-ordered-scalar-guard-network/packet'
check('BT11 exact body hash',h(btbody)==norm[0]['body_sha256']=='5dda13d59d73667a014e9788624c3f83134c32dd9f390df66f3712f7f2051c0d')
check('BT11 invertible original',(P/'normalization/bt11-prefix.bin').read_bytes()+btbody.read_bytes()+(P/'normalization/bt11-suffix.bin').read_bytes()==(btroot/'report-ready.tex').read_bytes())
check('DC02 exact fragment',dcbody.read_bytes()==(dcroot/'report-ready.tex').read_bytes() and h(dcbody)==norm[1]['body_sha256'])
for logical,src,copied,expected in [('BT11',B/'theory/laminar-derivative-screening',btroot,209),('DC02',B/'theory/ordered-scalar-guard-network',dcroot,183)]:
    originals={str(p.relative_to(src)):p for p in src.rglob('*') if p.is_file()};copyfiles={str(p.relative_to(copied)) for p in copied.rglob('*') if p.is_file()}
    check(logical+' full file set',set(originals)==copyfiles and len(originals)==expected)
    for n,p in originals.items():check(logical+' original copy '+n,h(p)==h(copied/n))
    fresh=(P/'verification'/('independent-bt11.tex' if logical=='BT11' else 'independent-dc02.tex')).read_text();body=(btbody if logical=='BT11' else dcbody).read_text()
    check(logical+' complete retained independent conversion',''.join(fresh.split())==''.join(body.split()))
    wrapper=(P/'postimages/report/chapters'/('bt11-dc02-bt11.tex' if logical=='BT11' else 'bt11-dc02-dc02.tex')).read_text()
    check(logical+' no global secnumdepth assignment','\\setcounter{secnumdepth}' not in wrapper and '\\csname c@secnumdepth\\endcsname=0\\relax' in wrapper)
    prefix='BT11:' if logical=='BT11' else 'DC02:'
    check(logical+' local label namespace',('Label{'+prefix+'#1}') in wrapper and ('Target{'+prefix+'#1}') in wrapper)
    check(logical+' code readiness false and deferral','DEFERRED' in wrapper and 'ready\\_for\\_code=false' in wrapper)
check('DC02 complete original model map display','\\VerbatimInput' in (P/'postimages/report/chapters/bt11-dc02-dc02.tex').read_text() and 'packet/model-map.md' in (P/'postimages/report/chapters/bt11-dc02-dc02.tex').read_text())
check('actual component preamble',(P/'component/component.tex').read_text().split('\\begin{document}',1)[0]==(R/'report/main.tex').read_text().split('\\begin{document}',1)[0])
check('calibration preamble exact',(P/'component/preamble/ot05-calibration.tex').read_bytes()==(R/'report/preamble/ot05-calibration.tex').read_bytes())
readback=json.loads((P/'component/readback.json').read_text());check('component PDF hash',h(P/'component/component.pdf')==ready['component_PDF_sha256']==readback['pdf_sha256'])
check('component complete visual author receipt',readback['all_text_read'] and readback['all_pages_personally_viewed']==list(range(1,20)) and readback['pages']==19 and not readback['final_diagnostics'])
for number,v in readback['page_checks'].items():check('page image '+number,h(P/'component'/f'page-{int(number):02d}.png')==v['sha256'] and v['viewed'] and v['legible_no_clipping_overlap_or_glyph_loss'])
run=subprocess.run(['pdftotext','-layout',str(P/'component/component.pdf'),str(O/'fresh-component.txt')],capture_output=True);(O/'pdftotext.stderr').write_bytes(run.stderr);check('fresh PDF text extraction',run.returncode==0 and (O/'fresh-component.txt').read_bytes()==(P/'component/full-readback.txt').read_bytes())
index=json.loads((P/'custody-v2/index.json').read_text());parts=json.loads((P/'custody-v2/parts.json').read_text());roundtrip=json.loads((P/'custody-v2/roundtrip.json').read_text())
check('custody index hash',h(P/'custody-v2/index.json')==roundtrip['index_sha256']);check('custody parts manifest hash',h(P/'custody-v2/parts.json')==roundtrip['parts_manifest_sha256'])
data=[]
for x in parts['parts']:
    p=P/'custody-v2'/x['path'];check('custody part '+x['path'],p.stat().st_size==x['bytes'] and x['bytes']<=parts['max_part_bytes']==33554432 and h(p)==x['sha256']);data.append(p.read_bytes())
expected={x['path']:x for x in index['members']};check('custody unique paths',len(expected)==len(index['members']));seen=set()
with tarfile.open(fileobj=io.BytesIO(b''.join(data)),mode='r|gz') as tar:
    for m in tar:
        name=m.name;check('known unique custody member '+name,name in expected and name not in seen);seen.add(name);x=expected[name]
        check('custody kind '+name,(m.isdir() and x['kind']=='directory') or (m.isfile() and x['kind']=='file') or (m.issym() and x['kind']=='symlink') or (m.islnk() and x['kind']=='hardlink'))
        check('custody mode/mtime '+name,m.mode==x['mode'] and int(Decimal(m.pax_headers.get('mtime',str(m.mtime)))*1000000000)==x['mtime_ns'])
        if m.isfile():check('custody bytes '+name,m.size==x['bytes'] and hashlib.sha256(tar.extractfile(m).read()).hexdigest()==x['sha256'])
        recovered=P/'recovery-v2'/name
        check('complete recovered member '+name,recovered.is_dir() if x['kind']=='directory' else recovered.is_file())
        check('recovered portable metadata '+name,(recovered.stat().st_mode&0o777)==x['mode'] and recovered.stat().st_mtime_ns==x['mtime_ns'])
        if x['kind']=='file':check('recovered bytes '+name,h(recovered)==x['sha256'] and recovered.stat().st_size==x['bytes'])
check('full custody member set',seen==set(expected))
check('fresh recorded custody roundtrip',roundtrip['status']=='PASS' and roundtrip['complete_exact_member_set'] and all(x['pass'] for x in roundtrip['byte_portablemetadata_directory_alias_checks']))
check('no claimed missing aliases',index['hardlink_alias_pairs']==[] and roundtrip['known_hardlink_aliases']==0)
for logical,src in [('BT11-original',B/'theory/laminar-derivative-screening'),('DC02-original',B/'theory/ordered-scalar-guard-network')]:
    physicalnames={logical}|{logical+'/'+str(p.relative_to(src)) for p in src.rglob('*')};archivenames={n for n in expected if n==logical or n.startswith(logical+'/')};check('complete original file+directory custody '+logical,physicalnames==archivenames)
parent=json.loads((R/'report/data/correction-dc10-actual-integration-20261031/work-remaining.json').read_text());plan=json.loads((P/'planning/UNAPPLIED-work-remaining.json').read_text())
check('same45order',[x['family'] for x in parent['families']]==[x['family'] for x in plan['families']] and len(plan['families'])==45)
check('other43family objects unchanged',[x for x in parent['families'] if x['family'] not in {'BT11','DC02'}]==[x for x in plan['families'] if x['family'] not in {'BT11','DC02'}])
check('same7admissions',plan['accepted_first_admissions']==parent['accepted_first_admissions'] and len(plan['accepted_first_admissions'])==7)
check('32complete13remaining',sum(x['full_report_theory_packet'] for x in plan['families'])==32 and plan['counts']['remaining_family_theory_source_packets']==13)
for s,e in [('discopt',[4,0,28,13]),('scip',[3,0,29,13])]:check('categories '+s,list(plan['counts']['per_solver'][s].values())==e and sum(e)==45)
check('90slot partition',[plan['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,57,26])
check('measured data unchanged',plan['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
check('both holds retained',plan['both_feature_comparison_holds_retained'] and ready['both_solvers_each_family']=='DEFERRED' and ready['ready_for_code'] is False)
check('final report HEAD/status/index unchanged',git('rev-parse','HEAD').decode().strip()==entry['HEAD'] and git('status','--porcelain=v1','-z','--untracked-files=all').hex()==entry['status_hex'] and h(Path(g['index_path']))==entry['index_sha256'])
for n,v in pro.items():check('final protected '+n,h(R/n)==v and n not in set(git('diff','--cached','--name-only','-z').decode().split('\0')))
dump('checks.json',checks)
dump('audit-summary.json',{'status':'PASS','checks':len(checks),'outer_members':len(outer['files']),'application_operations':len(app['operations']),'application_bytes':sum(x['bytes'] for x in app['operations']),'custody_members':len(expected),'custody_files':sum(x['kind']=='file' for x in expected.values()),'custody_directories':sum(x['kind']=='directory' for x in expected.values()),'component_pages':19,'fresh_component_text_exact':True,'protected_exact_UNSTAGED':476,'index_status_unchanged':True,'new_visual_review':False})
print(json.dumps(json.loads((O/'audit-summary.json').read_text())))
