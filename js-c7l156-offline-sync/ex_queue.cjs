const { ops, retry } = require('./feed.cjs');
const style = require('./queue_style.cjs');
for (const op of ops) {
  style.setOnline(!op.offline);
  style.write(op);
}
style.setOnline(true);
style.write({ id: retry });
console.log('ops=' + ops.length);
console.log('applied=' + style.applied.length);
console.log('replayed=' + style.replayed());
console.log('dupes_dropped=' + style.dupes());
console.log('pending=' + style.pending());
console.log('summary=ops:' + ops.length + ' applied:' + style.applied.length + ' replayed:' + style.replayed() + ' dupes_dropped:' + style.dupes());
