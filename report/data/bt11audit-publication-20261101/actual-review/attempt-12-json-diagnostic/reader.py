import pathlib,re,unicodedata
O=pathlib.Path.cwd();s=(O/'actual-audit-layout.txt').read_text();a=s.index('"schema"');b=s.index('69.9');j=s[a-10:b];print(j);print('NONASCII',[(c,hex(ord(c)),unicodedata.name(c,'?')) for c in sorted(set(j)) if ord(c)>127])
