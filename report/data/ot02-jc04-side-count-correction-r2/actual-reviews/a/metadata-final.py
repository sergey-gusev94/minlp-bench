import pathlib,json,hashlib,subprocess,re,collections,datetime
O=pathlib.Path(__file__).parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/ot02-jc04-side-count-correction-r2';J=json.loads((N/'publication-inputs.json').read_text());H=lambda b:hashlib.sha256(b).hexdigest();load=lambda p:json.loads(p.read_text());errors=[]
protected=load(pathlib.Path(J['protected_files']['inventory_path']))['files'];changed=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().strip('\0').split('\0'))
for p,h in protected.items():
 if H((R/p).read_bytes())!=h or p in changed:errors.append(['protected',p])
stage=load(N/'staged-check.json');print('stage schema',str(stage)[:1800]);old=J['prior_publication']['commit'];oldnames=set(subprocess.check_output(['git','ls-tree','-r','--name-only',old],cwd=R).decode().splitlines());same=[];modified=[];new=[]
for p,h in J['actual_main_graph'].items():
 if p not in oldnames:new.append(p)
 elif H(subprocess.check_output(['git','show',old+':'+p],cwd=R))==h:same.append(p)
 else:modified.append(p)
# Verify earlier accepted scientific bodies remain in the composition exactly.
for p in ['report/chapters/nuclear-root-bounds.tex','report/chapters/shared-scalar-graphs.tex']:
 assert (R/p).read_bytes().startswith(subprocess.check_output(['git','show',old+':'+p],cwd=R))
for p in ['report/decisions.csv','report/data/source-history.json','report/data/jc01-certificate-integration-636ec01/root-integration.json']:
 if p in oldnames:assert (R/p).read_bytes()==subprocess.check_output(['git','show',old+':'+p],cwd=R)
# Only metadata pin changes are permitted in the production tool.
diff=subprocess.check_output(['git','diff',old,'--','report/tools/measured_extension.py'],cwd=R).decode();(O/'production-tool.diff').write_text(diff)
plan=load(R/J['planning']['path']);print('plan schema',str(plan)[:1500]);log=(N/'ROOT-checks/main.log').read_text(errors='replace');warn={k:len(re.findall(v,log,re.I)) for k,v in {'overfull':r'Overfull \\[hv]box','undefined':r'(?:Reference|Citation).*undefined','duplicate':r'multiply.defined','missing_glyph':r'Missing character:'}.items()};assert not any(warn.values())
# literal input graph (macro-driven sources remain authenticated in compiler map)
seen=set();labels=[];refs=[]
def walk(p):
 if p in seen:return
 seen.add(p);text=(R/p).read_text();text=re.sub(r'(?m)(?<!\\)%.*$','',text)
 labels.extend(re.findall(r'\\label\{([^{}]+)\}',text));refs.extend(re.findall(r'\\(?:ref|eqref|autoref|cref|Cref)\{([^{}]+)\}',text))
 for part in re.findall(r'\\(?:input|include)\{([^{}]+)\}',text):
  if '\\' in part or '#' in part:continue
  name='report/'+part+('' if pathlib.Path(part).suffix else '.tex')
  if (R/name).is_file():walk(name)
walk('report/main.tex');print('graph',len(seen),'bound',len(J['actual_main_graph']));assert seen==set(J['actual_main_graph']);assert len(labels)==len(set(labels));assert not set(refs)-set(labels)
# Source correction exact text diff and current only include.
a=(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex').read_text();b=(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex').read_text();import difflib
(O/'author-correction.diff').write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='archival-author',tofile='active-publication')))
assert 'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex' not in seen and 'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex' in seen
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected':len(protected),'errors':errors,'unchanged_historical_graph':len(same),'modified_context_owners':modified,'new_graph_sources':new,'literal_graph':len(seen),'unique_labels':len(labels),'missing_references':sorted(set(refs)-set(labels)),'warnings':warn,'subject':H((N/'publication-inputs.json').read_bytes()),'PDF':H((R/'report/main.pdf').read_bytes())};(O/'metadata-final.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
