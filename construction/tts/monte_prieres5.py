# montage des prières en langues, 5e version : silences ôtés, débit x1,6, hauteur rapprochée (garçon et fille vers 300 Hz quand ils crient), voix plus mordante, aucun fond
import subprocess,glob,re,sys;sys.argv=['x'];exec(open('/tmp/w/tts/mesure4.py').read().split('for f in sorted')[0])
RB='rubberband' in subprocess.run(['ffmpeg','-v','error','-filters'],capture_output=True,text=True).stdout
S='silenceremove=start_periods=1:start_threshold=-38dB:stop_periods=-1:stop_duration=0.07:stop_threshold=-33dB'
for f in sorted(glob.glob('/tmp/p5_*_5.wav')):
    n=re.match(r'.*p5_(\w+)_5\.wav',f)[1];h=f0(lit(f,S))[1];k=max(.78,min(1,300/h));V=1.6
    t=f'rubberband=tempo={V}:pitch={k}:formant=preserved:transients=crisp' if RB else f'asetrate={24000*k},aresample=32000,atempo={V/k}'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'{S},{t},aresample=32000,highpass=f=90,equalizer=f=2600:t=q:w=1:g=4,acompressor=threshold=-22dB:ratio=4:attack=3:release=70:makeup=3,volume=1.4,asoftclip=type=tanh:threshold=0.8,loudnorm=I=-14:TP=-1.5:LRA=6,afade=t=in:d=0.01,areverse,afade=t=in:d=0.06,areverse','-ar','32000','-ac','1','-b:a','64k',f'/tmp/w/tts/prieres/{n}.mp3'],check=True)
    print(n,'hauteur',round(k,2))
