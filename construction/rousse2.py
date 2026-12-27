# la camarade rousse, remodelée d'après charte/reference.png : tunique à manches, parements jaunes, jambes courtes, grosses baskets. Tête et cheveux : rousse_tete.js
import json,base64,numpy as np
d=json.load(open('/tmp/w/modeles/eleve.json')) if 0 else json.load(open('/tmp/w/modeles_avant/eleve.json'))
rnd=np.random.RandomState(4);ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((np.asarray(v,float)-a)/(b-a),0,1))
os_={'cou':[0,1.13,-.01],'crane':[0,2.2,.1],'bassin':[0,.66,-.02],'ep1':[.17,1.03,-.01],'co1':[.335,.915,-.01],'ma1':[.49,.80,.03],'ep2':[-.17,1.03,-.01],'co2':[-.335,.915,-.01],'ma2':[-.49,.80,.03],'ha1':[.095,.60,-.01],'ge1':[.125,.375,.01],'pi1':[.145,.17,0],'ha2':[-.095,.60,-.01],'ge2':[-.125,.375,.01],'pi2':[-.145,.17,0],'pointe':[0,.79,-.09]}
V,Nn,C,SI,SW,F=[],[],[],[],[],[]
def h2(c):return np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
VERT,VERC,VERS,JAU,JAUS,BLEU,BLEUC,PEAU=map(h2,('#5b8a44','#7fa85a','#2f5a45','#cfa632','#94701f','#20264c','#3a447a','#f0b798'))
# touches de pinceau : un bruit étiré le long de la pièce
G=rnd.rand(64,64)
def br(u,v):
    u=np.asarray(u)%64;v=np.asarray(v)%64;i,j=np.floor(u).astype(int),np.floor(v).astype(int);a,b=u-i,v-j;a=a*a*(3-2*a);b=b*b*(3-2*b);g=lambda x,y:G[x%64,y%64];return(g(i,j)*(1-a)+g(i+1,j)*a)*(1-b)+(g(i,j+1)*(1-a)+g(i+1,j+1)*a)*b
def loft(cen,ex,ey,rx,ry,col,wei,K=36,ferme=(1,1),form=None):
    """anneaux : centres, axes, rayons ; col(i,a,p)->rgb ; wei(p,i)->[(os,poids)]"""
    n=len(cen);b=len(V);a=np.arange(K)/K*2*np.pi
    P=np.array([cen[i]+np.outer(np.cos(a),ex[i])*(rx[i] if form is None else rx[i]*form(i,a))[...,None]*1. if 0 else cen[i]+(np.cos(a)*(rx[i]*(1 if form is None else form(i,a))))[:,None]*ex[i]+(np.sin(a)*(ry[i]*(1 if form is None else form(i,a))))[:,None]*ey[i] for i in range(n)])
    dA=np.roll(P,-1,1)-np.roll(P,1,1);dI=np.gradient(P,axis=0);N=np.cross(dA,dI);c=P.mean(1,keepdims=True);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9
    if (N*(P-c)).sum()<0:N=-N
    for i in range(n):
        co=col(i,a,P[i])
        for k in range(K):
            V.append(P[i,k]);Nn.append(N[i,k]);C.append(co[k]);w=wei(P[i,k],i);w=sorted(w,key=lambda q:-q[1])[:4];w+= [(0,0)]*(4-len(w));SI.append([q[0] for q in w]);SW.append([q[1] for q in w])
    s=1
    e1=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]);
    if e1@N[0,0]<0:s=-1
    for i in range(n-1):
        for k in range(K):
            q,r=b+i*K+k,b+i*K+(k+1)%K;u,v=q+K,r+K
            for t in((q,u,r),(r,u,v)):F.append(t if s>0 else t[::-1])
    for bout,f in((0,ferme[0]),(n-1,ferme[1])):
        if f:
            z=len(V);m=P[bout].mean(0);V.append(m);d_=m-P[1 if bout==0 else n-2].mean(0);Nn.append(d_/(np.linalg.norm(d_)+1e-9));C.append(col(bout,a,P[bout]).mean(0));SI.append(SI[b+bout*K]);SW.append(SW[b+bout*K])
            for k in range(K):
                t=(b+bout*K+k,b+bout*K+(k+1)%K,z);nn=np.cross(P[bout,(k+1)%K]-P[bout,k],m-P[bout,k]);F.append(t if nn@d_>0 else (t[1],t[0],t[2]))
