# un visage parlant par dessin : poses.json donne, pour chaque pose, la boîte du visage, les coins de la bouche et les yeux (repère de la boîte agrandie à 960)
import json,math
SRC=open('/tmp/lv/bouchev.py').read()
def poly(c):
    cx,cy,rx,ry,r=c;r=math.radians(r);return [(cx+rx*math.cos(a)*math.cos(r)-ry*math.sin(a)*math.sin(r),cy+rx*math.cos(a)*math.sin(r)+ry*math.sin(a)*math.cos(r)) for a in[i*math.pi/10 for i in range(20)]]
def cil(c):
    cx,cy,rx,ry,r=c;t=math.tan(math.radians(r));return [(cx-rx*1.1,cy+ry*.35-rx*t),(cx-rx*.5,cy+ry*1.05),(cx+rx*.5,cy+ry*1.1),(cx+rx*1.05,cy+ry*.4+rx*t*.5)]
def charge(k,j):
    x,y,t=j['boite'];A,B=j['bouche'];s=SRC;S=960/t
    i=s.index("BX=(");e=s.index("\n",i);s=s[:i]+f"BX=({x},{y},{x+t},{y+t});S={S}"+s[e:]
    s=s.replace("(BX[2]-BX[0])*S,(BX[3]-BX[1])*S","960,960").replace("volC_1.png",k+"_1.png")
    i=s.index("A=np.array([");e=s.index(";L=",i);s=s[:i]+f"A=np.array({[float(v) for v in A]});B=np.array({[float(v) for v in B]})"+s[e:]
    i=s.index("d.polygon([(458");e=s.index(",fill=255)",i);dx,dy=B[0]-A[0],B[1]-A[1];L=math.hypot(dx,dy);ux,uy=dx/L,dy/L;h=j.get('bas',200)
    P=[(-.14,18),(-.13,-22),(-.03,-34),(.14,-34),(.35,-12),(.7,-6),(.94,-22),(1.05,-6),(1.04,45),(.9,h*.62),(.78,h),(.28,h),(.1,h*.7),(0,h*.4)]
    if 'efface' in j:P=j['efface']
    s=s[:i]+"d.polygon("+repr([(A[0]+ux*L*u-uy*v,A[1]+uy*L*u+ux*v) for u,v in P])+s[e:]
    i=s.index("for pol,b in((");e=s.index("):\n",s.index("[(724,425)"));s=s[:i]+"for pol,b in("+",".join(repr((poly(c),cil(c))) for c in j['yeux'])+","+s[e:]
    if 'pad' in j:s=s.replace('width=62 if q>.6','width=%d if q>.6'%j['pad'])
    if j.get('sanslevre'):s=s.replace('width=11);im.alpha','width=1);im.alpha')
    if 'peau' in j:s=s.replace("'#f6cfaa'",repr(j['peau']))
    r=j.get('ouvre',min(1,max(.6,L/281*1.05)));i=s.index('N=nu()');s=s[:i]+f"F={{k:v*np.array([{r},1,{r*j.get('sourire',1)},{r},{r},1]) for k,v in F.items()}}\n"+s[i:]
    s=s[:s.index("if __name__")];g={'__name__':'v'};exec(s,g)
    A0=g['P0'].getchannel('A').copy();per0=g['perso']
    def coupe(k,q=0):i=per0(k,q);i.putalpha(A0);return i
    g['perso']=coupe
    if 'devant' in j:      # ce qui passe devant la bouche (moustache) : repris du dessin
        from PIL import Image,ImageDraw,ImageFilter
        P=g['P0'];per=g['perso'];m=Image.new('L',(960,960),0);ImageDraw.Draw(m).polygon([tuple(q) for q in j['devant']],fill=255);m=m.filter(ImageFilter.GaussianBlur(3)).resize((t,t),1);M=Image.new('L',P.size,0);M.paste(m,(x,y))
        def dev(k,q=0):i=per(k,q);return Image.composite(P,i,M)
        g['perso']=dev
    return g
