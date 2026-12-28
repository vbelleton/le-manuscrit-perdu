# découpe chaque prière montée aux creux de la voix, en morceaux de 1,5 à 2,6 s
import subprocess,numpy as np,glob,os
P='/tmp/w/tts/prieres_entieres/'
def lit(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ar','32000','-ac','1','-'],capture_output=True).stdout,'float32')
N=dict(long=3,hebreu1=2,hebreu2=2,grec1=2,latin1=2,arameen1=2)
for q in 'gf':
    i=0
    for k,n in N.items():
        a=lit(P+f'{k}_{q}.mp3');h=320;e=np.sqrt(np.convolve(a**2,np.ones(1600)/1600,'same'))[::h];c=[0]
        for j in range(1,n):
            m=len(e)*j//n;w=int(len(e)/n*.3);z=np.arange(m-w,m+w);c.append(int(z[np.argmin(e[m-w:m+w]+.0006*np.abs(z-m)/w*20)]))
        c.append(len(e))
        for b,d in zip(c,c[1:]):
            i+=1;x=a[b*h:d*h];t=len(x)/32000;creux=e[b]/e.max() if b else 0
            subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','32000','-ac','1','-i','-','-af',f'afade=t=in:d=0.02,afade=t=out:st={t-.07}:d=0.07','-b:a','64k',f'/tmp/w/tts/prieres/part{i:02d}_{q}.mp3'],input=x.tobytes(),check=True);print(f'part{i:02d}_{q}',k,round(t,1),'creux %.2f'%creux)
