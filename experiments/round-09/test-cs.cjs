/* Ověření rovnic, textů a ovládání přes jednoduchou náhradu DOM. */
const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('Pamet-cyklu-09.html','utf8');
const ids=Array.from(src.matchAll(/id="(\w+)"/g),m=>m[1]);
assert.equal(new Set(ids).size,ids.length);
const elems=Object.fromEntries(ids.map(k=>[k,{style:{},setAttribute(n,v){this[n]=v}}]));
elems.p.value='10';elems.e.value='5';
const doc={getElementById(id){assert(id in elems);return elems[id]}};
const code=src.split('<script>')[1].split('</script>')[0];
const {laws,D,fmt}=new Function('document',code+'\nreturn {laws,D,fmt};')(doc);
const close=(a,b)=>assert(Math.abs(a-b)<1e-13,[a,b]);
for(let i=0;i<=50;i++)for(let j=0;j<=50;j++){
 const p=i/100,e=j/100,rows=laws(p,e);
 close(rows.reduce((s,r)=>s+r[1],0),1);
 for(const [t,u,v] of rows){
   close(u,v);
   assert(u>=-1e-14&&u<.501);
 }
 elems.p.value=i;elems.e.value=j;elems.p.oninput();
 assert(!elems.rows.innerHTML.includes('NaN'));
 const ui=Array.from(elems.rows.innerHTML.matchAll(/<span class="[ab]">([^<]+)<\/span>/g),r=>r[1]).slice(2);
 assert.equal(ui.length,16);
 for(let t=0;t<16;t+=2)assert.equal(ui[t],ui[t+1]);
}
elems.reset.onclick();
const r=laws(.1,.05).map(r=>r[1]);
const exact=fs.readFileSync('vystupy/osm-vysledku.csv','utf8').trim().split('\n').slice(1);
exact.forEach((s,i)=>{const [a,b]=s.split(',')[1].split('/');close(r[i],+a/+b)});
elems.tab4.onclick();assert(!elems.four.hidden);assert(elems.three.hidden);
assert.equal(elems.pa.textContent,'0,15117');
assert(elems.ratio.textContent.includes('0,6400'));
elems.tabI.onclick();assert.equal(elems.ip.textContent,elems.ih.textContent);
assert.equal(elems.ip.textContent,'21,20 %');
elems.flip.onclick();assert.equal(elems.ip.textContent,'78,80 %');assert.equal(elems.ih.textContent,'21,20 %');
elems.e.value=50;elems.e.oninput();assert.equal(elems.ip.textContent,elems.ih.textContent);
elems.tab4.onclick();assert(elems.ratio.textContent.includes('nulový'));
elems.reset.onclick();elems.tab3.onclick();assert(!elems.three.hidden);
for(const line of fs.readFileSync('vystupy/most.csv','utf8').trim().split('\n').slice(1,5)){
 const [k,d,v,x,y,n,h,z]=line.split(',').map(Number);
 close(D(d),v);elems['k'+k].onclick();
 assert.equal(elems.pred.textContent,fmt(v*100,3)+' %');
 assert.equal(elems.obs.textContent,fmt(z*100,3)+' %');
 assert(elems.sample.textContent.includes(n.toLocaleString('cs-CZ')));
 assert(elems.sample.textContent.includes(h.toLocaleString('cs-CZ')));
}
console.log('Kontrola 2 601 nastavení, přepínačů, zásahu a všech čtyř výběrů z her proběhla úspěšně.');
