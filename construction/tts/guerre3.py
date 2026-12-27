# prières en langues : colère sainte, débit très rapide et lié, voix un peu plus mûre que celle du héros, sans aucun fond. Psaume 68.2-3
import sys,glob,time,os;sys.path.insert(0,'.')
import torch,soundfile as sf;torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained(glob.glob('/root/.cache/huggingface/hub/models--Qwen*VoiceDesign/snapshots/*')[0],device_map='cpu',dtype=torch.bfloat16)
Q={'g':'Jeune homme français de dix-huit ans, voix de poitrine, assez grave, un peu rauque, naturelle.','f':'Jeune femme française de dix-neuf ans, voix de poitrine, médium, ferme et un peu rauque, naturelle.'}
C=' Très en colère, il règle ses comptes : parle extrêmement vite, d’un seul souffle, les mots s’enchaînent sans pause, consonnes dures, r roulés, ton menaçant et autoritaire qui monte. Enregistrement réel, pas une voix de dessin animé, ni aiguë ni mignonne.'
T={'hebreu1':'Yakoum Elohim yafoutsou oyvav véyanoussou messanav mipanav ! Kéhindof achane tindof, yovdou réchaïm mipné Elohim !',
'hebreu2':'Kouma Adonaï, kouma ! Yafoutsou oyvav, yafoutsou ! Kéhindof achane tindof, tindof, mipné Elohim !',
'grec1':'Anastito o Théos ké diaskorpisthitossane i ekhtri aftou ! Os eklipi kapnos, eklipétossane !',
'latin1':'Exsourgat Déous, et dissipentour inimitchi éyous ! Sicout déficit foumous, déficiant, déficiant !',
'arameen1':'Nékoum Alaha vénetbadroun koulhoun béeldbabao ! Nékoum Alaha, nékoum, vénetbadroun koulhoun !',
'long':'Kouma Adonaï, kouma ! Yakoum Elohim yafoutsou oyvav véyanoussou messanav mipanav ! Kéhindof achane tindof, kéhimess donag mipné èche, yovdou réchaïm mipné Elohim ! Yafoutsou oyvav, yafoutsou, yanoussou mipanav ! Kouma Adonaï, kouma !'}
for g in map(int,sys.argv[1].split(',')):
  for k,t in T.items():
    if len(sys.argv)>2 and k not in sys.argv[2].split(','):continue
    for s in Q:
      f=f'/tmp/col_{k}_{s}_{g}.wav'
      if os.path.exists(f):continue
      a=time.time();torch.manual_seed(g);w,sr=m.generate_voice_design(text=t,language='French',instruct=Q[s]+(C if s=='g' else C.replace('il règle','elle règle')),max_new_tokens=230 if k=='long' else 120);sf.write(f,w[0],sr);print(f,round(len(w[0])/sr,1),round(time.time()-a),flush=True)
print('FINI')
