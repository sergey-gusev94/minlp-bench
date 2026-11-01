from reader import *
import re,collections,csv,io,ast
checks=[]
def check(p,e,why):
 d=read(p,why);h=hashlib.sha256(d).hexdigest();ok=h==e['sha256'] and ('bytes' not in e or len(d)==e['bytes']);checks.append({'path':str(p),'expected':e,'sha256':h,'match':ok});return d
app=js(F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/APPLICATION.json')
for x in app['old_report_guards']:check(Path(x['file']['path']),x['file'],'exact old scientific/report guard')
for x in app['science_guards']:check(Path(x['path']),x,'exact old science guard')
for x in app['create_only_payloads']:
 if x['target'].endswith('.py'):read(R/x['target'],'program data only, never executed/imported')
for rel,h in [('report/tools/source_history.py','e1e8c51332e648e3529c31ecdadeee9bf095fcc22e52e73904895ce4e76020c5'),('report/tools/check_topic_report.py','0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58')]:check(R/rel,{'sha256':h},'exact actual source/caller pin; data only')
prepared=js(P/'matching16-application-01/prepared.json')
for rel,x in prepared.items():check(R/rel,x['after'],'latest16 installed canonical postimages unchanged')
prev=js(P/'review-matching16-01/INPUT_MANIFEST.json');core=[]
for name,x in prev['files'].items():
 p=Path(name)
 if R in p.parents and (str(p.relative_to(R)).startswith(('report/data/source-history/','report/data/campaign-decisions/','report/data/campaign-execution/')) or str(p.relative_to(R)) in ['report/decisions.csv','report/features/generated/decision-impact.tex','report/features/generated/decision-impact-final.tex','report/tools/decision_impact_table.py','report/tools/measured_extension.py','report/tools/test_source_history.py']):
  check(p,x,'exact prior installed85 registry/maps/pins/table binding reuse');core.append(name)
projection=js(P/'review-matching16-01/loader-projection.json');render=js(P/'matching16-overview-render-input.json')
print('PROJECTIONCOUNTS',{k:len(v) if isinstance(v,(list,dict)) else v for k,v in projection.items()});print('RENDER FIELDS',render.keys(),'recordcount',len(render['records']),'ADVICE',collections.Counter(x['accepted_recommendation'] for x in render['records']))
rows=[]
t1=read(R/'report/features/generated/decision-impact.tex').decode();t2=read(R/'report/features/generated/decision-impact-final.tex').decode();assert t1.replace('tab:decision-impact','tab:final-decision-impact')==t2
for line in t1.splitlines():
 if '&' in line and re.search(r'&\s*(on|off)\s*\\\\',line):rows.append(line)
assert len(rows)==47
put('47-actual-table-rows.json',{'rows':rows,'same_tables_except_label':True,'selected_count':len(render['records']),'advice_counts':dict(collections.Counter(x['accepted_recommendation'] for x in render['records'])),'retained_render_input':str(P/'matching16-overview-render-input.json'),'fresh_generator_or_science_execution':False,'prior_complete_render_validation_reused':str(P/'review-matching16-01/table-and-navigation.json')})
# Walk actual literal include/input graph using only fresh reader code.
seen=[];labels=collections.defaultdict(list);stack=[];missing=[]
def walk(rel):
 assert rel not in stack,('cycle',rel);stack.append(rel);seen.append(rel);s=read(R/rel,'fresh actual TeX dependency graph').decode();s=re.sub(r'(?m)(?<!\\)%.*','',s)
 for lab in re.findall(r'\\label\{([^{}]+)\}',s):labels[lab].append(rel)
 for target in re.findall(r'\\(?:include|input)\{([^{}]+)\}',s):
  path='report/'+(target if Path(target).suffix else target+'.tex')
  if (R/path).is_file():walk(path)
  else:missing.append({'parent':rel,'target':target})
 stack.pop()
walk('report/main.tex');duplicates={k:v for k,v in labels.items() if len(v)>1};expected=js(P/'final-main-build-05/source-graph.json');put('fresh-actual-source-graph.json',{'paths':seen,'labels':dict(labels),'duplicates':duplicates,'missing_literal_inputs':missing,'same_as_build_paths':seen==expected['paths'],'same_as_build_duplicates':duplicates==expected['duplicates']})
# Preserve all actual build passes/logs and initial auxiliary mappings by exact binding.
build=[]
for p in sorted((P/'final-main-build-05').rglob('*')):
 if p.is_file():
  d=read(p,'full05 retained build source/pass/input/log evidence');build.append({'path':str(p),'bytes':len(d),'sha256':hashlib.sha256(d).hexdigest()})
put('full05-build-bindings.json',build)
log=read(P/'final-main-build-05/pass-03/main.log').decode();warnings=[l for l in log.splitlines() if 'Warning:' in l or 'Overfull' in l or 'Underfull' in l]
put('exact-main05-warning-lines.txt','\n'.join(warnings)+'\n');put('duplicate-labels.json',duplicates)
# Parent command streams are evidence, not executable workflows.
commands=[]
for p in sorted((P/'commands').iterdir()):
 if p.is_dir() and (p.name.startswith('final-main-05-') or p.name in ['bt11-final-85-real-loader','matching16-real-loader']):
  for q in sorted(p.rglob('*')):
   if q.is_file():d=read(q,'retained actual full05/current loader streams; no execution');commands.append(str(q))
put('prior-current-command-evidence.json',commands)
put('core-report-guards.json',{'checks':checks,'failures':[x for x in checks if not x['match']],'core_reuse_paths':core})
print('COREFAIL',len([x for x in checks if not x['match']]),'GRAPH',len(seen),'equal',seen==expected['paths'],'dup',duplicates==expected['duplicates'],'missing',missing,'commands',len(commands));print('EXACT LABEL WARNINGS',[x for x in warnings if 'multiply' in x or 'undefined' in x]);print('OLD GUARDS',len(app['old_report_guards']),len(app['science_guards']))
