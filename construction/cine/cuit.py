# prépare un dessin pour le jeu : corps au repos (bouche fermée), planche des bouches, paupières fermées -> jeu/peints + peints.json
import sys,json,os,numpy as np
from PIL import Image
sys.path.insert(0,'/tmp/lv');os.chdir('/tmp/lv')
from visages import charge
D='/tmp/flux/d/';OUT='/tmp/w/peints/';os.makedirs(OUT,exist_ok=True);R=json.load(open('reperes.json'));HM=760
F='XABCDEFGH'
def cuit(k):
    j=R[k];src=j.get('src',k);p=Image.open(D+src+'_1.png').convert('RGBA');W,H=p.size;s=min(1,HM/H);v={'w':W,'h':H}
    a=np.asarray(p.getchannel('A'))[int(H*.94):].max(0);xs=np.nonzero(a>120)[0];v['pied']=round(float(j.get('pied',(xs.min()+xs.max())/2)));v['e']=j.get('e',1)
    def petit(i,q=88,n=k):i.resize((max(1,round(i.width*s)),max(1,round(i.height*s))),1).save(OUT+n+'.webp',quality=q,method=6)
    if 'bouche' not in j:petit(p);return k,v
    V=charge(src,j);x,y,t=j['boite'];b=V['perso'](V['F']['X']);petit(b);B=np.asarray(b).astype(int);I={f:V['perso'](V['F'][f]) for f in F[1:]};c=V['perso'](V['F']['X'],1)
    def zone(L):
        d=max((np.abs(np.asarray(i).astype(int)-B).sum(-1)>24 for i in L),key=lambda m:0) if 0 else np.any([np.abs(np.asarray(i).astype(int)-B).sum(-1)>24 for i in L],0);ys,xs=np.nonzero(d);return [int(xs.min())-3,int(ys.min())-3,int(xs.max()-xs.min())+7,int(ys.max()-ys.min())+7]
    # tailles multiples d'un pas, pour tomber juste une fois réduites
    at=zone(I.values());yx=zone([c]);ae=min(1,int(-(-s*4//1))/4);at[2]+=(-at[2])%4;at[3]+=(-at[3])%4;yx[2]+=(-yx[2])%4;yx[3]+=(-yx[3])%4
    cr=lambda i,z:i.crop((z[0],z[1],z[0]+z[2],z[1]+z[3])).resize((round(z[2]*ae),round(z[3]*ae)),1)
    o=Image.new('RGBA',(round(at[2]*ae)+2+round(yx[2]*ae),max(round(at[3]*ae)*9,round(yx[3]*ae))),(0,0,0,0))
    for n,f in enumerate(F[1:],1):o.paste(cr(I[f],at),(0,round(n*at[3]*ae)))
    o.paste(cr(b,at),(0,0));o.paste(cr(c,yx),(round(at[2]*ae)+2,0));o.save(OUT+k+'_b.webp',quality=90,method=6);v.update(at=at,yx=yx,ae=ae);return k,v
if __name__=='__main__':
    f='/tmp/w/peints.json';J=json.load(open(f)) if os.path.exists(f) else {}
    for k in sys.argv[1:] or R:
        n,v=cuit(k);v['e']=R[k].get('e') or round(v['h']/J.get(n[:-1]+'1',v)['h'],3);J[n]=v;print(n,v,os.path.getsize(OUT+n+'.webp')//1024,'Ko',flush=True)
    json.dump(J,open(f,'w'))
