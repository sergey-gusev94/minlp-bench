"""Render only the actual pages affected by this integration."""
from pathlib import Path
import hashlib
import json
import subprocess

O = Path(__file__).resolve().parent
PDF = O.parent / 'build-r1/main.pdf'
expected = '39e8ea9abec0670f7543930db517bbbe1c13d689bfe56e5b48b1cdb7b1100ecb'
assert hashlib.sha256(PDF.read_bytes()).hexdigest() == expected
pages = [2, 7, 9, 10, 66, 67, 68, 74, 419, 448, 449, 450,
         817, 818, 819, 1147, 1148, 1149, 1150]
(O / 'render').mkdir(exist_ok=True)
(O / 'text').mkdir(exist_ok=True)
roles = {
  2: 'TOC: new ROOT diagnostic section', 7: 'TOC: development summary pagination',
  9: 'TOC: new cheap-quadratic section', 10: 'TOC: new affine follow-up section',
  66: 'affected ROOT adoption context, beginning',
  67: 'corrected old Discopt-hold context and new ROOT addendum, beginning',
  68: 'ROOT addendum, limits/counts and current review policy',
  74: 'affected feature overview and source-specific recommendations',
  419: 'global counts and unchanged recommendation summary consistency',
  448: 'affected development summary, beginning',
  449: 'new native/continuity and cheap-cut summary references',
  450: 'development-summary boundary and unchanged inventory',
  817: 'cheap-quadratic native scientific component, beginning',
  818: 'cheap-quadratic native scientific component, middle',
  819: 'cheap-quadratic native scientific component and custody, end',
  1147: 'new affine wrapper and scientific component, beginning; old table tail not re-reviewed',
  1148: 'affine diagnostic: mechanism/table/observation authority',
  1149: 'affine diagnostic: continuity/provenance/accounting/contracts',
  1150: 'affine diagnostic: contract/release/custody, end',
}
records = []
for page in pages:
    target = O / 'text' / f'page-{page}.txt'
    subprocess.run(['pdftotext', '-f', str(page), '-l', str(page), '-layout', str(PDF), str(target)], check=True)
    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '100',
                    '-singlefile', '-png', str(PDF), str(O / 'render' / f'page-{page}')],
                   check=True, capture_output=True)
    records.append({'physical_page': page, 'printed_page': str(page - 12) if page > 12 else 'front matter',
                    'role': roles[page], 'text': str(target.relative_to(O)),
                    'render': f'render/page-{page}.png', 'personally_text_read': False,
                    'personally_visually_inspected': False})
(O / 'coverage.json').write_text(json.dumps({'scope': 'changed and affected content only',
    'pdf': str(PDF), 'pdf_sha256': expected, 'pdf_pages': 1660,
    'selected_pages': records,
    'unchanged_old_chapters_and_old_result_tables_re_reviewed': False}, indent=2) + '\n')
print(json.dumps({'rendered_selected_pages': len(records), 'pages': pages, 'pdf_sha256': expected}))
