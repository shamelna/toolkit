// Renders VSM fixtures to PNG via the app's own serialize path.
const path=require('path');
const {chromium}=require(path.join(process.env.APPDATA,'npm','node_modules','playwright'));
const URL='http://127.0.0.1:8903/VSM%20Studio/index.html';
(async()=>{
  const browser=await chromium.launch();
  const pg=await browser.newPage({viewport:{width:1900,height:1200}});
  const errs=[]; pg.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));
  await pg.goto(URL,{waitUntil:'networkidle'});
  for(const [fn,out] of [['loadCurrentState','vsm-map-cs.png'],['loadFutureState','vsm-map-fs.png'],['loadSymbolSheet','vsm-symbols.png']]){
    await pg.evaluate(f=>{window.selNode=null;window[f]();document.querySelectorAll('.sel').forEach(e=>e.classList.remove('sel'));},fn);
    await pg.waitForTimeout(700);
    const dataUrl=await pg.evaluate(async()=>{
      const clone=window.mapClone?window.mapClone():null;
      if(!clone) return 'NO-CLONE';
      const ser=new XMLSerializer().serializeToString(clone);
      const img=new Image();
      const svgUrl='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(ser);
      await new Promise((res,rej)=>{img.onload=res;img.onerror=rej;img.src=svgUrl;});
      const cv=document.createElement('canvas');
      const bb=clone.getAttribute('width'),bh=clone.getAttribute('height');
      cv.width=(parseInt(bb)||1800)*2; cv.height=(parseInt(bh)||900)*2;
      const ctx=cv.getContext('2d');
      ctx.fillStyle='#fff'; ctx.fillRect(0,0,cv.width,cv.height);
      ctx.drawImage(img,0,0,cv.width,cv.height);
      return cv.toDataURL('image/png');
    });
    if(dataUrl==='NO-CLONE'){console.log(out,'NO-CLONE');continue;}
    require('fs').writeFileSync(out,Buffer.from(dataUrl.split(',')[1],'base64'));
    console.log(out,'saved',Math.round(dataUrl.length/1024),'kB');
  }
  console.log('console errors:',errs.length?errs.slice(0,6):'none');
  await browser.close();
})();
