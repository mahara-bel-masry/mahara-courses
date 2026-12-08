// التجربة الخامسة: قراية ملفات الناتج الأربعة وطبع ورقة واحدة فيها أهم رقم من كل تجربة.
const fs = require('fs');
const path = require('path');

const names = ['ex_attach', 'ex_break', 'ex_watch', 'ex_exception'];
const rows = {};
let lines = 0;
for (const n of names) {
  const txt = fs.readFileSync(path.join(__dirname, n + '.out'), 'utf8');
  const pairs = {};
  for (const line of txt.split('\n')) {
    if (!line.trim()) continue;
    lines++;
    const i = line.indexOf('=');
    if (i > 0) pairs[line.slice(0, i)] = line.slice(i + 1);
  }
  rows[n] = pairs;
}
const zero = names.every(function (n) { return rows[n].exit_code === '0'; });
console.log('report_files=' + names.length);
console.log('report_lines=' + lines);
console.log('attach_node=' + rows.ex_attach.node_version);
console.log('break_line=' + rows.ex_break.paused_line);
console.log('break_frames=' + rows.ex_break.call_frames);
console.log('watch_reads=' + rows.ex_watch.watch_reads);
console.log('watch_third=' + rows.ex_watch.watch_third);
console.log('exception_class=' + rows.ex_exception.exception_class);
console.log('all_exit_zero=' + (zero ? 'yes' : 'no'));
