"""Literal navigation within two of the four permitted complete immutable objects."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

out=Path(__file__).resolve().parent
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS']='0'
records=[]
for name,terms in [('prop_obbt.c',['initBounds(', '->index =', 'indicatorVarIsInteresting(']),('lp.c',['insertColChgcols(', 'rowSideChanged('])]:
    argv=['git','-C','/home/sgusev/repo/scip-dev','cat-file','blob','b4a481d944097755c652877421d4d40ba043f3fa:src/scip/'+name]
    p=subprocess.run(argv,env=env,capture_output=True)
    records.append({'argv':argv,'status':p.returncode,'stderr':p.stderr.decode(),'sha256':hashlib.sha256(p.stdout).hexdigest(),'matches':[f'{i}: {s}' for i,s in enumerate(p.stdout.decode().splitlines(),1) if any(t in s for t in terms)]})
    assert p.returncode==0
print(json.dumps({'python':sys.version,'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':records},indent=2))
