import sys,json,torch,time
from diffusers import Flux2KleinPipeline
J=json.load(open(sys.argv[1]));t=time.time()
from leger import allege
p=Flux2KleinPipeline.from_pretrained('/tmp/flux/m',transformer=None,vae=None,torch_dtype=torch.bfloat16);allege(p.text_encoder)
for k,j in J.items():
    with torch.no_grad():e,_=p.encode_prompt(prompt=j['p'],device='cpu')
    torch.save(e.clone(),f'/tmp/flux/e_{k}.pt');print(k,e.shape,round(time.time()-t),flush=True)
