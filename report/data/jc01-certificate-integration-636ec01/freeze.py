"""Freeze final working/index report bytes for two fresh whole-actual reviews."""
from pathlib import Path
import datetime,hashlib,json,re,shutil,subprocess,sys

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'report-jc01-integration-636ec01'
N=R/'report/data/jc01-certificate-integration-636ec01'
C='636ec0144a52910bc9a98f7e78457dd47e7ba715'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
owned=set(j(D/'publication-paths.json'))
protected=j(B/'preserved-worktree.json')['files']
assert not (N/'publication-inputs.json').exists()
assert j(D/'current-validation.json')['status']=='PASS'
assert sha(R/'report/main.pdf')==j(B/'jc01-jc04-pdf-readback/receipt.json')['PDF']['sha256']
assert j(B/'jc01-jc04-pdf-readback/receipt.json')['status']=='PASS_TARGETED_ACTUAL_PDF_SOURCE_READBACK'

# Bind the complete independent preliminary readback, including its findings.
audit=[]
srcroot=B/'jc01-jc04-pdf-readback'
for src in sorted(srcroot.rglob('*')):
    if not src.is_file():continue
    dest=N/'preliminary-pdf-readback'/src.relative_to(srcroot)
    dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
    rel=dest.relative_to(R).as_posix();owned.add(rel)
    audit.append(dict(original=src.relative_to(srcroot).as_posix(),path=rel,sha256=sha(dest),bytes=dest.stat().st_size))
dump(N/'preliminary-pdf-readback-map.json',{'scope':'Complete independent readback outputs, including initial findings and corrected final byte bindings; not the two final whole-actual reviews.','files':audit})
owned.add((N/'preliminary-pdf-readback-map.json').relative_to(R).as_posix())
for name in ('combined-build-r3.log','current-validation.json','current-validation.log','validate-current.py'):
    dest=N/'ROOT-checks'/name;shutil.copyfile(D/name,dest);owned.add(dest.relative_to(R).as_posix())
for name in ('main.log','main.fls'):
    dest=N/'ROOT-checks'/name;shutil.copyfile(R/'report'/name,dest);owned.add(dest.relative_to(R).as_posix())
script=N/'freeze.py';shutil.copyfile(Path(__file__),script);owned.add(script.relative_to(R).as_posix())
dump(D/'publication-paths.json',sorted(owned))

def stage(paths):
    nul=D/'stage-paths.nul';nul.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(paths)))
    subprocess.run(['git','-C',str(R),'add','-f','--pathspec-from-file='+str(nul),'--pathspec-file-nul'],check=True)
stage(owned)
# The staged reader emits a NEW check here; no earlier freeze is overwritten.
subprocess.run([sys.executable,'-B',str(N/'check-staged.py')],cwd=R,check=True)
owned.add((N/'staged-check.json').relative_to(R).as_posix());stage(owned)
stage_check=j(N/'staged-check.json')
assert stage_check['status']=='PASS'
current=j(D/'current-validation.json')['current']
assert stage_check['checker_result']['current']==current
assert not owned&set(protected)
assert all(sha(R/p)==h for p,h in protected.items())
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().strip('\0').split('\0'))
assert staged<=owned and not staged&set(protected)

# Independently compare all owned bytes, graph and compiler inputs to the index.
sys.path.insert(0,str(R/'report/tools'))
from check_topic_report import include_graph
g=include_graph(R/'report','main.tex')
assert len(g['visited'])==len(g['texts']),'repeated source expansion'
graph={p.relative_to(R).as_posix():sha(p) for p in g['texts']}
compiler={}
for line in (R/'report/main.fls').read_text().splitlines():
    if not line.startswith('INPUT '):continue
    p=Path(line[6:]);p=(R/'report'/p).resolve() if not p.is_absolute() else p.resolve()
    if not p.is_relative_to(R/'report') or not p.is_file() or p.suffix not in ['.tex','.txt','.json','.csv','.sty','.cls','.md','.png','.jpg','.pdf']:continue
    if p==R/'report/main.pdf':continue
    compiler[p.relative_to(R).as_posix()]=sha(p)
