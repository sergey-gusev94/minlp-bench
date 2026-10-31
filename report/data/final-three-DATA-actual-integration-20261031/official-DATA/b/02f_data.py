from pathlib import Path
import csv, json, math, re, hashlib, collections, statistics
O=Path(__file__).parent/'data-v6'
O.mkdir()
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=R/'report/data/scip-allocation-correction-41167673425'
D=P/'41167673425'; I=P/'intake/inputs'
def read(p): return json.loads(p.read_text())
def save(n,d):
    with (O/n).open('x') as f: json.dump(d,f,indent=2,allow_nan=False);f.write('\n')
def number(v):
    try: x=float(v)
    except (TypeError,ValueError): return None
    return x if math.isfinite(x) else None
def tolerance(x): return 0.000001+0.0001*max(1,abs(x))
def classify(rec,ref):
    status=rec.get('status'); killed=bool(rec.get('killed'))
    if status=='error' or (status is None and not killed): return 'error',[]
    sign=-1 if ref['objsense']=='max' else 1
    p=number(ref['primalbound']); d=number(ref['dualbound'])
    v=number(rec['objective']); b=number(rec['bound'])
    infeasible=ref['dualbound'].lower() in (('inf','infinity') if sign==1 else ('-inf','-infinity'))
    reasons=[]
    if status=='infeasible' and p is not None: reasons.append('infeasible_with_known_point')
    if infeasible and v is not None: reasons.append('finite_point_for_reference_infeasible')
    if p is not None and b is not None and sign*(b-p)>tolerance(p): reasons.append('bound_beyond_reference_primal')
    if d is not None and v is not None and sign*(d-v)>tolerance(d): reasons.append('objective_beyond_reference_dual')
    if status=='optimal' and p is not None and (v is None or sign*(v-p)>tolerance(p)): reasons.append('optimal_objective_worse_than_reference_primal')
    if reasons: return 'wrong',reasons
    if status=='optimal': return ('limit' if killed else 'unverified' if p is None else 'solved'),[]
    if status=='infeasible': return ('limit' if killed else 'solved' if infeasible else 'unverified'),[]
    return 'limit',[]
def relative(a,b):
    if a is None or b is None: return 1.0
    if abs(a-b)<=tolerance(b): return 0.0
    if (a<0<b) or (b<0<a): return 1.0
    return abs(a-b)/max(abs(a),abs(b))
def change(b,c,lower):
    if b is None and c is None: return 'missing'
    if b is None: return 'better'
    if c is None: return 'worse'
    delta=(c-b)*(1 if lower else -1)
    return 'same' if abs(c-b)<=tolerance(b) else 'better' if delta<0 else 'worse'
def sgm(vs): return math.exp(math.fsum(math.log1p(v) for v in vs)/len(vs))-1
refs={r['name']:r for r in csv.DictReader((I/'reference/instancedata.csv').open(),delimiter=';')}
names=(I/'harness/sets/full.txt').read_text().splitlines();assert len(names)==len(set(names))==1609
lines=(D/'results.jsonl').read_text().splitlines();records={};indices={}
for idx,line in enumerate(lines,1):
    a=json.loads(line);key=(a['name'],a['arm']);assert key not in records;records[key]=a;indices[key]=idx
assert len(records)==len(lines)==3218
assert set(records)=={(n,a) for n in names for a in ('base','cand')}
csvs=list(csv.DictReader((D/'instances.csv').open()));assert [r['instance'] for r in csvs]==names
csvmap={r['instance']:r for r in csvs};classes={};reasons={};joins=0
for n in names:
    for field,rf in [('ref_primal','primalbound'),('ref_dual','dualbound')]: assert csvmap[n][field]==refs[n][rf]
    for arm in ('base','cand'):
        raw=records[n,arm];assert raw['cpu'] is None and raw['wall']>0
        cl,rs=classify(raw,refs[n]);classes[n,arm]=cl;reasons[n,arm]=rs
        expected={'class':cl,'status':raw['status'],'time':round(raw['wall'],2),'objective':raw['objective'],'bound':raw['bound'],'nodes':raw['nodes'],'gap':round(relative(number(raw['objective']),number(raw['bound'])),6) if cl=='limit' else None}
        for f,v in expected.items():
            actual=csvmap[n][arm+'_'+f]
            assert actual==('' if v is None else str(v)),(n,arm,f,v,actual)
            joins+=1
