import sherpa_onnx,glob,subprocess,numpy as np
d='wh/sherpa-onnx-whisper-base/base-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='fr',num_threads=4)
for f in sorted(glob.glob('out/*.mp3')):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True).stdout,'<i2')/32768
    s=r.create_stream();s.accept_waveform(16000,a.astype('float32'));r.decode_stream(s);print(f[4:-4],round(len(a)/16000,1),s.result.text)
