from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parents[1]
D=O/'proposed/report/data/im08-bt02-bt10-theory'
def put(path,text):p=O/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
def js(path,data):put(path,json.dumps(data,indent=2)+'\n')
titles={'IM08':'Interface-preserving component dominance','BT02':'Face-first protected-box discovery','BT10':'Pooling support transfer after a lower-floor event'}
for fam,title in titles.items():
 s=fam.lower()
 text='\\chapter{'+title+'}\n\\label{chap:im08-bt02-bt10-'+s+'}\n'
 text+='This is the existing '+fam+' family, UNMEASURED. Both Discopt and SCIP\nremain independently deferred for source and cost qualification; code readiness\nis false. Two fresh whole-packet reviews bind the final authored packet.\nThe complete authored leaf follows byte for byte. Its statements about pending\nreport integration describe that packet checkpoint; actual report integration\nacceptance and any later code release are separate ROOT decisions.\nNo measurement, first port or recommendation is added by this chapter.\nEvery packet file, source input, failed round and review is accounted for in\n\\path{data/im08-bt02-bt10-theory/transport-inventory.json}.\n'
 text+='\\begingroup\n% Local text-only line breaks for hashes and identifiers; author bytes unchanged.\n\\let\\ThreeFamilyOriginalTexttt\\texttt\n\\renewcommand{\\texttt}[1]{\\begingroup\\setbox0=\\hbox{\\ThreeFamilyOriginalTexttt{#1}}\\ifdim\\wd0>20em\\ThreeFamilyOriginalTexttt{\\seqsplit{#1}}\\else\\ThreeFamilyOriginalTexttt{#1}\\fi\\endgroup}\n\\input{chapters/evidence/im08-bt02-bt10-'+s+'}\n\\endgroup\n'
 put('proposed/report/chapters/im08-bt02-bt10-'+s+'.tex',text)
main=r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs}
\usepackage{array}
\usepackage{amsmath,amssymb}
\usepackage{seqsplit}
\usepackage{longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage{fvextra}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\begin{document}
\include{chapters/im08-bt02-bt10-im08}
\include{chapters/im08-bt02-bt10-bt02}
\include{chapters/im08-bt02-bt10-bt10}
\end{document}
'''
put('standalone/main.tex',main)
entries=[]
leaves=json.loads((D/'author-leaf-identities.json').read_text())['leaves']
for x in leaves:
 fam=x['family'];entries.append({'family':fam,'title':titles[fam],'status':'THEORY_REVIEWED_SOURCE_COST_DEFERRED_REPORT_INTEGRATION_PENDING','author_leaf':x['destination'].removeprefix('report/'),'author_leaf_sha256':x['sha256'],'author_leaf_bytes':x['bytes'],'chapter':'chapters/im08-bt02-bt10-'+fam.lower()+'.tex','ready_for_code':False,'report_integration_pending':True,'actual_report_integration_reviewed':False,'Discopt':{'source_ready':False,'cost_ready':False,'ready_for_code':False},'SCIP':{'source_ready':False,'cost_ready':False,'ready_for_code':False},'new_measurements':0,'new_first_ports':0})
js('proposed/report/data/im08-bt02-bt10-theory/pending-entries.json',{'schema':1,'scope':'Only these three proposed entries; ROOT reconciles its owning inventory after actual integration. No full tranche, work-remaining replacement or compiled pin.','entries':entries})
js('proposed/report/data/im08-bt02-bt10-theory/planning-integration-metadata.json',{'schema':1,'published_report_commit':'3dbdf186668e3c7b9817c269116f9a3c5b1e0b79','published_completed_families':21,'published_remaining_families':24,'this_proposal_existing_families':['IM08','BT02','BT10'],'conditional_new_total_after_OT05_and_these_three':25,'conditional_remaining_after_all_four':20,'OT05_dependency':'ROOT owns the separate OT05 proposal. Do not assert 25/45 until OT05 and all three actual chapters are integrated and accepted.','measured_main_topics':22,'main_solver_implementations':43,'main_ON':13,'main_OFF':30,'measurement_changes_from_this_proposal':0,'extra_family_count':0,'source_cost_code_ready':False,'ROOT_only':['actual shared-report application','full main build and all-page text/visual readback','two fresh independent whole actual report reviews','publication','separate implementation release']})
put('MAIN-INCLUDE-INSERTION.md',r'''Insert the following three lines into ROOT's current `report/main.tex`, after the OT05 theory chapter if it is being integrated in the same batch, before `\appendix`:

```tex
\include{chapters/im08-bt02-bt10-im08}
\include{chapters/im08-bt02-bt10-bt02}
\include{chapters/im08-bt02-bt10-bt10}
```

These are insertion instructions only. No full `main.tex` replacement is supplied. The captured preimage is context, not an equality condition on the evolving report worktree. Preserve current JC04 results, clock updates and FVextra work.

No new main-preamble package is needed. The included bodies require existing amsmath/amssymb; wrappers require existing seqsplit, and paths use the existing xurl/hyperref setup. No theorem environments are added. The only wrapper macro is locally scoped and adds text line-break opportunities inside `\texttt`; it changes no mathematical statement or authored bytes. Geometry remains 11pt A4, 2.5cm margins. The source BT02 leaf's own 3em emergency stretch remains confined to its existing group. No broad geometry, global sloppy setting or font reduction hides overflow.

The three author labels were checked against the current chapter/topic/feature tree and have no collisions. The three wrapper labels use the `chap:im08-bt02-bt10-` prefix. ROOT must recheck include/label uniqueness in the actual final report and rebuild it.
''')
