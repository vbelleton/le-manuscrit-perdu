# recale.py nom ref : retrouve le visage de « ref » dans la nouvelle pose et recopie ses repères au bon endroit
import sys,json,copy,numpy as np,cv2
from PIL import Image
D='/tmp/flux/d/'
def im(n):
    i=Image.open(D+n+'_1.png').convert('RGBA');b=Image.new('RGBA',i.size,'#889');b.alpha_composite(i);return np.asarray(b.convert('L'))
R=json.load(open('reperes.json'))
for a in sys.argv[1:]:
    n,r=a.split(':');j=copy.deepcopy(R[r]);x,y,t=j['boite'];A=im(r);B=im(n)
    ys=[p[1] for p in j['bouche']]+[e[1] for e in j['yeux']];xs=[p[0] for p in j['bouche']]+[e[0] for e in j['yeux']]
    f=lambda u,o:int(o+u*t/960)
    X0,X1,Y0,Y1=f(min(xs)-110,x),f(max(xs)+60,x),f(min(ys)-90,y),f(max(ys)+80,y);X0,Y0=max(X0,0),max(Y0,0);T=A[Y0:Y1,X0:X1];best=(-1,)
    for s in np.arange(.8,1.3,.02):
        for g in range(-24,25,4):
            h,w=T.shape;M=cv2.getRotationMatrix2D((w/2,h/2),g,s);W,H=int(w*s*.86),int(h*s*.86);M[0,2]+=W/2-w/2;M[1,2]+=H/2-h/2
            t2=cv2.warpAffine(T,M,(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);q=cv2.matchTemplate(B[:int(B.shape[0]*.45)],t2,cv2.TM_CCOEFF_NORMED);_,m,_,l=cv2.minMaxLoc(q)
            if m>best[0]:best=(m,s,g,l,W,H)
    m,s,g,l,W,H=best;cx,cy=l[0]+W/2,l[1]+H/2;ox,oy=(X0+X1)/2,(Y0+Y1)/2;c,z=np.cos(np.radians(-g)),np.sin(np.radians(-g))
    # la rotation de la tête est appliquée à chaque point autour du centre du visage ; la boîte ne porte que l'échelle
    bt=t*s;bx,by=cx+(x-ox)*s,cy+(y-oy)*s;px,py=(cx-bx)*960/bt,(cy-by)*960/bt
    rot=lambda p:[round(px+(p[0]-px)*c-(p[1]-py)*z,1),round(py+(p[0]-px)*z+(p[1]-py)*c,1)]
    for k in('bouche','devant'):
        if k in j:j[k]=[rot(p) for p in j[k]]
    j['yeux']=[rot(e)+e[2:4]+[round(e[4]-0*g,1)] for e in j['yeux']]
    j['boite']=[round(bx),round(by),round(bt)];j.pop('src',None);R[n]=j;print(n,'ressemblance %.2f échelle %.2f angle %d'%best[:3],j['boite'],j['bouche'])
json.dump(R,open('reperes.json','w'),ensure_ascii=False)
