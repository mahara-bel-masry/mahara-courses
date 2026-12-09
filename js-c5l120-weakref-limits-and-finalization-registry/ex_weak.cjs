const h = require('./heap120.cjs');
const d = h.data();
(async () => {
  let objs = h.make(d.objects);
  let target = objs[0];
  const wr = new WeakRef(target);
  const before = wr.deref() === target ? 1 : 0;
  target = null;
  objs = null;
  await h.tick();
  if (typeof global.gc === 'function') global.gc();
  await h.tick();
  if (typeof global.gc === 'function') global.gc();
  const after = wr.deref() === undefined ? 0 : 1;
  console.log('weakref_before=' + before);
  console.log('weakref_after=' + after);
  console.log('objects=' + d.objects);
})();
