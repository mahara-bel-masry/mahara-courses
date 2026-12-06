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
let calls = 0;
const off = store.subscribe((v) => { calls += 1; console.log('before', v); });
store.set(1);
off();
store.set(2);
console.log('calls', calls);
