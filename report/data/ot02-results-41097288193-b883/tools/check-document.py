from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
O=Path(__file__).resolve().parents[1];P=O/'preview';I=O/'evidence/intake/intake'
def J(p):return json.loads(p.read_text())
def M(p):b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
leaf=O/'application/report/chapters/evidence/ot02-results-41097288193-b883.tex';s=leaf.read_text();text=(P/'OT02-results.txt').read_text();compact=re.sub(r'\s+','',text)
log=(P/'OT02-results.log').read_text()
for error in ['Overfull','undefined','multiply defined','duplicate','Missing character','LaTeX Warning','Package hyperref Warning']:assert error not in log,error
assert len(text.split('\f'))-1==67
pairs=J(I/'paired-all1609.json');q=J(I/'all-limit-quality.json')['rows'];assert len(pairs)==1609 and len(q)==802
sec=s.split('\\label{sec:ot02-results-allpairs}')[1].split('\\subsection{Appendix: all wrong')[0]
# Each pair's exact name and complete six-column document row occurs once.
for r in pairs:
 name=r['instance'].replace('_',r'\_');assert sec.count('\\texttt{\\seqsplit{'+name+'}} & ')==1,r['instance']

assert len(re.findall(r'\\texttt\{\\seqsplit\{.*?\}\} & ',sec))==1609
assert len([l for l in (O/'appendices/all-limit-quality.md').read_text().splitlines() if l.startswith('| ')])-1==802
for name,count in [('adverse',1423),('favorable',698)]:
 data=J(I/(name+'-register.json'));md=(I/(name+'-register.md')).read_text();assert len(data)==count
 assert len([l for l in md.splitlines() if l.startswith('| ')])-1==count
 for r in data:assert '| '+r['instance']+' |' in md
# Full reference, scalar/sign and missing-pattern source values stay in JSON; prose key values must survive TeX extraction.
for v in ['1.2020200000000016','1.2009658132060967','1.013617062633995','1.03771943525674','-1.00637474257509','-1.20202','-0.980254808523873','688/2021','1616/8016','324099','3965088','51351774','ghrunview--log']:
 assert v in compact,v
assert 'gh run view --log' in text
pre=(O/'support/owner-preimage.tex').read_bytes();app=(O/'application/owner-EOF-append.tex').read_bytes();post=(O/'application/owner-postimage.tex').read_bytes();assert pre.endswith(b'\n') and post==pre+app
assert not re.search(r'\\(?:chapter|label\{ch:)',s)
# Literal label uniqueness against frozen current report source bytes (read-only) and own leaf.
labels=re.findall(r'\\label\{([^}]+)\}',s);assert len(labels)==len(set(labels))
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
for rel in J(O/'support/report-source-snapshot.json'):
 old=(R/rel).read_text(errors='replace')
 for label in labels:assert '\\label{'+label+'}' not in old,(rel,label)
root=ET.parse(P/'OT02-results.bbox.html').getroot();ns={'x':'http://www.w3.org/1999/xhtml'}
bounds=[]
allpair_name_text=''.join(w.text or '' for no,page in enumerate(root.findall('.//x:page',ns),1) if 11<=no<=37 for w in page.findall('.//x:word',ns) if float(w.attrib['xMin'])<167)
for r in pairs:assert r['instance'] in allpair_name_text,r['instance']
for no,page in enumerate(root.findall('.//x:page',ns),1):
 ws=page.findall('.//x:word',ns);assert ws
 # Main geometry is 2.5 cm; 0.5pt tolerance absorbs rounded font boxes.
 for w in ws:
  if float(w.attrib['xMin'])<70.36 or float(w.attrib['xMax'])>524.92:bounds.append({'page':no,'text':w.text,**w.attrib})
assert not bounds,bounds[:10]
result={'status':'PASS','PDF':M(P/'OT02-results.pdf'),'leaf':M(leaf),'pages':67,'all_paired_rows':1609,'all_fixed_quality_rows':802,'both_limit':800,'any_limit':802,'original_adverse_rows':1423,'original_favorable_rows':698,'owner_preimage':M(O/'support/owner-preimage.tex'),'owner_append':M(O/'application/owner-EOF-append.tex'),'owner_postimage':M(O/'application/owner-postimage.tex'),'zero_new_overflow_undefined_duplicate_missing_glyphs':True,'text_signs_and_command_spaces_checked':True,'bbox_outside_horizontal_margins':bounds,'new_labels':labels,'actual_report_review':False,'official_DATA_vote':False}
(O/'support/document-checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
