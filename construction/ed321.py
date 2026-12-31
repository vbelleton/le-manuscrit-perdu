# Ticket 223 : lever la main pour toucher le sceau, au lieu de se cogner la tête.
# Le choix du mot ne change pas : seul le geste du héros est plus lisible.
r(
"return{im,geste:0,plein:0,main:!!D3,file:[],",
"return{im,geste:0,touche:-9e3,plein:0,main:!!D3,file:[],",
1)
r(
"b.attend=t+500;\n    if(!g.ouvert){",
"b.attend=t+500;if(this.m)this.m.touche=t;\n    if(!g.ouvert){",
1)
r(
"\n  if(t<this.geste){",
"""
  if(t>=this.geste){const q=(t-this.touche)/420;if(q>=0&&q<1){const p=Math.sin(Math.PI*q),n=sc.vise>0?'2':'1',l=n==='2'?'1':'2';w['b'+n]=(w['b'+n]||0)*(1-p)+(2.980-.05*Math.sin(q*Math.PI*3))*p;w['c'+n]=(w['c'+n]||0)*(1-p)+(.07+.08*(1-p))*p;w['b'+l]=(w['b'+l]||0)*(1-p)+(-.30)*p;w['c'+l]=(w['c'+l]||0)*(1-p)+.850*p;w.tw=(w.tw||0)+.08*p}}
  if(t<this.geste){""",
1)

r(
"b.attend=this.time.now+380;b.bouge();this.frappe(b)",
"b.attend=this.time.now+380;if(this.m)this.m.touche=this.time.now;b.bouge();this.frappe(b)",
1)
