import pathlib,json
O=pathlib.Path.cwd();P=O.parent
for n in ['review-bt11-01','review-dc07-01']:
 p=P/n/'review.md';s=p.read_text();print('FILE',p,'CHARS',len(s));print(s)
