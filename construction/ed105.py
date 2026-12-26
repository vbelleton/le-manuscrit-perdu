# 2.5.0 : modèles 3D tirés des dessins peints (TripoSR, licence MIT) : la peinture en texture, un squelette pour bouger
import json as _j,os as _o,glob as _g
_m={_o.path.basename(f)[:-5]:_j.load(open(f))for f in sorted(_g.glob('/tmp/w/modeles/*.json'))}
r(" let nes=0;\n function bonhomme(q,pl=0){"," let nes=0;\n const PEINTS3="+_j.dumps(_m,separators=(',',':'))+";\n"+open('/tmp/w/modele.js').read()+" bonhomme.pret=()=>Promise.all(Object.keys(PEINTS3).flatMap(k=>moule(k).im.map(m=>m.decode().catch(()=>{}))));\n function bonhomme(q,pl=0){if(q.peint&&PEINTS3[q.peint])return bonhommeP(q.peint,q);")
r("{fille:1,coif:'flamme',","{peint:'eleve',fille:1,coif:'flamme',")
# matières peintes pour les pierres et la terre des niveaux
import base64 as _b
_t=lambda k:'data:image/webp;base64,'+_b.b64encode(open('/tmp/w/textures/'+k+'.webp','rb').read()).decode()
r("const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const b=new T.CanvasTexture(c);b.wrapS=b.wrapT=T.RepeatWrapping;return tex[n]={t,b}","const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;const b=new T.CanvasTexture(c);b.wrapS=b.wrapT=T.RepeatWrapping;if(MATIERES[n]){const i=new Image();i.onload=()=>{x.drawImage(i,0,0,512,512);t.needsUpdate=b.needsUpdate=true};i.src=MATIERES[n]}return tex[n]={t,b}")
r(" const tex={};function peinture(n){"," const MP=['"+_t('tpierre')+"','"+_t('tsol')+"'],MATIERES={pierre:MP[0],roche:MP[1],peint:MP[1]};\n const tex={};function peinture(n){")
