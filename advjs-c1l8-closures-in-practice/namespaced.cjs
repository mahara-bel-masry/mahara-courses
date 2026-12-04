// كائن واحد فيه دالتين بيتشاركوا نفس الحالة الخاصة
const store = (function () {
  const items = [];
  return {
    add(x) { items.push(x); return items.length; },
    list() { return items.slice(); }
  };
})();

store.add('a');
store.add('b');
console.log(store.list());
console.log(store.items);
