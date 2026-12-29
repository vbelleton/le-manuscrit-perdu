# prépare une boucle parfaite et sa percussion de tension : python3 boucle.py
import numpy as np,subprocess
SR=44100
P=[('Old Road','old-road',118.0),('Zanzibar','zanzibar',105.0)]
for n,f,b in P:
  raw=subprocess.run(['ffmpeg','-v','error','-i',f'/tmp/mus/{n}.mp3','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout
  y=np.frombuffer(raw,np.float32).reshape(-1,2);m=y.mean(1);H=512;N=2048;w=np.hanning(N);F=(len(m)-N)//H
  S=np.log1p(20*np.abs(np.stack([np.fft.rfft(m[i*H:i*H+N]*w) for i in range(F)])))[:,:400];on=np.maximum(0,np.diff(S,axis=0)).sum(1);t=(np.arange(len(on))+1)*H/SR+N/2/SR
  T=60/b;z=np.sum(on*np.exp(-2j*np.pi*t/T));ph=(-np.angle(z)/(2*np.pi)*T)%T
  # premier temps de la mesure : le plus fort en graves
  low=S[:,:12].sum(1);bt=np.arange(ph,len(m)/SR-3,T);lv=np.array([low[int((x*SR)/H):int((x*SR)/H)+6].mean() for x in bt]);d=np.argmax([lv[k::4].mean() for k in range(4)])
  mes=bt[d::4];fin=113.9 if f=='old-road' else 196
  best=[]
  G=lambda x:S[int(x*SR/H):int((x+4*T)*SR/H)][:int(4*T*SR/H)-1]
  for L in((56,48,40,32) if 1 else 0):
    for a in range(0,24):
      if a>=len(mes):break
      s=mes[a];e=s+L*4*T
      if e+4*T>fin and not(f=='old-road' and e<=fin-.3):continue
      A,B=G(s),(G(e) if e+4*T<=len(m)/SR-.1 else None)
      if B is None or len(A)!=len(B):continue
      best.append((float(np.corrcoef(A.ravel(),B.ravel())[0,1]),L,a))
  best.sort(reverse=True);print(f,'phase',round(ph,3),'mesure',d,[(round(c,3),L,a) for c,L,a in best[:6]])
  c,L,a=max(best,key=lambda x:x[0]+(x[1]-32)*.004);s=mes[a]-.012;n0=int(s*SR);nL=round(L*4*T*SR)
  xf=int(.06*SR);seg=y[n0:n0+nL].copy();r=np.linspace(0,1,xf)[:,None];seg[:xf]=seg[:xf]*np.sin(r*np.pi/2)+y[n0+nL:n0+nL+xf]*np.cos(r*np.pi/2)
  tour=lambda x,q:np.concatenate([x[-int(q*SR):],x,x[:int(q*SR)]])
  # percussion de tension : quatre mesures, tambour grave, contretemps, cliquetis ; de quoi presser sans changer la mélodie
  nT=round(16*T*SR);X=np.zeros(nT+SR);rg=np.random.default_rng(3);tt=np.arange(SR)/SR
  def pose(q,s_):i=round(q*T*SR)+int(.012*SR);X[i:i+len(s_)]+=s_[:len(X)-i]
  def boum(v,f1=110,f2=46,l=.34):k=np.exp(-tt/l*3.2);fr=f2+(f1-f2)*np.exp(-tt*22);return v*k*np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(1,tt*400)
  def peau(v,l=.07):
    z=rg.normal(size=SR)*np.exp(-tt/l*3);z=np.convolve(z,np.ones(9)/9,'same')-np.convolve(z,np.ones(60)/60,'same');return v*z*np.minimum(1,tt*600)
  def grain(v,l=.025):z=rg.normal(size=SR)*np.exp(-tt/l*3);return v*np.diff(z,prepend=0)*np.minimum(1,tt*900)
  for k in range(4):
    for q,v in((0,1),(1.5,.6),(2,.75),(3.5,.55)):pose(k*4+q,boum(v))
    for q,v in((1,.5),(3,.5),(3.25,.25))+(((2.75,.35),(3.5,.4),(3.75,.5)) if k==3 else ()):pose(k*4+q,peau(v,.09)+boum(v*.4,190,120,.12))
    for q in range(16):pose(k*4+q/4,grain(.05 if q%4==0 else .028 if q%2==0 else .018))
  X[:SR]+=X[nT:nT+SR];X=X[:nT];X/=np.abs(X).max()*1.15
  def ecrit(x,nom,br,ac):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-af','aresample=44100','-c:a','libmp3lame','-b:a',br,'-ac',ac,nom],input=x.astype(np.float32).tobytes(),check=True)
  ecrit(tour(seg,.2),f'{f}.mp3','80k','2');ecrit(tour(X[:,None],.2),f'{f}-tension.mp3','48k','1')
  print(f,'boucle',L,'mesures',nL/SR,'début',round(s,2),'tension',nT/SR,'force',np.sqrt((seg**2).mean()),np.sqrt((X**2).mean()))
