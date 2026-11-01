from common_reader import *
import re,xml.etree.ElementTree as ET
from collections import Counter
ns={'x':'http://www.w3.org/1999/xhtml'}
def pages(n):return ET.fromstring(re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',read(D/n).decode())).findall('.//x:page',ns)
a=pages('actual-bbox.html');b=pages('original-bbox.html');results=[]
for i in range(15):
 wa=a[i].findall('.//x:word',ns);wb=b[i].findall('.//x:word',ns);ca=Counter(x.text for x in wa);cb=Counter(x.text for x in wb)
 # Sort by text and horizontal coordinates to remove extractor traversal ordering differences.
 order=lambda w:(w.text or '',float(w.attrib['xMin']),float(w.attrib['xMax']))
 sa=sorted(wa,key=order);sb=sorted(wb,key=order)
 results.append({'page':i+1,'text_multiset_equal':ca==cb,'only_imported':dict(ca-cb),'only_original':dict(cb-ca),'max_sorted_x_difference':max(abs(float(x.attrib[k])-float(y.attrib[k]))for x,y in zip(sa,sb)for k in ['xMin','xMax'])if ca==cb else None})
save('extraction-order-diagnostic.json',results);print(json.dumps(results))
