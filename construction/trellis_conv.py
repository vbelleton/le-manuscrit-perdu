import trimesh,numpy as np,sys
from scipy.spatial import cKDTree
m=trimesh.load(sys.argv[1],force='mesh',process=False)
im=np.asarray(m.visual.material.baseColorTexture.convert('RGB'));uv=np.asarray(m.visual.uv);H,W=im.shape[:2];c=im[np.clip(((1-uv[:,1]%1)*H).astype(int),0,H-1),np.clip((uv[:,0]%1*W).astype(int),0,W-1)];c=np.c_[c,np.full(len(c),255)].astype('u1')
V=np.asarray(m.vertices);print('glb',m.bounds,len(m.faces),len(V))
q=np.round(V*20000).astype(int);_,i,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
V=V[i];c=c[i];F=inv[m.faces];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
V=np.stack([V[:,2],V[:,0],V[:,1]],1)
r=trimesh.load(sys.argv[2],process=False);a,b=r.bounds,np.array([V.min(0),V.max(0)])
k=(a[1,2]-a[0,2])/(b[1,2]-b[0,2]);V=V*k;b*=k;V+=np.array([0,(a[0,1]+a[1,1])/2-(b[0,1]+b[1,1])/2,a[0,2]-b[0,2]]);V[:,0]+=np.median(r.vertices[:,0])-np.median(V[:,0])
o=trimesh.Trimesh(V,F,vertex_colors=c,process=False)
C=trimesh.graph.connected_components(o.edges,min_len=1);print('morceaux',sorted(map(len,C))[::-1][:6])
print(o.bounds,r.bounds)
low=V[V[:,2]<V[:,2].min()+.06];print('pieds avant/arrière',low[:,0].min(),low[:,0].max(),'médiane',np.median(V[:,0]))
o.export('/tmp/kk/trel_'+sys.argv[3].split('/')[-1])

trimesh.repair.fix_normals(o);o.export('/tmp/kk/trel_'+sys.argv[3].split('/')[-1])
t=V[:,2]>V[:,2].max()-.28;t&=V[:,2]<V[:,2].max()-.16
for n,g in(('avant',V[:,0]>np.median(V[t,0])+.05),('arriere',V[:,0]<np.median(V[t,0])-.05)):print(n,c[t&g].mean(0))
print('volume',o.volume,o.is_watertight)
z=o.subdivide();z.visual.vertex_colors=c[cKDTree(V).query(z.vertices)[1]];z.export(sys.argv[3])
