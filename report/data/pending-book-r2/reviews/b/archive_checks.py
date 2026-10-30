from pathlib import Path
import json,hashlib,zipfile
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/benchmark-41010901828/report-proposal');Q=P/'reviews/b';D=Path('/home/sgusev/minlp-bench-data/minlplib');H='255831890a6a446257916e8f9e2df039976a9456';decl=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072')
checksums={line.split()[1]:line.split()[0] for line in (P/'inputs/git'/H/'data/minlplib.sha256').read_text().splitlines() if line.strip()}
checked={}
for name,want in checksums.items():
 h=hashlib.sha256()
 with (D/name).open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 assert h.hexdigest()==want,name;checked[name]=want
c=json.load(open(decl/'structural-census.json'));z=zipfile.ZipFile(D/'minlplib_nl.zip');members={Path(s).stem:s for s in z.namelist() if s.endswith('.nl')}
for row in c['rows']:assert hashlib.sha256(z.read(members[row['name']])).hexdigest()==row['input_sha256']
assert len(c['rows'])==1609 and sum(bool(x.get('scan_refusal')) for x in c['rows'])==924 and not any('error' in x for x in c['rows'])
assert hashlib.sha256((decl/'affected.txt').read_bytes()).hexdigest()==c['affected_sha256'];assert hashlib.sha256((decl/'raw-source-leads.txt').read_bytes()).hexdigest()==c['raw_source_leads_sha256']
res={'pinned_metadata_and_archive':checked,'all1609_census_input_hashes_exact':True,'size_refusals':924,'initial_scanned':685,'scan_errors':0,'affected_sha256':c['affected_sha256'],'source_leads_sha256':c['raw_source_leads_sha256']}
(Q/'archive-checks.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
