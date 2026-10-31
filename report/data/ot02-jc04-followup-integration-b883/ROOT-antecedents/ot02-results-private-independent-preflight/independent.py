"""New independent private-proposal custody/application/coverage preflight.
No captured program, solver, calculator or mathematical producer is imported.
"""
from pathlib import Path,PurePosixPath
from collections import Counter
import csv,gzip,hashlib,io,json,math,re,subprocess,tarfile,tempfile
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-ot02-results-proposal-41097288193-b883');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;B=Path('/home/sgusev/work/minlp-theory-speed-20261030');I=B/'benchmarks/scip-ot02-41097288193'
def j(p):return json.loads(p.read_bytes())
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def check(p,m):assert p.stat().st_size==m['bytes'] and sha(p)==m['sha256'],str(p)
def rawcheck(b,m):assert len(b)==m['bytes'] and hashlib.sha256(b).hexdigest()==m['sha256']
def dump(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
ready=j(P/'ready.json');check(P/'seal.json',ready['seal_binding']);seal=j(P/'seal.json');expected=set(seal['files'])|{'ready.json','seal.json'};actual={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file()};assert actual==expected;assert len(seal['files'])==1996
for name,m in seal['files'].items():
 p=PurePosixPath(name);assert not p.is_absolute() and '..' not in p.parts;check(P/name,m)
check(P/'application-manifest.json',ready['application_manifest'])
# Complete original intake packet, without executing its preparation.
is_=j(I/'seal.json');assert len(is_['files'])==112
for name,m in is_['files'].items():check(I/name,m);check(P/'evidence/intake'/name,m)
for name in ['ready.json','seal.json']:assert (P/'evidence/intake'/name).read_bytes()==(I/name).read_bytes()
# Exact inherited maps and parts, then an independent seekable strict TAR pass.
bind=j(P/'support/inherited-bindings.json');E=Path(bind['directory']);objects=j(P/'support/inherited-storage/objects.json');physical=j(P/'support/inherited-storage/physical-files.json')['files'];assert len(physical)==19527 and len(bind['parts'])==20
for name,m in bind['maps'].items():check(P/'support/inherited-storage'/name,m);check(E/name,m)
by_member={m['member']:(h,m) for h,m in objects.items() if m['storage']=='bundle'};assert len(by_member)==sum(m['storage']=='bundle' for m in objects.values());resolved={};stored_gzip=0;original_gzip=0
with tempfile.TemporaryFile(dir=D) as full:
 total=0;whole_hash=hashlib.sha256()
 for entry in bind['parts']:
  check(E/entry['path'],entry)
  with (E/entry['path']).open('rb') as part:
   for chunk in iter(lambda:part.read(1024*1024),b''):full.write(chunk);whole_hash.update(chunk);total+=len(chunk)
 assert total==bind['tar_bytes']==655493120 and whole_hash.hexdigest()==bind['tar_sha256'];full.seek(0)
 with tarfile.open(fileobj=full,mode='r:') as tf:
  ts=tf.getmembers();assert len(ts)==len(by_member)==16953 and len({t.name for t in ts})==len(ts);next_offset=0
  for t in ts:
   path=PurePosixPath(t.name);assert t.isfile() and not t.issym() and not t.islnk() and not path.is_absolute() and '..' not in path.parts
   assert t.offset==next_offset and t.offset_data==t.offset+512 and not t.pax_headers;next_offset=t.offset_data+((t.size+511)//512)*512
   assert t.name in by_member;h,m=by_member[t.name];b=tf.extractfile(t).read();assert t.size==m['stored_bytes'];rawcheck(b,{'bytes':m['stored_bytes'],'sha256':m['stored_sha256']})
   assert m['encoding'] in ['identity','gzip'];raw=gzip.decompress(b) if m['encoding']=='gzip' else b;rawcheck(raw,m);assert h==m['sha256'];resolved[h]=m['bytes'];stored_gzip+=m['encoding']=='gzip';original_gzip+=raw[:2]==b'\x1f\x8b'
 full.seek(next_offset);tail=full.read();assert len(tail)>=1024 and not any(tail)
for h,m in objects.items():
 if m['storage']=='immutable_git':
  g=m['git'];blob=subprocess.check_output(['git','--no-optional-locks','-C',g['repository'],'rev-parse',g['commit']+':'+g['path']],text=True).strip();assert blob==g['blob'];data=subprocess.check_output(['git','--no-optional-locks','-C',g['repository'],'cat-file','blob',blob]);rawcheck(data,m);assert h==m['sha256'];resolved[h]=m['bytes']
assert len(resolved)==16986
whole=j(P/'support/whole-physical-recovery.json')['files'];assert len(whole)==19527
omissions=[];supp_copies=[]
for old,cur in zip(physical,whole):
 assert {k:v for k,v in cur.items() if k!='current_recovery'}==old
 rec=cur['current_recovery']
 if old['storage']=='omitted_reproducible_bulk_build':assert old['root']=='OT02' and old['path'].startswith('cmake-build/') and old['reason'];omissions.append(old)
 if 'copy' in rec:check(P/rec['copy'],old);supp_copies.append(cur)
 else:assert rec['inherited_object']==old['sha256'] and resolved[old['sha256']]==old['bytes']
assert len(omissions)==1844 and len(supp_copies)==1842
inputs=j(P/'support/input-recovery.json');pins=j(P/'support/pinned-input-recovery.json');assert len(pins)==2933
for e in inputs:check(Path(e['source']),e);check(P/e['recovery']['copy'],e)
for e in pins:
 rec=e['recovery']
 if 'copy' in rec:check(P/rec['copy'],e)
 else:assert rec['inherited_object']==e['sha256'] and resolved[e['sha256']]==e['bytes']
 if 'git' in e:
  g=e['git'];rawcheck(subprocess.check_output(['git','--no-optional-locks','-C',g['repository'],'show',g['commit']+':'+g['source']]),e)
 else:check(Path(e['source']),e)
supp=j(P/'support/newly-preserved-build-inputs.json');assert len(supp['files'])==1842 and len({m['sha256'] for m in supp['files']})==supp['unique_objects']==1677
assert sum(m['bytes'] for m in supp['files'])==supp['bytes_with_duplicates']==51351774
# All new targets absent and confined; exact-prefix owner and snapshot unchanged.
a=j(P/'application-manifest.json');destinations=[];sourcepaths=[]
for m in a['new_files']:
 dest=PurePosixPath(m['destination']);assert not dest.is_absolute() and '..' not in dest.parts;assert str(dest).startswith(a['namespace']+'/') or str(dest)=='report/chapters/evidence/ot02-results-41097288193-b883.tex'
 q=R/m['destination'];assert not q.exists() and not q.is_symlink();assert q.resolve().is_relative_to(R.resolve());check(P/m['source'],m);destinations.append(m['destination']);sourcepaths.append(m['source'])
assert len(destinations)==len(set(destinations))==1990
owner=a['owner'];pre=(P/owner['preimage_copy']).read_bytes();append=(P/owner['append_copy']).read_bytes();post=(P/owner['postimage_copy']).read_bytes();rawcheck(pre,owner['preimage']);rawcheck(append,owner['append']);rawcheck(post,owner['postimage']);assert post==pre+append and (R/owner['path']).read_bytes()==pre and pre.endswith(b'\n')
assert append.count(b'\\input{chapters/evidence/ot02-results-41097288193-b883}')==1
for n,m in j(P/'support/report-source-snapshot.json').items():check(R/n,m)
cp=j(P/'support/ROOT-draft-checkpoint.json');assert len(cp['owned_files_except_this_control'])==511
for n,m in cp['owned_files_except_this_control'].items():check(R/n,m)
check(Path(j(P/'support/draft-pdf.json')['source']),j(P/'support/draft-pdf.json'))
protected=j(P/'support/protected476.json')['files'];assert len(protected)==476
for n,h in protected.items():assert sha(R/n)==h
staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'));assert not staged&set(protected)
g=j(P/'support/git-custody-before.json');idx=Path(g['rev-parse --git-path index'].strip());idx=idx if idx.is_absolute() else R/idx;check(idx,g['index_hash']);assert git('rev-parse','HEAD').decode()==g['rev-parse HEAD']
refs_before=dict(x.split(' ',1) for x in g['for-each-ref --format=%(refname) %(objectname)'].splitlines());refs_now=dict(x.split(' ',1) for x in git('for-each-ref','--format=%(refname) %(objectname)').decode().splitlines());refdiff={k:{'before':refs_before.get(k),'after':refs_now.get(k)} for k in sorted(refs_before.keys()|refs_now.keys()) if refs_before.get(k)!=refs_now.get(k)};assert all(v['before'] is None and v['after'] for v in refdiff.values()),refdiff
strict_refdiff=all(k.startswith('refs/t3/orchestration-v2/checkpoints/') for k in refdiff);dump(D/'ref-differences.json',{'strict_checkpoint_additions_only':strict_refdiff,'diff':refdiff})
# Complete displayed tables versus their sealed source, using independent formatting.
leaf=(P/ready['report_ready_leaf']['path']).read_text();tables=re.findall(r'\\begin\{longtable\}.*?\\end\{longtable\}',leaf,re.S);assert len(tables)==22
pairs=j(P/'evidence/intake/intake/paired-all1609.json');qualities=j(P/'evidence/intake/intake/all-limit-quality.json')['rows'];assert len(pairs)==1609 and len(qualities)==802
classcode={'solved':'S','unverified':'U','limit':'L','error':'E','wrong':'W'};statuscode={'optimal':'o','infeasible':'i','time_limit':'t',None:'x'}
def cellname(s):
 assert s.startswith('\\texttt{\\seqsplit{') and s.endswith('}}');return s[len('\\texttt{\\seqsplit{'):-2].replace('\\_','_')
def rows(table):return [l.strip()[:-2].rstrip().split(' & ') for l in table.splitlines() if l.startswith('\\texttt{\\seqsplit{') and l.rstrip().endswith('\\\\')]
def number(v,fmt):return '--' if v is None or not math.isfinite(float(v)) else format(v,fmt)
def pairfmt(b,c,fmt):return number(b,fmt)+' / '+number(c,fmt)
rs=rows(tables[6]);assert len(rs)==1609 and [cellname(x[0]) for x in rs]==[x['instance'] for x in pairs]
for cells,p in zip(rs,pairs):
 b=p['base'];c=p['cand'];expected=[p['instance'],classcode[b['class']]+'/'+statuscode[b['status']]+' / '+classcode[c['class']]+'/'+statuscode[c['status']],pairfmt(b['wall'],c['wall'],'.6f'),pairfmt(b['solver_time'],c['solver_time'],'.2f'),pairfmt(b['nodes'],c['nodes'],'.0f'),number(p['cost']['wall_delta'],'.6f')];assert [cellname(cells[0])]+cells[1:]==expected,(p['instance'],cells,expected)
qr=rows(tables[18]);assert len(qr)==802 and [cellname(x[0]) for x in qr]==[x['instance'] for x in qualities]
def presence(d):return ''.join('1' if d[a] else '0' for a in ['base','cand'])
def change(d,p):return '?' if not any(p.values()) else {0:'=',1:'+',-1:'-'}[d]
for cells,q in zip(qr,qualities):
 expected=[q['instance'],'B' if q['both_limit'] else 'A','F' if q['reference_primal_normalized'] is not None else 'X',presence(q['incumbent_presence']),presence(q['bound_presence']),change(q['incumbent_change'],q['incumbent_presence']),change(q['bound_change'],q['bound_presence']),pairfmt(q['final_gap']['base'],q['final_gap']['cand'],'.6f'),pairfmt(q['primal_gap']['base'],q['primal_gap']['cand'],'.6f'),pairfmt(q['dual_gap']['base'],q['dual_gap']['cand'],'.6f')];assert [cellname(cells[0])]+cells[1:]==expected,(q['instance'],cells,expected)
adv=j(P/'evidence/intake/intake/adverse-register.json');fav=j(P/'evidence/intake/intake/favorable-register.json');assert len(adv)==1423 and len(fav)==698
for data,idx,key in [(adv,20,'adverse_reasons'),(fav,21,'favorable_reasons')]:
 c=Counter(reason for r in data for reason in r[key]);got={cellname(v[0]):int(v[1]) for v in rows(tables[idx])};assert got==dict(c)
wrong_error={p['instance'] for p in pairs if p['base']['class'] in ['wrong','error'] or p['cand']['class'] in ['wrong','error']};heads={x.replace('\\_','_') for x in re.findall(r'\\subsubsection\{([^}]+)\}',leaf)};assert wrong_error<=heads and len(wrong_error)==11
exceptional={p['instance'] for p in pairs if any(p[a]['killed'] or p[a]['rc']!=0 for a in ['base','cand'])};assert {cellname(x[0]) for x in rows(tables[19])}==exceptional and len(exceptional)==8
# Primary narrative presence is read and checked separately, not an arithmetic vote.
for term in ['PRELIMINARY','UNACCEPTED','nuclearva','nuclearvc','blend480','fo8','autocorr','clay0205hfsg','truck','acopf','1.013617062633995','1.03771943525674','unknown','activation','1.2020200000000016','1.2009658132060967']:
 assert term in leaf,term
assert not ready['official_DATA_vote'] and not ready['ROOT_performance_judgment'] and not ready['actual_report_integration_reviewed'] and not ready['admission'] and ready['final_recommendation'] is None
out={'status':'PASS_CUSTODY_APPLICATION_AND_COMPLETE_TABLE_FIDELITY','proposal_seal_sha256':sha(P/'seal.json'),'ready_sha256':sha(P/'ready.json'),'application_manifest_sha256':sha(P/'application-manifest.json'),'private_payload_members':1996,'application_new_paths':1990,'canonical_intake_members':114,'pinned_inputs':2933,'inherited_parts':20,'strict_tar_members':16953,'inherited_objects':16986,'original_gzip_containers_recovered':original_gzip,'outer_gzip_storage_streams':stored_gzip,'inherited_physical':19527,'original_explicit_omissions_preserved':1844,'new_supplemental_paths':1842,'new_supplemental_distinct_streams':1677,'paired_table_rows_and_fields_exact':1609,'quality_table_rows_and_fields_exact':802,'wrong_error_identities_complete':11,'exceptional_kill_return_pairs_complete':8,'adverse_favorable_registers_exact':[1423,698],'protected476_byteexact_unstaged':True,'all511draft_bindings_unchanged':True,'new_refs_need_ROOT_explicit_bridge':not strict_refdiff,'ref_difference_record':'ref-differences.json','official_DATA_vote':False,'ROOT_performance_judgment':False,'actual_report_review':False,'scope':'Metadata/application/complete displayed-table fidelity only. No solver, calculator, scientific/native producer or new arithmetic classification executed.'};dump(D/'independent-results.json',out);print(json.dumps(out,indent=2))
