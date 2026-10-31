"""Prepare exact publication transport; never run the retained investigation."""
from pathlib import Path
import collections,gzip,hashlib,json,subprocess

HERE=Path(__file__).resolve().parent
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030')
SOURCE=BASE/'native-pilots/scip-ot02'
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
PARENT='a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
SCIP=Path('/home/sgusev/repo/scip-dev')
SCIP_BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
PROPOSED=HERE/'proposed'
DATA='report/data/scip-ot02-native-deferral'
def digest(data):return hashlib.sha256(data).hexdigest()
def sha(p):return digest(p.read_bytes())
def dump(path,data):path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(data,indent=2)+'\n')
def put(rel,data):
    path=PROPOSED/rel;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
    return path
def git_bytes(repo,commit,path):return subprocess.check_output(['git','show',commit+':'+path],cwd=repo)

def main():
    ready=json.loads((SOURCE/'ready.json').read_text())
    manifest=json.loads((SOURCE/'final-manifest.json').read_text())
    assert ready['status']=='DEFERRED_NO_PR' and not ready['qualified_for_experiment']
    assert ready['final_manifest_sha256']==sha(SOURCE/'final-manifest.json')
    assert len(manifest['files'])==50
    for rel,h in manifest['files'].items():assert sha(SOURCE/rel)==h,rel
    reviews=[]
    for entry in ready['reviews']:
        assert entry['verdict']=='PASS'
        for name,key in [('receipt','receipt_sha256'),('review','review_sha256'),('validation_log','validation_log_sha256')]:
            assert sha(SOURCE/entry[name])==entry[key],entry[name]
        receipt=json.loads((SOURCE/entry['receipt']).read_text())
        assert receipt['verdict']=='PASS' and receipt['manifest_sha256']==sha(SOURCE/'final-manifest.json')
        reviews.append({'identity':entry['reviewer'],'verdict':'PASS','scope':entry['scope'],'receipt':entry['receipt'],'sha256':entry['receipt_sha256']})
    assert len(reviews)==2
    protected=json.loads((BASE/'preserved-worktree.json').read_text())['files']
    assert len(protected)==476 and all(sha(REPORT/p)==h for p,h in protected.items())

    # The entire inherited pair is already inventoried at immutable report PARENT.
    previous={}
    for relative in ['report/data/path-seven-evidence/copy-omission-manifest.json','report/data/late-theory-addenda/copy-omission-manifest.json']:
        data=json.loads(git_bytes(REPORT,PARENT,relative))
        for e in data['files']:
            if e.get('source'):previous[e['source']]=e
    entries=[]
    originals=[p for p in sorted(SOURCE.rglob('*')) if p.is_file() and '__pycache__' not in p.parts]
    omit={'facility_probe':'Compiled output-local facility probe; exact source, recorded compile/link inputs and commands retained. No standalone binary/runtime replay package is promised.',
          'facility_probe.o':'Compiled probe object; source, exact original hash and build identities retained.',
          'standalone.pdf':'Redundant original compiled preview; exact leaf, source preamble, build logs/readback and all three original page images retained; the current report preview is built separately.',
          'attempts/pre-control-result-standalone.pdf':'Superseded compiled preview; exact earlier Markdown/TeX/readback/logs retained.',
          'standalone.aux':'Reproducible TeX auxiliary; original identity retained.',
          'standalone.out':'Reproducible TeX bookmark auxiliary; original identity retained.'}
    for p in originals:
        rel=str(p.relative_to(SOURCE));data=p.read_bytes();entry={'group':'native-deferral','source':str(p),'source_relative':rel,'source_sha256':digest(data),'source_bytes':len(data)}
        if rel in omit:entry.update(action='omit',reason=omit[rel])
        else:
            compressed=p.suffix=='.json' and len(data)>50000
            dest=f'{DATA}/packet/{rel}'+('.gz' if compressed else '')
            payload=gzip.compress(data,mtime=0) if compressed else data
            put(dest,payload);entry.update(action='gzip' if compressed else 'copy',destination=dest,payload_sha256=digest(payload),payload_bytes=len(payload),encoding='gzip' if compressed else 'identity')
        entries.append(entry)
    upstream=json.loads((SOURCE/'upstream-before.json').read_text())
    assert len(upstream)==719
    for source,h in upstream.items():
        original=Path(source).read_bytes();assert digest(original)==h,source
        e=previous[source];assert e['source_sha256']==h,source
        entry={'group':'inherited-theory-and-diagnostic','source':source,'source_sha256':h,'source_bytes':len(original)}
        if e['action']=='omit':entry.update(action='omit',reason=e['reason']+' This earlier disclosed omission is retained unchanged.')
        else:
            dest=e['destination'];payload=git_bytes(REPORT,PARENT,dest)
            decoded=gzip.decompress(payload) if e.get('encoding')=='gzip' or e['action']=='gzip' or dest.endswith('.gz') else payload
            assert decoded==original,(source,dest)
            entry.update(action='reference',reference_repository=str(REPORT),reference_commit=PARENT,reference_path=dest,reference_encoding='gzip' if decoded!=payload else 'identity',reference_payload_sha256=digest(payload),reference_payload_bytes=len(payload))
        entries.append(entry)

    # Verify the recorded source tree and explicit build-input identities without
    # depending on the live checkout now owned by a different feature author.
    source_manifest=json.loads((SOURCE/'solver-source-manifest.json').read_text())
    tree={}
    for line in subprocess.check_output(['git','ls-tree','-r',SCIP_BASE],cwd=SCIP).splitlines():
        meta,path=line.split(b'\t',1);tree[path.decode()]=meta.decode().split()[2]
    blobids=[]
    for path,info in source_manifest.items():
        assert tree[path]==info['git_blob'],path;blobids.append(info['git_blob'])
    proc=subprocess.run(['git','cat-file','--batch'],cwd=SCIP,input=('\n'.join(blobids)+'\n').encode(),stdout=subprocess.PIPE,check=True)
    offset=0
    for (path,info),oid in zip(source_manifest.items(),blobids):
        end=proc.stdout.index(b'\n',offset);header=proc.stdout[offset:end].decode().split();assert header[:2]==[oid,'blob'];length=int(header[2]);offset=end+1
        payload=proc.stdout[offset:offset+length];offset+=length+1
        assert digest(payload)==info['sha256'],path
    probe=json.loads((SOURCE/'probe-inputs.json').read_text())
    external=probe['explicit_runtime_link_compile_inputs']
    assert len(external)==441
    for path,h in external.items():assert sha(Path(path))==h,path
    auth=json.loads((SOURCE/'authentication.json').read_text());assert sha(Path(auth['binary']['path']))==auth['binary']['sha256']
    # Recorded policy, facility and baseline-only controls are checked as saved data.
    facility=json.loads((SOURCE/'facility.json').read_text());assert facility['status']=='REUSE_CANDIDATE_REJECTED'
    assert facility['observation']['SCIP_WITH_BOOST']==0 and facility['observation']['rational_get_real']=='0x0p+0'
    controls=json.loads((SOURCE/'baseline-controls.json').read_text());assert len(controls['runs'])==3 and not controls['candidate_OFF_qualified'] and not controls['speed_evidence']
    assert controls['status']=='PARTIAL_BASELINE_ONLY'
    assert controls['incomplete'][0]['input']=='nuclear14a' and not controls['incomplete'][0]['partial_stdout_preserved']
    assert all((row['observable'],row['lp_calls_iterations'])==(controls['runs'][0]['observable'],controls['runs'][0]['lp_calls_iterations']) for row in controls['runs'])
    for i in range(1,4):assert (SOURCE/f'baseline-nuclearva-{i}.log').is_file()

    leaf='report/chapters/evidence/scip-ot02-native-deferral.tex';put(leaf,(SOURCE/'implementation.tex').read_bytes())
    wrapper=r'''\chapter{SCIP nuclear root-cap pilot: reviewed source and build deferral}
\label{chap:scip-ot02-native-deferral}

This unmeasured chapter records the bounded SCIP OT02 investigation sealed
on 30 October 2026. The complete author component below is preserved byte
for byte. Its clean AB5 checkout describes that investigation's closeout;
ROOT later assigned the SCIP lane to the separate JC04 fixed-cubic pilot.
That later assignment is not an OT02 implementation or success.

Direct reuse of the ordinary build's exact-rational facility was unavailable.
No replacement source reader or native consumer qualified. Three matching
\texttt{nuclearva} baseline observations remain baseline-only controls;
\texttt{nuclear14a}'s external timeout and lost partial stdout are retained.
Both whole-packet reviews accept this bounded deferral, not a production
feature, candidate OFF/activation, DATA acceptance or solve-speed result.
The evidence does not prove that every small safe port is unavailable.

No measured topic, implementation, recommendation, source-history successor
or ledger event is added. The original theory, native diagnostic, failure and
final-review identities are copied or immutably referenced in
\path{data/scip-ot02-native-deferral/copy-omission-manifest.json}.
Actual report integration and any future native release are separate gates.

\begingroup
\sloppy
\input{chapters/evidence/scip-ot02-native-deferral}
\endgroup
'''
    put('report/chapters/scip-ot02-native-deferral.tex',wrapper.encode())
    inventory={'schema':1,'scope':'Exact native deferral packet plus every inherited theory/diagnostic input. References bind immutable report Git objects, decoding gzip where stated. Recorded external build/source identities remain in their original manifests and are independently verified here. No relocation/runtime closure is promised.','report_parent':PARENT,'source_packet':str(SOURCE),'files':entries,'actions':dict(collections.Counter(e['action'] for e in entries)),'external_identity_verification':{'frozen_SCIP_commit':SCIP_BASE,'frozen_Git_source_files_verified':len(source_manifest),'direct_compile_link_runtime_inputs_verified':len(external),'baseline_binary_verified':auth['binary'],'source_manifest_reference':f'{DATA}/packet/solver-source-manifest.json.gz','build_input_reference':f'{DATA}/packet/probe-inputs.json.gz','claim':'Recorded directly named source/build identities only; no new build or complete transitive toolchain/runtime attestation.'},'native_runs_or_frozen_program_reruns':0}
    dump(PROPOSED/f'{DATA}/copy-omission-manifest.json',inventory)
    verification={'status':'PASS','source_manifest_sha256':sha(SOURCE/'final-manifest.json'),'frozen_target_files':50,'native_packet_files':len(originals),'upstream_files':719,'source_and_upstream_inventory_entries':len(entries),'actions':inventory['actions'],'frozen_Git_source_files_verified':len(source_manifest),'external_compile_link_runtime_inputs_verified':len(external),'author_leaf_byte_identical':True,'final_reviews':reviews,'protected_files_unchanged':476,'native_or_build_or_frozen_checker_runs':0,'shared_or_original_writes':0}
    dump(HERE/'verification.json',verification)
    (HERE/'main-insertion.tex').write_text('\\include{chapters/scip-ot02-native-deferral}\n')
    (HERE/'status-snippet.tex').write_text(r'''SCIP OT02's bounded implementation investigation ended with a reviewed
source/build deferral. Direct exact-rational facility reuse was unavailable
on the ordinary frozen build, and no replacement source recognizer or native
consumer qualified. The three matching baseline controls and the incomplete
\texttt{nuclear14a} timeout are retained in its owning chapter. This is not
a speed result or a proof that no small safe port exists. The separate JC04
fixed-cubic pilot does not change OT02's status.
''')
    preamble=git_bytes(REPORT,PARENT,'report/main.tex').decode().split('\\begin{document}',1)[0]
    (HERE/'standalone.tex').write_text(preamble+'\\begin{document}\n\\input{proposed/report/chapters/scip-ot02-native-deferral}\n\\end{document}\n')
    application=[]
    for p in sorted(PROPOSED.rglob('*')):
        if p.is_file():
            rel=str(p.relative_to(PROPOSED));assert rel not in protected
            application.append({'source':str(p.relative_to(HERE)),'destination':rel,'preimage_sha256':None,'bytes':p.stat().st_size,'sha256':sha(p)})
    dump(HERE/'application-manifest.json',{'schema':1,'required_report_parent':PARENT,'scope':'New files only; ROOT splices main-insertion.tex into its current additive include graph. Do not replace main.tex or existing source/measurement authority.','files':application})
    assert all(sha(REPORT/p)==h for p,h in protected.items())
    print(json.dumps({'status':'ASSEMBLED','application_files':len(application),'inventory_entries':len(entries),'actions':inventory['actions'],'protected':476}))

if __name__=='__main__':main()
