# ---- ambiance plus sombre de jour, pour que les étoiles ressortent
i=s.index("torche.intensity=dd*220}\n")
r("torche.intensity=dd*220}\n","torche.intensity=dd*220;sc.fog.color.set(th.brume)}\n  else if(!DUO[s.scene.key]){hemi.intensity=th.amb[2];sol.intensity=th.soleil[1];sc.fog.color.set(th.brume)}\n  const jo=Math.min(1,sol.intensity/3.300)*(s.scene.key==='vallee'?1.35:1),os=s.scene.key==='jerusalem'?1:jo;hemi.intensity*=1-.4*jo;sol.intensity*=1-.46*jo;sc.fog.color.multiplyScalar(1-.42*os);sc.backgroundIntensity=1-.42*os;\n")
r("mat('#ffc928',{emissive:'#c97a00',emissiveIntensity:.55,metalness:.25,roughness:.32}));return{g,","mat('#ffd23a',{emissive:'#ffa51f',emissiveIntensity:.85,metalness:.2,roughness:.3}));const lu=new T.Sprite(MA.lueur||(MA.lueur=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,2,32,32,32);q.addColorStop(0,'#ffdf7acc');q.addColorStop(.4,'#ffc04055');q.addColorStop(1,'#ffc04000');x.fillStyle=q;x.fillRect(0,0,64,64);return new T.SpriteMaterial({map:new T.CanvasTexture(c),blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false})})()));lu.scale.setScalar(82);lu.position.z=-4;g.add(lu);return{g,")
# ---- fiches détaillées du lexique
r("function lexique(){",rd('fiches.js')+"function lexique(){")
r("x.append(el('dt',e[0]),el('dd',e[1]));d.append(x)}c.append(d)}","const b=el('button',e[0],'mot');b.type='button';b.setAttribute('aria-label',e[0]+' : en savoir plus');b.onclick=()=>fiche(c,e);const t=el('dt');t.append(b);x.append(t,el('dd',e[1]));d.append(x)}c.append(d)}")
r("d.replaceChildren(el('b',e[0]),' '+e[1]);","d.replaceChildren(el('b',e[0]),' '+e[1]+' ');const q=el('button','En savoir plus','mot');q.type='button';q.onclick=v=>{v.stopPropagation();fiche(c,e)};d.append(q);")
r("</style></head>",""".fiche{position:absolute;inset:0;background:#f3e3bb;overflow:auto;padding:24px clamp(18px,4vw,46px);z-index:3}.fiche h2{margin-bottom:4px}.fiche .court{font-size:20px;font-weight:500;margin:6px 0 14px}.fiche section{margin:0 0 14px;max-width:44em}.fiche h3{margin:0 0 3px;font-size:21px;color:#a83417}.fiche p{margin:0 0 6px;font-size:18px;line-height:1.45}.fiche blockquote{margin:4px 0;padding:8px 16px;border-left:5px solid #c98a4e;background:#fff8e2;font-size:18px}.fiche blockquote{white-space:pre-line}.fiche .go{position:sticky;bottom:0;box-shadow:0 0 0 8px #f3e3bb}.fiche .voir{display:flex;flex-wrap:wrap;gap:8px}.fiche .voir button{background:#e3cd97;color:#3a2418;padding:6px 14px}
</style></head>""")
import glob
C={}
for f in sorted(glob.glob('/tmp/w/tts/st_out/*.json')):
    q=json.load(open(f));C[q['k']]=q['b']
if len(C)<71:
    s=s.replace('"4|je n ai personne','"malade|je n ai personne')
else:
    i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);anc=json.loads(s[i:j]);print('voix',len(anc),'->',len(C),'sans équivalent :',[k for k in anc if k not in C]);s=s[:i]+json.dumps(C,ensure_ascii=False)+s[j:]
    r("Voix : Piper, d’après SIWIS (CC BY 4.0) et UPMC (CC BY-SA 4.0).","Voix de synthèse : Supertonic 3, de Supertone.")
