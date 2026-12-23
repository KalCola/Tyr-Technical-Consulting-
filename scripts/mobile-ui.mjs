import puppeteer from "puppeteer-core"; import fs from "node:fs";
const base=process.env.BASE_URL||"http://127.0.0.1:4173";
fs.mkdirSync("artifacts/mobile",{recursive:true});
const browser=await puppeteer.launch({executablePath:process.env.CHROME_PATH,args:["--no-sandbox"]}); let bad=[];
for(const w of [360,390,412]){
 const p=await browser.newPage(); await p.setViewport({width:w,height:800});
 await p.goto(base+"/index.html",{waitUntil:"networkidle0"});
 const snap=()=>p.evaluate(()=>({o:document.documentElement.scrollWidth>document.documentElement.clientWidth+1,
c:[...document.querySelectorAll(".storefront-card")].map(e=>e.className+"|"+e.textContent.trim().slice(0,80))}));
 const a=await snap(); await p.screenshot({path:`artifacts/mobile/${w}-fresh.png`,fullPage:true});
 await p.reload({waitUntil:"networkidle0"}); const b=await snap();
 await p.screenshot({path:`artifacts/mobile/${w}-refresh.png`,fullPage:true});
 if(a.o||b.o) bad.push(w+" overflow"); if(!a.c.length) bad.push(w+" no cards");
 if(JSON.stringify(a.c)!==JSON.stringify(b.c)) bad.push(w+" fresh!=refresh");
 await p.goto(base+"/examples.html",{waitUntil:"networkidle0"});
 const e=await snap(); if(e.o) bad.push(w+" examples overflow");
 await p.screenshot({path:`artifacts/mobile/${w}-examples.png`,fullPage:true}); await p.close();}
await browser.close(); if(bad.length){console.error(bad.join("\n"));process.exit(1)}
console.log("mobile-ui ok 360/390/412 fresh=refresh");
