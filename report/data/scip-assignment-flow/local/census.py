from pathlib import Path
import csv,json,os,subprocess
root=Path(__file__).parent
nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
full=set(Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split())
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',BLIS_NUM_THREADS='1')
records=[]
for row in csv.DictReader(open(nl.parent/'instancedata.csv'),delimiter=';'):
 name=row['name']
 if name not in full or not 3<=int(row['nvars'])<=255 or int(row['ncontvars'])!=0 or not 2<=int(row['ncons'])<=64:
  continue
 out=subprocess.run([str(root/'census'),str(nl/(name+'.nl'))],env=env,text=True,capture_output=True,timeout=30)
 records.append(dict(instance=name,admitted=out.returncode==0 and 'CENSUS 1'in out.stdout,reader_error=None if out.returncode==0 else out.stderr[-1000:]))
summary=dict(method='Native original-source recognizer; no transformation, flow, optimization or timing comparison',metadata_filter='full; original MINLPLib nvars3..255, ncontvars0, ncons2..64; reader adds one epigraph variable and constraint',candidates=len(records),admitted=sum(r['admitted']for r in records),records=records)
(root/'census.json').write_text(json.dumps(summary,indent=2)+'\n')
(root/'affected.txt').write_text(''.join(r['instance']+'\n'for r in records if r['admitted']))
print(summary['candidates'],summary['admitted'])
