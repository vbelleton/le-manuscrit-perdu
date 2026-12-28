# demande 69 : la question « Tu pars déjà ? » arrive dès la fin du niveau, avant le parchemin brisé et le bilan ; « Non » laisse dans le niveau, avec un repère pour finir
r("confirme_(suite,reste){if(!this.manqueN_())return suite();","confirme_(suite,reste){if(!this.manqueN_()||this.etoilesOK)return suite();")
r(" fragment(N=1,de={x:5350,y:890}){this.fini=1;"," fragment(N=1,de={x:5350,y:890}){this.fini=1;this.stop();this.confirme_(()=>{this.etoilesOK=1;this.fragment_(N,de)},()=>this.revient_(N,()=>this.fragment(N,de)))}\n fragment_(N,de){")
r("revient_(N){const h=this.h,x=h.x,y=h.y;Object.assign(jeuPts,this.J_);this.J_=null;","revient_(N,finir=()=>this.bilan(N)){const h=this.h,x=h.x,y=h.y;if(this.J_)Object.assign(jeuPts,this.J_);this.J_=null;")
r("s.destroy();e.destroy();this.bilan(N)}","s.destroy();e.destroy();finir()}")
