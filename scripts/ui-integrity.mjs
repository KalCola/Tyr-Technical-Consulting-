import fs from "node:fs";
const fail=[]; const rd=f=>fs.readFileSync(f,"utf8");
const sw=rd("sw.js"); const rel=(sw.match(/tyr-static-v([0-9a-z]+)/)||[])[1];
for(const f of fs.readdirSync(".").filter(x=>x.endsWith(".html"))){const s=rd(f);
 for(const m of s.matchAll(/\?v=([0-9a-z]+)/g)) if(m[1]!==rel) fail.push(f+" version "+m[1]);
 if(/(css|js)\/[^\"]+\.(css|js)"/.test(s)) fail.push(f+" unversioned asset");
 if(f!=="examples.html"&&f!=="proof-of-work.html"&&s.includes("proof-box")) fail.push(f+" proof-box");
 for(const m of s.matchAll(/<footer[\s\S]*?<\/footer>/g)){
  for(const a of m[0].matchAll(/<a [^>]*>/g)) if(!a[0].includes("footer-pill")) fail.push(f+" footer non-pill");}
}
const deck=rd("js/deck.js");
if((deck.match(/storefront-card/g)||[]).length!==1) fail.push("card templates");
if(!rd("examples.html").includes("proof-box")) fail.push("examples proof-box missing");
if(rd("index.html").includes("evidence-row")) fail.push("homepage evidence");
if(fail.length){console.error(fail.join("\n"));process.exit(1)}
console.log("ui-integrity ok",rel);
