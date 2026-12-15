// Check the in-file calculator and its controls against the Python program.
const assert=require('node:assert/strict'),fs=require('node:fs');
const raw=fs.readFileSync(__dirname+'/branches.html','utf-8'),code=raw.split('<script>')[1].split('</script>')[0];
function element(){return {attributes:{},dataset:{},children:[],textContent:'',append(x){this.children.push(x)},get lastElementChild(){return this.children.at(-1)},setAttribute(k,x){this.attributes[k]=x}}}
const nodes=Object.fromEntries([...raw.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],element()]));
const picks=[...raw.matchAll(/ data-pick="(\d+)"/g)].map(m=>({...element(),dataset:{pick:m[1]}}));
const lang={...element(),dataset:{en:'English'}};
const document={getElementById:k=>nodes[k],querySelectorAll:s=>s==='[data-en]'?[lang]:picks,createElement:()=>element(),documentElement:{}};
const api=new Function('document',code+'\nreturn {stats, letters, size, read:()=>mask};')(document);
const rows=fs.readFileSync(__dirname+'/panels.csv','utf-8').trim().split('\n').slice(1).map(l=>l.split(','));
for(const [k,n,lo,hi,dyn] of rows){
 const set=api.stats.score.filter((_,i)=>api.size(i)===+k);
 assert.equal(set.length,+n);assert.equal(Math.max(...set),+hi);
 assert.equal(Math.min(...set),+lo);assert.equal(api.stats.adaptive[k],+dyn);
}
assert.equal(api.stats.score[11],256);assert.equal(api.stats.score[73],288);
assert.equal(api.stats.score[79],400);assert.equal(api.stats.score[7],384);
for(const btn of picks){btn.onclick();assert.equal(api.read(),+btn.dataset.pick);}
assert.equal(document.documentElement.lang,'en');assert.equal(lang.textContent,'English');
api.letters[8].onclick();assert.equal(api.read(),256);nodes.best.onclick();
assert.equal(api.stats.score[api.read()],256);nodes.lang.onclick();assert.equal(document.documentElement.lang,'cs');nodes.lang.onclick();assert.equal(document.documentElement.lang,'en');
console.log('Nine places: both languages, controls, 512 panels grouped by size, ten adaptive optima OK.')
