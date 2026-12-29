# prépare la boucle d'un morceau (demande 175) : python3 boucles.py fichier [tempo]
# tempo connu : boucle calée sur la mesure et percussion de tension ; sinon : fondu long entre deux passages qui se ressemblent et grondement grave sans rythme
import numpy as np,subprocess,sys
SR=44100;f=sys.argv[1];b=float(sys.argv[2]) if len(sys.argv)>2 else 0;D='/tmp/mus/'
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+f+'.mp3','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2);m=y.mean(1);H=512;N=2048;w=np.hanning(N).astype(np.float32);F=(len(m)-N)//H
S=np.log1p(20*np.abs(np.stack([np.fft.rfft(m[i*H:i*H+N]*w)[:400] for i in range(F)]))).astype(np.float32);durée=len(m)/SR;rms=lambda a,z:np.sqrt((m[int(a*SR):int(z*SR)]**2).mean())
best=[];W=8.
G=lambda x:S[int(x*SR/H):int(x*SR/H)+int(W*SR/H)]
if b:
  on=np.maximum(0,np.diff(S,axis=0)).sum(1);t=(np.arange(len(on))+1)*H/SR+N/2/SR;T=60/b;ph=(-np.angle(np.sum(on*np.exp(-2j*np.pi*t/T)))/(2*np.pi)*T)%T
  bt=np.arange(ph,durée-3,T);low=S[:,:12].sum(1);lv=np.array([low[int(x*SR/H):int(x*SR/H)+6].mean() for x in bt]);d=int(np.argmax([lv[k::4].mean() for k in range(4)]));mes=bt[d::4]
  cand=[(a,a+L*4*T,L) for a in mes[:20] if a>1 for L in range(24,72,4) if 70<L*4*T<125]
else:cand=[(a,e,0) for a in np.arange(1,40,.75) for e in np.arange(a+75,a+122,.25)]
for a,e,L in cand:
  if e+W+3>durée-8:continue
  A,B=G(a),G(e);c=float(np.corrcoef(A.ravel(),B.ravel())[0,1]) if b else float(np.corrcoef(np.add.reduceat(A.mean(0),np.arange(0,400,3)),np.add.reduceat(B.mean(0),np.arange(0,400,3)))[0,1]);r=rms(a,a+3)/max(1e-4,rms(e,e+3));best.append((c-.15*abs(np.log(r)),a,e,L))
s_,a,e,L=max(best);xd=(2.5 if f in('undaunted','tabuk') else .06) if b else 3.;a0=a-(.012 if b else 0);n0=int(a0*SR);nL=round((e-a)*SR);xf=int(xd*SR)
seg=y[n0:n0+nL].copy();r=np.linspace(0,1,xf)[:,None];seg[:xf]=seg[:xf]*np.sin(r*np.pi/2)+y[n0+nL:n0+nL+xf]*np.cos(r*np.pi/2)
tour=lambda x,q:np.concatenate([x[-int(q*SR):],x,x[:int(q*SR)]]);rg=np.random.default_rng(3);tt=np.arange(SR)/SR
if b:
  nT=round(16*T*SR);X=np.zeros(nT+SR)
  def pose(q,s_):i=round(q*T*SR)+int(.012*SR);X[i:i+len(s_)]+=s_[:len(X)-i]
  def boum(v,f1=110,f2=46,l=.34):k=np.exp(-tt/l*3.2);fr=f2+(f1-f2)*np.exp(-tt*22);return v*k*np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(1,tt*400)
  def peau(v,l=.07):
    z=rg.normal(size=SR)*np.exp(-tt/l*3);z=np.convolve(z,np.ones(9)/9,'same')-np.convolve(z,np.ones(60)/60,'same');return v*z*np.minimum(1,tt*600)
  def grain(v,l=.025):z=rg.normal(size=SR)*np.exp(-tt/l*3);return v*np.diff(z,prepend=0)*np.minimum(1,tt*900)
  for k in range(4):
    for q,v in((0,1),(1.5,.6),(2,.75),(3.5,.55)):pose(k*4+q,boum(v))
    for q,v in((1,.5),(3,.5),(3.25,.25))+(((2.75,.35),(3.5,.4),(3.75,.5)) if k==3 else ()):pose(k*4+q,peau(v,.09)+boum(v*.4,190,120,.12))
    for q in range(16):pose(k*4+q/4,grain(.05 if q%4==0 else .028 if q%2==0 else .018))
  X[:SR]+=X[nT:nT+SR];X=X[:nT]
else:
  # sans tempo : roulement sourd de timbales qui enfle et retombe, sans note ni temps marqué
  nT=16*SR;fr=np.fft.rfftfreq(nT,1/SR);z=rg.normal(size=len(fr))+1j*rg.normal(size=len(fr));z*=np.exp(-((fr-85)/38)**2)+.12*np.exp(-((fr-260)/110)**2);X=np.fft.irfft(z,nT);X/=X.std()
  k=np.arange(nT)/nT;X*=(.55+.45*np.sin(2*np.pi*k*4)**2)*(.8+.2*np.sin(2*np.pi*13*16*k));X=np.tanh(X*.5)
X/=np.abs(X).max()*1.15
def ecrit(x,nom,br,ac):subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac',str(x.shape[1]),'-i','-','-c:a','libmp3lame','-b:a',br,'-ac',ac,nom],input=x.astype(np.float32).tobytes(),check=True)
ecrit(tour(seg,.2),D+f+'-b.mp3','64k','2');ecrit(tour(X[:,None],.2),D+f+'-tension.mp3','48k','1')
print(f"{{f:'{f}',d:{nL/SR},dt:{nT/SR},rms:{np.sqrt((seg**2).mean()):.4f},de:{a:.2f},note:{s_:.3f},mesures:{L}}}")
