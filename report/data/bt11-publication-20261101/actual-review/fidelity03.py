from reader import *
import re,unicodedata,difflib
pages=(O/'actual-main-layout.txt').read_text().split('\f')
def norm(t):
 t=unicodedata.normalize('NFKC',t).translate(str.maketrans({'−':'-','–':'-','—':'-','’':"'",'‘':"'",'“':'"','”':'"','→':'->'}));t=re.sub(r'\b(\w+)-\s*\n\s*(\w+)',r'\1\2',t);return re.sub(r'[^a-zA-Z0-9]','',t).lower()
body='\n'.join(re.sub(r'(?m)^\s*'+str(n-17)+r'\s*$','',pages[n-1]) for n in range(1368,1387));compact=norm(body)
c=js(O/'fresh139-table-cells.json')
for x in c['cells']:x['actual_text_match']=norm(x['original']) in compact
put('fresh139-table-cells03.json',{'count':len(c['cells']),'cells':c['cells'],'nonmatches':[x for x in c['cells'] if not x['actual_text_match']],'reason':'Remove actual main page-number footers before joining page-spanning cells; original first diagnostic preserved.'})
ps=[]
for name in ['DEVELOPMENT','HAND-TRACES','CAPTURE-CONTRACT']:
 md=(O/'source-reading'/f'{name}.md').read_text();paras=[p for p in md.split('\n\n') if not p.startswith('|')]
 for i,p in enumerate(paras):ps.append({'document':name,'paragraph':i+1,'original':p,'actual_text_match':norm(p) in compact})
put('complete-prose-actual03.json',{'paragraphs':ps,'nonmatches':[x for x in ps if not x['actual_text_match']]})
jsonchecks=[]
for name,start,end in [('semantic-bindings.json',1384,1384),('failures-refusals-limits.json',1385,1386)]:
 raw=read(R/'report/data/bt11-current-endpoint-contract'/name).decode();txt='\n'.join(re.sub(r'(?m)^\s*'+str(n-17)+r'\s*$','',pages[n-1]) for n in range(start,end+1));txt=txt[txt.index('{'):txt.rindex('}')+1];txt=re.sub(r'(?m)^\s*,→\s*','',txt)
 expected=re.sub(r'\s+','',raw);actual=re.sub(r'\s+','',txt);jsonchecks.append({'file':name,'exact_nonwhitespace_tokens':actual==expected,'transform':'Remove footer and Poppler ,→ display continuation prefix only, then whitespace; preserve all JSON punctuation/content','pages':[start,end]})
 put('json-extraction03/'+name+'.display-no-whitespace.txt',actual)
put('fresh-json-render-checks03.json',jsonchecks)
aux=(O/'derived-chapters-bt11-current-endpoint-contract.aux.txt').read_text();a=js(F/'ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-private-report/APPLICATION.json');dn=js(O/'pypdf-destinations.json')
def groups(s):
 arr=[];depth=0;start=0
 for i,ch in enumerate(s):
  if ch=='{' and (i==0 or s[i-1]!='\\'):
   if depth==0:start=i+1
   depth+=1
  elif ch=='}' and (i==0 or s[i-1]!='\\'):
   depth-=1
   if depth==0:arr.append(s[start:i])
 return arr
labs=[]
for lab in a['unique_new_labels']:
 line=next(l for l in aux.splitlines() if l.startswith('\\newlabel{'+lab+'}'));outer=groups(line[len('\\newlabel'):]);fields=groups(outer[1]);labs.append({'label':lab,'counter':fields[0],'printed_page':int(fields[1]),'destination':fields[3],'physical_page':dn.get(fields[3]),'hypertarget_direct_page':dn.get(lab)})
put('58-labels-actual03.json',labs)
print('CELLS NONMATCHES',[x['original'][:100] for x in c['cells'] if not x['actual_text_match']]);print('PROSE NONMATCHES',[(x['document'],x['paragraph'],x['original'][:300]) for x in ps if not x['actual_text_match']]);print('JSON',jsonchecks);print('LABELS',len(labs),'missing',[x for x in labs if not x['physical_page']])
