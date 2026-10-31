"""Acyclic packet inventory. Only seal after two reviews bind identical payload."""
from pathlib import Path
import hashlib,json,sys,re
O=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory(payload=False):
 out=[]
 for p in sorted(O.rglob('*')):
  if not p.is_file():continue
  r=p.relative_to(O).as_posix()
  if r in ['seal.json','SEAL.sha256']:continue
  if payload and (r=='payload-manifest.json' or r in ['reviews/final-a.md','reviews/final-b.md'] or r.startswith('reviews/final2-a/') or r.startswith('reviews/final2-b/')):continue
  out.append({'path':r,'bytes':p.stat().st_size,'sha256':digest(p)})
 return out
def write(p,d):p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
mode=sys.argv[1]
if mode=='payload':write(O/'payload-manifest.json',{'schema':1,'scope':'whole fixed theory/source/numerical/report payload; final review receipts/scratch and seals excluded to avoid cycles; prior failed rounds included','files':inventory(True)})
elif mode=='verify':
 m=json.loads((O/'payload-manifest.json').read_text())
 assert inventory(True)==m['files'],'payload membership or bytes changed'
 for e in m['files']:
  p=O/e['path'];assert p.stat().st_size==e['bytes'] and digest(p)==e['sha256'],e['path']
 print('payload verified',digest(O/'payload-manifest.json'),len(m['files']))
elif mode=='seal':
 m=json.loads((O/'payload-manifest.json').read_text())
 assert inventory(True)==m['files'],'payload membership or bytes changed'
 for e in m['files']:assert digest(O/e['path'])==e['sha256'],e['path']
 rs=[O/'reviews/final-a.md',O/'reviews/final-b.md']
 for p in rs:
  assert p.is_file(),str(p)
  review=p.read_text()
  assert re.findall(r'^Verdict: (.*)$',review,re.M)==['PASS'],str(p)
  assert re.findall(r'^Unresolved material findings: (.*)$',review,re.M)==['0'],str(p)
  assert re.findall(r'^Payload SHA256: (.*)$',review,re.M)==[digest(O/'payload-manifest.json')],str(p)
 write(O/'seal.json',{'schema':1,'status':'sealed_complete_theory_source_packet','ready_for_code':False,'report_integration_pending':True,'native_speed_benefit_established':False,'whole_final_review_payload_sha256':digest(O/'payload-manifest.json'),'reviews':[{'path':str(p.relative_to(O)),'sha256':digest(p)} for p in rs],'seal_excludes':['seal.json','SEAL.sha256'],'files':inventory(False)})
 (O/'SEAL.sha256').write_text(digest(O/'seal.json')+'  seal.json\n')
 print('sealed',digest(O/'seal.json'))
else:raise ValueError(mode)
