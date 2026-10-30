from pathlib import Path
import hashlib,json,shutil,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-batch-next/discopt-im02-proposal';O=R/'report/data/growth-cutoff-r2-integration'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
paths=set(json.loads((B/'report-batch-next/publication-paths.json').read_text()));copies=[]
def copy(src,rel,expected=None):
    dst=R/rel;assert not dst.exists(),rel;assert expected is None or sha(src)==expected
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(rel);copies.append({'source':str(src),'destination':rel,'sha256':sha(src)})
ready=json.load(open(P/'ready.json'));assert sha(P/'packet-manifest.json')==ready['packet_manifest']['sha256']
mf=json.load(open(P/'packet-manifest.json'))['files'];entries=mf.items() if isinstance(mf,dict) else [(e['path'],e) for e in mf]
for path,e in entries:assert sha(P/path)==(e['sha256'] if isinstance(e,dict) else e),path
for name in ['application-manifest.json','publication-support-manifest.json']:
    for e in json.load(open(P/name))['files']:copy(P/e['source'],e['destination'],e['sha256'])
for name in ['application-manifest.json','publication-support-manifest.json','packet-manifest.json','ready.json']:
    rel='report/data/discopt-im02-local-pilot/proposal-support/'+name
    if not (R/rel).exists():copy(P/name,rel)
p=R/'report/chapters/onehot-transport-monge.tex';instructions=json.load(open(P/'append-instructions.json'));assert sha(p)==instructions['preimage_sha256'];preimage=sha(p)
s=p.read_text();suggest=json.load(open(P/'header-status-suggestion.json'));assert suggest['replace_exact_prose'] in s;s=s.replace(suggest['replace_exact_prose'],suggest['suggested_new_prose'])
old='After actual report gate, qualify the complete-objective integer floor13092 before considering any transport rewrite; run bounded original-source baseline-versus-floor observations independently in each solver. Existing RLT/presolve stay enabled. Escalate to the smaller Monge hypograph only if continuing-search work warrants a formulation change.'
new='The actual theory/report gate passed before the following Discopt pilot. Its complete-objective integer floor13092 is locally qualified; full measurement and DATA acceptance remain separate. SCIP retains its own source/consumer/cost gate. Existing RLT and presolve stay enabled, and no transport rewrite is qualified.'
assert old in s;s=s.replace(old,new)
append=(P/'append-context.tex').read_text();old='ROOT\'s independent pre-dispatch review must decide its\nbaseline-protocol implications; matching OFF outcomes do not waive that\ndecision.'
new='ROOT\'s independent pre-dispatch audit passed. The declared standard\nbenchmark does not enable deterministic mode, and the performance-only\ndefect does not justify moving the frozen baseline. Earlier book/path\nclaims receive the separate corrective qualification audit recorded below.'
assert old in append;append=append.replace(old,new)
append+='''
\\paragraph{ROOT dispatch checkpoint.}
ROOT independently verified the exact head, build, both final whole-source
reviews, eight genuinely nonbinding OFF observations, 103 prospective
raw-header candidates and current PR identity. No source change was
required before the bounded first comparison. Standard full1609/60-second,
24-auto workflow \\href{https://github.com/sergey-gusev94/minlp-bench/actions/runs/41036228871}{41036228871}
was dispatched on harness \\texttt{25583189} with empty BASE options and no
fresh BASE. Its initial status was in progress. Actual measured source
verification, all original artifacts, server activation interpretation,
DATA acceptance and speed judgment remain pending; a dispatch is not a
result. The ordinary benchmark route does not set deterministic mode.
Source-specific preflight and dispatch receipts are preserved with this
local-pilot evidence.
'''
s+='\n'+append;p.write_text(s);paths.add(str(p.relative_to(R)))
# ROOT operational receipts are outside the author's frozen target.
pilot=B/'native-pilots/discopt-im02'
for q in sorted((pilot/'root-independent-preflight').rglob('*')):
    if q.is_file():copy(q,'report/data/discopt-im02-local-pilot/root-independent-preflight/'+str(q.relative_to(pilot/'root-independent-preflight')))
for name in ['root-pre-dispatch.json','dispatch-41036228871.json']:copy(pilot/name,'report/data/discopt-im02-local-pilot/'+name)
# Source qualification does not create a measured feature/admission.
p=R/'report/data/measured-topic-extension/tranche.json';d=json.load(open(p));matches=[e for e in d['pending'] if e['topic_id']=='im02-onehot-transport-monge'];assert len(matches)==1;matches[0]['solvers']['discopt']='qualified-unmeasured';p.write_text(json.dumps(d,indent=2)+'\n');pin=sha(p)
p=R/'report/tools/measured_extension.py';s=p.read_text();s,n=re.subn(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$",f"TRANCHE_SHA256 = '{pin}'",s);assert n==1;p.write_text(s)
p=R/'report/README.md';s=p.read_text();s=s.replace('theory chapters add pending entries only and retain source/cost gates in both\nsolvers.','theory chapters add pending entries only. Discopt IM02 now has a locally\nqualified default-OFF pilot and a dispatched comparison, without accepted\nmeasurement or advice; the other per-solver gates remain explicit.')
p.write_text(s)
p=R/'report/chapters/development-status.tex';s=p.read_text();s+='''

\\section{Discopt IM02 local qualification and dispatched comparison}
The bounded integer objective-floor pilot has 36 passing local tests,
two independent whole-final-source reviews and a separate passing ROOT
pre-dispatch audit. PR27 remains default OFF at exact source90d0dd45,
against frozen8740242d. Eight final OFF observations have actual future
seed/NLP horizon readback with a nonbinding local budget. The earlier
600-second native claims are explicitly retracted and audited separately.
The complete local implementation and adverse evidence follow its theory
in the owning IM02 chapter. No original optimum is claimed.

Workflow41036228871 was dispatched with the exact environment option,
full1609,60seconds,24automaticworkers,emptyBASEoptions and nofreshBASE.
Server activation, complete solve outcomes, DATA acceptance and advice
remain pending. The prospective raw-header set has103candidates, not a
complete activation census. The measured registry, matrix and ledger are
unchanged; the pending Discopt status alone becomes qualified-unmeasured.
''';p.write_text(s)
record={'schema':1,'source_head':ready['source_head'],'original_wrapper_sha256':preimage,'actual_wrapper_sha256':sha(R/'report/chapters/onehot-transport-monge.tex'),'author_leaf_unchanged':True,'tranche_sha256':pin,'pending_status':'DiscoptIM02qualified-unmeasured only','new_measured_admissions':0,'workflow':'41036228871','source_preflight':'PASS','server_activation_and_DATA_and_speed':'PENDING','copies':copies}
p=O/'im02-application.json';p.write_text(json.dumps(record,indent=2)+'\n');paths.add(str(p.relative_to(R)))
copy(Path(__file__),'report/data/growth-cutoff-r2-integration/apply_im02.py')
prot=json.load(open(B/'preserved-worktree.json'))['files'];assert all(sha(R/p)==h for p,h in prot.items()) and not paths&set(prot)
(B/'report-batch-next/publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'IM02_APPLIED','all_publication_paths_so_far':len(paths),'pending_pin':pin,'measured_admissions_added':0,'workflow':'41036228871'}))
