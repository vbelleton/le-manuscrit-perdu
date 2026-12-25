# contrôle des voix par risques : ce que l'on peut mesurer sans oreille, regroupé par motif déjà rencontré
import sys,json,glob,re,base64,subprocess,difflib,statistics as st,numpy as np,os
sys.path.insert(0,'/tmp/w/tts');W='/tmp/w/'
s=open(W+'jeu/index.html').read();i=s.index('>',s.index('id="clips"'))+1;J=json.loads(s[i:s.index('</script>',i)])
Q={}
for f in glob.glob(W+'tts/prises/*.json')+glob.glob(W+'tts/st_out/*.json'):
    q=json.load(open(f));o=Q.setdefault(q['k'],{'t':q['t'],'p':[]});o['p']+=[v for v in q.get('p',{}).values()]
C=W+'controle_cache.json';K=json.load(open(C)) if os.path.exists(C) else {}
import hashlib;H=lambda t:hashlib.md5(t.encode()).hexdigest()
ec=None;R=[]
for k,b in J.items():
    q=Q.get(k)
    if not q:print('sans texte',k[:50]);continue
    h=H(b)
    if h not in K:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar','16000','-f','f32le','-'],input=base64.b64decode(b),capture_output=True).stdout,'float32')
        e=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same')+1e-12);a=np.where(e>.012)[0];z=x[a[0]:a[-1]] if len(a) else x
        # hauteur de la voix, par autocorrélation sur les passages sonores
        P=[]
        for j in range(0,len(z)-1024,640):
            w=z[j:j+1024]
            if np.sqrt((w**2).mean())<.03:continue
            w=w-w.mean();c=np.correlate(w,w,'full')[1023:];l=np.argmax(c[40:230])+40
            if c[l]>.45*c[0]:P.append(16000/l)
        m=next((v for v in q['p'] if v['b']==b),{});d,en=m.get('d'),m.get('e')
        if en is None:
            if ec is None:from st import ecoute as ec
            en=ec(np.concatenate([x,np.zeros(8000,'float32')]),16000)
        K[h]={'e':en,'s':round(len(z)/16000,2),'hz':round(float(st.median(P)),1) if len(P)>4 else 0,'db':round(float(20*np.log10(np.sqrt((z**2).mean())+1e-9)),1),'pic':round(float(abs(x).max()),2),'trou':round(max([0]+[int(g) for g in np.diff(np.where(e[a[0]:a[-1]]>.012)[0])])/16000,2) if len(a) else 9}
        json.dump(K,open(C,'w'))
    R.append({'k':k,'r':k.split('|')[0] if '|' in k else 'n','t':q['t'],**K[h]})
json.dump(R,open(W+'controle.json','w'),ensure_ascii=False)
N=lambda t:re.sub('[^a-zà-ÿœ0-9]','',t.lower())
for x in R:x['d']=round(1-difflib.SequenceMatcher(None,N(x['t']),N(x['e']),autojunk=False).ratio(),3)
hz={r:st.median([x['hz'] for x in R if x['r']==r and x['hz']]or[0]) for r in {x['r'] for x in R}}
print(hz);print('erreurs',[(x['d'],x['t'][:50],x['e'][:50]) for x in sorted(R,key=lambda x:-x['d'])[:26]])
print('volume',sorted(x['db'] for x in R)[:6],sorted(x['db'] for x in R)[-4:]);print('débit',sorted((round(len(x['t'])/x['s'],1),x['t'][:30]) for x in R)[:6],sorted((round(len(x['t'])/x['s'],1),x['t'][:30]) for x in R)[-6:])
print('hauteur',[(x['r'],x['hz'],x['t'][:30]) for x in R if x['hz'] and abs(np.log2(x['hz']/hz[x['r']]))>.25]);print('trous',[(x['trou'],x['t'][:40]) for x in R if x['trou']>.9])
