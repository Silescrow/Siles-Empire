// Prüft JEDES Gebäudefenster einzeln: Überlappung mit der Oberfläche, Überlappung im Fenster,
// Teile außerhalb, abgeschnittener Text, Scrollbalken. Aufruf: node bauten.js [k]
const {chromium}=require('playwright');
const SIZES=(process.argv[2]==='k')?[[667,375,'klein'],[844,390,'mittel']]:[[667,375,'klein'],[844,390,'mittel'],[932,430,'gross'],[1366,768,'pc']];
const KINDS=['tc','house','store','barracks','tower','market','elder','forester','mason','quarry','goldmine','lumber','goldhut','hunter','fisher','pen','shrine','torch','wall','gate','road'];
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let fehler=0;
for(const [W,H,nm] of SIZES){
 const p=await br.newPage({viewport:{width:W,height:H},deviceScaleFactor:1,hasTouch:nm!=='pc'}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(L=>{ try{ const s=JSON.parse(localStorage.getItem('ee_settings')||'{}'); s.lang=L; s.langSet=1; localStorage.setItem('ee_settings',JSON.stringify(s)); }catch(e){} }, +(process.env.L||0));
 await p.goto('http://localhost:8766/index.html?b='+nm+Date.now());
 await p.waitForFunction(()=>window.EEGame,null,{timeout:60000});
 await p.evaluate(()=>{EE.S.fps=1; EEGame.start();});
 await p.waitForFunction(()=>EEGame.running() && EEGame.dbg().builds && EEGame.dbg().builds.length>0,null,{timeout:120000});
 await p.waitForTimeout(2000);
 await p.evaluate(()=>{const G=EEGame.dbg(); G.tut=99; const R=G.players[0].res; R.wood=R.stone=R.food=99999; R.gold=50; G.players[0].tech={axe:1,trap:1,pick:1,fire:1,cave:1,council:1,tame:1}; const t=document.getElementById('tut'); if(t) t.remove();
  const tc=G.builds.find(b=>b.owner===0&&b.kind==='tc'); for(let i=0;i<40;i++) EEGame.spawnU(0,tc.x+5+i%8,tc.z+7+(i>>3),'worker');
  for(let i=0;i<12;i++) EEGame.spawnU(0,tc.x-6-i%6,tc.z+6+(i/6|0),i%2?'spear':'bow');});
 await p.waitForTimeout(800);
 const fall=[...KINDS.map(k=>({k})), {k:'lumber',bau:1}, {k:'einheiten'}, {k:'krieger'}, {k:'volk'}, {k:'baumenue'}];
 for(const f of fall){
  const ok=await p.evaluate((f)=>{const G=EEGame.dbg(); const tc=G.builds.find(b=>b.owner===0&&b.kind==='tc'); G.selB=null; G.sel=[];
   if(f.k==='einheiten'){ G.sel=G.units.filter(u=>u.owner===0&&u.kind==='worker'&&!u.dead).slice(0,8); }
   else if(f.k==='krieger'){ G.sel=G.units.filter(u=>u.owner===0&&u.kind!=='worker'&&u.kind!=='kid'&&!u.dead).slice(0,6); }
   else if(f.k==='tc'){ G.selB=tc; }
   else if(f.k==='volk'){ G.selB=tc; G.volk=true; }
   else if(f.k==='baumenue'){ G.sel=G.units.filter(u=>u.owner===0&&u.kind==='worker'&&!u.dead&&!u.job).slice(0,1); G.buildMenu=true; }
   else { let b; try{ b=EEGame.addB(f.k,0,tc.x+14,tc.z-14); }catch(e){ return 'addB:'+e.message; } if(!b) return 'kein Gebäude';
     if(f.bau){ b.done=false; b.built=false; b.prog=.4; b.progress=.4; } G.selB=b; window.__b=b; }
   EEGame.panel(); EE.toast('Ein Junge ist geboren!'); return 'ok'; }, f);
  await p.waitForTimeout(350);
  const r=await p.evaluate(()=>{
   const vis=e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e); return r.width>1&&r.height>1&&cs.display!=='none'&&cs.visibility!=='hidden'&&!e.closest('.hidden');};
   const ov=(a,b)=>{const ox=Math.min(a.right,b.right)-Math.max(a.left,b.left), oy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top); return ox>1&&oy>1?Math.round(ox)+'×'+Math.round(oy):null;};
   const out=[]; const P=document.getElementById('panel'); if(!P||!vis(P)) return {out:['(kein Fenster)'],titel:''};
   const pr=P.getBoundingClientRect();
   if(pr.left<-1||pr.top<-1||pr.right>innerWidth+1||pr.bottom>innerHeight+1) out.push('Fenster ragt aus dem Bild');
   for(const s of ['#wx','.age','#r-food','#r-wood','#r-stone','#r-gold','#r-pop','#bTech','#bDip','#bPause','#bSOS','#kinds','#mini','#bHome','#bNorth','#toast']) document.querySelectorAll(s).forEach(e=>{ if(vis(e)&&!P.contains(e)){ const o=ov(pr,e.getBoundingClientRect()); if(o) out.push('Fenster⟷'+s+' '+o);} });
   const t=document.getElementById('toast'); if(t&&vis(t)) for(const s of ['#mini','#bHome','#bNorth']){const e=document.querySelector(s); if(e&&vis(e)){const o=ov(t.getBoundingClientRect(),e.getBoundingClientRect()); if(o) out.push('Meldung⟷'+s);}}
   // Scrollbalken / abgeschnitten
   for(const e of [P,...P.querySelectorAll('*')]){ if(!vis(e)) continue; const cs=getComputedStyle(e);
     if((cs.overflowY==='auto'||cs.overflowY==='scroll')&&e.scrollHeight>e.clientHeight+2) out.push('SCROLL: '+(e.id||e.className));
     if((cs.overflowX==='auto'||cs.overflowX==='scroll')&&e.scrollWidth>e.clientWidth+2) out.push('SCROLL-X: '+(e.id||e.className));
     if(cs.overflow==='hidden'&&e.children.length&&e.scrollHeight>e.clientHeight+3&&e!==P) out.push('ABGESCHNITTEN (Höhe): '+e.className); }
   // Blätter: Texte und Bilder
   const leaves=[...P.querySelectorAll('*')].filter(e=>vis(e)&&(e.tagName==='IMG'||e.tagName==='svg'||(e.children.length===0&&e.textContent.trim())||[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())));
   for(const e of leaves){ const r=e.getBoundingClientRect(); const nm=(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)||e.tagName;
     if(r.left<pr.left-1||r.right>pr.right+1||r.top<pr.top-1||r.bottom>pr.bottom+1) out.push('RAUS: '+nm+' „'+e.textContent.trim().slice(0,20)+'“');
     const card=e.parentElement&&e.parentElement.closest('.ab,.trn,.info,.store,.rcard,.rtab'); if(card&&card!==e){const c=card.getBoundingClientRect(); if(r.left<c.left-1||r.right>c.right+1||r.top<c.top-1||r.bottom>c.bottom+1) out.push('RAUS aus Karte: '+nm+' „'+e.textContent.trim().slice(0,20)+'“');}
     if(e.tagName!=='IMG'&&e.tagName!=='svg'&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!=='visible') out.push('TEXT ABGESCHNITTEN: „'+e.textContent.trim().slice(0,24)+'“'); }
   // Text-Blöcke: direkte Text-Rects
   const tr=[]; for(const e of leaves){ for(const n of e.childNodes){ if(n.nodeType===3&&n.textContent.trim()){ const rg=document.createRange(); rg.selectNodeContents(n); for(const q of rg.getClientRects()) if(q.width>1) tr.push({r:q,e,s:n.textContent.trim().slice(0,18)}); } } if(e.tagName==='IMG'||e.tagName==='svg') tr.push({r:e.getBoundingClientRect(),e,s:'['+e.tagName+']'}); }
   for(let i=0;i<tr.length;i++) for(let j=i+1;j<tr.length;j++){ if(tr[i].e===tr[j].e) continue; if(tr[i].e.contains(tr[j].e)||tr[j].e.contains(tr[i].e)) continue; const o=ov(tr[i].r,tr[j].r); if(o) out.push('ÜBER: „'+tr[i].s+'“⟷„'+tr[j].s+'“ '+o); }
   const ti=P.querySelector('b,h3,.ttl'); return {out:[...new Set(out)], titel:ti?ti.textContent.trim().slice(0,30):''};});
  const nmF=f.k+(f.bau?'_imBau':'');
  if(r.out.length){ fehler+=r.out.length; await p.screenshot({path:`/home/claude/test/bau/${process.env.L||0}_${nm}_${nmF}.png`}); }
  console.log(nm.padEnd(6), nmF.padEnd(14), ok!=='ok'?ok:'', r.out.length?'✗ '+r.out.join(' | '):'✓');
 }
 if(errs.length) console.log('FEHLER', errs.slice(0,3));
 await p.close(); }
console.log('Summe Probleme:', fehler);
await br.close();})();
