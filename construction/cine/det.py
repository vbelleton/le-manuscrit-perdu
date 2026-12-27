# détoure des personnages : node transparent, couleur de bord débarrassée du fond, ombre au sol à part
import sys,torch,numpy as np
from PIL import Image,ImageFilter
from transformers import AutoModelForImageSegmentation
m=AutoModelForImageSegmentation.from_pretrained('/tmp/flux/bi',trust_remote_code=True,dtype=torch.float32).eval()
for k in sys.argv[1:]:
    i=Image.open(f'/tmp/flux/o/{k}.png').convert('RGB');x=np.asarray(i.resize((1024,1024),3),'float32')/255
    t=torch.tensor(((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None],dtype=torch.float32)
    import os
    if os.path.exists(f'/tmp/flux/d/{k}.npy'):a=np.load(f'/tmp/flux/d/{k}.npy')
    else:
        with torch.no_grad():a=m(t)[-1].sigmoid()[0,0].numpy()
        np.save(f'/tmp/flux/d/{k}.npy',a)
    A=np.asarray(Image.fromarray((a*255).astype('uint8')).resize(i.size,3),'float32')/255;C=np.asarray(i,'float32')
    B=np.median(np.concatenate([C[:12].reshape(-1,3),C[:,:12].reshape(-1,3),C[:,-12:].reshape(-1,3)]),0)
    A=np.clip((A-.06)/.88,0,1);F=np.clip((C-(1-A[...,None])*B)/np.maximum(A[...,None],.12),0,255)
    # NET=1 : les rayons de lumière peints dans le fond (clairs, peu colorés, reliés au bord du dessin) sont ôtés
    if os.environ.get('NET'):
        import cv2
        h=cv2.cvtColor(np.asarray(i),cv2.COLOR_RGB2HSV);b=cv2.erode(((h[...,2]>120)&(h[...,1]<118)).astype(np.uint8),np.ones((3,3)));_,l=cv2.connectedComponents(b);f=np.isin(l,list(set(np.unique(np.r_[l[0],l[:,0],l[:,-1]]))-{0})).astype(np.uint8);f=cv2.dilate(f,np.ones((4,4)));A=A*(1-cv2.GaussianBlur(f.astype('float32'),(0,0),.7))
    # rien que le personnage : ni mèche isolée ni reste d'ombre ; bord resserré d'un demi-pixel, couleur prise à l'intérieur
    from scipy import ndimage as nd
    n,c=nd.label(A>.25);t=nd.sum(np.ones_like(A),n,range(1,c+1));garde=nd.binary_dilation(n==1+int(np.argmax(t)),iterations=2);A=A*garde
    # un trou laissé entre deux mèches a la couleur du fond et touche le bord : on l'ouvre
    pr=np.abs(C-B).max(-1)<13;l2,n2=nd.label(pr&(A>.2));de=nd.binary_dilation(A<.3,iterations=2);bas=int(A.shape[0]*.8)
    for q in set(np.unique(l2[:bas][de[:bas]]))-{0}:A[l2==q]=0
    A=np.clip((nd.gaussian_filter(np.clip((A-.35)/.5,0,1),.6)-.18)/.8,0,1)
    # au bord, on garde le trait peint : chaque pixel prend la couleur la plus sombre de son voisinage intérieur, jamais le fond
    lum=C@np.array([.3,.59,.11],'float32');dans=A>.9;L=np.where(dans,lum,999.);F=C.copy();bord=(A>0)&~nd.binary_erosion(dans,iterations=2);ys,xs=np.nonzero(bord);H,W=A.shape
    for y,x in zip(ys,xs):
        a,b,c_,d=max(0,y-2),min(H,y+3),max(0,x-2),min(W,x+3);q=L[a:b,c_:d];kk=int(q.argmin())
        if q.flat[kk]<900:F[y,x]=C[a+kk//(d-c_),c_+kk%(d-c_)]
    o=Image.fromarray(np.dstack([F,A*255]).astype('uint8'),'RGBA');bb=o.getchannel('A').point(lambda v:255*(v>12)).getbbox();np.save(f'/tmp/flux/d/{k}_bb.npy',bb);o=o.crop(bb);o.save(f'/tmp/flux/d/{k}.png')
    w,h=o.size;al=np.asarray(o.getchannel('A'))[int(h*.93):];xs=np.nonzero(al.max(0)>99)[0];cx,lp=(xs.min()+xs.max())/2,xs.max()-xs.min()
    from PIL import ImageDraw
    W,H=int(w*1.7),int(h*.24);L=Image.new('L',(W,H),0);sl=o.getchannel('A').resize((w,int(h*.17)),3).transpose(Image.FLIP_TOP_BOTTOM);sy=int(h*.05)
    d=ImageDraw.Draw(L);x0=(W-w)/2+cx;d.ellipse((x0-lp*.62,sy-h*.024,x0+lp*.66,sy+h*.03),fill=235);d.ellipse((x0-lp*.45,sy-h*.012,x0+lp*1.75,sy+h*.04),fill=150);d.ellipse((x0-lp*.78,sy-h*.026,x0+lp*.85,sy+h*.032),fill=255);L=L.filter(ImageFilter.GaussianBlur(h*.009))
    sh=Image.new('RGBA',L.size,(58,20,40,0));sh.putalpha(L.point(lambda v:int(v*.82)));sh.save(f'/tmp/flux/d/{k}_ombre.png');print(k,o.size,(W,H,sy),flush=True)
