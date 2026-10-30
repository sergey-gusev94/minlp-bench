from pathlib import Path
import json,re,hashlib,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent;O=R/'report/data/measurement-followup-3db-integration';x=json.loads((O/'r2/publication-inputs.json').read_bytes());out={};compiled=set()
for line in (R/'report/main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=(R/'report'/p).resolve() if not p.is_absolute() else p.resolve()
 if p.is_relative_to(R) and p.is_file() and p.suffix in ['.tex','.txt']:compiled.add(p.relative_to(R).as_posix())
assert compiled==set(x['actual_compiler_report_sources']),(len(compiled),set(x['actual_compiler_report_sources'])-compiled,compiled-set(x['actual_compiler_report_sources']))
out['compiler']={'actual_fls_sources':len(compiled),'manifest_exact_set':True,'sha256_log':hashlib.sha256((R/'report/main.log').read_bytes()).hexdigest()}
log=(R/'report/main.log').read_text();out['layout_warnings']={k:len(re.findall(k,log,re.I)) for k in ['Overfull','undefined','multiply defined','LaTeX Warning']}
text=(B/'main.txt').read_text();pages=text.split('\f');out['pages']=len(pages)-1;out['unresolved_question_refs']='??' in text;aux=(R/'report/chapters/ot05-calibration.aux').read_text();out['OT05_labels']={k:re.search(r'newlabel\{ot05-calibration:'+k+r'\}\{\{([^}]+)',aux)[1] for k in ['model','B','expand','G']};assert out['OT05_labels']=={'model':'55.2','B':'55.8','expand':'55.10','G':'55.13'}
newJC='\f'.join(pages[567:686]);out['JC04_actual_pdf_range']=[568,686];out['JC04_names_missing']=[]
import csv
for a in csv.DictReader((R/'report/data/scip-shared-scalar-graphs/41048856763/instances.csv').open()):
 if a['instance'] not in newJC:out['JC04_names_missing'].append(a['instance'])
assert not out['JC04_names_missing']
out['visual_pages']=[401,435,531,536,537,568,571,576,583,620,686,753,790,791,792,793,795,800,804,805,808,812,813,816,1313];out['visual_findings']=[]
# New content vs historical owning graph; unchanged earlier theory remains historical accepted evidence.
oldtree=subprocess.check_output(['git','-C',str(R),'ls-tree','-rz','3dbdf186668e3c7b9817c269116f9a3c5b1e0b79']).split(b'\0');old={}
for e in oldtree:
 if not e:continue
 meta,name=e.split(b'\t');old[name.decode()]=meta.split()[2].decode()
changed=[];added=[];same=[]
for p in x['actual_main_graph']:
 raw=(R/p).read_bytes();oid=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 (added if p not in old else same if oid==old[p] else changed).append(p)
out['graph_against_3db']={'unchanged':len(same),'changed':changed,'added':added};(B/'pdf-integration-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='graph_against_3db'},indent=2))
