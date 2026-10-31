"""Independent exact graph-cut certificate; no imported owner or solver."""
import json,hashlib
from pathlib import Path
from collections import defaultdict,deque
P=Path(__file__).resolve().parents[3]
s=json.loads((P/'inputs/pilot/results/loaded-source.json').read_text())
groups=[sorted(i for i,v in r[1]) for r in s['rows'][:30]]
owner={v:(i,a) for i,g in enumerate(groups) for a,v in enumerate(g)}
w={}
for mon,c in s['objective']:
    (i,a),(j,b)=[owner[k] for k in mon]
    if a==b==0:w[i,j]=int(c)//8
adj=[set() for _ in range(30)];cap=defaultdict(int)
for (i,j),c in w.items():adj[i].add(j);adj[j].add(i);cap[i,j]=c;cap[j,i]=c
certificates=[]
for sink in range(1,30):
    residual=defaultdict(int,cap);value=0
    while True:
        prev={0:None};queue=deque([0])
        while queue and sink not in prev:
            u=queue.popleft()
            for v in sorted(adj[u]):
                if v not in prev and residual[u,v]>0:prev[v]=u;queue.append(v)
        if sink not in prev:break
        v=sink;path=[]
        while v!=0:path.append((prev[v],v));v=prev[v]
        amount=min(residual[a,b] for a,b in path)
        for a,b in path:residual[a,b]-=amount;residual[b,a]+=amount
        value+=amount
    # Verify skew-symmetric signed flows, capacity and divergence from scratch.
    flow={(i,j):cap[i,j]-residual[i,j] for (i,j) in w}
    divergence=[0]*30
    for (i,j),f in flow.items():
        if abs(f)>w[i,j]:raise ValueError('capacity')
        divergence[i]+=f;divergence[j]-=f
    expected=[0]*30;expected[0]=value;expected[sink]=-value
    if divergence!=expected:raise ValueError('flow conservation')
    reached=set(prev);cut=sum(c for (i,j),c in w.items() if (i in reached)!=(j in reached))
    if cut!=value:raise ValueError('max flow cut equality')
    certificates.append({'sink':sink,'value':value,'reachable':sorted(reached),'flows':[[i,j,f] for (i,j),f in flow.items()]})
lam=min(c['value'] for c in certificates)
print(json.dumps({'status':'PASS','manifest_sha256':hashlib.sha256((P/'content-manifest.json').read_bytes()).hexdigest(),'loaded_source_sha256':hashlib.sha256((P/'inputs/pilot/results/loaded-source.json').read_bytes()).hexdigest(),'raw_NL_sha256':hashlib.sha256((P/'inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl').read_bytes()).hexdigest(),'source_edges':[[i,j,c] for (i,j),c in sorted(w.items())],'certificate_cost':{'source_table_replay':'O(E L^2) exact operations','proposal':'G-1 integral Edmonds-Karp max flows, worst O(G^2 E^2) operations','certificate_verification':'O(G E) exact capacity/conservation operations','certificate_storage':'O(G E) integer flow entries','native_recognition_or_setup_cost':'UNQUALIFIED'},'all_sinks_exact_flow_certificates':certificates,'global_min_cut':lam,'integer_span':5,'stronger_integer_floor':12992+lam*5,'scope':'Independent mathematical suggestion only; no new native model, activation, measurement or code authority.'},indent=2))
