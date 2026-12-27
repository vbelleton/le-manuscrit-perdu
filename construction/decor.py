# découpe des dessins de décor (fond gris uni) : couleur du bord débarrassée du fond, un fichier par objet, tailles dans decor.json
import json,os,sys,numpy as np,cv2
from PIL import Image
O='/tmp/flux/o/';D=json.load(open('decor.json')) if os.path.exists('decor.json') else {};os.makedirs('peints',exist_ok=True);VU=[]
def coupe(n):
    C=np.asarray(Image.open(O+n+'_1.png').convert('RGB')).astype('f4');H,W=C.shape[:2];b=np.concatenate([C[:8].reshape(-1,3),C[-8:].reshape(-1,3),C[:,:8].reshape(-1,3),C[:,-8:].reshape(-1,3)]);
    # le fond peut varier un peu : plan ajusté sur les bords
    yy,xx=np.mgrid[0:H,0:W].astype('f4');M=np.stack([np.ones_like(xx),xx/W,yy/H],-1);m=np.zeros((H,W),bool);m[:8]=m[-8:]=1;m[:,:8]=m[:,-8:]=1;d0=np.abs(C-np.median(b,0)).max(-1);m&=d0<26
    k,_,_,_=np.linalg.lstsq(M[m],C[m],rcond=None);B=M@k;d=C-B;sat=d.max(-1)-d.min(-1);e=np.sqrt((d**2).sum(-1))+sat*.8
    A=np.clip((e-20)/34,0,1);A=cv2.morphologyEx(A,cv2.MORPH_CLOSE,np.ones((3,3)))
    # les ombres grises restées sur le fond ne sont pas l'objet
    g=(sat<13)&(d.mean(-1)<0)&(d.mean(-1)>-60);l=cv2.erode(g.astype(np.uint8),np.ones((5,5)));l=cv2.dilate(l,np.ones((5,5)));A[l>0]=0
    F=np.clip((C-(1-A[...,None])*B)/np.maximum(A[...,None],.3),0,255);n_,lab,st,_=cv2.connectedComponentsWithStats((A>.3).astype(np.uint8));
    for i in range(1,n_):
        if st[i,4]<60:A[lab==i]=0
    return np.dstack([F,A*255]).astype('u1')
def fin(n):
    f='/tmp/flux/d/'+n+'_1.png'
    return np.asarray(Image.open(f).convert('RGBA')) if os.path.exists(f) else coupe(n)
def sansombre(I,part):
    # l'ombre violette du dessin s'en va : le jeu pose la sienne
    I=I.copy();a=I[...,3]>90;ys=np.nonzero(a)[0];y0=ys.min()+part*np.ptp(ys);h=cv2.cvtColor(I[...,:3],cv2.COLOR_RGB2HSV);m=(h[...,0]>118)&(h[...,0]<160)&(h[...,1]>55)&(h[...,2]>85)&(np.arange(I.shape[0])[:,None]>y0);m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((3,3)));m=cv2.dilate(m,np.ones((5,5)))&((h[...,2]>70).astype('u1'));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)))&(h[...,2]>62)&(((h[...,0]>110)&(h[...,0]<168))|(h[...,1]<60))
    I[m>0,3]=0;n,l,st,_=cv2.connectedComponentsWithStats((I[...,3]>90).astype('u1'));g=1+np.argmax(st[1:,4]);I[(l!=g)&(l>0),3]=0;return I
