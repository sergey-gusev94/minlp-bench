"""Publication transport only. Never import or execute frozen scientific code."""
from pathlib import Path
import collections
import gzip
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ACTUAL = Path('/home/sgusev/worktrees/minlp-campaign-report')
PIN = 'a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
DATA = 'report/data/im06-bt12-theory'
PROPOSED = HERE / 'proposed'
SPECS = [('im06', 'nonsteady-growth-chains', 'seals/payload-r2.json', 111),
         ('bt12', 'integer-cutoff-events', 'PAYLOAD-MANIFEST.json', 152)]

def sha(b):
    return hashlib.sha256(b).hexdigest()

def dump(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')

def put(rel, b):
    p = PROPOSED / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b if isinstance(b, bytes) else b.encode())

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])

def entries_verify(root, entries):
    for e in entries:
        b = (root/e['path']).read_bytes()
        assert sha(b) == e['sha256'] and len(b) == e['bytes'], e['path']
    return len(entries)

def check_inputs():
    protected = json.loads((BASE/'preserved-worktree.json').read_text())
    assert len(protected['files']) == 476
    for rel, h in protected['files'].items():
        assert sha((ACTUAL/rel).read_bytes()) == h, rel
    main = git(ACTUAL, 'show', PIN+':report/main.tex')
    assert (ACTUAL/'report/main.tex').read_bytes() == main
    gatepath = 'report/data/jc07-bt04-theory/root-integration.json'
    gate = git(ACTUAL, 'show', PIN+':'+gatepath)
    assert sha(gate) == '150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f'
    descriptor = 'report/data/measured-topic-extension/tranche.json'
    desc = git(ACTUAL, 'show', PIN+':'+descriptor)
    assert sha(desc) == '5a432553fa2d10b4de137ae51c60d0a2b77d698efa13177bca9f74186da39a47'
    assert (ACTUAL/descriptor).read_bytes() == desc
    return main, protected, descriptor

