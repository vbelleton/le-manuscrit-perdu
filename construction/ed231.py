# ticket 165 : les jarres sont solides et leur contact garde le même déclenchement
r("A.add.existing(j,true);A.add.overlap(h,j,()=>{",
  "A.add.existing(j,true);A.add.collider(h,j,()=>{",3)

r("A.add.existing(s,true);",
  "A.add.existing(J_,true);A.add.existing(s,true);")
r("A.add.existing(J_,true);A.add.existing(s,true);",
  "A.add.existing(J_,true);A.add.existing(s,true);const ouvrir=()=>{if(s.pris||this.busy)return;s.pris=1;J_.setTint(0x776699);s.setVisible(false);s.body.enable=false;g.destroy();this.atterrit_(()=>{this.stop();f()})};A.add.collider(h,J_,ouvrir);")
r("A.add.overlap(h,s,()=>{if(s.pris||this.busy)return;s.pris=1;J_.setTint(0x776699);s.setVisible(false);s.body.enable=false;g.destroy();this.atterrit_(()=>{this.stop();f()})});",
  "A.add.overlap(h,s,ouvrir);")
