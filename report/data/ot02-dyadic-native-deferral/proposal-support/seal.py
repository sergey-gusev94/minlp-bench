"""Seal proposal controls; only this private directory is writable."""
from pathlib import Path
import hashlib,json
O=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D='report/data/ot02-dyadic-native-deferral'
CHAPTER='report/chapters/scip-ot02-native-deferral.tex'
SELF=['application-manifest.json','support-publication.json','packet-manifest.json','ready.json']
def sha(b):return hashlib.sha256(b).hexdigest()
def putj(f,x):(O/f).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def info(p):
    b=p.read_bytes();return {'sha256':sha(b),'bytes':len(b)}
def main():
    # All proposal support is public, including logs, previews and preparation
    # scripts. Only hash-cycle controls are explicitly self-excluded from their
    # own digest lists; ROOT publishes them verbatim too.
    support={str(p.relative_to(O)):dict(info(p),destination=D+'/proposal-support/'+str(p.relative_to(O)))
       for p in O.rglob('*') if p.is_file() and 'apply'!=p.relative_to(O).parts[0] and str(p.relative_to(O)) not in SELF}
    selfrows=[{'source':f,'destination':D+'/proposal-support/'+f,
      'reason':'Administrative hash-cycle control; excluded from its own recursive digest list and published verbatim. Its nonrecursive bindings are explicit.'} for f in SELF]
    apply={str(p.relative_to(O/'apply')):info(p) for p in (O/'apply').rglob('*') if p.is_file()}
    pre=json.loads((O/'preimages.json').read_bytes())
    proposed=sorted((set(apply)-{CHAPTER})|{e['destination'] for e in support.values()}|{e['destination'] for e in selfrows})
    for f in proposed:assert not (R/f).exists(),f
    pre['proposed_new_paths_absent_at_capture']=proposed;putj('preimages.json',pre)
    # preimages is itself public support; refresh its final digest after its list.
    support['preimages.json'].update(info(O/'preimages.json'))
    putj('support-publication.json',{'schema':1,'scope':'Complete public support; publish every listed support file and all self-excluded controls verbatim.',
      'files':support,'self_exclusions':selfrows,'private_unpublished_support':[]})
    putj('application-manifest.json',{'schema':1,'status':'PRIVATE_PROPOSAL_READY_FOR_ROOT_INSPECTION',
      'published_checkpoint':'3dbdf186668e3c7b9817c269116f9a3c5b1e0b79',
      'actual_report_gate_sha256':'ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598',
      'apply_files':apply,'support_publication':support,'self_excluded_controls_published_verbatim':selfrows,
      'owning_chapter_preimage':pre['owning_chapter'],'proposed_new_paths_absent_count':len(proposed),
      'ready_for_root_inspection':True,'actual_integration_reviewed':False,
      'no_code_DATA_experiment_dispatch_merge_default_release':True,
      'no_whole_worktree_status_equality_requirement':True})
    allfiles={str(p.relative_to(O)):info(p) for p in O.rglob('*') if p.is_file() and str(p.relative_to(O)) not in ['packet-manifest.json','ready.json']}
    putj('packet-manifest.json',{'schema':1,'files':allfiles,
      'self_exclusions':['packet-manifest.json','ready.json'],
      'scope':'All proposal/apply/public support bytes except this manifest and its final ready seal. Original payload/review self-exclusions are separately preserved.'})
    validation=json.loads((O/'support/component-validation.json').read_bytes())
    putj('ready.json',{'schema':1,'status':'PRIVATE_PROPOSAL_READY_FOR_ROOT_INSPECTION',
      'ready_for_root_inspection':True,'actual_integration_reviewed':False,
      'application_manifest_sha256':sha((O/'application-manifest.json').read_bytes()),
      'packet_manifest_sha256':sha((O/'packet-manifest.json').read_bytes()),
      'support_publication_sha256':sha((O/'support-publication.json').read_bytes()),
      'original_ready_status':'PASS_REVIEWED_DEFERRAL_NO_PR','original_payload_files':59,'original_packet_files_with_controls_and_reviews':89,
      'original_payload_manifest_sha256':'ed2aa92572fb230c86ca4ee4f5750255e89050525b99bcc3a084c440b270842d',
      'author_leaf_sha256':'183efceb856c977ef6fdb5983e9e477c6e880f1f93c722632836d97bfe319d58',
      'standalone_pdf_sha256':validation['pdf_sha256'],'standalone_pages':validation['physical_pages'],
      'old_941_packet_identities_preserved':True,'protected_local_files_unchanged':476,
      'code':False,'DATA_accepted':False,'experiment_released':False,'qualified_for_dispatch':False,
      'production_source_recognizer_qualified':False,'legal_bound_consumer_qualified':False,
      'candidate_OFF_qualified':False,'default_route_ON_activation_qualified':False,'speed_measured':False,
      'PR':None,'merge_default_baseline_release':False,'native_scientific_checker_test_build_benchmark_reruns':0,
      'ROOT_only_remaining_steps':['actual apply','actual whole-report build/readback','two fresh independent whole-actual-report reviews','publication','separate decision on any future source/cost/consumer release']})
    print(json.dumps({'status':'SEALED','apply_files':len(apply),'support_files':len(support),'self_excluded_controls':len(SELF),
      'application_manifest_sha256':sha((O/'application-manifest.json').read_bytes()),
      'ready_sha256':sha((O/'ready.json').read_bytes()),'pdf_sha256':validation['pdf_sha256']},indent=2))
if __name__=='__main__':main()
