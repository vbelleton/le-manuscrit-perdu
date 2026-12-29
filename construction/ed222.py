# retour du 29/12 : l'image glisse encore dans la classe et la maison. Le lent zoom de 16 s n'avait été ôté que dans le bus :
# il est ôté de toutes les cinématiques, qui n'ont plus qu'une apparition en fondu.
r("#intros canvas.dcar{animation:ivu .7s ease-out .3s backwards}\n","")
r("animation:ivu .7s ease-out .3s backwards,ipan 16s ease-out forwards;transform-origin:45% 100%}#intros canvas.b{animation-name:ivu,ipan2}","animation:ivu .7s ease-out .3s backwards}")
# fenêtre très large : les bords du décor étaient prolongés en miroir et glissaient à l'envers quand la caméra bougeait.
# Le décor flouté, immobile, prend la place du miroir ; en largeur, la caméra ne bouge plus du tout (elle ne cadre qu'en portrait).
i_=s.index("    // écran très large : le bord du décor se prolonge en miroir");j_=s.index("ox,zh);Z.restore()}}}",i_)+len("ox,zh);Z.restore()}}}")
s=s[:i_]+"""    // écran très large : de chaque côté, le même décor flouté et assombri, qui ne bouge pas
    if(ox>0){const k=nom+zw+'x'+zh;if(bords.k!==k){const fo=I(peints.fond(nom)),p=el('canvas'),c=bords.c=el('canvas');bords.k=k;p.width=40;p.height=Math.max(8,Math.round(40*zh/zw));const y=p.getContext('2d'),e=c.getContext('2d'),fw=fo.naturalWidth||fo.width,fh=fo.naturalHeight||fo.height,sh=Math.min(fh,fw*zh/zw);y.imageSmoothingQuality='high';y.drawImage(fo,0,(fh-sh)*.8,fw,sh,0,0,p.width,p.height);c.width=zw;c.height=zh;e.imageSmoothingQuality='high';e.drawImage(p,0,0,zw,zh);e.fillStyle='#0c061866';e.fillRect(0,0,zw,zh);
      const G=e.createLinearGradient(0,0,zw,0),u=ox/zw,v=(ox+zu*.05)/zw;for(const[a,o]of[[0,'#000'],[u,'#000'],[v,'#0000'],[1-v,'#0000'],[1-u,'#000'],[1,'#000']])G.addColorStop(a,o);e.globalCompositeOperation='destination-in';e.fillStyle=G;e.fillRect(0,0,zw,zh)}Z.drawImage(bords.c,0,0)}}"""+s[j_:]
r("let tl=0,lk=0,tc=0,vise_=null;","let tl=0,lk=0,tc=0,vise_=null;const bords={};")
r("const b=cible||!vise_?[bx,","const b=!serre?[W/2,H/2,1]:cible||!vise_?[bx,")
r("cam=u<40&&serre&&cible?b:","cam=!serre||u<40&&cible?b:")
# les dernières notes de la musique du jeu (1,6 s déjà lancées) ne débordent plus sur la vraie musique
r("if(vraie.maj()){this.t=ac.currentTime+1;this.vr=1;","if(vraie.maj()){this.t=ac.currentTime+1;this.vr=1;if(this.kg!==0){this.kg=0;this.eg.gain.cancelScheduledValues(ac.currentTime);this.eg.gain.setTargetAtTime(0,ac.currentTime,.12)}")
