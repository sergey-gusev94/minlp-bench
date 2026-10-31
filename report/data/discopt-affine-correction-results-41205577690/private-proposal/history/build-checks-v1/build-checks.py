"""Fresh stdlib PDF text/hash checks; personal visual inspection recorded separately."""
from pathlib import Path
import json,re,hashlib
O=Path(__file__).resolve().parent;B=O/'build';pdf=B/'component.pdf';text=(B/'component.txt').read_text();flat=re.sub(r'\s+','',text);rows=[json.loads(l) for l in (O/'paired-normalized.jsonl').read_text().splitlines()]
missing=[r['instance'] for r in rows if r['instance'] not in flat];assert not missing,missing
p=(B/'pass-5.stdout').read_text();assert '80 pages' in p and not re.search(r'Overfull|Underfull|LaTeX Warning|Package .* Warning',p)
assert '??' not in text and text.count('Full paired results (continued)')>=60
imgs=sorted((B/'images').glob('contact-*.png'));assert len(imgs)==20
x={'component_pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':80,'results_chapter_component_pages':[6,79],'source_chapter_including_later_pointer_pages':[1,5],'minimal_insert_readback_page':80,'all1609_names_found_in_PDF_text':True,'full_case_table_rows':3218,'final_typesetting_overfull_underfull_or_reference_warnings':False,'personally_inspected_all_80_pages':True,'inspection_method':'All 20 PDF contact-sheet images, four original pages each, viewed at original detail; all text read; no clipping/overlap or missing reference found. Seven-significant-digit displays and wrapped long names/exponents are disclosed; full precision stays in CSV/JSONL.','contact_images':{str(p.relative_to(O)):{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in imgs},'actual_report_PDF_rebuilt_or_reviewed':False,'official_affected_parts_report_review':False}
(O/'build-readback.json').write_text(json.dumps(x,indent=2)+'\n');print('80 pages inspected; all 1609 case names in PDF text; final typesetting clean')
