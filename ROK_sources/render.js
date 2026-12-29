const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const mode=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file://'+__dirname+'/index.html');await p.waitForFunction('window.READY');
const times=mode==='preview'?process.argv.slice(3).map(Number):[...Array(420).keys()].map(i=>i/30);
fs.mkdirSync(__dirname+'/'+(mode==='preview'?'prev':'frames'),{recursive:true});
for(let i=0;i<times.length;i++){const d=await p.evaluate(t=>{render(t);return document.getElementById('c').toDataURL('image/jpeg',.93)},times[i]);
fs.writeFileSync(`${__dirname}/${mode==='preview'?'prev':'frames'}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
console.log('errors',errs);await b.close()})();
