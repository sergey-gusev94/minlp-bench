from reader import *
base_run=run
def run(n,args,cwd=R):return base_run("s4-"+n,args,cwd)
base_put=put
def put(n,v):return base_put("s4-"+n,v)
import re,difflib,ast,collections
try:
 c=js(O/'commands/fresh-installed-loader/stdout');b=js(P/'commands/schema-real-loader/stdout')
 for k in ['current_sources','current_decisions']:
  assert set(c[k])==set(b[k])
  assert all(c[k][x]==b[k][x] for x in c[k] if x!='scip-integer-aggregate-row')
 assert c['baseline_events']==b['baseline_events']==2
 app=js(F/'ROOT-legacy-layer-consumer-repair-20261101/APPLICATION-twelfth-after-consumer-repair.json')
 before=bind(app['files']['report/tools/source_history.py']['before']).decode();after=read(R/'report/tools/source_history.py').decode()
 diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True)))
 (O/'installed-source-04.diff').write_text(diff)
 changed={r:[app['files'][r]['before']['sha256'],app['files'][r]['after']['sha256']] for r in ['report/data/source-history/revisions.json','report/data/source-history/later-legacy-releases.json']}
 for old,new in changed.values():before=before.replace(old,new)
 assert before==after
 for rel in ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']:
  old=read(P/'twelfth-application-01/preimages'/rel);new=read(R/rel)
  assert new.startswith(old if rel.endswith('.csv') else old[:-3])
 owned=js(P/'twelfth-owned.json');assert len(set(owned))==len(owned)
 tree=set(run('source-tree',['git','ls-tree','-r','--name-only','-z','HEAD']).stdout.decode().split('\0'))
 for rel in owned:guard(R/rel);read(R/rel)
 changed_tracked=run('source-changed-tracked',['git','diff','HEAD','--name-only','--','report']).stdout.decode().splitlines();protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files']; assert set(changed_tracked)-set(protected)<=set(owned)
 edits={}
 for p in (P/'twelfth-report-edit-01/preimages').rglob('*'):
  if p.is_file():
   rel=p.relative_to(P/'twelfth-report-edit-01/preimages').as_posix();old=read(p);new=read(P/'twelfth-report-edit-01/postimages'/rel)
   assert old==run('source-head-edit-'+str(len(edits)),['git','show','HEAD:'+rel]).stdout
   assert new==read(R/rel)
   edits[rel]=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True)))
 put('report-edit-diffs.json',edits)
 assert len(edits)==4
 mainold=read(P/'twelfth-report-edit-01/preimages/report/main.tex').decode();mainnew=read(R/'report/main.tex').decode()
 assert mainnew==mainold.replace('data/eleventh-publication-20261101/current-conclusion-status','data/twelfth-publication-20261101/current-conclusion-status')
 preamble=mainnew.split('\\begin{document}')[0];assert sha(preamble.encode())=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
 standalone=read(R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/source/current-twelfth-standalone.tex').decode()
 assert standalone.split('\\begin{document}')[0]==preamble
 assert read(P/'twelfth-current-advice-build-01/current-twelfth-standalone.tex').decode()==standalone
 assert read(P/'twelfth-current-advice-build-01/current-twelfth-standalone.pdf')==read(R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/current-twelfth-advice.pdf')
 preview=read(P/'twelfth-report-preview-01/wrapper.tex').decode();assert preview.split('\\begin{document}')[0]==preamble
 visited=[];labels=collections.defaultdict(list);texts={}
 def walk(p,stack=()):
  guard(p);assert p not in stack
  s='\n'.join(re.split(r'(?<!\\)%',line,maxsplit=1)[0] for line in read(p).decode().splitlines());rel=p.relative_to(R).as_posix();visited.append(rel);texts[rel]=s
  for lab in re.findall(r'\\label\s*\{([^}]+)\}',s):labels[lab].append(rel)
  for n in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',s):
   q=R/'report'/n
   if not q.suffix:q=q.with_suffix('.tex')
   walk(q,(*stack,p))
 walk(R/'report/main.tex')
 graph=js(P/'twelfth-report-edit-01/graph-after.json');assert visited==graph['paths'];assert dict(labels)==graph['labels'];assert max(collections.Counter(visited).values())==1
 oldgraph=js(P/'twelfth-report-edit-01/graph-before.json');assert oldgraph['labels']==graph['labels'] and oldgraph['duplicates']==graph['duplicates'];assert len(graph['duplicates'])==7
 assert set(visited)-set(oldgraph['paths'])=={'report/data/twelfth-publication-20261101/current-conclusion-status.tex'}
 for lab in ['ch:topic-integer-aggregate-row','tab:decision-impact','tab:decision-impact-final']:assert len(labels[lab])==1
 for lab in ['sec:aggregate-b4-complete-41281883653','sec:aggregate-b4-advice-41281883653']:
  assert sum(s.count(lab) for s in texts.values())==1
 # All existing scientific source paths are unchanged: the entire live tracked diff is the five canonical replacements plus these four report edits.
 assert set(changed_tracked)-set(protected)==set(app['files'])|set(edits)
 # Inspect overview rows against the complete current projection, without executing any saved renderer.
 topicmap=js(R/'report/data/campaign-execution/topic-map.json');mainids={f['id'] for t in topicmap['topics'] if t['document']=='main' for f in t['features']}
 records=[r for k,r in c['current_decisions'].items() if k in mainids]
 def flips(r):
  f=r['full'];g=set(f['gained']);l=set(f['lost']);z=set(f['borderline_flips']);return len(g-z),len(l-z),len(g&z),len(l&z)
 def order(r):
  g,l,_,_=flips(r);return (-(g-l),-g,r['accepted_recommendation']!='on',-r['affected']['instances'],r['feature'])
 def escape(s):return str(s).translate(str.maketrans({'&':r'\&','%':r'\%','_':r'\_','#':r'\#'}))
 expected=[]
 for r in sorted(records,key=order):
  g,l,bg,bl=flips(r);name=escape(r['display_name'])+(r'$^\dagger$' if r.get('slowdown_tradeoff_accepted') else '')
  aff='--'
  if r.get('affected_aggregate_meaningful') and r['affected']['sgm_ratio'] is not None:aff=f"{r['affected']['sgm_ratio']:.6f}"+(r'$^*$' if r.get('affected_noise_identical') else '')
  advice=r['accepted_recommendation']
  if r.get('recommendation_status','').startswith('historical'):advice='historical '+advice+r'$^\ddagger$'
  expected.append(rf"\hyperref[{r['chapter_label']}]{{{name}}} & {escape(r['solver'])} & "+f"{g}/{l} & {bg}/{bl} & {r['full']['sgm_ratio']:.6f} & {aff} & {advice} \\\\")
 tables=[read(R/'report/features/generated'/n).decode() for n in ['decision-impact.tex','decision-impact-final.tex']]
 for table in tables:assert [s for s in table.splitlines() if s.startswith('\\hyperref[')]==expected
 assert tables[1]==tables[0].replace('tab:decision-impact}','tab:decision-impact-final}')
 counts=collections.Counter((r['solver'],r['accepted_recommendation']) for r in records);assert len(records)==47
 put('source-results.json',{'pins_changed_only':changed,'other50source_and_advice_selections_exact':True,'baseline_events_exact':2,'prior_matrix_byte_prefix_exact':True,'prior_ledger_byte_prefix_exact':True,'active_paths':len(visited),'unique_label_keys':len(labels),'inherited_duplicate_label_groups':graph['duplicates'],'preamble_exact_sha256':sha(preamble.encode()),'owned_count':len(owned),'creates_absent_HEAD':sum(p not in tree for p in owned),'report_edits':list(edits),'table_rows':len(records),'selection_counts':{str(k):v for k,v in counts.items()},'all_existing_science_and_maps_unchanged':True})
 put('source-active-bindings.json',{rel:inputs[str(R/rel)] for rel in visited})
except Exception as e:put('source-01-failure.json',{'error':str(e),'traceback':traceback.format_exc()});raise
finally:finish('source-04')
