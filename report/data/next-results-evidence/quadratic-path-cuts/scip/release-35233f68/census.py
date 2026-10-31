"""Prospective JC02 path census from immutable original-reader observations.

Raw product coefficients are deliberately ignored: this is a conservative lead
list for a direct-carrier subset, not an admission or exhaustive affected list.
"""
from pathlib import Path
import hashlib, json

P = Path(__file__).resolve().parent
OLD = Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/scip/release-87540072')
FULL = Path('/home/sgusev/repo/minlp-bench/sets/full.txt')
CORP = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def parse(path):
    vs, sq, ed, point = {}, {}, {}, None
    for line in path.read_text(errors='replace').splitlines():
        t = line.split('\t')
        if t[0] == 'POINT':
            if point is not None: yield point, vs, sq, ed
            point = list(map(int, t[1:])); vs, sq, ed = {}, {}, {}
        elif t[0] == 'VAR' and len(t)==7:
            vs[int(t[1])] = (t[2], int(t[3]), *map(float.fromhex,t[4:7]))
        elif t[0] in ('SQUARE','PRODUCT') and len(t)==7:
            a,b,q,pos,neg = map(int,t[1:6]); z = (q,pos,neg,float.fromhex(t[6]))
            if t[0]=='SQUARE': sq[a] = z
            else: ed[tuple(sorted((a,b)))] = z
    if point is not None: yield point, vs, sq, ed

def paths(vs,sq,ed,native=False,cap=1,require_bounds=True):
    def good(v):
        return v in vs and (not require_bounds or abs(vs[v][2])<1e20 and abs(vs[v][3])<1e20 and vs[v][2]<vs[v][3]) and (vs[v][1]==0 or v in sq and (not native or sq[v][0]>=0 and sq[v][1]>0))
    adj={v:set() for v in vs if good(v)}
    for (a,b),z in ed.items():
        if a!=b and a in adj and b in adj and (not native or z[0]>=0 and z[1]>0 and z[2]>0):
            adj[a].add(b); adj[b].add(a)
    n=0
    for b in sorted(adj):
        for c in sorted(adj[b]):
            for a in sorted(adj[b]-{c}):
                for d in sorted(adj[c]-{a,b}):
                    path=(a,b,c,d)
                    if path>path[::-1] or all(vs[v][1]==0 for v in path): continue
                    yield path
                    n+=1
                    if n>=cap: return

def main():
    cv=json.loads((OLD/'corpus-verification.json').read_text())
    assert sha(FULL)==cv['full_list_sha256']
    pinned={r['name']:r['sha256'] for r in cv['instances']}
    rows=[]; leads=[]
    for name in FULL.read_text().split():
        assert sha(CORP/(name+'.nl'))==pinned[name]
        log=OLD/'source-gate/raw'/(name+'.log')
        data=log.read_text(errors='replace')
        ps=list(parse(log)); example=[]; broad_example=[]
        for _,vs,sq,ed in ps:
            example=list(paths(vs,sq,ed))
            if example: break
        for _,vs,sq,ed in ps:
            broad_example=list(paths(vs,sq,ed,require_bounds=False))
            if broad_example: break
        squares=max((len(sq) for _,vs,sq,ed in ps),default=0)
        if squares>=4 or broad_example: leads.append(name)
        rows.append({'name':name,'nl_sha256':pinned[name],'log':str(log),'log_sha256':sha(log),'reader_complete':'END\t' in data,'bounded_example_path':example,'bounds_ignored_example_path':broad_example,'raw_square_count':squares})
    (P/'prospective.txt').write_text(''.join(n+'\n' for n in leads))
    (P/'census.json').write_text(json.dumps({'procedure':__doc__,'full_list_sha256':sha(FULL),'corpus_verification_sha256':sha(OLD/'corpus-verification.json'),'prospective_count':len(leads),'instances':rows},indent=2)+'\n')
    print('prospective >=4 direct squares or mixed direct path ignoring bounds:',len(leads),'bounded leads:',sum(bool(r['bounded_example_path']) for r in rows),'incomplete readers:',sum(not r['reader_complete'] for r in rows))
if __name__=='__main__': main()
