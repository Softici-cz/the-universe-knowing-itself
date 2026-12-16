/* Shared checks for the two offline versions of Filtered noise. */
const assert=require('node:assert/strict'),fs=require('node:fs');
const [header,...rows]=fs.readFileSync('test/thresholds.csv','utf8').trim().split('\n');
const fields=header.split(',');
const reference=rows.map(line=>Object.fromEntries(line.split(',').map((x,i)=>[fields[i],x])));

module.exports=function checkThresholds(el,decimal){
 const fmt=x=>Number(x).toFixed(2).replace('.',decimal);
 const close=(x,y)=>assert(Math.abs(x-y)<1e-8,[x,y]);
 const initial=el.curve2.d;
 assert.equal(el.relative['aria-pressed'],'true');
 for(const mode of ['relative','fixed']){
  el[mode].onclick();
  const fixed=mode==='fixed';
  assert.equal(el.fixed['aria-pressed'],String(fixed));
  assert.equal(el.relative['aria-pressed'],String(!fixed));
  assert.equal(el.curve2.d===initial,!fixed);
  el.go0.onclick();el.go2.onclick();
  for(let f=100;f<=5000;f+=100){
   el.freq.value=f;el.freq.oninput();
   for(let i=0;i<=60;i++){
    const h=i/20;
    el.th.value=h;el.th.oninput();
    const a=0.6435942529056*Math.exp(-h*h/2);
    const b=0.5453263001166*Math.exp(-h*h/2/(fixed?0.9040019802248824:1));
    assert.equal(el.whole.textContent,fmt(f*a)+' / s');
    assert.equal(el.cut.textContent,fmt(f*b)+' / s');
    assert.equal(el.loss.textContent,fmt(100*(1-b/a))+' %');
    for(const [bar,dot,curve,value] of [[el.barA,el.dot1,el.curve1,a],[el.barB,el.dot2,el.curve2,b]]){
     const height=value/0.6435942529056;
     close(parseFloat(bar.style.width),100*height);
     close(+dot.cx,180*h);close(+dot.cy,180-176*height);
     if(f===1000)assert(curve.d.includes((180*h).toFixed(2)+' '+(+dot.cy).toFixed(3)));
    }
    const check=f===1000&&Number.isInteger(h)&&h<=2;
    assert.equal(el.match.textContent.includes('±'),check);
    if(check){
     const row=reference.find(r=>r.run==='original'&&r.mode===mode&&+r.h===h);
     assert(el.match.textContent.includes(fmt(row.sampled_loss_pct)+' %'));
     assert(el.match.textContent.includes(fmt(row.sim_cut)+' ± '+fmt(row.se_cut)));
     assert(el.match.textContent.includes(fmt(row.sim_loss_pct)+' ± '+fmt(row.se_loss_pp)));
    }
   }
  }
 }
 el.relative.onclick();assert.equal(el.curve2.d,initial);
 el.fixed.onclick();el.defaults.onclick();
 assert.equal(el.relative['aria-pressed'],'true');
 assert.equal(el.curve2.d,initial);
 assert.equal(el.loss.textContent,fmt(15.27)+' %');
};
