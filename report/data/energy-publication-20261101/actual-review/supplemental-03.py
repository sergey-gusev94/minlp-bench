from reader import *
from pypdf import PdfReader
import re,collections,tarfile
# Exact manifests remain exhaustive, including failed author attempts.
m=js(P/'MANIFEST.json');declared=set(m['files']);actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}-{'MANIFEST.json','SHA256SUMS','SEAL.json'};assert actual==declared and len(actual)==287
seal=js(P/'SEAL.json');assert sha(read(P/'SHA256SUMS'))==seal['checksums_sha256']
for line in read(P/'SHA256SUMS').decode().splitlines():
 h,n=line.split(None,1);n=n.lstrip('* ');assert sha(read(P/n))==h
# Original intake bytes are checked; original scientific conclusions are reused.
intake=F/'delegated/DATA-intake-finite-energy-cover-41283603771';im=js(intake/'MANIFEST.json')
for n,sp in im['files'].items():assert sha(read(intake/n))==sp['sha256']
# Review original33x archive rather than executing any saved program.
archive=next((R/n for n in js(O/'energy-owned-with-build.json') if n.endswith('/packet.tar.gz')))
archive_bytes=read(archive)
with tarfile.open(archive,'r:gz') as tf:
 members=[x for x in tf.getmembers() if x.isfile()]; tarrows=[]
 for member in members:
  b=tf.extractfile(member).read();tarrows.append({'name':member.name,'sha256':sha(b),'bytes':len(b)})
assert len(members)==333
# Final warning cores preserve all inherited package warnings exactly.
w=js(O/'final-main-build-04/warning-comparison.json');assert w['current']['package_warnings']==w['published_eleventh']['package_warnings']==w['historical_eighth']['package_warnings'];assert len(w['current']['package_warnings'])==2
# Current table annotation order matches all ordered source rows.
pdf=PdfReader(R/'report/main.pdf');aux='\n'.join(read(p).decode() for p in (O/'final-main-build-04/pass-03').rglob('*.aux'));v=js(D/'navigation-and-tables.json');ordered=[]
for row in v['exact_table_rows']:
 label=re.search(r'\\hyperref\[([^]]+)\]',row).group(1);line=next(s for s in aux.splitlines() if s.startswith('\\newlabel{'+label+'}'));ordered.append(re.search(r'\}\{([^{}]+)\}\{\}\}',line).group(1))
checks={}
for name,pages in [('overview',[94,95,96]),('final',[541,542])]:
 found=[]
 for p in pages:
  for ref in pdf.pages[p-1].get('/Annots',[]):
   a=ref.get_object();ac=a.get('/A',{});d=a.get('/Dest') or ac.get('/D')
   if d in ordered and (p!=96 or float(a['/Rect'][1])>650) and (p!=94 or float(a['/Rect'][1])<250):found.append(str(d))
 compact=[x for i,x in enumerate(found) if i==0 or found[i-1]!=x]
 assert compact==ordered,(name,len(found),len(compact),len(ordered))
 checks[name]={'annotation_rectangles':len(found),'ordered_rows':len(compact)}
# Present installed proof/status records must bind this actual build, not older main.
for a,b in [('final-artifact.json','artifact.json'),('final-original-form-and-navigation-proof.json','original-form-and-navigation-proof.json'),('final-source-bindings.json','source-bindings.json'),('final-warning-comparison.json','warning-comparison.json')]:assert read(R/'report/data/energy-publication-20261101'/a)==read(O/'final-main-build-04'/b)
# Preserve literal command erratum and selected source in new advice only.
advice=read(R/'report/chapters/evidence/scip-finite-energy-cover-b4-current-integration-advice-41283603771.tex').decode();assert '\\verb|--wrap=realloc|' in advice and '\\verb|--wrap=_Znwm|' in advice and 'original/report-component-v2.tex' in advice
# Existing source-acceptance composition is a reused scope, not a new vote.
prov=js(O/'review-twelfth-01/provenance-results.json');composition=prov['SOURCE_compositions_exact']
def verify_descriptors(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and 'sha256' in v:
   p=Path(v['path']);assert sha(read(p))==v['sha256']
  else:
   for vv in v.values():verify_descriptors(vv)
 elif isinstance(v,list):
  for vv in v:verify_descriptors(vv)
verify_descriptors(composition)
save('supplemental-proof.json',{'proposal_exhaustive':287,'original_intake_manifest_members':len(im['files']),'archive_members':tarrows,'package_warning_cores':w['current']['package_warnings'],'actual_table_navigation':checks,'installed_build_records_exact':True,'SOURCE_composition_reused':composition})
print('PASS supplemental exactness, inherited packages, table links, source composition')
