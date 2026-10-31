"""Targeted reach-screen parser checks, snapshots and explicit negative cases."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,sys
from source_screen import parse,qualify,Refuse,BASE,ROOT

def main():
    txt=(BASE/'fixtures/direct-pair.nl').read_text();m=parse(txt);q=qualify(m)
    assert q['a']==[1,1] and q['caps']==[Q(1,4),1] and q['B']==q['d']==1
    objective={(kind,i):v for kind,i,v in q['objective']}
    assert q['sense']==1 and objective[('const',0)]==7 and objective[('x',0)]==Q(float('.1'))!=Q(1,10)
    serialized=json.loads(json.dumps(q,default=str))
    assert serialized['objective']==[['const',0,'7'],['x',0,str(Q(float('.1')))]]
    assert serialized['caps']==['1/4','1'] and serialized['sense']==1
    cases=[('shift',txt.replace('0 0 .25','0 1 .25')),('hidden logical',txt+'L0\nn1\n'),('wrong resource',txt.replace('0 1\n1 1\nG','0 1.0000000000000002\n1 1\nG')),('wrong exponent',txt.replace('n.5\n','n.6\n')),('defined expressions',txt.replace('0 0 0 0 0\nb','1 0 0 0 0\nb'))]
    results=[]
    for name,s in cases:
        try:qualify(parse(s))
        except (ValueError,IndexError) as e:results.append({'case':name,'outcome':'REFUSED','reason':str(e)})
        else:raise AssertionError(name)
    old=json.loads((BASE/'evidence/source-screen-r1.json').read_text());snap=[]
    for r in old['records']:
        if 'parsed' not in r:continue
        p=ROOT/r['file'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256']
        dest=BASE/'sources/official';dest.mkdir(exist_ok=True);assert (dest/p.name).read_bytes()==b
        model=parse(b.decode('ascii'));obj={'file':p.name,'sha256':r['sha256'],'data':model,'disposition':r['disposition'],'authority':'complete bounded parse; grammar refused; NOT an admitted source'}
        assert json.loads((dest/(p.stem+'.json')).read_text())==json.loads(json.dumps(obj,default=str));snap.append({'file':p.name,'sha256':r['sha256'],'canonical':str((dest/(p.stem+'.json')).relative_to(BASE)),'disposition':r['disposition']})
    result={'status':'PASS','synthetic_complete_fixture':'fixtures/direct-pair.nl','exact_stored_tenth':str(Q(float('.1'))),'positive_qualification_JSON_roundtrip':'PASS','synthetic_refusals':results,'official_parsed_snapshots':snap,'qualified_official_sources':0,'native_runs':0}
    Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n');print('PASS: one synthetic complete grammar; five negative cases; '+str(len(snap))+' refused official full parses preserved')
if __name__=='__main__':main()
