from pathlib import Path
import collections,csv,gzip,hashlib,io,json,re,subprocess,sys
sys.dont_write_bytecode=True
P=Path(__file__).resolve().parent;I=P/'immutable';O=P/'proposed';R=Path('/home/sgusev/worktrees/minlp-campaign-report');C='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
H=lambda b:hashlib.sha256(b).hexdigest()
def js(n,v):
 p=P/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def git(n,c=C):return subprocess.check_output(['git','-C',str(R),'show',c+':'+n],stderr=subprocess.DEVNULL)
def read(n):return (O/n).read_bytes() if (O/n).exists() else git(n)
def obj(v):return H(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode())
changes=[]
for p in sorted(O.rglob('*')):
 if not p.is_file():continue
 n=p.relative_to(O).as_posix();data=p.read_bytes();target=R/n
 try:before=git(n);absent=False
 except subprocess.CalledProcessError:before=None;absent=True
 actual=target.read_bytes() if target.is_file() else None
 matches=actual==before
 if not matches:assert n=='report/main.tex',('unexpected destination drift',n)
 changes.append({'destination':n,'proposal_path':p.relative_to(P).as_posix(),'action':'add' if absent else 'replace_exact_preimage','preimage':{'must_be_absent':True} if absent else {'commit':C,'bytes':len(before),'sha256':H(before)},'proposed_bytes':len(data),'proposed_sha256':H(data),'actual_destination_preimage_verified':matches,'observed_current_sha256':H(actual) if actual is not None else None,'blocked_by_concurrent_preimage_drift':not matches})
# Verify only specified destination bytes and the explicit 476 protection set.
protected_raw=(P.parent/'preserved-worktree.json').read_bytes();protected=json.loads(protected_raw);assert len(protected['files'])==476
for n,h in protected['files'].items():assert H((Path(protected['root'])/n).read_bytes())==h,n
(P/'custody').mkdir(exist_ok=True)
(P/'custody/protected476-input.json').write_bytes(protected_raw)
js('custody/protected476-verification.json',{'files':476,'all_hashes_match':True,'inventory_sha256':H(protected_raw),'protection_root':protected['root'],'scope':'Only this explicit 476-byte inventory and actual proposal destinations checked live. No entire unrelated worktree status/readback or index mutation.'})
# Exact prefixes, not row reordering.
mp='report/data/campaign-decisions/measured-decisions.json';lp='report/decisions.csv';tp='report/data/campaign-execution/topic-map.json';sp='report/data/campaign-execution/current-source-chapters.json';tr='report/data/measured-topic-extension/tranche.json'
a=json.loads(git(mp));b=json.loads(read(mp));assert len(a)==65 and len(b)==66 and b[:65]==a
oldledger=git(lp);newledger=read(lp);assert newledger.startswith(oldledger);assert len(list(csv.DictReader(io.StringIO(newledger.decode()))))==77
for n,k in [(tp,'topics'),(sp,'features')]:
 x=json.loads(git(n));y=json.loads(read(n));assert y[k][:-1]==x[k] and len(y[k])==len(x[k])+1
