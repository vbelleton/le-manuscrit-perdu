# prières en langues, 8e version : l’enregistrement est accéléré AVANT la conversion, et la cible est faite des répliques du héros et de l’héroïne (ressemblance 0,73 au lieu de 0,30)
from guerre8_mesure import *
K=['long','hebreu1','hebreu2','grec1','latin1','arameen1']
for k in K:subprocess.run(['ffmpeg','-v','error','-y','-i',f's_{k}.wav','-af','silenceremove=start_periods=1:start_threshold=-40dB:stop_periods=-1:stop_duration=0.07:stop_threshold=-36dB,atempo=1.35',f'r_{k}.wav'],check=True)
F='highpass=f=90,equalizer=f=2600:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=4:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=6'
for q,l in(('heros','g'),('heroine','f')):
  m.set_target_voice(R[q,'vif'])
  for k in K:
    B=None
    for g in(5,6):
      torch.manual_seed(g);w=m.generate(f'r_{k}.wav')[0].numpy();v=s(librosa.resample(w,orig_sr=24000,target_sr=16000),q)
      if not B or v>B[0]:B=(v,w)
    sf.write('t.wav',B[1],24000);o=f'/tmp/j/n/{k}_{l}.mp3';subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',F+',aresample=32000','-ac','1','-b:a','64k',o],check=True)
    y=L(o);print(q,k,'%.1f s'%(len(y)/16000),'avant montage %.2f'%B[0],'monté %.2f'%s(y,q),'hauteur',np.median(librosa.yin(y,fmin=100,fmax=600,sr=16000)).round(),flush=True)
