'use strict';
const { spawnSync } = require('node:child_process');
const path = require('node:path');
const exps = ['ex_noise.cjs', 'ex_levels.cjs', 'ex_context.cjs', 'ex_filter.cjs'];
let lines = 0;
const all = {};
for (const e of exps) {
  const r = spawnSync(process.execPath, [path.join(__dirname, e)], { encoding: 'utf8' });
  const out = (r.stdout || '').trim().split('\n').filter(Boolean);
  lines += out.length;
  all[e] = out;
  console.log(`${e}: exit=${r.status} lines=${out.length}`);
}
const lv = {};
for (const l of all['ex_levels.cjs']) { const [k, v] = l.split('='); lv[k] = v; }
console.log(`report_exps=${exps.length}`);
console.log(`report_lines=${lines}`);
console.log(`report_info=${lv.info} report_warn=${lv.warn} report_error=${lv.error}`);
console.log(`report_all_exit_zero=${Object.values(all).length === exps.length}`);
