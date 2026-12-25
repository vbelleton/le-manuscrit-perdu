from st import *
T="Du rocher il fit jaillir des sources, et couler des eaux comme des fleuves. Certains rouleaux n’ont jamais été retrouvés."
print(tts.num_speakers)
for i in range(tts.num_speakers):
    t=time.time();a,sr=parle(T,i);print(i,sr,round(len(a)/sr,1),'s calcul',round(time.time()-t,1),'f0 %.0f var %.2f'%f0(a,sr),ecoute(a,sr))
