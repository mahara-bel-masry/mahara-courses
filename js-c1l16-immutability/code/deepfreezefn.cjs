'use strict';
// دالة تجمد كل المستويات، وبتتعامل مع الدورات بـWeakSet
function deepFreeze(o, seen = new WeakSet()) {
  if (o === null || typeof o !== 'object' || seen.has(o)) return o;
  seen.add(o);
  Object.values(o).forEach((v) => deepFreeze(v, seen));
  return Object.freeze(o);
}
const cfg = deepFreeze({ list: [1, 2], opts: { debug: false } });
const t = (f) => { try { f(); return 'ok'; } catch (e) { return e.constructor.name; } };
console.log(t(() => cfg.list.push(3)), t(() => { cfg.opts.debug = true; }));
const loop = { name: 'loop' };
loop.me = loop;
deepFreeze(loop);
console.log(Object.isFrozen(loop), loop.me === loop);
