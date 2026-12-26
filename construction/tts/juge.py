# Le juge des voix : note chaque phrase du jeu sans oreille humaine et range les moins bonnes en premier.
#   python juge.py            -> juge/notes.json (toutes les voix du jeu)
# Reproches possibles, tirés des remarques déjà faites à l'écoute : mots mal compris, son abîmé, voix plate, question qui ne monte pas,
# affirmation qui monte, trop rapide ou trop lent, silence au milieu, timbre qui n'est pas celui du personnage.
import json,re,base64,subprocess,difflib,hashlib,os,sys,glob,warnings
import numpy as np,torch,sherpa_onnx as S
warnings.filterwarnings('ignore')
D='/tmp/w/tts/juge/';w=D+'sherpa-onnx-whisper-small/small-';FT=int(os.environ.get('FILS','2'));torch.set_num_threads(FT)
_a=_m=_e=None
CH={'2':'deux','3':'trois','4':'quatre','5':'cinq','7':'sept','8':'huit','10':'dix','12':'douze','15':'quinze','38':'trentehuit','50':'cinquante','150':'centcinquante','1500':'millecinqcents','3000':'troismille','2000':'deuxmille','6':'six','1':'un'}
def nu(t):
    t=re.sub(r'(\d) (\d{3})',r'\1\2',t.lower());t=re.sub(r'(\d+)\.(\d+)',r'\1 verset \2',t).replace('iᵉʳ','premier').replace('1er','premier');t=re.sub(r'\bh\b','heures',re.sub(r'(\d)h\b',r'\1 heures',t))
    return re.sub('[^a-zà-ÿœ]','',re.sub(r'\d+',lambda m:CH.get(m[0],m[0]),t)).replace('œ','oe').replace('coumrane','qumran')
def ecoute(x):
    global _a
    if _a is None:_a=S.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='fr',num_threads=FT)
    s=_a.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(3200,'float32'),x,np.zeros(8000,'float32')]));_a.decode_stream(s);return s.result.text.strip()
def mos(x):
    global _m
    if _m is None:
        import distillmos;_m=distillmos.ConvTransformerSQAModel();_m.eval()
    with torch.no_grad():return float(_m(torch.from_numpy(np.array(x[:16000*12]))[None]))
def timbre(x):
    global _e
    if _e is None:_e=S.SpeakerEmbeddingExtractor(S.SpeakerEmbeddingExtractorConfig(model=D+'wespeaker_en_voxceleb_resnet34_LM.onnx',num_threads=FT))
    s=_e.create_stream();y=x
    while len(y)<32000:y=np.concatenate([y,x])
    s.accept_waveform(16000,y);s.input_finished();v=np.array(_e.compute(s));return v/np.linalg.norm(v)
def melodie(x):
    T,P=[],[]
    for j in range(0,len(x)-1024,240):
        z=x[j:j+1024]
        if np.sqrt((z**2).mean())<.018:continue
        z=z-z.mean();c=np.fft.irfft(np.abs(np.fft.rfft(z,2048))**2)[:260];l=int(np.argmax(c[38:230]))+38
        if c[l]>.5*c[0]:T.append(j/16000);P.append(12*np.log2(16000/l))
    if len(P)<10:return 0,0,0
    T,y=np.array(T),np.array(P);m=np.median(y);k=abs(y-m)<10;T,y=T[k],y[k]
    fin=T>T[-1]-.32;av=(T>T[-1]-1.1)&(T<=T[-1]-.32)
    return float(2**(m/12)),float(np.percentile(y,92)-np.percentile(y,8)),float(np.percentile(y[fin],75)-np.median(y[av])) if fin.sum()>2 and av.sum()>4 else 0.
OUI=re.compile(r"(qui|que|quoi|quand|où|comment|pourquoi|quel|quelle|quels|quelles|combien|qu)\b",re.I)
def mesure(x,t):
    e=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same')+1e-12);a=np.where(e>.012)[0]
    if len(a)<1600:return dict(vide=1)
    z=x[a[0]:a[-1]];tr=np.diff(np.where(e[a[0]:a[-1]]>.012)[0]);hz,am,fin=melodie(z);en=ecoute(x)
    return dict(e=en,d=round(1-difflib.SequenceMatcher(None,nu(t),nu(en),autojunk=False).ratio(),3),s=round(len(z)/16000,2),trou=round(float(tr.max())/16000,2) if len(tr) else 0,hz=round(hz,1),am=round(am,2),fin=round(fin,2),mos=round(mos(z),3),v=timbre(z).round(4).tolist())
