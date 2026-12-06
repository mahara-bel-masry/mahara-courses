const create = (start) => {
  let value = start;
  const subs = [];
  return {
    get: () => value,
    set: (next) => { value = next; subs.slice().forEach((fn) => fn(value)); },
    subscribe: (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; },
  };
};
const store = create(0);
let first = 0;
let second = 0;
store.subscribe((v) => { first = v; console.log('first', v); });
store.subscribe((v) => { second = v; console.log('second', v); });
store.set(2);
console.log('count', [first, second].filter((v) => v === 2).length);
