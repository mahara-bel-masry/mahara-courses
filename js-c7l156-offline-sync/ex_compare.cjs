const { ops, retry } = require('./feed.cjs');
function run(style) {
  for (const op of ops) {
    style.setOnline(!op.offline);
    style.write(op);
  }
  style.setOnline(true);
  style.write({ id: retry });
  return style.applied.length;
}
const off = run(require('./offline_style.cjs'));
const que = run(require('./queue_style.cjs'));
console.log('cases=2');
console.log('offline_applied=' + off);
console.log('queue_applied=' + que);
console.log('saved=' + (que - off));
console.log('summary=cases:2 offline_applied:' + off + ' queue_applied:' + que + ' saved:' + (que - off));
