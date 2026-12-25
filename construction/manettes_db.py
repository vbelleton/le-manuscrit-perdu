# condense SDL_GameControllerDB (licence zlib) : fabricant+modèle -> plan des commandes, par système
import json,zlib,base64
F=['a','b','x','y','leftshoulder','rightshoulder','lefttrigger','righttrigger','start','back','dpleft','dpright','dpup','dpdown','leftx','lefty'];T=[];I={};D={'M':{},'W':{},'L':{}};P={'Mac OS X':'M','Windows':'W','Linux':'L'}
for l in open('/tmp/w/gcdb.txt'):
    if l[0] in '#\n':continue
    q=l.strip().split(',');g=q[0];m=dict(x.split(':',1) for x in q[2:] if ':' in x);p=P.get(m.get('platform'))
    if not p or len(g)!=32 or g[12:16]!='0000' or g[20:24]!='0000' and p!='L':pass
    if not p:continue
    v=g[10:12]+g[8:10];d=g[18:20]+g[16:18]
    if v=='0000':continue
    r=','.join(m.get(k,'').replace('h0.','h').replace('~','') for k in F)
    if r not in I:I[r]=len(T);T.append(r)
    D[p].setdefault(v+d,I[r])
print({k:len(v) for k,v in D.items()},len(T),len({x for v in D.values() for x in v}))
b=json.dumps({'T':T,**D},separators=(',',':'));z=zlib.compressobj(9,zlib.DEFLATED,-15);c=z.compress(b.encode())+z.flush();open('/tmp/w/manettes.b64','w').write(base64.b64encode(c).decode());print(len(b),len(c)*4//3)
