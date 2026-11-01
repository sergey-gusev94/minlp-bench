from reader import *
try:
 for n in ['schema-candidate.json','schema-merged-owned-readback.json','schema-equivalence.json','twelfth-projection-preservation.json','admin.py','normalizations.py','reports.py']:
  read(P/n)
 for d in ['schema-readback','twelfth-real-loader','schema-real-loader']:
  for n in ['command.json','result.json','stdout','stderr']:read(P/'commands'/d/n)
 for p in (P/'current-whole-check-01').iterdir():
  if p.is_file():read(p)
 assert js(P/'current-whole-check-01/result.json')['exit_code']==1
 # Verify the supplied TASK and COMMON again, and all four adopted batch members plus exact reader binding as DATA ONLY.
 assert sha(read(P.parent/'TASK.md'))=='dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'
 assert sha(read(F/'ROOT-next-publication-and-intake-20261101/COMMON.md'))=='6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'
 batch=js(F/'ROOT-schema-and-twelfth-adoption-20261101/MANIFEST.json');refs(batch)
 count=manifest(F/'ROOT-legacy-layer-consumer-repair-20261101/MANIFEST.json')
 # All claimed inherited review seals retain their precise review/receipt/manifest links.
 inherited={}
 for n in ['review-schema-01','review-eleventh-final-01','review-aggregate-final-01']:
  s=js(P/n/'SEAL.json');bindings=s.get('bindings',{})
  for k,v in bindings.items():
   if isinstance(v,dict) and 'sha256' in v:bind(dict(v,path=str(P/n/k)))
  read(P/n/'MANIFEST.json');refs(s,P/n)
  inherited[n]={'seal':inputs[str(P/n/'SEAL.json')],'verified_manifest':inputs[str(P/n/'MANIFEST.json')]}
 # New advice is solely the two authorized current-status edits, preserving every other earlier advice byte.
 d=R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/source'
 old=read(d/'current-integration-standalone.tex').decode();new=read(d/'current-twelfth-standalone.tex').decode()
 first='ROOT adopted this accepted-evidence report integration. Canonical admission, normalization, pins and ledger append remain pending and require separate exact ROOT authority. Scoped review and PR receipts record publication.'
 replacement='Separate ROOT authority now adopts the exact twelfth canonical normalization and pins. The installed real loader verifies 81 matrix records, 94 ledger rows, 51 current sources and two baseline events. Earlier pending flags remain historical; scientific acceptance and outcomes are unchanged.'
 modified=old.replace(first,replacement);assert modified[:modified.index('\\paragraph{Current report integration.}')]==new[:new.index('\\paragraph{Current twelfth canonical admission.}')]
 # Publication captures must cover exactly this complete review if selected later; no automatic shared publication here.
 put('preclose-02-results.json',{'adopted_batch_members_verified':4,'repair_members_verified':count,'prior_review_seal_bindings':inherited,'advice_only_current_status_changed':True,'new_layout_pages_personally_viewed':{'actual14page_preview':[13,14],'fresh_bridge_table_preview':[1,2,3,4,5]},'layout_observation':'No clipping or overlap. Bridge fits one native A4 page; both tables retain two pages and legible changed aggregate row. This partial preview is not final-main certification. Undefined source hyperrefs are expected in its deliberately partial context.','inherited_whole_check':'actual FAIL retained, seven unchanged duplicate-label groups; not rerun or waived'})
except Exception as e:put('preclose-02-failure.json',{'error':str(e),'traceback':traceback.format_exc()});raise
finally:finish('preclose-02')
