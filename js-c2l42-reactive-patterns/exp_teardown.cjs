const create = (start) => {
  let value = start;
  const subs = [];
  let cleanups = 0;
  return {
    get: () => value,
    set: (next) => { value = next; subs.slice().forEach((fn) => fn(value)); },
    subscribe: (fn) => {
      subs.push(fn);
      return () => { const i = subs.indexOf(fn); if (i >= 0) { subs.splice(i, 1); cleanups += 1; } };
    },
    cleanups: () => cleanups,
  };
};
const store = create(0);
let calls = 0;
const off = store.subscribe(() => { calls += 1; });
store.set(1);
off();
off();
store.set(2);
console.log('cleanup', store.cleanups());
console.log('calls', calls);
