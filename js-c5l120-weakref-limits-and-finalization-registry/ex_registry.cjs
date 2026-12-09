const h = require('./heap120.cjs');
const d = h.data();
let cleaned = 0;
const reg = new FinalizationRegistry((v) => { cleaned += v; });
(async () => {
  let objs = h.make(d.objects);
  reg.register(objs[0], 1);
  objs = null;
  await h.tick();
  if (typeof global.gc === 'function') global.gc();
  await h.tick();
  if (typeof global.gc === 'function') global.gc();
  await h.tick();
  console.log('registered=1');
  console.log('cleaned=' + cleaned);
})();
