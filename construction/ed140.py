# tickets du 27/12, 22 h 39 à 22 h 55
# 38 : un parchemin roulé reste opaque ; le mot juste n'est plus teinté, il est le seul à rester ouvert
r("enroule=b=>{b.vers(0,420,'Cubic.inOut');this.tweens.add({targets:b.co,alpha:.55,duration:420})}","enroule=b=>b.vers(0,420,'Cubic.inOut')")
r("b.fait=1;b.co.setAlpha(.55)","b.fait=1")
r("g.n++;b.fait=1;b.teinte(0x9ff2cf);","g.n++;b.fait=1;")
r("if(b){b.fait=1;b.teinte(0x9ff2cf)}","if(b)b.fait=1")
# 34 : la prière en langues répond à des ténèbres que l'on voit, jamais à une menace hors de l'écran
r("M.nuit=tenebres.pres(s,460)||null;","{const o=tenebres.pres(s,460),k=s.cameras.main,w=k.worldView;M.nuit=o&&(Math.abs(o.x-h.x)<k.width/k.zoom/2+20||o.x>w.x-30&&o.x<w.right+30)?o:null}")
r("if(priere.va(partie,l)&&l)return","if(M.nuit&&priere.va(partie,l)&&l)return")
# 36 : ce qu'une fenêtre faisait lire s'arrête quand on la ferme ; une voix commencée en jouant va jusqu'au bout
r("if(muet||!this.vol)return;if(vite)this.coupe();","if(muet||!this.vol)return;if(vite)this.coupe();if(!$('pan').hidden&&!fermant)this.pan=1;")
r("const p=$('pan'),c=$('carte'),fin=()=>{","if(voix.pan){voix.pan=0;voix.coupe()}const p=$('pan'),c=$('carte'),fin=()=>{")
# les prières sont plus courtes : leur traduction aussi reste moins longtemps
r("(Psaume 68.2-3)',12000)","(Psaume 68.2-3)',9000)")
r(":k==='grec1'?'« Dieu se lève, ses ennemis se dispersent… Comme la fumée se dissipe, tu les dissipes. » (Psaume 68.2-3)'","")
