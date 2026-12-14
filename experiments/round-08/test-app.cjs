/* Logic and controls with a minimal DOM and Web Audio mock. Run after clocks.py. */
const assert=require('node:assert/strict'),fs=require('node:fs');
const src=fs.readFileSync('../two-universes.html','utf8');
const item=()=>({style:{},children:[],appendChild(v){this.children.push(v)},setAttribute(k,v){this[k]=v}});
const ids=Array.from(src.matchAll(/id="(\w+)"/g),m=>m[1]);
assert.equal(new Set(ids).size,ids.length);
const elems=Object.fromEntries(ids.map(k=>[k,item()]));
const document={documentElement:{},getElementById:id=>elems[id],createElement:item};
const code=src.split('<script>')[1].split('</script>')[0];
const ui=new Function('document',code+'\nreturn {reset, plan, bit, states, keys, measure, step:()=>log.slice()};')(document);
const {reset,plan,bit,states,keys,measure,step}=ui;
const run=JSON.parse(fs.readFileSync('vystupy/cykly.json','utf8'));
assert.equal(plan(states)[0],5);
assert.equal(keys.length,12);
for(const locale of ['en','cs']){
if(locale==='cs')elems.language.onclick();
let worst=0;
for(let h=0;h<24;h++){
 reset(h);
 const world=h<12?'A':'B';
 while(!elems.smart.disabled){
  const before=step().length;
  elems.smart.onclick();
  assert.equal(step().length,before+1);
  assert(step().length<=5);
  const oldLog=step(), oldCaption=elems.caption.textContent;
  elems.language.onclick();
  assert.notEqual(elems.caption.textContent,oldCaption);
  assert.deepEqual(step(),oldLog);
  elems.language.onclick();
  assert.equal(elems.caption.textContent,oldCaption);
  assert.equal(document.documentElement.lang,locale);
  if(before<2)assert.equal(elems.smart.disabled,false);
 }
 assert.equal(elems.remaining.textContent,world);
 worst=Math.max(worst,step().length);
 const old=step();
 elems.undo.onclick();assert.equal(elems.smart.disabled,false);
 elems.smart.onclick();assert.deepEqual(step(),old);
 for(const sched of [run.pevny_plan,[0,1,2,3,4,5,6,7]]){
  reset(h);
  for(const t of sched)keys[t].onclick();
  assert.equal(elems.remaining.textContent,world);
 }
 for(let i=0;i<12;i++){
  for(let j=0;j<12;j++){
   reset(h);measure(i);measure(j);
   assert.equal(elems.countA.textContent,elems.countB.textContent);
   assert.equal(elems.smart.disabled,false);
   assert.equal(step().length,i===j?1:2);
   assert.equal(keys[i].className,bit(h,i)?'probe on':'probe off');
  }
 }
}
assert.equal(worst,5);
elems.next.onclick();assert.equal(step().length,0);
}
assert(!src.includes('fetch('));
console.log('Both languages passed 24 starts, 3,456 pairs, both fixed plans, adaptive depth, undo and restart.');
const starts=[];
global.window={AudioContext: class {
  constructor(){this.currentTime=0}
  resume(){return Promise.resolve()}
  createOscillator(){return {frequency:{setValueAtTime(){}},connect(){},start(t){starts.push(Math.round((t-.06)/.19))},stop(){}}}
  createGain(){return {connect(){},gain:{setValueAtTime(){},linearRampToValueAtTime(){},exponentialRampToValueAtTime(){}}}}
}};
(async()=>{
 for(const w of ['A','B']){
  starts.length=0;await elems['sound'+w].onclick();
  assert.deepEqual(starts,run[w].concat(run[w].map(t=>t+12)));
  elems.stopSound.onclick();
 }
 console.log('Audio event times match both patterns.');
})().catch(err=>{console.error(err);process.exitCode=1});
