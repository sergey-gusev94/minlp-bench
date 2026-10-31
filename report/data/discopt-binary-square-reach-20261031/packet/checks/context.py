import pathlib,json,hashlib,datetime
P=pathlib.Path(__file__).resolve().parents[1];B=P.parents[1]
paths=[B/'discopt-affine-correction-results-41205577690/paired-normalized.jsonl',B/'discopt-affine-correction-run-identity-20261031/artifact/results.jsonl']
expected=['a45c69166f387e354875a912ecf806ffa9898e615c36610a5232f9d1efbb91c2','bd5b16a346418e4d39cd92912cd4b077d8bc72a3f81a3557e784e2fb75985c57']
blobs=[f.read_bytes() for f in paths];bindings=[]
for f,b,h in zip(paths,blobs,expected):
 assert hashlib.sha256(b).hexdigest()==h;bindings.append(dict(origin=str(f),bytes=len(b),sha256=h))
selection=json.loads((P/'selection-FROZEN.json').read_text());names={x['name'] for x in selection['selected']};norm={}
for i,line in enumerate(blobs[0].splitlines(keepends=True),1):
 x=json.loads(line)
 if x['instance'] in names:norm[x['instance']]=dict(base={k:v for k,v in x.items() if k.startswith('base_')},normalized_line=i,normalized_sha256=hashlib.sha256(line).hexdigest(),normalized_line_bytes=line.decode())
rawlines={i:(line,json.loads(line)) for i,line in enumerate(blobs[1].splitlines(keepends=True),1)};out=[];context=P/'inputs/base';context.mkdir(exist_ok=True)
for name in sorted(names):
 x=norm[name];base=x['base'];line,r=rawlines[base['base_line']];assert hashlib.sha256(line).hexdigest()==base['base_line_sha256'];assert r['name']==name and r['arm']=='base';(context/(name+'.json')).write_bytes(line);out.append(dict(name=name,**x,raw_record=r,source_sha256=next(a['prior_source_sha256'] for a in selection['selected'] if a['name']==name)))
(P/'base-context.json').write_text(json.dumps(dict(attached_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),selection_sha256=hashlib.sha256((P/'selection-FROZEN.json').read_bytes()).hexdigest(),r1_decode_summary_sha256=hashlib.sha256((P/'history/author-r1/decode-summary.json').read_bytes()).hexdigest(),context_only=True,old_baseline='8740242d1688072bd9b444cc106a5b2370ccad86',comparison='41205577690',sources=out),indent=2)+'\n')
(P/'base-input-bindings.json').write_text(json.dumps(bindings,indent=2)+'\n')
for x in out:
 if x['name'] in ['st_test1','st_test2','st_test5','st_test6']:print(x['name'],x['base']['base_class'],x['base']['base_time'],x['base']['base_status'],x['base']['base_nodes'])