def assemble():
    assert not PROPOSED.exists(), 'Do not overwrite an assembled proposal'
    main, protected, descriptor = check_inputs()
    objects = collections.defaultdict(list)
    for row in git(ACTUAL, 'ls-tree', '-r', '-z', PIN).split(b'\0'):
        if not row:
            continue
        meta, path = row.split(b'\t', 1)
        mode, kind, oid = meta.decode().split()
        if kind == 'blob':
            objects[oid].append(path.decode())
    for paths in objects.values():
        paths.sort(key=lambda x: (not x.startswith('report/data/'), len(x), x))
    allfiles, bindings, verification, sourcegit = [], [], [], []
    for topic, slug, sealpath, expected in SPECS:
        root = BASE/'theory'/slug
        sealbytes = (root/sealpath).read_bytes()
        seal = json.loads(sealbytes)
        assert entries_verify(root, seal['files']) == expected
        sealhash = sha(sealbytes)
        reviewbindings = []
        if topic == 'im06':
            closurepath = 'closure.json'
            closure = json.loads((root/closurepath).read_text())
            assert sealhash == closure['payload_manifest_sha256']
            reviewmanifest = (root/'seals/final-review-manifest.json').read_bytes()
            assert sha(reviewmanifest) == closure['review_manifest_sha256']
            reviewcount = entries_verify(root, json.loads(reviewmanifest)['files'])
            for review in closure['reviews']:
                receiptpath = review['directory']+'/receipt.json'
                reportpath = review['directory']+'/review.md'
                receiptbytes = (root/receiptpath).read_bytes()
                assert sha(receiptbytes) == review['receipt_sha256']
                receipt = json.loads(receiptbytes)
                assert receipt['manifest_sha256'] == sealhash
                reporthash = (receipt['review_sha256'] if 'review_sha256' in receipt else
                    next(e['sha256'] for e in receipt['artifacts'] if e['path'] == reportpath))
                assert sha((root/reportpath).read_bytes()) == reporthash
                reviewbindings.append({'identity': review['identity'], 'verdict': review['decision'],
                    'receipt': {'path':receiptpath, 'sha256':sha(receiptbytes)},
                    'review': {'path':reportpath, 'sha256':reporthash}})
            inputs = json.loads((root/'inputs-manifest.json').read_text())
            entries_verify(root, inputs)
            for e in inputs:
                if e.get('git_commit'):
                    repo, commit, path = e['origin'].split(':',2)
                    b = git(repo, 'show', commit+':'+path)
                    assert b == (root/e['path']).read_bytes()
                    oid = git(repo, 'rev-parse', commit+':'+path).decode().strip()
                    assert oid == e['git_blob']
                    sourcegit.append({'topic':topic,'packet_path':e['path'],'repository':repo,
                        'commit':commit,'path':path,'git_blob':oid,'sha256':sha(b)})
        else:
            closurepath = 'FINAL-RECEIPT.json'
            closure = json.loads((root/closurepath).read_text())
            assert sealhash == closure['payload_manifest_sha256']
            assert (root/'PAYLOAD.sha256').read_text().split()[0] == sealhash
            for path, h in closure['review_envelope_artifacts'].items():
                assert sha((root/path).read_bytes()) == h, path
            reviewcount = len(closure['review_envelope_artifacts'])
            for r in closure['reviewers']:
                receiptbytes = (root/r['receipt']).read_bytes()
                assert sha(receiptbytes) == r['receipt_sha256']
                receipt = json.loads(receiptbytes)
                assert receipt['manifest_sha256'] == sealhash
                reportpath = r['receipt'].replace('receipt.json','review.md')
                assert sha((root/reportpath).read_bytes()) == r['review_sha256']
                reviewbindings.append({'identity':r['identity'],'model':r['model'],'settings':r['settings'],
                    'verdict':r['verdict'],'receipt':{'path':r['receipt'],'sha256':r['receipt_sha256']},
                    'review':{'path':reportpath,'sha256':r['review_sha256']}})
            for e in json.loads((root/'inputs/solver-manifest.json').read_text()):
                repo = '/home/sgusev/repo/'+e['solver']+'-dev'
                b = git(repo, 'show', e['commit']+':'+e['path'])
                assert b == (root/'inputs'/e['solver']/e['path']).read_bytes()
                assert sha(b) == e['sha256'] and len(b) == e['bytes']
                sourcegit.append({'topic':topic,'packet_path':'inputs/'+e['solver']+'/'+e['path'],
                    'repository':repo,'commit':e['commit'],'path':e['path'],
                    'git_blob':git(repo,'rev-parse',e['commit']+':'+e['path']).decode().strip(),'sha256':sha(b)})
        assert len(reviewbindings) == 2
        assert closure['ready_for_code'] is False and closure['ready_for_implementation'] is False
        binding = {'topic':topic.upper(),'original_directory':str(root),'payload_manifest':sealpath,
            'payload_manifest_sha256':sealhash,'payload_files':expected,
            'closure':{'path':closurepath,'sha256':sha((root/closurepath).read_bytes())},
            'final_reviews':reviewbindings,'source_cost_gates':{'discopt':False,'scip':False},
            'ready_for_code':False,'ready_for_implementation':False,'native_qualified':False,
            'DATA_accepted':False,'speed_judgment':'unknown'}
        bindings.append(binding)
        verification.append({'topic':topic.upper(),'payload_files_verified':expected,
            'review_envelope_files_verified':reviewcount,'manifest_sha256':sealhash,'status':'PASS'})
        for p in sorted(root.rglob('*')):
            if not p.is_file():
                continue
            assert not p.is_symlink(), p
            rel = p.relative_to(root).as_posix()
            b = p.read_bytes()
            e = {'packet':topic,'source':str(p),'source_relative':rel,'source_bytes':len(b),'source_sha256':sha(b)}
            oid = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
            if p.suffix == '.out':
                assert b'\\BOOKMARK' in b, 'Classify each .out by its content'
                e['out_classification'] = 'LaTeX hyperref bookmark auxiliary; not scientific program stdout; retained'
            if '__pycache__' in p.parts:
                e.update(action='omit',reason='Interpreter bytecode cache; no scientific evidence')
            elif oid in objects:
                path = objects[oid][0]
                assert git(ACTUAL,'show',PIN+':'+path) == b
                e.update(action='reference',reference_kind='immutable-published-Git',reference_repository=str(ACTUAL),
                    reference_commit=PIN,reference_path=path,reference_git_blob=oid,
                    reason='Exact published bytes, verified with git show; no mutable path authority')
            else:
                dest = DATA+'/packets/'+topic+'/'+rel
                try:
                    b.decode('utf-8')
                    textual = True
                except UnicodeDecodeError:
                    textual = False
                if textual and len(b) >= 60000:
                    payload = gzip.compress(b, compresslevel=9, mtime=0)
                    assert gzip.decompress(payload) == b
                    dest += '.gz'
                    e.update(action='gzip',encoding='gzip',reason='Reversible deterministic compression of complete text')
                else:
                    payload = b
                    e.update(action='copy',encoding='identity',reason='Complete original bytes')
                e.update(destination=dest,payload_bytes=len(payload),payload_sha256=sha(payload))
                put(dest,payload)
            allfiles.append(e)
        put('report/chapters/evidence/'+slug+'.tex',(root/'report-theory.tex').read_bytes())
    scope = ('UNMEASURED theory publication proposal only. Full sealed leaves are byte-identical; original readiness and '
             'pre-integration sentences describe the dated packet checkpoint. ROOT actual integration, metadata, renewed '
             'pin, build/readback and TWO fresh whole-actual integration reviews remain pending. No official DATA or '
             'native/source approval vote is supplied by this transport.')
    counts = dict(collections.Counter(e['action'] for e in allfiles))
    dump(PROPOSED/DATA/'copy-omission-manifest.json',{'schema':1,'scope':scope,'packets':bindings,
        'actions':counts,'files':allfiles,'omissions':[e for e in allfiles if e['action']=='omit'],
        'out_files':[e for e in allfiles if 'out_classification' in e],
        'scientific_out_files':[], 'scientific_out_note':'No scientific.out files in either packet; each of the nine .out files is individually classified and retained.',
        'relocation_limit':'Original scripts retain original paths and external dependencies. This is evidence transport, not a relocatable replay environment. No frozen checker/capture/native reruns authorized.'})
    dump(PROPOSED/DATA/'packet-bindings.json',{'schema':1,'scope':scope,'packets':bindings,
        'actual_report_publication':False,'new_official_DATA':False,'new_accepted_measurement':False,
        'production_started':False,'ready_for_code':False,'ready_for_implementation':False,
        'counts_unchanged':{'main_topics':22,'main_implementations':43,'ON':13,'OFF':30,'theory_family_inventory':45},
        'source_history':'HN only; no R2 admission',
        'next_gates':{'IM06':'Separately authorized exact sealed Chakra input / immutable native baseline readback; no native run in this proposal and no qualified benefit.',
            'BT12':'Distinct realized cutoff decreases in one certified stable family with fixed continuous bounds, residual endpoint demand and charged acquisition/invalidation cost; SCIP unresolved.'}})
    dump(PROPOSED/DATA/'input-verification.json',{'payload_verification':verification,'source_git_bindings':sourcegit,
        'protected_inventory_sha256':sha((BASE/'preserved-worktree.json').read_bytes()),'protected_files_verified':476,
        'frozen_checkers_or_captures_executed':0,'native_runs':0,'new_review_votes':0})
    common = r'''This UNMEASURED publication adds no measured topic, implementation,
recommendation or ledger event. The 22 main topics, 43 measured implementations,
13 ON and 30 OFF recommendations and 45-family inventory remain unchanged.
Source history remains HN only, with no R2 admission. Both solvers' source/cost
and production gates remain closed; no accepted measurement or official DATA
is supplied here. Full evidence, failures, unknowns and the two independent final
review identities and receipts are bound in
\path{data/im06-bt12-theory/copy-omission-manifest.json}.
Original pre-integration statements in the unchanged leaf describe its sealed
checkpoint. ROOT must apply metadata and renew the descriptor pin, build and
read back the actual report, and obtain two fresh whole-actual integration
reviews. These gates are separate from any later native release.
'''
    im = r'''% The byte-identical IM06 leaf owns its chapter and label.
\begingroup
\sloppy
\input{chapters/evidence/nonsteady-growth-chains}
\section*{Publication binding and remaining gates}
IM06 selects Chakra two-pass necessary projections. Exact-input immutable
native baseline readback remains required. There is no qualified native benefit
or speed result. SCIP requires its own distinct source and cost evidence.
'''+common+'\\endgroup\n'
    bt = r'''\chapter{Shared integer cutoff closure events: bounded deferral}
\label{ch:bt12-cutoff-publication}
'''+common+r'''
The selected integer captures have one distinct finite cutoff each and changing
continuous or row data. Repeated stable-model cutoff demand and its cost are
unestablished; SCIP demand and cost remain unresolved. Conditional strict-boundary,
tie and cascade theory is retained below in full.
\begingroup
\sloppy
\input{chapters/evidence/integer-cutoff-events}
\endgroup
'''
    put('report/chapters/nonsteady-growth-chains.tex',im)
    put('report/chapters/integer-cutoff-events.tex',bt)
    snippet = '\\include{chapters/nonsteady-growth-chains}\n\\include{chapters/integer-cutoff-events}\n'
    (HERE/'main-insertion.tex').write_text(snippet)
    # Keep the compile driver outside proposed/: ROOT applies new publication files only.
    (HERE/'standalone.tex').write_bytes(main.split(b'\\begin{document}')[0]+b'\\begin{document}\n'+snippet.encode()+b'\\end{document}\n')
    dump(HERE/'application-inputs.json',{'required_report_commit':PIN,'main_tex_preimage_sha256':sha(main),
        'insert_before':'\\appendix','insertion':snippet,'main_modification_owner':'ROOT only; no prepatched main supplied',
        'descriptor_path':descriptor,'descriptor_preimage_sha256':'5a432553fa2d10b4de137ae51c60d0a2b77d698efa13177bca9f74186da39a47',
        'descriptor_edit_and_renewed_pin_owner':'ROOT only; optional snippets are not descriptor successor or approval',
        'published_parent_pdf':{'pages':957,'sha256':'7303f9a43f6efee8e130db421271c9aefe3efdb1786effccf43389091caa6e51'},
        'published_parent_gate':{'path':'report/data/jc07-bt04-theory/root-integration.json','sha256':'150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f'},
        'original_file_count':len(allfiles),'actions':counts,'protected_files_verified':476,'new_measurements':0})
    print(json.dumps({'status':'PASS','original_files':len(allfiles),'actions':counts,
        'proposed_files':len(list(PROPOSED.rglob('*'))),'immutable_solver_and_harness_bindings':len(sourcegit)}))

if __name__ == '__main__':
    assemble()
