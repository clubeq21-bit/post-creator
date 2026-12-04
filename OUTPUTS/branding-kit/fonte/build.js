const { chromium } = require('playwright'); const path=require('path');
(async()=>{
  const dir=path.resolve(__dirname,'..');
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:1});
  await p.goto('file://'+path.join(__dirname,'kit.html')); await p.evaluate(()=>document.fonts.ready);
  await p.addStyleTag({content:'body{background:transparent!important} #guide{display:none}'});
  const L={'mark-dark':'logo/pi-simbolo-escuro.png','mark-light':'logo/pi-simbolo-branco.png','avatar':'logo/pi-avatar-perfil.png',
   'logo-h-dark':'logo/pi-logo-horizontal-escuro.png','logo-h-light':'logo/pi-logo-horizontal-branco.png',
   'logo-v-dark':'logo/pi-logo-vertical-escuro.png','logo-v-light':'logo/pi-logo-vertical-branco.png',
   'wordmark-dark':'logo/pi-nome-escuro.png','wordmark-light':'logo/pi-nome-branco.png','paleta':'cores/paleta-1080x1350.png'};
  for(const [id,f] of Object.entries(L)){ await p.locator('#'+id).screenshot({path:path.join(dir,f),omitBackground:id!=='paleta'&&id!=='avatar'}); }
  await p.addStyleTag({content:'#assets{display:none} #guide{display:block} body{background:#fff!important}'});
  await p.emulateMedia({media:'print'});
  await p.pdf({path:path.join(dir,'guia-de-marca-performance-impact.pdf'),width:'1600px',height:'1000px',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
  await b.close();
})();
