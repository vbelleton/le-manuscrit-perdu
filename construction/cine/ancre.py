# cale chaque pose sur la pose 1 du personnage : pieds d'abord, tête ensuite ; écrit pied (axe des appuis) et e (échelle) dans peints.json
import json,re,cv2,numpy as np,sys
J=json.load(open('/tmp/w/peints.json'));H=320
def sil(k,s=1):
    im=cv2.imread(f'/tmp/w/peints/{k}.webp',cv2.IMREAD_UNCHANGED)[...,3];h=int(round(H*s));w=max(4,round(im.shape[1]*h/im.shape[0]));a=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)>110
    return a
def pose(a,x):  # x : colonne de l'ancre
    c=np.zeros((H+20,900),bool);h,w=a.shape;x0=450-int(round(x));c[H+20-h:H+20,x0:x0+w]=a;return c
P=np.ones(H+20)[:,None];P[:int(20+H*.34)]=2.2;P[int(20+H*.86):]=3.5
G={}
for k in J:G.setdefault(re.sub(r'[\da-j]$','',k) if k not in('ange21','ange22','ange23') else 'ange2_',[]).append(k)
for g,L in G.items():
    r=L[0];a0=sil(r);k0=H/J[r]['h'];A=pose(a0,J[r]['pied']*k0);J[r]['e']=1;out=[]
    ref=J[r];ey=lambda v:((v['yx'][0]+v['yx'][2]/2-v['pied'])/v['h']*v['e'],v['yx'][1]/v['h']) if v.get('yx') else None
    for k in L[1:]:
        v=J[k];b=(0,)
        for s in np.arange(.94,1.045,.01):
            a=sil(k,s);p0=v['pied']/v['h']*H*s
            for d in range(-36,37):
                if not 0<=p0+d<a.shape[1]:continue
                B=pose(a,p0+d);i=((A&B)*P).sum()/((A|B)*P).sum()
                if i>b[0]:b=(i,s,p0+d)
        v['pied0']=v.get('pied0',v['pied']);v['pied']=round(b[2]/H/b[1]*v['h']);v['e']=round(float(b[1]),3)
        t=ey(v),ey(ref);v['t']=round(100*(t[0][0]-t[1][0]),1) if t[0] else 0;out.append((k,'recouvre',round(float(b[0]),2),'e',v['e'],'pied',v['pied0'],'->',v['pied'],'tête',round(100*(t[0][0]-t[1][0]),1) if t[0] else None))
    print(r);[print('  ',*o) for o in out]
json.dump(J,open('/tmp/w/peints_cale.json','w'))
