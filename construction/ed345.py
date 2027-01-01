# ticket 294 (suite de la PR 236), Jérusalem : la classe se baisse vraiment sous les plateformes basses.
# Le test du plafond oubliait les plateformes en bois (JP), et le modèle 3D ne savait pas se baisser.
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

r("const plafond_=(x,y)=>{for(const[X,Y,L,H]of JS)if(Y+H<y-8&&Y+H>y-68&&x>X-14&&x<X+L+14)return 1;return 0};e.bas=!!(plafond_(e.x+20,e.pied)||",
  "const plafond_=(x,y)=>{for(const[X,Y,L,H=34]of[...JS,...JP])if(Y+H<y-8&&Y+H>y-92&&x>X-14&&x<X+L+14)return 1;return 0};e.bas=!!(!e.vol&&(plafond_(e.x+22,e.pied)||plafond_(e.x-8,e.pied))||")
r("function marcheur_(m,i,S){const c=CORPS_(),V={};let ph=i*1.7,",
  "function marcheur_(m,i,S){const c=CORPS_(),V={};let bs=0,pb=0,ph=i*1.7,")
r(" souple_(c,V,w,dt,co?28:46,!co&&!o.vol,LENT_);const but=co||o.vol?1.1:.62;",
  """ bs+=((o.bas&&!o.vol?1:0)-bs)*(1-Math.exp(-dt/(o.bas?70:140)));pb+=Math.abs(dx)/64;
 if(bs>.01){const B=baisse_(m,['toi','elle','voute','voute','toi'][i],i===3?.8:.62,pb,co,t);for(const n in B)w[n]=(w[n]||0)+(B[n]-(w[n]||0))*bs}
 souple_(c,V,w,dt,co?28:46,!co&&!o.vol&&bs<.1,LENT_);const but=co||o.vol?1.1:.62;""")
