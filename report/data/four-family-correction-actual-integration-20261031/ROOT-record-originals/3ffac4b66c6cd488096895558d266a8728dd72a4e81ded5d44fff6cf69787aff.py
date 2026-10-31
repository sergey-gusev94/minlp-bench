from pathlib import Path
import json,stat,hashlib,subprocess,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-scip-correction-results-41167673425';D=P/'proposed/report/data/scip-allocation-correction-41167673425';O=B/'scip-correction-results-root-preflight-20261031/independent';n=0

def check(v,msg):
 global n
 n+=1
 if not v:raise AssertionError(msg)
def load(p):return json.loads(p.read_text())
outer=load(P/'output-manifest.json')
for x in outer['directories']:
 p=P/x['path'];s=p.stat();check(p.is_dir() and not p.is_symlink(),'directory type');check(stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns'],'directory metadata '+x['path'])
check({x['path'] for x in outer['directories']}=={str(p.relative_to(P)) for p in P.rglob('*') if p.is_dir() and not p.is_symlink()},'complete directory inventory')
for x in load(D/'own-history/index.json')['files']:
 p=P/x['original_private_path'];s=p.lstat();check(stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns'],'historical metadata '+x['original_private_path'])
for x in load(D/'preparation/input-index.json')['directories']:
 p=Path(x['original']);s=p.stat();check(stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns'],'original input directory metadata '+x['copy'])
body=P/'proposed/report/chapters/scip-correction-results-41167673425.tex';text=body.read_text();includes=re.findall(r'\\input\{([^}]+)\}',text)
for f in includes:check((P/'proposed/report'/(f+'.tex')).is_file(),'complete body input '+f)
with (O/'component-pdfinfo.txt').open('wb') as out:subprocess.run(['pdfinfo',str(P/'component/component.pdf')],stdout=out,check=True)
with (O/'append-pdfinfo.txt').open('wb') as out:subprocess.run(['pdfinfo',str(P/'component/append-component.pdf')],stdout=out,check=True)
check(re.search(r'^Pages:\s+94$',(O/'component-pdfinfo.txt').read_text(),re.M) is not None,'complete component pages')
check(re.search(r'^Pages:\s+1$',(O/'append-pdfinfo.txt').read_text(),re.M) is not None,'append component pages')
(O/'supplemental.json').write_text(json.dumps({'status':'PASS','checks':n,'outer_directories':len(outer['directories']),'complete_new_body':{'path':str(body.relative_to(P)),'bytes':body.stat().st_size,'sha256':hashlib.sha256(body.read_bytes()).hexdigest(),'inputs':includes,'label':'chap:scip-correction-results-41167673425','include':'\\include{chapters/scip-correction-results-41167673425}'},'PDF_pages':94,'append_PDF_pages':1,'visual_approval_supplied_here':False,'historical_metadata_scope_not_extended':True},indent=2)+'\n');print('SUPPLEMENTAL_PASS',n)
