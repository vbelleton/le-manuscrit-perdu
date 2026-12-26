# Refait seul les voix les moins bonnes : lit juge/notes.json, réenregistre, fait noter chaque prise par le juge et ne garde qu'un vrai progrès.
#   python refaire.py [seuil]    prise « j » dans prises/ ; l'ancienne reste disponible
import sys,json,glob,re,os,time,base64,subprocess
SEUIL=float((sys.argv[1:] or ['1.3'])[0]);os.environ['FILS']='4'
import numpy as np,torch;import juge;torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
src=open('qw_clone.py').read();exec(src[src.index('def dire('):src.index('L=[]\n')])
from qw_roles import ROLES;CHOIX=json.load(open('qw_choix.json'))
R=json.load(open('juge/notes.json'));C=juge.centres(R);F={}
for f in glob.glob('prises/*.json'):F[json.load(open(f))['k']]=f
JF='juge/refaites.json';FAIT=json.load(open(JF)) if os.path.exists(JF) else {}
# deux voix que l’équipe aime déjà : il faut un défaut plus net pour y toucher
L=[x for x in R if x['p']>=SEUIL+(.5 if x['r'] in('jesus','n') else 0) and x['k'] not in FAIT and x['k'] in F]
print(len(L),'à refaire',flush=True)
m=Qwen3TTSModel.from_pretrained(glob.glob('/root/.cache/huggingface/hub/models--Qwen*-Base/snapshots/*')[0],device_map='cpu',dtype=torch.bfloat16);P={}
for x in L:
    r,t=x['r'],x['t'];q=json.load(open(F[x['k']]))
    if r not in CHOIX:FAIT[x['k']]=['sans voix'];continue
    ro='heros' if r=='enfant' else 'heroine' if r=='heroine' and 'heroine' in ROLES else 'eleve' if r=='heroine' else r
    if r not in P:P[r]=m.create_voice_clone_prompt(ref_audio=f'qw_ref/{CHOIX[r]}.wav',ref_text=ROLES[ro][1])
    dit=re.sub(r'\s+([;:!?])',r'\1',dire(t)).strip(' ,');B=None;a0=time.time();N_=[]
    for e in range(4):
        torch.manual_seed(1000+e*37);w,sr=m.generate_voice_clone(text=dit,language='French',voice_clone_prompt=P[r],max_new_tokens=int(30+len(dit)*1.5));a=np.asarray(w[0],'float32')
        mp=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-17:TP=-2,aresample=32000,apad=pad_dur=0.08','-ac','1','-b:a','64k','-f','mp3','-'],input=a.tobytes(),capture_output=True,check=True).stdout
        M=juge.mesure(juge.lit(mp),t);p,qu=juge.note(M,t,*C[r]);N_.append(p)
        if B is None or p<B[0]:B=(p,qu,mp,M)
        if p<.35:break
    p,qu,mp,M=B;ok=p<x['p']-.6 and p<x['p']*.75
    if ok:
        q=json.load(open(F[x['k']]));q['p']['j']={'b':base64.b64encode(mp).decode(),'d':M.get('d'),'e':M.get('e'),'s':M.get('s'),'hz':M.get('hz'),'note':p};q['avantj']=q.get('choix');q['choix']='j';json.dump(q,open(F[x['k']],'w'),ensure_ascii=False)
    FAIT[x['k']]=[x['p'],p,ok];json.dump(FAIT,open(JF,'w'),ensure_ascii=False)
    print('GARDÉE' if ok else 'ancienne',x['p'],'->',p,N_,r,'|',t[:50].replace('\n',' '),'|',','.join(qu),round(time.time()-a0),'s',flush=True)
print('FINI',flush=True)
