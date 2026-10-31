"""Bind the finite screen's exclusions and raw candidate bytes."""
from pathlib import Path
import json,hashlib,zipfile
from fractions import Fraction as Q
from math import isqrt
OUT=Path(__file__).resolve().parent
root=Path('/home/sgusev/minlp-bench-data/minlplib')
d=json.loads((OUT/'source-scan.json').read_text())
expected={l.split()[1]:l.split()[0]for l in (OUT/'inputs/harness/data/minlplib.sha256').read_text().splitlines()}
ziphash=hashlib.file_digest((root/'minlplib_nl.zip').open('rb'),'sha256').hexdigest()
if ziphash!=expected['minlplib_nl.zip']:raise ValueError('pinned archive mismatch')
archive=zipfile.ZipFile(root/'minlplib_nl.zip');members={Path(x).name:x for x in archive.namelist() if x.endswith('.nl')}
for r in d['rows']:
 if hashlib.sha256(archive.read(members[r['name']+'.nl'])).hexdigest()!=r['sha256']:raise ValueError('archive instance mismatch '+r['name'])
assess=[];snaps=[]
for r in d['rows']:
 half=[a for a in r.get('fractional_objective_atoms',[])if a['exponent']==.5]
 n=(r['variables']-1)//3
 coarse=1<=n<=8 and r['variables']==3*n+1 and sum(r['discrete_counts'])==n
 if r['small_shape'] or half or coarse:
  p=root/'nl'/(r['name']+'.nl');dest=OUT/'inputs/official'/p.name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(p.read_bytes());snaps.append(dict(path=str(dest.relative_to(OUT)),sha256=r['sha256']))
 if half:
  if r['name'].startswith('supplychain'):
   header=(root/'nl'/(r['name']+'.nl')).read_bytes().split(b'\n',10)
   nlc=int(header[2].split()[0])
   if nlc!=0:raise ValueError('supplychain row premise changed')
   shift=Q(1e-6 if r['name'].startswith('supplychainp') else 1e-8)
   if isqrt(shift.numerator)**2==shift.numerator:raise ValueError('shift exclusion changed')
   reason='Nine shifted singleton sqrt atoms, non-square stored binary64 shifts, and zero nonlinear original rows: no literal y=x*z graph; no mapped complete-objective category core. Selecting eight costs or introducing graph coordinates is not original admission.'
  else:reason='Square roots have composite/nonlinear/multivariable bases rather than a nonnegative original continuous activity plus shift; no literal admitted objective decomposition. No algebraic lifting/conditional fixation is licensed.'
  assess.append(dict(name=r['name'],sha256=r['sha256'],half_power_atoms=len(half),first_base=half[0]['base'],disposition='not_authenticated',reason=reason))
(OUT/'source-assessment.json').write_text(json.dumps(dict(archive_sha256=ziphash,all_1609_bytes_match_pinned_archive=True,small_literal_grammar_candidates=0,coordinate_discrete_only_check='coarse-source-check.json',raw_row_screen_scope='Preliminary only: ranged NL rows may expand in the actual reader.',small_header_candidate='st_miqp5: original quadratic objective, no sqrt atoms; 13 affine rows, no product graph',lower_only_half_power_assessments=assess,raw_snapshots=snaps,limits='No global absence claim; 725 size skips, 2 recursion failures; no arbitrary implied identities, introduced coordinates, presolved structure or general objective decomposition searched.'),indent=2)+'\n')
print('Pinned archive and all',len(d['rows']),'NL hashes match; saved',len(snaps),'candidate files; half-power models',len(assess))
