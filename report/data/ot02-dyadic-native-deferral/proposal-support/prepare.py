"""Prepare only this private report overlay; read saved evidence, never execute it."""
from pathlib import Path
from collections import Counter
import gzip, hashlib, json, subprocess

O = Path(__file__).resolve().parent
B = O.parent
P = B / 'native-pilots/scip-ot02-dyadic'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
PUB = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
AB5 = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
DATA = 'report/data/ot02-dyadic-native-deferral'
CHAPTER = 'report/chapters/scip-ot02-native-deferral.tex'
LEAF = 'report/chapters/evidence/ot02-dyadic-native-deferral.tex'
IMM = Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/source')

def sha(b): return hashlib.sha256(b).hexdigest()
def readj(p): return json.loads(p.read_bytes())
def put(path, data):
    p = O / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)
def putj(path, data): put(path, (json.dumps(data, indent=2, sort_keys=True) + '\n').encode())
def git(repo, *args): return subprocess.check_output(['git', '-C', str(repo), *args])

assert not (O / 'apply').exists(), 'Preserve the completed preparation.'
ready = readj(P / 'ready.json'); payload = readj(P / 'payload-manifest.json')
assert ready['status'] == 'PASS_REVIEWED_DEFERRAL_NO_PR' and len(payload['files']) == 59
assert sha((P/'payload-manifest.json').read_bytes()) == ready['payload_manifest_sha256']
assert sha((P/'implementation.tex').read_bytes()) == '183efceb856c977ef6fdb5983e9e477c6e880f1f93c722632836d97bfe319d58'
for f, e in payload['files'].items():
    data = (P/f).read_bytes(); assert sha(data) == e['sha256'] and len(data) == e['bytes'], f
for f, h in ready['review_files'].items(): assert sha((P/f).read_bytes()) == h, f
for e in ready['review_receipts']:
    receipt = readj(P/e['path']); assert sha((P/e['path']).read_bytes()) == e['sha256']
    assert receipt['payload_manifest_sha256'] == ready['payload_manifest_sha256']
    assert receipt['verdict'] == 'PASS' and receipt['full_scope'] and not receipt['unresolved_findings']

# Only the chapter preimage is an application precondition. ROOT owns other work.
pre = (R/CHAPTER).read_bytes(); assert pre == git(R, 'show', PUB+':'+CHAPTER)
put('preimage/'+CHAPTER, pre)
protected = readj(B/'report-jc04-implementation-proposal/support/preservation-before.json')
assert len(protected['files']) == 476
for f,h in protected['files'].items(): assert sha((R/f).read_bytes()) == h, f
putj('support/preservation-before.json', protected)

append = r'''

\section*{Dated native qualification follow-up: 30 October 2026}
The latest bounded dyadic pilot remains a reviewed deferral. It did not
qualify complete F1 source recognition or a legal native bound consumer.
It published no bound, supplied no candidate ON/OFF qualification and
measured no solve speed. The original theory, root-cap diagnostics,
failed source attempts and unavailable rational-facility attempt above
remain evidence of their dated checkpoints. Their original readiness
flags remain history. ROOT's later separate release at published commit
\path{3dbdf186668e3c7b9817c269116f9a3c5b1e0b79}, with actual report gate
\path{ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598},
authorized this bounded pilot; it did not confer production qualification.

The native syntax and pointer-membership scan cannot establish the full
F1 witness graph. The exact saved-source proof still consumes a role
proposal: its 308 offline cases authenticate 293 necessary witnesses and
retain 24 extra rows, within that diagnostic's scope. One original read
and two transform/presolve/reset cycles establish the recorded ownership
readbacks, with no optimization or bound publication. These observations
support a potential target-range improvement; they establish no saved
search work, absence of other inference or failed speed hypothesis.

Reviewer A's required correction A1 is preserved with the full earlier
payload preimage and both original A/B reviews. A regular-file size limit
does not cap piped stdout or the parent's capture allocation. The corrected
packet states that gap explicitly; fresh whole-final reviewers C and D
accept the deferral only. Native total cost, inherited deadline, exact
source mapping, checked export, ownership and legal consumption still
need qualification. A missing qualified producer is not proof that no
small producer exists. The next work is a complete bounded recognizer
that derives roles and checks the full graph, followed by source-directed
arithmetic, a legal consumer and meaningful native refusal, lifetime and
ON/OFF checks. No PR or dispatch follows from this result.

The complete author component follows byte for byte, included once.
All 59 payload members, original ready/manifest controls, failed attempts,
A/B and fresh C/D reviews, input identities and the earlier 941-file custody
inventory are copied, compressed or individually referenced in
\path{data/ot02-dyadic-native-deferral/copy-omission-manifest.json}.
Executable, object, runtime and corpus omissions have explicit identities;
these identities do not attest a reproduced transitive build environment.
ROOT alone may apply and build the actual report, read it back, obtain two
fresh whole-actual-report reviews and publish it. Any future source/cost
release remains a separate decision. No code, DATA, experiment, merge,
default or baseline release is made here.

\begingroup
\sloppy
\input{chapters/evidence/ot02-dyadic-native-deferral}
\endgroup
'''.encode()
put('wrapper-append.tex', append)
put('apply/'+CHAPTER, pre+append)
put('apply/'+LEAF, (P/'implementation.tex').read_bytes())

