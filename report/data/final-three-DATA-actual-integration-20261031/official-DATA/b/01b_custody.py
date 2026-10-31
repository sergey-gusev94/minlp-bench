from pathlib import Path
import json, hashlib, os, stat, datetime, zipfile, struct
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=Path(__file__).parent
P=R/'report/data/scip-allocation-correction-41167673425'
N=R/'report/data/four-family-correction-actual-integration-20261031'
E=B/'four-family-correction-locator-delta-20261031'
def digest(p):
    return hashlib.sha256(os.readlink(p).encode() if p.is_symlink() else p.read_bytes()).hexdigest()
def save(name,d):
    with (O/name).open('x') as f: json.dump(d,f,indent=2); f.write('\n')
def load(p): return json.loads(p.read_text())
expected={B/'four-family-correction-publication-20261031/remote-publication.json':'7b7ba59a02627170f7b2bd8f50a667c6601a18855d14864bb3e185a1724d5333',B/'scip-correction-official-DATA-tasks-41167673425/COMMON.md':'66516d7ff1ffd4a813491057b9170791630d3abf9339cf2ac3285cce7ecfddf6',N/'root-integration.json':'6c9b2779db716d8456d3b4b60ba5106cc7c83fc6ee3799d52f257fffb6cde9d6',N/'work-remaining.json':'2459d564a9532890fcca6f23b3d7af21c9c07557fd71d2e102709da2cbdb1f34',E/'actual-report.pdf':'cb5a3ec36a9dcd3fe5d99d34268d8831e43c853cfe605b1fb37ca6e9808211a5'}
for p,h in expected.items(): assert digest(p)==h,str(p)
pub=load(B/'four-family-correction-publication-20261031/remote-publication.json')
assert pub['head']=='da4bda3c1621c1fbb9724018f53f392b81df1712'
binding=load(E/'actual-input-binding.json')
input_checks={f:digest(R/f)==x['sha256'] for f,x in binding['source_inputs'].items()}
assert all(input_checks.values())
assert binding['actual_report_pdf_sha256']==digest(E/'actual-report.pdf')==digest(R/'report/main.pdf')
prot=load(B/'preserved-worktree.json')['files']
assert len(prot)==476
assert all(digest(R/f)==h for f,h in prot.items())
# Read index metadata as bytes only, without any Git command or repository change.
gitdir=Path((R/'.git').read_text().strip().split(': ',1)[1])
index=(gitdir/'index').read_bytes()
assert index[:4]==b'DIRC'
version,count=struct.unpack('>II',index[4:12]); assert version in (2,3)
at=12; entries={}
for _ in range(count):
    start=at; sha=index[at+40:at+60].hex(); flags=struct.unpack('>H',index[at+60:at+62])[0];at+=62
    if flags&0x4000: at+=2
    end=index.index(0,at);name=index[at:end].decode();at=start+((end-start+1+7)//8)*8
    entries[name]=sha
unstaged=[]
for f in prot:
    blob=(R/f).read_bytes(); sha=hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest()
    assert f not in entries or entries[f]!=sha,f
    unstaged.append(f)
inventory={}
roots=[P,B/'scip-allocation-correction-DATA-intake-41167673425',B/'benchmarks/scip-allocation-correction-41167673425',E,R/'report/chapters/evidence/scip-correction-41167673425',N/'actual-reviews/scip']
for root in roots:
    for p in sorted(root.rglob('*')):
        if p.is_file() or p.is_symlink(): inventory[str(p)]={'sha256':digest(p),'bytes':p.lstat().st_size,'kind':'symlink' if p.is_symlink() else 'file'}
for f in binding['source_inputs']:
    if 'scip' in f or 'current-work' in f or 'adoption' in f or 'progress' in f:
        p=R/f;inventory[str(p)]={'sha256':digest(p),'bytes':p.stat().st_size,'kind':'file'}
for p in expected:inventory[str(p)]={'sha256':digest(p),'bytes':p.stat().st_size,'kind':'file'}
save('entry-inputs.json',inventory)
# Actual affected-report authority is permitted; this is not any NEW-run DATA vote.
A=N/'actual-reviews/scip';manifest=load(A/'output-manifest.json');receipt=load(A/'receipt.json');seal=load(A/'SEAL.json')
assert digest(A/'output-manifest.json')=='67a01d2de372c7f183072442aa8e174f00d63e59edc51302d9c09ef8c34c51bd'
assert digest(A/'receipt.json')=='66f934b6d9368e3afd9ef3390d6ba4d2e45acbbe6bfb6a313bd7685b8d2dd7ac'
items=manifest['files']; items=items.items() if isinstance(items,dict) else ((x['path'],x) for x in items)
verified=0
for f,x in items:
    assert digest(A/f)==x['sha256'],f
    assert (A/f).stat().st_size==x['bytes'];verified+=1
save('entry-custody.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'publication':pub,'expected_hashes':{str(p):h for p,h in expected.items()},'PDF_subject':'immutable E/actual-report.pdf','source_inputs_exact':len(input_checks),'protected_exact_UNSTAGED':len(unstaged),'index_sha256':hashlib.sha256(index).hexdigest(),'index_version':version,'presentation_manifest_members_verified':verified,'presentation_receipt':receipt,'presentation_seal':seal,'inventory_files':len(inventory),'gate':load(N/'root-integration.json'),'work':load(N/'work-remaining.json')})
print(json.dumps({'expected_bindings':len(expected),'source_inputs_exact':len(input_checks),'protected_exact_UNSTAGED':476,'presentation_manifest_members':verified,'inventory_files':len(inventory)}))
