const { ops, retry } = require('./feed.cjs');
const style = require('./offline_style.cjs');
for (const op of ops) {
  style.setOnline(!op.offline);
  style.write(op);
}
style.setOnline(true);
style.write({ id: retry });
const applied = style.applied.length;
console.log('ops=' + ops.length);
console.log('applied=' + applied);
console.log('lost=' + (ops.length - applied));
console.log('summary=ops:' + ops.length + ' applied:' + applied + ' lost:' + (ops.length - applied));
