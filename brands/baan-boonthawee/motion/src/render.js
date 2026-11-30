const {chromium}=require('playwright');const {spawn}=require('child_process');
const [,,html,query,out,alpha,W,Hh,NF]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+Hh}});
await p.goto('file://'+html+'?capture=1'+query);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const args=alpha==='1'?['-y','-loglevel','error','-f','image2pipe','-framerate','60','-i','-','-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le',out]
:['-y','-loglevel','error','-f','image2pipe','-framerate','60','-i','-','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-movflags','+faststart',out];
const ff=spawn('ffmpeg',args,{stdio:['pipe','inherit','inherit']});ff.on("close",c=>{if(c){console.error("ffmpeg failed",c);process.exit(1)}});
const N=+NF;for(let i=0;i<N;i++){await p.evaluate(t=>seek(t),i/60);const buf=await p.locator('#stage').screenshot({omitBackground:alpha==='1'});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out)})()
