function makeModule() {
  let hits = 0;
  const secret = { limit: 3 };
  return {
    hit() { hits += 1; return hits; },
    atLimit() { return hits >= secret.limit; }
  };
}
const api = makeModule();
console.log(api.hit(), api.hit(), api.atLimit());
console.log(api.hit(), api.atLimit());
console.log(typeof api.hits, typeof api.secret);
const single = (() => {
  const state = { count: 0 };
  return { inc() { state.count += 1; return state.count; } };
})();
console.log(single.inc(), single.inc());