finished=[n for n in names if all(classes[n,a] in ('solved','unverified') for a in ('base','cand'))]
limits=[n for n in names if all(classes[n,a]=='limit' for a in ('base','cand'))]
wrong=[n for n in names if any(classes[n,a]=='wrong' for a in ('base','cand'))]
errors=[n for n in names if any(classes[n,a]=='error' for a in ('base','cand'))]
assert len(finished)==798 and len(limits)==800
assert all(classes[n,'base']==classes[n,'cand'] for n in names)
finished_tuple=('status','objective','bound','nodes','rc','killed')
assert all(all(records[n,'base'][k]==records[n,'cand'][k] for k in finished_tuple) for n in finished)
known=[n for n in limits if number(refs[n]['primalbound']) is not None]
qrows=[];members={v:{c:[] for c in ('better','worse','same','missing')} for v in ('incumbent','bound')}
for n in limits:
    ref=refs[n];p=number(ref['primalbound']);row={'name':n,'sense':ref['objsense'],'reference_primal':p,'reference_dual':number(ref['dualbound']),'in_reference_denominator':p is not None}
    for arm in ('base','cand'):
        a=records[n,arm];v=number(a['objective']);b=number(a['bound'])
        row[arm]={'objective':v,'bound':b,'final_gap':relative(v,b),'primal_gap':relative(v,p) if p is not None else None,'dual_gap':relative(b,p) if p is not None else None,'raw_line':indices[n,arm]}
    for key,field,lower in [('incumbent','objective',ref['objsense']!='max'),('bound','bound',ref['objsense']=='max')]:
        cat=change(row['base'][field],row['cand'][field],lower);row[key+'_change']=cat;members[key][cat].append(n)
        b=row['base'][field];c=row['cand'][field]
        row[key+'_tolerance']=tolerance(b) if b is not None else None
        row[key+'_absolute_delta']=abs(c-b) if b is not None and c is not None else None
        row[key+'_tolerance_margin']=abs(c-b)-tolerance(b) if b is not None and c is not None else None
    qrows.append(row)
quality={'instances':len(limits),'with_reference':len(known),'incumbents':[sum(x[a]['objective'] is not None for x in qrows) for a in ('base','cand')]}
for field in ('final_gap','primal_gap','dual_gap'): quality[field]=[math.fsum(x[a][field] for x in qrows if x[a][field] is not None)/(len(limits) if field=='final_gap' else len(known)) for a in ('base','cand')]
for key in members:quality[key+'_change']={c:len(v) for c,v in members[key].items()}
summary=read(D/'summary.json')
counts={c:[sum(classes[n,a]==c for n in names) for a in ('base','cand')] for c in ('solved','unverified','limit','wrong','error')}
assert counts==summary['classes'];assert summary['wrong']==wrong and summary['gained']==summary['lost']==[]
for k,v in quality.items():
    if isinstance(v,list) and v and isinstance(v[0],float): assert all(abs(x-y)<1e-13 for x,y in zip(v,summary['limits'][k])),k
    else: assert v==summary['limits'][k],(k,v,summary['limits'][k])
metrics={}
for pop,ns in [('full',names),('finished',finished)]:
    for clock in ('raw','csv'):
        values={a:[(records[n,a]['wall'] if clock=='raw' else float(csvmap[n][a+'_time'])) if classes[n,a] in ('solved','unverified') else 60.0 for n in ns] for a in ('base','cand')}
        b,c=[sgm(values[a]) for a in ('base','cand')];metrics[pop+'_'+clock]={'N':len(ns),'base':b,'cand':c,'ratio':c/b}
assert all(abs(metrics['full_raw'][a]-summary['sgm'][i])<1e-12 for i,a in enumerate(('base','cand')))
metrics['rounding_effects']={pop:{k:metrics[pop+'_csv'][k]-metrics[pop+'_raw'][k] for k in ('base','cand','ratio')} for pop in ('full','finished')}
pairrows=[]
for n in names:
    b=records[n,'base'];c=records[n,'cand'];t=b['wall'];u=c['wall'];v=float(csvmap[n]['base_time']);w=float(csvmap[n]['cand_time'])
    pairrows.append({'name':n,'reference':{k:refs[n][k] for k in ('objsense','primalbound','dualbound')},'base':b,'cand':c,'classes':[classes[n,a] for a in ('base','cand')],'raw_lines':[indices[n,a] for a in ('base','cand')],'CSV':csvmap[n],'wall_delta':u-t,'wall_ratio':u/t,'shifted_ratio':(u+1)/(t+1),'finished':n in finished,'raw_threshold_margins':{'base_minus_55':t-55,'cand_minus_55':u-55,'shifted_minus_0.9':(u+1)/(t+1)-0.9,'shifted_minus_1.1':(u+1)/(t+1)-1.1,'cand_minus_2base':u-2*t,'delta_minus_5':u-t-5},'CSV_threshold_margins':{'base_minus_55':v-55,'cand_minus_55':w-55,'shifted_minus_0.9':(w+1)/(v+1)-0.9,'shifted_minus_1.1':(w+1)/(v+1)-1.1,'cand_minus_2base':w-2*v,'delta_minus_5':w-v-5}})
