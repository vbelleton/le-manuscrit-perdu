import cv2,numpy as np
from PIL import Image
i=np.asarray(Image.open('/tmp/flux/o/pain_1.png').convert('RGB'));h=cv2.cvtColor(i,cv2.COLOR_RGB2HSV)
m=np.full(i.shape[:2],cv2.GC_BGD,np.uint8);cv2.ellipse(m,(255,256),(212,172),0,0,360,cv2.GC_PR_FGD,-1);m[(h[...,0]<24)&(h[...,1]>120)&(m>0)]=cv2.GC_FGD;m[(h[...,0]>110)&(h[...,0]<172)&(h[...,1]>60)&(h[...,2]>60)]=cv2.GC_BGD
b=np.zeros((1,65));f=b.copy();cv2.grabCut(cv2.cvtColor(i,cv2.COLOR_RGB2BGR),m,None,b,f,5,cv2.GC_INIT_WITH_MASK);a=((m==1)|(m==3)).astype(np.uint8)
c,_=cv2.findContours(cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);a=np.zeros_like(a);cv2.drawContours(a,[max(c,key=cv2.contourArea)],-1,255,-1);a=cv2.GaussianBlur(cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((9,9))),(0,0),1.2)
o=Image.fromarray(np.dstack([i,a]));o=o.crop(o.getbbox());print(o.size);o.thumbnail((112,112),1);o.save('/tmp/w/pain.webp',quality=90);S=Image.new('RGB',(900,260),'#3a2f60')
for k in range(3):S.paste(o,(20+k*95,20),o)
q=o.resize((40,int(40*o.height/o.width)),1)
for k in range(5):S.paste(q,(420+k*35,60),q)
S.save('/tmp/p.png')
