# gomme.py nom "x,y x,y ..." : efface proprement un polygone (coordonnées du dessin détouré)
import sys
from PIL import Image,ImageDraw,ImageChops
f=f'/tmp/flux/d/{sys.argv[1]}_1.png';i=Image.open(f);m=Image.new('L',(i.width*4,i.height*4),255)
ImageDraw.Draw(m).polygon([tuple(float(v)*4 for v in p.split(',')) for p in sys.argv[2].split()],fill=0);m=m.resize(i.size,1);i.putalpha(ImageChops.multiply(i.getchannel('A'),m));i.save(f)
