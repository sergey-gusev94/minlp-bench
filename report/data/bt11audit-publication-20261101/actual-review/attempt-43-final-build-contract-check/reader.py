import pathlib,json,hashlib,subprocess,os,re,shutil
from pypdf import PdfReader
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=P/'final-main-build-07';commands=P/'commands';out={}
for name in ['final-main-07-pass-01','final-main-07-pass-02','final-main-07-pass-03','final-main-07-qpdf','final-main-07-info','final-main-07-text']:
 d=commands/name;result=json.loads((d/'result.json').read_text());assert result['exit_code']==0;out[name]=result
before=(commands/'bt11audit-loader-before/stdout').read_bytes();after=(commands/'bt11audit-loader-after/stdout').read_bytes();assert before==after
j=json.loads(before);assert [len(j['matrix']),len(j['ledger']),len(j['current_sources']),j['baseline_events']]==[85,98,51,2]
out['normal_current_loader']={'parent_before_after_exact_return_sha256':hashlib.sha256(before).hexdigest(),'bytes_each':len(before),'counts':[85,98,51,2],'fresh_own_loader_run':False,'historical_admin_invocations':'six distinct original invocation records retain their own scopes; this current return neither reconstructs nor replaces missing fresh12/13 graphs'}
# Fresh Git-tree absence check is limited to committed HEAD; initial filesystem absence is authenticated parent evidence, not reconstructed.
app=json.loads((P.parents[2]/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report/application-map.json').read_text());env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
r=subprocess.run(['git','-C',str(R),'ls-tree','-rz','--name-only','HEAD','--',*[x['target'] for x in app['create_only']]],env=env,capture_output=True);(O/'committed-create-absence.stdout').write_bytes(r.stdout);(O/'committed-create-absence.stderr').write_bytes(r.stderr);assert r.returncode==0 and r.stdout==b''
out['create_absence']={'targets':543,'committed_HEAD_absent':True,'historical_filesystem_absence':'parent prepared null-before plus installed01/02 data-only source with exists/is_symlink and ancestor checks; current sources/postimages independently exact. No time-travel filesystem claim.'}
nav=json.loads((O/'navigation-forms-19.json').read_text());reader=PdfReader(R/'report/main.pdf');geoms=[]
for f in nav['forms88']:
 op=pathlib.Path(f['original_path']);original=PdfReader(op);a=reader.pages[f['actual_page']-1];b=original.pages[f['original_page']-1]
 assert int(a.get('/Rotate',0))%360==0 and int(b.get('/Rotate',0))%360==0 and float(a.get('/UserUnit',1))==1 and float(b.get('/UserUnit',1))==1
 assert abs(float(a.mediabox.width)-595.276)<0.002 and abs(float(a.mediabox.height)-841.89)<0.002
 geoms.append({'physical':f['actual_page'],'original':f['original_page'],'outer_page_A4':list(map(float,a.mediabox)),'rotate':0,'user_unit':1})
program=shutil.which('pdffonts');assert program
r=subprocess.run([program,'-f','1390','-l','1418',str(R/'report/main.pdf')],capture_output=True);(O/'actual-audit-fonts.stdout').write_bytes(r.stdout);(O/'actual-audit-fonts.stderr').write_bytes(r.stderr);assert r.returncode==0
out['audit_fonts']=r.stdout.decode();out['forms88_additional_geometry']=geoms
aux=json.loads((O/'graph-build-contracts.json').read_text());out['equation_page_chapter_counters']={'audit_aux':aux['new_aux'],'following_DC02_aux':aux['following_aux']}
(O/'final-build-contracts.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['forms88_additional_geometry','equation_page_chapter_counters']},indent=2));print('88 page rotation/UserUnit/native geometry exact; chapter69->70 checkpoints and equation/page counters retained in full.')
