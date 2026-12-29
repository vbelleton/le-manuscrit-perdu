# efface, sur les planches de bouches, les restes du coin de l'ancienne bouche (petits traits isolés à côté des lèvres)
import json,sys,cv2,numpy as np
from PIL import Image
P=json.load(open('peints.json'));out=sys.argv[1];n=0;SAUF=('prof','pere','jesus','noemi')
for k,p in P.items():
    if not p.get('at') or k.startswith(SAUF):continue
    im=Image.open(f'peints/{k}_b.webp').convert('RGBA');A=np.array(im);w=int(p['at'][2]*p['ae']);h=p['at'][3]*p['ae'];fait=0
    for f in range(int(A.shape[0]//h)):
        y0,y1=int(round(f*h)),int(round((f+1)*h));T=A[y0:y1,:w];rgb=T[...,:3].copy()
        if rgb.shape[0]<8:continue
        g=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY).astype(int);m=cv2.medianBlur(rgb,max(9,int(w*.16)|1));gm=cv2.cvtColor(m,cv2.COLOR_RGB2GRAY).astype(int)
        S=((gm-g)>11).astype('uint8');S[T[...,3]<200]=0;c,L,st,_=cv2.connectedComponentsWithStats(S,connectivity=8)
        if c<2:continue
        gros=1+int(np.argmax(st[1:,4]));M=np.zeros_like(S)
        for i in range(1,c):
            x,y,a,b,s=st[i]
            if i==gros or s<3 or s>w*w*.022 or a>w*.24 or b>w*.24:continue
            if y<=0 or y+b>=T.shape[0]*.62 or (x<=0 or x+a>=w) and b>w*.13:continue
            cx,cy=x+a/2,y+b/2
            gx,gy,ga,gb,_s=st[gros]
            if not(cy<gy+gb*.75 and (cx<gx or cx>gx+ga)):continue
            if (gm-g)[L==i].max()<19:continue
            M[L==i]=255
        if not M.any():continue
        M=cv2.dilate(M,np.ones((3,3),'uint8'),iterations=max(2,int(w*.02)));R=cv2.inpaint(rgb,M,4,cv2.INPAINT_TELEA);T[...,:3]=np.where(M[...,None]>0,R,rgb);fait+=1
    if fait:Image.fromarray(A).save(f'{out}/{k}_b.webp',quality=90,method=6);n+=1;print(k,fait,end=' ; ')
print(n)
