from reader import *
import re
pages=(O/'actual-main-layout.txt').read_text().split('\f')
for i,p in enumerate(pages):
 if ('47' in p and any(t in p.lower() for t in ['recommendation','selected','current campaign','actual source'])) or ('current' in p.lower() and ('thirteenth' in p.lower() or '85/' in p)):
  print(i+1,p[:200].replace('\n',' '))
for p in sorted(P.glob('review-*/review.md')):
 if p.parent==O:continue
 d=read(p,'accepted prior actual affected review').decode();put('prior-reviews/'+p.parent.name+'.md',d)
 print('REVIEW',p.parent.name,len(d),d[:190].replace('\n',' '));print('DEFERRED',' | '.join(x for x in d.splitlines() if any(w in x.lower() for w in ['defer','final main','full main','whole main','2246','pending actual','request_changes','pass_affected']))[:1600])
for name in ['semantic-bindings.json','failures-refusals-limits.json','originals/review-a/review.md','originals/review-b/review.md','originals/instructions/ROOT-BT11-contract-adoption.json']:
 d=read(R/'report/data/bt11-current-endpoint-contract'/name).decode();put('bound-reading/'+name.replace('/','--'),d)
 print('BT11 RECORD',name);print(d)
