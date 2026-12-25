import json,glob,subprocess,base64,re,difflib
from st import *
G={'tu es daniel':('Tu es… Daniel !',1,.8),'tu es david':('Tu es… David !',1,.8),'il ne permettra point que ton pied chancelle':('Il ne permettra point que ton pied chancelle.',1,.86)}
G['heros|euh où est passée jérusalem']=('Où est passée Jérusalem ?',5,.95)
N=lambda t:re.sub('[^a-zà-ÿœ]','',t.lower())
for f in glob.glob('st_out/*.json'):
    q=json.load(open(f))
    if q['k'] not in G:continue
    x,sid,v=G[q['k']];B=None
    for e in range(5):
        a,sr=parle(x,sid,v,16);z=np.concatenate([a,np.zeros(sr,'float32')]);t=ecoute(z,sr);d=1-difflib.SequenceMatcher(None,N(x),N(t)).ratio()
        if B is None or d<B[0]:B=(d,a,t)
        if d<.06:break
    d,a,t=B;h=1.06 if sid==5 else 1
    af=(f'asetrate={int(sr*h)},aresample=44100,' if h!=1 else '')+'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-17:TP=-2,aresample=32000,apad=pad_dur=0.08'
    m=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',af,'-ac','1','-b:a','56k','-f','mp3','-'],input=a.tobytes(),capture_output=True,check=True).stdout
    q.update(b=base64.b64encode(m).decode(),d=d,s=round(len(a)/sr,1),e=t);json.dump(q,open(f,'w'),ensure_ascii=False);print(q['k'],round(d,2),q['s'],t)
