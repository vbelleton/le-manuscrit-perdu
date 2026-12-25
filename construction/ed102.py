# 2.4.1 : la musique ne se coupe plus. Notes prévues d'avance, sortie réveillée si le navigateur l'endort, baisse plus douce sous les voix
r("while(this.t<ac.currentTime+.2){","while(this.t<ac.currentTime+1.1){")
r(" avance(){if(this.t<ac.currentTime)"," avance(){if(ac.state!=='running'){if(!document.hidden)ac.resume().catch(()=>{});return}if(this.t<ac.currentTime)")
r("this.f.frequency.setTargetAtTime(x?800:16000,ac.currentTime,.12)","this.f.frequency.setTargetAtTime(x===2?4200:x?2400:16000,ac.currentTime,.25)")
r("this.vol*(x===2?.4:x?.5:1),ac.currentTime,.12)","this.vol*(x===2?.5:x?.6:1),ac.currentTime,.3)")
r("g.setTargetAtTime(.02,t,.05);setTimeout(()=>musique.sourdine($('pan').hidden?0:1),3900)","g.setTargetAtTime(NIV*2*musique.vol*.3,t,.15);setTimeout(()=>musique.sourdine($('pan').hidden?0:1),2600)")
r(" arrete(){clearInterval(this.on);this.on=0;"," arrete(){clearInterval(this.on);this.on=0;this.v?.gain.cancelScheduledValues(ac.currentTime);this.v?.gain.setTargetAtTime(0,ac.currentTime,.09);")
r("this.on=setInterval(()=>this.avance(),50);this.t=ac.currentTime+.08}catch{}}","this.on=setInterval(()=>this.avance(),50);this.t=Math.max(this.t||0,ac.currentTime+.08);this.sourdine($('pan').hidden?0:1)}catch{}}")
