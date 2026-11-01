from reader import *
import collections
# Final consistency checks use only this review's retained evidence; no subject or external mutation.
def ownjs(name):return json.loads((O/name).read_bytes())
assert ownjs('receipt.json')['verdict']=='PASS'
assert ownjs('subject-authentication.json')['owned_equal']
assert ownjs('bound-integrity.json')['failures']==[]
assert ownjs('core-report-guards03.json')['failures']==[]
assert ownjs('fresh139-table-cells03.json')['count']==139 and ownjs('fresh139-table-cells03.json')['nonmatches']==[]
assert ownjs('complete-prose-actual03.json')['nonmatches']==[]
assert all(x['exact_nonwhitespace_tokens'] for x in ownjs('fresh-json-render-checks03.json'))
assert len(ownjs('58-labels-actual03.json'))==58 and all(x['physical_page'] for x in ownjs('58-labels-actual03.json'))
assert len(ownjs('fresh21-trace-heading-pages.json'))==21 and all(len(x['actual_heading_pages'])==1 for x in ownjs('fresh21-trace-heading-pages.json'))
assert ownjs('fresh-88-original-forms.json')['count']==88
assert all(x['all_required_equal'] for x in ownjs('fresh88-font-contract03.json')['pages'])
assert ownjs('actual-navigation.json')['invalid_internal']==[] and ownjs('actual-navigation.json')['invalid_outlines']==[]
assert ownjs('local-navigation-classification.json')['new_missing_local_URI_actions']==[]
assert ownjs('following-DC02-context.json')['text_equal_ignoring_page_and_chapter_counters']
assert ownjs('fresh-actual-source-graph.json')['same_as_build_paths'] and ownjs('fresh-actual-source-graph.json')['same_as_build_duplicates']
assert all(x['all_match'] for x in ownjs('three-pass-aux-input-chain.json'))
assert ownjs('page-specific-visual-receipts.json')['reviewed_pages']==86
assert ownjs('INPUT_MANIFEST.json')['terminal_rehash_failures']==[]
assert ownjs('terminal-guards.json')['all_frozen_subject_files_exact']
# This script and all previous outputs are included; the terminal manifest and seal exclude themselves.
files=[];dirs=[]
for p in sorted(O.rglob('*')):
 safe(p)
 assert not p.is_symlink(),p
 if p.is_dir():dirs.append(str(p.relative_to(O)));continue
 assert p.is_file(),p
 assert p.name not in ['MANIFEST.json','SEAL.json'] or p.parent!=O,('terminal file already exists',p)
 data=p.read_bytes();files.append({'path':str(p.relative_to(O)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
put('MANIFEST.json',{'schema':1,'root':str(O),'verdict':'PASS','complete_assigned_actual_scope':True,'files':files,'payload_files':len(files),'payload_bytes':sum(x['bytes'] for x in files),'directories':dirs,'excluded':['MANIFEST.json','SEAL.json'],'rule':'Exhaustive regular output inventory before terminal files; SEAL binds MANIFEST. No self-hash cycle. All failed attempts and generated images retained.'})
manifest=(O/'MANIFEST.json').read_bytes()
# Recheck all payloads before the last write.
for x in files:
 data=(O/x['path']).read_bytes();assert len(data)==x['bytes'] and hashlib.sha256(data).hexdigest()==x['sha256']
put('SEAL.json',{'schema':1,'status':'SEALED_COMPLETE_ASSIGNED_ACTUAL_AFFECTED_REVIEW','verdict':'PASS','required_findings':[],'historical_objections_unwaived':True,'manifest':{'path':str(O/'MANIFEST.json'),'bytes':len(manifest),'sha256':hashlib.sha256(manifest).hexdigest()},'review':{'path':str(O/'review.md'),'sha256':hashlib.sha256((O/'review.md').read_bytes()).hexdigest()},'receipt':{'path':str(O/'receipt.json'),'sha256':hashlib.sha256((O/'receipt.json').read_bytes()).hexdigest()},'payload_files':len(files),'payload_bytes':sum(x['bytes'] for x in files),'cycle_free':'SEAL -> MANIFEST -> payloads; neither terminal file hashes itself. No further file write follows this seal.','R_read_only':True,'publication_owner':'Parent only','stop':'Stop sealed; no repair, child, external message, PR or watch.'})
print('SEALED',len(files),'payloads; MANIFEST SHA256',hashlib.sha256(manifest).hexdigest())