# ---- rue et salle de Jérusalem : poteaux jusqu'au sol, plus de mur ni de meuble traversé
r("auvent(x,y,z,l,c){","auvent(x,y,z,l,c,sol=1000){")
r("f(cyl,x+a*(l/2-5),y+75,z+38,3,160,3,...bois)","f(cyl,x+a*(l/2-5),(y+sol)/2,z+38,3,sol-y+6,3,...bois)")
r("E.auvent(x,846,-56,170,","E.auvent(x,846,-84,170,")
r("E.auvent(ZJ(585),846,-56,","E.auvent(ZJ(585),846,-84,")
r("f(boite,ZJ(3600),780,-150,830,470,60,","f(boite,ZJ(3720),780,-150,1070,470,60,")
r("f(boite,ZJ(3600),300,-60,830,540,230,","f(boite,ZJ(3720),300,-60,1070,540,230,")
r("f(boite,ZJ(3212),790,-50,34,430,170,","f(boite,ZJ(3212),790,-92,34,430,78,")
r("f(boite,ZJ(3660),755,-46,392,162,64,","f(boite,ZJ(3660),755,-74,408,170,56,")
r("f(boite,ZJ(3660),755,-20,364,134,22,","f(boite,ZJ(3660),755,-48,380,142,16,")
r("f(boite,ZJ(3660),968,-4,84,66,70,","f(boite,ZJ(3660),968,-68,84,66,62,")
r("f(boite,ZJ(3660),929,-4,112,16,88,","f(boite,ZJ(3660),929,-68,112,16,76,")
r("for(const x of[ZJ(3290),3440,ZJ(3900)])","for(const x of[ZJ(3290),ZJ(3900)])")
r("   // la salle oubliée\n   f(","   for(let x=-300;x<7500;x+=400)f(boite,x,870,-250,402,280,30,'#a98256','#ecd3a4',{arr:4,ech:1});\n   // la salle oubliée\n   f(") if "   // la salle oubliée\n   f(" in s else None
# ---- ramasser une étoile : la main la saisit, passe derrière l'épaule et la dépose dans le sac, qui s'ouvre
r("  const col=m(new T.TorusGeometry(.15,.062,12,24),ech,corps,0,.5,0);","  const rab=gr(corps,0,.51,-.15);m(new T.BoxGeometry(.35,.045,.22),M(q.s,{roughness:.55}),rab,0,0,-.1);m(new T.BoxGeometry(.07,.06,.03),M(q.z),rab,0,-.02,-.215);\n  const col=m(new T.TorusGeometry(.15,.062,12,24),ech,corps,0,.5,0);")
r("   robe=gr(corps,0,0,0);","   rab.visible=false;robe=gr(corps,0,0,0);")
r("return{g,pose,bag:sacoche}}","return{g,pose,bag:sacoche,rab,hanche:!!herite,main:[bra[0][1].children[1],bra[1][1].children[1]]}}")
r("  const a=1-Math.exp(-dt/(sol&&vit>20?28:55));for(const n in c)","  const k=(t-(this.prise??-9e3))/800,ouv=k>0&&k<1.050?Math.min(1,k*4,(1.050-k)*7):0;b.rab.rotation.x+=(1.700*ouv-b.rab.rotation.x)*.4;if(k<1){const z=Math.min(1,Math.max(0,(k-.3)/.38)),q=z*z*(3-2*z);const n=sc.vise>0?'2':'1';w['b'+n]=1.700+(b.hanche?-1.950:2.250)*q;w['c'+n]=.1+(b.hanche?.25:2.100)*q;w.t=(w.t||0)-.22*(1-q)}\n  const a=1-Math.exp(-dt/(k<1?38:sol&&vit>20?28:55));for(const n in c)")
i=s.index("  this.tweens.add({targets:{p:0},p:1,duration:620,ease:'Sine.in',onUpdate:(_,o)=>{const p=o.p;e.setPosition(x0+(h.x-this.vise*15-x0)*p")
s=s[:i]+"""  if(this.m?.main){this.m.prend(e);return}
"""+s[i:]
r(" return{im,geste:0,plein:0,maj(t,dt){"," const p3=D3&&new b.g.position.constructor(),lieu=(o,P,dx=0,dy=0)=>{o.updateWorldMatrix(true,false);p3.setFromMatrixPosition(o.matrixWorld);P.x=p3.x+dx;P.y=-p3.y+dy};\n return{im,geste:0,plein:0,main:!!D3,file:[],prend(e){const t=sc.time.now;if(t-(this.prise??-9e3)>260)this.prise=t;this.file.push({e,x:e.x,y:e.y,t})},vole(t){const P={x:0,y:0};this.file=this.file.filter(o=>{const e=o.e,p=(t-o.t)/760;if(!e.active)return 0;if(p>=1){e.setVisible(false);this.plein=1;son(520,.12,'sine',.12,1.500);son(1568,.18,'sine',.05,1,.03);return 0}lieu(b.main[sc.vise>0?1:0],P);const mx=P.x,my=P.y-10;if(p<.32){const q=p/.32,z=q*q*(3-2*q);e.setPosition(o.x+(mx-o.x)*z,o.y+(my-o.y)*z).setScale(1.150-.57*z)}else if(p<.7)e.setPosition(mx,my).setScale(.58);else{const q=(p-.7)/.3;lieu(b.bag,P,0,b.hanche?-2:-10);e.setPosition(mx+(P.x-mx)*q,my+(P.y-my)*q).setScale(.58-.4*q)}return 1})},maj(t,dt){")
r("if(b.g.parent!==g){g.add(b.g)","if(this.file.length)this.vole(t);if(b.g.parent!==g){g.add(b.g)")
