import sys,glob,subprocess,numpy as np
def lit(f,af='anull'):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-f','f32le','-ar','16000','-ac','1','-'],capture_output=True).stdout,'float32')
def f0(a):
    F=[]
    for i in range(0,len(a)-800,400):
        w=a[i:i+800];
        if np.sqrt((w**2).mean())<.03*np.abs(a).max()*3:continue
        w=w-w.mean();c=np.correlate(w,w,'full')[799:];l=c[32:200];k=l.argmax()+32
        if c[k]>.5*c[0]:F.append(16000/k)
    return np.percentile(F,[10,50,90]).round() if F else None
for f in sorted(sum(map(glob.glob,sys.argv[1:]),[])):
    a=lit(f);b=lit(f,'silenceremove=start_periods=1:start_threshold=-38dB:stop_periods=-1:stop_duration=0.08:stop_threshold=-34dB')
    print(f.split('/')[-1],'brut',round(len(a)/16000,1),'sans silence',round(len(b)/16000,1),'f0',f0(b))
