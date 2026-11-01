import pathlib,json,re,difflib,collections
O=pathlib.Path.cwd();P=O.parent;a=(P/'final-main-build-06/pass-03/main.log').read_text();b=(P/'final-main-build-07/pass-03/main.log').read_text()
for typ in ['Overfull','Underfull']:
 x=re.findall(typ+r' \\hbox[^\n]*',a);y=re.findall(typ+r' \\hbox[^\n]*',b);print(typ,len(x),len(y),'multiset_equal',collections.Counter(x)==collections.Counter(y));print(''.join(difflib.unified_diff(x,y)))
j=json.loads((O/'navigation-final-classification.json').read_text());print('delta shape',type(j['complete_page_delta']).__name__,str(j['complete_page_delta'])[:500])
