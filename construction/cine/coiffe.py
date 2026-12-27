# coiffe.py : remet les poses rousses aux cheveux allégés (o/fsN) sur la toile exacte des anciennes (d/<src>), pour garder les repères du visage
import json,numpy as np,shutil,os,sys
from PIL import Image
D='/tmp/flux/d/';C=json.load(open('/tmp/flux/tetes/cadres.json'));R=json.load(open('/tmp/lv/reperes.json'));AV='/tmp/lv/avant_coiffe/';os.makedirs(AV,exist_ok=True)
for k in sys.argv[1:] or C:
    src=R['rousse'+k].get('src','rousse'+k);f=D+src+'_1.png'
    if not os.path.exists(AV+src+'_1.png'):shutil.copy(f,AV)
    old=Image.open(AV+src+'_1.png').convert('RGBA');c_=Image.open(D+f'fs{k}_1.png').convert('RGBA');bb=np.load(D+f'fs{k}_1_bb.npy');n=Image.new('RGBA',Image.open(f'/tmp/flux/tetes/fr{k}.png').size,(0,0,0,0));n.paste(c_,(int(bb[0]),int(bb[1])));W,H=old.size
    A=np.array(n).astype(float);r,g,b=A[...,0],A[...,1],A[...,2];mx=A[...,:3].max(-1);mn=A[...,:3].min(-1);s=(mx-mn)/(mx+1);h=(g-b)/(mx-mn+1e-6)
    q=(0 if k in '45' else 1)*np.clip((s-.52)/.14,0,1)*np.clip((.66-h)/.08,0,1)*(r>=mx);A[...,1]*=1-.20*q;A[...,2]*=1-.12*q;A[...,0]*=1-.05*q;A[...,3]=np.clip((A[...,3]-95)/150,0,1)*255;n=Image.fromarray(A.clip(0,255).astype('uint8'))
    # échelle et place : la toile d'origine est le cadre serré de l'ancien dessin ; on affine sur le visage et la tunique
    import cv2
    ref=Image.open(f'/tmp/flux/tetes/fr{k}.png').convert('L');fo=Image.new('RGBA',old.size,'#8a8a92');fo.alpha_composite(old);G=np.asarray(fo.convert('L'));best=(-1,)
    B=np.asarray(ref);cw,ch=B.shape[1],B.shape[0]
    for z in np.arange(.9,1.5,.005):
        t=cv2.resize(B[int(ch*.1):int(ch*.9),int(cw*.25):int(cw*.8)],None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
        P=np.pad(G,60,constant_values=138)
        if t.shape[0]>P.shape[0] or t.shape[1]>P.shape[1]:continue
        _,m,_,l=cv2.minMaxLoc(cv2.matchTemplate(P,t,cv2.TM_CCOEFF_NORMED))
        if m>best[0]:best=(m,z,l[0]-60-int(cw*.25)*z,l[1]-60-int(ch*.1)*z)
    m,z,x,y=best;print(k,src,old.size,'accord %.3f échelle %.3f place %d %d'%best)
    o=Image.new('RGBA',old.size,(0,0,0,0));nn=n.resize((round(n.width*z),round(n.height*z)),3);o.alpha_composite(nn.crop((max(0,round(-x)),max(0,round(-y)),nn.width,nn.height)),(max(0,round(x)),max(0,round(y))));o.save(f)
