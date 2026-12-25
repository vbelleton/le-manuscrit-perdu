import sherpa_onnx as S,numpy as np,subprocess,time,re
d='/tmp/w/tts/st3/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
c=S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(supertonic=S.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=4))
tts=S.OfflineTts(c)
def parle(x,sid,v=1.,n=16):
    g=S.GenerationConfig();g.sid=sid;g.speed=v;g.num_steps=n;g.extra={'lang':'fr'};a=tts.generate(x,g);return np.array(a.samples,dtype='float32'),a.sample_rate
w=d='/tmp/w/tts/wh/sherpa-onnx-whisper-base/base-'
R=S.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx',decoder=w+'decoder.int8.onnx',tokens=w+'tokens.txt',language='fr',num_threads=2)
def ecoute(a,sr):
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-ar','16000','-f','f32le','-'],input=a.tobytes(),capture_output=True).stdout
    s=R.create_stream();s.accept_waveform(16000,np.frombuffer(p,'<f4'));R.decode_stream(s);return s.result.text
def f0(a,sr):
    v=[]
    for i in range(0,len(a)-2048,2048):
        b=a[i:i+2048]*np.hanning(2048)
        if (b**2).mean()<1e-4:continue
        r=np.correlate(b,b,'full')[2047:];l,h=sr//400,sr//60;k=l+r[l:h].argmax()
        if r[k]>.4*r[0]:v.append(sr/k)
    return (np.median(v),np.percentile(v,90)/np.percentile(v,10)) if v else (0,0)
