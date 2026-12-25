import sys,os,json,base64,re
L=[]
for f in('voix.py','plus.py','plus2.py','plus3.py'):
    s=open(f).read()
    if f=='voix.py':
        a=s[:s.index('def dire')].replace('from piper import PiperVoice,SynthesisConfig','').replace('import re,json,subprocess,base64,sys,os,numpy as np,wave','import re,json');g={};exec(a,g);L+=g['L']
    elif f=='plus.py': L+=[('n','Du premier coup !')]
    else:
        i=s.index("L='''L=[")+5;b=re.sub(r'\\+n',lambda m:'\\n',s[i:s.index("'''",i)]);g={};exec(b,g);L+=g['L']
L+=[('n',t) for t in['Une seule pierre !','Cinq pierres !','Elles sont toutes là !','Il marche !']]
L=[('malade' if t.startswith('Je n’ai personne') else r,t) for r,t in L]
u=[];[u.append(x) for x in L if x not in u];L=u
if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2])
    from st import *
    import difflib
    def dire(t):
        t=re.sub(r'(\d+)\.(\d+)',r'\1, verset \2',t).replace('2 Samuel 22','deuxième livre de Samuel, chapitre 22').replace('Iᵉʳ','premier');t=re.sub('[«»()]','',t);return re.sub(r'\s*…+\s*',', ',t).replace('\n',' ')
    cle=lambda t:re.sub(r'[^a-zà-ÿœ0-9]+',' ',dire(t).lower()).strip()
    N=lambda t:re.sub('[^a-zà-ÿœ]','',t.lower().replace('coumrane','qumran'))
    G={'n':(1,.96,1),'0':(3,1.02,1),'2':(8,1.05,1.05),'4':(0,1.05,1),'heros':(5,1.05,1.06),'malade':(8,.95,1),'jesus':(6,.9,1),'roi':(7,.95,1),'geant':(9,.95,.8)}
    os.makedirs('st_out',exist_ok=True)
    for i,(r,t) in enumerate(L):
        f=f'st_out/{i:03d}.json'
        if i%n!=k or os.path.exists(f):continue
        sid,v,h=G[r];x=re.sub(r'\s+([;:!?])',r'\1',dire(t)).replace('Qumrân','Coumrane').strip(' ,');best=None
        for e in range(3):
            a,sr=parle(x,sid,v,16);tx=ecoute(a,sr);d=1-difflib.SequenceMatcher(None,N(x),N(tx),autojunk=False).ratio()
            if best is None or d<best[0]:best=(d,a,sr,tx)
            if d<.09:break
        d,a,sr,tx=best;af=(f'asetrate={int(sr*h)},aresample=44100,' if h!=1 else '')+'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-17:TP=-2,aresample=32000,apad=pad_dur=0.08'
        m=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',af,'-ac','1','-b:a','56k','-f','mp3','-'],input=a.tobytes(),capture_output=True,check=True).stdout;assert len(m)>3000
        json.dump({'k':(r+'|' if r!='n' else '')+cle(t),'b':base64.b64encode(m).decode(),'d':round(d,3),'s':round(len(a)/sr,1),'t':t,'e':tx},open(f,'w'),ensure_ascii=False)
