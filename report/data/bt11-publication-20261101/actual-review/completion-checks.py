from reader import *
import re,collections,csv,io
proposal=F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report';manifest=js(proposal/'MANIFEST.json');seal=js(proposal/'seal.json');checked=[]
for x in seal['files']:
 p=proposal/x['path'];d=read(p,'complete301-entry proposal seal verification');checked.append({'path':str(p),'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest(),'match':len(d)==x['bytes'] and hashlib.sha256(d).hexdigest()==x['sha256']})
assert len(manifest['files'])==300 and len(checked)==301 and all(x['match'] for x in checked);put('proposal300-seal301-verification.json',{'manifest_payloads':300,'seal_entries':checked,'all_exact':True})
# Count current plain data without executing the installed loader.
m=js(R/'report/data/campaign-decisions/measured-decisions.json');ledger=list(csv.DictReader(io.StringIO(read(R/'report/decisions.csv').decode())));src=js(R/'report/data/source-history/revisions.json');projection=js(P/'review-matching16-01/loader-projection.json');render=js(P/'matching16-overview-render-input.json');print('SOURCE STRUCT',[(k,type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in src.items()]);print('COUNTS',len(m),len(ledger));print('MANIFEST SEAL',len(checked))
# Compare both current table PDFs to the actual TeX rows by numeric/name token presence, preserving prior full render validation.
rows=js(O/'47-actual-table-rows.json')['rows'];pages=(O/'actual-main-layout.txt').read_text().split('\f');plain1=''.join(pages[93:96]);plain2=''.join(pages[563:565]);numbers=[]
for i,line in enumerate(rows,1):
 cells=[x.strip() for x in line.split('&')];numeric=[]
 for x in cells[2:6]:
  nums=re.findall(r'\d+\.\d+|\d+/\d+',x)
  numeric.extend(nums)
 numbers.append({'row':i,'tex':line,'numbers':numeric,'all_present_first_actual_table':all(x in re.sub(r'\s+','',plain1) for x in numeric),'all_present_second_actual_table':all(x in re.sub(r'\s+','',plain2) for x in numeric)})
put('both47-row-actual-numeric-readback.json',numbers);print('TABLE NUMERIC FAIL',[x['row'] for x in numbers if not x['all_present_first_actual_table'] or not x['all_present_second_actual_table']])
# Read exact old application and recovery states in full; do not execute recovery instructions.
rec=js(proposal/'RECOVERY.json');put('recovery-policy-readback.json',{'states':rec['states'],'no_blind_restore':rec['no_blind_restore'],'fresh_build_recovery':rec['fresh_build_recovery'],'source_recovery':rec['source_recovery'],'application_executed_by_reviewer':False})
