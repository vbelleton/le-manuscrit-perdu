# 2.33.1 : un simple saut à côté d'une plateforme suffit pour s'y accrocher, sans flèche
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
r("Math.abs(b.x-A.x)>60||","Math.abs(b.x-A.x)>90||")
r("if(auSol||b.velocity.y<=-160||this.ko>t||!(d||g)||d&&g)return;const c=d?1:-1;","if(auSol)this.ysol=b.bottom;if(auSol||b.velocity.y<=-160||this.ko>t||d&&g||clavier.down('z')||T.z)return;\n  const seul=!d&&!g;for(const c of seul?[this.vise<0?-1:1,this.vise<0?1:-1]:[d?1:-1]){")
r("this.physics.overlapRect(c>0?b.right-6:b.left-10,b.bottom-84,16,88,true,true)","this.physics.overlapRect(c>0?b.right-6:b.left-34,b.bottom-84,40,88,true,true)")
r("z<-6||z>10)continue;\n   if(e<44){","z<-6||z>(seul?34:10)||seul&&!(this.ysol>y+40))continue;\n   if(seul?b.velocity.y<0&&e<44:e<44){if(seul)continue;")
r("son(180,.12,'triangle',.08,1.3);this.eclat(q,y,0xf0dcae,6);return}\n }","son(180,.12,'triangle',.08,1.3);this.eclat(q,y,0xf0dcae,6);return}}\n }")
