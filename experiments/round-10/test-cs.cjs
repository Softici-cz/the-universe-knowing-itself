/* Logika HTML s náhradou rozhraní dokumentu. Spusťte z kolo-10 po výpočtech. */
const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('Ctyri-konstanty-10.html','utf8');
const read=f=>fs.readFileSync('vystupy/'+f+'.csv','utf8').trim().split('\n').slice(1).map(l=>l.split(','));
const ids=[...src.matchAll(/id="(\w+)"/g)].map(t=>t[1]);
assert.equal(ids.length,new Set(ids).size);
const elems=Object.fromEntries(ids.map(k=>[k,{style:{},setAttribute(key,v){this[key]=v;assert(!/NaN|Infinity/.test(v))}}]));
for(const z of src.matchAll(/<input id="(\w+)"[^>]+value="([^"]+)"/g))elems[z[1]].value=z[2];
const document={getElementById(id){assert(id in elems);return elems[id]}};
const code=src.split('<script>')[1].split('</script>')[0];
const {values,evolution,special}=new Function('document',code+'\nreturn {values,evolution,special};')(document);
const close=(a,b,tol=1e-10)=>assert(Math.abs(a-b)<tol,[a,b,tol]);
for(const [m,,c,p] of read('rady').slice(0,19)){
 const r=values(+m,1);
 close(r[0],.4564526747370678);close(r[1],+c);close(r[2],+p);
 elems.terms.value=m;elems.terms.oninput();
}
for(const [n,p,e] of read('limity')){
 const r=values(19,+n);
 close(r[4],+p,2e-8);close(r[3],+e,2e-8);
}
elems.far.onclick();assert.equal(elems.C.textContent,'1,1655712');
elems.go1.onclick();assert(elems.pane0.hidden&&!elems.pane1.hidden);
for(const [r,n,,,,q] of read('selekce')){
 if(+n<=512)close(evolution(+r,+n).q,+q,1e-7);
}
for(let i=0;i<=100;i+=5){
 elems.keep.value=i;elems.keep.oninput();
 for(let j=0;j<=10;j++){elems.steps.value=j;elems.steps.oninput()}
}
elems.exact.onclick();assert.equal(elems.two.textContent,'2,018 %');
const eq=evolution(special,16);assert(Math.max(...eq.y.map((y,i)=>Math.abs(y-eq.time[i])))<1e-7);
elems.reset.onclick();assert.equal(elems.ch.textContent,'13,333 %');
elems.copy.onclick();assert.equal(elems.keep.value,100);
elems.go2.onclick();assert(!elems.pane2.hidden);
for(let f=100;f<=5000;f+=100)for(let i=0;i<=60;i++){
 elems.freq.value=f;elems.th.value=i/20;elems.freq.oninput();
 close(parseFloat(elems.cut.textContent.replace(',','.')),f*.54532630*Math.exp(-.5*(i/20)**2),.0051);
}
elems.defaults.onclick();assert.equal(elems.cut.textContent,'330,76 / s');
elems.go3.onclick();assert(!elems.pane3.hidden&&elems.pane2.hidden);
const theory=Object.fromEntries(read('hra').slice(1).map(r=>[r[0],Number(r[1])]));
function readpct(k){return Number(elems[k].textContent.replace(' %','').replace(',','.'))/100}
for(let i=0;i<=100;i++){
 elems.memory.value=i;elems.memory.oninput();
 elems.old.onclick();close(readpct('origPct'),theory.D,5.1e-7);close(readpct('altPct'),theory.D,5.1e-7);
 elems.extra.onclick();close(readpct('origPct'),theory.prvni_treti,5.1e-7);
 close(readpct('altPct'),theory.prvni_treti*(1-i/100),5.1e-7);
}
elems.half.onclick();close(readpct('altPct'),theory.pamet,5.1e-7);assert(elems.difference.textContent.includes('50 629'));
elems.go0.onclick();assert(!elems.pane0.hidden);
assert(!src.includes('fetch('));
console.log('HTML ověřeno. Obě řady, obě limity, výběr přeživších, zvláštní přenos, 101 nastavení paměti a 3 050 nastavení filtru.');
