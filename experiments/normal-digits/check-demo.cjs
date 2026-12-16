// Exercise the embedded program offline against independently computed Python fixtures.
const assert=require('node:assert/strict'),fs=require('node:fs'),crypto=require('node:crypto');
const html=fs.readFileSync(__dirname+'/observer.html','utf8');
const {sweep,frozen}=require('./reference.json');
function element(){
 return {children:[],dataset:{},append(e){this.children.push(e)},setAttribute(k,v){this[k]=v}};
}
const ids=Array.from(html.matchAll(/ id="(\w+)"/g),m=>m[1]);
assert.equal(new Set(ids).size,ids.length);
const elems=Object.fromEntries(ids.map(k=>[k,element()]));
elems.width.value=html.match(/id="width"[^>]+value="(\d+)"/)[1];
const labels=Array.from(html.matchAll(/data-cs="([^"]+)">([^<]+)</g),m=>({dataset:{cs:m[1]},textContent:m[2]}));
assert.equal(labels.length,html.split('data-cs="').length-1);
const english=labels.map(e=>e.textContent);
const document={getElementById(k){assert(k in elems);return elems[k]},documentElement:{lang:'en'},
 createElement:element,querySelectorAll(s){assert.equal(s,'[data-cs]');return labels}};
const script=html.split('<script>')[1].split('</script>')[0];
const rows=new Function('document',script+'\nreturn rows;')(document);
assert.equal(rows.length,3);
assert.equal(elems.seed.textContent,frozen.seed);
assert.equal(elems.ratio.textContent.replaceAll(' ',''),frozen.fraction);
assert.equal(elems.actual.textContent,elems.guess.textContent);
for(const row of rows){
 assert.equal(crypto.createHash('sha256').update(row.word).digest('hex'),sweep[row.pos].sample_sha256);
}
for(const lang of ['en','cs']){
 assert.equal(document.documentElement.lang,lang);
 for(let k=2;k<=52;k+=2){
  elems.width.value=String(k);elems.width.oninput();
  assert.equal(elems.seed.textContent.length,k);
  for(const row of rows){
   const hits=sweep[row.pos].scores[k/2-1];
   const fmt=n=>n.toLocaleString(lang==='cs'?'cs-CZ':'en-US');
   assert.equal(row.cells.filter(c=>c.className==='hit').length,hits);
   assert.equal(row.score.textContent,fmt(hits)+' / '+fmt(1000));
   assert(row.name.textContent.startsWith(lang==='cs'?'Od pozice':'From position'));
  }
 }
 for(const k of [16,28,44]){
  elems['pick'+k].onclick();
  assert.equal(elems['pick'+k]['aria-pressed'],'true');
  assert.equal(elems.seed.textContent.length,k);
 }
 elems.lang.onclick();
 assert.deepEqual(labels.map(e=>e.textContent),lang==='en'?labels.map(e=>e.dataset.cs):english);
}
assert(!/fetch\(|<script src=/.test(html));
console.log('All 78 forecasts match in both languages.');
