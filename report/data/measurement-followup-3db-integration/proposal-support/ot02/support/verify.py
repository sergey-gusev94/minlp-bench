"""Read-only proposal transport verification. Never execute scientific evidence."""
from pathlib import Path
from collections import Counter, defaultdict
import argparse, gzip, hashlib, json, re, subprocess

O=Path(__file__).resolve().parents[1]
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=O.parent/'native-pilots/scip-ot02-dyadic'
D='report/data/ot02-dyadic-native-deferral'
CHAPTER='report/chapters/scip-ot02-native-deferral.tex'
LEAF='report/chapters/evidence/ot02-dyadic-native-deferral.tex'
PUB='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
def sha(b):return hashlib.sha256(b).hexdigest()
def j(p):return json.loads(p.read_bytes())
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--actual-root',type=Path);args=ap.parse_args()
    actual=args.actual_root; A=actual or O/'apply';T=A/D
    m=j(T/'copy-omission-manifest.json');rows=m['files'];raws={};grows=defaultdict(list)
    for e in rows:
        if e['action']=='external-identity-omission':
            # Verify a separately identified local dependency; do not execute it.
            b=Path(e['source']).read_bytes();assert sha(b)==e['source_sha256'] and len(b)==e['source_bytes'],e['source']
        elif 'destination' in e:
            raw=(A/e['destination']).read_bytes();assert sha(raw)==e['payload_sha256']
            b=gzip.decompress(raw) if e['encoding'].startswith('gzip') else raw
            assert sha(b)==e['source_sha256'] and len(b)==e['source_bytes'];raws[(e['source'],e['source_sha256'])]=b
        else:grows[e['repository']].append(e)
    for repo,group in grows.items():
        trees={}
        for commit in {e['commit'] for e in group}:
            tree={}
            for line in git(repo,'ls-tree','-rz',commit).split(b'\0'):
                if line:
                    meta,path=line.split(b'\t',1);tree[path.decode()]=meta.split()[2].decode()
            trees[commit]=tree
        for e in group:assert trees[e['commit']].get(e['path'])==e['blob'],e['path']
        proc=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
        byblob=defaultdict(list)
        for e in group:byblob[e['blob']].append(e)
        for blob,entries in byblob.items():
            proc.stdin.write((blob+'\n').encode());proc.stdin.flush();head=proc.stdout.readline().split()
            assert len(head)==3 and head[1]==b'blob';n=int(head[2]);raw=proc.stdout.read(n);assert len(raw)==n and proc.stdout.read(1)==b'\n'
            for e in entries:
                assert sha(raw)==e['payload_sha256'] and len(raw)==e['payload_bytes']
                b=gzip.decompress(raw) if e['encoding'].startswith('gzip') else raw
                assert sha(b)==e['source_sha256'] and len(b)==e['source_bytes'];raws[(e['source'],e['source_sha256'])]=b
        proc.stdin.close();assert proc.wait()==0
    index={(e['source'],e['source_sha256']):e for e in rows}
    ids=j(T/'original-input-identities.json')
    def packet(f):
        key=(str(P/f),ids['native_packet_files'][f])
        if key not in raws:
            assert index[key]['action']=='external-identity-omission'
            return (P/f).read_bytes()
        return raws[key]
    assert len(ids['native_packet_files'])==89 and len(ids['original_payload_files'])==59
    for f,h in ids['native_packet_files'].items():assert (str(P/f),h) in index,f
    ready=json.loads(packet('ready.json'));payload=json.loads(packet('payload-manifest.json'))
    assert sha(packet('payload-manifest.json'))==ready['payload_manifest_sha256']==ids['original_payload_manifest_sha256']
    for f,e in payload['files'].items():
        entry=index[(str(P/f),e['sha256'])];assert entry['source_bytes']==e['bytes']
    assert ready['status']=='PASS_REVIEWED_DEFERRAL_NO_PR'
    assert len(ready['review_files'])==28 and len(ready['review_receipts'])==2
    for f,h in ready['review_files'].items():assert sha(packet(f))==h
    for e in ready['review_receipts']:
        receipt=json.loads(packet(e['path']));assert sha(packet(e['path']))==e['sha256']
        assert receipt['payload_manifest_sha256']==ready['payload_manifest_sha256']
        assert receipt['verdict']=='PASS' and receipt['full_scope'] and not receipt['unresolved_findings']
    old=ids['old_941_packet_files'];assert len(old)==941
    for f,h in old.items():assert (str(O.parent/f),h) in index,f
    audit=json.loads(packet('source-audit.json'));tests=json.loads(packet('audit-tests.json'))
    assert sum(audit['witnesses'].values())==293 and len(audit['extra_rows'])==24
    assert tests['total']==len(tests['cases'])==308 and all(e['pass'] for e in tests['cases'])
    native=packet('raw/native.log').decode();assert native.count('READBACK ')==4 and native.count('RESET ')==2
    assert native.count('SCAN_SYNTAX_ONLY ')==1 and len(packet('raw/native.log'))==4822
    for line in native.splitlines():
        if line.startswith('READBACK '):assert all(t in line.split() for t in ['status=0','active=1','direct=1','unit=1','infinity=1','scalar=0x1p+0','offset=0x0p+0'])
    decision=json.loads(packet('decision.json'))
    for key in ['code','ready_for_code','production_source_recognizer_qualified','legal_bound_consumer_qualified','candidate_OFF_qualified','default_route_ON_activation_qualified','qualified_for_dispatch','speed_measured','DATA_accepted']:
        assert ready[key] is False and decision[key] is False,key
    assert ready['PR'] is None and ready['experiments']==ready['pushes']==ready['production_changes']==0
    assert json.loads(packet('reviews/a/receipt.json'))['verdict']=='HOLD'
    assert b'RLIMIT_FSIZE' in packet('reviews/a/review.md') and b'no dedicated byte cap' in packet('implementation.tex')
    oldtarget=json.loads(packet('attempts/pre-review-correction/payload-manifest-before.json'))
    premap=json.loads(packet('attempts/pre-review-correction/preimage-map.json'))
    assert len(oldtarget['files'])==46
    for f,e in oldtarget['files'].items():
        b=packet(premap.get(f,f));assert sha(b)==e['sha256'] and len(b)==e['bytes'],f
    pre=(O/'preimage'/CHAPTER).read_bytes();append=(O/'wrapper-append.tex').read_bytes()
    assert (A/CHAPTER).read_bytes()==pre+append
    assert (A/LEAF).read_bytes()==packet('implementation.tex')
    assert sha((A/LEAF).read_bytes())=='183efceb856c977ef6fdb5983e9e477c6e880f1f93c722632836d97bfe319d58'
    assert (pre+append).count(b'\\input{chapters/evidence/ot02-dyadic-native-deferral}')==1
    assert pre==git(R,'show',PUB+':'+CHAPTER)
    if not actual:
        assert (R/CHAPTER).read_bytes()==pre,'Owning chapter changed: ROOT must reconcile the exact EOF append.'
        for f in j(O/'preimages.json')['proposed_new_paths_absent_at_capture']:assert not (R/f).exists(),f
    protected=j(O/'support/preservation-before.json');assert len(protected['files'])==476
    for f,h in protected['files'].items():assert sha(((actual or R)/f).read_bytes())==h,f
    for f,h in j(O/'support/source-custody-before.json')['files'].items():assert sha(Path(f).read_bytes())==h,f
    for f,e in j(O/'application-manifest.json')['apply_files'].items():assert sha((A/f).read_bytes())==e['sha256']
    application=j(O/'application-manifest.json')
    for f,e in application['support_publication'].items():
        assert sha((O/f).read_bytes())==e['sha256']
        if actual:assert (actual/e['destination']).read_bytes()==(O/f).read_bytes()
    seal=j(O/'ready.json')
    for f,key in [('application-manifest.json','application_manifest_sha256'),('packet-manifest.json','packet_manifest_sha256'),('support-publication.json','support_publication_sha256')]:
        assert sha((O/f).read_bytes())==seal[key]
    frozen=j(O/'packet-manifest.json')
    actualfiles={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file() and str(p.relative_to(O)) not in frozen['self_exclusions']}
    assert actualfiles==set(frozen['files'])
    for f,e in frozen['files'].items():assert sha((O/f).read_bytes())==e['sha256'] and (O/f).stat().st_size==e['bytes']
    support=j(O/'support-publication.json')
    sources={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file() and p.relative_to(O).parts[0]!='apply'}
    assert sources==set(support['files'])|{e['source'] for e in support['self_exclusions']}
    if actual:
        for e in support['self_exclusions']:assert (actual/e['destination']).read_bytes()==(O/e['source']).read_bytes()
    # The component uses the actual old leaves and real labels, with no placeholders.
    sources=[p.read_text() for p in (O/'standalone').rglob('*.tex') if 'attempts' not in p.parts]
    labels=Counter(x for s in sources for x in re.findall(r'\\label\{([^}]+)\}',s))
    refs=[x for s in sources for x in re.findall(r'\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}',s)]
    assert not [k for k,v in labels.items() if v>1] and not set(refs)-set(labels)
    log=(O/'standalone/main.log').read_text();assert not re.search(r'Overfull|undefined|multiply defined|! LaTeX Error|Rerun to get',log)
    validation=j(O/'support/component-validation.json');assert validation['physical_pages']==10 and validation['visual_inspection_complete']
    assert sha((O/'standalone/main.pdf').read_bytes())==validation['pdf_sha256']
    text=(O/'standalone/main.txt').read_text();compact=re.sub(r'\s+','',text)
    for token in ['308','293','24','4,822','0x1.33b7952d234ecp+0','0x1.33b7952d234f3p+0','Datednativequalificationfollow-up']:
        assert token in compact,token
    result={'status':'PASS','mode':'actual-application-integrity' if actual else 'private-proposal',
      'scope':'Saved byte/custody, transport, exact append and standalone layout/readback; no rerun or independent scientific review.',
      'original_payload':59,'original_controls':2,'review_files':28,'native_packet_total':89,
      'old_packet_identities':941,'AB5_source_Git_references':1411,'protected_files_unchanged':476,
      'evidence_entries':len(rows),'actions':dict(Counter(e['action'] for e in rows)),
      'author_leaf_byte_identical':True,'old_EOF_prefix_exact':True,'author_include_count':1,'component_pages':10,
      'new_component_undefined_references':0,'new_component_duplicate_labels':0,
      'ready_for_root_inspection':True,'actual_integration_reviewed':False,
      'native_scientific_checker_test_build_benchmark_reruns':0}
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
