from readers_v2 import *
from pypdf import PdfReader
import re
# Detailed failure record; every failed saved reader retains its exact source and stderr.
failures=[]
for source,stdout,stderr,recovery in [
 ('audit.py','audit.stdout','audit.stderr','audit-v2.py'),('audit-v2.py','audit-v2.stdout','audit-v2.stderr','audit-v3.py'),('audit-v3.py','audit-v3.stdout','audit-v3.stderr','audit-v4.py'),('audit-v4.py','audit-v4.stdout','audit-v4.stderr','audit-v5.py'),
 ('semantic.py','semantic.stdout','semantic.stderr','semantic-v2.py'),('semantic-v2.py','semantic-v2.stdout','semantic-v2.stderr','semantic-v3.py'),
 ('pdf-audit.py','pdf.stdout','pdf.stderr','pdf-audit-v2.py'),('pdf-audit-v2.py','pdf-v2-execution-02.stdout','pdf-v2-execution-02.stderr','pdf-audit-v3.py'),
 ('supplement.py','supplement.stdout','supplement.stderr','supplement-v2.py'),('supplement-v2.py','supplement-v2.stdout','supplement-v2.stderr','supplement-v3.py'),('supplement-v3.py','supplement-v3.stdout','supplement-v3.stderr','supplement-v4.py')]:
 failures.append({'source':{'path':source,**desc(read(D/source))},'stdout':{'path':stdout,**desc(read(D/stdout))},'stderr':{'path':stderr,**desc(read(D/stderr))},'recovery_source':{'path':recovery,**desc(read(D/recovery))},'subject_fix_required':False})
write('reader-failures-and-recovery.json',{'failed_reader_attempts':failures,'successful_successors':['audit-v5.py','semantic-v3.py','pdf-audit-v3.py','supplement-v4.py'],'recovery_findings':['Prior seals use both nested bindings and top-level descriptors.','Prior descriptor paths may be relative; prior manifest files may be a list.','baseline_events is an integer count.','Old Potts row has a different approved source label.','Two inherited underfull source line spans grow; warning badness cores are identical.','Imported originals drop embedded annotations but preserve explicitly added wrapper links.','Wrapped row links have multiple rectangles; overview also includes other topic links.','The approved Potts source projection replaces older auxiliary historical metadata; the six mapped scientific files and all prior history remain exact.','Tenth advice source is in the overall tenth input manifest.','Historical conclusion-status file is retained; main directly inputs the new eleventh bridge.'],'failure_input_states':'read-bindings.jsonl binds every file read before each failure; exact unchanged script versions and failed outputs remain. No failed result was overwritten.'})
# Exact short erroneous shell invocations and recovery; they made no out-of-directory file.
badroot='/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261101/unused'
ones=[
 {'input':{'cmd':'pwd; git -C '+str(R)+' rev-parse HEAD; ls -ld '+str(D)},'exit':2,'observed':'ls: cannot access '+str(D)+': No such file or directory','recovery':'Fresh output then created exactly once; entry HEAD already matched.'},
 {'input':{'cmd':'python -B /home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261131/unused.py'},'exit':2,'observed':"python: can't open file '/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261131/unused.py': [Errno 2] No such file or directory",'recovery':'Correct execution of fresh semantic.py, retained semantic.stdout/stderr.'},
 {'input':{'cmd':'cat '+str(D/'semantic.stderr')+'; cat '+badroot+' 2>/dev/null'},'exit':1,'observed':'First cat printed retained semantic traceback; second missing-path cat had stderr suppressed.','recovery':'Used stored output directory for later commands.'},
 {'input':{'cmd':'python -B '+str(D/'pdf-audit-v2.py')+' > '+str(D/'pdf-v2.stdout')+' 2> '+badroot},'exit':1,'observed':'/bin/bash: line 7: '+badroot+': No such file or directory','recovery':'pdf-v2.stdout remains the zero-byte file created before redirection failed; fresh pdf-v2-execution-02 outputs retain actual corrected execution. No outside file was created; no subject program executed.'},
 {'input':{'cmd':'cat semantic-v2.stderr; cat pdf-v2-execution-02.stderr','workdir':badroot},'exit':None,'observed':'exec_command failed: CreateProcess { message: "Rejected(\\"Failed to create unified exec process: No such file or directory (os error 2)\\")" }','recovery':'Set exact new output directory as tool workdir.'},
 {'input':{'cmd':'cat pdf-v2-execution-02.stderr; ls pdf-results.json','workdir':str(D)},'exit':2,'observed':'Printed stored PDF assertion failure; ls: cannot access pdf-results.json: No such file or directory','recovery':'pdf-audit-v3.py completed and created pdf-results.json.'},
 {'input':{'missing_path':str(O/'current-whole-check-01/report-check.json'),'reader':'json.loads(read(path)) inside bounded metadata display'},'exit':1,'observed':'FileNotFoundError: [Errno 2] No such file or directory: '+str(O/'current-whole-check-01/report-check.json'),'recovery':'supplement-v4.py binds every actual retained current-whole-check-01 member, with no guessed filename.'}
]
write('one-off-command-incidents.json',{'failed_discovery_or_command_probes':ones,'output_truncations':['Initial broad rg result; recovered with bounded directory listings.','Combined prior review/build source binding output; recovered by exact JSON readers.','Source metadata display accidentally printed a full prior source record and was truncated; recovered by keys-only summaries and bound full input bytes.'],'actual_writes_outside_D':False,'attempted_bad_redirection_outside_D':True,'strict_permission_compliance_claim':False,'cleanup_or_deletion':False,'bytes_freed':0})
# Final pass page counts, complete retained command states, and warnings bound.
passes=[]
for i in [1,2,3]:
 p=O/f'final-main-build-03/pass-{i:02d}/main.pdf';b=read(p);passes.append({'pass':i,'pages':len(PdfReader(p).pages),**desc(b)})
for f in sorted((O/'current-whole-check-01').iterdir()):
 if f.is_file():read(f)
write('closure-support-results.json',{'build_passes':passes,'reader_failures_retained':len(failures),'no_outside_file_created':True,'freed_bytes':0})
print('PASS closure support; build pages '+str([p['pages'] for p in passes]))
