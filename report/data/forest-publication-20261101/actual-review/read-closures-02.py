from pathlib import Path
import json,hashlib,difflib,xml.etree.ElementTree as ET
D=Path(__file__).parent;O=D.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
for name in ['administrative-errors-01.txt','administrative-incidents-02.json','administrative-incidents-03.json','administrative-incidents-04.json','administrative-incidents-05.json','accidental-placeholder-remediation.json','continuation-reader-disclosures-01.json','RECOVERY-current.json']:
 p=O/name
 print('FILE',name,'\n'+p.read_text())
for name in ['review-schema-01','review-twelfth-01']:
 p=O/name/'review.md';print('REUSED REVIEW',p,'\n'+p.read_text())
a=ET.parse(D/'preview-bbox.html').findall('.//{*}page')[2:];b=ET.parse(D/'original-bbox.html').findall('.//{*}page')
checks=[]
for i,(aa,bb) in enumerate(zip(a,b)):
 wa=aa.findall('.//{*}word');wb=bb.findall('.//{*}word');assert len(wa)==len(wb)
 assert [w.text for w in wa]==[w.text for w in wb]
 shifts={k:max(abs(float(x.attrib[k])-float(y.attrib[k])) for x,y in zip(wa,wb)) for k in ['xMin','xMax','yMin','yMax']}
 assert max(shifts[k] for k in ['xMin','xMax'])<=.00101,shifts
 checks.append({'original_page':i+1,'preview_page':i+3,'words':len(wa),'word_order_equal':True,'maximum_coordinate_difference_pt':shifts})
base=R/'report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1'
ad=''.join(difflib.unified_diff((base/'advice.tex').read_text().splitlines(True),(base/'current-integration-advice.tex').read_text().splitlines(True),fromfile='original private advice',tofile='current integration advice'))
old=(R/'report/data/twelfth-publication-20261101/current-conclusion-status.tex').read_bytes()
new=(R/'report/data/forest-publication-20261101/current-conclusion-status.tex').read_bytes()
assert new.startswith(old)
(D/'advice-successor.diff').write_text(ad)
(D/'imported-word-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
(D/'conclusion-bridge-delta.txt').write_bytes(new[len(old):])
print('ADVICE DELTA\n'+ad);print('BRIDGE APPEND\n'+new[len(old):].decode());print('WORDS',json.dumps(checks))

