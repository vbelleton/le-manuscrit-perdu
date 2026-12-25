# ---- un geste par personnage pour ramasser une étoile
r("if(q.baton){m(new T.CylinderGeometry(.022,.026,1.300,8),M('#7a4a2a'),bra[0][1],0,-.22,.12).rotation.x=1.571-.25;}","if(q.baton){const bt=m(new T.CylinderGeometry(.022,.026,1.300,8),M('#7a4a2a'),bra[0][1],0,-.22,.12);bt.rotation.x=1.571-.25;g.userData.bout=[gr(bt,0,.68,0),gr(bt,0,-.68,0)]}")
r("return{g,pose,bag:sacoche,rab,","return{g,pose,corps,tete,bag:sacoche,rab,")
i=s.index("vole(t){const P={x:0,y:0};");j=s.index("},maj(t,dt){",i)
s=s[:i]+r"""vole(t){const G=GESTES[sty]||GESTES.toi,H=o=>{const P={x:0,y:0};lieu(o,P);return P},v=sc.vise,A={v,h:sc.h,main:()=>{const P=H(b.main[v>0?1:0]);P.y-=10;return P},sac:()=>{const P=H(b.bag);P.y-=b.hanche?2:10;return P},coeur:()=>{const P=H(b.corps);P.x+=v*7;P.y-=13;return P},tete:()=>H(b.tete),bout:()=>{const l=(b.g.userData.bout||[b.main[0]]).map(H);return l[0].y<(l[1]||l[0]).y?l[0]:l[1]||l[0]}};
 this.file=this.file.filter(o=>{const e=o.e,p=(t-o.t)/G.d;if(!e.active)return 0;if(p>=1){e.setVisible(false).setAngle(0);this.plein=1;(G.fin||finEtoile)();return 0}const P=G.va(p,o,A);e.setPosition(P.x,P.y).setScale(P.s);if(G.note)G.note(p,o);return 1})"""+s[j:]
