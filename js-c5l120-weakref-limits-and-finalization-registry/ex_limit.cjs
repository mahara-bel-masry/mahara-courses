const h = require('./heap120.cjs');
const d = h.data();
(async () => {
  const refs = [];
  (function build() {
    const objs = h.make(d.weak);
    for (const o of objs) refs.push(new WeakRef(o));
  })();
  await h.tick();
  if (typeof global.gc === 'function') global.gc();
  await h.tick();
  if (typeof global.gc === 'function') global.gc();
  const alive = refs.filter((r) => r.deref() !== undefined).length;
  console.log('weak_refs=' + refs.length);
  console.log('alive_after_gc=' + alive);
  console.log('keep=' + d.keep);
})();
