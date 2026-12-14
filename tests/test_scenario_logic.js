// Synthetic numerical fixtures only; do not interpret as research results.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const source=fs.readFileSync(path.join(__dirname,'../static/app.js'),'utf8');
const core=source.slice(0,source.indexOf("document.querySelectorAll('nav button').forEach(b=>b.onclick"));
const sandbox={console,assert};vm.createContext(sandbox);
vm.runInContext(core+`
const sample=[{added_ha:0,scenario_canopy_pct:12,area_weighted_cooling_c:0,resident_cooling_person_c:0},{added_ha:2,scenario_canopy_pct:14,area_weighted_cooling_c:0.4,resident_cooling_person_c:100},{added_ha:4,scenario_canopy_pct:16,area_weighted_cooling_c:0.6,resident_cooling_person_c:150}];
assert.equal(atHa(sample,0,'scenario_canopy_pct'),12);
assert.equal(atHa(sample,0,'resident_cooling_person_c'),0);
assert.equal(atHa(sample,1,'area_weighted_cooling_c'),0.2);
assert.equal(atHa(sample,3,'resident_cooling_person_c'),125);
assert.equal(atHa(sample,5,'resident_cooling_person_c'),150);
assert.equal(finite(null),false);
assert.equal(finite(0),true);
assert.notEqual(shade(-1,-2,2,'cooling'),shade(1,-2,2,'cooling'));
// Target choices are exact, bounded, and exclude repeated canopy levels.
const scenarios=Array.from({length:21},(_,i)=>({utilization_pct:i*5,scenario_canopy_pct:10+i*.5}));
assert.equal(eligibleTargets(scenarios,50).length,11);
assert.equal(eligibleTargets(scenarios,0).length,1);
assert.equal(targetIndex(eligibleTargets(scenarios,50),100),10);
assert.equal(eligibleTargets(scenarios.map(r=>({...r,scenario_canopy_pct:6.3})),100).length,1);
// Stub DOM to exercise allocation with two barangays and finite caps.
const inputs={'alloc-policy':{value:'conditional_cap'},'alloc-util':{value:'100'},'alloc-objective':{value:'population'},'alloc-budget':{value:'3'},'alloc-level':{}};
`,sandbox);
console.log('Scenario interpolation and signed map color tests passed.');
