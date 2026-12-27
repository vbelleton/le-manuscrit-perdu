# pour un processeur sans calcul bf16 : poids gardés en bf16 et dépliés à la volée (exact), ou en 8 bits (environ 2,5 fois plus rapide, un peu moins fidèle)
import torch,torch.nn as nn,torch.nn.functional as F
class L16(nn.Module):
    def __init__(s,l):super().__init__();s.w=l.weight.data.to(torch.bfloat16);s.b=l.bias.data.float() if l.bias is not None else None;s.in_features=l.in_features;s.out_features=l.out_features
    @property
    def weight(s):return torch.empty(0)
    def forward(s,x):return F.linear(x.float(),s.w.float(),s.b)
class L8(nn.Module):
    def __init__(s,l):
        super().__init__();torch.backends.quantized.engine='onednn';w=l.weight.data.float();e=w.abs().amax(1).clamp_min(1e-8)/127
        q=torch.quantize_per_channel(w,e.double(),torch.zeros(len(e),dtype=torch.long),0,torch.qint8);s.d=torch.ao.nn.quantized.dynamic.Linear(l.in_features,l.out_features,bias_=l.bias is not None,dtype=torch.qint8);s.d.set_weight_bias(q,l.bias.data.float() if l.bias is not None else None);s.in_features=l.in_features;s.out_features=l.out_features
    def forward(s,x):return s.d(x.float())
def allege(m,huit=()):
    n=0
    for nom,p in list(m.named_modules()):
        for k,c in list(p.named_children()):
            if type(c) is nn.Linear:
                h=c.weight.numel()>1e6 and any(z in nom+'.'+k for z in huit);setattr(p,k,(L8 if h else L16)(c));c.weight=None;n+=h
    for q in m.parameters():q.data=q.data.float()
    for a,b in m.named_buffers():
        if b.dtype==torch.bfloat16:b.data=b.data.float()
    return n
