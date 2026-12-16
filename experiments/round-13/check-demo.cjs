// Run the actual inline script with a small stand-in for the document.
// No browser or third-party modules are required. This checks logic, not layout.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const html = fs.readFileSync(path.join(__dirname, "arrow-of-time.html"), "utf8");
const fields = {};
for (const [tag, id] of html.matchAll(/<[^<>]*\bid="([^"]+)"[^<>]*>/g)) {
  assert.ok(!fields[id], "duplicate id "+id);
  fields[id] = {
    value: tag.match(/\bvalue="([^"]+)"/)?.[1],
    hidden: /\bhidden\b/.test(tag),
    style: {},
    setAttribute(name, val) { this[name] = val; }
  };
}
const document = { documentElement: {}, getElementById(id) {
  assert.ok(fields[id], "missing id "+id);
  return fields[id];
} };
const ctx = vm.createContext({document});
const script = html.match(/<script>([\s\S]+?)<\/script>/)[1];
vm.runInContext("Math.random = () => 0.23", ctx);
vm.runInContext(script, ctx);
const click = id => fields[id].onclick();
const text = id => String(fields[id].textContent);
function slide(id,value) {
  fields[id].value = String(value);
  fields[id].oninput();
}
function near(a,b) { assert.ok(Math.abs(a-b) < 1e-10, a+" vs "+b); }
assert.equal(fields.film.hidden,false);
assert.equal(text("accuracy"),"96.08%");
assert.equal(text("truth"),"");
click("reveal");
assert.equal(text("truth"),"Reversed");
assert.equal((fields.grid.innerHTML.match(/●/g)||[]).length,13);
click("fixed");
assert.equal(text("posterior"),"50.000%");
assert.equal(text("accuracy"),"50.00%");
click("tape");
click("moving");
assert.equal(text("posterior"),"50.000%");
assert.equal(text("accuracy"),"50.00%");
click("original");
assert.equal(text("accuracy"),"96.08%");
vm.runInContext("Math.random = () => 0.89", ctx);
click("draw");
assert.equal(text("truth"),"");
click("reveal");
assert.equal(text("truth"),"Original order");
click("language");
assert.equal(document.documentElement.lang,"cs");
assert.equal(text("truth"),"Původní pořadí");
assert.equal(text("accuracy"),"96,08 %");
click("tabHeat");
assert.equal(fields.heat.hidden,false);
assert.equal(fields.film.hidden,true);
click("start");
assert.equal(text("sa"),"0,000000");
slide("scale",1.99);
assert.equal(text("pa"),text("pb"));
click("early");
assert.equal(text("pa"),"60,00 %");
assert.equal(text("pb"),"66,67 %");
assert.equal(text("sa"),"0,076961");
click("late");
assert.equal(text("pa"),"75,00 %");
assert.equal(text("pa"),text("pb"));
assert.equal(text("sb"),"0,158605");
click("tabMixer");
click("language");
assert.equal(fields.mixer.hidden,false);
assert.equal(text("scoreJ"),"95.1073%");
slide("pairs",23);
assert.equal(text("scoreC"),"95.1950%");
slide("noise",10);
slide("pairs",16);
assert.equal(text("scoreJ"),"94.9987%");
slide("pairs",17);
assert.equal(text("scoreJ"),"95.9723%");
slide("noise",50);
assert.equal(text("scoreJ"),"50.0000%");
assert.equal(text("scoreC"),"50.0000%");
slide("pairs",5);
assert.equal(text("scoreF"),"95.1073%");
assert.equal(text("scoreE"),"50.0000%");
click("tabFilm");
assert.equal(fields.film.hidden,false);
assert.equal(fields.mixer.hidden,true);
console.log("Controls, numbers and both languages passed.");

// Enumerate all 12-step movies independently of the forward recursion.
// Give each movie its original probability and reverse either the sites
// or the tape. Accumulate exact integer masses for both possible orders.
for (const rotate of [true,false]) {
  const film = new Map(), tape = new Map();
  function add(map, word, i, w) {
    if (!map.has(word)) map.set(word,[0,0]);
    map.get(word)[i] += w;
  }
  for (let start=0; start<3; start++) {
    for (let mask=0; mask<4096; mask++) {
      const positions = [start];
      let w = 1;
      for (let j=0; j<12; j++) {
        const plus = (mask>>j)&1;
        positions.push((positions[j]+(plus ? 1 : 2))%3);
        if (plus) w *= 3;
      }
      const read = seq => seq.map((x,j) => x === (rotate ? j%3 : 0) ? "1" : "0").join("");
      const bits = read(positions);
      const flip = read(positions.reverse());
      add(film,bits,0,w);
      add(tape,bits,0,w);
      add(film,flip,1,w);
      add(tape,bits.split("").reverse().join(""),1,w);
      assert.equal(ctx.observe(positions.reverse(),true,false,rotate).join(""), flip);
      assert.equal(ctx.observe(positions,true,true,rotate).join(""), bits.split("").reverse().join(""));
    }
  }
  for (const [isTape,map] of [[false,film],[true,tape]]) {
    let best = 0;
    for (let i=0; i<8192; i++) {
      const word = i.toString(2).padStart(13,"0");
      const expected = map.get(word) ?? [0,0];
      const actual = ctx.likelihoods(word.split("").map(Number), isTape, rotate);
      assert.deepEqual(Array.from(actual), expected);
      best += Math.max(...expected);
      if (isTape || !rotate) assert.equal(expected[0],expected[1]);
    }
    const acc = best/(6*4**12);
    near(acc, ctx.allWords(isTape, rotate));
    assert.equal(acc.toFixed(8), isTape || !rotate ? "0.50000000" : "0.96080589");
  }
}
console.log("All 8,192 bit strings agree with independent path counts for all four settings.");
