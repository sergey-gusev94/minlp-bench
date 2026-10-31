"""Independently decode author's new adverse streams as DATA; never import author reader."""
import sys
sys.dont_write_bytecode=True
from independent_reader import run,P
import json,hashlib
from fractions import Fraction as Q
ad=json.loads((P/'checks/adverse-results.json').read_text());out=[]
def poly(r):return {tuple(x['powers']):Q(x['coefficient']) for x in r}
def author(r):return {tuple(k):Q(v) for k,v in r}
for x in ad['fixtures']:
 b=x['source'].encode();r=run(b);a=x['result'];accepted=a['disposition']=='QUALIFIED_SOURCE_ONLY'
 if accepted:
  assert r['status']=='complete' and r['qualifying'],(x['name'],r)
  assert poly(r['objective'])==author(a['original_objective'])
  assert [poly(v) for v in r['rows']]==[author(v) for v in a['original_rows']]
  assert r['types']==[v['type'] for v in a['domains']]
  assert poly(r['reduced'])==author(a['reduced_objective'])
  assert {k:-v if r['objective_sense'] else v for k,v in poly(r['reduced']).items()}==author(a['normalized_min_objective'])
  for e in a['exports']:assert Q.from_float(float.fromhex(e['hex']))==Q(e['rational']) and e['strict_exact']
 if x['name']=='inverted_original_row':assert not accepted and 'inverted original row' in str(a['reasons'])
 out.append(dict(name=x['name'],source_sha256=hashlib.sha256(b).hexdigest(),author_disposition=a['disposition'],independent_status=r['status'],independent_mathematical_qualification=r.get('qualifying',False),independent_reason=r.get('reason',r.get('refusal_reasons')),accepted_complete_source_and_map_checked=accepted))
assert len(out)==31
(P/'reviews/author-adverse-recheck.json').write_text(json.dumps(dict(fixtures=out,author_source_sha256=hashlib.sha256((P/'checks/adverse.py').read_bytes()).hexdigest(),author_results_sha256=hashlib.sha256((P/'checks/adverse-results.json').read_bytes()).hexdigest(),all_accepted_whole_streams_independently_checked=True,R1_resolved=True,guard_limits='Finite1e19/tiny1e-12/strict representability are source-interface guards, additional to this independent mathematical recognizer; missing exact export/finite guard in independent reader is not native acceptance.'),indent=2)+'\n');print('independently checked',len(out),'whole accepted',sum(x['accepted_complete_source_and_map_checked'] for x in out))