r("const k=(t-(this.prise??-9e3))/800,ouv=k>0&&k<1.050?Math.min(1,k*4,(1.050-k)*7):0;","const G=GESTES[sty]||GESTES.toi,k=(t-(this.prise??-9e3))/(G.d+40),ouv=!G.fait&&k>0&&k<1.050?Math.min(1,k*4,(1.050-k)*7):0;if(k<1&&G.fait)G.fait(k,w,sc.vise>0?'2':'1',sc.vise>0?'1':'2',sol&&vit<20);")
r("if(k<1){const z=Math.min(1,Math.max(0,(k-.3)/.38))","if(k<1&&!G.fait){const z=Math.min(1,Math.max(0,(k-.3)/.38))")
r("const p3=D3&&new b.g.position.constructor(),","const sty=ro||(ouvert_(TROUPE.find(p=>p.k===tresor.qui)||TROUPE[0])?tresor.qui:'toi'),p3=D3&&new b.g.position.constructor(),")
r("// héros animé en temps réel\n",r"""// gestes : d = durée ; fait = la pose (n = bras proche, l = bras lointain) ; va = le trajet de l'étoile
const finEtoile=()=>{son(520,.12,'sine',.12,1.500);son(1568,.18,'sine',.05,1,.03)};
const GESTES=(()=>{const lis=q=>{q=Math.min(1,Math.max(0,q));return q*q*(3-2*q)},part=(p,a,b)=>lis((p-a)/(b-a)),mel=(A,B,q,s0,s1)=>({x:A.x+(B.x-A.x)*q,y:A.y+(B.y-A.y)*q,s:s0+(s1-s0)*q}),note=(...N)=>(p,o)=>{o.n??=0;while(o.n<N.length&&p>=N[o.n][0]){const[,f,d=.4,ty='triangle',v=.09]=N[o.n++];son(f,d,ty,v,1.003)}};
 // le trajet s'enchaîne : arrivée, moment propre au personnage, puis disparition
 const suite=(a,c,ici,ou)=>(p,o,A)=>{if(p<a)return mel(o,ici(0,A,o),part(p,0,a),1.150,.62);if(p<c)return{s:.62,...ici((p-a)/(c-a),A,o)};return mel(ici(1,A,o),ou(A,o),part(p,c,1),.62,.12)};
 return{
 toi:{d:760,va(p,o,A){const M=A.main();if(p<.32)return mel(o,M,part(p,0,.32),1.150,.58);if(p<.7)return{...M,s:.58};return mel(M,A.sac(),(p-.7)/.3,.58,.18)}},
 // la fronde : l'étoile tourne au-dessus de la tête
 david:{d:1050,fait(k,w,n,l){if(k<.68){w['b'+n]=3.050+Math.sin(k*42)*.16;w['c'+n]=.12;w['b'+l]=.5;w.t=-.15}else{w['b'+n]=.1;w['c'+n]=.5}},note:note([.18,320,.16,'sine',.07],[.34,400,.16,'sine',.08],[.5,500,.2,'sine',.09]),va:suite(.18,.7,(q,A)=>{const M=A.main(),a=q*Math.PI*4.500;return{x:M.x+A.v*Math.cos(a)*36,y:M.y-4+Math.sin(a)*13,s:.62+.1*Math.sin(a)}},A=>A.sac())},
 // les mains levées : elle descend du ciel, tout doucement
 daniel:{d:1100,fait(k,w){if(k<.72){w.b1=w.b2=2.500;w.c1=w.c2=.35;w.t=-.32;w.l=(w.l||0)*.4-.06}else{w.b1=w.b2=.95;w.c1=w.c2=1.350}},note:note([.3,784,.6,'sine',.07],[.5,988,.6,'sine',.07],[.7,1175,.7,'sine',.07]),va:suite(.28,.74,(q,A)=>({x:A.h.x+A.v*6+Math.sin(q*6.300)*7,y:A.h.y-98+40*q,s:.62+.14*Math.sin(q*3.140)}),A=>A.coeur())},
 // la glaneuse : l'étoile tombe au sol, elle se penche et la relève avec les épis
 ruth:{d:1050,fait(k,w,n,l,arret){if(k<.56){w.l=arret?.66:.5;w.y=arret?4:2;w['b'+n]=1.150;w['c'+n]=.05;w['b'+l]=-.35;if(arret){w.p1=w.p2=.55;w.j1=w.j2=.35}}else{w['b'+n]=.5;w['c'+n]=1.100;w.t=.1}},note:note([.24,392,.15],[.6,659,.3]),va(p,o,A){const S={x:A.h.x+A.v*27,y:A.h.y+20},M=A.main();if(p<.26){const q=p/.26;return{x:o.x+(S.x-o.x)*q,y:o.y+(S.y-o.y)*q*q,s:1.150-.5*q}}if(p<.44)return mel({x:S.x,y:S.y-Math.abs(Math.sin((p-.26)/.18*3.140))*9},M,part(p,.36,.44),.65,.62);if(p<.74)return{...M,s:.62};return mel(M,A.sac(),part(p,.74,1),.62,.12)}},
 // le bâton levé : l'étoile vient se poser à son sommet, puis glisse le long du bois
 moise:{d:1100,fait(k,w){if(k<.76){w.b1=1.500+.25*Math.sin(Math.min(1,k*3)*1.570);w.c1=.05;w.b2=-.2;w.t=-.16}else{w.b1=.9;w.c1=.6}},note:note([.3,196,.5,'sine',.12],[.34,1047,.5,'sine',.06],[.5,1568,.6,'sine',.05]),va:suite(.3,.7,(q,A)=>{const B=A.bout();return{x:B.x,y:B.y-6,s:.62+.34*Math.sin(q*3.140)}},A=>A.main())},
 // les mains sur le cœur
 anne:{d:950,fait(k,w){if(k<.36){w.b1=w.b2=1.500;w.c1=w.c2=.25}else{w.b1=w.b2=.72;w.c1=w.c2=1.950;w.t=.2}},note:note([.42,523,.5,'sine',.09],[.6,659,.5,'sine',.08],[.78,784,.6,'sine',.08]),va:suite(.42,.72,(q,A)=>{const C=A.coeur();return{x:C.x+A.v*7,y:C.y-2,s:.62+.16*Math.sin(q*9.400)}},A=>A.coeur())},
 // elle fait le tour de la couronne et s'y pose
 salomon:{d:1150,fait(k,w,n,l){w['b'+n]=k<.8?.95:.3;w['c'+n]=.2;w['b'+l]=.45;w['c'+l]=1.700;w.t=-.1;w.l=(w.l||0)*.5-.05},note:note([.24,659,.25,'triangle',.07],[.44,784,.25,'triangle',.07],[.62,1047,.5,'triangle',.08]),va:suite(.24,.78,(q,A)=>{const C=A.tete(),a=1.570-q*Math.PI*3;return{x:C.x+Math.cos(a)*31,y:C.y-15+Math.sin(a)*8,s:.62+.12*Math.sin(a)}},A=>{const C=A.tete();return{x:C.x,y:C.y-15}})},
 // le musicien : trois notes, l'étoile danse sur chacune
 asaph:{d:1200,fait(k,w,n,l){w['b'+l]=1.250;w['c'+l]=.9;w['b'+n]=1+.38*Math.sin(k*19);w['c'+n]=1.150;w.t=.08},note:note([.24,392,.8],[.42,494,.8],[.6,587,.9],[.6,784,.9,'sine',.05]),va:suite(.24,.78,(q,A)=>({x:A.h.x+A.v*(26-q*8),y:A.h.y-12-Math.abs(Math.sin(q*Math.PI*3))*24,s:.62+.1*Math.sin(q*18.800)}),A=>A.sac())}}})();
// héros animé en temps réel
""")
r("if(partie.m){partie.m.im.destroy();","if(partie.m){partie.m.file?.forEach(o=>o.e.setVisible(false));partie.m.im.destroy();")
