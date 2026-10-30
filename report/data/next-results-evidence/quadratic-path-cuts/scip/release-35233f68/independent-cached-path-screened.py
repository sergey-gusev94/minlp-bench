"""Read-only exact necessary-screen follow-up, cached strict data only.
No row export or native activation; a finite capped-U test is not absence proof.
"""
from pathlib import Path
from fractions import Fraction as R
import importlib.util,json,hashlib,time
O=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('s',O/'independent-cached-path-scout.py');s=importlib.util.module_from_spec(sp);sp.loader.exec_module(s)
def run():
 start=time.monotonic();records=[]
 for f in sorted((s.B/'strict-native').glob('*.log')):
  for p in list(s.points(f))[-2:]:
   m,Q,V=s.data(p,True)
   good={i for i in m if min(m[i],1-m[i],Q[i]-m[i]*m[i])>=0}
   ed={}
   for (i,j),v in V.items():
    if i not in good or j not in good:continue
    a=Q[i]-m[i]*m[i];b=Q[j]-m[j]*m[j];c=v-m[i]*m[j]
    if min(v,m[i]-v,m[j]-v,1-m[i]-m[j]+v)>=0 and a*b-c*c>=0:ed[i,j]=v
   fm={i:float(m[i]) for i in good};fQ={i:float(Q[i]) for i in good};fV={e:float(v) for e,v in ed.items()}
   ad={i:[] for i in good}
   for i,j in ed:ad[i].append(j);ad[j].append(i)
   count=0;cap=False;tops=[]
   for b in sorted(ad):
    for d in sorted(ad[b]):
     for i in sorted(ad[b]):
      if i==d:continue
      for j in sorted(ad[d]):
       path=(i,b,d,j)
       if len(set(path))<4 or path>path[::-1] or all(p['vs'][v][1]==0 for v in path):continue
       if count>=10000:cap=True;break
       count+=1
       for mask in range(16):
        r,val,u=s.value(path,mask,fm,fQ,fV)
        if r<1e-12 and (len(tops)<16 or r<tops[-1][0]):
         tops.append((r,path,mask));tops.sort();del tops[16:]
      if cap:break
     if cap:break
    if cap:break
   rows=[]
   for _,path,mask in tops:
    r,val,u=s.value(path,mask,m,Q,ed)
    rows.append({'path':path,'mask':mask,'U':str(u),'value':str(val),'unreflected_NU_reference_reserve':-float(r)})
   records.append({'name':f.stem,'point':p['number'],'screened_nodes':len(good),'screened_edges':len(ed),'enumerated_paths':count,'cap_reached':cap,'top_exact_rows':rows,'log_sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
 result={'scope':'exact scalar-epigraph, box pair RLT, pair covariance PSD screens; NOT compact diagonal cap or triple promise; last2 cached observations; first10000 reversal-unique paths; cappedU[1,16]; all16 reflections; exact repricing top16 numerical candidates','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scout_source_sha256':hashlib.sha256((O/'independent-cached-path-scout.py').read_bytes()).hexdigest(),'wall_s':time.monotonic()-start,'records':records}
 (O/'independent-cached-path-screened.json').write_text(json.dumps(result,indent=2)+'\n')
 rows=[r for rec in records for r in rec['top_exact_rows']]
 print('queries',len(records),'nonempty',sum(r['enumerated_paths']>0 for r in records),'paths',sum(r['enumerated_paths'] for r in records),'exactrepricings',len(rows),'negatives',sum(R(r['value'])<0 for r in rows),'wall_s',result['wall_s'])
 print('negative rows',[(rec['name'],rec['point'],r) for rec in records for r in rec['top_exact_rows'] if R(r['value'])<0])
if __name__=='__main__':run()
