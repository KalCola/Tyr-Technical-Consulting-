
import fs from 'node:fs';
import path from 'node:path';
const errors=[];
const banned=['Zero raw intake data stored','encrypted channel','lands in inboxes','across the United States across','541611'];
const roots=['.','components','android/app/src/main/assets','app/src/main/assets'];
const seen=new Set();
function walk(dir){
  if(!fs.existsSync(dir)) return;
  for(const e of fs.readdirSync(dir,{withFileTypes:true})){
    const p=path.join(dir,e.name);
    if(e.isDirectory()){ if(['.git','node_modules','docs'].includes(e.name)) continue; if(dir==='.'&&['android','app'].includes(e.name)) continue; walk(p); }
    else if(/\.(html|js|json|css)$/.test(e.name)) check(p);
  }
}
function check(p){
  const real=fs.realpathSync(p); if(seen.has(p)) return; seen.add(p);
  if(/CHANGELOG|_fix|_audit|storefront-integrity/.test(p)) return;
  const lines=fs.readFileSync(p,'utf8').split('\n');
  lines.forEach((line,i)=>{
    for(const b of banned) if(line.includes(b)) errors.push(p+':'+(i+1)+' banned phrase: '+b);
    if(/541512\s*[·•,\/|]\s*541512/.test(line)) errors.push(p+':'+(i+1)+' duplicate 541512');
    if(/return\s*$/.test(line)&&lines[i+1]&&/^\s*\(\{/.test(lines[i+1])) errors.push(p+':'+(i+1)+' esc ASI return-newline renders undefined');
  });
}
roots.forEach(walk);
const catalog=JSON.parse(fs.readFileSync('data/catalog.json','utf8'));
const services=(catalog.pages||[]).flatMap(p=>p.services||[]);
if(services.length!==37) errors.push('data/catalog.json:1 catalog count '+services.length+' !== 37');
const skus=new Set();
services.forEach((s,i)=>{
  for(const f of ['sku','title','price','turnaround']) if(!s[f]||String(s[f]).trim()==='') errors.push('data/catalog.json service '+(i+1)+' missing '+f);
  if(skus.has(s.sku)) errors.push('data/catalog.json duplicate SKU '+s.sku); skus.add(s.sku);
  if(s.title&&/undefined/.test(s.title)) errors.push('data/catalog.json undefined title '+s.sku);
  if(s.price&&!/\$|Inquire|Quote/i.test(s.price)) errors.push('data/catalog.json invalid price '+s.sku+' '+s.price);
});
const naics=(catalog.entity.naicsDescriptions||[]).map(x=>x.split(' ')[0]).join(',');
if(naics!=='541511,541512,541519,811210') errors.push('data/catalog.json:1 naicsDescriptions '+naics);
const index=fs.readFileSync('index.html','utf8');
if(!index.includes('37 services are the individual SKUs')) errors.push('index.html:1 missing 37 services vs 23 storefront views explanation');
for(const f of ['proof-of-work.html','examples.html','terms.html','privacy-policy.html']){
  if(!fs.existsSync(f)) continue; const h=fs.readFileSync(f,'utf8');
  if(!/rel="canonical"/.test(h)) errors.push(f+':1 missing canonical');
  if(!/name="description"/.test(h)) errors.push(f+':1 missing meta description');
}
if(errors.length){ console.error(errors.join('\n')); process.exit(1); }
console.log('storefront-integrity: OK ('+services.length+' services, '+seen.size+' customer files checked)');
