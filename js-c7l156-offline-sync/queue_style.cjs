// الطابور المحلي: التعديل بيتحفظ وهو بدون اتصال، وبيتنفذ بالترتيب لما الشبكة ترجع
let online = true;
const applied = [];
const queue = [];
const seen = new Set();
let replayed = 0;
let dupes = 0;
function flush() {
  for (const op of queue) { applied.push(op.id); replayed += 1; }
  queue.length = 0;
}
function setOnline(v) {
  const was = online; online = v;
  if (v && !was) flush();
}
function write(op) {
  if (seen.has(op.id)) { dupes += 1; return { ok: true, dup: true }; }
  seen.add(op.id);
  if (!online) { queue.push(op); return { ok: true, queued: true }; }
  applied.push(op.id);
  return { ok: true };
}
module.exports = { setOnline, write, applied, replayed: () => replayed, dupes: () => dupes, pending: () => queue.length };