def garde(nom,I,h,q=86):
    a=I[...,3]>90;ys,xs=np.nonzero(a);I=I[ys.min():ys.max()+1,xs.min():xs.max()+1];k=h/I.shape[0];w=round(I.shape[1]*k);P=I.astype('f4');P[...,:3]*=P[...,3:]/255;P=cv2.resize(P,(w,h),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    al=np.clip(P[...,3:],0,255);R=np.where(al>2,P[...,:3]/np.maximum(al,2)*255,0).clip(0,255)
    # sous le transparent, la couleur du bord : pas de liseré à la réduction
    x=R.astype('u1');m=(al[...,0]<110).astype('u1');s=cv2.erode(1-m,np.ones((3,3)));_,lb=cv2.distanceTransformWithLabels(1-s,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);t=np.zeros((lb.max()+1,3),'u1');yy,xx=np.nonzero(s);t[lb[yy,xx]]=x[yy,xx];x=np.where(m[...,None]>0,t[lb],x)
    Image.fromarray(np.dstack([x,al.astype('u1')])).save(f'peints/{nom}.webp',quality=q,exact=True,method=5);D[nom]=[w,h];VU.append((nom,np.dstack([x,al.astype('u1')])))
def morceaux(I,n,colle=9):
    a=(I[...,3]>90).astype('u1');c=cv2.dilate(a,np.ones((colle,colle)));k,lab,st,ce=cv2.connectedComponentsWithStats(c);L=sorted(range(1,k),key=lambda i:-st[i,4])[:n];L.sort(key=lambda i:(ce[i][1]>I.shape[0]*.5 if n>4 else 0,ce[i][0]));R=[]
    for i in L:J=I.copy();J[lab!=i]=0;R.append(J)
    return R
fait=lambda n:os.path.exists(O+n+'_1.png')
if fait('d_olivier1'):garde('d_olivier1',sansombre(fin('d_olivier1'),.88),440)
if fait('d_cypres1'):garde('d_cypres1',fin('d_cypres1'),520)
if fait('d_amphores'):
    L=[sansombre(j,.72) for j in morceaux(coupe('d_amphores'),6)];D['n']=len(L);h=[np.ptp(np.nonzero(j[...,3]>90)[0]) for j in L]
    for i,j in enumerate(L):garde(f'd_amphore{i+1}',j,200);D[f'd_amphore{i+1}'].append(round(float(h[i]/max(h)),2))
if fait('d_herbe'):
    L=[sansombre(j,.8) for j in morceaux(coupe('d_herbe'),3,15)];L[0]=L[1][:,::-1]  # un rayon de soleil gêne la première touffe
    for i,j in enumerate(L):garde(f'd_herbe{i+1}',j,120)
if fait('d_frange'):
    # on garde le lierre et les herbes qui pendent, sans la roche violette
    I=coupe('d_frange');c=I[...,:3].astype(int);m=(((c[...,0]-c[...,2]>62)&(c[...,1]-c[...,2]>22))|(c[...,1]-c[...,2]>30)).astype('u1');m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3)));n,l,st,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if st[i,4]<40:m[l==i]=0
    m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))).astype('f4'),(0,0),.7);I[...,3]=(I[...,3]*np.clip(m*1.3,0,1)).astype('u1');garde('d_frange',I[96:,215:],170)
if fait('d_buisson'):
    # le soleil dessiné gêne le premier buisson : le second sert deux fois, avec des fleurs roses pour l'un
    b=fin('d_buisson').copy();b[:,:435,3]=0;c=b[...,:3].astype(int);v=np.arange(b.shape[0])[:,None]>250;b[(c[...,2]-c[...,1]>4)&(c.max(-1)>66)&v,3]=0;b[...,3]=cv2.morphologyEx(b[...,3],cv2.MORPH_OPEN,np.ones((5,5)));garde('d_buisson2',b,200);r=b[:,::-1].copy();h=cv2.cvtColor(r[...,:3],cv2.COLOR_RGB2HSV);f=cv2.GaussianBlur(((h[...,2]>185)&(h[...,1]<125)).astype('f4'),(0,0),.8)[...,None];r[...,:3]=(r[...,:3]*(1-f)+r[...,:3]*[1.,.62,.78]*f).astype('u1');garde('d_buisson1',r,200)
json.dump(D,open('decor.json','w'));print(D)
if VU:
    W=1800;VU=VU[-3:];o=Image.new('RGB',(W,900),'#8fae7a');x=y=0;hm=0
    for i,(n,a) in enumerate(VU):
        p=Image.fromarray(a);
        if p.width>800:p=p.resize((800,p.height*800//p.width))
        if x+p.width>W:x=0;y+=hm+6;hm=0
        o.paste(p,(x,y),p);x+=p.width+10;hm=max(hm,p.height)
    o.save('/tmp/decor.jpg',quality=88)
