const create = (start) => {
  let value = start;
  const subs = [];
  return {
    get: () => value,
    set: (next) => { value = next; subs.forEach((fn) => fn(value)); },
    subscribe: (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; },
  };
};
const store = create(0);
store.subscribe((v) => console.log('heard', v));
store.set(1);
console.log('value', store.get());