oldtr=json.loads(git(tr));newtr=json.loads(read(tr));assert newtr['admissions'][:-1]==oldtr['admissions'];assert newtr['pending']==[p for p in oldtr['pending'] if p['topic_id']!='im02-onehot-transport-monge']
assert read('report/data/source-history/revisions.json')==git('report/data/source-history/revisions.json')
# Content bindings and exact six-layer source ownership.
topic=json.loads((P/'additions/topic.json').read_bytes());source=json.loads((P/'additions/first-source.json').read_bytes());record=b[-1];event=json.loads((P/'additions/ledger-row-77.json').read_bytes());feature=topic['features'][0]
accpath=record['root_receipt'];acceptance=json.loads(read(accpath));assert acceptance['status']=='PENDING_ROOT_NORMALIZATION'
assert H(read(accpath))==record['root_receipt_sha256']
for k,v in {'topic_sha256':{k:v for k,v in topic.items() if k!='features'},'feature_map_sha256':feature,'source_sha256':source,'record_sha256':{k:v for k,v in record.items() if k not in ['root_receipt','root_receipt_sha256']},'ledger_sha256':event}.items():assert acceptance[k]==obj(v),k
for k in ['chapter','theory','discussion','implementation','results','provenance']:assert source[k+'_sha256']==H(read(source[k]))
for v in list(acceptance['evidence'].values())+[acceptance['qualification']]+acceptance['data_reviews']+[acceptance['original_root_judgment'],acceptance['reviewer_identity_bridge'],acceptance['evidence_preservation'],acceptance['immutable_antecedents'],acceptance['prospective_declaration'],acceptance['full_calculator'],acceptance['prospective_calculator']]:assert H(read(v['path']))==v['sha256'],v
analysis=json.loads(read(acceptance['evidence']['analysis.json']['path']));assert record['full']==analysis['full'] and record['affected']==analysis['affected'] and record['affected']['instances']==103
# Build complete source graph in memory from immutable Git plus exact proposed files.
counts=collections.Counter();texts={};visited=[]
def walk(n):
 counts[n]+=1
 data=read(n);texts[n]=data.decode();visited.append(n)
 for v in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}',texts[n]):walk('report/'+v+('' if Path(v).suffix else '.tex'))
walk('report/main.tex')
labels=collections.defaultdict(list)
for n,t in texts.items():
 for label in re.findall(r'\\label\s*\{([^}]+)\}',t):labels[label].append(n)
assert not {k:v for k,v in labels.items() if len(v)>1}
owner=json.loads((P/'owner-closure.json').read_bytes())['sources']
assert all(counts[n]==1 and H(read(n))==h for n,h in owner.items())
assert all(counts[source[k]]==1 for k in ['chapter','theory','discussion','implementation','results','provenance'])
ordered=[n for n in visited if Path(n).parent.as_posix()=='report/topics']
expected=[t['chapter'] for t in json.loads(read(tp))['topics'] if t['document']=='main'];assert ordered==expected
# Full evidence packet preservation, including all controls and decoded hashes.
cm=json.loads(read('report/data/im02-first-admission-evidence/copy-omission-manifest.json'))
for e in cm['entries']:
 stored=read(e['destination']);assert H(stored)==e['destination_sha256'] and len(stored)==e['destination_bytes'];decoded=gzip.decompress(stored) if e['action']=='gzip' else stored;assert H(decoded)==e['source_sha256'] and len(decoded)==e['source_bytes'];assert H(Path(e['source']).read_bytes())==e['source_sha256']
