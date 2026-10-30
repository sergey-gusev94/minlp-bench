from pathlib import Path
import subprocess
B=Path(__file__).parent;pdf='/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf';pages=[401,435,531,536,537,568,571,576,583,620,686,753,790,791,792,793,795,800,804,805,808,812,813,816,1313]
for p in pages:subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r','75','-singlefile','-png',pdf,str(B/('page-'+str(p)))],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for i in range(0,len(pages),6):
 files=[str(B/('page-'+str(p)+'.png')) for p in pages[i:i+6]]
 subprocess.run(['montage',*files,'-set','label','%f','-label','%f','-font','DejaVu-Sans','-pointsize','13','-geometry','620x900+8+12','-tile','3x2',str(B/('contact-'+str(i//6)+'.png'))],check=True)
