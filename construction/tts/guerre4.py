# prières en langues, voix de référence : un peu plus jeune (16 ans environ), franchement en colère, débit de mitraillette
import sys,glob,time;sys.path.insert(0,'.')
import torch,soundfile as sf;torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained(glob.glob('/root/.cache/huggingface/hub/models--Qwen*VoiceDesign/snapshots/*')[0],device_map='cpu',dtype=torch.bfloat16)
Q={'g':'Adolescent français de seize ans, voix qui a mué depuis peu, médium, un peu éraillée, naturelle.','f':'Adolescente française de seize ans, voix médium, ferme, un peu éraillée, naturelle.'}
C=' Furieux, hors de lui, il crie sa colère contre un ennemi : débit de mitraillette, sans aucune pause ni respiration, consonnes dures, r roulés, voix qui claque et qui monte. Enregistrement réel, pas une voix de dessin animé, ni aiguë ni mignonne.'
t='Yakoum Elohim yafoutsou oyvav véyanoussou messanav mipanav ! Kéhindof achane tindof, yovdou réchaïm mipné Elohim !'
for g in map(int,sys.argv[1].split(',')):
  for s in Q:
    a=time.time();torch.manual_seed(g);w,sr=m.generate_voice_design(text=t,language='French',instruct=Q[s]+(C if s=='g' else C.replace('il crie','elle crie').replace('Furieux','Furieuse').replace('de lui','d’elle')),max_new_tokens=130);f=f'/tmp/ref4_{s}_{g}.wav';sf.write(f,w[0],sr);print(f,round(len(w[0])/sr,1),round(time.time()-a),flush=True)
print('FINI')
