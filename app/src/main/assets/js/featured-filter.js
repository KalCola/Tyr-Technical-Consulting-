/* Featured five + fragment hash filter. Separate file: deck.js size gate. */
(function () {
'use strict';
var FEATURED = ['SVC-DOM-02','SVC-WEB-01','SVC-SOP-11','SVC-BCK-14','SVC-TAX-13'];
var CATEGORIES = {
'websites': ['SVC-WEB-01','WEB-ST-02','WEB-LP-01','WEB-CARD-03','SVC-KIT-03','SVC-LOK-10'],
'email-security': ['SVC-DOM-02','MOD-DNS-03','MOD-EML-04','SVC-SEC-12','SVC-B2B-17'],
'privacy-backup': ['SVC-BCK-14','SVC-GRM-11','SVC-VLT-08','SVC-FEN-12','SVC-BUY-06'],
'documents-operations': ['SVC-SOP-11','SVC-CAR-04','SVC-OPS-05','SVC-DCK-15','SVC-B2B-16','MOD-FRM-05'],
'money-audits': ['SVC-TAX-13','SVC-AUD-09','SVC-CMD-07']};
var services = null, applying = false;
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]||c);});}
function card(s){
var rn=(String(s.realm||'1').match(/^\d+/)||['1'])[0].replace(/^0/,'');
return '<article class="storefront-card card" data-realm="'+rn+'" data-sku="'+esc(s.sku)+'">'
+'<p class="realm-pill">Realm '+esc(s.realm)+'</p><p class="card-sku">'+esc(s.sku)+'</p>'
+'<h3>'+esc(s.title)+'</h3><p class="card-price">'+esc(s.price)+'</p>'
+'<p class="card-outcome">'+esc(s.outcomeSummary)+'</p>'
+'<button type="button" class="card-cta" data-intake-sku="'+esc(s.sku)+'">Select &amp; Start Intake</button></article>';}
function load(){
if (services) return Promise.resolve(services);
return fetch('data/catalog.json',{cache:'no-cache'}).then(function(r){return r.json();})
.then(function(d){services=(d.pages||[]).reduce(function(a,p){return a.concat(p.services||[]);},[]);return services;});}
function bySku(list){var m={};(services||[]).forEach(function(s){m[s.sku]=s;});
return list.map(function(k){return m[k];}).filter(Boolean);}
function status(text){var st=document.getElementById('catalog-status');if(st)st.textContent=text;}
function applyFeatured(){
var grid=document.getElementById('deck-grid');
if(!grid||grid.getAttribute('data-catalog-mode')!=='featured')return;
if(grid.getAttribute('data-featured-five')==='1')return;
load().then(function(){
if(grid.getAttribute('data-catalog-mode')!=='featured')return;
grid.setAttribute('data-featured-five','1');
grid.innerHTML=bySku(FEATURED).map(card).join('');
status('Showing 5 featured services of '+(services||[]).length+' services');
var ex=document.getElementById('catalog-expand');
if(ex)ex.textContent='Browse service directory ('+(services||[]).length+')';
}).catch(function(){});}
function applyHash(){
var m=String(location.hash||'').match(/^#services-([a-z-]+)$/);
if(!m)return;
var cat=m[1], valid=Object.prototype.hasOwnProperty.call(CATEGORIES,cat);
var grid=document.getElementById('deck-grid');
if(!grid)return;
load().then(function(){
var ex=document.getElementById('catalog-expand');
if(grid.getAttribute('data-catalog-mode')!=='all'&&ex)ex.click();
setTimeout(function(){
var keep=valid?CATEGORIES[cat]:null, shown=0;
grid.querySelectorAll('.storefront-card').forEach(function(el){
var show=!keep||keep.indexOf(el.getAttribute('data-sku'))>=0;
el.style.display=show?'':'none'; if(show)shown++;});
grid.querySelectorAll('.directory-heading').forEach(function(h){h.style.display=keep?'none':'';});
status(valid?('Showing '+shown+' services in '+cat.replace(/-/g,' ')):('Showing all '+(services||[]).length+' services'));
var start=document.getElementById('catalog-start');
if(start)start.scrollIntoView({behavior:'smooth'});
},50);
}).catch(function(){});}
function init(){
var grid=document.getElementById('deck-grid');
if(!grid)return;
new MutationObserver(function(){if(!applying){applying=true;applyFeatured();applying=false;}})
.observe(grid,{childList:true,attributes:true,attributeFilter:['data-catalog-mode']});
applyFeatured(); applyHash();
window.addEventListener('hashchange',applyHash);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);
else init();
})();
