# teinte.py nom ref : ramène la couleur du pull (turquoise) d'une pose à celle du dessin de référence
import sys,numpy as np
from PIL import Image
D='/tmp/flux/d/'
def m(a):
    r,g,b,A=[a[...,i].astype(int) for i in range(4)]
    y=np.arange(a.shape[0])[:,None]/a.shape[0]
    return (A>200)&(g>r+30)&(b>r+15)&(abs(g-b)<70)&(y>.15)&(y<.62)&(g>90)
n,ref=sys.argv[1:3]
a=np.array(Image.open(D+n+'_1.png').convert('RGBA'));r=np.array(Image.open(D+ref+'_1.png').convert('RGBA'))
M,Q=m(a),m(r);k=np.median(r[Q][:,:3],0)/np.median(a[M][:,:3],0)
L=np.array([.3,.59,.11]);q=np.median(a[M][:,:3],0);e=np.clip((L*np.median(r[Q][:,:3],0)).sum()/(L*q).sum(),.9,1.12);k=k*(L*q).sum()/(L*q*k).sum()*e
print(n,M.sum(),np.median(a[M][:,:3],0),np.median(r[Q][:,:3],0))
import json
P=json.load(open('/tmp/lv/reperes.json'))[n];x,y,t=P['boite'];Y,X=np.mgrid[:a.shape[0],:a.shape[1]];w=np.array(Image.fromarray((M*255).astype('uint8')).filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(1.2)))/255.
for e in P['yeux']:w[((X-x-e[0]*t/960)/(e[2]*t/960*1.1))**2+((Y-y-e[1]*t/960)/(e[3]*t/960*1.1))**2<1]=0
w=w[...,None]
c=a[...,:3]*(1-w+w*k);a[...,:3]=np.clip(c,0,255);Image.fromarray(a).save(D+n+'_1.png')