X=np.array([1.,0,0]);Y=np.array([0,1.,0]);Z=np.array([0,0,1.])
# ---- tunique
ys=np.r_[np.linspace(.545,.60,7),np.linspace(.62,.80,12),np.linspace(.815,.885,8),np.linspace(.90,1.06,11),np.linspace(1.075,1.15,7),1.165,1.185]
prof=[(.545,.292,.262),(.60,.278,.245),(.70,.232,.2),(.80,.176,.15),(.815,.172,.146),(.823,.181,.156),(.85,.184,.159),(.876,.181,.156),(.885,.172,.147),(.94,.182,.158),(1.02,.187,.154),(1.08,.168,.136),(1.12,.122,.108),(1.135,.108,.1),(1.145,.114,.106),(1.165,.111,.104),(1.185,.098,.092)]
rx=1.07*np.interp(ys,*zip(*[(a,b) for a,b,_ in prof]));rz=np.interp(ys,*zip(*[(a,c) for a,_,c in prof]))
def plis(a):return np.sin(5*a+.6)+.6*np.sin(8*a+2.1)+.35*np.sin(3*a)
def fo(i,a):
    k=float(ss(.8,.56,ys[i]));return 1+k*.062*plis(a)
cen=[np.array([0,y,-.012+.012*ss(.9,1.05,y)]) for y in ys]
def ct(i,a,p):
    y=ys[i];k=float(ss(.8,.58,y));n=br(a*7,y*5+9);pl=plis(a)*k
    c=VERT+(VERC-VERT)*np.clip(.15+.6*pl+1.2*(n-.45)+.35*ss(.95,1.08,y),0,1)[:,None];c=c+(VERS-c)*np.clip(-.45*pl+.55*(.45-n)+.55*float(ss(.79,.812,y)*(y<.82))+.5*float(ss(.93,.89,y)*(y>.88)),0,.85)[:,None]
    # plis de tissu au-dessus de la ceinture
    f=np.exp(-((np.sin(a*2+.4)*.05+.955-y)/.012)**2)*(np.sin(a)>-.2)*.4;c=c+(VERS-c)*f[:,None]
    j=(y<.567)
    if j:c=JAU+(JAUS-JAU)*np.clip(.9*(.55-br(a*9,y*30))+.25*(.819<y<.835),0,1)[:,None]
    if .567<y<.578:c=c*.72
    # ceinture de cuir, et col en V bordé d'un galon
    if .819<y<.88:c=h2('#b8692b')+(h2('#7d3f1c')-h2('#b8692b'))*np.clip(.9*(.6-br(a*9,y*40))+.5*(y<.832),0,1)[:,None]
    dv=np.abs(np.angle(np.exp(1j*(a-np.pi/2))));yv=1.142-.092*np.exp(-(dv/.36)**2)
    c=np.where((y>yv)[:,None],PEAU*(.93+.08*br(a*4,y*9))[:,None],np.where((y>yv-.012)[:,None],JAU*.8,c))
    # boucle de ceinture
    return c*(1-.16*np.clip(-np.sin(a),0,1))[:,None]
def wt(p,i):
    k=float(ss(.74,.56,p[1]))*.5;d_=float(ss(-.08,.08,p[0]));return[(0,1-k),(6,k*d_),(8,k*(1-d_))]
# l'ourlet ondule
c0=len(V);loft(cen,[X]*len(ys),[Z]*len(ys),rx,rz,ct,wt,K=64,ferme=(0,1),form=fo)
for i in range(c0,len(V)):
    k=float(ss(.8,.55,V[i][1]));a=np.arctan2(V[i][2],V[i][0]);V[i]=V[i]+np.array([0,k*(.024*np.sin(2*a+.8)+.012*np.sin(5*a)),0])
