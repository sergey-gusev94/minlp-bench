import pathlib,json,re,hashlib,collections,subprocess,os
O=pathlib.Path.cwd();P=O.parent;B=P/'final-main-build-07';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');report=R/'report'
def digest(p):b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def nc(s):return re.sub(r'(?<!\\)%[^\n]*','',s)
paths=[];edges=[];labels=collections.defaultdict(list)
def visit(rel,stack=()):
 assert rel not in stack
 p=R/rel;assert p.is_file() and not p.is_symlink();paths.append(rel);s=nc(p.read_text())
 for m in re.finditer(r'\\label\{([^{}]+)\}',s):labels[m[1]].append(rel)
 for m in re.finditer(r'\\(?:input|include)\{([^{}]+)\}',s):
  n=m[1];n=n if pathlib.Path(n).suffix else n+'.tex';q=report/n
  assert q.is_file(),(p,n)
  child=str(q.relative_to(R));edges.append([rel,child]);visit(child,stack+(rel,))
visit('report/main.tex')
saved=json.loads((B/'source-graph.json').read_text());assert paths==saved['paths']
binds=json.loads((B/'source-bindings.json').read_text());assert set(paths)==set(binds)
new='report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex';old='report/chapters/bt11-probing-cutoff-source-audit-20261101.tex';assert paths.count(new)==1 and old not in paths
assert paths.index('report/chapters/bt11-primal-dual-endpoint-contract-20261101.tex')<paths.index(new) if 'report/chapters/bt11-primal-dual-endpoint-contract-20261101.tex' in paths else True
idx=paths.index(new); assert paths[idx+1]=='report/chapters/bt11-dc02-dc02.tex'
newlabels=re.findall(r'\\label\{([^{}]+)\}',(R/new).read_text());assert len(newlabels)==11 and all(labels[l]==[new] for l in newlabels)
dup={l:ps for l,ps in labels.items() if len(ps)>1}
expected={'improvement-dispositions','separate-solver-source-and-cost-dispositions','discopt','scip','decision-and-evidence-boundary','decision-and-scope','separate-solver-authenticity-consumer-and-cost-gates'};assert set(dup)==expected
logs=[]
for d in sorted(x for x in B.iterdir() if x.is_dir()):
 log=(d/'main.log').read_text();fls=(d/'main.fls').read_text();state=json.loads((d/'retained-input-state.json').read_text())
 logs.append({'pass':d.name,'artifacts':[digest(p) for p in sorted(d.rglob('*')) if p.is_file()], 'input_state_keys':list(state)[:10] if isinstance(state,dict) else 'list','overfull':re.findall(r'Overfull[^\n]*',log),'underfull_count':len(re.findall('Underfull',log)),'warning_lines':[x for x in log.splitlines() if 'Warning' in x or 'multiply defined' in x or 'undefined' in x], 'fatal':bool(re.search(r'^!|Fatal error',log,re.M)),'output':re.findall(r'Output written on[^\n]*',log),'fls_inputs':len(re.findall(r'^INPUT ',fls,re.M))})
 assert not logs[-1]['fatal']
aux=(B/'pass-03/chapters/bt11-probing-cutoff-source-audit-current-20261101.aux').read_text();dc=(B/'pass-03/chapters/bt11-dc02-dc02.aux').read_text();assert '\\setcounter{chapter}{69}' in aux and '\\setcounter{chapter}{70}' in dc
packages=re.findall(r'\\usepackage(?:\[([^\]]*)\])?\{([^}]+)\}',(R/'report/main.tex').read_text())
result={'graph':{'occurrences':len(paths),'unique':len(set(paths)),'order':paths,'edges':edges},'new_labels':newlabels,'inherited_duplicate_groups':dup,'whole_label_status':'FAIL inherited; no new group','packages':packages,'new_aux':aux,'following_aux':dc,'build_passes':logs}
(O/'graph-build-contracts.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'paths':len(paths),'unique':len(set(paths)),'new_labels':len(newlabels),'duplicates':list(dup),'packages':packages,'passes':[{k:v for k,v in x.items() if k not in ['artifacts','overfull']} for x in logs]},indent=2))
print('SOURCE HISTORY INDEX')
for p in sorted((report/'data/source-history').rglob('*')):
 if p.is_file() and p.suffix in ['.json','.csv']:print(p, p.stat().st_size)
print('TOP-LEVEL CSV/JSON')
for p in sorted(report.rglob('*')):
 if p.is_file() and p.suffix in ['.csv','.json'] and any(t in p.name for t in ['matrix','ledger','decision']):
  if 'source-history' in str(p) or p.parent==report/'data' or p.name=='decisions.csv':print(p)
