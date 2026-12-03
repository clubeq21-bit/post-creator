const { chromium } = require('playwright');
const path=require('path');
(async()=>{
  const [,,mode,out,...ts]=process.argv;
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file://'+path.resolve(process.env.PAGE||'index.html')); await p.evaluate(()=>document.fonts.ready);
  if(mode==='test'){ for(const t of ts){ await p.evaluate(t=>renderAt(t),+t); await p.screenshot({path:`${out}/t${t}.png`}); } }
  else { const fps=30, dur=+ts[0]; const n=Math.round(fps*dur);
    for(let i=0;i<n;i++){ await p.evaluate(t=>renderAt(t),i/fps); await p.screenshot({path:`${out}/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:95}); if(i%150===0) console.log(i,'/',n);} }
  await b.close();
})();
