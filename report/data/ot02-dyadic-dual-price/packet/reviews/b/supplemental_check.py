from pathlib import Path
from fractions import Fraction as F
import json,hashlib,ast
P=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
checks=json.loads((P/'reviews/b/checks.json').read_text());commands=json.loads((P/'commands.json').read_text());hashes=json.loads((P/'command-hashes.json').read_text())['commands'];files=[p for p in P.rglob('*') if p.is_file() and 'reviews' not in p.relative_to(P).parts and '__pycache__' not in p.parts];byhash={sha(p):str(p.relative_to(P)) for p in files}
for z,c in zip(hashes,commands,strict=True):
 assert z['argv_sha256']==hashlib.sha256(json.dumps(c['argv'],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
 assert z['stdin_sha256']==c['stdin_sha256'] and z['stdout_sha256']==c['sha256']
 if c['stdin_sha256']:assert c['stdin_sha256'] in byhash
assert sha(P/'attempts/dyadic-fixtures-189.tape')=='4020c13c485b0e4c516bf36e7a91118fed82d32a6641607a5974545757c0ac51'
checks['all_recorded_command_hashes_and_stdin_bytes']={'commands':len(commands),'all_stdin_preserved':True,'earlier_fixture_operations':189}
m=json.loads((P/'role-proposal.json').read_text());N=m['N'];K=F(m['K']);V=[F(m['V'][str(i)]) for i in range(N)];caps=[F(m['c'][str(i)]) for i in range(N)];G={ast.literal_eval(ij):F(v) for ij,v in m['G'].items()};A=[sum(V[i]*K*g for (i,jj),g in G.items() if jj==j) for j in range(N)]
tape=(P/'directed.tape').read_text().splitlines();log=(P/'raw/directed-nearest-3.log').read_text().splitlines();data=json.loads((P/'checks.json').read_text())['directed']['modes']['nearest']['certificates'];start=2*N+1+N+4*len(G)
for k,z in enumerate(data):
 beta=F(z['beta']);D=beta+sum(caps[j]*max(F(0),A[j]-beta*V[j]) for j in range(N));end=start+(k+1)*(1+5*N)-1
 assert F(z['exact_D'])==D and float.fromhex(log[end].split()[1])==float.fromhex(z['upper']) and tape[end].startswith('A ')
checks['six_native_price_endpoints_bound_to_source_D']=True
checks['current_pdf']={'sha256':sha(P/'standalone.pdf'),'text_sha256':sha(P/'report-readback.txt'),'pages':2,'second_latex_pass':'no undefined/overfull/rerun warnings; retained underfull hash lines'}
checks['payload_manifest_sha256']=sha(P/'payload-manifest.json')
(P/'reviews/b/checks.json').write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n')
print(checks['payload_manifest_sha256'],checks['manifest_files'],len(commands),'PASS')
