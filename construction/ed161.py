# demande 67 : la mer se referme plus vite (sauf en facile), et un chrono compte la traversée
r("<div id=\"pan\" class=\"voile\" hidden>","<div id=\"chrono\" hidden></div><div id=\"pan\" class=\"voile\" hidden>")
r("</style>","""#chrono{position:fixed;left:50%;top:calc(max(8px,env(safe-area-inset-top)) + 62px);transform:translateX(-50%);z-index:3;color:#fff4dc;font:700 26px Rubik,Arial,sans-serif;font-variant-numeric:tabular-nums;white-space:nowrap;text-shadow:0 2px 0 #123a4a,0 0 8px #123a4a,0 0 2px #123a4a;pointer-events:none}#chrono.fini{font-size:20px;color:#ffe2a6}#chrono[hidden],body:has(.voile:not([hidden])) #chrono{display:none}
</style>""")
r(" alarme_(){"," chrono_(dt){const c=$('chrono'),x=this.h.x,f=s=>(s>=60?Math.floor(s/60)+' min ':'')+(s%60).toFixed(1).replace('.',',')+' s';if(this.chr<0)return;if(!this.chr&&this.ouvert&&this.mur3>.5&&x>MX[0]&&x<MX[1]){this.chr=1;c.className='';c.hidden=false}if(!this.chr)return;this.chr+=dt;if(x<MX[0]-60){this.chr=0;c.hidden=true;return}if(x>=MX[1]){c.className='fini';c.textContent='Passage traversé en '+f(this.chr/1000);this.chr=-1;this.time.delayedCall(6000,()=>{c.hidden=true})}else c.textContent=f(this.chr/1000)}\n alarme_(){")
r("const sec=this.ouvert&&this.mur3>.5&&h.x>MX[0]-10&&h.x<MX[1];","this.chrono_(dt);const sec=this.ouvert&&this.mur3>.5&&h.x>MX[0]-10&&h.x<MX[1];")
r("(d>430?250:135)","(difficulte.k==='facile'?d>430?250:135:d>430?310:175)")
r("create(){this.n=2;this.al_=null;","create(){this.n=2;this.al_=null;this.chr=0;$('chrono').hidden=true;this.events.once('shutdown',()=>{$('chrono').hidden=true});")
