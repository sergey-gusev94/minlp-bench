import pathlib,json,re,hashlib
O=pathlib.Path.cwd();P=O.parent;B=P/'final-main-build-07';review=(O/'review.md').read_text();rec=json.loads((O/'receipt.json').read_text());assert rec['verdict']=='PASS' and rec['full_assigned_actual_scope_completed'] and not rec['required_content_corrections']
for target in re.findall(r'\]\(([^)]+)\)',review):assert (O/target).is_file(),target
old=P/'final-main-build-06/pass-03/main.log';assert old.is_file();a=old.read_text();b=(B/'pass-03/main.log').read_text()
for typ in ['Overfull','Underfull']:
 x=re.findall(typ+r' \\hbox[^\n]*',a);y=re.findall(typ+r' \\hbox[^\n]*',b);assert x==y,(typ,len(x),len(y))
assert len(json.loads((O/'visual-page-receipts.json').read_text())['viewed_pages'])==192
scope=json.loads((O/'navigation-final-classification.json').read_text());assert len(scope['complete_page_delta'])==122
prelude=(pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report/report/main.tex').read_text().split('\\begin{document}')[0]).encode();assert hashlib.sha256(prelude).hexdigest()=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
(O/'preseal-check.json').write_text(json.dumps({'review_relative_evidence_links_exist':True,'warning_lists_fresh_exact_prior_build':True,'new_preamble_unchanged':True,'complete_visual_pages':192,'all_old_body_delta_pages':122,'review_sha256':hashlib.sha256(review.encode()).hexdigest(),'receipt_sha256':hashlib.sha256((O/'receipt.json').read_bytes()).hexdigest(),'closure_next':'fresh standalone sealer; no R write or publication'},indent=2)+'\n')
print('Review evidence links, exact prior warning lists, preamble,192 visual pages and122 changed old-body pages verified.')
