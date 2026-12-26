# lisse.py nom "x,y x,y ..." [sigma] : adoucit le modelé d'un vêtement dans un polygone, sans toucher aux contours
import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
f=f'/tmp/flux/d/{sys.argv[1]}_1.png';i=Image.open(f);a=np.array(i);P=[tuple(float(v) for v in p.split(',')) for p in sys.argv[2].split()];s=float(sys.argv[3]) if len(sys.argv)>3 else 16
m=Image.new('L',i.size,0);ImageDraw.Draw(m).polygon(P,fill=255);w=np.asarray(m.filter(ImageFilter.GaussianBlur(4)),'float32')/255
c=a[...,:3].astype('float32');v=c.max(-1);t=((np.asarray(m)>0)&(c[...,1]>c[...,0]+20)&(v>95)&(v<225)).astype('float32')
b=cv2.GaussianBlur(c*t[...,None],(0,0),s)/(cv2.GaussianBlur(t,(0,0),s)[...,None]+1e-3)
g=np.random.default_rng(1).normal(0,1,a.shape[:2]).astype('float32');g=cv2.GaussianBlur(g,(0,0),sigmaX=1,sigmaY=6);b+=(g/g.std()*3)[...,None]
a[...,:3]=np.clip(c*(1-w[...,None])+b*w[...,None],0,255);Image.fromarray(a).save(f)
