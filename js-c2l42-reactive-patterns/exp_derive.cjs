const create = (start) => {
  let value = start;
  const subs = [];
  return {
    get: () => value,
    set: (next) => { value = next; subs.slice().forEach((fn) => fn(value)); },
    subscribe: (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; },
  };
};
const source = create(1);
const derived = create(2);
source.subscribe((v) => derived.set(v * 2));
source.set(3);
console.log('source', source.get());
console.log('derived', derived.get());
