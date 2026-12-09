// الكتابة المباشرة: كل تعديل بيروح للسيرفر على طول، ولو الشبكة قاطعة التعديل بيضيع
let online = true;
const applied = [];
function setOnline(v) { online = v; }
function write(op) {
  if (!online) return { ok: false };
  applied.push(op.id);
  return { ok: true };
}
module.exports = { setOnline, write, applied };
