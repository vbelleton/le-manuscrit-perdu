# la camarade rousse : nuque resserrée, frange arrondie de profil, tunique propre dans le dos et sur les manches, dessin de dos gardé pour les mèches
import json,base64,io,numpy as np,cv2
from PIL import Image
d=json.load(open('/tmp/w/modeles_avant/eleve.json'));g=lambda k,t,n:np.frombuffer(base64.b64decode(d[k]),t).reshape(-1,n).copy()
p=g('p','<i2',3)/8000.;N=g('n','i1',3)/127.;C=g('c','u1',3).astype(float);W=g('w','u1',1)[:,0].astype(int);U=g('u','<u2',2)/65535;UB=g('ub','<u2',2)/65535;WB=g('wb','u1',1)[:,0].astype(int);F=g('f','<u2',3);si=g('si','u1',4);sw=g('sw','u1',4)/255.
img=lambda k:np.asarray(Image.open(io.BytesIO(base64.b64decode(d[k].split(',')[1]))).convert('RGB'))
t,tb=img('t'),img('tb')
# 0. le visage du dessin : grands yeux ovales, un peu plus grands d'un côté, sourire de travers
def visage(t):
    H,L=t.shape[:2];Y,X=np.mgrid[0:H,0:L].astype('f4');dx=np.zeros_like(X);dy=np.zeros_like(X)
    def zone(cx,cy,nx,ny,sx,sy,rx,ry,pen=0,bord=.55):
        r=np.hypot((X-nx)/rx,(Y-ny)/ry);m=np.clip((1+bord-r)/bord,0,1);m=m*m*(3-2*m);u,v=(X-nx)/sx,(Y-ny)/sy-pen*(X-nx);dx[:]+=m*(cx+u-X);dy[:]+=m*(cy+v-Y)
    zone(261,149,264,146,1.1,1.3,27,33);zone(319,148,316,150,1.03,1.14,25,29);zone(295,200,297,201,1.12,1.06,29,17,-.13)
    return cv2.remap(t,X+dx,Y+dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
t=visage(t)
# les traits noirs entre manches et buste s'effacent : bras et épaules ne font plus pièces rapportées
_m=np.zeros(t.shape[:2],np.uint8);_g=cv2.cvtColor(t,cv2.COLOR_RGB2GRAY)
for a_,b_ in((214,254),(326,366)):_m[238:322,a_:b_]=(_g[238:322,a_:b_]<78)
_m[232:262]=0 if False else _m[232:262];t=cv2.inpaint(t,cv2.dilate(_m,np.ones((3,3))),5,cv2.INPAINT_TELEA);Image.fromarray(t).save('/tmp/t2.png')
H,L=t.shape[:2];cou=np.array(d['os']['cou']);q=p-cou;x,y,z=q.T;ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
poids=lambda *b:sum((sw*(si==k)).sum(1) for k in b)/sw.sum(1);tete=poids(1,10,11)
# 1. la frange : le bloc carré devant le front devient un arrondi ; de profil on revoit la joue et l'œil
lim=.12+.33*np.sqrt(np.clip(1-(x/.41)**2-(np.clip(y-.3,0,1)/.43)**2,0,1));m=(tete>.5)&(z>lim)&(y>.08);z2=np.where(m,lim+(z-lim)*.1,z);k=ss(.08,.2,y);z=np.where(m,z+(z2-z)*k,z)
z=z-.19*ss(.165,.32,abs(x))*ss(.02,.12,y)*(tete>.5)*(z>.12)
# 2. la nuque : la coque évasée se referme vers le cou, les mèches prennent le relais
th=np.degrees(np.arctan2(abs(x),z-.1));w=ss(48,80,th)*(tete>.5)*ss(.34,-.08,y);e=1-.6*w;zc=.02;x=x*e;z=zc+(z-zc)*e;v_=1-.1*ss(45,75,th)*(tete>.5)*ss(.02,.15,y);x=x*v_;z=.1+(z-.1)*v_;y=np.where(tete>.5,.3+(y-.3)*np.where(y>.3,1-.035*ss(45,75,th),1),y)
tp=(tete>.5)&(y>.3)&(z>-.12);kp=ss(.34,.62,y)*ss(-.12,.16,z)*tp;bos=1.0*np.exp(-((x-.1)/.17)**2)+.62*np.exp(-((x+.16)/.13)**2);y=y+kp*(.02+.055*bos);z=z+kp*.03*bos;x=x+kp*.02
p=np.stack([x,y,z],1)+cou
# le dessus du crâne et du toupet est adouci : plus de crans dans la silhouette
_c=np.unique(np.round(g('p','<i2',3)/8),axis=0,return_inverse=True)[1].ravel();_n=_c.max()+1;_e=_c[np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]])];_e=np.concatenate([_e,_e[:,::-1]]);_k=np.zeros(_n);np.maximum.at(_k,_c,(ss(.3,.45,y)*(tete>.5)))
_q=np.zeros((_n,3));_q[_c]=p
for _ in range(7):
    _s=np.zeros((_n,3));np.add.at(_s,_e[:,0],_q[_e[:,1]]);_d=np.bincount(_e[:,0],minlength=_n)[:,None];_q+=(_s/np.maximum(_d,1)-_q)*_k[:,None]*(_d>0)*.6