tree = {}
for line in git(R, 'ls-tree', '-rz', PUB).split(b'\0'):
    if line:
        meta, path = line.split(b'\t',1); tree[path.decode()] = meta.split()[2].decode()
cache = {}
def published_bytes(path):
    if path not in cache: cache[path] = git(R, 'show', PUB+':'+path)
    return cache[path]

# Existing transport maps are indexes, not trust anchors: verify every selected
# object against exact 3db bytes and the original decoded identity.
published_index = {}
for path in ['report/data/scip-ot02-native-deferral/copy-omission-manifest.json',
             'report/data/ot02-dyadic-dual-price/copy-omission-manifest.json']:
    m = json.loads(published_bytes(path))
    for e in m['files']:
        dest = e.get('destination', e.get('reference_path'))
        encoding = e.get('encoding', e.get('reference_encoding','identity'))
        if dest in tree:
            published_index.setdefault((e['source'],e['source_sha256']), []).append((dest,encoding))

rows = []; external = []; all_sources = {}; aliases = {}
def add(source, roles, category, force_copy=False):
    source = Path(source); data=source.read_bytes(); h=sha(data); key=(str(source),h)
    if key in aliases:
        aliases[key]['roles'] = sorted(set(aliases[key]['roles']) | set(roles)); return aliases[key]
    e={'source':str(source),'source_sha256':h,'source_bytes':len(data),
       'roles':sorted(set(roles)), 'category':category}
    all_sources[str(source)] = h
    is_native = data.startswith(b'\x7fELF') or source.suffix in {'.o','.a','.so'} or '__pycache__' in source.parts or source.suffix=='.pyc'
    candidates = published_index.get(key,[])
    if is_native:
        e.update(action='external-identity-omission', encoding='identity',
                 reason='Generated executable/object or bytecode: preserve individual identity, not executable/object/runtime trees. Not a transitive build attestation.')
        external.append(e)
    elif candidates and not force_copy:
        dest,encoding=candidates[0]; raw=published_bytes(dest)
        decoded=gzip.decompress(raw) if encoding.startswith('gzip') else raw
        assert decoded==data, str(source)
        e.update(action='immutable-published-Git-reference', repository=str(R),commit=PUB,
                 path=dest,blob=tree[dest],encoding=encoding,payload_sha256=sha(raw),payload_bytes=len(raw))
    else:
        if source.is_relative_to(P): rel='packet/'+str(source.relative_to(P))
        elif source.is_relative_to(B): rel='antecedent/'+str(source.relative_to(B))
        else: rel='inputs/'+h+'-'+source.name
        # Keep all authored code, reviews, controls and native log directly readable.
        compress=len(data)>50000 and source.suffix in {'.json','.jsonl','.tape','.shadow','.log','.txt','.nl','.osil','.cip'}
        raw=gzip.compress(data,mtime=0) if compress else data
        dest=DATA+'/'+rel+('.gz' if compress else '')
        put('apply/'+dest,raw)
        e.update(action='gzip' if compress else 'copy',destination=dest,
                 encoding='gzip-mtime-0' if compress else 'identity',payload_sha256=sha(raw),payload_bytes=len(raw))
    rows.append(e);aliases[key]=e;return e

