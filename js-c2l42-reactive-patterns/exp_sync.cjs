const create = (start) => {
  let value = start;
  const subs = [];
  return {
    get: () => value,
    set: (next) => { value = next; subs.slice().forEach((fn) => fn(value)); },
    subscribe: (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; },
  };
};
const order = [];
const store = create(0);
store.subscribe((v) => { order.push('notified'); console.log('notified', v); });
store.set(1);
order.push('after set');
console.log('after set');
console.log('order', order.length);
