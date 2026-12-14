const {chromium}=require('playwright');
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const [name,only] of [['Türkei',0],['Deutschland',0],['Japan',1]]){
const p=await br.newPage({viewport:{width:844,height:390},deviceScaleFactor:2}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8766/index.html?c'+Date.now()); await p.waitForFunction(()=>window.EEGame,null,{timeout:60000});
await p.evaluate(([n,only])=>{ const c=EE.CIVS.findIndex(x=>x[0]===n); EE.S.civ=c; EE.S.tut=false; EE.S.picks= only?{[ (c+1)%EE.CIVS.length ]:1, [(c+2)%EE.CIVS.length]:'a'}:{}; EE.S.only=only; EE.S.ai= only?10:4; EEGame.start(); },[name,only]);
await p.waitForFunction(()=>EEGame.running()&&EEGame.dbg().builds.length>0,null,{timeout:120000}); await p.waitForTimeout(2500);
const r=await p.evaluate(()=>{ const G=EEGame.dbg(); return G.players.map(pl=>{ const b=pl.tc, P=EEGame.dev.poly(b.region); let cx=0,cz=0,n=0; { let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9; for(const q of P){ x0=Math.min(x0,q[0]); x1=Math.max(x1,q[0]); z0=Math.min(z0,q[1]); z1=Math.max(z1,q[1]); } for(let z=z0;z<=z1;z+=3) for(let x=x0;x<=x1;x+=3){ if(EEGame.dev.regAt(x,z)!==b.region || EEGame.dev.landAt(x,z)<.62) continue; n++; cx+=x; cz+=z; } cx/=n; cz/=n; }
  let mn=1e9; for(let k=0;k<P.length;k++){ const a=P[k], c=P[(k+1)%P.length], dx=c[0]-a[0], dz=c[1]-a[1], t=Math.max(0,Math.min(1,((b.x-a[0])*dx+(b.z-a[1])*dz)/(dx*dx+dz*dz))); mn=Math.min(mn,Math.hypot(a[0]+dx*t-b.x,a[1]+dz*t-b.z)); }
  return pl.civ[0]+': '+Math.round(Math.hypot(b.x-cx,b.z-cz))+' m von der Mitte, Rand ≥ '+Math.round(mn)+' m'; }); });
await p.evaluate(()=>{ const G=EEGame.dbg(); G.camS.dist=120; G.camS.pitch=1.25; G.camS.x=G.players[0].tc.x; G.camS.z=G.players[0].tc.z; });
await p.waitForTimeout(3000); await p.screenshot({path:`/home/claude/test/mitte_${name}.png`});
console.log(name, only?'(nur Auswahl)':'', 'Spieler:', r.length, '\n  '+r.join('\n  '), errs.slice(0,2)); await p.close(); }
await br.close();})();
