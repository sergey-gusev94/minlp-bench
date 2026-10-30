"""Run the existing report checker using staged bytes for report file reads."""
from pathlib import Path
import hashlib, json, subprocess, sys

R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent
ordinary_bytes=Path.read_bytes
ordinary_text=Path.read_text
reads={}
ledger_paths=['report/decisions.csv',
    'report/data/campaign-execution/discopt-aliases-scope-addition/before-925ad18/decisions.csv',
    'report/data/engineering-scope/before-d2f9ba3/decisions.csv']
for name in ledger_paths:
    assert ordinary_bytes(R/name)==subprocess.check_output(
        ['git','-C',str(R),'show',':'+name])

def index_bytes(path):
    name=str(path.resolve().relative_to(R))
    data=subprocess.check_output(['git','-C',str(R),'show',':'+name],stderr=subprocess.PIPE)
    reads[name]=hashlib.sha256(data).hexdigest()
    return data

def staged_bytes(path):
    if path.resolve().is_relative_to(R/'report'):
        return index_bytes(path)
    return ordinary_bytes(path)

def staged_text(path,encoding=None,errors=None,newline=None):
    if path.resolve().is_relative_to(R/'report'):
        return index_bytes(path).decode(encoding or 'utf-8',errors or 'strict')
    return ordinary_text(path,encoding=encoding,errors=errors)

Path.read_bytes=staged_bytes
Path.read_text=staged_text
sys.path.insert(0,str(R/'report/tools'))
from check_topic_report import check
result=check(R/'report')
Path.read_bytes=ordinary_bytes
Path.read_text=ordinary_text
required=['report/data/measured-topic-extension/scip-path-r1/acceptance.json', 'report/data/measured-topic-extension/jc04-r1/acceptance.json', 'report/data/measured-topic-extension/jc04-r1/data-review-a.json', 'report/data/measured-topic-extension/jc04-r1/data-review-b.json']
assert all(name in reads for name in required)
out={'status':'PASS','role':'Existing complete report checker with staged bytes for Path report-file reads; this is not a new checkout or scientific replay.',
     'staged_report_reads':reads,'checker_result':result,
     'ledger_working_equals_index':True,
     'ledger_paths_compared':ledger_paths,
     'remaining_scope':'Path.open ledger reads use working bytes, separately compared to index; no environment or native attestation.'}
(D/'staged-check.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','staged_report_files_read':len(reads),'acceptance_staged_and_read':True}))