save('all-pairs.json',pairrows);save('all-limit-quality.json',qrows);save('quality-memberships.json',members)
rankings={'all_wall_increases':sorted([r for r in pairrows if r['wall_delta']>0],key=lambda r:-r['wall_delta']),'all_wall_decreases':sorted([r for r in pairrows if r['wall_delta']<0],key=lambda r:r['wall_delta']),'all_wall_equal':[r for r in pairrows if r['wall_delta']==0], 'finished_shifted_ascending':sorted([r for r in pairrows if r['finished']],key=lambda r:r['shifted_ratio'])}
save('complete-rankings.json',rankings)
thresholds={}
for clock in ('raw','CSV'):
    field=clock+'_threshold_margins'
    thresholds[clock]={'finished_after55':[r['name'] for r in pairrows if r['finished'] and max(r[field]['base_minus_55'],r[field]['cand_minus_55'])>0],'finished_below_0.9':[r['name'] for r in pairrows if r['finished'] and r[field]['shifted_minus_0.9']<0],'finished_above_1.1':[r['name'] for r in pairrows if r['finished'] and r[field]['shifted_minus_1.1']>0],'all_over2x':[r['name'] for r in pairrows if r[field]['cand_minus_2base']>0],'all_over5s':[r['name'] for r in pairrows if r[field]['delta_minus_5']>0],'all_over2x_and5s':[r['name'] for r in pairrows if r[field]['cand_minus_2base']>0 and r[field]['delta_minus_5']>0],'nearest_boundaries':{k:[{'name':r['name'],'margin':r[field][k]} for r in sorted(pairrows,key=lambda r:abs(r[field][k]))[:12]] for k in pairrows[0][field]}}
save('thresholds.json',thresholds)
node_counts=collections.Counter('unavailable' if any(records[n,a]['nodes'] is None for a in ('base','cand')) else 'same' if records[n,'base']['nodes']==records[n,'cand']['nodes'] else 'lower' if records[n,'cand']['nodes']<records[n,'base']['nodes'] else 'higher' for n in names)
metrics.update({'class_counts':counts,'raw_wall_sums':[math.fsum(records[n,a]['wall'] for n in names) for a in ('base','cand')],'wall_direction_counts':{k:len(v) for k,v in rankings.items() if k.startswith('all_wall')},'node_counts':dict(node_counts),'all_limit_walls_over60':all(records[n,a]['wall']>60 for n in limits for a in ('base','cand')),'quality':quality,'finished_status_counts':dict(collections.Counter(records[n,'base']['status'] for n in finished))})
save('metrics.json',metrics)
# BASE equality is established from both exact original ordered lines and objects.
oldlines=(I/'AB5-self/results.jsonl').read_text().splitlines()
base_lines=[s for s in lines if json.loads(s)['arm']=='base'];old_base=[s for s in oldlines if json.loads(s)['arm']=='base']
assert base_lines==old_base
old={(a['name'],a['arm']):a for a in map(json.loads,oldlines)}
assert all(records[n,'base']==old[n,'base'] for n in names)
identity={'BASE_ordered_lines_sha256':hashlib.sha256(('\n'.join(base_lines)+'\n').encode()).hexdigest(),'base_records':len(base_lines),'profile':read(D/'run.json'),'old_self_profile':read(I/'AB5-self/run.json'),'old_self_raw_SGM_ratio':sgm([old[n,'cand']['wall'] if classify(old[n,'cand'],refs[n])[0] in ('solved','unverified') else 60 for n in names])/sgm([old[n,'base']['wall'] if classify(old[n,'base'],refs[n])[0] in ('solved','unverified') else 60 for n in names])}
assert identity['BASE_ordered_lines_sha256']=='4a03d611c4b21b86acc48695b6db24a9356b8ab090ceeec14893bca818b18abf'
save('base-identity.json',identity)
adverse={'wrong':[], 'errors':[], 'kills':[], 'nonclock_changes':[]}
for n in wrong:
    row={'name':n,'reference':{k:refs[n][k] for k in ('objsense','primalbound','dualbound')},'arms':{a:records[n,a] for a in ('base','cand')},'reasons':reasons[n,'base']}
    p=number(refs[n]['primalbound']);d=number(refs[n]['dualbound']);v=records[n,'base']['objective'];b=records[n,'base']['bound'];sign=-1 if refs[n]['objsense']=='max' else 1
    row['arithmetic']={'bound_minus_primal_minimization':sign*(b-p),'primal_tolerance':tolerance(p),'bound_violation_margin':sign*(b-p)-tolerance(p),'dual_minus_objective_minimization':sign*(d-v),'dual_tolerance':tolerance(d),'objective_violation_margin':sign*(d-v)-tolerance(d)}
    row['old_self_nonclock_equal']=all(records[n,a][k]==old[n,'base'][k] for a in ('base','cand') for k in finished_tuple);assert row['old_self_nonclock_equal']
    adverse['wrong'].append(row)
