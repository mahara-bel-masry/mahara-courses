const fs = require('fs');
const path = require('path');
function load(file) {
  const p = file || path.join(__dirname, 'pipeline.json');
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}
function condOk(cond, flags) {
  if (!cond) return true;
  const parts = cond.split(':');
  return String(flags[parts[0]]) === parts[1];
}
function run(wf, flags, failStage) {
  const state = {}; const ran = []; const skipped = []; let failed = null;
  for (const st of wf.stages) {
    if (failed) { skipped.push(st.name); state[st.name] = 'skip'; continue; }
    const needsOk = (st.needs || []).every(n => state[n] === 'ok');
    if (!needsOk) { skipped.push(st.name); state[st.name] = 'skip'; continue; }
    if (!condOk(st.if, flags)) { skipped.push(st.name); state[st.name] = 'skip'; continue; }
    if (failStage && failStage === st.name) { failed = st.name; state[st.name] = 'fail'; continue; }
    ran.push(st.name); state[st.name] = 'ok';
  }
  return { ran, skipped, failed, state };
}
function plan(wf) {
  const roots = wf.stages.filter(s => (s.needs || []).length === 0).length;
  const edges = wf.stages.reduce((a, s) => a + (s.needs || []).length, 0);
  const conds = wf.stages.filter(s => s.if).length;
  return { stages: wf.stages.length, roots, edges, conds };
}
module.exports = { load, condOk, run, plan };
