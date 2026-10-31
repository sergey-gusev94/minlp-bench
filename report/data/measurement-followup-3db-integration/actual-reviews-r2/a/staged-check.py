from pathlib import Path
import sys,json,subprocess,hashlib,builtins
from unittest.mock import patch
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent
sys.path.insert(0,str(R/'report/tools'))
import check_topic_report as c
seen={};opened=set();rb=Path.read_bytes;rt=Path.read_text;op=builtins.open
H=lambda b:hashlib.sha256(b).hexdigest()
def capture(p):
 p=Path(p).resolve()
 if p.is_relative_to(R/'report') and p.is_file():seen[p.relative_to(R).as_posix()]=H(rb(p))
def readb(p,*a,**k):capture(p);return rb(p,*a,**k)
def readt(p,*a,**k):capture(p);return rt(p,*a,**k)
def opening(p,*a,**k):
 if isinstance(p,(str,Path)):
  path=Path(p).resolve()
  if path.is_relative_to(R/'report') and path.is_file():capture(path);opened.add(path.relative_to(R).as_posix())
 return op(p,*a,**k)
with patch.object(Path,'read_bytes',readb),patch.object(Path,'read_text',readt),patch.object(builtins,'open',opening):result=c.check(R/'report')
p=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE);bad=[]
for name,digest in seen.items():
 p.stdin.write((':'+name+'\n').encode());p.stdin.flush();line=p.stdout.readline().decode().split()
 if len(line)!=3:bad.append(name);continue
 b=p.stdout.read(int(line[2]));p.stdout.read(1)
 if H(b)!=digest:bad.append(name)
p.stdin.close();p.wait();out={'unique_report_paths_read':len(seen),'builtins_open_report_paths':sorted(opened),'index_mismatch':bad,'result':result}
(O/'staged-check.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='result'},indent=2));assert not bad
