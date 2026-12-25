import re,json,subprocess,base64,sys,os,numpy as np,wave
from piper import PiperVoice,SynthesisConfig
s=open('/tmp/w/jeu7.html').read()
# textes : versets, jarres, félicitations, répliques
b=s[s.index('const V={'):s.index('const TOUS=')]
vers=[m.replace('\\n','\n') for m in re.findall(r't:"([^"]+)"',b)]
fa=re.findall(r'^ "([^"]+)"',s[s.index('const FAITS=['):s.index('const MENSONGES')],re.M)
br=['Bravo !','Parfait !','Bien joué !','Excellent !','Magnifique !','Quelle mémoire !','Malin !']
NOUV=["Mon Dieu ! mon Dieu ! pourquoi m’as-tu abandonné ?","Ceux qui étaient descendus sur la mer\ndans des navires.","Je lève mes yeux vers les montagnes…\nD’où me viendra le secours ?"]
L=[('n',t) for t in vers+NOUV+fa+br]+[('0','On reste groupés ! Direction les fouilles.'),('2','Il fait trop chaud… On mange quand ?'),('0','Allume cette lampe en passant : si tu tombes, tu repars de la dernière lampe allumée.'),('4','Ma banderole a perdu un mot… Il est dans une de ces pierres. Cogne-la par-dessous !'),('4','Presque ! Par où entre-t-on dans une ville ?'),('heros','Euh… où est passée Jérusalem ?'),('heros','Cette fois… on dirait le bord d’une mer en colère.'),('heros','Une montagne… et le soleil se couche.')]
def dire(t):
    t=re.sub(r'(\d+)\.(\d+)',r'\1, verset \2',t).replace('2 Samuel 22','deuxième livre de Samuel, chapitre 22').replace('Iᵉʳ','premier')
    t=re.sub('[«»()]','',t);t=re.sub(r'\s*…+\s*',', ',t);return t.replace('\n',' ')
cle=lambda t:re.sub(r'[^a-zà-ÿœ0-9]+',' ',dire(t).lower()).strip()
def mod(n):
    d=[x for x in os.listdir('m_'+n)][0];d=f'm_{n}/{d}';f=[x for x in os.listdir(d) if x.endswith('.onnx')][0]
    return PiperVoice.load(f'{d}/{f}',config_path=f'{d}/{f}.json')
def parle(m,x,sid,v):
    c=list(M[m].synthesize(x,SynthesisConfig(speaker_id=sid if m=='upmc' else None,length_scale=1/v,noise_scale=.6,noise_w_scale=.7)))
    sil=b'\0\0'*int(c[0].sample_rate*.16);return c[0].sample_rate,sil.join(k.audio_int16_bytes for k in c)
M={'siwis':mod('fr_FR-siwis-medium'),'upmc':mod('fr_FR-upmc-medium')}
print(M['upmc'].config.speaker_id_map)
R={'n':('siwis',0,.84,1),'0':('upmc',1,.9,.97),'2':('upmc',0,.95,1.13),'4':('upmc',0,.9,1.02),'heros':('upmc',1,.95,1.18)}
out={};tot=0;os.makedirs('out',exist_ok=True)
for i,(r,t) in enumerate(L):
    m,sid,v,h=R[r];x=dire(t).replace('Qumrân','Coumrane');x=re.sub(r'\s+([;:!?])',r'\1',x).replace(' ; ',', ');sr,pcm=parle(m,x,sid,v/h if h>1 else v)
    w=wave.open('t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm);w.close()
    f=f'out/{i:02d}_{r}.mp3';af=(f'asetrate={int(sr*h)},aresample={sr},' if h!=1 else '')+'silenceremove=start_periods=1:start_threshold=-45dB,loudnorm=I=-17:TP=-2,aresample=24000'
    subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',af,'-ac','1','-b:a','40k',f],check=True)
    d=open(f,'rb').read();tot+=len(d);out[(r+'|' if r!='n' else '')+cle(t)]=base64.b64encode(d).decode()
json.dump(out,open('clips.json','w'),ensure_ascii=False);print(len(out),tot>>10,'Ko')
