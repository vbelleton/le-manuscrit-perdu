import subprocess,glob,sys,torch,numpy as np,librosa,soundfile as sf,io;torch.set_num_threads(4)
from chatterbox.vc import ChatterboxVC
m=ChatterboxVC.from_local('/tmp/j','cpu')
def e(w16):
    with torch.inference_mode():v=m.s3gen.speaker_encoder.inference(torch.from_numpy(w16)[None])[0].float().numpy()
    return v/np.linalg.norm(v)
L=lambda f,sr=16000:librosa.load(f,sr=sr)[0]
VIF={'heros':[9,16,19,29,21,8],'heroine':[4,12,17,16,3]};POSE={'heros':[11,15,35],'heroine':[11,22,6]}
R={};
for q in VIF:
  for n,S in(('vif',VIF),('pose',POSE)):
    w=np.concatenate([np.concatenate([librosa.effects.trim(L(f'her/{q}_{i:02d}.mp3',24000),top_db=35)[0],np.zeros(2400,'float32')]) for i in S[q]]);w=w/np.abs(w).max()*.8;f=f'ref_{q}_{n}.wav';sf.write(f,w,24000);R[q,n]=f
E={q:[e(L(f)) for i,f in enumerate(sorted(glob.glob(f'her/{q}_*.mp3'))) if i not in VIF[q]+POSE[q]] for q in VIF}
C={q:np.mean(E[q],0) for q in E}
def s(w,q):return float(e(w)@C[q]/np.linalg.norm(C[q]))
if __name__=='__main__':
  for q in E:print(q,'repliques entre elles %.2f'%np.mean([v@C[q]/np.linalg.norm(C[q]) for v in E[q]]),'prieres en ligne %.2f'%np.mean([s(L(f),q) for f in glob.glob(f'/tmp/w/tts/prieres_entieres/*_{"g" if q=="heros" else "f"}.mp3')]),flush=True)
  for q in E:
    for n in('vif','pose'):
      m.set_target_voice(R[q,n]);src='s_hebreu1.wav'
      for passe in(1,2,3):
        torch.manual_seed(5);w=m.generate(src)[0].numpy();src=f'x_{q}_{n}{passe}.wav';sf.write(src,w,24000)
        y=librosa.resample(w,orig_sr=24000,target_sr=16000);fast=librosa.effects.time_stretch(y,rate=1.35);print(q,n,passe,'%.2f'%s(y,q),'accéléré %.2f'%s(fast,q),'hauteur',np.median(librosa.yin(y,fmin=100,fmax=600,sr=16000)).round(),flush=True)