assert not set(compiler)&set(protected)
inputs={p:sha(R/p) for p in sorted(owned)}
expected=inputs|graph|compiler|stage_check['staged_report_reads']
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,h in expected.items():
    proc.stdin.write((':'+name+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().rsplit(' ',2)
    assert len(header)==3 and header[1]=='blob',(name,header)
    data=proc.stdout.read(int(header[2]));assert proc.stdout.read(1)==b'\n'
    assert hashlib.sha256(data).hexdigest()==h==sha(R/name),name
proc.stdin.close();assert proc.wait()==0
log=(R/'report/main.log').read_text()
assert not any(s in log for s in ['Overfull','undefined references','multiply defined','LaTeX Warning:'])
pages=int(re.search(r'Output written on main.pdf \((\d+) pages,',log).group(1))
assert pages==1329
previous=j(R/'report/data/measurement-followup-3db-integration/r2/publication-inputs.json')
canonical=previous['canonical_artifacts'];assert len(canonical)==30 and all(sha(R/p)==h for p,h in canonical.items())
manifest=dict(schema=1,recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),input_report_commit=C,
    scope='Exact actual combined report freeze for TWO NEW independent whole-actual reviews. JC01 full theory/source certificate and JC04 OFF first admission remain subject to ROOT final publication gate. No solver code or experiment is released here.',
    publication_files=inputs,actual_main_graph=graph,actual_compiler_report_sources=compiler,
    literal_label_count=len(g['labels']),literal_unique_source_expansions=len(g['texts']),canonical_artifacts=canonical,
    protected_files=dict(count=476,inventory_path=str(B/'preserved-worktree.json'),inventory_sha256=sha(B/'preserved-worktree.json'),unchanged_and_unstaged=True),
    tranche_sha256=sha(R/'report/data/measured-topic-extension/tranche.json'),source_history_sha256=sha(R/'report/data/source-history/revisions.json'),
    PDF=dict(path='report/main.pdf',sha256=sha(R/'report/main.pdf'),bytes=(R/'report/main.pdf').stat().st_size,physical_pages=pages,layout_log_sha256=sha(R/'report/main.log'),Overfull=0,undefined=0,multiply_defined=0),
    current=current,planning=dict(path=(N/'work-remaining.json').relative_to(R).as_posix(),sha256=sha(N/'work-remaining.json'),full_families=26,remaining_families=19,conditional_slots=90,accepted_OFF=5,qualified_unaccepted=0,other_reviewed=47,unreviewed=38,unmeasured=85),
    focused_tool_tests=dict(path=(N/'focused-tests.json').relative_to(R).as_posix(),sha256=sha(N/'focused-tests.json'),distinct_passed=53,production_algorithm_change=False),
    staged_active_checker=dict(path=(N/'staged-check.json').relative_to(R).as_posix(),sha256=sha(N/'staged-check.json'),Path_files_read=len(stage_check['staged_report_reads']),ledger_open_bytes_compared=3),
    independent_preliminary_readback=dict(path=(N/'preliminary-pdf-readback/receipt.json').relative_to(R).as_posix(),sha256=sha(N/'preliminary-pdf-readback/receipt.json'),not_the_final_whole_actual_reviews=True),
    JC01=dict(new_completed_family=True,literal_source_optimum='71969213/600',conditional_binary64_source_optimum='101287662765296205629/844424930131968',preferred_untrusted_price=455,complete_dual_inequalities=432,complete_original_point_coordinates=480,native_recognition_consumer_cost='UNQUALIFIED_BOTH',ready_for_code=False,independent_whole_theory_reviews=2,independent_whole_certificate_reviews=2),
    JC04=dict(official_DATA_accepted=True,ROOT_judgment='OFF',override=False,losses_explained=False,first_admission=dict(path='report/data/measured-topic-extension/jc04-r1/acceptance.json',sha256=sha(R/'report/data/measured-topic-extension/jc04-r1/acceptance.json')),official_originals_preserved=24853,official_original_controls_unchanged=True,actual_final_admission_gate_pending=True),
    preserved_published_checkpoint=dict(commit=C,previous_actual_gate='report/data/measurement-followup-3db-integration/root-integration.json',previous_gate_sha256=sha(R/'report/data/measurement-followup-3db-integration/root-integration.json'),all_old_66_matrix_objects_and_77_ledger_byte_prefix_unchanged=True,all_IM02_first_admission_layers_unchanged=True,old_25_family_plan_and_GATE_unchanged=True,tool_algorithm_bytes_unchanged_except_approved_pins=True),
    source_history_successors=1,extension_measurements=6,first_admitted_ports=5,merge_authorized=False,baseline_tag_default_changes_authorized=False,
    new_native_or_scientific_replays=False,new_code_release=False,
    excluded_to_avoid_circularity=['This publication-inputs.json','Future fresh whole-actual review outputs','Future ROOT root-integration.json','Later administrative review launch and closeout records only'])
target=N/'publication-inputs.json';dump(target,manifest);owned.add(target.relative_to(R).as_posix());stage({target.relative_to(R).as_posix()});dump(D/'publication-paths.json',sorted(owned))
identity=dict(status='FROZEN_PENDING_TWO_FRESH_WHOLE_ACTUAL_REVIEWS',path=str(target),sha256=sha(target),PDF_sha256=sha(R/'report/main.pdf'),pages=pages,owned_inputs=len(inputs),main_graph_sources=len(graph),compiler_report_sources=len(compiler),literal_labels=len(g['labels']),canonical=30,index_report_reads=len(stage_check['staged_report_reads']),protected_unchanged_unstaged=476)
dump(D/'frozen-identity.json',identity);print(json.dumps(identity,indent=2))