# m = mesures, c = centre du timbre du personnage, pour les seuils voir calibrage dans notes.json
def note(m,t,c=None,ref=None):
    if m.get('vide'):return 99,['muette']
    p,r=0,[]
    def f(v,n):
        nonlocal p
        if v>.25:p+=v;r.append(n)
    L=len(nu(t));f(max(0,m['d']-.02)*22,'mots mal compris')
    f(max(0,(ref or {}).get('mos',3.9)-m['mos'])*2.2,'son moins propre')
    if L>14:
        f(max(0,4.2-m['am'])*.55,'voix plate')
        v=len(t)/m['s'];f(max(0,v-19)*.3+max(0,9.5-v)*.4,'débit')
    f(max(0,m['trou']-(.95 if re.search(r'[.!?…:;,]',t[:-1]) else .4))*2.5,'silence au milieu')
    q=t.rstrip(' »').endswith('?');mots=re.split(r'[.!?…]\s+',t.rstrip(' ?»'))[-1]
    if m['hz'] and L>8:
        if q and not OUI.search(mots):f(max(0,1.-m['fin'])*.35,'question qui ne monte pas')
        elif not q:f(max(0,m['fin']-3.2)*.3,'phrase qui finit comme une question')
    if c is not None and L>10:
        k=float(np.dot(m['v'],c));m['tim']=round(k,3);f(max(0,(ref or {}).get('tim',.5)-k)*7,'timbre différent')
    return round(p,2),r
def lit(b):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar','16000','-f','f32le','-'],input=b,capture_output=True).stdout,'float32')
def centres(R):
    G={}
    for x in R:
        if not x['m'].get('vide') and x['m']['s']>1.5:G.setdefault(x['r'],[]).append(x)
    C={}
    for r,l in G.items():
        V=np.array([x['m']['v'] for x in l]);c=np.median(V,0);c/=np.linalg.norm(c);k=V@c
        C[r]=(c,{'mos':float(np.percentile([x['m']['mos'] for x in l],35)),'tim':float(np.percentile(k,25))-.06})
    return C
def jeu():
    s=open('/tmp/w/jeu/index.html').read();i=s.index('>',s.index('id="clips"'))+1;return json.loads(s[i:s.index('</script>',i)])
def textes():
    Q={}
    for f in glob.glob('/tmp/w/tts/prises/*.json')+glob.glob('/tmp/w/tts/st_out/*.json'):
        q=json.load(open(f));Q.setdefault(q['k'],q['t'])
    return Q
if __name__=='__main__':
    k,n=(int(v) for v in (sys.argv[1:3] or (0,1)));C=D+f'cache{k}.json';K={}
    for f in glob.glob(D+'cache*.json'):K.update(json.load(open(f)))
    Q=textes();J=jeu()
    for i,(c,b) in enumerate(J.items()):
        h=hashlib.md5(b.encode()).hexdigest()
        if i%n!=k or h in K or c not in Q:continue
        K[h]=mesure(lit(base64.b64decode(b)),Q[c])
        if i%20<n:json.dump(K,open(C,'w'))
    json.dump(K,open(C,'w'))
    if k==0 and n==1:
        R=[{'k':c,'r':c.split('|')[0] if '|' in c else 'n','t':Q[c],'m':K[hashlib.md5(b.encode()).hexdigest()]} for c,b in J.items() if c in Q];Z=centres(R)
        for x in R:x['p'],x['q']=note(x['m'],x['t'],*Z.get(x['r'],(None,None)))
        R.sort(key=lambda x:-x['p']);json.dump(R,open(D+'notes.json','w'),ensure_ascii=False)
        print(len(R),'phrases');print({r:(round(z[1]['mos'],2),round(z[1]['tim'],2)) for r,z in Z.items()})
        for x in R[:int(os.environ.get('TOP','60'))]:print(x['p'],x['r'],'|',x['t'][:62],'|',', '.join(x['q']),'|',x['m'].get('e','')[:62] if 'mots mal compris' in x['q'] else '')
