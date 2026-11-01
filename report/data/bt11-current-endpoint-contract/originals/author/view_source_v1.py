"""Narrow immutable source reader, retaining its exact selected stdout and status."""
import hashlib
import json
import re
import subprocess
import sys
from read_inputs_v1 import OUT, TRIAGE, ENV, bind

def main():
    source_path, selection, label = sys.argv[1:]
    idx=json.loads((TRIAGE/'source-bindings.json').read_bytes())
    entry=next(e for e in idx['files'] if e.get('family')=='BT08' and e['source_path']==source_path)
    argv=['git','-C',idx['repository_read_only'],'cat-file','blob',idx['revision']+':'+source_path]
    r=subprocess.run(argv,env=ENV,capture_output=True)
    if r.returncode or hashlib.sha256(r.stdout).hexdigest()!=entry['b4_sha256']:
        raise ValueError('immutable input refused')
    lines=r.stdout.decode().splitlines()
    if selection.startswith('find='):
        pattern=re.compile(selection[5:])
        selected=[(n,line) for n,line in enumerate(lines,1) if pattern.search(line)]
    else:
        ranges=[tuple(map(int,item.split(':'))) for item in selection.split(',')]
        selected=[(n,line) for n,line in enumerate(lines,1) if any(a<=n<=b for a,b in ranges)]
    stdout=''.join(f'{n:6d} {line}\n' for n,line in selected)
    p=OUT/(label+'.stdout.txt')
    if p.exists():
        raise FileExistsError(p)
    p.write_text(stdout)
    rec={'program':bind(__file__),'python':sys.version,'argv':sys.argv,'source_argv':argv,
         'source_revision':idx['revision'],'source_sha256':entry['b4_sha256'],
         'stdout':bind(p),'stderr':r.stderr.decode(),'status':r.returncode}
    (OUT/(label+'.receipt.json')).write_text(json.dumps(rec,indent=2)+'\n')
    print(stdout,end='')

if __name__=='__main__':
    main()
