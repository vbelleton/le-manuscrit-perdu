import sys,json,torch,time,os
from PIL import Image
from diffusers import Flux2KleinPipeline
J=json.load(open(sys.argv[1]));K=sys.argv[2:] or list(J);t=time.time()
p=Flux2KleinPipeline.from_pretrained('/tmp/flux/m',text_encoder=None,tokenizer=None,dtype=torch.bfloat16);p.vae.to(torch.float32,memory_format=torch.channels_last);from leger import allege;print('8 bits :',allege(p.transformer,tuple(filter(None,os.environ.get('HUIT','').split(',')))));print('charge',round(time.time()-t),flush=True)
os.makedirs('/tmp/flux/o',exist_ok=True)
RS=lambda f:tuple(round(v*float(os.environ.get('REF','1'))/16)*16 for v in Image.open(f'/tmp/flux/{f}').size)
for k in K:
    j=J[k];t=time.time()
    refs=[Image.open(f'/tmp/flux/{f}').convert('RGB').resize(RS(f)) for f in ([j['ref']] if isinstance(j.get('ref'),str) else j.get('ref',[]))]
    for g in j.get('g',[1]):
        i=p(image=refs or None,prompt_embeds=torch.load(f'/tmp/flux/e_{k}.pt').float(),height=j['h'],width=j['w'],num_inference_steps=j.get('s',4),guidance_scale=1.0,generator=torch.Generator().manual_seed(g),callback_on_step_end=lambda a,n,q,d:(print(k,n,round(time.time()-t),flush=True),d)[1]).images[0]
        i.save(f'/tmp/flux/{os.environ.get("SORTIE","o")}/{k}_{g}.png');print(k,g,'fini',round(time.time()-t),flush=True)
print('FINI')
