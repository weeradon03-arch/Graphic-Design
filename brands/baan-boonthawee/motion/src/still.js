const {chromium}=require('playwright');
(async()=>{const [,,html,q,w,h,out,t]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+html+'?capture=1'+q);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.evaluate(t=>seek(t),+t);await p.locator('#stage').screenshot({path:out});await b.close()})()
