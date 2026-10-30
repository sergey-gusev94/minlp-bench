"""Read-only NL-header screen. It does not infer native relaxation admission."""
from pathlib import Path
import csv,json,hashlib,zipfile
OUT=Path(__file__).parent; ROOT=Path('/home/sgusev/minlp-bench-data/minlplib'); BENCH=Path('/home/sgusev/repo/minlp-bench')
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
names=(BENCH/'sets/full.txt').read_text().splitlines();assert len(names)==1609 and len(set(names))==1609
metadata={r['name']:r for r in csv.DictReader((ROOT/'instancedata.csv').open(),delimiter=';')}
pinned={name:sha for sha,name in (line.split() for line in (BENCH/'data/minlplib.sha256').read_text().splitlines() if line.strip())}
assert digest(ROOT/'instancedata.csv')==pinned['instancedata.csv']
assert digest(ROOT/'minlplib_nl.zip')==pinned['minlplib_nl.zip']
archive=zipfile.ZipFile(ROOT/'minlplib_nl.zip')
rows=[];formats={};allfiles={}
for name in names:
 p=ROOT/'nl'/(name+'.nl');raw=p.read_bytes(); assert archive.read('minlplib/nl/'+name+'.nl')==raw; allfiles[name]=hashlib.sha256(raw).hexdigest(); bs=raw.split(b'\n',10)
 fmt=raw[:1].decode();assert fmt in ('g','b');formats[fmt]=formats.get(fmt,0)+1
 hdr=[int(v) for v in bs[1].split(b'#')[0].split()];nonlinear=[int(v) for v in bs[2].split(b'#')[0].split()]
 if nonlinear[0]!=0 or nonlinear[1]==0:continue
 n=hdr[0];finite=None
 if fmt=='g':
  ls=raw.decode().splitlines();bi=next((i for i,s in enumerate(ls) if s.split('#')[0].strip()=='b'),None)
  if bi is not None:
   bounds=ls[bi+1:bi+1+n];assert len(bounds)==n
   finite=all(s.split()[0] in ('0','4') for s in bounds)
 m=metadata[name];rows.append(dict(name=name,format=fmt,nvar=n,ncon=hdr[1],nobj=hdr[2],finite_original_box=finite,objtype=m['objtype'],objcurvature=m['objcurvature'],probtype=m['probtype'],sha256=allfiles[name]))
res={'note':'NL header screen only, not reader-native admission. Binary bounds unparsed; unbounded original boxes may become finite in presolve. Metadata quadratic is not semantic admission.','all_official_files_match_pinned_archive':True,'full_names':len(names),'format_counts':formats,'screen_counts':{'zero_nlc_nonlinear_obj':len(rows),'explicit_finite_text_box':sum(r['finite_original_box'] is True for r in rows),'explicit_finite_text_quadratic_metadata':sum(r['finite_original_box'] is True and r['objtype']=='quadratic' for r in rows)},'inputs':{str(p):digest(p) for p in [BENCH/'sets/full.txt',BENCH/'data/minlplib.sha256',ROOT/'instancedata.csv',ROOT/'minlplib_nl.zip']},'zero_nlc_nonlinear_obj':rows,'all_official_nl_sha256':allfiles}
(OUT/'header-census.json').write_text(json.dumps(res,indent=2)+'\n'); print(json.dumps(res['screen_counts']))
