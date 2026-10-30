"""Targeted integrity/document checks; never imports solver or builds TeX."""
from pathlib import Path
import hashlib,json,re
OUT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def validate():
    m=json.loads((OUT/'source-manifest.json').read_text())
    for r in m['records']:
        b=(OUT/r['snapshot']).read_bytes();need(sha(b)==r['sha256'] and len(b)==r['bytes'],'input '+r['snapshot'])
        need(r.get('triage_match') is not False,'triage drift')
    ch=json.loads((OUT/'checks.json').read_text());co=json.loads((OUT/'checks-optimized.json').read_text())
    h=sha((OUT/'check_exact.py').read_bytes())
    for c in [ch,co]:
        need(c['status']=='PASS' and c['script_sha256']==h,'check binding')
        need(c['total_tests']==len(c['tests']) and all(x['status']=='PASS' for x in c['tests']),'check totals')
    need(ch['tests']==co['tests'] and ch['full_model_replacements']==co['full_model_replacements'],'normal/optimized parity')
    t=(OUT/'report.tex').read_text();stack=[]
    for kind,env in re.findall(r'\\(begin|end)\{([^}]+)\}',t):
        if kind=='begin':stack.append(env)
        else:need(bool(stack) and stack.pop()==env,'TeX environment')
    need(not stack,'TeX environments open')
    balance=0
    for line in t.splitlines():
        for token in re.finditer(r'(?<!\\)[{}]',re.split(r'(?<!\\)%',line)[0]):
            balance+=1 if token[0]=='{' else -1;need(balance>=0,'TeX braces')
    need(balance==0,'TeX brace balance')
    for f in OUT.iterdir():
        if f.suffix in ['.md','.tex','.py','.json']:
            s=f.read_text();need(s.endswith('\n'),'newline '+f.name);need(all(x==x.rstrip() for x in s.splitlines()),'whitespace '+f.name)
    receipt=dict(status='PASS',frozen_inputs=len(m['records']),checks_per_mode=ch['total_tests'],full_model_replacements_per_mode=ch['full_model_replacements'],normal_optimized_agree=True,tex_validation='static braces/environments only; no typesetting or actual report integration',solver_imports=False,native_runs=False)
    (OUT/'validation.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
if __name__=='__main__':validate()
