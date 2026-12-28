# conversion de voix pour les prières en langues (Chatterbox VC, MIT) ; l’enregistrement d’origine n’est pas dans le dépôt
import sys,torch,time,subprocess,torchaudio,soundfile as sf;torch.set_num_threads(4)
from chatterbox.vc import ChatterboxVC
SEG={'hebreu1':(1223.60,4.95),'hebreu2':(1334.65,5.05),'grec1':(1015.78,4.4),'latin1':(1189.80,4.25),'arameen1':(1350.32,5.4),'long':(1194.58,9.0)}
for k,(t,d) in SEG.items():subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-t',str(d),'-i','j.wav','-af','highpass=f=80,afftdn=nr=8:nf=-60,loudnorm=I=-18:TP=-2,aresample=24000',f's_{k}.wav'],check=True)
P='/tmp/w/tts/prieres/'
for q in 'gf':subprocess.run(['ffmpeg','-v','error','-y','-i',P+f'long_{q}.mp3','-i',P+f'hebreu1_{q}.mp3','-filter_complex','[0][1]concat=n=2:v=0:a=1,aresample=24000','-ac','1',f'cible_{q}.wav'],check=True)
m=ChatterboxVC.from_local('/tmp/j','cpu')
for q in 'gf':
  m.set_target_voice(f'cible_{q}.wav')
  for k in SEG:
    a=time.time();torch.manual_seed(5);w=m.generate(f's_{k}.wav');sf.write(f'v_{k}_{q}.wav',w[0].numpy(),m.sr);print(k,q,round(w.shape[1]/m.sr,1),round(time.time()-a),flush=True)
print('FINI')