for n in errors:
    assert all(records[n,'base'].get(k)==records[n,'cand'].get(k) for k in finished_tuple)
    adverse['errors'].append({'name':n,'arms':{a:records[n,a] for a in ('base','cand')}})
for n in names:
    if any(records[n,a]['killed'] for a in ('base','cand')): adverse['kills'].append({'name':n,'arms':{a:records[n,a] for a in ('base','cand')}})
    changes={k:[records[n,'base'].get(k),records[n,'cand'].get(k)] for k in set(records[n,'base'])|set(records[n,'cand']) if k not in ('wall','solver_time','arm') and records[n,'base'].get(k)!=records[n,'cand'].get(k)}
    if changes: adverse['nonclock_changes'].append({'name':n,'changes':changes})
save('adverse-records.json',adverse)
# Reparse every AVAILABLE tail; no inference about unavailable normal logs.
tails=[]
def value(s):
    v=number(s);return v if v is not None and abs(v)<1e20 else None
for n in names:
    for arm in ('base','cand'):
        r=records[n,arm]
        if 'output_tail' not in r:continue
        text=r['output_tail']; m=re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]',text,re.M)
        st={'optimal solution found':'optimal','infeasible':'infeasible','unbounded':'unbounded','infeasible or unbounded':'inf_or_unbd','time limit reached':'time_limit','memory limit reached':'memory_limit'}.get(m[1],m[1]) if m else None
        parsed={'status':st}
        for label,key in [('Primal Bound','objective'),('Dual Bound','bound'),('Solving Nodes','nodes'),(r'Solving Time \(sec\)','solver_time')]:
            v=re.search(r'^'+label+r'\s*:\s*([-+]?[\d.]+(?:e[-+]?\d+)?|[-+]?infinity)',text,re.M|re.I);parsed[key]=value(v[1]) if v else None
        head=None;last=None
        if st is None:
            for line in text.split('\n')[:-1]:
                cells=[c.strip() for c in line.split('|')]
                if 'primalbound' in cells and 'dualbound' in cells:head=cells
                elif head and len(cells)==len(head):last=(cells[head.index('primalbound')],cells[head.index('dualbound')])
            if last:parsed['objective'],parsed['bound']=map(value,last)
        assert all(r.get(k)==v for k,v in parsed.items()),(n,arm,parsed)
        diagnostic=[{'tail_line':i,'text':s} for i,s in enumerate(text.splitlines(),1) if re.search(r'warning|error|viola|infeasib|unsupported|numerical',s,re.I)]
        tails.append({'name':n,'arm':arm,'raw_line':indices[n,arm],'tail':text,'tail_chars':len(text),'parsed':parsed,'last_complete_progress_values':last,'diagnostics':diagnostic,'old_BASE_tail_present': 'output_tail' in old[n,'base'],'old_BASE_tail_equal':text==old[n,'base'].get('output_tail')})
save('all-tails.json',tails)
# Exhaustive SOURCE table joins, independently from the prior presentation review.
leaf=R/'report/chapters/evidence/scip-correction-41167673425/all-pairs.tex'
def detex(s):
    s=s.replace(r'\_', '_')
    for _ in range(3):s=re.sub(r'\\(?:texttt|seqsplit)\{([^{}]*)\}',r'\1',s)
    return s.strip()
