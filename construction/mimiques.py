# expressions des modèles du jeu : la bouche peinte est effacée (peau reconstituée) puis redessinée en trois versions
import json,base64,io,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFilter
# boîte de la bouche peinte, en centièmes de l'écart entre les yeux : x0,x1,y0,y1 ; largeur du sourire doux ; lèvre
B={'heros':(97,163,147,168),'heroine':(94,171,145,188),'eleve':(77,177,150,197),'garcon':(79,183,145,180),'ami':(88,185,149,182),'fille':(86,182,145,172),
'ruth':(94,179,164,197),'anne':(96,178,152,184),'david':(87,183,168,207),'daniel':(96,161,144,172),'ange':(96,181,167,193),'malade1':(94,179,167,192)}
S=6;MX,MY=26,16  # marge autour de la bouche
def courbe(d,pts,r,c):
    n=len(pts)
    for i,(x,y) in enumerate(pts):
        k=r*(.45+.75*np.sin(np.pi*min(1,max(0,i/(n-1)))));d.ellipse((x-k,y-k,x+k,y+k),fill=c)
planche=[];R={}
for n,(x0,x1,y0,y1) in B.items():
    d=json.load(open(f'modeles/{n}.json'));im=Image.open(io.BytesIO(base64.b64decode(d['t'].split(',')[1]))).convert('RGB');W,H=im.size
    y=d['yeux'];ex=(y[0][0]+y[1][0])/2*W;ey=(1-y[0][1])*H;sp=(y[1][0]-y[0][0])*W
    ox=int(ex-sp*1.3);oy=int(ey-sp*.9);u=sp/100
    z=[ox+(x0-MX)*u,oy+(y0-MY)*u,ox+(x1+MX)*u,oy+(y1+MY)*u];z=[int(z[0]),int(z[1]),int(z[2])+1,int(z[3])+1]
    c=im.crop(z).resize(((z[2]-z[0])*S,(z[3]-z[1])*S),Image.LANCZOS);w,h=c.size;U=u*S
    X=lambda a:(ox+a*u-z[0])*S;Y=lambda a:(oy+a*u-z[1])*S
    # masque un peu plus large que la bouche, coins relevés compris
    m=Image.new('L',(w,h),0);g=ImageDraw.Draw(m);ym=y0+(y1-y0)*.35;forme=lambda g,e:(g.rounded_rectangle((X(x0-5-e),Y(y0-5-e),X(x1+5+e),Y(ym+4)),radius=U*6,fill=255),g.pieslice((X(x0-6-e),Y(2*ym-y1-7-e),X(x1+6+e),Y(y1+5+e)),0,180,fill=255));forme(g,0)
    A=np.array(c)[:,:,::-1];q=4;a=cv2.resize(A,(w//q,h//q),interpolation=cv2.INTER_AREA);mm=np.array(m.resize((w//q,h//q)))>20
    lu=a.mean(2);med=np.median(lu[~mm]);sale=mm|(lu<med*.72);sale=cv2.dilate(sale.astype('uint8'),np.ones((3,3)))>0;peau=cv2.inpaint(a,(sale*255).astype('uint8'),9,cv2.INPAINT_TELEA);fl=cv2.GaussianBlur(peau,(0,0),5);e=cv2.GaussianBlur(mm.astype('f4'),(0,0),1.5)[...,None]
    peau=(peau*(1-e)+fl*e);rng=np.random.default_rng(3);gr=cv2.GaussianBlur(rng.normal(0,1,mm.shape).astype('f4'),(0,0),1.2)[...,None];peau=np.clip(peau+gr*4*e,0,255).astype('uint8')
    base=Image.fromarray(cv2.resize(peau,(w,h),interpolation=cv2.INTER_CUBIC)[:,:,::-1])
    t=np.array(base)[int(Y((y0+y1)/2)),w//2].astype(float);trait=tuple(int(v) for v in t*np.array([.3,.17,.17])+np.array([14,3,8]));ombre=tuple(int(v) for v in t*np.array([.84,.74,.72]));levre=tuple(int(v) for v in np.minimum(255,t*np.array([.95,.72,.68])+np.array([12,0,0])))
    cx,cy=(X(x0)+X(x1))/2,Y(y0+(y1-y0)*.42);L=min((x1-x0)/2,36)*U;F=[]
    alpha=Image.new('L',(w,h),0);forme(ImageDraw.Draw(alpha),1);alpha=alpha.filter(ImageFilter.GaussianBlur(U*1.6))
    for k in('doux','effort','oh'):
        f=base.copy();g=ImageDraw.Draw(f);T=np.linspace(-1,1,90)
        if k=='doux':
            l=L*.62;courbe(g,[(cx+a*l*.5,cy+U*13+U*1.5*(1-a*a)) for a in T],U*1.7,levre);f=f.filter(ImageFilter.GaussianBlur(U*1.2));g=ImageDraw.Draw(f)
            courbe(g,[(cx+a*l,cy+U*5.5*(1-a*a)-U*1.2*abs(a)**6) for a in T],U*1.75,trait)
        else:
            l,hh,b=(L*.42,U*9.5,.25) if k=='effort' else (L*.24,U*10,0)
            haut=[(cx+a*l,cy-hh*.55*np.sqrt(max(0,1-abs(a)**2.6))+hh*b*(1-a*a)) for a in T];bas=[(cx+a*l,cy+hh*np.sqrt(max(0,1-abs(a)**2.4))) for a in T[::-1]]
            P=haut+bas;v=Image.new('L',(w,h),0);ImageDraw.Draw(v).polygon(P,fill=255);i=Image.new('RGB',(w,h),(74,18,28));gi=ImageDraw.Draw(i)
            gi.ellipse((cx-l*.75,cy+hh*.35,cx+l*.75,cy+hh*1.6),fill=(206,92,88))
            if k=='effort':gi.polygon([(cx-l,cy-hh)]+[(x,yy+hh*.42) for x,yy in haut]+[(cx+l,cy-hh)],fill=(250,243,230))
            f.paste(i,(0,0),v);g=ImageDraw.Draw(f)
            for x,yy in P:g.ellipse((x-U*1.5,yy-U*1.5,x+U*1.5,yy+U*1.5),fill=trait)
            courbe(g,[(cx+a*l*.55,cy+hh+U*5) for a in T],U*1.1,ombre)
        f.putalpha(alpha);F.append(f)
    r=3;fw,fh=w*r//S,h*r//S;at=Image.new('RGBA',(fw*3,fh))
    for i,f in enumerate(F):at.paste(f.resize((fw,fh),Image.LANCZOS),(i*fw,0))
    bf=io.BytesIO();at.save(bf,'WEBP',quality=86,method=6)
    R[n]={'i':'data:image/webp;base64,'+base64.b64encode(bf.getvalue()).decode(),'z':[round(z[0]/W,5),round(1-z[3]/H,5),round((z[2]-z[0])/W,5),round((z[3]-z[1])/H,5)]}
    v=im.crop((ox,oy,ox+int(sp*2.6),oy+int(sp*2.6)));li=[v.resize((230,230),3)]
    for f in F:
        q=im.convert('RGBA');q=q.resize((W*3,H*3),3);q.alpha_composite(f.resize(((z[2]-z[0])*3,(z[3]-z[1])*3),3),(z[0]*3,z[1]*3));li.append(q.crop((ox*3,oy*3,(ox+int(sp*2.6))*3,(oy+int(sp*2.6))*3)).convert('RGB').resize((230,230),3))
    planche.append(li)
json.dump(R,open('mimiques.json','w'));print(len(open('mimiques.json').read()))
o=Image.new('RGB',(230*8,230*6))
for i,l in enumerate(planche):
    for j,m in enumerate(l):o.paste(m,((i%2)*920+j*230,i//2*230))
o.save('/tmp/vis.png')
