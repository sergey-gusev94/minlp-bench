from readlib import *
import re,collections,copy,difflib,xml.etree.ElementTree as ET
root=R/'report'
def clean(t):return re.sub(r'(?<!\\)%[^\n]*','',t)
paths=[];labels=collections.defaultdict(list);edges=[];pdfs=[]
def visit(rel,stack):
 p=root/rel
 assert p.is_file() and p.resolve()==p and not any(v.is_symlink() for v in [p,*p.parents])
 assert rel not in stack,('cycle',stack,rel)
 paths.append('report/'+rel);t=clean(read(p).decode())
 for label in re.findall(r'\\label\{([^}]+)\}',t):labels[label].append('report/'+rel)
 for val in re.findall(r'\\includepdf(?:\[[^\]]*\])?\{([^}]+)\}',t):pdfs.append({'owner':'report/'+rel,'path':str(root/val)});read(root/val)
 for val in re.findall(r'addtotoc=\{.*?,([A-Za-z0-9:_.-]+)\}',t):labels[val].append('report/'+rel)
 for val in re.findall(r'\\(?:input|include)\{([^{}]+)\}',t):
  q=val if val.endswith('.tex') else val+'.tex';edges.append(['report/'+rel,'report/'+q]);visit(q,[*stack,rel])
visit('main.tex',[])
counts=collections.Counter(paths);assert all(v==1 for v in counts.values())
after=js(O/'matching16-report-edit-01/graph-after.json');assert paths==after['paths']
dups={k:v for k,v in labels.items() if len(v)>1};assert dups==after['duplicates'],(dups,after['duplicates'])
assert len(dups)==7
wrapper='report/chapters/evidence/scip-matching-certificate-b4-accepted-41284523701.tex'
advice='report/chapters/evidence/scip-matching-certificate-b4-current-advice-41284523701-canonical-16.tex'
bridge='report/data/matching16-publication-20261101/current-conclusion-status.tex'
for n in ['report/topics/matching-certificate.tex',wrapper,advice,bridge]:assert paths.count(n)==1
for n in js(O/'matching-application-01/prepared.json'):
 if n.endswith('original-component-v4.tex') or n.endswith('-advice.tex'):assert n not in paths
for n in ['report/chapters/evidence/scip-matching-certificate-b4-current-advice-41284523701.tex']:assert n not in paths
for l in ['sec:mc41284523701-original','sec:mc41284523701-advice','tab:decision-impact','tab:final-decision-impact','ch:topic-matching-certificate']:assert len(labels[l])==1,(l,labels[l])
assert len([p for p in pdfs if p['path']==str(root/'data/accepted-matching-certificate-41284523701/original-component-v4.pdf')])==1
main=read(root/'main.tex').decode(); preamble=main.split('\\begin{document}')[0]
assert sha(preamble.encode())=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
actualwrapper=read(O/'matching16-report-preview-01/wrapper.tex').decode();assert actualwrapper.split('\\begin{document}')[0]==preamble
assert main.count('\\include{topics/matching-certificate}')==main.count('\\input{chapters/evidence/scip-matching-certificate-b4-accepted-41284523701}')==1
assert '\\include{topics/matching-certificate}\n\\clearpage\n\\input{chapters/evidence/scip-matching-certificate-b4-accepted-41284523701}' in main
# Exact advice successor diffs are retained for personal semantic review.
for before,afterp,name in [(root/'chapters/evidence/scip-matching-certificate-b4-accepted-41284523701-advice.tex',root/'chapters/evidence/scip-matching-certificate-b4-current-advice-41284523701.tex','report-advice'),(root/'chapters/evidence/scip-matching-certificate-b4-current-advice-41284523701.tex',R/advice,'canonical-advice')]:
 a=read(before).decode();b=read(afterp).decode();write(name+'.diff',''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True))))
# Local index and actual advice URI routes are checked without a network request.
index=root/'data/matching16-publication-20261101/INDEX.md';idx=read(index).decode();local=[]
for target in re.findall(r'\]\(([^)]+)\)',idx):
 p=(index.parent/target).resolve();assert p.is_file() and p.is_relative_to(root);read(p);local.append(str(p))
for uri in re.findall(r'\\href\{([^}]+)\}',read(R/advice).decode()):
 if uri.startswith('run:'):p=root/uri[4:]
 elif '/blob/main/report/' in uri:p=root/uri.split('/blob/main/report/')[1]
 else:raise ValueError(uri)
 assert p.is_file() and p.resolve().is_relative_to(root);read(p);local.append(str(p.resolve()))
# Private presentation records must equal a deep copy of the current real projection.
c=js(D/'loader-projection.json');mapping=js(root/'data/campaign-execution/topic-map.json')['topics']
sel={f['id'] for t in mapping if t['document']=='main' for f in t['features']};rec=copy.deepcopy([r for k,r in c['current_decisions'].items() if k in sel]);assert len(rec)==47
changes={}
for r in rec:
 f=r['full']
 if 'borderline_flips' not in f:
  fid=r['feature'];assert fid in ['scip-binary-count-forest','scip-finite-energy-cover','scip-diagonal-attainment','scip-matching-certificate']
  if fid=='scip-finite-energy-cover':
   authority=read(B/'ROOT-review-adoptions-20261101-v2/ROOT-finite-energy-cover-decision.json');assert sha(authority)=='dc1783347a6bb82df4f95005d625ce58f55ad8285648e274f1d48cdbe6bddaeb';assert 'borderline status' in json.loads(authority)['reason'];assert f['lost']==['pedigree_ex485'] and f['gained']==[];v=['pedigree_ex485']
  else:assert f['lost']==f['gained']==[];v=[]
  f['borderline_flips']=v;changes[fid]=v
