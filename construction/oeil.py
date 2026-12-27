# ajoute l'oeil fermé qui manquait au garçon endormi (dessiné en grand, puis réduit)
from PIL import Image,ImageDraw,ImageFilter
import sys,math
src,dst=sys.argv[1:3];im=Image.open(src).convert('RGB');X,Y,K=900,240,3.9;S=12
box=(935,320,985,365);w,h=box[2]-box[0],box[3]-box[1];L=Image.new('L',(w*S,h*S),0);d=ImageDraw.Draw(L)
P=lambda x,y:((X+x/K-box[0])*S,(Y+y/K-box[1])*S)
# paupière : arc creux du coin externe au coin interne, parallèle à l'autre oeil
a,b=(196,366),(272,418);ux,uy=b[0]-a[0],b[1]-a[1];n=math.hypot(ux,uy);nx,ny=-uy/n,ux/n
pt=lambda t:(a[0]+ux*t+nx*15*4*t*(1-t),a[1]+uy*t+ny*15*4*t*(1-t))
def trait(p,q,e0,e1):
    for i in range(41):
        k=i/40;x,y=P(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k);r=(e0+(e1-e0)*k)*S/K/2;d.ellipse((x-r,y-r,x+r,y+r),fill=255)
for i in range(80):
    t=i/80;e=4.2+4.6*math.sin(math.pi*min(1,t*.8+.15));trait(pt(t),pt(t+1/80),e,e)
for t,l,o in((.04,15,-.5),(.2,17,-.3),(.38,18,-.12),(.56,18,.05),(.73,16,.2),(.88,13,.35)):
    p=pt(t);vx,vy=nx+o*ux/n,ny+o*uy/n;trait(p,(p[0]+vx*l,p[1]+vy*l),6.6,2.6)
m=L.resize((w,h),Image.LANCZOS)
# léger modelé de la paupière au-dessus du trait, comme sur l'autre oeil
O=Image.new('L',(w*S,h*S),0);D=ImageDraw.Draw(O);c=pt(.5);c=(c[0]-nx*17,c[1]-ny*17);D.polygon([P(c[0]+ux*.5*math.cos(q/9)+nx*20*math.sin(q/9),c[1]+uy*.5*math.cos(q/9)+ny*20*math.sin(q/9)) for q in range(57)],fill=38);O=O.filter(ImageFilter.GaussianBlur(9)).resize((w,h),Image.LANCZOS)
z=im.crop(box);z.paste((214,150,128),(0,0),O);z.paste((34,20,22),(0,0),m);im.paste(z,box[:2]);im.save(dst,quality=95,method=6)