p=_q[_c]
# normales refaites là où la forme a changé
cle=np.unique(np.round(g('p','<i2',3)/8),axis=0,return_inverse=True)[1].ravel();fn=np.cross(p[F[:,1]]-p[F[:,0]],p[F[:,2]]-p[F[:,0]]);A=np.zeros((cle.max()+1,3))
for j in range(3):np.add.at(A,cle[F[:,j]],fn)
n2=A[cle];n2/=np.linalg.norm(n2,axis=1)[:,None]+1e-9;ch=(m*k>.01)|(w>.01)|(kp>.01);s_=np.sign((n2*N).sum(1).mean());N[ch]=n2[ch]*s_
# 3. la tunique : dos, côtés et manches prennent la peinture de devant, sans encolure ni tache de cheveux
T=t.copy();T[232:276,262:324]=cv2.resize(t[300:318,262:324],(62,44));T[226:279,240:345]=T[284:337,240:345]
hsv=cv2.cvtColor(T,cv2.COLOR_RGB2HSV);h_,s2,v2=hsv[...,0].astype(int),hsv[...,1],hsv[...,2];ver=((h_>38)&(h_<80)&(s2>70)&(v2>60))|((h_>17)&(h_<=38)&(s2>110)&(v2>110)&(np.arange(H)[:,None]>228)&(np.arange(H)[:,None]<470)&(np.arange(L)[None]>195)&(np.arange(L)[None]<385))
Image.fromarray(np.hstack([t[200:360,180:400],T[200:360,180:400]])).resize((880,320)).save('/tmp/t3.png');ver[:232]=0;ver[470:]=0;ver[:,:100]=0;ver[:,482:]=0;ver=cv2.morphologyEx(ver.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)));dn=cv2.erode(ver,np.ones((5,5)));_,lab=cv2.distanceTransformWithLabels(1-dn,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.nonzero(dn);tab=np.zeros((lab.max()+1,2),int);tab[lab[yy,xx]]=np.stack([xx,yy],1)
P=T[tab[lab][...,1],tab[lab][...,0]]                       # hors tunique : la couleur la plus proche
x0,x1,y0,y1=100,482,228,474;crop=cv2.resize(P[y0:y1,x0:x1],None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA);L2=L+crop.shape[1]+8;tb2=np.zeros((H,L2,3),np.uint8);tb2[:,:L]=tb;tb2[:,L:]=P[300,300];tb2[:crop.shape[0],L+8:]=crop
f=(W>200)&(poids(0,2,3,4,5)>.6);ax,bx=np.polyfit(p[f,0],U[f,0],1);ay,by=np.polyfit(p[f,1],U[f,1],1)
U0=np.stack([p[:,0]*ax+bx,p[:,1]*ay+by],1);px=np.clip((U0[:,0]*L).round().astype(int),0,L-1);py=np.clip(((1-U0[:,1])*H).round().astype(int),0,H-1)
main=poids(3,5)*0
for a,b in(('co1','ma1'),('co2','ma2')):
    o,r=np.array(d['os'][a]),np.array(d['os'][b]);D=(r-o)/np.linalg.norm(r-o);main=np.maximum(main,(((p-r)@D)>-.035)*(poids(3 if a=='co1' else 5)>.3))
haut=p[:,1]>1-1  # tout
corps=(poids(0,2,3,4,5,6,8)>.18)&(main<.5)&(py>=218)&(py<=468)&(tete<.83)&((abs(p[:,0])>.1)|(py>262)|(N[:,2]<0))
bas=(py>462);corps&=~bas
near=tab[lab[py,px]];dist=np.hypot(near[:,0]-px,near[:,1]-py)
fpx=t[np.clip(((1-U[:,1])*H).round().astype(int),0,H-1),np.clip((U[:,0]*L).round().astype(int),0,L-1)].astype(int);sale=~((fpx[:,1]>fpx[:,0]*.86))
ar=corps&((N[:,2]<.15)|(W<140)|(sale&(dist>2)));
E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);bord=np.zeros(len(p),bool);dif=ar[E[:,0]]!=ar[E[:,1]];bord[E[dif].ravel()]=1
UB2=UB.copy()
# les côtés de la tête prennent aussi le dessin de dos, pour la même couleur que les mèches
q_=(tete>.5)&(WB>200)&(N[:,2]<-.5);au,bu=np.polyfit(q[q_,0],UB[q_,0],1);av,bv=np.polyfit(q[q_,1],UB[q_,1],1);cote=(tete>.5)&(abs(N[:,0])>.45)&(q[:,1]>.02)&(abs(q[:,0])>.2)&(q[:,2]<.27)
r_=np.clip(abs(q[:,0])*.8-.25*(q[:,2]+.05),.05,.36)*np.sign(q[:,0]);UB2[cote,0]=r_[cote]*au+bu;UB2[cote,1]=np.where(q[cote,1]>.36,.36+(q[cote,1]-.36)*.25,q[cote,1])*av+bv;WB[cote]=255;W[cote]=np.where(q[cote,2]>.2,W[cote]//2,0);print('côtés',cote.sum())
UB2[:,0]*=L/L2;a=np.nonzero(ar)[0];nx,ny=near[a].T;UB2[a,0]=(L+8+(nx-x0)*.75)/L2;UB2[a,1]=1-((ny-y0)*.75)/H;W[a]=0;WB[a]=255;b=ar&bord;WB[b]=0;flou=cv2.GaussianBlur(P,(0,0),3);C[ar]=flou[near[ar][:,1],near[ar][:,0]]
c2=corps&~ar&((C[:,1]<C[:,0]*.95));C[c2]=flou[near[c2][:,1],near[c2][:,0]]
print('sommets repeints',ar.sum(),'bords',b.sum(),'nuque',(w>.01).sum(),'frange',m.sum())
def b64(a):return base64.b64encode(a.tobytes()).decode()
d['p']=b64(np.round(p*8000).astype('<i2'));d['n']=b64(np.clip(np.round(N*127),-127,127).astype('i1'));d['c']=b64(np.clip(C,0,255).round().astype('u1'));d['w']=b64(W.astype('u1'));d['wb']=b64(WB.astype('u1'));d['ub']=b64(np.clip(np.round(UB2*65535),0,65535).astype('<u2'))
o=io.BytesIO();Image.fromarray(tb2).save(o,'WEBP',quality=88);d['tb']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode();Image.fromarray(tb2).save('/tmp/tb2.png')
# 4. la silhouette du dessin : jambes et buste plus courts, tête plus grande, tunique évasée à plis, membres qui plient en courbe
os_=d['os'];Ycou=cou[1];pts=[(-1,-1),(.2,.2),(.82,.2+.62*.7),(Ycou,.2+.62*.7+(Ycou-.82)*.88),(4,.2+.62*.7+(Ycou-.82)*.88+4-Ycou)];fy=lambda v:np.interp(v,[a for a,_ in pts],[b for _,b in pts])
EP=.2;fx=lambda v:np.where(abs(v)>EP,np.sign(v)*(EP+(abs(v)-EP)*.86),v)
# membres : la pliure s'étale sur toute la longueur, comme un tuyau souple
def souple(h,g,a,m,c,larg):
    A,M,C_=[np.array(os_[k]) for k in(a,m,c)];D=(C_-A);L_=np.linalg.norm(D);D=D/L_;u=(p-M)@D/L_;w=((sw*((si==h)|(si==g))).sum(1));k=ss(-larg,larg,u)
    for i in np.nonzero(w>.5*sw.sum(1))[0]:
        a_=[(si[i,j],sw[i,j]) for j in range(4) if si[i,j] not in(h,g) and sw[i,j]>0];a_=sorted(a_,key=lambda q:-q[1])[:2];tt=w[i];n=a_+[(h,tt*(1-k[i])),(g,tt*k[i])];n+=[(0,0)]*(4-len(n))
        si[i]=[q[0] for q in n];sw[i]=[q[1] for q in n]
souple(6,7,'ha1','ge1','pi1',.24);souple(8,9,'ha2','ge2','pi2',.24);souple(2,3,'ep1','co1','ma1',.3);souple(4,5,'ep2','co2','ma2',.3)
# tunique : évasée, ourlet en vague, plis inégaux
jupe=(p[:,1]<1.0)&(p[:,1]>.62)&(C[:,1]>C[:,2]*1.25)&(C[:,1]>C[:,0]*.98)&(poids(2,3,4,5)<.4);bz=np.array(os_['bassin']);sj=ss(.98,.66,p[:,1])*jupe;an=np.arctan2(p[:,0]-bz[0],p[:,2]-bz[2]);ev_=1+sj*(.2+.09*np.sin(4*an+.8)+.05*np.sin(7*an))
p[:,0]=bz[0]+(p[:,0]-bz[0])*ev_;p[:,2]=bz[2]+(p[:,2]-bz[2])*ev_;p[:,1]+=sj*(.03*np.sin(2*an+.6)+.018*np.sin(5*an));print('tunique',jupe.sum())
TE=1.16;kt=ss(.25,.8,tete)[:,None];p1=np.stack([fx(p[:,0]),fy(p[:,1]),p[:,2]],1);cn=np.array([cou[0],float(fy(Ycou)),cou[2]]);p2=cn+(p-cou)*TE;p=p1*(1-kt)+p2*kt
for k,v in list(os_.items()):
    v=np.array(v);os_[k]=[float(a) for a in((cn+(v-cou)*TE) if k in('crane',) else (float(fx(v[0])),float(fy(v[1])),v[2]))]
d['p']=b64(np.round(p*8000).astype('<i2'));d['si']=b64(si.astype('u1'));swn=sw/np.maximum(sw.sum(1),1e-6)[:,None];d['sw']=b64(np.round(swn*255).astype('u1'))
o=io.BytesIO();Image.fromarray(t).save(o,'WEBP',quality=92);d['t']='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
ye=d['yeux'];ye[0]=[264/L,1-146/H,ye[0][2]*1.1,ye[0][3]*1.28];ye[1]=[316/L,1-150/H,ye[1][2]*1.03,ye[1][3]*1.13]
# 5. les mèches : [angle (0 = derrière, 180 = devant), départ, chute, largeur, fin de course sur le crâne, ondulation, dessus + relevé]
S=[];a=lambda ph,h,l,w,ev,on,co:S.append([ph,h,l,w,ev,on,co])
for ph,l in((-62,.4),(-34,.42),(-4,.36),(27,.4),(58,.34)):a(ph,.25,l,.27,0,.03*(1 if ph>0 else -1),0)
# la masse vivante, plus longue et plus lourde d'un côté
a(-88,.36,.66,.24,0,.085,1.11);a(-70,.24,.82,.3,0,-.1,1.03);a(-44,.14,.6,.24,0,.075,1.1);a(-17,.1,.74,.27,0,-.09,1.02);a(13,.1,.5,.21,0,.07,1.09);a(40,.16,.68,.28,0,-.095,1.025);a(69,.24,.5,.2,0,.08,1.11);a(86,.36,.62,.22,0,-.085,1.04)
# devant les épaules : une grande mèche d'un côté, une courte de l'autre
a(-100,.5,.46,.13,0,.06,1.03);a(101,.5,.26,.12,0,-.05,1.02)
# le toupet et la frange : de grandes boucles inégales qui se soulèvent

d['meches']={'l':S,'c':[.31,.125,.338,.325],'t':['#4a1410','#b5301a','#e8581f','#ffb06a'],'v':.72,'x':[L/L2,.505*L/L2],'e':TE}
json.dump(d,open('/tmp/w/modeles/eleve.json','w'),separators=(',',':'))

import sys
if 'dbg' in sys.argv:
    us=np.zeros(len(p),bool);us[F.ravel()]=1
    for i in np.nonzero(us&(p[:,1]>1.2)&(p[:,1]<1.45)&(abs(p[:,0])>.1)&(abs(p[:,0])<.32)&~ar&(W<255))[0][::4][:24]:print(i,p[i].round(2),'N',N[i].round(1),'C',C[i].round(),'W',W[i],'WB',WB[i],'corps',corps[i],'tete',tete[i].round(2),'fpx',fpx[i],'si',si[i],sw[i].round(1))
