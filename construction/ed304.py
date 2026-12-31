# 2.39.0 : retours de l'essai du 30/12 (demandes 206, 207, 208, 211, 212, 213 et vide du désert)
# 206 : la phrase du haut garde sa largeur, même avec le bouclier ou une consigne à éviter
a="body #dit.bas{top:calc(var(--haut,0px) + 66px)"
r(a,"body:has(#tb) #dit:is(.bas,:not(.bas)),body:has(#tb:not([hidden])) #dit:is(.bas,:not(.bas)){left:50%;right:auto;width:max-content;max-width:min(440px,calc(100% - 24px));transform:translateX(-50%)}\n"+a)
# 207 : l'alarme et la voix dès l'entrée dans le passage ; l'eau part de plus loin et laisse le temps d'écouter
r("if(sec&&h.x>5330&&!this.referme){this.referme=5040;this.alarme_()}","if(sec&&h.x>MX[0]+20&&!this.referme){this.referme=MX[0]-330;this.part_=t+12000;this.dite_=0;if(t>(this.alt_||0)){this.alt_=t+9000;this.alarme_()}else this.part_=t+1500}if(!this.dite_&&ligne.vu?.t.startsWith('Attention ! L’eau')){this.dite_=1;this.part_=t+1700}")
# l'avertissement passe devant les phrases en attente
r("dit('Attention ! L’eau arrive derrière toi, cours !',3600,'heros')","{dit('Attention ! L’eau arrive derrière toi, cours !',3600,'heros');const q=ligne.q,i=q.findIndex(e=>e.t.startsWith('Attention ! L’eau'));if(i>0)q.unshift(...q.splice(i,1))}")
r("this.referme=Math.min(MX[1],this.referme+(difficulte.k==='facile'?d>430?250:135:d>430?310:175)*dt/1000)","this.referme=Math.min(MX[1],this.referme+(t<this.part_?0:difficulte.k==='facile'?d>430?250:135:d>430?310:175)*dt/1000)")
r("if(this.al_){const n=this.referme","if(this.al_?.active){const n=this.referme")
# 208 : les parchemins d'une inscription sont là dès le début, roulés ; ils s'ouvrent une fois le texte lu
r("la=pose&&d<g.l,av=g.p;","la=pose&&d<g.l&&!g.gele,av=g.p;")
r("if(pose&&!la&&g.b.some(","if(pose&&!la&&!g.gele&&g.b.some(")
q0="  const b=this.blocs(E.choix.map((c,i)=>[c,E.x+(i-1)*(E.pas||144),g-146]),[E.bon],"
i=s.index(q0);j=s.index(");b.b.forEach(q=>this.eclat(q.x,q.y,0xc0afe6,10));dit('Dans quelle langue est-ce écrit ?',4500)}",i)
appel=s[i+len("  const b="):j+1]
s=s[:i]+"  const b=E.g;b.gele=0;"+s[j+2:]
r("if(E2.porte_)this.ouvre(E2.porte_)}}\n inscription(){","if(E2.porte_)this.ouvre(E2.porte_)}else{E2.g=((E,g)=>"+appel+")(E2,g);E2.g.gele=1}}\n inscription(){")
i=s.index("  this.blocs(menteur.melange(['latin','grec','hébreu'])");j=s.index(").b.forEach(b=>this.eclat(b.x,b.y,0xc0afe6,10))}",i)
mur=s[i+2:j+1]
s=s[:i]+"  this.gl_.gele=0;this.gl_"+s[j+1:]
r("  this.lampe=this.add.image(ZJ(3660),904,'lampe')","  this.gl_="+mur+";this.gl_.gele=1;\n  this.lampe=this.add.image(ZJ(3660),904,'lampe')")
# 212 : sur une plateforme étroite, chaque rangée d'étoiles est centrée
r("pose_({L,sols,plats=[],relais,serp=[],etoiles,jarre:J,rouleau}){","pose_({L,sols,plats=[],relais,serp=[],etoiles,jarre:J,rouleau}){this.plats_=plats;")
r(" ecarte_(){if(this.ecart_===this.et||!this.et)return;this.ecart_=this.et;",""" centre_(){for(const[x,y,w,h]of[...(this.sols||[]),...(this.plats_||[])]){if(w<60||w>470||(h||34)>40)continue;const L=this.et.filter(e=>!e.cache&&!e.sec&&e.x>x-6&&e.x<x+w+6&&e.y<y-20&&e.y>y-130);
  for(const Y of new Set(L.map(e=>e.y))){const R=L.filter(e=>e.y===Y),X=R.map(e=>e.x),d=x+w/2-(Math.min(...X)+Math.max(...X))/2;if(Math.abs(d)>3)for(const e of R)e.x+=d}}}
 ecarte_(){if(this.ecart_===this.et||!this.et)return;this.ecart_=this.et;this.centre_();""")
# 213 : dans la foule, la personne du milieu est celle que l'on entend : une femme, un homme, un garçon
r("GENS[(k*3+i*2+(k>1))%6]","GENS[[[2,0,4],[5,3,1],[1,2,5]][k][i]]")
# désert : le vide avant le premier pupitre est moins large, et une chute n'y ramène plus au début du niveau
r("[1200,1000,500,500],[1860,1000,500,500]","[1200,1000,540,500],[1860,1000,500,500]")
r("trous:[[1700,1860],[3060,4390]]","trous:[[1740,1860],[3060,4390]]")
r("retour(){coeurs(this.coeur);const[x,y]=DR[this.relais];","retour(){coeurs(this.coeur);const[x,y]=!this.relais&&this.h.x>1690?[1560,1000]:DR[this.relais];")
# 211 : « Béthesda » dit en entier (nouvelle prise de la première phrase, tts/bethesda_.mp3)
import base64 as b64_
i=s.index('id="clips"');i=s.index('>',i)+1;j=s.index('</script>',i);C_=json.loads(s[i:j]);k_=[k for k in C_ if k.startswith('selon l évangile de jean on croyait')];assert len(k_)==1
C_[k_[0]]=b64_.b64encode(open('/tmp/w/tts/bethesda_.mp3','rb').read()).decode();s=s[:i]+json.dumps(C_,ensure_ascii=False)+s[j:]
