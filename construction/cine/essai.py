# essai.py noms... : corps cuit + bouches posées + paupières, pour contrôle
import sys,json
from PIL import Image
J=json.load(open('/tmp/w/peints.json'));P='/tmp/w/peints/'
o=Image.new('RGB',(1800,900*len(sys.argv[1:])),'#d8c090')
for l,n in enumerate(sys.argv[1:]):
    v=J[n];b=Image.open(P+n+'.webp').convert('RGBA').resize((v['w'],v['h']),1);k=b.copy();k.thumbnail((640,880));o.paste(k,(5,l*900+10),k)
    if 'at' not in v: continue
    m=Image.open(P+n+'_b.webp').convert('RGBA');x,y,w,h=v['at'];a=v['ae'];X,Y,W,H=v['yx'];cx=x+w/2;cy=y+h/2-30
    def tete(i):return i.crop((int(cx-110),int(cy-110),int(cx+110),int(cy+110))).resize((370,370),1)
    L=[]
    for f in range(0,5):
        i=b.copy();r=m.crop((0,round(f*h*a),round(w*a),round(f*h*a)+round(h*a))).resize((w,h),1)
        if f:i.paste(r,(x,y),r)
        L.append(tete(i))
    i=b.copy();q=m.crop((round(w*a)+2,0,round(w*a)+2+round(W*a),round(H*a))).resize((W,H),1);i.paste(q,(X,Y),q);L.append(tete(i))
    for z,i in enumerate(L):o.paste(i,(660+(z%3)*378,l*900+20+(z//3)*400),i)
o.save('essai.jpg',quality=88)
