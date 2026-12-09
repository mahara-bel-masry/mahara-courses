// التغذية الثابتة: ست عمليات كتابة، منهم اتنين بيحصلوا والشبكة قاطعة، وواحدة بتتكرر بعد الرجوع
const ops = [
  { id: 'a1', offline: false },
  { id: 'a2', offline: false },
  { id: 'b1', offline: true },
  { id: 'b2', offline: true },
  { id: 'b3', offline: true },
  { id: 'c1', offline: false }
];
module.exports = { ops, retry: 'b1' };