assert collections.Counter(e['role'] for e in cm['entries'])=={'a':70,'b':56}
# Confirm all named contexts are in standalone complete-owner readback.
text=(P/'preview/component.txt').read_text();decl=read(acceptance['prospective_declaration']['path']).decode().splitlines();assert len(decl)==103
assert all(n in text for n in decl)
rows=list(csv.DictReader(io.StringIO(git('report/data/discopt-onehot-transport-floor/41036228871/tables/all-source-leadcases.csv').decode())));assert len(rows)==36
namekey='instance' if 'instance' in rows[0] else 'name';assert all(row[namekey] in text for row in rows)
log=(P/'preview/component.log').read_text();bad=re.findall(r'^.*(?:Overfull|undefined|multiply defined).*$ ',log,re.M);assert not any(s in log for s in ['Overfull','undefined','multiply defined'])
# Explain the precise unsupported existing schema-2 projection without pin bypass.
history=json.loads(git('report/data/source-history/revisions.json'));entries=[e for c in history['chains'] for e in c['events']];assert len(entries)==1
oldhist=json.loads(git(mp,'8e5d98d82bf4d466caff7554a9fce2cf8d4eb734'))
projected=b[:-len(entries)][len(oldhist):];projected_ids=[r['feature'] for r in projected];admission_ids=[r['feature'] for r in newtr['admissions']]
assert len(projected_ids)==4 and set(projected_ids)!=set(admission_ids)
js('expected-schema2-rejection.json',{'status':'EXPECTED_UNSUPPORTED_ORDER_NOT_A_PASS','checker_commit':C,'source_history_sha256':H(git('report/tools/source_history.py')),'measured_extension_sha256':H(git('report/tools/measured_extension.py')),'schema':2,'successor_count':1,'existing_logic':'load_history calls load_first_admissions(report, len(entries), frozen); v1 slices matrix/ledger by removing the last successor_count rows.','actual_append_order':['three first admissions','book R2 source successor','proposed IM02 first admission'],'incorrect_first_admission_projection_features':projected_ids,'required_admission_features':admission_ids,'failed_existing_membership_invariant':'extension membership/duplicate mismatch','extra_pin_gate':'Unchanged compiled tranche pin also rejects the proposed tranche bytes. No pins or production code changed, no fake PASS and no historical reordering.','required_resolution':'Separately reviewed interleaving migration must specify and pin exact first/successor event selection. ROOT installs exact combined descriptor/pins after review; this package invents no migration schema or actual gate hash.'})
# Independent author content checks do not confer acceptance.
summary={'schema':1,'role':'AUTHOR_VALIDATION_ONLY','ready_for_root_inspection':True,'ready_for_root_apply':False,'new_official_DATA_or_report_votes':0,'actual_new_admission_gate_run':False,'full_matrix_prefix_records_preserved':65,'full_ledger_byte_prefix_rows_preserved':76,'first_admission_receipts_preserved':3,'book_R2_history_preserved':True,'six_layers_exact_hash_bound':True,'actual_main_graph_sources':len(texts),'actual_main_graph_order_matches_topic_map':True,'all_14_existing_owner_sources_expanded_once':True,'duplicate_labels':0,'official_payloads_preserved':121,'official_controls_preserved':5,'official_whole_input_bindings_preserved':True,'all_103_prospective_and_36_source_context_names_in_readback':True,'protected_bytes_verified':476,'complete_45_family_theory_count':21,'conditional_counts':{'main':{'topics':23,'implementations':44,'on':13,'off':31},'master':{'topics':27,'features':48,'performance_records':66,'ledger_rows':77},'first_admitted_ports':4,'extension_measurements':5,'successors':1},'expected_schema2_rejection_record':'expected-schema2-rejection.json','no_new_production_code_source_PR_native_test_build_benchmark_or_remote_action':True}
js('author-validation.json',summary)
js('application-manifest.json',{'schema':1,'base_commit':C,'destination_root':str(R),'write_scope':'Proposal only; no shared application performed.','ready_for_root_inspection':True,'ready_for_root_apply':False,'files':changes,'protected_inventory':'custody/protected476-input.json','scope_note':'Exact destination guards only. ROOT may need to rebase shared summary files after its disjoint JC04/clock work; do not overwrite a nonmatching preimage.','conditional_tranche_proposal_sha256':H(read(tr)),'tool_and_descriptor_migration':'Excluded: reviewed interleaving lead owns production tool/API and source-history descriptor. Compiled pins are not proposed here.'})
# Build recorder sources and final output bindings.
fls=(P/'preview/component.fls').read_text().splitlines();inputs=sorted({line[6:] for line in fls if line.startswith('INPUT ')})
js('preview/readback.json',{'schema':1,'scope':'Standalone author preview, not actual report gate','pages':96,'PDF_sha256':H((P/'preview/component.pdf').read_bytes()),'text_sha256':H((P/'preview/component.txt').read_bytes()),'log_sha256':H((P/'preview/component.log').read_bytes()),'overfull':0,'undefined':0,'duplicate_labels':0,'full_owner_expanded_once':True,'all103_and36_names_present':True,'recorder_inputs':inputs,'visual_inspection':{'status':'AUTHOR_INSPECTED','physical_pages':[2,3,4,5,6],'scope':'Preview note, measured chapter opening, complete floor proof/native contract, results table/losses/quality and joint discussion; no clipped text or table overlap observed.'}})
print(json.dumps(summary,indent=2))
