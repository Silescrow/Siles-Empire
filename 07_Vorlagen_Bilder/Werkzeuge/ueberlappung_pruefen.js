const {chromium}=require('playwright');
const SIZES=(process.argv[2]==='k')?[[667,375,'klein'],[844,390,'mittel']]:[[667,375,'klein'],[844,390,'mittel'],[932,430,'gross'],[1366,768,'pc']];
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const [W,H,nm] of SIZES){
 const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2,hasTouch:nm!=='pc'}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('http://localhost:8766/index.html?v=2.64'+nm);
 await p.waitForFunction(()=>window.EEGame,null,{timeout:60000});
 await p.evaluate(()=>{EE.S.fps=1; EEGame.start();});
 await p.waitForFunction(()=>EEGame.running() && EEGame.dbg().builds && EEGame.dbg().builds.length>0,null,{timeout:120000});
 await p.waitForTimeout(2500);
 await p.evaluate(()=>{const G=EEGame.dbg(); G.players[0].res.wood=99999; G.players[0].res.stone=99999; G.players[0].res.food=99999; const tc=G.builds.find(b=>b.owner===0&&b.kind==='tc');
  for(let i=0;i<60;i++) EEGame.spawnU(0,tc.x+5+i%8,tc.z+7+(i>>3),'worker'); for(let i=0;i<30;i++) EEGame.spawnU(0,tc.x-6-i%6,tc.z+6+(i/6|0),i%2?'spear':'bow');
  const ws=G.units.filter(u=>u.owner===0&&u.kind==='worker'); ws.slice(0,20).forEach((u,i)=>u.job=['holz','stein','gold','jagd'][i%4]);});
 await p.waitForFunction(()=>document.querySelectorAll('#kinds .kb').length>=2 && document.querySelector('#wx').innerText.length>3,null,{timeout:60000}); await p.waitForTimeout(1500);
 const res=await p.evaluate(()=>{
  const sel=['#wx','.age > div','#r-food','#r-wood','#r-stone','#r-gold','#r-pop','.age','#bSOS','#bTech','#bDip','#bPause','#kinds .kb','#tut','#mini','#bHome','#bNorth','#panel','.tipmini'];
  const els=[]; for(const s of sel) document.querySelectorAll(s).forEach((e,i)=>{ const r=e.getBoundingClientRect(), cs=getComputedStyle(e); if(r.width>2&&r.height>2&&cs.display!=='none'&&cs.visibility!=='hidden'&&!e.closest('.hidden')) els.push({n:s+(i?'#'+i:''),r,e}); });
  const out=[];
  for(let i=0;i<els.length;i++) for(let j=i+1;j<els.length;j++){ const a=els[i],b=els[j]; if(a.e.contains(b.e)||b.e.contains(a.e)) continue;
    const ox=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left), oy=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
    if(ox>1&&oy>1) out.push(a.n+' ⟷ '+b.n+' ('+Math.round(ox)+'×'+Math.round(oy)+')'); }
  return {n:els.length, out, wx:document.querySelector('#wx').innerText, kinds:[...document.querySelectorAll('#kinds .kb')].map(e=>e.innerText.trim()).join(' | ')};});
 await p.screenshot({path:`ov_${nm}.png`});
 // zweiter Durchgang: Hüttenfenster offen
 await p.evaluate(()=>{const G=EEGame.dbg(); G.tut=99; const tc=G.builds.find(b=>b.owner===0&&b.kind==='tc'); const h=EEGame.addB('lumber',0,tc.x+9,tc.z+2); window.__e=EEGame.addB('elder',0,tc.x-9,tc.z+2); G.sel=[]; G.selB=h; EEGame.panel(); const t=document.getElementById('tut'); if(t) t.remove();});
 await p.waitForTimeout(1500); await p.evaluate(()=>EE.toast('Ein Junge ist geboren!')); await p.waitForTimeout(200);
 const res2=await p.evaluate(()=>{
  const sel=['#wx','.age > div','#r-food','#r-wood','#r-stone','#r-gold','#r-pop','.age','#bTech','#bDip','#bPause','#kinds .kb','#mini','#bHome','#bNorth','#toast','#panel','#panel .pclose','#panel .trn','#panel .ab','#panel .info','#panel .store'];
  const els=[]; for(const s of sel) document.querySelectorAll(s).forEach((e,i)=>{ const r=e.getBoundingClientRect(), cs=getComputedStyle(e); if(r.width>2&&r.height>2&&cs.display!=='none'&&cs.visibility!=='hidden'&&!e.closest('.hidden')) els.push({n:s+(i?'#'+i:''),r,e}); });
  const out=[]; for(let i=0;i<els.length;i++) for(let j=i+1;j<els.length;j++){ const a=els[i],b=els[j]; if(a.e.contains(b.e)||b.e.contains(a.e)) continue;
    const ox=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left), oy=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top); if(ox>1&&oy>1) out.push(a.n+' ⟷ '+b.n+' ('+Math.round(ox)+'×'+Math.round(oy)+')'); }
  return out;});
 await p.screenshot({path:`ov_${nm}_fenster.png`});
 console.log('   mit Hüttenfenster:', res2.length?res2.join('; '):'keine Überlappung');
 await p.evaluate(()=>{const G=EEGame.dbg(); G.players[0].tech={axe:1,pick:1}; G.selB=window.__e; G.resTab='eco'; EEGame.panel();}); await p.waitForTimeout(1200);
 const res3=await p.evaluate(()=>{ const sel=['#wx','.age > div','#r-food','#r-wood','#r-stone','#r-gold','#r-pop','.age','#bTech','#bDip','#bPause','#kinds .kb','#mini','#bHome','#bNorth','#panel .pclose','#panel .rcard','#panel .rtab','#panel .relder','#panel .rsum','#panel > .ab','#panel .rcard b','#panel .rcard .rft','#panel .rcard .rimg','#panel .rcard .ac','#panel .rcard .rtime','#panel .rtab img','#panel .rtab i','#panel .rtab span'];
  const els=[]; for(const s of sel) document.querySelectorAll(s).forEach((e,i)=>{ const r=e.getBoundingClientRect(); if(r.width>2&&r.height>2&&getComputedStyle(e).display!=='none'&&!e.closest('.hidden')) els.push({n:s+(i?'#'+i:''),r,e}); });
  const pr=document.querySelector('#panel').getBoundingClientRect(); for(const s of ['#r-pop','#bPause','#mini','#bNorth']){ const e=document.querySelector(s); if(e){ const r=e.getBoundingClientRect(); const ox=Math.min(r.right,pr.right)-Math.max(r.left,pr.left), oy=Math.min(r.bottom,pr.bottom)-Math.max(r.top,pr.top); if(ox>1&&oy>1) els.push({n:'PANEL×'+s,r:pr,e:document.body}); } }
  const out=[]; for(let i=0;i<els.length;i++) for(let j=i+1;j<els.length;j++){ const a=els[i],b=els[j]; if(a.e.contains(b.e)||b.e.contains(a.e)) continue; const ox=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left), oy=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top); if(ox>1&&oy>1) out.push(a.n+' ⟷ '+b.n); }
  // ragt etwas aus seiner Karte/seinem Knopf heraus?
  for(const c of document.querySelectorAll('#panel .rcard,#panel .rtab,#panel .relder,#panel > .ab')){ const cr=c.getBoundingClientRect(); for(const k of c.querySelectorAll('*')){ const r=k.getBoundingClientRect(); if(r.width<1||getComputedStyle(k).display==='none') continue; if(r.left<cr.left-1||r.right>cr.right+1||r.top<cr.top-1||r.bottom>cr.bottom+1) out.push('RAUS: '+(k.className||k.tagName)+' in '+c.className); } }
  return out;});
 await p.screenshot({path:`ov_${nm}_forschung.png`});
 console.log('   mit Forschungsfenster:', res3.length?res3.join('; '):'keine Überlappung');
 // vierter Durchgang: Goldmine (langer Text) + Meldung
 await p.evaluate(()=>{const G=EEGame.dbg(); const tc=G.builds.find(b=>b.owner===0&&b.kind==='tc'); const m=EEGame.addB('goldmine',0,tc.x+2,tc.z-12); EEGame.dev.fin(m); G.selB=m; EEGame.panel(); EE.toast('Ein Junge ist geboren!');}); await p.waitForTimeout(400);
 const res4=await p.evaluate(()=>{ const sel=['#wx','#r-pop','#bTech','#bDip','#bPause','#kinds .kb','#mini','#bHome','#bNorth','#toast','#panel'];
  const els=[]; for(const s of sel) document.querySelectorAll(s).forEach((e,i)=>{ const r=e.getBoundingClientRect(), cs=getComputedStyle(e); if(r.width>2&&r.height>2&&cs.display!=='none'&&cs.visibility!=='hidden'&&!e.closest('.hidden')) els.push({n:s+(i?'#'+i:''),r,e}); });
  const out=[]; for(let i=0;i<els.length;i++) for(let j=i+1;j<els.length;j++){ const a=els[i],b=els[j]; if(a.e.contains(b.e)||b.e.contains(a.e)) continue;
    const ox=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left), oy=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top); if(ox>1&&oy>1) out.push(a.n+' ⟷ '+b.n+' ('+Math.round(ox)+'×'+Math.round(oy)+')'); }
  return out;});
 await p.screenshot({path:`ov_${nm}_mine.png`});
 console.log('   mit Goldmine + Meldung:', res4.length?res4.join('; '):'keine Überlappung');
 console.log(nm, W+'x'+H, 'Elemente:',res.n, '| Überlappungen:', res.out.length?res.out.join('; '):'keine', '| Wetter:',res.wx.replace(/\s+/g,' '), '| Leiste:',res.kinds, errs.length?'| FEHLER '+errs[0]:'');
 await p.close(); }
await b.close();})();
