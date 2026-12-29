# modèle TRELLIS (.glb) -> modèle articulé en gardant sa forme et SA peinture : rig_t.py modele.glb dessin.png reperes.json rig_ancien.json ancien.ply sortie.json
# les attaches viennent de rig.py (passé sur la même forme) ; ici ni lissage ni réduction. Le dessin ne sert plus que pour les yeux et la bouche.
import sys,json,base64,io,numpy as np,trimesh
from PIL import Image,ImageDraw;from scipy.spatial import cKDTree;from scipy import ndimage as nd
glb,dess,rep,rig,ref,sortie=sys.argv[1:7];R=json.load(open(rep));J=json.load(open(rig))
m=trimesh.load(glb,force='mesh',process=False);im=np.asarray(m.visual.material.baseColorTexture.convert('RGB')).astype(float)/255;uv=np.asarray(m.visual.uv);F=np.asarray(m.faces)
V=np.asarray(m.vertices);V=np.stack([V[:,2],V[:,0],V[:,1]],1);r=trimesh.load(ref,process=False);a,b=r.bounds,np.array([V.min(0),V.max(0)]);k=(a[1,2]-a[0,2])/(b[1,2]-b[0,2]);V=V*k;b=b*k;V[:,1]+=(a[0,1]+a[1,1]-b[0,1]-b[1,1])/2;V[:,2]+=a[0,2]-b[0,2];V[:,0]+=np.median(r.vertices[:,0])-np.median(V[:,0])
P=np.stack([V[:,1],V[:,2],V[:,0]],1)
_,i0,inv=np.unique(np.round(P*20000).astype(int),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();w=trimesh.Trimesh(P[i0],inv[F],process=False);N=np.asarray(w.vertex_normals)[inv]
if (N[:,2]*(P[:,2]-np.median(P[:,2]))).mean()<0:N=-N;F=F[:,[0,2,1]]
# peinture : la texture est livrée trop sombre (lumière linéaire), et le dos dans l'ombre. On la ramène aux teintes du dessin, matière par matière
H,W=im.shape[:2];t=np.clip(im,0,1)**(1/2.2);xy=np.c_[uv[:,0]*W,(1-uv[:,1])*H];face=Image.new('F',(W,H),-9.);d=ImageDraw.Draw(face);ht=Image.new('F',(W,H),0.);dh=ImageDraw.Draw(ht);hf=(P[:,1]-P[:,1].min())/(P[:,1].max()-P[:,1].min())
for f in F:d.polygon([tuple(xy[j])for j in f],fill=float(N[f,2].mean()));dh.polygon([tuple(xy[j])for j in f],fill=float(hf[f].mean()))
nz=np.asarray(face).copy();ii=nd.distance_transform_edt(nz<-5,return_distances=False,return_indices=True);t=t[ii[0],ii[1]];nz=nz[ii[0],ii[1]];hy=np.asarray(ht)[ii[0],ii[1]]
D=Image.open(dess).convert('RGBA');D=D.crop(D.getchannel('A').getbbox());A=np.asarray(D).astype(float)/255;ok=nd.binary_erosion(A[...,3]>.99,iterations=4);px_=A[ok][:,:3]
M={n:np.array([int(h[i:i+2],16)for i in(1,3,5)])/255 for n,h in R['matieres'].items()};K=np.stack(list(M.values()));noms=list(M)
t=np.where((t.max(-1)<.35)[...,None],nd.median_filter(t,(7,7,1)),t)
chro=lambda c:np.concatenate([c/np.maximum(c.sum(-1,keepdims=True),.12),c.max(-1,keepdims=True)*.22],-1)
def poids(c,s):
    q=((chro(c)[...,None,:]-chro(K))**2).sum(-1);q=np.exp(-(q-q.min(-1,keepdims=True))/s);return q/q.sum(-1,keepdims=True)
wt=poids(t,.0025);wd=poids(px_,.0025);
for j,n in enumerate(noms):  # chaque matière n'existe qu'à certaines hauteurs du corps
    lo,hi=R.get('hauteurs',{}).get(n,[-1,2]);wt[...,j]=(wt[...,j]+1e-4)*((hy>=lo)&(hy<=hi))
jb=noms.index('blanc');sat=1-t.min(-1)/np.maximum(t.max(-1),.02);sb=t.max(-1)<.62;wt[...,jb]*=(~sb)*(sat<.24);gris=((sat<.32)&(t.max(-1)>.1)|(t.max(-1)<R.get('noir',0)))&sb&(hy>R.get('gris',.66));wt[gris]=0;wt[gris,noms.index('cheveux')]=1;wt/=np.maximum(wt.sum(-1,keepdims=True),1e-6);lg=t.mean(-1,keepdims=True)/M['cheveux'].mean()*M['cheveux'];lg=np.where((t.max(-1)<R.get('noir',0))[...,None],np.maximum(lg,.8*M['cheveux']),lg);t=np.where(gris[...,None],lg,t);G=np.zeros_like(t)
for j,n in enumerate(noms):
    s=wd[:,j]>.7;c=np.median(px_[s],0)if s.sum()>200 else K[j];g=np.zeros_like(t)
    for lo,z in((-1,-.8),(-.4,-.4),(0,0),(.4,.4),(1,.8)):
        e=np.exp(-((nz-z)/.25)**2)*(wt[...,j]>.45);me=(t*e[...,None]).sum((0,1))/max(e.sum(),1e-6)
        if e.sum()<150:continue
        b_=np.exp(-((nz-z)/.25)**2)[...,None];cible=c*(.9+.1*np.clip(z+.6,0,1));g+=b_*np.clip(cible/np.maximum(me,.03),.5,4.);G[...,:]+=0;pw=b_ if lo==-1 or 'pw' not in dir()or pj!=j else pw+b_;pj=j
    if 'pw' in dir() and pj==j:G+=wt[...,j:j+1]*g/np.maximum(pw,1e-6)
    else:G+=wt[...,j:j+1]
    print(n,'dessin',np.round(c,2),'part',round(float((wt[...,j]>.7).mean()),2))
T=t*G
# contrastes adoucis et teinte ramenée vers celle du dessin, sans toucher aux yeux
for j,n in enumerate(noms):
    sj=wd[:,j]>.7;c=np.median(px_[sj],0)if sj.sum()>200 else K[j];L=(T.mean(-1)/c.mean())[...,None];x=np.clip(L,.02,None)**(.6 if n!='blanc' else 1);x=np.clip(x,.45,1.35);T=T*(1-wt[...,j:j+1])+wt[...,j:j+1]*(.35*T/np.maximum(L,.02)*x+.65*c*x)
T=np.clip(T,0,1);tx=Image.fromarray((T*255).astype('u1'));tx.save(sortie[:-5]+'_tex.png');bb=io.BytesIO();tx.save(bb,'WEBP',quality=90)
xi=np.clip(xy.astype(int),0,[W-1,H-1]);C=T[xi[:,1],xi[:,0]]
# visage du dessin : seulement autour des yeux et de la bouche, fondu dans la peau
q=np.tan(np.radians(20));s=int(max(D.size)/.85);ox,oy=(s-D.width)//2,(s-D.height)//2;Dd=1.9
px=np.stack([((.5+.5*V[:,1]/((Dd-V[:,0])*q))*s-ox)/D.width,((.5-.5*V[:,2]/((Dd-V[:,0])*q))*s-oy)/D.height],1)
px0=px.copy();gl=R.get('glisse',[0,0,1]);px=np.stack([.5+(px[:,0]-.5)*gl[2]+gl[0],px[:,1]+gl[1]],1);v=R['visage'];e=((px[:,0]-v[0])/v[2])**2+((px[:,1]-v[1])/v[3])**2;WD=np.clip((1-e)/.18,0,1)*(1-np.clip(wt[xi[:,1],xi[:,0],noms.index('cheveux')]*1.4-.2,0,1)*(px[:,1]<.19))*np.clip((N[:,2]-.05)/.3,0,1)*float(R.get('fv',1))
if 'traits' in R:  # calage du visage sur trois points (deux yeux, bouche) relevés de face sur le modèle puis sur le dessin
    a,b=[np.array(z,float)for z in R['traits']];X=np.linalg.solve(np.c_[a,np.ones(3)],b);px=np.c_[P[:,0]/(P[:,1].max()-P[:,1].min())*900+450,(1-hf)*900,np.ones(len(P))]@X;px=np.c_[(px[:,0]-450)/(900*D.width/D.height)+.5,px[:,1]/900]
    el=lambda c:((px[:,0]-c[0])/c[2])**2+((px[:,1]-c[1])/c[3])**2;oeil=np.min([el([y[0],1-y[1],y[2]*1.75,y[3]*1.9])for y in R['yeux']],0);ch=np.clip(wt[xi[:,1],xi[:,0],noms.index('cheveux')]*1.4-.2,0,1)*(oeil>1)*(px[:,1]<v[1]);WD=np.maximum(np.clip((1-el(v))/.2,0,1),np.clip((1.05-np.min([el([y[0],1-y[1],y[2]*1.5,y[3]*1.5])for y in R['yeux']],0))/.3,0,1))*(1-ch)*np.clip((N[:,2]-.05)/.3,0,1)
esp=2.12/(P[:,1].max()-P[:,1].min())if 'h' not in R else R['h']/(P[:,1].max()-P[:,1].min());Q=np.stack([P[:,0]*esp,(P[:,1]-P[:,1].min())*esp,P[:,2]*esp],1)
if 'frange' in R:  # la mèche du milieu est relevée au-dessus des yeux
    y0,lx=R['frange'];hc=np.zeros(len(i0));np.maximum.at(hc,inv,wt[xi[:,1],xi[:,0],noms.index('cheveux')]);g=(hc[inv]>.5)&(N[:,2]>-.3)&(P[:,2]>np.median(P[:,2]))&(hf<y0)&(hf>y0-.09)&(np.abs(P[:,0])*esp<lx);yy=y0*(P[:,1].max()-P[:,1].min())*esp;Q[g,1]=yy+(Q[g,1]-yy)*.25;print('frange',g.sum())
if 'meche' in R:  # mèche de côté relevée pour dégager l'œil : [hauteur, plancher, x0, x1, fondu]
    y0,yb,x0,x1,fo=R['meche'];hc=np.zeros(len(i0));np.maximum.at(hc,inv,wt[xi[:,1],xi[:,0],noms.index('cheveux')]);xh=P[:,0]/(P[:,1].max()-P[:,1].min());g=(hc[inv]>.5)&(P[:,2]>np.median(P[:,2]))&(hf<y0)&(hf>yb)&(P[:,2]>.08-np.maximum(0,-xh-.07)*1.2);WD[g]=0;k=np.clip((xh-x0+fo)/fo,0,1)*np.clip((x1+fo-xh)/fo,0,1)*g;yy=y0*(P[:,1].max()-P[:,1].min())*esp;Q[:,1]=Q[:,1]+(yy-Q[:,1])*.7*k;print('mèche',g.sum())
dec=lambda x,ty:np.frombuffer(base64.b64decode(x),ty);op=dec(J['p'],'<i2').reshape(-1,3)/8000;si=dec(J['si'],'u1').reshape(-1,4);sw=dec(J['sw'],'u1').reshape(-1,4)/255;full=np.zeros((len(op),18));np.add.at(full,(np.arange(len(op))[:,None],si),sw)
dd,ij=cKDTree(op).query(Q,6);ww=1/(dd+.004)**2;S=(full[ij]*ww[...,None]).sum(1)/ww.sum(1)[:,None];top=np.argsort(-S,1)[:,:4];tw=np.take_along_axis(S,top,1);tw/=tw.sum(1)[:,None];print('écart attaches',np.median(dd[:,0]),dd[:,0].max())
en=lambda x,ty:base64.b64encode(np.asarray(x,ty).tobytes()).decode()
J.update(vrai=1,p=en(np.round(Q*8000),'<i2'),n=en(np.round(N*127),'i1'),c=en(np.round(C*255),'u1'),u=en(np.round(np.clip(np.c_[px[:,0],1-px[:,1]],0,1)*65535),'<u2'),w=en(np.round(WD*255),'u1'),f=en(F,'<u2'),si=en(top,'u1'),sw=en(np.round(tw*255),'u1'),ub=en(np.round(np.clip(uv,0,1)*65535),'<u2'),wb=en(np.full(len(P),255),'u1'),tb='data:image/webp;base64,'+base64.b64encode(bb.getvalue()).decode())
json.dump(J,open(sortie,'w'));print(len(P),len(F),len(json.dumps(J))//1024,'Ko')
