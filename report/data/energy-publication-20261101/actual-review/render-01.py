from reader import *
from PIL import Image, ImageOps, ImageDraw
pages=list(range(2,18))+list(range(94,98))+list(range(187,199))+[300,313,314,315,329]+list(range(330,348))+list(range(538,544))
render=D/'render';render.mkdir()
meta=[]
for p in pages:
 command('render-command-'+str(p),['pdftoppm','-f',str(p),'-l',str(p),'-singlefile','-scale-to','1400','-png',str(R/'report/main.pdf'),str(render/f'main-{p}')])
 meta.append({'pdf':str(R/'report/main.pdf'),'physical_page':p,'image':f'render/main-{p}.png'})
for p in [16,17]:
 command('render-preview-'+str(p),['pdftoppm','-f',str(p),'-l',str(p),'-singlefile','-scale-to','1500','-png',str(O/'energy-report-preview-01/pass-02/wrapper.pdf'),str(render/f'preview-{p}')])
 meta.append({'pdf':str(O/'energy-report-preview-01/pass-02/wrapper.pdf'),'physical_page':p,'image':f'render/preview-{p}.png'})
groups={'toc-1':list(range(2,6)),'toc-2':list(range(6,10)),'toc-3':list(range(10,14)),'toc-4':list(range(14,18)),'overview':[94,95,96,97],'forest-forms-1':list(range(189,194)),'forest-forms-2':list(range(194,198))+[198],'energy-forms-1':list(range(330,335)),'energy-forms-2':list(range(335,340)),'energy-forms-3':list(range(340,345)),'adjacency':[300,315,329,347,538,543]}
for name,ps in groups.items():
 w=660 if len(ps)<=4 else 460;cols=2 if len(ps)<=4 else 3;h=round(w*1.414)+28
 sheet=Image.new('RGB',(w*cols,h*((len(ps)+cols-1)//cols)),'#ddd');dr=ImageDraw.Draw(sheet)
 for j,p in enumerate(ps):
  im=Image.open(render/f'main-{p}.png');im.thumbnail((w,h-28));x=(j%cols)*w;y=(j//cols)*h;sheet.paste(im,(x,y+28));dr.text((x+5,y+5),f'Final main physical {p}',fill='black')
 sheet.save(render/(name+'.png'))
save('render-index.json',meta)
print('rendered',len(meta),'pages')