# dessous sombre de la jupe
loft([np.array([0,.60,-.012]),np.array([0,.605,-.012])],[X]*2,[Z]*2,[.255,.06],[.225,.06],lambda i,a,p:np.tile(VERS*.5,(len(a),1)),wt,K=40,ferme=(0,1))
# cou
loft([np.array([0,y,-.012]) for y in(1.12,1.18,1.26)],[X]*3,[Z]*3,[.085]*3,[.085]*3,lambda i,a,p:np.tile(PEAU*(.86,.7,.7),(len(a),1)),lambda p,i:[(0,.4),(1,.6)],K=20)
# ---- membres en tuyau souple
def ruban(pts,r,col):
    # galon cousu : un fin boudin qui suit la surface de la tunique
    n=len(pts);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];o=pts-np.array([0,0,-.005]);o[:,1]=0;o/=np.linalg.norm(o,axis=1)[:,None];u=np.cross(t,o)
    loft(list(pts),list(o),list(u),[r*.7]*n,[r]*n,lambda i,a,p:np.tile(col*(.9+.2*float(br(np.array([i*.5]),np.array([3.]))[0])),(len(a),1)),wt,K=8,ferme=(0,0))
ga=np.linspace(np.pi/2-np.pi,np.pi/2+np.pi,61);gy=1.138-.092*np.exp(-((ga-np.pi/2)/.36)**2)
sur=lambda a,y,d:np.stack([(np.interp(y,ys,rx)+d)*np.cos(a),y,-.012+.012*ss(.9,1.05,y)+(np.interp(y,ys,rz)+d)*np.sin(a)],1)
ruban(sur(ga,gy,.004),.011,JAU)
# boucle : un cadre doré sur le cuir
bt=np.linspace(0,2*np.pi,25);bc=lambda v:np.sign(v)*np.abs(v)**.35
ruban(sur(1.35+.15*bc(np.cos(bt)),.85+.034*bc(np.sin(bt)),.007),.0085,h2('#f0cf7a'))
def membre(pts,rs,n,col,wei,K=26,plat=1.,ferme=(1,1)):
    pts=np.array(pts);t=np.linspace(0,len(pts)-1,n);from_=lambda q:np.array([np.interp(t,range(len(pts)),q[:,j]) for j in range(3)]).T
    P=from_(pts)
    for _ in range(3):P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];ey=Z-T*(T@Z)[:,None];ey/=np.linalg.norm(ey,axis=1)[:,None];ex=np.cross(ey,T);r=np.interp(t,np.linspace(0,len(pts)-1,len(rs)),rs);loft(P,ex,ey,r,r*plat,lambda i,a,p:col(i/(n-1),a,p),wei,K=K,ferme=ferme)
for s,ep,co,ma,mi in((1,2,3,1,14),(-1,4,5,2,16)):
    A,B,D=[np.array(os_[k+str(ma)]) for k in('ep','co','ma')];u=(D-A)/np.linalg.norm(D-A);L=np.linalg.norm(D-A)
    def wb(p,i,u=u,A=A,L=L,ep=ep,co=co):
        x=(p-A)@u;k=float(ss(.02,L-.1,x));e=float(ss(-.075,.03,x));return[(0,1-e),(ep,e*(1-k)),(co,e*k)]
    def cs(t,a,p):
        n=br(a*4,t*7+3*s);pl=np.sin(t*26+np.sin(a)*2)*np.exp(-((t-.55)/.16)**2);c=VERT+(VERC-VERT)*np.clip(.25+.9*(n-.45)+.35*pl,0,1)[:,None];c=c+(VERS-c)*np.clip(.6*(.45-n)-.35*pl+.5*float(ss(.17,.0,t)),0,.8)[:,None]
        if t>.955:c=JAU+(JAUS-JAU)*np.clip(.9*(.55-br(a*5,t*30)),0,1)[:,None]
        if .94<t<=.955:c=c*.7
        return c
    membre([A-u*.09+Y*.0,A+u*.02,B,D-u*.028],[.066,.081,.077,.07,.067,.068,.071,.075,.079],34,cs,wb,ferme=(1,1))
