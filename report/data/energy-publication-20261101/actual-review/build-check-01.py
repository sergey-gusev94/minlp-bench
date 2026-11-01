from reader import *
from pypdf import PdfReader
import re
B=O/'final-main-build-04'; out={}; recorders={}; sysinputs={}
for i in [1,2,3]:
 p=B/f'pass-{i:02}';state=js(p/'retained-input-state.json'); cmd=js(O/f'commands/final-main-04-pass-{i:02}/command.json');res=js(O/f'commands/final-main-04-pass-{i:02}/result.json');assert res['exit_code']==0
 for n,h in state.items():assert sha(read(B/f'pass-{i-1:02}'/n))==h,(i,n)
 if i==1:assert state=={}
 pdf=read(p/'main.pdf');logtxt=read(p/'main.log').decode();fls=read(p/'main.fls').decode();inputs=set()
 for line in fls.splitlines():
  if line.startswith('INPUT '):
   raw=Path(line[6:]);target=raw if raw.is_absolute() else R/'report'/raw;target=target.resolve();inputs.add(str(target))
   if target.is_file() and not target.is_relative_to(B) and not target.is_relative_to(R/'report'):
    b=read(target);sysinputs[str(target)]={'bytes':len(b),'sha256':sha(b)}
 recorders[str(i)]=sorted(inputs)
 out[str(i)]={'pages':len(PdfReader(p/'main.pdf').pages),'sha256':sha(pdf),'bytes':len(pdf),'initial_reference_files':len(state),'command':cmd,'recorder_inputs':len(inputs),'overfull':len(re.findall(r'^Overfull ',logtxt,re.M)),'underfull':len(re.findall(r'^Underfull ',logtxt,re.M)),'package_warnings':len(re.findall(r'^Package .* Warning:',logtxt,re.M)),'latex_warnings':re.findall(r'^LaTeX Warning:.*',logtxt,re.M)}
 assert str((R/'report/main.tex').resolve()) in inputs
assert out['3']['pages']==2204
assert out['3']['overfull']==9 and out['3']['underfull']==258 and out['3']['package_warnings']==2 and not out['3']['latex_warnings']
# Every active source was an actual recorder input.
bind=js(B/'source-bindings.json');assert {(str((R/n).resolve())) for n in bind}<=set(recorders['3'])
wc=js(B/'warning-comparison.json');core=lambda s:re.sub(r' at lines? [0-9-]+','',s)
warning_proof={}
for kind in ['overfull','underfull','package']:
 if kind in wc['current']:
  warning_proof[kind]={which:{'count':len(wc[which][kind]),'exact_equal':wc[which][kind]==wc['current'][kind],'core_equal':list(map(core,wc[which][kind]))==list(map(core,wc['current'][kind]))} for which in ['historical_eighth','published_eleventh']}
command('qpdf-final',['qpdf','--check',str(R/'report/main.pdf')])
command('qpdf-energy-preview',['qpdf','--check',str(O/'energy-report-preview-01/pass-02/wrapper.pdf')])
command('fresh-final-text',['pdftotext','-layout',str(R/'report/main.pdf'),str(D/'final-main-independent.txt')])
assert read(D/'final-main-independent.txt')==read(B/'main.txt')
# In-place source coverage reuse from the most recent whole-prefix binding set.
old=js(O/'final-main-build-03/source-bindings.json');changed={n:{'before':old[n],'now':bind[n]} for n in set(old)&set(bind) if old[n]!=bind[n]};new=sorted(set(bind)-set(old));removed=sorted(set(old)-set(bind))
# Verify immutable source objects, using only read-only git object reads.
objs=js(O/'energy-report-edit-01/immutable-source-objects.json');objresult=[]
for i,sp in enumerate(objs['source_objects']):
 b=command(f'immutable-source-{i:02}',['git','cat-file','blob',sp['git_blob']],Path(sp['repository']));assert sha(b)==sp['sha256'] and len(b)==sp['bytes']; objresult.append(sp)
save('build-proof.json',{'passes':out,'warning_comparison':warning_proof,'recorders':recorders,'system_input_bindings':sysinputs,'changed_since_reviewed_eleventh':changed,'new_since_eleventh':new,'removed_since_eleventh':removed,'immutable_source_objects':objresult,'standalone_source_sha256':'ba7057009a946e4c3cd2a3d14819166319304a847896bff51f99c57d0f81194a','original_energy_PDF_sha256':'d3f91925f6fdc62da0c1117c77097a8dc5bb335f3aa9effca10feb04a1107f7f'})
print({k:{p:v for p,v in x.items() if p not in ['command','latex_warnings']} for k,x in out.items()});print('changed',list(changed),'new',new,'removed',removed);print('warnings',warning_proof)
