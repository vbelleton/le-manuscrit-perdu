from st import *
import json,base64,difflib,sys
sys.path.insert(0,'.')
P=[x for x in re.findall(r't:"([^"]+)"',open('/tmp/w/x.js').read())][:44:4]+["Il y a environ trois mille ans, un jeune berger invente des chants en gardant ses moutons.","Puis viennent les guerres et les incendies. On cache les rouleaux. Certains n’ont jamais été retrouvés."]
P=[p.replace('\\n',' ') for p in P];h=open('/tmp/w/jeu/index.html').read();i=h.index('id="clips"');i=h.index('>',i)+1;C=json.loads(h[i:h.index('</script>',i)])
cle=lambda t:re.sub(r'[^a-zà-ÿœ0-9]+',' ',re.sub(r'\s*…+\s*',', ',t).lower()).strip()
def ecart(a,b):
    a,b=cle(a).replace(' ',''),cle(b).replace(' ','');return 1-difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
def mesure(n,f):
    e=[];t=0;v=[]
    for p in P:
        r=f(p)
        if r is None:continue
        a,sr=r;t+=len(a)/sr;e.append(ecart(p,ecoute(a,sr)));v.append(f0(a,sr)[1])
    print(n,'écart %.3f pire %.2f'%(np.mean(e),max(e)),'durée %.0f'%t,'mélodie %.2f'%np.median(v),len(e),flush=True)
def piper(p):
    b=C.get(cle(p))
    if not b:return
    x=subprocess.run(['ffmpeg','-v','error','-i','-','-ar','24000','-ac','1','-f','f32le','-'],input=base64.b64decode(b),capture_output=True).stdout;return np.frombuffer(x,'<f4').copy(),24000
if __name__=='__main__':
    q=sys.argv[1]
    if q=='piper':mesure('piper',piper)
    elif q[0]=='k':
        d=glob.glob('kk/*')[0]+'/' if 0 else 'kk/kokoro-multi-lang-v1_0/'
        k=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(kokoro=S.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',lang='fr'),num_threads=4)))
        def f(p):
            a=k.generate(p,sid=30,speed=.95);return np.array(a.samples,dtype='float32'),a.sample_rate
        mesure('kokoro ff_siwis',f)
    else:
        for v in q.split(','):mesure('supertonic '+v,lambda p:parle(p,int(v),.95))
