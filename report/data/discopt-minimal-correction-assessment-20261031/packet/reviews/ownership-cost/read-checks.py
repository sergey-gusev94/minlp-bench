"""Fresh stdlib reader: provenance/metadata only, never a solver test."""
from pathlib import Path
import hashlib,json
here=Path(__file__).resolve().parent
packet=here.parents[1]
bind=json.loads((here/'source-bindings.json').read_bytes())
checks=[]
for n,v in bind.items():
 b=(here/n).read_bytes()
 assert len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'],n
 checks.append({'path':n,'sha256':v['sha256'],'bytes':len(b)})
rows=[]
for f in sorted((packet/'inputs/sources/decoded').glob('*.json')):
 a=json.loads(f.read_bytes())
 assert a['complete_decode'] is True
 assert a['all_rows_affine'] is True and a['whole_model_affine'] is False
 rows.append({'name':f.stem,'n':a['n'],'m':a['m'],'all_rows_affine':a['all_rows_affine'],'whole_model_affine':a['whole_model_affine'],'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
assert len(rows)==12
raw=(packet/'inputs/sources/corpus/st_miqp3.nl').read_text().splitlines()
a=json.loads((packet/'inputs/sources/decoded/st_miqp3.json').read_bytes())
assert raw[13:15]==['r','1 0']
assert a['rows'][0]['bounds']['code']==1 and a['rows'][0]['bounds']['upper']=='0' and a['rows'][0]['bounds']['lower'] is None
assert a['native_row_map'][0]['sense']=='<='
parser=(here/'source/baseline/crates/discopt-core/src/nl_parser.rs').read_text().splitlines()
assert '// Upper bound: body <= ub' in parser[1055]
assert 'sense: ConstraintSense::Le' in parser[1484]
result={'scope':'fresh stdlib hash/accepted-metadata/one primary parser-schema check; not decoder, native, solver or capability qualification','source_files':checks,'accepted_source_metadata_rechecked':rows,'preserved_reviewer_failure':'corrections.md: erroneous preliminary >= corrected to <=','st_miqp3_direction_check':'raw type1, decoded upper bound and primary parser agree on <=','ready_for_code':False,'actual_report_integration_reviewed':False}
(here/'read-checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'source_file_hashes':len(checks),'accepted_decoded_metadata':len(rows),'primary_parser_direction':'<=','scope':result['scope']}))
