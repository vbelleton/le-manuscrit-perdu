# mêmes personnages d'une image à l'autre : vert de la tunique, taches de rousseur, sac à dos de la chambre (part de /tmp/peints_avant)
from PIL import Image,ImageFilter
import numpy as np,colorsys
A='/tmp/peints_avant/';B='/tmp/w/peints/'
def hsv(a):return np.array(Image.fromarray(a[...,:3]).convert('HSV')).astype(float)
def rgb(h):return np.array(Image.fromarray(np.clip(h,0,255).astype('uint8'),'HSV').convert('RGB'))
def garde(n,a):Image.fromarray(a).save(B+n+'.webp',quality=92,method=5)
ref=np.array(Image.open(B+'rousse1.webp').convert('RGBA'));hr=hsv(ref);m=(ref[...,3]>200)&(hr[...,0]>45)&(hr[...,0]<120)&(hr[...,1]>70);Hr,Sr=np.median(hr[m][:,0]),np.median(hr[m][:,1])
for n in('rousse2','rousse3'):
    a=np.array(Image.open(A+n+'.webp').convert('RGBA'));h=hsv(a);y=np.arange(a.shape[0])[:,None]*np.ones(a.shape[1]);m=(h[...,0]>42)&(h[...,0]<125)&(h[...,1]>50)&(y>250)
    g=m&(a[...,3]>200);Hm=np.median(h[g][:,0]);h2=h.copy();h2[...,0]=np.where(h[...,0]>Hr,Hr+(h[...,0]-Hr)*.22,h[...,0]);w=np.array(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))[...,None]/255.
    a[...,:3]=a[...,:3]*(1-w)+rgb(h2)*w;garde(n,a);print(n,'teinte',Hm,'->',Hr)
# taches de rousseur : points plus rouges et plus sombres que la joue qui les entoure
for n in('rousseb','roussej','rousseb_b','roussej_b'):
    a=np.array(Image.open(A+n+'.webp').convert('RGBA'))
    for tour in(11,15,17):
        f=np.array(Image.fromarray(a[...,:3]).filter(ImageFilter.MedianFilter(tour))).astype(int);c=a[...,:3].astype(int)
        encre=np.array(Image.fromarray(((c[...,0]<115)*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)))>0
        pt=(f[...,0]>205)&(f[...,1]>105)&(f[...,2]>85)&(f[...,0]-f[...,1]>25)&(f[...,1]<222)&(f[...,1]-c[...,1]>3)&(c[...,0]>150)&~encre&((c[...,0]-c[...,1])-(f[...,0]-f[...,1])>2)
        if not n.endswith('_b'):pt[:int(a.shape[0]*.19)]=0;pt[int(a.shape[0]*.31):]=0
        w=np.array(Image.fromarray((pt*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.9)))[...,None]/255.
        a[...,:3]=c*(1-w)+f*w
    garde(n,a)
# le sac à dos est rouge brique dans le jeu
for n in('fond_chambre_heros','fond_chambre_heroine','fond_matin_heros','fond_matin_heroine'):
    a=np.array(Image.open(A+n+'.webp').convert('RGB'));H,W=a.shape[:2];h=hsv(a);print(n,W,H)
    x0,x1,y0,y1=[int(v) for v in(.275*W,.36*W,.62*H,.9*H)];z=np.zeros((H,W),bool);z[y0:y1,x0:x1]=1;m=z&(h[...,0]>95)&(h[...,0]<150)&(h[...,1]>45) if 'chambre' in n else z&(h[...,0]>45)&(h[...,0]<150)&(h[...,1]>12)&(a[...,1].astype(int)>a[...,0].astype(int)-14)
    np.save('/tmp/z_'+n,m);h[...,0]=np.where(m,8,h[...,0]);h[...,1]=np.where(m,np.clip(h[...,1]*1.05,150 if 'matin' in n else 0,205),h[...,1]);h[...,2]=np.where(m,np.clip(h[...,2]*1.12,0,255),h[...,2]);b=rgb(h);w=np.array(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))[...,None]/255.
    garde(n,(a*(1-w)+b*w).astype('uint8'))
