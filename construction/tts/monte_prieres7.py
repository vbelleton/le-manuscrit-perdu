# prières en langues, 7e version : tirées d’un vrai enregistrement (demande du 28/12), passages les plus vifs,
# passés dans la voix du héros et de l'héroïne (Chatterbox VC, licence MIT), silences ôtés, débit x1,45, plus mordante, aucun fond
import subprocess,glob,re,sys;sys.argv=['x'];exec(open('/tmp/w/tts/mesure4.py').read().split('for f in sorted')[0])
S='silenceremove=start_periods=1:start_threshold=-36dB:stop_periods=-1:stop_duration=0.06:stop_threshold=-31dB'
N='loudnorm=I=-16:TP=-2:LRA=6'
for f in sorted(glob.glob('/tmp/j/v_*_[gf].wav')):
    n=re.match(r'.*v_(\w+)\.wav',f)[1];h=f0(lit(f,N+','+S))[1];b=300 if n[-1]=='f' else 285;k=max(.8,min(1.22,b/h));V=1.45
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'{N},aresample=24000,{S},asetrate={24000*k},aresample=32000,atempo={V/k},highpass=f=110,equalizer=f=2600:t=q:w=1:g=5,equalizer=f=350:t=q:w=1:g=-2,acompressor=threshold=-24dB:ratio=4:attack=2:release=60:makeup=4,asoftclip=type=tanh:threshold=0.8,loudnorm=I=-14:TP=-1.5:LRA=6,afade=t=in:d=0.01,areverse,afade=t=in:d=0.06,areverse','-ar','32000','-ac','1','-b:a','64k',f'/tmp/w/tts/prieres_entieres/{n}.mp3'],check=True)
    print(n,'hauteur',round(h),'x',round(k,2),flush=True)