primary=[];supp=[]
for line in leaf.read_text().splitlines():
    if line.startswith(r'\texttt{\seqsplit{') and ' & ' in line:
        cs=line.split(' & ');cs[-1]=cs[-1].split(' \\')[0];cs=list(map(detex,cs));n=cs[0]
        vals=[csvmap[n][a+'_'+k] or '--' for a in ('base','cand') for k in ('class','time','gap','nodes')]
        assert cs[1:]==vals,(n,cs,vals);primary.append(n)
    elif line.startswith(r'\multicolumn{9}{@{}p{15.7cm}@{}}{sense '):supp.append(line)
assert primary==names and len(supp)==800
qmap={x['name']:x for x in qrows};lns=leaf.read_text().splitlines();suppchecks=0
fmt=lambda v:'--' if v is None else format(v,'.9g')
for i,line in enumerate(lns):
    if not (line.startswith(r'\texttt{\seqsplit{') and ' & ' in line):continue
    n=detex(line.split(' & ')[0]);q=qmap.get(n)
    if q is None:continue
    sc=lns[i+1].split('}{sense ',1)[1].split('} \\',1)[0]
    expected='{}, reference {}; B: incumbent {}, bound {}; C: incumbent {}, bound {}'.format(q['sense'],refs[n]['primalbound'],fmt(q['base']['objective']),fmt(q['base']['bound']),fmt(q['cand']['objective']),fmt(q['cand']['bound']))
    m=re.fullmatch(r'(min|max|), reference (.*?); B: incumbent (.*?), bound (.*?); C: incumbent (.*?), bound (.*)',detex(sc))
    assert m,(n,sc)
    assert m[1]==q['sense'] and m[2]==refs[n]['primalbound']
    for text,val in zip(m.groups()[2:],[q['base']['objective'],q['base']['bound'],q['cand']['objective'],q['cand']['bound']]):
        if val is None: assert text=='--',(n,text)
        elif val==0: assert float(text)==0
        else: assert abs(float(text)-val)<=0.500001*10**(math.floor(math.log10(abs(val)))-8),(n,text,val)
    gapline=lns[i+2].split('@{}}}{',1)[-1]
    phrase='B: reference primal gap {}, dual gap {}; C: reference primal gap {}, dual gap {}; C incumbent {}, bound {}'.format(fmt(q['base']['primal_gap']),fmt(q['base']['dual_gap']),fmt(q['cand']['primal_gap']),fmt(q['cand']['dual_gap']),'same' if q['incumbent_change']=='missing' else q['incumbent_change'],'same' if q['bound_change']=='missing' else q['bound_change'])
    if q['incumbent_change']=='missing':phrase+=' (both incumbents missing)'
    if q['bound_change']=='missing':phrase+=' (both bounds missing)'
    assert phrase in lns[i+2],(n,phrase,lns[i+2]);suppchecks+=1
diagnostic_source=(R/'report/chapters/evidence/scip-correction-41167673425/warnings.tex').read_text()
frames=re.findall(r'\\paragraph\{Diagnostic frame\} (.*?) / (base|cand)\. Raw JSONL line (\d+)\.\n\\begin\{Verbatim\}[^\n]*\n(.*?)\\end\{Verbatim\}',diagnostic_source,re.S)
actual={(n,a):[] for n,a in records}
for n,a,i,content in frames:
    n=detex(n);assert indices[n,a]==int(i)
    expected=[f"tail {d['tail_line']}: {d['text']}" for t in tails if t['name']==n and t['arm']==a for d in t['diagnostics']]
    assert content.splitlines()==expected,(n,a);actual[n,a]=expected
assert len(frames)==sum(bool(t['diagnostics']) for t in tails)==21
assert sum(len(v) for v in actual.values())==sum(len(t['diagnostics']) for t in tails)==78
save('reconciliation.json',{'raw_arms':3218,'pairs':1609,'requested_names_exact':True,'raw_CSV_fields_verified':joins,'primary_source_rows_joined':len(primary),'primary_source_fields':len(primary)*8,'limit_supplement_rows_joined':suppchecks,'reference_denominator':len(known),'all_summary_fields_recomputed':True,'finished_nonclock_tuple_equal':len(finished),'tail_reparses':len(tails),'diagnostic_frames':len(frames),'diagnostic_lines':sum(len(t['diagnostics']) for t in tails),'complete_fresh_arithmetic':True})
print(json.dumps({'metrics':metrics,'thresholds':{k:{a:b for a,b in v.items() if a!='nearest_boundaries'} for k,v in thresholds.items()},'wrong':wrong,'errors':errors,'kills':[x['name'] for x in adverse['kills']],'tails':len(tails)}))
