import json,re,base64,subprocess,sys,numpy as np,difflib
sys.path.insert(0,'/tmp/w/tts')

from st import ecoute
s=open('/tmp/w/jeu/index.html').read();i=s.index('>',s.index('id="clips"'))+1;C=json.loads(s[i:s.index('</script>',i)])
k,n=int(sys.argv[1]),int(sys.argv[2]);L=lambda t:re.sub('[^a-zà-ÿœ]','',t.lower())
for j,(c,b) in enumerate(C.items()):
    if j%n!=k:continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-f','f32le','-ac','1','-ar','16000','-'],input=base64.b64decode(b),capture_output=True,check=True).stdout,'float32')
    r=np.sqrt((a**2).mean());t=ecoute(a.copy(),16000);d=1-difflib.SequenceMatcher(None,L(c.split('|')[-1]),L(t),autojunk=False).ratio()
    if r<.03 or d>.15 or len(a)<8000:print(round(d,2),round(float(r),3),round(len(a)/16000,1),c[:60],'=>',t[:70])
print('fin',k)
