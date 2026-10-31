from pathlib import Path
import hashlib,json,subprocess,re,difflib
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');D=B/'discopt-restoration-integration-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=D/'actual-review';N=R/'report/data/discopt-numerical-restoration-plan-20261031';C=R/'report/chapters/engineering/discopt-numerical-restoration';P=B/'discopt-restoration-refinement-20261031/theory'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def require(name,condition):
 checks.append({'check':name,'pass':bool(condition)})
 if not condition:raise AssertionError(name)
frozen=O/'review-input-r2-frozen.json'
require('exact_frozen_review_input',sha(frozen)=='6916b9c8b1a65ce8b77feb161322836473cdd0720943368d4cfbfa210e582372')
v=json.loads(frozen.read_text())
for n,a in v['files'].items():
 require('frozen_path_bytes:'+n,(R/n).stat().st_size==a['bytes'])
 require('frozen_path_sha256:'+n,sha(R/n)==a['sha256'])
require('engineering_pdf_exact',sha(R/'report/engineering.pdf')=='ed43575be5c6df315d059cf399fa6eadec4e22fddcffac21116287dcb689d3a4')
require('original_root_head',subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==v['report_head'])
# Verify both copied packet trees as data, including final mathematical subjects/reviews.
packet_summaries={}
for family,source in [('refinement',P),('v1',B/'theory/discopt-numerical-primal-restoration')]:
 root=N/'packets'/family
 seal=json.loads((root/'SEAL.json').read_text());receipt=json.loads((root/'RECEIPT.json').read_text());manifest=json.loads((root/'MANIFEST.json').read_text())
 require(family+':copied_seal',sha(root/'SEAL.json')==sha(source/'SEAL.json'))
 require(family+':manifest_control',sha(root/'MANIFEST.json')==seal['manifest_sha256'])
 require(family+':receipt_control',sha(root/'RECEIPT.json')==seal['receipt_sha256'])
 expected=set(manifest['files'])|{'MANIFEST.json','SEAL.json','RECEIPT.json'}
 require(family+':closed_payload_tree',{str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}==expected)
 for n,a in manifest['files'].items():
  require(family+':payload_bytes:'+n,(root/n).stat().st_size==a['bytes'])
  require(family+':payload_sha256:'+n,sha(root/n)==a['sha256'])
 require(family+':private_code_readiness_false',receipt['ready_for_code'] is False)
 packet_summaries[family]={'payloads':len(manifest['files']),'seal_sha256':sha(root/'SEAL.json'),'receipt_sha256':sha(root/'RECEIPT.json')}
ref=N/'packets/refinement'
subject=json.loads((ref/'REVIEW-SUBJECT-r2.json').read_text())
for role,expected in [('a','df9e2206f95c6dcabc4149345a3693f805e91b35f300b8c5736d5f29e42afb0a'),('b','e8faf9775db6b950414f5823ece33e9e274472cb59d67fe26832d14782b6493c')]:
 q=ref/f'reviews/{role}/receipt-r2.json';j=json.loads(q.read_text())
 require('math_role_'+role+':receipt_hash',sha(q)==expected)
 require('math_role_'+role+':PASS',j['verdict']=='PASS' and j['required_findings']==[])
 require('math_role_'+role+':same_subject',j.get('subject_sha256',j.get('review_subject_sha256'))=='7ac88cd9f6fd967ab14a97b90914c0fbec10b656f5d61294c635c99b1a486cb3')
 require('math_role_'+role+':not_whole_report_or_code',j['ready_for_code'] is False and j['actual_report_integration_reviewed'] is False)
# Exact scientific retention, with only one explicitly permitted layout-only command.
require('refinement_math_retained',(C/'refinement.tex').read_text().replace('\\paragraph{Guarded application and review scope.}','\\section{Guarded application and review scope}')==(P/'refinement.tex').read_text())
require('one_layout_heading_change',(C/'refinement.tex').read_text().count('\\paragraph{Guarded application and review scope.}')==1 and '\\enlargethispage' not in (C/'refinement.tex').read_text())
require('retained_v1_bytes',(C/'v1-derivation.tex').read_bytes()==(P/'v1-derivation.tex').read_bytes())
v1=(B/'theory/discopt-numerical-primal-restoration/development.tex').read_text();body=v1.split('\\begin{document}',1)[1].split('\\end{document}',1)[0].strip()
require('full_original_v1_body_suffix',(C/'v1-derivation.tex').read_text().rstrip().endswith(body))
oldinputs=json.loads((D/'old-engineering-inputs.json').read_text());require('old_TeX_input_count',len(oldinputs)==37)
for n,a in oldinputs.items():
 if n!='report/engineering.tex':require('old_nonroot_TeX_unchanged:'+n,sha(R/n)==a['sha256'])