parent=js(O/'matching16-overview-render-input.json');assert parent['records']==rec and parent['presentation_only_borderline_fields']==changes
# Check every row's selected identity, completion classes, displayed rounding and order.
def flip(r):
 f=r['full'];b=set(f['borderline_flips']);g=set(f['gained']);l=set(f['lost']);return len(g-b),len(l-b),len(g&b),len(l&b)
def order(r):
 g,l,_,_=flip(r);return (-(g-l),-g,r['accepted_recommendation']!='on',-r['affected']['instances'],r['feature'])
def tex(s):return str(s).translate(str.maketrans({'&':r'\&','%':r'\%','_':r'\_','#':r'\#'}))
expected=[]
for r in sorted(rec,key=order):
 g,l,bg,bl=flip(r);label=r['chapter_label'];assert len(labels[label])==1
 name=tex(r['display_name'])+(r'$^\dagger$' if r.get('slowdown_tradeoff_accepted') else '')
 aff='--'
 if r.get('affected_aggregate_meaningful') and r['affected']['sgm_ratio'] is not None:aff=f"{r['affected']['sgm_ratio']:.6f}"+(r'$^*$' if r.get('affected_noise_identical') else '')
 advicevalue=r['accepted_recommendation']
 if r.get('recommendation_status','').startswith('historical'):advicevalue='historical '+advicevalue+r'$^\ddagger$'
 expected.append(r'\hyperref['+label+']{'+name+'} & '+tex(r['solver'])+f" & {g}/{l} & {bg}/{bl} & {r['full']['sgm_ratio']:.6f} & {aff} & {advicevalue} "+r'\\')
tables=[read(root/'features/generated'/n).decode() for n in ['decision-impact.tex','decision-impact-final.tex']]
for t in tables:assert [l for l in t.splitlines() if l.startswith(r'\hyperref[')]==expected
assert tables[1]==tables[0].replace('tab:decision-impact','tab:final-decision-impact') and read(O/'matching16-overview-02.tex').decode()==tables[0]
for rel in ['report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/topic-map.json','report/data/measured-topic-extension/tranche.json','report/data/source-history/baseline-events.json']:
 q=run('immutable-'+Path(rel).name,['git','-C',R,'show','HEAD:'+rel]);assert q.returncode==0 and q.stdout==read(R/rel)
registry=js(root/'data/campaign-execution/current-source-chapters.json');assert len(registry['features'])==51
# Native imported geometry and horizontal advances, rather than unstable font-descriptor y boxes.
ns={'h':'http://www.w3.org/1999/xhtml'}
a=ET.fromstring(read(D/'original-bbox.html'));b=ET.fromstring(read(D/'actual-bbox.html'))
ap=a.findall('.//h:page',ns);bp=b.findall('.//h:page',ns);offsets=[]
for i in range(9):
 def words(p):
  d=collections.defaultdict(list)
  for w in p.findall('.//h:word',ns):d[w.text].append((float(w.attrib['xMin']),float(w.attrib['xMax'])))
  return {k:sorted(v) for k,v in d.items()}
 aa,bb=words(ap[i]),words(bp[i]);assert aa.keys()==bb.keys() and all(len(aa[k])==len(bb[k]) for k in aa)
 delta=max(abs(x-y) for k in aa for av,bv in zip(aa[k],bb[k]) for x,y in zip(av,bv));assert delta<0.0011;offsets.append(delta)
extents=[]
for i in [9,10]:
 ws=bp[i].findall('.//h:word',ns);extent={k:(min if k.endswith('Min') else max)(float(w.attrib[k]) for w in ws) for k in ['xMin','xMax','yMin','yMax']};assert 0<extent['xMin']<extent['xMax']<float(bp[i].attrib['width']);assert 0<extent['yMin']<extent['yMax']<float(bp[i].attrib['height']);extents.append(extent)
save('source-graph.json',{'paths':paths,'edges':edges,'labels':labels,'duplicates':dups,'pdf_imports':pdfs,'cycles':False,'all_active_paths_symlink_free':True})
save('table-and-navigation.json',{'rows':47,'presentation_changes':changes,'exact_row_validation':True,'generator_not_executed':True,'other_all_main_on_off':dict(collections.Counter(r['accepted_recommendation'] for r in rec)),'matching_rows':[l for l in expected if 'matching' in l],'local_targets':local,'import_horizontal_advance_max_differences':offsets,'advice_extents':extents})
scoped=preamble+'\\begin{document}\n\\setcounter{tocdepth}{1}\n\\tableofcontents\n\\clearpage\n\\setcounter{page}{1700}\n\\include{topics/matching-certificate}\n\\clearpage\n\\input{chapters/evidence/scip-matching-certificate-b4-accepted-41284523701}\n\\clearpage\n\\chapter*{Current recommendation overview}\n\\input{features/generated/decision-impact}\n\\clearpage\n\\input{data/matching16-publication-20261101/current-conclusion-status}\n\\clearpage\n\\chapter*{Final recommendation overview}\n\\input{features/generated/decision-impact-final}\n\\end{document}\n'
write('scoped.tex',scoped)
print(json.dumps({'active_paths':len(paths),'duplicate_label_groups':len(dups),'tables':47,'immutable_source_maps':51,'advice_extents':extents}))
