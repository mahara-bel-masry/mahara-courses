const fs = require('fs');
const path = require('path');
const dir = __dirname;
function read(name) {
  const p = path.join(dir, name);
  return fs.readFileSync(p, 'utf8').trim().split('\n');
}
const perf = read('ex_perf.out');
const block = read('ex_block.out');
const throttle = read('ex_throttle.out');
const cover = read('ex_coverage.out');
function line(file, key) {
  const hit = file.filter(function (l) { return l.indexOf(key + '=') === 0; })[0];
  return hit ? hit.split('=')[1] : 'none';
}
const files = [perf, block, throttle, cover];
const lines = files.reduce(function (n, f) { return n + f.length; }, 0);
const oks = files.reduce(function (n, f) { return n + f.filter(function (l) { return line([l], 'exit_code') === '0'; }).length; }, 0);
console.log('report_files=4');
console.log('report_lines=' + lines);
console.log('perf_metrics=' + line(perf, 'metric_names'));
console.log('block_blocked=' + line(block, 'blocked_requests'));
console.log('block_status_unchanged=' + line(block, 'status_unchanged'));
console.log('throttle_slower=' + line(throttle, 'slower'));
console.log('cover_scripts=' + line(cover, 'scripts_measured'));
console.log('cover_unused=' + line(cover, 'scripts_with_unused'));
console.log('all_exit_zero=' + (files.every(function (f) { return f.indexOf('exit_code=0') >= 0; }) ? 'yes' : 'no'));
