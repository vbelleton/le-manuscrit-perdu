# phrases trop rapides ralenties, volumes ramenés à la même force : prépare egal.json (empreinte -> clip), appliqué par ed88.py
import json,hashlib,base64,subprocess,statistics as st
from concurrent.futures import ThreadPoolExecutor as P
W='/tmp/w/';s=open(W+'jeu/index.html').read();i=s.index('>',s.index('id="clips"'))+1;J=json.loads(s[i:s.index('</script>',i)]);K=json.load(open(W+'controle_cache.json'));R={x['k']:x for x in json.load(open(W+'controle.json'))}
try:E=json.load(open(W+'egal.json'))
except OSError:E={}
faits={hashlib.md5(b.encode()).hexdigest() for b in E.values()}
def f(kb):
    k,b=kb;h=hashlib.md5(b.encode()).hexdigest();m=K.get(h);x=R.get(k)
    if h in E or h in faits or not m or not x:return
    v=len(x['t'])/max(.3,m['s']);t=max(.8,21.5/v) if v>24 and len(x['t'])>11 else 1;g=max(-5,min(5,-18.6-m['db']))
    if t==1 and abs(g)<1.5:return
    o=subprocess.run(['ffmpeg','-v','error','-i','-','-af',(f'atempo={t:.3f},' if t<1 else '')+f'volume={g:.2f}dB,alimiter=limit=.93:level=0','-ac','1','-ar','32000','-b:a','64k','-f','mp3','-'],input=base64.b64decode(b),capture_output=True,check=True).stdout
    return h,base64.b64encode(o).decode(),x['t'][:30],round(t,2),round(g,1)
n=0
for r in P(4).map(f,J.items()):
    if r:E[r[0]]=r[1];n+=1;print(r[2:])
json.dump(E,open(W+'egal.json','w'));print(n,'ajustées')