# Exact whole native packet, including self-excluded original controls/reviews.
native_files=sorted(p for p in P.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
assert len(native_files)==59+2+len(ready['review_files'])
for source in native_files:
    rel=str(source.relative_to(P)); roles=['native-pilot-complete-packet']
    if rel in payload['files']: roles.append('original-59-payload-member')
    if rel in {'ready.json','payload-manifest.json'}: roles.append('original-control-self-excluded-from-payload')
    if rel.startswith('reviews/'): roles.append('original-review-self-excluded-from-payload')
    if rel.startswith('attempts/'): roles.append('preserved-failure-or-preimage')
    add(source,roles,'native-pilot',force_copy=True)

old=readj(P/'upstream-before.json')['old_packets'];assert len(old)==941
for rel,h in old.items():
    source=B/rel; assert sha(source.read_bytes())==h,rel
    add(source,['old-941-custody-member','antecedent-evidence'],'antecedent')

# Saved extraction/proof inputs are explicit, even when already covered above.
for rel in ['raw/original.json','canonical.json','role-proposal.json','input-manifest.json',
            'source-check.json','source.shadow','source.tape','directed.tape',
            'directed-exact-shadow.json','seven-exact-price-check.json',
            'runtime-library-hashes.json','provenance.json']:
    add(B/'diagnostics/ot02-dyadic-dual-price'/rel,['saved-source-proof-or-arithmetic-input'],'antecedent')
add(B/'next-launch-after-followup/root-release.json',['separate-ROOT-release'],'release',True)
for e in readj(P/'authentication.json')['published_git_objects_verified']:
    raw=published_bytes(e['path']);assert sha(raw)==e['sha256']
    rows.append({'source':str(R/e['path']),'source_sha256':sha(raw),'source_bytes':len(raw),
                 'roles':['published-release-checkpoint'],'category':'release',
                 'action':'immutable-published-Git-reference','repository':str(R),'commit':PUB,
                 'path':e['path'],'blob':tree[e['path']],'encoding':'identity',
                 'payload_sha256':sha(raw),'payload_bytes':len(raw)})

# All fixed AB5 source identities are immutable references, not copied trees.
ab=readj(P/'source-manifest.json');assert ab['baseline']==AB5 and len(ab['files'])==1411
scip_repo=Path('/home/sgusev/repo/scip-dev')
ab_tree={}
for line in git(scip_repo,'ls-tree','-rz',AB5).split(b'\0'):
    if line:
        meta,path=line.split(b'\t',1);ab_tree[path.decode()]=meta.split()[2].decode()
for rel,e in ab['files'].items():
    data=(IMM/rel).read_bytes();assert sha(data)==e['sha256'] and ab_tree[rel]==e['git_blob']
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==e['git_blob']
    rows.append({'source':str(IMM/rel),'source_sha256':e['sha256'],'source_bytes':len(data),
                 'roles':['authenticated-AB5-source'],'category':'source-identity',
                 'action':'immutable-source-Git-reference','repository':str(scip_repo),'commit':AB5,
                 'path':rel,'blob':e['git_blob'],'encoding':'identity','payload_sha256':e['sha256'],'payload_bytes':len(data)})

build=readj(P/'build-provenance.json')
assert len(build['build_inputs'])==439
deps={**build['build_inputs'],**build['libraries'],build['executable']['path']:build['executable']['sha256']}
for source,h in sorted(deps.items()):
    path=Path(source);data=path.read_bytes();assert sha(data)==h,source
    e={'source':source,'source_sha256':h,'source_bytes':len(data),
       'roles':['authenticated-build-input-or-direct-library'], 'category':'external-build-identity',
       'action':'external-identity-omission','encoding':'identity',
       'reason':'Existing build/runtime identity only; no executable/object/runtime tree copy or independent transitive build reproduction.'}
    rows.append(e);external.append(e)

# Preserve each recorded runtime-library identity without copying its runtime.
runtime=readj(B/'diagnostics/ot02-dyadic-dual-price/runtime-library-hashes.json')['libraries']
for source,h in runtime.items():
    path=Path(source);data=path.read_bytes();assert sha(data)==h
    e={'source':str(path),'source_sha256':h,'source_bytes':len(data),
       'roles':['antecedent-recorded-runtime-library'],'category':'external-runtime-identity',
       'action':'external-identity-omission','encoding':'identity',
       'reason':'Individually recorded runtime library identity, read and hashed only; no runtime tree copy or transitive build attestation.'}
    rows.append(e);external.append(e)
pinpath='data/minlplib.sha256';pin=published_bytes(pinpath)
rows.append({'source':str(R/pinpath),'source_sha256':sha(pin),'source_bytes':len(pin),
    'roles':['official-corpus-pin'],'category':'corpus-identity','action':'immutable-published-Git-reference',
    'repository':str(R),'commit':PUB,'path':pinpath,'blob':tree[pinpath],'encoding':'identity',
    'payload_sha256':sha(pin),'payload_bytes':len(pin)})
corpus={'archive':'minlplib_nl.zip','sha256':'c3716f63097060b0c393a88ec09ff64f551bdf696d27abc7c8e39a393ab3b4fa',
    'recorded_official_NL_count':1609,'action':'external-corpus-pin-identity-omission',
    'pin_repository':str(R),'pin_commit':PUB,'pin_path':pinpath,'pin_blob':tree[pinpath],'pin_file_sha256':sha(pin),
    'full_corpus_copied':False,'scope':'Original official archive identity preserved through its immutable published pin and original selected-source manifest; no new corpus scan, archive extraction, acquisition or full-archive reauthentication.'}

putj('apply/'+DATA+'/copy-omission-manifest.json', {
    'schema':1,'scope':'Complete 59-file pilot, original controls and all reviews; 941 predecessor identities; exact source/build and publication identities. No relocation/runtime closure or transitive build attestation.',
    'published_checkpoint':PUB,'source_packet':str(P),'original_payload_manifest_sha256':ready['payload_manifest_sha256'],
    'original_ready_sha256':sha((P/'ready.json').read_bytes()),'files':rows,
    'actions':dict(Counter(e['action'] for e in rows)),
    'original_payload_self_exclusions':['payload-manifest.json','ready.json','reviews/**','**/__pycache__/**'],
    'original_closeout_scope':{'payload_files':59,'original_controls':2,'review_files':len(ready['review_files']),'old_packet_files':941,'AB5_source_blobs':1411,'AB5_build_inputs':439},
    'full_corpus_omission':corpus,'recorded_runtime_libraries_individually_bound':31,
    'omissions_have_individual_identity':True,'no_whole_runtime_corpus_executable_object_tree_copy':True,
    'native_scientific_checker_test_build_benchmark_reruns':0})
putj('apply/'+DATA+'/external-identity-omission-inventory.json', {'schema':1,'files':external,
    'full_corpus_omission':corpus,
    'scope':'Every omitted generated executable/object/bytecode and direct external build dependency is identified separately. Original manifests preserve other recorded environment identities; no complete runtime closure is claimed.'})
putj('apply/'+DATA+'/original-input-identities.json',{
    'schema':1,'source_packet':str(P),'native_packet_files':{str(p.relative_to(P)):sha(p.read_bytes()) for p in native_files},
    'original_payload_files':payload['files'],'original_ready_sha256':sha((P/'ready.json').read_bytes()),
    'original_payload_manifest_sha256':sha((P/'payload-manifest.json').read_bytes()),'old_941_packet_files':old,
    'review_receipts':ready['review_receipts'],'review_files':ready['review_files'],
    'source_manifest_sha256':sha((P/'source-manifest.json').read_bytes()),
    'build_provenance_sha256':sha((P/'build-provenance.json').read_bytes())})
putj('support/source-custody-before.json',{'files':all_sources,'scope':'Actual saved packet bytes read and hashed, never executed; references have separately verified decoded bytes.'})

new_paths=sorted(str(p.relative_to(O/'apply')) for p in (O/'apply').rglob('*') if p.is_file() and str(p.relative_to(O/'apply'))!=CHAPTER)
for f in new_paths:assert not (R/f).exists(),f
putj('preimages.json',{'schema':1,'owning_chapter':{'path':CHAPTER,'sha256':sha(pre),'bytes':len(pre),'published_checkpoint':PUB},
    'append':{'path':'wrapper-append.tex','sha256':sha(append),'bytes':len(append)},
    'proposed_new_paths_absent_at_capture':new_paths,
    'scope':'Only owning chapter exact preimage and individual new-path absence; no whole-worktree status equality requirement. Concurrent JC04/clock edits are expected.'})
putj('apply/'+DATA+'/source-file-mapping.json',{'schema':1,
    'chapter':{'destination':CHAPTER,'mode':'exact-EOF-append','preimage_sha256':sha(pre),'append_sha256':sha(append),'old_prefix_exact':True},
    'author_leaf':{'source':str(P/'implementation.tex'),'destination':LEAF,'sha256':sha((P/'implementation.tex').read_bytes()),'byte_identical':True,'include_occurrences_in_owning_chapter':1},
    'evidence_inventory':DATA+'/copy-omission-manifest.json',
    'forbidden_edits':['main includes','metadata','registries','counts','matrix','ledger','tranche','HISTORY pins','whole-paper/archive/old gates'],
    'ready_for_root_inspection':True,'actual_integration_reviewed':False,
    'no_code_DATA_experiment_merge_default_release':True})

# A real owning-chapter build in the exact main layout, with its actual old
# dependencies. There are no fabricated labels or external placeholders.
main=(R/'report/main.tex').read_text();preamble=main.split('\\begin{document}',1)[0]
assert '\\documentclass[11pt,a4paper]{report}' in preamble and '\\usepackage[margin=2.5cm]{geometry}' in preamble
put('standalone/main.tex',(preamble+'\\begin{document}\n\\input{chapters/scip-ot02-native-deferral}\n\\end{document}\n').encode())
put('standalone/chapters/scip-ot02-native-deferral.tex',pre+append)
for f in ['scip-ot02-native-deferral','ot02-validated-dual-price','ot02-dyadic-dual-price']:
    path='report/chapters/evidence/'+f+'.tex';put('standalone/chapters/evidence/'+f+'.tex',published_bytes(path))
put('standalone/chapters/evidence/ot02-dyadic-native-deferral.tex',(P/'implementation.tex').read_bytes())
putj('support/layout-contract.json',{'schema':1,'main_source_checkpoint':PUB,'main_source_sha256':sha(main.encode()),'main_source_capture':'Actual ROOT-owned main.tex; layout capture only, not an application precondition.',
    'preamble_bytes_identical':True,'documentclass':'report','body_size':'11pt','paper':'A4','margin':'2.5cm',
    'dependencies':['fontenc[T1]','lmodern','geometry[margin=2.5cm]','booktabs','array','amsmath','amssymb','seqsplit','longtable','fvextra','xurl[obeyspaces,spaces]','hyperref[hidelinks]'],
    'actual_owning_chapter_and_old_dependencies_used':True,'external_placeholder_labels':False,'new_author_leaf_included_once':True,
    'scope':'Standalone proposal body/layout compatibility only; ROOT must build/read back and review the actual report.'})
print(json.dumps({'status':'PREPARED','native_packet_files':len(native_files),'payload':59,'reviews':len(ready['review_files']),
    'antecedents':941,'inventory_entries':len(rows),'actions':dict(Counter(e['action'] for e in rows)),
    'protected_files':476,'owning_chapter_preimage_sha256':sha(pre)},indent=2))
