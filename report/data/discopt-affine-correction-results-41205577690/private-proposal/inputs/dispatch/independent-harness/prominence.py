from pathlib import Path
import json,hashlib
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-affine-correction-dispatch-20261031/independent-harness')
for name in ['report.md','receipt.json']:
 old=O/name;retained=O/(old.stem+'-r1'+old.suffix);assert not retained.exists();old.rename(retained)
old=(O/'report-r1.md').read_text();first,rest=old.split('\n\n',1)
prominent='The frozen worker omits returned error/refusal reasons, source/primal/certificate scope and point vectors. Returned safe refusals remain measurable as errors, but their exact cause can remain unknown. The all-instance score charges errors/limits 60 seconds; raw runtime, throughput and surviving-subset timings can still look better after capability is lost. These limits must accompany the results.\n\n'
(O/'report.md').write_text(first+'\n\n'+prominent+rest)
r=json.loads((O/'receipt-r1.json').read_text());r['report_sha256']=hashlib.sha256((O/'report.md').read_bytes()).hexdigest();r['initial_draft_preserved']=['report-r1.md','receipt-r1.json'];r['parent_final_emphasis_applied']=True
(O/'receipt.json').write_text(json.dumps(r,indent=2)+'\n')
result={'prior_report_sha256':hashlib.sha256((O/'report-r1.md').read_bytes()).hexdigest(),'final_report_sha256':r['report_sha256'],'change':'Made missing refusal/error/scope telemetry and capped-SGM versus raw/survivor timing limits prominent; no scientific/source change.','prior_bytes_retained':True}
(O/'prominence-result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
