"""Read-only fixed-data check. No state/mandatory-set enumeration or model solve."""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json
HERE=Path(__file__).resolve().parent
TOPIC=next(p for p in HERE.parents if (p/'PROGRAM.md').is_file());REPO=TOPIC.parent
FROZEN=TOPIC/'reviews/inputs/coupled-component-floor-projection-r1'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sources():
 pins=json.loads((HERE/'sources.json').read_text())['files']
 for rel,h in pins.items():assert sha(REPO/rel)==h,rel
 return len(pins)
def main():
 pa=argparse.ArgumentParser();pa.add_argument('--output',type=Path);args=pa.parse_args();n=sources()
 data=json.loads((FROZEN/'scan.json').read_text());fixture=json.loads((FROZEN/'fixture.json').read_text())
 assert data['model_sha256']==fixture['model_sha256']=='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
 records=data['section_floors'];assert len(records)==21
 flows=set(data['primitive_flows']);assert len(flows)==210
 byfield={};bymember={};bounds={}
 for rec in records:
  root=rec['root'];members=rec['members'];fields=rec['fields']
  assert members==data['components'][str(root)] and set(members)<=set(fields)
  for y in members:
   assert y not in bymember and data['component_of'][str(y)]==root;bymember[y]=root
  for j in fields:assert j not in byfield and 0<=j<1537;byfield[j]=root
  beta=[F(v) for v in rec['beta'].values()];assert set(map(int,rec['beta']))==set(members)
  cap=rec['selected_cap'];assert rec['recipe_kind']=='complete_unit_cap' and cap==rec['complete_cap_candidates'][0]
  B=F(cap['K'])*min([F(0)]+beta);assert B==F(rec['section_floor'])<=0;bounds[root]=B
 assert set(bymember)==flows and set(map(int,data['component_of']))==flows
 assert len(byfield)==1363 and len(set(range(1537))-set(byfield))==174
 assert sum(len(rec['fields'])-len(rec['members']) for rec in records)==1153
 assert data['source_gate_obstacles']==[]
 assert data['raw_role_counts']=={'cross_component_deletion_monotone':52,'one_component_zero_compatible':735,'q_only_unchanged':17}
 assert len(data['homogeneous_raw_rows'])==714
 J=F(fixture['J']);b=min(bounds.values());assert b==-11310
 # One exact universal comparison, not enumeration of any mandatory set.
 ordered=sorted((v,root) for root,v in bounds.items())
 first_four=sum((v for v,root in ordered[:4]),F(0));first_five=sum((v for v,root in ordered[:5]),F(0))
 assert ordered[:5]==[(F(-11310),177),(F(-9184),193),(F(-9120),181),(F(-8960),206),(F(-8470),185)]
 assert first_four==F(-38574)>J and first_five==F(-47044)<J
 assert sum(1 for v in bounds.values() if v<b)==0
 report={'status':'PASS fixed-data candidate CFB0-CFB4; 0/2 fresh full independent reviews','source_pins_before_after':n,'accepted_model_sha256':data['model_sha256'],'components':21,'primitive_owner_assignments':210,'all_nonq_owner_assignments':1363,'saved_W_owner_assignments':1153,'q_complement_count':174,'saved_cap_bound_recalculations':21,'minimum_B':str(b),'four_smallest_sum':str(first_four),'five_smallest_sum':str(first_five),'sorted_constants':[[root,str(v)] for v,root in ordered],'uniform_mandatory_count':3,'J':str(J),'strict_margin_four_smallest_minus_J':str(first_four-J),'five_smallest_minus_J':str(first_five-J),'ordinary_endpoint_count':2*1537,'mandatory_set_enumerations':0,'fixed_constant_sorts_this_execution':1,'new_partitions':0,'new_model_constructions':0,'new_states_or_fixtures':0,'new_numerical_LPs':0,'new_endpoint_acquisitions':0,'new_price_or_basis_searches':0,'scope':'Accepted owner/support and full cost-identity proofs are dependencies, not independently reconstructed here. No event sequence or full current state is tested.'}
 assert sources()==n
 if args.output:args.output.write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()
