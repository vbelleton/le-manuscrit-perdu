# prières en langues, 5e version : une seule voix par personnage (clonée sur ref4), textes raccourcis, 3 s environ ; la longue, 7 s
import sys,time;sys.path.insert(0,'.')
import glob,torch,soundfile as sf;torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained(glob.glob('/root/.cache/huggingface/hub/models--Qwen*-Base/snapshots/*')[0],device_map='cpu',dtype=torch.bfloat16)
RT='Yakoum Elohim yafoutsou oyvav véyanoussou messanav mipanav ! Kéhindof achane tindof, yovdou réchaïm mipné Elohim !'
T={'hebreu1':'Yakoum Elohim, yafoutsou oyvav, véyanoussou messanav mipanav !','hebreu2':'Kouma Adonaï, kouma ! Kéhindof achane tindof ! Tindof !','grec1':'Anastito o Théos, ké diaskorpisthitossane i ekhtri aftou !','latin1':'Exsourgat Déous, et dissipentour inimitchi éyous !','arameen1':'Nékoum Alaha, vénetbadroun koulhoun béeldbabao !',
'long':'Kouma Adonaï, kouma ! Yakoum Elohim, yafoutsou oyvav, véyanoussou messanav mipanav ! Kéhindof achane tindof, yovdou réchaïm mipné Elohim ! Kouma Adonaï, kouma !'}
R={a.split('=')[0]:a.split('=')[1] for a in sys.argv[2:]};P={q:m.create_voice_clone_prompt(ref_audio=f,ref_text=RT) for q,f in R.items()}
for g in map(int,sys.argv[1].split(',')):
  for k,t in T.items():
    for q in R:
      a=time.time();torch.manual_seed(g);w,sr=m.generate_voice_clone(text=t,language='French',voice_clone_prompt=P[q],max_new_tokens=230 if k=='long' else 100);f=f'/tmp/p5_{k}_{q}_{g}.wav';sf.write(f,w[0],sr);print(f,round(len(w[0])/sr,1),round(time.time()-a),flush=True)
print('FINI')