for s,ha,ge,n in((1,6,7,'1'),(-1,8,9,'2')):
    A,B,D=[np.array(os_[k+n]) for k in('ha','ge','pi')]
    def wl(p,i,A=A,B=B,D=D,ha=ha,ge=ge):
        k=float(ss(B[1]+.13,B[1]-.13,p[1]));return[(ha,1-k),(ge,k)]
    def cl(t,a,p):
        nn=br(a*6,t*2.5+7*s);g=np.exp(-((t-.55)/.05)**2)*(np.sin(a)>.2);c=BLEU+(BLEUC-BLEU)*np.clip(.1+1.0*(nn-.42)+.5*g,0,1)[:,None];return c*(1-.35*float(ss(.88,1,t))-.4*float(ss(.2,0,t))-.25*np.exp(-((t-.62)/.03)**2)*(np.sin(a)>.1)[...])[:,None]
    membre([A+Y*.06,A,B,D-Y*.02],[.092,.090,.077,.069,.066,.058,.054],26,cl,wl,ferme=(1,1))
    # basket : grosse, ronde, semelle épaisse, languette et lacets
    pi=12 if n=='1' else 13;x0=D[0]+.008*s;zs=np.linspace(-1,1,30);b0=len(V)
    zz=-.105+(zs+1)/2*.36;hw=np.interp(zz,[-.105,-.09,-.04,.04,.12,.19,.235,.255],[.02,.058,.082,.084,.1,.1,.07,.02]);ht=np.interp(zz,[-.105,-.09,-.05,.02,.08,.15,.2,.235,.255],[.05,.12,.172,.180,.158,.145,.125,.09,.045])
    def fs(i,a):return 1/(np.abs(np.cos(a))**2.6+np.abs(np.sin(a))**2.6)**(1/2.6)
    def cb(i,a,p):
        nb=br(p[:,2]*30,p[:,0]*30+a*2);c=h2('#f6f3f4')+(h2('#b9afd2')-h2('#f6f3f4'))*np.clip(1.1*(.5-nb)+.5*ss(.09,.03,p[:,1]),0,1)[:,None]
        c=np.where((p[:,1]<.052)[:,None],h2('#dcd3dc')*(.9+.15*nb)[:,None],c);c=np.where((np.abs(p[:,1]-.055)<.007)[:,None],h2('#8d83a6'),c);return c
    loft([np.array([x0+.012*s*ss(0,.2,z),h/2,z]) for z,h in zip(zz,ht)],[X]*30,[Y]*30,hw,ht/2,cb,lambda p,i,pi=pi:[(pi,1)],K=40,form=fs)
    for yy,rr,cc in((.172,.078,'#e4dcea'),):
        loft([np.array([D[0],yy+q,-.012]) for q in(-.03,-.012,.012,.026)],[X]*4,[Z]*4,[rr*.9,rr,rr,rr*.86],[rr*.95,rr*1.08,rr*1.08,rr*.9],lambda i,a,p:h2(cc)*(.86+.2*br(a*3,i+yy*60))[:,None],lambda p,i,pi=pi:[(pi,1)],K=24)
    for q in range(3):
        z=.055+q*.036;y=float(np.interp(z,zz,ht))+.002;pts=[np.array([x0+(t-.5)*.09,y-.022*(2*t-1)**2,z+.012*(1 if q%2 else -1)*(t-.5)]) for t in np.linspace(0,1,7)]
        loft(pts,[Y]*7,[Z]*7,[.009]*7,[.010]*7,lambda i,a,p:np.tile(h2('#a79bc0'),(len(a),1)),lambda p,i,pi=pi:[(pi,1)],K=8)
# jambes plus longues, à la proportion des autres : le tibia et la cuisse s'étirent, chaussures et buste gardent leur forme
AL=.17;mont=lambda y:np.where(y<=.2,y,np.where(y<.56,.2+(y-.2)*(1+AL/.36),y+AL))
V=np.array(V);V[:,1]=mont(V[:,1]);os_={k:[v[0],float(mont(np.float64(v[1]))),v[2]] for k,v in os_.items()}
Nn=np.array(Nn);C=np.array(C);F=np.array(F);SI=np.array(SI);SW=np.array(SW);n=len(V);print('sommets',n,'faces',len(F))
b=lambda a:base64.b64encode(a.tobytes()).decode();vide='data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'
o={'p':b(np.round(V*8000).astype('<i2')),'n':b(np.clip(np.round(Nn*127),-127,127).astype('i1')),'c':b(np.clip(C,0,255).round().astype('u1')),'u':b(np.zeros((n,2),'<u2')),'w':b(np.zeros(n,'u1')),'f':b(F.astype('<u2')),'si':b(SI.astype('u1')),'sw':b(np.round(SW*255).astype('u1')),'os':os_,'yeux':[],'peau':'#f3b795','t':vide,'tb':vide,'sculpte':1}
json.dump(o,open('/tmp/w/modeles/eleve.json','w'),separators=(',',':'))
