from common import *
import re,sys
sys.path.insert(0,str(P/'report/tools'));import measured_extension as ext;import check_topic_report as ck
for n in ['introduction','final']:
 p=P/f'report/chapters/{n}.tex';s=p.read_text().replace('and fourteen OFF; SCIP','and fifteen OFF; SCIP').replace('fourteen OFF for Discopt','fifteen OFF for Discopt');p.write_text(s)
p=P/'report/chapters/onoff-resource-approximation.tex';s=p.read_text().replace('\\begingroup\n','\\begingroup\n\\sloppy\n',1);p.write_text(s)
p=P/'report/results/discopt-quadratic-path-cuts.tex';s=p.read_text()
for n in ['acopf_caseactivsg70k_qcqp','autocorr_bern30-30','watercontamination0202','watercontamination0303','parabol_p']:
 s=s.replace(n.replace('_',r'\_'),r'\path{'+n+'}')
p.write_text(s)
# Results is an owned layer: update only new path bindings, retain book exactly.
m=load(P/ext.REGISTRIES[0]);sr=load(P/ext.REGISTRIES[1]);matrix=load(P/ext.REGISTRIES[2]);t=m['topics'][-1];f=t['features'][0];s=sr['features'][-1]
for layer in ext.LAYERS:s[layer+'_sha256']=sha(P/s[layer])
dump(P/ext.REGISTRIES[1],sr)
a=P/'report/data/measured-topic-extension/path-r1/acceptance.json';j=load(a);j['source_sha256']=ext.object_hash(s);j['source_dependencies']={p.relative_to(P).as_posix():sha(p) for p in sorted(ext.source_dependencies(P,t,f,ck.include_graph(P/'report','main.tex')))};dump(a,j)
matrix[-1]['root_receipt_sha256']=sha(a);dump(P/ext.REGISTRIES[2],matrix);d=load(P/ext.DESCRIPTOR);d['admissions'][-1]['acceptance']['sha256']=sha(a);dump(P/ext.DESCRIPTOR,d)
p=P/'report/tools/measured_extension.py';p.write_text(re.sub(r"TRANCHE_SHA256 = '[0-9a-f]{64}'","TRANCHE_SHA256 = '"+sha(P/ext.DESCRIPTOR)+"'",p.read_text()))
