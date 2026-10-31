import pathlib,subprocess
O=pathlib.Path(__file__).parent;D=O/'renders';D.mkdir(exist_ok=True)
for a,b in [(8,8),(12,14),(409,413),(438,441),(449,515),(766,773)]:
 subprocess.run(['pdftoppm','-f',str(a),'-l',str(b),'-scale-to','1800','-png','/home/sgusev/worktrees/minlp-campaign-report/report/main.pdf',str(D/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
print('rendered',len(list(D.glob('*.png'))))