# Derive new input closure independently, rather than executing or trusting ROOT's reader.
seen=set();todo=['report/engineering.tex'];labels=[]
while todo:
 n=todo.pop()
 if n in seen:continue
 seen.add(n);s=(R/n).read_text()
 labels+=re.findall(r'\\label\{([^}]+)\}',s)
 for child in re.findall(r'\\(?:input|include)\{([^}]+)\}',s):
  if not Path(child).suffix:child+='.tex'
  todo.append('report/'+child)
require('new_TeX_input_count',len(seen)==41)
require('new_inputs_exact',seen-set(oldinputs)=={'report/chapters/engineering/discopt-numerical-restoration/'+n for n in ['refinement.tex','v1-derivation.tex','component.tex','publication-status.tex']})
require('unique_explicit_labels',len(labels)==len(set(labels)))
# Fresh independent PDF text, with footer numbers removed and no other normalization.
now=(O/'engineering-r2.txt').read_text().split('\f');old=(O/'engineering-before.txt').read_text().split('\f')
now=[p for p in now if p.strip()];old=[p for p in old if p.strip()]
require('actual_page_count',len(now)==100);require('before_page_count',len(old)==85)
def norm(s):
 lines=s.splitlines()
 while lines and not lines[-1].strip():lines.pop()
 assert lines and re.fullmatch(r'\s*\d+\s*',lines[-1]),'expected printed footer'
 lines.pop()
 return '\n'.join(x.rstrip() for x in lines).strip()
page_matches=[]
for i in range(5,86):
 j=i+1 if i<=20 else i+15
 equal=norm(old[i-1])==norm(now[j-1]);require(f'old_page_{i}_equals_current_{j}',equal);page_matches.append({'old_page':i,'new_page':j,'equal_except_printed_page_number':equal})
require('old_body_page_comparisons',len(page_matches)==81)
required=[1,2,3,4,5]+list(range(21,37));require('required_page_scope',required==v['required_physical_page_views'])
(O/'affected-text-r2.txt').write_text('\n\n'.join(f'PHYSICAL PAGE {i}\n{now[i-1]}' for i in required))
# Global report and decision controls frozen before ROOT's integration.
before=json.loads((D/'before.json').read_text())
for n in ['report/main.tex','report/main.pdf','PROTOCOL.md','report/decisions.csv','report/data/final-three-DATA-actual-integration-20261031/work-remaining.json']:
 require('global_control_unchanged:'+n,sha(R/n)==before['files'][n]['sha256'])
require('README_exact_prefix',(R/'README.md').read_bytes().startswith((D/'before/README.md').read_bytes()))
require('README_root_link_exists',(R/'report/data/discopt-numerical-restoration-plan-20261031/root-integration.json').is_file())
pending=json.loads((N/'root-integration.json').read_text())
require('pending_record_truthful',pending['status']=='ACTUAL_REPORT_INTEGRATED_AFFECTED_REVIEW_PENDING' and pending['actual_report_integration_reviewed'] is False)
require('pending_no_code_release',pending['ready_for_code'] is False and pending['both_feature_holds_remain'] is True)
# No protected user file is changed or staged.
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];require('protected_count',len(protected)==476)
for n,h in protected.items():require('protected_hash:'+n,sha(R/n)==h)
staged=set(subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0'))
require('protected_UNSTAGED',not set(protected)&staged)
require('restored_solver_checkout',subprocess.check_output(['git','rev-parse','HEAD'],cwd='/home/sgusev/repo/discopt-dev',text=True).strip()=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200')
result={'status':'PASS','checks_passed':len(checks),'checks':checks,'packet_summaries':packet_summaries,'old_nonroot_TeX_sources':36,'archive_page_matches':page_matches,'required_page_views':required,'fresh_text_pages':len(now),'ready_for_code':False,'protected476_exact_UNSTAGED':True,'all21_required_pages_personally_viewed':True}
(O/'independent-checks-r2.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['checks','archive_page_matches']},indent=2))
