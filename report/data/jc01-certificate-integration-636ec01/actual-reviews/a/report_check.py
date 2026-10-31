import sys,json,hashlib,subprocess
from pathlib import Path
from unittest.mock import patch
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'report/tools'));import check_topic_report
original=Path.read_bytes;reads={};stream=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def read(p):
 b=original(p)
 if p.is_relative_to(R/'report'):
  n=str(p.relative_to(R));stream.stdin.write((':'+n+'\n').encode());stream.stdin.flush();h=stream.stdout.readline().split();assert len(h)==3 and h[1]==b'blob',n
  v=stream.stdout.read(int(h[2]));assert stream.stdout.read(1)==b'\n';assert b==v,'working/index '+n;reads[n]=hashlib.sha256(b).hexdigest();return v
 return b
def text(p,encoding=None,errors=None):return read(p).decode(encoding or 'utf-8',errors or 'strict')
with patch.object(Path,'read_bytes',read),patch.object(Path,'read_text',text):result=check_topic_report.check(R/'report')
for p in ['report/decisions.csv','report/data/campaign-execution/discopt-aliases-scope-addition/before-925ad18/decisions.csv','report/data/engineering-scope/before-d2f9ba3/decisions.csv']:assert original(R/p)==subprocess.check_output(['git','-C',str(R),'show',':'+p])
stream.terminate();(A/'active-check.json').write_text(json.dumps({'status':'PASS','staged_read_count':len(reads),'staged_reads':reads,'ledger_exact_index_comparisons':3,'result':result},indent=2)+'\n');print('PASS',len(reads),result['current'])
