import pathlib,json,hashlib,subprocess
B=pathlib.Path(__file__).resolve().parent
D=pathlib.Path('/home/sgusev/repo/discopt-dev')
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def tree(p):return {str(f.relative_to(p)):ref(f) for f in sorted(p.rglob('*')) if f.is_file()}
for name,log in [('reference','reference-build.jsonl'),('observer','observer-build-2.jsonl')]:
 rows=[json.loads(x) for x in (B/log).read_text().splitlines()]
 artifacts=[x for x in rows if x['reason']=='compiler-artifact']
 assert any(x['reason']=='build-finished' and x['success'] for x in rows)
 (B/(name+'-build-receipt.json')).write_text(json.dumps({'scope':'fresh local locked offline source build, no historical/server attestation','baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','command':['cargo','build','--offline','--locked','--release','-p','discopt-python','--message-format=json'],'env':{'CARGO_TARGET_DIR':str(B/('build-'+name)),'CARGO_NET_OFFLINE':'true','CARGO_BUILD_JOBS':'4','PYO3_PYTHON':'/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python'},'source':ref(B/'baseline-source.tar') if name=='reference' else tree(B/'source'),'lock':ref(B/'Cargo.lock'),'log':ref(B/log),'artifacts':artifacts,'objects':tree(B/('build-'+name)),'dependency_sources':'custody-before.json exact registry/cache file hashes and cargo-metadata.json locations/checksums; reused external source, freshly compiled in reference; observer reuses these qualified dependency objects','host':ref(B/'host.json')},indent=2)+'\n')
