from reader import *
import re
pages=(O/'actual-main-layout.txt').read_text().split('\f')
selected=sorted(set(list(range(1,18))+[93,94,95,96,176,177,188,189,190,191,202,203,314,329,330,344,345,346,347,354,355,365,366,367,368,407,408,416,417,418,419,562,563,564,565,566,567,568,592,593,594,595,596,597,598]+list(range(1367,1389))))
put('selected-physical-pages.json',{'new_endpoint':list(range(1368,1387)),'all_affected_and_boundaries':selected,'rationale':'TOC all17 front pages; both tables and overview; current four advice sections and imported-original boundaries; current bridge/status/current-work; old-BT11 and following DC02 boundaries.'})
for n in selected:
 put(f'page-text/page-{n:04d}.txt',pages[n-1])
run('body-text',['pdftotext','-layout','-f','1368','-l','1386',str(R/'report/main.pdf'),str(O/'body-layout.txt')])
run('body-bbox',['pdftotext','-bbox-layout','-f','1368','-l','1388',str(R/'report/main.pdf'),str(O/'body-bbox.html')])
for n in selected:
 x=run(f'render-logs/page-{n:04d}',['pdftoppm','-f',str(n),'-l',str(n),'-scale-to','1700','-png','-singlefile',str(R/'report/main.pdf'),str(O/f'page-{n:04d}')]);assert x.returncode==0
print('RENDERED',len(selected),'actual pages separately at1700pixels')
