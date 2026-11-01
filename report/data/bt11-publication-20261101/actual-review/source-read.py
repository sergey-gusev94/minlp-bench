from reader import *
for name in ['bt11-current-endpoint-editorial-current.tex','bt11-current-endpoint-development.tex','bt11-current-endpoint-hand-traces.tex','bt11-current-endpoint-capture-contract.tex']:
 d=read(R/'report/chapters/evidence'/name).decode();put('source-reading/'+name,d)
for name in ['DEVELOPMENT.md','HAND-TRACES.md','CAPTURE-CONTRACT.md']:
 d=read(R/'report/data/bt11-current-endpoint-contract/originals/author'/name).decode();put('source-reading/'+name,d)
print((O/'source-reading/bt11-current-endpoint-editorial-current.tex').read_text())
print((O/'source-reading/DEVELOPMENT.md').read_text())
